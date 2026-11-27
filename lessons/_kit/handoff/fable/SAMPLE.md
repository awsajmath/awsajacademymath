# The fixed sample: 26 lessons

Fable audits these lessons, in multiple passes each (JOURNEYS.md). The sample is fixed so the baseline ("before") and
audit v2 ("after") compare the same things. Every grade PK to G5, every tool family, the 3 best-tools pilots and the
known trouble spots. Open one at `http://127.0.0.1:<port>/lessons/<slug>/index.html` (serve the repo root).

`J` = has a scripted journey (`journeys/jNN-*.js`); the others run the 3 standard passes with
`node journeys/run.js --journeys none --lessons <slug>,...`.

| # | Slug | Grade | Topic / tools it exercises | Why it is in the sample | J |
|---|---|---|---|---|---|
| 1 | `pk-1-more` | PK | counting objects, dot cards, ten frame pieces | one of the 7 approved samples; PK pictures, big targets; pieces without windows | j03 |
| 2 | `pk-composition-of-4-and-5` | PK | part-whole with objects, fingers | early-years tools (planned countmat / partmat would serve it) | |
| 3 | `pk-compare-length` | PK | unit measure, compare | measurement for 4-year-olds; picture-only answers | |
| 4 | `k-part-whole-model` | K | part-whole, counters, ten frame, dot cards | **best-tools pilot**; support-card concrete + visual tools filled | j02 |
| 5 | `k-count-from-50-to-100` | K | hundred square, number track | one of the 7 samples; long counting range on a K screen | |
| 6 | `k-number-bonds-to-10` | K | ten frame two colours, rekenrek | no per-box warm-up notes (content gap list) | |
| 7 | `g1-add-across-a-10` | G1 | number line jumps, ten frames, make 10 | You Do pop-up was cut off (fixed 27 Nov, regression watch) | j04 |
| 8 | `g1-recognise-tens-and-ones` | G1 | bundles, rods, place value | G1 place value before the hundreds bucket | |
| 9 | `g1-unit-fractions` | G1 | fraction bars, shapes, whole ring | first fractions; blue whole ring | |
| 10 | `g1-choose-notes-and-coins` | G1 | money (QR notes, dh coins) | Qatari money tool; G1 amount rules (all dh or all QR) | j05 |
| 11 | `g2-hundreds` | G2 | **bundles + hundreds bucket**, place value chart, number line 0-1,000 | new bucket (27 Nov); number line too narrow (hlfix); no best tools yet | j01 |
| 12 | `g2-hundreds-tens-and-ones` | G2 | place value chart, bundles, part-whole | no per-box warm-up notes; HTO exchange | |
| 13 | `g2-the-3-times-table` | G2 | arrays, equal groups, number line, multiplication chart | one of the 7 samples; multiplication | |
| 14 | `g2-tell-the-time-to-5-minutes` | G2 | clock (drag hands) | time tool: dragging hands on touch | j06 |
| 15 | `g2-draw-bar-charts` | G2 | bar graph / picture graph, tally, data table | data tools | j13 |
| 16 | `g2-measure-in-centimetres-and-millimetres` | G2 | ruler | measurement on a ruler (true size not possible on the board) | j15 |
| 17 | `g3-fractions-on-a-number-line` | G3 | number line in fractions, fraction bars | **best-tools pilot**; planned `doublenumberline` / `fractionstrips` chips | j07 |
| 18 | `g3-understand-improper-fractions` | G3 | mixed numbers (squares / circles), double number line, money | known trouble: "double number line" wording vs one line; money box | j14 |
| 19 | `g3-tenths-as-decimals` | G3 | decimal grid in **tenths** (grid 10), pvchart, number line 0-1 | Tim's "not smooth" decimal model example: must open in tenths | j16 |
| 20 | `g4-add-tenths-and-hundredths-rename-tenths-as-hundredths` | G4 | **decimal grid tenths ↔ hundredths**, fraction bar | Tim's example exactly: switching 10ths → 100ths, remembering it | j08 |
| 21 | `g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model` | G4 | grid / area tiles, column method | planned `areamodel`; column method beside a model | j09 |
| 22 | `g4-divide-a-4-digit-number-by-a-1-digit-number` | G4 | column method (DMSB), place value chart | the column tool (step by step / manual); sampled in 27 Nov QA | j10 |
| 23 | `g5-multiply-fractions-by-fractions` | G5 | fraction bars, grid, planned area model | **best-tools pilot** | j11 |
| 24 | `g5-solve-multi-step-problems` | G5 | bar model, number line | one of the 7 samples; multi-step with work grids | |
| 25 | `g5-volume-of-composite-solids` | G5 | 3D shapes, volume explorer | tools3d: 90° turns, no perspective, heavy SVG | j12 |
| 26 | `g5-angles-in-a-triangle` | G5 | protractor, angle | rotate / drag on touch | |

Plus, for the smoke test only: `g2-hundreds` and `k-part-whole-model` (1 pass each at 1366×768).

## How the sample was chosen
- **Every grade**: PK 3, K 3, G1 4, G2 6, G3 3, G4 3, G5 4.
- **Every tool family**: counting / early number (objects, dot cards, ten frame, rekenrek, fingers), place value
  (bundles + bucket, rods, pvchart), number lines (whole, fraction, decimal), fractions (bars, circles, mixed, whole
  ring), decimals (decimal grid tenths and hundredths), operations (arrays, equal groups, bar model, column method,
  area model), measurement (ruler, unit measure, clock, money), geometry (2D, 3D, volume, angles, protractor), data
  (bar and picture graphs, tally, tables).
- **The 3 best-tools pilots** (only lessons with a real ★ Best tools row and support-card tools today; elsewhere the
  row falls back to the first 3 guide tools, labelled "Tools").
- **Known trouble spots**: number line width (hlfix), highlight / zoom frame over problems and slide shrink (hlfix),
  decimal grid mode (Tim's example), improper-fractions wording, pieces with no window, lessons with no warm-up box
  notes or support cards (content gaps), long G5 problems that the fit-zoom shrinks.

## Before the full baseline
Stage 0 of PLAN.md assigns best tools to these 26 lessons. Re-check that each slug still exists
(`ls lessons/<slug>`) and that `data-best` appears in its index.html; if a slug was renamed, replace it here with the
same topic and say so in BASELINE.md.
