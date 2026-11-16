<!-- Moved out of SKILL.md on 2026-11-16. Rule sets are in the order they were learned. -->
## Worked examples

Two canonical references for "what good looks like": study one before building a new page:
- `AI-Native Target Roles/AI-Native_Roadmap.html` (v11+): a capability **scorecard**: "Start here"
  orientation with the L1→L2→L3 thesis staircase, an Anthropic course track wired to modules, and a
  "Today's Focus" deep-dive teaching Claude Skills / Docker / RAG.
- `AI-Native Target Roles/Orchestration_Handbook.html` (v1+): a long-form **lesson** that flows
  basics → orchestration → future: the "console" stack diagram, the toolkit knob-by-knob, a multi-agent
  workflow diagram, MCP-vs-A2A, and a self-healing loop. Good model for a single consolidated teach-through.
Both use: plain-English claim → `.analogy` → inline-SVG diagram → `.qa` defend-it blocks → honest tie to
real repos. That sequence is the skill in one line.

### Rules added 2026-08-10 (an MCP-internals page, a panel-prep page, and two library upgrades in one run)

Four durable additions, all field-proven. The panel this run prepared for was a technical one, and the
reviewers were a repo-armed nemesis plus two isolated reader-twins.

- **⭐ NEW COMPONENT: the self-test whose answers are actually hidden.** A reader-twin scored a
  thirteen-question closed-book section **1 out of 5** and reported skimming it: *"the answer sitting
  right under the question... I'm not testing myself, I'm reading a FAQ."* Stacked question-and-answer
  pairs at the end of a long page are where fatigue peaks and the format defeats its own purpose. Fix:
  native `<details>` / `<summary>`, no JavaScript, offline-safe, one row per question with the answer
  collapsed. Verify with a browser check that answers are hidden by default (`offsetHeight === 0`) and
  that a row opens. The instruction line matters as much as the mechanism: *"say your answer out loud
  first, then open the row."* Class defs (`.qz`, `.qz summary`, `.qz .ans`) belong in the kit.
  Rule of thumb: **more than about four questions in one block, hide the answers.**

- **⭐ TEACH TOPIC B THROUGH THE TOPIC THE LEARNER JUST LEARNED, AND LEAD WITH "SAME SHAPE, DIFFERS IN
  EXACTLY ONE THING."** Two protocols taught hours apart became nearly free the second time because the
  page opened by naming the identity (both are JSON-RPC over a child process with a capability
  handshake) and then isolated the single real difference (one frames messages by newline, the other by
  a byte-count header). The difference is where the teaching lives, because a genuine engineering
  tradeoff sits inside it. This is stronger than the usual analogy move: the vehicle is not an everyday
  image, it is **a thing the reader verifiably understood an hour ago**, so the transfer is exact rather
  than approximate. When two topics on the roadmap are structurally related, sequence them deliberately
  and make the second one a delta.

- **⚠️ A WRONG EXPLANATION INSIDE A SELF-TEST ANSWER IS WORSE THAN THE SAME ERROR IN PROSE, because the
  format instructs the reader to memorize and say it.** The nemesis found a mechanically wrong framing
  explanation that had been written into a closed-book answer, i.e. into the one part of the page whose
  entire purpose is to be reproduced out loud under pressure. Prose gets skimmed; a quiz answer gets
  rehearsed. **Verify every self-test answer to the same standard as a load-bearing factual claim, and
  hunt them specifically**, because a reviewer reading for clarity will pass over a confidently wrong
  answer exactly as fast as a correct one. Related: the honest replacement was also the *better*
  answer, which is the recurring pattern in this file.

- **⚠️ WHEN A PAGE MANUFACTURES ITS OWN APPARENT CONTRADICTION, IT MUST RESOLVE IT ON THE PAGE.** Two
  sections stated facts that were each true and that looked mutually exclusive four sections apart
  (a rule forbidding a null identifier, and a case that legitimately sends one). The nemesis flagged
  that the page *"builds the trap and never disarms it"*, and that the reader had been instructed to say
  both halves aloud. The resolution existed and was one sentence: the two rules govern different
  message directions. **Grep a finished page for pairs of confident claims that a hostile reader would
  put next to each other, and either reconcile them in place or cut one.** Anticipating the collision is
  cheap; meeting it live is not.

### Rules added 2026-08-11 (a technical-domain page built, panel-reviewed, then rebuilt from zero)

A page teaching REST API design for an upcoming technical interview went through a four-lens gate: a
compile-and-run code skeptic, an adversarial reviewer, a guardian reviewer, and a cold reader-twin.
It was then thrown away and rewritten, and the rewrite was cheaper than the patch pass would have been.
Four durable rules.

- **⭐ STATE THE READER MODEL EXPLICITLY BEFORE WRITING, AND CHECK IT AGAINST EVIDENCE. A wrong reader
  model generates a CLASS of defects at once, not a list of them.** The page was framed in its first
  paragraph as "a refresher for someone who has already shipped these." That single choice independently
  produced: a practitioner voice ("a CDN never reaches my servers"), no line anywhere marking what the
  reader had actually operated, eleven separate promises that a given sentence would impress the
  interviewer, over-explanation of the language he owns cold, and under-explanation of the exact
  mechanisms he had never touched. The panel reported these as five or six findings. **They were one
  finding.** The maintainer fixed it in one sentence (assume the reader has never built one) and every symptom
  resolved together.
  **Two independent axes, and both must be stated:** what the reader knows COLD, and what the reader has
  actually OPERATED. Getting the first wrong produces condescension. **Getting the second wrong produces
  claim inflation**, which is the expensive one, because the page then coaches a voice the reader cannot
  back up when asked "where did you do this?"
  **The tell, and it is countable: when a review panel returns several findings that all point at
  register, framing or emphasis rather than at facts, stop patching and re-examine the reader model.**
  Factual defects are independent; register defects arrive in correlated clusters because they share a
  cause. A panel is excellent at symptoms and poor at root cause; the orchestrator owns that synthesis.

- **⭐ ANY PAGE TEACHING WHAT THE READER HAS NOT OPERATED NEEDS AN HONEST-CLAIMS SECTION BY DEFAULT.**
  Not as a patch after a reviewer flags it. A page about problems at a scale the reader has never worked
  at is a claim-inflation hazard *by construction*, and the guardian lens will say so every time. Build
  in: a HAVE / STUDIED table sourced to primary documents, and one rehearsed sentence the reader
  volunteers EARLY rather than surrendering under follow-up. The ordering is the whole mechanism. Said
  first it reads as calibrated seniority; extracted third it reads as someone caught out. Corollary that
  paid off here: the honest inventory surfaced genuinely relevant experience the page had ignored, so the
  section made the reader look *stronger*, not weaker.

