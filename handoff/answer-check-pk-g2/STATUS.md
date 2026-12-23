# Answer check, PK to Grade 2 (22 Dec 2026)

Tim asked for every answer to be checked. Every problem was solved fresh, then compared with every printed or shown answer.

## What was checked
- 507 lessons: about 9,646 question slides, about 10,240 student sheet and Extra Practice items with their answer keys and answer boxes.
- 7,221 different homework and warm-up questions (19,712 printed items). A program solved 1,404; the rest were read and solved one by one, with their pictures.

## What was found
- 123 faults in lessons and 32 in papers (tables below). All are fixed on the page, in the PDF and in the source, except 4 papers (P4440, P4052, P5259, P5568) that the G3 to G5 check fixes.
- Answer keys lost their words after a "<" sign. Fixed in `_kit/add_keys.py`, every grade (22 lines).
- The Steps window lost its picture on 7 reworded problems; all 7 have it again (`cpa_types.js`: 4 small pattern changes, 2 new keys).
- After joining main, the tools on 9 changed problems were fitted to the new questions (toast, farms, jump, clock at 9:20, dogs and cats, boat, rectangle choices, 80 dh, night).

## Left alone, for a later job
- The green answer bar covers the last line of some slides when the answer is shown. It did this before.
- `render_html.py` drops a second picture in `work` when a problem also has `svg`, and adds "Circle." to a "Which ...?" question that has nothing to circle. The pages are right now, but a full re-render needs a look.
- "An edge is where 2 faces meet" is still used in 5 other lessons (true for flat faced shapes).
- pk-explore-simple-patterns has no Students say or Tier 2-3 lines on its patterned T-shirts problem.
- The warm-up bank `_kit/warmup/bank/geometry_grade_pk_shapes.py` can put a square beside "Circle the rectangle" if it is rebuilt.

## Changing words later
Steps pictures are keyed by a problem's words. If a question's words change, its key must change too.

