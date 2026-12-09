# Candidate format

`docs/topics/candidates.md` opens with four short sections, then the table, then one section per entry.

```markdown
# Candidate topics: <starting question>

Compiled <date>. <One line on the author's decision, added after the choice.>

## How the list was produced

The phases that ran, how many agents each, how many raw ideas, how many survived the merge, the checks, the ranking, the critic and any follow-up. Where the raw output is.

## Caveats

- Every candidate failed at least one check as first stated, or say otherwise. The entries are the repaired versions: hypotheses that survived one adversarial pass, not results.
- Pilot numbers come from unreviewed scripts in `pilots/`; reproduce them before relying on them.
- Where the search budget ran out, and which sources nobody has read.
- Moving targets: tools, standards and proposals that changed during the search, with dates.

## How the entries relate to the starting question

A few lines grouping the entries by the part of the question each answers.

## Summary

Scores run from 1 to 5: novelty, soundness, feasibility, venue fit, impact. Effort is in person-weeks; <N> weeks remain before the deadline.

| # | Working title | The article in one sentence | Scores | Weeks |
|---|---|---|---|---|
```

Each entry:

```markdown
## <n>. <Working title, within the venue's title limit>

### Summary
Two or three sentences a reader outside the field can follow.

### Thesis
The claim the article defends, in one paragraph.

### What is new
Each claim the article would make as new, and what it inherits, with credit.

### Closest prior work
Each work with its identifier (DOI or arXiv), what it does, and what it does not do.

### Method
How the article would establish each claim: proof, measurement, construction, study.

### Evidence and exhibits
What the evidence is, the exhibits it needs, and what fits the venue's exhibit budget.

### Tools and licences
Software, data and hardware it needs, with licences and versions.

### Outline
Sections with a line each.

### Main risk and mitigation
What most likely kills it, and the fallback.

### Verification
What each verifier found and what was repaired: prior art, premises, feasibility.
```

Ideators use the same entry headings, without Verification, when they return ideas.
