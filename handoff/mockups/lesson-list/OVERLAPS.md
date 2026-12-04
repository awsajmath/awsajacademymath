# Unit overlaps in the current lesson order

Read-only check of the live data (index.html PAC pacing + lessons/intervention/intervention_units.json), done the way the grade page builds its lesson list: `maStepsOf` for each domain block and pacing, domain exam and MAP rows left out, each lesson matched to its unit by `lesson_unit`, and only units with 3 or more lessons in the block counted (smaller ones fall into "Review and support lessons" on the site).

Two units **interleave** when a lesson of one sits between the first and last lesson of the other. Units that only share a week, one after the other (like Grade 5 D2: Four Operations ends in W11, Algebra starts in W11), are **not** listed.

## Summary

- Domain blocks checked: 138 (7 grades, every domain except Enrichment, 3 pacings)
- Blocks with interleaving units: **45**
- Interleaving unit pairs: **89**
- Lessons to move (fewest moves to put each unit in one run, keeping each unit's own order): **158**
- PK4 has no interleaving. Grade 5 D2 (the mockup) has none in any pacing.
- Separately, 210 single "other" lessons (reviews, early starts, lessons of units with fewer than 3 lessons here) sit inside a unit's run; the rule in option 2b allows these.

Note: domains that share a boundary week (for example Grade 5 D1 W01 to W09 and D2 W09 to W13) both list that whole week, so a few lessons appear in two blocks.

## By block

### Kindergarten · Standard · D1 Counting & Cardinality (W01 to W10) · 1 lesson to move

- **Place Value within 50** (K.NBT.1, W07 to W10, 6 lessons) and **Place Value within 100** (K.NBT.2, W09 to W09, 3 lessons)
  - Place Value within 100 lessons inside the Place Value within 50 run: Count from 50 to 100 (W09); Tens to 100 (W09); The number line to 100 (W09)

### Kindergarten · Priority · D1 Counting & Cardinality (W01 to W10) · 1 lesson to move

- **Place Value within 50** (K.NBT.1, W08 to W10, 6 lessons) and **Place Value within 100** (K.NBT.2, W09 to W10, 3 lessons)
  - Place Value within 100 lessons inside the Place Value within 50 run: Count from 50 to 100 (W09); Tens to 100 (W10); The number line to 100 (W10)

### Kindergarten · Standard · D2 Operations & Algebraic Thinking (W10 to W18) · 2 lessons to move

- **Addition and Subtraction within 10** (K.OA.1, W10 to W17, 19 lessons) and **Addition and Subtraction within 20** (K.OA.2, W15 to W17, 6 lessons)
  - Addition and Subtraction within 20 lessons inside the Addition and Subtraction within 10 run: Add and subtract within 5 written vertically (column form) (W15); Add by counting on within 10 (W15); Doubles (W16); Subtraction - counting back (W16); Subtraction - finding the difference (W17)
  - Addition and Subtraction within 10 lessons inside the Addition and Subtraction within 20 run: Introduce parts and wholes (W16); Part-whole model (W17)

### Kindergarten · Priority · D2 Operations & Algebraic Thinking (W10 to W18) · 2 lessons to move

- **Addition and Subtraction within 10** (K.OA.1, W10 to W18, 19 lessons) and **Addition and Subtraction within 20** (K.OA.2, W16 to W18, 5 lessons)
  - Addition and Subtraction within 20 lessons inside the Addition and Subtraction within 10 run: Add and subtract within 5 written vertically (column form) (W16); Add by counting on within 10 (W17); Doubles (W17); Subtraction - counting back (W18); Subtraction - finding the difference (W18)
  - Addition and Subtraction within 10 lessons inside the Addition and Subtraction within 20 run: Introduce parts and wholes (W17)

### Grade 1 · Standard · D2 Number & Operations in Base Ten (W04 to W12) · 3 lessons to move

- **Place Value** (G1.NBT.1, W04 to W11, 20 lessons) and **Addition and Subtraction** (G1.OA.1, W09 to W12, 9 lessons)
  - Addition and Subtraction lessons inside the Place Value run: Bonds to 100 (tens) (W09); Add to the next 10 (W09); Add across a 10 (W09); Add and subtract 1s (W10); 10 more, 10 less (W10); Add and subtract 10s (W10); Add two 2-digit numbers (not across a 10) (W11); Add two 2-digit numbers (across a 10) (W11)
  - Place Value lessons inside the Addition and Subtraction run: Count objects to 100 by making 10s (W10); Numbers to 20 (W11); Partition numbers to 100 (W11)

### Grade 1 · Priority · D2 Number & Operations in Base Ten (W04 to W12) · 9 lessons to move

- **Addition and Subtraction** (G1.OA.1, W04 to W12, 12 lessons) and **Place Value** (G1.NBT.1, W04 to W12, 19 lessons)
  - Place Value lessons inside the Addition and Subtraction run: Numbers to 20 (W04); Count objects to 100 by making 10s (W04); Recognize tens and ones (W04); Use a place value chart (W05); Partition numbers to 100 (W05); Write numbers to 100 in words (W06); Flexibly partition numbers to 100 (W06); Write numbers to 100 in expanded form (W06); 10s on the number line to 100 (W06); 10s and 1s on the number line to 100 (W07); Estimate numbers on a number line (W07); Compare numbers (W07); Order objects and numbers (W08); Count in 2s, 5s and 10s (W08); Count in 3s (W08); Count on to 120 (W09); Count objects to 100 by making 10s (W10); Numbers to 20 (W12); Partition numbers to 100 (W12)
  - Addition and Subtraction lessons inside the Place Value run: Bonds to 100 (tens) (W09); Add to the next 10 (W09); Add across a 10 (W09); Add and subtract 1s (W10); 10 more, 10 less (W10); Add and subtract 10s (W11); Add two 2-digit numbers (not across a 10) (W11); Add two 2-digit numbers (across a 10) (W11)

### Grade 1 · Essential · D2 Number & Operations in Base Ten (W04 to W12) · 7 lessons to move

- **Addition and Subtraction** (G1.OA.1, W04 to W12, 9 lessons) and **Place Value** (G1.NBT.1, W04 to W12, 14 lessons)
  - Place Value lessons inside the Addition and Subtraction run: Numbers to 20 (W04); Count objects to 100 by making 10s (W04); Recognize tens and ones (W05); Use a place value chart (W05); Partition numbers to 100 (W06); Flexibly partition numbers to 100 (W06); 10s on the number line to 100 (W06); 10s and 1s on the number line to 100 (W07); Compare numbers (W07); Order objects and numbers (W08); Count in 2s, 5s and 10s (W08); Count on to 120 (W08); Count objects to 100 by making 10s (W11); Numbers to 20 (W12)
  - Addition and Subtraction lessons inside the Place Value run: Bonds to 100 (tens) (W09); Add across a 10 (W09); 10 more, 10 less (W10); Add and subtract 10s (W10); Add two 2-digit numbers (not across a 10) (W10); Add two 2-digit numbers (across a 10) (W11)

### Grade 1 · Standard · D3 Geometry (W12 to W20) · 6 lessons to move

- **Shape** (G1.G.1, W12 to W18, 12 lessons) and **Position and Direction** (G1.G.3, W16 to W20, 6 lessons)
  - Position and Direction lessons inside the Shape run: Compose and recompose shapes (W16)
  - Shape lessons inside the Position and Direction run: Sort 3D shapes (W18)
- **Shape** (G1.G.1, W12 to W18, 12 lessons) and **Fractions** (G1.G.2, W16 to W18, 9 lessons)
  - Fractions lessons inside the Shape run: Introduction to parts and whole (W16); Equal and unequal parts (W16); Recognize a half (W16); Find a half (W17); Recognize a quarter (W17); Find a quarter (W17); Find the whole (W17); Unit fractions (W18)
  - Shape lessons inside the Fractions run: Sort 3D shapes (W18)
- **Position and Direction** (G1.G.3, W16 to W20, 6 lessons) and **Fractions** (G1.G.2, W16 to W18, 9 lessons)
  - Fractions lessons inside the Position and Direction run: Introduction to parts and whole (W16); Equal and unequal parts (W16); Recognize a half (W16); Find a half (W17); Recognize a quarter (W17); Find a quarter (W17); Find the whole (W17); Unit fractions (W18); Recognize three quarters (W18)

### Grade 1 · Priority · D3 Geometry (W12 to W20) · 4 lessons to move

- **Shape** (G1.G.1, W12 to W19, 8 lessons) and **Position and Direction** (G1.G.3, W15 to W20, 4 lessons)
  - Position and Direction lessons inside the Shape run: Compose and recompose shapes (W15)
  - Shape lessons inside the Position and Direction run: Sort 2D shapes (W19)
- **Shape** (G1.G.1, W12 to W19, 8 lessons) and **Fractions** (G1.G.2, W16 to W19, 9 lessons)
  - Fractions lessons inside the Shape run: Introduction to parts and whole (W16); Equal and unequal parts (W16); Recognize a half (W16); Find a half (W17); Recognize a quarter (W17); Find a quarter (W17); Find the whole (W18); Unit fractions (W18)
  - Shape lessons inside the Fractions run: Sort 2D shapes (W19)
- **Position and Direction** (G1.G.3, W15 to W20, 4 lessons) and **Fractions** (G1.G.2, W16 to W19, 9 lessons)
  - Fractions lessons inside the Position and Direction run: Introduction to parts and whole (W16); Equal and unequal parts (W16); Recognize a half (W16); Find a half (W17); Recognize a quarter (W17); Find a quarter (W17); Find the whole (W18); Unit fractions (W18); Recognize three quarters (W19)

### Grade 1 · Essential · D3 Geometry (W12 to W20) · 3 lessons to move

- **Shape** (G1.G.1, W12 to W19, 6 lessons) and **Position and Direction** (G1.G.3, W15 to W20, 3 lessons)
  - Position and Direction lessons inside the Shape run: Compose and recompose shapes (W15)
  - Shape lessons inside the Position and Direction run: Sort 2D shapes (W19)
- **Shape** (G1.G.1, W12 to W19, 6 lessons) and **Fractions** (G1.G.2, W15 to W19, 8 lessons)
  - Fractions lessons inside the Shape run: Introduction to parts and whole (W15); Equal and unequal parts (W16); Recognize a half (W16); Find a half (W17); Recognize a quarter (W17); Find a quarter (W18); Find the whole (W18)
  - Shape lessons inside the Fractions run: Sort 2D shapes (W19)
- **Position and Direction** (G1.G.3, W15 to W20, 3 lessons) and **Fractions** (G1.G.2, W15 to W19, 8 lessons)
  - Fractions lessons inside the Position and Direction run: Introduction to parts and whole (W15); Equal and unequal parts (W16); Recognize a half (W16); Find a half (W17); Recognize a quarter (W17); Find a quarter (W18); Find the whole (W18); Recognize three quarters (W19)

### Grade 2 · Standard · D3 Measurement & Data (W13 to W25) · 8 lessons to move

- **Place Value** (G2.NBT.1, W13 to W16, 7 lessons) and **Length and Perimeter** (G2.MD.1, W14 to W18, 18 lessons)
  - Length and Perimeter lessons inside the Place Value run: Add and subtract within 100 on a number line (jumps of tens and ones) (W14); Measure in meters and centimeters (W14); Measure in millimeters (W14); Measure in centimeters and millimeters (W14); Meters, centimeters and millimeters (W14); Compare lengths (W15); Add lengths (W16); Subtract lengths (W16); Compare lengths (W16)
  - Place Value lessons inside the Length and Perimeter run: Estimate on a number line to 1,000 (W15); Number line to 1,000 (W15); Number line to 100 (W16); Hundreds (W16)
- **Money** (G2.MD.3, W19 to W23, 9 lessons) and **Time** (G2.MD.4, W20 to W22, 7 lessons)
  - Time lessons inside the Money run: Tell the time to 5 minutes (W20); Read time on a digital clock (W21); Use am and pm (W21); Years, months and days (W21); Days and hours (W22); Minutes and seconds (W22); Units of time (W22)
  - Money lessons inside the Time run: Add money (riyals and dirhams) (W21); Convert riyals and dirhams (W22); Riyals and dirhams (W22)

### Grade 2 · Priority · D3 Measurement & Data (W13 to W25) · 6 lessons to move

- **Place Value** (G2.NBT.1, W13 to W17, 6 lessons) and **Length and Perimeter** (G2.MD.1, W14 to W23, 17 lessons)
  - Length and Perimeter lessons inside the Place Value run: Add and subtract within 100 on a number line (jumps of tens and ones) (W14); Measure in meters and centimeters (W14); Measure in millimeters (W14); Measure in centimeters and millimeters (W15); Compare lengths (W15); Add lengths (W16); Subtract lengths (W16)
  - Place Value lessons inside the Length and Perimeter run: Estimate on a number line to 1,000 (W15); Number line to 1,000 (W16); Number line to 100 (W17)
- **Length and Perimeter** (G2.MD.1, W14 to W23, 17 lessons) and **Money** (G2.MD.3, W20 to W21, 5 lessons)
  - Money lessons inside the Length and Perimeter run: Riyals and dirhams (W20); Convert riyals and dirhams (W20); Add money (riyals and dirhams) (W20); Subtract money (riyals and dirhams) (W21); Find change (riyals and dirhams) (W21)
- **Length and Perimeter** (G2.MD.1, W14 to W23, 17 lessons) and **Time** (G2.MD.4, W21 to W22, 3 lessons)
  - Time lessons inside the Length and Perimeter run: Tell the time to 5 minutes (W21); Read time on a digital clock (W22); Use am and pm (W22)
  - Length and Perimeter lessons inside the Time run: Compare lengths (W22)

### Grade 2 · Essential · D3 Measurement & Data (W13 to W25) · 3 lessons to move

- **Place Value** (G2.NBT.1, W13 to W17, 4 lessons) and **Length and Perimeter** (G2.MD.1, W13 to W22, 15 lessons)
  - Length and Perimeter lessons inside the Place Value run: Add and subtract within 100 on a number line (jumps of tens and ones) (W13); Measure in meters and centimeters (W14); Measure in millimeters (W14); Measure in centimeters and millimeters (W15); Compare lengths (W16); Add lengths (W16); Subtract lengths (W16)
  - Place Value lessons inside the Length and Perimeter run: Estimate on a number line to 1,000 (W15); Number line to 1,000 (W17)
- **Length and Perimeter** (G2.MD.1, W13 to W22, 15 lessons) and **Money** (G2.MD.3, W20 to W22, 5 lessons)
  - Money lessons inside the Length and Perimeter run: Riyals and dirhams (W20); Convert riyals and dirhams (W21); Add money (riyals and dirhams) (W21); Subtract money (riyals and dirhams) (W21); Find change (riyals and dirhams) (W22)
- **Length and Perimeter** (G2.MD.1, W13 to W22, 15 lessons) and **Time** (G2.MD.4, W22 to W23, 3 lessons)
  - Time lessons inside the Length and Perimeter run: Tell the time to 5 minutes (W22)
  - Length and Perimeter lessons inside the Time run: Compare lengths (W22)

### Grade 3 · Standard · D1 Operations & Algebraic Thinking (W01 to W07) · 2 lessons to move

- **Multiplication and Division A** (G3.OA.1, W02 to W05, 12 lessons) and **Multiplication and Division B** (G3.OA.2, W04 to W07, 9 lessons)
  - Multiplication and Division B lessons inside the Multiplication and Division A run: Multiply by 1 and 0 (W04); Divide a number by 1 and itself (W04); Properties of multiplication: commutative, identity and distributive (W05)
  - Multiplication and Division A lessons inside the Multiplication and Division B run: Multiply three numbers (W05); Patterns on the multiplication table (W05)

### Grade 3 · Priority · D1 Operations & Algebraic Thinking (W01 to W07) · 2 lessons to move

- **Multiplication and Division A** (G3.OA.1, W02 to W07, 12 lessons) and **Multiplication and Division B** (G3.OA.2, W05 to W07, 7 lessons)
  - Multiplication and Division B lessons inside the Multiplication and Division A run: Multiply by 1 and 0 (W05); Properties of multiplication: commutative, identity and distributive (W06); Find the rule in an input-output table (W06); Two-step word problems with the four operations (W06); Factor pairs (W07); Use factor pairs (W07); Correspondence problems (W07)
  - Multiplication and Division A lessons inside the Multiplication and Division B run: Patterns on the multiplication table (W06)

### Grade 3 · Essential · D1 Operations & Algebraic Thinking (W01 to W07) · 1 lesson to move

- **Multiplication and Division A** (G3.OA.1, W02 to W06, 10 lessons) and **Multiplication and Division B** (G3.OA.2, W06 to W07, 4 lessons)
  - Multiplication and Division B lessons inside the Multiplication and Division A run: Properties of multiplication: commutative, identity and distributive (W06)
  - Multiplication and Division A lessons inside the Multiplication and Division B run: Patterns on the multiplication table (W06)

### Grade 3 · Standard · D2 Number & Operations: Fractions (W07 to W11) · 5 lessons to move

- **Fractions** (G3.NF.1, W07 to W10, 8 lessons) and **Multiplication and Division A** (G3.OA.1, W08 to W11, 9 lessons)
  - Multiplication and Division A lessons inside the Fractions run: 6 times-table and division facts (W08); Multiply and divide by 6 (W08); Multiply and divide by 9 (W08); 11 times-table and division facts (W09); 7 times-table and division facts (W09)
  - Fractions lessons inside the Multiplication and Division A run: Fractions on a number line (W08); Compare and order non-unit fractions (W08); Understand improper fractions (W09); Equivalent fractions on a number line (W09); Understand improper fractions (W10); Equivalent fraction families (W10)

### Grade 3 · Priority · D2 Number & Operations: Fractions (W07 to W11) · 6 lessons to move

- **Multiplication and Division B** (G3.OA.2, W07 to W11, 4 lessons) and **Fractions** (G3.NF.1, W07 to W10, 7 lessons)
  - Fractions lessons inside the Multiplication and Division B run: Understand the numerators of non-unit fractions (W07); Understand the whole (W07); Compare and order non-unit fractions (W08); Understand improper fractions (W09); Equivalent fractions on a number line (W09); Understand improper fractions (W10); Equivalent fraction families (W10)
- **Multiplication and Division B** (G3.OA.2, W07 to W11, 4 lessons) and **Multiplication and Division A** (G3.OA.1, W07 to W11, 9 lessons)
  - Multiplication and Division A lessons inside the Multiplication and Division B run: 6 times-table and division facts (W07); Multiply and divide by 6 (W08); Multiply and divide by 9 (W08); 11 times-table and division facts (W09); 7 times-table and division facts (W09); 9 times-table and division facts (W10); Multiply and divide by 7 (W11); The 3, 6 and 9 times-tables (W11); 12 times-table and division facts (W11)
- **Fractions** (G3.NF.1, W07 to W10, 7 lessons) and **Multiplication and Division A** (G3.OA.1, W07 to W11, 9 lessons)
  - Multiplication and Division A lessons inside the Fractions run: 6 times-table and division facts (W07); Multiply and divide by 6 (W08); Multiply and divide by 9 (W08); 11 times-table and division facts (W09); 7 times-table and division facts (W09)
  - Fractions lessons inside the Multiplication and Division A run: Compare and order non-unit fractions (W08); Understand improper fractions (W09); Equivalent fractions on a number line (W09); Understand improper fractions (W10); Equivalent fraction families (W10)

### Grade 3 · Essential · D2 Number & Operations: Fractions (W07 to W11) · 2 lessons to move

- **Fractions** (G3.NF.1, W07 to W10, 7 lessons) and **Multiplication and Division A** (G3.OA.1, W08 to W11, 5 lessons)
  - Multiplication and Division A lessons inside the Fractions run: 6 times-table and division facts (W08); Multiply and divide by 6 (W08)
  - Fractions lessons inside the Multiplication and Division A run: Compare and order non-unit fractions (W09); Understand improper fractions (W09); Equivalent fractions on a number line (W09); Understand improper fractions (W10); Equivalent fraction families (W10)

### Grade 3 · Standard · D3 Number & Operations in Base Ten (W11 to W19) · 7 lessons to move

- **Multiplication and Division B** (G3.OA.2, W11 to W18, 7 lessons) and **Place Value** (G3.NBT.1, W11 to W15, 11 lessons)
  - Place Value lessons inside the Multiplication and Division B run: Represent numbers to 1,000 (W11); Partition numbers to 1,000 (W12); Number line to 1,000 (W12); Represent numbers to 1,000 (W12); Number line to 1,000 (W13); Partition numbers to 1,000 (W13); Round to the nearest 10 (W14); Round to the nearest 100 (W14); Round to the nearest 10, 100 or 1,000 (W14); Round to the nearest 10 (W15); Round to the nearest 100 (W15)
  - Multiplication and Division B lessons inside the Place Value run: Multiply by 1 and 0 (W12); Correspondence problems (W13); Efficient multiplication (W14)
- **Multiplication and Division B** (G3.OA.2, W11 to W18, 7 lessons) and **Addition and Subtraction** (G3.NBT.2, W15 to W17, 5 lessons)
  - Addition and Subtraction lessons inside the Multiplication and Division B run: Add two 3-digit numbers - one exchange (W15); Add two 3-digit numbers - more than one exchange (W15); Subtract two 3-digit numbers - one exchange (W16); Subtract two 3-digit numbers - more than one exchange (W16); Solve addition and subtraction word problems within 1,000 using bar models (W17)
- **Place Value** (G3.NBT.1, W11 to W15, 11 lessons) and **Addition and Subtraction** (G3.NBT.2, W15 to W17, 5 lessons)
  - Addition and Subtraction lessons inside the Place Value run: Add two 3-digit numbers - one exchange (W15); Add two 3-digit numbers - more than one exchange (W15)
  - Place Value lessons inside the Addition and Subtraction run: Round to the nearest 100 (W15)

### Grade 3 · Priority · D3 Number & Operations in Base Ten (W11 to W19) · 4 lessons to move

- **Multiplication and Division B** (G3.OA.2, W11 to W19, 5 lessons) and **Place Value** (G3.NBT.1, W11 to W14, 11 lessons)
  - Place Value lessons inside the Multiplication and Division B run: Represent numbers to 1,000 (W11); Partition numbers to 1,000 (W11); Number line to 1,000 (W11); Represent numbers to 1,000 (W12); Number line to 1,000 (W12); Partition numbers to 1,000 (W12); Round to the nearest 10 (W13); Round to the nearest 100 (W13); Round to the nearest 10 (W14); Round to the nearest 10, 100 or 1,000 (W14); Round to the nearest 100 (W14)
  - Multiplication and Division B lessons inside the Place Value run: Correspondence problems (W13)
- **Multiplication and Division B** (G3.OA.2, W11 to W19, 5 lessons) and **Addition and Subtraction** (G3.NBT.2, W15 to W17, 5 lessons)
  - Addition and Subtraction lessons inside the Multiplication and Division B run: Add two 3-digit numbers - one exchange (W15); Add two 3-digit numbers - more than one exchange (W15); Subtract two 3-digit numbers - one exchange (W16); Subtract two 3-digit numbers - more than one exchange (W16); Solve addition and subtraction word problems within 1,000 using bar models (W17)

### Grade 3 · Essential · D3 Number & Operations in Base Ten (W11 to W19) · 3 lessons to move

- **Multiplication and Division A** (G3.OA.1, W11 to W18, 6 lessons) and **Place Value** (G3.NBT.1, W11 to W14, 9 lessons)
  - Place Value lessons inside the Multiplication and Division A run: Represent numbers to 1,000 (W11); Partition numbers to 1,000 (W11); Represent numbers to 1,000 (W12); Partition numbers to 1,000 (W12); Round to the nearest 10 (W13); Round to the nearest 100 (W13); Round to the nearest 10, 100 or 1,000 (W13); Round to the nearest 10 (W14); Round to the nearest 100 (W14)
- **Multiplication and Division A** (G3.OA.1, W11 to W18, 6 lessons) and **Addition and Subtraction** (G3.NBT.2, W15 to W17, 5 lessons)
  - Addition and Subtraction lessons inside the Multiplication and Division A run: Add two 3-digit numbers - one exchange (W15); Add two 3-digit numbers - more than one exchange (W15); Subtract two 3-digit numbers - one exchange (W16); Subtract two 3-digit numbers - more than one exchange (W16); Solve addition and subtraction word problems within 1,000 using bar models (W17)
  - Multiplication and Division A lessons inside the Addition and Subtraction run: 9 times-table and division facts (W16); Multiply and divide by 7 (W17)

### Grade 3 · Standard · D4 Measurement & Data (W19 to W28) · 3 lessons to move

- **Area** (G3.MD.1, W19 to W28, 5 lessons) and **Length and Perimeter** (G3.MD.2, W20 to W28, 12 lessons)
  - Length and Perimeter lessons inside the Area run: Area as multiplication (W20); Distributive and additive area (W20); Perimeter on a grid (W20); Perimeter of a rectangle (W21); Perimeter of rectilinear shapes (W21); Find missing lengths in rectilinear shapes (W21); Calculate the perimeter of rectilinear shapes (W21); Perimeter of regular polygons (W21); Perimeter of polygons (W22); Measure and estimate mass and liquid volume (g, kg, ml, l) (W22); Measure to the half and quarter inch (W27); Build a line plot from inch measurements (W28)
- **Area** (G3.MD.1, W19 to W28, 5 lessons) and **Time** (G3.MD.4, W24 to W25, 5 lessons)
  - Time lessons inside the Area run: Years, months, weeks and days (W24); Hours, minutes and seconds (W25); Convert between analogue and digital times (W25); Convert to the 24 hour clock (W25); Convert from the 24 hour clock (W25)
- **Length and Perimeter** (G3.MD.2, W20 to W28, 12 lessons) and **Time** (G3.MD.4, W24 to W25, 5 lessons)
  - Time lessons inside the Length and Perimeter run: Years, months, weeks and days (W24); Hours, minutes and seconds (W25); Convert between analogue and digital times (W25); Convert to the 24 hour clock (W25); Convert from the 24 hour clock (W25)

### Grade 3 · Priority · D4 Measurement & Data (W19 to W28) · 3 lessons to move

- **Area** (G3.MD.1, W19 to W28, 5 lessons) and **Length and Perimeter** (G3.MD.2, W20 to W28, 8 lessons)
  - Length and Perimeter lessons inside the Area run: Area as multiplication (W20); Distributive and additive area (W21); Perimeter on a grid (W21); Perimeter of a rectangle (W22); Calculate the perimeter of rectilinear shapes (W22); Measure and estimate mass and liquid volume (g, kg, ml, l) (W22); Measure to the half and quarter inch (W28); Build a line plot from inch measurements (W28)
- **Area** (G3.MD.1, W19 to W28, 5 lessons) and **Time** (G3.MD.4, W25 to W26, 4 lessons)
  - Time lessons inside the Area run: Years, months, weeks and days (W25); Hours, minutes and seconds (W25); Convert between analogue and digital times (W26); Convert to the 24 hour clock (W26)
- **Length and Perimeter** (G3.MD.2, W20 to W28, 8 lessons) and **Time** (G3.MD.4, W25 to W26, 4 lessons)
  - Time lessons inside the Length and Perimeter run: Years, months, weeks and days (W25); Hours, minutes and seconds (W25); Convert between analogue and digital times (W26); Convert to the 24 hour clock (W26)

### Grade 3 · Essential · D4 Measurement & Data (W19 to W28) · 3 lessons to move

- **Area** (G3.MD.1, W19 to W28, 4 lessons) and **Length and Perimeter** (G3.MD.2, W20 to W28, 8 lessons)
  - Length and Perimeter lessons inside the Area run: Area as multiplication (W20); Distributive and additive area (W21); Perimeter on a grid (W21); Perimeter of a rectangle (W22); Calculate the perimeter of rectilinear shapes (W22); Measure and estimate mass and liquid volume (g, kg, ml, l) (W23); Measure to the half and quarter inch (W28); Build a line plot from inch measurements (W28)
- **Area** (G3.MD.1, W19 to W28, 4 lessons) and **Time** (G3.MD.4, W26 to W26, 3 lessons)
  - Time lessons inside the Area run: Years, months, weeks and days (W26); Hours, minutes and seconds (W26); Convert between analogue and digital times (W26)
- **Length and Perimeter** (G3.MD.2, W20 to W28, 8 lessons) and **Time** (G3.MD.4, W26 to W26, 3 lessons)
  - Time lessons inside the Length and Perimeter run: Years, months, weeks and days (W26); Hours, minutes and seconds (W26); Convert between analogue and digital times (W26)

### Grade 3 · Standard · D5 Geometry (W28 to W30) · 3 lessons to move

- **Shape** (G3.G.1, W28 to W30, 5 lessons) and **Area** (G3.MD.1, W28 to W30, 4 lessons)
  - Area lessons inside the Shape run: Compare areas (W28); Count squares (W29); Make shapes (W29)
  - Shape lessons inside the Area run: Polygons (W29); Triangles (W29); Quadrilaterals (W29); Triangles (W30)

### Grade 3 · Priority · D5 Geometry (W28 to W30) · 1 lesson to move

- **Shape** (G3.G.1, W28 to W30, 5 lessons) and **Area** (G3.MD.1, W28 to W30, 3 lessons)
  - Area lessons inside the Shape run: Compare areas (W28)
  - Shape lessons inside the Area run: Polygons (W29); Triangles (W29); Quadrilaterals (W30); Triangles (W30)

### Grade 4 · Standard · D1 Number & Operations in Base Ten (W01 to W08) · 6 lessons to move

- **Place Value** (G4.NBT.1, W01 to W08, 16 lessons) and **Addition and Subtraction** (G4.NBT.2, W03 to W08, 8 lessons)
  - Addition and Subtraction lessons inside the Place Value run: Mental strategies (W03); Add whole numbers with more than four digits (W04); Subtract whole numbers with more than four digits (W04); Round to check answers (W04); Inverse operations (addition and subtraction) (W04); Multi-step addition and subtraction problems (W05); Compare calculations (W05); Multi-step addition and subtraction problems (W08)
  - Place Value lessons inside the Addition and Subtraction run: Place value: 10 times and one tenth of a digit's value (W05); Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) (W06)
- **Place Value** (G4.NBT.1, W01 to W08, 16 lessons) and **Multiplication and Division A** (G4.OA.1, W05 to W08, 4 lessons)
  - Multiplication and Division A lessons inside the Place Value run: Multiply by 10, 100 and 1,000 (W05); Divide by 10, 100 and 1,000 (W06); Multiples (W08); Factors (W08)
  - Place Value lessons inside the Multiplication and Division A run: Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) (W06)
