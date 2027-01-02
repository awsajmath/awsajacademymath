# How to go on with audit 3.0

Stopped on 27 December 2026 to save the budget. Nothing on the site or on main was changed.

**Done.** Job 1: 89 changes checked (38 work, 36 work with a fault, 15 not finished, 0 broken): `changes-checked.md`. The site-wide parts of Job 2: one file for each part in `work/`. The full fix list: `FIXLIST.md`.

**Not done.** 0 of 952 lessons read whole. No scores yet. No report, no recommendations. The 15 "not finished" changes and most answer pictures wait for slide pictures.

**To go on.**
1. Take the commit that has the fixes live. Write it in `VERSION.txt`. Run `handoff/audit-3/tools/changes.sh`, `publish.py --check`, `check_copies.py` and `check_catchup.py` first.
2. Pictures: the owner said yes to a check that runs only on its own temporary public branch and saves the slide pictures there. Remove the branch at the end. No browser runs on the audit machine. The workflow and its script are ready in the project's shared files (render kit), with the helper briefs. Try a few lessons first and measure the size.
3. Read 100 lessons whole, then tell the owner the measured price of all 952 before going on.
4. Check that each item in `FIXLIST.md` is mended. Do not count it as a new fault if it is.
5. The lead scores parts first and opens the scores of audits 1 and 2 only after that. Number Fluency (part 8) needs a second scorer, because one reader saw an old score line by accident.
6. Keep to `decisions.md`.

**Cost so far.** Helpers used 11.35 million tokens, all before any lesson was read. So there is no measured price for a lesson yet.
