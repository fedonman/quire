---
name: quire-init
description: Set up a repository for writing a research paper with the Quire skills - the docs/ tree for the call, decisions, literature, roadmap and log, the paper/ build with length and style checkers, the project instructions, and the author-facts file. Use when asked to start a new paper, set up a paper repo, run quire init, or adopt Quire in an existing paper project.
effort: xhigh
---

# Setting up a paper repository

One script lays out what is the same for every paper. What is left needs the author's idea in front of you: the project summary, and the facts only the author knows.

Done means the script has run, the project instructions say what the article is about, `docs/author.md` holds every fact the author has given, the log has its first entry, and the report is in front of the author. Go through without stopping, with one exception: if the request does not say what the paper is about, ask for that once, in a sentence or two, before step 3.

## 1. Run the script

If the folder already holds a paper project, do step 2 first, then come back here with the `--skip` paths it gives.

Resolve `<quire-init>` to the directory containing this `SKILL.md`, then run, from the folder that will hold the paper (an empty folder, a folder inside a larger repository such as a thesis repo, or the root of an existing project):

```bash
bash "<quire-init>/scripts/init.sh" --target <agent>
```

Use `claude` as the target in Claude Code and `codex` in Codex. The target names the project instructions file: `CLAUDE.md` or `AGENTS.md`. Every Quire skill calls it "the project instructions". The layout goes in the current folder, never in the root of an enclosing repository. Add `--skip <path>` once per template path the project already covers (for example `--skip docs/roadmap`).

It prints what it did, line by line:

- initialises git if the folder is not inside a repository (it commits nothing);
- writes the layout: `docs/call/limits.toml`, `docs/decisions/README.md`, `docs/literature/` with its index, `docs/roadmap/00-standing-instructions.md`, `docs/log.md`, `docs/author.md`, and `paper/` with a placeholder `main.tex`, the `Makefile`, `tools/limits.py`, `tools/stylecheck.py` and `tools/stylecheck.toml`;
- writes the project instructions from the template, or leaves an existing file alone;
- creates `.gitignore`, or adds the lines it lacks;
- reports missing tools. `latexmk`, `texcount`, `pdftotext`, `pdfinfo` and Python 3.11 or newer are needed; `uv`, `latexdiff` and `pandoc` are optional.

Nothing already present is overwritten, so it is safe to run again.

## 2. Adopting an existing project

When the folder already holds a paper or its own conventions, map before you add. Read its instructions file, its folders and its build, and keep what it has: a different folder for the steps, its own log, its own word counter. For each template path the project already covers, pass `--skip <path>` to the script, so no second copy is made. Then write a short line in the project instructions saying where the Quire skills should look instead (for example "Quire steps folder: `docs/prompts/`; log entries say Prompt NN"). `quire-status` finds step files in `docs/roadmap/`, `docs/prompts/` or `docs/steps/` by itself, and takes `--roadmap <folder>` for any other; `quire-next` passes the folder this line names.

## 3. Fill the project instructions

The template carries `{{...}}` placeholders. Fill the one this step can fill and leave the rest to the skills named in them:

- `PROJECT_SUMMARY`: two or three sentences on the article's idea, its type if known, and the venue and deadline if known. Write "venue not chosen yet" rather than guessing one.
- `LIMITS_TABLE`, `MANUSCRIPT_CONVENTIONS`, `READER` and `VENUE_STYLE` are quire-venue's. Leave them as they are.

The writing rules in the template are Quire's house style, the same in every paper. Keep them unless the author says otherwise, and record any change in `docs/author.md` under the writing preferences, in the project instructions, and in `paper/tools/stylecheck.toml`.

## 4. Record the author's facts

Fill `docs/author.md` with every fact the author has given in this conversation or that the repository already records: names, affiliations, roles, funding, the review mode they want, whether a preprint may appear, where code will be released, whether the article counts toward a degree. Date each one. Leave everything else `pending`. Never fill a field from a guess, a web search about the author, or another project's files.

These questions surfaced late in earlier papers and forced rework: the affiliation the work should count toward, the review mode (double-anonymous review changes the figures' file names, the code links and the supplement), where code and data go, and the venue's policy on disclosing AI use. Asking early costs nothing. List them in the report under what the author can answer when convenient; do not wait for the answers.

## 5. Log and report

Append the first entry to `docs/log.md`:

```
## <date> · Setup: quire-init
- Changed: <what the script wrote, and the placeholders filled>
- Results: none
- Not done or failed: <missing tools, if any>
- Needs the author: <the pending facts in docs/author.md, grouped>
```

Then report in a few lines. Lead with what the author may want to act on: missing tools, and the facts still pending. Then the next step:

- no venue chosen, or the call not yet recorded: `quire-venue`;
- venue recorded but no topic record in `docs/decisions/`: `quire-topic`;
- both recorded: `quire-roadmap`.