- **Place Value** (G4.NBT.1, W01 to W08, 16 lessons) and **Multiplication and Division B** (G4.NBT.3, W06 to W07, 7 lessons)
  - Multiplication and Division B lessons inside the Place Value run: Multiply up to a 4-digit number by a 1-digit number (W06); Multiply a 2-digit number by a 2-digit number (area model) (W06); Multiply a 2-digit number by a 2-digit number (W07); Short division (W07); Divide a 4-digit number by a 1-digit number (W07); Divide with remainders (W07); Efficient division (W07)
- **Addition and Subtraction** (G4.NBT.2, W03 to W08, 8 lessons) and **Multiplication and Division A** (G4.OA.1, W05 to W08, 4 lessons)
  - Multiplication and Division A lessons inside the Addition and Subtraction run: Multiply by 10, 100 and 1,000 (W05); Divide by 10, 100 and 1,000 (W06); Multiples (W08)
  - Addition and Subtraction lessons inside the Multiplication and Division A run: Multi-step addition and subtraction problems (W08)
- **Addition and Subtraction** (G4.NBT.2, W03 to W08, 8 lessons) and **Multiplication and Division B** (G4.NBT.3, W06 to W07, 7 lessons)
  - Multiplication and Division B lessons inside the Addition and Subtraction run: Multiply up to a 4-digit number by a 1-digit number (W06); Multiply a 2-digit number by a 2-digit number (area model) (W06); Multiply a 2-digit number by a 2-digit number (W07); Short division (W07); Divide a 4-digit number by a 1-digit number (W07); Divide with remainders (W07); Efficient division (W07)
