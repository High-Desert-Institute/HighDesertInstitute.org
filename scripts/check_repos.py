#!/usr/bin/env python3
"""
Check HDI's registry against the umbrella index and pinned repository trees.
Use Git for local objects, PyYAML for classifications and GitHub's public API
for missing metadata. Never initialize, fetch, stage or rewrite repositories.
"""
import argparse
import base64
from collections import defaultdict
from contextvars import ContextVar
import json
import os
from pathlib import Path
import posixpath
import re
import subprocess
import sys
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is required. Install it with python -m pip install PyYAML")

ROOT = Path(__file__).resolve().parents[1]
OWNER = "High-Desert-Institute"
UMBRELLA = OWNER + "/HighDesertInstitute.org"
CATEGORIES = ("org", "affiliated", "third_party")
USE_CLI = ContextVar("use_cli", default=False)


def identity(value):
    if not isinstance(value, str) or not re.fullmatch(
        r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?/[A-Za-z0-9_.-]{1,100}", value
    ):
        raise ValueError("expected GitHub owner/repository")
    owner, name = value.split("/")
    if "--" in owner or name in (".", "..") or name.lower().endswith(".git"):
        raise ValueError("invalid GitHub identifier or redundant .git suffix")
    return value.lower()


def resolve(url, parent):
    if url.startswith(("./", "../")):
        name = posixpath.normpath(posixpath.join(parent, url))
    elif re.match(r"^(git@)?github\.com:", url, re.I):
        name = url.split(":", 1)[1]
    else:
        parts = urlsplit(url)
        if parts.scheme not in {"https", "ssh", "git"} or parts.hostname != "github.com":
            raise ValueError("unsupported host or protocol")
        if parts.query or parts.fragment:
            raise ValueError("unexpected query or fragment")
        name = parts.path.removeprefix("/")
    name = re.sub(r"\.git$", "", name.rstrip("/"), flags=re.I)
    identity(name)
    return name


def owned(name):
    return name.split("/")[0].lower() == OWNER.lower()


def registry(text):
    # Inspect YAML nodes so repeated category keys cannot silently overwrite lists.
    node = yaml.compose(text, Loader=yaml.SafeLoader)
    if not isinstance(node, yaml.MappingNode):
        raise ValueError("repos.yaml must contain a mapping")
    categories = set()
    entries = {}
    for key, values in node.value:
        if not isinstance(key, yaml.ScalarNode) or key.value not in CATEGORIES:
            raise ValueError(f"unknown category on line {key.start_mark.line + 1}")
        category = key.value
        if category in categories:
            raise ValueError(f"duplicate category {category}")
        categories.add(category)
        if not isinstance(values, yaml.SequenceNode):
            raise ValueError(f"{category} must be a list")
        for item in values.value:
            try:
                name = identity(item.value)
            except ValueError as error:
                raise ValueError(f"line {item.start_mark.line + 1}: {error}") from error
            if name in entries:
                raise ValueError(f"duplicate {name} in {entries[name]} and {category}")
            if owned(name) != (category == "org"):
                raise ValueError(f"ownership mismatch for {name} in {category}")
            entries[name] = category
    for category in CATEGORIES:
        if category not in categories:
            raise ValueError(f"missing category {category}")
    return entries


def git(folder, *args, stdin=None):
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0",
               GIT_TERMINAL_PROMPT="0", GIT_ALLOW_PROTOCOL="")
    if folder != ROOT:
        for key in ("GIT_INDEX_FILE", "GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR",
                    "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES",
                    "GIT_SHALLOW_FILE", "GIT_GRAFT_FILE", "GIT_PREFIX"):
            env.pop(key, None)
    result = subprocess.run(["git", *args], cwd=folder, input=stdin, capture_output=True,
                            env=env, timeout=45, check=True)
    return result.stdout.decode("utf-8")


