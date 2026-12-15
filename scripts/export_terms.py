#!/usr/bin/env python3
"""Export data/dictionary.json into structured terms/<category>/<id>.md files and INDEX.md."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
import yaml


def render_term_md(term: dict, cat_map: dict[str, dict]) -> str:
    cat_id = term.get("category") or "uncategorized"
    cat = cat_map.get(cat_id, {})
    frontmatter = {
        "id": term.get("id", ""),
        "term": term.get("term", ""),
        "term_fa": term.get("termFa", ""),
        "acronym": term.get("acronym", ""),
        "category": cat_id,
        "category_en": cat.get("en", cat_id),
        "roles": term.get("roles") or [],
        "sources": term.get("sources") or [],
    }
    fm_yaml = yaml.safe_dump(frontmatter, allow_unicode=True, sort_keys=False).strip()

    title = term.get("term", term.get("id", ""))
    acronym = f" ({term['acronym']})" if term.get("acronym") else ""
    lines = [
        "---",
        fm_yaml,
        "---",
        "",
        f"# {title}{acronym}",
        "",
        f"**Category:** {cat.get('en', cat_id)}",
        "",
        "## Definition (EN)",
        "",
        term.get("definitionEn", "").strip() or "_Pending._",
        "",
    ]
    if term.get("definitionFa"):
        lines.extend(["## Definition (FA)", "", term["definitionFa"].strip(), ""])
    if term.get("caseWorldwideEn"):
        lines.extend(["## Worldwide Production Case", "", term["caseWorldwideEn"].strip(), ""])
    if term.get("caseIranEn"):
        lines.extend(["## Iran / Regional Case", "", term["caseIranEn"].strip(), ""])

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Export and validate fintech dictionary terms.")
    parser.add_argument("--check", action="store_true", help="Validate data/dictionary.json and check exported files")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    data_path = root / "data" / "dictionary.json"
    data = json.loads(data_path.read_text(encoding="utf-8"))

    categories = data.get("categories", [])
    terms = data.get("terms", [])
    cat_map = {c["id"]: c for c in categories}

    if not terms:
        print("ERROR: No terms found in data/dictionary.json", file=sys.stderr)
        return 1

    terms_dir = root / "terms"
    if args.check:
        missing = 0
        for t in terms:
            p = terms_dir / (t.get("category") or "uncategorized") / f"{t['id']}.md"
            if not p.exists():
                missing += 1
        if missing:
            print(f"ERROR: {missing} term markdown files missing.", file=sys.stderr)
            return 1
        print(f"Validated {len(terms)} terms across {len(categories)} categories.")
        return 0

    for t in terms:
        cat_id = t.get("category") or "uncategorized"
        out_dir = terms_dir / cat_id
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / f"{t['id']}.md"
        out_file.write_text(render_term_md(t, cat_map), encoding="utf-8")

    index_lines = [
        "# Fintech Systems Architecture Dictionary — Index",
        "",
        f"**{len(terms)} terms** across **{len(categories)} categories**.",
        "",
        "| Category | ID | Term | Acronym |",
        "|----------|----|------|---------|",
    ]
    for t in sorted(terms, key=lambda x: (x.get("category", ""), x.get("id", ""))):
        cat_id = t.get("category") or "uncategorized"
        tid = t["id"]
        acr = t.get("acronym") or "—"
        index_lines.append(f"| `{cat_id}` | [`{tid}`](./terms/{cat_id}/{tid}.md) | {t.get('term', tid)} | {acr} |")
    index_lines.append("")
    (root / "INDEX.md").write_text("\n".join(index_lines), encoding="utf-8")
    print(f"Exported {len(terms)} terms across {len(categories)} categories and wrote INDEX.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
