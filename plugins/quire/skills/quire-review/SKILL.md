---
name: quire-review
description: Review a paper draft as the venue's referees would, without editing it - a panel of independent reviewers shaped on the venue and its editors (domain experts, an adjacent-field expert, a practitioner, the venue's reader and editor, a devil's advocate with a fresh prior-art search) who see only the anonymized PDF text and the evidence, never our reasoning, then a meta-reviewer who merges, ranks by rejection risk and recommends; writes a review file with an empty triage field per issue. Also records real referee reports in the same format. Use when asked to review the paper, simulate peer review, or record the reviews that came back from the venue.
---

# Reviewing the draft

A review is only useful if it finds what a real referee would. Two things decide that: reviewers who know what the venue's referees know, and reviewers who have not read our own reasoning. An agent that has seen the decision records and the plan inherits their blind spots. This skill builds the panel, isolates it, and turns its reports into issues the author can triage one by one.

Done means `docs/reviews/review-N.md` holds the meta-review, every merged issue with an empty `Author:` field, and every referee's report as a record; scratch scripts the referees ran are kept beside it; the decisive claims of the meta-review have been checked in this session; the manuscript is unchanged; and the log has an entry. Work through without stopping.

Read the project instructions, `docs/call/cfp.md` (the editors), `docs/call/author-guidelines.md`, and `docs/author.md` (the review mode). Do not read the decisions, plan or theory files into the reviewers' prompts.

## Modes

- **Simulated**: the panel below.
- **Real**: the venue's decision has come back. Record it (see the last section).

## What the reviewers get, and what they do not

Prepare the inputs in the session scratchpad:

- the PDF text as the venue's referees will see it: when `review_mode` in `docs/call/limits.toml` is anonymous, build the review copy with `make review` and use `pdftotext -layout build/review.pdf -`; otherwise `build/main.pdf`;
- each table transcribed row by row, since pdftotext scrambles tables, and each figure as an image;
- the length figures from `make count`;
- `docs/call/cfp.md` and `docs/call/author-guidelines.md`;
- read access to the sources a referee could look up: `docs/literature/pdfs/`, `paper/references.bib`, and `experiments/` without its `plans/` folder, so that a reviewer can check a claim against its source or rerun a number.

Withhold everything that carries our own reasoning: `docs/decisions/`, `docs/plan/`, `docs/log.md`, `docs/theory/`, `docs/topics/`, `docs/roadmap/`, earlier reviews, the LaTeX sources (their comments name ledger rows and records), `experiments/plans/` (they cite records and ledger rows), and in `docs/literature/` the notes, the index, `novelty.md`, `reading-list.md`, `verification.md` and `questions.md`, whose "Bears on" lines and verdicts are our view of the prior art. Say in the review file what each reviewer had and what none had. If proofs live in a supplement the venue will receive, give it to the reviewers as the venue will.

## The panel

Shape the panel on the venue and the article. A typical panel of six:

1. **The core expert**: a researcher in the article's main field. Are the results correct as stated? Is the credit to prior work accurate and sufficient? If an editor or guest editor works where a credited work was done, review as that reader would.
2. **The adjacent expert**: a researcher in the field the article borrows from or speaks to. Are its terms used correctly? Would a referee from that field accept the definitions?
3. **The practitioner**: someone who builds the systems the article describes. Are the practical facts right? Is anything impossible to build or deploy?
4. **The venue's reader and editor**: would this venue's reader follow it? Does it meet the venue's rules (length, structure, exhibits worth their cost) and fit the call?
5. **The devil's advocate**: make the strongest case that the contribution is folklore, overclaimed or already published, using the literature notes and a fresh search with technical terms only (no title, no author name).
6. **The meta-reviewer**, after the other five: merge duplicates, rank every merged issue by how likely it is to cause rejection, check the decisive ones against the evidence, and recommend as the venue's referees would (accept, minor revision, major revision, reject).

Each reviewer returns a recommendation and numbered issues; each issue names the passage (quoted), the problem, why it matters, and a suggested fix.

In Claude Code with the Workflow tool, run the five reviewers in parallel and the meta-reviewer after them; without it, one subagent each; with neither, run them one at a time, each with a fresh read of only its inputs. Another installed reviewer (such as a plugin's simulated review panel) can replace the panel if it is set to the venue's citation style and limits; isolate its inputs the same way.

## Check what decides the outcome

Before writing the file, check the meta-review's decisive claims yourself: rerun a number a reviewer computed, read the page a reviewer quotes against the claim. Say in the file which you confirmed. Numbers the reviewers computed in scratch are leads, not evidence, until a script in `experiments/` reproduces them. Works a reviewer names that are not in `docs/literature/` cannot be cited until they go through the intake.

Keep any scripts the reviewers ran in `docs/reviews/review-N-scripts/` with a README saying what each computes, which issue quotes it, and that they are unvetted.

## The review file

Write `docs/reviews/review-N.md` in the format in [review-format.md](references/review-format.md): the header (date, draft reviewed with its commit and counts, method, what each reviewer had, what none had), the cautions for the triage, the triage instructions, the meta-review, every merged issue with an empty `Author:` field, and the referees' reports unedited.

## Real reviews

When the venue's decision arrives, save the decision letter and each report verbatim in `docs/reviews/real-N.md`, with the date, the decision, the deadline for the revision, and the editor's instructions. Then add the issues in the same format: one per point each referee raises, numbered by referee (R1.1, R1.2, ...), each with the passage, the problem as the referee states it, and an empty `Author:` field. Do not merge real referees' points; the response letter answers each one where it was raised. Note where points from different referees overlap.

## Log and report

Append a log entry: how the panel ran (agents, tokens if known, time), what each reviewer had, the recommendations, the counts of issues by risk, what was checked in-session. Report the recommendation, the high-risk issues in a line each, which issues bear on accepted records (accepting them will need a new record), and that the author must triage every issue before the revision.
