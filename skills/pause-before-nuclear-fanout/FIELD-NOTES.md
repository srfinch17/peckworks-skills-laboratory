# pause-before-nuclear-fanout: field notes

Dated cases and the win log, moved out of SKILL.md on 2026-11-16 so the skill loads only its
rules. Nothing in this file loads automatically. Open it when a rule's application is unclear,
or to add a new case. Skill names appear as they were when each note was written.

# Model tiers (was stretching-frontier-tokens): field notes

## Testing note

Written from an observed baseline (one session where the frontier model did everything; numbers
above), not staged pressure scenarios - the maintainer has a standing instruction against
dispatch-heavy skill testing. Treat as unvalidated under pressure; tighten on first recurrence,
recording the rationalization used. First execution same day: a 3-model review fan-out + a
3-agent build fan-out moved ~615k tokens of work off the frontier quota with zero collisions;
the contract rules above were added from what that run showed.

## Provenance

- 2026-09-02: a 21-file Feynman rewrite plus ten cold reads ran on ~30 Sonnet-class agents (reads 156k-208k each, pair rewrites 130k-310k, one 220k picture sweep that found what four full reads missed) while the frontier wrote only the charter, the analogy seeds, the catalog entries and the diagnoses and never read a walkthrough end to end. Two waves of 9-12 agents died on the human's five-hour limit; waves of 3-4 with write-the-file-first agents finished with zero kills. A 34 KB single Write hit the 64k output cap; assembly by script from small pieces did not.

## Field validation: the human named the split himself, and the frontier share turned out to be the review gate

Mid-session the user asked for a sanity check: was the only part of a resume-tailoring workflow that needed a
frontier model the customization step itself, with everything else being grunt work? Yes, with one addition that
the same week had demonstrated twice: two cheap-agent deliverables (a dashboard CSS feature, then a follow-up with
web-search logo hunting) each reported grep counts that were all correct while the rendered page was broken in a
way only a screenshot showed. The frontier model's irreducible share is the review gate on what cheap agents
return: read the diff, render the output, verify the report's claims. Grunt that moved off the frontier model:
link extraction, dedup, folder metadata, generate and audit runs, tracker and dashboard refreshes, per-company
logo lookups (about 300k Sonnet tokens for 40 web searches, acceptable where the frontier model would have spent
the same plus its own reasoning). The lever that makes the split pay is BATCHING: per-item inline work by the
frontier model costs about the same as briefing an agent per item, so the agent must take a day's worth of items
and return only the short list that needs frontier judgment.

## Field validation 2: a whole feature run on the tiers, and where the frontier share actually went (2026-09-09)

peckworks-cadmesh DEV-RUN-2: 17 tasks, every one implemented by Opus or Sonnet from a brief
(page + delta + scope contract), reviewed by a fresh Sonnet/Opus reviewer, 11 fix rounds, a
whole-branch review, ~40 dispatches, ZERO frontier tokens on implementation. The frontier
share was: the plan, the nemesis fixes, one dispatch brief per task (~40 lines each), the
rulings (33, all ledgered), and the seam checks between runs. Three things the run proved
about the contract: (1) executors PREDICTING before running is what makes cheap executors
safe: they refuted five claims in my own briefs (a wrong count, a wrong sign, a wrong
variable name, a wrong "this was already added", a security sentence inverted); (2) a
reviewer that REBUILDS the table from the file (all 15 endpoints: method guard + origin guard
+ root handling) is worth more than one that reads the report; (3) Opus session limits are a
live constraint (two 429s); resuming the same agent after the reset kept its context, and a
Sonnet fallback for mechanical tasks cost nothing. Full ledger: repo `DEV-RUN-2.md` section 6.

## Field case 2026-09-10 — DEV-RUN-3 (cadmesh), 8 tasks, tiered

Haiku transcribed a brief that carried complete code correctly on the first pass (the two fix
rounds it drew were a reviewer's pedantry about a temp-file path). Sonnet implementers on
integration tasks each disclosed something the brief had not anticipated (a lock deadlock, an
orphan worker, a second race) — their "Concerns:" line was the highest-value output of the run.
Sonnet task reviews found real Importants in 5 of 8 tasks but never an interaction bug; the one
Opus whole-branch review found the Critical (a queued second release landing the first build
silently) that lived between two correct tasks. Rule confirmed with numbers: cheapest tier for
transcription, mid tier for integration and per-task review, the strongest model ONLY for the
whole-branch pass — and never skip that pass to save tokens, it is where the expensive bug was.

## Field case 2026-10-16: two helpers in parallel on a visual build, and what the frontier share bought

Sakura Pond round fifteen: the frontier model fixed the owner's two look complaints and rebuilt the turtle itself
(measured, not delegated: the instruments decided what was wrong), then briefed two cheaper helpers in parallel,
each in its own copy of the repo (`git archive HEAD | tar -x`), with a pattern file to copy, may and may-not-touch
lists, the comment style, the instrument routine with the numbers to report, and "never launch full screen".
Goldfish (a second fish kind on the koi's body and mind): 249K, 22 min, usable. Mouse (a new land animal on the
shared trail and walking kit): 271K, 41 min, usable. Both helpers' own weak-spot notes were right (a khaki tail
fin; a subtle sit-up) and were acted on at the merge. Where the frontier share went, in order of value: the two
briefs; the three-way merge (a small script, LF-normalised `git merge-file`, conflicts only on doc table rows); the
look review of each sheet; running the FULL pond timeline on the merged build, which found that a weighting the
frontier model itself had added put every fish into one behaviour (the helpers could not have seen it: it was
not in their scope); and the adversarial review round, which the helpers' own checks cannot replace (a helper
tuned a visit gap against a visibility count its own fade bug had inflated). Rule confirmed: delegate the making
of a bounded piece with a pattern and a proof; keep the brief, the merge, the whole-system measurement and the
review.

