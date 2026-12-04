# Grade 1 warm-up review (20 lessons)

## How the Grade 1 strands were applied
- Strands used: Number (place value, counting, compare), Add or Subtract (one only per lesson), Length, Time, Money, Data, Shapes. As the brief says, MD is split into Length, Time and Data. Money is its own strand.
- "Earlier" means G1 weeks before the lesson, or Kindergarten. The K pacing covers measuring length with cubes (W22), days of the week, months and o'clock (W37 to W38), US coins (W36 to W37), sort and count into groups (W21), and 2D shape sides and vertices (W28). That makes all of these allowed review for G1 W05 to W14.
- NBT lessons (W05 to W12) dropped every Number/place-value row. Lessons whose CCSS also has OA, or that build on single-digit facts (bonds to 10, making 10, adding or subtracting the ones), also dropped the Add/Subtract row. Their warm-ups are now Length, Shapes and two of Time, Money and Data, rotated across each week.
- Geometry lessons (W12 to W14) dropped every Shape row and kept Number, one of Add or Subtract, Length, and Time or Money.
- Every lesson's `warm_domains`, its guide line "Warm-up ... Rotate: ..." and the slide text now match the rows. "Measure" is renamed "Length" everywhere.
- New Time and Money word answers use the existing `choices()` circle-one pattern. Data rows are "Class vote" counts with ✓ and ✗ and a small answer box. No new big pictures were added. Every new row is text only, or uses the same `two_lines` and `pencil_cubes` pictures (about 80 px) where it replaces a shape picture of the same size.

## Lesson by lesson

**W05 Recognise tens and ones (lessons.py, G1 block): FIXED.** Number, Add, Measure, Shapes became Time, Add, Length, Shapes.
- Number replaced by Time: counting dots and "15, 16, 17" are counting/NBT, the lesson's own domain, and are babyish for G1. Now: day after Sunday, and "Yesterday was Tuesday" reasoning.
- Add re-done: 2 + 1 and 5 + 3 were too easy, and the ★★ was not clearly harder. Now 6 + 3 and 8 + 5 (making 10, W02).
- Length and Shapes kept.

**W09 Count on to 120: FIXED.** Number, Add, Measure, Shapes became Money, Add, Length, Shapes.
- Number replaced by Money: "45, 46, 47" and "78, 79" are today's skill (counting on).
- Add ★★: 36 + 4 is a later skill (Add to the next 10, later in W09, NBT). Now 9 + 5. The ★ 8 + 2 is kept.
- Shapes ★★: "A cube has 6 faces" is a later skill (W14). Now "A pentagon has 5 corners".
- tier2 changed to "Allow cubes and a ten frame." The hundred square is no longer needed.

**W09 Bonds to 100 (tens): FIXED.** Number, Add, Measure, Shapes became Time, Data, Length, Shapes.
- Number replaced: "6 tens = 60" and "47 = tens/ones" are NBT and the base of this lesson.
- Add replaced: the lesson's CCSS includes OA (K.OA.A.4 bonds), so the OA row was dropped.
- tier2 now says "Allow cubes to check the length." It no longer mentions base 10.

**W09 Add to the next 10: FIXED.** Number, Add, Measure, Shapes became Money, Time, Length, Shapes.
- Number replaced: reading a base-10 picture and "10 more" are NBT.
- Add replaced: 30 + 70 and 60 + ___ = 100 are bonds to 100 (NBT, OA), which this lesson directly builds on.
- tier2 updated as above.

**W09 Add across a 10: FIXED.** Number, Add, Measure, Shapes became Money, Data, Length, Shapes.
- Number replaced: tens and ones, and "10 less", are NBT.
- Add replaced: 46 + ___ = 50 and ___ + 83 = 90 are exactly "add to the next 10", the step this lesson is built on.
- tier2 updated as above.

