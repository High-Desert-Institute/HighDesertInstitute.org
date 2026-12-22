"""
Exercise the checker with disposable Git indexes and simulated public metadata.
Use unittest and PyYAML without GitHub, user credentials or live checkout writes.
"""
import base64
import contextlib
import io
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from scripts import check_repos as check

REGISTRY = """
org: [High-Desert-Institute/HighDesertInstitute.org]
affiliated: [partner/tool]
third_party: [other/library]
"""
SHA = "a" * 40


def tree(repo, path="mount", sha=SHA):
    text = f'[submodule "different-name"]\npath = {path}\nurl = https://github.com/{repo}.git\n'
    return {path: ("160000", sha)}, text


class RegistryTests(unittest.TestCase):
    def test_registry_errors(self):
        for text in [
            REGISTRY + "other: []",
            REGISTRY + "org: []",
            REGISTRY.replace("partner/tool", "other/library"),
            REGISTRY.replace("partner/tool", "partner/tool, PARTNER/Tool"),
            REGISTRY.replace("partner/tool", "High-Desert-Institute/tool"),
            REGISTRY.replace("other/library", "no-owner"),
            REGISTRY.replace("other/library", "org/../name"),
            REGISTRY.replace("[other/library]", "other/library"),
            REGISTRY.replace("org: [High-Desert-Institute/HighDesertInstitute.org]", "org: [partner/x]"),
        ]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                check.registry(text)

    def test_resolve(self):
        for url in ["git@github.com:Org/Tool.git", "https://github.com/Org/Tool/",
                    "ssh://git@github.com/Org/Tool", "../Tool.git", "../../Org/Tool"]:
            self.assertEqual(check.resolve(url, "Org/Parent"), "Org/Tool")
        with self.assertRaises(ValueError):
            check.resolve("https://github.com.example.org/Org/Tool", "Org/Parent")

    def test_pagination(self):
        page = [{"full_name": f"Org/repo{i}"} for i in range(100)]
        with patch.object(check, "github", side_effect=[page, [{"full_name": "Org/last"}]]) as request:
            self.assertEqual(len(list(check.organization())), 101)
            self.assertTrue(request.call_args.args[0].endswith("&page=2"))

    def test_remote_manifest(self):
        content = base64.b64encode(tree("other/library")[1].encode()).decode()
        items = [{"mode": "100644", "path": ".gitmodules", "sha": "b" * 40},
                 {"mode": "160000", "path": "mount", "sha": SHA}]
        responses = [{"tree": items, "truncated": False}, {"content": content, "encoding": "base64"}]
        with patch.object(check, "github", side_effect=responses) as request:
            entries, text = check.remote_files("partner/tool", SHA)
            self.assertEqual(entries["mount"][1], SHA)
            self.assertIn(SHA, request.call_args_list[0].args[0])
            self.assertEqual(check.declarations(text)["mount"], "https://github.com/other/library.git")
        with patch.object(check, "github", return_value={"truncated": True}):
            with self.assertRaises(ValueError):
                check.remote_files("partner/tool", SHA)

    def test_boundary_and_repeated_pins(self):
        audit = check.Audit(check.registry(REGISTRY), False)
        first = tree("partner/tool", "one")
        second = tree("Partner/Tool", "two")
        with patch.object(check, "child_files", return_value=tree("other/library")) as read:
            for parent in [first, second, tree("partner/tool", "three", "c" * 40)]:
                audit.explore(check.UMBRELLA, Path("."), parent, set())
            self.assertEqual(read.call_count, 2)
            self.assertEqual(audit.placements, 6)
            self.assertEqual(len(audit.seen["other/library"]), 3)

    def test_cycle(self):
        audit = check.Audit(check.registry(REGISTRY), False)
        with patch.object(check, "child_files", return_value=tree("partner/tool")):
            audit.explore(check.UMBRELLA, Path("."), tree("partner/tool"), set())
        self.assertEqual(audit.placements, 2)

    def test_failures_and_missing(self):
        for files, expected in [(tree("unknown/lib"), "third_party unless"),
                                (({}, tree("other/library")[1]), "unmatched"),
                                ((tree("other/library")[0], ""), "unmatched")]:
            audit = check.Audit(check.registry(REGISTRY), False)
            output = io.StringIO()
            with patch.object(check, "root_files", return_value=files), \
                    patch.object(check, "organization", return_value=["High-Desert-Institute/new"]), \
                    contextlib.redirect_stdout(output):
                self.assertEqual(audit.run(False), 1)
            self.assertIn(expected, output.getvalue())
            self.assertIn("-> org", output.getvalue())

    def test_unavailable(self):
        for offline in (True, False):
            audit = check.Audit(check.registry(REGISTRY), offline)
            with patch.object(check, "root_files", return_value=tree("partner/tool")), \
                    patch.object(check, "github", side_effect=OSError("unreachable")) as api, \
                    contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(audit.run(False), 2)
                if offline:
                    api.assert_not_called()

    def test_staged_vs_working(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(check, "ROOT", Path(folder)):
            root = Path(folder)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            manifest = root / ".gitmodules"
            manifest.write_text(tree("other/library")[1])
            (root / "repos.yaml").write_text(REGISTRY)
            check.git(root, "add", "--", "repos.yaml", ".gitmodules")
            check.git(root, "update-index", "--add", "--cacheinfo", f"160000,{SHA},mount")
            before = (root / ".git/index").read_bytes()
            manifest.write_text(tree("unknown/missing")[1])
            with patch.object(check, "organization", return_value=[check.UMBRELLA]), \
                    contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(check.Audit(check.registry(REGISTRY), False).run(True), 0)
                self.assertEqual(check.Audit(check.registry(REGISTRY), False).run(False), 1)
            self.assertEqual(before, (root / ".git/index").read_bytes())
            self.assertEqual(check.root_files(True)[0]["mount"], ("160000", SHA))
            self.assertEqual(check.tree_entries(f"160000 commit {SHA}\tmount\0")["mount"][1], SHA)

    def test_child_uses_own_objects(self):
        with tempfile.TemporaryDirectory() as folder:
            child = Path(folder)
            subprocess.run(["git", "init", "-q"], cwd=child, check=True)
            sha = check.git(child, "mktree", stdin=b"").strip()
            with patch.dict("os.environ", GIT_OBJECT_DIRECTORY=str(child / "missing")):
                self.assertEqual(check.git(child, "ls-tree", "-rz", sha), "")


if __name__ == "__main__":
    unittest.main()
