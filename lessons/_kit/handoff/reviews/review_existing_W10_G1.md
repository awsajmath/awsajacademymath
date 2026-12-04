# Review of existing lessons: W10_G1 (Grade 1, Weeks 10 to 14)

Checks after all fixes, run from lessons/_kit:
- `import lessons`: 171 lessons. No "skipped defs" line. (The count was 165 at the start; other agents are adding lessons.)
- check_any.py: all 15 lessons OK.
- audit.py: problems missing something: 0.
- Warm-up scan: no exact q or slide repeats between my 15 lessons and any other G1 lesson. The "How many cubes long?" items share a slide line but show different lengths.

I rendered every svg (weasyprint, then pdftoppm) and looked at each page. The PNGs are in scratchpad/build/out_W10_G1/<ID>/.

## Per lesson (week order)

**G1_Subtract_from_a_10 (W10)**
- Guessed pronouns: now "Rosie would need 8 frames", "Dora gives 3 to Jack", "Ron gives 6 pens to Jo", and the guide say line uses Mo's name.
- The exit show call (50 − 4) repeated You Do 7. It is now Tiny's 90 − 3 = 93 (the answer is 87).
- The warm "Circle the longer line" was a near repeat of Recognise tens and ones. It is now "Which is longer: a spoon or a bus?"

**G1_Subtract_1digit_from_2digit_across_10 (W10)**
- The Learn example 36 − 8 was the exit item. It is now 35 − 7 (part-whole 5 and 2, hops 35→30→28).
- We Do 2 repeated You Do 1. It is now a number line to 32, with 32 − 2, 3, 5, 6. The guide was updated to match.
- You Do 6 (46 − 9) was the exit item. It is now 64 − 9 = 55.
- The show call 45 − 8 repeated I Do. It is now 53 − 6.
- The "−7" label on the We Do 4 number line was cut off. I fixed it with a local pad_top().
- The warm "Circle the circle" was an exact repeat. It is now "Circle the shape with no corners."

**G1_10_more_10_less (W10)**
- We Do 1 (56) repeated the Learn picture and the show call. It is now 29.
- The orange price 68¢ repeated I Do 2. It is now 86¢ → 76¢.

**G1_Add_and_subtract_10s (W10)**
- The show call 42 repeated I Do. It is now "Show 36…" (56, then 26). The coordinator's name fixes are kept.

**G1_Add_two_2digit_not_across_10 (W11)**
- The We Do 4 picture showed Mo's total, so it gave the answer away. It now shows Rosie's 12 and Mo's "13 more".
- The show call 25 + 43 was the exit turnaround. It is now 26 + 51.
- The warm items "triangle sides" and "hexagon sides" were exact repeats. They are now "Which has more sides: a pentagon or a hexagon?" and "2 triangles have ___ sides altogether."
- The coordinator's _packs_fit is kept.

**G1_Add_two_2digit_across_10 (W11)**
- Guessed pronouns: now "How did Kim know?" and similar.
- The Learn chart 35 + 26 was the exit item. It is now 36 + 25.
- Three warm items were exact repeats: the shorter line, the triangle, and pentagon sides. They are now "Which is taller: a flower or a palm tree?", "Circle the shape with 4 sides." and "A pentagon and a triangle have ___ sides altogether."

**G1_Subtract_two_2digit_not_across_10 (W11)**
- We Do 1 (45 − 13) repeated I Do 2. It is now 76 − 43, and the guide was updated.
- Guessed pronouns: now Tommy's name.
- In You Do 4, one part-whole used the exit's numbers. It is now 43 + 25.
- The show call 67 − 37 repeated I Do. It is now 86 − 46.
- The warm "Circle the circle" repeat is now "Circle the shape with 3 corners."

**G1_Subtract_two_2digit_across_10 (W11)**
- The show call 34 − 5 repeated I Do. It is now 41 − 6.
- The warm shapes row was a repeat. It is now "triangle or hexagon: more corners?" and "square + triangle corners".

**G1_Mixed_addition_and_subtraction (W12)**
- The check items repeated the We Do 2 numbers. They are now 63 − 21 and 31 + 26, with the guide updated.
- The show call repeated We Do. It is now 57 + 21 and 57 − 21.
- You Do 7 had a pronoun. It now uses Mo's name.
- The warm "A dime is worth" repeat is now "dime or nickel: worth more?"
- The warm shapes items were repeats. They are now new "fewer sides" and "corners altogether" items.