- **Multiplication and Division A** (G4.OA.1, W05 to W08, 4 lessons) and **Multiplication and Division B** (G4.NBT.3, W06 to W07, 7 lessons)
  - Multiplication and Division B lessons inside the Multiplication and Division A run: Multiply up to a 4-digit number by a 1-digit number (W06); Multiply a 2-digit number by a 2-digit number (area model) (W06); Multiply a 2-digit number by a 2-digit number (W07); Short division (W07); Divide a 4-digit number by a 1-digit number (W07); Divide with remainders (W07); Efficient division (W07)

### Grade 4 · Priority · D1 Number & Operations in Base Ten (W01 to W08) · 5 lessons to move

- **Place Value** (G4.NBT.1, W01 to W07, 15 lessons) and **Addition and Subtraction** (G4.NBT.2, W04 to W08, 8 lessons)
  - Addition and Subtraction lessons inside the Place Value run: Mental strategies (W04); Add whole numbers with more than four digits (W04); Subtract whole numbers with more than four digits (W05); Round to check answers (W05); Inverse operations (addition and subtraction) (W05); Multi-step addition and subtraction problems (W06); Compare calculations (W06)
  - Place Value lessons inside the Addition and Subtraction run: Place value: 10 times and one tenth of a digit's value (W06); Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) (W07)
