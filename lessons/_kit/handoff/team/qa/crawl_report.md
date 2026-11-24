# QA crawl report — site + every lesson

Crawled with Playwright (Chromium, one browser) on **drafts-w09** (`http://127.0.0.1:8765`) and **origin/main** (`:8766`).
Per lesson: load (no console/page errors, no 404s), step every slide to the end, ☰ Contents (3 jumps + Slides/Student sheet switch), 📄 Student sheet (PDF renders, page count = sheet.pdf, no blank pages), every tool button on every problem note (walked problem by problem with →: no JS error, tool panel or piece appears, no undefined/NaN), 🖨 Print → Teacher wording Cards and Table (and Extra Practice when offered), 📘 Guide → ▾ Expand all and 📖 Whole guide. Text checks on slides, guide and teacher wording: slash fractions a/b, $, ¢, cents, dollars, undefined, NaN, [object, TODO, literal HTML entities (&lt; &gt; &amp;). Files: index.html, sheet.pdf, extra.pdf, sheet.html, extra.html present and non-empty; index.json ↔ folders.
Machine-readable: `crawl_report.json` (same folder). Screenshots: `shots/`.

## Fixed on branch `crawl`

- Site (both branches had it): pressing Esc to close a 📎 paperclip popup or a standard-code popup ALSO left the grade page (the App's global Esc → home). The popups now stop the event. Fix in `lessons/_kit/patch_site_lessons.py` (idempotent, re-runs cleanly) and the same 2-line change applied to `index.html`; tested in Chromium on G1 Weekly Pacing (paperclip, standard popup, READY menu: Esc closes the popup and the page stays; plain Esc still goes home as designed). Commit d2b5526 on `crawl`.

## For the lead (not fixed here)

- **Lessons themselves are in good shape on drafts-w09**: of 348, all 345 that exist load with **0 JS/console errors and 0 404s**, every slide steps to the end, Contents jumps work, every student sheet renders with the right page count and no blank pages, every Teacher-wording Cards/Table print is generated and non-empty, and all 5,193 distinct tool buttons open with no error. The problems are content/text and linking, below.
- **Re-run the site relink** (`python3 lessons/_kit/patch_site_lessons.py index.html lessons/index.json`): drafts-w09's `index.html` links only 303 of the 348 lessons in index.json and 134 of 190 Extra Practice PDFs. Result on the site: 46 index.json lessons have no ▶ READY anywhere (e.g. g1-compare-number-sentences, g1-find-the-whole, g1-unit-fractions, g2-hundreds, g3-area-as-multiplication …), 153 READY popups miss the Extra Practice button, and paperclips for those lessons show no READY box. I checked that the patch runs cleanly and twice in a row on a copy ("linked 348"), but did not commit a relink because other sessions write index.html.
- **index.json ↔ folders (drafts-w09)**: `lessons/g3-represent-numbers-to-1000/` and `lessons/g4-add-two-mixed-numbers/` are in index.json with no folder (their READY buttons 404 on the site: 4 broken links). `k-subtraction-take-away-cross-out-how-many-left/` has only sheet.pdf/sheet.html (no index.html, no extra.pdf though index.json lists one); the full lesson seems to be the unlisted `k-subtraction-take-away-how-many-left/` (slug mismatch). 24 folders are not in index.json (list below; probably in-progress builds). `lessons/pk-deepen-understanding/extra.pdf` is listed but missing (404 from the READY menu).
- **Double-escaped symbols**: 19 lessons in drafts-w09 show literal `&lt;` `&gt;` `&amp;` to students (slides, key-word chips, guide, teacher wording) — e.g. g1-compare-numbers title slide “I can compare two numbers using &lt;, &gt; and =.” (screenshot `shots/ex_entity_g1-compare-numbers_title.png`). Cause: lesson data writes HTML entities (e.g. `_kit/lessons.py` line ~196 `Write &lt;, &gt; or =`, vocab “greater than (&gt;)”) and the renderer/player escape them again. Fix in the data (write plain < > &) or make the renderer not re-escape entities; needs a re-render of those lessons. List: g1-compare-numbers, g1-compare-objects, g1-order-objects-and-numbers, g2-solve-longer-by-problems-using-bar-models, g3-build-a-line-plot-from-inch-measurements, g3-describe-position-using-coordinates, g4-add-fractions-within-1, g4-common-factors, g4-customary-capacity-cups-pints-quarts-and-gallons, g4-decimal-sequences, g4-multiply-a-2-digit-number-by-a-2-digit-number, g4-multiply-and-divide-multiples-of-10-using-basic-facts-…, g4-short-division, g5-compare-and-order-denominator, g5-compare-and-order-numerator, k-compare-numbers-to-20, k-compare-numbers (+ crawler hits in the guide/teacher wording).
- **Slash fractions a/b** still show in 188 lesson/where combinations (G2–G5 slides, guide and teacher wording; e.g. g3-add-fractions-and-mixed-numbers “Split 3 2/5 into a whole…”, screenshot `shots/ex_slashfraction_g3-add-fractions-and-mixed-numbers.png`). The publish gate says no slash fractions; these lessons would fail it. Per-lesson examples in the report below.
- **Money ($, ¢, cents, dollars)** appears in ~90 lessons, mostly G1–G2 warm-up/challenge spiral items (“A dime is worth ___ cents”, “Each fruit is 10¢ cheaper”, screenshot `shots/ex_money_g1-10-more-10-less_warmup.png`) and some G3–G5 word problems. Flagged as asked; decide which are intended (2.MD.C.8 is a real standard).
- **Tools**: 147 lessons have no tool buttons on any problem note (G4 30, G2 28, G3 28, G1 24, G5 21, K 11, PK 5) — the README rule is 1–3 tools per problem. “Coming soon” (key not built) buttons: functionmachine (3 lessons), balance, factorpairs, coordgrid (1 each). All 5,193 distinct tool buttons that exist opened with no JS error.
- **No “▾ Expand all”**: shown wherever a guide note has chips; lessons without chip-style notes don't get it (counted in warnings).
- **index.json `slides` is stale** for 52 lessons (e.g. says 17, page has 20/21). Harmless for the site today but anything that trusts the count is off.
- **41 lessons have extra.pdf but no `extra` in index.json**, so the site never offers their Extra Practice (e.g. g1-compare-numbers, g1-count-faces-on-3d-shapes, g1-count-in-2s-5s-and-10s …); 118 lessons have no extra.pdf/extra.html at all and 106 no sheet.html.
- **My Teaching** needs sign-in; the crawler could not open it (not tested). Lesson Finder (STANDARDS page) works: “add” 23, “fraction” 27, “time” 8, “compare” 19 READY results, junk query 0, no errors. Note it finds lessons by title, not by standard code (“1.OA” → 0).
- **origin/main**: lessons render without the top bar (165 of 237 don't load player/nav.js, so no ☰ Contents / 🖨 Print / teacher-wording print) — expected until drafts-w09 is published. Main's site: 0 broken local links, all 237 lessons reachable from a READY. The Esc bug above is on main too.
- **main only**: g2-subtract-a-2-digit-number-from-a-3-digit-number — the student sheet viewer showed 4 of 5 PDF pages and page 5 blank (may be a slow render caught mid-way; the drafts-w09 copy is fine). Re-check after publishing.

## Counts — drafts-w09

- Lessons crawled: **348** · with errors (E): **3** · with text flags only or also (T): **130** · clean (no E/T): **215**
- Items: 7 errors, 421 text flags, 602 warnings
- Coverage: 6189 slides stepped, 13440 problem stops, 5193 distinct tool buttons opened (12423 tool-button sightings while walking problems), 1402 sheet pages rendered

### index.json ↔ folders (drafts-w09)

- index.json entries with no folder: ['lessons/g3-represent-numbers-to-1000/', 'lessons/g4-add-two-mixed-numbers/']
- lesson folders not in index.json (24): `g1-10s-on-the-number-line-to-100`, `g1-measure-in-metres`, `g1-recognise-the-equivalence-of-a-half-and-two-quarters`, `g2-count-in-50s`, `g2-equivalent-fractions-as-bar-models`, `g2-equivalent-fractions-on-a-number-line`, `g2-measure-in-centimetres-and-millimetres`, `g2-measure-in-metres-and-centimetres`, `g2-measure-in-millimetres`, `g2-metres-centimetres-and-millimetres`, `g3-describe-position-using-coordinates`, `g3-divide-by-10`, `g3-flexibly-partition-decimals`, `g3-partition-decimals`, `g3-plot-coordinates`, `g4-place-value-10-times-and-one-tenth-of-a-digit-s-value`, `g4-problem-solving-with-coordinates`, `g4-read-and-plot-coordinates`, `k-find-a-half-of-an-object-or-a-shape`, `k-measure-length-using-objects`, `k-recognise-a-half-of-an-object-or-a-shape`, `k-recognise-and-name-2d-shapes`, `k-sort-2d-shapes`, `k-subtraction-take-away-how-many-left`
- duplicate ids / paths: none / none

### Site (drafts-w09)

- Views crawled: 42 · buttons/toggles clicked: 736 · ▶ READY popups opened: 3416 · 📎 paperclips opened: 2190
- Links: 1065 local (each fetched), 12736 external (not fetched) · **broken local links: 4**
- Lessons reachable from a ▶ READY somewhere on the site: 302 · index.json lessons with **no** READY anywhere: 46
- JS/console/HTTP errors while browsing: 0
- ▶ READY popup problems: 153 (13 distinct)
  - READY menu missing Extra Practice: lessons/pk-1-more/ (×37)
  - READY menu missing Extra Practice: lessons/g1-add-two-2-digit-numbers-across-a-10/ (×16)
  - READY menu missing Extra Practice: lessons/k-20-30-40-and-50/ (×12)
  - READY menu missing Extra Practice: lessons/k-compare-numbers-to-20/ (×12)
  - READY menu missing Extra Practice: lessons/k-find-a-part/ (×12)
  - READY menu missing Extra Practice: lessons/g1-count-in-3s/ (×12)
  - READY menu missing Extra Practice: lessons/k-number-bonds-within-10/ (×11)
  - READY menu missing Extra Practice: lessons/k-fact-families-addition-facts/ (×10)
  - READY menu missing Extra Practice: lessons/k-count-from-50-to-100/ (×9)
  - READY menu missing Extra Practice: lessons/k-systematic-number-bonds-within-10/ (×8)
  - READY menu missing Extra Practice: lessons/g3-represent-numbers-to-1000/ (×5)
  - READY menu missing Extra Practice: lessons/g3-partition-numbers-to-1000/ (×5)
  - READY menu missing Extra Practice: lessons/g3-number-line-to-1000/ (×4)
- 📎 paperclip problems: 152 (63 distinct)
  - paperclip "Compare mass" matches a built lesson title but shows no ▶ READY box (×6)
  - paperclip "Double to 8 (find a double)" matches a built lesson title but shows no ▶ READY box (×5)
  - paperclip "The 2 times-table" matches a built lesson title but shows no ▶ READY box (×5)
  - paperclip "Solve addition and subtraction word problems within 1,000 using bar models" matches a built lesson title but shows no ▶ READY box (×5)
  - paperclip "Measure and estimate mass and liquid volume (g, kg, ml, l)" matches a built lesson title but shows no ▶ READY box (×5)
  - paperclip "Multiply by 10, 100 and 1,000" matches a built lesson title but shows no ▶ READY box (×5)
  - paperclip "Divide by 10, 100 and 1,000" matches a built lesson title but shows no ▶ READY box (×5)
  - paperclip "Missing number problems" matches a built lesson title but shows no ▶ READY box (×4)
  - paperclip "Compare number sentences" matches a built lesson title but shows no ▶ READY box (×4)
  - paperclip "Unit fractions" matches a built lesson title but shows no ▶ READY box (×4)
  - paperclip "Patterns on the multiplication table" matches a built lesson title but shows no ▶ READY box (×4)
  - paperclip "Area as multiplication" matches a built lesson title but shows no ▶ READY box (×4)
  - paperclip "Composition of 6, 7 and 8" matches a built lesson title but shows no ▶ READY box (×3)
  - paperclip "Compare capacity" matches a built lesson title but shows no ▶ READY box (×3)
  - paperclip "Equal and unequal parts" matches a built lesson title but shows no ▶ READY box (×3)
  - paperclip "Find the whole" matches a built lesson title but shows no ▶ READY box (×3)
  - paperclip "Hundreds, tens and ones" matches a built lesson title but shows no ▶ READY box (×3)
  - paperclip "Add and subtract 10s" matches a built lesson title but shows no ▶ READY box (×3)
  - paperclip "Equivalent fractions on a number line" matches a built lesson title but shows no ▶ READY box (×3)
  - paperclip "Two-step word problems with the four operations" matches a built lesson title but shows no ▶ READY box (×3)
  - paperclip "Measure to the half and quarter inch" matches a built lesson title but shows no ▶ READY box (×3)
  - paperclip "Multi-step addition and subtraction problems" matches a built lesson title but shows no ▶ READY box (×3)
  - paperclip "Explore length" matches a built lesson title but shows no ▶ READY box (×2)
  - paperclip "Compare numbers" matches a built lesson title but shows no ▶ READY box (×2)
  - paperclip "Order objects and numbers" matches a built lesson title but shows no ▶ READY box (×2)
  - … 38 more in crawl_report.json
- Broken local links:
  - `lessons/pk-deepen-understanding/extra.pdf` (404) from PK4/Overview · READY menu, PK4/Standards · READY menu
  - `lessons/g3-represent-numbers-to-1000/#slides` (404) from G2/Standards · READY menu, G3/Overview · READY menu
  - `lessons/g3-represent-numbers-to-1000/sheet.pdf` (404) from G2/Standards · READY menu, G3/Overview · READY menu
  - `lessons/g3-represent-numbers-to-1000/#sheet` (404) from G2/Standards · READY menu, G3/Overview · READY menu
- Lesson Finder searches: “add” → 23 READY, “fraction” → 27 READY, “time” → 8 READY, “zzzqqq” → 0 READY, “1.OA” → 0 READY, “compare” → 19 READY
- index.json lessons not offered by any ▶ READY on the site (46): `g1-compare-number-sentences`, `g1-doubling-and-halving`, `g1-equal-and-unequal-parts`, `g1-find-the-whole`, `g1-introduce-the-multiplication-symbol`, `g1-missing-number-problems`, `g1-multiplication-sentences`, `g1-the-2-times-table`, `g1-unit-fractions`, `g2-compare-units-inches-feet-yards-and-centimetres`, `g2-hundreds`, `g2-hundreds-tens-and-ones`, `g2-represent-numbers-to-1000`, `g3-area-as-multiplication`, `g3-distributive-and-additive-area`, `g3-find-the-rule-in-an-input-output-table`, `g3-informal-written-methods-for-multiplication`, `g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l`, `g3-measure-to-the-half-and-quarter-inch`, `g3-multiply-a-3-digit-number-by-a-1-digit-number`, `g3-multiply-three-numbers`, `g3-patterns-on-the-multiplication-table`, `g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models`, `g3-two-step-word-problems-with-the-four-operations`, `g4-add-fractions-with-total-greater-than-1`, `g4-add-fractions-within-1`, `g4-add-to-a-mixed-number`, `g4-add-two-mixed-numbers`, `g4-decimal-sequences`, `g4-multi-step-addition-and-subtraction-problems`, `g5-add-and-subtract-simple-fractions`, `g5-compare-and-order-denominator`, `g5-compare-and-order-numerator`, `g5-equivalent-fractions-and-simplifying`, `g5-equivalent-fractions-on-a-number-line`, `k-compare-numbers`, `k-doubles`, `k-groups-of-tens-and-ones`, `k-missing-number-problems`, `k-subtraction-take-away-cross-out-how-many-left`, `k-subtraction-on-a-number-line`, `pk-composition-of-6-7-and-8`, `pk-conceptual-subitising`, `pk-double-to-8-find-a-double`, `pk-double-to-8-make-a-double`, `pk-explore-length`

### Problem categories (drafts-w09) — lessons affected

| sev | category | lessons | e.g. |
|---|---|---|---|
| W | no tool buttons on any problem note | 147 | g1-10-more-10-less, g1-10s-and-1s-on-the-number-line-to-100, g1-add-across-a-10, g1-add-and-subtract-10s |
| W | files: missing extra.pdf | 118 | g1-10-more-10-less, g1-add-across-a-10, g1-add-and-subtract-10s, g1-add-to-the-next-10 |
| W | files: missing extra.html | 118 | g1-10-more-10-less, g1-add-across-a-10, g1-add-and-subtract-10s, g1-add-to-the-next-10 |
| W | files: missing sheet.html | 106 | g1-10-more-10-less, g1-add-across-a-10, g1-add-and-subtract-10s, g1-add-to-the-next-10 |
| W | index.json says # slides, page has # | 52 | g1-10s-and-1s-on-the-number-line-to-100, g1-compare-number-sentences, g1-compare-numbers, g1-compose-and-recompose-shapes |
| W | files: extra.pdf exists but index.json has no "extra" (no Extra Practice button on site) | 41 | g1-10s-and-1s-on-the-number-line-to-100, g1-compare-numbers, g1-count-faces-on-3d-shapes, g1-count-in-2s-5s-and-10s |
| W | tools: # problems: 🔴 Counter @# / # (no tool panel shown); 🔴 Counter @# / # (no tool panel shown) — crawler co | 5 | k-find-a-part, k-number-bonds-within-10, k-write-number-sentences, pk-explore-grouping |
| E | lesson page missing | 3 | g3-represent-numbers-to-1000, g4-add-two-mixed-numbers, k-subtraction-take-away-cross-out-how-many-left |
| W | tool buttons "Coming soon": functionmachine | 3 | g5-1-step-function-machines, g5-2-step-function-machines, g5-form-expressions |
| W | tools: # problems: 🔟 Ten frame @# / # (no tool panel shown); 🔟 Ten frame @# / # (no tool panel shown) — crawle | 3 | pk-composition-of-1-5, pk-doubles-to-10-find-a-double, pk-make-arrangements-of-10 |
| W | tools: # problems: ▦ Grid paper @# / # (no tool panel shown); ▦ Grid paper @# / # (no tool panel shown); ▦ Gri | 2 | g1-equal-and-unequal-parts, pk-explore-mapping |
| T | slides: cent sign ×# — e.g. “# quarters = ___ cents= #¢ [slide #] Warm-up answers: ★” | 2 | g3-compare-and-order-mixed-numbers, g3-convert-mixed-numbers-to-improper-fractions |
| T | slides: "cents" ×# — e.g. “# quarters and # dimes = ___ cents [slide #] Warm-up answer” | 2 | g3-compare-and-order-mixed-numbers, g3-convert-mixed-numbers-to-improper-fractions |
| T | slides: cent sign ×# — e.g. “= # nickels = ___ cents= #¢ [slide #] Warm-up answers: ★” | 2 | g3-compare-and-order-non-unit-fractions, g3-estimate-on-a-number-line-to-10000 |
| T | slides: "cents" ×# — e.g. “quarters and # nickels = ___ cents [slide #] Warm-up answer” | 2 | g3-compare-and-order-non-unit-fractions, g3-estimate-on-a-number-line-to-10000 |
| T | teacher wording: "cents" ×# — e.g. “= ___ · # ★: # nickels = ___ cents · # ★★: # quarters and #” | 2 | g3-compare-and-order-non-unit-fractions, g3-estimate-on-a-number-line-to-10000 |
| E | files: folder missing | 2 | g3-represent-numbers-to-1000, g4-add-two-mixed-numbers |
| T | teacher wording: a/b slash fraction ×# — e.g. “boxes) # ★: Which is bigger: #/# or #/#? · # ★★: # − #/# =” | 2 | g3-represent-numbers-to-10000, g3-round-to-the-nearest-10 |
| T | teacher wording: a/b slash fraction ×# — e.g. “m-up Warm-up (all boxes) # ★: #/# + #/# = ___ · # ★★: # − #/” | 2 | g3-round-to-the-nearest-100, g3-thousands |
| T | guide: a/b slash fraction ×# — e.g. “ractions with the same value: #/# = #/# LESSON SNAPSHOT LESS” | 2 | g4-add-fractions-within-1, g5-equivalent-fractions-and-simplifying |
| T | slides: a/b slash fraction ×# — e.g. “ply#,# × # = #FractionsFind #/# of #.#” | 2 | g4-add-tenths-and-hundredths-rename-tenths-as-hundredths, g4-points-lines-line-segments-and-rays |
| T | teacher wording: a/b slash fraction ×# — e.g. “#. Warm-up # Fractions: Find #/# of #. Same notes as Warm-” | 2 | g4-add-tenths-and-hundredths-rename-tenths-as-hundredths, g4-points-lines-line-segments-and-rays |
| T | teacher wording: a/b slash fraction ×# — e.g. “box #. Warm-up # Fractions: #/# − #/# = Same notes as Warm” | 2 | g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle, g5-find-the-area-of-a-rectangle-with-fractional-side-lengths |
| T | teacher wording: a/b slash fraction ×# — e.g. “box #. Warm-up # Fractions: #/# + #/# = Same notes as Warm” | 2 | g4-measurement-word-problems-distance-time-mass-money-and-capacity, g5-multiplication-as-scaling |
| T | teacher wording: "cents" ×# — e.g. “r #. # dimes ÷ # = # r #. # cents ÷ # = #. SAY Students:” | 2 | g5-divide-decimals-by-integers, g5-multiply-and-divide-decimals-in-context |
| W | tools: # problems: ▦ Grid paper @# / # (no tool panel shown) — crawler could not see a change; spot-checked: G | 2 | pk-combine-shapes-with-4-sides, pk-identify-and-name-shapes-with-4-sides |
| T | slides: cent sign ×# — e.g. “more, # less#Each fruit is #¢ cheaper. What are the new pr” | 1 | g1-10-more-10-less |
| T | slides: "cents" ×# — e.g. “llenge#A quarter is worth ___ cents.#Which is more money: #” | 1 | g1-10-more-10-less |
| T | teacher wording: cent sign ×# — e.g. “row. We Do # Each fruit is #¢ cheaper. What are the new pr” | 1 | g1-10-more-10-less |
| T | teacher wording: "cents" ×# — e.g. “) # ★: A quarter is worth ___ cents. · # ★★: Which is more m” | 1 | g1-10-more-10-less |
| T | slides: "cents" ×# — e.g. “Challenge#A dime is worth ___ cents.#Which is more money: #” | 1 | g1-add-across-a-10 |
| T | teacher wording: "cents" ×# — e.g. “xes) # ★: A dime is worth ___ cents. · # ★★: Which is more m” | 1 | g1-add-across-a-10 |
| T | slides: "cents" ×# — e.g. “allenge#A nickel is worth ___ cents.#Which is more money: #” | 1 | g1-add-to-the-next-10 |
| T | teacher wording: "cents" ×# — e.g. “s) # ★: A nickel is worth ___ cents. · # ★★: Which is more m” | 1 | g1-add-to-the-next-10 |
| T | slides: literal HTML entity ×# — e.g. “can compare two numbers using &lt;, &gt; and =. Grade # · WR” | 1 | g1-compare-numbers |
| T | guide: literal HTML entity ×# — e.g. “t which is more greater than (&gt;) أكبر من akbar min more l” | 1 | g1-compare-numbers |
| T | teacher wording: literal HTML entity ×# — e.g. “(muqarana) · greater than (&gt;) · أكبر من (akbar min) ·” | 1 | g1-compare-numbers |
| T | slides: "cents" ×# — e.g. “nickel or dime?# dimes = ___ cents [slide #] Warm-up answer” | 1 | g1-compare-objects |
| T | slides: literal HTML entity ×# — e.g. “> or =.AB# ___ #Answer: # &lt; # [slide #] I DoCompare” | 1 | g1-compare-objects |
| T | teacher wording: "cents" ×# — e.g. “r dime? · # ★★: # dimes = ___ cents POINT Warm-up is review” | 1 | g1-compare-objects |
| T | slides: "cents" ×# — e.g. “# dime and # pennies = ___ cents= # − # = ___= #Co” | 1 | g1-count-vertices-on-2d-shapes |
| T | teacher wording: "cents" ×# — e.g. “★: # dime and # pennies = ___ cents · # ★: # − # = ___ · # ★” | 1 | g1-count-vertices-on-2d-shapes |
| W | tool buttons "Coming soon": balance | 1 | g1-missing-number-problems |
| T | slides: "cents" ×# — e.g. “on# dimes and # nickel = ___ cents= #Which has more votes” | 1 | g1-mixed-addition-and-subtraction |
| T | teacher wording: "cents" ×# — e.g. “★: # dimes and # nickel = ___ cents · # ★: Class vote. How m” | 1 | g1-mixed-addition-and-subtraction |
| T | slides: "cents" ×# — e.g. “#Which coin is worth # cent: penny or dime?# pennies” | 1 | g1-order-objects-and-numbers |
| T | slides: literal HTML entity ×# — e.g. “and numbersA# ___ #. Write &lt;, &gt; or =.BWhich is grea” | 1 | g1-order-objects-and-numbers |
| T | teacher wording: "cents" ×# — e.g. “· # ★: Which coin is worth # cent: penny or dime? · # ★★: #” | 1 | g1-order-objects-and-numbers |
| T | teacher wording: literal HTML entity ×# — e.g. “heck Check A # ___ #. Write &lt;, &gt; or =. POINT Compar” | 1 | g1-order-objects-and-numbers |
| T | slides: "cents" ×# — e.g. “o’clock#Which coin is worth # cents: a nickel or a dime?# n” | 1 | g1-subtract-from-a-10 |
| T | teacher wording: "cents" ×# — e.g. “· # ★: Which coin is worth # cents: a nickel or a dime? · #” | 1 | g1-subtract-from-a-10 |
| T | slides: "cents" ×# — e.g. “day# dime and # nickel = ___ cents= #Order the lengths, s” | 1 | g1-subtract-two-2-digit-numbers-across-a-10 |
| T | teacher wording: "cents" ×# — e.g. “★★: # dime and # nickel = ___ cents · # ★: Which is shorter:” | 1 | g1-subtract-two-2-digit-numbers-across-a-10 |
| T | slides: "cents" ×# — e.g. “✗ ✓ ✓ ✗#Which coin is worth # cent: a penny or a nickel?#Whi” | 1 | g1-subtract-two-2-digit-numbers-not-across-a-10 |
| T | teacher wording: "cents" ×# — e.g. “· # ★: Which coin is worth # cent: a penny or a nickel? · #” | 1 | g1-subtract-two-2-digit-numbers-not-across-a-10 |
| T | slides: dollar sign ×# — e.g. “nd #-digit numbers#Sara saves $#. Ali saves $#. How much” | 1 | g2-add-2-digit-and-3-digit-numbers |
| T | teacher wording: dollar sign ×# — e.g. “n a chart. I Do # Sara saves $#. Ali saves $#. How much” | 1 | g2-add-2-digit-and-3-digit-numbers |
| T | teacher wording: "dollars" ×# — e.g. “#. SAY Students: “Write the dollar sign in the answer.” W” | 1 | g2-add-2-digit-and-3-digit-numbers |
| T | slides: cent sign ×# — e.g. “s of tens and ones)#Ben has #¢. Ben gets #¢ more. How much” | 1 | g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones |
| T | teacher wording: cent sign ×# — e.g. “nder them. We Do # Ben has #¢. Ben gets #¢ more. How much” | 1 | g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones |

sev: **E** broken for a teacher · **T** text/content flag · **W** warning/info

## Counts — origin/main

- Lessons crawled: **237** · with errors (E): **165** · with text flags only or also (T): **113** · clean (no E/T): **71**
- Items: 332 errors, 226 text flags, 841 warnings
- Coverage: 4023 slides stepped, 10416 problem stops, 1396 distinct tool buttons opened (2320 tool-button sightings while walking problems), 979 sheet pages rendered

- main index.json ↔ folders: 0 entries without folder, 0 folders not in index

### Site (main)

- Views crawled: 42 · buttons/toggles clicked: 736 · ▶ READY popups opened: 2714 · 📎 paperclips opened: 2191
- Links: 805 local (each fetched), 12736 external (not fetched) · **broken local links: 0**
- Lessons reachable from a ▶ READY somewhere on the site: 237 · index.json lessons with **no** READY anywhere: 0
- JS/console/HTTP errors while browsing: 0
- ▶ READY popup problems: 0 (0 distinct)
- 📎 paperclip problems: 52 (23 distinct)
  - paperclip "Compare mass" matches a built lesson title but shows no ▶ READY box (×6)
  - paperclip "Multiply by 10, 100 and 1,000" matches a built lesson title but shows no ▶ READY box (×5)
  - paperclip "Divide by 10, 100 and 1,000" matches a built lesson title but shows no ▶ READY box (×5)
  - paperclip "Compare capacity" matches a built lesson title but shows no ▶ READY box (×3)
  - paperclip "Add and subtract 10s" matches a built lesson title but shows no ▶ READY box (×3)
  - paperclip "Equivalent fractions on a number line" matches a built lesson title but shows no ▶ READY box (×3)
  - paperclip "Order objects and numbers" matches a built lesson title but shows no ▶ READY box (×2)
  - paperclip "Sort 2D shapes" matches a built lesson title but shows no ▶ READY box (×2)
  - paperclip "Odd and even numbers" matches a built lesson title but shows no ▶ READY box (×2)
  - paperclip "Count sides on 2D shapes" matches a built lesson title but shows no ▶ READY box (×2)
  - paperclip "Represent numbers to 1,000" matches a built lesson title but shows no ▶ READY box (×2)
  - paperclip "Partition numbers to 1,000" matches a built lesson title but shows no ▶ READY box (×2)
  - paperclip "Convert improper fractions to mixed numbers" matches a built lesson title but shows no ▶ READY box (×2)
  - paperclip "Estimate answers" matches a built lesson title but shows no ▶ READY box (×2)
  - paperclip "Short division" matches a built lesson title but shows no ▶ READY box (×2)
  - paperclip "Solve problems with multiplication" matches a built lesson title but shows no ▶ READY box (×2)
  - paperclip "1 more" matches a built lesson title but shows no ▶ READY box
  - paperclip "1 less" matches a built lesson title but shows no ▶ READY box
  - paperclip "Use arrays" matches a built lesson title but shows no ▶ READY box
  - paperclip "Measure length using objects" matches a built lesson title but shows no ▶ READY box
  - paperclip "Number line to 1,000" matches a built lesson title but shows no ▶ READY box
  - paperclip "Understand the whole" matches a built lesson title but shows no ▶ READY box
  - paperclip "Round to the nearest 10, 100 or 1,000" matches a built lesson title but shows no ▶ READY box
- Lesson Finder searches: “add” → 19 READY, “fraction” → 23 READY, “time” → 6 READY, “zzzqqq” → 0 READY, “1.OA” → 0 READY, “compare” → 17 READY

### Problem categories (main)

| sev | category | lessons | e.g. |
|---|---|---|---|
| W | no tool buttons on any problem note | 168 | g1-10-more-10-less, g1-10s-and-1s-on-the-number-line-to-100, g1-add-across-a-10, g1-add-and-subtract-10s |
| E | no top bar (nav.js) — no Contents/Print | 165 | g1-10-more-10-less, g1-10s-and-1s-on-the-number-line-to-100, g1-add-across-a-10, g1-add-and-subtract-10s |
| W | files: missing extra.pdf | 165 | g1-10-more-10-less, g1-10s-and-1s-on-the-number-line-to-100, g1-add-across-a-10, g1-add-and-subtract-10s |
| W | files: missing sheet.html | 165 | g1-10-more-10-less, g1-10s-and-1s-on-the-number-line-to-100, g1-add-across-a-10, g1-add-and-subtract-10s |
| W | files: missing extra.html | 165 | g1-10-more-10-less, g1-10s-and-1s-on-the-number-line-to-100, g1-add-across-a-10, g1-add-and-subtract-10s |
| E | files: index.html does not load player/nav.js | 165 | g1-10-more-10-less, g1-10s-and-1s-on-the-number-line-to-100, g1-add-across-a-10, g1-add-and-subtract-10s |
| W | no "▾ Expand all" in the guide | 165 | g1-10-more-10-less, g1-10s-and-1s-on-the-number-line-to-100, g1-add-across-a-10, g1-add-and-subtract-10s |
| W | index.json says # slides, page has # | 5 | g1-draw-2d-shapes, g4-find-missing-numbers, g5-evaluate-expressions-with-parentheses-brackets-and-braces, k-compose-shapes-from-smaller-shapes |
| W | files: extra.pdf exists but index.json has no "extra" (no Extra Practice button on site) | 4 | g1-draw-2d-shapes, g4-find-missing-numbers, g5-evaluate-expressions-with-parentheses-brackets-and-braces, k-number-bonds-to-10 |
| T | slides: cent sign ×# — e.g. “# quarters = ___ cents= #¢ [slide #] Warm-up answers: ★” | 2 | g3-compare-and-order-mixed-numbers, g3-convert-mixed-numbers-to-improper-fractions |
| T | slides: "cents" ×# — e.g. “# quarters and # dimes = ___ cents [slide #] Warm-up answer” | 2 | g3-compare-and-order-mixed-numbers, g3-convert-mixed-numbers-to-improper-fractions |
| T | slides: cent sign ×# — e.g. “= # nickels = ___ cents= #¢ [slide #] Warm-up answers: ★” | 2 | g3-compare-and-order-non-unit-fractions, g3-estimate-on-a-number-line-to-10000 |
| T | slides: "cents" ×# — e.g. “quarters and # nickels = ___ cents [slide #] Warm-up answer” | 2 | g3-compare-and-order-non-unit-fractions, g3-estimate-on-a-number-line-to-10000 |
| T | slides: a/b slash fraction ×# — e.g. “★★ Challenge#Which is bigger: #/# or #/#?#Which is bigger: #” | 2 | g3-number-line-to-1000, g3-round-to-the-nearest-10-100-or-1000 |
| T | slides: a/b slash fraction ×# — e.g. “★★ Challenge#Which is bigger: #/# or #/#?# − #/# = ___# di” | 2 | g3-represent-numbers-to-1000, g3-represent-numbers-to-10000 |
| W | tools: # problems: ▦ Grid paper @# / # (no tool panel shown) — crawler could not see a change; spot-checked: G | 2 | pk-combine-shapes-with-4-sides, pk-identify-and-name-shapes-with-4-sides |
| T | slides: cent sign ×# — e.g. “more, # less#Each fruit is #¢ cheaper. What are the new pr” | 1 | g1-10-more-10-less |
| T | slides: "cents" ×# — e.g. “llenge#A quarter is worth ___ cents.#Which is more money: #” | 1 | g1-10-more-10-less |
| T | slides: "cents" ×# — e.g. “Challenge#A dime is worth ___ cents.#Which is more money: #” | 1 | g1-add-across-a-10 |
| T | slides: "cents" ×# — e.g. “allenge#A nickel is worth ___ cents.#Which is more money: #” | 1 | g1-add-to-the-next-10 |
| T | slides: "cents" ×# — e.g. “llenge#Which coin is worth # cents: a dime or a penny?# ni” | 1 | g1-add-two-2-digit-numbers-across-a-10 |
| T | slides: literal HTML entity ×# — e.g. “can compare two numbers using &lt;, &gt; and =. Grade # · WR” | 1 | g1-compare-numbers |
| T | slides: "cents" ×# — e.g. “nickel or dime?# dimes = ___ cents [slide #] Warm-up answer” | 1 | g1-compare-objects |
| T | slides: literal HTML entity ×# — e.g. “> or =.AB# ___ #Answer: # &lt; # [slide #] I DoCompare” | 1 | g1-compare-objects |
| T | slides: "cents" ×# — e.g. “rcles?#Which coin is worth # cents: nickel or quarter?# qu” | 1 | g1-count-in-3s |
| T | slides: "cents" ×# — e.g. “ies or # nickel?= # nickel (# cents)# + # = ___= #Ali is” | 1 | g1-count-on-to-120 |
| T | slides: "cents" ×# — e.g. “# dime and # pennies = ___ cents= # − # = ___= #Co” | 1 | g1-count-vertices-on-2d-shapes |
| T | slides: "cents" ×# — e.g. “ne# dime and # pennies = ___ cents= #Which tower is the s” | 1 | g1-estimate-numbers-on-a-number-line |
| T | slides: "cents" ×# — e.g. “s# dimes and # pennies = ___ cents [slide #] Warm-up answer” | 1 | g1-lines-of-symmetry-on-shapes |
| T | slides: "cents" ×# — e.g. “on# dimes and # nickel = ___ cents= #Which has more votes” | 1 | g1-mixed-addition-and-subtraction |
| T | slides: "cents" ×# — e.g. “#Which coin is worth # cent: penny or dime?# pennies” | 1 | g1-order-objects-and-numbers |
| T | slides: literal HTML entity ×# — e.g. “and numbersA# ___ #. Write &lt;, &gt; or =.BWhich is grea” | 1 | g1-order-objects-and-numbers |
| T | slides: "cents" ×# — e.g. “# = ___#Which coin is worth # cents: a nickel or a penny?#Wh” | 1 | g1-sort-2d-shapes |
| T | slides: "cents" ×# — e.g. “o’clock#Which coin is worth # cents: a nickel or a dime?# n” | 1 | g1-subtract-from-a-10 |
| T | slides: "cents" ×# — e.g. “day# dime and # nickel = ___ cents= #Order the lengths, s” | 1 | g1-subtract-two-2-digit-numbers-across-a-10 |
| T | slides: "cents" ×# — e.g. “✗ ✓ ✓ ✗#Which coin is worth # cent: a penny or a nickel?#Whi” | 1 | g1-subtract-two-2-digit-numbers-not-across-a-10 |
| T | slides: dollar sign ×# — e.g. “nd #-digit numbers#Sara saves $#. Ali saves $#. How much” | 1 | g2-add-2-digit-and-3-digit-numbers |
| T | slides: cent sign ×# — e.g. “s of tens and ones)#Ben has #¢. Ben gets #¢ more. How much” | 1 | g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones |
| T | slides: cent sign ×# — e.g. “reak is at ___# nickels = ___¢# quarter and # dimes = ___¢” | 1 | g2-add-two-numbers-across-a-100 |
| T | slides: cent sign ×# — e.g. “git numbers#How much money? #¢ + #¢ + #¢ + #¢#¢#¢#¢#” | 1 | g2-add-up-to-four-two-digit-numbers |

## Per lesson (drafts-w09)

Only lessons with errors or text flags are listed in full; warnings are in crawl_report.json.

### G1 · 10 more, 10 less — `g1-10-more-10-less`
- **T** slides: cent sign ×25 — e.g. “more, 10 less4Each fruit is 10¢ cheaper. What are the new pr”
- **T** slides: "cents" ×3 — e.g. “llenge1A quarter is worth ___ cents.1Which is more money: 1”
- **T** teacher wording: cent sign ×18 — e.g. “row. We Do 4 Each fruit is 10¢ cheaper. What are the new pr”
- **T** teacher wording: "cents" ×1 — e.g. “) 1 ★: A quarter is worth ___ cents. · 1 ★★: Which is more m”

### G1 · Add across a 10 — `g1-add-across-a-10`
- **T** slides: "cents" ×3 — e.g. “Challenge1A dime is worth ___ cents.1Which is more money: 2”
- **T** teacher wording: "cents" ×1 — e.g. “xes) 1 ★: A dime is worth ___ cents. · 1 ★★: Which is more m”

### G1 · Add to the next 10 — `g1-add-to-the-next-10`
- **T** slides: "cents" ×3 — e.g. “allenge1A nickel is worth ___ cents.1Which is more money: 1”
- **T** teacher wording: "cents" ×1 — e.g. “s) 1 ★: A nickel is worth ___ cents. · 1 ★★: Which is more m”

