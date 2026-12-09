"""Mechanical style checks over the manuscript sections.

Prints one candidate per line: check, file:line, the match in context. Every
line is a candidate for a human read, not a verdict: "first" may be ordinal,
"below" numeric, and a serial-comma hit may be a pair. Comments and verbatim
blocks are skipped.

The checks and word lists live in tools/stylecheck.toml. quire-init writes the
defaults; quire-venue turns checks on or off for the venue's style; quire-outline
adds the style sheet's terms to avoid.

Usage, from paper/:
    python3 -I tools/stylecheck.py [--config tools/stylecheck.toml] [sections ...]
    python3 -I tools/stylecheck.py --only banned-word,dash sections/intro.tex
    python3 -I tools/stylecheck.py --summary sections
"""

from __future__ import annotations

import argparse
import collections
import re
import sys
import tomllib
from pathlib import Path

BRITISH = (
    r"\b(\w*(colour|behaviour|neighbour|favour|honour|labour|flavour|humour|endeavour)\w*"
    r"|\w*(organis|realis|recognis|optimis|minimis|maximis|characteris|generalis|normalis|summaris"
    r"|analys|serialis|utilis|prioritis|categoris|specialis|standardis|synchronis|visualis|initialis"
    r"|finalis|penalis|randomis|stabilis|localis)(e|es|ed|ing|ation|ations)"
    r"|\w*(modell|labell|travell|cancell|signall)\w*|centre|centres|metre|litre|fibre|defence|licence"
    r"|offence|programme|programmes|whilst|amongst|towards|afterwards|grey|catalogue|analogue"
    r"|judgement|ageing)\b"
)
AMERICAN = (
    r"\b(\w*(color|behavior|neighbor|favor|honor|labor|flavor|humor|endeavor)\w*"
    r"|\w*(organiz|realiz|recogniz|optimiz|minimiz|maximiz|characteriz|generaliz|normaliz|summariz"
    r"|analyz|serializ|utiliz|prioritiz|categoriz|specializ|standardiz|synchroniz|visualiz|initializ)"
    r"(e|es|ed|ing|ation|ations)|center|centers|meter|liter|fiber|defense|license|program(?!m)|toward"
    r"|gray|catalog|analog|judgment|aging)\b"
)
SIGNPOST = (
    r"in this (section|article|paper)|as discussed|\bbelow\b|\babove\b|\bwe now\b|\bnext section\b"
    r"|\bas (we )?(shown|seen|noted|mentioned)\b|\bfollowing (section|paragraph)\b|\bhere we\b"
    r"|\bthe rest of\b|\bin summary\b|\bto summarize\b|\bin conclusion\b"
)
PASSIVE = (
    r"\b(is|are|was|were|be|been|being)\s+(\w+ly\s+)?(\w+ed|built|made|known|given|shown|taken|found"
    r"|done|seen|held|kept|run|set|read|written|drawn|chosen|spent|left|put|sent|told|brought|thought"
    r"|meant|paid|won|lost|met|led|fed|bound|broken|hidden|proven|split)\b"
)
NUMBER_WORDS = (
    r"\b(eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty"
    r"|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)\b"
)
SUPERLATIVE = r"\bfirst\b|\bonly\b|state[- ]of[- ]the[- ]art|\bsignificant\w*|\bnovel\b|\bunprecedented\b"
CONSTRUCTIONS = (
    r"not only\b|it'?s not\b|it is not \w+, it is|plays? an? (crucial|key|important|vital) role"
    r"|it is worth noting|worth noting|in today'?s|rapidly evolving|\?"
)


def load_config(path: Path) -> dict:
    if path.exists():
        return tomllib.loads(path.read_text(encoding="utf-8"))
    return {}


def lines_of(path: Path):
    out, in_verb = [], False
    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        stripped = raw.strip()
        if re.match(r"\\begin\{(verbatim|Verbatim|lstlisting|minted|alltt)\}", stripped):
            in_verb = True
            continue
        if re.match(r"\\end\{(verbatim|Verbatim|lstlisting|minted|alltt)\}", stripped):
            in_verb = False
            continue
        if in_verb:
            continue
        line = re.sub(r"(?<!\\)%.*", "", raw)
        if line.strip():
            out.append((n, line))
    return out


def mask_math(s: str) -> str:
    return re.sub(r"\$[^$]*\$", " MATH ", s)


def ctx(s: str, m: re.Match, w: int = 45) -> str:
    a, b = max(0, m.start() - w), min(len(s), m.end() + w)
    return ("..." if a else "") + s[a:b].strip() + ("..." if b < len(s) else "")


