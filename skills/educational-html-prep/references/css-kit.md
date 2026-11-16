<!-- Moved out of SKILL.md on 2026-11-16. Rule sets are in the order they were learned. -->
## The reusable CSS kit

`assets/teaching-kit.css` holds the full set of utility classes used across the library:
`.teach` (accent-barred teaching panel) and `.cyan/.violet/.amber` variants, `.kicker` (eyebrow +
icon), `.fig`/`.figcap` (SVG figure frame), `.analogy` (Feynman aside), `.tgrid`/`.tcard` (mini
card grid), `.qa` (defend-it Q&A), `.courses`/`.course` (course-link cards). When building a NEW
standalone page, paste this kit into its `<style>` (after the page's `:root` token block) so it
stays self-contained. When ENHANCING a page that already has the kit (e.g. the roadmap), reuse the
existing classes (don't duplicate them).

### Two components added 2026-06-30 (Learning_Python + Learning_ClaudeCode_Commands)
- **`.cmp` side-by-side comparison**: a 2-column grid of two labeled code panels for "B explained via
  the A you already know" topics. Built for Python-for-a-C#-dev: blue `.lbl.cs` panel left, teal `.lbl.py`
  panel right; each `.col` wraps a label bar + a `pre`. **Lesson: for a TRANSLATION topic (learn
  language/tool B from the A the reader knows), side-by-side code beats a diagram**: put the two literally
  next to each other and the eye does the mapping. Collapses to 1 column under ~640px. Use `--adjacent`
  (blue) for the "known" side, `--have` (teal) for the "new" side. (Definition in `assets/teaching-kit.css`.)
- **`.cmdtbl` catalog table**: compact 2-col `<table>` (mono command/term in `--have`, description) for a
  reference page that must list MANY items briefly (e.g. the ~70 Claude Code slash commands). Group the
  items into several `.teach` blocks by theme, each holding one `.cmdtbl`, instead of one card per item.
  Optional inline `.pill` / `.pill.flow` tag to mark item subtypes. (Definition in the kit.)
- **Reference page vs lesson page:** when the maintainer wants a *reference* ("general learning, not interview prep"),
  drop the `.qa` "defend it cold" blocks and the interview framing; keep the teach → analogy → example
  rhythm and close with a short practical "why this page exists" `.ground` note instead. Lessons keep the
  adversarial Q&A; references don't.
- **Deep-dive selection = the reader's GOAL, not item popularity.** When asked to "add a few more deep
  dives, use your judgment," pick the items that retell the maintainer's THESIS. For the slash-commands page the
  winning four were the AI-native governance stack (`/memory`+CLAUDE.md, `/hooks`, the review gate, parallel
  orchestration) because together they *are* his positioning. A coherent cluster that spells out his pitch
  beats a longer flat list. Each deep dive: kicker → plain claim → `ul` of mechanics → `pre` examples → an
  `.analogy` that ties to the why.
- **Disambiguating a CONFUSABLE SIBLING feature (added 2026-07-02, ultracode deep dive).** When a page
  teaches a thing the reader will confuse with a well-known neighbor (ultracode vs `/effort max`), the
  highest-value figure is a **two-panel SVG comparison built around the SINGLE axis that separates them**
  (here: go DEEP / one agent thinks harder, vs go WIDE / a lead fans out to many subagents), one accent
  color per panel (orange `--signal` = max, violet `--violet` = ultracode). This is NOT the `.cmp` code
  grid; `.cmp` is for translating code B↔A. This is a plain inline-SVG two-box figure because the subjects
  are *behaviors/shapes*, not code. The reader's real question is "how is this different from the one I
  know," so answer it spatially, side by side, with the one distinction bolded. Pair it with an `.analogy`
  that names the same axis ("your best engineer all-nighter" vs "staffing a team with a lead"). Also:
  **inserting a deep dive MID-sequence into a numbered reference page means renumbering** the nav codes,
  every following `<h2 class="sh"><span class="n">`, and the footer version line (not just appending).
- **Em-dash watch (recurring):** they sneak into SVG `<text>` labels AND code-block comments. The pre-ship
  grep for "—" is non-optional; sibling pages (Learning_Docker) shipped with stray em-dashes, so don't
  copy a sibling's header line without re-checking it. (Learning_RAG "v3.1 FINAL" carried ~40, including
  one in the `<title>` browser tab; Learning_Docker "v2.1 FINAL" carried 49 more that survived until
  the 2026-07-06 library sweep. A page marked final is not exempt from the grep, and the rule is
  grep any page you TOUCH, not only pages you create.)

### Components + rules added 2026-07-05 (Learning_RAG v4, the clipmeta-mission revamp)
- **The WORKED TRACE (`.step` + `.chunk`, defs in the kit) is the highest-value section of a pipeline
  lesson:** walk ONE real input through every stage end-to-end (real question → retrieved chunks as
  cards with score chips → the assembled prompt → the cited answer), then the **failure twin** (the same
  pipeline refusing an input it can't handle). Isolated-persona QA rated the trace the best section on
  the page. Two hard rules: (a) the example must not disprove its own lesson: demonstrating semantic
  search with a question that near-quotes the source chunk proves keyword search would work too, so
  paraphrase until zero surface tokens overlap; (b) **watermark invented numbers IN the artifact**
  ("sim 0.78", "(simulated)"), not only in a caption; realistic fake output becomes "observed data"
  one lazy memory later. (c) **When the trace demos a REAL system the reader can inspect (their own
  API/device/repo), ground every endpoint against the FULL handler, both the success AND error paths,
  not a grep of error returns.** A grep of the 4xx/error strings shows you how it rejects but hides
  success-path behavior, the response shape it actually returns and any silent normalization (clamping,
  defaulting, echoing the input back). Read each demoed endpoint's whole handler. (Field case 2026-07-07,
  a matrix-board REST page: grounding on the doc + an error-return grep taught two confident falsehoods
  about the reader's own device, that it 400s on out-of-range input, when the firmware clamps and returns
  200, and that success is a bare `{status:ok}`, when it echoes the value set. An armed nemesis reading
  the real handler caught both; a curl of the device would have detonated them live. On a page whose
  example is the reader's own hardware, "verify every claim against the source" is the whole ballgame.)
- **`.evtbl` starter-eval table (defs in the kit):** when a lesson precedes a hands-on build, ship a
  runnable "steal this" table of input → expected-result pairs (plus a negative/refusal probe row,
  class `probe`) drawn from the learner's real corpus. Turns the first run into a measurable experiment.
- **Home-stack currency check:** in a `.cmp` translation section, verify every claim about the READER's
  own stack against its CURRENT state ("SQL can't do vectors" died on SQL Server 2025's DiskANN vector
  indexes). Translation sections date fastest exactly where the reader is most expert.
- **End a project-primer with a MISSION section:** corpus/scope in and out (with the defensible reason
  for what's out), the exact commands, a "make it yours" step, and a definition of done. Gate any
  first-person "walk me through what I built" story card ("true only AFTER the mission") until the
  learner has actually run it; a study page that scripts past-tense accomplishment is a provenance trap.
- **Verify-step gotcha:** after editing a served page, Playwright can screenshot a STALE cached copy
  (re-navigating to the same URL or a #hash does not re-fetch). Hard-reload with a cache-buster query
  (`?v=N`) and glance for one of your new strings in the shot before trusting it. Sibling gotcha
  (2026-07-15): on a page with `scroll-behavior:smooth`, `scrollIntoView()` + an immediate screenshot
  captures MID-ANIMATION (the shot shows the wrong section while your evaluate call returns the right
  element). Scroll with `behavior:'instant'` (`window.scrollTo({top: el.getBoundingClientRect().top +
  window.scrollY - navOffset, behavior:'instant'})`) before shooting. Also: the Playwright MCP blocks
  `file://` URLs, so a local page must be served over http (`py -m http.server`) to verify at all.

### Components + rules added 2026-07-05 (Learning_VSCode, the Visual-Studio-to-VS-Code page)
- **`.mtbl` translation-mapping table (defs in the kit):** the `.cmp` counterpart for TOOL/UI
  translation topics (editor, IDE, platform, workflow), where the subjects are features, not code.
  Three columns: the KNOWN thing (mono, `--adjacent` blue), its NEW twin (mono, `--have` teal), and
  a plain "how you get there" cell (the shortcut / menu path). Same known=blue / new=teal color
  contract as `.cmp`. Used twice on the page: the window-to-window translation table and the
  keyboard cheat sheet. Rule of thumb: code-to-code translation → `.cmp` side-by-side panels;
  feature-to-feature translation → `.mtbl` rows.
- **Answer the commissioner's VERBATIM questions as `.qa` blocks.** When a page is commissioned by a
  frustrated, question-filled ask ("do I need a folder?", "will it write files I have to commit?"),
  quote each literal question as a `.qa` with a "YOUR Q" tag and answer it in place, in the section
  that teaches the underlying concept. The reader sees their exact words taken seriously, and the
  page doubles as a checklist that nothing they asked went unanswered.
- **Topbar navcodes must be SHORT: one word after the number.** The topbar `.wrap` has a fixed
  54px height; two-word labels on a 9-section page wrapped the navcodes out of the bar and spilled
  them over the hero content. `05·files` not `05·what it writes`. Two short rows do fit inside the
  54px; long labels do not. Check the topbar in the hero screenshot, not just the figures.
- **SVG callout lines must END INSIDE the zone they label, not at its boundary.** A leader line
  terminating on the border between two zones reads as pointing at whichever zone has content
  nearest the endpoint (a sidebar callout that stopped at the sidebar/editor boundary read as
  labeling the editor's code). Land the endpoint several px inside the target region.
- **De-escalate before you teach (frustrated-learner pages).** When the ask itself says "I feel
  like I'm missing something / it's really easier than I think," open the hero by naming and
  defusing that feeling ("you are not missing something; you are used to the factory") and defuse
  each gripe explicitly where it's taught (the command palette is a search box, not a memory test).
  Emotional acknowledgment first buys the attention the mechanics need.
- **STANDING RULE: every standalone learning page needs a back-to-dashboard link (added 2026-06-30 after
  the maintainer: "these pages launch with no way back").** Put a `.backdash` pill as the FIRST child of the topbar
  `.wrap` (before `.brand`): a left-chevron + the **career-dashboard staircase mark** (the same teal/amber/
  orange bars as the favicon, as inline SVG) + "Dashboard". Class defs are in `assets/teaching-kit.css`.
  ⚠️ **PATH IS PER-FILE BY DEPTH**, because `type:"html"` guides are linked IN PLACE at their source (not
  copied to `guides/`): a page one folder under root (e.g. `AI-Native Target Roles/`) uses
  `href="../CareerDashboard.html"`; a root-level page uses `href="CareerDashboard.html"`. Compute it as
  `"../" * depth + "CareerDashboard.html"`. Do NOT add this to a public PRODUCT page (e.g. the GitHub Pages
  portfolio), only to dashboard-library study pages.

### Rules added 2026-07-06 (Learning_RAG §03: the target reader stalled live, mid-read)
The page's own target reader stopped reading and rejected the translation section: it used `float[384]`,
"nearest-neighbor", "ANN index", and an invented `Similarity()` SQL function before defining any of them,
and the isolated-persona QA pass had missed all four. Permanent rules:
- **Define-on-first-use is a HARD ordering constraint across the WHOLE page, not a per-section virtue.**
  A term defined in section 05 is undefined in section 03. Before shipping, walk the page in reading
  order and check every term of art against the earliest place it appears, including diagram labels,
  hero copy, and code comments, which the reader hits first. If a later section owns the deep dive, the
  first appearance still gets a one-clause gloss ("to *embed* a text is to compute its *vector*, a
  fixed-length list of numbers encoding its meaning; section 03 makes this precise").
- **Every literal number must carry its origin at first use.** A bare "384" (or 512, or 0.7) reads as
  arbitrary and destroys trust ("is there a reason it's not 324?"). State what fixes the number (the
  model's architecture: MiniLM works 384 wide per layer, 12 parallel attention blocks of 32; and get
  this FACT-CHECKED, the first draft of this very rule said "6 × 64" and was wrong), whether the
  reader can change it (only
  by swapping models, then re-embedding everything), and give it an analogy class (a hash width:
  SHA-256 always emits 256 bits regardless of input). Also mark example values AS examples ("k = 5 is
  this page's example; k is a knob, not a law") and name the corpus behind any scale claim ("fine at
  the lab's ~40-file corpus"), or the number reads as smuggled in.
- **Label pseudo-code as PSEUDO in the artifact: before the panel, in the panel label, and in a code
  comment.** An invented function in the reader's HOME language is a trap for exactly the expert the
  translation section targets: a T-SQL veteran will try to place `Similarity()` among the real functions
  he knows and conclude he's ignorant or the page is lying. Say it's invented, say why (to show the
  shape), and name the real construct it stands for (`VECTOR_DISTANCE` in SQL Server 2025).
- **QA a translation section with a KNOWN-side expert persona.** The standard noob/basics/expert pass
  missed all of the above because no persona was expert in the reader's home stack; only a SQL Server
  veteran instantly catches a fake T-SQL function or a wrong "computed column" analogy. When a page
  teaches B via known-A, one isolated reviewer must be an A-expert with ZERO B knowledge, reading in
  order, instructed to flag (1) any term used before defined, (2) any number without an origin, (3) any
  construct in language A they cannot place that isn't labeled invented.
- **Don't switch metaphors without a bridge.** If a vector was introduced as a POINT on a scatter plot,
  "vectors pointing the same direction" is a stall. Bridge in place: "a vector is both a point AND the
  arrow from zero out to that point; cosine compares the arrows' directions."

### Rules added 2026-07-07 (Learning_Docker post-patch rot: compliant on every rule, worse to read)
A fix pass applied 8 first-use glosses + purged 49 em-dashes, verified each finding applied and the
grep clean, and shipped a page the reader called the worst in the library. Every individual rule was
satisfied; the READING EXPERIENCE was never re-checked. Permanent rules:
- **Weave glosses, don't bolt them.** A first-use definition must be a teaching sentence (or a
  reorder so the definition precedes the use), never a parenthetical rammed into an existing
  sentence. One parenthetical max per sentence; if a sentence needs two glosses, split or
  restructure it. Tell: a sentence where the reader parses two nested asides before reaching the verb.
- **Never bulk-substitute punctuation.** An em-dash purge (or any mechanical text rewrite) must
  rewrite each SENTENCE, not swap the character; wholesale dash→colon produces colon soup. Tell:
  two or more colons in one sentence. Re-read every touched sentence aloud-in-your-head.
- **A patch pass ends with a whole-page re-read, not a checklist.** N locally-correct fixes can sum
  to a worse page. After applying findings, run a fresh READER-TWIN over the WHOLE artifact, and the
  delivery gate applies retroactively to any page a fix pass touched.
- **Code comments are not footnote space.** A comment longer than ~8 words belongs in a bullet
  below the block; long comments force horizontal scroll and bury the code's shape.
- **Worked trace is required for hands-on TOOL pages, not only pipeline lessons.** A build/run tool
  (Docker, git, a CLI) needs one real command sequence end to end with illustrative-watermarked
  terminal output, including the payoff moment (the cache hit, the failure twin). Descriptions of
  commands followed by interview Q&A teach recitation, not the tool.

### Rules added 2026-07-10 (Learning_CodebaseRAG, a defend-cold build log of the maintainer's OWN measured project)
A project build-log page (a diary of real changes + measured results, not a concept primer) has failure
modes a concept page does not. An armed nemesis caught three claims that would each have detonated on the
first interview follow-up; all three passed the reader-twin, which checks clarity, not truth. Permanent rules:
- **Verify every measured number against the repo's own source-of-truth, not the conversation.** On a page
  that reports the maintainer's own results, a figure written from memory or a session summary is a
  provenance trap: a fabricated "5 of 18 answers lost" contradicted his own `DECISIONS.md` ("7 of 18"), the
  exact number an interviewer who skims the public repo catches. ARM the nemesis panel with the ground-truth
  files (the decisions log, the results JSON, the actual handler) and instruct it to diff every quantitative
  claim against them. A number that disagrees with the maintainer's own repo is worse than an unmotivated
  one (the 2026-07-06 origin rule): it reads as a bluff, which is his #1 high-stakes hazard.
- **When a build-log narrates several sequential changes, check whether a later one NULLIFIES an earlier
  one, and make the page own the interaction.** Two individually-good changes shown as two clean wins is a
  trap: here, raising the refusal floor (change 1) was silently retired by the embedding swap (change 2),
  which lifted every score above the floor so it now catches zero of the fakes it was tuned to catch. The
  nemesis asks "didn't your second change undo your first?", and the honest answer ("yes, and that is why
  refusal now rests on the other layer") is MORE sophisticated than either win alone. Trace change-order
  effects explicitly.
- **Scope every absolute privacy/security negative to the exact stage; they are almost always false at some
  boundary.** "No code leaves the machine" was true for ingest/embed/retrieve but false at answer time (the
  retrieved passages go to the cloud model). Rewrite absolute negatives ("never", "fully offline", "nothing
  leaves") as stage-scoped claims. And when the maintainer's OWN public repo makes the same loose claim
  (this one did, in README + DECISIONS), FLAG it to him as a public-repo accuracy bug; do not silently copy
  it onto the study page. External-boundary claims are his hard-stop territory.
- **Both SVG failure modes from the workflow step-4 list bit again on the first render**, confirming the
  serve+screenshot gate is non-optional: a long ceiling label ran off the `viewBox` right edge, and the
  angle-labels plus their arc collided into garbled text at a shared origin. Both looked fine in source. Fixes
  were to left-anchor / shorten the overflowing label, and to delete the redundant label and spread the rest
  into the empty wedges around the origin. (Windows note: `Start-Process python -m http.server` with a
  spaces-path `--directory` arg silently exits; pass `-WorkingDirectory` instead.)

### Rules added 2026-07-11 (Learning_RAG v5: flight-plan-to-diary refresh + the interactive vector globe)
A page written as a mission FLIGHT PLAN got refreshed into a DIARY after the mission actually ran, then a
library-free interactive 3-D widget was added. New rules, all field-proven this run:
- **Refresh to a diary, but never fabricate the diary.** Flip "you will" to past tense ONLY for events the
  record supports. A prediction with no receipt ("you will hit this chunking hazard") becomes a present-tense
  hazard note, not a fake memory; converting it to "you hit this" invents an observation, the exact
  provenance trap the maintainer got burned by.
- **Arm the nemesis with the per-item RESULT files, not just the decision log.** This run's two best catches
  lived in per-question eval JSON that no prose summary mentioned: a guardrail whose measured score at the
  shipped config was 0-of-4 while the page said "refusals measured ✓", and two interventions that both hit
  the same 61% headline while sharing only 7 of their 11 item-level hits. Two rules fall out: when two
  aggregate numbers "match," diff the per-item records before the page says "confirmed"; and when a page
  says "measured," make it state the number, especially when the number is 0. The honest, caveated version
  of both reads MORE senior than the clean version, not less.
- **Reviewers race your fixes.** Agents dispatched before or during a fix batch report findings against the
  file as it was when they read it; three of four reviewers this run flagged at least one already-fixed
  item. Triage every finding against the CURRENT file before re-fixing, or you will churn.
- **An interactive canvas widget fits the offline-first constraints.** ~150 lines of hand-rolled vanilla-JS
  3-D on a `<canvas>` (rotation matrix, orthographic projection with mild perspective, painter-sort) runs
  inline with no libraries and works from `file://`. Design lessons: (a) find the picture where an invariant
  becomes physical: length-1 normalized vectors mean every chunk lives ON one unit sphere, so meaning IS
  direction and cosine IS closeness on the globe (analogy: cities on a globe, angle from the core = near);
  (b) place stand-in points at REAL angles matching the page's quoted scores so the rendered geometry is
  honest, and watermark where the scores came from; (c) give every point a fixed per-label dy offset:
  an interactive view collides at SOME rotation, and the INITIAL frame is the one to screenshot-verify
  (it is also all a prefers-reduced-motion user ever sees, so gate auto-rotate on that media query);
  (d) auto-rotate until first pointerdown, wheel-zoom clamped with preventDefault only over the canvas.
- **Verify an interactive beyond a screenshot.** A static shot proves one frame. Also: wrap init in
  try/catch setting `window.__ok` / `window.__err` and read them via browser evaluate; dispatch synthetic
  PointerEvents to exercise drag and click; count non-transparent pixels via `getImageData` to prove the
  canvas painted; and check one interaction's readout against the math (a clicked cos 0.45 must report
  acos = 63 degrees). All four caught nothing this run only because they existed.
- **An un-numbered "Interlude ·" card beats inserting a numbered section.** A new mid-page teaching block
  as a `.teach` card inside an existing section avoids renumbering nav codes AND every "section NN"
  cross-reference in prose, which is where renumbering errors breed.

### Rules added 2026-07-12 (the codebase-rag public Pages tour: a product page that cites its own repo as receipts)
A public repo-tour page (portfolio angle, hiring-manager reader, served by GitHub Pages from the repo
root) shipped after a three-lens panel (reader-twin + IR-domain skeptic + armed nemesis). New rules:
- **"Committed in this repository" is a claim to verify with `git ls-files`, never the local disk.**
  The page's whole thesis was receipts; the receipts (eval result JSONs) were GITIGNORED: present
  locally, absent from the public repo. The reader-twin and domain skeptic both sailed past it (they
  read the artifact); only the nemesis, told to follow the page's own directions to the evidence,
  checked what was tracked. Prefer fixing by COMMITTING the receipts (rescope the ignore) over
  softening the claim; committing preserves the page's thesis.
- **The project's own ground-truth docs are reviewable claims, not ground truth.** A number copied
  faithfully from the decision log ("7 of 18") was refuted by the rawest committed record (per-item
  eval JSON computes 6). Layering: raw result records > summary/decision docs > prose. Instruct the
  nemesis to RECOMPUTE load-bearing numbers from the raw layer, not cross-reference the summary; a
  page can be 100% faithful to a wrong source. When layers disagree, correct the artifact AND the
  mid-layer doc in the same change, and hunt the wrong number in SIBLING artifacts (it had already
  propagated to two learner pages).
- **When a viz composites disparate measurements onto one shared axis, the caption must split real
  from staged.** Plotting five different questions' top-chunk cosines against a single "reference
  question" axis reads as real geometry; the honest caption is "real measured cosines, staged
  layout," naming the arbitrary dimension (azimuth, chosen for label spacing). Interactive readouts
  must not re-state the fiction ("from its question," not "from the question"). Numbers-true and
  framing-true are separate checks: the domain skeptic verified every cosine CORRECT while the
  nemesis correctly attacked the same figure's geometry claim.
- **Real clustered data breaks canvas labels; split label from readout.** Honest scores all landed
  within ~52° of the pole, and long labels collided at the initial frame. Fix: short on-canvas
  labels ("hit · 0.85") + the full name in the click readout. Related layout traps, both bit this
  run: 9+ navcodes escape a FIXED-height 54px topbar (use min-height + vertical padding so the
  second row stays inside the bar), and under ~720px wide the page needs a media block (nav as a
  single scrollable row, wide tables display:block overflow-x) or mobile gets a 300px sticky bar
  plus horizontal body scroll.
- **Don't self-label honesty.** The reader-twin counted "honest" as self-description 8+ times;
  repeated trust-narration reads as the exact tell it tries to prevent. Disclose the ugly number
  plainly where it matters and let the receipts do the trust work. Same family: never narrate the
  epistemic strategy ("this is stated deliberately because...") - just state the fact.
- **Product-page voice, confirmed again:** no interview/defend framing on a public product page even
  when its content was born from interview-prep material (the commissioner said so explicitly);
  repo-tour voice, decision-fork cards instead of Q&A drills, and glosses still at FIRST use in
  reading order including hero chips and stat-tile cells (MCP, MRR, and the target repo's name were
  the misses this run).
- Tooling note: the Playwright MCP screenshot tool writes only inside the served repo's
  `.playwright-mcp/` (its allowed root); save shots there by absolute path, and DELETE the folder
  plus any stray QA files before committing - the nemesis flagged the debris as a publish tripwire
  one `git add .` away from shipping.

### Rules added 2026-07-13 (Learning_PlantFloor: a PRE-BUILD primer for a phased, two-lane architecture)
A learner page teaching a system that will be BUILT IN PHASES (phase 1: a bridge process relays device
data into the pipeline; phase 2: the device speaks the protocol itself) went through the standard
three-lens gate. New rules, all field-proven this run:
- **Gate every mechanism claim to the PHASE where it actually holds.** The page narrated MQTT's last-will
  offline detection as a generic "the device vanishes" story; in the phase-1 architecture the BRIDGE, not
  the device, holds the broker connection, so a device drop fires no last-will at all: the mechanism is
  only true in phase 2. Both sympathetic lenses verified the mechanism as CORRECT in isolation and sailed
  past; only the nemesis asked "whose connection is it in phase 1?" On any staged architecture, test each
  taught mechanism against the stage that owns the connection/resource, tag the claim with its phase in
  the artifact, and add an explicit phase-1 caveat card. Then propagate the same gate into the project's
  plan doc: the ungated version was there too, and fixing only the page leaves the two documents
  reinforcing the same false floor.
- **Passing the page's own self-test does not clear the definitions gate.** The reader-twin answered all
  the closed-book self-tests cold yet stalled hard on three tool proper nouns used but never defined; the
  quiz only tests what it tests, and the untaught names were not in it. Treat the twin's STALL LIST as the
  definitions signal and the quiz score as the comprehension signal; they are different instruments.
- **Pre-build honesty needs a "planned" watermark on size estimates too.** "~100 lines" and "ours" for
  code that does not exist yet read as measured and owned; write "planned: ~100 lines." Cousin of the
  numbers-origin rule: a line count for unwritten code is invented precision.
- **A named-sibling disambiguation is worth one parenthetical, not a paragraph.** When a taught feature
  collides with a formally-named sibling the reader may meet later (classic subscriptions vs a spec part
  literally named "PubSub"), one clause that names it and says "not what this project uses" arms the
  reader; anything longer reads as a footnote-tangent and the twin flags it as pure processing cost.

### Rules added 2026-07-14 (a company interview-prep page: source tiers, retract-in-place, and the flattening trap)
A prep page for a real upcoming conversation went through the full three-lens gate and produced rules that apply to
ANY page whose content is researched rather than invented. All four are field-proven this run:
- **RANK YOUR SOURCES BEFORE THEY SET THE PAGE'S PLAN, AND ESPECIALLY BEFORE THEY SET ITS TONE.** The tiers, worst
  to best: (4) SEO-generated "guide" sites are machine-written, cite nothing, hedge every sentence, and get REFUTED
  under verification; never build on one. (3) Public review/forum aggregates are WEAK: their per-company summary
  statistics are pooled across every role at the company, so a "difficulty 2 out of 5" can be computed from a sample
  containing zero people in the reader's actual field. (2) A message from the person actually running the process is
  PRIMARY: read it like a spec. (1) The organization's own structured record (its ATS/API/config, whatever the
  machine-readable source of truth is) is TRUSTED, because it IS the record rather than a memory of it.
  Field case: a page confidently told its reader the upcoming conversation would be "conversational, difficulty 2 of
  5, coding is light." Adversarial verification killed fourteen of fourteen such claims (they traced to tiers 3 and
  4), and the tier-2 source then stated in writing that it was a rigorous technical assessment. **A page that
  soothes a reader into under-preparing is worse than no page.** When the format is ambiguous, teach to the HARDER
  reading; over-preparation costs an evening, under-preparation costs the thing itself.
- **RETRACT IN PLACE; never quietly rewrite.** If a page has to reverse a claim, assume the reader already read the
  old version. Say what the page previously told them, say it was wrong, name the source that failed, and say what
  replaced it. A silent edit leaves the reader carrying the old belief with no idea it was withdrawn.
- **When the page describes the reader's OWN measured work, diff it against the raw records before they study from
  it.** Not the summary, not the decision log, not your notes: the rawest committed artifact. A study page will
  cheerfully flatten a nuanced multi-step result ("measured a bad baseline, diagnosed it with a probe, predicted a
  ceiling, hit it") into a single-cause slogan ("improved X from 11% to 61%"), and then hand the reader a number they
  cannot reconcile under one follow-up question. **The page can end up LESS honest than the repo it describes**, and
  the reader-twin is structurally blind to it (it checks clarity, not truth). See `nemesis-review`.
- **Teaching a mechanism BACKWARDS is the failure a sympathetic reviewer cannot catch.** A page taught an idempotency
  key as "do the work, then record the key, then respond," which leaves open the exact crash window it had just
  warned about; the correct mechanism claims the key FIRST, atomically, before doing the work. The reader-twin
  paraphrased the wrong version back confidently and scored itself SOLID. Only an armed domain skeptic and the
  nemesis caught it. **For any mechanism with a failure mode, make one reviewer prove the mechanism actually closes
  the hole it claims to close**, rather than checking that the explanation is clear.

### Component added 2026-07-07 (SCROLLSPY: active-section highlight in the jump bar)
**STANDING RULE: every page with a `.navcodes` topbar gets the scrollspy.** As the reader scrolls, the
jump link for the section they're reading glows (orange `--signal`), so the bar doubles as a "you are here"
indicator, not just a jump menu. The maintainer asked for this across the whole library (2026-07-07) and
loves the jump bar; this makes it self-locating. Two pieces, both offline, no libs, degrade gracefully.

CSS (add near the `.navcodes` rules; uses literal orange so it works even if a page is missing a token):
```css
.navcodes a{transition:color .18s ease, background .18s ease, border-color .18s ease, box-shadow .18s ease, text-shadow .18s ease;}
.navcodes a.active{color:var(--signal); border-color:var(--signal); background:rgba(255,138,61,.12); box-shadow:0 0 12px -3px rgba(255,138,61,.6); text-shadow:0 0 9px rgba(255,138,61,.45);}
```
JS (paste once before `</body>`). **Use the trigger-line algorithm, NOT an IntersectionObserver top-band.**
A top-band IO (`rootMargin:'0 0 -75% 0'`) picks the TOPMOST intersecting section, so a trailing section's
tail still in the band wins and the highlight lags one section behind (verified failure 2026-07-07: scrolled
to §04, highlighted §03). The correct semantic is "active = the last section whose top has crossed a line
just below the sticky bar", which is unambiguous:
```html
<script>/* scrollspy (nav active-section highlight): lights the current section's jump link as you scroll */
(function(){
  var links=[].slice.call(document.querySelectorAll('.navcodes a[href^="#"]'));
  if(!links.length)return;
  var byId={},sections=[];
  links.forEach(function(a){var id=a.getAttribute('href').slice(1),el=document.getElementById(id);if(el){byId[id]=a;sections.push(el);}});
  if(!sections.length)return;
  var TRIG=130,ticking=false;
  function update(){
    ticking=false;
    var current=null;
    for(var i=0;i<sections.length;i++){ if(sections[i].getBoundingClientRect().top<=TRIG){current=sections[i].id;} else {break;} }
    links.forEach(function(a){a.classList.toggle('active', !!current && a===byId[current]);});
  }
  function onScroll(){ if(!ticking){ticking=true;requestAnimationFrame(update);} }
  window.addEventListener('scroll',onScroll,{passive:true});
  window.addEventListener('resize',onScroll,{passive:true});
  update();
})();
</script>
```
Notes: the `break` relies on sections being in document order (they are, links mirror section order); `TRIG=130`
clears the 54px sticky bar with headroom; retain-nothing-when-above-first leaves the bar unlit over the hero
(correct, you're not in a numbered section yet). To retrofit the whole library at once, an idempotent injector
(insert CSS before the first `</style>`, JS before the last `</body>`, guarded by a marker string) beats
hand-editing every file; skip the public GitHub-Pages portfolio (separate repo, not a learner). VERIFY it live
(`py -m http.server` + scroll): confirm the right link lights AND that it changes on scroll, the bug is invisible
in source.

### Rules added 2026-07-20 (a 50-question interview Q&A study page, an 18-subagent single-page build)
- **Scale rule for a many-card page: cap diagram proposals up front.** When drafting a large multi-section page with one subagent per section, tell each to propose a diagram ONLY for its anchor / highest-value item, not every item. A 50-card build had the drafters propose 40 diagrams; 12 were used and 28 stripped, a wasted pass. Diagrams are the highest-value move, but one per section is the practical ceiling for a Q&A-style page.
- **Delegate the mechanical bulk; keep verification and the final edits.** For a big teaching page, delegate to subagents: per-section answer drafting (web-verified, written to files), HTML assembly (draft files to cards, editing the page in place), SVG generation, and fix application, so the 50-card bulk and the raw drafts never enter the orchestrator's context. The orchestrator keeps the scaffold, the diagram VISUAL verification, the QA synthesis, and the final surgical edits. Proven on an 18-subagent, roughly 3M-token single-page build.
- **A dedicated Q&A card component.** A many-question page wants a `.qacard` (question, one-line claim, answer) with a distinct `.fu` follow-up inset (an amber "defend-it" block) as the structural heart, plus per-theme accent variants so sections stay visually distinct across 50 cards.
- **Cheap deterministic diagram gate (complements the screenshot pass).** One browser_evaluate over every `.fig svg` that estimates each `<text>` element's right edge (x plus length times a per-anchor factor) against the viewBox width flags the number-one failure (text running past the edge) across all figures in a single call. Use it as a fast pre-filter; still do the visual pass for label collisions, which this does not catch.
- **At scale, the whole-page re-read finding is CROSS-CARD inconsistency, not just within-card roughness.** The post-patch reader-twin caught a card whose opening sentence contradicted the NEXT card and its own diagram (latency: it listed queue and time-to-first-token as peer clocks while the diagram and the next card folded queue INTO time-to-first-token). Additive glosses also bolt awkwardly (a definition nested inside another definition reads three times before the verb). Reconfirms the patch-pass-ends-with-a-whole-page-reader-twin rule, and adds: at scale, hunt contradictions BETWEEN adjacent cards and between a card and its own figure, not only sentence-level clumsiness.

### Rules added 2026-07-22 (Learning_ClaudeHarness: a fast-moving-tooling primer)
- **Context-constrained build chain.** When the orchestrator's own context is degraded, build the page via
  subagents instead of drafting inline: research-to-disk (facts written to a file) -> plan-to-disk (structure
  written to a file) -> an author subagent that reads those two files and writes the HTML -> the standard
  QA-gate subagents (reader-twin + technical-accuracy skeptic) -> a fix subagent that applies findings, so the
  page content itself never has to enter the orchestrator's context. Note: read-only agents such as
  `claude-code-guide` cannot Write the research file (they carry no Write/Bash tool); use a `general-purpose`
  agent for any step that must persist a file to disk.
- **Fast-moving tooling goes stale even in a fresh research pass.** For a page about rapidly-changing tooling,
  the technical-accuracy skeptic MUST verify against LIVE primary docs (WebFetch), not just re-check the
  research file, because the research itself can already be months stale. Field case: a harness page claimed a
  LiteLLM proxy was REQUIRED to run a local model; the doc-verifying skeptic found that Ollama, llama.cpp, and
  vLLM had shipped native Anthropic-Messages-API endpoints roughly six months earlier, making the proxy
  optional, not required. The reader-twin (a clarity lens, not a currency lens) was blind to the staleness;
  only the live-doc skeptic caught it. On any page about tooling that changes fast, treat "verified against the
  research file" and "verified against the live docs today" as two different, both-required checks.

### Rules added 2026-07-31 (a two-protocol page where a spec revision landed 2 days before the build)

A page teaching two fast-moving open protocols, gated by a nemesis + live-doc accuracy skeptic +
reader-twin panel, then re-gated by a SECOND fresh reader-twin after the fixes. Four durable rules:

- **The most likely place for a confident-but-wrong claim is the MOTIVATING claim, not the factual
  ones.** The accuracy skeptic verified 58 factual claims (0 wrong). The nemesis found the blocker
  in the page's own "and here is WHY this matters" paragraph, which overstated what the spec
  guaranteed. Facts get verified because they are checkable; motivation gets asserted because it
  feels like framing rather than a claim. **Point one reviewer explicitly at every "why this
  matters" and "the whole point is" sentence and make them check it against the source.**
- **The cheap deterministic diagram gate is blind to two whole classes of defect.** A
  browser-side pass over every `.fig svg` comparing each `<text>` bbox against the viewBox and
  against sibling text bboxes catches overflow and label collisions, and it is worth running. It
  CANNOT see (a) a leader line or curve passing THROUGH a box it does not belong to, or (b) a
  paint-order defect where a later element covers an earlier label (an animated pulse circle
  declared after its text will grow over that text). Both shipped past a clean gate and were
  obvious in the first screenshot. **The gate is a pre-filter; the visual look is still mandatory,
  and z-order is a thing to look for by eye specifically.**
- **⚠️ THIRD BLIND SPOT, AND IT IS THE COMMON ONE: the gate compares text to the VIEWBOX, not to the
  BOX THE TEXT SITS IN.** A flow diagram of labelled boxes passed a clean overflow-and-collision
  check while one box's subtitle visibly spilled past both of its borders into the arrows on either
  side. Nothing overflowed the viewBox, and no two labels overlapped each other, so the gate had
  nothing to say. The fix is one more comparison, and it is cheap: for each `<text>`, find the
  `<rect>` whose area contains the text's centre, then assert the text's bbox sits inside that rect
  with a small margin. In practice a fixed-width box has a character budget (roughly
  `width / 6.6` at 11px monospace), so the durable version is an ASSERT IN THE GENERATOR on label
  length, not only a check on the render: `assert all(len(s) <= 15 for s in subtitles)` fails at
  build time, before a screenshot is even taken. Same lesson as the other two blind spots: the
  deterministic gate is a pre-filter, the eye is the gate, and every defect the eye catches should
  become a new deterministic check so it is caught for free next time.
- **New post-patch failure signature: prose that pre-emptively defends its own additions.** When a
  fix batch adds explanation, the additions tend to arrive wearing an apology: "You may never have
  used any of these, so briefly...", "Three more are worth naming so they do not read as noise."
  The reader-twin flagged both as a tell that made it start reading those paragraphs as padding.
  Related and worse: **a section that announces its own apparent contradiction and then resolves
  it** ("these two facts need reconciling, because at first glance they disagree"). That is the
  page arguing with itself in front of the reader. **Say the distinction once, cleanly, the first
  time.** If a correction genuinely needs to be set apart from the confident claim it qualifies,
  give it its OWN accent panel with its own kicker rather than burying it mid-flow; the same page
  did this well in one section and badly in another, and the twin named the difference unprompted.
- **Retract-in-place scales better than a sweep on a page you did not author.** A sibling page was
  found to teach a superseded naming convention in roughly 50 places, all individually harmless.
  Rewriting 50 strings in someone else's page is 50 chances to introduce a NEW error for zero new
  understanding. **A dated correction banner at the top, giving the old-to-new mapping and pointing
  at the current page, is the better trade.** Reserve in-place edits for claims that are outright
  WRONG (that sweep also turned up a governance claim that contradicted its own page two lines
  later, which absolutely did need fixing in place).

### Rules added 2026-08-07 (a coding/DS&A interview-prep page: a compile-and-run code gate, and reassurance as under-preparation)

A page teaching real code (worked snippets meant to run) went through a panel of a nemesis, a
dedicated code-accuracy skeptic, and two reader-twins, isolated. Two rules, both field-proven:

- **For a page teaching real CODE, the code-accuracy gate is COMPILE-AND-RUN every snippet in a
  real project, not a hand-trace.** It is cheap and definitive, and it finds input-edge bugs a
  hand-traced "edge-case list" misses. Field case: the code-accuracy skeptic built a small project
  and ran every snippet; the nemesis independently did the same AND ran 20,000 randomized trials
  against a brute-force oracle. Both caught an empty-input bug (a function returning a sentinel
  max-int on an empty array) that the page's OWN hand-written edge-case walkthrough had listed
  around without catching. Stage the walkthrough over the edges of EVERY input the code takes, not
  just the one the worked example varies (an empty SECOND array was the miss while the example
  only varied the first). This is the "build and measure the real thing" rule (see
  `nemesis-review`'s tenth success) applied to a teaching page's code: the snippet IS the artifact,
  run it.
- **Reassurance-into-under-preparation is the coding-prep analog of grounding-overclaim.** A prep
  page can blow smoke AT the reader, not just overclaim ABOUT him: an over-reassuring sentence (a
  stated failure floor, a difficulty statistic scoped to the wrong population, a "this is designed
  to be easy" framing built from one anecdote) licenses him to prepare less for the hardest gate.
  Both reader-twins were BLIND to this class entirely, they check clarity, not honesty of
  reassurance. Hunt it with a nemesis, and treat every reassuring sentence like a "why this
  matters" claim, checked against its source tier before it ships. Cross-reference the
  `avoid-sycophantic-blowback` discipline: a page that soothes the reader into under-preparing is
  worse than no page. Reconfirms the fix-pass-creates-defects rule above: the post-fix reader-twin
  still caught a residual term-before-definition and a gloss wedged mid-clause, so re-run a
  reader-twin over the whole artifact after any fix batch, even a small one.

### Rules added 2026-08-14 (a recruiter-syllabus prep page: the honesty table, and redundant SVG labels)

- **Verify the artifact's own honesty apparatus FIRST, not last.** A prep page carried an
  honest-claims table whose stated purpose was "every claim grounded to the record or marked GAP,"
  and the adversarial reviewer found the page's worst defect in its FIRST CELL: a
  years-of-experience figure larger than the number on the maintainer's own outbound record. The
  honesty table READS as the check, so every pass skips it as meta; it is actually the
  highest-risk surface on the page. Point the record-armed reviewer at the HAVE/GAP table before
  anything else, and treat the maintainer's outbound record (the resume the other party holds) as
  the CEILING for any number the page suggests saying aloud. Corollary: a computable sum sitting
  near a capped claim (four tenures that add past the cap, two screens from "say the smaller
  number") is the same defect family as a rounding-up phrase; reconcile it in place or remove the
  computable form.
- **The top SVG label-collision source is REDUNDANT label text: when an arrow's target is visible,
  drop the target's name from the label.** Two figures in one build shipped leader lines striking
  through their own labels ("waits for row 2" crossing the very line that points at row 2), a
  class the deterministic bbox gate cannot see. The durable fix was semantic, not geometric:
  shorten the label to its number and verb ("3. waits") and let the arrowhead carry the object.
  Shorter labels also survive re-layout, where a nudged long label finds a new line to collide with.
- **When two research inputs both claim the primary source and disagree on a number, check
  INTERNAL consistency before fetching anything**: in one run, a research report's own quarterly
  data table refuted its own headline growth percentage by simple arithmetic, settling the dispute
  before the tiebreaker fetch (which then confirmed it). And for figures the reader will recite to
  an insider, the organization's own published boilerplate outranks third-party encyclopedias even
  where they conflict; cite the source the room would check.
