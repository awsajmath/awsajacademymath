# Assessment fixes (29 Nov)

The curriculum lead's answers to the assessment check (ASSESSMENT_CHECK.md), fixes 1, 4 and 5. Done in the
renderers and strand item data, then every lesson test (48 units) and the two changed strands were rendered again.

## Done

1. **Online scoring of items with several blanks** (render_unit_test.py).
   - When an item has a single final answer, the Form now scores it. For example, "Find 4/5 of 40" accepts 32
     (it used to accept 8), and the books problem accepts 83 (it used to accept "−, +"). The steps stay on paper.
     items.json `answer` and `accept` now hold the final answer; `answer_full` still holds every step.
   - Some items have several answers and no single final one: a fact family, "3 inches and about 9 cm", a list
     of facts. These are now marked `"scoring": "teacher"` in items.json. The Form collects the answer and a
     teacher marks it. Every other item is `"scoring": "auto"`.
2. **The answer line is drawn into the Form picture** (render_unit_test.py, PNG export).
   - Each item's PNG now shows the printed answer line under the picture (e.g. "40 ÷ 5 = ___ 4/5 of 40 = ___").
   - Items with no picture whose numbers are only on that line (e.g. "Subtract the money.") now have a PNG too.
   - Online students see what is on the paper; Forms.gs needs no change.
3. **Strand CCSS codes** (tests/strand_items_build.py).
   - MDO-G4-A1 / B1 "4 x 30 in 2 steps": 4.OA.B.4 is now 4.NBT.B.5.
   - STA-G4-A1 / B1, reading a table: 4.OA.A.3 is now 3.MD.B.3 (the grade's prerequisite step).
   - MDO-G2-A3 / B3 reworded without the G3 "x" sign: "Use the ten frames to find how many 13 tens are."
     (21 tens on Form B). The code stays 2.NBT.A.2 (counting by tens); the strand map has no 2.NBT.A.1 for G2.

Gates: strand item gate 0 FAIL; all 48 units and the 2 re-rendered strands 0 FAIL. Lesson-test items: 1,661 scored
automatically, 87 marked for the teacher; 1,716 of 1,748 have a Form picture.
Spot checks by eye: the 4/5 of 40 key, the books key and the new answer-line PNGs.

## Still to do (later session, as decided)

- Fix 2: label below-grade codes as review on the paper, the key and items.json (e.g. "Review · 3.MD.A.2").
  This covers G4 3D shapes, G4 Estimate capacity, G5 Fractions A, G5 Shape and others.
- Fix 3: US terms in the lesson files ("cuboid" to "rectangular prism", "triangular-based pyramid" to
  "triangular pyramid", "sweets" to "candies"), then re-render those lessons and tests.
- Fix 6: weak lesson problems.
  - G3 Shape isosceles key: A, C and D.
  - G3 Area: drop "6 rows of 2" from the key.
  - G5 "Is 43 prime?": add "Circle Yes or No."
  - G5 Shape pre-8 and post-8: make them parallel.
- Fix 7: crowded labels (the protractor scales, the "10 degree" wedge, MEA-G4-B3, GEO-G5-B1).
- Geometry strand G1 item 3 (turns, no K-2 standard): replace it with a 1.G.A.1 shape item.
- Remove the old pilot folders in lessons/tests: g1-place-value, k-place-value-within-50, k-place-value-within-100,
  diagnostic.
- DONE (29 Nov, paper cut-outs): fraction answers on the Form pictures now show exactly as printed, because each Form
  picture is the paper problem itself (lessons/_kit/paper_cutouts.py).
- DONE (29 Nov, paper cut-outs): image paths are all "/lessons/tests/<test>/paper/<item id>.png", unit, rung and strand.
- Fix 3 note: "cuboid" is also an internal shape name the drawings use; change only visible text (a text-node pass at
  render time, like wordbank's US terms), then re-render the about 40 affected lessons, the tests and the cut-outs.
- Strand CCSS left for the lead: MDO-PK item 3 "count all the spots" (K.OA.A.1 or K.CC.B.5?); the G5 "mean" items
  coded 5.MD.B.2.
- The remaining open questions in ASSESSMENT_CHECK.md (Q5 weak items, Q6 crowded pictures, Q7 MDO-K "draw on the ten
  frame" online, Q9 pilot files) are covered by the list above.
