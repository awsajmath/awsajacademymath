# Part 7: Tools (F46 to F49, F84, F92, F93, F105, F135 to F137)
Audited: main 49675a306, 28 and 29 December 2026, 1366x768 and 1920x1080. Nothing was changed.

**Short answer:** The tools are strong and nearly all end on the right answer. The dead buttons are gone, every problem has a tool, and Move blocks is a good new tool. One tool is broken: the Scale draws the things beside the pans, sometimes on the wrong side.

## 1. What was checked
**By eye, real clicks:** about 196 tool runs. 87 come from 49 random lessons (7 in each grade), looked at press by press. 109 are one random recommended problem for each tool kind, run to the end. 109 names in More, Tools were each opened once. Move blocks was used by hand at 1366, 1920, 1180x820 (touch) and 1024x768.
**By script:**
- Best tools rows in 952 lessons. It cannot see if a tool is a good one.
- Same tool twice in one row, 21,283 rows. It cannot see that two may be two parts of one problem.
- Where things stand on the Scale, 19 lessons.
- The site's own tests, run alone: pdf_view_tools 64 of 64, mw4k_large 93 of 93, frac_bars 59 of 59, base10_move 42 of 42.
**Not checked:** a real board or finger; every tool from the drawer worked to the end (the end was seen on lesson problems instead, for 109 of 115 kinds; base10, decimalgrid, fingers, flashdots, position and quadgrid did not open in that run, my script's fault, not the site's); All steps on many tools (F92); the size of cards in the Sorter (B16); "Regroup" in Grade 5 multiplying (D17); 327 problems with an older list in the PDF view (known).

## 2. Scores
| Area | Old (1st, 2nd) | New | Why, with an example | What makes it a 5 |
|---|---|---|---|---|
| Ease of use | 4, 4 | 4 | 3 to 5 buttons under the problem, opens in the Guide. The full list is 109 names with no groups | Groups in the list, Ruler and Angle maker in the panel |
| Visual effectiveness | 3, 4 | 4 | Large, the slide's own colors. Scale broken | Mend the Scale |
| Teaching power | 3, 3 | 4 | Cut and slide the parallelogram; ten frame; zoom into the blocks | A tool that follows the operation, always |
| Coherence | 4, 3 | 4 | The slide's numbers nearly always. A 100 chart counts up for 60 − 40 | Mend 26/3-07-02 |
| Step by step quality | 4, 4 | 4 | One move a step, then Why | See part 6 |
| ELL and SPED support | 4, 4 | 4 | Few words, colored numbers, Class echo | |
| Mathematical accuracy | 4, 4 | 3 | Sums are right. The Scale shows a false picture in 14 of 16 problems with pictured things | Mend the Scale |
| Thinking and talk | 3, 4 | 4 | "?" before each number | |
| Accessibility | 4, 4 | 4 | Large buttons. Smallest block in Move blocks is 11 to 25 px | Larger touch area |

## 3. Old findings
| ID | Now | What I saw |
|---|---|---|
| 07-01, 26-07-01 extra buttons that say the opposite | fixed where opened | g1-make-equal-groups-grouping Check 5 now says No, the extra button is gone. Rows have 3 to 5 buttons. The other 6 places were not opened |
| 07-02, 26-07-05 patterns with turns | not opened again | |
| 07-03, 07-04 another problem, stops early | mostly fixed | a few left, section 6 |
| 07-05 subtraction warm-up that adds | fixed | none seen |
| 07-06 same tool twice | not fixed | 524 of 21,283 rows (2.5%), 174 lessons; most Bar model (152), Pattern maker (81), 3D shapes (43). g5-powers-of-10 I Do 1 has Place value slider twice |
| 07-07 names do not match | **not fixed** | Protractor opens "Angle maker"; Area tiles opens "Grid paper" |
| 07-08 another object than the slide | partly | rare now |
| 07-10 "gates" | not opened again | |
| 26-07-02, 04, 06, 10, 11, 12, 13, 14 | not opened again | |
| 26-07-03 g4-thousandths-as-decimals You Do 10 | fixed | shows 0.257 and 0.275 |
| 26-07-07 no Show me | mostly fixed | 1 in the 87 sample runs: g2-add-up-to-four-two-digit-numbers I Do 2, Ten frame with 87 counters |
| 26-07-08 dead buttons (8 kinds) | **fixed** | all 8 open a tool that works to the right answer |
| 26-07-09, D1 no tool | fixed | see no-tool.md |
| D2 steps that cannot open | not opened again | |
| D3, E11 stops before the answer | partly | 4 seen in about 196 |
| D17, B16, D32 | not checked | |
| 26-06-05 gray highlighter on tools | **not fixed** | seen, picture 3-07-04 |
| 26-06-06 loose window for Ruler, Angle maker | **not fixed** | seen, picture 3-07-05 |

