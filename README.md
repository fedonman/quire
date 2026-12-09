# Quire

Skills for Claude Code and Codex that take a research paper from an idea to a published article: choosing the venue and the topic, setting up the repository, planning the work as numbered steps, building and verifying the literature, producing the evidence, drafting within the venue's limits, reviewing, revising, auditing, and preparing the submission. A quire is a gathering of leaves folded together to make up a manuscript.

The skills come from writing one peer-reviewed article this way, from topic search to submission package, and they keep the habits that made that work hold up:

- Every claim in the article has a row in a claim ledger that names its evidence: a literature note with a page, a results file with its script, versions and seeds, or a proof.
- Nothing is cited, quoted or counted from memory. A citation needs a note that records the claim with its page; a number needs a results file.
- The author decides the venue, the topic and thesis, the claims, the results shown, the outline, the title, the reference cuts and every disclosure. A session that reaches one of those writes a proposed decision record and stops.
- Each step runs in its own session, reads every decision record and the latest log entries first, and ends with a log entry, so no session depends on another's memory.
- Experiment plans are written before anything runs, and effects are reported whatever their size and sign.
- Reviewers never see our own reasoning; they get what a referee would get.

## Installing

### Claude Code

```
/plugin marketplace add fedonman/quire
/plugin install quire@quire
```

From a local checkout, give the folder instead: `/plugin marketplace add /path/to/quire`.

### Codex

```bash
codex plugin marketplace add fedonman/quire
codex plugin add quire@quire
```

## How it works

Quire works on two layers.

- **Phase skills** (`quire-literature`, `quire-experiments`, `quire-draft` and the rest) say *how* a kind of work is done. They are the same for every paper.
- **Step files** in `docs/roadmap/` say *what* to do for this paper: which works to read, which experiments to run with which parameters, which sections to draft and what each must say. `quire-roadmap` writes them from the paper's topic record, the venue's limits and the deadline, so every paper gets its own.

The number and kind of steps follow from the paper. A systems paper for a page-limited conference might get:

```
01 literature        02 artifact build      03 gate and outline
04 evaluation: throughput                   05 evaluation: latency
06 exhibits          07 draft: design and implementation
08 registration (title, abstract and conflicts before the abstract deadline)
09 draft: evaluation 10 draft: front and back            11 integration
12 style audit       13 simulated review    14 revision      15 audit    16 submission
```

It has no theory steps because nothing needs proving, and a registration step because the venue closes abstract registration early. A theory-heavy magazine article would get a theory step per open result and no registration step.

## Writing a paper, step by step

Steps 1 to 4 run once each, in order, and set the paper up. From step 5 on, three commands do the work: `/quire-next`, `/quire-ruling` and `/quire-status`. In Codex, ask for a skill by name with a `$` prefix, such as `$quire-init`.

### 1. Set up the repository

Make an empty folder (or a folder inside a larger repository, such as a thesis repo), start Claude Code there, and run:

```
/quire-init <your idea in a sentence or two>
```

It lays out `docs/` and `paper/` (with `make count` and `make style`), writes the project instructions (`CLAUDE.md`, or `AGENTS.md` under Codex), the author-facts file `docs/author.md`, and the first log entry, and reports any missing tools.

Your part: fill in `docs/author.md` when convenient (names, affiliations, funding, the review mode you want, where code will be released), or tell the session the facts and it records them. Nothing in that file is ever guessed.

### 2. Choose the venue

```
/quire-venue find a venue for this
/quire-venue <venue name, or the URL of a call for papers>
```

With no venue, it compares a shortlist (scope, limits, deadline, review mode, cost) and asks you to choose. With a venue, it saves the call and guidelines verbatim in `docs/call/`, writes the limits, deadlines and review mode into `docs/call/limits.toml`, and sets `paper/` up on the venue's template.

Your part: choose the venue, if it searched.

### 3. Fix the topic

```
/quire-topic <a starting question or area>
/quire-topic sharpen: <the thesis you already have>
```

The first form is an open search: it surveys the field, generates candidate articles, puts each through checks for prior art, soundness and feasibility, ranks them, and asks you to choose. It uses several agents and costs more. The second form only puts your thesis, and a few variants of it, through the checks. Either way your choice becomes the topic record: the thesis, what the article claims as new, what it credits, the scope, the evidence plan, and the checks still open. If you answer later, in a new session, run `/quire-topic I choose entry 3` (or a combination) and it writes the record.

Your part: choose the topic.

### 4. Plan the work

```
/quire-roadmap
```

