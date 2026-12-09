# Step file format

`docs/roadmap/NN-slug.md`. Two parts separated by a horizontal rule. The part above is for the author; the part below is the session's task. `quire-next` and `quire-status` read the header fields, so keep their names.

```markdown
# NN Title

- Needs: <step numbers, and rulings: "05, and the author's ruling on the record step 03 proposes">. "nothing" when it needs nothing.
- Produces: <files and folders, results by ID>
- Skill: <quire-skill> (<mode>)
- Your part afterwards: <what the author must do before the steps that depend on this one>
- Parallel: <steps it can run alongside, if any>
- Cost: <only for steps that use several agents: "a workflow of at most eight agents">

---

Read `docs/roadmap/00-standing-instructions.md` and follow it.

## Goal

What this step settles for the article, in a paragraph, naming the claims, results or sections by their IDs.

## Steps

Numbered, specific to the article. Each names the inputs (files, works, records) and the exact outputs. Expected values to reproduce are stated with their source.

## <Record | Report>

What the step must put to the author: the proposed decision record and its title, or the report's table.
```

A retired step keeps its file, with a first line under the title: `Retired <date>: <why>, by <record or ruling>.`

## Example

An experiment step for a systems paper, shortened. Note how much of it is particular to the article: the families, the parameters, the records that fixed them, and what the summary must hold.

```markdown
# 05 Throughput experiments

- Needs: 03. The outline record fixes which results the article shows.
- Produces: experiments E1 and E2, their results files, and `experiments/results/E-summary.md`.
- Skill: quire-experiments (run)
- Your part afterwards: nothing, unless the session stops for you.
- Parallel: 06, 07

---

Read `docs/roadmap/00-standing-instructions.md` and follow it.

## Goal

Produce the throughput evidence for claim N2 of the topic record, as the outline record fixes it:
- E1: throughput of the batched write path against the two baselines the outline names, at 1 to 64 client threads, on the three workloads of `0004`.
- E2: tail latency (p99 and p99.9) of the same runs, with the background compaction schedule held fixed, as `0005` item 2 requires.

## Steps

1. Write `experiments/plans/E.md` before running anything. It fixes the system under test (the artifact at the commit the setup step tagged), the baselines with their versions and the configurations their authors recommend, the workloads and their sources, the thread counts (1, 2, 4, ..., 64), the warm-up and measurement windows, the repetitions per point (enough that each 95% interval is narrower than 5% of its estimate, bootstrap over repetitions), the machine, and the seeds. Do not let the plan assume which design wins.
2. Run E1 and E2 as scripts in `experiments/scripts/`. Before the large runs, reproduce the single-thread number from the setup step's pilot.
3. Write `E-summary.md`: the throughput and latency tables with intervals, the speedup over each baseline per workload, and what the data do and do not show (other hardware, other workloads). The speedup may be small on the read-heavy workload; report what you measure.

## Report

Update the matching rows of `docs/plan/claims.md`. Report each speedup with its interval.
```
