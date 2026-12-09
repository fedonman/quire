# Step catalogue

The standard steps, in a typical order. Every roadmap has the ones marked *always*; the rest depend on the kind of evidence the topic record calls for.

## Foundations (run in parallel where the graph allows)

| Step | Skill | When | Produces | Author afterwards |
|---|---|---|---|---|
| Literature and prior art | `quire-literature` (full) | always | notes, PDFs, BibTeX entries and index rows for every work the article may cite; `novelty.md`; `reading-list.md`; `verification.md` | read tier 1; rule on any claim marked lost or narrowed |
| Experiment setup and pilots | `quire-experiments` (setup) | computational evidence | `experiments/` with a pinned environment, a library, tests, reproduced pilot numbers, cost estimates for the large runs | rule on any number that failed to reproduce |
| Theory: <result> | `quire-theory` | a result the topic record lists as open | `docs/theory/<slug>.md`, the check scripts and results, a proposed record on what the article may claim | accept or amend the record |
| Study design and ethics | `quire-experiments` (plan) | human participants | protocol, consent material, data plan, preregistration draft | obtain ethics approval; nothing runs before it |
| Artifact build: <component> | `quire-experiments` (setup) | systems papers | the system or prototype with its tests, as milestones | review the design |
| Search protocol and screening | `quire-literature` (systematic) | surveys and systematization papers | databases, queries, inclusion and exclusion criteria, screening log, extraction table | rule on the criteria |

## The gate

| Step | Skill | When | Produces | Author afterwards |
|---|---|---|---|---|
| Gate and outline | `quire-outline` | always | the gate summary, the outline record (sections, paragraphs, budgets, exhibits, reference set), `docs/plan/claims.md`, `docs/plan/style-sheet.md`, section stubs | approve the outline |

## Evidence

| Step | Skill | When | Produces | Author afterwards |
|---|---|---|---|---|
| Experiments: <family> | `quire-experiments` (run) | one per family the outline shows | a plan written before running, scripts, results files, `<family>-summary.md`, ledger statuses | nothing, unless it stops |
| Exhibits | `quire-exhibits` | always, unless the article has none | figures as vector PDFs with their scripts, tables, listings, captions | nothing |

## Drafting

| Step | Skill | When | Produces | Author afterwards |
|---|---|---|---|---|
| Draft: <sections> | `quire-draft` (body) | groups of two or three sections | prose within each section's budget, `\pending` where numbers are missing | read them; the first group sets the voice |
| Draft: evidence | `quire-draft` (evidence) | after the exhibits | the evidence or evaluation section; every answerable `\pending` filled | nothing |
| Draft: front and back matter | `quire-draft` (front and back) | always, last | introduction, conclusion, title, abstract, biographies and acknowledgments from `docs/author.md` | supply missing facts; rule on the title |

## Registration

| Step | Skill | When | Produces | Author afterwards |
|---|---|---|---|---|
| Registration | `quire-submit` (register) | the venue closes registration before the deadline | a provisional title and abstract from the outline, the author list, conflicts and subject areas, ready for the portal | register |

## Finishing

| Step | Skill | When | Produces | Author afterwards |
|---|---|---|---|---|
| Integration and length | `quire-integrate` | always | one coherent draft within the limits, with margin | read the whole draft |
| Style audit | `quire-style` | always | `docs/reviews/style-audit.md` and its edits | nothing |
| Simulated review | `quire-review` (simulated) | always | `docs/reviews/review-N.md`, no edits | triage every issue |
| Revision | `quire-revise` | after triage | the revised draft, `review-N-response.md`, records for any change of scope | nothing |
| Integrity audit | `quire-audit` | always | `docs/reviews/integrity-audit.md` | read every cited work still marked agent-read |
| Submission package | `quire-submit` | always | `docs/submission/checklist.md`, the archive, the review build, answers for the portal | run the publisher's checks; submit |

A buffer week before the submission step is for the author's own full read.

## After submission (added in amend mode)

| Step | Skill | Produces |
|---|---|---|
| Record the reviews | `quire-review` (real) | `docs/reviews/real-N.md` in the triage format |
| Author response | `quire-revise` (rebuttal) | `docs/submission/rebuttal-N.md` within the venue's word limit; no change to the manuscript |
| Revise and respond | `quire-revise` (real) | the revised draft, the response letter, the change-marked PDF |
| Audit and package again | `quire-audit`, `quire-submit` | as above, for the resubmission |
| Camera-ready | `quire-submit` (camera-ready) | the de-anonymized final version and the publisher's forms |
| Retarget | `quire-venue` (retarget), then conversion steps | the new venue's call and limits, and the conversion |

## How the kinds of paper differ

- **Theory with computational checks**: theory steps before the outline settle each open result and check it exhaustively or numerically; experiments after the outline produce the exhibits. Plan a proof supplement if the venue has no room for proofs.
- **Systems**: artifact-build steps with milestones and tests come first; evaluation families compare against named baselines on stated workloads; the submission step adds an artifact package if the venue runs artifact evaluation.
- **Measurement and data**: a data-collection step with provenance and licences; an analysis plan fixed before the analysis; families by question.
- **User studies**: the ethics approval is the author's and gates every step that touches participants; a pilot study precedes the main study; the data plan covers anonymization.
- **Surveys and systematization**: the literature steps are the evidence. A protocol step fixes databases, queries and criteria before screening; extraction feeds a taxonomy that is the main exhibit.
- **Position and perspective**: literature and argument; any illustrative experiment is small and stated as an illustration.