It writes `docs/roadmap/README.md` (the order, the dependency graph, and a calendar counted back from the deadline) and one step file per session, written for this paper.

Your part: read the README and check that the calendar fits your weeks.

### 5. Run the steps

```
/quire-next
```

It runs the next step that is ready, with the skill the step names, and ends with a log entry and a short report of what you need to do. Run `/clear` between steps, so each one starts in a fresh session the way a new session would; every step reads the decision records and the log first, so nothing is lost. To run a named step, give its number: `/quire-next 07`.

To let it carry on by itself, say `/quire-next keep going until something needs me`. It then runs the steps one after another, each in its own subagent, and stops at the first one that needs you.

### 6. Answer when a step stops

A step stops when it reaches something that is yours to decide: a claim that prior work already makes, an outline to approve, a title, a review to triage. It writes a proposed decision record and tells you. Answer with:

```
/quire-ruling accept 0006, option B on item 4
/quire-ruling accept M1 to M24, defer the rest
/quire-ruling my affiliation is ..., no funding
```

It records the ruling and updates every step file not yet run that the ruling changes. You can also mark a review's `Author:` fields in the file yourself.

### 7. See where things stand, at any time

```
/quire-status
```

It lists the steps done, ready and stopped; the decision records and review issues waiting on you; the cited works you have not read yet; the manuscript against its limits; and the days to the deadline. It changes nothing.

### 8. Submit

The last step prepares the package: the review build if the review is anonymous, the full build, a source archive tested by building it from scratch, the venue's disclosure policies quoted for you to answer, and `docs/submission/checklist.md` with every portal step. You submit through the portal yourself. The skills never submit and never write a disclosure in your name.

### 9. After submission

- **Reviews arrive.** Run `/quire-roadmap amend: reviews arrived`. It adds the steps to record the reviews and then either a rebuttal within the venue's word limit or a revision with a response letter and a change-marked PDF. Then continue with `/quire-next`.
- **Accepted.** Run `/quire-roadmap amend: accepted`. It adds the camera-ready step, which restores what anonymization removed.
- **Rejected.** Run `/quire-venue retarget to <venue>`, then `/quire-roadmap amend`. It records the new venue's limits and adds the steps that convert the paper.

### What stays with you

Throughout, the author decides the venue, the topic and thesis, which claims the article makes, which results it shows, the outline, the title, the reference cuts and every disclosure. The rest of your part is reading the works the reading list puts in front of you (the integrity audit lists every cited work you have not read), supplying the facts in `docs/author.md`, obtaining ethics approval if the work involves people, triaging reviews, and submitting.

## The skills

`quire-next` runs each step with the skill the step names. Those skills can also be used on their own, on a Quire repository:

<table>
  <thead>
    <tr>
      <th width="200" nowrap="nowrap">Skill</th>
      <th>What it does</th>
    </tr>
  </thead>
  <tbody>
    <tr><td nowrap="nowrap"><code>quire-init</code></td><td>Lays out the repository: the <code>docs/</code> tree, the <code>paper/</code> build with the length and style checkers, the project instructions, and the author-facts file. Safe to re-run; adopts an existing project without duplicating what it has.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-venue</code></td><td>Compares venues for an idea, or records the chosen one: the call and guidelines verbatim, the limits as <code>limits.toml</code>, the template, the policies. Retargets a paper after a rejection.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-topic</code></td><td>Surveys the field, generates candidate articles through several lenses, puts each through prior-art, soundness and feasibility checks, ranks them, and writes the topic record for the one you choose. Sharpens a thesis you already have.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-roadmap</code></td><td>Writes <code>docs/roadmap/</code>: a step file per session, specific to the article, with the order, the dependency graph and the calendar. Amends it after rulings, real reviews, a retarget or acceptance.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-next</code></td><td>Runs the next ready step, or a named one, under the standing instructions, and logs it. Runs several in a row, each in a fresh context, until one needs you.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-ruling</code></td><td>Records your ruling on decision records, review issues, facts or writing rules, and updates every step, ledger row and plan it changes.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-status</code></td><td>Reports steps done and ready, records and review issues awaiting you, the ledger, the reading, pending markers, the limits and the days left. Read-only.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-literature</code></td><td>The four-step intake for each work, prior-art verdicts per claim, the reading list in tiers, quote and number verification against the PDFs, and systematic searches for surveys.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-experiments</code></td><td>A pinned environment, a library and tests, pilot reproduction and cost estimates; then for each family a plan before running, results files with full metadata, and a summary. Artifact builds and study protocols too.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-theory</code></td><td>Definitions first, each result proved in full and checked by exhaustive search or numerics, credit to prior proofs, a worked example, and a record of what the article may claim.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-outline</code></td><td>The gate on what survived, then the outline record with paragraph-level evidence and budgets derived from the limits, the claim ledger, the style sheet and the section stubs.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-exhibits</code></td><td>Figures from results files only, as vector PDFs that survive redrawing and grayscale; tables usable without the text; inline listings; captions that say what to see.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-draft</code></td><td>Prose from the outline, ledger and style sheet, one point per paragraph, <code>\pending</code> where evidence is missing; the evidence section; the front and back matter from your facts.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-integrate</code></td><td>Reads the article end to end, fixes drift, repetition and gaps, then cuts to length in a fixed order without touching credit, conditions or limitations.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-style</code></td><td>The mechanical checks, the humanizer pass where installed, and a reader from the venue's audience with no context; the audit report.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-review</code></td><td>A simulated referee panel shaped on the venue and its editors, isolated from our reasoning, with a meta-review ranked by rejection risk and a triage field per issue. Records real reviews in the same form.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-revise</code></td><td>Acts on the issues you accepted: evidence first, records for changes of scope, edits within budget, the response, and for real reviews the response letter and a change-marked PDF.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-audit</code></td><td>Every citation, reference entry, number and quote against its source, the reading status, reproduction in a clean environment within a budget, staleness, and credit.</td></tr>
    <tr><td nowrap="nowrap"><code>quire-submit</code></td><td>The review build and the full build, disclosures quoted for you to answer, keywords, a tested archive, a draft cover letter and the portal checklist. Camera-ready mode after acceptance.</td></tr>
  </tbody>