- **⚠️ THE EXECUTING LENS BEATS EVERY PROSE LENS ON BEHAVIORAL CLAIMS, AND THE PROSE LENSES DO NOT KNOW
  IT.** The page claimed that inserting a row during offset pagination causes both a duplicate and a
  skipped row. An adversarial reviewer, a guardian reviewer and a cold reader all read that sentence and
  none flagged it. A simulation walking every page to exhaustion settled it immediately: **an insert
  duplicates and skips nothing; a delete skips and duplicates nothing.** The same lens captured a
  cache-fingerprint bug off a live response header (a byte array interpolated into a string yields the
  literal type name, so every record got an identical fingerprint) and measured an authorization sample
  approving another user's record. Generalize past code: **any claim of the form "under scenario X,
  behavior Y happens" is a claim you can simulate**, and prose review only evaluates whether a sentence
  reads as true.

- **⚠️ THE EM-DASH CHECK MUST COVER HTML ENTITIES.** A grep for the literal character reported clean and
  a screenshot showed four em-dashes rendering, written as `&#8212;` inside SVG `<text>` labels. All four
  forms render identically: `—`, `&#8212;`, `&mdash;`, `&#x2014;`. Prefer `&#183;` as a separator inside
  diagram labels. This is the general rule in miniature: **a clean grep is only as good as the forms it
  searches for, and an encoding the renderer resolves is a form.** It was found by looking at the render,
  which is the standing argument for the visual gate being mandatory rather than a nicety.

### Rules added 2026-08-13 (a panel-prep page rebuilt from zero after the reader bounced off a gate-clean version)

The predecessor page was accurate, sourced, and had passed the full four-lens gate. The maintainer
read it and stalled on passage after passage, pasting each into chat in real time. The rebuild on a
corrected reader model passed the same panel with only narrow factual findings and no register
findings. Five durable rules:

- **⭐ THE READER MODEL HAS A THIRD AXIS: WHAT THE READER HAS FORGOTTEN OF THEIR OWN WORK.** Beyond
  knows-cold and has-operated, state what has decayed. The load-bearing fact the gate-clean page
  missed was one the reader then supplied himself: assume everything about his own repos, and the
  protocol they implement, is forgotten. Built-months-ago predicts nothing about can-explain-today.
  Gates verify truth and clarity; a wrong reader model passes both, so the orchestrator owns the
  model, and the reader-twin's charter must state all three axes explicitly.
- **⭐ THE LIVE READER MID-READ IS AN INSTRUMENT NO TWIN MATCHES, AND EVERY PASSAGE THEY PASTE BACK
  IN FRUSTRATION IS A SECTION REQUEST.** Each pasted "what does this mean" block was answered in
  chat from zero AND became a taught section of the rebuild (a grounding section, a pairing section,
  a worked dialogue, a five-decision walkthrough, a translated code comment). The finished page's
  strongest sections were commissioned this way. This is build-from-the-learner's-questions
  sharpened: a complaint IS the commission, not a wording note.
- **⚠️ A WORKED DIALOGUE IS THE HIGHEST-RISK BLOCK ON A PREP PAGE.** It is the one block the reader
  absorbs verbatim, in their own voice, so its claims feel like recall to writer and reader alike.
  Both hostile lenses' top findings sat inside the dialogue: a capability claim the reader's own
  code refutes (schema validation that does not exist; enforcement lives per-handler), and a
  research leak scripted into the reader's mouth (a question presupposing a fact only
  audience-research could supply). Verify every scripted line at as-sent-resume rigor against the
  source, and sweep all sayable lines for facts that could only have come from researching the
  audience.
- **⚠️ A VERBATIM QUOTE FROM THE READER'S OWN CODE IS A RECEIPT, NOT TEACHING.** Comments compress.
  Teach the mechanism first, show the quote as the checkable receipt, and attach a one-breath
  translation directly after it, so the quote never has to carry the teaching load. The reader
  bounced off his own class comment until it was walked clause by clause.
- **⚠️ RETIRE ROUNDING-UP PHRASES WHEREVER THE RATIO IS CHECKABLE.** "Nearly doubled" for a 1.66x
  gain survived multiple gates and two upstream memory documents before an adversarial pass divided
  the raw numbers. State the two numbers; the phrase is drift, and the reader's audience contains
  people who divide.

### New page GENRE added 2026-08-14: the GLANCE CARD (at-a-glance monitor crib sheet)

Commissioned the night before a decisive panel interview: 2-4 single-screen pages the maintainer
keeps on the monitors behind his laptop during a video call, to glance up at if he freezes. A
distinct genre from a teaching page, with its own rules, all field-proven in one build-fail-rebuild
cycle that same night:

- **What it is:** one viewport, ZERO scrolling ever, read-at-a-glance from several feet away. Huge
  bold keywords (20-40px) carrying the load; tiny mono subtext only as memory fuel; boxed-flow
  diagrams (stages with arrows) over prose; one accent color per card. No self-tests, no narrative,
  no links: it is a crib sheet, not a lesson. Content comes ONLY from an already-gated prep page,
  because a glance card inherits zero of its own verification.
- **⭐ DESIGN AT THE TARGET WINDOW'S ASPECT RATIO; an auto-fit scaler cannot fix a wrong-aspect
  layout, it can only MASK one.** The first build laid cards out landscape (~1240x770) and shipped
  with a script that scales content to fit any window. The maintainer's real windows were PORTRAIT
  halves of landscape monitors (~1000x1200). The scaler dutifully shrank the landscape design by
  width, producing tiny text over a half-empty screen: technically no overflow, practically
  unreadable, and the maintainer bounced hard. The fix was a redesign at ~980px-wide portrait, not
  a scaler tweak. **The reported window size is a DESIGN input, not just a verification size**:
  having the exact dimensions in hand (a screenshot was provided) and using them only to verify is
  the trap; lay the content out for that shape first.
- **Still ship the auto-fit scaler as the safety net** (transform scale = min(vw/w, vh/h, cap),
  re-run on resize, center horizontally with the leftover width). It absorbs the difference between
  design size and the real window so no snap arrangement can ever cut content off or scroll.
