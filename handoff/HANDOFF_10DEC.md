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

## 11 Dec update: where the merges stand (read this first)
Tim approved S15, S13 and S10 to go live, each only after the full test list passes on the merge. Order: S15, then S13, then S10.
- DONE: S15 is LIVE as 3e3a200d29. `merge-s15`: S15 rebased on main + the stray decimal dot fix (255 PDFs) + G5 numbers-to-1000000 p5 equation spacing + the 2 G2 sheets fixed in place (Tim OK'd "small but fits"). Full test list was running: menus 110/0, lessonlist 3057/0 so far. Re-run the full list, then `git push origin merge-s15:main`.
- DONE: S13 is LIVE as c43a1453e6. `merge-s13` (pushed, 7a6b533087): S13 rebased on merge-s15; one conflict in lessons/player/aplus.js resolved (kept S2's placePdfNote and S13's Magic color note/behavior). Run the full list plus magic_fill_test.js, then fast-forward main to it.
- DONE: S10 is LIVE (11 Dec). S10 (`page-number-top`, 6c4252c9d): not rebased yet in a pushed branch. Recipe: branch from merge-s13, `git merge --no-commit origin/page-number-top`; for every conflicted file take ours (`git checkout --ours`); then run `python3 lessons/_kit/page_numbers.py --top --pdf <html files>` (students first, then `-key` files) on: the conflicted .html files, the .html of conflicted .pdf files, the S15 and G2 commit sheets, every page with `class="gdp"`, and g5-numbers-to-1000000/sheet.html, each kept only if S10 also touched it (about 767 files). Every line must end OK (page count unchanged). Then the full list plus pagenum_test.js, then main.
- After each merge: cross the job out in PLAN.md and update this table. Known failure that is also on main: draw_tools "pen rail: icons only".
- UPDATE: S10 is now saved as branch `merge-s10` (64106bad0c): S10 merged on top of merge-s13 with the 767 pages re-printed (all page counts unchanged). No need to redo the recipe: rebase merge-s13 on main, put it live after the full list; then rebase merge-s10 on main (if a .pdf/.html conflicts, take merge-s10's), run the full list plus pagenum_test.js, then main.
- All three live (11 Dec). Tests that fail on main today, none caused by S15/S13/S10: fullscreen_link (only on a Friday or Saturday: Today's Parts is empty on the school weekend; passes with a weekday date), regen_buttons and slide_fit3 (follow S2's 22 px corner pair), draw_tools pen rail (follows S12's Clear button).