### G1 · Compare numbers — `g1-compare-numbers`
- **T** slides: literal HTML entity ×22 — e.g. “can compare two numbers using &lt;, &gt; and =. Grade 1 · WR”
- **T** guide: literal HTML entity ×2 — e.g. “t which is more greater than (&gt;) أكبر من akbar min more l”
- **T** teacher wording: literal HTML entity ×2 — e.g. “(muqarana) · greater than (&gt;) · أكبر من (akbar min) ·”

### G1 · Compare objects — `g1-compare-objects`
- **T** slides: "cents" ×2 — e.g. “nickel or dime?42 dimes = ___ cents [slide 3] Warm-up answer”
- **T** slides: literal HTML entity ×8 — e.g. “> or =.AB17 ___ 21Answer: 17 &lt; 21 [slide 10] I DoCompare”
- **T** teacher wording: "cents" ×1 — e.g. “r dime? · 4 ★★: 2 dimes = ___ cents POINT Warm-up is review”

### G1 · Count vertices on 2D shapes — `g1-count-vertices-on-2d-shapes`
- **T** slides: "cents" ×1 — e.g. “2021 dime and 3 pennies = ___ cents= 13367 − 20 = ___= 474Co”
- **T** teacher wording: "cents" ×1 — e.g. “★: 1 dime and 3 pennies = ___ cents · 3 ★: 9 − 4 = ___ · 3 ★”

