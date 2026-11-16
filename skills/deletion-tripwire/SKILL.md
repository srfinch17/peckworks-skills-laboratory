---
name: deletion-tripwire
description: >-
  Use when a TRIPWIRE block message appears after a shell command, before any bulk deletion or
  cleanup the user asks for ("clean up", "remove junk", "wipe this folder"), or when wiring the
  deletion guard on a new machine.
---

# Deletion Tripwire

## Overview

A **mechanical** guard, not a persona: a PreToolUse hook that intercepts destructive shell
commands and refuses to run them until the enumerate → confirm → ledger → approve protocol has
been followed. It exists because the catastrophic-deletion class strikes during casual,
un-reviewed operations, when no review panel is in session — so the guard must fire EVERY time,
without anyone remembering to ask.

The two lessons it enforces, burned in by a public field disaster (an agent cleaned up
`Windows.old` after answering "safe" when asked directly; leftover junctions inside it pointed at
the user's LIVE Documents/Pictures; the deletion followed the links and emptied the real folders):

1. **The blast radius of a deletion is everything REACHABLE from the target** — links and
   junctions included — not the folder that was named.
2. **"Is it safe?" answered by prediction is the weapon.** Safety requires enumeration (a dry
   run that lists what will actually be touched), never reasoning about what should be there.

This is the deletion-direction sibling of the push/publish/send boundary: two irreversible
directions, leaving the machine (can't recall) and leaving existence (can't recover).

## The protocol (what the block message demands)

1. **ENUMERATE, don't predict.** Dry-run the reachable set: count, total size, sample paths.
   Hunt links/junctions resolving OUTSIDE the target
   (PowerShell: `Get-ChildItem <target> -Recurse -Force -Attributes ReparsePoint`;
   bash: `find <target> -type l`). Anything escaping the target is a hard stop to report.

   ⚠️ **The `-Attributes ReparsePoint` check FALSE-POSITIVES on cloud-sync folders.** Dropbox,
   OneDrive and iCloud mark synced/placeholder files with the reparse-point bit, so inside those
   folders *nearly every file* trips this test. Observed 2026-07-27 in a Dropbox workspace:
   **25 of 36 files flagged, including plain `CLAUDE.md`** — taken literally, the hard stop would
   block every deletion forever, which trains people to ignore the guard.

   **Disambiguate before treating it as an escape: a real link populates `LinkType` AND `Target`;
   a cloud-sync placeholder leaves both EMPTY.**
   ```powershell
   Get-ChildItem <target> -Recurse -Force -Attributes ReparsePoint |
     Where-Object { $_.LinkType } |          # genuine symlink/junction only
     Select-Object FullName, LinkType, Target
   ```
   Only entries surviving that filter are real escapes and a genuine hard stop. On bash,
   `find <target> -type l` does not have this problem.
2. **CONFIRM.** Show the user the manifest and anything outside-target; get an explicit yes.
   If the user never asked for a deletion, stop and surface instead of proceeding.
3. **LEDGER.** Write `<ledger>/<id>.md` BEFORE deleting: the user's verbatim ask, the command,
   the manifest summary, the confirmation. Evidence of what died, every time — experiment
   artifacts and receipts have been destroyed by innocent "clean up junk" passes before.
4. **RERUN** the same command with trailing comment `# tripwire-approved:<id>`. The hook allows
   it only while the ledger entry is fresh (15 minutes).

Prefer recoverable deletion (Recycle Bin / move-aside) over permanent when practical.

## Setup (per machine, like the assumption-debt hooks)

`install.sh` symlinks this skill but deliberately does not touch `settings.json`. Wire the hook
manually as a PreToolUse entry matching `Bash|PowerShell`:

```json
"PreToolUse": [{
  "matcher": "Bash|PowerShell",
  "hooks": [{ "type": "command",
    "command": "python \"<repo>/skills/deletion-tripwire/hooks/guard_destructive.py\" \"<ledger-dir>\"" }]
}]
```

Ledger default: `~/.claude/deletion-ledger/`. Self-check: `python hooks/test_guard.py`.

Any arguments after the ledger folder are extra **scratch folders** (for example a `C:\Temp`
you use for throwaway builds). The system temp folder is always one.

## Scratch folders: the hook enumerates for you (added 2026-11-16)

A 40-day audit counted 43 blocks. 29 were real deletes of throwaway render and build folders
under temp, and the full protocol was completed once: agents picked a new folder name and moved
on, leaving the junk behind. A guard used that way protects nothing and trains the workaround.

So for a recursive delete (or a `robocopy /MIR` destination) whose EVERY target resolves strictly
inside a scratch folder, the hook does the enumeration itself: it walks each target, and lets the
command through only when it finds no symlink and no junction. A link inside the target is still
a hard block, named in the message. Safety still comes from enumeration, never from prediction.

The hook refuses to vouch, and falls back to the normal block, whenever it cannot be certain what
the command will touch: a variable it cannot resolve to a literal, a loop, a pipe feeding targets
in, `$(...)`, bash brace expansion, a `cd` into a folder that does not exist, a wildcard directly
under a scratch folder, or a target that is the scratch folder itself. Deletes anywhere else,
`git clean`, `git reset --hard`, `find -delete` and the rest still need the full protocol.

## What it blocks / what it lets through

| Blocked (any shell) | Allowed |
|---|---|
| `rm` with `-r`/`--recursive` (any flag combo) | single-file `rm` / `Remove-Item` |
| `Remove-Item -Recurse` (+ aliases/abbreviations) | non-delete commands with `-r` flags (`grep -r`) |
| `rd|rmdir|del /s` | `rm -rf node_modules` / `__pycache__` (single simple target) |
| `robocopy /MIR|/PURGE` | approved rerun with fresh ledger entry |
| `git clean -f*`, `git reset --hard` | a recursive delete wholly inside a scratch folder, after the hook's own link walk |
| `find -delete` / `find -exec rm`, `shutil.rmtree` | `-Recurse:$false`; delete words inside text that is only written (see below) |
| `dd of=/dev/*`, `mkfs`, `format X:` | |

## Common Mistakes

- **Self-serving the approval token without doing the protocol.** The token is not a bypass;
  writing the ledger entry REQUIRES the enumeration and the user's confirmation to already
  exist. Skipping to step 4 defeats the guard and re-arms the exact disaster it prevents.
- **Predicting instead of enumerating.** "That folder only contains X" is the sentence that
  destroyed a stranger's family photos. Run the dry-run; read the real list.
- **Growing the ephemeral allowlist casually.** Every generic name added (`build`, `dist`,
  `temp`) widens the silent path. Expand only deliberately, for names that are unambiguous.
- **Treating a quiet tripwire as a broken one.** It is pattern-based and stays silent on normal
  work by design (a guard that fires constantly gets tuned out). Known ceilings are named in
  the design spec; grow the pattern list with incidents, not speculation.
- **Two kinds of written text are set aside, and only these two (2026-11-16; a third of all
  blocks in the audit were text that merely mentioned a delete).** (1) The body of a heredoc read
  by `cat` or `tee` into a file that the same command never mentions again. Written and then run
  in one command stays live. (2) Python source (`python - <<EOF` or `python -c "..."`) that cannot
  shell out: its own tree-delete calls still count, shell words inside its strings do not. The
  ceiling is unchanged: a script written to disk and run LATER is never seen.
- **Weakening the matcher because prose tripped it.** The guard cannot tell running a
  destructive command from *talking about one* — a commit message or echo that mentions the
  patterns gets blocked (observed twice on day one, on this very skill's own commit messages).
  That over-blocking is deliberate: quote-stripping would open a `bash -c "<destructive>"`
  bypass. The durable workaround is to keep such prose OUT of the shell string — write commit
  messages to a file and use `git commit -F <file>`, print docs from files instead of echoes.

## Provenance

Born 2026-07-19, test-first (RED: 35-check assert suite watched failing on the missing module;
GREEN: all pass, including the end-to-end stdin/exit-code hook contract). Motivating cases:
(1) public r/ClaudeCode data-loss incident, 2026-07 — `Windows.old` cleanup followed junctions
into live Documents/Pictures after the agent answered "safe" from prediction; (2) same-day local
miniature in this lab — a routine "clean up any junk" pass deleted the artifacts that were a
skill's only test evidence ([[paladin-review-works]]). Design spec:
`docs/specs/2026-07-19-deletion-tripwire-design.md`. Field wins to be appended per the
Provenance win rule.
