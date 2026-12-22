# High Desert Institute

This repository brings together the [public website](https://highdesertinstitute.org),
organizational records and links to independently maintained projects. You can
use it to contribute to HDI or find ideas to adapt elsewhere.

## Understanding the organization

Start with [what we do](index.md). Browse [guilds](guilds/), [projects](projects/)
and [outposts](outposts/) to find people and initiatives working on a particular
need. The [orientation guide](AGENTS.md#where-to-look) shows where to find
board posts, research, history, creative work and current plans.
For a question that spans projects, follow the
[research playbook](playbooks/how_to_understand_the_organization.md).

## Repository structure

- Website pages generally use `index.md`. Shared presentation lives in
  `_layouts/`, `_includes/` and `assets/`. Jekyll settings live in `_config.yml`.
- A project page can stand alone. Some projects also link a separate working
  repository under `projects/<slug>/repository/`. See [.gitmodules](.gitmodules)
  for actual checkout paths.
- [repos.yaml](repos.yaml) records repository affiliations across the umbrella,
  including nested projects. See [workspace setup](playbooks/how_to_set_up_a_workspace.md)
  to choose which repositories to initialize.
- [Playbooks](playbooks/) describe HDI procedures. [Plans](plans/) and
  [journals](journal/) preserve ongoing work and decisions.

## Getting started

Use [workspace setup](playbooks/how_to_set_up_a_workspace.md) to choose a
project, a guild, the organization or specific dependencies. For existing
checkouts, follow [repository maintenance](playbooks/how_to_update_working_repositories.md)
to fetch upstream changes or record new submodule revisions in parent repositories.

For a page edit, open the Markdown file on GitHub, edit it, preview the change
and submit a pull request. For local work, GitHub Desktop and VS Code are
optional. A plain clone contains the website and organizational records.

```sh
git clone https://github.com/High-Desert-Institute/HighDesertInstitute.org.git
cd HighDesertInstitute.org
```

To work with an existing project, check its page and initialize just the required
path at the recorded revision. For example, to inspect Librarian, run

```sh
git submodule update --init -- projects/librarian/repository
```

Read the project's own instructions before selecting nested dependencies. Use
`git submodule status` to inspect direct checkouts. A leading minus indicates
an uninitialized path. A plus indicates a different revision from the index.
Check local changes before switching revisions. A full recursive checkout can
include third-party libraries, archives and unrelated tooling.

## Working with agents

[AGENTS.md](AGENTS.md) is HDI's root guidance. Point an agent there and tell
it your goal. The site itself supplies organizational context. For shared
planning or framework procedures, initialize the pinned framework when needed.

```sh
git submodule update --init -- agentic-pipelines
```

## Contributing

Ideas, questions, research links, unfinished experiments and corrections are
welcome. Improve the existing page or working document closest to the subject.
Give readers enough context to distinguish a proposal from a decision. If an
idea develops into a project, follow the [project playbook](playbooks/add_project.md).
A team member reviews pull requests before publication. Contact CJ in the
DevOps Discord channel if you would like to help review contributions.

## Governance and scope of work

- Coordinate changes to the homepage, global CSS and shared listing pages with
  the board. Keep shared presentation consistent and explain the need for changes.
- Guilds and project teams can choose layouts and content within their sections.
  Discuss changes with collaborators and build consensus before submitting.
- Cyberpony Express Node contributors can edit or add pages within their site's
  directory after coordinating with the other people working on that site.
- Request factual corrections anywhere. Include the evidence and explain the
  discrepancy. Ask in the DevOps Discord channel if uncertain.

## Guilds and projects

Jekyll discovers guilds at `guilds/<slug>/index.md` and projects at
`projects/<slug>/index.md`. The [projects listing](projects/index.md) also checks
for a top-level project `README.md` when the index is absent. Use a stable
`guild_id` and match it in each project's `guilds` list. The
[guild layout](_layouts/guild.html) generates the associated project list.

### Guild front matter

```yaml
---
layout: guild
title: "My Guild"
guild_id: my-guild
blurb: "Short description for the guild listing"
thumbnail: /assets/images/my-guild.jpg
---
```

### Project front matter

```yaml
---
layout: project
title: "My Project"
slug: my-project
guilds:
  - my-guild
summary: "Short description for the project listing"
link: "https://example.org/"
links:
  Repo: "https://github.com/ORG/REPO"
---
```

The guild thumbnail and project links are optional. Use an existing image.
The primary `link` controls the linked project title and visit button.
Named `links` appear in the listing. Check the project and its guild pages
after editing. See the [project subpage procedure](playbooks/add_project_subpage.md)
when splitting an existing page.

## Editing the website

Use the [website contribution playbook](playbooks/how_to_contribute_to_the_website.md)
to find the source page and check where your changes will appear.

Use Markdown with YAML front matter for published pages. Preview headings,
relative links and images. Check shared layouts in a Jekyll preview when available.

For the Artificers' Tools index, copy
[the astrolabes example](projects/tools/tools/astrolabes/readme.md) to
`projects/tools/tools/<slug>/readme.md`. Keep the lowercase filename. Set the
title, date, summary and permalink `/projects/tools/tools/<slug>/`. The Tools
page lists entries newest first and the README body becomes the detail page.
Link any design repository and exclude its checkout in `_config.yml`.

## Adding project repositories

Use [the repository linking guide](playbooks/how_to_add_or_link_a_repository.md)
to choose a reference, project homepage, or pinned working copy.

## Checking repository affiliations

Run from the umbrella root with Git, Python 3.10+ and PyYAML. If needed, install
PyYAML in your Python environment with `python -m pip install PyYAML`.

| Command | Coverage |
| --- | --- |
| `python scripts/check_repos.py` | Working copies of the registry and root declarations, using the index for gitlink revisions |
| `python scripts/check_repos.py --staged` | Registry, declarations and pins recorded in the index for the next umbrella commit |
| `python scripts/check_repos.py --offline` | Local evidence only. Can be combined with `--staged`. |
| `python scripts/check_repos.py --staged --github-cli` | Use an existing authenticated GitHub CLI session for the same scan when anonymous API limits are restrictive. |

The checker reads the public HDI GitHub inventory and walks submodules from
the umbrella through organizational and affiliated repositories. It reads
each parent at the recorded revision, using local Git objects when available
and the public GitHub API otherwise. It counts third-party repositories but
stops before their dependencies. No checkout, file edit or staging is performed.

Exit **0** means the scan passed. **1** means a registry or input error.
**2** means incomplete coverage, including offline runs, API limits or
inaccessible pins. Errors take precedence over gaps. The public inventory
cannot establish coverage of private repositories. Unseen entries trigger a
warning so you can investigate without losing historical affiliations.

Follow the [classification rules](AGENTS.md#repository-classification) to add
missing identities. Rerun after edits and check the staged version before
committing. A local preview cannot certify the public inventory.

## Development tools

After changing a plan, run `python scripts/regenerate_plan_indexes.py`, then
`python scripts/regenerate_plan_indexes.py --check`.

The workspace procedures use Git directly. Updating a checkout and
[committing a pointer change](playbooks/how_to_commit_and_push_changes.md)
are separate decisions.
