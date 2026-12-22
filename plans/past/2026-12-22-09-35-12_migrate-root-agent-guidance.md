---
plan_id: 2026-12-22-09-35-12_migrate-root-agent-guidance
title: Migrate HDI root guidance to Agentic Pipelines
summary: Establish host governance and website orientation, consolidate procedures and switch the root framework.
status: past
created_at: 2026-12-22-09-35-12
---

# HDI root framework and guidance

Key: `[ ]` pending task, `[x]` completed task, `[?]` needs validation, `[-]` closed task

The user approved the root-only portion of the broader modernization proposal. Leave scripts, project checkouts, publication configuration and the separate Biblioteca Noetica plan alone. No commit or push requested.

- [x] 1. Verify the remote pin, inventory guidance and capture the baseline.
- [x] 2. Add the verified framework mount.
- [x] 3. Establish the host principles, orientation, task routes and four runtime shims.
- [x] 4. Revise README and local website and Git procedures. Consolidate inherited materials.
- [x] 5. Verify replacement routes and remove only the old root mount.
- [x] 6. Check plain and initialized checkouts, plan indexes, diffs and unchanged constituent pins.

## Baseline and recovery

Root 8c77b8d had no staged changes. Preserve pre-existing edits to _layouts/project.html and projects/tools/index.md and the future tooling proposal. The old agents path was empty and uninitialized at a264b984c127673a557aa8acf183dbbea8bdb3d6. GitHub advertised ba69eeb99ee8333d4a1ad349dd598b7d9d8b2b54 for the new framework. Recover the old root gitlink, .gitmodules and affected guidance together from the baseline if needed, preserving unrelated changes.

## Disposition and checks

- Kept the four website playbooks and consolidated Git and journal safeguards into the checkpoint playbook. Retained the host plan index utility.
- Routed planning, templates, framework installation and updates upstream. Folded evidence-first debugging, review, wrapper checks, approval boundaries and playbook selection into root guidance. Removed inherited reference copies and retired the legacy migration, assimilation, roadmap conversion, kanban, downtime and daily startup workflows.
- Kept the website as the source for orientation. Root guidance now covers internal use and external adaptation without installing a runtime.
- Verified all relative links and anchors in plain root guidance and local procedures in a disposable checkout. Initialized only the new mount from a local mirror of the verified public commit and checked upstream routes. Other gitlinks stayed unchanged. No site build was run.
- The separate upstream staged source check fails on the mount swap. The checker exempts Markdown and paths currently recorded as gitlinks. Both .gitmodules and the removed agents path fall outside that test, triggering a requirement for source-governance.yaml. No host software policy, framework patch or bypass was introduced. Resolve this before relying on the upstream gate for this migration.
