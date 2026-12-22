---
plan_id: 2026-12-22-09-07-02_modernize-hdi-governance-and-repository-management
title: Modernize HDI governance and repository management with Agentic Pipelines
summary: Make the website usable as shared organizational context, migrate root agent guidance, and support selective Git work across independent projects.
status: future
created_at: 2026-12-22-09-07-02
---

# Modernize HDI governance and repository management with Agentic Pipelines

Key: `[ ]` pending task, `[x]` completed task, `[?]` needs validation, `[-]` closed task

## Scope update

The contributor and agent guides now route to [setup](../../playbooks/how_to_set_up_a_workspace.md) and [maintenance](../../playbooks/how_to_update_working_repositories.md). These procedures supersede the proposed rollup wrappers. Both legacy scripts were retired. The user deferred new utilities and manifests until a recurring need is demonstrated.

See the [completed root migration](../past/2026-12-22-09-35-12_migrate-root-agent-guidance.md) for the authoritative disposition of the framework swap, host policy and inherited guidance. The original breakdown below is retained as proposal history. Do not repeat completed work. Reassess outstanding repository management, publication and software tooling separately before promotion. No further implementation is authorized by this proposal.

## Outcome and scope

Anyone starting at the umbrella should be able to understand why HDI exists, find related work across guilds, adapt it elsewhere, and prepare just the repositories they need. A plain clone must support orientation and website contributions. A project consisting of a page of ideas is a complete participant.

This proposal covers the umbrella only. Preserve project autonomy, existing content, local changes, active plans, journals and history. No child framework migrations, mass pulls, branch creation, publishing, unrequested commits or pushes. No duplicate context document, maintained project catalog, compulsory project schema, inference service, or new tracking system. Use the existing website and Git metadata directly.

The sections below are proposed implementation checkpoints. Approval covers the listed work within the agreed scope. Record progress here, raise material scope changes for review, and use the applicable checkpoint rules for journal and Git actions.

Work in section order with two exceptions. Complete the source and bootstrap checks in section 7 alongside the software changes in section 6. Finish items 2.6 and 2.7 after the new guidance and tooling are verified.

## 1. Establish a reversible baseline

- [ ] 1.1 Promote this plan to `plans/current/`, set its status, and regenerate plan indexes. Preserve the unrelated Biblioteca Noetica plan.
- [ ] 1.2 Record root revision, staged and unstaged paths, untracked files, initialized paths, child revisions, branches and dirty state. Protect the existing edits to `_layouts/project.html` and `projects/tools/index.md`.
- [ ] 1.3 Compare the pinned legacy framework at `cjtrowbridge/agents@a264b984` with the proposed `cjtrowbridge/agentic-pipelines@ba69eeb99ee8333d4a1ad349dd598b7d9d8b2b54` from the local sibling checkout. Verify the proposed pin is obtainable from its public remote before relying on it. Review upstream bootstrap, host overrides, source checks and planning requirements at that exact revision.
- [ ] 1.4 Inventory live references to the old mount, RULES.md, recursive setup and rollup behavior. Record which host files have custom changes. Preserve historical quotations and dated records.
- [ ] 1.5 Capture the current site build command, publishing configuration, visible routes and representative page output. Identify any existing build limitations before attributing regressions to this migration.

## 2. Replace the root framework without breaking fresh clones

- [ ] 2.1 Add the pinned `agentic-pipelines/` gitlink and HTTPS URL in `.gitmodules`. Initialize only that path. Keep the old pointer available through validation of its replacement.
- [ ] 2.2 Make root `AGENTS.md` self-contained for orientation and the authority for HDI conventions. Route framework work to `agentic-pipelines/AGENTS.md` and the smallest relevant upstream playbook. List host overrides explicitly. Respect project instructions when entering a child repository. Never treat arbitrary references or vendored instructions as umbrella policy.
- [ ] 2.3 Replace the broken root RULES.md lookup in `CLAUDE.md`, `CODEX.md`, `GEMINI.md` and `OPENCODE.md` with short links to root AGENTS.md. Give the exact recovery command `git submodule update --init -- agentic-pipelines` for tasks requiring the framework. No circular prerequisite.
- [ ] 2.4 Review upstream host scaffolding against HDI's real operations. Adopt planning and maintained-source checks. Record an explicit HDI scope decision for upstream pipeline definitions, prompts, sample API configuration and runtime assets. Defer inference-specific scaffolding until a real inference workflow exists. Do not claim full upstream runtime conformance for this subset.
- [ ] 2.5 Compare `scripts/regenerate_plan_indexes.py` with the upstream equivalent using temporary copies of existing plans. Preserve current metadata, ordering and paths. Prefer a single implementation, retaining the host command when needed for a framework-free checkout.
- [ ] 2.6 Defer this item until sections 3, 4 and 7 pass their checks. Then retire the old root gitlink and its .gitmodules entry. Check for local work first. Never force removal or delete cached Git history. Leave nested `agents/` mounts untouched.
- [ ] 2.7 Verify a plain checkout and a framework-enabled checkout can both find HDI guidance. Verify every runtime shim resolves. Confirm framework work uses the pinned dependency and never edits it.

