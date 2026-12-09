---
name: quire-audit
description: Audit a paper's integrity before submission - every citation against its note and page, every BibTeX entry against its DOI or arXiv record, every number against its results file or note, every quote word for word, the reading status of every cited work, reproduction of the results in a clean environment within a stated budget, staleness of every version-pinned system, and credit for everything inherited; fix what can be fixed and list the rest for the author. Use when asked for an integrity audit, a pre-submission check, to verify citations or numbers, or to check that results reproduce.
effort: xhigh
---

# The integrity audit

Before the article leaves, every citation, number and quote in it must trace to a source that says exactly that, and every result must reproduce. Most of what this finds is small (a page off, a rounding that moved, a claim stretched a little past its note), and each one is the kind of error a referee or a reader quotes back.

Done means every check below has run, each finding is fixed or listed for the author with a proposed wording, `docs/reviews/integrity-audit.md` holds the findings, the literature index statuses match the manuscript, and the log has an entry. Work through without stopping, except for the reproduction budget (check 6).

Read the project instructions, the standing instructions, every decision record, `docs/plan/claims.md`, and the sections.

## Checks

1. **Citations.** For each `\cite`: the key is in `docs/literature/`; its note records the claim the sentence makes, with a page or section; the sentence does not stretch that claim (a claim about one system stated of all systems, a design stated as a built system, a number from a model stated as a measurement). Update the index statuses: `cited` for works in the article, `read` or `dropped` for the rest. Run the collection checker from the `quire-literature` skill (`scripts/check_literature.py`).
2. **Reference entries.** Check each entry against its DOI or arXiv record again: every author, title, venue, volume, issue, month, year and pages, with a URL for unpublished work, in the form the venue's reference guide asks. If a preprint has been published since its intake, cite the published version. Check how each entry renders in the PDF (group authors, capitalization, long URLs).
3. **Reading.** List every cited work whose note does not say `Read by: author`.
4. **Numbers.** For each number in the text, the tables, the figures and the captions, find its results file or note, and check the value and its rounding.
5. **Quotes.** Check each quoted passage word for word against its source, with `verify_quotes.py` from the `quire-literature` skill and by reading.
6. **Reproduction.** Estimate first: from the wall-clock times in the results files, how long a full rerun takes. If it exceeds a few hours, tell the author the estimate and ask which runs to repeat; run those. In a fresh copy of `experiments/`, install from the lock file (`uv sync --frozen` or the equivalent), run the tests, run each script, regenerate the figures, and compare every output with the file the article used. Seeds are fixed, so a difference beyond what the results file's `replay` record explains is a bug; find its cause. Tests that read results files fail in a fresh copy until their scripts run; note them.
7. **Staleness.** For each version-pinned system the article names, check its current release. A dated, pinned sentence stays true, but flag every change so the author can judge whether a referee would read the sentence as out of date.
8. **Credit.** Check that the text credits each item in the topic record's inherited list, and that no credit was cut in revision.

## The report

Write `docs/reviews/integrity-audit.md`: the draft audited (commit, `make count` before and after); a summary table of findings with an ID, the finding, where it is (`file:line`), and what was done (fixed, or a proposed rewording for the author); then a section per check with the detail. Fix what is mechanical (a page number, a BibTeX field, an index status, a rounding). Put every change of wording that alters what a sentence claims to the author as a proposed rewording, unless the ledger already holds that wording.

## Log and report

Append a log entry. Report the findings by check, what was fixed, what the author must decide, and every cited work the author has not read.
