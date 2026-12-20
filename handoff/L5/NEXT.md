> **19 Dec 2026: Duet session stopped; work moved to Tim's other Claude Code session.** Read `handoff/L6-L5/RESTART_PROMPT.md` first (types done, all on main at 4c7732e543; next type money-calculation; tests, merge steps, rules, open questions). The sections below are the 14 Dec history.

# L5 Steps pass: status at handoff (14 Dec 2026)

Branch `claude/project-thread-ut1dxd`, draft PR 88 (not merged; never push to main without Tim's yes; leave steps-guide-guard unmerged).

## Done and pushed
- Write it data in `lessons/steps-write/<slug>.json` ({goal, steps, why, say, answer}) for 1,113 problems, 50 lessons:
  make-10 (3 G1 lessons, 70), times tables/arrays (29 lessons K-G3, 652), number bonds (18 lessons K-G2, 391).
  All drafted by Opus, quality-checked by Fable, fixes applied.
- probsteps.js: reads source `write` first; Q2 skip count number line (sized to the count, numbered jumps); Q3 division by the story's words; written words kept (no box to jump rewrite).
- probsteps.css: a multi-part step column never rises over the problem line.
- L6 commits merged up to 040fcc9cb4 (Know it reads say/answer).
- Tests all pass: probsteps 279/0, probsteps2 74/0, probsteps3 66/0, fractions 9/0, guidefit 140/0, cpa 32/0, steps_write 7825/0.
- Mockups 1-7 in `mockups/`. Decisions Q1-Q5 in DECISIONS.md.

## Left to do
1. Remaining L6 types (next: add-sub-one-place; done: count-sequence, shapes-2d, fraction-of-shape; the rest in CATALOG order), one pass per type together with L6 (Q5). Same pipeline: dump card/guide text per lesson, Opus drafters with BRIEF-nb.md (rules) at medium effort, run check_write.py (rules + arithmetic), Fable QC at medium, apply fixes, write to lessons/steps-write/, run steps_write_test.js, make a before/after mockup.
2. Q4 (G4-G5): D M S B strip above the written method.
3. The rest of SCOPE.md jobs not yet covered.
4. Card issues in CARD-NOTES.txt are for the card sweep, not L5.
5. Merge PR 88 only after Tim's yes.

## Scratch outside the repo (in Ana's project files, /mnt/project-files/large/L5/)
- SCOPE, L5.zip contents, write-it/ drafts (tta/, tta-final/, nb/, nb-qc/, know/), mockups. Everything needed is already in the repo; these are only drafts.
