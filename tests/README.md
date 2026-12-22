# Registry tests

Run `python -B -m unittest discover -s tests` from the umbrella root with Git and PyYAML.
Tests use disposable Git indexes and simulated GitHub responses.

- `test_check_repos.py`: Verify registry validation, discovery boundaries, staged data and incomplete results.
