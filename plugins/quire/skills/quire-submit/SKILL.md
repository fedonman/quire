---
name: quire-submit
description: Prepare a paper for submission to its venue, or for publication after acceptance - final front matter and biographies from the author's facts, the venue's disclosure policies quoted for the author to answer, keywords from the venue's taxonomy, the anonymized review build when the review is anonymous, a clean final build within every limit, a source archive tested by building it from scratch, a supplement if any, a draft cover letter, and a checklist of every portal step. Camera-ready mode restores what anonymization removed and prepares the publisher's final files. Use when asked to prepare the submission, package the paper, make the review build, or prepare the camera-ready version.
effort: xhigh
---

# The submission package

The portal asks questions only the author can answer, and the publisher runs checks that fail on things nobody reads: a name in a PDF's metadata, a figure file named after its author, a stray `\pending`. This skill prepares everything up to the portal, tests it, and writes down every portal step with its status. It never submits, never signs in, and never writes a disclosure or a statement in the author's name.

Done means the review build and the full build exist and pass every limit, the archive builds from a clean directory, `docs/submission/checklist.md` lists every portal step with its status and every question the author must answer, and the log has an entry. Stop to ask the author only for what `docs/author.md` lacks and the portal needs; ask all such questions at once.

Read the project instructions, the standing instructions, every decision record, `docs/author.md`, `docs/call/` (guidelines, policies, limits), and the integrity audit.

## Modes

- **Register**: the venue closes registration before the deadline. Put a provisional title and abstract, drafted from the outline record and the topic record, to the author as a proposed record (both are the author's), collect the author list, conflicts of interest with the program committee and the subject areas from the author, and write the portal's registration fields in `docs/submission/checklist.md`. The final abstract may change within the venue's rules; note them.
- **Submit**: the first submission, or a resubmission after revision.
- **Camera-ready**: the article is accepted.

## Submit

1. **Front matter.** The final title, authors and affiliations, the venue's article-type and special-issue markings, running heads. No `\pending` marker remains anywhere: `make final` fails while one does. Keep the macro's definition; a later revision may need it.
2. **Biographies and affiliations**, in the venue's format, only from facts in `docs/author.md`.
3. **Disclosures.** Quote, in the checklist, the venue's current policies from `docs/call/policies.md` (fetch them again if older than a month): use of AI-generated content, conflicts of interest, funding, data and code availability. For each, ask the author what to disclose and where. Do not write a disclosure yourself; place the author's text where the policy says.
4. **Keywords.** Save the taxonomy the guidelines name (ACM CCS, the IEEE taxonomy, the journal's own list) in `docs/call/`. Propose at least three terms with a reason each, for the author to confirm.
5. **Review mode.** When `review_mode` in `docs/call/limits.toml` is anonymous, make the review build with `make review` (it writes `build/review.pdf`, checks it against the limits, and prints its metadata). Check that it has:
   - no author names or affiliations in the author block, no biographies or acknowledgments;
   - no link that identifies the authors: code and data either "released on publication" or through an anonymizing service, as the author chooses;
   - neutral figure file names in any source uploaded for review;
   - no author name in the PDF metadata of the build or of any figure (`pdfinfo`, and the `hyperref` options);
   - no sentence that identifies the authors or their institution, and self-citations in the third person;
   - every supplement held to the same rules.

   Write in the checklist what to restore at acceptance.
6. **Prior publication.** Ask whether any part has appeared or been submitted elsewhere, including as a preprint, a thesis chapter or a workshop paper. Record the answer for the portal. A public preprint can break an anonymous review; if one exists, put the review-mode choice back to the author.
7. **Final build.** From `paper/`: `make distclean && make final` (every limit, and no pending marker), then `make review` if the review is anonymous. For a page-limited venue, the review PDF is the one whose pages count. Check that every limit passes, figures are vector PDFs with the required names, no overfull box hides text, references are ordered as the style requires, and any supplement builds and still matches its sources.
8. **Archive.** Assemble, in a scratch directory, what the venue asks for: usually `main.tex`, `sections/`, `references.bib`, the generated `.bbl`, the class and style files, and `figures/` (for an anonymous review, the review sources with neutral figure names). Zip it into `docs/submission/`, unpack the zip in an empty directory, and build it there. Copy the PDFs that will be uploaded into `docs/submission/` too: `build/` is wiped by `make distclean` and never kept, while `docs/submission/` is the record of what was sent. Keep supplements out of the archive when the venue takes them as separate uploads.
   If the venue runs artifact evaluation, prepare the artifact package as its call describes: the code at a pinned commit (with every system under test the results files' `artifacts` field names), the lock file, one script that reproduces the article's results, the expected outputs, and a README with the time and hardware each run needs.
9. **Cover letter**, if the venue asks for one: a draft in `docs/submission/cover-letter.md` for the author to edit, with facts only from `docs/author.md` and the article.
10. **Checklist.** Write `docs/submission/checklist.md`: each portal step and its status, the publisher's own checker (for example the IEEE LaTeX Analyzer) for the author to run, the article type or special issue to select, each upload and its file, the keywords, the review mode, the disclosures, suggested or opposed reviewers if the portal asks (the author's choice), and the deadline.

## Camera-ready

1. Restore what the review build removed: the author block, biographies, acknowledgments, figure names, and the code and data links. The code and data release (for example a Zenodo DOI) is the author's action; insert the DOI they give.
2. Switch the template to its final mode and apply the publisher's final instructions (copyright line, received and accepted dates, ORCID, funding statement).
3. Update the literature: preprints in the reference list that have since been published are cited in their published form.
4. Run the integrity audit's citation, number and quote checks again on every passage changed since submission.
5. Build, check every limit, archive and test the archive as above.
6. List in the checklist the forms the author must sign (copyright or licence transfer, open-access agreement) and the page-proof deadline.

## Log and report

Append a log entry with the builds made, their `make count` figures, the archive's path and test, and the open questions. Report what is ready, what the author must answer or run, and the deadline.