- **Place Value** (G4.NBT.1, W01 to W07, 15 lessons) and **Multiplication and Division A** (G4.OA.1, W06 to W08, 4 lessons)
  - Multiplication and Division A lessons inside the Place Value run: Multiply by 10, 100 and 1,000 (W06); Divide by 10, 100 and 1,000 (W07)
  - Place Value lessons inside the Multiplication and Division A run: Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) (W07)
- **Addition and Subtraction** (G4.NBT.2, W04 to W08, 8 lessons) and **Multiplication and Division A** (G4.OA.1, W06 to W08, 4 lessons)
  - Multiplication and Division A lessons inside the Addition and Subtraction run: Multiply by 10, 100 and 1,000 (W06); Divide by 10, 100 and 1,000 (W07); Multiples (W08)
  - Addition and Subtraction lessons inside the Multiplication and Division A run: Multi-step addition and subtraction problems (W08)
- **Addition and Subtraction** (G4.NBT.2, W04 to W08, 8 lessons) and **Multiplication and Division B** (G4.NBT.3, W07 to W08, 6 lessons)
  - Multiplication and Division B lessons inside the Addition and Subtraction run: Multiply up to a 4-digit number by a 1-digit number (W07); Multiply a 2-digit number by a 2-digit number (area model) (W07); Multiply a 2-digit number by a 2-digit number (W08); Short division (W08); Divide a 4-digit number by a 1-digit number (W08); Divide with remainders (W08)
