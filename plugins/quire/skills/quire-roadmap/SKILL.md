---
name: quire-roadmap
description: Plan a paper as numbered steps, one session each, from the accepted topic record to a submission package - write docs/roadmap/ with a step file per session (what it needs, produces and leaves for the author, then the task), the order, the dependency graph, a calendar back-scheduled from the deadline, and the rules particular to the article. Also amends the roadmap after an author's ruling, real reviews, a retarget or an acceptance. Use when asked to plan the paper, write the roadmap or the prompts, or add steps.
effort: xhigh
---

# Writing the roadmap

The roadmap turns the topic record into work a session can do without asking what was meant. Each step is one session's job with a fixed input and output, written for this article: it names the claims, results, sections, works and numbers it deals with, not just the kind of work. The phase skills carry the procedure; the step carries the specifics. A step written so that a fresh session can run it from the files alone is the goal.

Done means `docs/roadmap/README.md` and one file per step exist, the standing instructions carry the rules particular to this article, the calendar fits before `target_submit`, and the log has an entry. Go through without stopping; a plan that cannot fit the deadline goes to the author as a proposed decision record, with the cuts that would make it fit.

Read the project instructions, the standing instructions, every decision record (the topic record above all), `docs/call/limits.toml`, `docs/author.md`, `docs/topics/candidates.md` for the chosen entries, and the log.

## Modes

- **Create**: no step files yet. Write the whole roadmap.
- **Amend**: steps exist. Add, change or retire steps after an author's ruling, after real reviews arrive, after a retarget, or after acceptance. Never renumber a step that has a log entry.

## 1. Choose the steps

Start from the catalogue in [step-catalogue.md](references/step-catalogue.md), which lists the standard steps, the skill each runs, and how they vary for theory, systems, measurement, user-study, survey and position papers. Then make it this article's:

- One theory step per result the topic record lists as open, in the order the outline depends on them.
- One experiment step per evidence family, after the outline step has fixed which results the article shows. The setup step before the outline only builds the foundation and reproduces any pilot numbers the topic record relies on.
- Drafting split into groups of two or three sections by what they need: groups that need only the outline run alongside the experiments; the group that sets the voice comes first; the evidence section comes after the exhibits; front and back matter come last.
- The gate: the outline step stops for the author if a load-bearing claim did not survive the checks before it.

Number the steps `01`, `02`, ... in a valid order. In amend mode, add new steps after the last number, or with a letter (`07b`) when they must run between existing ones.

## 2. Write each step file

Follow [step-format.md](references/step-format.md). Above the rule: what the step needs, what it produces, the skill it runs, the author's part afterwards, and the cost if it uses several agents. Below the rule: the task, beginning with "Read `docs/roadmap/00-standing-instructions.md` and follow it."

Write the task with everything specific to this article: the claims by their IDs in the topic record, the works by name, the numbers to reproduce with their expected values, the parameters to fix in an experiment plan, the sections with their points. Where the outline or a theory result will decide something later, say which record will decide it, instead of guessing. Do not repeat what the skill already says.

A step that builds on an author's decision names the record. A step whose result may change the plan says what to write if it does: a proposed decision record, and a stop.

## 3. The README

Write `docs/roadmap/README.md`:

- How to use it: one step per session, through `quire-next`; every step reads the standing instructions and ends with a log entry; the author's rulings go through `quire-ruling`.
- Where things stand on today's date: what the topic record has fixed, what is still open, what exists in the repository.
- The order: a table with each step's number, title, what it needs, what it produces, and the author's part afterwards.
- The dependency graph as a small text diagram, marking steps that can run in parallel.
- The calendar: weeks back from `target_submit` (and from `registration`, if the venue closes registration earlier: the title, abstract, author list and conflicts must be settled by then), which steps each week, and the author's part each week (readings by tier, rulings, facts to supply). Leave one buffer week before the submission step for the author's own full read, on paper. If the steps do not fit, write a proposed decision record listing what to cut and stop.
- Where a step stops for the author: the stop conditions of the standing instructions, and the choices the author keeps.
- Notes: which steps use several agents and how many, which alternatives exist (another plugin's reviewer, for example).

## 4. Rules for this article

Fill the "Rules for this article" section of `docs/roadmap/00-standing-instructions.md` from the topic record: the durability rule in this article's terms, the systems that must be named with a version and a date, counting conventions every result follows, and any rule the author has given.

## Amend mode

1. Read the log and the step files to see what has run.
2. For a ruling: change only the steps not yet run whose task the ruling changes, and say in the log which lines changed and why. If a ruling removes a step's purpose, mark the step retired at the top of its file instead of deleting it.
3. For real reviews: add a step that records them (`quire-review`, real mode), then either a rebuttal step (`quire-revise`, rebuttal mode) when the venue has an author-response phase, or a step for the revision and response letter (`quire-revise`, real mode) followed by the audit and package steps the resubmission needs.
4. For a retarget: add the conversion steps the retarget record lists.
5. For acceptance: add the camera-ready step (`quire-submit`, camera-ready mode).
6. Update the README's order, graph and calendar.

## Log and report

Append a log entry titled `## <date> · Setup: quire-roadmap` with the steps written or changed. Report the number of steps, the critical path and the date it reaches submission, the author's part in the next two weeks, and the first steps that can start now.