- **Verify RENDERED at the exact reported window dimensions**, not a default viewport. The
  em-dash/entity grep still applies (crib cards ship the same banned characters as any page).
- **One card should be the PANIC card:** the recovery moves for going blank at the very top (say
  the question back, name the boundary, start from the concrete thing you built, say-so-and-move),
  then the say/never-say list and the two or three highest-stakes stories in compressed form. The
  freeze is the moment the cards exist for, so the freeze card leads.
- Register the cards on the dashboard and chip them onto the interview card so they are findable
  in one click on the morning.

### Rules added 2026-08-19 (a four-topic primer built and gated in one session: twin, accuracy skeptic, nemesis, then a post-fix twin)

Four durable additions. The run is also the cleanest measurement yet of what a fix pass costs.

- **⚠️⚠️ A FOURTH BLIND SPOT IN THE DETERMINISTIC DIAGRAM GATE, AND IT IS THE WORST ONE, BECAUSE THE
  GATE REPORTS CLEAN WHILE THE PAGE IS VISIBLY BROKEN: CSS transforms on SVG elements resolve
  `transform-origin` against the VIEWBOX, not the element.** A row of animated progress bars
  declared at `x="70"` with `transform-origin:left center` and an animated `scaleX` did not grow
  from their own left edge; they scaled from `x=0`, sliding left across the canvas and covering the
  row labels at `x="20"`. **The bbox gate cannot see this by construction**, because `getBBox()`
  returns UNTRANSFORMED geometry: every element measured exactly where it was authored, so overflow,
  collision and inside-the-box checks all passed while the render was mangled. Only the screenshot
  caught it. **Fix: `transform-box: fill-box` on every animated SVG element** (SVG's initial
  `transform-box` is `view-box`, which is almost never what you want). Generalizes: *any* check that
  reads authored geometry is blind to *any* defect introduced by rendering, so animation and
  transforms move a page's failure modes out of the gate's reach entirely. If a page animates, the
  screenshot is not a nicety, it is the only instrument that works.
- **⚠️ AN IMPOSSIBILITY CLAIM ABOUT THE READER'S OWN MEASURED DATA IS ONE PARAMETER SWEEP FROM
  REFUTATION, AND NOBODY SWEEPS IT.** A page taught that a similarity threshold could not separate
  two populations, "no threshold exists," derived from a real overlap in the reader's committed
  results. The nemesis swept every candidate floor against the raw per-question scores and found one
  that catches 4 of 4 at a cost of 5 of 18 false positives. **Nothing was fabricated; "separates"
  had silently meant "separates perfectly."** The honest replacement is strictly stronger: a priced
  tradeoff the author declined, with the price stated, rather than a wall. **Rule: when a page says a
  mechanism is impossible, cannot work, or that no value of X would help, SWEEP X against the raw
  records and state the cost instead.** Impossibility is the most checkable claim on any page and the
  least checked, because it reads as a conclusion rather than an assertion. Same family as the
  motivating-claim rule; the tell is any absolute quantifier ("no", "never", "cannot", "any").
- **⚠️ IDENTICAL NUMBERS IN A COLUMN READ AS REPLICATION. CHECK WHETHER EACH ROW COULD HAVE PRODUCED
  A DIFFERENT VALUE.** The same page showed a guard scoring "0 of 4" on three runs, in the same
  visual weight as its other metrics. Two of those runs had the threshold configured below every
  score in their own result file, so refusing anything was arithmetically impossible: those zeros
  were **not measurements**, and only the third row tested the shipped configuration. **Before a
  results table implies n=3, verify each row's configuration could have moved the number.** Print the
  varying parameter as its own column; a constant that was not actually constant is where a table
  lies without a single wrong digit.
- **⭐ TRACK THE READER-TWIN'S TWO SCORES SEPARATELY, BECAUSE A FIX PASS TRADES THEM AGAINST EACH
  OTHER.** Twin 1 scored the draft 7/10 "did this teach me" and 6/10 "could I finish it without
  disengaging." A ~30-edit fix pass answering every finding moved it to **8 on teaching and 5 on
  engagement**: comprehension up, completion down, because the fixes were definitions, caveats and
  precision, and all three add mass. The twin named the mechanism: nine warning blocks meant the
  warning symbol stopped signalling, one finding got fully restated in three separate sections, and
  one term got defined twice 200 words apart. **A fix pass is not done when the findings are
  answered; it is done when the second score has not dropped.** Practical countermeasures, all from
  that twin: cap the alarm symbols per page, state a finding once and cross-reference it rather than
  re-telling it, and after inserting a definition grep the rest of the page for the older gloss of
  the same term. Corollary worth its own line: **a page can fail by being MORE correct.**

### Rules added 2026-08-22 (a REFERENCE page reworked against fast-moving docs, then gated by reader-twin + docs-accuracy skeptic + nemesis)

The rework was built specifically to re-verify a stale page against live documentation, and it did
catch three decayed claims. The panel then found nine more. Five durable rules, and the first one is
the reason this entry exists.

- **⭐⚠️ A REWORK CORRECTS THE CLAIMS IT GOES LOOKING FOR AND CAN AMPLIFY THE ONE IT NEVER CHECKED.**
  The rework shipped a correction banner announcing "three corrections." In the same pass it took a
  FOURTH claim, false in the previous version and never questioned, and promoted it from **one clause
  in a bullet** into **a diagram, an aria-label, a figure caption, and the analogy punchline.** The
  nemesis's line is the keeper: *"confidence scaled with production value, not with verification."*
  **Before shipping a rework, diff it against the version it replaces and list every claim whose
  PROMINENCE grew; verify each against the primary source as if it were brand new.** Prominence is the
  tell, not novelty, because a claim being restated more confidently reads as the page improving.
  Corollary: **a page that advertises self-correction owes a HIGHER bar,** since the banner buys trust
  the rest of the page then spends. If a fourth error is found later, add it to the banner rather than
  editing it away, or the banner becomes the page's least trustworthy element.
- **⚠️ THE FRAMING SENTENCES ARE NOT CHECKED TO THE STANDARD OF THE FACTUAL ONES, AND THAT IS WHERE
  THE DEFECTS LIVE.** Seven of nine findings sat in a **punchline, an analogy, a figure callout or a
  caption**. In parallel, a docs-accuracy lens verified 90+ factual claims with a near-perfect result
  and walked past every one of them. Facts look like claims and get checked; framing reads as voice
  and does not. **Charter one reviewer to enumerate every analogy, punchline, figure callout and
  caption and verify each against the primary source as a factual claim.** Sharpest sub-case, and it
  is worth hunting specifically: **an analogy tuned to the reader's home stack is the most dangerous
  form of this**, because it recruits their real expertise to confirm a false claim. Here, config-file
  cascading genuinely DOES override innermost-wins in the reader's daily language, so a false
  precedence claim dressed in that analogy would have felt obviously correct to exactly the reader it
  was written for.
