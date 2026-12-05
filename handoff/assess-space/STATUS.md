# assess-space: assessment white space (NEXT_JOBS 1f)

Branch `assess-space`, cut from origin/main 6e5fdaab3, merged with origin/main 9b40cac57 for the tests. Tim (5 Dec night): "there is still a lot of wasted white space
above the problems that could be used." Layout only: every item is unchanged.

## What changed

1. **Standard chip on the prompt's line, top right.** The chip (e.g. 4.NBT.A.1) used to sit on its own line under the
   prompt. It now floats at the right end of the prompt line. 3,834 chips on student pages and 3,834 on keys moved;
   4 cells with no prompt line keep the chip on its own line. On a key the red answer note keeps the line under the
   prompt to itself (it never sits over the answer boxes).
2. **No gap above the picture.** A picture now sits right under the prompt (top of its box, no 1 mm top margin), not
   centered in the middle of its box.
3. **Height given to the pictures.** Every picture was grown again to fill its box (the builders' own step,
   `render_sheet_weasy._picture_sizes`), so the height of the old chip line goes to the pictures.
4. **Hop charts at full size, no other picture shrinking.** On every page with a hop shift chart the growing blocks
   are re-shared from their natural heights: the chart gets at least its full size (the old chart's scale, as
   hops_reflow.py defines it) and every other picture at least the size it had before hops_reflow.py shrank it. The
   room left is shared out equally. Only where a page could not hold that did the last problem move to the next page.
   - G4 Multiplication and Division rung **post**-assessment, page 1: hop chart 227 px (full), item 2 column grid
     146.8 px and item 3 area model 146.8 px, both back to their size before hops_reflow (they were 106.7 px on main).
     No item moved; still 3 pages.
   - g4-multiplication-and-division-a: all 24 charts (12 pages) at full size (423 px and 412 px tall; they were
     fitted at 266.5 px). The two charts cannot share page 1 at full size, so item 2 starts page 2 and the
     items after it move along. A problem alone on its page takes at most half a page, as the builders do.
   - The other hop pages (g4-place-value, g5-place-value, rung-counting-place-value-g5, strand-counting-place-value,
     rung M&D G4 pre): charts at or above full size; other pictures at or above their pre-hops_reflow size.

Applied to every assessment page in lessons/tests: unit (PK4 to G5, 3 pacings, pre and post), rung, strand, student
pages and keys: 1,236 pages (618 student, 618 keys). Not touched: lessons/tests/strand-measurement, the diagnostic,
the old place value pilot pages (pre/post), the CPV quizzes, slides and the Steps player.

### Where
- `lessons/_kit/assessment_space.py` (new): the pass on the built pages (steps 1 to 4), `--pdf` re-prints from the same
  layout, `--pages OLD_ROOT` writes changed page counts into items.json, lessons/tests/index.json and the review
  pages, `--items-check OLD_ROOT` is the items proof below. Steps 1 to 3 can run again; step 4 (`--hops PRE_REFLOW
  PRE_SWAP`, the trees `git archive 29c7810a5^ lessons/tests` and `git archive 088277a56^ lessons/tests`) runs once
  on main's pages, each student page before its key (a key takes its student page's page plan).
- Generators: `render_unit_test.py` (unit and rung assessments) builds the chip on the prompt line (keys: the answer
  note on its own line under the prompt, `.ccssl.kline`) and the CSS for it and for pictures at the top of their box;
  `render_strand_test.py` gets the picture CSS (strand assessments have no chip).

## Counts
- Pictures: 7,086 on 1,236 pages; 3,497 bigger than on main.
- Smaller than main: 83. Student pages: 2 pictures by 2 px or less (0.5 mm; pk-patterns-position-maps standard-pre
  item 6, where the long prompt now wraps beside the chip, and strand-statistics-data A item 3). Keys: 81, 65 of them
  by more than 3 px (median about 6.7 px, 1.8 mm; most 26.9 px, 7 mm): keys whose red answer note is a stacked
  fraction (G3 to G5 fractions, some measurement and geometry keys). On main those key pictures were sized before the
  note was moved under the prompt and ran past their box; now they fit the box under the note.
