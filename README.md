# ghw-challenge-tracker
A tiny Python CLI that tracks my MLH Global Hack Week: Open Source Week challenge progress. It reads `challenges.json` (title, url, status per challenge) and prints a Markdown progress table, with `--keyword` to filter and `--json` for JSON output. Built with help from GitHub Copilot (free through the GitHub Student Developer Pack).
Run: `python3 ghw_challenge_tracker.py` (add `--keyword <word>` or `--json` as needed). Tests: `python3 -m unittest test_ghw_challenge_tracker.py`.