## 3. Explain the organization through its existing materials

- [ ] 3.1 Rewrite the introduction and navigation in `README.md` for contributors, researchers and outside builders. Retain useful Jekyll, GitHub Desktop, consensus, factual correction, board, guild and outpost guidance. Scope website directory conventions to published pages.
- [ ] 3.2 Add a short orientation section and routing table to `AGENTS.md`. Link to the existing sources below. Let README link to this guidance where useful. Avoid copying project descriptions into policy.
- [ ] 3.3 Direct agents to understand the mission and cross-project connections before proposing substantive work. Follow relevant links to primary sources, check dates and scope, cite the evidence, and disclose gaps. For a small edit, use the context already available. A request for broad understanding merits a broader survey.
- [ ] 3.4 Distinguish adopted decisions, individual views, active work, proposals, research, brainstorms, experiments, history, external references and fiction. Preserve disagreements and uncertainty. A note or link implies no task, dependency, endorsement or permission to reorganize.
- [ ] 3.5 Explain internal contribution and external adaptation. Look for reuse, previous attempts, limitations, local assumptions and opportunities to collaborate. Respect the outside project's authority and applicable licensing. HDI context confers no authority to speak for the organization.
- [ ] 3.6 Make informal contributions welcome. No required folders, software environment or formal plan just to collect links or propose an idea. Introduce repeatable procedures when useful and plan substantial deliverables with scope, authorization, acceptance evidence and a stopping point.
- [ ] 3.7 Preserve local autonomy and operational history. Record material decisions, unresolved questions and useful handoffs. Remove automatic daily kickoff, mandatory board creation and repeated approvals for routine steps within authorized work from the proposed host rules. Keep permission boundaries for publication, destructive operations, branches, commits and pushes explicit.

| Existing source | What to look for |
| --- | --- |
| `index.md` | Mission, strategy and how major initiatives fit together |
| `board/`, `blog/` | Leadership, authored positions, announcements and changes over time |
| `guilds/`, `projects/`, `outposts/` | Expertise, initiatives, relationships and local circumstances |
| `lore/` | Cultural and speculative material in its own context |
| `journal/`, `plans/{future,current,past}/` | Operational history, intentions, decisions, open questions and completion evidence |
| Project pages, linked repositories and their own guidance | Research, implementation, experiments and local decisions |

## 4. Consolidate procedures and protect publication boundaries

- [ ] 4.1 Review all existing `playbooks/*.md`, `templates/*.md` and `references/*.md`. Record keep, revise, delegate or retire decisions in this plan. Compare content before removing duplicates. Keep useful local instructions without an upstream equivalent.
- [ ] 4.2 Keep `add_lore.md`, `add_project.md` and `add_project_subpage.md` aligned with existing website discovery. Make repository linkage optional. Revise `add_project_repository_submodule.md` to distinguish hyperlinks from gitlinks, use selective initialization, and check publication exclusions.
- [ ] 4.3 Replace legacy migration and bootstrap routes with the new framework update procedure. Compare pins, summarize host impacts, review conflicts before merging, and rerun relevant checks. Retain HDI-specific commit and review safeguards. Remove obsolete recurring startup instructions from active routing. Check all remaining links.
- [ ] 4.4 Add `playbooks/how_to_set_up_a_workspace.md` for first use. Explain website-only, organization, guild, project, custom paths, opt-in dependencies and full checkout. Infer scope from the request and ask only when consequential choices remain unclear.
- [ ] 4.5 Add `playbooks/how_to_update_working_repositories.md` for existing work. Explain status, missing checkouts, pinned versus upstream revisions, selective updates, conflicts, bottom-up pointer review, and recovery. Link both guides from README and AGENTS. Retire blanket recursive setup advice as the default.
- [ ] 4.6 Review `_config.yml` and the actual Jekyll output. Exclude framework files, linked worktrees, internal tooling and generated operational files from unintended publication while retaining intentionally published pages, assets and history. Check existing links before changing exclusions. GitHub visibility and website inclusion are separate concerns.
- [ ] 4.7 Update `.gitignore` for machine-local state and private settings actually used. Verify ignored files are absent from staged changes and site output. Preserve existing tracked content.

