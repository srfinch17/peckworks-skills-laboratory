#!/usr/bin/env python3
"""Deletion tripwire — PreToolUse hook for Claude Code.

Blocks destructive shell commands until the enumerate -> confirm -> ledger -> approve
protocol has been followed. Born from a public field disaster (a `Windows.old` cleanup
that followed junctions into live Documents/Pictures) and a local miniature (a "clean up
junk" pass that deleted a skill's only test evidence).

Contract: stdin JSON {tool_name, tool_input:{command}}; exit 0 allows, exit 2 + stderr
blocks (the stderr message is fed back to the model). Ledger dir as argv[1], default
~/.claude/deletion-ledger. Any further arguments are extra SCRATCH ROOTS; the system temp
folder is always one.

Two narrow ways through, added 2026-11-16 after a 40-day audit (43 blocks; 29 were real
deletes of throwaway folders under temp, 14 were text that only mentioned a delete, and the
protocol was completed once):

  1. A scratch delete: the command BEGINS with one plain recursive delete whose targets are
     full literal paths strictly inside a scratch root. The hook walks each target itself and
     lets the command through only when it finds no symlink and no junction.
  2. A pure file write: the whole command is one `cat > file <<'TAG'` heredoc and nothing else.

Both are matched as a WHOLE SHAPE, not parsed. The first version of this change tried to parse
shell text (variables, cd, wildcards, quoting, "inert" Python strings) and an attack review
found seventeen ways to make it allow a harmful delete. Shell text cannot be parsed safely by
a regex; a fixed shape can be checked. Anything outside the two shapes gets the normal block.
"""
import json
import os
import re
import stat
import sys
import tempfile
import time

APPROVAL_RE = re.compile(r"tripwire-approved:([A-Za-z0-9_\-]+)")
LEDGER_MAX_AGE_SECONDS = 15 * 60
# ponytail: tiny allowlist on purpose; expand deliberately, never generically
EPHEMERAL_TARGETS = ("node_modules", "__pycache__")

# One combined list applied to every shell: over-blocking across shells is harmless,
# under-blocking is the disaster. Each entry: (compiled regex, short reason).
# ponytail: pattern-based with named ceilings (see SKILL.md); grows with incidents.
def _then(word, flag, separators):
    """A test for "a command WORD, and later in the same statement, a FLAG".

    Written as two linear searches per statement, not one regex with a scan in the middle. The
    one-regex form (`rm\\s[^;&|]*?-r`) rescanned the rest of the command from every `rm`, so a
    command padded with thousands of "rm " took seconds (4 s at 24 KB), and a hook that times out
    may let the command through. Found by the 2026-11-16 attack review. Taking the FIRST word in
    a statement loses nothing: any flag after a later word is also after the first one.
    """
    word, flag, separators = re.compile(word), re.compile(flag), re.compile(separators)

    def test(command):
        for statement in separators.split(command):
            m = word.search(statement)
            if m and flag.search(statement, max(m.end() - 1, 0)):
                return True
        return False
    return test


def _has(pattern):
    regex = re.compile(pattern)
    return lambda command: bool(regex.search(command))


BASH_SEP, PS_SEP = r"[;&|]", r"[;|]"
PATTERNS = [
    # the flag must be a whitespace-preceded TOKEN, or a hyphenated filename ("my-report.txt",
    # "deletion-tripwire/") false-matches as a flag
    (_then(r"(?<![\w/-])rm\s", r"(?<=\s)(-\w*[rR]\w*|--recursive)\b", BASH_SEP), "recursive rm"),
    # `-Recurse:$false` is an explicit NOT recursive
    (_then(r"(?i)\b(remove-item|ri|rmdir|rd|del|erase)\b", r"(?i)\s-r(e\w*)?\b(?!:\s*\$false)", PS_SEP),
     "Remove-Item -Recurse"),
    (_then(r"(?i)\b(rd|rmdir|del)\b", r"(?i)\s/s\b", PS_SEP), "cmd-style /s delete"),
    (_then(r"(?i)\brobocopy\b", r"(?i)\s/(mir|purge)\b", PS_SEP), "robocopy /MIR|/PURGE (deletes at destination)"),
    (_then(r"\bgit\s+clean\b", r"-\w*[fdxX]", BASH_SEP), "git clean"),
    (_has(r"\bgit\s+reset\s+--hard"), "git reset --hard"),
    (_then(r"\bfind\b", r"(\s-delete\b|\s-exec\s+rm\b)", BASH_SEP), "find -delete/-exec rm"),
    (_has(r"shutil\.rmtree"), "shutil.rmtree"),
    (_then(r"\bdd\b", r"\bof=/dev/", BASH_SEP), "dd onto a device"),
    (_has(r"\bmkfs(\.\w+)?\b"), "mkfs"),
    (_has(r"(?i)\b(format-volume\b|format\s+[a-z]:)"), "format a volume"),
]

