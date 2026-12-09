#!/usr/bin/env python3
"""Report where a Quire paper repository stands.

Reads the roadmap, the log, the decision records, the claim ledger, the
literature index and notes, the review files, the author facts, the venue's
limits and the manuscript, and prints what is done, what can run next, and
what waits on the author. Read-only: it changes nothing.

Usage, from anywhere in the repository:
    python3 -I status.py [--root PATH] [--roadmap docs/roadmap] [--json]
"""

from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

STEP_FILE = re.compile(r"^(\d\d[a-z]?)-.+\.md$")
LOG_ENTRY = re.compile(r"^##\s+(\d{4}-\d{2}-\d{2})\s+·\s+(?:Step|Prompt)\s+(\d\d[a-z]?)\b(.*)$", re.M)
STEP_REF = re.compile(r"\b(\d\d[a-z]?)\b")
RANGE_REF = re.compile(r"\b(\d\d)\s*(?:\bto\b|\bthrough\b|-|–)\s*(\d\d)\b")
OUTCOME = re.compile(r"^-\s+Outcome:\s*(\w+)", re.M)


def repo_root(start: Path) -> Path:
    """The nearest folder at or above `start` that holds docs/log.md, so a paper
    kept in a folder of a larger repository is found; else the git root."""
    for folder in [start, *start.parents]:
        if (folder / "docs/log.md").exists():
            return folder
    try:
        out = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=start,
                             capture_output=True, text=True, check=True).stdout.strip()
        return Path(out)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return start


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (FileNotFoundError, UnicodeDecodeError):
        return ""


def header_fields(text: str) -> dict[str, str]:
    head = text.split("\n---", 1)[0]
    fields: dict[str, str] = {}
    for m in re.finditer(r"^-\s+([A-Z][\w ]+?):\s*(.*)$", head, re.M):
        fields[m.group(1).strip().lower()] = m.group(2).strip()
    return fields


def needed_steps(needs: str) -> list[str]:
    first = re.split(r"(?<=[a-z0-9`)])\.\s", needs, maxsplit=1)[0]
    if re.match(r"\s*nothing\b", first, re.I):
        return []
    found: list[str] = []
    for a, b in RANGE_REF.findall(first):
        found += [f"{k:02d}" for k in range(int(a), int(b) + 1)]
    first = RANGE_REF.sub(" ", first)
    found += [m for m in STEP_REF.findall(first) if len(m) <= 3]
    seen: list[str] = []
    for step in found:
        if step not in seen:
            seen.append(step)
    return seen


def steps(root: Path, roadmap: Path, log: str) -> list[dict]:
    # A step's state is the Outcome of its latest entry that gives one
    # ("complete" or "stopped"); an entry without an Outcome line, from a log
    # kept before the field existed, counts as complete unless it is a
    # "(continued)" entry, which then changes nothing.
    state: dict[str, str] = {}
    last_date: dict[str, str] = {}
    entries = list(LOG_ENTRY.finditer(log))
    for i, m in enumerate(entries):
        date, num, rest = m.group(1), m.group(2), m.group(3)
        body = log[m.end(): entries[i + 1].start() if i + 1 < len(entries) else len(log)]
        outcome = OUTCOME.search(body)
        if outcome:
            state[num] = "stopped" if outcome.group(1).lower().startswith("stop") else "complete"
        elif "continued" not in rest.lower():
            state[num] = "complete"
        last_date[num] = date
    out = []
    for path in sorted(roadmap.glob("*.md")):
        m = STEP_FILE.match(path.name)
        if not m or m.group(1) == "00":
            continue
        text = read(path)
        title = re.search(r"^#\s+(.*)$", text, re.M)
        fields = header_fields(text)
        out.append({
            "step": m.group(1),
            "title": title.group(1).strip() if title else path.stem,
            "file": str(path.relative_to(root)),
            "skill": fields.get("skill", ""),
            "needs": needed_steps(fields.get("needs", "")),
            "needs_text": fields.get("needs", ""),
            "author_after": fields.get("your part afterwards", ""),
            "retired": bool(re.search(r"^Retired\b", text, re.M)),
            "done": state.get(m.group(1)) == "complete",
            "stopped": state.get(m.group(1)) == "stopped",
            "done_on": last_date.get(m.group(1), ""),
        })
    finished = {s["step"] for s in out if s["done"] or s["retired"]}
    for s in out:
        s["ready"] = not s["done"] and not s["retired"] and all(n in finished for n in s["needs"])
        s["waiting_for"] = [n for n in s["needs"] if n not in finished]
    return out