### G1 · Mixed addition and subtraction — `g1-mixed-addition-and-subtraction`
- **T** slides: "cents" ×1 — e.g. “on12 dimes and 1 nickel = ___ cents= 252Which has more votes”
- **T** teacher wording: "cents" ×1 — e.g. “★: 2 dimes and 1 nickel = ___ cents · 2 ★: Class vote. How m”

### G1 · Order objects and numbers — `g1-order-objects-and-numbers`
- **T** slides: "cents" ×3 — e.g. “91011123Which coin is worth 1 cent: penny or dime?33 pennies”
- **T** slides: literal HTML entity ×11 — e.g. “and numbersA45 ___ 54. Write &lt;, &gt; or =.BWhich is grea”
- **T** teacher wording: "cents" ×2 — e.g. “· 3 ★: Which coin is worth 1 cent: penny or dime? · 3 ★★: 3”
- **T** teacher wording: literal HTML entity ×2 — e.g. “heck Check A 45 ___ 54. Write &lt;, &gt; or =. POINT Compar”

### G1 · Subtract from a 10 — `g1-subtract-from-a-10`
- **T** slides: "cents" ×3 — e.g. “o’clock2Which coin is worth 5 cents: a nickel or a dime?22 n”
- **T** teacher wording: "cents" ×2 — e.g. “· 2 ★: Which coin is worth 5 cents: a nickel or a dime? · 2”

### G1 · Subtract two 2-digit numbers (across a 10) — `g1-subtract-two-2-digit-numbers-across-a-10`
- **T** slides: "cents" ×1 — e.g. “day21 dime and 1 nickel = ___ cents= 153Order the lengths, s”
- **T** teacher wording: "cents" ×1 — e.g. “★★: 1 dime and 1 nickel = ___ cents · 3 ★: Which is shorter:”

### G1 · Subtract two 2-digit numbers (not across a 10) — `g1-subtract-two-2-digit-numbers-not-across-a-10`
- **T** slides: "cents" ×3 — e.g. “✗ ✓ ✓ ✗2Which coin is worth 1 cent: a penny or a nickel?2Whi”
- **T** teacher wording: "cents" ×1 — e.g. “· 2 ★: Which coin is worth 1 cent: a penny or a nickel? · 2”

### G2 · Add 2-digit and 3-digit numbers — `g2-add-2-digit-and-3-digit-numbers`
- **T** slides: dollar sign ×11 — e.g. “nd 3-digit numbers2Sara saves $105. Ali saves $87. How much”
- **T** teacher wording: dollar sign ×9 — e.g. “n a chart. I Do 2 Sara saves $105. Ali saves $87. How much”
- **T** teacher wording: "dollars" ×1 — e.g. “8. SAY Students: “Write the dollar sign in the answer.” W”

### G2 · Add and subtract within 100 on a number line (jumps of tens and ones) — `g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones`
- **T** slides: cent sign ×8 — e.g. “s of tens and ones)4Ben has 45¢. Ben gets 30¢ more. How much”
- **T** teacher wording: cent sign ×4 — e.g. “nder them. We Do 4 Ben has 45¢. Ben gets 30¢ more. How much”
- **T** teacher wording: "cents" ×3 — e.g. “wards?” Students: “Ben has 75 cents.” WATCH FOR Drawing 30”

### G2 · Add two numbers (across a 100) — `g2-add-two-numbers-across-a-100`
- **T** slides: cent sign ×6 — e.g. “reak is at ___23 nickels = ___¢21 quarter and 4 dimes = ___¢”
- **T** teacher wording: cent sign ×2 — e.g. “at ___ · 2 ★: 3 nickels = ___¢ · 2 ★★: 1 quarter and 4 dime”