- **Multiplication and Division A** (G4.OA.1, W06 to W08, 4 lessons) and **Multiplication and Division B** (G4.NBT.3, W07 to W08, 6 lessons)
  - Multiplication and Division B lessons inside the Multiplication and Division A run: Multiply up to a 4-digit number by a 1-digit number (W07); Multiply a 2-digit number by a 2-digit number (area model) (W07); Multiply a 2-digit number by a 2-digit number (W08); Short division (W08); Divide a 4-digit number by a 1-digit number (W08); Divide with remainders (W08)

### Grade 4 · Essential · D1 Number & Operations in Base Ten (W01 to W08) · 5 lessons to move

- **Place Value** (G4.NBT.1, W01 to W07, 12 lessons) and **Addition and Subtraction** (G4.NBT.2, W04 to W05, 5 lessons)
  - Addition and Subtraction lessons inside the Place Value run: Mental strategies (W04); Add whole numbers with more than four digits (W04); Subtract whole numbers with more than four digits (W04); Round to check answers (W05); Multi-step addition and subtraction problems (W05)
- **Place Value** (G4.NBT.1, W01 to W07, 12 lessons) and **Multiplication and Division A** (G4.OA.1, W06 to W08, 5 lessons)
  - Multiplication and Division A lessons inside the Place Value run: Multiply by 10, 100 and 1,000 (W06); Divide by 10, 100 and 1,000 (W06)
  - Place Value lessons inside the Multiplication and Division A run: Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) (W07)
