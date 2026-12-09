---
name: quire-integrate
description: Make a drafted paper read as one article and bring it within the venue's limits with margin - read the built PDF end to end, list terminology drift, repetition, missing or signposted transitions, paragraphs with more or less than one point, claims missing from the ledger, undefined acronyms and leftover pending markers, fix them with the smallest change, then cut to length in a fixed order without touching credit, conditions or limitations. Use when asked to integrate, tighten, cut to length, or make the draft cohere.
effort: xhigh
---

# Integration and length

Sections drafted in separate sessions drift apart: the same concept gets two names, the same point is made in the introduction and again in the conclusion, a transition leans on "as discussed above". This skill reads the article as a reader will, in one pass, fixes what does not hold together, and then cuts it to length.

Done means the problems list is written and each item fixed or explained, `make count` reports the total within the limits with the margin below (for a word limit, at or below `target_max`; for a page limit, the pages with some slack), the reference count is within its limit, any cut that touches content has a proposed record, and the log has an entry. Work through without stopping.

Read the project instructions, the standing instructions, every decision record, the outline record, `docs/plan/claims.md` and `docs/plan/style-sheet.md`.

## 1. Read before editing

Build the PDF and read its full text (`make`, then `pdftotext -layout build/main.pdf -`), title to biography, as one text. Keep a copy of the sections as they were in the session scratchpad. Before changing anything, list:

- one concept under two names, or two parts making the same kind of statement in different shapes;
- transitions that lean on signposting, and transitions that are missing;
- material said twice (the usual case: a point made in the introduction and again in the conclusion, or a table's content repeated cell by cell in the text);
- paragraphs that make more than one point, or none;
- claims the text makes that are not in the ledger, and ledger claims the text no longer makes;
- acronyms not defined at first use in the abstract and in the body, and people named without their full names at first mention where the venue requires it;
- numbers that differ between text, tables, figures and captions;
- any remaining `\pending` marker.

## 2. Fix

Fix each problem with the smallest change that works. Bring terms into line with the style sheet. Add a ledger row for a claim the text makes that the evidence supports, and remove the text of a claim it does not. Update the style sheet when the fix settles a term.

## 3. Cut to length

Cut in this order, and stop as soon as the article fits:

1. repetition;
2. sentences that restate their paragraph;
3. detail an exhibit already carries;
4. second examples;
5. whole paragraphs the argument can stand without.

Never cut credit to inherited work, the conditions on a result, or a limitation. If a cut removes a section's point or a reference, write a proposed record naming what goes and why, and update the outline record's reference set only once the author accepts it. If the reference count exceeds the limit, do the same.

## 4. Check

Run `make count` and `make style`. Check the PDF: exhibits after their first call-out, no overfull lines that hide text, no line ending in a broken math expression.

## Log and report

Append a log entry: the problems found and what was done with each, a table of each section's count against its budget, the final `make count`, and any candidate cuts left unmade. Report the totals, any proposed record, and that the author should read the whole draft now.
