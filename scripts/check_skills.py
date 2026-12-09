#!/usr/bin/env python3
"""Check the Quire plugin before a release.

- every skill folder has a SKILL.md whose front matter names it and describes it;
- every relative link and every skill-relative path a SKILL.md mentions exists;
- every manifest parses and every manifest carries the same version;
- every shell script passes `bash -n` and every Python file compiles;
- the TOML templates parse.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

root = Path(__file__).resolve().parents[1]
skills_dir = root / "plugins/quire/skills"
problems: list[str] = []


def front_matter(text: str) -> dict[str, str]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields


skills = sorted(p for p in skills_dir.iterdir() if p.is_dir())
for skill in skills:
    path = skill / "SKILL.md"
    if not path.exists():
        problems.append(f"{skill.name}: no SKILL.md")
        continue
    text = path.read_text(encoding="utf-8")
    fm = front_matter(text)
    if fm.get("name") != skill.name:
        problems.append(f"{skill.name}: front matter name is {fm.get('name')!r}")
    description = fm.get("description", "")
    if not description:
        problems.append(f"{skill.name}: no description")
    elif len(description) > 1024:
        problems.append(f"{skill.name}: description is {len(description)} characters, over 1024")
    if "effort" in fm and fm["effort"] not in ("low", "medium", "high", "xhigh", "max"):
        problems.append(f"{skill.name}: unknown effort {fm['effort']!r}")
    for link in re.findall(r"\]\(((?:references|templates|scripts)/[^)#]+)\)", text):
        if not (skill / link).exists():
            problems.append(f"{skill.name}: link to missing {link}")
    for rel in re.findall(r"<(quire-[a-z-]+)>/((?:scripts|templates|references)/[\w./-]+)", text):
        name, sub = rel
        target = skills_dir / name / sub
        if not target.exists():
            problems.append(f"{skill.name}: mentions missing {name}/{sub}")
    for name in set(re.findall(r"`(quire-[a-z]+)`", text)):
        if not (skills_dir / name).is_dir():
            problems.append(f"{skill.name}: names unknown skill {name}")

versions = {}
for manifest in sorted(root.rglob("*.json")):
    if ".git" in manifest.parts:
        continue
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        problems.append(f"{manifest.relative_to(root)}: {exc}")
        continue
    if manifest.name == "plugin.json":
        versions[str(manifest.relative_to(root))] = data.get("version")
if len(set(versions.values())) > 1:
    problems.append(f"manifest versions differ: {versions}")

for script in sorted(root.rglob("*.sh")):
    res = subprocess.run(["bash", "-n", str(script)], capture_output=True, text=True)
    if res.returncode:
        problems.append(f"{script.relative_to(root)}: {res.stderr.strip()}")
for source in sorted(root.rglob("*.py")):
    if ".git" in source.parts:
        continue
    try:
        compile(source.read_text(encoding="utf-8"), str(source), "exec")
    except SyntaxError as exc:
        problems.append(f"{source.relative_to(root)}: line {exc.lineno}: {exc.msg}")
for toml in sorted(root.rglob("*.toml")):
    try:
        tomllib.loads(toml.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as exc:
        problems.append(f"{toml.relative_to(root)}: {exc}")

if problems:
    print("\n".join(problems))
    sys.exit(1)
print(f"{len(skills)} skills, {len(versions)} manifests at {next(iter(set(versions.values())), '?')}: all checks pass")
