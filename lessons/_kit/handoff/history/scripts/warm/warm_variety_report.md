# Warm-up variety fix: Kindergarten to Grade 3

The aim was to stop the same warm-up item showing up word for word in many lessons of one grade (rule 5), and to replace items that can be guessed without any maths.

## How repeats were found
Script: /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/variety/repeats.py, run from lessons/_kit. For each grade it collects the `slide` text of every warm side, across tracked lessons only (the G1 and G4 samples in lessons.py are included). It lists every text used by 2 or more lessons. Untracked defs files from the agents building W07 and W08 were skipped (list from `git ls-files`).

| Grade | Before: repeated texts, highest count | After |
|---|---|---|
| Kindergarten | 20 texts, highest 8 ("Circle the triangle.") | 24 texts, highest 3 |
| Grade 1 | 14 texts, highest 19 ("How many cubes long is the pencil?") | 12 texts, highest 3 |
| Grade 2 | 17 texts, highest 5 ("Which is heavier: 1 g or 1 kg?") | 0 |
| Grade 3 | 8 texts, highest 2 | 0 |

The Kindergarten count of repeated texts went up because the 8 times, 7 times and 6 times items were split into several wordings, and each wording is now used 2 or 3 times.

## Kindergarten (12 lessons changed, 29 sides)
- New picture helpers in defs/k_number_bonds_to_10.py (the file every K lesson already imports from): shape kinds `tri_s` (small triangle) and `rect_tall` (standing rectangle), and `wpencils(...)` (pencils that start at the same place, so their lengths can be compared). The existing helpers are unchanged, so the new W07 K files that import them still work. Five K files now also import `wpencils`.
- Shape row: the plain "Circle the triangle / square / circle." items now appear at most 3 times each. The new items are big or small shapes ("Circle the big square", "the small triangle", "the big circle", "the small square", "the small circle", "the big triangle"), "Circle the rectangle", "Circle the 2 rectangles" (one lying, one standing), "Circle the 2 circles / 2 triangles" with new pictures, and "Circle the shape that is not a square / a circle". None of them counts sides or corners.
  - count_from_50 ★★ big triangle. tens_to_100 ★ big square. number_line ★★ not a square. introduce_parts ★ rectangle and ★★ 2 triangles (thin and upside down). write_number_sentences ★★ 2 circles. fact_families_addition ★ small triangle. bonds_within_10 ★ big circle and ★★ 2 rectangles. systematic ★ small square and ★★ small circle (the old ★ and ★★ were the same item). add_more ★ rectangle and ★★ not a circle. addition_problems ★ big triangle. eight_facts ★ small circle and ★★ 2 rectangles.
- Length row: each wording is now used at most 3 times. The new items use pencils: "Circle the longer pencil" (number_line, bonds_within_10, addition_problems), "Circle the shorter pencil" (bonds_to_10, add_more), "Circle the shortest pencil" (add_more ★★) and "Circle the 2 pencils that are the same length" (eight_facts ★★).
- Number rows: some were varied even though they were already at 3 or fewer. "Which is bigger: 4 or 9?" became 8 or 5 (addition_problems) and 2 or 7 (write_number_sentences). "5, 6, 7, ___" became "8, 9, 10, ___" (eight_facts) and "9, 10, 11, ___" with ★★ "___, 14, 15" (write_number_sentences). "1, 2, 3, ___" became "0, 1, 2, ___" (systematic).
- Every picture was checked against its wording and answer by reading the SVG back. The shapes, sizes, pencil lengths and tower heights all match.

## Grade 1 (18 tracked lessons changed, 31 sides; lessons.py not touched)
- The pencil item, "Circle the longer line" and "Circle the shorter line" are now in 3 lessons each. Pencil: Recognise tens and ones, Bonds to 100, Subtract a 1-digit (across 10). Longer line: Recognise tens and ones, Count on to 120, Subtract from a 10. Shorter line: Add to the next 10, Subtract a 1-digit, Add two 2-digit (across).
- In 9 lessons the Length row stays Length but has new items. These are text only, so each row is shorter than the picture row it replaces:
  - Taller or longer of two named objects: camel or cat, bus or bike, spoon or broom, palm tree or chair, crayon or skipping rope.
  - Two lengths given in cubes: pen 6 or crayon 4, book 9 or pen 6, a red tower of 7 or a blue tower of 9.
  - ★★ order 3 lengths: "Ali is taller than Omar. Sara is taller than Ali. Who is the tallest?" and two other versions with different names and questions. Also "put a bus, a pen and a table in order" and "put a giraffe, a cat and a horse in order".
  - ★★ cube lengths: shortest or longest of three (ribbons 9, 6, 8; snakes 8, 5, 9), "order 9, 4, 7 cubes" and "order 6, 10, 8 cubes", tallest of 14, 11, 17 cubes.
  - NBT lessons only use single-digit cube numbers, or no numbers, so the item does not turn into 2-digit comparing (NBT.B.3). Two-digit lengths appear only in the Geometry lessons.
