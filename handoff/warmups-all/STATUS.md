# Warm-ups and homework for every lesson: status (branch `warmups-all`, 4 Dec)

## Grade 2: done (round 2, on top of origin/main with assessment-player)
- 149 lessons, 596 papers (Core and Support warm-ups and homework) landed in `lessons/papers/<slug>/`, with parts.json.
- Checks:
  - verify: 0 failures (2,233 bank items, 3,576 facts recomputed);
  - check_choice_agree --papers: 0 failures on G2 (one old pilot K paper fails; the K round replaces it);
  - check_pages: overflow 0, cut 0;
  - land_papers --landed: 0 problems;
  - menus_test 106/0, lessonlist_test 2879/0, paper_player_test 112/0;
  - publish.py --check OK.
- paper_player_test: its clock and answer-strip checks were pinned to the old pilot paper. They now find a landed G2 paper with clocks and read the expected answers from the paper (the new paper is right).
- One page in the player's print: `warmup/fitloop.py` measures every paper in the paper player and raises a per-paper "lean" level (more compact cards) until it fits; the levels are saved in `warmup/fit_overrides.json`. Mixed-skill facts now print as quick facts, 4 to a row. Over one page went from 343 to 159 to 49 of 596.
- The papers_print_audit.js summary covers every landed paper, including the old pilot ones: over 0, missing 0, blank 0.
- Drawing audit: `DRAWING_AUDIT.md` (problems first, per strand, with contact sheets).
- Screenshots: `screens/G2/`.

### G2 papers still on 2 pages in the player's print (49)
- `g2-collect-and-represent-data/homework-core.json`
- `g2-collect-and-represent-data/homework-support.json`
- `g2-draw-bar-charts/homework-core.json`
- `g2-draw-bar-charts/homework-support.json`
- `g2-draw-pictograms/homework-core.json`
- `g2-draw-pictograms/homework-support.json`
- `g2-fractions-and-scales/homework-core.json`
- `g2-fractions-and-scales/homework-support.json`
- `g2-horizontal-and-vertical/homework-core.json`
- `g2-horizontal-and-vertical/homework-support.json`
- `g2-hours-and-minutes-use-durations/homework-support.json`
- `g2-how-many-ways/homework-core.json`
- `g2-interpret-bar-charts/homework-core.json`
- `g2-interpret-bar-charts/homework-support.json`
- `g2-interpret-pictograms/homework-core.json`
- `g2-interpret-pictograms/homework-support.json`
- `g2-inverse-operations/homework-core.json`
- `g2-measure-in-centimetres-and-millimetres/homework-core.json`
- `g2-measure-in-metres-and-centimetres/homework-core.json`
- `g2-measure-in-millimetres/homework-core.json`
- `g2-measure-in-millimetres/homework-support.json`
- `g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit/homework-core.json`
- `g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit/homework-support.json`
- `g2-measure-mass-in-grams/homework-core.json`
- `g2-measure-mass-in-grams/homework-support.json`
- `g2-metres-centimetres-and-millimetres/homework-core.json`
- `g2-parallel-and-perpendicular/homework-core.json`
- `g2-parallel-and-perpendicular/homework-support.json`
- `g2-partition-numbers-to-1000/homework-core.json`
- `g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form/homework-core.json`
- `g2-read-time-on-a-digital-clock/homework-core.json`
- `g2-read-time-on-a-digital-clock/homework-support.json`
- `g2-recognise-and-describe-2d-shapes/homework-core.json`
- `g2-record-the-measurement-data-in-a-table/homework-core.json`
- `g2-record-the-measurement-data-in-a-table/homework-support.json`
- `g2-represent-numbers-to-1000/homework-core.json`
- `g2-pounds-and-pence-us-dollars-cents/homework-core.json`
- `g2-pounds-and-pence-us-dollars-cents/homework-support.json`
- `g2-show-measurement-data-on-a-line-plot/homework-core.json`
- `g2-show-measurement-data-on-a-line-plot/homework-support.json`
- `g2-solve-longer-by-problems-using-bar-models/homework-core.json`
- `g2-solve-longer-by-problems-using-bar-models/homework-support.json`
- `g2-solve-problems-with-time/homework-support.json`
- `g2-spot-the-pattern/homework-core.json`
- `g2-tell-the-time-to-the-minute/homework-support.json`
- `g2-turns-and-angles/homework-core.json`
- `g2-two-way-tables/homework-support.json`
- `g2-use-am-and-pm/homework-core.json`
- `g2-use-am-and-pm/homework-support.json`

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
0. Grade by grade, in this order (CONTINUE_GRADE_BY_GRADE.md): G3, G1, G4, G5, K, PK4. Each bank first needs its lessons of that grade (Phase 2).
1. Phase 2, per bank: every lesson of every grade. Send each agent its Phase 2 (they keep their worktree branches `warmups-<bank>`).
2. Move the two times-table lessons filed under measure to muldiv in `catalog.py`.
3. Run the full audit with 30 papers per strand, then write `DRAWING_AUDIT.md`.
4. Render all 935 lessons, land them (`land_papers.py --dir ... --only ...`) and run all the checks.
5. Merge origin/main, run the tests, and message the coordinator with screenshots per grade.
