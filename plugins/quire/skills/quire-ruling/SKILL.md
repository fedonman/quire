---
name: quire-ruling
description: Record the author's ruling and carry it through the paper repository - accept, amend or reject proposed decision records item by item, mark review issues, store facts the author supplies, or add a rule the author sets, then update every step not yet run, ledger row, plan, theory status and style file the ruling changes, and log it. Use when the author accepts or rejects a decision, chooses an option, triages a review, supplies biography or funding facts, or gives a new rule for the writing.
effort: xhigh
---

# Recording the author's ruling

Proposed records, review issues and pending facts hold work up until the author speaks. When the author does, the ruling has to reach every file that depends on it, or a later session will act on the old state. This skill records the ruling where it belongs and then follows it downstream.

Done means the ruling is recorded verbatim in substance, every file it changes is updated, nothing it does not change has been touched, the log has a `(continued)` entry, and the report lists what changed and what is still open. Go through without stopping; if the ruling is ambiguous about a record item, ask once, naming the item and the options.

Read the project instructions, the standing instructions, every decision record in order, the latest log entries, and the roadmap README before you edit.

## 1. Pin down what was ruled

Write down, before editing, each thing the author ruled on and the answer:

- a decision record, as a whole or item by item: accepted as proposed, accepted with an option chosen, accepted with the author's own wording, rejected (with the reason), or left open;
- review issues: `accept`, `reject: <reason>` or `defer` for each, including rulings given as ranges ("accept M1 to M24, defer the rest");
- facts: names, affiliations, roles, degrees, interests, funding, thanks, review mode, release plans, disclosures;
- a rule for the writing or the work ("no 'owe' or 'contract'", "cite the published version of a work whenever one exists").

Keep the author's words where they matter. Do not widen a ruling: "accept item 2" leaves items 1 and 3 as they were.

## 2. Record it

- **Records.** Set the status line (`accepted`, `accepted for items 1 and 2; item 3 open`, `rejected`) and `Decided by: author, <date>`, and record the options chosen in the item they belong to. Apply wording the author gave. Never rewrite an accepted record to reverse it: a reversal is a new record that marks the old one `superseded by NNNN`. A record still `proposed` may be rewritten when the author asks for changes before accepting it.
- **Review issues.** Fill each `Author:` field, and note when and how the mark was given.
- **Facts.** Put each in `docs/author.md` with the date. If the manuscript already has a `\pending` marker for that fact and the step that owns the passage has run, fill it in, keeping to the venue's form for biographies and affiliations.
- **Rules.** Add a writing rule to the project instructions' writing section, to `docs/plan/style-sheet.md` under the things not to write, and to `paper/tools/stylecheck.toml` (`banned` or `avoid`). Search the manuscript for what the rule now forbids. Fix wording that is not reserved to the author; where the fix touches something the author decides, such as the title or a heading, propose a record with options.

## 3. Carry it downstream

Ask of each consequence the record lists, and of each file below, whether the ruling changes it:

- **Steps not yet run.** Edit only the lines whose task the ruling changes, and note in the log which lines and why. If the old text would send a session against the ruling or outside the reference set, fix that too and say that it went past the record's list. If a ruling removes a step's purpose, retire it (a first line `Retired <date>: <why>, by <record>`).
- **Steps already run.** Do not edit their files. If their output must change, say so; `quire-roadmap` in amend mode adds the step that changes it.
- **The claim ledger.** Rows marked "pending the author's ruling on NNNN" take the accepted wording and their new status.
- **Theory files, `novelty.md`, experiment plans.** Status lines name the ruling; a plan records the change as a numbered change, since plans are frozen after results.
- **The style sheet and the outline record.** Reference set, terms, budgets.
- **The roadmap README.** Order, graph and calendar, when the ruling adds, removes or reorders work.

Where a later record conflicts with an earlier one, the later one wins; write that in the later record rather than editing the earlier.

## 4. Log and report

Append an entry to `docs/log.md`, titled for the step whose output the ruling concerns, or `Ruling: <what>` when it concerns no step (the venue choice, a record from set-up, facts given before the roadmap exists):

```
## <date> · Step NN (continued): author ruling on <NNNN | review N | facts | rule>
- Outcome: complete, when the ruling lets a stopped step count as finished; otherwise leave the line out
- Changed: <each file, and what changed in it>
- Results: <none new, or the counts that moved, such as make count>
- Not done or failed: <anything the ruling asked that could not be done here>
- Needs the author: <what is still open: items left open, rulings now due>
```

Commit only if the author asks, with the message `step NN.post: <what>`.

Report what was recorded, what changed downstream, what is still open, and which steps the ruling has made ready.