- 5 lessons swap the Length row for another strand. Their `warm_domains` and Rotate lines were updated:
  - Add across a 10: Length → Time. ★ hands at 12 and 3, so ___ o'clock. ★★ half past 6 or half past 7. tier2 now says to have a clock with hands ready, not cubes.
  - 10 more, 10 less: Length → Data. ★ fruit vote with 3 kinds: which has the most. ★★ count ● ▲ ■: which has the most (5, 3, 2).
  - Subtract two 2-digit (not across): Length → Time. ★ half past 2 comes between 2 o'clock and ___. ★★ 1 hour after half past 11.
  - Mixed addition and subtraction: Length → Time. ★ which is later: 4 o'clock or half past 4. ★★ short hand between 9 and 10, long hand on 6.
  - Count vertices on 2D shapes: Length → Data. ★ pet vote: which has the fewest. ★★ colour vote word list: red 4, blue 3, green 2. Words are used here, not shape symbols, so it does not preview sorting shapes.
- Two more items were varied: "8 − 3" became "9 − 4" (Count vertices), and "A quarter is worth ___ cents" became "How many pennies make a nickel?" (Lines of symmetry).
- Time items use only o'clock and half past, which is K W38. Data items use 3 categories and are text only, which is K W21.

## Grade 2 (13 lessons changed, 32 sides; no exact repeats left)
- Mass: "Which is heavier: 1 g or 1 kg?" (5 lessons) and its two-choice partners ("about 5 g or 5 kg?") were replaced in every lesson that had them. The new items make students think about the units, and none needs 1 kg = 1,000 g, which is a later week:
  - ★ "Which is heavier: 5 kg or 50 g?", "Which is lighter: 2 kg or 200 g?", "A camel is about 500 ___ (g or kg)", "Write g or kg: a bag of rice is 2 ___, a pencil is 5 ___", "A spoon is about 30 ___".
  - ★★ three-choice estimates (school bag, apple, cat) and "Order from lightest: 4 kg, 40 g, 400 g" or "Which is the lightest: 2 kg, 20 g, 200 g".
- Time:
  - "1 hour = ___ minutes" became "1 hour after 11 o'clock" (Doubling) and "Half past 3 is 3:___" (Equal groups).
  - "1 day = ___ hours" became "1 week = ___ days" (Number line to 100).
  - "Which is shorter: 1 minute or 1 hour?" became "Which is longer: 50 minutes or 1 hour?".
- Shapes: the repeated hexagon, pentagon and octagon sides or vertices items, and the cylinder, cuboid and cube items, were replaced:
  - Naming: "A shape with 6 sides is a pentagon or a hexagon?", and the same for 5, 4 and 8 sides.
  - Quadrilateral sides and quadrilateral vertices, rectangle vertices.
  - 3D: cone flat face, sphere flat faces (0), triangle-based pyramid edges.
- Fractions: "3 thirds = ___ whole", "A quarter of 12", "Half of 6", "2 quarters = ___ half", "Half of 14".
- Length: the two "1 cm or 1 m" items became "A ruler is 30 ___ (cm or m)" and "Which is longer: 8 cm or 3 m?". The door ★★ now has 3 choices.
- tier2 materials were updated to match: 12 counters, a cone shape, 14 counters and a ball, a pyramid shape.

## Grade 3 (9 lessons changed, 10 sides; no exact repeats left)
- Times facts: 8 × 3 became 7 × 7, 3 × 4 became 2 × 9, 9 × 3 became 5 × 9 and 5 × 8 (★★).
- Shapes:
  - Pentagon sides became octagon sides (Round to 10).
  - Hexagon sides became hexagon vertices (Roman numerals).
  - Quadrilateral sides became cube edges (Thousands; tier2 now adds a cube).
- Money: "3 quarters" became "6 nickels" (Roman numerals).
- Time: "1 hour = ___ minutes" (too easy for Grade 3) became "Quarter past 6 = 6:___" and "Half past 5 = 5:___". Represent to 1,000 tier2 now adds a clock face.

## Checks
- `python3 -c "import lessons"` from lessons/_kit runs with no "skipped defs" lines (140 lessons, counting the other agents' new ones).
- audit.py ends with "problems missing something: 0".
- Repeat script, tracked lessons: Kindergarten and Grade 1 have no text used more than 3 times, and Grades 2 and 3 have no exact repeats.
- Every new answer was recomputed. Vote and symbol counts were checked by code. Each `slide` says the same as its `q`, and every changed `warm_domains` matches its Rotate line.
- There are no em dashes and no pig-related words in the 52 changed files, and money is US. Only warm rows, `warm_domains`, Rotate lines, tier2 text, the K picture helpers and K imports changed.
- Backups of all K, G1, G2 and G3 defs and lessons.py from before this pass: /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/variety/backup/

## Not fixed, or worth a look
- The other agents' new W07 and W08 lessons are untracked and were not touched. They reuse some of the same wordings. Once they are added, Kindergarten would have "Circle the triangle." and "Circle the square." in 5 lessons, and the rectangle, shorter tower, longer pencil and circle items in 4. Grade 3 would have "How many faces does a cube have?", "4 × 9" and "7 × 6" twice each. The new lessons would need their own variety pass, with repeats.py run without the tracked-only filter (/tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/variety/repeats_all.py).
- Grade 1 still has 12 texts used 2 or 3 times, mostly shape facts such as "A triangle has ___ sides." They are within the limit of 3.
- No rendering was done, because it was not allowed. New K pictures are the same height or shorter: 3 pencils are 72 px tall against 80 px for 3 lines, and shapes are 80 px. Replaced Grade 1 picture rows are now text only. Two G1 ★★ "order the lengths" items have a line of 3 small boxes where a picture used to be.
