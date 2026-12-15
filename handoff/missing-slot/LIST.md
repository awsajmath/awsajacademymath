# M13 missing slot: every affected item (scan of 11 Dec 2026, branch m13-build)

Tim's decision (option B): in every sequence or counting pattern with a missing number, the answer box sits IN the
sequence at the missing place ("4,000, 5,000, 6,000, [box]"; "35, [box], 45, 50"), on one line with the numbers, sized for
the answer's digits; no space before the comma after a box.

Scan: `python3 lessons/_kit/handoff/team/tests/missing_slot_scan.py [REPO_ROOT] --md --items handoff/missing-slot/items.tsv`
(every item, one row each: form, kind, grade, file, text, in items.tsv). Browser check:
`node lessons/_kit/handoff/team/tests/missing_slot_browser.js PORT --slides=.. --papers=.. --pslides=..` (see its header).

## Counts per form, kind and grade (the files on this branch: landed data from before M13)

| Form | Kind | Total | PK | K | G1 | G2 | G3 | G4 | G5 | diagnostic | rung |
|---|---|---|---|---|---|---|---|---|---|---|---|
| assessments | middle | 8 |  | 1 | 6 |  |  |  |  |  | 1 |
| assessments | trailing | 20 |  | 8 | 4 | 3 |  |  |  | 5 |  |
| fluency bank | middle | 201 |  |  | 100 |  | 101 |  |  |  |  |
| fluency bank | seq fact, old data (no slot in text) | 348 |  | 348 |  |  |  |  |  |  |  |
| fluency bank | trailing | 109 |  |  | 60 |  | 49 |  |  |  |  |
| papers | blank in the question words (no box) | 3 | 1 | 2 |  |  |  |  |  |  |  |
| papers | middle | 566 |  | 65 | 143 | 140 | 218 |  |  |  |  |
| papers | seq fact, old data (no slot in text) | 504 |  | 504 |  |  |  |  |  |  |  |
| papers | trailing | 287 |  | 51 | 69 | 90 | 77 |  |  |  |  |
| sheets | middle | 15 |  |  | 4 | 1 | 6 | 3 | 1 |  |  |
| sheets | trailing | 97 |  | 11 | 36 | 26 | 5 | 14 | 5 |  |  |
| slides | middle | 13 |  | 8 | 3 | 1 |  | 1 |  |  |  |
| slides | stray space before comma | 131 |  | 5 | 19 | 16 | 21 | 36 | 34 |  |  |
| slides | trailing | 163 |  | 69 | 59 | 23 | 3 | 5 | 4 |  |  |
items: 2465 -> handoff/missing-slot/items.tsv

Kinds:
- **trailing / middle**: the blank at the end of the sequence, or inside it. Slides, sheets and assessments already had the
  box in the text; the layout is what changes (see below). Papers: the answer line already had ___ in place.
- **seq fact, old data (no slot in text)**: K quick facts "20, 30, 40," with the box printed apart (warmup/fluency.py skip
  facts). After the re-render they carry `display: "seq"` and `answer_line: "20, 30, 40, ___"` (504 in the K papers, 350 in
  fluency/K.json, counted on the scratch re-render).
- **stray space before comma**: "[box] , 45" in slide HTML (render_html.plain put spaces round every box marker). 131 places
  (also answer lists "[box] , [box]" and points "( 6 , [box] )").
- **blank in the question words (no box)**: 3 exit-ticket prompts with "___" in the words (k-the-number-line-to-50 exit 1
  and 2, pk-continue-patterns-beyond-10-10-13 exit 1). NOT fixed in this pass: they come from the lessons' exit data (one
  has a picture with its own slots, one is oral "Say what comes next"). Left for a follow-up.

The scope count (/tmp/scope/counts/m13_counts.txt) counted each box and only sequences with 2 numbers before the blank;
this scan counts each problem once and also counts "35, [box], 45" (1 number before), so papers "middle" is 566 here.

## Where each form is fixed (source, not output)

| Form | Fix | Live on merge without re-render? |
|---|---|---|
| Slides (all grades) | lessons/player/player.js seqGlue: the run of numbers and boxes is one no-wrap piece; space before a comma after any box dropped | yes |
| Slides, source | lessons/_kit/render_html.py plain(): no space between a box marker and the comma after it | at the next render_site.py |
| Papers (warm-up, homework, exit, fluency rows, assessments in the paper player) | lessons/paper/paper.js seqSplit, seqFact, seqWrapDom + .pp-seq CSS (paper.js PRINT_CSS, paper.css); old K data ("20, 30, 40," with no answer line) drawn the new way too; a work line "2, 4, 6," followed by a line with only its box joined | yes, BUT 70 landed K papers (53 warm-ups, 17 homework) then print on 2 pages (shrunk text) until K is re-rendered: re-rendered, 1 of 238 K warm-ups is 2 pages |
| K quick facts, source | lessons/_kit/warmup/render.py _fact_item: form seq gets display "seq" and answer_line "a, b, c, ___" (fluency.py unchanged: it only makes the numbers) | at the next warmup.render / warmup.ladder |
| Paper fit model | lessons/_kit/warmup/fit.py: seq_split, seq_fact, _seq_items, Card._seq_wh (the run is one unbreakable piece, the card widens) | used by the next render |
| Work lines with the box in its own paragraph | 4 defs: k_make_equal_groups_grouping, k_understand_20, g2_subtract_2digit_from_3digit, g3_measure_estimate_mass_liquid_volume | at the next render |
| mental.py countgap | no change needed: it already writes "35, □, 45, 50" (the layout was the problem) | |
| Sheets, assessments | already inline in a no-wrap span (.u) | nothing to do |

## Browser check (Playwright, 1366 x 768, ?layout=aplus&bar=simple; box on the same line as, and next to, the last given number; nothing past its card)

| Sample | Boxes | Before: on the line | After: on the line | Overflow after |
|---|---|---|---|---|
| Slides: every K lesson + g1-10-more-10-less, g3-multiply-three-numbers, g1-count-in-3s | 263 | 172 | 263 | 0 |
| K warm-ups (238 papers), landed data | 366 | 119 | 366 | 0 |
| K warm-ups, re-rendered (scratch) | 366 | n/a | 366 | 0 |
| fluency/K.json pages (36 levels x Core/Support), landed / re-rendered | 348 / 350 | 0 | 348 / 350 | 0 |
| g3-multiply-three-numbers homework, g1-10-more-10-less warm-up and homework (6 papers) | 5 | 2 | 5 | 0 |
| Paper player slides (3 papers) | 5 | 3 | 5 | 0 |
| All 1,108 landed papers with a sequence item | 1,394 | 956 | 1,394 | 0 |

Space before the comma after a box (slides sample): 1 before, 0 after.
