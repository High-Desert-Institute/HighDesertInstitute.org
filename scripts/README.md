# Umbrella maintenance

Run from the repository root. The [registry guide](../README.md#checking-repository-affiliations)
covers prerequisites and exit codes. Run tests with `python -B -m unittest discover -s tests`.

- `check_repos.py`: Read Git and GitHub metadata and report missing or conflicting classifications.
- `regenerate_plan_indexes.py`: Validate plan metadata and regenerate the indexes, or verify them with `--check`.