### G2 · Add up to four two-digit numbers — `g2-add-up-to-four-two-digit-numbers`
- **T** slides: cent sign ×15 — e.g. “git numbers4How much money? 25¢ + 10¢ + 25¢ + 25¢25¢10¢25¢25”
- **T** teacher wording: cent sign ×7 — e.g. “n. We Do 4 How much money? 25¢ + 10¢ + 25¢ + 25¢ POINT Add”
- **T** teacher wording: "cents" ×2 — e.g. “H FOR Counting coins (4) not cents. Say: “Add the cents.””

### G2 · Apply number bonds within 10 — `g2-apply-number-bonds-within-10`
- **T** slides: cent sign ×6 — e.g. “, a nickel and 2 pennies = ___¢42 quarters and a nickel = __”
- **T** teacher wording: cent sign ×2 — e.g. “, a nickel and 2 pennies = ___¢ · 4 ★★: 2 quarters and a nic”

### G2 · Complements to 100 — `g2-complements-to-100`
- **T** slides: dollar sign ×1 — e.g. “h more does Noor need to make $1?25¢25¢10¢1¢1¢Noor has ___ ¢”
- **T** slides: cent sign ×14 — e.g. “e does Noor need to make $1?25¢25¢10¢1¢1¢Noor has ___ ¢___ ¢”
- **T** guide: cent sign ×2 — e.g. “n after 19? Jump 1, not 9.” 48¢ for 62¢: “From 70 to 100 is”
- **T** teacher wording: dollar sign ×4 — e.g. “h more does Noor need to make $1? POINT Money to $1: 100¢.”
- **T** teacher wording: cent sign ×9 — e.g. “ke $1? POINT Money to $1: 100¢. SAY “$1 is 100¢. Count on”

### G2 · Doubling and halving — `g2-doubling-and-halving`
- **T** slides: cent sign ×6 — e.g. “___4A dime and 4 pennies = ___¢4A quarter, a dime and 3 penn”
- **T** teacher wording: cent sign ×2 — e.g. “★: A dime and 4 pennies = ___¢ · 4 ★★: A quarter, a dime an”

### G2 · Estimate answers — `g2-estimate-answers`
- **T** slides: dollar sign ×9 — e.g. “ill a 300 ml cup?8★★★Sara has $200. Sara wants a toy for $13”
- **T** slides: cent sign ×6 — e.g. “s21 quarter and 1 nickel = ___¢22 quarters, 2 dimes and 1 pe”
- **T** teacher wording: dollar sign ×4 — e.g. “13. You Do 8 ★★★ ★★★Sara has $200. Sara wants a toy for $13”
- **T** teacher wording: cent sign ×2 — e.g. “: 1 quarter and 1 nickel = ___¢ · 2 ★★: 2 quarters, 2 dimes”

### G2 · Estimate on a number line to 1,000 — `g2-estimate-on-a-number-line-to-1000`
- **T** slides: dollar sign ×2 — e.g. “★★ Challenge14 nickels = ___¢1$1 = ___ quarters2A shape with”
- **T** slides: cent sign ×3 — e.g. “is★★ Challenge14 nickels = ___¢1$1 = ___ quarters2A shape wi”
- **T** slides: a/b slash fraction ×1 — e.g. “900 or 1,000?934 is closer to 900 / 1,0002Estimate where 250”
- **T** teacher wording: dollar sign ×1 — e.g. “1 ★: 4 nickels = ___¢ · 1 ★★: $1 = ___ quarters · 2 ★: A sha”
- **T** teacher wording: cent sign ×1 — e.g. “ll boxes) 1 ★: 4 nickels = ___¢ · 1 ★★: $1 = ___ quarters ·”
- **T** teacher wording: a/b slash fraction ×1 — e.g. “00 or 1,000? 934 is closer to 900 / 1,000 POINT Closer-to r”

### G2 · Inverse operations — `g2-inverse-operations`
- **T** slides: cent sign ×6 — e.g. “___3___ × 5 = 3544 dimes = ___¢42 quarters and 2 dimes = ___”
- **T** teacher wording: cent sign ×2 — e.g. “× 5 = 35 · 4 ★: 4 dimes = ___¢ · 4 ★★: 2 quarters and 2 dim”

### G2 · Make decisions — `g2-make-decisions`
- **T** slides: dollar sign ×5 — e.g. “We DoMake decisions1Filip has $56. Filip has $18 more than N”
- **T** slides: cent sign ×7 — e.g. “ow many altogether?B. I had 50¢. I spent 20¢. How much is le”
- **T** guide: dollar sign ×2 — e.g. “, stop. Run the TA pre-teach ($25 + $17; difference of 72 an”
- **T** teacher wording: dollar sign ×2 — e.g. “26. We Do We Do 1 Filip has $56. Filip has $18 more than N”
- **T** teacher wording: cent sign ×2 — e.g. “ece. You Do 5 ★★ ★★Mia has 92¢. Mia spends 39¢. How much is”

### G2 · Multiples of 10 — `g2-multiples-of-10`
- **T** slides: dollar sign ×4 — e.g. “ssing numbers.8★★★Teddy saves $10 each week. How many weeks”
- **T** slides: cent sign ×15 — e.g. “ime and 2 pennies. How much?10¢1¢1¢4A quarter, a dime and a”
- **T** teacher wording: dollar sign ×5 — e.g. “You Do 8 ★★★ ★★★Teddy saves $10 each week. How many weeks”
- **T** teacher wording: cent sign ×5 — e.g. “oney? POINT Dimes: each is 10¢, so count in tens. DO Touch”
- **T** teacher wording: "cents" ×2 — e.g. “Y Students: “Each dime is 10 cents. Count in tens.” WATCH”

### G2 · Multiples of 5 and 10 — `g2-multiples-of-5-and-10`
- **T** slides: cent sign ×21 — e.g. “1How much money? Count in 5s.5¢5¢5¢5¢5¢5¢___ ¢6 × 5 = ___Ans”
- **T** guide: cent sign ×2 — e.g. “SUPPORT Hundred square and 5¢ / 10¢ coins on the tables.”
- **T** teacher wording: cent sign ×14 — e.g. “n. Tier 2: Use real or paper 5¢ coins; touch each one. I Do”
- **T** teacher wording: "cents" ×4 — e.g. “R Counting each coin as 1 (6 cents). Say: “Each coin is wor”

### G2 · Multiplication - equal groups — `g2-multiplication-equal-groups`
- **T** slides: cent sign ×16 — e.g. “ckel and 2 pennies. How much?5¢1¢1¢42 dimes, a nickel and a”
- **T** teacher wording: "cents" ×1 — e.g. “2 ELL: Pre-teach “penny” = 1 cent. Frame: “Each group has _”

### G2 · Multiply by 4 — `g2-multiply-by-4`
- **T** slides: dollar sign ×3 — e.g. “We DoMultiply by 43Dora makes $4 for each car washed. Dora w”
- **T** teacher wording: dollar sign ×3 — e.g. “next row. We Do 3 Dora makes $4 for each car washed. Dora w”

### G2 · Solve 'longer by' problems using bar models — `g2-solve-longer-by-problems-using-bar-models`
- **T** slides: literal HTML entity ×1 — e.g. “= odd4467 476: write < or >= &lt; [slide 4] Check: what do”

### G2 · Solve one-step word problems using bar models — `g2-solve-one-step-word-problems-using-bar-models`
- **T** slides: cent sign ×12 — e.g. “. g or kg?4Money3 quarters = ¢ [slide 3] .w4grid{display:gr”
- **T** teacher wording: cent sign ×10 — e.g. “Warm-up 4 Money: 3 quarters = ¢ Same notes as Warm-up 3. Che”

### G2 · Solve two-step word problems identifying both operations — `g2-solve-two-step-word-problems-identifying-both-operations`
- **T** slides: cent sign ×15 — e.g. “ing both operations2Mia has 50¢. Mia buys a pencil for 15¢ a”
- **T** teacher wording: cent sign ×15 — e.g. “ing step 1. I Do 2 Mia has 50¢. Mia buys a pencil for 15¢ a”

### G2 · Subtract a 2-digit number from a 3-digit number — `g2-subtract-a-2-digit-number-from-a-3-digit-number`
- **T** slides: cent sign ×5 — e.g. “is★★ Challenge15 nickels = ___¢1How many dimes make 70¢?2Whi”
- **T** teacher wording: cent sign ×2 — e.g. “ll boxes) 1 ★: 5 nickels = ___¢ · 1 ★★: How many dimes make”

### G2 · Subtract two numbers (across a 10) — `g2-subtract-two-numbers-across-a-10`
- **T** slides: dollar sign ×8 — e.g. “ng digits?8★★★Class 3A raises $426. Class 3B raises $118 les”
- **T** slides: a/b slash fraction ×10 — e.g. “enge1What fraction is shaded: 1/2 or 1/4?1What fraction is s”
- **T** teacher wording: dollar sign ×10 — e.g. “u Do 8 ★★★ ★★★Class 3A raises $426. Class 3B raises $118 les”
- **T** teacher wording: a/b slash fraction ×4 — e.g. “1 ★: What fraction is shaded: 1/2 or 1/4? · 1 ★★: What fract”

### G2 · Subtract two numbers (across a 100) — `g2-subtract-two-numbers-across-a-100`
- **T** slides: cent sign ×6 — e.g. “nge11 dime and 3 nickels = ___¢13 quarters and 1 nickel = __”
- **T** teacher wording: cent sign ×2 — e.g. “★: 1 dime and 3 nickels = ___¢ · 1 ★★: 3 quarters and 1 nic”
- **T** teacher wording: a/b slash fraction ×1 — e.g. “621 − 245 need? Work it out. 0 / 1 / 2 621 − 245 = ___ POIN”

### G2 · The 3 times-table — `g2-the-3-times-table`
- **T** slides: cent sign ×6 — e.g. “__32 dimes and 3 pennies = ___¢3A quarter and 2 dimes = ___¢”
- **T** teacher wording: cent sign ×2 — e.g. “★: 2 dimes and 3 pennies = ___¢ · 3 ★★: A quarter and 2 dime”

### G2 · Use arrays — `g2-use-arrays`
- **T** slides: cent sign ×16 — e.g. “dimes and a penny. How much?10¢10¢1¢42 quarters, a dime and”

### G3 · Add fractions and mixed numbers — `g3-add-fractions-and-mixed-numbers`
- **T** slides: dollar sign ×2 — e.g. “nickels = ___ cents4You have $1. You spend 65¢. What is lef”
- **T** slides: cent sign ×4 — e.g. “ents4You have $1. You spend 65¢. What is left? ___ cents [sl”
- **T** slides: "cents" ×3 — e.g. “spend 65¢. What is left? ___ cents [slide 3] Warm-up answer”
- **T** slides: a/b slash fraction ×50 — e.g. “ons and mixed numbersASplit 3 2/5 into a whole and a fractio”
- **T** guide: a/b slash fraction ×29 — e.g. “merators.” Do not miss: in 1 3/7 the 1 is a whole, not part”
- **T** teacher wording: dollar sign ×1 — e.g. “= ___ cents · 4 ★★: You have $1. You spend 65¢. What is lef”
- **T** teacher wording: cent sign ×1 — e.g. “★★: You have $1. You spend 65¢. What is left? ___ cents POI”
- **T** teacher wording: "cents" ×2 — e.g. “: 4 dimes and 3 nickels = ___ cents · 4 ★★: You have $1. You”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “y row. Check Check A Split 3 2/5 into a whole and a fractio”

### G3 · Add two or more fractions — `g3-add-two-or-more-fractions`
- **T** slides: a/b slash fraction ×50 — e.g. “re fractionsACount in fifths: 1/5, 2/5, , 15,25,5,5BHow many”
- **T** guide: a/b slash fraction ×38 — e.g. “parts. It does not get added (1/3 + 1/3 = 2/3, not 2/6). Sha”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “heck Check A Count in fifths: 1/5, 2/5, , In this problem we”

### G3 · Build a line plot from inch measurements — `g3-build-a-line-plot-from-inch-measurements`
- **T** slides: literal HTML entity ×1 — e.g. “<, > or =: 3/8 5/83858= 3/8 &lt; 5/834,205 − 1,368 = = 2,8”
- **T** slides: a/b slash fraction ×26 — e.g. “= 2FractionsWrite <, > or =: 3/8 5/838583Add and subtract4”
- **T** guide: a/b slash fraction ×3 — e.g. “teps (halves or quarters) and 2/4 is written 1/2. KEY MODEL”
- **T** teacher wording: a/b slash fraction ×49 — e.g. “2 Fractions: Write <, > or =: 3/8 5/8 Same notes as Warm-up”

### G3 · Compare and order mixed numbers — `g3-compare-and-order-mixed-numbers`
- **T** slides: cent sign ×2 — e.g. “2442 quarters = ___ cents= 50¢ [slide 4] Warm-up answers: ★”
- **T** slides: "cents" ×3 — e.g. “43 quarters and 2 dimes = ___ cents [slide 3] Warm-up answer”
- **T** slides: a/b slash fraction ×50 — e.g. “r mixed numbersAWrite < or >: 3/8 ○ 5/83858BWrite < or >: 7”
- **T** guide: a/b slash fraction ×17 — e.g. “fractions, same denominator: 3/8 < 5/8. Read < and >. Read”
- **T** teacher wording: "cents" ×2 — e.g. “= ___ · 4 ★: 2 quarters = ___ cents · 4 ★★: 3 quarters and 2”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “Check Check A Write < or >: 3/8 ○ 5/8 POINT Same denomina”

### G3 · Compare and order non-unit fractions — `g3-compare-and-order-non-unit-fractions`
- **T** slides: cent sign ×2 — e.g. “= 2045 nickels = ___ cents= 25¢ [slide 4] Warm-up answers: ★”
- **T** slides: "cents" ×3 — e.g. “quarters and 3 nickels = ___ cents [slide 3] Warm-up answer”
- **T** slides: a/b slash fraction ×48 — e.g. “at fraction is not shaded?CIn 3/8, which number is the numer”
- **T** guide: a/b slash fraction ×15 — e.g. “CHECK Name a shaded fraction: 2/7. Name the unshaded part: 5”
- **T** teacher wording: "cents" ×2 — e.g. “= ___ · 4 ★: 5 nickels = ___ cents · 4 ★★: 2 quarters and 3”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “shaded?” WATCH FOR Writing 2/5 (shaded over unshaded). Sa”

### G3 · Convert mixed numbers to improper fractions — `g3-convert-mixed-numbers-to-improper-fractions`
- **T** slides: cent sign ×2 — e.g. “1543 quarters = ___ cents= 75¢ [slide 4] Warm-up answers: ★”
- **T** slides: "cents" ×3 — e.g. “42 quarters and 4 dimes = ___ cents [slide 3] Warm-up answer”
- **T** slides: a/b slash fraction ×50 — e.g. “69CWhich is the mixed number: 7/4 or 1 3/4? [slide 6] Check”
- **T** guide: a/b slash fraction ×33 — e.g. “en ADD the fractional part: 2 3/5 = 10/5 + 3/5 = 13/5. KEY M”
- **T** teacher wording: "cents" ×2 — e.g. “2:___ · 4 ★: 3 quarters = ___ cents · 4 ★★: 2 quarters and 4”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “C Which is the mixed number: 7/4 or 1 3/4? POINT Know whic”

### G3 · Count beyond 1 — `g3-count-beyond-1`
- **T** slides: a/b slash fraction ×50 — e.g. “unt beyond 1ACount in fifths: 1/5, 2/5, ___, ___1525B4/4 = _”
- **T** guide: a/b slash fraction ×35 — e.g. “r and count the parts again: “3/4, 1, 1 1/4, 1 2/4, 1 3/4, 2”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “heck Check A Count in fifths: 1/5, 2/5, ___, ___ POINT Coun”

### G3 · Equivalent fraction families — `g3-equivalent-fraction-families`
- **T** slides: a/b slash fraction ×45 — e.g. “arts? How many are shaded?CIn 3/5, which number is the denom”
- **T** guide: a/b slash fraction ×20 — e.g. “REREQUISITE CHECK Equivalent: 1/2 and 2/4 are the same amoun”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “s as Warm-up 3. Check Check A 1/2 and 2/4: same amount shade”

### G3 · Equivalent fractions on a number line — `g3-equivalent-fractions-on-a-number-line`
- **T** slides: dollar sign ×3 — e.g. “imes = ___ cents44 quarters = $___ [slide 3] Warm-up answers”
- **T** slides: cent sign ×1 — e.g. “__= 2143 dimes = ___ cents= 30¢ [slide 4] Warm-up answers: ★”
- **T** slides: "cents" ×1 — e.g. “7 × 3 = ___= 2143 dimes = ___ cents= 30¢ [slide 4] Warm-up a”
- **T** slides: a/b slash fraction ×50 — e.g. “rom 1 to 2 in quarters.112421 1/4 and 1 3/4 [slide 7] Let's”
- **T** guide: a/b slash fraction ×3 — e.g. “EXIT TICKET (ABOUT 4 MINUTES) 1/3 = 4/12. Shows: reads an eq”
- **T** teacher wording: dollar sign ×1 — e.g. “__ cents · 4 ★★: 4 quarters = $___ POINT Warm-up is review,”
- **T** teacher wording: "cents" ×1 — e.g. “8 = ___ · 4 ★: 3 dimes = ___ cents · 4 ★★: 4 quarters = $__”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “fifths…” WATCH FOR Writing 2/4. Say: “The bottom stays 5.”

### G3 · Estimate on a number line to 10,000 — `g3-estimate-on-a-number-line-to-10000`
- **T** slides: cent sign ×2 — e.g. “= 2447 nickels = ___ cents= 35¢ [slide 4] Warm-up answers: ★”
- **T** slides: "cents" ×3 — e.g. “quarters and 2 nickels = ___ cents [slide 3] Warm-up answer”
- **T** slides: a/b slash fraction ×6 — e.g. “0★ Try this★★ Challenge12/8 + 5/8 = ___1Which is bigger: 3/5”
- **T** teacher wording: "cents" ×2 — e.g. “= ___ · 4 ★: 7 nickels = ___ cents · 4 ★★: 3 quarters and 2”
- **T** teacher wording: a/b slash fraction ×4 — e.g. “m-up Warm-up (all boxes) 1 ★: 2/8 + 5/8 = ___ · 1 ★★: Which”

### G3 · Find 1, 10, 100, 1,000 more or less — `g3-find-1-10-100-1000-more-or-less`
- **T** slides: a/b slash fraction ×4 — e.g. “s★ Try this★★ Challenge15/7 − 2/7 = ___11 − 5/8 = ___2Class”
- **T** teacher wording: a/b slash fraction ×3 — e.g. “m-up Warm-up (all boxes) 1 ★: 5/7 − 2/7 = ___ · 1 ★★: 1 − 5/”

### G3 · Fractions on a number line — `g3-fractions-on-a-number-line`
- **T** slides: a/b slash fraction ×12 — e.g. “A01BACWhat fraction is shaded?1/3 [slide 7] Let's learnFract”
- **T** guide: a/b slash fraction ×3 — e.g. “: 5. Equal intervals: A. Name 1/3. Gate: if students choose”
- **T** teacher wording: a/b slash fraction ×25 — e.g. “l parts.” WATCH FOR Writing 1/2 (counts white). Say: “Coun”

### G3 · Multiply three numbers — `g3-multiply-three-numbers`
- **T** slides: a/b slash fraction ×2 — e.g. “ract64 + 28 = 2Fractions2/7 + 3/7 = 3MoneyA QR 1 note, a 0.2”
- **T** teacher wording: a/b slash fraction ×2 — e.g. “clock. Warm-up 2 Fractions: 2/7 + 3/7 = Same notes as Warm”

### G3 · Number line to 10,000 — `g3-number-line-to-10000`
- **T** slides: a/b slash fraction ×4 — e.g. “★ Try this★★ Challenge14/10 + 3/10 = ___13 − 1/4 = ___2A pen”
- **T** teacher wording: a/b slash fraction ×3 — e.g. “m-up Warm-up (all boxes) 1 ★: 4/10 + 3/10 = ___ · 1 ★★: 3 −”

### G3 · Number lines with mixed numbers — `g3-number-lines-with-mixed-numbers`
- **T** slides: a/b slash fraction ×44 — e.g. “0100BCount on in fifths: 1, 1 1/5, ___1115CWhat fraction is”
- **T** guide: a/b slash fraction ×11 — e.g. “line: 30. Count on past 1: 1 2/5. Name an interval: 1/4. Ga”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “ck B Count on in fifths: 1, 1 1/5, ___ POINT Count on past”

### G3 · Partition a mixed number — `g3-partition-a-mixed-number`
- **T** slides: cent sign ×2 — e.g. “and 3 pennies = ___ cents= 43¢ [slide 4] Warm-up answers: ★”
- **T** slides: "cents" ×3 — e.g. “, 4 dimes and 2 nickels = ___ cents [slide 3] Warm-up answer”
- **T** slides: a/b slash fraction ×43 — e.g. “+ ___5250BCount on in thirds: 2/3, 1, ___231CWhat fraction i”
- **T** guide: a/b slash fraction ×26 — e.g. “t it in more than one way: “3 2/5 = 3 + 2/5 = 1 + 2 2/5.” D”
- **T** teacher wording: "cents" ×2 — e.g. “: 4 dimes and 3 pennies = ___ cents · 4 ★★: 1 quarter, 4 dim”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “Check B Count on in thirds: 2/3, 1, ___ POINT Count on pa”

### G3 · Partition shapes into equal areas — `g3-partition-shapes-into-equal-areas`
- **T** slides: cent sign ×1 — e.g. “els and 2 pennies = cents= 92¢ [slide 4] Check: what do I a”
- **T** slides: "cents" ×2 — e.g. “s, 3 nickels and 2 pennies = cents [slide 3] .w4grid{displa”
- **T** slides: a/b slash fraction ×19 — e.g. “ction = 1 of the equal parts: 1/4كسر الوحدة (kasr al-wahda)1”
- **T** guide: a/b slash fraction ×6 — e.g. “l-wahda 1 of the equal parts: 1/4 LESSON SNAPSHOT LESSON IN”
- **T** teacher wording: "cents" ×1 — e.g. “rs, 3 nickels and 2 pennies = cents Same notes as Warm-up 3.”
- **T** teacher wording: a/b slash fraction ×22 — e.g. “POINT 4 equal parts: each is 1/4 of the area. SAY “The sh”

### G3 · Represent numbers to 1,000 — `g3-represent-numbers-to-1000`
- **E** lesson page missing
- **E** files: folder missing

### G3 · Represent numbers to 10,000 — `g3-represent-numbers-to-10000`
- **T** slides: cent sign ×6 — e.g. “kel = ___ cents2A pen costs 45¢. An eraser costs 30¢. Total”
- **T** slides: "cents" ×2 — e.g. “/926 dimes and 1 nickel = ___ cents= 65¢34 × 6 = ___= 244A b”
- **T** slides: a/b slash fraction ×7 — e.g. “★★ Challenge1Which is bigger: 5/9 or 7/9?11 − 4/9 = ___26 di”
- **T** teacher wording: cent sign ×2 — e.g. “_ cents · 2 ★★: A pen costs 45¢. An eraser costs 30¢. Total”
- **T** teacher wording: "cents" ×2 — e.g. “★: 6 dimes and 1 nickel = ___ cents · 2 ★★: A pen costs 45¢.”
- **T** teacher wording: a/b slash fraction ×3 — e.g. “boxes) 1 ★: Which is bigger: 5/9 or 7/9? · 1 ★★: 1 − 4/9 =”

### G3 · Roman numerals — `g3-roman-numerals`
- **T** slides: cent sign ×2 — e.g. “6/926 nickels = ___ cents= 30¢34 × 8 = ___= 324How many ver”
- **T** slides: "cents" ×2 — e.g. “or 6/9?= 6/926 nickels = ___ cents= 30¢34 × 8 = ___= 324How”
- **T** slides: a/b slash fraction ×10 — e.g. “★★ Challenge1Which is bigger: 2/9 or 6/9?13/10 + 4/10 + 2/10”
- **T** teacher wording: "cents" ×2 — e.g. “= ___ · 2 ★: 6 nickels = ___ cents · 2 ★★: 1 quarter, 3 dim”
- **T** teacher wording: a/b slash fraction ×5 — e.g. “boxes) 1 ★: Which is bigger: 2/9 or 6/9? · 1 ★★: 3/10 + 4/1”

### G3 · Round to the nearest 10 — `g3-round-to-the-nearest-10`
- **T** slides: cent sign ×6 — e.g. “= ___ cents4An apple costs 45¢. A banana costs 38¢. Total =”
- **T** slides: "cents" ×3 — e.g. “banana costs 38¢. Total = ___ cents [slide 3] Warm-up answer”
- **T** slides: a/b slash fraction ×6 — e.g. “★★ Challenge1Which is bigger: 3/7 or 6/7?12 − 3/4 = ___2How”
- **T** teacher wording: cent sign ×2 — e.g. “ents · 4 ★★: An apple costs 45¢. A banana costs 38¢. Total =”
- **T** teacher wording: "cents" ×2 — e.g. “: 4 dimes and 2 nickels = ___ cents · 4 ★★: An apple costs 4”
- **T** teacher wording: a/b slash fraction ×3 — e.g. “boxes) 1 ★: Which is bigger: 3/7 or 6/7? · 1 ★★: 2 − 3/4 =”

