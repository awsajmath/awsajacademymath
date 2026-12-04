# Plenty in 20 (Mr Barton Maths): question types for the primary levels

These notes come from reading the inline JavaScript on each level's page (fetched 4 Dec 2026). The pages are
`plenty-in-20-{quartz,opal,amber,jade,topaz,ruby}`. The extracted scripts are in `p20/js/*.js`.
This is a catalogue of question types, not a copy of the items. Fixed item lists are described by their pattern rather than reproduced.

## Reader notes

- **Year labels are UK years.** Quartz = Y1, Opal = Y2, Amber = Y3, Jade = Y4, Topaz = Y5, Ruby = Y6.
  Each v3 level's header says it is for pupils *consolidating the previous year*. For example, Quartz is "Year 1
  pupils consolidating Reception", and Topaz is "Year 5 consolidating Year 4". So the content of each level sits about a year
  below its label. Mapping to US K-5 is left to you. Roughly, Quartz is K/G1, Opal G1/G2, Amber G2/G3, Jade G3/G4,
  Topaz G4/G5 and Ruby G5/G6.
- **There are two engines.**
  - Quartz to Topaz run **engine v3** (Dec 2026). It is seeded, so a set code always regenerates the same 20. Each skill has
    several weighted forms. Pictures are SVG drawn from data. Each question has a "Work it out" panel with 2–4 steps, a picture and a number sentence.
  - **Ruby is still v2.13** (the live page matched the saved one byte for byte). It uses `Math.random`, has about one form per skill and **no pictures**.
    Its worked steps are typeset with MathJax/LaTeX (column layouts drawn as LaTeX arrays).
- **Layout.** One question per skill, and slot n is always skill n. Questions appear in skill order, "easiest first", unless the teacher
  picks one of 7 shuffled orders. They are shown as a 4×5 board of cards with an A4 worksheet version.
- **Answers are revealed, not typed.** The answer is shown behind an eye button, with an optional Score Mode tally. So "answer type" below
  means the form the answer is displayed in.
- **Notation.**
  - □ is the answer box, which can sit anywhere in the number sentence.
  - `{3/4}` is a stacked fraction, `{□/8}` is a fraction with a boxed part, and `2{3/4}` is a mixed number.
  - From Topaz, numbers of 5 or more digits get commas (45,302), but 4-digit numbers do not (4625).
- **Not in the primary levels: clocks/time, money/coins, measures, 2D/3D shape properties, angles, statistics.**
  There are no time-format answers. All six levels are pure number, with fractions, decimals, percentages and (in Ruby) ratio.
  There are almost no word problems. The only contexts are "Share … between 2/n. How many each?" and temperature
  rising or falling (Jade and Topaz negatives).
- **Picture kinds the v3 engine can draw:**
  - Quartz: dots (dice pattern or rows of 5), ten frames (counters red/blue, crossed out, or dashed "still to fill"),
    number line (ticks, labels, hop arcs, arrow, circled marks), part-whole model (circles), equal groups, sequence boxes with +step
    arcs, tens frame and ones, arrays, and shapes cut into equal parts (circle, bar, square in 2 or 4).
  - Opal adds base-ten rods and cubes.
  - Amber adds place-value counters chart (H/T/O), column method layout (carries/exchanges), grid method, fraction
    bars and the open number line.
  - Jade adds a decimal place-value chart, hundred square, Roman numeral key and factor rainbow.
  - Topaz adds long multiplication and short division (bus stop).
- **Most pictures are in the working, not the question.** A picture appears **in the question itself** only for these:
  "How many dots?", "What number is the arrow pointing to?" (Quartz to Topaz), and "What fraction is shaded?" (Opal).
  Every other skill is a bare text or number-sentence item, and its picture appears only in the worked steps.
  Below, "Q-pic" means a picture in the question and "Working pic" means a picture in the steps only.

Where a skill lists forms with weights, the weights come from the generator's `R.pick` arrays. "Cross" means
the item crosses a ten or hundred boundary, or needs a carry or exchange.

---

## QUARTZ (Y1; consolidates Reception). Within 10 first, then counting and teen numbers to 20

1. **How many dots?**
   - Form: "How many dots?"
   - Range: 1–10.
   - Answer: number.
   - Picture: Q-pic of dots. 1–6 can show as a dice face (40%); otherwise rows of 5 or a ten frame. Working pic is a ten frame (5 + n).
   - Variation: layout only.
2. **Count on**
   - Form: "Count on {k} from {s}".
   - Range: s 1–15, k 1–3.
   - Answer: number.
   - Picture: Working pic is a number line with +1 hops.
3. **Count back**
   - Form: "Count back {k} from {s}".
   - Range: k 1–3, s up to 20.
   - Answer: number.
   - Picture: Working pic is a number line with −1 hops.
4. **One more**
   - Form: "What is one more than {n}?"
   - Range: n 0–19.
   - Answer: number.
   - Picture: Working pic is a number line.
5. **One less**
   - Form: "What is one less than {n}?"
   - Range: n 1–20.
   - Answer: number.
   - Picture: Working pic is a number line.
6. **Number words to 20**
   - Form: "Write in figures: {word}".
   - Range: 1–20.
   - Answer: number.
   - Picture: Working pic is a ten frame, or a ten plus ones for teens.
   - Variation: words to figures only.
7. **Bigger or smaller**
   - Form: "Which is bigger/smaller: {a} or {b}?"
   - Range: 0–20, with the numbers no more than 12 apart.
   - Answer: one of the two numbers. This is choice-style. It is not <>=.
   - Picture: Working pic is a 0–20 line labelled in fives.
   - Variation: bigger or smaller (50/50).