- **⭐ TURN EVERY SCRIPT-DETECTABLE FINDING INTO A SCRIPT IN THE SAME SESSION, AND SCOPE THE GUARD TO
  THE TEACHING BODY.** Three of the nine were mechanical: a taxonomy tag the page defined and then
  violated, a bar chart whose numbers disagreed with the tables printed directly beneath it, and an
  invented number. A ~150-line checker now diffs the page's tags against the source's own markers,
  recomputes the chart from the page's own tables, hunts phantom names, and blocks a list of phrases
  already proven false. Two build notes that generalize: **negative-test the guard** (introduce each
  defect deliberately and confirm it fails; a guard that can only pass is decoration), and **exclude
  the blocks that legitimately quote the banned text** - its first run flagged the page's own
  correction banner and changelog, which quote the retracted claims on purpose, and that is precisely
  how a real warning gets trained into noise.
- **⚠️ A QUANTITATIVE VISUAL MUST BE GENERATED FROM THE ARTIFACT'S OWN CONTENT, NOT FROM THE PLAN.**
  The chart's numbers were written while drafting, the tables kept growing, and nobody recounted. Two
  bars ended up wrong and the total reconciled with nothing. Worse, the sentence interpreting the
  chart pointed at the wrong bars. Count from the rendered artifact, state the counting rule in the
  caption ("distinct commands, aliases folded in"), give any stated total an explicit reconciliation,
  and **bind each chart element to its source section by an exact key** (a `data-` attribute) so the
  check is an identity join rather than a fuzzy label match.
- **⚠️ FOR A SOURCE WHOSE VALUE IS COMPLETENESS, FETCH THE RAW MARKDOWN, NEVER A SUMMARIZING FETCH
  TOOL.** A summarizing fetch over a long docs page invented **13 items that do not exist**, in
  correct format with plausible descriptions and invented version numbers, while silently dropping 7
  real ones. The truncation warning appeared on the call that was LESS wrong, so its absence proves
  nothing. Most doc sites serve a raw `.md` twin: `curl -sL "<url>.md"`, then extract the list with a
  regex and **diff it both ways** against the artifact, so additions AND removals are mechanical. Arm
  every reviewer with the same instruction, or they will launder the same confabulation back to you.
- **⚠️ AND THE GATE ITSELF: A HARNESS COST-GUARDRAIL IS NOT A USER INSTRUCTION.** This run's panel was
  initially SKIPPED because a line in the system prompt ("do not call the Agent tool unless the user
  requested it") was read as the maintainer's own configuration. It appears in no config file; it is
  injected by the harness, and the maintainer had explicitly rejected that framing months earlier. The
  gate is mandatory in this skill for a reason: **the skipped gate is not a coin flip, it is selected
  for the defects the other passes structurally cannot see** - here it found the blocker both other
  lenses passed over. If tokens are the real concern, say so as a decision the maintainer can
  overrule, never as a limitation.


### Rules added 2026-08-23 (a DS&A prep page rebuilt days out: 12 stepped figures, a 3D canvas, and a plan that quietly got worse)

- ⭐⭐ **STEP-DRIVEN FIGURES BEAT CSS KEYFRAME LOOPS, and they are cheaper to author.** One ~70-line
  engine reading declarative attributes off the SVG (`data-show="2+"`, `data-tx`, `data-sx`,
  `data-cls="hit@3"`, plus `data-cap="sentence0|sentence1|..."` on the `<svg>` itself) replaced roughly
  forty bespoke `@keyframes` sets across twelve diagrams. It buys three things a loop cannot: the
  reader can **PAUSE and step at his own pace** (he is studying, not watching), **every step carries
  its own sentence of narration**, which is where the teaching actually lives, and
  `prefers-reduced-motion` degrades to "does not auto-advance" instead of "does not work". Authoring a
  new figure becomes pure markup. Autoplay only while the figure is on screen (IntersectionObserver).
  **Assert `data-steps` equals the caption count in the gate**; that drift is this design's classic
  silent defect.
- ⚠️⚠️ **AN ANIMATED FIGURE MUST NOT RESIZE, AND THIS IS A COMPREHENSION BUG, NOT A POLISH ONE.** The
  per-step caption is the one element whose height changes, because captions run one line to five. With
  only a CSS `min-height` guess, every tick reflowed the figure box and shoved the whole page below it
  up or down. The maintainer's verdict: it is jarring, it breaks concentration, and it has to stop. For a reader who loses the thread when the page jumps, that is disqualifying, and no review lens flagged it, because every individual
  frame renders perfectly.
  **The fix is measure-then-lock, never a hardcoded height:** before the figure first plays, render
  each caption into the div, measure it, take the tallest, and set that as `min-height`. Re-measure on
  `resize` (wrapping changes with width) and on `document.fonts.ready` (the first measurement runs
  against the fallback font and can come up a line short).
  ⚠️ **Measure with `getBoundingClientRect().height` and `Math.ceil`, not `scrollHeight`.**
  `scrollHeight` returns a rounded-down integer, under-reserves the tallest caption by a fraction, and
  leaves a 1px twitch on exactly one step. Also give any counter that changes width mid-play
  ("ring 0" to "ring 34 of 34") a `min-width`, or it rewraps its own flex toolbar.
  ⭐ **The gate that proves it, and it must walk every step of every figure:** click each step, record
  the figure height, the document height, AND the top of the element BELOW the figure, then assert zero
  variance. Repeat at three viewport widths. Then reproduce it honestly: scroll the figure in so its
  observer starts it autoplaying, and sample the element below for ~15 seconds. A per-step screenshot
  cannot catch this; only sampling positions across steps can.
- ⚠️⚠️ **DIFF A REWORK FOR DELETIONS, NOT ONLY FOR WHAT GOT LOUDER.** The rule above (a rework corrects
  what it hunts and PROMOTES what it does not) has a mirror that cost more here: **a rework also DELETES
  what the old version did better, and the deletions land in whatever section the rework was not excited
  about.** Four of the nemesis's nine findings were v1-did-it-right regressions, and every one sat in the
  PRACTICE PLAN while the rework's attention was on new figures: a "plain editor, no autocomplete
  crutches" instruction deleted from prep for a round where AI use is disqualifying in writing; a
  stuck-at-25-minutes rule deleted, leaving a timer with no expiry behaviour; two practice targets
  dropped that the page's OWN standing table ranked "worth the most practice"; and a primary-source
  attribution stripped, after which a WEAK-source caveat landed on the one fact the recruiter had put in
  writing. **Keep the pre-rework copy reachable and diff for removals, reading each as a decision that
  owes a reason.** Diff the ACTION section (plan, checklist, runbook) against the artifact's own
  DIAGNOSIS section specifically: those two drift apart while the prose improves, and the action section
  is the half that touches the outcome.
- 📌 **A SCHEDULE-SHAPED SECTION IS PERISHABLE AND MUST BE RE-CUT WHEN THE READER'S PLAN CHANGES.** The
  page argued, in its own words, that "a stale plan is worse than no plan, because it quietly tells you
  that you are already behind before you have done anything", and then kept a Saturday column after he
  said he would study Sunday and Monday. **Apply the page's rules to the page.** When re-cutting, state
  what the shorter runway COSTS rather than silently compressing (fewer problems, a day that can no
  longer be pure rehearsal) and name the one constraint still protected. Keep the days NAMED rather than
  hardcoding "two days" everywhere, and demote the dropped day to an optional box, so the page is honest
  without punishing him if he does open it early.
- ⭐ **ELEVENTH MEASUREMENT OF THE PANEL'S DIVISION OF LABOUR; BLOCKER CLASSES DISJOINT AGAIN.**
  Reader-twin: 8 findings, all register and undefined-term (`heap` and `graph` used two sections before
  their definitions; "hash map" never equated with `Dictionary<K,V>`, which is the reader's own daily
  word). Code-accuracy skeptic, compiling and RUNNING every snippet on real .NET: 102 of 102 assertions
  green, plus a complexity chip the page contradicted twice in its own text. Nemesis, armed with v1 AND
  the job folder: the only BLOCKERs, all of them in the plan. **Neither sympathetic lens found a single
  deletion**, because a deletion is invisible to anyone reading only the artifact in front of them.
- 📌 **A PRINTABLE desk artifact is the right form when the round's own monitoring makes a second SCREEN
  a tracked signal** (the platform reports multi-monitor, tab switches, outside pastes and resizes; a
  browser cannot see paper). Build it as a print stylesheet, and **MEASURE the fit rather than assuming
  it**: inject the page's own `@media print` rules as screen CSS at the target content width (letter
  portrait with 0.4in margins is 739 x 979 px) and assert the height. Adding one table row put it 12px
  onto a second sheet, which defeats the entire artifact. Blanket `color:#000` in print, because a dark
  theme's light-grey body text prints faint and reads as broken. And put **no CODE on it** for a
  live-coding round: code copied off a sheet is code the reader cannot explain, and explaining is graded.
