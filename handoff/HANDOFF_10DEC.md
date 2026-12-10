# Handoff, 10 Dec 2026 (read this first, then PLAN.md, NEXT_SESSION.md, SPED_ELL_DECISIONS.md)

Tim's working rules (10 Dec): before ANY job, ask Tim questions ONE AT A TIME, each with options and a recommendation, and show before/after mockups or 2-3 options. Build only after Tim picks; merge into main only after Tim says yes AND the full test list (NEXT_SESSION.md) passes on the merge. Send pictures large and cropped (Tim cannot read small side-by-side images). Short replies, US spelling, no em dashes, "assessment" not test, "instructional assistant" not TA. Never commit lessons/index.json or lessons/_kit/handoff/team/qa/; never touch lessons/tests/strand-measurement. Screenshots: always add ?layout=aplus&bar=simple (automated browsers default to the old layout). In Playwright use waitUntil 'domcontentloaded'.

## Merged today
- S9 top bar stays on the PDF (ec1650cec).
- S17 fix 1: Steps fractions stacked, decimals whole (a828f84cd).
- Earlier: S1, S3, S12, retire yellow notes box, WATCH FOR builder fix.

## Branches built, NOT merged (each needs: Tim sees the after pictures, says yes, full test list on the merge)
| Branch | Job | State at handoff |
|---|---|---|
| page-number-top | S10 page number top right on every paper (assessments keep small gray "Page n of N", moved top right) | DONE 6c4252c9d: 3,144 HTML / 3,128 PDF / 9,231 pages re-printed, every box unchanged, full tests pass. Pictures sent to Tim; waiting on his yes. If s15-margins merges first: rebase, then `python3 lessons/_kit/page_numbers.py --top --pdf <the re-printed sheet.html/extra.html files>` (skips pages already moved), then full tests. |
| s15-margins | S15 right-edge fixes: cards shrink the long word; sheets re-printed only where no problem moves (others left for S14); "the distance around" wording; 3 non-choice pages fixed; "10:11 p.m." typo | DONE ffac43cfe (based on c096fb650, behind main): tests pass on branch; waiting on Tim's yes; full test list on the merge |
| s2-feedback-pair | S2 small 22 px pair bottom-right of every problem: feedback bubble + "+" for other options | MERGED eeeb8d57b |
| s13-magic-pen | S13 magic pen fills only the tapped part; see-through fills in pen shapes; plate open space only; 1 cm gap | DONE a34455d01: tests pass (draw_tools 1 fail also on main); pictures sent to Tim; waiting on his yes; rebase + full test list on the merge |
If a branch is missing or half-done, check `git log origin/<branch>`; agent worktrees were under .claude/worktrees/ in the old session and are gone.

## Do NOT merge
steps-guide-guard, hide-steps (Tim reversed), preskills-pilot (pilot, see PRESKILLS_PLAN.md), duet-reports.

## Decided, not started (see PLAN.md lines)
- S4: every area-model problem: model left, column addition right (mockup handoff/mockups/area-model/columns.png). Also fix the Guide ASK "31 x 12. x 30110231".
- S5: warm-ups option B (answer in the top strip; pictures beside words), then picfill audit on every lesson.
- L8: "Build this skill" ladders + three intervention levels + unit pre/post design (all in PLAN L8). Pilot Counting and Place Value. Build a K "equal parts" lesson before fraction ladders go live.
- S17 next fixes in order: picture fits the problem; never Steps for a different problem; last step shows the whole answer (e.g. g4-subtract-from-a-mixed-number youdo-4 shows 2/6, should be 3 3/6); then rename the button (options with mockups). Also g4-efficient-strategies-for-adding-and-subtracting-decimals exit-1 shows "3 + 1.4 = 44439".

## Open questions for Tim
- None pending at handoff beyond approving each branch above.

## Tools
Scripts used today (scratchpad, may be gone): right_margin_scan.py (in repo), picfill_audit.js (in repo), links_land.py (S15 agent, scratch), whole-site Steps compare (fraction agent, scratch).