- Overflow: no new overflow. 45 key pages flag content past the page body, each on the same page as on main (the
  existing key notes); no student page overflows.
- PDFs: 1,236 re-printed from the new HTML (students and keys with their teacher notes).
- Paper cut-outs: re-cut for 141 assessment folders (4,097 items, 0 problems); 4,091 PNGs changed.

## Page count changes (7 assessments, the only ones)

| Assessment | Student PDF | Key PDF |
|---|---|---|
| g4-multiplication-and-division-a essential pre | 2 -> 3 | 4 -> 5 |
| g4-multiplication-and-division-a essential post | 2 -> 3 | 4 -> 5 |
| g4-multiplication-and-division-a priority pre | 3 -> 4 | 6 (answer pages 3 -> 4, teacher notes printed tighter) |
| g4-multiplication-and-division-a standard pre | 3 -> 4 | 6 (as above) |
| rung-multiplication-division-operations-g4 pre | 3 -> 4 | 6 -> 7 |
| strand-counting-place-value A | 6 -> 7 | 9 -> 10 |
| strand-counting-place-value B | 6 -> 7 | 9 -> 10 |

All within the caps (G4 4 pages, strand 10). The priority and standard post forms of g4-multiplication-and-division-a
keep 3 pages (items re-ordered over the pages, not changed). Written into items.json (`pages`),
lessons/tests/index.json (`pages`, `A_pages`, `B_pages`), unit-tests.html and rung-tests.html ("N / M pages").

## Items unchanged (proof)

`python3 lessons/_kit/assessment_space.py --items-check <git archive origin/main lessons/tests>`:

```
items.json: 162 identical, 3 differ only in layout fields (image, pages), 0 other
  layout only: lessons/tests/g4-multiplication-and-division-a/items.json        (pages, 4 forms)
  layout only: lessons/tests/rung-multiplication-division-operations-g4/items.json (pages, rung pre)
  layout only: lessons/tests/rung-statistics-data-g1/items.json               (image: the re-cut now points 2 pre items at their paper cut-out, as every other item already did)
```

Every other field of every item (prompts, answers, accepted forms, CCSS, numbers, choices, sources) is identical.

## Screenshots (Chromium, deviceScaleFactor 2, page 1 of the HTML)
- `g4-multdiv-rung-post-p1-before.png` / `-after.png`: G4 Multiplication and Division rung post-assessment.
- `g4-multdiv-a-standard-pre-p1-before.png` / `-after.png`: g4-multiplication-and-division-a hop page (chart at full size).
- `k-addsub10-standard-pre-p1-before.png` / `-after.png`: Kindergarten unit assessment.
- `g2-addsub-standard-post-p1-before.png` / `-after.png`: Grade 2 unit assessment.

## Tests (on the merge with origin/main 9b40cac57, repo served with python3 -m http.server 9237 / 9238)

| Test | Result |
|---|---|
| menus / lessonlist / paper_player / papers_land | 110/0, 3057/0, 134/0, 8156/0 |
| home / guide_tabs / probsteps | 167/0, 660/0, 228/0 |
| fullscreen_link / station_timer / regen_buttons | 77/0, 87/0, 110/0 |
| check_guide3.py | 935 lessons, 21,352 slides: 0 failures |
| escape_scan_test.py | 4,229 pages, 0 failed |
| publish.py --check | OK (0.879 of 1 GB) |

(station_timer and regen_buttons were run again on port 9238: the first server stopped at its time limit mid-run.)

## Questions for Tim
1. g4-multiplication-and-division-a: each hop chart at full size is about 112 mm tall, so items 1 and 2 now have a page
   each (2 to 3 pages essential, 3 to 4 priority and standard pre). OK, or would you rather a slightly smaller chart
   and the old page count?
2. Keys with a stacked-fraction answer note: their pictures are up to 7 mm smaller than before (they now fit their box).
   OK for the teacher's copy?
