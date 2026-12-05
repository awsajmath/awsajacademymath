# Coordinator progress (5 Dec, end)

## Start here (next coordinator)
- Jobs for later this week, one session each, in priority order with ready prompts: `handoff/NEXT_JOBS.md`.
- Stations A is built on branch `stations` (f54768e30); needs Tim's look and the rest of the tests before merging (see NEXT_JOBS.md job 1).
- Main passes every merge-rule test (5 Dec, after 63820fb06): menus 110/0, lessonlist 3057/0, paper_player 134/0, papers_land 3939/0, home 144/0, guide_tabs 660/0, probsteps 172/0, check_guide3 0, escape_scan 0, publish --check OK. cards_test has 32 old PK fails (also on main).
- Old sessions cannot attach awsajmath (same repo name). Some push through the old timjmills URL redirect, some get 403. Start ALL new work in new sessions with awsajmath/awsajacademymath as the source.
- Everything from these sessions is in main: lesson-errors-4, tools-frame, player-requests, paper-pilot, cpv-lesson-fixes (+ scripts), cards-complete, domain-old-look, assessment-player, regen-engine-2, regen-strands, guide3, ops-algebra-strand, us-titles-wording, audit-assessments, warmups-ladder, stations-mockups.
- picture-fixes (session_013pHDnMiwiQbcm1jsfV6TfC): G2 work SAVED on branch picture-fixes (bd85449be, pushed via the old URL redirect) but not ready: G2 re-render in progress. It will merge main, run the full test list and report. G3/G4/G5 branches conflict heavily with main; same route after G2.
- Running: grids (session_013pHDnNh1edutCukjuzFMkP), slide grid hook + even calc grids. Merge after its tests.
- Waiting: warmups-all (Tim's own session), then warmups-fitloop-2 on top.
- Stations: Tim picked A with the 5 Dec decisions (SPED_ELL_DECISIONS.md "Stations timing"). Not built: start a new session for it.
- Next jobs, not started (Tim said hold, low usage): full-screen link on every page (player already has it); K/PK4 warm-up overflow (paper-pilot measured 107 cells in ~95 lessons, mostly counter rows and number lines wider than the card; it has a check script); G3-G5 picture fixes; wording-2 (Unit test/Pre-test/Post-test wording, needs generators + re-render); render_site should call land_papers.write_parts; help pages later.


Repo moved: awsajmath/awsajacademymath (site https://awsajmath.github.io/awsajacademymath/). Main was e600d3a9b at the start of 5 Dec.

Main is the source of truth. Merge rule: merge a branch only after its tests pass on the merge (menus, lessonlist, paper_player, papers_land, home, guide_tabs, check_guide3 = 0, escape_scan, publish.py --check). Decisions are in `handoff/SPED_ELL_DECISIONS.md`.

## On main today
- Fluency ladders (Easier / Same / Harder levels), text-shrink step (152 more papers fit one page), parts.json for exit-only lessons (assessment-player).
- Teacher guide: every grade PK to 5 hand-read; checker now checks one-problem You Do slides (guide3-read-g4).
- Player: tap a problem or picture to see it big, PDF inside the player, Slides/PDF and Full screen always visible, pen menu no layout shift, Magic color fixed on the bar, off at open (player-requests).
- G1 picture fixes, 8 G1 assessments re-made, 77 G1 guide files rewritten (picture-fixes).
- Regen engine, strands, ops-algebra strand, 35 of 67 touch tools (earlier merges).
- Mockups: step-by-step (A/B/C), multi-part steps (Tim picked B with A's tabs: `handoff/mockups/multistep/B-with-A-tabs.png`).

## Branches waiting to merge (test first)
| Branch | Session | State |
|---|---|---|
| lesson-errors-4 | session_013pHDnLrgmr4XPgYEuqJJep | Ready: main merged (G1 picture fixes), all merge-rule tests pass (check_guide3 0, escape_scan 0, calc_grid 0, menus, lessonlist, paper_player, papers_land, home, guide_tabs, publish --check). G5/G2 fixes, double-escape fix, decimal-circle fix, calc grid fix (1,027 pages re-printed), brackets kept. Details: `handoff/lesson-errors/STATUS.md`. |
| tools-frame | session_013pHDnPdFhyC1iDqyqTzWJi | All 67 tools: Clear, icons, tool follows problem + Next tool, Show steps rewrite. Full six-suite run in progress. Its aplus_test update fixes main's tool-placement failures. |
| player-requests | session_013pHDnMoPbyPu11Bj1SGELn | Ready to merge: probsteps parts 1-3 done (Steps on every problem with steps data; from the PDF view; pen on the steps; the Guide panel follows the steps with its own arrows, dots per step grouped by part and a link toggle), corner buttons, aplus_test player-side fixes. Tests (each alone): probsteps 172/0, probsteps2 74/0, probsteps3 64/0, guide_tabs 660/0, simplify_guide 96/0, paper_player 134/0, simplify_bar 408/0, regen_buttons 110/0, player_requests 54/0, menus 106/0. aplus_test: one left ('tabs and width remembered', not in --quick) fails on main too: tools-frame. |
| fullscreen-link | session_013pHDnMoPbyPu11Bj1SGELn | Ready to merge (from origin/main): lessons/player/fullscreen-link.js opens the exact page, slide, view and PDF page in a new tab full screen (toolbar button in the player, small corner icon elsewhere). Tests: fullscreen_link 23/0, simplify_bar 408/0, player_requests 54/0, paper_player 134/0, menus 110/0. Home app: simplify-home asked to add the script tag to index.html. Status: handoff/fullscreen-link/STATUS.md. |
| picture-fixes | session_013pHDnMiwiQbcm1jsfV6TfC | G1 merged; G2 next. Left: ~60 hold-up boards need nopencil.js fix; 31 small paper clocks. |
| paper-pilot | session_013pHDnLusWSzzEaBohieenV | Joined digit boxes on warm-up slides: G2 done, G1 next, then G3-G5; K/PK4 after cpv lands. |
| cpv-lesson-fixes | session_013pHDnMav1wtUnoFcyYNhhK | Merge main, re-render K/PK4, revert strand-measurement, guide3 0. |
| cards-complete (simplify-home) | session_013pHDnPaMqEQHnXneJhkxDC | Lesson-specific no-writing-access cards done (cf1936a6b) but conflicts with main on ~160 cards files; sent back to merge main + rebuild_cards.py. Then 3 Stations mockups (Lesson / Small group instruction / Independent practice, each with script and routine). |
| assessment-player | session_013pHDnNJfVYoTFtb2frRKa2 | Merged. Grid slides hook (render_html.py) waits for Tim to say "you may edit render_html.py and re-render the 12 grid lessons" IN that session. |
| warmups-all | Tim's own session | Grade by grade warm-ups/homework; merge when tests pass. warmups-fitloop-2 is based on it. |

## New sessions (5 Dec, on awsajmath)
| grids | session_013pHDnNh1edutCukjuzFMkP | Slide grid hook (render_html.py + 12 lessons) and even calc grids on ~800 sheets (render_sheet2.py). Tim approved 5 Dec. |

Note: old sessions cannot attach awsajmath (same repo name); pushes through the old timjmills URL redirect and work for some. Start new work in new sessions on awsajmath.

## Still to do
1. Step by step on every problem (probsteps): visuals and colors every step, fit in place / full screen pop-up / auto-scroll, sheet opens its slide, pen on steps, guide panel SAY/ASK/LOOK follows steps with its own arrows and bubbles (linked by default), multi-part = B with A's tabs.
2. Corner buttons (regenerate Easier/Same/Harder, Practice, Feedback) on slides and PDF.
3. Calc grid fix on lesson sheets: done on lesson-errors-4 (whole equal squares, no line on the divider, calc_grid_test, 1,027 pages re-printed).
4. Restore the OLD domain page look (Tim prefers it; simplify-home).
5. Stations / group rotation view for every lesson: Tim picked A (5 Dec); simplify-home building it with the 5 Dec decisions.
5b. Full-screen link (Tim, 5 Dec): a small icon-only link on every page and in the lesson player. It opens the exact current page in a new tab (same lesson, same slide or PDF page, same view). The player session already has it in the player; every other page still needs it.
5. Help pages for each tool and page (later, when things are final).
6. Printed steps key: not decided.
7. Tim: enable GitHub Pages (Settings > Pages > main, root) -> https://awsajmath.github.io/awsajacademymath/ ; review the ops-algebra items PDF; Record Sheet changes (SHEET_CHANGES.md); Forms; PD "7 strands" wording; G4 Multiplication and Division post-assessment item 3 runs off the page; Drive upload at the end; Cloudflare deploy needs a token (Tim declined for now).
8. render_site should call write_parts after writing exit.json (or run `land_papers.py --parts-only`).

## How to start the next coordinator
Read this file and SPED_ELL_DECISIONS.md, then message each session above for its head and test counts, and merge in this order: lesson-errors-4, tools-frame, player-requests, picture-fixes, paper-pilot, cpv-lesson-fixes, warmups-all.
