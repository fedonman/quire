# Claim ledger format

`docs/plan/claims.md`. Every claim the article makes, one row each. `quire-status` counts the last column, so keep the status words.

```markdown
# Claim ledger

Every claim the article makes, one row each. Written by step NN (<date>) with the outline record, whose paragraph lines name these rows.

Rules:
- A drafting step writes only claims that are in this ledger. If it needs a new one, it adds a row first, with its evidence and status, and says so in its report.
- Evidence is a citation key with the claim number in its note and the page; or an experiment ID with its results file; or a decision record or theory section for the article's own definitions and proofs.
- Status is one of:
  - supported: the evidence exists and says what the row says;
  - pending an experiment: the number comes from a family not yet run; drafts write `\pending{...}` until then;
  - pending the author's reading: the note supports the row, but the work is marked `Read by: agent`;
  - pending the author's ruling on NNNN: a proposed record puts the row's wording to the author; drafts must not use the row until the ruling;
  - dropped from the text: the article no longer makes the claim (say which step dropped it and why).
- Steps that produce evidence update the rows their results settle, and add the results file.
- Numbers are copied from the results files or notes named.

| ID | Claim | Section | Evidence | Status |
|---|---|---|---|---|
| L-1.1 | <one sentence, as the article will say it> | 1 | <key claim 3 (p. 4); E1, results/E1.json> | supported |
```

IDs are `L-<section>.<n>`. A row keeps its ID when the claim moves; add the new section to the Section column and a dated note in the Claim cell when a later step changes its wording.
