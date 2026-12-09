---
name: quire-experiments
description: Produce a paper's computational or empirical evidence - set up a pinned experiment environment with a small library and tests, reproduce pilot numbers, estimate the cost of large runs, then for each experiment family write the plan before running, run one script per experiment ID into results files with full metadata, and summarize what the data show and do not show. Also covers artifact builds for systems papers and study protocols for human-subject work. Use when asked to set up experiments, reproduce a number, run an experiment family, or build the prototype a paper evaluates.
effort: xhigh
---

# Producing the evidence

A number enters the article only from a results file that says which script, versions, parameters and seeds produced it. That rule makes the experiments reproducible, makes the integrity audit possible, and keeps the drafts from quoting a number someone remembers. This skill builds the place those files come from and fills it.

Done means what the step asks for exists: in setup mode, a pinned environment, a library with tests that pass, reproduced pilot numbers and cost estimates; in run mode, a plan written before running, the scripts, the results files, the summary, and the claim ledger updated. The log has an entry. Work through without stopping, except at the stop conditions of the standing instructions: a pilot number that does not reproduce and touches a claim, or a result that contradicts a claim.

Read the project instructions, the standing instructions, every decision record, the outline record and `docs/plan/claims.md` if they exist, the theory files the step names, and `experiments/README.md`.

## Modes

- **Setup**: the environment, the library, the tests, the pilots, the cost estimates. For a systems paper, also the artifact itself, built in milestones with tests.
- **Run**: one experiment family, from plan to summary.
- **Plan** (human participants): the protocol, consent material and data plan, for the author to take to ethics review. Nothing that involves a participant runs before the author records the approval.

## Setup

### The environment

Set up `experiments/` as a project with a lock file kept in the folder: with `uv` for Python (`uv init`, `uv add <pkg>==<version>`), or the language's equivalent. Pin every package whose behaviour a number depends on, at the version the pilots or the topic record used. If the system interpreter has no wheels for a pin, pin the newest interpreter that has them. Never install globally.

### The layout

- `experiments/<lib>/`: a small library holding everything two scripts would share.
- `experiments/scripts/<ID>.py`: one script per experiment ID. IDs are a letter per family and a number: `P` for pilots, `T` for theory checks, then one letter per evidence family the roadmap names.
- `experiments/results/`: outputs, each with a metadata header. Copy [templates/results.py](templates/results.py) into the library and set its package list; it records the script, plan, versions, parameters, seeds, date, machine, commit and wall-clock time, and a `replay` field for anything an adaptive rule decided at run time.
- `experiments/plans/`: one plan per family.
- `experiments/tests/`.
- `experiments/README.md`: how to run everything, and a table of IDs with what each produces and the plan that governs it.

### The tests

Test what everything else rests on before anything runs at scale: counts that match a closed form, invariants that must hold across variants, a known published value reproduced, a single-case behaviour checked against an independent tool. Mark slow tests so the fast suite stays fast.

### The pilots

Pilot scripts from the topic search are records: leave them unchanged and rewrite their logic properly in the library. Read each pilot first and write down exactly what it computes; labels attached after the fact are often wrong. Then reproduce each number the topic record relies on, and report a table: expected value, reproduced value, match or not. When a value differs, find out why before reporting: a different rule, a different setting, a bug in the pilot, or a bug in your code. If the difference touches a claim, write a proposed record and stop.

### The cost

Time the small cases and extrapolate the large ones. Later steps choose between exhaustive and restricted searches, or decide sample sizes, from these estimates, so record them in the log with the machine.

## Run

### 1. Write the plan first

Write `experiments/plans/<family>.md` in the format in [plan-format.md](references/plan-format.md) before running any script of the family. It fixes the system under test, every parameter with its source, the variants and baselines, the metrics, the sample sizes and interval method, the seeds, the cost, the checks, and what the summary reports. Do not let it assume what the experiment is meant to decide. Prototype runs in a scratch directory to size the work are fine; say so in the plan, and take no number from them.

After results exist, the plan changes only to fix a bug or to apply an author's ruling, recorded as a numbered change at its end.

### 2. Run and check

Implement each ID as a script that uses the library and writes its results file. Before the large runs, reproduce a known number with the new code. Run long jobs in the background with checkpoints, so an interruption costs a batch, not the run. Record wall-clock times.

Never change a parameter after seeing a result to make an effect larger, and never drop a variant because its result is inconvenient. Report what you measure, whatever its size and sign. A small or negative effect is a finding; say what follows from it.

### 3. Summarize

Write `experiments/results/<family>-summary.md`: the tables the article and the exhibits will read, every estimate with its interval, and a paragraph on what the data show and what they do not (the systems, settings, sizes and baselines that were not tested). Copy numbers from the results files; do not round in a way that changes a comparison.

Update the status and evidence of the matching rows of `docs/plan/claims.md`, naming the results file for each.

## Systems papers

Build the artifact in milestones the roadmap names, each with tests and a short design note in `experiments/README.md`. If the artifact lives in its own repository, add it as a git submodule under `experiments/`, or at least pass its checkout to `make_metadata(..., artifacts={"<name>": "<path>"})` so every results file records its remote and commit. Evaluation families then compare against named baselines on stated workloads, with the baselines' versions pinned and configured as their authors recommend; say so in the plan. If the venue runs artifact evaluation, keep the build reproducible from the lock file and a single script from the start.

## Human participants

The protocol, the consent material and the data plan (what is collected, how it is anonymized, where it is stored, when it is deleted) go to the author as a proposed record. Ethics approval is the author's to obtain; record its reference in `docs/author.md` when given. A pilot with a few participants precedes the main study. Preregister the analysis plan where the field expects it.

## Log and report

Append a log entry with every number produced and the results file that holds it, the wall-clock times, and anything not run and why. Report the key results with their intervals, any reproduction that failed, and what the author must rule on.
