# Update working repositories and record revisions

Choose the requested outcome first. Fetching inspects newer history. Advancing
a checkout changes local files. Recording that revision in a parent changes
what other contributors will get. Perform only the requested steps.

## Select and inspect

Run `python scripts/check_repos.py` from the umbrella during maintenance.
Resolve missing entries using [HDI classification](../AGENTS.md#repository-classification).
Repeat after changing declarations or staging a new parent pin. The index
determines which child history is checked. An unstaged child checkout may differ.

Use the [workspace selection rules](how_to_set_up_a_workspace.md#choose-what-to-download).
List the repositories in scope. A request for all initialized repositories may
include third-party checkouts. An organization update follows only constituent
projects and confirmed affiliates. Include the umbrella itself only when requested.
Leave missing paths alone unless setup is also requested.

Start with the highest selected parent. Inspect its status, submodule pins and
declarations. After advancing a parent, recheck paths, URLs and pins before
descending. Preserve removed working directories. Report changed sources,
missing checkouts and optional dependencies. For the framework pin use the
[framework update procedure](../agentic-pipelines/playbooks/how_to_update_submodule_and_synthesize_host_overrides.md)
to review the impact on HDI guidance.

## Inspect and advance one selected checkout

Run inside the selected repository. Record the original branch or detached
state and commit so an interrupted operation can be reviewed.

```sh
git status -sb --ignore-submodules=none
git rev-parse HEAD
git branch -vv
git remote -v
```

Confirm the intended remote and branch. Use the checked-out branch's configured
upstream when working on that branch. For a detached submodule, check its
parent's `.gitmodules` branch setting and local override. If unspecified, verify
the remote default with `git ls-remote --symref origin HEAD`. Resolve ambiguity
before advancing. Redact credentials from reports.

The following example assumes the verified target is `origin/main`. Substitute
the actual remote and tracking ref. For a local-only preview, omit the fetch
and identify the comparison as cached.

```sh
git fetch --no-recurse-submodules origin
git rev-list --left-right --count HEAD...origin/main
git log --oneline HEAD..origin/main
```

The first count is local-only commits and the second is upstream-only commits.
If the fetch failed or the target ref is missing, stop on that repository.

| Counts | Action |
| --- | --- |
| Both zero | Already current. |
| Only local commits | Preserve local work and report it. |
| Both positive | Report divergence and seek a resolution decision. |
| Only upstream commits | For an authorized update, fast-forward a clean checkout. |

Skip dirty or conflicted checkouts. Never automatically stash, reset, rebase or
create branches. For a detached checkout, confirm the request is to advance
beyond the recorded pin. A fast-forward leaves it detached.

```sh
git -c submodule.recurse=false merge --ff-only origin/main
git rev-parse HEAD
git status -sb --ignore-submodules=none
```

Compare the result to the target. Report any child revisions that now differ
from the new parent pins. Leave out-of-scope checkouts untouched. Stop here
when the request was only to update working copies.

## Record selected pointers from the deepest child upward

For a requested rollup, work in the immediate parent of each changed child.
Replace `<path>` with its relative path. Inspect the parent index first.

```sh
git status -sb --ignore-submodules=none
git diff --cached
git ls-files --stage -- <path>
git -C <path> status -sb --ignore-submodules=none
git -C <path> rev-parse HEAD
git diff --submodule=log -- <path>
```

Confirm the child is clean, the path is a gitlink and the intended commit is
available from the shared remote. A parent pin cannot preserve uncommitted
child files. Pause on unrelated staged changes, unpublished commits or a
detached parent needing a branch decision. For a preview, report old and new
commits without staging.

When authorized to stage the pointer, run

```sh
git add -- <path>
git diff --cached --submodule=log -- <path>
git diff --cached --stat
```

Follow the [checkpoint procedure](how_to_commit_and_push_changes.md) in the
umbrella and each project's own rules in its repository. Commit and push each
require authorization. Before moving up a level, verify the new parent commit
is available to collaborators. For example, record a library revision in its
project first, then record the published project revision in the umbrella.

Finish with the before and after revisions, verification results, skipped or
blocked paths and any outstanding parent changes. After interruption, recheck
each checkout and resume only the unfinished scope.