# `rm -Recurse` in PowerShell is Remove-Item; the rm pattern above catches -R via -\w*[rR].
# The Remove-Item pattern deliberately skips bare `rm` (bash rm is handled by the first
# pattern; PS `rm -r`+ abbreviations reach Remove-Item via alias and match pattern 1 or 2).


def _matched(command):
    for test, reason in PATTERNS:
        if test(command):
            return reason
    return None


def _is_single_ephemeral_target(command):
    """Allow `rm -rf node_modules`-shaped commands: one simple statement, plain flags only, one
    target, and that target's last path component is on the ephemeral allowlist."""
    # nothing that can chain, substitute, redirect or start a second line: `rm -rf $(...)/node_modules`
    # ran the substitution first and still ended in an allowlisted name (2026-11-16 attack review)
    if re.search(r"[;&|\n\r<>`$(){}\"']", command):
        return False
    tokens = command.split()
    # only a plain delete can be shortened: `find -delete -name node_modules` passed every other
    # test here and deletes the whole current folder (third attack round; the hole dated from July)
    if not tokens or tokens[0].lower() not in ("rm", "remove-item", "ri", "rmdir", "rd", "del", "erase"):
        return False
    targets = []
    for t in tokens[1:]:
        if t.startswith("-"):
            # a flag that carries a value (`-Path:C:\Users\me\*`, `--x=y`) can smuggle the real
            # target past the one-target count; found by the 2026-11-16 attack review
            if not re.fullmatch(r"-{1,2}[A-Za-z]+", t) or t.lower() in ("-exclude", "-include", "-filter"):
                return False
        else:
            targets.append(t)
    if len(targets) != 1 or not re.fullmatch(r"[A-Za-z0-9_.\-/\\:~]+", targets[0]):
        return False
    last = re.split(r"[\\/]", targets[0].rstrip("\\/"))[-1]
    return last in EPHEMERAL_TARGETS


# ---------------------------------------------------------------------------------------
# Way through 1: a scratch delete, matched as a whole shape at the very start of the command.
#
# Why each restriction exists (every one closes a hole an attack review demonstrated):
#   - The delete is the ENTIRE command, on one line. Nothing runs before it, after it, or beside
#     it, so what the hook walks is what the delete meets. (Round two: a pipe, or a PowerShell
#     pipeline argument, could create a junction inside the target after the walk.)
#   - Full literal paths only: no variables, no relative paths, no wildcards, no `..`, no
#     backslash escapes in bash. So the hook and the shell cannot disagree about the target.
#   - A fixed alphabet for every path part: letters, digits, `_ - .` and inner spaces.
# ---------------------------------------------------------------------------------------
PART = r"[A-Za-z0-9_](?:[A-Za-z0-9_.\-]*[A-Za-z0-9_\-])?"                 # no leading dot, no trailing dot
PART_SP = r"[A-Za-z0-9_](?:[A-Za-z0-9_.\- ]*[A-Za-z0-9_\-])?"             # same, inner spaces allowed (quoted only)
BASH_PATH = r"(?:[A-Za-z]:)?(?:/%s)+/?" % PART
BASH_PATH_SP = r"(?:[A-Za-z]:)?(?:/%s)+/?" % PART_SP
WIN_PATH = r"[A-Za-z]:(?:[\\/]%s)+[\\/]?" % PART
WIN_PATH_SP = r"[A-Za-z]:(?:[\\/]%s)+[\\/]?" % PART_SP
BASH_TARGET = r"(?:\"%s\"|%s)" % (BASH_PATH_SP, BASH_PATH)
WIN_TARGET = r"(?:\"%s\"|'%s'|%s)" % (WIN_PATH_SP, WIN_PATH_SP, WIN_PATH)
BASH_DELETE = re.compile(
    r"[ \t]*rm(?:[ \t]+-{1,2}[A-Za-z][A-Za-z\-]*)+(?:[ \t]+--)?((?:[ \t]+%s)+)(?:[ \t]+2>[ \t]*/dev/null)?[ \t]*\n?"
    % BASH_TARGET)
PS_FLAG = (r"(?:-Recurse|-Force|-Verbose|-Confirm:\$false|-Path|-LiteralPath|"
           r"-(?:ErrorAction|ea)[ \t]+(?:SilentlyContinue|Ignore|Stop|0))")
