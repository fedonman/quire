# Outline record format

```markdown
# NNNN Outline, exhibits and reference set

- Date: <date>
- Status: proposed
- Decided by: agent, awaiting the author

## Context

### The gate: what survived
<The half-page summary: each claim and its standing, the exact form of each result, the open questions answered, what prior art took away.>

## Decision

### The idea the parts share
<If the article has parts or cases: the one idea, and the shape every part takes (for example, each ends by saying what must be checked and what must be recorded). Omit for a single-thread article.>

### Sections

#### 1. Introduction (<how it opens, per the template>): <budget> words
- Point: <the section's one point>
- P1: <the paragraph's point>. Evidence: <ledger IDs, keys with claim numbers, experiment IDs>.
- P2: ...

#### 2. <HEADING IN THE TEMPLATE'S STYLE>: <budget> words
- Point: ...
- P1: ...

<one block per section>

#### Budget

| Part | Words |
|---|---|
| Body | ... |
| Exhibits (<n> at <charge>) | ... |
| Title block and abstract | ... |
| References (<n> at about 30) | ... |
| Biographies and acknowledgments | ... |
| Margin for revision | ... |
| Total | ... against <target_max> |

### Exhibits
<Each figure: its panels, what each plots, the results file it reads. Each table: rows and columns, and where it sits. Listings: inline, what each shows, and why inline (a float would cost the venue's charge).>

### Worked examples
<Each example, what it shows, and which step builds it.>

### Reference set
| # | Key | The claim it supports | Section |
|---|---|---|---|
<at most the venue's limit>

Reserve: <keys, each with what it would replace>.

### Credit
<Where each inherited item from the topic record is credited.>

### Results shown, stated, or left out
<Each result and its treatment, with the reason.>

## Consequences

- <Changes to later steps: experiments to run or drop, exhibits, drafting groups.>
- <What the author must still supply.>
- This record wins where it differs from the topic record or earlier records; they are not rewritten.
```
