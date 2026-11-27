# PK4 "Identify a set": Check section QA (27 Nov)

Tim's screenshot (live player, Student sheet, Check A, page 1/2) circled the Check section: "something looks wrong with this not sure
what it is, check if other lessons have this error". Branch `fix-pk-set` (from `drafts-w09`).

## What was wrong (lessons/pk-identify-a-set/, slides + sheet, compared with sheet.pdf)

| # | Defect | Root cause | Fix |
|---|---|---|---|
| 1 | Check A: the sandwich is a plain beige triangle with one green line. Children read it as a shape (in a PK shapes/sets block). | `_sandwich` in `defs/_pk_a.py` (shared `MORE` picture set) draws `_tri(...)` + a line. | **Not redrawn here.** The coordinator handed picture quality to the image helper (full overhaul of the picture library), so this branch only lists the weak pictures (section "For the image helper" below). A layered sandwich redraw was tried and then reverted. |
| 2 | Check B: the yellow target cup sat in the same row as the 3 choices (apple, cup, mug) with about the same gap, so it read as a 4th choice. (The "clipped" look in the screenshot did not reproduce at 1024, 1180, 1500 px wide; the sweep found no clipping in this lesson.) | `find_side` in `defs/_pk_b1.py`: `side(target, choose(...), gap=44)`. The same pattern was written out by hand in 3 other lessons. | New shared helper `apart(target, choices)` in `defs/_pk_a.py`: target, a dashed divider, then the choices together on a grey tray. Used by `find_side` and by pk-explore-sorting-techniques (warm-up 3), pk-give-instructions-to-build (Check B) and pk-compare-circles-and-triangles (We Do 1 and 2). |
| 3 | Guide "★ Best tools", rank 1 showed "Lunch things: apple, drink", which is the set-up label, not the tool. The "Tools:" chips did the same. | Player: `bestName()` returned `cfg.label` before the tool name (player.js); the Tools row (player.js, dock.js) and the print text (nav.js) did the same. | The button names the catalogue tool ("🍎 Picture counters"). The set-up label becomes a small second line (`.gbsub`) and the tooltip. In print it reads "Picture counters (Lunch things: apple, drink)". |
| 4 | The 💬 feedback chips sat on the cells' top-left border, and in a 2-column row the right cell's chip sat on the left cell's border, next to the A/B badge. This is the "badges overlap the borders" look. The A/B badges themselves are inside the cells. | Player `fbSheetMarks()` put the chip at the cell's top-left corner, shifted outside it (`translate(-100%)`). It also never moved the chip after `remapHtmlPage()` re-measured the cells. | The chip now sits inside the cell's bottom-right corner (player.js plus one css rule). It follows the re-measured cell (19 lessons have a stale `sheetMap` bottom). |
| 5 | Purple Check header straight under the warm-up pictures | Not a defect. The sheet HTML has the same 2-3 mm gap as `sheet.pdf` (compared page 1 PNG to the player). | none |
| 6 | Seen while checking: on the "Warm-up answers" slide, a long answer ("= the red balloon (in the middle)") wraps onto the balloon pictures. | `.aval` answer line on the answer slides (renderer/player CSS) | Not fixed here (wider change). Suggested as a separate task. |

## Detectors (lessons/_kit/handoff/team/qa/pkset/)

* `sweep.js`: Playwright, every lesson folder (935). Serve the repo root, then `node sweep.js PORT REPO OUT.json [slugFilter] [--workers=8]`.
  * (a) **bestname**: fills every `.gbest`/`.gstool` in the guide notes with the player's own `bestFill`, then checks that the visible name is the catalogue tool name.
  * (b) **clip**: picture content past its svg viewport (ignores clip-path/mask; text is checked on width only), picture spilling over its rounded card frame, svg wider or taller than its sheet cell.
  * (c) **target**: yellow `#fff7d6` target card in one row with choice cards, with no divider and a gap not clearly bigger than the gap between the choices.
  * (d) **badge**: sheet `.num` and slide `.badge` crossing their cell border. The player's 💬 sheet chips are measured live on a cell border or on another cell.
* `detect_primitive_pics.py` (e): imports every picture helper in `defs/_*.py` (`f(kind, cx, cy, s, col)` with `kind == "..."` branches, and `{kind: f(cx, cy, h, col)}` registries), draws each kind and flags pictures that are one bare primitive. HIGH = a polygon, or a box or disc with no marks. low = a round thing with a stem or shine. For each flagged kind it lists the lesson defs that use it outside geometry lessons. Run: `cd lessons/_kit && python3 handoff/team/qa/pkset/detect_primitive_pics.py 2>/dev/null`.
* `clip_review.txt`: the (b) list after this round, worst first, for review.

## Counts, all 935 lessons (before = drafts-w09 at 9445463a; after = this branch)

