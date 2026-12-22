# Add or link a repository

Choose by what people need to do. Check the existing page and
[submodule declarations](../.gitmodules) for the same destination first.

After creating an HDI repository or changing a submodule relationship, run
`python scripts/check_repos.py` from the umbrella. Apply the
[classification rules](../AGENTS.md#repository-classification) and rerun after
adding missing entries. A link-only edit does not register a repository.

| Reader or contributor need | Action |
| --- | --- |
| Explore a reference or brainstorm | Add a descriptive Markdown link beside the relevant idea. Explain why it is useful. |
| Find source code from the project listing | Add a named entry under the project's existing `links` mapping. Keep the other entries. |
| Use the repository as the primary project website | Set `link` only when the team wants the title and visit button to take readers there. |
| Work with an already registered checkout | Use [workspace setup](how_to_set_up_a_workspace.md) for the existing path. |
| Share a reproducible checkout at a specific revision | Follow [attach a pinned project repository](add_project_repository_submodule.md). |

## Example

A project with its own homepage can also offer source code in the
[project listing](../projects/index.md). Merge these fields into the project's
existing front matter, substituting the real URLs.

```yaml
link: "https://example.org/"
links:
  Source: "https://github.com/OWNER/REPOSITORY"
```

Use a public URL without credentials. Check the title destination, the named
link and the [project page](../_layouts/project.html) separately. For a link-only
edit, verify the change adds no gitlink or submodule configuration. If a checkout
is needed, verify its publication boundary as part of the submodule procedure.