## 4. Features
Scores: ease, visual, teaching, coherence, steps, ELL and SPED, accuracy, talk, access.
| ID | Verdict | What I did | Scores | Better |
|---|---|---|---|---|
| F46 Best tools row | works | 49 lessons | 4 4 4 4 n/a 4 4 n/a 4 | one of each tool |
| F47 Large window | works | opened, Next step, Back to the slide | 5 5 4 4 4 4 4 4 5 | |
| F48 Each tool on its problem | works with a fault | about 196 runs | 4 4 4 4 4 4 3 4 4 | Scale |
| F48 The full list | works with a fault | 109 opened | 3 3 n/a 3 n/a 3 4 n/a 3 | groups, no doubles |
| F49 Pens on tools | works with a fault | highlighter is gray, pen is right | 4 2 4 4 n/a 4 n/a n/a 4 | the pen's color |
| F84 Base-ten blocks | works | runs in G1 to G4 | 5 5 5 4 5 5 5 4 4 | |
| F92 All steps | not checked | | | |
| F93 Older tools through the whole problem | works with a fault | 109 kinds | 4 4 4 4 4 4 4 4 4 | see 6 |
| F105 buttons 4 and up | works | rows of 3 to 5 | 4 4 4 4 4 4 4 n/a 4 | |
| F135 same row in both views | works | test, and by eye | 5 4 4 5 n/a 4 4 n/a 4 | |
| F136 Large window | works | test, and by eye | 5 5 4 4 4 4 n/a 4 5 | |
| F137 Move blocks | works with a fault | move, join, ring, Break ten into 10 ones, Take apart, Undo, Line up. The number stayed 37 each time | 4 4 5 4 4 4 5 4 3 | Undo in sight, larger touch area |

## 5. Strengths to copy
Base-ten zoom; the "halfway" line for rounding; cut and slide for area; a reason on each sorted card; the green cross in the ten frame; Move blocks keeps the count while blocks change.