### G3 · Round to the nearest 10, 100 or 1,000 — `g3-round-to-the-nearest-10-100-or-1000`
- **T** slides: a/b slash fraction ×8 — e.g. “★★ Challenge1Which is bigger: 4/9 or 7/9?1Which is bigger: 5”
- **T** teacher wording: a/b slash fraction ×4 — e.g. “boxes) 1 ★: Which is bigger: 4/9 or 7/9? · 1 ★★: Which is b”

### G3 · Round to the nearest 100 — `g3-round-to-the-nearest-100`
- **T** slides: a/b slash fraction ×4 — e.g. “0★ Try this★★ Challenge13/9 + 4/9 = ___11 − 7/10 = ___2Chart”
- **T** teacher wording: a/b slash fraction ×3 — e.g. “m-up Warm-up (all boxes) 1 ★: 3/9 + 4/9 = ___ · 1 ★★: 1 − 7/”

### G3 · Subtract from mixed numbers — `g3-subtract-from-mixed-numbers`
- **T** slides: a/b slash fraction ×50 — e.g. “ct from mixed numbersASplit 3 2/6 into a whole and a fractio”
- **T** guide: a/b slash fraction ×37 — e.g. “eak a whole.” Do not miss: 1 2/5 − 4/5 is NOT impossible: b”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “r row. Check Check A Split 3 2/6 into a whole and a fractio”

### G3 · Subtract from whole amounts — `g3-subtract-from-whole-amounts`
- **T** slides: cent sign ×4 — e.g. “= ___ cents4A pencil costs 35¢. You pay with 2 quarters. Ch”
- **T** slides: "cents" ×3 — e.g. “with 2 quarters. Change = ___ cents [slide 3] Warm-up answer”
- **T** slides: a/b slash fraction ×50 — e.g. “1 whole = ___ fifths1=5B8/8 − 2/8 = ___88−28=8C8/4 = ___ who”
- **T** guide: a/b slash fraction ×34 — e.g. “ith the same denominator (1 = 8/8, 2 = 16/8), so you can sub”
- **T** teacher wording: cent sign ×1 — e.g. “ents · 4 ★★: A pencil costs 35¢. You pay with 2 quarters. Ch”
- **T** teacher wording: "cents" ×2 — e.g. “: 3 dimes and 4 nickels = ___ cents · 4 ★★: A pencil costs 3”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “secure, run the TA pre-teach (6/6 = 1, 8/4 = 2). SAY “How”

### G3 · Subtract two fractions — `g3-subtract-two-fractions`
- **T** slides: a/b slash fraction ×50 — e.g. “?Subtract two fractionsA3/7 + 2/7 = ___37+27=7B4 parts. Cros”
- **T** guide: a/b slash fraction ×22 — e.g. “part size and never changes (5/8 − 3/8 = 2/8, not 2/0). Sho”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “the time row. Check Check A 3/7 + 2/7 = ___ POINT Add sam”

### G3 · Thousands — `g3-thousands`
- **T** slides: a/b slash fraction ×4 — e.g. “s★ Try this★★ Challenge11/4 + 2/4 = ___12 − 1/3 = ___2Half p”
- **T** teacher wording: a/b slash fraction ×3 — e.g. “m-up Warm-up (all boxes) 1 ★: 1/4 + 2/4 = ___ · 1 ★★: 2 − 1/”

