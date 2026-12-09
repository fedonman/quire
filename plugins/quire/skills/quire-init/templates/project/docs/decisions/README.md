# Decision records

One file per decision that constrains later work, `NNNN-slug.md`, numbered in the order written. Every session reads them all, in order; a later record wins over an earlier one where it says so.

## Form

```markdown
# NNNN Title

- Date: YYYY-MM-DD
- Status: proposed
- Decided by: agent, awaiting the author

## Context

What prompted the decision, with the evidence: file paths, results files, notes and pages.

## Decision

What is decided. Number the items when the author may accept them separately. Where the author must choose, give the options, what each costs, and a recommendation.

## Consequences

What changes for later steps, which records or step files it touches, and what stays open.
```

## Status

- `proposed`: written by an agent; later steps must not act on it until the author rules.
- `accepted`: the author ruled for it, as written or with the choices recorded in the record. `Decided by` names the author and the date.
- `rejected`: the author ruled against it; the record stays, with the reason.
- `superseded by NNNN`: a later record replaced it. Never rewrite an accepted record; write a new one.

An agent may accept its own record only for choices inside its remit, such as the build toolchain (`Decided by: agent, within its remit`). Everything the standing instructions reserve to the author waits for the author.
