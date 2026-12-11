# M18 Part B audit (items 5, 6, 12), 11 Dec

Re-run on every lesson (935) by opening each in Chromium: 23,377 guide entries, 20,249 with a Steps button and 3,128 without (1,866 of those are the slide-level Warm-up and Learn notes, not problems). 16,477 carry a ★ best-tools row, 5,057 the old Tools row, 1,843 none. Scripts: handoff/tool-demos/audit2.js (every guide entry) and land.js (opens a tool, Loads, plays every step, and checks the end for the answer).

## Item 5: does the demo land on the answer?

PR 38's flag (answer value not written in the set-up) over-counts: most tools work the answer out (4 × 5 in Equal groups ends on 20). The real test is to play the demo. A sample of 960 set-ups (40 for each of the 24 most used tools) gave: 747 land on the answer, 171 end somewhere else, 40 did not open (Grid paper: the harness could not open it).

| Tool | Lands | Misses |
|---|---|---|
| fractionbar | 8 | 32 |
| pvchart | 27 | 13 |
| counters | 28 | 12 |
| multchart | 28 | 12 |
| coins | 28 | 12 |
| hundred | 29 | 11 |
| arrowcards | 29 | 11 |
| bundles | 31 | 9 |
| decimalgrid | 32 | 8 |
| tenframe | 34 | 6 |
| base10 | 34 | 6 |
| array | 34 | 6 |
| clock | 35 | 5 |
| convert | 35 | 5 |
| column | 36 | 4 |
| cube | 36 | 4 |
| barmodel | 37 | 3 |
| partwhole | 37 | 3 |
| barbuilder | 37 | 3 |
| numberline | 36 | 2 |
| countingstick | 38 | 2 |
| equalgroups | 38 | 2 |
| grid | 0 | 0 |
| numbertrack | 40 | 0 |

Fraction bar misses are mostly a harness limit (it reads the fractions from the slide on screen); in the live player PR 38 loads them. The typical real misses: the set-up loads one number of two (Place value chart on 245,630 − 128,415 builds 245,630 and stops; 100 square on 36 + 20 shows the square with no jump), or the tool has no move for the operation. Fixing these is the same work as Part A's written demos (load every number, make the moves, end on the answer), so it follows the demo pattern Tim approves there, tool by tool, after the 5 Part A tools.

## Item 6: counting tools on problems with no numbers in the words

1,410 set-ups (★ rows only). 856 of them are picture or counting problems where the tool fits ("Count the dots", "Count the straws", "Circle groups of ten"): the numbers are in the picture, not the words. 554 need a look ("Write <, > or =", "Work from the inside out", "Draw an irregular quadrilateral" with an Array, "Describe position", "Read the thermometer" ...). List: item6_review.json in the project folder m18-audit-fixes/.

## Item 12: assessments and problems with no Steps button

- Assessments (lessons/tests/, 192 files): no ★ data and no tool player on any page today, so there is nothing to audit yet. Per BEST_TOOLS_FORMAT.md their ★ tools come later; the same audit2.js runs on them once they have it.
- Lesson problems with no Steps button: 1,262 entries are real problems (We Do, You Do, Exit, Check, I Do). 1,026 have a ★ row; 163 of their chips name a tool the player does not have (shapehunt 19, pvslide 19, percentgrid 18, nets 17, fractionofset 16, expression 15, storymat 15, estimateline 14). These are in Part A's missing-tools list. They are included in the item 5 and 6 counts above.
