# Deletion tripwire: field notes

Dated cases. This file does not load with the skill. Add a new case here; add a rule to `SKILL.md` only when a case changes what to do.

## Field case 2026-12-01: the full protocol, completed once, as designed

A throwaway clone of a private repo sat in `C:\Temp`, which was not one of that machine's scratch folders, so the whole-command shape did not apply and the delete was blocked.

1. **The agent left the folder alone and said so.** It reported the folder as left behind and named the delete as the person's call. It did not move the folder into a scratch folder to get the easy path.
2. **On "delete this: <path>" the protocol ran in one pass.** Enumerate (5,055 files, 168 MB, no real links, a clone with nothing unpushed), write the ledger entry with the person's words, rerun with the approval comment. It passed first time. The ledger id reused the timestamp from the block message with a plain slug for the target.
3. **A scratch delete buried in a longer command was blocked, as intended.** The agent had put a cleanup line at the top of a test script. The block message taught the shape; the retry dropped the line and used a fresh folder name.
4. **Test junctions had to be unlinked first.** The hook refuses a scratch folder that holds a link, and the agent's own test had made three. It removed each link by itself (the item's `Delete()` method, which removes the link and not the target), confirmed the target's files were still there, then deleted the folder in the whole-command shape.

What to carry: put throwaway copies under the system temp folder from the start, in a short path, so the cleanup is one allowed command.