**W10 Subtract from a 10: FIXED.** Number, Add, Measure, Shapes became Time, Money, Length, Shapes.
- Number replaced: base-10 reading and tens/ones are NBT (2.NBT.B.5 is in the lesson's CCSS).
- Add replaced: the lesson's CCSS is 1.OA.C.6, so the OA domain was dropped.

**W10 Subtract a 1-digit from a 2-digit (across a 10): FIXED.** Number, Add, Measure, Shapes became Time, Data, Length, Shapes.
- Number and Add replaced, for the same reasons as Subtract from a 10.
- Shapes ★★: "triangle has 3 sides" was not clearly harder than its ★. Now "A pentagon has 5 sides".

**W10 10 more, 10 less: FIXED.** Number, Add, Measure, Shapes became Money, Subtract, Length, Shapes.
- Number replaced: base-10 reading and "1 less than 40" are NBT.
- The "Add" row was really subtraction, and its ★★ 50 − 3 is NBT. Now Subtract (OA): 8 − 3 and 14 − 6.

**W10 Add and subtract 10s: FIXED.** Number, Add, Measure, Shapes became Data, Add, Length, Shapes.
- Number replaced: "count in 10s" and base-10 reading are today's NBT skill.
- Add re-done: 12 + 5 is NBT (2-digit add). Now OA facts 9 + 2 and 7 + 8.
- Shapes ★★: "square has 4 sides" was no harder than its ★. Now "A hexagon has 6 corners".

**W11 Add two 2-digit numbers (not across a 10): FIXED.** Number, Bonds, Measure, Shapes became Time, Data, Length, Shapes.
- Number replaced: NBT.
- Bonds replaced: 6 + ___ = 10 is the ones-adding this lesson builds on, and 30 + ___ = 100 is NBT.

**W11 Add two 2-digit numbers (across a 10): FIXED.** Number, Bonds, Measure, Shapes became Money, Time, Length, Shapes.
- Number replaced: NBT (count in 10s, 10 less).
- Bonds replaced: 8 + 7 crosses 10 in the ones, which is exactly the exchange this lesson builds on.

**W11 Subtract two 2-digit numbers (not across a 10): FIXED.** Number, Subtract, Measure, Shapes became Data, Money, Length, Shapes.
- Number replaced: NBT.
- Subtract replaced: 9 − 4 and 15 − 3 are the ones-subtraction this lesson builds on.

**W11 Subtract two 2-digit numbers (across a 10): FIXED.** Number, Add, Measure, Shapes became Time, Money, Length, Shapes.
- Number replaced: NBT.
- Add replaced: 36 + 23 is 2-digit addition, the same NBT.C cluster.

**W12 Mixed addition and subtraction: FIXED.** Number, Bonds, Measure, Shapes became Money, Data, Length, Shapes.
- Number replaced: NBT.
- Bonds replaced: the lesson's CCSS includes OA (1.OA.A.1).

**W12 Count sides on 2D shapes: FIXED.** Number, Add, Subtract, Measure became Number, Add, Time, Length.
- Subtract replaced by Time: Add and Subtract are the same strand.
- Number re-done: "6, 7, 8" was babyish and the ★★ count in 10s was easy. Now "4 tens 6 ones" and "108, 109, ___" (W05 and W09).

**W13 Count vertices on 2D shapes: FIXED.** Number, Add, Subtract, Shape became Number, Money, Subtract, Length.
- Shape replaced by Length: counting sides is the lesson's own G cluster, 1.G.A.1.
- Add replaced by Money: it repeated the Subtract strand.
- Number re-done: "12, 13, 14" was babyish and "2, 4, 6" was easier than the ★. Now "68, 69, ___" and "Count in 2s: 14, 16, 18".

**W13 Lines of symmetry on shapes: FIXED.** Number, Add, Subtract, Shape became Number, Add, Time, Money.
- Shape replaced by Money: G domain.
- Subtract replaced by Time: same strand as Add.
- Number ★: "27, 28, 29" became "5 tens 3 ones".

**W13 Draw 2D shapes: FIXED.** Number, Add, Subtract, Shape became Number, Time, Subtract, Length.
- Shape replaced by Length: G domain, counting vertices.
- Add replaced by Time: same strand as Subtract.
- Number re-done: "17, 18, 19" became "98, 99, ___", and the ★★ is now "Count in 5s: 55, 60, 65".
- Added `import svg` for the length pictures.

**W13 Sort 2D shapes: FIXED.** Number, Add, Subtract, Shape became Number, Add, Money, Length.
- Shape replaced by Length: G domain.
- Subtract replaced by Money: same strand as Add. Data was avoided on purpose, because sorting is today's skill.
- Number re-done: "36, 37, 38" became "Which is greater: 41 or 14?", and the ★★ is now "Count back in 10s: 95, 85, 75".

**W14 Count faces on 3D shapes: FIXED.** Number, Add, Subtract, Shape became Number, Add, Time, Length.
- Shape replaced by Length: G domain.
- Subtract replaced by Time: same strand as Add.
- Number re-done: "45, 46, 47" became "7 tens 4 ones", and the ★★ is now "Count in 5s: 80, 85, 90".

## Checks run
- `python3 -c "import lessons; print(len(lessons.LESSONS))"` prints 123, with no "skipped defs" line.
- audit.py ends with "problems missing something: 0".
- A script recomputed every arithmetic, tens/ones and counting-sequence answer. All are correct. Money, time, vote-count and longer/shorter-line answers were checked by hand and by code. Vote counts are computed from the symbol strings.
- Per lesson: 4 different domains, `warm_domains` matches the Rotate line, no em dashes, no excluded words, no HTML tags in the slides. Every lesson's `warm_guide` is generic and names no problem.

## Counts
- Lessons checked: 20
- Lessons fixed: 20 (none passed all seven rules as they were)
- Rows changed: 48 of 80. 45 rows were replaced or re-done (2 of these kept one side: the Count on to 120 Add ★ and the Lines of symmetry Number ★★). 3 more rows had only their ★★ side fixed: the Shapes ★★ in Count on to 120, Subtract 1-digit across 10, and Add and subtract 10s.

## Not fixed, or worth a look
- The Length row ("Circle the longer/shorter line" and "How many cubes long?") appears in 18 of 20 lessons. The line and cube numbers vary, but the format is the same. It passes the rules, so it was kept. A teacher may want more variety later.
- The Money rows use US coin names (penny, nickel, dime, quarter) with no pictures. This relies on the K coin unit. If students do not yet know the coin names, a coin picture could be added later. One was not added now to keep page 1 the same height.
- Time and Money ★ items with two choices allow a 50% guess. This is acceptable for a warm-up, but noted.
