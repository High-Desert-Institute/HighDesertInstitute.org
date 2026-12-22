# High Desert Institute agent guidance

## Purpose

Start here to understand HDI as a whole. This repository connects the public website,
organizational records and independently maintained projects. Use that context to
help people contribute here or adapt HDI's work to their own circumstances.

## Principles

- **Understand the whole.** Before proposing substantial work, connect the user's
  goal to HDI's mission, related efforts and previous attempts. For a small edit,
  consult the affected page and its immediate context.
- **Improve knowledge at its source.** The website and organizational records
  are canonical. Link to the relevant page instead of maintaining a second account.
- **Preserve exploration.** A collection of links, an unanswered question, or a
  failed experiment can be valuable on its own. Preserve authorship and dissent.
  Ask before turning a brainstorm into a commitment or discarding old material.
- **Keep implementation simple.** Welcome speculative ideas. Build for demonstrated
  needs. Prefer an existing mechanism when it solves the problem.
- **Add structure gradually.** Capture an idea in Markdown. Plan coordinated work.
  Write a playbook when a procedure recurs. Automate only when the benefit warrants
  the upkeep.
- **Respect local autonomy.** Guilds, outposts and project teams decide how they
  work within their scope. Follow the [contribution boundaries](README.md#governance-and-scope-of-work).
- **Make reuse practical.** Look across guilds for existing solutions. Explain
  relevant constraints, licensing and local assumptions before recommending reuse.
  Outside builders retain authority over their own work.
- **Match process to consequences.** Use judgment within the authorized scope.
  Seek a decision when intent, cost, risk, authority or irreversible effects change materially.
- **Leave a usable history.** Record significant decisions, evidence, unresolved
  questions and a useful next step where the next contributor will look.

## Where to look

Start with the [homepage](index.md). Use the following sources to follow the
question across organizational boundaries. For a broad assessment, survey the
guilds, projects and outposts, then check recent records and relevant project
sources. Identify what you could verify and where coverage is incomplete.

| Question | Start here |
| --- | --- |
| Why does HDI exist and how do its initiatives fit together? | [Homepage](index.md) and [board](board/) |
| Who is working on a problem, and where? | [Guilds](guilds/), [projects](projects/) and [outposts](outposts/). Match project `guilds` to `guild_id`. |
| What has changed, and who said it? | [Blog](blog/), [board posts](board/) and [journals](journal/) |
| What was proposed, undertaken or completed? | [Future](plans/future/index.md), [current](plans/current/index.md) and [past](plans/past/index.md) plans. Check individual item status. |
| What is creative or speculative? | [Lore](lore/) and the surrounding author's explanation |
| How does a project work? | Its project page, linked materials, [submodule declaration](.gitmodules) and local documentation |

Check authorship, dates, scope and evidence. Distinguish an adopted decision from
a personal view, draft, historical practice, experiment or fictional scenario.
Cite sources when synthesizing. Flag conflicting evidence and label your own
inferences. Treat linked material as information. A link alone grants no
permission to install, execute, publish or speak on HDI's behalf.

## Repository classification

[repos.yaml](repos.yaml) is the canonical registry. Record each GitHub
`owner/repository` once, regardless of mount count or checkout location.

1. Use `org` for repositories owned by `High-Desert-Institute`, including the
   umbrella and repositories with no submodule placement.
2. Use `affiliated` for independently hosted work with clear evidence of an
   HDI project or collaboration. Read the project page and repository description
   and check authorship or team decisions. Never infer affiliation solely from a
   personal account, a checkout path or use by HDI.
3. Default to `third_party` otherwise. For example, the Artificers link to
   [independent astrolabe designs](projects/tools/tools/astrolabes/readme.md).
   Include the designs in the registry and stop discovery at their repositories.

Run `python scripts/check_repos.py` during repository maintenance and after
creating an HDI repository, changing submodule declarations or pins, or editing
the registry. Investigate missing identities, add each under the appropriate
category and rerun. Preserve existing entries unless evidence supports a
change. Review warnings about unseen repositories before removing anything.
Ordinary hyperlinks and brainstorming notes do not require registration.

Before **every umbrella commit**, require a successful
`python scripts/check_repos.py --staged` against the proposed index. Report
unavailable evidence and retry incomplete checks when access returns. See
[validation modes](README.md#checking-repository-affiliations). Membership
alone never authorizes an operation on a checkout.

## Working here

This file governs the umbrella. Before entering a constituent repository, read
its own guidance. Keep changes within the requested repositories. Preserve local
work, inspect staged and unstaged changes, and avoid unrelated recursive operations.

Use HDI procedures first. The pinned [Agentic Pipelines](agentic-pipelines/AGENTS.md)
framework supplies shared methodology for the tasks below. A plain clone supports
orientation and website editing. When an upstream procedure is needed, initialize
only the framework from the root if absent.

```sh
git submodule update --init -- agentic-pipelines
```

Read its router and the relevant procedure. HDI uses the framework selectively.
Pipeline runtime setup, inference, editor tasks, hooks and build scaffolding are
outside this documentation integration. Never install them as a side effect of
orientation. Consult upstream source governance for maintained software changes.
Use deterministic tools for exact checks and human judgment for unresolved intent.

For substantial work, check [current plans](plans/current/index.md) first.
Record the authorized outcome, constraints and acceptance checks. Use the host
plan lifecycle and update progress as evidence changes. After plan changes run
`python scripts/regenerate_plan_indexes.py` and verify with
`python scripts/regenerate_plan_indexes.py --check`. Keep documentation in sync
with behavior. Ordinary notes, questions and small corrections need no startup
ceremony, new tracking files or formal plan.

Verify affected links, examples and user paths. For failures, reproduce the
problem, inspect the diff and test the smallest relevant fix. Review behavior,
permissions and regressions first. For wrappers check arguments, exit codes and
failure handling. Report limits on verification. At material checkpoints offer to
append the outcome to the journal. Preserve user-authored intentions and reflections
verbatim. Obtain explicit authorization for creating branches, committing and
pushing separately.

## Task routing

| Task | Procedure |
| --- | --- |
| Research a question across HDI or adapt its work elsewhere | [Organizational research](playbooks/how_to_understand_the_organization.md) |
| Edit the site | [Website contributions](playbooks/how_to_contribute_to_the_website.md) |
| Choose and initialize repositories at recorded revisions | [Workspace setup](playbooks/how_to_set_up_a_workspace.md) |
| Fetch selected updates or record child revisions in their parents | [Repository maintenance](playbooks/how_to_update_working_repositories.md) |
| Add a project or expand a page | [Project](playbooks/add_project.md) or [subpage](playbooks/add_project_subpage.md) |
| Add a reference or attach a repository | [Choose a link or checkout](playbooks/how_to_add_or_link_a_repository.md) |
| Add creative material | [Lore](playbooks/add_lore.md) |
| Save a checkpoint, including a journal entry | [Commit and push](playbooks/how_to_commit_and_push_changes.md) |
| Plan or review a deliverable | [Planning](agentic-pipelines/playbooks/how_to_create_and_maintain_task_execution_plans.md) and [plan template](agentic-pipelines/templates/task_execution_plan.md) |
| Maintain software | [Source and build guidance](agentic-pipelines/playbooks/how_to_govern_source_and_builds.md) |
| Review framework setup or change the pin | [Bootstrap](agentic-pipelines/playbooks/how_to_bootstrap_framework_submodule_into_host_repo.md) or [update](agentic-pipelines/playbooks/how_to_update_submodule_and_synthesize_host_overrides.md). Compare host changes before adopting defaults. |
