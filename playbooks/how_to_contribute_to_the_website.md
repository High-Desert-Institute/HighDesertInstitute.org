# Contribute to the HDI website

## Find the source

Check [who maintains the affected section](../README.md#governance-and-scope-of-work).
For a correction, keep the evidence with the proposed change. For a new idea,
make its exploratory status clear and preserve the original author's intent.

Search for a distinctive phrase from the page. If the text appears in a list,
inspect the list's Liquid template to find the field it displays.

| Where the change should appear | What to edit |
| --- | --- |
| Project description in the [project list](../projects/index.md) | The project's own `summary`. For new pages follow [add a project](add_project.md). |
| Project membership on a [guild page](../_layouts/guild.html) | Match the project's `guilds` values to the guild's `guild_id`. |
| A section that needs its own page | Follow [add a project subpage](add_project_subpage.md) and preserve incoming links. |
| [Blog listing](../blog/index.md) | Follow an existing post's layout and check its title and date. The list sorts by date. |
| Tool or lore entry | Follow the [Tools convention](../README.md#editing-the-website) or [lore procedure](add_lore.md). |

## Edit and check

1. Edit the smallest relevant source. Preserve existing URLs and front matter
   unless changing them is part of the request. Check the [front matter examples](../README.md#guilds-and-projects).
2. For a local edit, inspect `git diff --check` and the affected diff. On GitHub,
   review the proposed patch. Check image paths, alternative text and links.
3. Preview the detail page and each affected listing in Jekyll when available.
   Follow the listing link back to its destination. GitHub's Markdown preview
   does not evaluate Liquid. Say which rendered pages remain unverified.
4. Summarize the change and checks for reviewers. For Git operations follow
   the [checkpoint procedure](how_to_commit_and_push_changes.md).
