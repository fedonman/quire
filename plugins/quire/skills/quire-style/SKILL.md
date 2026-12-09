---
name: quire-style
description: Audit a paper draft against the venue's style rules and the project's writing rules, and fix what fails without changing what it says or breaking the limits - run the mechanical checker and read each candidate, run the humanizer pass where installed, give the PDF text to a context-free reader from the venue's audience and fix where they lose the thread, and write the audit report. Use when asked for a style audit, a style pass, to check the writing, or to make the prose read less generated.
effort: xhigh
---

# The style audit

The mechanical rules (banned words, dashes, signposting, number style, spelling, call-outs) are cheap to check and expensive to miss in front of an editor. The harder test is a reader from the venue's audience who has none of our context. This skill does both, and keeps every change inside the meaning, the citations and the word budget.

Done means every candidate the checker lists has been read and fixed or kept with a reason, the humanizer pass and the reader test have run and their findings are handled, `docs/reviews/style-audit.md` lists each finding and what was done, `make count` is within the limits, and the log has an entry. Work through without stopping.

Read the project instructions (writing rules and venue style), the standing instructions, `docs/plan/style-sheet.md`, and `paper/tools/stylecheck.toml`.

## 1. Mechanical checks

From `paper/`, run:

```bash
python3 -I tools/stylecheck.py --summary sections
python3 -I tools/stylecheck.py sections
```

Each line is a candidate with its file and line. Read each one in context: "first" may be ordinal, "below" a comparison, a serial-comma hit a pair. Fix what fails. Where a candidate stays, note why (a technical term, a stative passive, a numeral that is a symbol's value). The checker covers the banned words and constructions, dashes, bold and lists in the body, signposting, "e.g." and "i.e." outside parentheses, spelling, equation-reference form, figure and table call-outs, unsupported "first", "only" and "significantly", numbers in words and numerals, the style sheet's terms to avoid, passive candidates, serial commas, and headings.

Check by reading what a script cannot: call-outs in order of first appearance; headings in the template's form; a passive where the agent exists and matters.

If the venue's rules call for a check the configuration lacks, add it to `stylecheck.toml` under `[[custom]]` and say so in the report.

## 2. The humanizer pass

If the `humanizer` skill is installed, run it on a copy of each section in the session scratchpad, never on the file itself, and compare the copy with the original. Take changes one at a time, and accept one only if it keeps the meaning, the citations and the LaTeX intact, and adds no words.

## 3. The reader test

Give a fresh agent the PDF text (`pdftotext -layout build/main.pdf -`) and nothing else: no repository access, no notes, no plan. Tell it to read as the venue's reader would (for a general computing magazine, for example, a software engineer who knows compilers but not the article's field) and to list:

- each sentence where it lost the thread;
- each term used before it was explained;
- each step in the argument it could not follow.

Fix what it lists, within each section's budget: a definition placed where the term first appears, a missing premise stated, a sentence split. Items you decline (for the budget, a required credit or caveat, a proof that lives in a supplement) go in the report with the reason.

## 4. The report

Write `docs/reviews/style-audit.md`: the date and the draft audited (commit, `make count`); a table of findings by check, with the file and line, and what was done; the humanizer changes accepted; the reader's list and what was done with each item; and what was not fixed, with the reason. Run `make count` and put the before and after figures in the report.

## Log and report

Append a log entry with the counts of fixes by kind, the reader-test numbers, and the `make count` figures. Report the same in a few lines, and anything the review step should expect.
