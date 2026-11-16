# peckworks-skills-laboratory

A workshop where **skills for LLM agents are engineered, not just written**: developed
test-first against baseline agent behavior, hardened by adversarial review, deployed into
the live runtime by symlink, and required to earn their keep with a logged field-win record.

Every skill here is installed in the maintainer's Claude Code setup, and its use is measured. Nothing
ships on vibes: a skill exists because an agent was first observed failing without it.

## Quick start

```bash
git clone <this-repo>
cd peckworks-skills-laboratory
bash install.sh        # links every skills/* into ~/.claude/skills (idempotent)
```

Skills load at session start, so open a new Claude Code session to pick them up. Because
they are symlinks (directory junctions on Windows without Developer Mode; same effect),
editing a skill in the repo updates the installed copy: one source of
truth, no drift. The skills are also portable to any runtime that reads the
[agentskills.io](https://agentskills.io) `SKILL.md` format: copying a skill folder into
that runtime's skills directory is enough.

Three skills are hook-powered (`managing-assumption-debt`, `deletion-tripwire`,
`pause-before-nuclear-fanout`); `CLAUDE.md` lists the `settings.json` wiring each needs.

## The discipline

- **TDD for skills.** RED: run the scenario without the skill and record the exact failure
  and the rationalizations the agent uses. GREEN: write the minimal skill that fixes those
  specific failures. REFACTOR: close the loopholes the agent finds next. The full process
  is in [CONTRIBUTING.md](CONTRIBUTING.md).
- **Adversarial hardening.** Drafts get reviewed by isolated skeptic subagents, including a
  motivated-but-honest adversary (see `nemesis-review`, which is itself a skill here).
- **Provenance, or it didn't happen.** Each skill carries a **dated field record**: the baseline
  failure it was born from, plus dated wins appended whenever it catches something real. Discipline
  and lens skills keep it under a `## Provenance` heading; the ones that accrete lessons run-by-run
  keep it as dated `## Field validation` / `## Rules added <date>` sections instead, because a
  chronological log reads better in place than a single appendix. What is non-negotiable is the
  *date and the specific failure*, not the heading. Pure technical-recipe skills (`cadquery-modeling`)
  are the exception: their evidence is the recipe, which either builds the part or doesn't.
  A skill that fires often but logs no wins is a retirement candidate.
  `tools/skill_usage_report.py` sweeps the local Claude Code transcripts to report fire-rates and
  flag never-invoked skills.
- **Two-tier privacy: engine vs. fuel.** This repo holds the shareable *engine* of each
  skill; the maintainer's personal context (logbooks, run logs, reader profiles, identity)
  is the *fuel*, and it stays out of git. The mechanism is structural, not disciplinary:
  only `*.template.md` schemas are tracked, the real files are gitignored, and the skills
  read the untracked local copies. A skill that needs personal state says "if one exists,
  consult it" and works without it.

## The skills

Fourteen are installed. Each `SKILL.md` holds the rules; the dated cases that produced them are in
the `FIELD-NOTES.md` beside it, and heavy reference is under `references/`.

| Skill | What it does | Born from |
|---|---|---|
| `nemesis-review` | Adversarial review by a motivated-but-unassailable expert: hostile enough to dig, honesty-gated so findings stay defensible, with a mandatory concession section. Also carries the court checklist (how to run a panel without dropping steps), the paladin lens (a reviewer on the author's side) and the cold-reader audit of instructions | A design plan whose polite reviews kept passing while real defects sat in it |
| `look-driven-iteration` | The cheap-render, grounded-feedback, measure-then-fix loop for work judged by eye. Review and tests gate *shipping*, not *exploring*. Also carries the judgment record: how a person's taste verdicts become reproducible data | Expensive verification burned on a look nobody had approved yet |
| `guarding-silent-failures` | Operations that fail while returning valid-looking output, and the checks meant to catch them, including the rule that a clean probe result is only evidence if the probe was first shown to fail | One day of CAD work that hit six silent failures |
| `managing-assumption-debt` | Catches high-leverage unstated assumptions between a human and an agent before they compound; ships SessionStart/PreCompact hooks that re-inject the standing layer and count recurring classes | Real assumption-debt episodes mined from months of sessions |
| `deletion-tripwire` | A mechanical PreToolUse hook that blocks destructive commands until enumerate, confirm, ledger, approve. Blast radius is everything *reachable*; safety comes from enumeration, never prediction | A public data-loss incident and a local miniature of it |
| `pause-before-nuclear-fanout` | Prices any multi-agent launch and asks before spending (a hook refuses a Workflow with no typed estimate), runs a crux-and-advocates protocol inline with zero agents, and carries the model ladder: script it, cheapest capable model, frontier only for diagnosis and design | A 12M-token panel for a decision already made |
| `rehearsing-against-a-counterparty` | Runs the real message against N independent simulated counterparties built from documented behaviour, with your own replies governed by a written protocol | A one-shot negotiation |
| `feynman-explanation` | Explaining to someone working cold: map first, analogy before code, every symbol and acronym defined at first use, a per-learner mastered list so training wheels come off per item | A sharp learner who kept getting buried in jargon |
| `educational-html-prep` | The Feynman teaching-page craft: plain claim, analogy, inline-SVG diagram, defend-cold Q&A, plus a reusable CSS component kit and visual-verify workflow | About 30 study pages of accreted rules |
| `iterative-lesson-refinement` | Hardens a teaching artifact into "defend it live" form via isolated learner and expert personas and an escalating cold quiz | A clean-reading lesson that scored 10/10 on recall while hiding real holes |
| `training-the-reader` | A self-improving cold-read loop for teaching artifacts: a defect catalog every reader reads first and appends to, and a plain-prose gate script | The same reader stalls recurring page after page |
| `avoid-sycophantic-blowback` | Kills the hype-then-crash cycle when reporting news to a human: calibration before interpretation, a signal-strength taxonomy, mood counterweighting | A templated email amplified into a crash |
| `cadquery-modeling` | CadQuery/OpenCASCADE recipes: identify edges by what they *are* with an asserted count, because point-based selectors lie | `fillet()` dying with no usable error |
| `emoting-on-8x8` | Making expressions legible on a 64-pixel LED matrix at low brightness: silhouette test, brightness-band color math, motion carries meaning | An LED matrix that kept rendering mud |

Six earlier skills were merged or retired in an audit on 2026-11-16, on measured use: see
[`retired/README.md`](retired/README.md) for what went where and why.

A note on flavor: these are **live production copies, not genericized forks.** Some skills
reference the maintainer's own workspace (a study-page dashboard, specific repos, a private
reader profile) because that specificity is what makes them work daily. Treat those parts
as a worked example of the pattern and swap in your own equivalents; the mechanisms
(the personas, the gates, the checklists, the rationalization tables) are the portable part.

## What is a skill?

A folder containing a `SKILL.md` (plus any supporting files). The YAML frontmatter has two
required fields:

- `name`: letters, numbers, and hyphens only
- `description`: third person, starts with "Use when...", describes *when to use the skill*
  (the triggering conditions), **not** what it does step by step

The description is the only thing an agent reads when deciding whether to load a skill, so
it must be rich with concrete triggers, symptoms, and keywords. It must *not* summarize the
workflow: if it does, agents follow the summary and skip the skill body.

## Repository layout

```
peckworks-skills-laboratory/
  README.md
  CONTRIBUTING.md          # conventions + the TDD-for-skills workflow + the win-logging rule
  LICENSE                  # MIT
  install.sh               # idempotent: links every skills/* into ~/.claude/skills
  skills/
    <skill-name>/
      SKILL.md             # required: the rules, kept small because it loads on every call
      FIELD-NOTES.md       # optional: dated cases and the win log; never loads on its own
      <supporting files>   # optional: hooks, CSS kits, references, *.template.md schemas
  retired/                 # skills no longer installed, and a README saying where each went
  tools/
    skill_usage_report.py  # transcript sweep: per-skill fire-rate, last-used, never-invoked
  _template/
    SKILL.md               # copy this to start a new skill
  docs/specs/              # design specs (YYYY-MM-DD-<topic>-design.md)
```

## Contributing

Start from `_template/SKILL.md`, but read [CONTRIBUTING.md](CONTRIBUTING.md) first: the
iron law is *no skill without a failing test first*, and that applies to edits too.

## License

[MIT](LICENSE)