- **Multiplication and Division A** (G4.OA.1, W06 to W08, 5 lessons) and **Multiplication and Division B** (G4.NBT.3, W07 to W08, 6 lessons)
  - Multiplication and Division B lessons inside the Multiplication and Division A run: Multiply up to a 4-digit number by a 1-digit number (W07); Multiply a 2-digit number by a 2-digit number (area model) (W07); Multiply a 2-digit number by a 2-digit number (W07); Short division (W08); Divide a 4-digit number by a 1-digit number (W08); Divide with remainders (W08)

### Grade 4 · Priority · D2 Operations & Algebraic Thinking (W08 to W11) · 2 lessons to move

- **Multiplication and Division B** (G4.NBT.3, W08 to W11, 6 lessons) and **Multiplication and Division A** (G4.OA.1, W08 to W11, 10 lessons)
  - Multiplication and Division A lessons inside the Multiplication and Division B run: Multiples (W08); Factors (W08); Prime numbers (W09); Multiples of 10, 100 and 1,000 (W09); Follow a given rule to extend a number pattern (W09); Find emergent features (e.g., units digit cycle) (W09); Extend growing shape patterns (W10); Multiplicative comparison: times as many (W10); Multiplicative comparison word problems: how many times as many? (unknown multiplier) (W10)
  - Multiplication and Division B lessons inside the Multiplication and Division A run: Solve problems with multiplication (W11); Solve problems with multiplication and division (W11)

### Grade 4 · Essential · D2 Operations & Algebraic Thinking (W08 to W11) · 2 lessons to move

- **Multiplication and Division B** (G4.NBT.3, W08 to W11, 5 lessons) and **Multiplication and Division A** (G4.OA.1, W08 to W11, 9 lessons)
  - Multiplication and Division A lessons inside the Multiplication and Division B run: Multiples (W08); Factors (W08); Prime numbers (W08); Follow a given rule to extend a number pattern (W09); Find emergent features (e.g., units digit cycle) (W09); Extend growing shape patterns (W09); Multiplicative comparison: times as many (W10); Multiplicative comparison word problems: how many times as many? (unknown multiplier) (W10)
  - Multiplication and Division B lessons inside the Multiplication and Division A run: Solve problems with multiplication (W11); Solve problems with multiplication and division (W11)

### Grade 4 · Standard · D3 Number & Operations: Fractions (W11 to W21) · 1 lesson to move

