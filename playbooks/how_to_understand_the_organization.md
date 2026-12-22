# Research a question across HDI

Use this when a decision depends on several initiatives or someone wants to
adapt HDI's work elsewhere. Start with the [source map](../AGENTS.md#where-to-look).
A plain clone is enough for the first pass.

1. **Define the question.** Identify the intended audience, decision and local
   constraints. For a general introduction, trace how each major area of work
   supports the mission and where the areas intersect.
2. **Follow relationships.** Start from the most relevant page. Follow its
   links, match its guild identifiers and search for the project name in
   other sections. Read the source pages behind generated listings.
3. **Check the evidence.** Compare the stated goal with dated reports, decisions
   and implementation records. Check the relevant revision before reporting a
   feature as working. If implementation details matter, use
   [selective setup](how_to_set_up_a_workspace.md) and read local guidance.
4. **Answer with sources.** Explain what connects the efforts, what has been
   demonstrated and what remains uncertain. For outside use, identify local
   assumptions to revisit, license terms to check and a practical first test.
   Leave the findings in the response unless a documentation change was requested.

## Worked example

Could a community with intermittent connectivity run an offline library?
Start with [The Library](../projects/library/index.md) for the intended
collection and hardware. Compare [Librarian](../projects/librarian/index.md)
for retrieval with [LocalNet](../projects/localnet/index.md) for local services.
Follow the [Pathfinders](../guilds/pathfinders/index.md) for communications work.

To find related accounts from the umbrella root, try

```sh
git grep -in -e 'Librarian' -e 'LocalNet' -- projects guilds blog journal
```

Separate access to a local collection from synchronization between sites.
Success on one question leaves the other open. A useful first test is to
disconnect the internet and try retrieving a known document over local Wi-Fi.
