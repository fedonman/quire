# Topic record format

The topic record is the decision every later step reads first. It is the author's decision; the agent drafts it from the chosen candidate and the author's words.

```markdown
# NNNN Topic and thesis: <working title>

- Date: <date>
- Status: accepted
- Decided by: author, <how: chose entry N, combined entries N and M, brought their own thesis>

## Context

Where the topic came from (`docs/topics/candidates.md`, entry numbers, or the author's own idea), what the author asked of it (for example, which candidates would age best), and why this one.

## Decision

Working title: "<title>", within the venue's title limit. Alternatives: "<title>".

### Thesis

The claim the article defends, in a paragraph. If the article has two halves, say what makes them one argument.

### Claims and credit

What the article claims as new, numbered for later reference (N1, N2, ...):
- ...

What it credits up front as inherited, each with the work it comes from (I1, I2, ...):
- ...

### Durability rule

What must stay true for the argument to hold after the next release of any tool it mentions, and how current systems may appear (dated, version-pinned examples, never the thing graded).

### Scope

In scope: ...
Out of scope: ...

### Evidence

What establishes each claim (proof, experiment family, study, construction), with the tools, and which claim each piece supports.

### Exhibits

How many figures and tables the venue's budget allows, and what each one shows.

## Consequences

- Open checks to settle before the outline is fixed, each with what follows if it fails (for example: "if the tighter bound fails, the article states the weaker one and says why"). Give a date.
- Pilot numbers that must be reproduced before they are relied on.
- Risks to report as measured whatever their size (an effect that may turn out small).
- Pressure on the limits: reference count, length, exhibits.
- The prior-art search to rerun for the chosen thesis, with the works to start from.
- The outline will be recorded separately, once the checks are done.
- The candidates file remains as background; where it differs from this record, this record wins.
```
