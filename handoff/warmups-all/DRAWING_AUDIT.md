# Drawing audit, Grade 2 (warm-ups and homework)

Tim asked for every picture to be checked by eye: the right object, the count or shape matching the numbers, nothing cut off or overlapping, and the picture filling its box. Each strand rendered 30 random G2 papers (seed 1) to PNG with `python3 -m warmup.audit <bank> --grade G2 --n 30`. The PNGs, the contact sheet and the per-paper list with the problems are in `audit/<bank>/`.

Alongside the eye check, the code checks run on every paper:
- `verify.py`: each `solve()` counts the drawing itself where it can (base 10 pieces, counters, bars, clock hands, scale pointers, chart bars);
- `check_pages.js`: CUT is a drawing past its box, SMALL is under 60% fill;
- `print_pages.js`: pages in the paper player's print.

## Problems first

| Strand | Contact sheet | First pass: problems found | Fix and re-run |
|---|---|---|---|
| Counting and Place Value (coordinator) | [contact](audit/cpv/contact.png) | 7: number line labels unreadable on homework cards; count track text small; Roman numerals asked as a place value chart; "Horizontal and vertical" filed under CPV; "Circle one half" bars about 15% of the card (the coordinator's finding); two identical clocks ("Circle 12:00"); homework choice cards overflowing | all 7 fixed (number line and count track redrawn; Roman, negative, words skills; catalog; one-scale picture grid; shared clock; choices in a row); no re-run audit yet |
| Addition and Subtraction | [contact](audit/addsub/contact.png) | 7 (P1 to P7): number sentences breaking; crossed and kept cubes mixed; X hiding counter labels; tiny cubes; touching number-line labels; 5-line story; number lines small on homework | P1 to P6 fixed, re-run 0; P7 was the homework layout, fixed by the one-page fit (pictures keep min_h_mm) |
| Multiplication and Division | [contact](audit/muldiv/contact.png) | 11 on 14 papers: small arrays, unreadable dates, number-line labels, broken prompt, small tracks, tiny counters | all fixed; re-run 0 |
| Fractions, Decimals and Percentages | [contact](audit/fdp/contact.png) | 12 on 9 papers: small squares under long prompts, tiny sum pictures, an off-lesson fraction, fraction boxes squeezing pictures | 6 bank problems fixed, re-run 0; 6 layout problems fixed by 9 mm fraction boxes on narrow cards and the one-page fit |
| Measurement | [contact](audit/measure/contact.png) | 9: bar-model, scale, ruler, tag, jug and rectangle labels small; clock choices under 4.5 cm on homework cards; week and 24-hour strips small; long word options overflowing | 6 fixed by the agent (compact drawings, A/B/C for long words); OPEN: clock choices on homework (plan: one clock, "Write the time") and the week strip; the coordinator re-ran 30 papers and confirmed both |
| Geometry | [contact](audit/geometry/contact.png) | 8: compass choices too small, open shape unclear, thin lines, thin straws, long prompts, symmetry choices at 3 sizes, star pictures running together | all fixed; re-run 0 |
| Statistics | [contact](audit/stats/contact.png) | 2: pictogram key "1 children"; charts too small on homework "This year" cards (17 papers) | key fixed; chart size fixed by the one-page fit (min_h_mm) |
| Algebra and Ratio | [contact](audit/algebra/contact.png) | 8: small two-sequence tables, small labels, overlapping notebooks, a distractor, grammar, small bar labels, a wrapped prompt, small pattern rows | all fixed; automated re-run 0; the by-eye re-run was not finished |

## G2 counts at the last run
- verify: 0 failures; 2,233 bank items recomputed from the drawing or the numbers; 0 pilot fallback.
- check_pages (298 HTML papers): overflow 0, cut 0, small 16 (mostly the lessons' own Check drawings).
- Paper player print (596 G2 papers, `warmup/fitloop.py`): 547 on one page, 49 on two pages (listed in STATUS.md). These are homework papers whose own lesson card needs a full row, e.g. three clock choices at 4.5 cm.

## Still open
- Measurement: clock choices on homework cards, and the week and 24-hour strips.
- The by-eye re-runs for CPV and Algebra.
