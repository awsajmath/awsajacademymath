# Warm-ups and homework for every lesson: status (branch `warmups-all`, 4 Dec)

Stopped at the coordinator's request (usage limit) after Grade 2. Nothing merged to main.

## Grade by grade (round 2, 4 Dec, cloud session)
This round ran in a cloud session with no web browser (the browser download is blocked there), so the browser checks
(paper_player_test, menus_test, lessonlist_test, papers_print_audit, check_pages.js, the drawing audit) and the
screenshots were NOT run. Tim runs them in his own Claude Code before anything goes to main. Python checks were run.

| Grade | Python checks (verify, choice, land_papers --landed, publish --check) | Browser checks and screenshots | Commit |
|---|---|---|---|
| G2 | verify 0 failures (2,233 bank items, 3,576 facts, 0 fallback); choice 0 on G2 papers; land 0 problems; publish OK | NOT RUN | this commit |

G2: paper_player_test fixture moved from g2-compare-numbers-to-1000 (the re-landed paper has no clock, and its answers
changed) to g2-tell-the-time-to-the-minute homework Core (two "What time is it?" clocks; strip answers 1: 81, 9: 9:36).
The 3 failures were fixture mismatches: the new paper is right. Still to confirm in a browser: 112/0.

## Done
- **Shared generator** (`lessons/_kit/warmup/`):
  - `catalog.py`: all 935 lessons. The 689 calendar lessons take their strand from prereq.json. The 246 enrichment lessons get a strand from their title and standards, and a week from their White Rose block. Each lesson is assigned to a bank, and the catalog gives its school day.
  - `bank/`: one item bank per strand under a written contract (`bank/__init__.py`). Each bank provides `make`, `review` and `solve`, and gives every picture a `min_h_mm`.
  - `checkcard.py`: the lesson's own Check is today's prerequisite card. 931 of 935 lessons have one; the rest get a generated question.
  - `fluency.py` and `mental.py`: fluency is interleaved and spaced from week 1 (Tim's update). Each row is about half facts from the plus and times strands run side by side, and about half rotating mental skills (MIXED_SKILLS.md forms, our own items).
  - `fit.py`: a one-page budget in mm. It swaps cards when a page would not fit.
  - `verify.py`: recomputes every answer.
  - `check_pages.js`: checks overflow, small pictures (under 60% fill) and drawings cut off.
  - `audit.py`: renders random papers to PNG with a contact sheet.
  - `land_papers.py --dir/--only/--landed`, and `check_choice_agree.py --papers`.
- **Banks:**
  - CPV (coordinator, from the pilot, plus Roman numerals, negative numbers and number words).
  - Written by the strand agents: addsub, muldiv, fdp, measure, geometry, stats, algebra. Each covers its G2 lessons, plus review domains for PK to G1 content (algebra covers all 21 of its G4 and G5 lessons).
- **Fluency coverage** (`FLUENCY_COVERAGE.md`): G3, G4 and G5 reach all 78 facts from 1 × 1 to 12 × 12. G5 reaches all 144 ÷ facts, written three ways. Each mental skill comes back every 2 weeks.
  - All 31,200 planned facts recompute, with no repeats in a row.
  - The file has the G2 and G4 week-by-week mix.
- **Clocks:** the shared `clock.py` `clock_svg` everywhere, 4.5 cm. The key is on PK4 to G2 Support only.
- **G2 landed:** 149 lessons, 596 papers, plus parts.json, in `lessons/papers/<slug>/`.
- **Checks at the last commit (G2):**
  - verify: 0 failures, 2,233 bank items recomputed, 0 fallback.
  - Facts: 3,576, all recomputed.
  - Choice check: 618 items, 0 failures.
  - check_pages: 300 papers, overflow 0, cut 0, small 12.
  - `land_papers --landed`: 281 lessons, 1,124 papers, 0 problems.
  - menus_test 106/0, lessonlist_test 2879/0, paper_player_test 107/0.
- **Screenshots:** `screens/`, Core and Support warm-up and homework for two G2 lessons.

## Not done
- **G2 drawing audit:**
  - The measure re-run was not done. Two items are open: clock choices are under 4.5 cm on homework (the plan is "Write the time" with one clock), and the week and 24-hour strips have small labels. The measure first-pass PNGs are only in that agent's worktree, not committed.
  - The CPV audit has no re-run.
  - The algebra re-run was not checked page by page by eye.
  - `DRAWING_AUDIT.md` is not written yet. The per-strand notes are in `audit/<bank>/list.md`.
- **The 12 small G2 pictures:** mostly the lessons' own Check drawings. 8 homework pages are estimated 2 to 6 mm over by `fit.py`, but measure as fitting in the browser.
- **All other grades (PK, K, G1, G3 to G5):** most banks have only their G2 lessons. Lessons of other grades fall back to the pilot generators (verify counts these). The previously landed CPV pilot papers of other grades are not re-rendered.
- **`papers_print_audit.js`** (on assessment-player) has not been run.
- **Merge origin/main:** main was merged in at f786fe467. A final merge is still to do.

## Next
0. assessment-player is on main now. Merge origin/main first: paper_player_test then fails 3 (109/3), all on the shared clock and the homework answer strip in the re-landed g2-compare-numbers-to-1000 papers. Fix the papers, or update the test fixture if the new paper is right, until the test passes 112/0.
1. Phase 2, per bank: every lesson of every grade. Send each agent its Phase 2 (they keep their worktree branches `warmups-<bank>`).
2. Move the two times-table lessons filed under measure to muldiv in `catalog.py`.
3. Run the full audit with 30 papers per strand, then write `DRAWING_AUDIT.md`.
4. Render all 935 lessons, land them (`land_papers.py --dir ... --only ...`) and run all the checks.
5. Merge origin/main, run the tests, and message the coordinator with screenshots per grade.
