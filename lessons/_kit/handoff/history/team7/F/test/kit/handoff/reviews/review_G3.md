# Review G3: new W07/W08 lessons

All 8 lessons were checked against the WRM Teaching Guide, slides and worksheet (or against 3.G.A.2 for the custom lesson). Every picture was rendered and looked at, and every answer was recomputed.
Checks: `import lessons` runs clean, check_new shows all 8 OK, and audit reports "problems missing something: 0".
Warm-up strands now rotate so that neighbouring lessons share at most 2 strands:
- Efficient multiplication: PV/AS/Shapes/Time
- Partition shapes: PV/Length/Times/Money
- Numerators: PV/AS/Times/Data
- Understand the whole: Money/AS/Times/Time
- Count beyond 1: Data/AS/Times/Shapes
- Partition a mixed number: PV/AS/Time/Money
- Fractions on a number line: PV/AS/Times/Shapes
- Number lines with mixed numbers: Data/AS/Times/Time

## Helper `_w07_g3.py`
- Guide dots on blank number lines were too faint for print (2.6 px, light grey). They are now 4.2 px and darker grey.
- Arrows on mixed-number lines had almost no shaft (about 2 px). Each arrow now has a real shaft from the box to the mark, with the head on the mark.

## Efficient multiplication (WRM Y4 Sp B1 S15)
- The Shapes warm-up row was multiplication ("2 hexagons and 1 triangle" sides) and repeated another lesson. It now names a pentagon (★) and a hexagon (★★).
- The Length row repeated the add/subtract strand and nearly repeated desk 76/mat 48. It is now a Time row: quarter to 6, then 3:10.
- Add/subtract ★ 64 + 28 nearly repeated 64 + 29. It is now 38 + 54. The Place value ★ became "the 6 in 615".
- Content matches WRM. The multiplication chart is read down the columns, and "add a zero" does not appear.

## Partition shapes into equal areas (3.G.A.2)
- You Do ★1 used fifths, which 3.G.A.2 does not name. It now uses sixths.
- Exit 2 used the same shape and cut as the ★★★ answer. It is now a new 3×3 shape cut into 3 equal parts (a row, an L and an L).
- The guide's show-call was geometrically impossible (a 2×4 cannot be cut into a 2×2 and a 1×4). It now shows two L shapes of 4 squares each.
- Warm-ups:
  - The add/subtract row became a Length row, for strand variety.
  - Times ★ was 2 × 8, which is too easy. It is now 3 bags of 9.
  - Times ★★ 6 × 7 repeated another lesson. It is now 32 ÷ 4.
- Every cut was checked square by square. The equal shapes are truly equal and the unequal ones are clearly unequal.

## Understand the numerators of non-unit fractions (WRM Y3 Sp B3 S3)
- You Do ★1 used the same picture as We Do 3 and asked about "not shaded", which is next-step content. It is now 5/8, shaded only.
- Exit 1 repeated the intro picture (3/5). It is now 5/7.
- Warm-ups:
  - Place value ★★ nearly repeated another lesson. It is now 500 + 6 + 40.
  - Times ★ 3 × 6 was a turnaround repeat. It is now 5 × 5.
  - The Data row was too easy and nearly repeated another lesson. It is now a new fruit vote.

## Understand the whole (WRM Y4 Sp B3 S1)
- In You Do ★3, shape B was cut into parts that looked almost equal. The cuts are now clearly unequal.
- Warm-ups:
  - The Place value ★★ (count back in 100s) was not harder than the ★. The row is now Money: 5 dimes and 4 pennies, then 3 quarters vs 8 dimes.
  - The Times row was changed for variety: 28 ÷ 7, then 7 boxes of 8.

## Count beyond 1 (WRM Y4 Sp B3 S2)
- ★★★ #8 counted back in 3/5 from 3, which was too heavy for SPED/ELL students. It now counts back in 2/5 from 2, and its Guide D note was rewritten.
- Warm-ups:
  - The Shapes ★★ was multiplication, and the ★ repeated another lesson. The row is now: quadrilateral, then octagon.
  - Add/subtract ★ 91 − 46 nearly repeated 81 − 46. It is now 93 − 58.
  - The Data and Times rows were refreshed so they do not repeat other lessons.

## Partition a mixed number (WRM Y4 Sp B3 S3)
- Add/subtract ★★ 800 − 365 nearly repeated 700 − 365. It is now 800 − 347.
- The Times row became a Time row (1:30, then 11:50), for strand variety.
- Content matches the WRM exit.

## Fractions on a number line (WRM Y3 Sp B3 S7)
- ★★★ #7 asked students to place 1/4 and 3/4 as points. That is Step 8 content. It now asks students to split quarters into eighths, and its Guide D note was rewritten.
- The Length ★★ (1 m − 45 cm) was a unit conversion, which is later content. The row is now Shapes: cube faces, then cube corners.
- Place value ★ now compares 389 and 398. Times ★ now counts on in 4s.
- Guide dots now print clearly (fixed in the helper).

## Number lines with mixed numbers (WRM Y4 Sp B3 S4)
- The Time ★★ was elapsed time, which is later content. It now reads 2:55 from the hand positions.
- The Place value row had two answers of 500, both repeating other lessons. It is now a Data row (a hobby vote: how many more, then the total).
- Times ★ 9 × 2 was too easy. It is now 27 ÷ 3. Times ★★ is now 7 packs of 6.
- The ★★★ #8 answer said "1 interval of 8", which is confusing on a line with 1 interval. It now says "1/8 of a whole before 5".
- Arrows now have shafts (fixed in the helper).

## For the teacher to decide
1. Partition shapes, We Do C: the hexagon cut into 3 rhombuses can look like a cube to some students. Keep it, or swap it for thirds of a rectangle?
2. Efficient multiplication: the intro picture is the same as I Do 1. This looks deliberate (the intro previews the first model), so I left it.
3. Count beyond 1 does not use the WRM word "integer". It says "whole number", which suits G3 ELL students. Add "integer" only if you want WRM wording.
4. Fractions on a number line ★★★ #7: the guide dots mark the eighths, which scaffolds the task. Remove `guides=8` if you want it harder.