def declarations(text):
    fields = defaultdict(dict)
    raw = git(ROOT, "config", "--no-includes", "--null", "--file", "-", "--list",
              stdin=text.encode())
    for item in raw.split("\0"):
        key, _, value = item.partition("\n")
        match = re.fullmatch(r"submodule\.(.+)\.(path|url)", key)
        if match:
            section, field = match.groups()
            if field in fields[section]:
                raise ValueError(f"duplicate submodule {field}")
            fields[section][field] = value
    result = {}
    for pair in fields.values():
        path = pair.get("path", "")
        if not path or not pair.get("url") or path in result:
            raise ValueError("missing path/URL or duplicate submodule path")
        if path.startswith("/") or "\\" in path or set(path.split("/")) & {"", ".", "..", ".git"}:
            raise ValueError("unsafe submodule path")
        result[path] = pair["url"]
    return result


def tree_entries(output):
    entries = {}
    for line in output.split("\0"):
        if not line:
            continue
        meta, path = line.split("\t", 1)
        mode, kind, sha = meta.split()
        if kind not in {"commit", "blob", "tree"}:
            if sha != "0":
                raise ValueError(f"unmerged index path {path}")
            sha = kind
        if mode == "160000" or path == ".gitmodules":
            entries[path] = (mode, sha)
    return entries


def root_files(staged):
    entries = tree_entries(git(ROOT, "ls-files", "--stage", "-z"))
    if staged:
        manifest = git(ROOT, "show", ":.gitmodules") if ".gitmodules" in entries else ""
        return entries, manifest
    path = ROOT / ".gitmodules"
    if path.is_symlink():
        raise ValueError(".gitmodules must be a regular file")
    return entries, path.read_text(encoding="utf-8") if path.exists() else ""


def github(path):
    if USE_CLI.get():
        response = subprocess.run(
            ["gh", "api", "--hostname", "github.com", "--method", "GET", path],
            capture_output=True, check=True, timeout=30,
            env=dict(os.environ, GH_PROMPT_DISABLED="1", GH_NO_UPDATE_NOTIFIER="1"),
        )
        return json.loads(response.stdout)
    request = Request("https://api.github.com/" + path, headers={"User-Agent": "HDI-registry"})
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def organization():
    page = 1
    while True:
        repos = github(f"orgs/{OWNER}/repos?type=public&per_page=100&page={page}")
        if not isinstance(repos, list) or (page == 1 and not repos):
            raise ValueError("unexpected organization response")
        for repo in repos:
            yield repo["full_name"]
        if len(repos) < 100:
            return
        page += 1


def remote_files(repo, sha):
    tree = github(f"repos/{repo}/git/trees/{sha}?recursive=1")
    if not isinstance(tree, dict) or tree.get("truncated") is not False:
        raise ValueError("incomplete GitHub tree")
    entries = {item["path"]: (item["mode"], item["sha"]) for item in tree["tree"]
               if item["mode"] == "160000" or item["path"] == ".gitmodules"}
    text = ""
    if ".gitmodules" in entries:
        blob = github(f"repos/{repo}/git/blobs/{entries['.gitmodules'][1]}")
        if blob["encoding"] != "base64":
            raise ValueError("unsupported manifest encoding")
        text = base64.b64decode(blob["content"]).decode()
    return entries, text


def child_files(folder, repo, sha, offline):
    if folder.resolve().is_relative_to(ROOT) and (folder / ".git").exists():
        try:
            raw = git(folder, "ls-tree", "-rz", sha)
            entries = tree_entries(raw)
            text = git(folder, "show", f"{sha}:.gitmodules") if ".gitmodules" in entries else ""
            return entries, text
        except subprocess.CalledProcessError:
            pass
    if offline:
        raise OSError("pinned tree unavailable locally")
    return remote_files(repo, sha)


READ_ERRORS = (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError)


