# Retired and merged skills

Nothing in this folder is installed: `install.sh` links only `skills/*`. A retired skill is kept
whole so it can be read, or moved back into `skills/` to revive it. A merged skill has no folder
here, because its text moved into the skill that absorbed it (git history follows the move).

Decided in the audit of 2026-11-16, from 40 days of session transcripts (32 sessions) plus each
skill's own dated field cases.

| Skill | What happened | Why | Where the content is now |
|---|---|---|---|
| `sandwich-test` | Retired | No loads in 40 days and one dated case, its birth day. Current models state their reading of an unclear request and stop before a destructive one without it. | Whole skill: `retired/sandwich-test/`. Its cold-reader audit stays live as `skills/nemesis-review/references/cold-reader.md`. |
| `versioning` | Retired | No loads in 40 days. The pattern is general knowledge for current models; the worked example belongs to the repos it describes. | `retired/versioning/` |
| `review-court` | Merged into `nemesis-review` | No loads in 40 days and never asked for by name. Since 2026-07-21 its default panel was already "nemesis plus one". | Checklist in `skills/nemesis-review/SKILL.md`; long form in `references/court.md`; cases in `FIELD-NOTES.md`. |
| `paladin-review` | Merged into `nemesis-review` | No loads in 40 days and never asked for by name. | Summary in `skills/nemesis-review/SKILL.md`; charter in `references/paladin.md`; cases in `FIELD-NOTES.md`. |
| `capturing-judgment-as-data` | Merged into `look-driven-iteration` | No loads in 40 days. Its own text called the two skills halves of one loop, and only the other half ever loaded. | Four laws in `skills/look-driven-iteration/SKILL.md`; full text in `references/judgment-record.md`. |
| `stretching-frontier-tokens` | Merged into `pause-before-nuclear-fanout` | No loads in 40 days. Both skills carried the same token-spending policy. | Ladder in `skills/pause-before-nuclear-fanout/SKILL.md`; full text in `references/model-tiers.md`. |

Limits of that evidence: one machine, 40 days, 20 of the 32 sessions in a single project, and no
with/without test was run on the current models. To revive a skill, move its folder back under
`skills/` and run `bash install.sh`.
