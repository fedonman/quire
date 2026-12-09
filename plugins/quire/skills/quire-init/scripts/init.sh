#!/usr/bin/env bash
# Lay out a paper repository for the Quire skills in the current directory.
# Safe to re-run: nothing already present is overwritten. --skip <path> leaves
# out template files under <path> (for a project that already has its own).
set -euo pipefail

agent_target=claude
use_git=1
skips=()
while [ "$#" -gt 0 ]; do
  case "$1" in
    --target)
      [ "$#" -ge 2 ] || { echo "--target needs claude or codex" >&2; exit 2; }
      agent_target=$2
      shift
      ;;
    --target=*) agent_target=${1#*=} ;;
    --no-git) use_git=0 ;;
    --skip)
      [ "$#" -ge 2 ] || { echo "--skip needs a path, such as docs/roadmap" >&2; exit 2; }
      skips+=("${2%/}")
      shift
      ;;
    --skip=*) v=${1#*=}; skips+=("${v%/}") ;;
    -h|--help) sed -n '2,5p' "$0"; echo "usage: init.sh [--target claude|codex] [--no-git] [--skip PATH ...]"; exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
  shift
done

case "$agent_target" in
  claude) instructions=CLAUDE.md ;;
  codex) instructions=AGENTS.md ;;
  *) echo "unknown target: $agent_target (expected claude or codex)" >&2; exit 2 ;;
esac

here=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
templates="$here/templates/project"

# The paper lives in the current folder, which may sit inside a larger
# repository (a thesis repo with one folder per paper). Never move to its root.
root=$(pwd)

say() { printf '  %s\n' "$*"; }

echo "quire init in $root"

if [ "$use_git" = 1 ] && ! git rev-parse --git-dir > /dev/null 2>&1; then
  git init -q -b main
  say "initialised a git repository (branch main); nothing committed"
elif top=$(git rev-parse --show-toplevel 2>/dev/null) && [ "$top" != "$root" ]; then
  say "inside the repository at $top; laying out here, in $root"
fi

skipped_by_flag() { # skipped_by_flag <relative path>
  local s
  for s in "${skips[@]+"${skips[@]}"}"; do
    case "$1" in "$s"|"$s"/*) return 0 ;; esac
  done
  return 1
}

# Copy file by file and skip whatever is already there, so a second run never
# clobbers a file somebody has edited. `cp -n` warns on newer GNU coreutils.
created=0
skipped=0
while IFS= read -r rel; do
  case "$rel" in
    PROJECT.md|gitignore) continue ;;
  esac
  if skipped_by_flag "$rel"; then
    continue
  fi
  if [ -e "$rel" ]; then
    skipped=$((skipped + 1))
    continue
  fi
  mkdir -p "$(dirname "$rel")"
  cp "$templates/$rel" "$rel"
  created=$((created + 1))
done < <(cd "$templates" && find . -type f | sed 's|^\./||' | sort)
say "layout: $created files written, $skipped already present and left alone"
[ "${#skips[@]}" -gt 0 ] && say "left out by request: ${skips[*]}"

# The project instructions, named for the agent that reads them.
if [ -e "$instructions" ]; then
  say "$instructions already exists, left alone; compare it with the template in quire-init"
else
  sed "s/{{INSTRUCTIONS_FILE}}/$instructions/" "$templates/PROJECT.md" > "$instructions"
  say "wrote $instructions; its {{...}} placeholders are filled by quire-init and quire-venue"
fi

# .gitignore: create it, or add the lines it lacks.
if [ -e .gitignore ]; then
  added=0
  while IFS= read -r line; do
    case "$line" in ''|'#'*) continue ;; esac
    if ! grep -qxF "$line" .gitignore; then
      printf '%s\n' "$line" >> .gitignore
      added=$((added + 1))
    fi
  done < "$templates/gitignore"
  say ".gitignore existed; added $added missing lines"
else
  cp "$templates/gitignore" .gitignore
  say "wrote .gitignore (build outputs, experiment environments, caches)"
fi

# The tools the later skills rely on. Missing ones are reported, not installed.
missing=()
for tool in latexmk texcount pdftotext pdfinfo; do
  command -v "$tool" > /dev/null 2>&1 || missing+=("$tool")
done
if ! python3 -c 'import sys, tomllib; sys.exit(sys.version_info < (3, 11))' 2> /dev/null; then
  missing+=("python3>=3.11")
fi
if [ "${#missing[@]}" -gt 0 ]; then
  say "missing tools: ${missing[*]} (TeX Live and poppler-utils provide the first four)"
else
  say "found latexmk, texcount, pdftotext, pdfinfo and Python 3.11 or newer"
fi
for tool in uv latexdiff pandoc; do
  command -v "$tool" > /dev/null 2>&1 || say "optional tool not found: $tool"
done