PS_DELETE = re.compile(
    r"(?i)[ \t]*(?:Remove-Item|rm|ri|rmdir|rd|del|erase)((?:[ \t]+(?:%s|%s))+)[ \t]*\n?" % (PS_FLAG, WIN_TARGET))
WALK_MAX_ENTRIES = 100_000
WALK_MAX_SECONDS = 2.0
LINK_TAGS = (0xA0000003, 0xA000000C)   # junction, symlink. Cloud-sync placeholders carry other tags.


def _is_link(path):
    try:
        st = os.lstat(path)
    except OSError:
        return False
    return stat.S_ISLNK(st.st_mode) or getattr(st, "st_reparse_tag", 0) in LINK_TAGS


def _first_link(target):
    """The first link at or under target, "" when there is none, None when the walk ran out of budget."""
    if _is_link(target):
        return target
    if not os.path.isdir(target):
        return ""
    deadline = time.monotonic() + WALK_MAX_SECONDS
    seen = 0
    stack = [target]
    while stack:
        try:
            entries = list(os.scandir(stack.pop()))
        except OSError:
            return None
        for entry in entries:
            seen += 1
            if seen > WALK_MAX_ENTRIES or time.monotonic() > deadline:
                return None
            if entry.is_symlink() or _is_link(entry.path):
                return entry.path
            if entry.is_dir(follow_symlinks=False):
                stack.append(entry.path)
    return ""


def _absolute(token, tool_name):
    """A normalised absolute path for a literal target, or None."""
    if os.name == "nt":
        if tool_name != "PowerShell":                        # Git Bash spellings; pwsh reads /c/x as C:\c\x
            m = re.match(r"^/([A-Za-z])(/.*)?$", token)
            if m:
                token = m.group(1).upper() + ":" + (m.group(2) or "/")
            # `/tmp/x` is NOT mapped: where Git Bash puts /tmp depends on that machine's fstab
        if not re.match(r"^[A-Za-z]:[\\/]", token):
            return None
    elif not token.startswith("/"):
        return None
    return os.path.normpath(token)


def _inside(path, roots):
    """True when path sits strictly inside one of the roots (the root itself does not count)."""
    real = os.path.normcase(os.path.realpath(path))
    for root in roots:
        base = os.path.normcase(os.path.realpath(root))
        try:
            if real != base and os.path.commonpath([real, base]) == base:
                return True
        except ValueError:      # different drives
            pass
    return False


def _scratch_targets(tool_name, command, roots):
    """The delete's targets when the ENTIRE command is the one allowed shape and every target is
    inside a scratch root. None means "cannot vouch": the normal block applies."""
    if tool_name == "PowerShell":
        m = PS_DELETE.fullmatch(command)
        found = re.findall(WIN_TARGET, m.group(1)) if m else []
    else:
        m = BASH_DELETE.fullmatch(command)
        found = re.findall(BASH_TARGET, m.group(1)) if m else []
    if not m or not found:
        return None
    targets = []
    for token in found:
        path = _absolute(token.strip("\"'"), tool_name)
        if path is None or not _inside(path, roots):
            return None
        targets.append(path)
    return targets


# ---------------------------------------------------------------------------------------
# Way through 2: a pure file write. The WHOLE command is one cat heredoc with a QUOTED tag (so
# the shell expands nothing in the body), optionally after `cd <plain folder> &&`. Nothing may
# follow the closing tag, so no text in the body can run in this command. Ceiling, unchanged:
# a script written to disk and run LATER is never seen (the same is true of any file editor).
# ---------------------------------------------------------------------------------------
# No backslash anywhere in the header: in bash `foo\<<'T'` is a redirect, not a heredoc; a
# backslash at the end of the line joins the next line onto it; and `\"` does not close a quote.
# All three made body text run (attack review, round two). The header is one line: [ \t] only.
PLAIN = r"(?:\"[A-Za-z0-9_./:~ \-]+\"|[A-Za-z0-9_./:~\-]+)"
FILE_WRITE = re.compile(
    r"[ \t]*(?:cd[ \t]+%s[ \t]*&&[ \t]*)?cat[ \t]*"
    r"(?:>>?[ \t]*%s[ \t]*<<-?[ \t]*'([A-Za-z_]\w*)'|<<-?[ \t]*'([A-Za-z_]\w*)'[ \t]*>>?[ \t]*%s)[ \t]*\n"
    r"(.*\n)?(?:\1|\2)\n?[ \t\n]*" % (PLAIN, PLAIN, PLAIN), re.S)


def _is_pure_file_write(command):
    m = FILE_WRITE.fullmatch(command)
    if not m:
        return False
    tag = m.group(1) or m.group(2)
    # the FIRST line equal to the tag ends the heredoc; it must be the last line of the command
    return all(line.strip() != tag for line in (m.group(3) or "").split("\n"))