- ⚠️ **THREE SILENT HTML/SVG DEFECTS FROM THIS BUILD, none visible in source, each needing its own
  detector.** (1) **In SVG a CSS rule beats a presentation attribute**, the opposite of the HTML
  inline-style intuition, so `class="cellbox" fill="#2BE0CE"` renders in the class's grey while the
  figure still looks finished; it hit three figures where the colour WAS the meaning. Promote literal
  colours to inline `style=`, and verify with `getComputedStyle(el).fill`. (2) **A raw double quote
  inside a `data-cap=` attribute closes it early and the parser discards every remaining attribute on
  that tag**, which silently stripped every `data-*` off two whole figures; they still rendered, still
  had captions and controls, and simply never animated. Escape to `&quot;`, and detect by counting
  animated elements per figure and asserting non-zero. (3) **A label emitted before the cells it labels
  gets painted over.** The unifying property: **each produced a complete, plausible, finished-looking
  artifact**, which is exactly why a structural gate, a console check and a source grep were all blind
  by construction.
- ⚠️ **INSERTING A SECTION INVALIDATES EVERY HARD-CODED CROSS-REFERENCE, AND THE SWEEP MUST GREP BOTH
  CASES.** A `section [0-9][0-9]` sweep found and fixed four references and sailed past `Section 04` and
  `Section 08`, one of which then pointed at its own section. Same family as the em-dash-entity gotcha:
  a clean grep is only as good as the forms it searches. Assert mechanically that every nav link's
  number equals its target section's own `h2` number.

### Rules added 2026-08-27 (a hub-and-day-pages rework the reader rejected, then a rebuild that landed)

- **⭐⭐ WHEN THE COMPLAINT IS "THIS PAGE IS TOO BIG TO WORK WITH," THE DELIVERABLE IS THE CONTENT
  PARTITIONED, NEVER A MAP TO IT.** A hub plus per-session checklist pages shipped with every link
  pointing back INTO the huge page they existed to replace, and the reader rejected the whole
  build in one message. The test that would have caught it costs one question at design time:
  *after my fix, does the reader still have to touch the artifact they complained about?* If yes,
  it is navigation wearing a fix's clothes. Every mechanical gate and both review lenses passed
  the wrong-shaped pages, because the misread was upstream of every charter (the reader-model
  law again, applied to the COMMISSION rather than the reader).
- **⭐ REPETITION ACROSS SELF-CONTAINED PAGES IS A FEATURE, and the reader will say so if asked.**
  Shared method boxes, rules boxes, and mock instructions repeated verbatim on every session page
  beat a single canonical copy that must be navigated to. Spaced re-reading of the same short
  rules is pedagogy, not redundancy. (The commissioning reader, verbatim: repeated instructions
  across days are "Perfectly Fine! In fact, it will probably help.")
- **⭐ BUILD SESSION PAGES BY ASSEMBLY, NOT AUTHORSHIP: a builder script that imports the library
  page's own shell, converter and GATES, then composes runsheet + extracted sections + full
  per-topic content.** Already-gated content recomposed needs zero re-review; only new framing
  prose does. This is what made a full structural rework cost hours, not days.
- **⭐ EXTRACTION-TIME GATING IS FREE CROSS-PAGE AUDITING.** When the builder extracts a section
  from a source page, running the target page's banned-claim gate against the EXTRACTED source
  content found a live retracted claim still sitting in the source's highest-traffic section,
  where every sweep had missed it because sweeps target the pages being built, not the pages
  being quoted. Never silently embed (or silently "fix") failing source content: refuse, mark a
  visible fallback, report; then fix the SOURCE and re-extract.