8. **Number bonds to 5**
   - Forms (one of four):
     - `p + □ = 5`
     - `□ + q = 5`
     - `5 = p + □`
     - `5 − p = □`
   - Range: parts 0–5.
   - Answer: number.
   - Picture: Working pic is a 5-frame with dashed empty spaces.
   - Variation: the box moves between first part, second part and equals-first, plus the subtraction form.
9. **Number bonds within 10**
   - Forms: `p + □ = w` or `□ + q = w`.
   - Range: whole 3–9.
   - Answer: number.
   - Picture: Working pic is a part-whole model, then a ten frame.
10. **Number bonds to 10**
    - Forms: `p + □ = 10`, `□ + q = 10` or `10 = p + □`.
    - Range: parts 0–10.
    - Answer: number.
    - Picture: Working pic is a ten frame with dashed gaps.
11. **Add within 10**
    - Form: `a + b = □`.
    - Range: sum ≤ 10.
    - Answer: number.
    - Picture: Working pic is a ten frame (red + blue), then counting on from the bigger number.
12. **Subtract within 10**
    - Form: `a − b = □`.
    - Range: a 2–10.
    - Answer: number.
    - Picture: Working pic is a ten frame with counters crossed out.
13. **Doubles**
    - Forms: "Double {n}" or `n + n = □`.
    - Range: n 1–10.
    - Answer: number.
    - Picture: Working pic is two equal groups.
    - Variation: word or symbol form.
14. **Halves**
    - Forms: "Half of {2h}" or "Share {2h} between 2. How many each?"
    - Range: h 1–10.
    - Answer: number.
    - Picture: Working pic is one group split into 2.
    - Variation: "half" wording or sharing context.
15. **Count in 2s, 5s and 10s**
    - Form: "Count in {st}s: a, b, □, d". This is a 4-term sequence.
    - Range: 2s up to 34, 5s up to 50, 10s up to 90, all starting on a multiple.
    - Answer: number.
    - Picture: Working pic is sequence boxes with +step arcs.
    - Variation: the gap is in the middle 80% of the time, otherwise at the first or last term.
16. **Order numbers to 20**
    - Form: "Put in order, smallest/biggest first: x, y, z".
    - Range: 0–20, three numbers. 35% of sets include a pair like 4 and 14.
    - Answer: ordered list.
    - Picture: Working pic is a number line.
17. **Teen numbers**
    - Forms (one of five):
      - `10 + o = □`
      - `n = 10 + □`
      - `□ = 10 + o`
      - "In {n}, how many ones?"
      - "…how many tens?"
    - Range: 11–19.
    - Answer: number.
    - Picture: Working pic is a full ten frame plus ones.
18. **Number line to 20**
    - Form: "What number is the arrow pointing to?"
    - Range: the line is 0–10, 10–20 or 0–20, labelled in fives. The arrow never points at a multiple of 5.
    - Answer: number.
    - Picture: Q-pic is the number line with an arrow.
19. **Add and subtract within 20**
    - Forms: `1o + k = □`, `k + 1o = □` or `1o − t = □`.
    - Range: teen ± ones with no crossing of 10 or 20. Sometimes it subtracts all the ones (e.g. 16 − 6).
    - Answer: number.
    - Picture: Working pic is a ten plus ones, with ones added or crossed out.
    - Variation: commuted addition.
20. **Missing numbers**
    - Forms (one of four):
      - `□ − p = q`
      - `w − □ = q`
      - `w = □ + q`
      - `q = w − □`
    - Range: whole 3–10.
    - Answer: number.
    - Picture: Working pic is a part-whole model, then a ten frame.
    - Variation: the box is the whole or a part, with the equals sign on either side.

## OPAL (Y2; consolidates Y1). Facts within 20, then numbers to 100, then Y2 operations, tables and fractions

1. **One more, one less**
   - Form: "What is one more/less than {n}?"
   - Range: 10–99.
   - Answer: number.
   - Picture: Working pic is a number line.
   - Variation: 45% of items are deliberately boundary cases, ending in 9 for "more" or a multiple of 10 for "less".
2. **Number bonds to 20**
   - Forms: `p + □ = 20`, `□ + q = 20`, `20 = p + □` or `20 − p = □`.
   - Range: parts 1–19.
   - Answer: number.
   - Picture: Working pic is two ten frames.
3. **Add within 20**
   - Form: `a + b = □`.
   - Range: a and b are 2–9 and the sum is always more than 10 (bridging).
   - Answer: number.
   - Picture: Working pic shows make-ten in ten frames.
4. **Subtract within 20**
   - Forms: `a − b = □` (75%) or `a − □ = d` (25%, solved by counting up).
   - Range: a 11–18, b 2–9, and the item always bridges 10.
   - Answer: number.
   - Picture: Working pic is ten frames or a number line.
5. **Doubles**
   - Forms: "Double {n}" (60%) or `n + n = □`.
   - Range: n is 2–10, 11–19, or a multiple of 10 up to 50.
   - Answer: number.
   - Picture: Working pic is groups or base ten.
6. **Halves**
   - Forms: "Half of {n} = □", `{1/2} of n = □`, or "Share {n} equally between 2. How many each?"
   - Range: n is 4–20 even, or 20/40/…/100, or tens-and-ones even numbers up to 98, or 30/50/70/90 (odd tens).
   - Answer: number.
   - Picture: Working pic is groups or base ten.