## 6. New findings
| ID | What | Where | Count | How counted | Size | Second look | Shot |
|---|---|---|---|---|---|---|---|
| 26/3-07-01 | **Scale: things are drawn off the pans, some on the wrong side.** The words say the melon is heavier, the apple sits by the melon's pan. Right: each thing on its own pan. Likely cause: `player/tk/slidecolors.js` cut() reads places while the slide still moves | g1-draw-pictograms-1-1 Warm-up 2; g1-draw-pictograms-2-5-and-10 and g1-interpret-pictograms-2-5-and-10 Warm-up 2; g1-compare-mass I Do 3, You Do 2, 6, Exit; g1-measure-in-grams Warm-up 2, Check 1; g2-compare-mass Check 1, I Do 1; pk-identify-and-name-circles-and-triangles Warm-up 4; k-add-equal-groups Warm-up 3; k-compare-capacity Warm-up 3; also pk-compare-mass You Do by eye | 14 of 16 problems with pictured things, 9 of 19 lessons measured. The Scale stands in the first 3 tools in 210 places (cubes and weights are fine) | script and eye | **serious** | yes, fresh pages, also on a quiet machine | 3-07-01 (2) |
| 26/3-07-02 | **A 100 chart counts up for a subtraction.** 60 − 40 and 80 − 30: "Count in 10s", ends "10 more than 70 is 80". 20 and 50 are never said. Right: start at 60, 4 rows up, land on 20 | g1-add-and-subtract-10s We Do 2 | 1 seen | eye | **serious** | yes | 3-07-02 |
| 26/3-07-03 | Number line ends on 70, never 85 (same as 26/3-06-02) | g2-add-up-to-four-two-digit-numbers We Do 4 | 1 | eye | **serious** | yes | 3-07-03 |
| 26/3-07-04 | Ruler, Angle maker and Protractor cover the slide and the Guide as a loose window | g5-measure-and-classify-angles We Do 4 | 3 tools | eye | medium | yes | 3-07-05 |
| 26/3-07-05 | The highlighter draws gray on a tool | g3-represent-numbers-to-1000 I Do 1 | 1 tool | eye | medium | yes | 3-07-04 |
| 26/3-07-06 | Tools list: 109 names, no groups. Sequence cards stands 4 times. "100", "10", "1", "Ten rod" and "Hundred flat" are one tool, so a press on the second shows nothing new. On a title slide the heading reads "Best for title. No best tools for this problem yet." | More, Tools | 1 list | eye | medium | yes | 3-07-06 |
| 26/3-07-07 | Move blocks: Undo stands only inside More; Ctrl+Z and the left Undo do nothing; one block is 18 px at 1366, 25 on the board, 17 on an iPad, 11 at 1024. A sum of three numbers shows only the first two | Move blocks | 1 tool | measured | medium | yes | |
| 26/3-07-08 | Stops on a part: ends at 40 ("10 is 1 tens"); 2 of 4 facts; "Now use 12 to finish the problem"; starts at 37 | g1-four-operations-with-volume-and-capacity I Do 3; g2-link-multiplication-and-division We Do 1, You Do 9; g2-add-up-to-four-two-digit-numbers You Do 5 | 4 | eye | medium | no | |
| 26/3-07-09 | The tool misses the problem: "Look at the ones digit" in Pre-K; "? is ?. Circle even."; a dot array for a parallelogram; 1 ladybug where the slide has 2; a square stands for an uneven four-sided shape; "on, under, next to" with no thing under; "36 fifths" in the echo | pk-even-and-odd-sharing We Do 3, Exit; g5-area-of-a-parallelogram Exit; pk-recognise-and-name-3-d-shapes Warm-up 4; g2-recognise-and-describe-2d-shapes We Do; Pre-K position grid; g5-multiply-fractions-by-integers I Do 2 | 7 | eye | medium | no | |
| 26/3-07-10 | From the list, Scale opens in pounds, Convert in feet to inches, and US coins stands beside QR | More, Tools | 3 | eye | small | no | |
| 26/3-07-11 | One cube: two help lines print over each other | More, Tools | 1 | eye | small | yes | |

## 7. Recommendations
| Change | Who it helps | Impact | Size | Depends on | Could go wrong | Group |
|---|---|---|---|---|---|---|
| Scale: read places after the slide stands still; a test that each thing is on its pan | Pre-K to G2 | H | S | nothing | slower open | 1 Fix now |
| 100 chart follows the sign of the problem | G1, G2 | H | S | nothing | check every take-away chart | 1 Fix now |
| Pen color on tools | everyone | M | S | nothing | | 2 Quick win |
| Ruler, Angle maker in the panel | G2 to G5 | M | M | nothing | needs width | 2 Quick win |
| Move blocks: Undo in the bar, touch area of 40 px round each block | small hands | M | S | nothing | blocks close together | 2 Quick win |
| LARGE: one list of tools in 6 groups with pictures (Count, Place value, Add and take away, Groups, Fractions, Shapes and measure). First version: the same 109, grouped, doubles joined. Worked if a teacher finds a tool in 5 seconds | everyone | M | M | nothing | known names move | 3 Bigger improvement |

## 8. Remove, merge, simplify
Join the 4 Sequence cards; join "100, 10, 1, Ten rod, Hundred flat, One cube" into Base-ten blocks; drop the second of two same tools in a row.
## 9. Worth rethinking
Should the full list open empty tools, or tools with today's numbers in them?