## 5. Define selection rules once

Use the following contract in the guides, implementation and tests. A module's identity comes from the resolved remote. Its purpose comes from its placement in a particular parent. Scope limits which relationships an operation can follow.

| Case | Proposed behavior |
| --- | --- |
| HDI-owned constituent project | Include in organization operations |
| Affiliated project at a recognized parent and path | Include only at that placement |
| Framework and shared tooling | Separate infrastructure selection, with minimal framework initialization when needed |
| Dependencies, references, archives and experiments | Show and leave available for explicit selection, regardless of owner |
| Unclear placement or unknown owner | Report why it was skipped and allow explicit selection |
| Ordinary URL in Markdown | Leave as a link |

- [ ] 5.1 Read committed gitlinks and .gitmodules at each selected revision. Flag mismatches and local overrides. Normalize HTTPS, SSH, SCP-style and relative URLs against the parent remote. Match the exact GitHub host and owner. Check existing origins before contacting a different remote.
- [ ] 5.2 Use a small host exceptions file such as `scripts/repo_overrides.json` only for non-inferable cases. Key entries by parent identity, child path and expected repository identity. Avoid a second inventory. Let explicit exclusions and optional roles take precedence over owner defaults.
- [ ] 5.3 Review the proposed six affiliated placements before enabling them. They are the All-Seeing-Eye and DIY-Weather-Satellite-Uplink project repositories, the two vibe tools and both astrolabes. Never allowlist an entire personal account. The nested `vibe-cutting/third_party/vibe-modeling` stays optional.
- [ ] 5.4 Respect `update = none` and report any explicit opt-in required, including the optional forecast archive when present. Never silently override local Git policy. Stop at excluded parents and label unexplored descendants. Detect cycles by ancestry while preserving legitimate repeated placements.
- [ ] 5.5 Resolve guild membership from existing project front matter, including multiple guilds and pages with no checkout. Support nonstandard tool locations. Do not infer a dependency from an ordinary link. Report missing or ambiguous metadata.

## 6. Implement the smallest useful cross-platform tools

- [ ] 6.1 Add `scripts/repos.py` using Git and Python. Separate helpers under `scripts/` only where justified. Document dependencies, supported versions and behavior in `scripts/README.md`. Prefer existing parsers for YAML. Basic mapping must work without a model, initialized framework or network.
- [ ] 6.2 Implement `map` and `status` first. Show path, owner, role, selection reason, pin, checkout, dirty state, branch or detached HEAD, and known upstream comparison. Distinguish cached data from fresh remote information. Report uninspected levels truthfully.
- [ ] 6.3 Implement shared selection and dry-run handling. Require explicit scope for mutations. Intersect scope and role filters. Explicitly selected paths can include individual external repositories. Keep nested dependencies opt-in. Reject invalid paths, ambiguous selectors and combinations that would broaden scope.
- [ ] 6.4 Implement `init` by initializing missing approved paths one level at a time at parent pins. Disable implicit Git recursion. Inspect each selected child before descending. Preserve existing checkouts even when ahead of their pins. Repeated calls must be safe.
- [ ] 6.5 Implement `update` for already initialized selected checkouts. Fetch only selected origins without recursion. Use configured tracking information or the declared submodule branch and verified remote default. Advance only clean, unambiguous fast-forwards. Keep detached checkouts detached and preserve local branches. Skip and report dirty, ahead, divergent, inaccessible, ambiguous or missing checkouts. Never reset, stash, merge divergent history or silently initialize.
- [ ] 6.6 Re-evaluate child declarations after parent movement. Report changed URLs, new optional children, removed paths and pointer drift. Leave removed working trees intact. Treat the umbrella's own branch update as a separate explicit action.
- [ ] 6.7 Implement `rollup` as a bottom-up pointer preview. Stage only specifically selected gitlinks with explicit `--stage`. Block unrelated staged work, dirty child content and unverified unpublished revisions. Require child commits before recording their parents. No blanket staging, automatic commit or push.
- [ ] 6.8 Replace `rollup.sh` and `rollup.bat` with thin wrappers forwarding arguments and exit codes. With no arguments show help or a preview. Document the change from the previous update-and-commit behavior.
- [ ] 6.9 Add clear per-path results and summary totals. Return failure for failed or blocked requested operations. Treat intentional exclusions separately. Dry runs must leave worktrees, Git configuration, refs, index and checkout state untouched. Explain when a later fetch or clone is required to complete discovery.