7. **Count in 2s, 3s, 5s and 10s**
   - Form: "Count [back] in {st}s: …, □, …"
   - Range: 2s up to about 36, 3s up to about 30, 5s up to 75. 10s can also start off a multiple (e.g. 7, 17, 27…).
   - Answer: number.
   - Picture: Working pic is sequence boxes.
   - Variation: 25% count backwards (never for 3s). The gap position varies as in Quartz.
8. **Number words to 100**
   - Forms: "Write in figures: {words}" (60%) or "Write {n} in words".
   - Range: teens, tens, and tens-and-ones up to 99.
   - Answer: number or words (hyphenated, e.g. "forty-seven").
   - Picture: Working pic is base ten.
   - Variation: the direction is reversed.
9. **Tens and ones**
   - Forms (one of seven):
     - "In {n}, how many tens?"
     - "…how many ones?"
     - "What is the {t} in {n} worth?"
     - `T0 + o = □`
     - `n = T0 + □`
     - `□ = T0 + o`
     - `n = □ + o`
   - Range: 12–98, with the ones digit never 0 and never equal to the tens digit.
   - Answer: number.
   - Picture: Working pic is base ten.
10. **Compare: <, > or =**
    - Form: "Write <, > or =: {a} □ {b}".
    - Range: 10–99. The item kinds are:
      - reversed digits (e.g. 47 and 74)
      - same tens
      - random
      - one side written as "T0 + o", sometimes equal to the other side
    - Answer: <, > or =.
    - Picture: Working pic is base ten.
11. **Order numbers to 100**
    - Form: "Put in order, smallest/biggest first: three numbers".
    - Range: 10–99. Sets include reversed-digit pairs and same-tens pairs.
    - Answer: ordered list.
    - Picture: Working pic is a number line.
12. **Number line to 100**
    - Form: "What number is the arrow pointing to?"
    - Range: four scales: 0–100 in 10s (labelled 0/50/100), 0–50 in 5s, a decade in 1s, and 0–20 or 20–40 in 2s.
    - Answer: number.
    - Picture: Q-pic is a number line with an arrow. The pupil must work out the step size.
13. **Fractions of shapes**
    - Form: "What fraction is shaded?"
    - Range: 1/2, 1/3, 1/4, 2/4 and 3/4.
    - Answer: fraction. "2/4 or 1/2" is accepted.
    - Picture: Q-pic is a circle, bar or square cut into equal parts. Halves can be split vertically, horizontally or diagonally. For 2/4 on a 2×2 square, the shading may be on the diagonal.
14. **Add and subtract ones**
    - Form: `a ± b = □`.
    - Range: 2-digit ± 1-digit.
    - Answer: number.
    - Picture: Working pic is base ten or a number line.
    - Variation: 50% cross a ten.
15. **Add and subtract tens**
    - Forms (weighted 2:2:1:1:1):
      - `a + T0 = □`
      - `a − T0 = □`
      - "What is 10 more than {a}?"
      - "What is 10 less than {a}?"
      - `□ + T0 = c`
    - Range: 11–89 ± 10–50.
    - Answer: number.
    - Picture: Working pic is base ten.
16. **2, 5 and 10 times tables**
    - Forms: `k × t = □`, `t × k = □`, `□ × t = p` or `p = k × □`.
    - Range: k 1–12.
    - Answer: number.
    - Picture: Working pic is an array with running totals.
    - Variation: commuted, missing factor, or equals-first.
17. **Divide by 2, 5 and 10**
    - Forms: `p ÷ t = □`, "How many {t}s make {p}?" or "Share {p} equally between 2. How many each?"
    - Range: k 2–12.
    - Answer: number.
    - Picture: Working pic is groups or arrays.
18. **Add two 2-digit numbers**
    - Form: `a + b = □`.
    - Range: sum ≤ 99, no multiples of 10.
    - Answer: number.
    - Picture: Working pic is base ten.
    - Variation: 40% need regrouping.
19. **Subtract two 2-digit numbers**
    - Form: `a − b = □`.
    - Range: a 21–99, difference ≥ 10.
    - Answer: number.
    - Picture: Working pic is base ten.
    - Variation: 40% need an exchange.
20. **Fractions of amounts**
    - Forms: `{n/d} of N = □` or "Find {n/d} of N".
    - Range: fractions 1/2, 1/3, 1/4, 2/4 and 3/4. Group size 2–10, so N goes up to 40.
    - Answer: number.
    - Picture: Working pic is equal groups with the counted groups coloured.

## AMBER (Y3; consolidates Y2). Numbers to 1000, bonds to 100 and mental methods, column methods, the 3/4/8 tables, fractions

1. **10 or 100 more or less**
   - Form: "What is {10|100} more/less than {n}?"
   - Range: 3-digit.
   - Answer: number.
   - Picture: Working pic is place-value counters, with one added or crossed out.
   - Variation: 10 (60%) or 100. About 40% of the 10s items cross a hundred, e.g. 394 + 10.
2. **Count in 4s, 8s, 50s and 100s**
   - Form: a 4-term sequence with a gap.
   - Range: 4s up to about 60, 8s up to about 96, 50s up to 850, 100s up to 900.
   - Answer: number.
   - Picture: Working pic is sequence boxes.
   - Variation: 25% count backwards.
3. **Number words to 1000**
   - Forms: "Write in figures: {words}" (60%) or "Write {n} in words".
   - Range: hundreds, hundreds+ones (zero tens), hundreds+tens, hundreds+teens, and full 3-digit numbers.
   - Answer: number or words ("… hundred and …").
   - Picture: Working pic is place-value counters.
   - Variation: kinds with a zero placeholder.
