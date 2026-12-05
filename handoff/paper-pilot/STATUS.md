# paper-pilot: status

## K and PK4 slides (5 Dec): DONE
- After cpv-lesson-fixes landed: rollout_boxes.py SLIDES_ONLY=1 k- pk- (229 lessons, 307 slides), warmup_inplace.py
  (19 lessons). Single slide boxes with a 2+ digit answer: K 0, PK4 0, G1-G5 0. check_guide3 0; tests green.
- Known, not from this branch: on main, 107 K/PK4 warm-up cells have a picture reaching past the card edge (wzoom.js
  check); worth a picture pass.

## Slide boxes and warm-ups (Tim, 4 Dec, late): G1-G5 DONE
**Done (paper-pilot, on top of main)**
- Every number answer on a G1-G5 slide is a joined box: single boxes with a 2+ digit answer G1 284 -> 0, G2 419 -> 0,
  G3-G5 20 -> 0 (lessons/_kit/scan_slide_boxes.py). Slide counts unchanged.
  rollout_boxes.py SLIDES_ONLY=1 (sheets untouched; slides paired by part and bar title); slide_boxes_inplace.py for
  slides whose wording was edited after publishing (published words kept).
- Check badges numbered 5, 6, 7 in G1 and G2 too; guide3 Check answers follow (guide3_check_numbers.py).
- Warm-ups (Tim's 3 times table screenshot), in the builder (render_html) and on the published G1-G5 warm-ups
  (warmup_inplace.py, 454 lessons): the shared clock (clock.py, blue hour, red minute) beside its choices, 190 px = 53%
  of the card (the card's padding, badge and instruction line take the rest; 70% would make the player shrink the
  whole cell); "Circle the time: 2 o'clock or half past 2?" -> "Circle the time." + choices in circle boxes (Check
  slides too, from the builder); a warm-up line with no answer box gets the joined box beside its picture when the
  sheet has one number box and the answer is that number (never a fraction).
- Before/after: handoff/paper-pilot/warmup-before-* and warmup-after-* (g2-solve-one-step-word-problems-using-bar-models,
  g1-10-more-10-less, g2-the-3-times-table).
- Checks: check_guide3 0; menus 110/0, lessonlist 3057/0, paper_player 134/0, paper_pilot 952/0; every changed warm-up
  and Check slide: nothing outside its cell (wzoom/wshot checks).

**Next**
- K (113 single boxes left) and PK4 (0 now): only after cpv-lesson-fixes lands its K/PK4 re-render on main. Then:
  `SLIDES_ONLY=1 python3 lessons/_kit/rollout_boxes.py -j 4 k- pk-`, `slide_boxes_inplace.py k- pk-`,
  `warmup_inplace.py k- pk-`, `guide3_check_numbers.py`, check_guide3, scan_slide_boxes.py k- pk-, the tests.
- After any main merge that brings re-rendered G1-G5 pages: run the same three tools on those lessons (idempotent).

## Coordinator round (4 Dec, late): merge fixes
- Merged origin/main twice (lesson errors, then picture-fixes PK4). PK lessons and PK guide3 entries are main's
  (this branch now has 0 differences from main in lessons/pk-* and lessons/guide3/pk-*).
- lessons/tests/strand-measurement is main's (the earlier diff was the joined-box redraw, not only the font link).
- guide3: Check answers listed by their new numbers (5, 6, 7 on from the warm-up) in 422 lessons, each file kept in
  its own layout; check_guide3.py reads You Do answers from `<li class=...>` too (main has the same fix); 3 lessons
  whose You Do is one problem per slide get one entry per slide (G2 hundreds, tens and ones; G3 round to the nearest
  10; G5 round any integer). check_guide3: 935 lessons, 0 failures.
- Strand assessments addition-subtraction and fractions-decimals-percentages re-rendered from the merged defs
  (render_strand_test.py: 0 FAIL), fonts linked, joined boxes, PDFs re-printed.
- Note: g5-round-any-integer You Do now has 1 problem (the other 2 moved to Extra Practice by the cpv builder).
- Tests (port 8978): menus 110/0, paper_pilot 952/0, check_guide3 0 failures.

## Where it stands (4 Dec, evening; stopped at the coordinator's request, usage limit)
**Done**
- Joined digit boxes rolled out to **G3, G4, G5**: lessons (sheets, Extra Practice, slides) and assessments (unit, rung,
  and the FDP strand for the hop charts). Scans: 0 plain boxes left where the answer is a known number (G4, G5; G3:
  10 slide blanks with several numbers left, see below).
- Tim's review of the G5 FDP rung key: decimal answers get a blank circle on every divider (0.42 x the box; the key and
  the slide Answer step fill the right one red; whole-number answers in decimal problems get blank circles too); big
  bold commas; given decimals with a bold round point; place value chart point about 3x; old arrows redrawn as hops
  (hops_swap.py, keys show the answer row); key Answer notes off the boxes; footers wrap; slide Answer step fills the
  digits in red and the answer card goes when the boxes show the answer.