- **Fractions A** (G4.NF.1, W11 to W19, 19 lessons) and **Fractions B** (G4.NF.2, W16 to W17, 7 lessons)
  - Fractions B lessons inside the Fractions A run: Multiply a unit fraction by an integer (W16); Multiply a non-unit fraction by an integer (W16); Multiply a mixed number by an integer (W16); Calculate a fraction of a quantity (W16); Fraction of an amount (W17); Find the whole (W17); Use fractions as operators (W17)
- **Fractions A** (G4.NF.1, W11 to W19, 19 lessons) and **Decimals (tenths and hundredths)** (G4.NF.3, W19 to W19, 4 lessons)
  - Decimals (tenths and hundredths) lessons inside the Fractions A run: Decimals up to 2 decimal places (W19); Equivalent fractions and decimals (tenths) (W19); Equivalent fractions and decimals (hundredths) (W19)
  - Fractions A lessons inside the Decimals (tenths and hundredths) run: Add tenths and hundredths (rename tenths as hundredths) (W19)

### Grade 4 · Priority · D3 Number & Operations: Fractions (W11 to W21) · 1 lesson to move

- **Fractions A** (G4.NF.1, W11 to W19, 18 lessons) and **Fractions B** (G4.NF.2, W16 to W17, 4 lessons)
  - Fractions B lessons inside the Fractions A run: Multiply a unit fraction by an integer (W16); Multiply a non-unit fraction by an integer (W17); Calculate a fraction of a quantity (W17); Fraction of an amount (W17)
- **Fractions A** (G4.NF.1, W11 to W19, 18 lessons) and **Decimals (tenths and hundredths)** (G4.NF.3, W17 to W19, 4 lessons)
  - Decimals (tenths and hundredths) lessons inside the Fractions A run: Decimals up to 2 decimal places (W17); Equivalent fractions and decimals (tenths) (W18); Equivalent fractions and decimals (hundredths) (W18)
  - Fractions A lessons inside the Decimals (tenths and hundredths) run: Add tenths and hundredths (rename tenths as hundredths) (W19)

### Grade 4 · Essential · D3 Number & Operations: Fractions (W11 to W21) · 1 lesson to move

- **Fractions A** (G4.NF.1, W11 to W19, 13 lessons) and **Fractions B** (G4.NF.2, W16 to W17, 4 lessons)
  - Fractions B lessons inside the Fractions A run: Multiply a unit fraction by an integer (W16); Multiply a non-unit fraction by an integer (W16); Calculate a fraction of a quantity (W17); Fraction of an amount (W17)
- **Fractions A** (G4.NF.1, W11 to W19, 13 lessons) and **Decimals (tenths and hundredths)** (G4.NF.3, W17 to W19, 4 lessons)
  - Decimals (tenths and hundredths) lessons inside the Fractions A run: Decimals up to 2 decimal places (W17); Equivalent fractions and decimals (tenths) (W18); Equivalent fractions and decimals (hundredths) (W19)
  - Fractions A lessons inside the Decimals (tenths and hundredths) run: Add tenths and hundredths (rename tenths as hundredths) (W19)

### Grade 4 · Standard · D5 Measurement & Data (W26 to W32) · 5 lessons to move

- **Statistics** (G4.MD.2, W27 to W28, 4 lessons) and **Converting Units** (G4.MD.3, W28 to W31, 10 lessons)
  - Converting Units lessons inside the Statistics run: Line plots with fractions (W28)
  - Statistics lessons inside the Converting Units run: Angles are additive: find an unknown angle in a decomposed angle (W28)
- **Statistics** (G4.MD.2, W27 to W28, 4 lessons) and **Shape** (G4.G.1, W28 to W32, 5 lessons)
  - Shape lessons inside the Statistics run: Estimate angles (W28)
  - Statistics lessons inside the Shape run: Angles are additive: find an unknown angle in a decomposed angle (W28)
- **Converting Units** (G4.MD.3, W28 to W31, 10 lessons) and **Shape** (G4.G.1, W28 to W32, 5 lessons)
  - Shape lessons inside the Converting Units run: Estimate angles (W28); Calculate angles around a point (W29); Calculate angles on a straight line (W29); Lengths and angles in shapes (W29)
  - Converting Units lessons inside the Shape run: Kilograms and kilometers (W29); Millimeters and milliliters (W29); Convert units of length (W30); Convert units of time (W30); Customary capacity: cups, pints, quarts and gallons (W30); Customary length and weight - inches, feet, yards, ounces and pounds (W31); Convert between metric and imperial units (W31); Measurement word problems: distance, time, mass, money and capacity (W31); Calculate with timetables (W31)

### Grade 5 · Standard · D1 Number & Operations in Base Ten (W01 to W09) · 4 lessons to move

- **Four Operations** (G5.NBT.2, W02 to W09, 13 lessons) and **Decimals** (G5.NBT.3, W05 to W09, 12 lessons)
  - Decimals lessons inside the Four Operations run: Place value within 1 (W05); Place value - integers and decimals (W05); Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left (W06); Read and write decimals to thousandths in word form and expanded form (W06); Round decimals (W06); Add and subtract decimals (W07); Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern (W07); Multiply decimals by integers (W08); Multiply decimals by decimals (W08); Divide decimals by integers (W08); Divide by a decimal (W08); Multiply and divide decimals in context (W09)
  - Four Operations lessons inside the Decimals run: Multiply by 10, 100 and 1,000 (W07); Divide by 10, 100 and 1,000 (W07)

### Grade 5 · Priority · D1 Number & Operations in Base Ten (W01 to W09) · 5 lessons to move

- **Four Operations** (G5.NBT.2, W03 to W09, 14 lessons) and **Decimals** (G5.NBT.3, W05 to W09, 12 lessons)
  - Decimals lessons inside the Four Operations run: Place value within 1 (W05); Place value - integers and decimals (W06); Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left (W06); Read and write decimals to thousandths in word form and expanded form (W06); Round decimals (W07); Add and subtract decimals (W07); Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern (W08); Multiply decimals by integers (W08); Multiply decimals by decimals (W09); Divide decimals by integers (W09); Divide by a decimal (W09); Multiply and divide decimals in context (W09)
  - Four Operations lessons inside the Decimals run: Multiply by 10, 100 and 1,000 (W07); Divide by 10, 100 and 1,000 (W08)

### Grade 5 · Essential · D1 Number & Operations in Base Ten (W01 to W09) · 4 lessons to move

