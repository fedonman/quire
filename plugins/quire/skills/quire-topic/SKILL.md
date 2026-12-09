---
name: quire-topic
description: Find and fix the topic and thesis of a paper - survey the state of the art, generate candidate articles through several lenses, put each through adversarial checks for prior art, soundness and feasibility, rank them, and record the author's choice as the topic decision with its thesis, claims, credit, scope, evidence plan and open checks. Also sharpens a thesis the author already has. Use when asked to find a topic, brainstorm paper ideas, test whether an idea is new, or write the topic record.
---

# Finding the topic

A topic is worth writing only if it survives three questions: has someone already made the claim, is every technical premise true, and can the evidence be produced before the deadline for this venue. Most first ideas fail at least one. The output of this skill is a short list of repaired candidates, each a hypothesis that survived one adversarial pass, and then a topic record the author has chosen.

Done means `docs/topics/survey.md` and `docs/topics/candidates.md` exist (search mode), the author has chosen, the topic record is written, and the log has an entry. Stop once, for the author's choice; do not choose for them.

Read the project instructions, `docs/call/` (the call, the guidelines, `limits.toml`) and `docs/author.md` first. The call's scope and deadline bound every candidate.

## Modes

- **Search**: the author gives a starting question or an area. Run all four phases.
- **Sharpen**: the author has a thesis. Skip the survey and ideation; run phase 3 on the author's thesis and on two or three variants of it, then phase 4 and the record.
- **Record**: `docs/topics/candidates.md` exists and the author names their choice, in this session or a later one. Run phases 5 and 6 only: confirm what the author chose (an entry, a combination, a variant) and write the topic record.

## How the run is organised

This skill is written for a multi-agent run. A single context that surveys, ideates and judges its own ideas finds less and forgives more. In Claude Code with the Workflow tool, run each phase as a workflow stage; without it, give each task its own subagent; with no subagents, run the tasks one at a time and keep each one's output in a file before starting the next.

Size the run to the author's budget, and say before starting how many agents it will use. A full search in an earlier paper used five surveyors, six ideators, three verifiers for each of 19 candidates, a ranker, a critic and a follow-up run. A sharpen run needs four or five agents.

Keep every agent's raw output in `docs/topics/workflow-output/`, one JSON or Markdown file per phase. Searches share rate limits: arXiv, Semantic Scholar and OpenAlex throttle, and web-search budgets run out. Spread searches across agents, and have each agent say where its coverage ended.

## 1. Survey

Split the starting question into three to six areas that together cover it: the technology itself, the systems that use it, how it is described in software or formally, the theory behind it, and the practical constraints of each setting. One agent per area returns, as of today's date:

- a few paragraphs on the state of the art;
- facts, each with its source URL and a confidence (high, medium, low), and whether the agent read the source or saw it secondhand;
- the gaps the agent sees;
- existing surveys and position papers;
- libraries, tools and datasets, with their licences.

Merge into `docs/topics/survey.md`, one section per area, with a header saying the facts are leads, not verified notes, and where the search budget ran out.

## 2. Ideate and merge

Give four to six agents the survey and one lens each, chosen for the field: for example theory and formal methods, systems and architecture, empirical measurement, cross-domain transfer, standards and practice, and a contrarian who looks for what the field assumes and should not. Each proposes about six article ideas in the candidate format ([candidates-format.md](references/candidates-format.md)), sized to the venue's article type.

Merge: drop duplicates, fold near-duplicates together, and keep the strongest wording of each. Note which lens produced each candidate.

## 3. Verify

Every candidate goes to three independent verifiers, each told to break it:

- **Prior art.** Search arXiv, Semantic Scholar, OpenAlex and the venue's own back issues for the candidate's claims. Follow forward citations of the closest works, since the most relevant work is usually the most recent. Return each hit with what it does and does not do, and a verdict: new, narrowed (with the narrower wording), or taken.
- **Hostile expert.** Check every technical premise. Run a small pilot where a premise is cheap to test, and keep the script in `docs/topics/pilots/` with a README saying it is unreviewed. Return each premise as true, overstated (with the repair) or false.
- **Feasibility and fit.** Effort in person-weeks against the time to the deadline; the tools and data it needs and their licences; fit with the call's scope and the venue's reader; and how fast the evidence goes stale (a capability table of today's tools ages in months).

Expect most candidates to fail something as first stated. Keep the repaired version where a repair exists, and record the casualties with the reason.

## 4. Rank and criticise

A ranking agent applies the repairs and scores each survivor from 1 to 5 on novelty, soundness, feasibility, venue fit and impact, with effort in weeks. It keeps the strongest eight to twelve.

Then a completeness critic reads the ranked list against the author's original question and examples. It asks what the list misses: a direction the author named that no candidate takes, a lens nobody applied, a premise every candidate shares. If it finds a gap, run a follow-up round for that direction through phase 3.

Write `docs/topics/candidates.md` in the format in [candidates-format.md](references/candidates-format.md): how the list was produced, the caveats, how the entries relate to the starting question, the summary table, and one section per entry.

## 5. The author's choice

Put the top candidates to the author with what distinguishes them. Ask the durability question explicitly: which candidates study the problem itself, and which study the current state of a tool or a library that will have changed by the time the article appears? Point out candidates that answer one question from two sides and could combine into one article.

The choice is the author's. In Claude Code, use `AskUserQuestion` with the strongest three or four and let the author write in a combination.

## 6. The topic record

Write the topic record as the next decision record, in the format in [topic-record.md](references/topic-record.md), with `Decided by: author` and the date. It fixes the working title, the thesis, what the article claims as new and what it credits as inherited, the durability rule, the scope, the evidence plan, the exhibit budget, and the open checks that must be settled before the outline. The candidates file stays as background; where it differs from the record, the record wins.

Update the project summary in the project instructions with the thesis in one sentence.

## Log and report

Append a log entry titled `## <date> · Setup: quire-topic`: the phases run, agent count, candidates produced, casualties, the author's choice, and the open checks. Report the chosen topic, the claims it makes, the checks still open, and the next step: `quire-roadmap`.