## Field case 2026-11-11: a helper that died, a world that changed, and what was worth delegating

An animated feature (two predators hunting small animals in a snow scene) built by a lead with cheaper helpers. Four rules:

- **A helper that stopped without a final report leaves files that look merged.** A helper merging two others' work died silently; its files compiled and went in under a plan of "merge, film, publish". On film the main feature had never worked (one hunter's catch never landed, the other never chose a target on any of three seeds). No final report means every claim in the brief is unproven: run the brief's own forced-outcome test dials and read their logs before planning anything on top, and budget for finishing the feature, not merging it.
- **A feature built against one version of the world is re-proved when the world changes under it.** Helper A built the hunt while prey hid in burrows; helper B, in parallel, replaced burrows with cover the prey sits beside. Every geometric assumption in A's hunt (room for a run-up, prey far from cover, prey alone) was false on B's scene. With two parallel helpers on interacting pieces, the merge is a new build: rerun the first one's acceptance tests on the merged world.
- **An unrequested extra from a helper is switched off, not fixed.** A helper added a third prey kind nobody asked for and neither test dial worked; it was disabled in normal runs with a comment naming how to re-enable it. Brief helpers with "build only what is asked; list ideas in the report".
- **Delegate writing and bounded building, not "read these big logs and tell me what happened".** Measured in one session: a docs-follow-code pass cost about 137k tokens and landed with two small corrections; a diary write-up from commit messages and a state file cost about 98k and landed; a digest of eleven large logs cost about 263k and its best findings duplicated what a 30-line filter script, written by the lead in five minutes, had already printed. Write the filter and read its output yourself.

## Field case 2026-11-11 (b): a helper's forgotten wait loop, and a blocker that was not one

From the same session. Two rules:

- **Every wait loop in a brief carries a timeout.** A cheaper-model helper started a background shell that waited in an "until the file exists, sleep 5" loop for a test run it then abandoned under another name. The loop had no timeout and sat for three and a half hours, and the helper's final report was held back until the lead killed it, so for hours the helper looked like it had died without reporting. When a helper goes quiet, list the processes it started before deciding it is dead.
- **A dead tool is a blocker only after the same job has been tried through one other route.** The lead's PowerShell tool failed on every call and the lead told the owner twice that building was blocked until a new session. Calling the same interpreter through the other shell tool (pwsh -NoProfile -File script.ps1 from Bash) worked first time, hours later. The test costs one call.

## Field case 2026-11-16: bare headless calls for N short answers, and a pre-launch price that ran 10 to 20 times high

A blind creativity pilot (three groups, three tasks, 90 ideas) needed many short independent model answers. Measured: 63 short creative Sonnet calls cost 62,486 tokens and $0.27 (about 1k tokens per call, about 690 of it fixed overhead); six Opus calls each sorting 30 cards cost 32,641 tokens and $0.40. The author's pre-launch estimate was 1 to 2 million tokens. It priced each run as an agent carrying about 20k tokens of harness context, so it ran 10 to 20 times HIGH. Nobody had run one call first.

- **The stripped call:** `claude -p --model <model> --system-prompt "<one line>" --tools "" --disable-slash-commands --strict-mcp-config --setting-sources "" --output-format json`, prompt piped on stdin, run from an empty folder.
- **Cost is measured per call:** the JSON reply carries `usage` and `total_cost_usd`.
- **It carries no user memory:** a probe question confirmed such a call sees none.
- **`--bare` is not an option on a subscription login:** it needs an API key and fails with "Not logged in".
- **Rule:** price one real unit by running it, then multiply. A 20 times high price can kill a 67 cent test, and the owner acts on stated prices.

## Field case 2026-12-08: three cheap helpers at a session close, and what each was good for

The owner asked for a close-out pass (memory, lessons, skills) "using non frontier agents whenever the answer or work quality will not be negatively affected". Priced at about 300k tokens before launch, under the stop line; measured 257k across three helpers, each done in about a minute.

- **Transcript miner (Sonnet, 91k):** a 10 MB session log parsed by its own scripts into failure groups, repeated commands, reversals and the owner's messages verbatim. It found the one tool failure that kept recurring (three writes to files not read in that context). It also merged two separate measurements into one cause. Its counts and quotes held; its causal summary did not.
- **Stale-note sweep (Sonnet, 94k):** about 90 note files checked against six dated facts. Every line it quoted was quoted correctly, and its scripted index check found one unlinked file. It also proposed the same wrong correction in three places, copied from one wrong word in the orchestrator's own note. A helper cannot be more right than the notes it is handed.
- **Cold run of a how-to (Haiku, 72k):** stopped at step 1 on a syntax error in a script the orchestrator had just written and described as working, and named two unclear sentences. The fix was one line; the orchestrator then ran the remaining steps inline, which cost less than a second hand-off.
- **Rule:** give a cheap helper the counting, the quoting and the following of written steps. Keep for the frontier model: which cause is the cause, and what gets written into durable notes. Check a helper's proposed edit against the world, not against the note it was derived from.