- Generators: rung title without the grade; "Tens: [ ]" sentences and readable answer notes (G5 place value defs);
  full column names in decimal charts when they fit, bigger decimal counters, bigger chart point.
- G3-G5 pages link the site fonts (unembed_fonts.py: 1,357 pages, 125.7 MB saved); 1,361 PDFs re-printed.
- Merged: origin/main (CPV lesson fixes, assessment player, us-titles-wording, lesson errors, clock) and
  origin/cpv-lesson-fixes (it uses this branch's slide boxes). Conflicted CPV and lesson-error lessons redone from
  main's pages with rollout_boxes.py.
- Tests (port 8978): menus 110/0, paper_pilot 953/0 (updated for the circles), checker 2082/0.

**Not done / known**
- cards_test: 26936 passed, 34 failed, all PK4 pages (pk-1-less, pk-continue-patterns..., pk-conceptual-subitising...):
  their defs changed in the cpv-lesson-fixes merge and the pages are not re-rendered yet (K and PK4 lessons belong
  to cpv-lesson-fixes).
- The G5 FDP rung assessment is NOT re-rendered with the generator fixes yet (title, "Tens: [ ]", notes, headings):
  run `python3 lessons/_kit/render_rung_test.py --strand fractions-decimals-percentages`, then answer_boxes.py
  --digits (students first, keys last), hops_swap.py, --points, --pdf, paper_cutouts.py; screenshot the key.
- 2 G4 lessons (decimals-up-to-2-decimal-places, measure-angles-up-to-180): sheets re-printed, slides still main's
  (the merged builder now makes one slide per You Do, so the slide count differs; rebuild those decks).
- Other chart helpers still draw the small decimal point (_cc_b3, _yb38, _yb50_money, _yb58, _pk_*).
- G3: 10 multi-number slide blanks (e.g. number line slides) left plain; cpv-lesson-fixes' map_blanks fixes these.

**Next (split agreed with cpv-lesson-fixes)**
- paper-pilot: G2 and G1 lessons, then the K and PK4 assessments (lessons for K and PK4: cpv-lesson-fixes).
  Use /tmp-free tools on the branch: rollout_boxes.py (-j 4 PREFIX, then --fill for "converted in place"),
  hops_swap.py, answer_boxes.py --digits / --points / --pdf (4 parallel parts), unembed_fonts.py --only, paper_cutouts.py,
  scan_boxes.py; layout checks against a baseline before each grade.

## Grade 4 rollout (Tim approved 4 Dec): DONE, waiting for the coordinator's go before Grade 5
- **Assessments:** 13 unit + 7 rung folders (180 papers). Answers the boxes lacked are read from each key's "Answer:"
  note; key digits red (also on strips main printed without them); PDFs re-printed (page counts unchanged); 701 Form
  cut-outs re-cut (0 problems).
- **Lessons:** all 150 G4 lessons (`lessons/_kit/rollout_boxes.py`). Sheets re-printed where the problems and words are
  unchanged (78), otherwise converted in place with the answers from the defs (72); about 2,400 slide sections rebuilt
  where only the boxes change; Tier 2 notes, tool data and main's content fixes kept; Check problems numbered 5, 6, 7 on
  sheets, slides and guide. Slide sizing is main's slide fill (my fit script was dropped).
- **Scan** (`lessons/_kit/scan_boxes.py g4-`): 0 plain boxes left where the answer is a known number. Left on purpose:
  word answers, boxes for <, > or =, fraction numerators/denominators, open answers, remainders ("5 r 2").
- **Checks:** no new layout faults on any G4 sheet, Extra Practice or assessment page; 16-deck slide sample at
  1366 x 768: nothing clipped. Tests: menus 110/0, paper_pilot 898/0, checker 2082/0, cards 26303/0.
- **Existing issue found (also on main):** on assessment keys the red "Answer: ..." note sits over the answer box in
  about 130 cells (e.g. converting units Q3). Not caused by the boxes; needs a key layout fix.
- Screenshots: `rollout-g4-sheet-partition-p1.png`, `rollout-g4-slide-number-line-7.png`,
  `rollout-g4-key-converting-units-p1.png`.
 (4 Dec, third account, session_013pHDnLusWSzzEaBohieenV)

**Pilot only. Do NOT roll out to all lessons until Tim approves these pilot pages.**

## Done
1. **Reviewed and fixed the WIP** from the stopped second account:
   - Per-digit boxes now use Tim's **joined dashed box** (DESIGN_RULES 1, Option 2) from `answer_boxes.JOINED_CSS`
     (merged branch `answer-boxes-joined` into this branch). The separate-box CSS and its gap widths are gone; widths
     re-measured for the joined box.
   - Fixed wrong answers in boxes: a box between two numbers ("47 [ ] 91", Write <, > or =) was getting a 2-digit
     number box; open answers ("Any number less than 48") were getting the example's digit count. Both now stay one box.
   - Multi-box lines now read right ("7,000 − [ ] = [ ]" → 6,000 and 1,000).
   - Boxes the answer pass missed (two facts side by side on one line) now get digit boxes too.
   - Choices inside a problem ("41 is less than / greater than / equal to 38", "Circle <, > or =") are **circled in
     place, no letters** (DESIGN_RULES 2). PK compare questions ("Circle the set with more") are circled in place too;
     other PK picture choices keep option 4 (letter bubble).
   - **Hands:** the WIP had no shared module. Added `lessons/_kit/hands.py` + `hands_data.json` (built by
     `hands_build.js` from the approved `handoff/mockups/hands/hands.js`). PK `hand()` (`defs/_pk_a.py`) uses it; tones
     take turns so a page is mixed.
   - Hops (variant 1b) in `pv_shift` were already right; checked by the test and on the G5 pilot page.
2. **Slides match the paper:** number-answer blanks on I Do, We Do, Exit, Extra Practice, You Do pop-ups, warm-up and
   Check slides draw the same joined box (same digit count), sized by grade; answer slides show the digits in red.
   Check problems are numbered on from the warm-up (5, 6, 7) on the slides and in the teacher guide.
3. **Pilot lessons** (one per grade) rendered with `python3 lessons/_kit/paper_pilot.py -j 4` into `lessons/_pp/<slug>/`
   (slides `index.html`, `sheet.html/.pdf`, `extra.html/.pdf`). The live lessons are untouched.
   PK4 compare size, K fact families, G1 compare numbers, G2 find 1, 10 or 100 more or less, G3 round to the nearest
   1,000, G4 round to check answers, G5 multiply by 10, 100 and 1,000.
4. **G4 place value assessments** (the one Tim saw): all 16 papers converted in place with
   `answer_boxes.py --digits` ("Round 453 to the nearest 10" is now 3 joined digit spaces; key digits red), PDFs
   re-printed (page counts unchanged), Form cut-outs re-cut (48 items, 0 problems).
5. **Wording:** "Pre-test", "Post-test", "Unit test", "Strand test", "Rung test" → "assessment" on the G4 place value
   papers and in the generators (`render_test.py`, `render_unit_test.py`, `render_strand_test.py`, `render_rung_test.py`).
6. Merge housekeeping: 30 assessment PDFs that conflicted between main and answer-boxes-joined were re-printed from the
   merged HTML; G3 place value, G4 statistics, perimeter and area, volume cut-outs re-cut.

## Tim's review fixes (4 Dec, via the coordinator)
- **Multi-box lines stay on ONE line** ("7,000 − [ ] = [ ]", "[ ] + [ ] = [ ]"): a number sentence with 2+ digit boxes
  never wraps; when it does not fit a half card, the card takes the full row (G4 sheet p4 item 3 fixed). The layout test
  now fails any such line split over lines.
- **Slides: boxes bigger and nothing clipped.** Digit spaces 1.5 x the text (G3 to G5, at least 70 px), 1.75 (G1, G2,
  85 px), 2 (PK4, K, 100 px) with vertical spacing; each problem slide's picture and answer lines are scaled to fill the
  slide below the prompt and never pass its edges (DESIGN_RULES "Slides: problems fill the space"; `FIT_JS` in the
  player page). Checked every slide of the 7 pilot decks at 1366 x 768: nothing clipped.
- **lessons/tests/strand-measurement:** the only changes on this branch are the joined-box redraw from
  `answer-boxes-joined` (one CSS line in A, A-key, B, B-key HTML, their re-printed PDFs and re-cut Form pictures). No
  wording or content change, so it is kept.

## Tests (port 8977)
- `menus_test.js`: 110 passed, 0 failed
- `paper_pilot_test.py 8977` (static + layout in Chrome): 898 passed, 0 failed
- `checker_test.py`: 2078 passed, 0 failed; `cards_test.py`: 26303 passed, 0 failed
- G4 place value layout check (16 papers): nothing clipped, no overflow, no split strips
- Wording scan of the pilot sheets: no "test", "TA" or em dashes

## Screenshots (handoff/paper-pilot/)
Per grade (`pk`, `k`, `g1` to `g5`): `<g>-sheet-p1.png` (warm-up and Check), `<g>-sheet-p<n>.png` (the page with the
most answer boxes), `<g>-slide-check.png`, `<g>-slide-problem.png` (1366 x 768). Plus `g5-sheet-hops-p2.png` (hops),
`g4-place-value-pre-p1.png` and `g4-place-value-pre-key-p1.png`.

## Left (after Tim approves)
- Roll out grade by grade. About 15,400 single number boxes with a known answer remain in 2,186 published pages, and
  about 21,000 slide blanks. Plan: `answer_boxes.py --digits` + `--pdf` + `paper_cutouts.py` for assessments (no
  re-render), and per-lesson slide/sheet updates in batches (a full `render_site.py` drifts content; don't).
- Swap the other hand drawers to `hands.py`: `_pk_b5.py`, `_yb01.py`, `_yb63.py`, `_yb26.py`,
  `g1_recognise_equal_groups.py` and wrappers, and `lessons/player/tk/fingers.js`.
- Key PDFs keep their teacher-notes pages as printed, so those pages still say "Unit test" until the next full key
  re-print.
- The wording fix on the other ~1,200 assessment papers (shared with `audit-assessments`; coordinate first).

## Questions for Tim (one at a time; each with a recommendation)
1. **Do the pilot pages look right** (joined boxes at 2.0 / 1.5 / 1.2 cm on paper, the same boxes on the slides, red
   digits on answer slides and keys)? *Recommendation: approve, then roll out one grade at a time, G4 first.*
2. **PK4 papers have no write-in boxes** (children circle or point; "Count the fingers" has no box). Add 2 cm boxes for
   PK4 number answers? *Recommendation: no boxes for PK4 (they show or circle); boxes from K up.*
3. **Circle in place vs letters:** choices inside a sentence and compare questions are circled in place with no letters;
   lettered A, B, C only for a list of possible answers at the bottom. *Recommendation: keep this split.*
4. **Open answers** ("Write any number less than 48") keep one plain box, because the digit count is the student's.
   *Recommendation: keep one box.*
