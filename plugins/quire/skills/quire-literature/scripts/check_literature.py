#!/usr/bin/env python3
"""Check that the literature collection and the manuscript agree.

One key names each work everywhere: the BibTeX entry, pdfs/<key>.pdf,
notes/<key>.md and the index row. This lists every place where they disagree,
every note missing a required field, and every citation in the manuscript that
the collection does not support. Read-only.

Usage, from the repository root:
    python3 -I check_literature.py [--root .] [--strict]

Exit status is 1 with --strict when an error is found; warnings never fail.
"""

from __future__ import annotations

import argparse
import re
import sys
import tomllib
from pathlib import Path

KEY_FORMAT = re.compile(r"^[a-z][a-z0-9]*\d{4}[a-z0-9]+$")
REQUIRED_FIELDS = ("Citation:", "DOI/URL:", "Read by:")
REQUIRED_SECTIONS = ("What the work shows", "Claims we would cite it for", "Quotes", "Limitations", "Bears on")


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""


def bib_keys(bib: str) -> set[str]:
    keys = set(re.findall(r"@(?!comment|string|preamble|IEEEtranBSTCTL)\w+\s*\{\s*([^,\s]+)\s*,", bib, re.I))
    return keys


def cited_keys(paper: Path) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for tex in sorted(paper.rglob("*.tex")):
        if "build" in tex.parts:
            continue
        for n, raw in enumerate(read(tex).splitlines(), 1):
            line = re.sub(r"(?<!\\)%.*", "", raw)
            for group in re.findall(r"\\(?:no)?cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}", line):
                for key in (k.strip() for k in group.split(",")):
                    if key:
                        found.setdefault(key, []).append(f"{tex.relative_to(paper)}:{n}")
    return found


def index_rows(index: str) -> dict[str, str]:
    rows: dict[str, str] = {}
    for line in index.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and re.fullmatch(r"[a-z0-9]+", cells[0] or "-") and cells[0] != "key":
            rows[cells[0]] = cells[2].lower()
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    root = args.root.resolve()
    lit = root / "docs/literature"
    paper = root / "paper"
    bib = bib_keys(read(paper / "references.bib"))
    pdfs = {p.stem for p in (lit / "pdfs").glob("*") if p.is_file() and not p.name.startswith(".")}
    notes = {p.stem: p for p in (lit / "notes").glob("*.md")}
    index = index_rows(read(lit / "README.md"))
    cites = cited_keys(paper)

    errors: list[str] = []
    warnings: list[str] = []

    for key in sorted(set(notes) | bib | set(index)):
        if not KEY_FORMAT.match(key):
            warnings.append(f"{key}: key does not follow <firstauthorlastname><year><firstword>")
    for key in sorted(set(notes) - bib):
        warnings.append(f"{key}: note without a BibTeX entry")
    for key in sorted(bib - set(notes)):
        errors.append(f"{key}: BibTeX entry without a note")
    for key in sorted(set(notes) - pdfs):
        warnings.append(f"{key}: note without a saved source in pdfs/")
    for key in sorted(set(notes) - set(index)):
        errors.append(f"{key}: note without an index row")
    for key, status in sorted(index.items()):
        if status not in ("candidate", "read", "cited", "dropped"):
            errors.append(f"{key}: index status {status!r} is not candidate, read, cited or dropped")
        if status != "candidate" and key not in notes:
            errors.append(f"{key}: index says {status} but there is no note")

    unread_cited = []
    for key, path in sorted(notes.items()):
        text = read(path)
        for field in REQUIRED_FIELDS:
            if not re.search(r"^-\s+" + re.escape(field), text, re.M):
                errors.append(f"{key}: note lacks the field '{field[:-1]}'")
        for section in REQUIRED_SECTIONS:
            if not re.search(r"^##\s+" + re.escape(section), text, re.M):
                warnings.append(f"{key}: note lacks the section '{section}'")
        m = re.search(r"^-\s+Read by:\s*(\w+)", text, re.M)
        if key in cites and (not m or m.group(1).lower() != "author"):
            unread_cited.append(key)

    for key, where in sorted(cites.items()):
        if key not in bib:
            errors.append(f"{key}: cited at {where[0]} but not in references.bib")
        if key not in notes:
            errors.append(f"{key}: cited at {where[0]} but has no note")
        if index.get(key) not in (None, "cited"):
            warnings.append(f"{key}: cited in the manuscript, index status {index.get(key)}")
    for key, status in sorted(index.items()):
        if status == "cited" and key not in cites:
            warnings.append(f"{key}: index status cited, but the manuscript does not cite it")

    limit = 0
    limits_path = root / "docs/call/limits.toml"
    if limits_path.exists():
        try:
            limit = int(tomllib.loads(read(limits_path)).get("references", {}).get("max", 0))
        except (tomllib.TOMLDecodeError, ValueError):
            limit = 0
    if limit and len(cites) > limit:
        errors.append(f"the manuscript cites {len(cites)} works; the venue allows {limit}")

    print(f"Collection: {len(notes)} notes, {len(bib)} BibTeX entries, {len(pdfs)} saved sources, "
          f"{len(index)} index rows")
    print(f"Manuscript: {len(cites)} distinct works cited" + (f" (limit {limit})" if limit else ""))
    if unread_cited:
        print(f"Cited but not read by the author ({len(unread_cited)}): {', '.join(unread_cited)}")
    for line in errors:
        print(f"error\t{line}")
    for line in warnings:
        print(f"warning\t{line}")
    if not errors and not warnings:
        print("No disagreements found.")
    return 1 if (args.strict and errors) else 0


if __name__ == "__main__":
    sys.exit(main())