def decisions(root: Path) -> list[dict]:
    out = []
    for path in sorted((root / "docs/decisions").glob("[0-9][0-9][0-9][0-9]-*.md")):
        text = read(path)
        title = re.search(r"^#\s+(.*)$", text, re.M)
        status = re.search(r"^-\s+Status:\s*(.*)$", text, re.M)
        value = status.group(1).strip() if status else "unknown"
        low = value.lower()
        if low.startswith("proposed"):
            state = "proposed"
        elif "proposed" in low or "open" in low:
            state = "partly open"
        elif low.startswith("superseded"):
            state = "superseded"
        elif low.startswith("rejected"):
            state = "rejected"
        elif low.startswith("accepted"):
            state = "accepted"
        else:
            state = value
        name = re.sub(r"^\d{4}\s+", "", title.group(1).strip()) if title else path.stem
        out.append({"record": path.name[:4], "title": name,
                    "status": value, "state": state})
    return out


def ledger(root: Path) -> dict[str, int]:
    counts: collections.Counter[str] = collections.Counter()
    for line in read(root / "docs/plan/claims.md").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[0] in ("ID", "") or set(cells[0]) <= set("-: "):
            continue
        status = re.sub(r"[*`]", "", cells[-1]).strip().lower()
        status = re.split(r"[;(.]", status)[0].strip() or "unknown"
        counts[status] += 1
    return dict(counts)


def literature(root: Path) -> dict:
    lit = root / "docs/literature"
    statuses: dict[str, str] = {}
    for line in read(lit / "README.md").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and re.fullmatch(r"[a-z0-9]+", cells[0] or "-") and cells[0] != "key":
            statuses[cells[0]] = cells[2].lower()
    read_by: dict[str, str] = {}
    for note in (lit / "notes").glob("*.md"):
        m = re.search(r"^-\s+Read by:\s*(\w+)", read(note), re.M)
        read_by[note.stem] = m.group(1).lower() if m else "unknown"
    cited_unread = sorted(k for k, s in statuses.items() if s == "cited" and read_by.get(k) != "author")
    return {
        "works": len(statuses),
        "by_status": dict(collections.Counter(statuses.values())),
        "notes": len(read_by),
        "read_by_author": sum(1 for v in read_by.values() if v == "author"),
        "cited_not_read_by_author": cited_unread,
    }


def reviews(root: Path) -> list[dict]:
    out = []
    for path in sorted((root / "docs/reviews").glob("*.md")):
        text = read(path)
        fields = re.findall(r"^\s*-\s+Author:[ \t]*(.*)$", text, re.M)
        if fields:
            out.append({"file": str(path.relative_to(root)), "issues": len(fields),
                        "untriaged": sum(1 for f in fields if not f.strip())})
    return out


def manuscript(root: Path) -> dict:
    paper = root / "paper"
    pending = 0
    for tex in paper.rglob("*.tex"):
        if "build" in tex.parts:
            continue
        src = re.sub(r"(?<!\\)%.*", "", read(tex))
        pending += len(re.findall(r"\\pending\{", src))
    figures = {}
    limits_tool = paper / "tools/limits.py"
    if limits_tool.exists() and (paper / "build/main.pdf").exists():
        res = subprocess.run([sys.executable, "-I", str(limits_tool), "main.tex", "--json",
                              "--limits", str(root / "docs/call/limits.toml")],
                             cwd=paper, capture_output=True, text=True)
        if res.returncode == 0 and res.stdout.strip().startswith("{"):
            figures = json.loads(res.stdout)
    return {"pending_markers": pending, "count": figures}


def calendar(root: Path) -> dict:
    path = root / "docs/call/limits.toml"
    if not path.exists():
        return {}
    try:
        cfg = tomllib.loads(read(path))
    except tomllib.TOMLDecodeError:
        return {}
    today = dt.date.today()
    out = {"venue": cfg.get("venue", "")}
    for key in ("registration", "deadline", "target_submit"):
        value = str(cfg.get(key, "") or "")
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            out[key] = value
            out[f"days_to_{key}"] = (dt.date.fromisoformat(value) - today).days
    return out


