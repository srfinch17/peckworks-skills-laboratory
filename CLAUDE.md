# peckworks-skills-laboratory: Project Brief (read me first)

A workshop for developing, testing, and refining **skills** for Claude and other LLM agents.
Each skill is a self-contained `SKILL.md` (plus supporting files) in a flat `skills/` namespace.

> **Privacy: this repo is PUBLIC** (github.com/srfinch17/peckworks-skills-laboratory, since
> 2026-07-08; every push ships to the world). NEVER write the maintainer's real name into any
> file here (code, comments, docs, skills). Refer to "the user" / "the maintainer". Personal,
> identity-specific content (a personal logbook, a real reader profile, named companies from
> the job search, private-memory-store paths) lives in the maintainer's PRIVATE memory or in
> gitignored local files; only `*.template.md` schemas are tracked. The full pre-public
> history lives ONLY in the local `private-history` branch: NEVER push it anywhere.
>
> **The rule covers DISCLOSURE, not just IDENTITY** (widened 2026-08-10, after a sweep found
> the name rule had correctly caught nothing while two other categories leaked for weeks):
> - **No verbatim quotes of the maintainer**, and nothing about their emotional state, health,
>   well-being, or job-search status. A field case is logged for its *defect*, dated and
>   specific; the person in it is third-person and generic. The mechanism is never the quote.
> - **No absolute machine paths.** `~/`, `%USERPROFILE%`, or `<repo>` — never `C:\Users\<name>\`,
>   which leaks the OS username and, through it, the GitHub handle and the person.
> - The test is not "would this embarrass me?" but **"does this let a stranger who found this
>   repo learn something about the maintainer they did not consent to publish?"** These files
>   are attributable, permanent, and indexed; a push cannot be taken back.
> - A second sweep on 2026-11-16 found verbatim quotes, year counts of tenure, a health detail
>   and a named company back in seven skills, all added as "field cases" after the first sweep.
>   **The field-case habit is where this leaks.** Paraphrase at the moment of writing.

## Layout

```
skills/<skill-name>/SKILL.md         # the RULES. Loads whenever the skill is called.
skills/<skill-name>/FIELD-NOTES.md   # dated cases and the win log. Never loads on its own.
skills/<skill-name>/references/      # heavy reference, opened on demand (merged-in skills live here)
skills/<skill-name>/hooks/           # mechanical guards, wired per machine in ~/.claude/settings.json
retired/                             # skills no longer installed; retired/README.md says where each went
_template/SKILL.md                   # copy to start a new skill
docs/specs/                          # design specs (YYYY-MM-DD-<topic>-design.md)
docs/SKILLS-HISTORY.md               # per-skill history that used to live in this file
install.sh                           # idempotent: links every skills/* into ~/.claude/skills, prunes dead links
tools/                               # check_frontmatter.py, skill_usage_report.py, skill_usage_scan.py
README.md · CONTRIBUTING.md          # what a skill is · the test-first workflow + conventions
```

## How we work here

- **Test-first (TDD for skills).** No skill ships without first watching an agent behave
  WITHOUT it (baseline), then verifying the skill changes that behavior. RED → GREEN →
  REFACTOR. Full process in `CONTRIBUTING.md`. This applies to edits too, not just new skills.
- **Rules in SKILL.md, cases in FIELD-NOTES.md (2026-11-16).** A field lesson is logged as a
  dated case in the skill's `FIELD-NOTES.md`. `SKILL.md` gains a line only when the case changes
  what to do. An audit found four skills had grown to 58 to 133 KB, mostly dated cases, all of it
  paid for on every load. **Budget: SKILL.md under about 25 KB; description under about 450
  characters** (every description loads in every session of every project).
- **Merge before adding.** A new lesson goes into the skill that already owns the moment. A new
  skill needs a moment that no existing skill fires on.
- **Frontmatter rules:** `name` (letters/numbers/hyphens only); `description` third-person,
  starts with "Use when...", describes ONLY triggering conditions; never summarize the
  workflow (agents follow the summary and skip the skill body if you do). **Write the
  description as a folded block (`description: >-`).** A plain one-line value that contains a
  colon-space is invalid YAML; the loader silently drops it and the skill never triggers (four
  skills sat that way for weeks until 2026-09-30). `python tools/check_frontmatter.py` catches it.
- **Match the form to the failure:** prohibitions + rationalization tables for discipline
  failures; positive recipes/contracts for wrong-shaped output.
- One excellent example beats five mediocre ones.
- **Engine here, fuel private.** A skill that learns about one person keeps only its engine and a
  `*.template.md` schema in this repo. The filled logbook, reader profile, mastered list and
  rehearsal kits stay in the maintainer's private memory or in gitignored local files.
- **Cost discipline:** low-judgment work (bulk mechanical edits, sweeps, memory/notes
  housekeeping, CLAUDE.md touch-ups) goes to cheap subagent models (haiku); the main model
  writes the rules, reviews the output (cheap models introduce real defects), and owns
  anything committed or pushed.
- **Build-subagent model policy** (the biggest token lever; a plan build fans out to 15 to 20
  subagents, and a token audit on 2026-07-21 measured 1 to 2.3M per build, dominated by
  premium-model reviewers, not implementation): implement/transcribe subagents and **per-task
  reviews run on `haiku`** (a light regression check); `sonnet` only for a genuinely hard
  implement; **`fable`/`opus` reserved for the ONE final whole-branch review and the adversarial
  panel.** Never let bulk build subagents inherit the premium main-model tier. No duplicate review
  rounds. Fewer, coherent tasks beat 20 tiny ones, since each subagent re-pays context-read
  overhead. The skill that carries this policy is `pause-before-nuclear-fanout`
  (`references/model-tiers.md`).

## Installing these skills

Claude Code loads skills from `~/.claude/skills/`, so each folder under `skills/` is linked
there (symlink, or a directory junction on Windows without Developer Mode). Edit in the repo
and the installed copy updates. Run `bash install.sh` to create the links; it is idempotent,
will not clobber a real folder, and removes links whose skill has left `skills/`.

`~/.claude/` is per machine and not synced, so links AND hook wiring must be redone on each
machine. `install.sh` does the links only. Three hooks are wired by hand in
`~/.claude/settings.json`:

| Hook | Event | Script | Arguments |
|---|---|---|---|
| assumption-debt layer | SessionStart | `skills/managing-assumption-debt/hooks/inject_standing_layer.py` | logbook path |
| assumption-debt capture | PreCompact | `skills/managing-assumption-debt/hooks/capture_on_compact.py` | logbook path |
| deletion tripwire | PreToolUse, `Bash\|PowerShell` | `skills/deletion-tripwire/hooks/guard_destructive.py` | ledger folder, then any extra scratch folders |
| fan-out guard | PreToolUse, `Workflow` | `skills/pause-before-nuclear-fanout/hooks/guard_fanout.py` | none |

Skills load at session start, so restart to pick up changes.

## Skills here (14 installed)

History for each is in `docs/SKILLS-HISTORY.md`; dated cases are in each skill's `FIELD-NOTES.md`.

| Skill | What it is | Where its value sits |
|---|---|---|
| `nemesis-review` | Adversarial review by an expert who wants the work to fail and cannot afford to be wrong. Also holds the court checklist, the paladin lens and the cold-reader audit (`references/`). | Field-proven, 33 logged reviews. The skill asked for by name most often. |
| `look-driven-iteration` | Cheap render, their eye, measure, then fix, for anything judged by eye. Also holds the judgment record (`references/judgment-record.md`). | Field-proven. The most-loaded skill. |
| `guarding-silent-failures` | Operations that fail while returning valid-looking output, and checks that cannot fail. | Field-proven. Its core rule answers the top assumption-debt class. |
| `managing-assumption-debt` | A logbook of assumptions that came due, plus hooks that re-inject the standing weights and count recurring classes. | The hooks and the private logbook, not the prose. |
| `deletion-tripwire` | A hook that blocks recursive deletes until enumerate, confirm, ledger, approve. It enumerates scratch folders itself. | The hook. `SKILL.md` is its manual. |
| `pause-before-nuclear-fanout` | Price a multi-agent launch before spending, the inline crux-and-advocates protocol, and the model ladder (`references/model-tiers.md`). | The Workflow hook and the measured price list. |
| `rehearsing-against-a-counterparty` | Run the real message against N simulated counterparties before a one-shot send. | Rare and high-stakes. One 31-run study. |
| `feynman-explanation` | Plain-language explanation discipline and the per-item mastered list. | Fires on explicit ask; the same duty also lives in the maintainer's private preferences. |
| `educational-html-prep` | The teaching-page craft and CSS kit. Rule sets by page type are in `references/`. | Field-proven in the learning workspace. |
| `iterative-lesson-refinement` | Harden a lesson against isolated learner and expert personas. | Field-proven in the learning workspace. |
| `training-the-reader` | Cold-read loop with a defect catalog that grows, and a plain-prose gate script. | The catalog and the script. |
| `avoid-sycophantic-blowback` | Calibration before interpretation when reporting news. | Field-proven. Log cases generic about the person. |
| `cadquery-modeling` | CadQuery/OpenCASCADE recipes. | The recipes themselves. |
| `emoting-on-8x8` | Legible expressions on a 64-pixel LED matrix. | Hardware facts no model knows. |

**Merged 2026-11-16:** `review-court` and `paladin-review` into `nemesis-review`;
`capturing-judgment-as-data` into `look-driven-iteration`; `stretching-frontier-tokens` into
`pause-before-nuclear-fanout`. **Retired:** `sandwich-test` (its cold-reader audit lives on in
`nemesis-review`) and `versioning`. Details in `retired/README.md`.

## Lessons that apply to any skill here

- **A SKILL.md does not self-improve, and current models already judge well whenever the facts
  are in context.** The failure a memory-type skill prevents is context LOSS across sessions and
  compaction, which a single-shot subagent test cannot reproduce. So the load-bearing value is
  the MEMORY + HOOK re-injection layer, not the judgment prose. Invest there.
- **Usage is measured, not assumed (audit of 2026-11-16, 32 sessions over 40 days).** Three
  skills carried nearly all measurable use; nine had zero loads. A skill whose description says
  "use proactively" and that never loads is paying its description in every session for nothing.
  Check with `python tools/skill_usage_scan.py` before defending or retiring a skill (it also
  counts reads, subagent prompts and hook blocks, which `skill_usage_report.py` cannot see).
- **A guard that fires constantly gets tuned out.** The deletion tripwire blocked 43 commands in
  40 days, 14 of them text that only mentioned a delete, and its protocol was completed once.
  Watch a guard's block count, not only its test suite.

## Measures for the next audit

- Skill descriptions at startup: 10.6k characters before the 2026-11-16 audit, 4.0k after.
- Assumption-debt repeat share over the newest 30 episodes (18 of 30 at the 2026-11-05 revision),
  and the share of the newest 30 with a Class line (13 of 30 on 2026-11-16).
- Deletion-tripwire blocks per 40 days (43 before the scratch-root change).
