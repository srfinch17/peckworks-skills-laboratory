# guarding-silent-failures: field notes

Dated cases and the win log, moved out of SKILL.md on 2026-11-16 so the skill loads only its
rules. Nothing in this file loads automatically. Open it when a rule's application is unclear,
or to add a new case. Skill names appear as they were when each note was written.

## Provenance

Extended 2026-08-19 with the truncate-then-fail case: a `UnicodeEncodeError` mid-write that
emptied a 21 KB document, a second misleading `anchor not found` error on the retry, and the
shell-heredoc backslash collapse that caused the encoding fault in the first place.

Distilled 2026-08-09 from a peckworks-cadmesh session that hit all of these in one day: a fillet
that ate 38% of a part and rendered fine, an AO pass that rendered pure black with no console
error (a missing `RenderPass` meant AO was multiplied over an empty buffer), an AO pass that then
"worked" and did nothing (normalised-depth units), a ridge probe that was blind to splines, a
cleanup that reported removing twelve files it had not touched, and a build check that was flaky
because `publicDir` copied 15MB of models into `dist/` on every run. Related skills:
[cadquery-modeling] for the geometry-specific traps, [look-driven-iteration] for output judged by
eye, [nemesis-review] for adversarial review before committing.
- 2026-09-02: a new plain-prose gate's first sweep returned 70 hits, 59 of them the gate's own artifacts (headings counted as prose, a bold label split from the definition after it, "1,000" read as "000", a number re-flagged at every reuse after being sourced once). Positive-testing the guard before queuing human work on its output saved a 59-item false fix list. The same day four of the orchestrator's own scripted fixes failed while printing success and were caught only by gates written for other reasons.

## Field case: an attribute is not a state (2026-09-09)

A slide-out panel's body had `hidden` set and the acceptance recorded `bodyHidden: true`, and
the panel rendered OPEN, because an author rule `section.tool { display:flex }` beats the UA
`[hidden]`. The check measured the attribute the code set, not the effect the user sees; it
could not fail. Rule: prove a UI state by its computed effect (`getComputedStyle(el).display`,
a bounding rect, a pixel), never by the flag that was supposed to produce it. Same family: a
dock "fit" measured with three hint lines EMPTY (0 px each under `:empty{display:none}`) passed
a panel that overflowed once they were populated; populate every state line, then measure.
Both found by reviewers who asked "what would this check look like if the thing were broken?"

## Field case 2026-09-10 — an instrument blind to its own first write