4. **Hundreds, tens and ones**
   - Forms:
     - "What is the value of the {d} in {n}?"
     - `H00 + T0 + o = □`
     - the same parts shuffled (`o + H00 + T0`)
     - `n = H00 + □ + o`
     - `n = □ + T0 + o`
     - the non-standard partition `n = (H−1)00 + □ + o`, whose answer is e.g. 130
   - Range: 3-digit with distinct digits.
   - Answer: number.
   - Picture: Working pic is place-value counters.
5. **Compare: <, > or =**
   - Form: "Write <, > or =: {a} □ {b}".
   - Range: 3-digit. The item kinds are:
     - swapped digits
     - same hundreds
     - same hundreds and tens
     - one side as an expanded sum, possibly equal
     - random
   - Answer: <, > or =.
   - Picture: Working pic is a two-row place-value chart.
6. **Order numbers to 1000**
   - Form: "Put in order…" with three numbers.
   - Range: 3-digit. Sets include permutations of the same three digits and same-hundreds sets.
   - Answer: list.
   - Picture: Working pic is a number line.
7. **Number line to 1000**
   - Form: "What number is the arrow pointing to?"
   - Range: four scales: 0–1000 in 100s, a century in 10s, 0–500 in 50s, and a 50-span in 5s.
   - Answer: number.
   - Picture: Q-pic is a number line with an arrow.
8. **Number bonds to 100**
   - Forms: `s + □ = 100`, `□ + s = 100`, `100 − s = □` or `100 = s + □`.
   - Range: s is a multiple of 10, a multiple of 5, or any 2-digit number (the most common).
   - Answer: number.
   - Picture: Working pic is an open number line counting up to the next ten, then to 100.
9. **Add and subtract 1s, 10s and 100s**
   - Form: `n ± amt = □`.
   - Range: 3-digit ± (1–9 ones, tens, or hundreds).
   - Answer: number.
   - Picture: Working pic is place-value counters or a number line.
   - Variation: 40% cross a boundary (not for hundreds).
10. **Add and subtract 2-digit numbers**
    - Form: `a ± b = □`.
    - Range: 2-digit numbers.
    - Answer: number.
    - Picture: Working pic is an open number line (add the tens, then the ones).
    - Variation: 60% cross.
11. **3 times table**
    - Forms (weighted 2:1:1:1): `k × 3 = □`, `3 × k = □`, `□ × 3 = p` or `3 × □ = p`.
    - Range: k 2–12.
    - Answer: number.
    - Picture: Working pic is an array.
12. **4 and 8 times tables**
    - Forms: `k × t = □`, `t × k = □` or `□ × t = p`.
    - Range: k 2–12.
    - Answer: number.
    - Picture: Working pic is an array. The steps double and double again, or halve.
13. **Divide by 3, 4 and 8**
    - Forms:
      - `p ÷ t = □` (50%)
      - "How many {t}s make {p}?"
      - "Share {p} equally between {t}. How many each?" (not for 8)
      - `p ÷ □ = k`
    - Range: k 2–12.
    - Answer: number.
    - Picture: Working pic is arrays or groups.
14. **Column addition**
    - Form: `a + b = □`.
    - Range: 3-digit + 3-digit (65%) or + 2-digit, total ≤ 999.
    - Answer: number.
    - Picture: Working pic is the column layout with carries.
    - Variation: carry pattern is none, ones only, tens only, or both.
15. **Column subtraction**
    - Form: `a − b = □`.
    - Range: 3-digit − 3-digit or 2-digit.
    - Answer: number.
    - Picture: Working pic is the column layout with exchanges.
    - Variation: exchange pattern is none, from tens, from hundreds, both, or across a zero tens digit.
16. **2-digit × 1-digit**
    - Forms: `a × t = □` (70%) or `t × a = □`.
    - Range: t is 2, 3, 4, 5 or 8, and a is 12–49 depending on t.
    - Answer: number.
    - Picture: Working pic is the grid method.
17. **2-digit ÷ 1-digit**
    - Form: `n ÷ t = □`.
    - Range: t 2–5, quotient 11–49, no remainders.
    - Answer: number.
    - Picture: Working pic is a partitioned part-whole model.
18. **Fractions of amounts**
    - Forms: `{n/d} of N = □` or "Find {n/d} of N".
    - Range: d is 2, 3, 4, 5, 8 or 10. Unit fractions half the time, otherwise non-unit fractions. N goes up to about 120.
    - Answer: number.
    - Picture: Working pic is fraction bars with values.
19. **Equivalent fractions**
    - Forms: `{n/d} = {□/D}` (main form), `{N/D} = {□/d}`, `{n/d} = {N/□}` or `{□/d} = {N/D}`.
    - Range: denominators up to 10, from fixed families (halves, thirds, quarters, fifths).
    - Answer: number (the missing numerator or denominator).
    - Picture: Working pic is two fraction bars.
20. **Add and subtract fractions**
    - Forms: `{a/d} + {b/d} = □`, `{a/d} − {b/d} = □` or `1 − {b/d} = □`.
    - Range: d is 3, 4, 5, 6, 8 or 10, same denominator, within one whole.
    - Answer: fraction. "{d/d} or 1" is accepted.
    - Picture: Working pic is a fraction bar.

## JADE (Y4; consolidates Y3). To 10 000, Roman numerals, rounding, negatives, tables to 12×12, column methods, fractions and decimals

1. **1000, 100 or 10 more or less**
   - Form: "What is {amt} more/less than {n}?"
   - Range: 4-digit. amt is 1000 (3/7), 100 or 10.
   - Answer: number.
   - Picture: Working pic is a place-value chart.
   - Variation: 40% of the 10s and 100s items cross a boundary.
