# nemesis-review: field notes

Dated cases and the win log, moved out of SKILL.md on 2026-11-16 so the skill loads only its
rules. Nothing in this file loads automatically. Open it when a rule's application is unclear,
or to add a new case. Skill names appear as they were when each note was written.

## Provenance

Third domain 2026-09-29: rendered scenery (a painted Windows screensaver, C# GDI+). Two reviews,
one per build, each an isolated subagent armed with the diff, the previous commit, the author's
renders, the exe and leave to render its own seeds and screen shapes. 12 findings, 12 real, zero
false positives after verification; the concession section correctly certified a code move as
byte-faithful. Refinement baked in above: for visual artifacts, the reviewer must be able to
generate its own samples.

First proven 2026-07-01 on the peckworks-bonsai trunk-engine plan, run alongside four
dispassionate domain skeptics. It found net-new issues the others missed (a dependency it
could delete outright, a per-vertex-color overlay bug, a CSG anti-pattern, a heuristic that
warned on the default case) and its concessions independently validated the architecture.

Second success 2026-07-02 on the peckworks-clipmeta `clip_get_boxtree` design spec (nemesis +
2 domain skeptics, all with repo read-access). It generalized to a new domain and artifact
type: the nemesis caught the systemic holes (a "share one predicate" cleanup that was secretly
a load-bearing weakening of a write-refusal gate; a "single source of truth" claim that
contradicted the artifact's own byte-identical-output requirement), the domain skeptics caught
the precise ones (an offset field off by 8 bytes for one atom class; a structural test
invariant a truncated-file shape satisfies while hiding structure). Zero false positives
survived verification. It also produced the two refinements now baked in above: cross-check
concessions against findings (a skeptic *conceded* the shared predicate was safe; the nemesis
proved it was not), and give reviewers code access for artifacts built on existing code.

Third success 2026-07-06 on the peckworks-bonsai branch-redesign spec (nemesis + FDM-physics
+ geometry/API skeptics, repo access, run BEFORE building). Two refinements: (1) reviewers can
contradict each other numerically while both citing real code (one skeptic's BLOCKER included
a clamp interaction the nemesis's arithmetic omitted) - the orchestrator must re-derive
disputed numbers end-to-end, not pick the scarier finding; (2) the panel's convergent
"measure, don't assert" demand was the run's highest-value outcome - moving claims from
analytic to measured surfaced real effects the clean math hid, and one finding was
directionally right but 2x too pessimistic, so verify a finding's MAGNITUDE empirically
before redesigning around it.

Fourth success 2026-07-11 on the peckworks-bonsai trunk+limb perfection pass, run AFTER a
fully autonomous self-judged build as the gate before reporting done (nemesis on opus +
FDM-physics and geometry skeptics on sonnet, repo access, told "the suite is green - hunt
what tests don't cover"). New lessons baked in above: (1) the panel is the antidote to
author-as-judge drift - it caught a hard safety gate loosened three times in one pass, each
time to clear the author's own sweep, with the final threshold 6x past the measured
evidence; no self-review had flagged it because each step felt locally principled. (2) Both
hand-provable BLOCKERs sat in parameter corners the test suite never visited (slider
extremes) - point at least one skeptic explicitly at the reachable-input corners, not the
defaults. (3) Re-derive disputed numbers, third confirmation: a nemesis bound (13 azimuth
placements) was refuted by re-derivation (only 8 reachable) while its adjacent qualitative
point survived - one finding dropped, its neighbor banked.

Fifth success 2026-07-12 on a public GitHub Pages portfolio page (codebase-rag repo tour), run
as the pre-push gate: nemesis on the main model, hiring-manager reader-twin + IR-domain skeptic
on a cheaper tier, all isolated, one up-front batch. Division of labor held exactly: the
sympathetic lenses caught clarity and precision defects; only the nemesis, instructed to follow
the page's own directions to its evidence, found both publish-blockers: (1) the "receipts
committed in this repo" were gitignored - present on disk, absent from the public tree
(`git ls-files`, not the filesystem, is the check); (2) one number copied faithfully from the
project's own decision log was refuted by the rawest committed record (recomputed 6, the log
said 7). New refinement: arm the nemesis with the RAW per-item records and license it to attack
the curated ground truth itself - a decision log is a summary, not a source; when layers
disagree, the rawest record wins and both the artifact and the log get corrected. The
concession cross-check also paid again: the domain skeptic verified a figure's numbers as
CORRECT while the nemesis proved the same figure's framing asserted geometry that did not
exist - numbers-true and framing-true are separate verifications.

Sixth success 2026-07-13 on a pre-build teaching page for a phased IoT pipeline (nemesis +
reader-twin + spec-level domain skeptic, all on a cheaper tier, one up-front batch, dispatched
only after the visual/diagram gate so reviewers read the final layout). Division of labor held
a sixth time: the domain skeptic verified ~30 protocol claims (0 critical) and the reader-twin
passed the page's own closed-book self-test, while only the nemesis found the BLOCKER - a
mechanism (MQTT last-will offline detection) narrated generically that is only true in phase 2
of the project's own two-phase plan, because in phase 1 a bridge process, not the device, holds
the broker connection. The sympathetic lenses verified the mechanism correct IN ISOLATION and
sailed past; the nemesis asked whose connection it is per phase. Two refinements: (1) when the
artifact teaches a PHASED build, arm the nemesis with the project's plan doc and instruct it to
test every mechanism against EACH phase, not the end state; (2) when a finding forces an
artifact fix, hunt the same claim in the plan doc the artifact derives from - the ungated
version was there too, and fixing one document leaves the pair reinforcing the same false floor.

Seventh success 2026-07-14 on an interview-prep page written for the maintainer, run as the gate
before he ever read it (nemesis + a domain-accuracy skeptic + a reader-twin, isolated, one up-front
batch, nemesis given read access to the project repo the page made claims about). The division of
labor held a seventh time, and this run produced the two rules added above. The reader-twin passed
the page's own closed-book self-tests and reported only clarity gaps. The domain skeptic verified
roughly forty technical claims by *executing* them and found real precision errors. But only the
nemesis, told to follow the page's own directions to its evidence, opened the repository and found
the two blockers: a claim that an eval was "CI-gated" that the project's own workflow file refuted,
and a headline metric whose causal story the project's own raw result files contradicted. It also
caught a mechanism the page taught BACKWARDS (an idempotency key stored after the work instead of
claimed before it, leaving open the exact crash window the page warned about), which the sympathetic
reviewer had confidently paraphrased back as correct. Sharpest lesson of the run, now a rule above:
**the artifact was less honest than the repository it described**, and no amount of clarity review
would ever have found that, because the prose was clear. It was just flattened.

Eighth success 2026-07-15, the SAME interview-prep page one day later, re-reviewed as a VERIFICATION
pass after its first-round findings were fixed (nemesis + domain-accuracy skeptic, isolated, repo
access). It confirmed the prior blockers dead and a firmware fix correct, then found a NET-NEW BLOCKER
the first full three-reviewer round had entirely missed: a Q&A self-test answer taught a bridge-side
offline-detection mechanism that does not exist in the code. The tell: the change under review touched
the firmware, so every reviewer read the firmware; nobody had opened the FALLBACK component the answer
described. The domain skeptic and reader-twin sailed past a second time; only the nemesis opened the
untouched file. Two refinements: (1) a re-review after fixes is NOT redundant, it routinely surfaces
pre-existing overclaims the first round's scope never reached, so gate the FIXED artifact, not just the
original. (2) When the artifact describes a MULTI-COMPONENT system, point a reviewer at EACH component's
real code, especially the ones this change did not touch, an overclaim hides most safely in the
description of the part nobody is currently editing. Same root as the seventh run (less honest than the
code), one layer deeper: less honest than the code of a component the review was not even looking at.
The false claim was also upstream in the project brief the page derived from, and fixing both documents
(the sixth run's rule) held again.

Ninth success 2026-07-17 on the esp32-matrix `idle-random-settings` firmware branch, run as the
pre-flash gate AFTER four reviews had already passed (per-task gates plus a whole-branch final
review). Panel: nemesis on the top model + a reachable-input-corners skeptic + an API/contract
skeptic, isolated, both repos readable. Division of labor held a ninth time: the skeptics found a
brightness-strobe path on stale rotation names and a firmware/web-skew UI state that lied about a
feature the firmware did not have; only the nemesis ran the branch's own numeric justifications
through the LED-visibility formula printed in the same codebase and proved a shipped, documented
parameter (frostbite mist, rolled 2-8) was 100% invisible - every possible roll rendered below the
panel's on-threshold, so the "needs brightness 7-8 to read" rationale written into three documents
was never true. It also caught the branch RE-ASSERTING a cross-repo "keep aligned with idle.ts"
comment against a file the partner repo had deleted (verify a file exists before strengthening a
claim about it). Orchestrator filters paid both ways: one skeptic finding died on re-derivation
(a "runs every tick" cost that actually runs once per rotation) and one was deferred to
measurement instead of a speculative rewrite - the hardware soak then showed zero heap drift,
vindicating the deferral. Refinement: when the artifact is firmware and no reviewer has a compiler
or the hardware, aim the nemesis at the SENTENCES (comments, docs, numeric rationales); in that
environment the sentences are the load-bearing artifacts, and they are exactly what a code-shaped
review never falsifies.

Tenth success 2026-07-18 on the esp32-matrix `baked-frames-player` firmware branch (nemesis on the
top model + a binary-decoder/corner skeptic + a system/pipeline skeptic, isolated, both repos + the
shipped binary assets readable), run as the pre-flash gate after four task reviews and a whole-branch
review had passed. The blocker only the nemesis found, and only because he BUILT THE REAL ARTIFACT:
the feature shipped a LittleFS image the spike had sized at "142 KB, 29% of budget" (logical bytes),
which everyone relaxed on. He ran the actual `mklittlefs` on the actual `data/` and measured the
image at 224 of 224 blocks, ZERO free, because the filesystem charges a 4 KB block per file and the
87 loose frame files wasted most of theirs. He then added one 700-byte file and reproduced "File
system is full." Two refinements: (1) a claim about capacity/size/timing is a claim you can often
BUILD and MEASURE rather than reason about; for the deadliest ones, build the real artifact (image,
bundle, binary) with the real tool and read the number off it. (2) The concession cross-check paid
its sharpest dividend yet: the dispassionate system skeptic had CONCEDED "comfortable headroom" from
the same byte sum, at the wrong granularity (bytes, not blocks); the nemesis's measured 0-free-blocks
overrode that concession. A concession computed from a digest is only as good as the digest, so when
a concession and a finding target the same quantity, re-derive it at the granularity that actually
governs the failure. The decoder skeptic separately re-decoded all shipped binary files with its own
parser (0 mismatches), which is the same "build/measure the real thing" move applied to the payload.
The fixes shipped a mechanical guard (`check-fs.mjs` builds the image and asserts block headroom in
CI) and it was deliberately left RED until the real fix landed; a later re-reviewer proposed loosening
the threshold to make the run green and was refused, the author-as-judge-drift antibody working as
designed.

Eleventh success 2026-07-17 on the studio `settings-catchup` PR, a 22-line whitelist fix, run at the
author's request BEFORE merge (nemesis on the top model + a firmware-contract skeptic + a repo-drift
skeptic on a cheaper tier, isolated, BOTH repos readable). Proof that a tiny diff still earns a panel:
the sharpest convergence yet had the contract skeptic and the nemesis independently find the same MAJOR
(a boolean coercion that strict-compared, so `mqtt_enabled: 1` was CONVERTED TO FALSE and posted, an
intent INVERSION worse than the silent drop the PR existed to fix), while only the nemesis saw the
systemic shape: the drift fix was itself expanding the drift surface (the key list hand-mirrored in
three intra-repo copies; fix = derive two from the one), and the fix's own commit message was a
reviewable claim that was half-wrong (the "silent no-op" it described was actually a loud refusal for
solo-key patches, silent only for mixed ones). All three verified the transcription itself correct
against firmware source, and that concession survived. Refinements: (1) when the artifact under review
is ITSELF a drift/catchup fix, aim the panel at the drift mechanism, ask "how many hand-synced copies
exist AFTER this change?", not just whether the transcription is accurate; (2) review a
coercion/normalization layer at a trust boundary by feeding it hostile spellings (1, "1", "yes", "",
"abc"), and the correct behavior is refuse-loudly, naming the refused key in the reply; both guessing
and silent dropping fail, and inversion is the worst guess.

See [[nemesis-review-works]] in memory for the full episodes.

Twelfth success 2026-07-19 on the peckworks-bonsai nebari round-2 spec + plan, run pre-build
through the full review-court (nemesis + paladin on the top model, FDM-corners + geometry/SDF +
implementer-twin skeptics on a cheaper tier, isolated, one batch, repo access). Sharpest run yet
for one reason: THREE of five reviewers independently executed the plan's literal code against
the repo's real modules and rng instead of reading it, and every blocker came from execution,
not prose: an unpassable flagship test (zero-mean meander cancels against the chord; 3/200
seeds pass - triple-convergent real-rng replays with matching numbers), a NaN radius from float
overshoot feeding pow(negative, 0.7) (17 percent of root draws, reproduced on the plan's own
default test case), and a burial test measured from the world origin that trunk sway breaks in
1584/1584 swept configs. The concession cross-check paid again at MAJOR level: the geometry
skeptic CONCEDED far-side rib safety from a sweep that never moved trunkHeight; the paladin's
short/fat/high-taper counterexample survived orchestrator re-derivation and overrode it
(corners are SIZES, third confirmation). New refinements: (1) when a plan contains literal
code, tell at least two reviewers to RUN it - transcribe-and-execute finds what four readers
miss; (2) the orchestrator must re-derive the REPLACEMENT law too, not just the findings (the
arc-bias fix was re-simulated 200 seeds before adoption); (3) prefer law-bounded test
assertions (bounds that hold for ALL draws) over seed-lottery statistics - they are immune to
the draw-order shifts that later TDD tasks introduce, which otherwise flip green tests red
mid-plan and invite mid-run test edits.

Thirteenth success 2026-07-20 on a 50-question AI-engineering interview Q&A STUDY page written for
the maintainer, run as the pre-read gate in one up-front batch (nemesis + a domain-accuracy skeptic
+ an interviewer-follow-up skeptic + a reader-twin, all isolated, nemesis given read access to the
repos the page grounds claims to). Division of labor held a thirteenth time. The domain skeptic
verified the technical content sound (zero blockers across sampling, eval/MRR, security, MCP). Only
the nemesis, armed with the repos, caught the provenance slips: a tool COUNT the page asserted
("about 18 tools") that the repo's own README contradicted ("Seventeen tools", hand-count 17), and a
capability grounded to a repo that had been SPLIT weeks earlier (now firmware-only; the real server
had moved to a different repo). Generalize the "open the file" rules: a claim about a COUNT or a
REPO LOCATION is checkable against the README and git log, and artifact/tool counts plus split-repo
moves are prime drift; on a study aid, DROP the brittle number and keep the true anchor. Two
refinements: (1) for an interview-prep / Q&A page, add an INTERVIEWER-FOLLOW-UP skeptic as a
distinct lens ("what is the NEXT question, and does this answer survive it?") separate from the
domain skeptic (is it correct) and the reader-twin (is it clear); on a page whose thesis WAS the
follow-up, that lens alone found the eight weakest cards (follow-ups that restated instead of
deepened) that the other three passed. (2) The nemesis also re-caught a headline number cited bare
in three cards as single-cause while its honest multi-step story sat correctly in a fourth card
(classic flattening); the fix, drilling the flattened number as its own follow-up, made the page
stronger, not just longer.

Fourteenth success 2026-07-24 on a recruiter-screen prep page built the same hour it was reviewed
(lean court: nemesis + reader-twin, both on a cheaper tier; nemesis armed with the application's
ENTIRE folder, not just the page). Its BLOCKER inverted the page's central reassurance: the page
said "the paper already says exactly what is true," and the nemesis, diffing the job description's
requirement list against the AS-SENT document, found the JD's first-listed language appears ZERO
times on the paper the screener read. It also caught that the page's "three wobble points" were an
undercount: the application folder's own build-time notes file listed five gaps plus a
time-sensitive pre-interview task (a tool the JD names, learnable in one evening) that the prep
author had never read. The reader-twin, in parallel, flagged five honest facts packaged as
recite-lines, validating the sibling teaching skill's study-aid-not-script rule. New refinement,
now standing: **when the artifact is prep for a specific application, arm the nemesis with the
whole application folder (the build-time notes, the captured posting, and the exact as-sent
artifact), and instruct it to diff the requirement list against the as-sent document hunting for
requirements the document never mentions** - the deadliest gap is the one invisible until the
reader holds both papers, and the orchestrator's own draft had missed it by reading only the
files it remembered writing.

Fifteenth success 2026-08-04 on the JobKit plugin (peckworks-jobdashboard), run pre-ship via the
review court (nemesis + paladin + a corners skeptic, isolated, intent packet quoting the author
verbatim, nemesis given BOTH the repo and the private workspace it was ported from). Three
refinements proven: (1) **when the artifact is a PORT, arm the nemesis with the ORIGINAL and ask
"did the substance transfer or just the shape?"** - its cleanest catch was a byte-identical line
(the `[8:]` URL slice) that is correct in the original (Windows-only) and dead on the port's
target platform (macOS), invisible to 161 passing tests because they generate platform-local
inputs; hardcode both platforms' literal inputs in tests. (2) **"Assume hole N+1 of the same
species and go find it" is a chartered instruction that works**: told that counts() had been
fixed four times for lane-vs-status conflation, the corners skeptic found the fifth (a
skipped-lane job counting as a rejection) by building the full lane x status matrix instead of
probing reported cells. (3) **Prose skills are claims about code - grep them**: the
highest-severity finding (set_status had ZERO callers while the help skill promised three
workflows built on it) came from checking every command a SKILL.md instructs against what
exists; tested-but-dead code is not a feature. Convergence signal at full strength: all three
reviewers independently found the unreachable status half; the verify-pass reproduced every
banked finding before any reached the author.

Sixteenth success 2026-08-05 on the appointmentflowoptimizer GitHub Pages product page, run as
the pre-push gate (nemesis on the top model with full repo access + a hiring-manager reader-twin
on a cheaper tier, isolated, one batch, dispatched only after the visual/mobile/character-ban
gates had passed). Division of labor held a sixteenth time: the reader-twin passed the page's
comprehension check and flagged tone (a metrics tile claiming "~597x faster than ~3 min by hand"
with an unstated baseline); the nemesis, told to follow the page's own directions to its
evidence, found all three majors, and every one was FLATTENING, not fabrication: (1) a security
absolute one field-width wider than the schema ("cannot smuggle free text" while two patient
contact fields are uncapped z.string() from the model, with the repo's own llmSafety test
demonstrating the pass-through); (2) a footer slogan ("every number re-runs on a fresh clone")
that flattened the page's own nine careful per-stat labels and was false for the live-session
captures those labels correctly scoped; (3) the signature hero demo omitting a UI step (a
procedure-picker prompt) that the page's own "same run" screenshot exposed via a "type: checkup"
chip the demo lacked. Two refinements: (1) when a page imposes a style ban on its own copy (this
one banned a punctuation character), diff every "verbatim"/"real" quote against the actual
program output - the ban had silently forced edits inside the very section whose thesis was
faithfulness, and the fix was to quote a substring that IS verbatim rather than to launder the
whole string; (2) when a demo claims to be "the same run" as an embedded screenshot, field-diff
the demo against the screenshot's pixels (chips, values, steps) - the omitted step was a safety
feature, so the honest version was also the stronger story. All three fixes shipped before the
push; the nemesis's gritted-teeth verdict ("survives a repo-checking reader better than roughly
95% of portfolio pages") and the reader-twin's "more likely to interview than a plain README"
went live the same day.

Seventeenth success 2026-08-07 on an interview-prep teaching page containing real, runnable code
(nemesis + a dedicated code-accuracy skeptic + two reader-twins, isolated, one up-front batch).
Two refinements, both generalizable beyond this artifact: (1) **when a teaching or prep page
contains real code, arm a reviewer to COMPILE AND RUN every snippet, not trace it by hand.** Both
the code-accuracy skeptic and the nemesis independently spun up real projects and executed every
snippet (the nemesis also ran 20,000 randomized trials against a brute-force oracle). Compile-and-
run is cheap and definitive, and it caught an empty-input bug (a function returning a sentinel
max-int on an empty array) that the page's OWN hand-written edge-case walkthrough had listed
around but missed. Same move as the tenth success's "build and measure the real thing," applied
to a teaching page's code: the snippet IS the artifact, run it. (2) **A prep page's REASSURANCE
sentences are motivating claims, and they fail toward UNDER-preparation.** The nemesis's top prose
findings were an over-reassurance layer: a "downlevel rather than reject" failure-floor stated
four times, a company-wide difficulty aggregate mis-scoped to size one specific hard round, and a
"designed to be soft" framing built from a single anecdote. Each would license the reader to
prepare less for the hardest gate. Both reader-twins were blind to all of it, they check clarity,
not honesty of reassurance. Point one reviewer explicitly at every sentence that reassures the
reader about difficulty or outcome, and verify it against the source tier exactly as you would a
factual "why this matters" claim (see the motivating-claim rule above). Also reconfirmed: the fix
pass creates defects, the post-fix reader-twin caught a residual term-before-definition and a
gloss wedged mid-clause, so re-run a reader-twin over the whole artifact after fixing.

Eighteenth success 2026-08-13 on a panel-interview prep page rebuilt from zero (nemesis + paladin on
the top model, a reader-twin, and a post-fix re-reader, isolated, one batch; nemesis armed with both
repositories the page describes, the raw eval result JSONs, the application folder, and the live
protocol spec). Blockers disjoint across lenses for the eighth measured time. The nemesis's finds:
(1) a capability claim scripted inside the page's worked DIALOGUE that the repo refutes, the page
had the author saying "I validate the arguments against the tool's schema" when the schema is served
in the catalog and never consulted, with enforcement living per-handler; (2) a reassurance ("there
was never much hidden time to hunt") refuted by a 30-second cross-process lock timeout constant plus
a strictly serial dispatch loop, whose honest replacement became the page's strongest material; (3)
a capability set taught as a closed set of three that the spec lists as six, where one omission (the
logging channel) was the better answer to the page's own centerpiece question; and (4) an
upward-rounded statistic ("nearly doubled" for a 1.66x gain) that had survived prior gates and lived
in two upstream memory documents. New refinement: **on a prep page, aim the nemesis explicitly at
the worked dialogue and every other block the reader will absorb verbatim** — scripted-mouth claims
feel like recall to writer and reader alike, which is exactly why nobody checks them and exactly
where they do the most damage.

Nineteenth success 2026-08-21 on the peckworks-cadmesh DEV-RUN-PLAN.md (a five-run implementation
plan for eight parked features), run SOLO at the author's explicit request - the orchestrator had
begun self-escalating to the full court and the author stopped it mid-dispatch, visibly annoyed,
asking for the nemesis alone. Operator lesson now on record: **invoked directly, the
nemesis runs SOLO by default; the court convenes only on explicit request** - the pairing guidance
in this skill is advice to the orchestrator, never an override of what the human actually asked
for. The solo run then justified the trust: 9/9 findings survived orchestrator verification (zero
false positives, zero drops), anchored by a BLOCKER of exactly the repo's signature class - the
plan keyed a geometry cache on substrate VOLUME, and volume is position-blind (move `PULL_INSET`
and the pull hole relocates at identical volume: silent stale-cache hit, every assert green,
wrong plastic). Its concessions banked cleanly too: every file:line anchor in the plan resolved,
and the plan's call-time-vs-import-time override scoping was right in both directions. New
refinement, the run's highest-yield hunting ground: **when a plan's features were HARVESTED from
named failure incidents, test each proposed fix against the incident it was harvested from - does
the fix RECREATE it?** Three of five majors were exactly that shape: the one-export-path fix
resurrected the stale-twins defect it existed to kill (layout-dependent file sets), the build-cost
gate green-lit the exact unrequested 45-minute build it was born from (one timing scalar for a
~45x configuration spread), and a durable scene file stored an index-as-identity in a repo whose
own CLAUDE.md carries the law "an edge INDEX is never a selector." A plan can quote a law and
violate it two sections later; diffing each mechanism against the laws the same document cites is
where this artifact died and was rebuilt.

Twentieth success 2026-08-22 on a REWORKED reference page about fast-moving developer tooling
(nemesis on the top model armed with the previous version of the page, plus a docs-accuracy skeptic
and a cold reader-twin on a cheaper tier, isolated, one batch). Blocker classes disjoint across the
three lenses for the tenth measured time. The accuracy skeptic verified 90+ factual claims and
returned mostly precise MINORs; the reader-twin returned a stall list and two divergent scores. The
nemesis found the blocker both of them passed over, and the shape of it is the new rule:
**the rework had CORRECTED the three claims it went looking for and PROMOTED a fourth, unchecked,
false claim from a single clause in a bullet into a diagram, an aria-label, a caption and the
analogy punchline** - all beneath a banner announcing that the page audits itself. Its verdict line
is worth quoting: *"confidence scaled with production value, not with verification."* Three
refinements, all field-proven this run:
(1) **When the artifact is a REWORK, arm the nemesis with the version it replaces and ask what got
LOUDER, not just what changed.** A claim restated more prominently reads as the page improving,
which is exactly why nobody re-verifies it; prominence, not novelty, is the hunting signal.
(2) **Seven of nine findings lived in a punchline, analogy, figure callout or caption**, which
extends the existing motivating-claim rule from "why this matters" sentences to the whole register
of framing. The sharpest sub-case: **an analogy tuned to the reader's home stack recruits their real
expertise to confirm a false claim** (config-file cascading genuinely does override innermost-wins
in the reader's daily language, so a false precedence claim wearing that analogy would have felt
obviously right to precisely the reader it targeted).
(3) **The orchestrator's false-positive filter paid in both directions this run**, which is the
concession cross-check working as designed. The nemesis over-counted one defect (7 missing taxonomy
tags where the true number was 6; one it named was present), and the accuracy skeptic had listed a
row as VERIFIED CORRECT that the nemesis proved wrong (a cleanup command that silently APPLIES its
edits rather than reporting them, which the page never said and its neighbours implied the
opposite of). Two findings the orchestrator initially doubted turned out real, because the
orchestrator's own verification greps had truncated mid-row. **Verify with the whole record, not a
truncated view of it, before dismissing a finding as a false positive.**


Twenty-first success 2026-08-23 on an interview-prep page rebuilt days before the round (nemesis on
the top model armed with **the version it replaced** plus the whole application folder, a
compile-and-run code skeptic and a cold reader-twin on a cheaper tier, isolated, one batch). Blocker
classes disjoint for the eleventh measured time, and the separator this run was **not domain but what
each lens was GIVEN TO READ**. The reader-twin returned eight register findings; the code skeptic
compiled and ran all 32 snippets on real .NET (102/102 assertions green) and found a complexity chip
the page contradicted twice in its own text. The nemesis found every BLOCKER, and **all of them were
things the PREVIOUS version did right that the rework had silently deleted**: an instruction to
practise without AI tooling, removed from prep for a round where AI use is disqualifying in writing; a
stuck-at-25-minutes rule, removed, leaving a timer with no expiry behaviour; two practice targets
dropped that the page's own standing table ranked "worth the most practice"; and a primary-source
attribution stripped, after which a WEAK-source caveat landed on the one fact the recruiter had put in
writing. Its verdict is the keeper: *"the rework improved the teaching and degraded the plan, which is
the specific way a rework fails: attention went where the new work was."*
Three refinements, all field-proven this run:
(1) **When the artifact is a REWORK, arm one reviewer with the OLD VERSION and instruct it to diff for
DELETIONS, not only for what got louder.** This is the mirror of the twentieth run's amplification
rule and it cost more. **The sympathetic lenses were structurally incapable of the finding**, because
a deletion does not exist in the document they were reading; that is an arming failure, not a reviewer
failure.
(2) **Deletions and improvements sort themselves BY SECTION, and the sort runs backwards.** Every
improvement landed in the teaching sections and every deletion in the action section (the plan), which
is the only part that touches the outcome. **Diff the ACTION section against the artifact's own
DIAGNOSIS section**: those two drift apart while the prose improves, and here the plan contradicted a
tier table printed three sections above it.
(3) **The concession cross-check paid again, in the direction of confirming rather than refuting.**
The nemesis expected the twelve animated figures to be decorative and instead recomputed every trace
against the SVG's own step attributes and conceded all twelve correct, including a Floyd's-cycle
figure whose two markers genuinely meet at the arithmetically correct node. A hostile lens conceding
the thing it went in expecting to break is still the highest-confidence signal the panel produces.
⚠️ Also confirmed: **the orchestrator's own verification pass needs the same scrutiny as the
artifact.** A cross-reference sweep run before the panel reported clean while missing half its targets
(the pattern was lowercase-only); the nemesis found those too.

Twenty-second and twenty-third successes, 2026-08-26, two panels in one day on an interview-prep
walkthrough library and its hub pages. The first (nine lenses over nine new walkthrough documents:
five code skeptics, two reader-twins, nemesis, paladin) returned 41 findings with ZERO blocker
overlap between lenses for the twelfth measured time; the nemesis's best catches were a procedure
that performed the wrong check (an editor that does not type-check until Run, described as
"watching it compile"), and a frequency-ranking claim refuted by the sanctioned source's OWN TABLE
two paragraphs above the prose asserting it, an error that had propagated source -> spec -> brief
-> page and was fixed at all four layers plus banned-gated. The second panel produced a NEW
CHARTER RULE now standing: **when an artifact's promise is verbatim citation, charter the nemesis
to diff every quotation character-by-character against the source.** Result: 6 of 12 quote-styled
blocks were quoting the research digest's PARAPHRASE, one with an invented word, under a footer
promising verbatim fidelity, and the root cause was the orchestrator's own spec stamping
"verbatim" on unverified strings (spec-attack rule vindicated again). Quotation marks join the
borrowed-trust costume list: they confer said-by-a-person authority that no ordinary review
re-checks. The concession cross-check paid symmetrically: the four genuinely verbatim quotes were
character-exact, and the builder had even overridden the faulty spec correctly in one place,
proving the discrimination was learnable and simply never demanded.

Twenty-first success 2026-09-29 on peckworks-cadmesh DEV-RUN-5, a ten-feature autonomous build
completed in one day and reported green, reviewed at the owner's request AFTER the fact and at a
size he set ("no full court", "non-frontier models whenever possible"): the nemesis on Sonnet plus
ONE dispassionate reachable-input-corners skeptic on Sonnet, both isolated, both armed with the
repo, the eleven commits, the run ledger, every dated claim in the project brief, the nine test
corrections the run had made (by name, with the stated reason for each) and a ten-item
hunting-ground list, both licensed to run the tools under a temp projects root. 15 findings survived
orchestrator verification (each reproduced against the code before banking), zero false positives,
about 400k tokens and 22 minutes. Division of labor held a twenty-first time: the nemesis found the
systemic ones (a split guard counting `.vals()` while the exporter took `.val()`, so a two-body part
packed as one box with the guard green; one POST killing the dev server; docs less honest than the
code; a teaching skill contradicting its own prompts; two of nine test corrections fitted to the
code), the corner skeptic found the precise ones (a flat floor 0.5 mm above the bed counted as
contact; a drive-relative zip component escaping the import; a redactor blind to lower-case drive
letters and Git Bash paths; an `=N` copying the wrong number). The concession cross-check paid
twice: the nemesis conceded a report refactor "clean" and the import's drive-letter handling
"correct", and the skeptic's reproductions overturned both. Three refinements: (1) after an
AUTONOMOUS run, arm the reviewers with the run's own test CORRECTIONS by name and reason - the
honest majority (seven of nine here) is quick to adjudicate and the fitted minority is where the
author-as-judge drift lives; (2) a reachable-input-corners skeptic is worth more than a second
generalist on a code run, because author-written fixtures enumerate expectations while a corner
sweep enumerates inputs, and only inputs can reach a blind spot the author shares with the test;
(3) Sonnet was sufficient for both lenses on a code artifact with repo access and permission to
run things - the arming, not the tier, made the difference.

Twenty-second success 2026-09-29: a multi-agent build of per-folder navigation maps and a nine-page teaching site for two ASP.NET Core MVC repos. A read-only accuracy skeptic checked about 55 claims and every code excerpt and found nothing wrong. The nemesis, armed with the reader's own C#/.NET/SQL Server expertise and repo access, found the blocker it sailed past: an access-scoping guarantee ("a customer-role user sees only their own records") inherited from a research brief, which the list query did not enforce, so the pages taught a probable live data-exposure bug as a feature. Attacking the SPEC explained why: the writers' fact ladder said "brief first, code only for what the brief lacks", which forbids re-checking any claim the brief already makes. A second nemesis ran the author's own drift checker and made it lie (a `{token}` route placeholder in a document compiled to a match-all glob, blinding one check in 32 of 80 folders) and found staleness markers written as HTML comments, which the loader strips before the model reads them. Home-turf errors (cookie `HttpOnly` framed as a cross-origin risk, a SQL Server local variable described as parameter-sniffed) were caught only by the lens armed with the reader's expertise. Eight isolated lenses, almost no overlap.

Twenty-third success 2026-09-30: the same teaching site as the twenty-second, re-reviewed twice more: once after its
fix pass, once after its diagrams were rebuilt as step-through animations and its prose rewritten. About 50 findings
across the two rounds, zero false positives among the MAJORs after orchestrator verification. Four refinements:
(1) **The re-review found a new BLOCKER inside the fix.** The corrected pages described customer scoping performed by
role branches that can never execute, because a class-level authorization attribute excludes that role. **When a
claim says code PROTECTS something, verify the protecting branch is reachable**; a guard that cannot run is not a
guard, and a reader who knows the framework will trust the sentence anyway.
(2) **The canonical facts file was itself too absolute** ("two places only"; the code had four), and a rule allowing
superlatives "only if the facts file proves them" laundered it into six pages. Arm the nemesis against the canonical
source as well as the pages: a single source of truth is also a single point of failure.
(3) **In a picture, position and length are claims.** Every label and caption of an animated figure can be right while
its drawn order or bar length asserts something false (a read drawn during rendering that runs after an outside call;
bar lengths implying the opposite of a sibling page's inference). A layout gate that checks every animation state for
overlap cannot see this; say so in the charter.
(4) **A prose-only rewrite is not claim-safe.** A later plain-language pass that passed every gate had changed 10
claims, 7 by dropping a hedge ("inferred", "not verified", "apparently"). Diff a rewrite against its archived version;
the hedge class became a zero-token check, and a drift auditor reads for the rest.

Twenty-fourth success 2026-09-30 on an interactive three.js web page (a 3D schema explorer, one HTML file plus a
schema pipeline), run SOLO at the owner's request as his stated finish line ("you'll know you're done when it
passes nemesis review"): one nemesis on a cheaper tier, isolated, armed with the repo, the owner's request verbatim,
the reader's home-turf expertise (SQL Server) and licence to write its own browser harness. Three rounds, 23
findings, zero false positives after orchestrator verification, about 345k tokens in total. Round one: 9 findings,
led by a home-turf label lie only the expertise-armed lens would rank first ("FK" drawn on columns that had only a
name-based guess behind them, no constraint), a memory model that needed a gigabyte at 300 tables, and an anchor
that pointed at the wrong row past a display limit. Round two, on the fixed page: three new MAJORs, two inside the
fixes (the two shapes now listed under Common Mistakes), all invisible to the author's 42 green checks. Round
three: PASSES, minors only. Three refinements, baked in above: (1) for an interactive artifact the reviewer must
RUN it, with its own harness and a wider listening channel than the author's; (2) the author's check script is an
artifact too, and "tests the reported instance, not the rule" is its characteristic defect right after a findings
round; (3) the verification round can go back to the SAME reviewer with its context intact: it kept its harness,
re-ran its own reproductions, and cost about a third of a fresh round, while the round that hunts NEW defects in
the fixes is still better served by a fresh, isolated lens. Also confirmed: a pass verdict from a reviewer told
"do not invent a major to avoid conceding, and do not concede one that is real" came with five honest minors
attached, which is what a credible pass looks like.

Twenty-fifth success 2026-10-01, the same interactive page through two more feature builds (a click-versus-
double-click model with a new layout, then a "roll up" animation), again SOLO on a cheaper tier, and this time ONE
reviewer resumed across all four rounds. Each build went needs-fixes, then passes; 20 findings, zero false
positives; about 316k tokens for the four rounds against 140k to 200k for a single fresh round. Refinements:
(1) **The accumulate-then-undo shape** (now under Common Mistakes): the one MAJOR of the second build, invisible to
139 green checks that never moved the camera between roll and unroll. (2) **Split the builder of the checks from
the author of the code.** A separate cheaper agent was briefed to write assertions for the RULES from a plain
description of the behaviour, to leave a failing assertion failing, and to look at its own screenshots. It caught
a 44 ms frame regression and a control overlap before the reviewer ran, and the reviewer then attacked that script
as an artifact (it found a click test aimed at the smallest instance and a camera check that restated the code).
(3) **Ask for taste separately from defects.** When the owner's finish line is a look, charter one paragraph,
at most three concrete items, marked as taste and kept out of the severity ranking. It produced the change that
most improved the look (a scanner beam instead of a hard edge) without inflating the findings. (4) **A resumed
reviewer verifies well and hunts new defects less widely**: rounds two and four confirmed fixes with its own
reproductions and found only minors, including two inside the fixes (a skip that bypassed a side effect; a fixed
pixel guess). For a risky fix pass, a fresh lens is still the stronger hunter; for confirmation, resume.
(5) **A screenshot of an animation must be taken inside the animation**: the reviewer twice judged a 0.45 second
effect from frames taken after it had settled, and said so. Give the timing in the brief.

Twenty-sixth success 2026-10-02 on peckworks-screensavers: two new painted savers (Halloween, Christmas) and
three animated additions (a boat, a flock, a waving arm), two SOLO opus runs, each isolated and armed with the
diff, the built exes, the author's renders, leave to render its own seeds, shapes and long run times, and a hunt
list of the repo's past findings. 11 findings, 11 real, zero false positives, about 390K for both. The pattern
of catches is worth naming because it repeats the first screensaver review almost exactly: (1) **a thing placed
at "horizon plus a constant"** sailed over land on 1 seed in 13 (the near ridge dips below the horizon on some
seeds); the fix is the repo's own rule, ask the scenery; (2) **N random placements with no clearance test**
tangled on half of seeds (birds into X shapes); (3) **a float clock, twice** (a float copy of a double clock, and
phases that grow unbounded), both dead after days; (4) **a docs claim one size too grand** ("behind the trees"
when geometry says only the corner branches can cover him); (5) **sub-pixel animation that rounds to nothing**
(a bob of 0.43 px); (6) a portrait screen getting a tenth of the snow, because the count followed width over
height while the size followed the size unit. Two process points: both runs were held until the owner had
approved the look full screen, and every finding survived; and the orchestrator's own verify-then-push chain
pushed on a FAILED check (EP-134), so the review's rigor was undone by a pipeline that did not read its gate.

Twenty-seventh success 2026-10-05/06 on peckworks-screensavers: "happenings", small random animated events, 79 of
them across four savers, each set built by cheaper helper models from a common brief and reviewed by Claude from
render sheets before the owner's look. Four SOLO opus runs (one per saver; the last two in parallel because 20 events
each is all one lens can cover deeply), each armed with the commit, the built program, leave to render its own seeds
and screen shapes, a reflection harness for counts, and a hunt list of the repo's earlier findings. 26 findings, 26
real, about 1.1M tokens for the four. Pattern of catches: every defect was SYSTEMIC (shared draw depth, where walkers
stand, cost stacking, claims, a stencil built from the wrong copy, placement so strict an event almost never shows),
never in one helper's drawing, and each became a numbered rule in the recipe the next helpers are briefed with, so the
spec-attack rule paid four times. Three refinements, baked in above: (1) the BLOCKER lived in time, a deck that jammed
after 2.6 minutes, found only by simulating the scheduler for 15 to 20 minutes; (2) a domain persona outside the
artifact's technical domain (a picture-book illustrator) surfaced cultural and natural-world errors (a crescent moon
that rose at dusk, out-of-season insects) that the graphics lens would not rank; (3) the orchestrator broke a running
reviewer's build with a mid-review rebuild, so reviewers now get their own copy. Also confirmed: a monthly spend limit
refused an opus reviewer mid-chain and a cheaper retry too; the review waited a day and nothing shipped unreviewed.

Twenty-eighth success 2026-10-07/08 on a .NET image-overlay library, five runs on Sonnet across one
build: a SPEC review (174K) that found the defaults change would silently rewrite every judged card and that the
planned golden test could not fail (a whole-canvas mean passed with the wrong seller, rating, or no QR code at all;
the reviewer measured it), both designed out before code; a REPO review (187K) that found a BLOCKER by building a
hostile input (a second JPEG frame header bypassed the pixel cap: 100 Mpx decoded against a 50 Mpx cap); a VERIFICATION
round resumed on the same reviewer (218K) that confirmed the fixes dead with its own probes and found a NEW major inside
the fix pass (a wrong limit, 2953 for 134, written into three documents); and a PRE-PUSH round (131K) that converged,
independently, with the guardian on the one defect a green Windows suite hid: a test needing a Windows-only font, so
the never-run Ubuntu CI leg would have gone red on its first run in front of the author's colleagues. Refinements:
(1) **A CI workflow that has never run is a claim like any other.** Arm the reviewer to read it against every test for
platform-bound assumptions (system fonts, `C:\` paths, `.exe` names, case-sensitive file systems, line endings), and
have the orchestrator prove it on a throwaway branch before the protected branch; this one passed first time only
because both lenses had read it. (2) **Arm the spec review with the code's own history**: the lab that rendered every
judged card derived from the live defaults, a fact visible only in the code, and the spec's "nothing judged changes"
was false until the reviewer opened it. (3) **A golden image test is a claim about what it can catch**: make the
reviewer mutate the inputs and report which defects pass the tolerance before the test is trusted.

Calibration run 2026-10-08 (a null result, recorded so the skill's record is not only wins): a two-file pre-push diff
on an ASP.NET Core report page (an icon copied from a sibling app, one CSS width rule, five label lines), already
approved by the owner's eye over four rounds and already passed by a code reviewer twice. Nemesis on Sonnet, armed
with a shared brief, the sibling repo and its own copy of the app on its own port; about 83K. It rendered six widths
in both states, verified every claim the change made about existing code, found no blocker and four honest minors
(inert size attributes, an unstated spec reading, cross-app parity, a pre-existing accessibility gap), and conceded
the rest. Its one useful output was a sentence for the pull request. Lesson: on a small diff the owner has judged by
eye, the nemesis mostly certifies; say so in the estimate and let the owner choose (he did, and chose to run it).

Success 2026-10-16 on peckworks-screensavers (Sakura Pond round fifteen: a turtle rebuilt for fluid 3D motion, a
koi shadow and swim-wave fix for two owner complaints, a hunger mood, two helper-built animals, and two new pieces
of a shared mind kit), run SOLO on the top model at the owner's one-line request, isolated, armed with its own
built copy, the previous build, the diff, the owner's words verbatim, the author's numbers as claims and the kit's
instruments, with licence to splice its own loggers and simulate 20 minutes. First round 447K, 46 min: 2 MAJOR, 6
MINOR, 8 of 8 real. Then the SAME reviewer resumed for confirmation (514K, 18 min): 5 confirmed, 2 partly, 1
changed shape, 6 new minors, "safe to ship". Refinements, each field-proven this run:
(1) **A reviewer that can SUBTRACT a known per-point offset from the measured shape splits a symptom into its
causes.** The author's worm metric (bend reversals along the drawn spine) had barely moved after a wave and a
turn-rate fix; the reviewer removed each spine point's known screen sink and re-ran it: 95% of the worm frames
were the DEPTH profile laid along the body (a clamp sawtooth, an unshifted trail, the honest dive history drawn as
a vertical S), not the wave. The fix the author then made (a stiff vertical spine) took the as-drawn metric from 5%
to 0.3%. Charter a reviewer on any shape complaint to decompose the measured shape by its sources before judging
the author's fix.
(2) **The fix pass regressed the field twice, and only the author's own re-run of the full instrument set caught
it.** A change to the shared steering kit's contract (made for the turtle) doubled every koi's touches; a
whole-body lift by the bed clamp slid tails up the screen. Neither reached the confirmation round because the
orchestrator re-ran the complete timeline after each fix. Make that explicit in the fix pass: the confirmation
round verifies the fixes; it is not the place to discover a fix broke a neighbour.
(3) **Resume for confirmation, with the author's claims restated as claims.** The resumed reviewer kept its
instruments, re-ran its own reproductions and found two defects INSIDE the fixes (a surface probe that read the
air as a body, so no float ever reached the top; a chase that had changed from "swims away" to "orbits"). About
half the cost of a fresh round, and it also refuted the author's causal cost story with one measurement (mean
depth, mixed): a causal claim in a commit message is a claim like any other.
(4) **The subagent harness refused to write the report file**; the reviewer returned the full report as its
message. Say in the charter that the message IS the report, so the reviewer does not spend effort on a file.
(5) The reviewer judged a deliberate rule exemption (a buoyant turtle rising while still, against the pond's own
no-slide rule) by measuring the drift and saying how it reads, and handed the call to the owner: a review that
names a trade-off as a trade-off, with numbers, is worth more than one that forces it either way.
(6) **Field case 2026-10-19 (a creature round on a painted pond, nine findings, two confirmation rounds, "safe to
ship" on the third pass).** Three lessons for the fix pass. (a) The reviewer's metric is the judge of the fix, not
the author's: a "standstill 0 s" count passed a froglet that wiggled in a pocket for 57 s (the reviewer measured
"confined within 12 px for T s"); an "overlap over 8 px" count passed ducklings that shuddered (the reviewer
measured direction reversals per run, 0 before the fix, 13 to 49 after). Charter the confirmation round to RE-RUN
ITS OWN INSTRUMENTS and have the author adopt them into the kit the same day, then run them before the next fix
list goes out. (b) A claim in the author's fix list is an artifact: the author wrote "said in the docs" of a list
never written, and the reviewer grepped it. Tell the reviewer to grep every claim about docs, comments and
commit messages, not only code. (c) A fix pass that needs more than a handful of patches is a missing instrument,
not a hard bug: eight patches on one snake jam until the log carried the number the step rule actually reads (the
head's own clearance and blocked flag); then one patch. Ask the reviewer, when a fix chain runs long, to name the
quantity the failing rule reads and whether the author's log carries it. Cost shape: 395k review, 553k and 589k
confirmations (same reviewer resumed), about a day of the author's time, 27 instrumented builds.

**Field case 2026-10-29 (a nemesis on a REVIEW, not on the work).** The owner of a painted screensaver, after six rounds of patches on one complaint, ordered an independent review of the 3D world and "a nemesis of his own" on that review, then the review revised. The reviewer (isolated, with a repo copy, renders and logs) found the structural fault in one pass and prototyped a fix. The nemesis, armed the same way, caught three overreaches the orchestrator would have acted on: the prototype "cut cleanly" only for the body and left fins and eyes floating on the rock (one render showed it); a proposed rebuild step would have brought back a fault the owner had rejected (a deliberately stiff spine, recorded in the rules file); and a scale change quietly undid two of the owner's verdicts (the review misreported the history). Every finding was conceded on evidence and the review was reordered: shape first, the owner's choice as a separate step with side-by-side renders. The shape that worked: give the nemesis the same artifact access as the reviewer (build, render, logs), the owner's verbatim words as the bar, and the rules file as the record of what the owner praised; charter it to attack the PROPOSAL's steps (does each leave the owner something better; what verdict does it reverse; what does the prototype actually show) as hard as the diagnosis. Then send the nemesis file back to the reviewer with "concede or rebut with evidence, per finding" and act only on the revised review.

(7) **Field case 2026-11-05 (an animator reviewer on a farm saver, three confirmation rounds in a morning, 295K, 363K,
414K).** The same reviewer resumed each time with the author's fixes restated as numbered claims and its own
numbers asked for; its copy of the repo was a plain folder refreshed by a recursive copy of the source and rebuilt
from scratch, and the author's own dumps were pinned to a fixed story start so the reviewer's windows matched.
Round one: nine claims mostly held, fourteen new defects (a blocker: a sprite sheet cut the grazing deer's head off
along a ruled line). Round two: seven of ten confirmed, two new majors INSIDE the fixes (a pose jump at a seam the
fix created; hand points beyond the arm's reach). Round three: six of ten confirmed, one new major (turn books that
read as a squashed card, needing drawn views). Three things held: a confirmation round's first job is the seams the
fixes made, so charter it to look there; a reviewer's "pro fix" that is a drawing job is reported to the owner with
its cost rather than attempted in the same pass; and the budget (two rounds here, three spent) ends the loop, with
the owner deferring further refinements closing it, not a clean report.

Success 2026-11-06 on peckworks-screensavers (the Thanksgiving saver, seven rounds of one day: squirrels with tree dens, a
curl turn, a perch and a romp; a hitched tractor), run SOLO on opus at the owner's "do a nemesis real quick", AFTER his
"looks great" on the last round, with its own plain copy of the repo, the day's diff, the owner's seven asks verbatim, the
author's claims restated as claims, the instruments, and licence to render and log: 267k tokens, 26 minutes, 20 runs. Nine
findings, nine verified against the code, none dropped. The division that held: the author's instruments read "0 refused,
0 frozen" on every log and were blind to a squirrel confined 272 s beside a pumpkin because nothing was ever tried; the
reviewer brought the pond's old "confined within 12 px for T s" measure and found it in 7 of 8 logs. The blocker lived in
the round the owner had just praised: a den trip whose page books used different anchors (a 59 px jump) and whose author
had judged it on a contact sheet that cropped the WRONG animal (the tool matched any squirrel). Three refinements: (1) a
verdict on a round is a verdict on its direction, so the nemesis runs on it anyway, and the author's own look-check tool is
an artifact to attack (it named no animal); (2) charter the reviewer to bring the project's OLD metrics to the new feature
(a confinement count outlived the pond it was written for); (3) after the fix pass, the reviewer's metric found a tenth
cause the review could not have seen: a feature added in parallel (a farm dog whose bark reached the patch) froze the
squirrels, and the stall read as a steering pocket. When a build runs alongside the review, re-run the reviewer's measures
on the merged result and read the animal's reactions, not only its position, before fixing what the metric names.

Success 2026-11-30 on an internal operations page (a tracking board: a model change so rows missing one field stay
visible, a column reorder on a position-keyed table, and 13 emails filed as records), at the owner's "run a nemesis on
it when you're done", AFTER the model change was already live. Nemesis (sonnet, drove a frozen copy at seven widths,
245k over two passes) plus a reading skeptic (sonnet, raw mail against the filed summaries, 193k). The column reorder,
the part the author feared, was conceded whole (the reviewer remapped the old page itself and diffed). The findings
were all in the part already shipped: one predicate redefined for a display fix (about 30 callers) had put two records
into an email draft addressed to an outside person; "waits on X" held for 2 of 11 visible input patterns; three of 13
summaries stated the author's reading as the mail's words. Three refinements: (1) for a change to a shared predicate,
charter the reviewer to list every caller whose output LEAVES the page (a draft, a send, an export) before anything
else; (2) give the reading skeptic the instruction to enumerate every input pattern of the rule and compare each with
the owner's one-sentence description, since the sentence the owner approved is the spec; (3) a review asked for "when
you're done" may arrive after the live step, so say in the report which findings are live now, first.

Success 2026-12-08 on a Claude Code mod (an event-driven plugin that wraps every tool call, drives an LED board over
HTTP and mutes a second driver with a keepalive file), at the owner's "use a nemesis when you're done", BEFORE the new
version was loaded. Nemesis (opus, 205k) plus a time-simulation skeptic (opus, 207k), each with a frozen copy; BOTH
built a fake engine with a virtual clock and ran the real module, unasked in the nemesis's case. Converged: a retry
keyed on "the device answers" while "the device showed it" kept failing (1,923 requests in 5 simulated minutes, the
flag flapping 2,500 times), an open question overwritten by a brief scene's restore, a timer stopped for good by an end
event that has no matching start, a counter with no decrement path. Singles that verified: the mute was held for the
whole session, working or not (240 of 240 samples); the exit handler overran the engine's 1.5 s bound. 24 of the
skeptic's 50 checks failed before the fixes, 7 after (limits left open on purpose, each named to the owner). Two
refinements: (1) a fix can blind the reviewer's own check: one scenario read a stats file the fix stopped writing and
reported zero, and one called an API without the new argument; after a fix pass, show each re-run check that it can
still see the thing, or mark it not judged; (2) re-running the skeptic's harness after the first fix batch exposed a
regression the fixes caused (a heartbeat that now stopped during a long outage), so keep the harness and run it after
EVERY batch, not once at the end.

Follow-up the same day: the next version (four new features) was gated on the kept harness alone (the same 7 fails,
none new) and went out with no reviewer, said to the owner in those words. A kept harness is a regression gate, not a
review: it cannot see faults in features written after it, and the report must not let "simulation passed" read as
"reviewed".

# The paladin lens (was paladin-review): field notes

## Provenance

Born 2026-07-19 as the supportive mirror of `nemesis-review`, RED → GREEN tested at authoring
time on a small "about to merge this PR" artifact (a JS settings-sync change to a public repo)
carrying a planted secret-leak footgun and a planted under-sell (a real intent-inversion bug the
PR described as "tidy up, nothing risky").

- **RED (2 isolated neutral baselines, realistic "quick sanity check, good to merge?" ask):**
  both caught the token leak and framed it well (public repo, rotate the token) — so **secret-leak
  detection is NOT this skill's differential; a capable neutral reviewer already nails it**. But
  both **missed the under-sell and inverted it**: neither told the author they had fixed a real
  bug (the old `=== true` silently posted `false` for every web-form value); instead both made the
  author *warier* of the change. Neither flagged the **blast radius** (devices left in a wrong
  state by the old broken behavior).
- **GREEN (same artifact + ask, paladin charter):** surfaced both misses — "Claim the bug fix,
  this is not cleanup" and "devices will start actually enabling them; flag it to whoever operates
  them" — while still ranking the leak the #1 BLOCKER. It also demonstrated **both honesty-gate
  halves firing in-line**: it refused to cry wolf on an unverifiable finding ("I can't see the
  form markup, so I won't cry wolf — MINOR, conditional") and corrected a scary over-claim *down*
  ("pushing to the public repo does not itself expose the secret string; the leak is at runtime —
  real, but not the bomb"). Verdict led with the blocker, no reassurance, no gush.

Two honesty caveats on that test, recorded so this section stays defensible cold: (1) the FIRST,
naive RED (a maximally-thorough ask on a sign-posted artifact) caught both plants — the
differential only appears under the realistic casual ask, so what the test isolates is narrower
than "neutral review can't find under-sells." (2) The GREEN arm differed from RED in two variables
at once (the persona AND an explicit instruction set naming the three hunting grounds), so the
PERSONA's added value over a bare instruction set is not yet isolated; a third arm (neutral
reviewer, same three instructions, no life-debt) remains to be run. What is proven: the hunting
grounds are real and a default review misses them. What is not yet proven: that the costume
outperforms the checklist.

Lesson baked into "When NOT to use" and Common Mistakes: the paladin's value is the author-facing
lens (self-harm framing, under-sell, blast radius), not out-finding a good reviewer on defects —
so pair it with the nemesis and domain skeptics, never substitute it for them.

First field win 2026-07-19, hours after authoring, on this skill ITSELF (full pair + a
dispassionate skill-design skeptic, isolated, repo access): the panel found net-new confirmed
defects in the freshly-committed skill — the paladin led on the finding that its own Provenance
had NO RECEIPT (the test artifacts had been deleted in a routine "clean up junk" pass; prose
claims with no evidence, the author's #1 exposure), and the skeptic found the unguarded
invented-win channel and the missing coverage floor, both now fixed above. The run also
demonstrated the skill's worst failure mode LIVE: the paladin's own praise section padded two
motivated compliments around one real one, caught only by the orchestrator's discount-the-praise
filter — and raised one false alarm (a "backwards security example" that verification against the
real artifact killed: the token was runtime-env, not committed). The system held: warnings
verified, praise discounted, one under-sell banked. Receipts for the authoring test and this
episode: [[paladin-review-works]] in memory.

Second field win 2026-07-19 on the peckworks-bonsai nebari round-2 plan (full court, pre-build).
The paladin out-found the domain experts twice: (1) its top bomb (the flagship meander law
cannot pass its own test) was independently confirmed by the nemesis and implementer twin with
matching real-rng numbers - and the paladin alone SIMULATED THE FIX (per-root arc bias) before
proposing it, which the orchestrator then re-verified 200/200; (2) its far-side rib eruption
corner overrode a domain skeptic's explicit concession (the skeptic's 252-config sweep never
moved trunkHeight). Its under-sell finding was real and nearly free: the before/after render
pairs at the maintainer's own logged camera angles - the before set already existed and was one
cleanup pass from being lost; the plan now forbids deleting it and requires the pairs in the
handoff. Audience-landing bomb also banked: the handoff must name the deferred branch-look
complaint as out of scope, or the maintainer reads the round as a miss. Pattern to keep: the
paladin hunting "what detonates in front of the decider at HIS logged poses" found the
rootCount-8 rib-ring failure that defaults-only verification structurally hides.

Third field win 2026-07-23, on a 41-document pre-send sweep (the maintainer's staged resumes +
cover letters, about to go to employers), run alongside SIX parallel line-level proofreaders. The
paladin out-found the entire proofreader pool on every highest-severity class: a tailoring
annotation about the employer left verbatim in the candidate's own skills section (the literal
screenshot-and-mock scenario the maintainer had named as his fear); fabricated stack claims with
zero baseline support, verified by grepping the source-of-truth files; a banned not-yet-built
capability claim that had survived earlier greps because it was HYPHEN-SPLIT across a line wrap
(the paladin's own note: "do not assume a grep that missed it means an interviewer will" — now a
standing rule: normalize whitespace before grepping for banned phrases); and true metrics pinned
to the wrong system, indefensible under "walk me through that bullet." Its single under-sell
survived verification (publicly inspectable repos uncited in exactly the applications whose
readers would check) and cost ~14 characters per file to bank. Both orchestrator filters earned
their keep in the same run: one proofreader-pool alarm was rejected because the "fix" would have
fabricated a number the source of truth never contained, and reviewer quotes proved unreliable
enough (3 of 82 fix pairs misquoted or mis-attributed the file) that count-asserted
verify-before-edit was load-bearing, not ceremony. Division of labor confirmed: proofreaders find
typos; the paladin finds what gets you mocked or caught.

Fourth field win 2026-08-04, JobKit pre-ship (full court, repo already PUBLIC - the boundary was
crossed, so the hunt was detect-and-defuse). The paladin's #1 bomb was one no code review could
see: the repo's own doctrine docs said browser-history mining was a "HARD NO... not something you
ship to someone else" while the shipped default was ON - a public self-contradiction with the
author's name on it, fixed by dated in-place reversal (keep the original judgment, date the
change, explain the narrowing) rather than deletion. Its #2 (bare `python` in every skill; the
first command fails on 100% of clean Macs, the target platform) and its audience-landing findings
(a marketplace README with no install command; a real first name characterized as
"non-technical, never consulted" in a public doc) were all verified real. The under-sell section
survived the discount-the-praise filter at 4-for-4, each with the exact buried line (the
never-fabricate-a-date mechanism, the rejection/no-response split, the vocabulary-as-data design,
the folder-keying fix the original had written off as permanent). Division of labor held: the
nemesis proved what was broken; only the paladin read the DOCS AGAINST THE PRODUCT and the
product against its audience.

Fifth field win 2026-08-11, and the first run that measured the skill's own failure mode in the wild.
Two separate artifacts the same day: a set of interview-prep pages, and a technical teaching page.

**The win.** On the prep pages the paladin was initially SKIPPED. Four other lenses ran (an adversarial
reviewer, a follow-up skeptic, two cold readers), everything looked handled, and the author reported the
work as done. The maintainer then asked whether the paladin had been run. It had not. Run late, it
returned **the highest-severity finding of the day, and one no other lens could reach**: the document the
interview panel was physically holding described the candidate, in his own words, as working alone, on the
exact axis that round was convened to assess. Nothing in the prep mentioned it. **A missing lens does not
degrade a review, it silently deletes a category**, and the deletion is invisible precisely because the
remaining lenses all report clean in their own columns. Its second-tier findings were also all verified
real: a pipeline diagram whose ordering contradicted the artifact's own code samples, a prediction about
the event's content sourced only to a marketing statistic, and a citation that was accurate about a
failure while sitting adjacent to a mechanism the author's repositories did not contain.

**The failure mode, measured twice in one day, and this is why the verify-every-alarm filter exists.**
Both were quantitative, both were confidently stated, and both were killed by going to the primary source:
- It counted test-method *attributes* in source, reported roughly 667, and warned that a claim of "800+"
  on a sent document was unverified and likely inflated. **Running the suite returned 818.** The claim was
  correct and the alarm had inverted the truth. One attribute with several data rows runs as several
  tests; a static count is not a runtime count.
- It described an architecture-decision document as "tracked in git, public," and built an under-sell
  finding on that basis. **`git ls-files` showed the file untracked.** Banking it would have had the author
  pointing a reader at something that does not exist, which is the exact catastrophe the skill exists to
  prevent, delivered by the reviewer the author is most inclined to believe.

Two refinements, both now load-bearing. **(1) The orchestrator's discount-the-praise rule has a mirror:
discount the paladin's NUMBERS too.** Devotion over-reports on risk the way hostility over-reports on
severity, and a guardian who has just found a real blocker is at his most persuasive precisely when the
next finding should be checked hardest. **(2) When the paladin makes a claim about what exists, run the
command rather than reading the claim**: `git ls-files` for "it is committed," the test runner for a count,
the compiler for an API. Its instinct about *where* to look was right both times; its measurement was
wrong both times, which is a very specific and useful shape to know about this lens.

Sixth field win 2026-08-13, a panel-interview prep page, run in the same batch as the nemesis. Its top
bombs were disjoint again, and two were classes no other lens hunts: **a research leak scripted into
the author's own mouth** (the page's worked dialogue and a rehearsal row both had the author asking a
question that presupposed a fact only researching the audience could supply, in the exact blocks the
page tells the reader to absorb verbatim), and **a study plan that quietly overflowed the runway**
(the page's linked shelf totaled roughly nine hours of reading against one remaining day, introduced
across four places with the largest late additions unranked; the defusal was one ranked plan plus an
explicit cut-without-guilt list). Its under-sell section went four-for-four on verification: an
already-cleared claimable tool experience the page never mentioned, a compiler-enforced invariant
test whose two halves were taught two hundred lines apart, a months-earlier design decision that had
made a later migration cheap and was never told as one story, and coupling two count-corrections so
they travel in one breath instead of surfacing as a pattern. Its numbers HELD this run: both
quantitative checks (a test-runner count and a git-tracking check) verified correct, consistent with
the verify-every-alarm rule being about verification, not distrust.

Seventh field win 2026-10-07/08, an author's FIRST push of a library to a company GitHub, two
runs on Sonnet (91K, 98K). Run one, the night before: no secrets, names or tooling in the tree or
the commit messages (checked with `git ls-files` and `git log`, not the disk), and four bombs only
the author's-outcome lens raises: the pre-squash tag one `git push --tags` from publishing old
history; no licence and no stated owner for artwork compiled into the package; real customer-looking
data in git, put to the author as HIS call rather than fixed; a `global.json` floor that would fail a
colleague's first build. Its five under-sells were all real (each cited by file) and all moved onto
the README's first screen. Run two, on the final tree: it found, independently of the adversarial
review, the BLOCKER that mattered most to the author's outcome, the never-run CI workflow going red
on Ubuntu on its first run. Refinements: (1) **for a first push, the first thing colleagues see is
the Actions tab**: arm the guardian with the workflow and every test it runs, and hunt "what turns
red on the first run with your name on it"; the remedy that worked was a throwaway branch run first.
(2) **Put data and licence questions to the author as decisions, not fixes**: both were company
facts only he could supply ("the artwork is owned by the company"), and he settled them in one line
each once the ask was one line each.

Eighth run 2026-10-08, an author's first pull request in a second company repo (two files, Sonnet, about 75K). No
bomb; every check it ran held (staged set, line endings with `--ignore-space-at-eol`, identity, base commit, a
forbidden attribution trailer the session's own reminder would have added). Its drafted PR description was used
almost verbatim, after the orchestrator corrected one number in it: it named a test vehicle the author had never
screenshotted. Third time this lens has stated a checkable fact wrongly (after 2026-08-11's two); its instinct for
what to check stays right, and its numbers still need a read against the source before the author hears them.

# The court checklist (was review-court): field notes

## Provenance

Born 2026-07-19, the review-time half of the "holy spirit" alongside the mechanical
`deletion-tripwire` (design context: `docs/specs/2026-07-19-deletion-tripwire-design.md`,
Problem section). RED baseline is documented field failure, not synthetic test: (1) the
2026-07-07 hand-rolled ceremony that silently dropped the pairing rule across seven reviews;
(2) the 2026-07-19 cleanup pass that deleted a skill's only test receipts, caught only when
the paladin was convened afterward ([[paladin-review-works]]); (3) the same-day paladin
self-review run, where every ceremony step (dual invocation, intent framing, verify-pass,
praise-discount) was held together solely by the orchestrator remembering each rule — it
held that day, and this skill exists so it never has to be remembered again.

**Testability note (same class as the lab's memory-type skills):** this is a cross-session
discipline skill. Its value is that the checklist is READ at convening time rather than
reconstructed from memory — a failure mode that is structurally not reproducible in a
single-shot test, where any instructions present in the prompt are present and attended to.
Per the lab's documented lesson, the load-bearing layer is the recall mechanism (this file,
invoked fresh each time), not the judgment prose. Field wins to be appended per the
Provenance win rule.

Field lesson 2026-07-20 (peckworks-bonsai fin round), the "When to convene" rule earning its
place: RED = the court was convened on a look-driven DESIGN before the maintainer had approved
the look; ~1.15M tokens (this session; ~2M+ across two runs) hardened the technical correctness
of a nebari the maintainer then rejected on sight. GREEN, same day: for the redirect, the fix
was validated by a throwaway spike (one standalone script + 4 renders, zero core edits, NO
court, NO build) shown to the maintainer's eye first. The cheap render answered the binding
question (does the blend kill the seam) that the entire court could not. The court did its job
correctly both times; the lesson is purely WHEN to spend it. See the "When to convene" section.

Dial-down 2026-07-21 (token audit of the bonsai + job-search transcripts). Measured: individual
reviewers cost ~80-130k each; a full pre-paladin panel (nemesis + 4 skeptics + reader-twin) ran
~560k; and the biggest spends by far were TDD BUILD swarms (1-2.3M per session), NOT reviews.
Two rules changed as a result: (1) **mandatory pairing dropped** — nemesis and paladin run
independently, chosen by the risk (soundness vs author-outcome); the default is nemesis + one.
(2) **the full court is capped at 4 reviewers and the automatic second re-verify round is
removed** — now a single targeted re-derive, only for a disputed, decision-changing blocker. The
ceremony's discipline value (intent packet, verify-pass, receipts, invoke-fresh) is unchanged;
only the default panel SIZE and the auto-escalation were cut. The mandatory-pairing rule was a
same-session over-correction (added 2026-07-19, measured too costly 2026-07-21); the lesson is
that a "never forget the other lens" rule should route through a risk check, not fire unconditionally.

Field win 2026-07-19 (same day as authoring), peckworks-bonsai nebari round-2 plan: first full
ceremony run. All six steps executed from the checklist; the steps proved individually
load-bearing: the intent packet let the paladin catch an audience-landing miss (deferred scope
unnamed in the handoff); the pairing rule meant a paladin finding overrode a skeptic's
concession (far-side rib eruption; verify-pass re-derivation sided with the finding); the
verify pass re-simulated the proposed FIX before adoption, not just the findings; receipts
(the pre-change render set) were identified as evidence and protected in the plan before any
cleanup could touch them. Result: 3 blockers + 5 majors fixed in spec and plan before a line
of build code existed. Verdict doc: peckworks-bonsai
docs/superpowers/reviews/2026-07-19-nebari2-panel-verdict.md.

Field win 2026-08-04 (JobKit pre-ship, peckworks-jobdashboard): three-reviewer panel (nemesis +
paladin + corners skeptic, ~300k), every step from the checklist. The intent packet earned its
step-0 position: quoting the author's verbatim frustrations ("I literally can't follow anything
you're doing") and naming the two deciders (a non-technical Mac user, then the author) is what
let reviewers find audience-landing blockers (bare `python` fails on every clean Mac; a README
with no install command) that artifact-only review cannot see. Convergence worked as designed
(all three independently found the same unreachable-code blocker), and the verify-pass dropped
nothing but re-reproduced every finding before the author saw any. One miss worth keeping: the
provenance-win appends to the earning skills were owed "in the same session" and were only
written two days later during closeout - the step is easy to drop once fixes start landing;
treat it as part of step 6, not an afterthought.

**Field case 2026-12-07: a change that widens who can read a file puts the whole file in scope, not its diff.** A hostile review of two diffs (about 2,300 lines) before two pull requests, one into a live product kept by someone else. Two isolated readers saw the diffs only: the nemesis armed as the receiving maintainer, and the paladin guarding the author's outcome with that maintainer. The orchestrator then checked every quoted line against the diff files by search before passing anything on. About 390k helper tokens, about 19 minutes.

Both readers, independently, put the same two items on top. Nobody had run the feature inside the host application (every host test faked the data source and the store, and all hand runs used a small sample site), and the host built from an unpinned sibling folder. The author closed both within minutes by reading the host's code.

The miss: both readers noticed one working note, with a colleague's first name, in a script the change made publicly readable. The orchestrator passed it on with "search the whole file, the readers saw only the changed parts". The author's search found something far larger. The same file, unchanged by the diff, held hand-typed customer entries, staff first names dozens of times and outside addresses. On the old internal site that harmed nobody. The change moved the file to a place served before sign-in on a public product. No diff line showed it, because the content had not changed. Its audience had.

Rule: when a change widens who can read a file (a new host, a new route, a library's public folder, a published repo), the whole file is in scope. Hand the reviewer the full file, or have the author search it for names, addresses and customer data before the review is called done.

Smaller notes. The paladin's most used output was five lines of pull request text saying what the maintainer must do first, plus a short "do not claim" list. One paladin "win" was wider than an earlier finding allowed; cross-checking narrowed the claim before it reached the author. One finding was dropped because the author's own posted record had already refuted it, and the reply said so.

**Field case 2026-12-15: a second round on the fixes paid, and both rounds still missed the loaded copy.** A small browser add-on. A first review found 9 confirmed defects; a second review of the fix pass found 7 more, all inside the fixes: a filter that dropped the real item, an in-flight job never cancelled, a guard that started after the await, and a test that asserted the second click was "ignored" when the real effect was the question wiped off the screen (a test that asserts the event, not its effect).

Both rounds read the files. The first failure in real use lived between the files and the copy the user had loaded: the host kept one half from load time and read the other fresh, and the author had changed the message format between them. No test harness could see it, because it loads fresh.

Charter line worth carrying: ask what the user is running right now, and how it could differ from what was reviewed.

**Field case 2026-12-16: the finding became a simulation test, and the test then caught the fix four times.** A tray app with a small state machine (switch the screensaver for a season, hand it back after, never take away one picked by hand). The author's 17 tests passed. The nemesis simulated years of days and showed the main promise broken three ways: two seasons back to back, a file missing for one day, and no year in the stored key. The domain skeptic, run beside it, found every Windows call correct, so the split of work held: one lens for the calls, one for the behaviour over time.

What paid most was keeping the reviewer's method instead of only its findings. The fix pass added a three-year, 300-seed simulation as a permanent test that prints the last 25 days when it fails. It failed four times against the author's own successive fixes, each time on a case nobody had listed (a pick made while the program was not running, a pick that lands back on the same item, a pick after the last day). Two of the four were wrong models in the test, two were real gaps.

Also from that day: three of the author's own checks reported a result they had not measured (a setup step that had failed and was ignored, an idle clock read from the wrong counter, and a watch started while the thing it waits for was already running). A check script prints its preconditions as it reads them back, and refuses to give a verdict when one is false.