- **Four Operations** (G5.NBT.2, W03 to W09, 11 lessons) and **Decimals** (G5.NBT.3, W06 to W09, 10 lessons)
  - Decimals lessons inside the Four Operations run: Place value within 1 (W06); Place value - integers and decimals (W06); Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left (W06); Read and write decimals to thousandths in word form and expanded form (W06); Add and subtract decimals (W07); Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern (W08); Multiply decimals by integers (W08); Multiply decimals by decimals (W09); Divide decimals by integers (W09); Divide by a decimal (W09)
  - Four Operations lessons inside the Decimals run: Multiply by 10, 100 and 1,000 (W07); Divide by 10, 100 and 1,000 (W08)

### Grade 5 · Standard · D3 Number & Operations: Fractions (W14 to W19) · 1 lesson to move

- **Fractions A** (G5.NF.1, W14 to W19, 10 lessons) and **Fractions B** (G5.NF.2, W16 to W18, 10 lessons)
  - Fractions B lessons inside the Fractions A run: Multiply fractions by integers (W16); Multiply fractions by fractions (W16); Multiplication as scaling (W16); Find the area of a rectangle with fractional side lengths (W17); Divide a fraction by an integer (W17); Divide any fraction by an integer (W17); Mixed questions with fractions (W17); Fraction of an amount (W18); Fraction of an amount - find the whole (W18); Divide a whole number by a unit fraction (W18)

### Grade 5 · Priority · D3 Number & Operations: Fractions (W14 to W19) · 1 lesson to move

- **Fractions A** (G5.NF.1, W14 to W19, 9 lessons) and **Fractions B** (G5.NF.2, W16 to W19, 10 lessons)
  - Fractions B lessons inside the Fractions A run: Multiply fractions by integers (W16); Multiply fractions by fractions (W16); Multiplication as scaling (W17); Find the area of a rectangle with fractional side lengths (W17); Divide a fraction by an integer (W17); Divide any fraction by an integer (W17); Mixed questions with fractions (W18); Fraction of an amount (W18); Fraction of an amount - find the whole (W18); Divide a whole number by a unit fraction (W19)

### Grade 5 · Essential · D3 Number & Operations: Fractions (W14 to W19) · 1 lesson to move

- **Fractions A** (G5.NF.1, W14 to W19, 8 lessons) and **Fractions B** (G5.NF.2, W16 to W18, 8 lessons)
  - Fractions B lessons inside the Fractions A run: Multiply fractions by integers (W16); Multiply fractions by fractions (W16); Multiplication as scaling (W17); Find the area of a rectangle with fractional side lengths (W17); Divide a fraction by an integer (W17); Fraction of an amount (W18); Fraction of an amount - find the whole (W18); Divide a whole number by a unit fraction (W18)

### Grade 5 · Standard · D4 Measurement & Data (W20 to W28) · 8 lessons to move

- **Converting Units** (G5.MD.1, W20 to W26, 9 lessons) and **Area, Perimeter and Volume** (G5.MD.2, W21 to W27, 12 lessons)
  - Area, Perimeter and Volume lessons inside the Converting Units run: Convert customary units of length (inches, feet, yards, miles) (W21); Shapes - same area (W21); Area and perimeter (W22); Area of a triangle (counting squares) (W22); Volume - counting cubes (W23); Volume of a cuboid (W23); Volume of composite solids (W24); Fraction line plots (W25)
  - Converting Units lessons inside the Area, Perimeter and Volume run: Calculate with metric measures (W22); Convert metric measures (W22); Metric measures (W23); Imperial measures (W26)
- **Converting Units** (G5.MD.1, W20 to W26, 9 lessons) and **Statistics** (G5.MD.3, W25 to W28, 4 lessons)
  - Statistics lessons inside the Converting Units run: Dual bar charts (W25); The mean (W25)
  - Converting Units lessons inside the Statistics run: Imperial measures (W26)
- **Converting Units** (G5.MD.1, W20 to W26, 9 lessons) and **Shape** (G5.G.1, W25 to W28, 3 lessons)
  - Shape lessons inside the Converting Units run: Measure and classify angles (W25); Calculate angles (W26)
  - Converting Units lessons inside the Shape run: Imperial measures (W26)
- **Area, Perimeter and Volume** (G5.MD.2, W21 to W27, 12 lessons) and **Statistics** (G5.MD.3, W25 to W28, 4 lessons)
  - Statistics lessons inside the Area, Perimeter and Volume run: Dual bar charts (W25); The mean (W25)
  - Area, Perimeter and Volume lessons inside the Statistics run: Fraction line plots (W25); Shapes - same area (W26); Area and perimeter (W26); Volume - counting cubes (W27); Volume of a cuboid (W27)
- **Area, Perimeter and Volume** (G5.MD.2, W21 to W27, 12 lessons) and **Shape** (G5.G.1, W25 to W28, 3 lessons)
  - Shape lessons inside the Area, Perimeter and Volume run: Measure and classify angles (W25); Calculate angles (W26)
  - Area, Perimeter and Volume lessons inside the Shape run: Shapes - same area (W26); Area and perimeter (W26); Volume - counting cubes (W27); Volume of a cuboid (W27)
- **Statistics** (G5.MD.3, W25 to W28, 4 lessons) and **Shape** (G5.G.1, W25 to W28, 3 lessons)
  - Shape lessons inside the Statistics run: Measure and classify angles (W25); Calculate angles (W26)
  - Statistics lessons inside the Shape run: Line graphs (W28); Dual bar charts (W28)

### Grade 5 · Priority · D4 Measurement & Data (W20 to W28) · 4 lessons to move

- **Converting Units** (G5.MD.1, W20 to W28, 8 lessons) and **Area, Perimeter and Volume** (G5.MD.2, W21 to W28, 9 lessons)
  - Area, Perimeter and Volume lessons inside the Converting Units run: Convert customary units of length (inches, feet, yards, miles) (W21); Area and perimeter (W22); Area of a triangle (counting squares) (W22); Volume - counting cubes (W25); Volume of a cuboid (W25); Volume of composite solids (W25); Fraction line plots (W26)
  - Converting Units lessons inside the Area, Perimeter and Volume run: Calculate with metric measures (W22); Convert metric measures (W23); Metric measures (W23); Imperial measures (W28)

### Grade 5 · Essential · D4 Measurement & Data (W20 to W28) · 2 lessons to move

- **Converting Units** (G5.MD.1, W20 to W23, 6 lessons) and **Area, Perimeter and Volume** (G5.MD.2, W21 to W28, 8 lessons)
  - Area, Perimeter and Volume lessons inside the Converting Units run: Convert customary units of length (inches, feet, yards, miles) (W21); Area and perimeter (W22)
  - Converting Units lessons inside the Area, Perimeter and Volume run: Calculate with metric measures (W22); Convert metric measures (W22); Imperial measures (W23)