2. **Count in 6s, 7s, 9s, 25s and 1000s**
   - Form: a 4-term gap sequence.
   - Range: multiples of the step, up to about 100 for 6/7/9, 475 for 25s and 9000 for 1000s.
   - Answer: number.
   - Picture: Working pic is sequence boxes.
   - Variation: 25% count backwards.
3. **Thousands, hundreds, tens and ones**
   - Forms:
     - "What is the value of the {d} in {n}?"
     - expanded sum (`□` = total)
     - shuffled sum
     - `n = … + □ + …`
     - "Write in figures: {words}" with zero digits
     - non-standard partition `(Th−1)000 + □ + …`
   - Range: 4-digit, distinct digits.
   - Answer: number.
   - Picture: Working pic is a Th/H/T/O chart.
4. **Compare and order to 10 000**
   - Forms (50/50):
     - "Write <, > or =: {a} □ {b}". Kinds: swapped digits, same thousands, same hundreds, one side expanded.
     - "Put in order…" with 3 or 4 numbers.
   - Range: 4-digit.
   - Answer: a sign or an ordered list.
   - Picture: Working pic is a place-value chart.
5. **Roman numerals to 100**
   - Forms: "Write {n} in Roman numerals" or "What number is {XLIV}?"
   - Range: 1–100, weighted towards numbers containing 4 or 9 (subtractive forms) and to whole tens.
   - Answer: numeral string or number.
   - Picture: Working pic is the I/V/X/L/C key.
   - Variation: the direction is reversed.
6. **Round to 10, 100 or 1000**
   - Form: "Round {n} to the nearest {10|100|1000}".
   - Range: 4-digit (some 3-digit for rounding to 10). 15% are exact halfway cases.
   - Answer: number.
   - Picture: Working pic is a number line between the two multiples.
7. **Negative numbers**
   - Forms:
     - "What number is the arrow pointing to?" on a −10…10 line. This is the Q-pic case.
     - "It is {t}°C. The temperature rises/falls by {k} degrees. What is the temperature now?"
     - "What is {k} less than {s}?"
     - "Count back in {by}s: …, □, …" crossing 0
   - Range: about −12 to 9.
   - Answer: a signed number.
   - Picture: number line.
8. **6 and 12 times tables**
   - Forms (shared template): `k × t = □`, `t × k = □`, `□ × t = p`, `t × □ = p` or `p ÷ t = □`. Division is weighted 2/7.
   - Range: k 2–12.
   - Answer: number.
   - Picture: Working pic is an array (derived from 3s/6s doubled).
9. **7 times table**
   - Forms: the same template as skill 8.
   - Picture: Working pic is an array cut at 5 + 2 columns.
10. **9 and 11 times tables**
    - Forms: the same template as skill 8.
    - Picture: Working pic is an array (10 − 1 for nines).
11. **Multiply and divide mentally**
    - Forms:
      - `T0 × b = □` (sometimes ×100 multiples)
      - `prod ÷ b = □`
      - three factors `a × b × c = □`, with a 2×5 or 4×5 pair to spot
      - facts with 0 and 1: `v × 0`, `0 × v`, `1 × v`, `v ÷ 1`, `v ÷ v`
    - Range: facts 2–9 scaled by 10 or 100.
    - Answer: number.
    - Picture: Working pic is a place-value chart.
12. **Factor pairs**
    - Forms: "Write all the factor pairs of {n}", "How many factor pairs does {n} have?" or "Which of these is not a factor of {n}: …?"
    - Range: n from a fixed list of composites 12–72.
    - Answer: list of pairs ("1 × 24, 2 × 12, …"), a number, or a choice.
    - Picture: Working pic is a factor rainbow.
13. **Column addition**
    - Form: `a + b = □`.
    - Range: 4-digit + 4-digit or 3-digit, sum ≤ 9999.
    - Answer: number.
    - Picture: Working pic is the column layout.
    - Variation: 0–3 carries.
14. **Column subtraction**
    - Form: `a − b = □`.
    - Range: 4-digit − 4-digit or 3-digit.
    - Answer: number.
    - Picture: Working pic is the column layout.
    - Variation: 0, 1 or 2 exchanges, or exchanging across zeros.
15. **Short multiplication**
    - Forms: `a × b = □` (80%) or `b × a = □`.
    - Range: 2-digit or (65%) 3-digit × 3–9.
    - Answer: number.
    - Picture: Working pic is the column layout with carries.
16. **Fractions of amounts**
    - Forms: `{n/d} of N = □`, "Find {n/d} of N", or the reverse `{1/d} of □ = g` (20%: find the whole).
    - Range: d is 3–10 or 12. Group size 2–12. Fractions are in simplest form.
    - Answer: number.
    - Picture: Working pic is fraction bars.
17. **Equivalent fractions**
    - Forms:
      - missing numerator or denominator (four box positions, as in Amber)
      - tenths ↔ hundredths (`{n/10} = {□/100}`)
      - a family chain `a/b = □/… = …/□`
    - Range: denominators ≤ 12.
    - Answer: number.
    - Picture: Working pic is fraction bars.
18. **Add and subtract fractions**
    - Forms: `{a/d} + {b/d} = □`, which can now exceed 1; `{a/d} − {b/d} = □`, which can start above 1; or `1 − {b/d} = □`.
    - Range: d 3–12, same denominator.
    - Answer: fraction (improper allowed; "or 1" when the result is a whole).
    - Picture: Working pic is fraction bars.
