# Review file format

`docs/reviews/review-N.md` for a simulated review, `docs/reviews/real-N.md` for the venue's reports. `quire-status` counts the empty `Author:` fields, so keep each one on its own line as `- Author:`.

```markdown
# Review N: simulated peer review of the draft

- Date: <date>
- Draft reviewed: <commit>, `make count` <figures>
- Method: <the panel, how it ran, how many agents>
- What each referee had: <the inputs>
- What no referee had: <the withheld folders and files, and why>

Cautions for the triage:
- Numbers the referees computed in scratch, and where their scripts are; none can enter the article until a script in `experiments/` reproduces it.
- Works the referees named that are not in `docs/literature/`.
- Claims of the meta-review checked in this session, and what the check found.

How to triage: mark each merged issue's `Author:` field `accept`, `reject: <reason>` or `defer`. The revision acts only on these marks.

## Meta-review

**Recommendation: <accept | minor revision | major revision | reject>.**

| Referee | Expertise | Recommendation | Issues |
|---|---|---|---|

### Summary for the editor
<What the article argues, its real strengths, its decisive weaknesses.>

## Merged issues

### M1. <The issue in one line>

- Rejection risk: <high | medium | low>. Meta verdict: <agree | partly agree | disagree>. From: <R1.3, R4.2>.
- Passage: <section, and the quoted words>
- Problem: <what is wrong>
- Why it matters: <the consequence for acceptance or for a reader>
- Suggested fix: <what would answer it>
- Author:

### M2. ...

## Referee reports

### R1: <expertise>
<The report as returned, unedited, each issue naming the merged issue that carries it.>
```

For real reviews, keep the same issue fields, numbered by referee (`R1.1`), without merging, and put the decision letter and the revision deadline at the top.