class Audit:
    def __init__(self, entries, offline):
        self.entries = entries
        self.offline = offline
        self.seen = defaultdict(list)
        self.cache = {}
        self.problems = []
        self.gaps = []
        self.placements = 0
        self.public = set()

    def record(self, repo, source):
        self.seen[identity(repo)].append(source)

    def explore(self, repo, location, files, ancestors):
        entries, text = files
        if ".gitmodules" in entries and entries[".gitmodules"][0] not in {"100644", "100755"}:
            raise ValueError("invalid .gitmodules mode")
        links = {path: sha for path, (mode, sha) in entries.items() if mode == "160000"}
        try:
            urls = declarations(text)
        except (ValueError, subprocess.CalledProcessError) as error:
            self.problems.append(f"{location}/.gitmodules: {error}")
            return
        for path in sorted(links.keys() ^ urls.keys()):
            self.problems.append(f"{location / path}: unmatched gitlink or declaration")
        for path, url in urls.items():
            destination = location / path
            try:
                child = resolve(url, repo)
            except ValueError as error:
                self.problems.append(f"{destination}: {error}")
                continue
            self.record(child, str(destination))
            self.placements += 1
            name = identity(child)
            if path not in links or not (owned(name) or self.entries.get(name) == "affiliated"):
                continue
            pin = (name, links[path])
            if pin in ancestors:
                continue
            if len(ancestors) >= 64:
                self.gaps.append(f"{destination}: exceeded traversal depth")
                continue
            try:
                if pin not in self.cache:
                    self.cache[pin] = child_files(ROOT / destination, child, pin[1], self.offline)
                self.explore(child, destination, self.cache[pin], ancestors | {pin})
            except READ_ERRORS as error:
                self.gaps.append(f"{destination} ({child}@{pin[1][:8]}): {error}")

    def run(self, staged):
        self.record(UMBRELLA, "umbrella")
        if self.offline:
            self.gaps.append("offline: public GitHub organization inventory not checked")
        else:
            try:
                for name in organization():
                    self.public.add(identity(name))
                    self.record(name, "GitHub organization")
            except READ_ERRORS as error:
                self.gaps.append(f"GitHub organization: {error}")
        self.explore(UMBRELLA, Path("."), root_files(staged), set())
        for name in sorted(self.seen.keys() - self.entries.keys()):
            suggestion = "org" if owned(name) else "third_party unless affiliation is established"
            self.problems.append(f"unclassified {name} ({', '.join(self.seen[name])}) -> {suggestion}")
        for name in sorted(self.entries.keys() - self.seen.keys()):
            print(f"WARNING: {name} not seen in this scan. Verify before removal.")
        print(f"Public HDI repositories seen: {len(self.public)} | "
              f"Submodule placements: {self.placements} | Unique repositories: {len(self.seen)}")
        for category in CATEGORIES:
            print(f"{category}: {list(self.entries.values()).count(category)}")
        for problem in self.problems:
            print(f"ERROR: {problem}")
        for gap in self.gaps:
            print(f"INCOMPLETE: {gap}")
        if self.problems:
            print("FAIL")
            return 1
        if self.gaps:
            print("INCOMPLETE")
            return 2
        print("PASS")
        return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true", help="local evidence only, exit 2 if otherwise valid")
    parser.add_argument("--staged", action="store_true", help="read repos.yaml and .gitmodules from the index")
    parser.add_argument("--github-cli", action="store_true", help="use an existing gh session for GitHub API reads")
    args = parser.parse_args()
    USE_CLI.set(args.github_cli)
    try:
        if args.staged:
            try:
                text = git(ROOT, "show", ":repos.yaml")
            except subprocess.CalledProcessError:
                raise ValueError("repos.yaml missing or unresolved in the Git index") from None
        else:
            text = (ROOT / "repos.yaml").read_text(encoding="utf-8")
        entries = registry(text)
        return Audit(entries, args.offline).run(args.staged)
    except (*READ_ERRORS, yaml.YAMLError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
