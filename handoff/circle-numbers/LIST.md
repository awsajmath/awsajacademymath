# S11: where problems are numbered without the big blue circle (scan 11 Dec 2026)

Scan: `python3 -I lessons/_kit/handoff/team/tests/circle_number_scan.py` (run from the repo root). For every printed page with `data-q` problems it reports how each problem is numbered.

## Already the big blue circle (class "num", render_sheet2 style): nothing to do
- sheet.html, all lessons: 16,035 problems. The 825 "none" are the Remember (vocabulary) box, which is not a problem.
- extra.html (Extra Practice): 4,318 problems.
- Assessments in lessons/tests (unit, strand, rung pre/post and keys), and the place-value diagnostic rungs: all of them.

## Not the big blue circle
1. **Group view (group.html, 935 lessons):** problems use class "n", a small dark circle (26 px on screen, 18 px and 9 pt in print). It is the only printed page type with small numbers.
2. **Slides (index.html):** the number badge is a 52 px circle, but its colour changes with the section (blue, purple, red for Extra Practice, grey). Tim's rule says "the same big blue circle", so: should every slide badge be blue, or should the section colours stay?
3. **No-pencil cards (cards.html, 506 lessons):** no problem numbers at all (cards are cut apart). Probably fine as is.
4. **Warm-up and homework papers:** only exist in handoff/warmup-audit/pilot (not on the site), so not changed.

## Questions for Tim before building
- Group view: switch "n" to the blue circle at the sheet size? It makes each number taller, so the rows in the group view shift down a little (group view is a screen and print helper, not a student paper).
- Slides: one blue for every section, or keep the section colours?
