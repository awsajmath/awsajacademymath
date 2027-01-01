# Audits of the site

Each audit scores the same 11 parts from 1 to 5. This folder is not published, but the repository is public: write no names, emails, student data or private links here.

| Audit | Whole site | Where |
|---|---|---|
| Audit 1 | 3.5 | branch `claude/audit-3-0`, `handoff/audit-3/audit-1/` |
| Audit 2 | 3.8 | branch `claude/audit-3-0`, `handoff/audit-3/audit-2/` |
| Audit 3.0, 28 December 2026 | 4.01 | [audit-3/report.md](audit-3/report.md); every fault by lesson in `audit-3/results/all-lesson-faults.csv`; later checks in `audit-3-checks/` |
| Audit 4, 30 December 2026 (what changed, and a sample) | 4.07 | [audit-4-30-dec/report.md](audit-4-30-dec/report.md) |
| Final Audit 4.0, 31 December 2026 | 3.97 | [audit-4-final/report.md](audit-4-final/report.md); every fault in `audit-4-final/all-faults.csv` |
| PD audit, 12 rounds | passed | `pd-rounds/` |

The final audit read other lessons and pages than the ones before, so its lower score does not show that the site got worse.

**Before a new audit:** write the new scores before you open any report, `scores.csv` or findings file here, so the old scores do not steer them. The rules, the scale and the owner's decisions are in `handoff/audit-3/` on the branch `claude/audit-3-0`, and in `audit-4-final/BRIEF.md`.

**Fixed since the final audit:** pull requests 662 and 663, with pictures in `audit-4-fixes/` and `audit-4-final/next-group/`. The report lists what is left, in its suggested order.

Pictures are smaller copies (WebP) of the originals. `audit-4-final/merge.py` made the scores and the list of faults; its folder path is the one it ran on.
