---
name: quire-theory
description: Settle the formal results a paper rests on - write the definitions first, state each result with its exact conditions, try both to prove it and to break it, prove it in full, check every statement by exhaustive search or numerics with a script and a results file, credit what prior work already proves, extract a worked example, and propose a decision record on the exact wording the article may use. Use when asked to prove a lemma or bound, check a theorem, settle whether a claimed result holds, or write the theory behind a paper.
effort: xhigh
---

# Settling the theory

A result sketched during the topic search is a hypothesis. Before the outline relies on it, it needs exact definitions, exact conditions, a full proof, and a check that would have caught a wrong proof. It also needs an honest account of what earlier work already proves. This skill produces all four, and a record that tells the author exactly what the article may claim.

Done means `docs/theory/<slug>.md` holds the definitions, each result with its status, its proof or its counterexample, and the credit table; each result has a check script and a results file; the proposed record is written; and the log has an entry. Work through without stopping. If a result fails, that is a finding, not a stop: record the smallest counterexample, find the condition under which it holds if there is one, and put the consequences in the record.

Read the project instructions, the standing instructions, every decision record (the topic record says which results are open and what follows if each fails), the candidates entry the result came from, the notes of the works it builds on, and the experiment library's README.

## 1. Definitions first

Write the definitions in `docs/theory/<slug>.md` before proving anything, in the order the proofs need them. Be exact about units: if a bound counts one kind of object (operations, messages, states, requests) and an argument steps to another, say so at every step and check that the step is valid. Define the system the result is about as the experiments model it, so that a check script can test the same objects the proof talks about.

Name what is inherited where it is defined, with the work and its page. A property that a tool already guarantees by construction is credited, not claimed.

## 2. State each result

Label results T1, T2, ... continuing from the highest T number already in `experiments/README.md`'s table of IDs, so two theory steps never share a script or a results file. Add each new ID to that table. For each: the statement, every condition, and what it counts. Where the topic record or the candidate gives a version, state that version first, then the corrected one if it needs correcting.

## 3. Prove and try to break

For each result, do both:

- **Prove it**, in full. Cover every case the definitions allow: boundaries, degenerate inputs, compositions, several applications in one run, each semantics the definitions distinguish. A proof that skips a case is a sketch.
- **Try to break it**: search exhaustively for counterexamples on every instance small enough, and embed the constructions from prior work that are known to defeat related claims, at sizes where exhaustive search is out of reach. Use the experiment library, one script per result (`T<n>.py`), each writing a results file.

If the proof and the search disagree, the search wins until the proof's error is found. If a result fails, record the smallest counterexample, say why the proof idea breaks, and look for the condition under which it holds, or the weaker statement that survives. Say which statements are proved, which are checked to a given size, and which are only conjectured.

## 4. Credit

Read the works the result builds on and that come close to it, from their notes, or record them now through the literature intake. Check the topic search's secondhand descriptions of them against the papers. Write a table in the theory file: each statement, what earlier work already proves or states about it (with pages), and what is new here.

## 5. The worked example

Extract the smallest concrete instance that shows the result at work or its failure: the inputs, what happens, and why the alternative gets it right. The drafting step will describe it in prose, so give it in a form a reader outside the field can follow, and check it with the final code.

## 6. A paragraph for the reader

Where a result explains why a rule or design is needed, write the explanation in one paragraph a software reader can follow, and say whether it holds beyond the cases checked or only for them.

## 7. The decision record

Write a proposed record titled for the results. It gives:

- the exact wording of each result the article may use, with its conditions, and where its proof and its check live;
- which claims of the topic record stand, which are narrowed and how, and which are dropped;
- what later steps must change: an experiment to drop or add, a parameter fixed by the result, a figure that changes;
- whether the proofs need a supplement, if the venue has no room for them. An article that says "we proved" with no proof, sketch or list of hypotheses draws a reviewer's objection.

## Log and report

Append a log entry with each result's status and the results files that check it. Report, per result: proved, checked to which size, failed with which counterexample, and what the author must rule on.
