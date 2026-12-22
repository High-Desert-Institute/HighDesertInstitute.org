# Save an HDI checkpoint

Use this procedure for website, governance and journal changes alike.

1. Run `git status -sb`, `git diff` and `git diff --cached`. Identify changes
   belonging to this task. Leave unrelated and unrequested untracked files alone.
   If a submodule pointer moved, verify its destination and the intent to record it.
2. Check affected documentation, links and behavior. For plan changes run
   `python scripts/regenerate_plan_indexes.py --check` and resolve stale indexes.
3. Summarize changes, verification, remaining uncertainties and applicable plan
   items. Propose a concise commit message. Offer to append a material checkpoint
   to `journal/YYYY-MM-DD.md` after the summary. Use local time and preserve
   existing entries. Add only approved journal material. Copy user intentions and
   reflections verbatim or leave them blank.
4. Confirm authorization for the commit and separately for any push. Journal
   entries follow the same rule. Never infer branch creation permission.
5. Stage only agreed paths or hunks. Review `git diff --cached --stat`,
   `git diff --cached --check` and the staged patch. If unrelated changes are
   staged, preserve them and resolve scope before committing. Never use a blanket
   rollup for this workflow.
6. Run `python scripts/check_repos.py --staged` before every umbrella commit.
   Resolve [classification errors](../AGENTS.md#repository-classification),
   review any registry edits with the intended scope and rerun after staging.
   Require exit 0. Report incomplete checks and retry when access returns.
7. Commit the approved scope and verify `git log -1 --oneline` and `git status -sb`.
   If a push was approved, check the branch and destination before pushing.
   Verify the remote result. Report any failure and remaining local work.