</table>

## What a paper repository holds

```
CLAUDE.md (or AGENTS.md)   the project instructions every session reads first
docs/
  call/                    the call, guidelines, template, policies, limits.toml
  author.md                facts only the authors can supply; nothing here is invented
  decisions/               numbered decision records
  topics/                  the topic search
  literature/              index, PDFs, notes, novelty verdicts, reading list, verification
  roadmap/                 the standing instructions and one file per step
  plan/                    the claim ledger and the style sheet
  theory/  reviews/  submission/
  log.md                   one entry per session
experiments/               pinned environment, library, scripts, plans, results, tests
paper/                     main.tex, sections/, references.bib, figures/, Makefile, tools/
```

From `paper/`:

- `make count` checks words, pages, abstract, title, references and pending markers against `docs/call/limits.toml`, for word-limited and page-limited venues alike, and still counts when the build stops before the first citation;
- `make review` builds the anonymized review copy and prints its PDF metadata;
- `make final` is the gate for the submitted version: every limit, and no pending marker;
- `make style` lists candidates for the mechanical style checks configured in `tools/stylecheck.toml`;
- `make diff REV=<commit>` builds a change-marked PDF for a response letter.

The writing rules a new repository starts with (no stock vocabulary of generated prose, no em dashes as joints, no unsupported "first" or "only", and the house exclusions "owe" and "contract") are Quire's house style. Change them per paper in the project instructions and `paper/tools/stylecheck.toml`.

## Model, effort and agents

The skills are written for Opus 5.5 at `xhigh` effort, and in Claude Code most set `effort: xhigh` for the turn they run in. Three are written for several agents and inherit the session effort: `quire-topic`, `quire-literature` and `quire-review`. In Claude Code they run as workflows when the Workflow tool is available, which you can turn on for the session with `/effort ultracode`; without it they give each task its own subagent, and without subagents they run the tasks one at a time. A step that uses several agents says how many in its header, and running it is your opt-in to the cost.

Other skills combine well where installed: `humanizer` for the style audit, `dataviz` for figures, and a plugin's simulated review panel in place of the built-in one.

## What you need

TeX Live with `latexmk` and `texcount`, poppler's `pdftotext` and `pdfinfo`, and Python 3.11 or newer. `uv` is used for Python experiments, `latexdiff` for change-marked PDFs, and `pandoc` for venues that want Word. `quire-init` reports what is missing.

## Maintaining

After changing a skill, run the checks:

```bash
python3 scripts/check_skills.py
```

It checks each skill's front matter, the files each `SKILL.md` links to or names, the manifests and their versions, and that every script and template parses.

## Releasing

Run the **Release** workflow from the GitHub Actions tab with a stable semantic version without the `v` prefix, such as `0.2.0`. It updates both plugin manifests, validates the plugin, commits the version, tags it, and creates the GitHub Release. The current version can be checked locally:

```bash
python3 scripts/set_plugin_version.py --current
```

## License

Apache-2.0.