def build_checks(cfg: dict) -> list[tuple[str, re.Pattern, bool]]:
    on = {
        "banned-word": True, "banned-construction": True, "dash": True, "bold": True,
        "list-env": True, "signpost": True, "eg-ie-etc": True, "spelling": True,
        "eq-ref": False, "callout": True, "unsupported-superlative": True,
        "number-words": True, "style-sheet-avoid": True, "passive-candidate": True,
    }
    on.update(cfg.get("checks", {}))
    words = cfg.get("words", {})
    checks: list[tuple[str, re.Pattern, bool]] = []

    def add(name: str, pattern: str, flags: int = re.I, math: bool = True) -> None:
        if on.get(name, False) and pattern:
            checks.append((name, re.compile(pattern, flags), math))

    def alternation(items: list[str]) -> str:
        return r"\b(" + "|".join(items) + r")\b" if items else ""

    add("banned-word", alternation(words.get("banned", [])))
    add("banned-construction", "|".join(filter(None, [CONSTRUCTIONS, *words.get("constructions", [])])))
    add("dash", r"---|\u2014|\u2013|(?<![0-9-])--(?![0-9-])")
    add("bold", r"\\textbf|\\bfseries|\\bf\b|\{\\bf")
    add("list-env", r"\\begin\{(itemize|enumerate|description)\}|\\item\b")
    add("signpost", SIGNPOST)
    add("eg-ie-etc", r"\be\.g\.|\bi\.e\.|\betc\.")
    spelling = cfg.get("spelling", "american")
    add("spelling", BRITISH if spelling == "american" else AMERICAN)
    add("eq-ref", r"\\eqref|\bEq\.|\bEquation\b|\\ref\{eq", math=False)
    add("callout", r"\\ref\{|Fig\.|\bFigure\b|\bTable\b", flags=0, math=False)
    add("unsupported-superlative", SUPERLATIVE)
    add("number-words", NUMBER_WORDS)
    add("style-sheet-avoid", alternation(words.get("avoid", [])))
    add("passive-candidate", PASSIVE)
    for custom in cfg.get("custom", []):
        checks.append((custom["name"], re.compile(custom["pattern"], re.I), True))
    return checks


def numerals(s: str, numeral_max: int):
    """Numerals 1 to numeral_max in prose (math masked) not followed by a unit."""
    s2 = mask_math(s)
    s2 = re.sub(r"\\cite\{[^}]*\}|\\ref\{[^}]*\}|\\label\{[^}]*\}", " ", s2)
    alternatives = "|".join(str(k) for k in range(numeral_max, 0, -1))
    pattern = r"(?<![\w.,\-/])(" + alternatives + r")(?![\w.,\-/]|~?\\textmu|~ns|\\%)"
    for m in re.finditer(pattern, s2):
        yield m, s2


def serial_comma(s: str):
    s2 = mask_math(s)
    for m in re.finditer(r",\s([^,;.:()]{1,60}?)\s(and|or)\s", s2):
        yield m, s2


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="*", default=["sections"])
    parser.add_argument("--config", type=Path, default=Path(__file__).with_name("stylecheck.toml"))
    parser.add_argument("--only", help="comma-separated check names")
    parser.add_argument("--summary", action="store_true", help="print counts per check instead of lines")
    args = parser.parse_args()

    cfg = load_config(args.config)
    checks = build_checks(cfg)
    toggles = {"numerals": True, "serial-comma": True, "heading": True}
    toggles.update({k: v for k, v in cfg.get("checks", {}).items() if k in toggles})
    numeral_max = int(cfg.get("numerals_max", 10))
    only = set(args.only.split(",")) if args.only else None
    order = cfg.get("order", [])

    files: list[Path] = []
    for raw in args.paths:
        p = Path(raw)
        files += sorted(p.glob("*.tex")) if p.is_dir() else [p]
    files.sort(key=lambda p: order.index(p.stem) if p.stem in order else len(order))

    found: list[tuple[str, str, str]] = []

    def emit(name: str, where: str, text: str) -> None:
        if only is None or name in only:
            found.append((name, where, text))

    for p in files:
        for n, line in lines_of(p):
            where = f"{p.name}:{n}"
            for name, rx, use_math in checks:
                s = mask_math(line) if use_math else line
                for m in rx.finditer(s):
                    emit(name, where, ctx(s, m))
            if toggles["numerals"]:
                for m, s2 in numerals(line, numeral_max):
                    emit("numerals", where, ctx(s2, m))
            if toggles["serial-comma"]:
                for m, s2 in serial_comma(line):
                    emit("serial-comma", where, ctx(s2, m, 30))
            if toggles["heading"]:
                for m in re.finditer(r"\\(sub)*section\*?\{([^}]*)\}", line):
                    emit("heading", where, m.group(0))

    if args.summary:
        for name, count in collections.Counter(f[0] for f in found).most_common():
            print(f"{count:>5}  {name}")
    else:
        for name, where, text in found:
            print(f"{name}\t{where}\t{text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
