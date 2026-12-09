---
name: quire-revise
description: Revise a paper on the issues the author accepted from a simulated or real review - stop if any issue is unmarked, plan by section, do the evidence work first through the literature intake and planned experiments, write decision records for changes of scope, edit within each section's budget, recheck style, and write the response; for real reviews, a point-by-point response letter and a change-marked PDF; for a conference's author-response phase, a rebuttal within its word limit. Use when asked to revise the paper, address the review, act on the triage, write the response to referees, or write a rebuttal.
effort: xhigh
---

# Revising

The author's triage decides what changes. The revision acts on every issue marked `accept`, leaves the rest alone, and records why each accepted issue is answered the way it is. Changes that touch a claim, the outline, the results shown or the reference set are the author's, so they go through decision records like everything else.

Done means every accepted issue is answered in the manuscript or explained in the response, the evidence each answer needs exists through the normal routes, every change of scope has a record, each section is within its budget, the mechanical checks pass on every changed paragraph, the response file exists, `make count` is within the limits, and the log has an entry. Stop before editing if any issue has no mark; ask for the missing marks, naming the issues.

Read the project instructions, the standing instructions, every decision record, the review file, `docs/plan/`, and the sections.

## Modes

- **Simulated**: the issues of a simulated review (`docs/reviews/review-N.md`). Steps 1 to 5.
- **Real**: a journal-style revision after the venue's reports (`docs/reviews/real-N.md`). Steps 1 to 5, and the response letter.
- **Rebuttal**: a conference's author-response phase. The manuscript does not change; see the last section.

## 1. Plan before editing

Group the accepted issues by section. For each, note:

- what the answer is, and where it goes;
- whether it needs new evidence: a literature intake, a theory check, an experiment;
- whether it needs a decision record: anything that changes a claim, the outline, the results shown, or the reference set;
- what it costs in words, and where in the same section the words come from.

## 2. Evidence first

Do the evidence work through the normal routes before writing a word of the answer: works through the intake (`quire-literature`), checks and experiments with a plan and results files (`quire-experiments`, `quire-theory`). A number a referee computed enters only once a script reproduces it.

## 3. Records

Write a proposed record for each change of scope, naming the review issues it follows. Apply it to the draft if the author's acceptance of those issues already implies it, and say so in the record's status line ("proposed; applied to the draft because the author accepted M3 and M5"). The author can still rule against it.

## 4. Edit

Keep each section within its budget: when an answer adds words, find the cut in the same section. Update the ledger and the style sheet as the text changes. Keep the shared shape of the parts if the outline gives one.

Then run `make style` on the changed files and fix what the mechanical checks flag in changed paragraphs. Run `make count`.

## 5. The response

Write the response beside the review file, named for it: `docs/reviews/review-N-response.md` for `review-N.md`, `docs/reviews/real-N-response.md` for `real-N.md`. For each accepted issue, what changed and where (section and the new wording, briefly), or why the answer is partial. List the deferred and rejected issues with the author's reason, unchanged.

### For real reviews

Also write the response letter the venue expects, in `docs/submission/response-N.md` (and its LaTeX or Word form if the venue asks for one):

- a short opening to the editor, with the main changes;
- every referee point, quoted, followed by the answer and where the change is in the revised manuscript (section, and page or line in the change-marked PDF);
- a courteous, specific tone: agree where the referee is right, show the change; where you disagree, give the evidence, not adjectives.

Build the change-marked PDF with `make diff REV=<commit of the submitted version>` from `paper/`, and copy `build/diff.pdf` to `docs/submission/diff-N.pdf`, since `build/` is not kept. Check that every point in the letter matches the manuscript.

## Rebuttal

Many conferences give the authors a few days to answer the reports, in a fixed number of words, before the decision, with no change to the paper. The limit is `[response] rebuttal_words` in `docs/call/limits.toml`.

1. Work from the author's marks on `docs/reviews/real-N.md`. Rank the points by how much each could move a referee's score: factual misreadings first, then missing evidence you already have, then questions of scope.
2. Answer with evidence the article or the repository already holds: a number from a results file, a page of a cited work, a sentence of the paper the referee missed. Promise a change only if the author agrees to make it in the final version, and list those promises.
3. Write `docs/submission/rebuttal-N.md`: a short opening, then one paragraph per point answered, each naming the referee and point (R2.3). Count it (`wc -w`) against the limit; cut the weakest answers first, never the corrections of fact.
4. Do not edit the manuscript. Record the promised changes in the log under "For later steps".

## Log and report

Append a log entry with the issues answered, partly answered and left, the records written, the evidence added, and the `make count` figures. Report the same in a few lines, and what the author must rule on.
