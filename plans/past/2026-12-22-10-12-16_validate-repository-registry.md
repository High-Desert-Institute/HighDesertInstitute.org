---
plan_id: 2026-12-22-10-12-16_validate-repository-registry
title: Validate the HDI repository registry
summary: Check classification coverage across GitHub and pinned submodules with explicit offline and incomplete results.
status: past
created_at: 2026-12-22-10-12-16
---

# Validate the HDI repository registry

Key: `[ ]` pending task, `[x]` completed task, `[?]` needs validation, `[-]` closed task

The user approved a read-only checker and governance requirement. Preserve existing Git state, skip external descendants and leave semantic affiliation decisions to contributors. No hooks, automatic registry edits, project updates or source-policy retrofit.

- [x] Validate identities, registry structure, ownership and classification.
- [x] Discover public organization repositories and traverse pinned declarations through HDI and affiliated parents. Distinguish incomplete evidence.
- [x] Update governance, contributor instructions and five repository workflows.
- [x] Verify fixtures, offline behavior, live coverage, staged behavior, documentation links and plan indexes.

The public scan passed with 15 HDI repositories, 34 placements and 31 identities. A temporary index containing repos.yaml also passed with the authenticated GitHub CLI after isolating child object directories. Anonymous API limits surfaced as incomplete. Offline coverage returned 2 and a missing staged registry returned 1. The real Git index was preserved. Ten tests and the framework's Python checks on both new modules passed. The separate full-tree framework check still needs a root source-governance.yaml policy.