19. **Tenths and hundredths**
    - Forms:
      - "Write {t/10} as a decimal"
      - "Write {w} and {t/10} as a decimal"
      - "Write 0.t as a fraction"
      - the same with hundredths
      - "Write {1/4 | 1/2 | 3/4} as a decimal"
      - "Write < or >: {x.x} □ {y.y}" (1 or 2 dp)
      - "Round {x.y} to the nearest whole number"
    - Answer: decimal, fraction, sign or number.
    - Picture: Working pic is a hundred square or a decimal place-value chart.
20. **Divide by 10 and 100**
    - Forms: `n ÷ {10|100} = □` (80%) or `□ ÷ {10|100} = r`.
    - Range: n 1–99 (not multiples of 10).
    - Answer: a decimal (e.g. 0.07).
    - Picture: Working pic is a decimal place-value chart with the digits shifting.

## TOPAZ (Y5; consolidates Y4). To 1 000 000, five-digit column methods, factors and primes, ×÷ by 10/100/1000, long multiplication, short division, fractions, decimals, percentages

The header promises "Nothing needs simplifying": items are chosen so that answers are already in simplest form.

1. **Place value to 1 000 000**
   - Forms:
     - "What is the value of the {d} in {n}?"
     - "Write in figures: {words}" (with zeros)
     - expanded sum `= □` (sometimes shuffled)
     - one part missing
     - "Write < or >: a □ b"
   - Range: 5- or 6-digit. Compare kinds: swapped adjacent digits, same leading digits, or 5-digit vs 6-digit.
   - Answer: number or sign.
   - Picture: Working pic is a place-value chart.
2. **10 to 100 000 more or less**
   - Forms: "What is {amt} more/less than {n}?" or (30%) "Count [back] in {1000|10,000|100,000}s: …, □, …"
   - Range: 5- or 6-digit.
   - Answer: number.
   - Picture: Working pic is a place-value chart or sequence boxes.
   - Variation: 35% cross a boundary.
3. **Round to 10, 100, 1000, 10 000 or 100 000**
   - Form: "Round {n} to the nearest {to}".
   - Range: 5- or 6-digit. 15% are halfway cases.
   - Answer: number.
   - Picture: Working pic is a number line.
4. **Roman numerals to 1000**
   - Forms: "Write {n} in Roman numerals", "What number is {CDXLIV}?", "Write the year {n} in Roman numerals" or "What year is {MCMXC}?"
   - Range: 101–999, plus the years 1000–2030.
   - Answer: numeral string or number.
   - Picture: Working pic is the Roman key.
5. **Negative numbers**
   - Forms:
     - arrow on a number line in 2s (Q-pic)
     - temperature rise or fall
     - "What is {k} more/less than {s}?" where s may be negative
     - "Count on/back in {2,3,4,5,10,25}s" through 0
   - Range: about −60 to 60.
   - Answer: signed number.
6. **Add and subtract mentally**
   - Form: `a ± b = □`.
   - Range and kinds:
     - one digit changes (45,600 + 3000)
     - crossing a thousand (8400 + 700)
     - near a round number (3456 + 1999, compensation)
     - multiples of 1000 built on a 2-digit fact (x000 ± y000)
   - Answer: number.
   - Picture: Working pic is an open number line.
7. **Column addition**
   - Form: `a + b = □`.
   - Range: 5-digit + 5-digit or 4-digit.
   - Answer: number.
   - Picture: Working pic is the column layout.
   - Variation: 1–4 carries.
8. **Column subtraction**
   - Form: `a − b = □`.
   - Range: 5-digit − 5-digit or 4-digit.
   - Answer: number.
   - Picture: Working pic is the column layout.
   - Variation: 1, 2–3, or across-zero exchanges.
9. **Factors, multiples and primes**
   - Forms:
     - "List all the factors of {n}" (n has 6–8 factors)
     - "List the common factors of {a} and {b}"
     - "Is {n} a prime number?" (Yes/No)
     - "Which of these is a prime number: a, b, c or d?"
     - "List the prime numbers less than 20 / between {x} and {y}"
     - "Which of these is a multiple of {t}: …?"
   - Range: up to 100.
   - Answer: list, Yes/No, or choice.
10. **Square and cube numbers**
    - Forms:
      - `n² = □` (2–12)
      - `n³ = □` (2–5 or 10)
      - "What number squared/cubed is {v}?"
      - "Which of these is a square/cube number: …?"
      - `a² + b² = □` or `a² + b³ = □`
    - Answer: number or choice.
    - Picture: Working pic is a square array.
11. **Multiply and divide by 10, 100 and 1000**
    - Forms: `v × {10|100|1000} = □`, `v ÷ … = □`, or (20%) the missing start `□ × 100 = r`.
    - Range: whole numbers and decimals up to 3 dp, with answers mostly decimals.
    - Answer: number or decimal.
    - Picture: Working pic is a decimal place-value chart with the digits shifting.
12. **Short multiplication**
    - Form: `a × b = □`.
    - Range: 3- or 4-digit (60%) × 3–9.
    - Answer: number.
    - Picture: Working pic is the column layout.
13. **Short division**
    - Form: `n ÷ d = □`.
    - Range: 3- or 4-digit ÷ 3–9.
    - Answer: a number, or "q r r" when there is a remainder (40%).
    - Picture: Working pic is the bus stop.
14. **Long multiplication**
    - Form: `a × b = □`.
    - Range: 2-digit × 2-digit (13–98 × 12–89, no multiples of 10).
    - Answer: number.
    - Picture: Working pic is the long-multiplication layout.