- **A BADGE AND ITS EXAMPLE MUST SHOW THE SAME THING.** A complexity rule carried an O(n x m)
  pill beside a snippet demonstrating the O(n log m) upgrade the prose mentioned; for a rusty
  reader that mismatch is a stall exactly at the moment of maximum trust. Any labeled example
  (Big-O pill, pattern tag, difficulty chip) demonstrates the labeled case, with variants in
  prose only. Same pass reconfirmed the oldest rule in this file: a 4px label overlap between
  two figure panels passed every deterministic gate and was caught only by looking.

### Rules added 2026-08-25 (worked walkthroughs for a skill the reader has read about but never performed)

A companion page teaching a learner to actually *do* something they had only read about. Five
findings, all of which generalise past the domain.

- **WORKED EXAMPLES BEAT UNAIDED ATTEMPTS FOR A NOVICE, AND THE ADVANTAGE REVERSES WITH EXPERTISE.**
  Two separate primary literatures say so (Sweller's worked-example effect; Kalyuga et al. on
  expertise reversal). The concrete implication contradicts the instinct: **do not make a blind
  attempt the FIRST contact with a pattern.** Study a fully worked instance, then attempt a
  different instance of the same shape. **Say the reversal ON the page**, because handing worked
  examples to someone who is expert in a neighbouring area reads as condescension. Framing it as
  "a seven-day tool, not a permanent one" is what makes it receivable, and it happens to be true.
- **A NUMBERED FRAMEWORK TAUGHT FOR LIVE USE MUST LABEL WHICH ITEMS ARE LIVE.** A twelve-beat
  teaching template read, to a cold reader-twin, as *a twelve-item checklist under a 25-minute
  clock* - a wall, not a ramp. One banner fixed it: **which items you run in the moment, which
  exist only for studying, and which are the other party's move rather than yours.** Any framework
  with more steps than the reader can execute live needs that split stated, never implied.
- **A DIAGRAM OF THE BUG BEATS A DIAGRAM OF THE ALGORITHM**, once the algorithm is drawn elsewhere.
  The companion reference page already carried twelve stepped figures of patterns *working* and not
  one of a pattern *failing*. The highest-value new figures were two-panel **broken versus guarded**
  step-throughs, animated on the exact input that separates them. The wrong turn is the part a
  learner cannot get from reading a correct solution, and it is the part that survives to the exam.
- **THE SECTION A PAGE IS MOST CONFIDENT ABOUT IS USUALLY ITS LEAST VERIFIED.** Both blocker defects
  in that build lived in the *what if they push harder* section, and both were **prose about scale**,
  which feels safe precisely because it is not code. **Every claim in a what-if section must be
  checked against the code the SAME page prints.** One asserted O(window) memory for a structure
  that never evicts; running it measured 501 entries for a window of 3. Never close such a section
  on a status boost about the answer ("this is your ground") - that instructs the reader to lean in
  hardest exactly where the page is weakest.
- **A STUDY AID'S READING TIME IS A SCOPE CHANGE TO THE READER'S PLAN, AND IT IS INVISIBLE.** Four
  walkthroughs added 66 minutes to a study day nobody re-costed. **Compute the added reading time,
  compare it to the day it lands in, and put the arithmetic on the page with the trade named** -
  then leave the decision to the reader rather than rewriting their plan quietly.

### Rules added 2026-08-27 (a GENERATED data dashboard: a build script plus hand-written prose, gated by a reader-twin and a raw-record fact-checker)

First page in the library whose numbers come from a **generator** (a Python script reading two
data files and splicing a JSON blob into the HTML) rather than from drafting. That split turned
out to be the whole lesson. The fact-checker verified ~65 quantitative claims against the raw
sources; **every statistic the generator emitted was correct, and all six blockers sat in prose
the generator never touched.**

