#!/usr/bin/env python3
"""SessionStart hook for the managing-assumption-debt skill.

Deterministically re-injects the logbook's compact "Standing trust weights"
section into every session (defeating cross-session context loss), and on a
rate-limited cadence asks the assistant to remind the human that the system
exists and how it learns.

Generic + shareable: the logbook path is argv[1] (or the ASSUMPTION_DEBT_LOGBOOK
env var). No personal data lives in this file. It is a silent no-op if the
logbook is missing, so the hook can never break a session.

Wire it as a SessionStart hook, e.g.:
  python "<...>/inject_standing_layer.py" "<...>/assumption_debt_log.md"
"""
import os
import re
import sys
import json
import datetime
import glob

REMINDER_EVERY_DAYS = 7
MAIN_LINE_CAP = int(os.environ.get("ASSUMPTION_DEBT_MAIN_CAP", "200"))

EP_HEAD = re.compile(r"^###\s*EP-(\d+)\b", re.M)
DATE_LINE = re.compile(r"^- \*\*Date:\*\*(.*)$", re.M)
# First date on the Date line, plus an optional range tail ("2026-08-20/21",
# "2026-08-03 to 08-06", "2026-10-01 to 2026-10-02"). The logbook's stated
# convention: ordering is by event date, and a range episode sorts by its END date.
# The full-date tail was missing until 2026-10-05: a "YYYY-MM-DD to YYYY-MM-DD"
# episode sorted by its START date and raised a false newest-first warning.
DATE_TOKEN = re.compile(r"(\d{4}-\d{2}-\d{2})(?:\s*(?:/|\bto\b)\s*(\d{4}-\d{2}-\d{2}|\d{2}-\d{2}|\d{1,2})\b)?")


def episode_date(block: str):
    """Sort key for one episode: end date of the first range on its Date line.

    Anchored on the '- **Date:**' line, NOT the first ISO date in the block -
    meta-notes above it (e.g. a renumbering note) can carry later dates, and
    grabbing those produced false newest-first alarms on a correctly-sorted file.
    """
    dl = DATE_LINE.search(block)
    t = DATE_TOKEN.search(dl.group(1)) if dl else None
    if not t:
        return None
    base, tail = t.group(1), t.group(2)
    if not tail:
        return base
    if len(tail) == 10:
        return tail                     # full YYYY-MM-DD end date
    if "-" in tail:
        return base[:5] + tail          # YYYY- + MM-DD
    return base[:8] + tail.zfill(2)     # YYYY-MM- + DD


def audit(text: str, extra_ids=()):
    """Episode count, next free id, and any structural drift.

    The logbook once split into two independently-numbered append regions under a
    single "newest first" heading: ten ids collided and the most recent episode sat
    last in the file, so session-start reads of the top silently missed three weeks.
    Nothing was watching, so the drift read as fine. Publishing the next free id is
    what prevents a recurrence - the collisions happened because that number was not
    knowable at a glance from either end of an 900-line file.

    extra_ids: episode ids from archive files (older episodes moved out to keep the main
    logbook short). They count toward the next free id and the duplicate check, so an
    archived id is never reused; ordering is still checked on the main file only, where
    "newest at the top" is what a session reads.
    """
    heads = list(EP_HEAD.finditer(text))
    ids, dates = [], []
    for i, h in enumerate(heads):
        stop = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        ids.append(int(h.group(1)))
        dates.append(episode_date(text[h.end():min(stop, h.end() + 600)]))

    all_ids = ids + list(extra_ids)
    warns = []
    dup = sorted({n for n in all_ids if all_ids.count(n) > 1})
    if dup:
        warns.append("duplicate ids " + ", ".join(f"EP-{n:03d}" for n in dup))
    dated = [(n, d) for n, d in zip(ids, dates) if d]
    bad = next(((a, da, b, db) for (a, da), (b, db) in zip(dated, dated[1:]) if da < db), None)
    if bad:
        warns.append(
            "episodes are not newest-first (EP-%03d dated %s sits above newer EP-%03d "
            "dated %s), so a recent episode is buried mid-file" % bad
        )
    # Undated episodes are a known cosmetic gap in the early entries, not corruption.
    # Kept out of warns deliberately: a condition that fires every session forever is
    # how a guard trains you to ignore it.
    undated = sum(1 for d in dates if not d)
    return len(all_ids), (max(all_ids) + 1 if all_ids else 1), warns, undated


