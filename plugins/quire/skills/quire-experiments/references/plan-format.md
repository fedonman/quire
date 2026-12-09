# Experiment plan format

`experiments/plans/<family>.md`, written before any script of the family runs. It is what keeps a result honest: the parameters, metrics and sample sizes are fixed before anyone sees a number.

```markdown
# Plan for <the family>: <IDs>

- Written by: agent, step NN, <date>, before any <family> script ran.
- Governs: <scripts, results files and the summary this plan covers>
- Rule: this file is not changed after results exist, except to fix a bug or to apply an author's ruling. Each change is recorded under "Changes after the first run", numbered, with what it changed, why, and which results it affects.
- Sources of the design: <the records, theory sections and notes it follows, by name>

## 1 The system under test
What is built or run, exactly: inputs, generators, versions, and anything kept identical across variants.

## 2 Parameters and their sources
Every parameter with its value and its source (a note and page, a record, a measurement). No parameter without a source or a stated reason.

## 3 Variants and baselines
Each variant and what distinguishes it. Each baseline and why it is the fair comparison. Do not let the plan assume a result that the experiment is meant to decide.

## 4 Metrics
What is measured, in which unit, and how it is computed. For each claim in the ledger this family supports, the metric that bears on it.

## 5 Sample sizes and intervals
How many runs, shots or participants, and the stopping rule. The interval method (Wilson, Clopper-Pearson, bootstrap, ...) and the target width. Anything an adaptive rule decides at run time is written to the results file so a rerun can replay it.

## 6 Seeds
The seeds, and how each run derives its own.

## 7 Cost
The estimated wall-clock time of each run, from a timed small case, and the machine.

## 8 Checks
The tests that must pass before the large runs: invariants across variants, a known value reproduced, a closed form matched.

## 9 What the summary reports
The tables and the figures' data, in the form the exhibits step will read.

## Changes after the first run
1. <date>, <what changed>, <why>, <results affected>.
```
