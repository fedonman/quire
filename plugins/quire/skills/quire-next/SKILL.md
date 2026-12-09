---
name: quire-next
description: Run the next step of a paper's roadmap, or a named one - check that the steps it needs are logged and the rulings it needs are made, load the skill the step names, do the step's task under the standing instructions, append the log entry, and report. Can also run several steps in sequence until the first one that stops for the author. Use when asked to run the next step, run step NN, continue the paper, or keep going until something needs the author.
effort: xhigh
---

# Running a roadmap step

A step is one session's job. The step file in `docs/roadmap/` says what to do for this article; the skill it names says how that kind of work is done; the standing instructions say what every step must respect. This skill puts the three together and runs the step to its end.

Done means the step's task is complete or stopped at one of the standing instructions' stop conditions, the log has the step's entry, and the report is in front of the author. Work through the step without pausing to report progress or to ask whether to continue. Stop only where the standing instructions or the step say to.

## 1. Pick the step

If the request names a step, use it. Otherwise run the status script from the sibling `quire-status` skill (`python3 -I "<quire-status>/scripts/status.py" --json`, where `<quire-status>` is the `quire-status` directory beside this skill's directory; add `--roadmap <folder>` if the project instructions name a steps folder outside `docs/roadmap/`, `docs/prompts/` and `docs/steps/`) and take the lowest-numbered step that is ready. A step marked stopped runs again only once the ruling it stopped for is recorded. If several are ready and the request says nothing, take the lowest number and name the others in the report.

## 2. Check that it can run

- Every step in its `Needs` line has a log entry. If one is missing, stop and say which; do not do the missing step's work.
- Every ruling its `Needs` line names is made: the record's status is accepted, or the review's issues are marked. If not, stop and say which record or file waits on the author.
- The step is not retired.

## 3. Load what governs it

Read, in this order: the project instructions; `docs/roadmap/00-standing-instructions.md`; every decision record in order; the latest log entries; `docs/plan/` if it exists; then the step file. Then load the skill on the step's `Skill:` line (in Claude Code, invoke it with the Skill tool; elsewhere, read its `SKILL.md`). Follow the skill's procedure for the mode named, and the step's task for everything specific to this article.

Where they disagree, the author's latest instruction wins, then accepted decision records (later over earlier), then the step file, then the skill, then the standing instructions' defaults.

## 4. Run it

Do the task below the step file's rule. Keep to it: work that belongs to a later step goes in the log under "For later steps". When a stop condition comes up, stop at that point: write the proposed decision record if the situation calls for one, log what was done, and report. Do not work around the problem.

If the author answers a stop in the same session, carry on, and record the ruling as described in `quire-ruling`.

## 5. Finish

1. Append the log entry in the form the standing instructions give, titled `## <date> · Step NN: <title>`, with `Outcome: complete`, or `Outcome: stopped (<why>)` if the step stopped. If this session finished a step an earlier session stopped, title it `Step NN (continued): <what>`.
2. Add any new folder or file directly under the root or `docs/` to the Layout section of the project instructions.
3. Commit only if the author asks, with the message `step NN: <title>`.
4. Report in under fifteen lines: what was done, the key numbers with their files, what failed, what the author must decide or do, and the steps that are now ready.

## Running several steps

When the author asks to keep going ("run until something needs me", "run 06 to 08"), run one step at a time, each in a fresh context, as a new session would:

- Give each step to its own subagent with this skill's instructions and the step number, and wait for it. Read the step's log entry and report before starting the next; the log, not the subagent's summary, is the record.
- Steps the graph marks as parallel may run at the same time when they write to different files.
- A step whose header gives a `Cost` uses several agents of its own. Run it in the main session, since a subagent cannot start agents, and only if the author's request or the roadmap README opts into it.
- Stop at the first step that stops for the author, proposes a decision record that a later step needs, or fails. Report every step run, then the stop.

Without subagents, run the steps one after another in this session and reread the standing instructions and the step file at the start of each.
