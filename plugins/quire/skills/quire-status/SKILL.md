---
name: quire-status
description: Report where a paper stands - which roadmap steps are done, which can run now and which wait, the decision records and review issues awaiting the author, the claim ledger, the literature and what the author has read, pending markers, the manuscript against its limits, and the days to the deadline. Read-only. Use when asked where the paper stands, what is next, what is waiting on the author, or for a status of the paper.
---

# Where the paper stands

This skill changes nothing. It reads the repository and says what is done, what can run next, and what waits on the author, so that the author can act on it in a minute.

## 1. Run the script

Resolve `<quire-status>` to the directory containing this `SKILL.md`, then run from anywhere in the paper repository:

```bash
python3 -I "<quire-status>/scripts/status.py"
```

It reads the step files (in `docs/roadmap/`, or `docs/prompts/` or `docs/steps/` in an adopted project; pass `--roadmap <folder>` when the project instructions name another), `docs/log.md`, `docs/decisions/`, `docs/plan/claims.md`, `docs/literature/`, `docs/reviews/`, `docs/author.md`, `docs/call/limits.toml` and `paper/`. A step is done when its latest log entry with an `Outcome` line says `complete` (an entry with no such line, from an older log, counts as done); a step whose entry says `stopped` is shown as stopped. A step is ready when every step its `Needs` line names is done. When `paper/build/main.pdf` exists it also runs `paper/tools/limits.py` on the last build without rebuilding. `--json` gives the same figures for other tools.

## 2. Add what the script cannot see

Read the latest log entries and the `Needs the author` lines that are still open. The script only knows that a step is ready by its dependencies; a step whose `Needs` line names a ruling ("and the author's ruling on the record step 03 proposes") is ready only if that record is accepted. Check those by hand.

## 3. Report

Lead with what needs the author, in the order it blocks work:

1. decision records awaiting a ruling, and which steps each one holds up;
2. review files with untriaged issues;
3. readings: cited works the author has not read, and the tier of the reading list due now;
4. author facts still pending, when a step that needs them is near.

Then the steps that can run now (more than one if the graph allows them in parallel), the days to the target date, and whether the critical path still fits. End with the manuscript's state in one line: pending markers and the limits.

Keep the report to about fifteen lines. Do not start a step; the author runs `quire-next` for that.