CLASS_LINE = re.compile(r"^- \*\*Class:\*\*\s*([a-z][a-z-]*)(.*)$", re.M)
EP_REF = re.compile(r"EP-\d{3}")
EPISODE_WORD_CAP = int(os.environ.get("ASSUMPTION_DEBT_EPISODE_WORDS", "150"))
DISTILL_EVERY = int(os.environ.get("ASSUMPTION_DEBT_DISTILL_EVERY", "10"))


def episodes(text: str):
    """(id, block) for every episode in text, newest id first."""
    heads = list(EP_HEAD.finditer(text))
    out = []
    for i, h in enumerate(heads):
        stop = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        out.append((int(h.group(1)), text[h.start():stop]))
    return sorted(out, key=lambda e: -e[0])


def class_tally(text: str, window: int = 30):
    """Per-class {n, recurs, latest} over the newest `window` episodes.

    Reads the `- **Class:** slug | **Recurs:** EP-xxx` line the schema added 2026-11-05.
    An episode without one counts as "unclassified". A data audit of 178 episodes found
    29 percent were admitted repeats while the injected layer had absorbed no new weight in
    36 episodes: the repeat classes were in the log and never in front of a session. This
    puts them there, counted, every session.
    """
    tally = {}
    for n, block in episodes(text)[:window]:
        m = CLASS_LINE.search(block)
        cls = m.group(1) if m else "unclassified"
        rec = bool(m and EP_REF.search(m.group(2)))
        t = tally.setdefault(cls, {"n": 0, "recurs": 0, "latest": n})
        t["n"] += 1
        t["recurs"] += int(rec)
        t["latest"] = max(t["latest"], n)
    return tally


def recurrence_summary(text: str, window: int = 30, top: int = 3) -> str:
    tally = class_tally(text, window)
    seen = sum(t["n"] for t in tally.values())
    repeats = sum(t["recurs"] for t in tally.values())
    ranked = sorted(tally.items(), key=lambda kv: (-kv[1]["n"], -kv[1]["latest"]))[:top]
    body = "; ".join(f"{c} {t['n']} ({t['recurs']} repeats, latest EP-{t['latest']:03d})" for c, t in ranked)
    return (f"Recurring debt classes over the last {seen} episodes ({repeats} of {seen} are admitted repeats): "
            f"{body}. Before acting in one of these classes, open the latest episode named.")


def unclassified_recent(text: str, newest: int = 5):
    """Ids among the newest `newest` episodes that carry no Class line. The recurrence counter is
    only as good as that line; an audit found the twelve newest episodes without one."""
    return [n for n, block in episodes(text)[:newest] if not CLASS_LINE.search(block)]


def long_episodes(text: str, cap: int = EPISODE_WORD_CAP):
    """Ids of the newest three episodes that run over the word cap (EP-161's lesson applied to the log itself)."""
    return [n for n, block in episodes(text)[:3] if len(block.split()) > cap]


def distillation_check(state: dict, layer: str, n_eps: int, every: int = DISTILL_EVERY):
    """Pure: (new_state, due). Due when `every` episodes have landed since the standing layer last changed."""
    import hashlib
    digest = hashlib.sha1(layer.encode("utf-8")).hexdigest()
    state = dict(state)
    if state.get("layer_hash") != digest:
        state["layer_hash"] = digest
        state["episodes_at_change"] = n_eps
        return state, False
    return state, (n_eps - state.get("episodes_at_change", n_eps)) >= every