| Class | Before | After |
|---|---|---|
| (a) best-tool button showing a set-up label as its name | 441 buttons in 27 lessons (of 20,406 buttons) | **0** |
| (b) picture cut by svg viewport | 407 in 93 lessons | 407 in 93 lessons (none in the lessons touched here; see below) |
| (b) picture spilling over its card frame | 1 (1 lesson) | 1 |
| (b) picture wider than its sheet cell | 0 | 0 |
| (c) target not set apart from the choices | 15 pictures in 6 lessons | **0** |
| (d) sheet `.num` / slide `.badge` across the cell border | 0 / 0 | 0 / 0 |
| (d) player 💬 sheet chip on a cell border or neighbour | 16,481 chips, all 935 lessons | **0** |
| (e) HIGH bare-primitive object pictures used in non-geometry lessons | 5 kinds (21 lesson refs) | 5 kinds. Listed for the image helper, not redrawn here. |

(b) is not part of this lesson's defect. The 407 cuts are mostly in G1 to G5 chart and pictogram helpers and bar-length pictures; 172 cuts in 29 lessons are over 10 px.
Confirmed real example: g2-compare-lengths, Learn slide: "2 m = 2" (the "00 cm" is cut), and a literal "&gt;" on the same slide.
Suggested as a separate task with `clip_review.txt`.

## Re-rendered (render_site.py, then `git checkout -- lessons/index.json`)

PK_Identify_a_set, PK_Match_pictures_and_objects, PK_Sort_objects_to_a_type, PK_Explore_sorting_techniques, PK_Give_instructions_to_build,
PK_Compare_circles_and_triangles. These are the lessons that use the target / choices layout.
The affected set came from hashing every lesson dict before and after the def changes; only these 6 changed.
Gate `P.check(x)+P.fractions(x)`: empty for all 6.

## For the image helper: weak or primitive object pictures (not redrawn in this branch)

`detect_primitive_pics.py` output is saved in `pkset/primitive_pics.txt`. HIGH means the object is drawn as ONE bare primitive:

| Kind | Helper | Looks like | Lesson defs using it outside geometry |
|---|---|---|---|
| sandwich | `defs/_pk_a.py` `_sandwich` (MORE) | a beige triangle with one green line (Tim's screenshot, Identify a set, Check A) | pk_identify_a_set, pk_create_sorting_rules, pk_order_and_sequence_time, pk_sort_objects_to_a_type, g4_read_and_interpret_tables. Keep a triangle top face for pk_shapes_in_the_environment and pk_select_shapes_for_a_purpose, which use "a sandwich is a triangle". |
| bread | `defs/_yb07.py` `item("bread")` | a plain rounded box | g3_correspondence_problems, pk_order_and_sequence_time, pk_talk_about_time |
| egg | `defs/_pk_b10.py` `draw("egg")` | a bare ellipse | g1_interpret_pictograms_1_1, g1_interpret_pictograms_2_5_and_10, g1_use_arrays, g3_correspondence_problems, g5_recipes, pk map lessons |
| beanbag | `defs/_k_w10.py` `kpic("beanbag")` | a rounded box with dashed stitching | pk_compare_amounts, pk_compare_mass, pk_find_0_to_5 |
| gap | `defs/_pk_b10.py` `draw("gap")` | a blank rect. It is a placeholder, not an object, so it is probably fine. | |
| low: apple, spoon, date, marble, stone, suitcase, jewel, roundsign | see primitive_pics.txt | a circle, ellipse or rect with 1-2 marks | acceptable silhouettes; review with the rest |

Tim's other example, the cow ("blob body, 2 stick legs, circle head"), is `defs/_k_w13.py` `pic("cow")`, used by 10 lesson defs.
The detector only catches bare primitives, not low-detail animals, so the image helper should review every kind in `_k_w13.pic`,
`_k_addition.icon`, `_k_w10.kpic`, `_pk_a.pkpic`/`MORE` and `_pk_b1.NEW` by eye.

## Player regression

The player change touches every lesson. 43 lessons spread over PK to G5 were loaded on the base and on this branch: slides stepped, sheet view, problems
stepped. Both gave 0 JS errors and the same 403 tool buttons and 775 sheet chips. Not touched: lessons/player/aplus*, lessons/player/tk/*.

## Final sweep line (this branch, all 935)

    (a) best-tool name != tool name : 0 lessons, 0 buttons (of 20406)
    (b) clipped pictures : viewport 93 lessons (407), frame-spill 1 lessons (1), cell 0 lessons (0)
    (c) target not set apart : 0 lessons, 0 pictures
    (d) badges on cell borders : sheet .num 0 lessons, slide badges 0 lessons, player 💬 chips 0 lessons (0 chips)
    errors: 0