**G1_Count_sides_on_2D_shapes (W12)**
- You Do 1 to 3 repeated the I Do regular shapes. They are now turned shapes.
- The show call (Tiny's pentagon) repeated We Do 3. It is now a long, thin 7-sided shape.
- Exit 2 was the same as We Do 4 (Kim's 5-sided "square"). It now uses a new 6-sided "square" (KIM6), answer hexagon.
- The exported shape and reg functions are unchanged.

**G1_Count_vertices_on_2D_shapes (W13)**
- Guessed pronouns in I Do 2: now Mo's name.
- You Do 1 to 3 repeated the I Do shapes. They are now turned shapes.
- You Do 4 (a 5-point star) repeated We Do 3. It is now a 4-point star with 8 vertices.
- Exit 1 repeated the regular shapes. It now uses an irregular pentagon and hexagon.
- The show call is now a cross shape (12 vertices).
- The You Do 7 answer read "a a square". I fixed the wording.

**G1_Draw_2D_shapes (W13)**
- We Do 3 (5 vertices, a pentagon) was the same as the Guide D exit. It is now "4 vertices, not a square or a rectangle" (for example, a kite), with the guide updated.
- You Do 2 "Draw a rectangle" repeated I Do 1. It is now a 6 by 2 rectangle.
- You Do 3 "Draw a triangle" repeated I Do 2. It is now "a tall, thin triangle".
- You Do 5 "Draw a hexagon" repeated We Do 1. It is now "Draw 2 different hexagons".
- The show call (Tiny's wobbly triangle) repeated We Do 2. It is now a rectangle whose sides do not join.
- The answers for You Do 7 and the exit doubled the article ("an an", "a a"). Fixed.

**G1_Lines_of_symmetry_on_shapes (W13)**
- We Do 1 (Tiny's line on a right-angled triangle) was nearly the same as exit 2. Tiny's line is now on a parallelogram.
- You Do 2 (house and cross) repeated We Do 2 and I Do 2. It is now a trapezoid and a kite, with the guide updated.

**G1_Sort_2D_shapes (W13)**
- The show call (two blank-label groups) repeated I Do 2 and You Do 3. It now uses new groups: 4 sides and 8 sides.

**G1_Count_faces_on_3D_shapes (W14)**
- You Do 3 (square-based pyramid, 5 faces) repeated I Do 2. It is now a triangle-based pyramid with 4 faces, with the guide updated.
- The show call (pyramid) repeated I Do 2, You Do 3 and exit 2. It is now a cube with dots on its 3 visible faces: "How many faces have no dot?"
- You Do 7 and 8 had frames that named Jo and Dan, but the prompts did not. The prompts now name them, and the "5 5 cylinders" answer is fixed.

## Defs files changed (all in lessons/_kit/defs/)
g1_subtract_from_a_10.py, g1_subtract_1digit_from_2digit_across_10.py, g1_10_more_10_less.py, g1_add_and_subtract_10s.py, g1_add_two_2digit_not_across_10.py, g1_add_two_2digit_across_10.py, g1_subtract_two_2digit_not_across_10.py, g1_subtract_two_2digit_across_10.py, g1_mixed_addition_and_subtraction.py, g1_count_sides_on_2d_shapes.py, g1_count_vertices_on_2d_shapes.py, g1_draw_2d_shapes.py, g1_lines_of_symmetry_on_shapes.py, g1_sort_2d_shapes.py, g1_count_faces_on_3d_shapes.py.

I edited no shared helper files.

## For the teacher to decide
1. Subtract from a 10, exit 1: the picture shows the ten frames (the model) in the exit ticket. Keep it as support, or remove it?
2. Subtract two 2-digit numbers across a 10: We Do 1 and We Do 4 both use 56 − 29 (one is a model and one is a check). Change one?
3. The shared helper ml_chart always marks its picture as write-in. I left it unchanged because it is a shared helper.
4. Some ★ warm-ups are very easy (for example 4 + 4, "Circle the shape with no corners"). This is fine for the SPED students, but you may want them harder.
5. Subtract two 2-digit numbers across a 10: the WRM number line for 73 − 25 is not included, because Guide D lists it as skip-if-overloaded.
6. Draw 2D shapes: WRM's "5 vertices, so a pentagon" item became "4 vertices, not a square or a rectangle" to avoid repeating the Guide D exit. You may prefer to keep WRM's pentagon in We Do.
7. Count faces: You Do 1 (count the cube's faces) uses the same solid as We Do 1 (Tiny's cube) but a different task. You Do 5 mixes the solids again on purpose, as review.
8. Lines of symmetry: the right-angled triangle appears as a non-example in I Do 2, You Do 1 and You Do 4. Exit 2 also uses it, because Guide D sets that exit.
9. Two small helper-picture points I left alone because they are shared helpers:
   - The face-number badge "3" on the cube sits over a dashed hidden edge (Count faces, Learn and We Do 1).
   - The concave hexagon in Sort exit 1 touches the edge of its hoop.