### G3 · Understand improper fractions — `g3-understand-improper-fractions`
- **T** slides: dollar sign ×2 — e.g. “6 = ___41 dollar = ___ cents4$1 − 35¢ = ___ cents [slide 3]”
- **T** slides: cent sign ×4 — e.g. “_41 dollar = ___ cents4$1 − 35¢ = ___ cents [slide 3] Warm-u”
- **T** slides: "cents" ×3 — e.g. “ar = ___ cents4$1 − 35¢ = ___ cents [slide 3] Warm-up answer”
- **T** slides: "dollars" ×2 — e.g. “___32 × 9 = ___39 × 6 = ___41 dollar = ___ cents4$1 − 35¢ =”
- **T** slides: a/b slash fraction ×38 — e.g. “le44=wholeCCount in quarters: 1/4, 2/4, ___, ___14,24,4,4 [s”
- **T** guide: a/b slash fraction ×27 — e.g. “: “greater than OR equal to”: 5/5 is improper too. The denom”
- **T** teacher wording: dollar sign ×1 — e.g. “1 dollar = ___ cents · 4 ★★: $1 − 35¢ = ___ cents POINT Wa”
- **T** teacher wording: cent sign ×1 — e.g. “ar = ___ cents · 4 ★★: $1 − 35¢ = ___ cents POINT Warm-up i”
- **T** teacher wording: "cents" ×2 — e.g. “6 = ___ · 4 ★: 1 dollar = ___ cents · 4 ★★: $1 − 35¢ = ___ c”
- **T** teacher wording: "dollars" ×2 — e.g. “· 3 ★★: 9 × 6 = ___ · 4 ★: 1 dollar = ___ cents · 4 ★★: $1”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “and count each part. Check B 4/4 = ___ whole POINT n/n is”

### G3 · Understand the numerators of non-unit fractions — `g3-understand-the-numerators-of-non-unit-fractions`
- **T** slides: a/b slash fraction ×43 — e.g. “3 equal parts. 2 are shaded. 2/3 is shaded. [slide 9] I DoU”
- **T** guide: a/b slash fraction ×13 — e.g. “E CHECK Name a unit fraction: 1/4. Count equal parts: 6. Equ”
- **T** teacher wording: a/b slash fraction ×38 — e.g. “l parts.” WATCH FOR Writing 1/3 (counts the white parts).”

### G3 · Understand the whole — `g3-understand-the-whole`
- **T** slides: cent sign ×3 — e.g. “and 4 pennies = ___ cents= 54¢227 + 44 = ___= 71328 ÷ 7 = _”
- **T** slides: "cents" ×1 — e.g. “e15 dimes and 4 pennies = ___ cents= 54¢227 + 44 = ___= 7132”
- **T** slides: a/b slash fraction ×33 — e.g. “ed?BWhich is a unit fraction: 1/6 or 4/6?CAre the parts of t”
- **T** guide: a/b slash fraction ×16 — e.g. “rts are there, it is 1 whole: 6/6 = 1. The shaded and unshad”
- **T** teacher wording: "cents" ×1 — e.g. “: 5 dimes and 4 pennies = ___ cents · 1 ★★: Which is more mo”
- **T** teacher wording: a/b slash fraction ×47 — e.g. “bottom.” WATCH FOR Writing 2/3. Say: “Count ALL the parts”

### G4 · Add and subtract fractions with the same denominator — `g4-add-and-subtract-fractions-with-the-same-denominator`
- **T** slides: dollar sign ×2 — e.g. “Water is 35¢. Buy 2. Pay with $1. How much change? ___¢ [sli”
- **T** slides: cent sign ×8 — e.g. “ime + 1 nickel + 1 penny = ___¢4Water is 35¢. Buy 2. Pay wit”
- **T** slides: a/b slash fraction ×50 — e.g. “many fifths are shaded?BWrite 6/5 as a mixed number.65=5C1 w”
- **T** guide: a/b slash fraction ×33 — e.g. “: never add the denominators. 2/7 + 4/7 = 6/7, not 6/14. 3/4”
- **T** teacher wording: dollar sign ×1 — e.g. “Water is 35¢. Buy 2. Pay with $1. How much change? ___¢ POIN”
- **T** teacher wording: cent sign ×3 — e.g. “ime + 1 nickel + 1 penny = ___¢ · 4 ★★: Water is 35¢. Buy 2.”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “fails, run the TA pre-teach (6/10 on a bar) first. SAY “H”

### G4 · Add fractions with total greater than 1 — `g4-add-fractions-with-total-greater-than-1`
- **T** guide: a/b slash fraction ×2 — e.g. “greater than the denominator: 9/6 mixed number عدد كسري 'ada”

### G4 · Add fractions within 1 — `g4-add-fractions-within-1`
- **T** slides: literal HTML entity ×1 — e.g. “<, > or =: 58 3858385838= 58 &gt; 3841,425 × 4 = = 5,700 [s”
- **T** guide: a/b slash fraction ×2 — e.g. “ractions with the same value: 1/3 = 2/6 LESSON SNAPSHOT LESS”

### G4 · Add tenths and hundredths (rename tenths as hundredths) — `g4-add-tenths-and-hundredths-rename-tenths-as-hundredths`
- **T** slides: a/b slash fraction ×50 — e.g. “ply1,236 × 4 = 4FractionsFind 2/5 of 30.11111111111111111111”
- **T** guide: a/b slash fraction ×28 — e.g. “ractions with the same value: 3/10 = 30/100 LESSON SNAPSHOT”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “2. Warm-up 4 Fractions: Find 2/5 of 30. Same notes as Warm-”

### G4 · Add to a mixed number — `g4-add-to-a-mixed-number`
- **T** guide: a/b slash fraction ×1 — e.g. “hole number and a fraction: 2 3/5 whole الكل al-kull 1 full”

### G4 · Add two mixed numbers — `g4-add-two-mixed-numbers`
- **E** lesson page missing
- **E** files: folder missing

### G4 · Angles are additive: find an unknown angle in a decomposed angle — `g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle`
- **T** slides: a/b slash fraction ×4 — e.g. “ltiply8 × 9 = 2Fractions5/6 − 2/6 = 56−26=63Add and subtract”
- **T** teacher wording: a/b slash fraction ×2 — e.g. “box 4. Warm-up 2 Fractions: 5/6 − 2/6 = Same notes as Warm”

### G4 · Common factors — `g4-common-factors`
- **T** slides: cent sign ×6 — e.g. “___36 dimes + 2 nickels = ___¢3A ticket costs 65¢. You pay”
- **T** slides: literal HTML entity ×1 — e.g. “¢4Write <, > or =: 4/6 ○ 2/6= &gt; [slide 4] Warm-up answers”
- **T** slides: a/b slash fraction ×4 — e.g. “your change?4Write <, > or =: 4/6 ○ 2/641/3 = ___/6 [slide 3”
- **T** teacher wording: cent sign ×2 — e.g. “3 ★: 6 dimes + 2 nickels = ___¢ · 3 ★★: A ticket costs 65¢.”
- **T** teacher wording: a/b slash fraction ×3 — e.g. “ange? · 4 ★: Write <, > or =: 4/6 ○ 2/6 · 4 ★★: 1/3 = ___/6”

### G4 · Common multiples — `g4-common-multiples`
- **T** slides: cent sign ×6 — e.g. “er + 2 dimes + 4 pennies = ___¢3A pencil costs 37¢. You pay”
- **T** teacher wording: cent sign ×2 — e.g. “er + 2 dimes + 4 pennies = ___¢ · 3 ★★: A pencil costs 37¢.”

### G4 · Compare and order fractions greater than 1 — `g4-compare-and-order-fractions-greater-than-1`
- **T** slides: a/b slash fraction ×50 — e.g. “__/1075=10BHow many wholes in 9/4?CWrite <, > or =: 9/7 ○ 11”
- **T** guide: a/b slash fraction ×26 — e.g. “h. A bar shows the true size: 12/8 < 12/5 although 12 = 12.”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “the time row. Check Check A 7/5 = ___/10 POINT Scale to a”

### G4 · Compare fractions less than 1 — `g4-compare-fractions-less-than-1`
- **T** slides: a/b slash fraction ×50 — e.g. “ch number is the numerator in 3/8?CIs 3/8 less than 1/2? [sl”
- **T** guide: a/b slash fraction ×23 — e.g. “tion” is the big error (Tiny: 2/3 < 2/9). KEY MODEL Two ali”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “the time row. Check Check A 2/5 = ___/20 POINT Make an eq”

### G4 · Convert improper fractions to mixed numbers — `g4-convert-improper-fractions-to-mixed-numbers`
- **T** slides: a/b slash fraction ×50 — e.g. “e?BWhich is the mixed number: 7/3 or 2 1/3?C17 ÷ 5 = r 17 ÷”
- **T** guide: a/b slash fraction ×25 — e.g. “ual to) the denominator, like 7/3 mixed number عدد كسري 'ada”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “B Which is the mixed number: 7/3 or 2 1/3? In this problem”

### G4 · Convert mixed numbers to improper fractions — `g4-convert-mixed-numbers-to-improper-fractions`
- **T** slides: a/b slash fraction ×48 — e.g. “ich is the improper fraction: 7/2 or 3 1/2? [slide 6] Check”
- **T** guide: a/b slash fraction ×20 — e.g. “changed for its parts, then 5 1/6 = 5 × 6/6 + 1/6 = 31/6. A”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “run the TA pre-teach (build 3 3/4 from cubes) before the mai”

### G4 · Customary capacity: cups, pints, quarts and gallons — `g4-customary-capacity-cups-pints-quarts-and-gallons`
- **T** slides: literal HTML entity ×1 — e.g. “> or =: 0.6 0.450.60.45= 0.6 &gt; 0.45 [slide 4] Check: wha”

### G4 · Customary length and weight - inches, feet, yards, ounces and pounds — `g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds`
- **T** slides: a/b slash fraction ×4 — e.g. “3 cm.6 cm3 cm4Fractions3/5 + 4/5 = [slide 3] .w4grid{displ”
- **T** teacher wording: a/b slash fraction ×2 — e.g. “rm-up 2. Warm-up 4 Fractions: 3/5 + 4/5 = Same notes as Warm”

### G4 · Decimal sequences — `g4-decimal-sequences`
- **T** slides: literal HTML entity ×2 — e.g. “<, > or =: 34 5834583458= 34 &gt; 58 (68 &gt; 58)45,280 ÷ 6”

### G4 · Decompose a fraction into a sum of fractions (equations and drawings) — `g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings`
- **T** slides: dollar sign ×2 — e.g. “cm. Perimeter = cm4MoneyPay $1 for a 38¢ pencil. How much”
- **T** slides: cent sign ×5 — e.g. “ter = cm4MoneyPay $1 for a 38¢ pencil. How much change? ¢ [”
- **T** slides: a/b slash fraction ×50 — e.g. “eighths are shaded?3 eighths (3/8)B1 whole = /51=55/5C5 = 2”
- **T** guide: a/b slash fraction ×32 — e.g. “kasr al-wahda 1 on top, like 1/8 sum المجموع al-majmu' the”
- **T** teacher wording: dollar sign ×1 — e.g. “rm-up 2. Warm-up 4 Money: Pay $1 for a 38¢ pencil. How much”
- **T** teacher wording: cent sign ×2 — e.g. “rm-up 4 Money: Pay $1 for a 38¢ pencil. How much change? ¢ S”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “with me.” WATCH FOR Saying 3/5 (counting the unshaded par”

### G4 · Divide with remainders — `g4-divide-with-remainders`
- **T** slides: cent sign ×6 — e.g. “enge13 dimes + 5 pennies = ___¢1You have 2 quarters and 4 ni”
- **T** slides: a/b slash fraction ×6 — e.g. “le the fraction equal to 1/2: 2/4, 2/3, 1/443/4 = ___/8 [sli”
- **T** teacher wording: cent sign ×2 — e.g. “1 ★: 3 dimes + 5 pennies = ___¢ · 1 ★★: You have 2 quarters”
- **T** teacher wording: a/b slash fraction ×4 — e.g. “le the fraction equal to 1/2: 2/4, 2/3, 1/4 · 4 ★★: 3/4 = __”

### G4 · Efficient division — `g4-efficient-division`
- **T** slides: cent sign ×10 — e.g. “it?21 quarter + 4 dimes = ___¢2You have 80¢. You buy a penc”
- **T** teacher wording: cent sign ×4 — e.g. “2 ★: 1 quarter + 4 dimes = ___¢ · 2 ★★: You have 80¢. You bu”

### G4 · Extend growing shape patterns — `g4-extend-growing-shape-patterns`
- **T** slides: cent sign ×2 — e.g. “utes after 6:30? 4MoneyMake 85¢ with the fewest coins. How m”
- **T** slides: a/b slash fraction ×6 — e.g. “actionsWhich is the smallest: 1/2, 1/8 or 1/4?3TimeWhat time”
- **T** teacher wording: cent sign ×1 — e.g. “up 2. Warm-up 4 Money: Make 85¢ with the fewest coins. How m”
- **T** teacher wording: a/b slash fraction ×3 — e.g. “tions: Which is the smallest: 1/2, 1/8 or 1/4? Same notes as”

### G4 · Factors — `g4-factors`
- **T** slides: a/b slash fraction ×12 — e.g. “___2Circle the unit fraction: 3/5, 1/6, 2/32Order from small”
- **T** teacher wording: a/b slash fraction ×6 — e.g. “★: Circle the unit fraction: 3/5, 1/6, 2/3 · 2 ★★: Order fr”

### G4 · Find emergent features (e.g., units digit cycle) — `g4-find-emergent-features-e-g-units-digit-cycle`
- **T** slides: cent sign ×3 — e.g. “2Money2 quarters + 3 dimes = ¢3ShapesVertices in all: 2 pen”
- **T** slides: a/b slash fraction ×1 — e.g. “en. What fraction is eaten? = 3/822 quarters + 3 dimes = ¢=”
- **T** teacher wording: cent sign ×1 — e.g. “Money: 2 quarters + 3 dimes = ¢ Same notes as Warm-up 1. War”

### G4 · Find fractions equivalent to a non-unit fraction — `g4-find-fractions-equivalent-to-a-non-unit-fraction`
- **T** slides: a/b slash fraction ×50 — e.g. “ircle the non-unit fractions: 3/5, 1/8, 5/6, 1/3B1/2 = /412=”
- **T** guide: a/b slash fraction ×32 — e.g. “ahda more than 1 on top, like 3/4 equivalent كسور متكافئة ku”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “ircle the non-unit fractions: 3/5, 1/8, 5/6, 1/3 In this pro”

### G4 · Find fractions equivalent to a unit fraction — `g4-find-fractions-equivalent-to-a-unit-fraction`
- **T** slides: a/b slash fraction ×50 — e.g. “es?3FractionsWhich is bigger: 1/3 or 1/5?4Prime numbersIs 29”
- **T** guide: a/b slash fraction ×23 — e.g. “kasr al-wahda 1 on top, like 1/2, 1/3, 1/4 equivalent كسور”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “3 Fractions: Which is bigger: 1/3 or 1/5? Same notes as Warm”

### G4 · Follow a given rule to extend a number pattern — `g4-follow-a-given-rule-to-extend-a-number-pattern`
- **T** slides: a/b slash fraction ×1 — e.g. “n 5,742 is = 70021/2 = /4= 2 (2/4)3A rectangle is 15 m by 9”
- **T** teacher wording: a/b slash fraction ×1 — e.g. “ready. Warm-up 2 Fractions: 1/2 = /4 Same notes as Warm-up”

### G4 · Line plots with fractions — `g4-line-plots-with-fractions`
- **T** slides: a/b slash fraction ×47 — e.g. “Divide72 ÷ 8 = 2DecimalsWrite 3/10 as a decimal.310=3Add and”
- **T** guide: a/b slash fraction ×8 — e.g. “scale keeps one denominator (2/8, not 1/4) so subtracting i”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “2. Warm-up 2 Decimals: Write 3/10 as a decimal. Same notes”

### G4 · Measurement word problems: distance, time, mass, money and capacity — `g4-measurement-word-problems-distance-time-mass-money-and-capacity`
- **T** slides: a/b slash fraction ×6 — e.g. “ltiply6 × 7 = 2Fractions2/8 + 5/8 = 3Subtract1,000 − 365 = 4”
- **T** teacher wording: a/b slash fraction ×14 — e.g. “box 2. Warm-up 2 Fractions: 2/8 + 5/8 = Same notes as Warm”

### G4 · Multi-step word problems: divide and interpret the remainder — `g4-multi-step-word-problems-divide-and-interpret-the-remainder`
- **T** slides: a/b slash fraction ×3 — e.g. “by 4 people. Each person gets 1/4 [slide 6] Let's learnMulti”
- **T** guide: a/b slash fraction ×1 — e.g. “as a fraction: 1 pizza by 4 = 1/4 each. Gate: if students ca”
- **T** teacher wording: a/b slash fraction ×4 — e.g. “et?” WATCH FOR Writing 4 or 1/1. “Each person gets 1 of th”

### G4 · Multiples — `g4-multiples`
- **T** slides: a/b slash fraction ×8 — e.g. “10,000. ___3Which is greater: 1/4 or 1/6?3Write <, > or =: 3”
- **T** teacher wording: a/b slash fraction ×4 — e.g. “___ · 3 ★: Which is greater: 1/4 or 1/6? · 3 ★★: Write <, >”

### G4 · Multiples of 10, 100 and 1,000 — `g4-multiples-of-10-100-and-1000`
- **T** slides: cent sign ×5 — e.g. “?43 quarters + 3 pennies = ___¢4Make 60¢ with exactly 3 coin”
- **T** teacher wording: cent sign ×2 — e.g. “: 3 quarters + 3 pennies = ___¢ · 4 ★★: Make 60¢ with exactl”

### G4 · Multiplicative comparison: times as many — `g4-multiplicative-comparison-times-as-many`
- **T** slides: dollar sign ×13 — e.g. “on: times as many3A pen costs $4. A book costs 5 times as mu”
- **T** slides: cent sign ×5 — e.g. “,000 + + 54MoneyA snack is 80¢. You have 2 quarters. How mu”
- **T** teacher wording: dollar sign ×14 — e.g. “y as 3?” We Do 3 A pen costs $4. A book costs 5 times as mu”
- **T** teacher wording: cent sign ×2 — e.g. “Warm-up 4 Money: A snack is 80¢. You have 2 quarters. How mu”
- **T** teacher wording: "dollars" ×1 — e.g. “ng $12 (8 + 4). “Is it 4 more dollars or 4 copies of $8?” E”

### G4 · Multiplicative comparison word problems: how many times as many? (unknown multiplier) — `g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier`
- **T** slides: dollar sign ×18 — e.g. “nown multiplier)3A bike costs $72. It costs 8 times as much”
- **T** slides: a/b slash fraction ×6 — e.g. “fraction is equal to 1 whole: 3/4, 4/4 or 1/4?3TimeWhat time”
- **T** guide: dollar sign ×2 — e.g. “the unknown multiplier. Lily $28 is 4 times as much as Sam:”
- **T** teacher wording: dollar sign ×19 — e.g. “rs of 4. I Do 3 A bike costs $72. It costs 8 times as much”
- **T** teacher wording: a/b slash fraction ×3 — e.g. “fraction is equal to 1 whole: 3/4, 4/4 or 1/4? Same notes as”

### G4 · Multiply a 2-digit number by a 2-digit number — `g4-multiply-a-2-digit-number-by-a-2-digit-number`
- **T** slides: cent sign ×6 — e.g. “ers + 1 dime + 3 pennies = ___¢3You have 3 quarters. A drink”
- **T** slides: literal HTML entity ×2 — e.g. “r1Write <, > or =: 5/8 ○ 7/8= &lt;2Lunch starts at 12:10. It”
- **T** slides: a/b slash fraction ×6 — e.g. “★★ Challenge1Write <, > or =: 5/8 ○ 7/81Write <, > or =: 3/4”
- **T** teacher wording: cent sign ×2 — e.g. “ers + 1 dime + 3 pennies = ___¢ · 3 ★★: You have 3 quarters.”
- **T** teacher wording: a/b slash fraction ×4 — e.g. “boxes) 1 ★: Write <, > or =: 5/8 ○ 7/8 · 1 ★★: Write <, > o”

### G4 · Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) — `g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30`
- **T** slides: literal HTML entity ×1 — e.g. “9 45,90945,09945,909= 45,099 &lt; 45,909360,000 − 23,450 =”
- **T** slides: a/b slash fraction ×5 — e.g. “000 − 23,450 = 4FractionsFind 3/8 + 4/8.3848 [slide 3] .w4gr”
- **T** teacher wording: a/b slash fraction ×2 — e.g. “2. Warm-up 4 Fractions: Find 3/8 + 4/8. Same notes as Warm-”

### G4 · Order fractions less than 1 — `g4-order-fractions-less-than-1`
- **T** slides: dollar sign ×14 — e.g. “housands are in 53,000? ___2A $5 bill, a $1 bill and 3 dimes”
- **T** slides: cent sign ×8 — e.g. “ill and 3 dimes = $___ and ___¢2A book is $6 and 40¢. Pay wi”
- **T** slides: a/b slash fraction ×50 — e.g. “less than 1AWhich is greater: 3/12 or 9/12?B1/5 = ___/2015=2”
- **T** guide: a/b slash fraction ×40 — e.g. “ders by the raw denominators (1/10 > 2/5 > 1/2), which is ex”
- **T** teacher wording: dollar sign ×6 — e.g. “s are in 53,000? ___ · 2 ★: A $5 bill, a $1 bill and 3 dimes”
- **T** teacher wording: cent sign ×3 — e.g. “ill and 3 dimes = $___ and ___¢ · 2 ★★: A book is $6 and 40¢”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “eck Check A Which is greater: 3/12 or 9/12? POINT Same deno”

### G4 · Points, lines, line segments and rays — `g4-points-lines-line-segments-and-rays`
- **T** slides: a/b slash fraction ×2 — e.g. “ply2,465 × 3 = 4FractionsFind 3/4 of 20.11111111111111111111”
- **T** teacher wording: a/b slash fraction ×1 — e.g. “2. Warm-up 4 Fractions: Find 3/4 of 20. Same notes as Warm-”

### G4 · Prime numbers — `g4-prime-numbers`
- **T** slides: dollar sign ×2 — e.g. “arters + 2 nickels = ___¢4Pay $1 for a 45¢ juice. How much c”
- **T** slides: cent sign ×8 — e.g. “_43 quarters + 2 nickels = ___¢4Pay $1 for a 45¢ juice. How”
- **T** teacher wording: dollar sign ×1 — e.g. “2 nickels = ___¢ · 4 ★★: Pay $1 for a 45¢ juice. How much c”
- **T** teacher wording: cent sign ×3 — e.g. “: 3 quarters + 2 nickels = ___¢ · 4 ★★: Pay $1 for a 45¢ jui”

### G4 · Recognise equivalent fractions — `g4-recognise-equivalent-fractions`
- **T** slides: a/b slash fraction ×42 — e.g. “aded parts the same size?Yes. 1/2 = 2/4 [slide 6] Let's lear”
- **T** guide: a/b slash fraction ×24 — e.g. “o not miss: check BOTH parts. 2/5 and 10/30: the top is × 5”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “n wall. Warm-up 2 Fractions: 1/4 = /8 Same notes as Warm-up”

### G4 · Short division — `g4-short-division`
- **T** slides: cent sign ×5 — e.g. “art?44 nickels + 3 dimes = ___¢4Make 70¢ with exactly 4 coin”
- **T** slides: literal HTML entity ×1 — e.g. “and 312 ÷ 3 = 104, so 525 ÷ 5 &gt; 312 ÷ 37★★★Tiny says 618”
- **T** teacher wording: cent sign ×2 — e.g. “4 ★: 4 nickels + 3 dimes = ___¢ · 4 ★★: Make 70¢ with exactl”

### G4 · Solve problems with multiplication — `g4-solve-problems-with-multiplication`
- **T** slides: dollar sign ×3 — e.g. “tiplication412 children raise $85 each. 8 children raise $40”
- **T** slides: cent sign ×4 — e.g. “ers more than 8 dimes?= No: 75¢ is less than 80¢4456 + 237 =”
- **T** slides: a/b slash fraction ×6 — e.g. “★ Challenge1Which is smaller: 1/3 or 1/10?14/6 = ___/32Ali r”
- **T** teacher wording: dollar sign ×3 — e.g. “e. We Do 4 12 children raise $85 each. 8 children raise $40”
- **T** teacher wording: a/b slash fraction ×3 — e.g. “boxes) 1 ★: Which is smaller: 1/3 or 1/10? · 1 ★★: 4/6 = ___”

### G5 · Add and subtract decimals — `g5-add-and-subtract-decimals`
- **T** slides: a/b slash fraction ×10 — e.g. “Which fraction is equal to ½: 2/6, 3/6 or 4/6?1Write <, > or”
- **T** teacher wording: a/b slash fraction ×4 — e.g. “Which fraction is equal to ½: 2/6, 3/6 or 4/6? · 1 ★★: Write”

### G5 · Add and subtract simple fractions — `g5-add-and-subtract-simple-fractions`
- **T** guide: a/b slash fraction ×2 — e.g. “ractions with the same value: 1/4 = 3/12 simplify تبسيط tabs”

### G5 · Compare and order (denominator) — `g5-compare-and-order-denominator`
- **T** slides: literal HTML entity ×25 — e.g. “12, 18 or 24?12C38 58385838 &lt; 58 [slide 6] .sfrac{displ”
- **T** guide: a/b slash fraction ×5 — e.g. “ractions with the same value: 2/3 = 8/12 LESSON SNAPSHOT LES”
- **T** teacher wording: a/b slash fraction ×3 — e.g. “is less than 5 parts, so 38 < 5/8. DO The denominators are”

### G5 · Compare and order (numerator) — `g5-compare-and-order-numerator`
- **T** slides: literal HTML entity ×22 — e.g. “rder (numerator)A37 57375737 &lt; 57B37 = /143714=× 2× 2614”
- **T** slides: a/b slash fraction ×1 — e.g. “er (numerator)4Tiny says 14 < 1/5 because 4 < 5. Is Tiny rig”
- **T** guide: a/b slash fraction ×4 — e.g. “ECK Same denominator: 3 7 < 5/7. Equivalent fractions: 3”
- **T** teacher wording: a/b slash fraction ×16 — e.g. “cut into more parts), so 49 < 4/5. SAY Students: “The nume”

### G5 · Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left — `g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left`
- **T** slides: a/b slash fraction ×37 — e.g. “es the place to its right and 1/10 of the place to its left”
- **T** guide: a/b slash fraction ×7 — e.g. “ch one place to the left, and 1/10 as much one place to the”
- **T** teacher wording: a/b slash fraction ×13 — e.g. “es the place to its right and 1/10 of the place to its left”

### G5 · Convert customary units of length (inches, feet, yards, miles) — `g5-convert-customary-units-of-length-inches-feet-yards-miles`
- **T** teacher wording: a/b slash fraction ×1 — e.g. “box 3. Warm-up 2 Fractions: 3/4 of 20 = Same notes as Warm”

### G5 · Divide a whole number by a unit fraction — `g5-divide-a-whole-number-by-a-unit-fraction`
- **T** slides: a/b slash fraction ×27 — e.g. “414141 whole14141414Rule: 3 ÷ 1/4 means: how many 1/4s are i”
- **T** guide: a/b slash fraction ×15 — e.g. “any of that fraction fit: 3 ÷ 1/4 = 12 because 1 whole has 4”
- **T** teacher wording: a/b slash fraction ×47 — e.g. “. Write 3. WATCH FOR Writing 1/3. Say: “How many parts?” E”

### G5 · Divide by 10, 100 and 1,000 — `g5-divide-by-10-100-and-1000`
- **T** slides: a/b slash fraction ×4 — e.g. “ry this★★ Challenge1Simplify: 6/8 = ___1Simplify: 12/18 = __”
- **T** teacher wording: a/b slash fraction ×2 — e.g. “up (all boxes) 1 ★: Simplify: 6/8 = ___ · 1 ★★: Simplify: 12”

### G5 · Divide by a decimal — `g5-divide-by-a-decimal`
- **T** slides: dollar sign ×8 — e.g. “a decimal4How many quarters ($0.25) make $3.00?$3.00 ÷ $0.2”
- **T** guide: dollar sign ×1 — e.g. “?” Quarters: “4 quarters make $1.” PARTNER TALK Partner A r”
- **T** teacher wording: dollar sign ×10 — e.g. “. We Do 4 How many quarters ($0.25) make $3.00? POINT 4 qu”
- **T** teacher wording: "cents" ×5 — e.g. “2 ELL: Teach “quarter” = 25 cents. Tier 2: Play quarters:”
- **T** teacher wording: "dollars" ×1 — e.g. “5 = 8. SAY Students: “Change dollars to cents first.” WATC”

### G5 · Divide decimals by integers — `g5-divide-decimals-by-integers`
- **T** slides: dollar sign ×3 — e.g. “? Explain.8★★★5 friends share $9.75 equally. How much does e”
- **T** teacher wording: dollar sign ×5 — e.g. “u Do 8 ★★★ ★★★5 friends share $9.75 equally. How much does e”
- **T** teacher wording: "cents" ×2 — e.g. “r 2. 47 dimes ÷ 5 = 9 r 3. 25 cents ÷ 5 = 5. SAY Students:”
- **T** teacher wording: "dollars" ×1 — e.g. “L: Teach “share equally” and “dollars, dimes, cents”. Tier 2”

### G5 · Equivalent fractions and simplifying — `g5-equivalent-fractions-and-simplifying`
- **T** guide: a/b slash fraction ×3 — e.g. “ractions with the same value: 6/9 = 2/3 LESSON SNAPSHOT LESS”

### G5 · Equivalent fractions on a number line — `g5-equivalent-fractions-on-a-number-line`
- **T** guide: a/b slash fraction ×2 — e.g. “ractions with the same value: 2/6 = 1/3 interval فترة fatra”

### G5 · Find the area of a rectangle with fractional side lengths — `g5-find-the-area-of-a-rectangle-with-fractional-side-lengths`
- **T** slides: a/b slash fraction ×47 — e.g. “ltiply8 × 6 = 2Fractions5/6 − 2/6 = 3Decimals0.6 × 4 = 4Expr”
- **T** guide: a/b slash fraction ×19 — e.g. “cm by 3 cm rectangle: 12 cm². 1/2 × 1/3 = 1/6. 3/4 × 2/5 = 6”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “box 2. Warm-up 2 Fractions: 5/6 − 2/6 = Same notes as Warm”

### G5 · Form ordered pairs from corresponding terms — `g5-form-ordered-pairs-from-corresponding-terms`
- **T** teacher wording: dollar sign ×2 — e.g. “s x, dollars is y. Week 0 has $0.” WATCH FOR Writing (5, 1”
- **T** teacher wording: "dollars" ×6 — e.g. “OINT A money context: (week, dollars). Each y is 5 times x.”

### G5 · Fraction line plots — `g5-fraction-line-plots`
- **T** slides: a/b slash fraction ×3 — e.g. “2 wide, 2 tall.3Fractions3 ÷ 1/4 = 4Divide1,248 ÷ 4 = [sli”
- **T** guide: a/b slash fraction ×1 — e.g. “¾. Equivalent fractions: ½ = 4/8. Gate: if students cannot”
- **T** teacher wording: a/b slash fraction ×7 — e.g. “p 1. Warm-up 3 Fractions: 3 ÷ 1/4 = Same notes as Warm-up 2.”

### G5 · Generate two sequences using two different rules — `g5-generate-two-sequences-using-two-different-rules`
- **T** slides: dollar sign ×15 — e.g. “two different rules4Sam saves $2 each week. Kim saves $6 eac”
- **T** guide: dollar sign ×1 — e.g. “ney: week 0 is the start with $0. PARTNER TALK Partner A fi”
- **T** teacher wording: dollar sign ×7 — e.g. “or half?” We Do 4 Sam saves $2 each week. Kim saves $6 eac”
- **T** teacher wording: "dollars" ×3 — e.g. “T A money context: weeks and dollars. Kim has 3 times as mu”

### G5 · Mental calculations and estimation — `g5-mental-calculations-and-estimation`
- **T** slides: dollar sign ×20 — e.g. “on to add.2★Round and adjust: $49 + $793★Round and adjust: 9”
- **T** teacher wording: dollar sign ×31 — e.g. “You Do 2 ★ ★Round and adjust: $49 + $79 POINT Round up, add”
- **T** teacher wording: "cents" ×4 — e.g. “.99 to $10. DO $5.99 → $6: 1 cent. $6 → $10: $4. Add: $4.01”
- **T** teacher wording: "dollars" ×3 — e.g. “?” ELL / TIER 2 ELL: Teach “dollars”. Frame: “I took off _”

### G5 · Multiplication as scaling — `g5-multiplication-as-scaling`
- **T** slides: a/b slash fraction ×23 — e.g. “ltiply9 × 7 = 2Fractions3/8 + 2/8 = 3Order of operations4 +”
- **T** guide: a/b slash fraction ×15 — e.g. “ng always makes bigger.” Show 1/2 × 6 = 3 with the bars. WA”
- **T** teacher wording: a/b slash fraction ×50 — e.g. “box 2. Warm-up 2 Fractions: 3/8 + 2/8 = Same notes as Warm”

### G5 · Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern — `g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern`
- **T** slides: a/b slash fraction ×2 — e.g. “tionsWrite as a mixed number: 7/4 = 2DataTemperatures: Sunda”
- **T** teacher wording: a/b slash fraction ×1 — e.g. “ons: Write as a mixed number: 7/4 = POINT Warm-up is review”

### G5 · Multiply and divide decimals in context — `g5-multiply-and-divide-decimals-in-context`
- **T** slides: dollar sign ×45 — e.g. “h the car 7 times. Ron earned $29.40 and got the same amount”
- **T** slides: "cents" ×1 — e.g. “4.67. Shop B is cheaper (by 1 cent).7★★★It costs $2.32 to ma”
- **T** guide: dollar sign ×12 — e.g. “es keep their decimal places ($4.20, not $4.2). Two-step pro”
- **T** teacher wording: dollar sign ×47 — e.g. “h the car 7 times. Ron earned $29.40 and got the same amount”
- **T** teacher wording: "cents" ×5 — e.g. “r 3. 16 dimes ÷ 5 = 3 r 4. 15 cents ÷ 5 = 3. SAY Students:”

### G5 · Multiply decimals by decimals — `g5-multiply-decimals-by-decimals`
- **T** slides: dollar sign ×8 — e.g. “imals by decimals4Apples cost $1.20 a pound. Max buys 2.5 po”
- **T** guide: dollar sign ×1 — e.g. “dths.” Money: write 2 places: $3.00. PARTNER TALK Partner A”
- **T** teacher wording: dollar sign ×9 — e.g. “he fact. We Do 4 Apples cost $1.20 a pound. Max buys 2.5 po”

### G5 · Multiply decimals by integers — `g5-multiply-decimals-by-integers`
- **T** slides: a/b slash fraction ×3 — e.g. “rgest: ⅔, ⅝, ¾= ⅝, ⅔, ¾ (⅝ is 3/8 from 1, ⅔ is 1/3 from 1, ¾”

### G5 · Order of operations — `g5-order-of-operations`
- **T** slides: dollar sign ×7 — e.g. “ow many are left?8★★★Dora has $100. Dora is given $25 more.”
- **T** teacher wording: dollar sign ×3 — e.g. “ed. You Do 8 ★★★ ★★★Dora has $100. Dora is given $25 more.”

### G5 · Read and write decimals to thousandths in word form and expanded form — `g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form`
- **T** slides: a/b slash fraction ×3 — e.g. “562What fraction is shaded?= 3/834,325 + 1,248 = = 5,5734Fi”
- **T** guide: a/b slash fraction ×2 — e.g. “4). CHECK PREREQUISITE CHECK 7/10 = 0.7. The 4 in 3.45 is w”
- **T** teacher wording: a/b slash fraction ×5 — e.g. “arm-up 3. Check Check A Write 7/10 as a decimal. We write 7/”

### G5 · Solve multi-step problems — `g5-solve-multi-step-problems`
- **T** slides: dollar sign ×31 — e.g. “multi-step problems2Ron saves $3 every week. Mo saves $4 eve”
- **T** teacher wording: dollar sign ×29 — e.g. “= 400 cm. We Do 2 Ron saves $3 every week. Mo saves $4 eve”

### K · Compare numbers — `k-compare-numbers`
- **T** slides: literal HTML entity ×16 — e.g. “I can compare 2 numbers with &lt;, &gt; and =. Kindergarten”

### K · Compare numbers to 20 — `k-compare-numbers-to-20`
- **T** slides: literal HTML entity ×4 — e.g. “415161718192013 19Answer: 13 &lt; 19. 13 is less than 19. [”

### K · Subtraction - take away cross out (How many left ) — `k-subtraction-take-away-cross-out-how-many-left`
- **E** lesson page missing
- **E** files: missing index.html
- **E** files: index.json extra path missing: lessons/k-subtraction-take-away-cross-out-how-many-left/extra.pdf

### PK · Represent 9 and 10 — `pk-represent-9-and-10`
- **T** guide: a/b slash fraction ×3 — e.g. “nd count to check: “There are 9 / 10 altogether.” Do not mi”

## Clean lessons (drafts-w09, no E/T)

`g1-10s-and-1s-on-the-number-line-to-100`, `g1-add-and-subtract-10s`, `g1-add-two-2-digit-numbers-across-a-10`, `g1-add-two-2-digit-numbers-not-across-a-10`, `g1-bonds-to-100-tens`, `g1-compare-number-sentences`, `g1-compose-and-recompose-shapes`, `g1-count-faces-on-3d-shapes`, `g1-count-in-2s-5s-and-10s`, `g1-count-in-3s`, `g1-count-on-to-120`, `g1-count-sides-on-2d-shapes`, `g1-doubling-and-halving`, `g1-draw-2d-shapes`, `g1-equal-and-unequal-parts`, `g1-estimate-numbers-on-a-number-line`, `g1-find-the-whole`, `g1-introduce-the-multiplication-symbol`, `g1-lines-of-symmetry-on-shapes`, `g1-missing-number-problems`, `g1-multiplication-sentences`, `g1-recognise-tens-and-ones`, `g1-solve-one-step-word-problems-within-20-using-bar-models`, `g1-sort-2d-shapes`, `g1-subtract-a-1-digit-number-from-a-2-digit-number-across-a-10`, `g1-the-2-times-table`, `g1-unit-fractions`, `g2-compare-units-inches-feet-yards-and-centimetres`, `g2-hundreds`, `g2-hundreds-tens-and-ones`, `g2-measure-and-estimate-in-inches-and-feet`, `g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit`, `g2-multiples-of-2`, `g2-multiply-by-3`, `g2-number-line-to-100`, `g2-odd-and-even-numbers`, `g2-partition-a-rectangle-into-rows-and-columns-of-squares`, `g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form`, `g2-reasoning-about-multiplication`, `g2-record-the-measurement-data-in-a-table`, `g2-represent-numbers-to-1000`, `g2-show-measurement-data-on-a-line-plot`, `g2-solve-shorter-by-problems-using-bar-models`, `g2-the-4-times-table`, `g3-area-as-multiplication`, `g3-distributive-and-additive-area`, `g3-efficient-multiplication`, `g3-find-the-rule-in-an-input-output-table`, `g3-informal-written-methods-for-multiplication`, `g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l`, `g3-measure-to-the-half-and-quarter-inch`, `g3-multiply-a-3-digit-number-by-a-1-digit-number`, `g3-number-line-to-1000`, `g3-partition-numbers-to-1000`, `g3-patterns-on-the-multiplication-table`, `g3-properties-of-multiplication-commutative-identity-and-distributive`, `g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models`, `g3-two-step-word-problems-with-the-four-operations`, `g4-divide-a-4-digit-number-by-a-1-digit-number`, `g4-find-missing-numbers`, `g4-multi-step-addition-and-subtraction-problems`, `g4-solve-problems-with-multiplication-and-division`, `g5-1-step-function-machines`, `g5-2-step-function-machines`, `g5-classify-two-dimensional-figures-in-a-hierarchy`, `g5-common-factors`, `g5-common-multiples`, `g5-evaluate-expressions-with-parentheses-brackets-and-braces`, `g5-factors`, `g5-form-expressions`, `g5-multiply-by-10-100-and-1000`, `g5-primes-to-100`, `g5-rules-of-divisibility`, `g5-the-first-quadrant`, `g5-volume-of-composite-solids`, `g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words`, `k-1-more-1-less`, `k-20-30-40-and-50`, `k-add-and-subtract-within-5-written-vertically-column-form`, `k-addition-add-more`, `k-addition-add-together`, `k-addition-problems`, `k-build-and-draw-shapes`, `k-compose-shapes-from-smaller-shapes`, `k-count-from-20-to-50`, `k-count-from-50-to-100`, `k-count-in-10s`, `k-doubles`, `k-estimate-on-a-number-line-to-50`, `k-fact-families-addition-facts`, `k-fact-families-the-eight-facts`, `k-find-a-part`, `k-groups-of-tens-and-ones`, `k-introduce-parts-and-wholes`, `k-missing-number-problems`, `k-number-bonds-to-10`, `k-number-bonds-within-10`, `k-order-numbers-to-20`, `k-part-whole-model`, `k-sort-into-categories-count-each-group-and-find-the-total`, `k-subtraction-on-a-number-line`, `k-systematic-number-bonds-within-10`, `k-tens-to-100`, `k-the-number-line-to-100`, `k-the-number-line-to-50`, `k-write-number-sentences`, `pk-1-less`, `pk-1-more`, `pk-3-d-shapes-in-the-environment`, `pk-add-more`, `pk-bonds-to-10-2-parts`, `pk-bonds-to-10-3-parts`, `pk-build-numbers-beyond-10-10-13`, `pk-build-numbers-beyond-10-14-20`, `pk-combine-2-groups`, `pk-combine-shapes-with-4-sides`, `pk-compare-amounts`, `pk-compare-capacity`, `pk-compare-capacity-spring`, `pk-compare-circles-and-triangles`, `pk-compare-height`, `pk-compare-length`, `pk-compare-mass`, `pk-compare-mass-spring`, `pk-compare-numbers-to-10`, `pk-compare-size`, `pk-compose-shapes`, `pk-composition`, `pk-composition-of-1-2-and-3`, `pk-composition-of-1-5`, `pk-composition-of-4-and-5`, `pk-composition-of-6-7-and-8`, `pk-composition-to-10`, `pk-conceptual-subitising`, `pk-conceptual-subitising-to-10`, `pk-conceptual-subitising-to-5`, `pk-continue-patterns-beyond-10-10-13`, `pk-continue-patterns-beyond-10-14-20`, `pk-copy-2-d-shape-pictures`, `pk-copy-and-continue-patterns`, `pk-copy-and-continue-simple-patterns`, `pk-create-own-maps-and-plans-from-story-situations`, `pk-create-own-maps-from-familiar-places`, `pk-create-own-pattern-rules`, `pk-create-simple-patterns`, `pk-create-sorting-rules`, `pk-decompose-shapes`, `pk-deepen-understanding`, `pk-describe-position`, `pk-describe-positions`, `pk-double-to-8-find-a-double`, `pk-double-to-8-make-a-double`, `pk-doubles-to-10-find-a-double`, `pk-doubles-to-10-make-a-double`, `pk-even-and-odd-sharing`, `pk-explain-shape-arrangements`, `pk-explore-capacity`, `pk-explore-even-and-odd`, `pk-explore-grouping`, `pk-explore-height`, `pk-explore-length`, `pk-explore-mapping`, `pk-explore-own-pattern-rules`, `pk-explore-sharing`, `pk-explore-simple-patterns`, `pk-explore-sorting-techniques`, `pk-find-0-to-5`, `pk-find-1-2-and-3`, `pk-find-2-d-shapes-within-3-d-shapes`, `pk-find-2-d-shapes-within-3-d-shapes-summer`, `pk-find-4-and-5`, `pk-find-6-7-and-8`, `pk-find-9-and-10`, `pk-find-a-balance`, `pk-give-instructions-to-build`, `pk-grouping`, `pk-how-many-did-i-add`, `pk-how-many-did-i-take-away`, `pk-identify-a-set`, `pk-identify-and-name-circles-and-triangles`, `pk-identify-and-name-shapes-with-4-sides`, `pk-identify-more-complex-patterns`, `pk-identify-units-of-repeating-patterns`, `pk-introduce-zero`, `pk-make-arrangements-of-10`, `pk-make-pairs-odd-and-even`, `pk-manipulate-shapes`, `pk-match-objects`, `pk-match-pictures-and-objects`, `pk-my-day-and-night`, `pk-order-and-sequence-time`, `pk-patterns-and-relationships`, `pk-patterns-in-the-environment`, `pk-play-with-and-build-doubles`, `pk-recognise-and-name-3-d-shapes`, `pk-replicate-and-build-scenes-and-constructions`, `pk-represent-0-to-5`, `pk-represent-1-2-and-3`, `pk-represent-4-and-5`, `pk-represent-6-7-and-8`, `pk-represent-maps-with-models`, `pk-rotate-shapes`, `pk-select-shapes-for-a-purpose`, `pk-shapes-in-the-environment`, `pk-sharing`, `pk-sort-objects-to-a-type`, `pk-subitise-0-to-5`, `pk-subitise-1-2-and-3`, `pk-subitise-4-and-5`, `pk-take-away`, `pk-talk-about-time`, `pk-use-3-d-shapes-for-tasks`, `pk-verbal-counting-beyond-20`, `pk-verbal-counting-patterns`, `pk-visualise-from-different-positions`