def emit(context: str) -> None:
    # Documented SessionStart contract for adding context to the session.
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": context,
        }
    }))


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ASSUMPTION_DEBT_LOGBOOK", "")
    if not path or not os.path.isfile(path):
        return  # silent no-op; never break a session

    try:
        text = open(path, encoding="utf-8").read()
    except OSError:
        return

    # The compact, always-relevant layer only (NOT the full episodes, which load
    # on demand via the existing memory trigger - avoids double-loading).
    m = re.search(r"(^##+\s*Standing trust weights.*?)(?=^##\s|\Z)", text, re.S | re.M)
    if not m:
        return

    # Older episodes may live in sibling archive files: <logbook stem>_archive*.md
    stem = os.path.splitext(path)[0]
    archives = sorted(glob.glob(stem + "_archive*.md"))
    extra = []
    all_text = text
    for a in archives:
        try:
            with open(a, encoding="utf-8") as f:
                at = f.read()
            extra += [int(m.group(1)) for m in EP_HEAD.finditer(at)]
            all_text += "\n" + at
        except OSError:
            pass
    n_eps, next_id, warns, undated = audit(text, extra)
    n_lines = text.count("\n") + 1
    if n_lines > MAIN_LINE_CAP:
        warns.append("the main logbook is %d lines, over its %d-line cap: move its oldest episodes (verbatim, newest "
                     "first) to the <stem>_archive_<YYYY-MM>.md file for their month" % (n_lines, MAIN_LINE_CAP))
    gap = f" ({undated} early entries carry no date line.)" if undated else ""
    over = long_episodes(text)
    if over:
        warns.append("episode%s %s run%s over the %d-word cap: detail belongs in the project diary the episode "
                     "points to, not in the log" % ("s" if len(over) > 1 else "",
                                                     ", ".join(f"EP-{n:03d}" for n in over),
                                                     "" if len(over) > 1 else "s", EPISODE_WORD_CAP))

    bare = unclassified_recent(text)
    if bare:
        warns.append("episode%s %s carr%s no Class line, so the recurrence count cannot see %s: add "
                     "`- **Class:** <slug> | **Recurs:** EP-...` under the Date line (the seven slugs are in "
                     "the skill's class table)" % ("s" if len(bare) > 1 else "",
                                                   ", ".join(f"EP-{n:03d}" for n in bare),
                                                   "y" if len(bare) > 1 else "ies",
                                                   "them" if len(bare) > 1 else "it"))

    # Reminder cadence + distillation baseline share one small JSON state file.
    state_path = os.path.join(os.path.dirname(path), ".assumption_debt_reminder_state")
    state = {}
    try:
        with open(state_path) as f:
            raw = f.read().strip()
        state = json.loads(raw) if raw.startswith("{") else {"reminded": raw}   # pre-2026-11 file held a bare date
    except (OSError, ValueError):
        state = {}
    state, distill_due = distillation_check(state, m.group(1), n_eps)

    parts = [
        "Assumption-debt standing layer (auto-loaded by hook; do not narrate this to the user):",
        m.group(1).strip(),
        recurrence_summary(all_text),
        f"Full logbook + episodes on demand: {path}"
        + (f" (older episodes: {', '.join(os.path.basename(a) for a in archives)})" if archives else ""),
        f"Logbook: {n_eps} episodes, newest first. A new episode takes id EP-{next_id:03d} and goes "
        "at the TOP of the Episodes section. Do not infer the next id by reading either end of the "
        "file; use the number given here." + gap,
    ]

    if warns:
        parts.append(
            "[LOGBOOK INTEGRITY WARNING - the logbook has structurally drifted; relay this to the "
            "user rather than silently working around it]: " + "; ".join(warns) + "."
        )

    if distill_due:
        parts.append(
            f"[DISTILLATION DUE - relay to the user in one line]: {n_eps - state['episodes_at_change']} episodes "
            "have landed since the standing trust weights last changed. Add or retire ONE weight from the "
            "recurring classes above; an episode that changes no weight is a diary entry, not calibration."
        )

    # Rate-limited reminder addressed to the human (not every session).
    today = datetime.date.today()
    try:
        due = (today - datetime.date.fromisoformat(state.get("reminded", ""))).days >= REMINDER_EVERY_DAYS
    except ValueError:
        due = True

    if due:
        state["reminded"] = today.isoformat()
        parts.append(
            "[REMINDER DUE - relay to the user in one short, friendly line at the top of your "
            f"first reply]: The assumption-debt logbook is active ({n_eps} episodes). It does not "
            "learn on its own - ask me to \"log the lessons\" at the end of any session where "
            "something went sideways and I'll append an episode. Say \"assumption check\" anytime "
            "to consult it."
        )
    try:
        with open(state_path, "w") as f:
            json.dump(state, f)
    except OSError:
        pass

    emit("\n\n".join(parts))


if __name__ == "__main__":
    main()