## Lesson faults
| Lesson | Where | Question | It showed | Right |
|---|---|---|---|---|
| g1-add-three-1-digit-numbers | s:warm-1 | What fraction is shaded? | one single-digit box filled with 1 (key: 1 quarter) | 1/4 |
| g1-order-objects-and-numbers | s:warm-1 | How much is shaded? (bar in 4 equal parts, 1 shaded) | one single box filled with 1 (key: 1 quarter) | 1/4 (1 fourth): use a fraction box 1 over 4, or print "fourth (quarter)" after the box |
| g1-tell-the-time-to-5-minutes | s:pre-2 | What time is it? quarter past [_] | box after "quarter past" is filled "quarter past 4" (reads "quarter past quarter past 4") | 4 |
| g2-add-10s-across-a-100 | S11, s:wedo-2 | Find the missing number. 465 + [ ] = 525. Add the jumps. = [ ] | answer box after the picture is filled 525 (3 digit cells); the small box in the question stays empty | 60 (2 digit cells), the missing number |
| g2-add-and-subtract-10s | s:warm-2 | Write the time. [ ] : [ ] | first box holds 3:30 (3 cells plus a colon), then ' : ', then a second box holds 3 | first box 3, second box 30 |
| g2-add-up-to-four-two-digit-numbers | S10, s:wedo-1 | Find 14 + 26 + 33. Find a 10 in the ones. | boxes [4] + [6] = [10]; printed answer 73 | [60] + [13] = [73] |
| g2-add-up-to-four-two-digit-numbers | S14, S16, s:youdo-3 | Find 17 + 13 + 25. Find a 10 in the ones. | boxes [7] + [3] = [10]; printed answer 55 | [40] + [15] = [55] |
| g2-complements-to-100 | S23, e:youdo-7 | Use the cards. Find two pairs that make 100. One card is left over. (37, 45, 63, 55, 64) | [37] + [63] = 100, [37] + [63] = 100 | [37] + [63] = 100, [45] + [55] = 100 |
| g2-complements-to-100 | s:warm-1 | What fraction is shaded? (3 of 4 equal parts) | one box [3]; key '3 quarters' | 3/4 (3 fourths) |
| g2-how-many-ways | s:warm-3 | Write the time. (clock 7:30) | [7:30] : [7] | [7] : [30] |
| g2-number-line-to-100 | s:warm-3 | Write the time. (clock shows 3:45) | Boxes: [3:45] : [4] | Boxes: [3] : [45] (or one 3:45 box and nothing after it) |
| g2-reasoning-with-fractions-of-an-amount | s:ido-2 | Saad spends 1/3 of his money. He has 40 riyals left. How much did Saad have? | box holds 40 | 60 |
| g2-roman-numerals-to-12 | S17, S18, s:youdo-6 | Circle True or False. IIII is 4. 4 = [_] | box holds the digit 4 (4 = 4) | IV |
| g2-sharing-and-grouping | S24, e:youdo-7 | Use 12 counters. Find 3 ways to make equal groups. Write a division for each. | 12 / 2 = 6 in all three lines | 3 different ways, e.g. 12 / 2 = 6, 12 / 3 = 4, 12 / 4 = 3 |
| g2-solve-one-step-word-problems-using-bar-models | s:exit-0 | There are 63 fish in a tank. 28 are sold. How many fish are left? Fill in the bar. Use ? for the unknown. | sheet line is [28] [63] [28] = ? (three boxes, no minus sign) | [63] - [28] = ? |
| k-number-bonds-to-10 | S11, S24 | 10 red. 0 yellow. Is it a bond to 10? Yes No [_] + [_] = 10 | [0] + [10] = 10 | [10] + [0] = 10 |
| k-less-than-greater-than-equal-to | S23, e:youdo-7 | Circle all the numbers that make it true. 6 < [_] 3 7 9 6 | box filled with 9 only; printed answer 7 and 9 | 7 and 9 (or leave the box empty: the task is to circle) |
| g1-compare-lengths-and-heights | S5 | Where does the crayon start? Where does it end? | 5 cm | It starts at 0. It ends at 5 (so it is 5 cm long). |
| g1-hours-in-a-day | S4, S5 | 7 Is it night when the moon is up? | moon up | Yes |
| g1-make-patterns-with-2d-and-3d-shapes | s:ido-1 | What is the next shape? Circle its name. | rectangular prism | cuboid |
| g1-tell-time-to-the-hour | S5 | What time does the clock show? | 20 | 2:20 (20 minutes past 2) |
| g1-use-lines-of-symmetry-to-complete-shapes | S11, s:wedo-2 | Circle the shapes that have a line of symmetry. | B, C and E (rectangle, house, hexagon) | A, B, C and E |
| g1-use-lines-of-symmetry-to-complete-shapes | S18, e:youdo-4 | Circle the shapes that have a line of symmetry. | A, C and E (square, pentagon, circle) | A, C, D and E |
| g2-compare-and-order-non-unit-fractions | s:youdo-4 | Same numerator. Write < or >. 2/9 ○ 2/5, 4/7 ○ 4/12 | 2/9 4/12 | 2/9 < 2/5 and 4/7 > 4/12 |
| g2-reasoning-about-multiplication | e:youdo-2 | Write <, > or =. 6 × 5 _ 5 × 6; 3 × 4 _ 3 × 5; 9 × 2 _ 8 × 2 | = · | = · < · > |
| g2-reasoning-about-multiplication | e:youdo-4 | Write <, > or =. 24 ÷ 2 _ 24 ÷ 3; 30 ÷ 10 _ 30 ÷ 6; 16 ÷ 2 _ 16 ÷ 4 | > · | > · < · > |
| g2-the-4-times-table | s:youdo-6 | Write <, > or =. 4 × 5 5 × 4 15 × 4 17 × 4 3 × 4 10 | = · | = · < · > |
| g2-understand-the-numerators-of-non-unit-fractions | S22 | Complete. 4/5 is [_] groups of 1/5 | Answer: 4 and 3 | 4 (or add the second line "3/8 is [_] groups of 1/8" as on the Extra Practice sheet) |
| k-build-and-draw-shapes | S22, e:youdo-7 | Draw a shape with 4 sides. It is not a square. | for example a rectangle 3 dots by 1 dot | for example a rectangle 3 dots by 2 dots |
| k-compare-any-two-numbers | s:ido-2 | Write <, > or =. 79 [_] 80   100 [_] 93 | key: 79 93 | 79 < 80 · 100 > 93 |
| k-compare-any-two-numbers | s:wedo-1 | Write <, > or =. 75 [_] 86   75 [_] 68 | key: 75 68 | 75 < 86 · 75 > 68 |
| k-compare-any-two-numbers | s:youdo-3 | Write <, > or =. 48 [_] 84   90 [_] 89 | key: 48 89 | 48 < 84 · 90 > 89 |
| k-order-numbers-to-20 | S11, s:wedo-2 | Do all the numbers have a ten? Write them in order, smallest first. 8 17 14 | 8, 14, 17 | No (8 has no ten). 8, 14, 17 |
| k-recognise-and-name-2d-shapes | S16, S17, s:youdo-3 | Color the shapes. Use the key. Triangles red. Squares blue. Rectangles green. Circles yellow. | Blue: 3 squares (1 turned) | Blue: 3 squares (2 turned) |
| k-understand-10 | S24, e:youdo-8 | Circle all the sets that show 10. | A and B | A only (or add 1 more blue counter to picture B so it shows 10) |
| pk-3-d-shapes-in-the-environment | S12 | Find the cylinder in the castle. | Almost. It is nearly a cylinder, but the bumps on top stop it being a cylinder. | The tall round part of the tower is the cylinder; or change the question to "Is the castle tower a cylinder?" |
| pk-explore-simple-patterns | S5 | Circle the star. Then name the other shape. | the star (on the right) | the star (on the right); the other shape is a circle |
| pk-introduce-zero | S10 | Count back: 3, 2, 1, 0. | 0 monkeys left. “There are zero monkeys.” | 3, 2, 1, 0: 0 counters left. “There are zero counters.” |
| g1-find-a-quarter | e:youdo-5 | How much is shaded? Circle. A. one fourth B. two fourths C. one half D. one whole | A. one quarter | A. one fourth |
| g1-recognise-a-third | e:youdo-4 | Is the shape split into halves, thirds or fourths? Circle. | KEY: quarters (4 equal parts) | fourths (4 equal parts) |
| g2-equivalent-fractions-as-bar-models | S7, s:ido-0 | Compare 1/2 and 2/4. Is the same amount shaded? | 1/2 = 2/4 | Yes. 1/2 = 2/4 |
| g2-recognise-and-describe-2d-shapes | S22, e:youdo-7 | Draw a quadrilateral that is not a square. | Any closed shape with 4 straight sides that are not all equal | Any closed shape with 4 straight sides that is not a square (a rhombus with 4 equal sides is also right) |
| g2-spot-the-pattern | S7, s:ido-0 | Work out each sum. Which digit changes? | 446 · 464 · 644 | 446 (ones digit changes) · 464 (tens digit) · 644 (hundreds digit) |
| g2-spot-the-pattern | S8, s:ido-1 | Work out each difference. Which digit changes? | 664 · 646 · 466 | 664 (ones digit changes) · 646 (tens digit) · 466 (hundreds digit) |
| g2-spot-the-pattern | S14, S17, s:youdo-0 | Complete. What do you notice? | 228 · 282 · 822 | 228 · 282 · 822. Only one digit changes each time: ones, tens, hundreds. |
| g2-spot-the-pattern | S20, e:youdo-1 | Complete. What do you notice? | 773 · 737 · 377 | 773 · 737 · 377. Only one digit changes each time: ones, tens, hundreds. |
| pk-composition-of-6-7-and-8 | S5, s:pre-1 | How many dots? Do not count. | 3 and 2 | 5 (3 and 2) |
| pk-composition-of-6-7-and-8 | S17, s:exit-0 | The whole is 6. How many spots on the other wing? | 2 (4 is a part and 2 is a part. The whole is 6.); then splits 6 counters 2 ways, for example 5 and 1, 3 and 3 | 2 (4 is a part and 2 is a part. The whole is 6.) |
| pk-composition-to-10 | S17, s:exit-0 | Find 2 plates that make 8. Say: “The whole is 8. I see ___ and ___.” | 3 and 5. Then: “The whole is 6 and one part is 4. What is the other part?” (2) | 3 and 5 |
| pk-conceptual-subitising-to-5 | S17, s:exit-0 | Look at the plate. Say: “I see ___ and ___. There are ___.” | “I see 1 and 4. There are 5 in all.” Moved: still 5. | “I see 1 and 4. There are 5 in all.” |
| pk-continue-patterns-beyond-10-10-13 | S12 | Roll the dice. Count on to 13. | from 10, roll 2: 11, 12. Land on 12 | from 10: 11, 12, 13 (roll 3), or change the question to "Roll the dice. Count on from 10." |
| pk-copy-2-d-shape-pictures | S11 | Where does the triangle go? Copy the boat. | it is turned so the long side faces the mast | it is turned so the straight, upright side is next to the mast |
| pk-decompose-shapes | S14, S16, s:youdo-1 | Cut on the line. Circle the shapes you make. | the 2 rectangles (in the middle) | the 2 rectangles (top right) |
| pk-explore-simple-patterns | S12 | Find the T-shirts with a pattern. Then find a pattern in our classroom. | any pattern named: “This is a ___ pattern.” | T-shirts 1, 3, 4 and 5 (spotted, striped, check, star); not the plain blue one (2nd). Then any classroom pattern. |
| pk-find-6-7-and-8 | S18, s:exit-0 | Count the dots. Point to the number. | 6 (points to the 6 card); then counts out 8 cubes from a pile | 6 (points to the 6 card) |
| pk-give-instructions-to-build | S11 | Compare the farms. Explain: same or different? | Different: the cow is next to the tree, not under the tree. | Different: in the second farm the cow is next to the hay, not under the tree. |
| pk-how-many-did-i-add | S16, s:exit-0 | Add yellow counters to make 7. Say how many you added. | 3 were added. Then: “I had 6, now I have 6”: 0 were added | 3 were added |
| pk-how-many-did-i-take-away | S16, s:exit-0 | First 5. Now 2. Circle how many were taken away. | 3 were taken away. Then: first 8, now 6: 2 were taken away | 3 were taken away |
| g1-find-a-third | S22, e:youdo-7 | There are 18 balls. A third of the balls are red. How many balls are NOT red? | Picture: all 18 balls are red. Answer 12 | Answer 12 is right; picture should show 18 plain (uncolored) balls, or 6 red and 12 not red |
| g2-non-unit-fractions-of-a-set-of-objects | S9, s:ido-2 | Find 3/5 of 40. Each part holds tens. | Bar of 40 in 5 parts with 10 written in the first part (answer box and key: 24) | Write 8 in the part and remove "Each part holds tens." (40 ÷ 5 = 8), or change the whole to 50 (answer 30) |
| k-patterns-with-2d-and-3d-shapes | S15, S17 | Circle the next shape. (options A, B, C) | only the letters A B C, no shape above them; answer B (square) | show the 3 options: A triangle, B square, C circle (as on the student sheet) |
| k-patterns-with-2d-and-3d-shapes | S16, S17 | Which 2 shapes fit the gap? Circle A, B or C. | only the letters A B C, no shapes; answer A (triangle, circle) | show the 3 options: A triangle circle, B circle triangle, C triangle triangle (as on the student sheet) |
| k-sort-3-d-shapes | S15, S16 | Sort the shapes. Write the letters in the hoops. | slide shows only shapes A B C D, no hoops and no group labels; answer "only flat faces: B, D · curved surface: A, C" | add the 2 hoops labelled "only flat faces" and "curved surface" (as on the sheet s:youdo-3) |
| pk-visualise-from-different-positions | S8 | Find the bird. Explain: can Sara see it? | Sara: “I can't see the bird.” (The tree is in the way.) | Sara can see a bit of the bird, or hide the bird fully in Sara's picture |
| g1-divide-by-10 | S23, e:youdo-5 | Saad has 80 dirhams. One coin is 20 dh. The rest are 10 dh coins. How many 10 dh coins does Saad have? | a 20 dh coin; answer 6 | Answer 6 is right for the words; Qatar has no 20 dh coin (coins are 1, 5, 10, 25, 50 dh). E.g. use a 50 dh coin: 30 left, 3 coins |
| g2-measure-capacity-and-volume-in-litres-and-millilitres | S1, S2, s:warm-1 | What time does the clock show? It is night. / Write the time. | 9:50 (clock with the thick blue hour hand lying on top of the red minute hand) | 9:50 is correct for the drawing data, but the minute hand must be visible: use a time where the hands do not overlap (e.g. 9:20), and change the key |
| g2-partition-numbers-to-1000 | S11 | What is the number? Complete the part-whole model. | Place value chart only (answer 261 · 261 = 200 + 60 + 1 is right) | Add an empty part-whole model with 3 parts |
| g2-partition-numbers-to-1000 | S15, S17 | What is the number? Complete the part-whole model. | Place value chart only (answer 315 · 300, 10 and 5 is right) | Add an empty part-whole model with 3 parts |
| g2-partition-numbers-to-1000 | S16, S17 | Partition 234. Complete the part-whole model. | Base 10 blocks only (answer 200, 30 and 4 is right) | Add a part-whole model with 234 at the top and 3 empty parts |
| g2-record-the-measurement-data-in-a-table | S7, S10, S14, S16, S19 | 1. Find the length of each object. 2. Write the lengths in the table. | slide shows only the objects and ruler; no table | objects, ruler and an empty table, as on the student sheet |
| g2-show-measurement-data-on-a-line-plot | S13, S21, S24 | Draw an X for each pencil in the table. | slide shows only the table; no line plot | table and an empty line plot (S13 and S21: 5 to 9; S24: 4 to 8), as in Extra Practice e:wedo-3 and e:youdo-5 |
| k-before-and-after | S12, S23 | I brush my teeth before / after bed. | before | before, with a night picture for brushing teeth |
| pk-compare-mass | S12 | Is the big box heavy? | test it: here the small box is heavier | We cannot tell from the picture. Show the 2 boxes on a balance (small box side down), or answer "We cannot tell by looking. Test it." |
| pk-copy-2-d-shape-pictures | S11 | Where does the triangle go? Copy the boat. | Loose triangle has 2 equal slanted sides | Loose triangle should be the same right triangle as the sail |
| pk-explore-even-and-odd | S9 | Count the spots. Find: odd or even. | Alien has 5 spots; the ten frame beside it shows only 4 counters. Answer: 5, odd | Ten frame with 5 counters (2, 2, 1) |
| pk-explore-sorting-techniques | S6 | Rule: We can sort the same things in different ways. | Second box: big red, small blue, big blue, small red (mixed) | Second box sorted by size: big red, big blue, small red, small blue |
| pk-patterns-in-the-environment | S10 | Find the part that repeats on the woven band. | red, black, white (then it repeats) | Only the colors repeat every 3. The triangles also flip (red up, black down, white up, red DOWN, black UP, white DOWN, red up...), so the part that re |
| pk-use-3-d-shapes-for-tasks | S10 | Explain: can the sphere stack? | No. The sphere rolls off: it has a curved surface. | No, but the picture should show the sphere rolling off (or beside the tower) |
| g1-language-of-position | S7, s:ido-0 | Circle the shape to the left of the square. | B (the triangle) | Ask 'just to the left of / next to the square' (B); as worded A and B are both right |
| g1-shape-patterns-with-turns | S15, S16, s:youdo-6 | Bilal says: “The squares do not turn.” A square looks the same after a quarter turn. Circle True or False. | True. A square looks the same, so we cannot see if it turned. | Cannot be known from the picture. Reword so one answer is right, e.g. “We cannot tell if the squares turn.” = True (or key False for “The squares do n |
| g2-collect-and-represent-data | S4, S5 | Read the picture graph. (Red 4, Blue 6) | 6 | 6, with the question 'How many chose blue?' (as on the sheet) |
| g2-subtract-two-numbers-across-a-10 | S8 | Needs an exchange: 234 − 123 / 234 − 125 | 234 − (fraction 123 over 234) − 125 | 234 − 123 / 234 − 125 (two separate choices, as on the sheet) |
| g2-two-way-tables | S4, S5 | Read the table. (Apple 6, Pear 4) | 6 | Ask "How many chose apple?" (as on the sheet, s:pre-0); then 6 is right |
| g2-use-am-and-pm | S4, S5 | Which one do you do in the morning? Write it: | eat breakfast | Show the choices: eat breakfast / go to bed (as on the sheet, s:pre-2) |
| k-recognise-numbers-as-words | S4, S5 | Circle the number 9. | no numbers to circle; answer 9 | show the options 6, 9, 3 (as on the student sheet s:pre-1) |
| g1-10s-and-1s-on-the-number-line-to-100 | S24, e:exit-1 | Draw an arrow to show fifty-nine. 59 is between [_] and [_]. | 50 and 60 | 55 and 65 (the ends of the line shown) and 58 and 60 are also true; ask "59 is between the tens [50] and [60]" or accept all |
| g1-compose-and-recompose-shapes | S4, S5, s:pre-0 | Circle the rectangle. | the rectangle (2nd shape) | Both the 2nd and 3rd shapes are rectangles; swap the square for another shape (e.g. a circle) |
| g1-compose-and-recompose-shapes | S16, S19, s:youdo-1 | Count the triangles in the square. | 4 | 4 small triangles (8 if the 4 bigger triangles made of 2 small ones are counted); say "small triangles" |
| g1-count-edges-on-3d-shapes | S6, S12, S21, S22, S24, e:wedo-3, e:youdo-4, e:youdo-7 | edge = where 2 faces meet; face = a flat surface on a 3D shape | cylinder 2 edges, cone 1 edge | Keep 2 and 1, but change the definition: edge = where 2 surfaces meet |
| g1-count-in-3s | S22, e:youdo-4 | Circle the numbers you say when you count in 3s from 0. | 3, 6, 9, 12, 15 | 0, 3, 6, 9, 12, 15 (or accept with or without 0) |
| g1-draw-pictograms-2-5-and-10 | S21, e:youdo-5 | Fatima uses 1 circle = 1 vote for 40 votes. Is that a good key? Explain why. A better key: 1 circle = [_] votes | 10 only | 10 or 5 (2 also works): key should say "e.g. 10 (5 is also good)" |
| g1-hours-in-a-day | S6 | day = 24 hours, the day and the night , النهار (an-nahar) | النهار (an-nahar) | اليوم (al-yawm) |
| g1-hours-in-a-day | S22, e:youdo-4 | Circle the times you could be asleep. a) 2 at night b) 2 in the day c) half past 10 at night d) half past 10 in the morning | a) and c) | a) and c) only if the question says 'at night' / 'when it is night' |
| g1-multiplication-sentences | S12, S18, e:wedo-3 | Write the multiplication. (9 plates with 1 counter each, set out as 3 rows of 3) | 9 × 1 = 9 | 9 × 1 = 9, but 3 × 3 = 9 also matches the 3 rows of 3; accept both, or set the 9 plates in one line |
| g1-shape-patterns-with-turns | S14, S16, s:youdo-3 | Complete the sentence. The triangle makes a __ turn __ each time. | quarter; clockwise | quarter; clockwise (or three-quarter; counterclockwise) |
| g2-add-and-subtract-10s | S6 | Rule: Add or subtract 10s: only the tens digit changes. The hundreds and the ones stay the same. | stated as always true | only true when the tens do not cross a 100 |
| g2-add-and-subtract-1s | S6 | Rule: Add or subtract 1s: only the ones digit changes. | stated as always true | only true when the ones do not cross a 10 |
| g2-collect-and-represent-data | S1, S2 | Compare the rows. (Red 6, Blue 4) | 2 | 2, with the question 'How many more chose red than blue?' (as on the sheet) |
| g2-days-and-hours | S6 | day = 24 hours: the hour hand goes around 2 times النهار (an-nahar) | Arabic word for the 24-hour day: النهار (an-nahar) | اليوم (al-yawm) |
| g2-draw-pictograms | S23, e:youdo-7 | 10 people voted for red. Twice as many voted for blue. Half as many voted for green. Complete the pictogram. 1 circle = 5 people. | green 5: 1 circle | 1 circle only if the words say 'Half as many as red voted for green' |
| g2-use-am-and-pm | S23, e:youdo-7 | Mo says: “3:00 a.m. is in the afternoon.” Explain why Mo is wrong. a.m. is [_] noon. It is in the [_]. | before; night (when it is dark) | before; morning (or night) |
| g2-use-scales | S6 | Rule: Count the gaps, not the marks. The end number ÷ the gaps = 1 interval. | The end number ÷ the gaps = 1 interval | Say it works when the scale starts at 0; otherwise (end − start) ÷ the gaps |
| k-add-by-counting-on-within-20 | S24, e:exit-1 | First 2 birds. Then 6 more come. Circle the number you count on from. How many now? | 6. 2 + 6 = 8. | 2 or 6 (or ask: Circle the greater number) |
| k-before-and-after | S10, s:wedo-1 | Rashid says: “This is the right order.” Circle True or False. (bed, breakfast, school) | False. Breakfast, school, then bed. | Ambiguous: sleep at night, breakfast, school is also a right order |
| k-build-and-draw-shapes | S21, e:youdo-6 | Joud says: “I can build a square with 3 sticks.” True False [_] sticks | 4 | 4 only if the line says "A square needs [_] sticks" |
| k-hours-minutes-and-seconds | S18, s:exit-0 | Wash your hands. Circle the unit. | seconds | accept seconds or minutes, or change to an activity with one clear unit (e.g. Sneeze = seconds) |
| k-represent-objects | S9, s:wedo-0 | Draw 1 counter for each cookie. 3 counters are done. I need [_] counters. | 7 | 7 in all, or 4 more; say "I need [7] counters in all." (or "I need [4] more counters.") |
| k-sort-objects | S15, S16, s:youdo-1 | Circle the rule. (color / kind) | kind (dogs and cats) | make both hoops the same color, or mix the colors, so only "kind" fits |
| k-subtraction-take-away-cross-out-how-many-left | S1, S2, s:warm-3 | Count the tens: 7 rods of 10. (sheet: Count the tens.) | 70 | 70 if asked "Count in tens. How many?"; "Count the tens" is 7 |
| k-write-number-sentences | S1, S2, s:warm-3 | Count the tens: 6 rods of 10. / sheet: Count the tens. | 60 | Ask "How many in all? Count in 10s." for 60 (or key 6 tens) |
| pk-1-less | S11 | Count back: 5, 4, 3, 2, 1, blast off! What number is before 3? | 2 | Ask "What number is 1 less than 3?" (2), or drop the count back |
| pk-combine-shapes-with-4-sides | S4, S5, s:pre-1 | Circle the rectangle. | the rectangle (on the right) | Swap the square option (B) for a non-rectangle, such as a circle |
| pk-continue-patterns-beyond-10-10-13 | S10 | Which number comes next? 11, 12, ... Circle. | 13 | 13, with number cards to circle (e.g. 13 and 10), or remove "Circle" |
| pk-continue-patterns-beyond-10-10-13 | S6 | pattern = it repeats: 10 and 1, 10 and 2, 10 and 3 | it repeats: 10 and 1, 10 and 2, 10 and 3 | e.g. "it follows a rule: 10 and 1, 10 and 2, 10 and 3 (1 more each time)" |
| pk-continue-patterns-beyond-10-14-20 | S13 | Which birthday card is missing? Circle. | Number strip 14, 15, ?, 17, 18 with no cards to choose from; answer 16 | Add number cards to circle (e.g. 16 and 19), or change "Circle" to "Say it" |
| pk-describe-positions | S16, e:youdo-1 | Circle the fruit under the bananas. | the strawberries (the middle shelf) | Ask "Circle the fruit just under the bananas" or accept strawberries and pears |
| pk-even-and-odd-sharing | S4, S5 | Compare 3 and 3 counters. Circle yes or no. | yes | Ask a yes/no question, as on the sheet: “The same? Circle yes or no.” |
| pk-identify-and-name-shapes-with-4-sides | S15, S16, s:youdo-2 | Circle the rectangle. | the tall rectangle (on the right) | use a circle or other non-rectangle in place of the square (A), or accept both |
| pk-shapes-in-the-environment | S12 | Which one made this print? Circle. | The jar lid made the circle. The triangle block made the triangle. | Match each thing to its print. |
| pk-shapes-in-the-environment | s:warm-3 | Count the apples and 1 more. Circle the number. | 3 | 3 only if the words are "2 apples and 1 more" (as on the slide) |
| pk-sharing | S1, S2, s:warm-3 | Circle the shorter tower. | the purple tower (in the middle) | Ask for the "shortest" tower, or show 2 towers |
| pk-talk-about-time | s:warm-3 | Count the balls and 1 more. Circle the number. | 6 | 6 only if the words are "5 balls and 1 more" (as on the slide) |
| pk-talk-about-time | S12 | Find the toast that was in for a short time. | the light toast (middle); the white bread on the left was not toasted | Take the white slice away, or accept the white slice |