def _protocol_message(reason, ledger_dir, scratch_roots=()):
    suggested_id = time.strftime("%Y%m%d-%H%M%S") + "-describe-target"
    hint = ""
    if scratch_roots:
        hint = ("\nTHROWAWAY FOLDER? Under a scratch root (%s) no protocol is needed, if the delete is a command "
                "ON ITS OWN (one line, nothing before or after it) and names each folder by its full literal "
                "path: no variables, no relative paths, no wildcards. Example, as the whole command: "
                "`Remove-Item -Recurse -Force C:\\Temp\\x` (PowerShell) or `rm -rf /c/Temp/x` (Bash). The hook "
                "then checks the folder for links itself. Run the rest of your work as the next command."
                % "; ".join(scratch_roots))
    return (
        f"TRIPWIRE: destructive command blocked ({reason}). A deletion's blast radius is "
        "everything REACHABLE from the target, not the folder named. Protocol before this may run:\n"
        "1. ENUMERATE, don't predict: dry-run the reachable set (count, total size, sample paths) "
        "and hunt links/junctions resolving OUTSIDE the target "
        "(PowerShell: Get-ChildItem <target> -Recurse -Force -Attributes ReparsePoint; "
        "bash: find <target> -type l). Anything escaping the target is a hard STOP to report.\n"
        "   NOTE: in Dropbox/OneDrive/iCloud folders the ReparsePoint bit false-positives on nearly "
        "every synced file. A REAL link populates LinkType AND Target; a cloud placeholder leaves "
        "both empty. Filter with: ... | Where-Object { $_.LinkType }  before calling it an escape.\n"
        "2. CONFIRM: show the user the manifest (and anything outside-target); get an explicit yes. "
        "If the user never asked for a deletion, stop and surface instead of proceeding.\n"
        f"3. LEDGER: write {os.path.join(ledger_dir, suggested_id + '.md')} BEFORE deleting - "
        "the user's verbatim ask, the command, the manifest summary, the confirmation.\n"
        f"4. RERUN the same command with trailing comment: # tripwire-approved:{suggested_id}\n"
        "Prefer recoverable deletion (Recycle Bin / move-aside) over permanent when practical."
        + hint
    )


def decide(tool_name, command, ledger_dir, now=None, scratch_roots=()):
    """Return ("allow"|"block", reason)."""
    reason = _matched(command)
    if reason is None:
        return ("allow", "no destructive pattern")
    if _is_pure_file_write(command):
        return ("allow", "pure file write")
    if _is_single_ephemeral_target(command):
        return ("allow", "single ephemeral target")
    if scratch_roots:
        targets = _scratch_targets(tool_name, command, scratch_roots)
        if targets is not None:
            for target in targets:
                link = _first_link(target) if os.path.lexists(target) else ""
                if link:
                    return ("block", f"TRIPWIRE: scratch delete blocked. {target} holds a link at {link}; a "
                                     "recursive delete can follow a link out of the folder it was aimed at. "
                                     "Report this to the user and do not work around it.")
                if link is None:
                    break                          # too big to enumerate in time: fall through to the protocol
            else:
                return ("allow", "scratch target, enumerated, no links")
    token = APPROVAL_RE.search(command)
    if token:
        entry = os.path.join(ledger_dir, token.group(1) + ".md")
        if not os.path.isfile(entry):
            return ("block", f"TRIPWIRE: approval token given but no ledger entry at {entry}. "
                             "Write the ledger entry first (step 3 of the protocol), then rerun.")
        age = (now or time.time()) - os.path.getmtime(entry)
        if age > LEDGER_MAX_AGE_SECONDS:
            return ("block", f"TRIPWIRE: ledger entry {entry} is stale ({int(age // 60)} min old; "
                             "limit 15). Re-verify the manifest with the user, refresh the entry, rerun.")
        return ("allow", "approved via ledger")
    return ("block", _protocol_message(reason, ledger_dir, scratch_roots))


def main():
    ledger_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.expanduser("~"), ".claude", "deletion-ledger")
    roots = [tempfile.gettempdir()] + sys.argv[2:]
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)  # unparseable input: never brick the harness on a guard bug
    command = (data.get("tool_input") or {}).get("command", "")
    if not command:
        sys.exit(0)
    try:
        verdict, reason = decide(data.get("tool_name", ""), command, ledger_dir, scratch_roots=roots)
    except Exception:
        # a bug in a way-through must never widen what gets through: fall back to the strict rule
        verdict, reason = ("block", _protocol_message(_matched(command) or "unreadable command", ledger_dir))
    if verdict == "block":
        print(reason, file=sys.stderr)
        sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    main()