def author_facts(root: Path) -> int:
    return len(re.findall(r"\bpending\s*$", read(root / "docs/author.md"), re.M))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path)
    parser.add_argument("--roadmap", type=Path,
                        help="folder of step files (default: docs/roadmap, or whichever of docs/prompts and docs/steps holds them)")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    root = (args.root or repo_root(Path.cwd())).resolve()
    if args.roadmap:
        roadmap = root / args.roadmap
    else:
        # The folder that holds numbered step files; docs/roadmap unless the
        # project keeps them elsewhere (an adopted project's docs/prompts).
        candidates = [root / "docs/roadmap", root / "docs/prompts", root / "docs/steps"]
        with_steps = [c for c in candidates
                      if any(STEP_FILE.match(f.name) and not f.name.startswith("00") for f in c.glob("*.md"))]
        roadmap = with_steps[0] if with_steps else candidates[0]
    log = read(root / "docs/log.md")

    report = {
        "root": str(root),
        "calendar": calendar(root),
        "steps": steps(root, roadmap, log) if roadmap.exists() else [],
        "decisions": decisions(root),
        "ledger": ledger(root),
        "literature": literature(root),
        "reviews": reviews(root),
        "manuscript": manuscript(root),
        "author_facts_pending": author_facts(root),
    }
    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    cal = report["calendar"]
    print(f"Paper at {root}")
    if cal:
        line = f"Venue: {cal.get('venue') or 'not recorded'}"
        if "registration" in cal:
            line += f"; registration {cal['registration']} ({cal['days_to_registration']} days)"
        if "deadline" in cal:
            line += f"; deadline {cal['deadline']} ({cal['days_to_deadline']} days)"
        if "target_submit" in cal:
            line += f"; target {cal['target_submit']} ({cal['days_to_target_submit']} days)"
        print(line)

    st = report["steps"]
    if st:
        done = [s for s in st if s["done"]]
        print(f"\nSteps: {len(done)} of {len(st)} done ({roadmap.relative_to(root)})")
        for s in st:
            mark = ("done" if s["done"] else "retired" if s["retired"] else "STOPPED" if s["stopped"]
                    else "READY" if s["ready"] else "waits")
            extra = f" on {', '.join(s['waiting_for'])}" if mark == "waits" else ""
            when = f" {s['done_on']}" if (s["done"] or s["stopped"]) else ""
            print(f"  {s['step']:<4} {mark:<7}{when:<11} {s['title']}{extra}")
    else:
        print("\nNo roadmap yet (run quire-roadmap once the topic record exists).")

    open_records = [d for d in report["decisions"] if d["state"] in ("proposed", "partly open")]
    print(f"\nDecision records: {len(report['decisions'])}; awaiting the author: {len(open_records)}")
    for d in open_records:
        print(f"  {d['record']} {d['title']} [{d['status']}]")

    for r in report["reviews"]:
        if r["untriaged"]:
            print(f"Review to triage: {r['file']} ({r['untriaged']} of {r['issues']} issues unmarked)")

    if report["ledger"]:
        parts = ", ".join(f"{v} {k}" for k, v in sorted(report["ledger"].items(), key=lambda kv: -kv[1]))
        print(f"Claim ledger: {parts}")

    lit = report["literature"]
    if lit["works"] or lit["notes"]:
        parts = ", ".join(f"{v} {k}" for k, v in sorted(lit["by_status"].items()))
        print(f"Literature: {lit['works']} works ({parts}); notes read by the author: "
              f"{lit['read_by_author']} of {lit['notes']}")
        if lit["cited_not_read_by_author"]:
            print(f"  cited but not read by the author: {', '.join(lit['cited_not_read_by_author'])}")

    ms = report["manuscript"]
    line = f"Manuscript: {ms['pending_markers']} pending markers"
    c = ms["count"]
    if c:
        line += (f"; total {c['total']} words, {c['main_pages']} pages before references, abstract "
                 f"{c['abstract']}, title {c['title']}, references {c['references']}"
                 + ("; a limit FAILS (run make count)" if c.get("failed") else ""))
    print(line)
    if report["author_facts_pending"]:
        print(f"Author facts still pending in docs/author.md: {report['author_facts_pending']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