### Proposed command examples

```sh
python scripts/repos.py map
python scripts/repos.py status --initialized
python scripts/repos.py init --org --dry-run
python scripts/repos.py init --guild lorekeepers
python scripts/repos.py init --project meshtastic-llm --dependencies
python scripts/repos.py init --path projects/tools/vibe-cutting/third_party/boxes
python scripts/repos.py init --infrastructure
python scripts/repos.py init --all --dry-run
python scripts/repos.py update --org --dry-run
python scripts/repos.py update --project librarian
python scripts/repos.py update --initialized --dry-run
python scripts/repos.py rollup --org --dry-run
python scripts/repos.py rollup --project librarian --stage
```

`--org` includes recognized affiliates. `--initialized` explicitly selects existing checkouts including external ones. `--all` requests all categories subject to Git safeguards. A development setup combines a selected project with requested dependencies. A minimal website setup requires no submodule command.

## 7. Apply framework safeguards to maintained software

- [ ] 7.1 Inventory actual source roots, scripts, tests, launchers and existing build commands. Review `source-governance.yaml`, directory inventories, root launcher contracts, source headers and counted line limits against the pinned framework. Address actual violations without blanket exclusions or changes inside submodules. Raise any broad unrelated retrofit for review.
- [ ] 7.2 Provide host `scripts/bootstrap.py` dispatching to proposed `scripts/bootstrap-v1.py` for tooling setup. Support read-only `--check`, idempotent authorized repair, a preserved-hook installation and scoped prerequisites. Keep repository selection separate from environment setup. Do not install global software or configure credentials.
- [ ] 7.3 Map real interactive software actions to `.vscode/tasks.json`, `.vscode/launch.json` and required native wrappers where applicable. Select a read-only default action. Run the failing source check before maintained software builds and staged commits. Do not invent a build, hosted workflow or inference job.
- [ ] 7.4 Verify check-only behavior, missing prerequisites, repair twice, interruptions, existing hooks and failure propagation. Document any platform coverage gaps.

## 8. Acceptance, recovery and handoff

- [ ] 8.1 Test a fresh plain clone. An agent should be able to explain HDI's mission, trace an off-grid library idea across guilds, distinguish speculative material from an adopted decision, and cite existing pages without acquiring a single dependency.
- [ ] 8.2 Test a contributor adding a link and an outside builder adapting a project. Confirm guidance requires neither a new catalog nor project restructuring. Test a framework task using only the selected mount.
- [ ] 8.3 Add local disposable Git fixtures under `tests/` for nested projects, affiliations, repeated placements, optional archives, relative URLs, cycles, changed origins, unknown owners, unavailable remotes and multi-guild pages. Assert excluded remotes receive no Git traffic.
- [ ] 8.4 Exercise missing, detached, dirty, ahead, diverged and clean tracking checkouts. Verify repeat init, fast-forward updates, dry-run immutability, partial failure reporting and staged pointer boundaries. Test both wrappers on supported platforms where available.
- [ ] 8.5 Compare real-tree read-only output to the baseline and manually inspect exceptions. At the reviewed umbrella pin there are eight direct HDI projects and six proposed affiliates. After the swap expect one root framework mount. Treat counts as regression evidence rather than hard-coded policy.
- [ ] 8.6 Compare representative website output with and without initialized repositories. Verify intended guild discovery, project links, board, blog, lore and assets. Confirm excluded project source and framework artifacts stay out of the published site.
- [ ] 8.7 Verify source checks, bootstrap, documentation links, active routing, plan indexes, status and scoped diffs. Report untested conditions. Do not use a live organization-wide pull to test the tool.
- [ ] 8.8 At each approved checkpoint record evidence and the next action. Review journal updates in `journal/YYYY-MM-DD.md` and commit scope under the applicable rules. Archive this plan in `plans/past/` and refresh indexes when complete.

### Recovery

Keep the old pin, routes and site baseline in the checkpoint record. If cutover fails, restore only the migration-owned mount and guidance changes together from that baseline after review. Preserve local child data. For interrupted repository operations report each before/after revision, re-inspect status and resume only incomplete authorized paths. Never use a global reset or recursive clean as recovery.
