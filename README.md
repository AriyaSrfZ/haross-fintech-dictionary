# Fintech Systems Architecture Dictionary

[![Validate Dictionary](https://github.com/AriyaSrfZ/haross-fintech-dictionary/actions/workflows/validate.yml/badge.svg)](https://github.com/AriyaSrfZ/haross-fintech-dictionary/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

An open, structured reference of **1,012 production fintech terms across 26 categories** — covering payment switches, double-entry ledgers, ISO 8583 / ISO 20022, PCI-DSS, treasury, clearing rails, and telecom/SMPP aggregation.

Each term includes English & Persian definitions, practitioner roles, primary standard-setter citations (BIS/CPMI, PCI SSC, ISO, FATF), and real-world production cases.

## Quick Start

```bash
# Clone
git clone https://github.com/AriyaSrfZ/haross-fintech-dictionary.git
cd haross-fintech-dictionary

# Browse all 1,012 terms
cat INDEX.md

# Query canonical JSON with jq or Python
python3 -c "import json; d=json.load(open(\x27data/dictionary.json\x27)); print(len(d[\x27terms\x27]), \x27terms across\x27, len(d[\x27categories\x27]), \x27categories\x27)"

# Regenerate Markdown files after editing data/dictionary.json
python3 scripts/export_terms.py
python3 scripts/export_terms.py --check
```

## Repository Structure

| Path | Purpose |
|---|---|
| [`data/dictionary.json`](data/dictionary.json) | Canonical structured dataset (`1,012` terms, `26` categories, `17` primary sources) |
| [`terms/`](terms/) | Individual Markdown + YAML frontmatter files organized by category |
| [`INDEX.md`](INDEX.md) | Complete searchable index of all 1,012 terms |
| [`scripts/export_terms.py`](scripts/export_terms.py) | Deterministic Markdown exporter and CI validator |
| [`AGENTS.md`](AGENTS.md) | Guidelines for AI agents maintaining or translating entries |

## Languages
- **Live:** English (`en`) & Persian (`fa`)
- **Open for community PRs:** `ar` · `de` · `fr` · `es` · `zh` · `tr` · `ru` (see [CONTRIBUTING.md](CONTRIBUTING.md))

## License
MIT — see [LICENSE](LICENSE).
