"""Check the manuscript against the venue's limits.

The limits live in docs/call/limits.toml, which quire-venue writes from the
call and the author guidelines. Word limits are counted with texcount over the
merged source; page limits are read from the built PDF. Counting is
conservative where the guidelines leave room: when in doubt, a word counts.

Usage, from paper/:
    python3 -I tools/limits.py main.tex --bbl build/main.bbl \
        --pdf build/main.pdf --limits ../docs/call/limits.toml [--json] [--strict]

Exit status is 0 unless --strict is given and a limit fails. --final also
fails on any pending marker left in the sources.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

VERBATIM_ENVS = ("verbatim", "Verbatim", "lstlisting", "minted", "alltt")
FLOAT_RE = re.compile(r"\\begin\{(figure|table|sidebar|algorithm)\*?\}")


def strip_comments(tex: str) -> str:
    return re.sub(r"(?<!\\)%.*", "", tex)


def inline_inputs(path: Path, root: Path) -> str:
    # LaTeX resolves every \input against the directory of the main file, even
    # inside a file that was itself \input.
    tex = strip_comments(path.read_text(encoding="utf-8"))

    def expand(m: re.Match) -> str:
        child = root / m.group(1)
        if child.suffix != ".tex":
            child = child.with_suffix(".tex")
        if not child.exists():
            return ""
        return inline_inputs(child, root)

    return re.sub(r"\\(?:input|include|subfile)\{([^}]+)\}", expand, tex)


def braced_arg(src: str, command: str) -> str | None:
    """The first mandatory argument of \\command, with nested braces kept."""
    m = re.search(r"\\" + command + r"\*?\s*(?:\[[^\]]*\]\s*)?\{", src)
    if not m:
        return None
    depth, i = 1, m.end()
    while i < len(src) and depth:
        if src[i] == "{" and src[i - 1] != "\\":
            depth += 1
        elif src[i] == "}" and src[i - 1] != "\\":
            depth -= 1
        i += 1
    return src[m.end() : i - 1]


def plain_words(tex: str) -> int:
    tex = re.sub(r"\\(?:cite|ref|label|eqref)\{[^}]*\}", " ", tex)
    tex = re.sub(r"\\[a-zA-Z@]+\*?", " ", tex)
    tex = re.sub(r"[{}$~\\]", " ", tex)
    return len(re.findall(r"[A-Za-z0-9][\w'\-.:/]*", tex))


def texcount(args: list[str], cwd: Path) -> int:
    out = subprocess.run(
        ["texcount", "-1", "-sum=1,1,0", *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    return int(out.split()[0].split("+")[0])


def verbatim_words(src: str) -> int:
    total = 0
    for env in VERBATIM_ENVS:
        for m in re.finditer(r"\\begin\{" + env + r"\}(.*?)\\end\{" + env + r"\}", src, re.S):
            total += len(re.findall(r"[A-Za-z0-9][\w'\-.:/]*", m.group(1)))
    return total


def bibliography(bbl: Path) -> tuple[int, int]:
    if not bbl.exists():
        return 0, 0
    text = bbl.read_text(encoding="utf-8")
    if "\\bibitem" in text:  # BibTeX styles
        text = text.split("\\end{thebibliography}")[0]
        entries = text.split("\\bibitem")[1:]
        words = sum(plain_words(re.sub(r"^(\[[^\]]*\])?\{[^}]*\}", "", e)) for e in entries)
        return len(entries), words
    entries = re.findall(r"\\entry\{", text)  # biblatex .bbl: count entries only
    return len(entries), 0


def pdf_pages(pdf: Path, refname: str) -> tuple[int, int | None, bool]:
    """Total pages, the page on which the references heading appears, and
    whether the heading is the first text on that page.

    pdftotext's reading-order mode is used because layout mode puts a heading
    in a two-column template on the same line as the other column's text.
    Spaces are ignored, since some classes print the heading letter-spaced
    ("R EFERENCES"). The last match wins, so a heading-like line earlier in the
    paper does not count.
    """
    if not pdf.exists() or not shutil.which("pdfinfo"):
        return 0, None, False
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    m = re.search(r"^Pages:\s+(\d+)", info, re.M)
    pages = int(m.group(1)) if m else 0
    target = re.sub(r"\s+", "", refname).lower()
    if not target or not shutil.which("pdftotext"):
        return pages, None, False
    for page in range(pages, 0, -1):
        text = subprocess.run(
            ["pdftotext", "-f", str(page), "-l", str(page), str(pdf), "-"],
            capture_output=True,
            text=True,
        ).stdout
        lines = [re.sub(r"\s+", "", line).lower() for line in text.splitlines()]
        if target in lines:
            at = lines.index(target)
            return pages, page, not any(lines[:at])
    return pages, None, False


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("main", type=Path)
    parser.add_argument("--bbl", type=Path)
    parser.add_argument("--pdf", type=Path)
    parser.add_argument("--limits", type=Path, default=Path("../docs/call/limits.toml"))
    parser.add_argument("--json", action="store_true", help="print the figures as JSON")
    parser.add_argument("--strict", action="store_true", help="exit 1 when a limit fails")
    parser.add_argument("--final", action="store_true",
                        help="treat any \\pending marker as a failure (for the submitted version)")
    args = parser.parse_args()

    limits = tomllib.loads(args.limits.read_text(encoding="utf-8")) if args.limits.exists() else {}
    length = limits.get("length", {})
    pages_cfg = limits.get("pages", {})
    abstract_cfg = limits.get("abstract", {})
    title_cfg = limits.get("title", {})
    refs_cfg = limits.get("references", {})

    main_tex = args.main.resolve()
    root = main_tex.parent
    src = inline_inputs(main_tex, root)
    bbl = (args.bbl or root / "build" / f"{main_tex.stem}.bbl").resolve()
    pdf = (args.pdf or root / "build" / f"{main_tex.stem}.pdf").resolve()

    body = texcount(["-merge", main_tex.name], root) if shutil.which("texcount") else plain_words(src)
    excluded = 0
    for rel in length.get("exclude_files", []):
        path = root / rel
        if path.exists():
            excluded += texcount([rel], root) if shutil.which("texcount") else plain_words(path.read_text())
    body -= excluded
    listing = verbatim_words(src) if length.get("count_verbatim", True) else 0

    n_refs, bib_words = bibliography(bbl)
    if not length.get("count_bibliography", True):
        bib_words = 0

    n_floats = len(FLOAT_RE.findall(src))
    float_cost = int(length.get("float_words", 0)) * n_floats

    abstract = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", src, re.S)
    abstract_src = abstract.group(1) if abstract else (braced_arg(src, "abstract") or "")
    title_src = braced_arg(src, "title") or ""
    abstract_words = plain_words(abstract_src)
    title_words = plain_words(title_src)
    pending = len(re.findall(r"\\pending\{", src))

    total = body + listing + bib_words + float_cost
    pages, refs_page, refs_open_page = pdf_pages(pdf, pages_cfg.get("refname", "References"))
    if refs_page and pages_cfg.get("references_excluded", True):
        main_pages = refs_page - 1 if refs_open_page else refs_page
    else:
        main_pages = pages

    rows: list[tuple[str, str, str, str]] = []
    failed = False

    def row(label: str, value: object, limit: str = "", ok: bool | None = None, word: str = "OVER",
            hard: bool = True) -> None:
        nonlocal failed
        status = "" if ok is None else ("ok" if ok else word)
        failed |= hard and ok is False
        rows.append((label, str(value), limit, status))

    unit = length.get("unit", "words")
    if unit == "words":
        row("Text, headings, abstract, bios", body)
        if excluded:
            row("  (excluded files)", -excluded)
        row("Listings (verbatim)", listing)
        row("Bibliography", bib_words)
        row(f"Floats ({n_floats}) x {length.get('float_words', 0)}", float_cost)
        lo, hi = int(length.get("min", 0)), int(length.get("max", 0))
        if hi:
            ok = lo <= total <= hi
            row("Total", total, f"{lo}-{hi}", ok, "SHORT" if total < lo else "OVER")
        else:
            row("Total", total)
        target = int(length.get("target_max", 0))
        if target:
            row("Total against the drafting ceiling", total, f"<= {target}", total <= target, "ABOVE", hard=False)
    if pages:
        cap = int(pages_cfg.get("max", 0))
        label = "Pages before the references" if refs_page and pages_cfg.get("references_excluded", True) else "Pages"
        row(label, main_pages, f"<= {cap}" if cap else "", (main_pages <= cap) if cap else None)
        if refs_page:
            row("Pages in all", pages)
    amax = int(abstract_cfg.get("max_words", 0))
    row("Abstract", abstract_words, f"<= {amax}" if amax else "", (abstract_words <= amax) if amax else None)
    if abstract_cfg.get("citations") is False and "\\cite" in abstract_src:
        row("Abstract has a citation", "yes", "none allowed", False, "FAIL")
    if abstract_cfg.get("math") is False and re.search(r"\$|\\\(|\\\[", abstract_src):
        row("Abstract has math", "yes", "none allowed", False, "FAIL")
    tmax = int(title_cfg.get("max_words", 0))
    row("Title", title_words, f"<= {tmax}" if tmax else "", (title_words <= tmax) if tmax else None)
    rmax = int(refs_cfg.get("max", 0))
    row("References", n_refs, f"<= {rmax}" if rmax else "", (n_refs <= rmax) if rmax else None)
    if args.final:
        row("Pending markers", pending, "0", pending == 0, "FAIL")
    else:
        row("Pending markers", pending, "0 at submission")

    if args.json:
        print(json.dumps({
            "total": total, "body": body, "listings": listing, "bibliography": bib_words,
            "floats": n_floats, "float_words": float_cost, "pages": pages, "main_pages": main_pages,
            "abstract": abstract_words, "title": title_words, "references": n_refs,
            "pending": pending, "failed": failed,
        }))
    else:
        for label, value, limit, status in rows:
            print(f"{label:<40} {value:>6}  {limit:<12} {status}")
        if not bbl.exists():
            print(f"note: {bbl} not found; the bibliography was not counted (build first)")
        if not args.limits.exists():
            print(f"note: {args.limits} not found; no limits checked (run quire-venue)")
    return 1 if (args.strict and failed) else 0


if __name__ == "__main__":
    sys.exit(main())
