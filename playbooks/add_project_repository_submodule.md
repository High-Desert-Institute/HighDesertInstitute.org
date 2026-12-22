# Attach a pinned project repository

Use this procedure for a project that needs a pinned checkout. For other
cases see [repository linking](how_to_add_or_link_a_repository.md).

1. Confirm the requested repository URL and the existing project page at
   `projects/<slug>/index.md`. Agree on the canonical working repository with
   the project team. Substitute the actual slug and URL in the commands below.
2. Inspect `.gitmodules`, `git ls-files --stage -- projects/<slug>/repository`
   and the destination directory. A gitlink has mode `160000`. If the URL and
   path already match, skip adding it. Resolve URL differences, ordinary files or
   inconsistent declarations with the team before changing them.
3. To register a new checkout, run
   `git submodule add <repo_url> projects/<slug>/repository`.
   For an existing uninitialized checkout, run
   `git submodule update --init -- projects/<slug>/repository`.
   Preserve existing working copies. Select nested repositories separately.
   On failure report the command and state of the checkout. Never fake a gitlink.
4. Link the project page to its repository. Review `_config.yml` and exclude
   working files from publication unless their publication is intentional.
5. Verify the declared URL, a single path entry, and the intended checkout
   revision with `git submodule status -- projects/<slug>/repository`.
   Review the staged gitlink and `.gitmodules` changes for a new registration.
   Check the project page and publication output.
6. Run `python scripts/check_repos.py` in the umbrella. Classify newly discovered
   repositories using the [registry rules](../AGENTS.md#repository-classification).
   Repeat until coverage is complete, including any new nested declarations.
   Follow the
   [checkpoint procedure](how_to_commit_and_push_changes.md) before committing.