`nothing_lands_under_projects` snapshotted the tree in case 5 — after case 1 had already
written `__pycache__/model.pyc` beside the model. The check passed on every run while the
law it enforced ("a preview writes nothing under projects/") was false. Two lessons: (1) take
the BASELINE before any action in the process, not before the case; (2) the fix was proven by
making the test fail on purpose (comment out `sys.dont_write_bytecode`, watch red, restore,
watch green) — a guard that has never been red has not been tested. Same night, the other
direction: a literal 50 ms poll "z==7 && spinner hidden && slider==3" counted 160 samples of a
LEGITIMATE state (the first build truthfully shown, spinner already run, second build queued);
the per-swap MutationObserver that asked the real question ("was a spinner shown for THIS
landing") found 0. An instrument can also be wrong by counting the truth as a failure — write
the question the check answers, then check the check answers it.

## Field case 2026-09-28: the launcher rewrote the request, and the success was measured one step short

Building Windows screensavers, three plausible results were each wrong about a different thing:

- **The harness changed the input.** `Start-Process saver.scr /c` should open the settings dialog.
  It "hung" instead. A stack dump (`dotnet-stack report -p <pid>`) showed the process in its
  full-screen mode: the `.scr` shell association silently replaces the arguments with `/S`. The
  product was fine; the launcher lied. Rule: when a test result is surprising, **check that the
  thing under test received the input you think you sent**, and look inside the live process
  before theorizing about the code. (Launch with `UseShellExecute = false`.)
- **The harness changed the environment.** A manual full-screen launch from a background shell
  showed the taskbar on top. Real launches never do: Windows runs them on a separate desktop and
  grants focus. Reproducing through the real entry point (asking Windows to start the
  screensaver) settled it. A test launch path is itself an ingredient; isolate it.
- **"Done" was measured on the artifact, not on what the user sees.** After an install, the file
  was in `System32` with a matching hash, so the report said "it's in your Screen Saver Settings
  list". The user saw no such entry: the dialog had been open since an earlier install and builds
  its list only when it opens. Asking Windows to open it again just re-focused the stale copy.
  The guard that followed: the installer closes any open copy, opens a fresh one, **reads the
  dropdown** (Win32 `CB_GETLBTEXT`, since UI Automation could not see it) and prints whether the
  new entry is listed. Proven both ways: the old dialog's process was replaced, and a bogus name
  produced FAIL with a nonzero exit.

Same shape as "an attribute is not a state" above: the check stopped one hop before the consumer.

## Field case 2026-09-29: a checker that read its patterns from the documents it checked

A drift checker let a map group files with a glob. Any `{...}` span was treated as a wildcard, so a route placeholder such as `{token}` in a map compiled to `.*` and matched every file name: "no unlisted files" printed clean in 32 of 80 folders, including every folder that changed most. Found only when an adversarial reviewer was told to make the tool report clean on a wrong map. Fix: accept only backticked globs that carry a file extension, refuse any pattern that also matches a random probe name, and ship `--selftest`, which plants every failure class in a scratch repository and fails if any check stays silent. Sibling the same day, the opposite failure: a PreToolUse guard that matched the raw command text blocked a legitimate edit because a heredoc body only mentioned the guarded command. Strip heredoc bodies and quoted strings before matching, and test both a real invocation (blocked) and a mention (allowed).

## Field case 2026-09-30: four quiet failures in one afternoon of tool setup

Setting up a database MCP server and reorganizing a memory store produced four failures that each looked like
success, and one rule that covers two of them.

- **A CLI that accepted flags and wrote half of them.** A config tool's `add` command took `--fields.name` and
  `--fields.description`, printed "Added new entity", and wrote no fields at all; the same tool marked a real primary
  key `primary-key: false`. Read the written file after every generator step. Better: generate the config from a
  script that is the source of truth, and ship a `--check` that asserts its safety properties (negative-tested with
  planted violations).
- **A validator that exits 0 on the fatal case.** The config validator warned that every request would run as
  anonymous, which meant the only role granted any permission would never apply and every read would be refused, and
  it still exited 0. Treat `warn:` lines as failures in the smoke test; an exit code is a summary, not the finding.
- **An index that outlived its target.** A repository README still listed a sample that the repository had deleted
  (the folder returned 404), contradicting a blog that said it was gone. Check the thing, not the list of things.
- **"Restarted" that did not reach the process.** Environment variables reach a process only at launch; the session
  under test was a child of a terminal opened hours before the variable was set. Settle it by measuring (the stored
  value, the process ancestry and start times), not by the claim.

**Make before break** (two moves, one of each outcome): moving a hook's script before removing the setting that
pointed at it made every subsequent shell command fail, including the one meant to remove the setting. Splitting a
file that a hook parses went cleanly, because the hook was extended to read the new files FIRST and its output (episode
count, next id) was compared before and after. Before moving, renaming or splitting anything, find everything that reads
it; rewire the readers first; move second; compare their output.

## Field case 2026-10-07: a preview that borrowed a sibling's default input, and a check that only covered the real path

A test page's live card drew its QR code from a data block shared with an older page. That block encoded the OLDER
page's sample link, so the live card showed a smaller, wrong code in a tile sized for the real one. The decoder check
ran on every real card and passed, because the real renders took the right link; the preview was never decoded and a
screenshot "looked like a code". The owner's eye caught it.

Two silent-failure shapes in one: a **second arrival path** for an input (a helper with its own default beside the
explicit value the caller meant), and a **check scoped to the artefact that was already right**. Guards: pass shared
inputs explicitly and remove the default, or make the default fail loud when a caller has a real value; and when two
renderers must agree, the check compares them (decode the preview's modules against the real render's), it does not
only bless one. The follow-on tester that drove the page found a second quiet defect (a command built from a stale
value), which is the usual pattern: the first found bug marks a seam where more hide.

## Field case 2026-10-16: an instrument that ran to completion and measured nothing, and a blink that tuned a knob

Three quiet failures in one screensaver round, all of the same family: the artefact looked produced.

1. **The run completed; the log was empty.** A `sed -i` from Git Bash rewrote a CRLF source file with LF endings.
   The instrument splice (a Python script that patches a logger into a copy of the source by exact text) carries
   CRLF in its patterns, so its assertion fired. The PowerShell wrapper piped the script's output through a
   `Select-String` filter for the lines worth reading, which dropped the traceback. The unpatched copy built, ran
   its 9000 frames with exit code 0, and left three zero-byte logs. The summary printed "koi frames: 0 (nan%)" and
   that line was the only tell. Guard: a measurement run asserts on its ARTEFACT (the log has at least N rows, the
   count is above zero) before anything is printed, and a wrapper never filters a tool's stderr out of view; a zero
   or a nan where a count belongs is a failed run, never a clean one.
2. **A fade that stepped on "equal".** `fade += (target - fade >= 0 ? dt : -dt)` at `target == fade == 0` steps up,
   then back down: a 6% ghost of a hiding mouse drawn every other frame for the whole hide, and a visibility flag
   that flipped with it (1,391 "visits" in three minutes). The helper that built it then tuned the animal's visit
   gap against the inflated visibility count, so the parameter was wrong for a reason nobody could see in the code
   it was set in. Guard: step toward a target by the SIGN of the gap and skip when there is none; derive a
   visibility from the state, never from the fade; and read a parameter tuned "to meet the measure" as suspect
   whenever the measure's instrument has not itself been checked.
3. **A "room" probe that read the air as a body.** A probe 0.03 above a floating turtle, meant to ask "is a fish
   above me", crossed the surface once the turtle was within 0.03 of it; the room function returns 0 for "above
   the water" exactly as it does for "inside a fish", so every float stopped four pixels short of the surface,
   in every run, and the breath ring (its threshold was looser) kept firing. Guard: a function that returns one
   sentinel for several reasons must not be asked a question that only one of the reasons answers; clamp the
   probe to the domain, or ask the specific question (the bodies alone).

## Field case 2026-10-26: a soft effect passed by its code, and a dump that was not of its log

Two from one day on an animated pond. (1) A silt puff (a soft alpha disc under a fish, dimmed again by the water's
murk) was written, built and described as visible. Measured, it lifted a 45 px disc at its logged spot by 0.2 grey
levels: present in the frame buffer, invisible to anyone. The strip "showed nothing", which was read as "the effect is
missing" before the number said "the effect is there and too faint". For anything soft (alpha, haze, a glow, a sheen)
the existence check is a measured lift at the logged spot, with a floor (a grey level) under which it does not count;
the picture is the second check. (2) The strip itself was a phantom: the frames came from a newer build than the log
that named the moment, and the two timelines had diverged, so the sheet followed the wrong animal. A seed repeats a
BUILD, not a scene. Rule: a log and the frames read against it come from one process, written together; a run script
that can write one writes both. Both faults wore the costume of a creature bug for an hour. [EP-159]

## Field case 2026-10-26 (b): a cap on a growing file is not a guard until something leaves

A project's instructions file, loaded whole into every session, took a dated diary entry per round of work until it was
184,591 characters, 4.6 times the size at which the tool prints "Large CLAUDE.md will impact performance". The warning went
to the human's terminal at every session start; the agent that appended to the file never saw it, and every session paid
about 45,000 tokens before its first word. The fix split the diary out verbatim and added a FAIL to the repo's verify step
at 38,000. Two rounds later the file was 37,878. A ceiling with a rule that says "distil" is a reminder dressed as a guard
(see "A stated intention is an artefact that looks like the work"): the guard holds only with a rule for what LEAVES
(every addition moves an older passage out, kept elsewhere) and a headroom check (within 10 percent of the cap, prune
before stopping). And a message that only the human can see is a measurement the agent never takes: ask for the exact
text, then diagnose from it. [EP-161]

## Field case 2026-11-11: three checks that looked at the wrong thing

From one animated-feature session.

1. **A crowd test knows where bodies are, not where they are going.** Two animals chose the same landing spot half a second apart; each found it empty and they sat one inside the other for 77 of 79 sampled seconds. The cure was one shared question asked by every choice of destination: is somebody there OR on their way there. Any "is this free" check over moving agents must include claims on destinations, not only current positions.
2. **A passing check that did not look at the thing.** A "settings dialog opens" check passed for weeks while the dialog was taller than the screen, so the last controls and the OK button were unreachable. The saved screenshot was clipped at the screen edge, which was the evidence, and nobody read it. When a check saves a picture, the picture's own size and edges are data: a capture exactly as tall as the screen is a clipped capture.
3. **Two runs of one seed, and two clocks in one log.** The same seed gave different positions on two runs (work painted on side threads, a start that waited on them in real time), so a frame dump aimed with an earlier run's log filmed the wrong seconds; and one subsystem's log clock ran 6.0 s behind the dump's clock, so a second dump filmed empty snow. Diff two logs of the same seed before any two-pass "log, then film" workflow; otherwise log and film in the same run with a wide window. When a log has more than one clock, write the offset at the top of the instrument. (Extends the 2026-10-26 case above: a seed repeats a build, not always a run.)

## Field case 2026-11-11 (b): the patch that did not apply, and the filter that hid the hit

From the same session.

1. **A patch that wrote nothing, chained with ";" to the steps that trusted it.** A Python patch script asserted three anchors before writing the file. The third anchor was wrong, so the script wrote nothing and raised. The command line joined the patch, the build and six filmed test runs with ";", so the build said OK and the runs ran: about five minutes of filming on unchanged code, read as "the fix did nothing". Guard: the patch prints one word on success and the build is chained behind it with "&&", never ";". The same holds for an announcement ("sent", "done") placed after the ";" (case 2026-12-09, item 2).
2. **A filter on a detector's output is a claim about where the thing is.** A pop detector's report was filtered to the part of the picture where the animal was assumed to be (x over 1050). The animal's creep began at x 960. The filtered report was empty and "no pops" went to the owner, then was retracted when a strip was opened. Guard: read the place from the log first, and when a filtered report is empty, print the unfiltered count beside it.

## Field case 2026-12-01: moving a 6,300 file folder into a git repo

From one migration session. The copy, the push and a fresh clone were each checked by content hash. Five things still went wrong, all in the checks and tools around the copy.

1. **An exclusion written by name covered one folder and missed its twin.** Build output was excluded as "bin and obj under folder A". Before the copy, a census printed what each rule left behind (count and file types), and a separate listing asked for any `bin` or `obj` outside folder A. It found a second project. Print what each exclusion actually matched, and ask where else the same shape lives.
2. **Two sides of a comparison, read two different ways.** A page diff read the old file as bytes from git and the new file through text-mode `open()`, which turns CRLF into LF. 79 "differences" appeared, every one a line ending. Read both sides with the same call before believing a difference, or an equality.
3. **"Safe to run twice" was tested twice in a row, and not after the target changed.** A merge script copied notes into a store and flagged a same-name file with different content as a conflict. Twice in a row it was quiet. Run again after one note had been edited in the store, it reported a conflict and wrote a duplicate. The source of a one-time import has to be marked as imported, and a repeat run has to be tested after legitimate change, the only time it differs from the first run.
4. **A manifest of "tracked files", taken before the add.** The save step listed files git already tracked, so a file created since the last add was missing from the manifest, and the verify step published in a handoff note would have failed on a clone. Found by running that instruction against the repo it described, right after writing it.
5. **The test location failed, not the thing tested.** A clone made under a 110 character scratch path pushed some files past 260 characters. One script crashed with "No such file", and an older shell refused to create a link. From a short path both passed. Before diagnosing a failure in a copy, check what differs about where the copy sits.

What held: predicting the file count before each step (5,029 copied, 5,026 tracked, both exact), cloning with the hostile line-ending setting on purpose, and flipping one file's line endings in the clone to prove the verify step could fail.

## Field case 2026-12-07: a derived artifact outlived the thing it was fitted to, and a ruler that could not see the change judged the change

From one 3D texturing session.

1. **Camera positions outlived the body they were fitted to.** The positions were fitted to a 3D body. The body was replaced, then replaced again, and the positions were not refitted. Nothing errored: the page drew, and the paint tore. For a day two reviewers explained the tears as a limit of the model, and one built a ranking on it. Refitting moved the measured error from about 13 and 17 cm to about 6. Guard: a derived artifact carries the identity (a hash) of what it was derived from, and a mismatch is a refusal or a loud flag.
2. **A ruler that could not see the change.** A test of scaling a body per axis was judged by outline overlap after the cameras were refitted. That measure had not moved for a 4 percent width change on another car, so the "failed" verdict said nothing. Before reading a null or a "worse", show that the ruler moves for a change of that size.
3. **A tool's number read as a fault.** A tool reported 40 to 48 percent of faces "unseen", which looked like a bug. Reading the tool's source first (six rules that skip a face, with line numbers) let the reviewer predict where the unseen faces would be before any rerun. The map matched on the large regions and missed on small relief. Read the tool's rule before treating its number as a fault, and write the prediction down first.
4. **A guard that exists only in a debug build.** From the same source: the tool only asserts that a forced label projects inside the image, so a release build fills the missing pixels with magenta. It also fills holes of up to 100 faces by itself, so generated pixels were being counted as painted. A guard that exists only in a debug build is not a guard.

## Field case 2026-12-07 (b): one parse error ran none of the command, and a written-once file was edited three times before anything compared two timestamps

1. **One parse error ran none of the command.** A single PowerShell call was meant to post two status lines and edit a board file. A string held `"$now: text"`. PowerShell reads `$now:` as a scoped variable, the whole script failed to parse, and NOTHING ran, including the two posts that came before the bad line. The only sign was the error text. The fix is `${now}`. Before running such a step again, check whether its first effect landed, so nothing is posted twice.
2. **A rule nobody checks is a reminder.** A mailbox protocol said a message is written once and never edited. On one day three questions were edited after their replies had been written. One addition held a question that sat unread for about half an hour, found only by chance in a status line. Twelve lines in the watcher (a question whose modified time is more than a minute after its newest reply) found all three on the first run, including one nobody knew about.

## Field case 2026-12-08: a self-test fed evidence the real job did not have, and a zero-noise run that told a code bug from a weak method

From one session advising other agents on fitting a 3D body to measurements and placing cameras.

1. **The self-test was more generous than the job.** A fitting routine with eight free numbers shipped with a passing self-test: a planted error came back within half a millimetre. The test gave it 36 reference points spread over the whole shape. The agents who ran it had 12 points in two clusters. Thirteen runs failed their frozen pass lines and one made the body worse. Re-running the same self-test with 12 points placed where the real ones were reproduced the failure in six runs of six. Here the test's INPUT was the easy control. Build a test's inputs from the job's evidence (how many, where, how noisy) and state that budget next to the result.
2. **Zero noise tells a code bug from a weak method.** Three camera-placement methods were tested on made-up cameras before being sent. Each failed, with errors of 3 to 9 cm where 1 was needed. The numbers were bad enough to doubt the test itself. One extra run with the click noise set to zero recovered the camera exactly, so the code was right and the method was too sensitive. A failing synthetic test gets a zero-noise run before anyone believes the failure or starts fixing code.
3. **A method one equation short, found only by writing its test.** One of those methods had gone out described as exactly determined. Writing the synthetic test showed a rotation the evidence could not see (two reference points lying on one line). The description read as complete; the test could not be written without the missing piece. Writing the test is the cheapest review a method gets.
4. **A number built on a reported figure nobody checked.** A scale factor was computed from a length another agent reported. The right length was a published specification the adviser already knew, and the two disagreed by 3 cm. The factor was tried and made the fit worse. A reported number gets one comparison with an independent source before anything is derived from it.
5. **A ruler changed twice in a day and a finding flipped sign.** Two bodies were compared on a raster that counted interior holes, then on a filled raster, then on an exact silhouette. On one photo the better body changed between the second and the third, after the finding had been written down. Freeze the ruler by name before a read that will be quoted, and restate any earlier finding when the ruler changes.
6. **A helper's "verbatim" is a digest.** Quotes from a vendor's documentation were fetched by a helper model and passed on as exact. They had been through a fetch tool's summary and the helper's own report, and one came from a different parameter than the claim it supported. Quotes relayed by a helper are a lead until one is checked against the page.

**Win.** The three placement methods never reached a build, because the test ran before the message that would have sent them. The one method sent on a too-easy test is case 1.

## Field case 2026-12-09: a matcher with a null beside it, an announcement after a semicolon, and a ledger in the folder that nobody searched

From one session sending compute jobs to a machine the sender could not reach or test on.

1. **The null set the floor, and nothing cleared it.** A job matched 23 close-up photos against 8 wide ones. Two controls rode inside it: a known case (a crop cut from a wide photo, which must match) and a null (the same close-up mirrored, which cannot). The known case passed 6 of 8. Every real close-up scored at its null's level (38 against a null of 42; 30 against 25), so the result was "placed 0 of 23" and no placement was read from it. Without the null the best raw scores would have looked like weak matches. A matcher or detector gets an input that cannot match, and its score is the floor a real result must clear.
2. **"Sent" went out after a semicolon.** One command built a job folder in an "&&" chain and then, after ";", posted the line telling another agent to run it. An assert in the chain failed, no folder was made, and the line was posted. It is the 11-11 (b) case with an announcement in place of a build. Guard: the announcement goes inside the "&&" chain, after a listing of the thing it announces.
3. **The ledger was in the folder and nobody searched it.** The project kept a ledger of nearly a thousand past results. That afternoon four pieces of advice went out against rows already in it; the matching job above repeated a negative recorded four weeks earlier. A fifth job was searched for first and withdrawn unsent. A record nobody searches fails silently: the repeat run returns a clean, plausible result that was already known. Guard: ask for the ledger at the start, and search it before a ranking, a recipe or a job leaves.

**Win.** The null and the known case were written into the job before it was sent, so a failed matcher could not be read as a finding.

## Field case 2026-12-13: a failed step behind a pipe, and a test run of nothing that passed

From one session building a small desktop app.

1. **The pipe answered for the program.** `tool add ... | tail -2 && run-tests`. The add failed with exit code 1 and saved an empty project list. The shell takes a pipeline's exit code from its LAST program, `tail` returned 0, and the chain went on. Another session had made the same slip days earlier, with a false "passed" sent to another agent. Run a step whose result matters on its own, or start the line with `set -o pipefail`.
2. **Zero tests is a pass.** The test runner, given the empty list, printed one warning and exited 0. Nothing had run. A pass is a count of tests that ran: read the number, and refuse zero.
3. **The first cause was wrong.** The failure was worked around in one minute and nearly written down with a guessed cause. A plain reproduction did not fail. Only adding the real projects' link to each other brought it back. Reproduce a cause before recording it, because a wrong note outlives the bug.
4. **The guard's first draft was too wide.** A hook to refuse the shape in case 1 passed its self-test. Run over 26,961 past commands it would have stopped 1,037, many of them harmless. Narrowed to chains that go on to commit, push, publish, install or test, it stopped 153. Replay a new guard over real history before switching it on: a self-test says it fires, only history says how often it annoys.

## Field case 2026-12-15: a program with a loaded half and a fresh half, checked only by a harness that loads everything fresh

From one session on a small browser add-on.

The host keeps one part of the program from load time and reads another part fresh from disk on every save. The author changed the message format between the two parts while the user's running copy held the older load. The user's first hand test failed at once. Two review rounds, eleven local checks and four real-site saves had not shown it, because the test harness always loads everything fresh and so cannot produce the mix.

The error text was also useless: the helper that shortens an address for the message threw on the bad input and hid the real error.

Guards: stamp a version in the fresh part, have the loaded part send its own version with each order, and refuse on mismatch with a plain "running an older copy, reload" message; add a self-check that fails if the two numbers differ. An error formatter must never throw: give it a fallback that prints the raw value.
