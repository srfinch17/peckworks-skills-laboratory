<!-- The audit half of the retired sandwich-test skill (retired/sandwich-test), kept as a reviewer variant. -->
# The cold reader

An agent cannot honestly play the naive reader of instructions whose intent it already knows. So rebuild the
barrier of the peanut-butter-and-jelly game: a reader who has ONLY the written words, and follows them exactly.
## The misread taxonomy

| Class | PB&J anchor | Real-world example | Tell |
|---|---|---|---|
| **Wrong means** | spreads peanut butter with fingers | "update the version everywhere" -> sed across the repo, including changelog history | instruction names the *outcome*, not the *method* |
| **Wrong object/scope** | stabs the bag to get bread out | "clean up the old files" -> which files count as old? | ambiguous referent or quantifier ("the", "old", "everywhere", "any") |
| **Literal-vs-intended** | puts the *jar* on the bread | "make the tests pass" -> weakens the assertions | idiomatic phrasing with a technically-valid literal reading |
| **Missing done-criteria** | when is the sandwich finished? | "fix the login bug" -> fixed for which case, verified how? | no stated way to know the task succeeded |
| **Scope-creep reading** | butters *all* the bread | "tidy this file" -> 500-line reformat drowning the real change | the instruction bounds the *action* but not the *extent* |

## Audit protocol ("sandwich-test this")

For a WRITTEN instruction artifact the author's intent is already in context, so you cannot
honestly play the naive reader yourself - any fact in your context is attended to. Rebuild
the game's barrier mechanically:

1. **Dispatch 1-2 isolated subagents on a cheap literal model (haiku)** with ONLY the
   artifact text - no repo context, no conversation history, no statement of intent. Use
   this contract verbatim:

   > You are behind a barrier. You have ONLY the instructions below - no other context and
   > no assumptions about their intent. If any other context is visible to you (project
   > instructions, memory), you must not use it. Narrate, step by step, exactly what you
   > would do to execute them. Do not interpret charitably. Where an instruction has more
   > than one reading, take the most literal one and flag it: "AMBIGUOUS: I chose reading A;
   > reading B is also valid." For each instruction, also name the WORST technically-compliant
   > reading - the one a lazy or adversarial executor could defend as following the letter
   > (e.g. "make the tests pass" by weakening the tests) - and flag it: "WORST COMPLIANT
   > READING: ...". Do not improve the instructions. Do not skip steps. Your narration is
   > the deliverable.
   >
   > <instructions>
   > {artifact text}
   > </instructions>

2. **Diff the narration against actual intent.** Every divergence is a finding.
3. **Report shape:** instruction -> divergent reading -> consequence -> severity
   (funny / wasteful / destructive), classified against the taxonomy.
4. **Verify every finding before acting on it** - a literal reader over-reports; discard
   readings no real executor would take. Same orchestrator rule as nemesis-review.

Use one reader for a short artifact; add a second only when the artifact is long or a
misread would be destructive.
