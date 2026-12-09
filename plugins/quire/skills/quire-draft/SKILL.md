---
name: quire-draft
description: Write a paper's prose section by section from the outline record, the claim ledger and the style sheet - one point per paragraph, citations only from the literature notes, numbers only from results files, \pending markers where evidence is missing, each section within its budget. Modes for body sections, the evidence section (filling every answerable pending marker), and the front and back matter (introduction, conclusion, title, abstract, biographies and acknowledgments from the author's facts). Use when asked to draft, write or rewrite a section of the paper.
effort: xhigh
---

# Drafting

The outline has already decided what each paragraph says and what evidence it uses. Drafting turns those lines into prose a reader of this venue can follow, without adding claims, numbers or citations the plan does not hold. The prose rules in the project instructions apply to every sentence.

Done means each section the step names is written, within 10% of its budget, every claim is in the ledger, every missing number is a visible `\pending{...}` marker, `make count` has run, and the log has an entry with each section's count against its budget. Work through without stopping.

Read the project instructions, the standing instructions, every decision record, `docs/plan/claims.md`, `docs/plan/style-sheet.md`, the outline record's lines for the sections, and the sections already drafted (for voice). When a section is not the first drafted, match the terms and voice of what exists; the first group of sections sets them.

## How to write each section

1. Re-read the section's lines in the outline record and its rows in the ledger. Re-read the note of every work it cites.
2. Write the paragraphs in the order the outline gives. Each paragraph makes one point and opens with it. Write prose, not lists, unless the venue's style calls for a list.
3. Cite where the venue's style puts citations, using only keys in the outline's reference set and only for claims their notes record. A claim that is not in the ledger needs a row first: add it, with its evidence and status, and mention it in the report.
4. Where a number comes from evidence that does not exist yet, write `\pending{<ID>: <what>}`, for example `\pending{E2: speedup at 64 cores}`. Never guess a number.
5. Count the section (`texcount -1 -sum sections/<file>.tex` from `paper/`) and stay within 10% of its budget. If you cannot, say what you would cut; do not overrun.
6. Read the section back against the writing rules and the style sheet, run the style checker on the file (`python3 -I tools/stylecheck.py sections/<file>.tex` from `paper/`), and fix what fails.

Explain the field's ideas in the terms of the venue's reader, using the style sheet's analogies and no others. Credit inherited work at the point of use, as the outline says. Name moving systems with their version and date.

When `review_mode` in `docs/call/limits.toml` is double-anonymous, write as the review copy must read from the first draft: cite the authors' own earlier work in the third person, and write nothing that names the authors, their institution or their code repository. Author-only material (biographies, acknowledgments, the code link) goes inside the `\ifreview\else ... \fi` switch in `main.tex`.

## Mode: body

The sections the step names, by the procedure above. If the article has parts with a shared shape, end each part with its shared closing statement from the style sheet.

## Mode: evidence

Read the experiment summaries and plans, the exhibits, and the sections drafted so far. Then:

- Describe the setup briefly: what was run, at which sizes, with which parameters and their sources, the versions, the sample sizes, and how intervals were computed.
- Call out each exhibit in the order it appears, in the venue's form.
- Report each result with its interval. If an effect is small, say so, and say what follows from it; the argument should not rest on an effect larger than the one measured.
- Close with what the data do not show: the settings, sizes, systems and baselines not tested.
- Copy every number from a results file, and add the file to the ledger row. Do not round in a way that changes a comparison.
- Code and data availability is the author's decision (`docs/author.md`); leave `\pending{code availability}` until it is recorded.

Then search every section for `\pending` and fill each marker the results now answer. List the markers left, with the reason each remains.

## Mode: front and back

Build the PDF and read its full text first (`make`, then `pdftotext -layout build/main.pdf -`). These parts promise what the body delivers, so they come last.

- **Introduction**: the length and shape the venue expects (two or three paragraphs for a magazine; a contributions paragraph or list where the venue's papers have one). It sets out the situation concretely, with dated examples; states the thesis as the topic record and the gate kept it; says what the reader gets; and credits what is inherited in a sentence or two. No rhetorical question, and no section-by-section roadmap unless the venue's papers have one.
- **Conclusion**: what the venue asks for. Where it asks for lessons or future directions, write those, not a summary. Refer to exhibits sparingly.
- **Title**: within the title limit, free of the words the project instructions rule out. Put two or three candidates to the author with a reason for each, set the best in `\title{}`, and propose it as a decision record; the title is the author's.
- **Abstract**: last, from the finished body. Within the venue's limit, with no citations or math where the venue forbids them, and every acronym defined at first use.
- **Biographies, affiliations, acknowledgments, funding**: only from `docs/author.md`. Write the venue's template for each with a `\pending{}` marker for every missing fact, and list in the report what the author must supply. Never invent a fact, and never fill one from a web search about the author. Repeat for every co-author.

## Log and report

Append a log entry with each section's count against its budget, ledger rows added, and `\pending` markers left. Report the counts, the rows added, and anything the author must read or supply.
