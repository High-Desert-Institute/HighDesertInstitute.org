# Playbook: Add Project

This playbook describes the procedure for adding a new project to the High Desert Institute website.

## Inputs required

- `project_name`: The display name of the project.
- `project_slug`: A URL-friendly version of the name (kebab-case).
- `guilds`: A list of guild slugs associated with this project.
  - **Why:** Use the participating guilds’ existing identifiers.  This link directs contributors to the groups that can help them get involved.
  - **Effect:** The project will automatically appear on the associated Guild's page under "Current Projects", and the Guild will be listed on the Project's page. This creates a bidirectional link that helps users navigate between projects and the communities that support them.
- `summary`: A brief summary of the project.
- `description`: A longer description of the project (optional, defaults to summary).
- `link`: An external link to the project repository or homepage (optional).

## Steps

1.  **Check for Existing Content**
    Search the workspace for the project name.
    - If a folder in `projects/` exists, stop and advise the user.
    - If a page exists elsewhere (e.g., in the root or a guild folder), you may need to migrate its content to the new project page and set up a redirect or delete the old page.

2.  **Create Directory**
    Create the directory: `projects/<project_slug>/`

3.  **Create Project File**
    Create the file `projects/<project_slug>/index.md` with the following content. Ensure frontmatter is valid YAML.

    ```markdown
    ---
    layout: project
    title: "<project_name>"
    slug: <project_slug>
    guilds:
      - <guild_slug>
      # Add more guilds as needed
    link: "<link>" # Optional
    summary: >-
      <summary>
    ---

    <optional additional details>
    ```

4. **Verify the page and guild links**
   - Check each guild page uses the `guild` layout and a matching `guild_id`.
   - Check the project appears in the project listing and on each relevant guild page.
   - Preserve original guild material. Coordinate any move with the authors and
     leave a link to the new location.
   - A page can start with a summary and links. Only follow the
     [submodule procedure](add_project_repository_submodule.md) when a pinned
     working copy is wanted.