15. **Mixed numbers and improper fractions**
    - Forms: "Write {n/d} as a mixed number" or "Write {w r/d} as an improper fraction".
    - Range: d 2–12, whole part 1–4.
    - Answer: mixed number or fraction.
    - Picture: Working pic is fraction bars.
16. **Equivalent fractions; compare fractions**
    - Forms:
      - missing numerator or denominator, sometimes to /100
      - "Write <, > or =: {a/b} □ {c/d}" with related denominators
      - "Put in order…" with three fractions over factors of 6, 8, 10 or 12
    - Answer: number, sign or list.
    - Picture: Working pic is fraction bars.
17. **Add and subtract fractions**
    - Form: `{a/b} ± {c/d} = □`.
    - Range: related denominators (one is a multiple of the other, e.g. 3 and 12).
    - Answer: fraction. An improper result is shown as "{9/4} = 2{1/4}" and a whole as "= 1".
    - Picture: Working pic is fraction bars.
18. **Multiply fractions by whole numbers**
    - Forms: `{n/d} × k = □`, `k × {n/d} = □`, or a mixed number × k (k 2–5).
    - Range: d 3–12, k 2–9.
    - Answer: fraction, with improper results also shown as a mixed or whole number.
    - Picture: Working pic is fraction bars.
19. **Decimals to three places**
    - Forms:
      - "Write {n/10|100|1000} as a decimal"
      - "Write {x} as a fraction"
      - "In {d.ddd}, which digit is in the {tenths|hundredths|thousandths} place?"
      - "Write < or >" for 1–3 dp
      - "Put in order…" with three decimals of different lengths
      - "Round {x.xx} to one decimal place / nearest whole"
      - complements to 1 `0.xx + □ = 1`
    - Answer: decimal, fraction, digit, sign or list.
    - Picture: Working pic is a decimal place-value chart or hundred square.
20. **Percentages, fractions and decimals**
    - Forms:
      - "Write {p}% as a decimal"
      - "Write {p}% as a fraction" (p coprime to 10, so the answer is over 100)
      - "Write {0.pp} as a percentage"
      - "Write {n/d} as a percentage" (d is 2, 4, 5, 10, 20, 25 or 50)
      - "{p}% of a hundred square is shaded. What percentage is not shaded?"
    - Answer: decimal, fraction or percentage.
    - Picture: Working pic is a hundred square.

## RUBY (Y6). Older engine v2.13: one form per skill (except place value), no pictures, LaTeX working

Ruby does **not** follow the v3 "place value first, easiest first" order. It opens with the four written methods.

1. **Written addition**
   - Form: `a + b = □`.
   - Range: 4-digit (1234–6789) + 4-digit (1123–4567).
   - Answer: number.
   - Working: column layout with carries.
2. **Written subtraction**
   - Form: `a − b = □`.
   - Range: 4-digit, always needing at least one exchange.
   - Answer: number.
3. **Written multiplication**
   - Form: `a × b = □`.
   - Range: 3-digit (123–456) × 12–15 (long multiplication).
   - Answer: number.
4. **Written division**
   - Form: `n ÷ d = □`.
   - Range: 3-digit ÷ 3, 4 or 5, no remainder (bus stop).
   - Answer: number.
5. **Place value**
   - Forms: "What is the value of the {d} in {n}?" or "In {n}, which digit is in the {place} place?"
   - Range: 6-digit, distinct digits.
   - Answer: number or digit.
6. **Rounding**
   - Form: "Round {n} to the nearest {1000|10,000|100,000}".
   - Range: 6-digit.
   - Answer: number.
7. **Multiply fractions**
   - Form: `{a/b} × {c/d} = □`.
   - Range: proper fractions with denominators 2–8.
   - Answer: fraction, shown unsimplified = simplified when it reduces.
8. **Divide fractions by integers**
   - Form: `{a/b} ÷ k = □`.
   - Range: b 2–8, k 2–6.
   - Answer: fraction (simplified where possible).
9. **Add and subtract mixed numbers**
   - Form: `w{a/b} ± w{c/d} = □`.
   - Range: related denominators (2/4, 2/6, 3/6, 3/9, 4/8, 2/8), whole parts 1–4.
   - Answer: improper = mixed (e.g. "9/4 = 2 1/4") or a whole number.
10. **Percentage of amounts**
    - Form: "Find {p}% of {N}".
    - Range: p from 5–90 in friendly steps. N is chosen so the answer is whole.
    - Answer: number.
11. **One number as a percentage of another**
    - Form: "{part} is what % of {whole}?"
    - Range: whole 40–200 (a multiple of 10), with a friendly percentage.
    - Answer: percentage.
12. **Adding negative numbers**
    - Form: `a + (−b) = □` or `(−a) + (−b) = □`.
    - Range: values within ±10.
    - Answer: signed number.
13. **Simplify ratios**
    - Form: "Simplify a:b".
    - Range: both terms are multiples of a common factor 2–6, up to 36.
    - Answer: ratio.
14. **Share in a ratio**
    - Form: "Share {T} in the ratio a:b".
    - Range: a and b 2–5 (simplified), T = (a+b) × 3–10.
    - Answer: "x and y".
15. **Subtracting negative numbers**
    - Form: `a − (−b) = □` or `(−a) − (−b) = □`.
    - Range: within ±10.
    - Answer: signed number.
16. **Order FDP**
    - Form: "Order smallest to largest / largest to smallest: {fraction}, {decimal}, {percent}".
    - Range: a fixed bank of about 20 near-value triples, each mixing one fraction, one 1-dp decimal and one percentage.
    - Answer: list.
