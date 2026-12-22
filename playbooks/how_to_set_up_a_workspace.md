# Set up an HDI workspace

Use this guide to get missing repositories at the revisions recorded by their
parents. For newer upstream revisions, use [repository maintenance](how_to_update_working_repositories.md).

## Choose what to download

Start with the [plain clone](../README.md#getting-started) and [HDI orientation](../AGENTS.md#where-to-look).
Use the user's goal to choose scope. Ask only when the choice materially affects
the work, such as downloading a large optional archive.

| Goal | Selection |
| --- | --- |
| Explore the organization, edit a page or collect links | The plain clone is enough. |
| Use Agentic Pipelines guidance | Initialize only `agentic-pipelines`. |
| Work on a project or guild | Find the project pages by slug or by matching `guilds` to `guild_id`. Check actual paths, including tools outside the usual `repository/` layout. |
| Work across HDI | Follow HDI and confirmed affiliated project links at each level. Skip optional material unless requested. |
| Develop with specific dependencies | Include the requested libraries or those required by the selected task. A single library can be selected by path. |
| Obtain everything | Include third-party dependencies at every level after reviewing the sources. Report optional paths skipped by Git. |

## Inspect each parent

Run these commands from the repository containing the submodule. If there is
no `.gitmodules`, check for unmatched gitlinks before treating it as a leaf.

```sh
git status -sb
git config -f .gitmodules --get-regexp '^submodule\..*\.(path|url|update)$'
git ls-files --stage
git submodule status
```

Match each declared path to a mode `160000` index entry. Check for staged pin
changes or edited declarations before relying on them. Review the actual URL,
including relative URLs and local overrides, before contacting a remote.
Flag inconsistent or unexpected sources for review.

Consult the [repository registry](../repos.yaml) for affiliation. A
repository can appear there without being a submodule. Check each placement's
purpose separately. For missing entries follow the
[classification rules](../AGENTS.md#repository-classification) and run
`python scripts/check_repos.py` from the umbrella before and after corrections.
The GitHub owner
`High-Desert-Institute` identifies HDI ownership. A personally hosted project
can be affiliated when the project page or team confirms that relationship.
Never include a whole personal account by association. A Markdown link alone
doesn't establish a checkout requirement.

For example, the Artificers use `projects/tools/vibe-modeling` as a project,
while `projects/tools/vibe-cutting/third_party/vibe-modeling` is a dependency.
Treat framework tooling, research references, experiments and archives as
separate choices even when HDI owns them. Respect `update = none`. Report
ambiguous placements and uninspected descendants instead of guessing.

## Initialize missing paths one level at a time

A leading minus in `git submodule status` marks a missing initialization.
Preserve existing checkouts, including those marked with a plus for a different
revision. Resolve conflicts marked `U` before proceeding on that path.

For example, to prepare Meshtastic-LLM, run from the umbrella root

```sh
git -c submodule.recurse=false -c fetch.recurseSubmodules=false submodule update --init -- projects/meshtastic-llm/repository
```

Read the child's guidance and repeat the inspection there. If the work also
needs the Python library, run from the umbrella root

```sh
git -C projects/meshtastic-llm/repository -c submodule.recurse=false -c fetch.recurseSubmodules=false submodule update --init -- submodules/meshtastic
```

Repeat for each selected path. Stop on a repeated ancestor or unexpected
destination. On failure, inspect local state before retrying. Never force
checkout over existing files.

Verify each selected child with `git submodule status -- <path>` in its parent
and `git -C <path> status -sb`. Report what was initialized, what was already
present, any revision differences and what remains skipped or inaccessible.