## Paper faults
| Paper problem | It showed | Right |
|---|---|---|
| P180 | 1st (blue ball + red car) | No single right answer |
| P1080 | 1st (playing ball) | Playing ball or brushing teeth |
| P382 | 3 and 2 | 5 (3 and 2) |
| P587 | they are all red | all red (also: all buttons / all have holes) |
| P171 | the rectangle (on the right) (long rectangle) | rectangle; the square is also a rectangle |
| P208 | 2nd (long rectangle) | rectangle; the square is also a rectangle |
| P390 | 3rd (long rectangle) | rectangle; the square is also a rectangle |
| P720 | 3rd (long rectangle) | rectangle; the square is also a rectangle |
| P1081 | 1st (long rectangle) | rectangle; the square is also a rectangle |
| P1085 | 1st (long rectangle) | rectangle; the square is also a rectangle |
| P1133 | 2nd | the long rectangle, but the square is a rectangle too |
| P2262 | 1st | the long rectangle, but the square is a rectangle too |
| P2386 | half past5 | half past 5 |
| P2911 | box answer 1 | 4 (1/4) |
| P3653 | 40 | 4 (tens) |
| P2664 | 3rd | the long rectangle, but the square is a rectangle too |
| P2861 | the rectangle (2nd shape) | the long rectangle, but the square is a rectangle too |
| P3114 | 3rd | the long rectangle, but the square is a rectangle too |
| P3245 | 1st | the long rectangle, but the square is a rectangle too |
| P3255 | 3rd | the long rectangle, but the square is a rectangle too |
| P3391 | 3rd | the long rectangle, but the square is a rectangle too |
| P3764 | 2nd | the long rectangle, but the square is a rectangle too |
| P4052 | bar for 2/5 + 2/5 with its last (white) part moved right by 16.8 units, sticking out past the outline | one bar of equal parts with all parts lined up inside the outline |
| P5259 | bar for 3/5 + ? = 1 with its parts out of line: a gap after part 2 and a sliver sticking out at the left | one bar of equal parts with all parts lined up inside the outline |
| P5568 | bar for 4/7 - 1/7 with its last (white) part moved right, sticking out past the outline | one bar of equal parts with all parts lined up inside the outline |
| P4987 | scale labels 0 g, 100 g, 200 g, 300 g, 400 g, 500 g print on top of each other | labels that can be read, e.g. 0, 100, 200 ... with g once |
| P4994 | scale labels 0 kg1 kg2 kg3 kg4 kg5 kg run together with no space | 0 to 5 with kg once, as on the other kg scales |
| P4440 | 6 | 6 and 15 |
| P4261 | > | > (once the paper says: Write <, > or =.) |
| P4154 | 4 | 4 in the tens place, or 34 tens in all |
| P5631 | 6 | 6 in the tens place, or 76 tens in all |
| P4323 | feet | feet, but inches is also reasonable |
