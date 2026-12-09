#!/usr/bin/env python3
"""Check the verbatim quotes in literature notes against the saved PDFs.

For each note, every bullet under "## Quotes" of the form
    - "quoted text" (p. 12)            or (pp. 9-10), (p. 5 [Nature p. 924]), (L33-L35)
is searched in the text of pdfs/<key>.pdf, first on the cited page or pages
and their neighbours, then anywhere in the document, first with punctuation
kept and then with letters and digits only. pdftotext is run in layout mode
and in reading-order mode, since two-column papers interleave in one of them.

With --numbers, every number of two or more characters in the items under
"## Claims we would cite it for" is looked for on the pages that item cites.

Every quote reported as anything but "cited page" needs a human read around
the cited page: extraction drops glyphs and splits words, and a quote on the
neighbouring page is usually a page-numbering slip in the note.

Usage, from the repository root:
    python3 -I verify_quotes.py [--root .] [--numbers] [--markdown] [key ...]
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import unicodedata
from functools import lru_cache
from pathlib import Path

QUOTE_ITEM = re.compile(r"^\s*[-*]\s+[\"“](.+)[\"”]\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\)\s*\.?\s*$", re.M)
PAGES = re.compile(r"\bpp?\.\s*(\d+)(?:\s*[-–]\s*(\d+))?")


def normalize(text: str, alnum: bool = False) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
    text = re.sub(r"[‐‑‒–—―−]", "-", text)
    text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", text)
    text = text.lower()
    if alnum:
        return re.sub(r"[^a-z0-9]+", "", text)
    return re.sub(r"\s+", " ", text).strip()


@lru_cache(maxsize=None)
def raw_pages(pdf: Path, layout: bool) -> tuple[str, ...]:
    cmd = ["pdftotext"] + (["-layout"] if layout else []) + [str(pdf), "-"]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    pages = out.split("\f")
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    return tuple(pages)


SNAPSHOT = False  # set per quote: source snapshots print line numbers at the start of lines


def pages_of(pdf: Path, layout: bool) -> tuple[str, ...]:
    pages = raw_pages(pdf, layout)
    if SNAPSHOT:
        return tuple(re.sub(r"(?m)^\s*\d+\s", "", page) for page in pages)
    return pages


def cited_pages(location: str) -> list[int]:
    m = PAGES.search(location)
    if not m:
        return []
    a = int(m.group(1))
    b = int(m.group(2)) if m.group(2) else a
    return list(range(a, max(a, b) + 1))


@lru_cache(maxsize=None)
def norm_pages(pdf: Path, layout: bool, alnum: bool, snapshot: bool = False) -> tuple[str, ...]:
    return tuple(normalize(page, alnum) for page in pages_of(pdf, layout))


@lru_cache(maxsize=None)
def norm_whole(pdf: Path, layout: bool, alnum: bool, snapshot: bool = False) -> str:
    return normalize("\n".join(pages_of(pdf, layout)), alnum)


def find(needle: str, pdf: Path, pages: list[int]) -> str:
    for alnum in (False, True):
        target = normalize(needle, alnum)
        if not target:
            return "empty quote"
        suffix = " (letters and digits only)" if alnum else ""
        for layout in (True, False):
            doc = pages_of(pdf, layout)
            normed = norm_pages(pdf, layout, alnum, SNAPSHOT)
            if pages:
                if any(target in normed[p - 1] for p in pages if 1 <= p <= len(normed)):
                    return "cited page" + suffix
                window = sorted({p for c in pages for p in (c - 1, c, c + 1) if 1 <= p <= len(doc)})
                if target in normalize("\n".join(doc[p - 1] for p in window), alnum):
                    return "neighbouring page" + suffix
        for layout in (True, False):
            if target in norm_whole(pdf, layout, alnum, SNAPSHOT):
                normed = norm_pages(pdf, layout, alnum, SNAPSHOT)
                where = next((i + 1 for i, page in enumerate(normed) if target in page), None)
                label = f"page {where}" if where else "across a page break"
                return label + suffix + (", not the cited page" if pages else "")
    return "NOT FOUND"


def section(text: str, heading: str) -> str:
    m = re.search(r"^##\s+" + re.escape(heading) + r".*?$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("keys", nargs="*")
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--numbers", action="store_true", help="also check numbers in the claims")
    parser.add_argument("--markdown", action="store_true", help="print a Markdown table")
    args = parser.parse_args()

    lit = args.root.resolve() / "docs/literature"
    notes = sorted((lit / "notes").glob("*.md"))
    if args.keys:
        notes = [n for n in notes if n.stem in args.keys]

    rows: list[tuple[str, str, str, str]] = []
    for note in notes:
        pdf = lit / "pdfs" / f"{note.stem}.pdf"
        text = note.read_text(encoding="utf-8")
        for m in QUOTE_ITEM.finditer(section(text, "Quotes")):
            quote, location = m.group(1), m.group(2)
            global SNAPSHOT
            SNAPSHOT = bool(re.match(r"\s*L\d+", location))
            status = find(quote, pdf, cited_pages(location)) if pdf.exists() else "no PDF"
            rows.append((note.stem, location, status, quote[:80] + ("..." if len(quote) > 80 else "")))
        SNAPSHOT = False
        if args.numbers and pdf.exists():
            claims = section(text, "Claims we would cite it for")
            for item in re.findall(r"^\s*\d+\.\s+(.*)$", claims, re.M):
                pages = cited_pages(item)
                if not pages:
                    continue
                normed = norm_pages(pdf, True, False)
                window = "\n".join(normed[p - 1] for p in pages if 1 <= p <= len(normed))
                for number in set(re.findall(r"\d[\d,.]*\d|\d{2,}", re.sub(r"\(pp?\.[^)]*\)", "", item))):
                    plain = number.rstrip(".,")
                    if plain not in window and plain.replace(",", "") not in window.replace(",", ""):
                        rows.append((note.stem, f"pp. {pages[0]}-{pages[-1]}", "NUMBER NOT ON CITED PAGES", plain))

    if args.markdown:
        print("| key | location | status | text |\n|---|---|---|---|")
        for key, loc, status, quote in rows:
            print(f"| {key} | {loc} | {status} | {quote.replace('|', '/')} |")
    else:
        for key, loc, status, quote in rows:
            print(f"{status}\t{key}\t{loc}\t{quote}")
    counts: dict[str, int] = {}
    for _, _, status, _ in rows:
        bucket = status.split(" (")[0].split(",")[0]
        counts[bucket] = counts.get(bucket, 0) + 1
    print("\n" + ", ".join(f"{v} {k}" for k, v in sorted(counts.items(), key=lambda kv: -kv[1])), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
