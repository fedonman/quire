---
name: quire-outline
description: Hold the gate and fix the paper's structure - summarize which claims survived the literature, theory and pilot checks and stop if a load-bearing one did not, then write the outline as a decision record (sections, one point each, a line per paragraph with its evidence, word budgets derived from the limits, exhibits, reference set, where credit goes), the claim ledger, the style sheet, and the section stubs. Use when asked to outline the paper, fix the structure, write the claim ledger or style sheet, or decide what the article shows.
effort: xhigh
---

# The gate and the outline

Everything before this step tests the topic; everything after it writes the article. The outline is where the two meet: it fixes what the article says, in what order, with what evidence, at what length, so that the drafting steps only have to write. It is also the last cheap moment to change course, so it starts with an honest account of what survived.

Done means the gate summary is written, the outline record is proposed, `docs/plan/claims.md` and `docs/plan/style-sheet.md` exist, every section has a stub wired into `main.tex`, `paper/tools/stylecheck.toml` carries the style sheet's terms to avoid, and the log has an entry. Stop only at the gate (step 1).

Read the project instructions, the standing instructions, every decision record, the log entries of the foundation steps, `docs/literature/novelty.md`, the findings of any question track the literature step ran, the theory files, the experiment setup's results, `docs/call/limits.toml`, `docs/author.md` (co-authors cost biography words), and the author guidelines on structure.

## 1. The gate

Write a half-page summary for the author, at the head of the outline record's Context:

- each claim the topic record lists as new, and where it stands now (stands, narrowed, lost), with the evidence;
- the exact form of each result the article will state, from the accepted theory records;
- the answer to each factual question the topic record left open;
- anything prior art took away, and anything the author has not yet ruled on.

If a load-bearing claim is lost, or an open question came back against the thesis, stop here and put the options to the author (with `AskUserQuestion` in Claude Code). Do not outline around a hole.

## 2. The budget

Derive the body budget from the limits before choosing sections.

For a word limit, start from `target_max` in `limits.toml` and subtract: the exhibits at the venue's charge each; the title block and abstract; the references at about 30 words each (measure from the current `.bbl` if there is one); the biographies and acknowledgments if they count (about 150 words per author); and a margin of about 250 words that revision will use up. What remains is the body.

For a page limit, measure the template: build a stub page of body text and count its words, then budget in words per section from the pages left after figures, tables and references.

Write the arithmetic into the record, and check it with `make count` once the stubs exist.

## 3. The outline record

Write the outline as a proposed decision record, in the format in [outline-record.md](references/outline-record.md). It gives each section its heading in the template's style, its single point, one line per paragraph (the paragraph's point and its evidence: a citation key with the note's claim number, an experiment ID, a theory result), and its budget. It also settles:

- **How the parts hold together.** If the article has two halves or several cases, it states the one idea they share and gives them a shared shape: the same kind of closing statement, the same terms, an exhibit that brings them together.
- **The exhibits.** Each figure's panels and data source, each table's rows and columns, any inline listing, within the venue's exhibit budget.
- **The worked examples**, and which step builds each.
- **The reference set**: at most the venue's limit, each key with the claim it supports, plus a reserve list. Choose by what the argument needs and prefer peer-reviewed versions. Under a tight reference limit, do not cite two works for one point; without one, follow the venue's practice (a related-work paragraph may group several works per point).
- **Credit**: a related-work section, or credit at the point of use plus one or two sentences in the introduction. Short articles favour the second.
- **Results**: which the article shows, which it only states, and which it leaves out.

The record is the author's to approve; every later step follows it.

## 4. The claim ledger

Write `docs/plan/claims.md` in the format in [ledger-format.md](references/ledger-format.md): one row per claim the article will make, with an ID, the claim in one sentence, its section, its evidence, and its status. The outline's paragraph lines name these rows. Drafting steps write only claims that are in the ledger; a step that needs a new one adds a row first and says so.

## 5. The style sheet

Write `docs/plan/style-sheet.md` in the format in [style-sheet-format.md](references/style-sheet-format.md): one term per concept with the terms to avoid, the notation and how each symbol is typeset, every acronym with where it is first defined in the abstract and in the body, how version-pinned systems are named, units and how the template sets them, the analogies the article uses to explain ideas to its reader, the phrases of the shared shape, and the things not to write.

Copy the terms to avoid into `avoid` in `paper/tools/stylecheck.toml`, so `make style` flags them.

## 6. The stubs

Create one file per section in `paper/sections/`, named for the section's subject. Each holds its heading and, as comments, its point, its paragraph lines and its budget. `\input` them into `main.tex` in order. Check that `main.tex` defines `\pending`. Build with `make`; it stops with "missing \item" until the first citation exists, which is expected. Run `make count`.

## Log and report

Append a log entry. Report the gate in three lines, the section list with budgets, the reference count against the limit, and what the author must approve.
