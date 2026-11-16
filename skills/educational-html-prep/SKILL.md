---
name: educational-html-prep
description: >-
  Use when asked to build or upgrade a Feynman-style HTML study or teaching page ("make a learning
  page", "flesh out", "punch up", interview-prep or onboarding HTML), to add diagrams or inline
  SVG to one, or to make a standalone page match the dark "mission-control" identity.
---

# Educational HTML Prep

Turn a topic the maintainer needs to *learn and defend in interviews* into a page he can read top-to-bottom
and walk away genuinely understanding: Feynman-grade teaching inside the existing mission-control
visual identity. This is for his job-search learning workspace (the AI-Native roadmap,
the Study/ pages, company-specific interview prep, the dashboard guides).

## The prime directive: teach, don't just present

A good page here is not a styled dump of notes. It makes a beginner *get it*. For every concept:

1. **Plain-English claim first.** One sentence, no jargon, the way you'd explain it to a smart
   friend who's never seen it. ("RAG turns a closed-book exam into an open-book one.")
2. **A Feynman analogy.** A concrete everyday image that carries the mechanism (image=recipe,
   container=the cooked meal; a skill's description = the spine label on a binder). Put it in a
   `.analogy` aside.
3. **A diagram.** If the idea has structure, flow, or levels, *draw it* as inline SVG. A picture
   replaces three paragraphs. (See `references/svg-diagrams.md`.)
4. **"Defend it cold" Q&A.** 2 to 4 `.qa` blocks: the hard questions the topic invites, answered so the
   reader can CHECK whether he truly understands (could he re-derive this answer, closed-book, in his own
   words?). Defend-cold means UNDERSTANDING deep enough that any question gets a real answer; it does NOT
   mean rehearsing lines. The reader is studying to genuinely know the thing (shallow ownership fails at the first follow-up question, and a scripted answer is shallow ownership in nicer
   clothes), so anticipate the follow-up that exposes a bluff, and answer it by teaching the mechanism.
5. **Tie it to what he's actually built.** Map the concept to a real repo (peckworks-rag-lab,
   appointmentflowoptimizer, esp32s3matrix) so it's anchored, not abstract, but never claim a skill
   he doesn't have. HAVE / PARTIAL / GAP must stay honest.

Order matters: concept → analogy → diagram → run-it/see-it → defend-it. Lead with the why before
the how.

## Non-negotiable constraints (these are the maintainer's standing rules)

- **PRIVATE TEACHING TOOL, understanding-first (recalibrated 2026-07-13, the maintainer's explicit
  correction).** A learner page exists to TEACH the maintainer, full stop. It is never shown to anyone
  else and is not a showcase; the interview matters only as the place understanding gets tested, never as
  the thing the page optimizes. Concretely BANNED in any learner page: scripted first-person answers in
  quotes for the reader to recite; impression-management coaching ("what to volunteer", "how to sound",
  "what to say in a screen"); framing any section as interview strategy. `.qa` blocks are comprehension
  self-tests answerable in the reader's own words. Honesty bookkeeping (HAVE/PARTIAL/GAP, provenance
  lines) STAYS, phrased as facts about his current knowledge, not tactics. When a QA panel uses an
  interviewer persona, apply its findings about TRUTH (overclaims, contradictions, terms used but never
  taught) and translate its findings about PERFORMANCE (a better line to say) into teaching the
  underlying mechanism, or drop them. (Origin: Learning_React v1.1 drifted into scripted answers and
  volunteering tactics; the maintainer caught it and restated the purpose: these pages are a teaching tool for the reader, never a showcase.)
- **Match the identity; never invent a new palette.** Reuse the THEME tokens below. Bright,
  saturated, clearly-distinct sections with icons and colorful chips. This OVERRIDES any generic
  "take an aesthetic risk" design instinct; the whole library must feel like one product.
- **Never fabricate the maintainer's experience.** Every claim must be one he can defend. If something is a
  GAP, say GAP and point at the rep that closes it. AI-first claims pass the Review Board bar.