17. **Order of operations**
    - Forms: `(a+b)×c`, `a×(b−c)`, `(a+b)×c−d` or `a+b×(c+d)`.
    - Range: single digits up to about 15.
    - Answer: number.
18. **HCF**
    - Form: "Find the HCF of a and b".
    - Range: HCF 2–12 × 2–8.
    - Answer: number.
19. **LCM**
    - Form: "Find the LCM of a and b".
    - Range: 3–12.
    - Answer: number.
20. **Write in figures**
    - Form: "Write in figures: {words}".
    - Range: 6-digit with exactly two zeros.
    - Answer: number with commas.

---

## Patterns across levels

**Recurring question forms**

1. **Missing-number sentence.** "□ moves" is the core device. The same fact is asked as `a + □ = c`, `□ + b = c`, `c = a + □`,
   `c − a = □`, and for times tables `□ × t = p`, `t × □ = p` and `p ÷ t = □`. The equals sign is deliberately put first in about one form in four.
2. **"What is {k} more/less than {n}?"** The step size scales with the level: 1, then 1 and 10, then 10 and 100, then 10, 100 and 1000, then up to 100 000.
   Each level forces about 40% boundary crossings (e.g. 394 + 10, 4096 − 100).
3. **Gap sequence.** "Count [back] in {step}s: a, b, □, d". The gap is mostly in the middle, about 25% count backwards from Opal on,
   and from Jade on sequences pass through 0 into negatives. The steps follow the times tables being learned that year.
4. **Words ↔ figures.** "Write in figures: …" and "Write {n} in words" each run 60/40. Number sizes are chosen to force
   zero placeholders.
5. **Place-value probes.**
   - "How many tens?"
   - "What is the {d} in {n} worth?"
   - expanded sum to total
   - total to one missing part
   - a shuffled expanded sum
   - the non-standard partition (`n = (H−1)00 + □ + o`)
   - Digits are always distinct, so "the 4 in …" is unambiguous.
6. **Compare.**
   - Quartz asks for a choice ("Which is bigger…?").
   - From Opal on it is always "Write <, > or =: a □ b".
   - The item kinds are reversed or swapped digits, same leading digits, and one side as an expanded sum, which is where "=" appears.
   - The same pattern carries on to decimals and fractions.
7. **Order three (or four) numbers**, smallest or biggest first. Sets are seeded with digit permutations and same-leading-digit pairs.
8. **Arrow on a number line.** This is the main picture item (Q-pic) at every v3 level. The pupil must infer the scale, which runs
   1s → 2s/5s/10s → 5s/10s/50s/100s → negatives. The arrow never lands on a labelled tick.
9. **Times-table fact in five forms**, including division. From Amber a related **division** skill follows each tables skill,
   including the "How many {t}s make {p}?" and "Share … equally between …" wordings.
10. **Fraction of an amount.** `{n/d} of N = □` and "Find {n/d} of N". From Jade the reverse (find the whole) is added.
11. **Equivalent fractions with a box in one of four positions.** Opal to Topaz progress from shapes, to amounts, to add/subtract
    with the same denominator, to related denominators. Ruby adds multiplying and dividing.
12. **Column methods.** The variation is the carry/exchange pattern, not the wording. The generator explicitly picks no carry, one
    carry, two carries, or exchanging across a zero.
13. **Conversions** ("Write {x} as a decimal / fraction / percentage / mixed number / Roman numeral"), always in both directions.

**The order of the 20 (v3 levels)**

Each v3 level follows the same template:
1. Number sense and place value at the new size: more/less, counting in steps, words, place value, compare, order, number line
   (Jade and Topaz add Roman numerals, rounding and negatives here).
2. Facts and mental addition/subtraction: bonds, add/subtract ones, tens and hundreds.
3. Multiplication tables and division.
4. Written methods: column add/subtract, then short/grid multiplication, then division.
5. Fractions, then decimals and percentages last.

Quartz is the exception: it runs counting, bonds within 5 and 10, add/subtract, doubles/halves, then teen numbers.
Ruby (old engine) runs written methods, place value, fractions, percentages, negatives, ratio, FDP order, BIDMAS, HCF/LCM, then words.

**How difficulty steps up**

- **Within a level**, the generator weights do the work. For example, easy forms such as `k × t = □` are listed twice in the pick array,
  harder forms (missing factor, equals-first, non-standard partition) once. About 40% of items force a crossing or exchange, about 25% count backwards,
  and about 15% of rounding items are exact halfway cases.
- **Across levels**, the same skill reappears with:
  1. a bigger number size (20 → 100 → 1000 → 10 000 → 1 000 000)
  2. a new step or table set (2/5/10 → 3/4/8 → 6/7/9/11/12)
  3. a removed scaffold (ten frame → base ten → place-value counters → place-value chart → no picture; arrow lines move to coarser scales)
  4. a reverse form (find the whole; missing start in ×10)
  5. a widened domain (whole numbers → negatives; fractions within 1 → improper → mixed; tenths → hundredths → thousandths → percentages)
- Ruby's simplification requirement is new. Topaz deliberately avoids anything that needs simplifying.

**Design notes for writing your own items in the same spirit**

- Give one tight skill per slot, generated rather than fixed.
- Write 3–7 forms per skill that move the unknown around the number sentence.
- Bake in roughly 40% boundary or "trap" cases (crossings, zero placeholders, swapped digits).
- Use pictures mainly in the worked explanation. Reserve them in the question for skills where reading the picture *is* the skill:
  subitising, number-line scales and shaded fractions.
- If you need time, money, measures or geometry for K–5, nothing here models them. You would design those types yourself.
