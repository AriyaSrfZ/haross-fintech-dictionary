# AI Agent Guidelines — Fintech Systems Architecture Dictionary

1. **Source of Truth:** `data/dictionary.json` is the canonical dataset (1,012 terms across 26 categories). Do not hand-edit generated files in `terms/` or `INDEX.md`; edit `data/dictionary.json` and run `python3 scripts/export_terms.py`.
2. **Preserve Terminology Accuracy:** Never invent regulatory rules (PCI-DSS, ISO 8583, ISO 20022, BIS/CPMI) or central bank mechanics. Cite verified sources from `sources` in `data/dictionary.json`.
3. **Bilingual & Multilingual Integrity:** Keep English and Persian/target-language fields cleanly separated; never mix LTR technical identifiers inside RTL prose without isolation.
4. **Validate Before Committing:** Run `python3 scripts/export_terms.py --check` to verify all 1,012 terms, categories, and generated Markdown files are in sync.