- **NEW, HIGHEST VALUE: WHEN A PAGE HAS A COMPUTED LAYER AND A HAND-TYPED LAYER, EVERY DEFECT
  LIVES IN THE HAND-TYPED LAYER. POINT THE AUDIT AT WHAT THE GENERATOR DOES *NOT* PRODUCE.** A
  generator with a self-test is close to defect-free by construction, and it creates a halo: the
  page *feels* computed, so the sentences around the charts get read as computed too. They are
  not. In this build the hand-typed layer held a wrong formula, a wrong count, a wrong
  denominator, a backwards causal claim and an unsourced constant. **The cheapest audit
  instruction that exists is "list every number in this artifact that the generator did not
  compute, then check those."**
  WARNING, and it is embarrassing in exactly the way that makes it stick: the page's own hero
  paragraph promised "Nothing is typed in by hand," while sixteen figures in its prose were.
  **A self-congratulating methodology claim is a factual claim about the artifact**, it is the
  FIRST one a reviewer should test, and it is the one nobody writes a check for. Scope such a
  promise to what is actually true ("every chart is computed; quoted one-off measurements carry
  their date") or delete it.
- **FIFTH BLIND SPOT IN THE DETERMINISTIC DIAGRAM GATE, AND IT IS THE ONE THAT BITES ON DATA
  CHARTS: A LABEL STRUCK THROUGH BY THE *DATA*.** The existing four blind spots all compare text
  to other text or to boxes. On a chart the thing that eats a label is the **series itself** (a
  path) or a **bar** (a rect) whose height is data-dependent and therefore unknown at authoring
  time. Two shipped past a clean gate this run: a "healthy zone" annotation with the step-line
  running through it, and a "floor 1,400" reference label buried by two bars. getBBox comparisons
  see neither, because no two *text* elements overlap. Three fixes, most robust first: (a) place
  the label where the data provably cannot reach (compute the series min or max over that
  x-range first); (b) give the label its own background rect sized from text.length; (c) at
  minimum, paint it after the data. General form: **on a data-driven chart, any element
  positioned by a constant can collide with any element positioned by data, and only a
  screenshot sees it.**
- **PAINT REFERENCE LINES AND THEIR LABELS *AFTER* THE DATA MARKS.** The natural drafting order
  puts gridlines and threshold lines first because they read as background. A threshold line the
  reader must actually *read* (a target, a floor, a budget) is foreground: drawn first, it gets
  buried by every bar that crosses it, which is exactly the bars the line exists to judge.
- **textContent DOES NOT PARSE HTML ENTITIES, SO SVG LABELS BUILT IN JS MUST USE REAL
  CHARACTERS.** A caption assembled as "one bar = one logged day &#183; dashed bar = ..." and
  assigned via textContent rendered the literal seven characters on the chart. The same string in
  an innerHTML tooltip on the same page rendered correctly, which is why it survived review by
  analogy. Use the real character directly in any string bound for textContent. Cheap detector,
  add it to the gate: regex every rendered SVG text node for `&#\d+;|&[a-z]+;` and fail on a hit.
  (Sibling of the em-dash-entity rule: there, an encoding the renderer resolves is still a form;
  here, an encoding it does *not* resolve is another.)
- **A FILTER THAT SELECTS THE "TYPICAL" CASES NEEDS BOTH BOUNDS, OR IT RECRUITS THE OUTLIER AS
  EVIDENCE FOR THE NORM.** To support "this is what a normal day looks like," the page selected
  logged days over 2,000 calories. That swept in a documented 3,020 binge, and the resulting
  sentence cited a binge as proof of normality while sounding more rigorous than the claim it
  replaced. **One-sided thresholds are the tell.** Bound both ends, then **name the excluded
  outliers in the artifact** ("the 3,020 on 7/18 was a binge and is left out of that range") so
  the exclusion is a disclosed choice rather than a hidden one.
- **CHECK THE PAGE'S OWN ARITHMETIC AGAINST THE RULES THE PAGE ITSELF TEACHES.** Section 01
  argued at length that two weigh-ins inside one session are *one* reading. The window averages
  under that very argument counted both, double-weighting two days, including the page's own
  worked example. Deduplicating changed the headline spread from 0.7 lb to 0.3 lb and made the
  claim **stronger**. **Whenever an artifact states a methodological rule in prose, grep its
  computations for violations of that rule.** A page contradicting itself between its lesson and
  its math is invisible to a clarity reviewer and lethal to a careful one. (Also the recurring
  pattern in this file: the honest correction was the better result, again.)
- **AN ERROR SURVIVES WHEN EVERY CHECK EVER RUN HAPPENED TO BE INSENSITIVE TO IT. HUNT THAT SHAPE
  DIRECTLY.** A long-standing repo formula ("fat mass = 0.69 x weight") had silently dropped an
  intercept, leaving it wrong by ~87 units at the level while remaining exactly right for
  *changes*. Every verification anyone had ever run on it used changes, so it passed for months
  and got restated in the measured voice. Ask of any load-bearing formula: **what class of check
  would this survive even if wrong, and has every check so far been that class?** Then
  deliberately run one outside that class (here: evaluate at a single point instead of on a
  delta). Same run, same family: a number cited five times across two summary documents as a
  measured observation ("2,050") **existed in no raw record at all**. Layering holds, now
  measured three separate times in this file: **raw records beat summary docs beat prose.**
  Correct the mid-layer in the same change, and grep siblings for the propagated value.
- **TWELFTH MEASUREMENT OF THE PANEL'S DIVISION OF LABOUR, AND THE CLASSES WERE DISJOINT AGAIN.**
  The reader-twin (easily overloaded, non-technical, tired) returned pacing and definition findings and scored
  comprehension 8 / engagement 6, naming the exact three blocks it skimmed. It caught the density
  and the buried-lede ordering; it **verified nothing**, and read straight past the wrong formula.
  The fact-checker recomputed everything from raw and caught zero pacing problems. Neither would
  have shipped a good page alone. Also reconfirmed: **the reviewers raced the fixes** - the
  fact-checker reported against the pre-fix file and several findings were already resolved, so
  triage every finding against the CURRENT artifact before re-fixing.
- **A DASHBOARD THAT CANNOT READ ITS SOURCE AT RUNTIME GOES STALE SILENTLY AND LOOKS IDENTICAL
  WHEN IT DOES.** A file:// page cannot fetch its own CSV, so the data is baked in at build time.
  **Ship the rebuild as a one-command guard with a self-test, write the "rebuild after new data"
  rule into the project's CLAUDE.md, and check whether that file already carries a standing
  instruction the new artifact now contradicts** (here it said "no standing dashboards," which
  would have told the next session to tear the page down). **A new standing artifact almost
  always invalidates a line in the standing instructions; go find it in the same change.**


### Rules added 2026-09-02 (a 21-walkthrough library rebuilt for a longer runway, reused verbatim, then rewritten plain under a gate)

- **⭐⭐ "MAKE IT FEYNMAN" MEANS REWRITE THE PROSE; GATED IS NOT PLAIN.** A rebuild that extended a
  study plan from four days to ten reused sixteen accuracy-gated walkthroughs verbatim because the
  commission also said "a good amount is already done." The maintainer's verdict on the reused prose was
  "verbal insanity," and a cold read confirmed it: 36-to-58-word sentences joining a statistic, a
  parenthetical and a caveat; terms defined two sentences after use; numbers with no origin; study-only
  tangents as dense as the live beats. No page had ever been gated for readability. **When a commission
  carries both "reuse" and "make it plainer," the second clause is the deliverable; say which reading
  you took before dispatching.** Readability is now a script: the `training-the-reader` skill's gate and
  catalog. Run it on any page before calling it Feynman.
- **THE REWRITE CONTRACT THAT MADE CHEAP MODELS SAFE: freeze everything checkable, free everything else.**
  Section headings (numbered core), every code block, every figure, every table value and every measured
  number are frozen and asserted against an archived original; the rewrite must be SHORTER. Under that
  contract a Sonnet-class model rewrote 21 files with zero code or figure changes and one class of
  defect: sentences it joined with a colon or semicolon to slip under the word cap. Close that in the
  gate, not in the prompt.
- **A BULLET LIST NEEDS A BLANK LINE BEFORE IT, OR THE CONVERTER GLUES IT INTO THE PARAGRAPH ABOVE.** Two
  "Name key" legends that were correct bullets in the source rendered as 113-word walls. Same family as
  the table-followed-by-prose row bug; a normalizer inserts the blank line and the gate refuses the glue.
- **DERIVE THE PLAN FROM THE UNITS.** Every hand-typed time chip drifted from its walkthrough's own
  "Reading time" header, twice in one day (once at 25 versus 40-60 minutes, again when the rewrite
  shortened the headers). The builder now derives each chip from the header, the day's total from the
  chips, the command line from the task's status, and the badge from the folder id, and a gate refuses a
  sheet whose chips do not sum to its total. See the 08-27 computed-versus-typed rule; this is it applied
  to schedules.
- **SHARED BOILERPLATE CARRIES ITS HOME PAGE'S ASSUMPTIONS.** Sections embedded on every day page still
  said "section 03", "section 08", "section 14"; a closing reassurance line lived in three sheets; a
  banner translating a name outlived the name. After any embed, sweep the embedded SOURCE for
  cross-references that resolve only at home, and re-read every banner against the new page.
- **THE FINISH SCORE IS THE ONE THAT MOVES, AND EXECUTABILITY MOVES IT.** Across ten catalog-armed reads
  the teaching score sat at 7 to 8 while the finish score ranged 5 to 7, and its killers were never
  prose density: a task with no file or command, a chip disagreeing with the unit, a "done" line
  contradicting the drop rule, a read-only task carrying run commands. For a reader who disengages under
  overwhelm, a contradiction on the run sheet costs more than a long sentence in beat 11.
- **ORDER IS CONTENT FOR A READER WHO EXECUTES TOP-DOWN (2026-09-02 late).** Across eleven re-reads the
  finishing score moved only on execution order: a mock box printing "How to start: run claude" above
  "Before you start: run py reset.py Mock"; a drop rule placed after the HARD STOP line it modified; a redo
  charged per problem with no count stated; the practice folder never located. Print setup before launch
  and label it ("do this first"), put a condition on the bullet it modifies, locate the folder on the first
  command line, and state every count where a chip is charged.
- **A VERBATIM QUOTE MEETS A BANNED FORM: EDIT WITH BRACKETS, NEVER SILENTLY.** The recruiter's own words
  said "He will ask you questions throughout" on three pages whose method box says the interviewer may not
  be that person. The honest fix is "[the interviewer] will ask you questions throughout": the quote stays
  a quote, the edit is visible, and the pronoun gate passes without an exemption.

### Rules added 2026-09-29 (a multi-page teaching site for a two-repo web codebase, built by eight writers and gated by a nemesis panel)
- **A third page mode: a multi-page site.** Nine pages share one stylesheet and one small script that holds the page registry (an array of id, title, path and depth) and builds the top bar, sidebar and on-page contents. A `<script src>` works from `file://` where `fetch()` of a JSON manifest does not. Adding a page is one registry row; a static checker fails any page whose id is unregistered or whose `data-root` does not match its folder depth. Shared CSS replaces paste-into-every-page when many writers work in parallel: a writer never touches the design.
- **A rendered gate without Playwright.** Headless Chrome driven over the DevTools protocol (Node's built-in WebSocket, no packages) opens `file://` pages, screenshots each figure by its bounding box, and computes the two failures that bite every time (a label past the svg edge, two labels overlapping) from `getBoundingClientRect`, plus sideways scroll at phone width and JS errors. It cannot see a line or arrow passing through a label; look at every figure once anyway.
- **The em-dash grep must include entity forms.** `&mdash;`, `&#8212;` and `&#x2014;` render as the character and pass a literal search.
- **A spec's fact ladder can forbid verification.** "Read the brief first, open code only for what the brief lacks" made every writer skip re-checking claims the brief already stated; one of them was a false access-control guarantee that shipped on three pages. Any claim about behavior (who can see what, what a state change does, what reaches another system) is re-read in source before it is taught, whatever the brief says.
- **Independent writers contradict each other.** One page said the report's reads run in sequence, another that they start together; counts drifted. Keep one canonical shared-facts sheet that every page must state the same way, and run a consistency pass against it after the fix pass: it found four more defects the fixers had introduced or left.

### Rules added 2026-10-06 (a Library learner on ASP.NET Core routing built INSIDE a different library, a project knowledge base with its own identity)
- **A fourth page context: a learner for someone else's library.** When the commission names a library that already has its own identity (here: one stylesheet, a page registry, an animation engine, gate scripts), the page uses THAT kit and registry, not the mission-control theme or `dashboard.py`; only this skill's teaching method carries over (claim, analogy, diagram, worked trace, pitfalls, hidden-answer self-test). Say which identity applies before drafting. The reader asked for a new "Library" group there; a general-topic learner ends with a section that reads the reader's own repos against the topic, which is where the best and the most wrong material both came from.
- **Generate figures from a script that asserts label widths; the rendered gate is still mandatory.** Seven SVGs came from one Python generator (box geometry computed once, every label checked against its own box, a build-time refusal on overflow). The headless gate still found a result column colliding with a cell in the next column, which per-label asserts cannot see; and the eye still found a footer touching a box edge and a rung under a footer. Three instruments, none sufficient alone.
- **Never put a section number inside SVG text.** "section 08 shows each app's order" shipped in a figure footer after the page gained a section; the cold reader caught it, the gates cannot. Figures say "the bullets below" or "the closing section".
- **For a framework topic, arm the accuracy reviewer with the framework SOURCE, and name the doc moniker.** Both blockers (a per-controller rule that is per action; ambient-value invalidation taught backwards) were generalisations that read fine, passed the cold reader, and fell to one reviewer reading dotnet/aspnetcore raw files plus the 9.0 doc markdown. A quote fetched from a versioned doc page can come from an OLD moniker section ("cannot be reached ... and vice-versa" was the pre-6.0 wording); quote the current one.
- **Counts about the reader's own repos: search every form the thing takes.** A `[Route(`-only count reported 9 action templates where `[HttpGet("...")]` and `[HttpPost("...")]` made it 15, and called two mixed controllers "stencil-routed". State the exact search in the page so the number is repeatable.
- **A resumed reviewer is cheap for a follow-up question, not for a full re-read.** The post-fix cold read by the SAME agent (SendMessage) cost 117K against 87K for its first pass; re-reading a 49 KB render is a full read whatever the context. Budget the post-fix re-read at full price, and price the whole lean gate (cold reader + source-armed skeptic + re-read) at about 400K for a 100 KB page, said up front.
- **The plainness gate's sentence splitter merges a period that sits inside a closing quote with the next sentence.** `...attribute routed." It adds...` counted as one 42-word sentence; move the period outside the quote.
- **Hedges go in a box, impersonally.** "From the framework source as I remember it" read to the cold reader as a guess in a trust-sensitive paragraph. "From the framework source, not the docs; not run" in an `.edge` box, once.
- **Symptom-first pitfall cards, ranked into two groups.** Eleven equal cards under one heading read as an unranked pile; "worth knowing by heart" then "rarer" fixed it without cutting any. And the reader's prediction self-test (a URL the page never discusses, answerable only by combining three sections) was the one question the cold reader rated as testing understanding rather than recall; ship at least one.
