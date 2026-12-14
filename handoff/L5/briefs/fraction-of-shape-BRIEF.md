# L5 Write it drafting brief: fraction-of-shape (fractions of a shape)

You write the "Write it" Steps text for fraction problems (mostly fractions of a shape) on the Awsaj Academy K-5 math site.
Students are ELL and SPED, so keep every line short, plain and mathematically correct.

## Input and output
- Your lessons: the line of /home/claude/work/l5/fraction-of-shape/batches.txt that starts with your batch label (for example "B3 "). The slugs follow the label, separated by spaces.
- Input per lesson: /home/claude/work/l5/fraction-of-shape/in/<slug>.json, a list of problems:
  q (problem id), part, mode, problem (card text as shown), answer (the answer key), guide (teacher guide note),
  make_it / see_it (the L6 Make it and See it steps that run before yours; may be empty).
- Output per lesson: /home/claude/work/l5/fraction-of-shape/out/<slug>.json =
  { "<q>": { "goal": "...", "steps": ["...", ...], "why": "...", "say": ["...", ...], "answer": "...", "note": "optional" } }
  Keys are the bare problem id ("warm-0"), never "slug|q". JSON with indent 1, UTF-8, no em dashes.
- Write only your own out files. Do not edit any other file. Do not post messages anywhere.
- After writing each file, read it back and check it parses as JSON.

## Format rules (Tim's standing rules and Ana's decisions)
1. Math correct. The final answer is the CARD's answer key. If the card text, the key and the guide disagree, follow the key when it is right, and add a "note" saying what disagrees. If the key itself is wrong, write the correct answer and add a "note".
2. goal: "We find: ..." or "We decide: ..." in the problem's own words. Never contains the answer.
3. steps: 2 to 6 short steps, one action each. Plain US English, grade vocabulary, about 12 words a step at most, no rhymes or jingles. Use the problem's own shapes and numbers. No answer before the step that finds it.
4. The last step starts with "So" and gives every answer in words ("So 3/4 is shaded." / "So the circle is split into fourths."). Several answers (True/False lists, several shapes, choices): one check and one verdict per item, then one So line listing each answer next to its item (Q1). Q3 rule for sharing stories: division follows the story words ("12 shared into 3 equal groups is 12 ÷ 3")..
5. why: one short line saying why THIS answer is right ("3 of the 4 equal parts are shaded, so it is 3/4."). Never generic, never "point to the picture".
6. say: the Class echo for the Know it step: 2 to 4 short chunks, 7 words each at most, plain, no rhymes. Start from the guide's "Students say" or class echo where it fits; fix it where it breaks the rule.
7. answer: one answer sentence in words.
8. "Tiny says" / "Omar says" items: the verdict is "Tiny is right." or "Tiny is not right." (never "true/false" as a verdict word, unless the card asks to circle True or False: then say "So circle False.").
9. Learn slides and non-problems (no question for the student): skip them (no entry). A card that is unclear: write your best entry and add a "note".
10. Keep the card's own method when it asks for one ("Use a ruler", "Draw on the dot paper", "Sort into the hoops").

## Fraction words (keep them exact and consistent)
- Equal parts first: a fraction needs equal parts (same size). Unequal parts are not halves, thirds or fourths, even if there are 2, 3 or 4 of them.
- K and G1: say "one half", "one fourth (quarter)", "three fourths"; write the symbol (1/2, 1/4) only where the card shows it. K counts to 4 here.
- From G2: write fractions as 1/4, 3/8 in the text. G2 says "top number" and "bottom number" alongside numerator and denominator where the lesson uses them ("the denominator (bottom number) is the number of equal parts"). G3+ use numerator and denominator.
- Denominator = how many equal parts in the whole. Numerator = how many of those parts we count (shaded, colored, eaten).
- Names: halves (2), thirds (3), fourths (4), fifths, sixths, sevenths, eighths, ninths, tenths, twelfths. Use "fourths", and add "(quarters)" once where the card says quarter.
- 1 whole: all the equal parts. 2/2, 3/3, 4/4 = 1 whole. "Shade more to make 1 whole": count the parts not shaded.
- Unit fraction: numerator 1. Non-unit fraction: numerator more than 1. Only use these words where the lesson teaches them.
- Halves of a shape can look different (a square cut corner to corner or down the middle): both are halves if the 2 parts are equal.
- Equal area (G3): count the squares in each part; the same number of squares means equal parts, even when the parts look different.
- Fraction of a quantity or set (k/g1 "half of 8", "1/4 of 12"): share into equal groups, one group per part; division follows the story words ("8 shared into 2 equal groups"). Count all the objects first.
- Comparing (when it comes up): with the same whole, more equal parts means smaller parts. Same denominator: compare the numerators. Same numerator: the smaller denominator is the bigger fraction. Say "greater than" / "less than", and use < > only where the card does.
- Number lines (when it comes up): split 0 to 1 into equal intervals; the denominator is the number of intervals; count the jumps from 0.
- Shading steps: "Count the equal parts: 4." "Shade 3 of them." "Count the shaded parts: 3." Name the shape the card uses (pizza, chocolate bar, square).
- K: very short steps, concrete words ("Fold it so the edges match."). US spelling: color, center, gray.
- Use "exchange", never swap, regroup or trade (it rarely comes up here).
- Shape problems (g2-right-angles only): a right angle is a square corner; test it with a paper corner. A rectangle and a square have 4 right angles; say vertex for corner from G2.

## When done
Reply with: lessons done, number of entries, and every note you added (one line each: slug q note).
