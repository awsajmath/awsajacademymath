# picture-fixes: status

Brief: `handoff/subsessions/picture-fixes.md`. Audit: branch `picture-audit-all` (`handoff/picture-audit/SUMMARY.md`) and `picture-audit-<grade>`.
Order (Tim, 4 Dec): WRONG and MISLEADING pictures in every grade first (PK4 to G5), cosmetic only after that.
Re-rated as misleading: every "can't tell what the object is" row (searched in the cosmetic rows of each grade report).

## Skipped on purpose
Shared patterns 1 to 5 in SUMMARY.md (answer box covering slides, lost < >, fraction bars on slides, run-together slide
choices, answer-box shapes) and pattern 6 (key labels, waiting for Tim's key decision): other sessions own them.
`lessons/tests/strand-measurement`: not touched (waits for Tim).

## Shared picture code changed
- `defs/_pk_a.py` `balance()`: every object now sits IN its pan (its lowest point on the pan floor; the pan's front lip is drawn
  over it). New `pic_bottom(kind, s)` finds how far a picture reaches below its center. Lessons pick this up when re-rendered.
- `defs/_pk_b1.py` `held(left, right, heavy)`: a child holding one object in each hand (the heavier hand drops, red arrow down);
  3 skin tones. New picture kind `applebucket` (a bucket of apples).

## Grades
| Grade | State | Tests |
|---|---|---|
| PK4 | done: compare-mass (Tim's example), 4 lesson slices (about 170 rows) and the PK assessments (about 40 rows) | menus 110 passed 0 failed; checker 2082/0; cards 32 failed, all old (pk-1-less, pk-conceptual-subitising-to-10, pk-continue-patterns-beyond-10-14-20, pk-subitise-1-2-and-3; was 34) |
| PK4 | merged to main (43af3fea) | |
| K | done: 4 wrong + about 56 misleading lesson rows + 9 assessment rows; 58 lessons re-rendered; 16 K forms re-made with cut-outs; 71 pairs in `k/pairs/`, 30 on `k-contact-sheet.png` | menus 110/0; checker 2082/0; cards: only the 32 old PK fails; check_guide3 0 failures (50 K guide files realigned) |
| G1 | done: 7 of 9 wrong rows (2 are shared pattern 2), about 70 misleading lesson rows, 8 assessments re-made with cut-outs; 84 lessons re-rendered; 77 guide files rewritten for the new slides (one line per slide); 118 pairs in `g1/pairs/`, 30 on `g1-contact-sheet.png` | menus 110/0; checker 2078/0; cards only the 32 old PK fails; check_guide3 0 failures |
| G2 | done: all 11 wrong rows, about 150 misleading; all G2 clocks use clock.py; 149 lessons re-rendered on main's joined boxes; 148 guide files rewritten by hand; 245 pairs in `g2/pairs/` re-checked by eye (217 fixed, 26 still wrong, below) | check_guide3 0 failures; menus below |
| G3 to G5 | on hold (usage); partial work on picture-fixes-g3 ... -g5 | |

cards_test: 34 fails already there after merging cpv-lesson-fixes (pk-1-less, pk-conceptual-subitising-to-10,
pk-continue-patterns-beyond-10-14-20, pk-subitise-1-2-and-3); none from this branch.

## PK4 (done)
- Rows: every wrong and misleading PK4 row is fixed except a few that need player changes (listed under Questions), plus the
  "can't tell what it is" rows re-rated to misleading. Lesson slices: 1-less to composition-of-1-2-and-3 (38 fixed), composition-of-1-5
  to double-to-8 (41 fixed), doubles-to-10 to how-many-did-i-add (about 44 fixed), how-many-did-i-take-away to visualise (43 of 44;
  the apple-banana-pear pattern tool needs a player change). Assessments: about 40 rows across unit, rung and strand PK forms.
- Before/after: one pair per fixed row in `pk4/pairs/` (236 pairs, JPEG); the worst ones as PNG in `pk4/`; 30 of them on
  `pk4-contact-sheet.png`. Every after picture was looked at again: none still wrong.
- Shared code: `_pk_a.balance()` objects in the pans; `held()` (child with one object per hand); `defs/_hands.py ahand()` draws the
  approved hands.js hands (warm-up "Count the fingers" and the PK hand helpers now use it), embedded as an image so a repeated copy
  never turns into a brown square; `_pk_a.pos()` objects rest on / sit in the box, table, chair; `lessons._np_pics` No-writing cards
  draw the count, the color and the size; new Fluent pictures (cat, 3 children, grandma, school, slide).

## Before/after screenshots
- `pk4/compare-mass-ido1-{before,after}.png`: "Which is heavier?" was a bucket, a blank person and a blue blob; now a child holds a
  bucket of apples and a teddy, the bucket hand drops.
- `pk4/compare-mass-exit-{before,after}.png`: "Hold a book and a pencil" (nothing to mark on paper) is now "Circle the heavier
  one." with the book and pencil sitting in the balance pans.

## Next, after the wrong/misleading pass (coordinator, Tim decision "Simplify" item 8)
One look per manipulative everywhere (base-ten style A as in tools-frame, counters, ten frames, place value counters, number
lines, fraction bars). Step 1: `handoff/picture-fixes/MANIPULATIVES.md` plus a picture sheet, matched to the tools-frame
drawings (coordinate with the tools-frame session). Send the sheet for Tim BEFORE changing any drawing code.


## Tim's answers (4 Dec, in this session)
1. **Player faults** (No-writing hold-up boards show no picture, about 60 G1 rows; tools and banners stay open after a slide
   change; printed number cards shown again above the tap tiles): pass to the player owner. The one-line fix the G1 helper tested
   in `lessons/player/nopencil.js`: hold-up boards should use `const v = visualOf(e.key);` so they draw the problem's picture.
2. **K to G5 partial work: hold for a later session.** Stopped at the coordinator's usage limit; nothing from these branches is
   merged. Each is a local worktree branch (not pushed), listed below with what is left.
3. **Assessment picture fixes: copy them into the lesson problems** the assessments are built from, so re-running
   `render_unit_test.py` / `render_rung_test.py` keeps them (PK4 assessment fixes are page patches today).
4. **Money lessons: rename to riyals** (keep the QR pictures): k-recognise-notes-us-dollars-cents and the G1/G3 "us-dollars-cents"
   lessons become riyals and dirhams.
5. **L-shape labels: option A**, each length beside its own edge (notch labels inside the notch), in the shared `poly` helper.
   Mockup: `mockups-labels-and-dots.png`, row 1.
6. **Factors of a prime over 20: option A**, no dot picture (just "1 × 43 = 43"); dot arrays stay for numbers up to 20.
   Mockup: `mockups-labels-and-dots.png`, row 2.

## K to G5: held branches (local worktree branches, not pushed; finish in a later session)
| Grade | Branch | Last commit | Done | Left |
|---|---|---|---|---|
| K | worktree-agent-a37c8246a955d9698 | 2393179f | about 60 rows, all wrong rows, 16 assessments re-made | re-render after merge; clock lessons; 3 assessments + cut-outs; pairs; tests |
| G1 | worktree-agent-abb79b21ea8571f1e | 0bf58bf3 | 7 of 9 wrong, about 70 misleading, 64 pairs | 6 uncommitted lessons; 37 small clocks; tests |
| G2 | worktree-agent-a73c823e7235736d8 | c83d2044 | about 150 of 246 (all wrong) | a few re-renders; unit cut-outs; pairs; merge; tests |
| G3 | worktree-agent-af4f09a5150776660 | 65a1598f | about 77 of 255 (all wrong); clock helpers use clock_svg | 76 lessons to re-render (check Exit 2 fits); pairs; tests |
| G4 | worktree-agent-a144b352413d1e275 | 7238dc9b | wrong rows, protractors, about 25 misleading, pairs | clocks uncommitted; about 26 misleading rows; tests |
| G5 | worktree-agent-a854b595383a6088e | dd2acb61 | about 60 rows (all wrong), 6 assessments, pairs | 3 re-renders; 2 rung assessments |
Pushed (Tim, 4 Dec) as picture-fixes-k, picture-fixes-g1 ... picture-fixes-g5; not merged.

## G2: left
- 26 after pictures still wrong, mostly sheet drawings that stay small because the sheet renderer caps picture size (jugs, rulers,
  dials, line plots, meter stick, sort tables, clocks); 2 board items need a player change (no scale or chart on the board).
  Full list: the G2 eye-check report (lesson / place / what is wrong) is summarized in this list's categories.
- G2 length-and-perimeter assessment (G2.MD.1): main's rebuilt copy kept; re-run it from the picture-fixed defs later.
- About 40 warm-up and check clocks are still 21 to 33 mm on paper (box size set by the sheet renderer).

## G1: left
- About 60 No-writing hold-up boards show no picture: the one-line `nopencil.js` fix for the player owner (see Questions).
- 31 paper clocks under 3.5 cm (render_sheet caps picture height; another session owns it); `key=True` not yet on time slides.
- "Too small on paper" and slide layout rows the generators control; shared patterns 1 to 6 skipped.

## K: left
- Clocks under 3.5 cm on paper (rows 93 to 96) in tell-the-time-to-the-hour, -half-hour and hours-minutes-and-seconds sheets and
  Extra: the sheet renderer sets their size from page fit (another session owns it). The clocks themselves now use clock.py.
- Rows 13, 32, 55, 104, 105 only partly fixed for the same reason. Shared patterns 1 to 5 skipped (about 40 rows).
- Riyals rename (Tim's answer) not done yet: k-recognise-notes-us-dollars-cents.
- Question: row 90, take-away "5 cubes take away 4 cubes" reworded, picture kept: please confirm.

## Questions for Tim (from the PK4 work; recommendation first)
1. Player (for the player owner): hold-up boards show no picture (`nopencil.js`, one line); tools and banners stay open after a slide
   change; number cards printed in a picture show again above the tap tiles; the pattern maker can't show the lesson's own things
   (banana, pear, clap/jump, shell/feather); the pattern blocks have no circle or long rectangle; the Position tool is a table only.
   Recommend the player owner takes all six.
2. The older `_pk_b3.scale()` balance still stands objects on the pan rim: recommend switching it to the in-pan placement.
3. The "1 dot" No-writing card draws a bigger dot than the 2 and 3 dot cards: recommend one dot size (one line in `_np_pics`).
4. pk-represent-9-and-10: the new Exit repeats its You Do star item: recommend keeping it (or 10 counters).
5. PK assessment headers still say "Unit test" / "Strand test", and some cards use inner "1. 2." numbering: recommend the wording
   session takes both.
