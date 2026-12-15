# Contributing to Fintech Systems Architecture Dictionary

Contributions (new terms, source citations, or translations) are welcome.

1. Edit `data/dictionary.json` (the canonical dataset).
2. Run `python3 scripts/export_terms.py` to regenerate `terms/<category>/<id>.md` and `INDEX.md`.
3. Run `python3 scripts/export_terms.py --check` before opening a PR.
