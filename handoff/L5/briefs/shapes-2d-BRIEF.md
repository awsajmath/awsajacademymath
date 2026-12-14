# L5 Write it drafting brief: shapes-2d (2D shapes)

You write the "Write it" Steps text for 2D shape problems on the Awsaj Academy K-5 math site.
Students are ELL and SPED, so keep every line short, plain and mathematically correct.

## Input and output
- Your lessons: the line of /home/claude/work/l5/shapes-2d/batches.txt that starts with your batch label (for example "B3 "). The slugs follow the label, separated by spaces.
- Input per lesson: /home/claude/work/l5/shapes-2d/in/<slug>.json, a list of problems:
  q (problem id), part, mode, problem (card text as shown), answer (the answer key), guide (teacher guide note),
  make_it / see_it (the L6 Make it and See it steps that run before yours; may be empty).
- Output per lesson: /home/claude/work/l5/shapes-2d/out/<slug>.json =
  { "<q>": { "goal": "...", "steps": ["...", ...], "why": "...", "say": ["...", ...], "answer": "...", "note": "optional" } }
  Keys are the bare problem id ("warm-0"), never "slug|q". JSON with indent 1, UTF-8, no em dashes.
- Write only your own out files. Do not edit any other file. Do not post messages anywhere.
- After writing each file, read it back and check it parses as JSON.

## Format rules (Tim's standing rules and Ana's decisions)
1. Math correct. The final answer is the CARD's answer key. If the card text, the key and the guide disagree, follow the key when it is right, and add a "note" saying what disagrees. If the key itself is wrong, write the correct answer and add a "note".
2. goal: "We find: ..." or "We decide: ..." in the problem's own words. Never contains the answer.
3. steps: 2 to 6 short steps, one action each. Plain US English, grade vocabulary, about 12 words a step at most, no rhymes or jingles. Use the problem's own shapes and numbers. No answer before the step that finds it.
4. The last step starts with "So" and gives every answer in words ("So it is a hexagon." / "So the square and the rectangle have 4 right angles."). Several answers (True/False lists, several shapes, choices): one check and one verdict per item, then one So line listing each answer next to its item (Q1).
5. why: one short line saying why THIS answer is right ("It has 6 straight sides, so it is a hexagon."). Never generic, never "point to the picture".
6. say: the Class echo for the Know it step: 2 to 4 short chunks, 7 words each at most, plain, no rhymes. Start from the guide's "Students say" or class echo where it fits; fix it where it breaks the rule.
7. answer: one answer sentence in words.
8. "Tiny says" / "Omar says" items: the verdict is "Tiny is right." or "Tiny is not right." (never "true/false" as a verdict word, unless the card asks to circle True or False: then say "So circle False.").
9. Learn slides and non-problems (no question for the student): skip them (no entry). A card that is unclear: write your best entry and add a "note".
10. Keep the card's own method when it asks for one ("Use a ruler", "Draw on the dot paper", "Sort into the hoops").

## Shape words (keep them exact and consistent)
- side, straight side, curved side; vertex / vertices (K and G1 may say "corner (vertex)"; from G2 use "vertex"; plural "vertices").
- right angle (a square corner, test with a paper corner or the corner of a card), parallel (always the same distance apart, never meet), perpendicular (meet at a right angle).
- Names: triangle, square, rectangle, circle, pentagon, hexagon, heptagon, octagon, quadrilateral, rhombus, trapezoid (never trapezium), parallelogram, kite, polygon, regular / irregular.
- A square is also a rectangle and a rhombus; a rectangle is a parallelogram. Say this only where the lesson teaches it (G3+ hierarchy lessons), and then get it exactly right.
- A circle has 0 straight sides and 0 vertices.
- Counting sides: "Put a finger on one side. Count each side once: 1, 2, 3, 4, 5." Mark the start so no side is counted twice.
- Naming from sides: 3 triangle, 4 quadrilateral (then square / rectangle / rhombus... from right angles and side lengths), 5 pentagon, 6 hexagon, 8 octagon.
- Orientation does not change the shape: a turned square is still a square.
- Drawing: "Use a ruler." "Join the dots with straight lines." "Check: 4 sides, 4 right angles."
- Sorting: check each shape against the rule, one verdict each, then the So line lists where each one goes.
- K: very short steps, concrete words ("Run your finger along each side."), counts up to 10 only.
- Money: "QR" and "dh" are fine where the card uses them. US spelling: color, center, gray.
- Use "exchange", never swap, regroup or trade (it rarely comes up here).

## When done
Reply with: lessons done, number of entries, and every note you added (one line each: slug q note).
