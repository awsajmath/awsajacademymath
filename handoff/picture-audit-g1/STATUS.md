# G1 picture audit: status

Branch `picture-audit-g1`. Report: `handoff/picture-audit/G1.md`. Report only, no lesson, slide, sheet or assessment file changed.

## Done
- All G1 assessments (9 unit, 6 rung, 7 strand G1 sections).
- Lesson pages: 128 of 128 lessons (slides with answers shown, sheet, extra, No-writing cards).

## Left
- Nothing. No-writing tool boards (the "np" pages) were checked only in the first 29 lessons; the capture tool for this pass does not open them.

## Method (lessons 30 to 128)
- Every slide captured at 1366x768 with answers shown, and every printed page of sheet, extra and cards; viewed by eye on contact sheets, with single images zoomed when needed. Source checked only to confirm a count or a missing sign.

## Counts (lesson pages)
- 618 fault rows: 9 wrong, 258 misleading, 351 cosmetic.
- By type: cut off or overlapping 144; layout, wraps, missing or repeated problems 96; unfinished or missing picture / prompt 94; too small 86; details not matching 81; answer box or choices 74; picture gives the answer 39; wrong or unclear count 4.
- Full tables, per-lesson list and Hands notes are at the end of the report.

## Example crops
- `handoff/picture-audit/examples/g1/` (14 crops, 2 of them assessment), listed in `README.md` there.

## Questions for Tim
1. Currency: the lessons named "us-dollars-cents" (find change, two-step problems, count money, make the same amount) all use riyals and dirhams. Recommendation: keep QR and dh (local money) and rename the lesson titles and folders, rather than redraw in dollars.
2. g1-measure-in-centimetres teaches "measure with cubes" on every page; no ruler or cm appears. Recommendation: keep it as the cubes (non-standard units) step and add or rename a real centimeter ruler lesson.
3. Slide answer box: on most slides the green answer box sits on top of the last answer line or the choices. Recommendation: fix once in the slide template (reserve a strip under the last line), not lesson by lesson.
4. The "<" sign is lost in "Circle <, > or =" (g1-the-5-and-10-times-tables, g1-the-5-times-table) and "&lt;" is printed in g1-order-objects-and-numbers. Recommendation: one escaping fix in the slide generator, then search every grade for "Circle or =" and "&lt;".
5. Hands: all G1 hands are one light tone; every finger count is right (5). Recommendation: swap in the new mixed-tone hand set when it is built.
6. Many Extra Practice slides repeat a We Do word for word, and many student sheets leave out We Do 3 and 4. Recommendation: decide whether sheets carry every We Do; if yes, fix it in the sheet generator.