- **NO EM-DASHES in the rendered page (the "—" character).** The maintainer hates them as AI-slop and got burned
  by em-dashes shipping on resumes he had already sent (2026-06-24). This applies to ALL visible copy:
  headings, body, `.analogy`/`.qa` text, figure captions, SVG `<text>` labels. Use commas, colons, periods,
  or parentheses; use "to" for ranges. It is a standing GLOBAL preference (recorded in the maintainer's private memory).
  Before declaring done, grep the file for "—" and replace every hit. (En-dashes in pure number ranges are
  tolerated, but prefer "to".)
- **⚠️ A page you build for the maintainer is a STUDY AID, not evidence the maintainer authored or owns its ideas.**
  These pages carry his name in the header and speak in first person ("I designed…", "your question,
  answered"), which makes them look, later, like a record of his original thinking. They are not.
  When the page teaches an *industry concept* (RAG, self-healing, MCP), say so plainly inside the page,
  and **NEVER** let the page become downstream evidence: do not write memory notes like "(the maintainer's own
  idea)", and do not flip a roadmap/resume status to HAVE/"concept owned" because a teaching page exists.
  The page teaches the pattern; only a *repo he built* or *thinking he can defend cold* earns the claim.
  (Learned 2026-06-22: the Orchestration_Handbook self-healing section got escalated into "the maintainer
  theorized self-healing systems" across the roadmap + a build spec; the maintainer did not recognize the page as his own, and it all had to be recalibrated to GAP. See the
  `resume-claim-grounding` memory.)
- **⚠️ KNOWLEDGE FRAMING DEFAULTS DOWN, and it leaks through ANALOGIES.** When you describe what the
  maintainer already knows, the safe default is "might know a little of this, better review" or "did
  this a long time ago, definitely review." Never "this is your wheelhouse" unless a baseline file or
  a repo literally supports it. **The specific tell to grep your own drafts for: an analogy that
  morphs into an experience claim.** "Same shape as the X you built" is fine and useful. "…which you have done your whole career" is a fabricated competence claim wearing a rhetorical flourish, and it is
  the exact seam where inflation hides, because the surrounding paragraph is usually honest.
  This rule covers the CHAT PROSE around a page, not only the page: the artifact can be clean while
  the conversation delivering it inflates him. (Learned 2026-08-01: a chat line said a container-and-gateway setup was something the reader had done his whole career. True for the service patterns he owns, false for containers, which were new to him. He caught it himself and asked for the rule: knowing a thing properly is what makes it explainable to experts who can tell a bluff. Logged in the private assumption-debt log.)
  ⚠️⚠️ **THE RULE ABOVE WAS TOO NARROW, AND A TRUE TENURE CLAIM WALKED THROUGH IT (2026-08-28,
  EP-082). TENURE IS NOT REPS. Never tell him a technique is his ground.** Lines of the shape "N years of doing exactly this", "this is your ground, not theirs", and "a junior grinding practice problems cannot produce this" all shipped on one set of walkthroughs. Every one was TRUE at the career level and every one landed as a blow at the technique level, because years on a stack are not years of this one technique: the reader has done it once, or in college, or never, and is on the page BECAUSE of that. The sentence tells him that everyone else in his position has done this many times, and so should he have. The
  reader-twin flagged it twice (H5 false comfort, H6 age flattery) and it shipped anyway, so the
  judgment rule is now a GATE: `py check_trivialization.py` sweeps `Study/`, and
  `build_walkthroughs.py` / `build_day_pages.py` import `gate_tenure()` and refuse to build on a
  live hit. Allowed shapes: the honest INVERSE ("you have shipped software for years; what you
  have never done is produce an algorithm in a timed hour", marked `<!-- tenure-ok -->`),
  interviewer-expectation facts WITHOUT the year count, and within-page callbacks to a rep he did
  this week ("you did this exact search in W3"). End a section on the answer, never on him.
  Memory: `feedback-tenure-is-not-reps`.
- **Offline-first.** Inline everything that matters (SVG, CSS). Google Fonts may load from CDN but
  must degrade gracefully (always give a `system-ui` fallback). No build step, no external JS libs.
- **Self-contained pages.** One `.html` file, internal `<style>`, internal SVG. It must open from
  `file://` and survive the dashboard's `guides/` wipe-and-regenerate.

## Two page modes: study aid vs. standalone product page

This skill's defaults assume a **study aid** living *inside* the job-search workspace. But the same
theme + teaching method also makes an excellent **public landing/info page for one of the maintainer's own
shipped projects** (e.g. the clipmeta GitHub Pages page, in the project's own repo under `docs/`).
When the page is a standalone product page, **three of the defaults above invert**; apply these
carve-outs (verified building the clipmeta page, 2026-06-22; see the `peckworks-clipmeta`
`project-landing-page` memory):

- **Give it its OWN identity, not the L1→L2→L3 staircase favicon.** The "one identity, never invent
  a new mark" rule is scoped to the job-search *library*. A separate public product deserves its own
  favicon/brand (clipmeta got a film-frame + tag mark). Still inline it as a data-URI for offline
  safety (just don't reuse the staircase).
- **Do NOT register it in `dashboard.py`'s `GUIDES`.** That registry is only for the job-search
  workspace. A product page lives in its own repo and is deployed by *that* project (GitHub Pages
  `main → /docs`), so the "never orphaned → add a GUIDES row" step does not apply.
- **The authorship-fabrication warning relaxes but stays honest.** The ⚠️ "a page you build is
  not evidence the maintainer authored its ideas" rule exists because *study aids teach industry concepts*.
  A page **about the maintainer's own project** legitimately speaks in first person and claims the work, which
  *is* his. Keep the honesty bar for any *general* concept the page also teaches (MCP, the MP4
  format), and never invent screenshots/benchmarks: use clearly-labeled placeholder slots the owner
  fills from real use. (clipmeta's launch is gated on the maintainer dogfooding it first; the page was built
  and approved but deliberately not published.)
- **Still applies, unchanged:** the teaching sequence (plain-English → analogy → diagram → defend-it
  Q&A), THEME tokens, the CSS kit, offline/self-contained, and (non-negotiable) **serve +
  screenshot every inline-SVG diagram before declaring done** (see below; SVG text overflow and
  label collisions are invisible in source).

## The visual identity (THEME tokens)

Use these exact values (they mirror `dashboard.py` THEME_VARS). Define them as CSS `:root` vars on a
new page; for inline SVG `fill`/`stroke`, use the raw hex (SVG attributes don't read CSS vars).

```
--ink:#0D1015   --ink-2:#151A21   --ink-3:#1C2330        (backgrounds, darkest→lighter)
--line:#2C3442  --line-soft:#212834                       (borders)
--text:#EAEDF3  --muted:#94A0B2   --muted-2:#5F6A7B       (text)
--signal:#FF8A3D   orange: primary accent / "the point" / HAVE-of-attention
--have:#2BE0CE     teal: built/owned/correct
--partial:#F5C13D  amber: in-progress / caution / tuning
--adjacent:#6E9BFF blue     --violet:#B98CFF: secondary categories
--offer:#2EE36E green   --deny:#FF5C82 pink
Fonts: "Space Grotesk" (display/headlines), "IBM Plex Sans" (body),
       "IBM Plex Mono" (code, labels, eyebrows, data).
Teal-tinted panel fill for "owned" callouts: #102a28. Orange-tinted: #17120a.
Grid background + radial fade = the mission-control texture (see an existing page).
```

Section accent convention: give each major teaching block ONE accent via the `.teach`,
`.teach.cyan`, `.teach.violet`, `.teach.amber` variants, and carry that color through its kicker
icon, list bullets, and diagram highlights. Distinct color per section = the "clearly-distinct,
icon'd sections" the maintainer asked for.

## The reusable CSS kit

`assets/teaching-kit.css` holds the full set of utility classes used across the library:
`.teach` (accent-barred teaching panel) and `.cyan/.violet/.amber` variants, `.kicker` (eyebrow +
icon), `.fig`/`.figcap` (SVG figure frame), `.analogy` (Feynman aside), `.tgrid`/`.tcard` (mini
card grid), `.qa` (defend-it Q&A), `.courses`/`.course` (course-link cards). When building a NEW
standalone page, paste this kit into its `<style>` (after the page's `:root` token block) so it
stays self-contained. When ENHANCING a page that already has the kit (e.g. the roadmap), reuse the
existing classes (don't duplicate them).

**The rule sets added build by build are in `references/css-kit.md`. They do not load with this skill: open the file and read the sets that match the page in hand BEFORE writing markup.** Sets in that file, by the page that taught them:

- Two components added 2026-06-30 (Learning_Python + Learning_ClaudeCode_Commands)
- Components + rules added 2026-07-05 (Learning_RAG v4, the clipmeta-mission revamp)
- Components + rules added 2026-07-05 (Learning_VSCode, the Visual-Studio-to-VS-Code page)
- Rules added 2026-07-06 (Learning_RAG §03: the target reader stalled live, mid-read)
- Rules added 2026-07-07 (Learning_Docker post-patch rot: compliant on every rule, worse to read)
- Rules added 2026-07-10 (Learning_CodebaseRAG, a defend-cold build log of the maintainer's OWN measured project)
- Rules added 2026-07-11 (Learning_RAG v5: flight-plan-to-diary refresh + the interactive vector globe)
- Rules added 2026-07-12 (the codebase-rag public Pages tour: a product page that cites its own repo as receipts)
- Rules added 2026-07-13 (Learning_PlantFloor: a PRE-BUILD primer for a phased, two-lane architecture)
- Rules added 2026-07-14 (a company interview-prep page: source tiers, retract-in-place, and the flattening trap)
- Component added 2026-07-07 (SCROLLSPY: active-section highlight in the jump bar)
- Rules added 2026-07-20 (a 50-question interview Q&A study page, an 18-subagent single-page build)
- Rules added 2026-07-22 (Learning_ClaudeHarness: a fast-moving-tooling primer)
- Rules added 2026-07-31 (a two-protocol page where a spec revision landed 2 days before the build)
- Rules added 2026-08-07 (a coding/DS&A interview-prep page: a compile-and-run code gate, and reassurance as under-preparation)
- Rules added 2026-08-14 (a recruiter-syllabus prep page: the honesty table, and redundant SVG labels)

## Inline-SVG diagrams: the highest-value move

Diagrams are where these pages beat plain notes. Read `references/svg-diagrams.md` for the full
patterns and copy-paste skeletons (staged pipeline, nested/progressive-disclosure, container/box
model, comparison columns, labeled cylinder for a datastore, arrow markers). Rules of thumb:

- `viewBox="0 0 W H"`, no fixed width/height → it scales responsively inside `.fig`.
- Label everything in IBM Plex Mono ~12 to 14px. Use `<tspan>`/multiple `<text>` for line breaks
  (SVG text does not wrap).
- Use the theme hexes directly. Highlight the ONE thing that matters in `--signal` orange.
- Add `role="img"` + a thorough `aria-label` describing the diagram in words (accessibility +
  it's the figure's spec if you regenerate it).
- Keep it legible, not ornate. A clear three-box flow beats a busy schematic.

## Icons

Use small inline lucide-style stroke SVGs (`stroke="currentColor"`, width ~18 to 19px) in section
kickers so each section reads at a glance. `references/svg-diagrams.md` lists the common paths
(layers, package/box, database/cylinder, sparkles, graduation-cap). Color follows the section accent
via `currentColor`.

## Course / resource scaffolding

When the maintainer is going to take a course (e.g. the Anthropic Academy), add a `.courses` grid of
`.course` cards that link to the REAL course URL and state in the `.cmeta` which capability/module
each one unlocks, wiring study to outcome. Verify URLs are current via the web; don't trust an
aggregator blog. Anthropic Academy lives at `anthropic.com/learn`; individual courses at
`anthropic.skilljar.com/<slug>`; runnable repos at `github.com/anthropics/{courses,
prompt-eng-interactive-tutorial, claude-cookbooks}`; docs at `docs.claude.com`; MCP spec at
`modelcontextprotocol.io`.

## Workflow: building or enhancing a page

1. **Know the subject cold first.** If you can't teach it, you can't write it. Web-search to fill
   genuine gaps before drafting (the maintainer expects the content to be *correct*, not vibes).
2. **Draft into the identity.** New page: start from an existing page's `<head>` (tokens + grid
   texture + kit). Enhancement: insert `.teach` sections at the natural place in the flow.
3. **Diagram the structural ideas.** Don't narrate what a picture should show.
4. **Verify visually: always.** Serve the folder (`py -m http.server <port> --bind 127.0.0.1`;
   Playwright blocks `file://`), navigate to the section anchors, screenshot each new diagram, and
   actually look. SVG coordinate bugs are invisible in source and obvious in a screenshot. Fix and
   re-shoot until clean. Element-screenshot each figure directly (`.fig >> nth=N`), much faster than
   scrolling. The two failures that bite every time and look fine in source: (1) a long `<text>`
   with no `text-anchor="middle"` runs off the right edge of the `viewBox`; (2) two labels whose
   coordinates put them on top of each other. Both only show up in the rendered image.
   On a LONG page (the roadmap, dashboard) a `fullPage` screenshot is too small to read; take
   **viewport** shots scrolled to each diagram. `#anchor` + `scroll-behavior:smooth` does not settle
   before the shot (reading `window.scrollY` right after returns 0), so jump explicitly:
   `browser_evaluate(() => { const y = document.getElementById('ID').getBoundingClientRect().top +
   window.pageYOffset; window.scrollTo({top:y+480, behavior:'instant'}); })`, then screenshot, then
   `scrollBy({top:760, behavior:'instant'})` between figures.
5. **QA gate BEFORE handoff (mandatory since 2026-07-06).** The maintainer reading a page is
   PRODUCTION, never staging: he must never meet a defect a simulated reader could have caught.
   Before announcing any new or substantially revised page as ready, run at least one isolated
   READER-TWIN cold read (derived from the `iterative-lesson-refinement` skill's
   `references/reader-profile.md`) and fix what it finds. A page that skips this gate is not done,
   regardless of how clean it reads to its author. (Origin: the 2026-07-06 RAG §03 stall, where
   the maintainer lost a study session to defects three generic QA passes had blessed.)

   ⚠️⚠️ **ACCURACY REVIEW IS NOT PEDAGOGY REVIEW, AND ONLY RUNNING THE FIRST IS THE #1 WAY THIS
   SKILL FAILS (2026-08-04, the worst delivery failure on record).** A page can be fully accurate,
   well-sourced, honestly caveated, self-tested, and still be UNLEARNABLE, because the failure lives
   in ORDER and REGISTER rather than content. The maintainer read exactly such a page the night
   before a decisive interview and stopped at section 3 of 11: *"LLM bullshit word salad... impossible
   to learn from... using terms before they're defined."* Every fact in it was true. **Before shipping
   any teaching page, run these four checks; all are countable, so none of them require judgment:**
   - **Motive-last.** Does any section list consequences and then reveal, at the bottom, the single
     idea that makes the list re-derivable? That section is upside down. Invert it: something breaks,
     why, the fix (which the reader should be able to GUESS by the time it arrives), what falls out.
     The target sensation is the heading "the fix, which you can now guess" being literally true.
   - **Self-tests that restate.** Grep each answer's content against the section body above it. An
     answer whose substance already appears verbatim above is a third paragraph wearing a quiz
     costume. A real answer adds an angle, a number, or a sharper framing.
   - **Term-before-definition.** Build the table: every load-bearing term, its first use, its
     definition. Any gap larger than zero sections is a defect, including inside SVG labels, code
     comments and captions. Watch for the same word carrying two meanings in one page (a gateway
     "front desk" and the context-window "desk" will collide).
   - **The antithesis couplet.** Count `is not X, it is Y` and its variants. One is rhetoric; thirty
     is the machine cadence a human hears as inhuman. Test each: *did anyone actually believe the
     negated half?* If not, delete the negation and keep the assertion.

   **And for any page making claims about the reader's own code or own long-held tools, the
   reader-twin is not enough: add a hostile reviewer with repo access.** In the same 2026-08-04 case
   the rebuild's panel found four claims about the maintainer's own public repos that were
   falsifiable in a browser (a negotiation that "refuses" what it actually declines to advertise, a
   tool count off by one, a "no SDK" claim true of one repo and stated over two, and a history claim
   about his long-time IDE). **Zero of those were catchable by an accuracy pass or a
   sympathetic reader.** See `nemesis-review` (it carries the paladin lens too); the adversary finds what is
   false, the guardian finds what is buried.

   **Three more rules measured in that same run (2026-08-04, 7 reviewers over 2 pages, and the
   blockers did not overlap AT ALL between lenses):**
   - **THE FIX PASS CREATES DEFECTS. Budget the re-review as part of the fix, never as a bonus.**
     About forty edits produced four broken "section NN" pointers (from inserting one new section),
     a hero count that no longer matched the page, and a live self-contradiction where one section
     said "18 questions" while another said 22 and explicitly warned that saying 18 breaks the
     arithmetic. Every one was introduced BY the fixes. After any substantial fix batch, re-run a
     fresh reader-twin over the WHOLE artifact and grep specifically for: cross-references to
     renumbered sections, counts stated about the page's own contents, and the same fact stated
     differently in two places.
   - **A DISTINCTIVE claim is still a claim, and it is the least likely to be checked.** "The only
     one that...", "the first...", "unusually..." read as enthusiasm rather than assertion, so
     nobody verifies them. One page's entire headline ("the only requisition in the search that
     requires Claude by name") was refuted in thirty seconds by the maintainer's own archive, which
     contained at least eight counter-examples including one he had annotated himself. **If a
     sentence claims uniqueness or rarity, grep the corpus that would disprove it before shipping.**
   - **Hedging a credential the source states plainly is a defect in the other direction.** A page
     marked his degree PARTIAL and coached him toward the requisition's "or equivalent experience"
     escape hatch, while his resume asserts a named BS from a named university, unhedged. That is not
     caution, it is inventing a weakness on the one item a recruiter screen actually verifies.
     **Check what the source document asserts before softening anything.**

   **Three more, from the 2026-08-05 follow-up run (a design-story page, lean twin+nemesis panel;
   zero blocker overlap between the lenses for the third measured time):**
   - **THE SCAR RULE: when the maintainer's own project MEASURED a mechanism failing, never cite
     that project as clean support for the mechanism.** A page taught a similarity-floor refusal
     gate and cited his RAG repo as the receipt; the repo's own README documents that exact gate
     failing (0 of 4, score bands overlap). The fix is promotion, not concealment: lead WITH the
     negative result and derive the design from it ("I built this, measured it, it failed, which is
     why the design does X instead"). A quoted negative result of your own is the most credible
     sentence available; a counterexample cited as support is the least. Corollary: teaching the
     TEXTBOOK idealization of a mechanism his measurements contradict ("unrelated text scores near
     zero" versus his measured floors of 0.25 and 0.57) is the same defect in prose form.
   - **BUILD FROM THE LEARNER'S OWN QUESTIONS WHEN YOU CAN.** The strongest sections of that page
     were the ones the maintainer asked for mid-conversation ("who computes the confidence
     number?", "how does the agent reach the databases?"). A page grown from a live design dialogue
     answers questions a research-grown page never thinks to ask, and the learner already owns half
     the material because he co-derived it. When the maintainer is narrating a problem, treat every
     question he asks as a section request.
   - **IN THE LAST HOURS BEFORE THE EVENT, THE FORMAT IS CHAT PARAGRAPHS, NOT NEW PAGES.** Short
     primers in conversation, each grounded by opening the actual source first (own-repo claims
     especially; the write-safety primer surfaced hard-assert and concurrency details memory would
     have flattened), each ending with a one-liner the maintainer can say aloud. Let his follow-up
     questions drive depth instead of pre-building it.
   **For an interview-prep / "defend-cold" page, the reader-twin is NOT sufficient on its own:**
   it is sympathetic and catches confusion, not confident-but-wrong claims or unarmed follow-ups.
   Also run a `nemesis-review` adversarial panel (nemesis armed with the audience's expertise, an
   interviewer-follow-up skeptic, and for technical pages a domain-accuracy skeptic), and fix what
   survives verification. (Origin: 2026-07-07, a Docker page that passed the reader-twin 9/10 still
   had three answers that each detonated on the first interview follow-up.)
   **Run every review the page needs in ONE up-front batch, before the maintainer sees it, never
   reactively after he catches a gap.** Reader-twin and the nemesis panel dispatch in parallel; the
   maintainer being the trigger for a QA instrument is the gate running too late. Serial ship-then-
   patch is the single most token-and-trust-expensive mistake in this workflow.
   **Grounding overclaim is the #1 recurring defect in interview-prep pages, and the reader-twin is
   BLIND to it (it checks clarity, not honesty). Hunt it explicitly.** The tell is second-person
   "your pitch / you run X daily / this is your governance story" framing that quietly converts a
   read-about feature into the reader's own claim, on a page that carries his name. Any HAVE claim
   must be something he can defend cold; a capability he has only read about must read as "build
   toward," never as owned. (Field case 2026-07-07: an armed nemesis found this exact overclaim on
   4 of 7 teaching pages, the same pattern that fails under live follow-up questions.
   The three pages that stayed honest all framed the tool neutrally and led any gap with the GAP.)
   **Invoke the `nemesis-review` skill to run the panel; never hand-roll its charter from memory,
   even if you used it earlier the same session** (reproducing it from memory silently drops its
   pairing and cross-check rules; see that skill's Common Mistakes).

   ⚠️ **A SUBAGENT TOLD "DO NOT REVEAL THE RESEARCH" WILL STILL LEAK IT, BECAUSE IT HAS IT.** A prep
   page built by a strong subagent under an explicit no-reveal instruction still shipped three
   leaks: an age claim about a named interviewer, a personality attribution ("someone who measures
   things"), and a question routed to one person by name because research showed his interest in
   that topic. The instruction was obeyed as a TOPIC ban and violated as a PHRASING leak. Two
   mechanical fixes, strongest first: **(a) keep the research out of the builder's context entirely**
   and pass only the behavioral conclusion ("ask him real questions and let him talk"), never the
   evidence; or **(b) run a dedicated leak lens** whose only job is flagging any sentence that could
   only have been written by someone who researched the room, including lines scripted into the
   reader's own mouth. A general hostile lens does NOT reliably catch this, because a leak reads as
   helpful specificity rather than as a defect. Worst instance: the leaked age claim had already been
   contradicted by the reader's own in-room observation days earlier, so a refuted research artifact
   outlived its refutation by being re-stated in a new document.
6. **Register it so it's never orphaned.** Any NEW study/reference HTML gets a row in the `GUIDES`
   registry near the top of `dashboard.py` (cat / type / badge / title / desc / src), then re-run
   `py dashboard.py`. The dashboard is the one place all guides live.
7. **Bump the version footer** (the `.meta-line`) with a dated one-liner of what changed, so the
   page advertises its own freshness.
8. **Grep for em-dashes and purge them** before declaring done: search the `.html` for the "—"
   character and replace every hit with a comma/colon/period/paren (see the no-em-dash constraint above).
   This is the cheap mechanical check that catches the default-em-dash regression.
9. **Clean up** the `*-check.jpeg`/`qa-*.jpeg` screenshots and `.playwright-mcp/` when done (housekeeping junk).

## Favicon / browser-tab identity

Every page in the library shares one favicon: the **rising teal→amber→orange staircase** (the
L1→L2→L3 thesis mark). It lives as `favicon.svg` in the workspace root and as a base64 data-URI
`<link rel="icon" type="image/svg+xml" …>` (offline-safe, path-independent; survives the `guides/`
wipe). New standalone pages should paste that same `<link>` into their `<head>`; the dashboard injects
it via a `FAVICON` constant in `dashboard.py`. Don't invent a new mark per page; maintain one identity. See the
[[dashboard-favicon]] memory for the exact data URI and how to regenerate it if the art changes.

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

**The rule sets added build by build are in `references/worked-examples.md`. They do not load with this skill: open the file and read the sets that match the page in hand BEFORE writing markup.** Sets in that file, by the page that taught them:

- Rules added 2026-08-10 (an MCP-internals page, a panel-prep page, and two library upgrades in one run)
- Rules added 2026-08-11 (a technical-domain page built, panel-reviewed, then rebuilt from zero)
- Rules added 2026-08-13 (a panel-prep page rebuilt from zero after the reader bounced off a gate-clean version)
- New page GENRE added 2026-08-14: the GLANCE CARD (at-a-glance monitor crib sheet)
- Rules added 2026-08-19 (a four-topic primer built and gated in one session: twin, accuracy skeptic, nemesis, then a post-fix twin)
- Rules added 2026-08-22 (a REFERENCE page reworked against fast-moving docs, then gated by reader-twin + docs-accuracy skeptic + nemesis)
- Rules added 2026-08-23 (a DS&A prep page rebuilt days out: 12 stepped figures, a 3D canvas, and a plan that quietly got worse)
- Rules added 2026-08-27 (a hub-and-day-pages rework the reader rejected, then a rebuild that landed)
- Rules added 2026-08-25 (worked walkthroughs for a skill the reader has read about but never performed)
- Rules added 2026-08-27 (a GENERATED data dashboard: a build script plus hand-written prose, gated by a reader-twin and a raw-record fact-checker)
- Rules added 2026-09-02 (a 21-walkthrough library rebuilt for a longer runway, reused verbatim, then rewritten plain under a gate)
- Rules added 2026-09-29 (a multi-page teaching site for a two-repo web codebase, built by eight writers and gated by a nemesis panel)
- Rules added 2026-10-06 (a Library learner on ASP.NET Core routing built INSIDE a different library, a project knowledge base with its own identity)
