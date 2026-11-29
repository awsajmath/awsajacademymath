# Critical connections: review list

Total: 77 connections.

The critical path on the Intervention pathway is every **power standard** step (the yellow highlight on the pacing guide;
PK4 has none marked, so its Essential steps stand in) plus every **connection**: a step that a power standard step directly
requires (from the Phase 2 prerequisite chains, `strands/prereq.json`). The chains were made automatically and are not
reviewed yet, so check these. To drop a connection, remove the link from `strands/prereq.json` (or mark the step as a power
standard to keep it), then run `python3 lessons/intervention/build_pathways.py`.

## Counting and Place Value (15 connections)

| Grade | Connection step | CCSS | Needed for |
|---|---|---|---|
| PK | Identify a set | K.MD.B.3 | Sort objects to a type |
| K | Count on from any number | K.CC.A.2 | 1 more |
| K | Fewer, more, same | K.CC.C.6 | Less than, greater than, equal to |
| K | Sort objects | K.MD.B.3 | Make tally charts (Statistics and Data), Interpret pictograms (1-1) (Statistics and Data), Draw pictograms (1-1) (Statistics and Data) |
| G1 | Recognize tens and ones | 1.NBT.B.2 | Compare objects |
| G1 | Flexibly partition numbers to 100 | 1.NBT.B.2, 2.NBT.A.1 | Hundreds, tens and ones, Partition numbers to 100, Represent numbers to 100, Hundreds, Partition numbers to 1,000 |
| G1 | Write numbers to 100 in expanded form | 1.NBT.B.2, 2.NBT.A.3 | Read and write numbers to 1,000 in words, numerals and expanded form, Flexible partitioning of numbers to 1,000, Represent numbers to 1,000 |
| G1 | 10s on the number line to 100 | 1.NBT.A.1, 2.MD.B.6 | Number line to 100 |
| G1 | 10s and 1s on the number line to 100 | 1.NBT.A.1, 2.MD.B.6 | Add and subtract within 100 on a number line (jumps of tens and ones) (Measurement) |
| G1 | Estimate numbers on a number line | 1.NBT.A.1, 2.MD.B.6 | Number line to 1,000, Estimate on a number line to 1,000 |
| G1 | Count on to 120 | 1.NBT.A.1 | Order objects and numbers |
| G1 | Count in 2s, 5s and 10s | 1.NBT.A.1, 2.NBT.A.2 | Odd and even numbers (Multiplication, Division, Operations), Minutes in an hour (Measurement), Riyals and dirhams (Measurement), Multiples of 2 (Multiplication, Division, Operations) |
| G3 | Represent numbers to 1,000 | 2.NBT.A.1, 2.NBT.A.3 | Numbers to 10,000, Read and write numbers to 1,000,000, Numbers to 1,000,000, Numbers to 100,000 |
| G3 | Partition numbers to 1,000 | 2.NBT.A.1, 2.NBT.A.3 | 10 / 100 / 1,000 / 10,000 / 100,000 more or less, Partition numbers to 1,000,000 |
| G3 | Number line to 1,000 | 2.MD.B.6, 2.NBT.A.1 | Round to the nearest 10, Compare and order numbers to 100,000, Compare and order numbers to 1,000,000, Number line to 1,000,000 |

## Addition and Subtraction (9 connections)

| Grade | Connection step | CCSS | Needed for |
|---|---|---|---|
| PK | Take away | K.OA.A.1, K.OA.A.2 | How many did I take away |
| K | Number bonds to 10 | K.OA.A.4 | Add across a 10, Bonds to 100 (tens), Subtract across 10, Add to the next 10, Bonds to 10, Add by making 10 |
| K | Fact families - the eight facts | K.OA.A.1, 1.OA.B.3, 1.OA.B.4 | Fact families - addition and subtraction bonds within 20 |
| K | Subtraction on a number line | K.OA.A.1 | Add or subtract 1 or 2 |
| K | Add by counting on within 10 | K.OA.A.2, K.OA.A.1, K.CC.A.2 | Add and subtract 1s |
| K | Subtraction - counting back | K.OA.A.2, K.OA.A.1 | Add and subtract 1s |
| K | Subtraction - finding the difference | K.OA.A.1, 1.OA.C.5 | Mixed addition and subtraction |
| K | Missing number problems | K.OA.A.1, 1.OA.D.8 | Solve one-step word problems within 20 using bar models |
| G1 | Related facts | 1.OA.B.4, 1.NBT.C.4, 1.NBT.C.6 | Add and subtract 1s |

## Multiplication, Division, Operations (16 connections)

| Grade | Connection step | CCSS | Needed for |
|---|---|---|---|
| PK | Explore sharing | K.CC.B.5 | Sharing |
| PK | Explore grouping | K.CC.B.5 | Grouping |
| PK | Even and odd sharing | K.OA.A.3 | Find a half (Fractions, Decimals and Percentages) |
| G2 | Multiples of 10 | 2.NBT.A.2, 3.NBT.A.3 | 12 times-table and division facts, 11 times-table and division facts |
| G2 | Multiplication - equal groups | 2.OA.C.4, 3.OA.A.1 | Correspondence problems, Multiples of 2 |
| G2 | The 3 times table | 2.OA.C.4, 3.OA.C.7 | 9 times-table and division facts, Multiples of 3, 6 times-table and division facts, Multiply and divide by 9, Multiply and divide by 6, The 3, 6 and 9 times-tables |
| G2 | Reasoning about multiplication | 2.OA.C.4, 3.OA.B.5 | 7 times-table and division facts, Multiply and divide by 7 |
| G3 | Properties of multiplication: commutative, identity and distributive | 3.OA.B.5 | Multiply up to a 4-digit number by a 1-digit number, Multiply a 2-digit number by a 2-digit number (area model) |
| G3 | Two-step word problems with the four operations | 3.OA.D.8 | Multi-step word problems: divide and interpret the remainder, Solve problems with multiplication, Solve problems with multiplication and division |
| G3 | Multiply by 10 | 3.NBT.A.3 | Multiply by 10, 100 and 1,000, Multiply a 2-digit number by a 2-digit number, Divide by 10, 100 and 1,000, Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) (Counting and Place Value), Place value: 10 times and one tenth of a digit's value (Counting and Place Value), Powers of 10 (Counting and Place Value) |
| G4 | Short division | 4.NBT.B.6 | Short division |
| G4 | Divide a 4-digit number by a 1-digit number | 4.NBT.B.6 | Introduction to long division |
| G4 | Divide with remainders | 4.NBT.B.6 | Multi-step word problems: divide and interpret the remainder, Long division with remainders |
| G4 | Factors | 4.OA.B.4 | Division using factors |
| G4 | Follow a given rule to extend a number pattern | 4.OA.C.5 | Form ordered pairs from corresponding terms, Generate two sequences using two different rules, 2-step function machines, 1-step function machines |
| G5 | Solve multi-step problems | 4.OA.A.3 | Order of operations |

## Fractions, Decimals and Percentages (6 connections)

| Grade | Connection step | CCSS | Needed for |
|---|---|---|---|
| G3 | Equivalent fraction families | 3.NF.A.3.B, 4.NF.A.1 | Add fractions within 1, Find fractions equivalent to a non-unit fraction, Find fractions equivalent to a unit fraction, Subtract fractions, Recognize equivalent fractions |
| G3 | Fractions on a number line | 3.NF.A.2 | Order fractions less than 1, Compare fractions less than 1, Measure to the half and quarter inch (Measurement), Add and subtract fractions with the same denominator, Decompose a fraction into a sum of fractions (equations and drawings), Compare and order fractions greater than 1 |
| G4 | Equivalent fractions and decimals | 4.NF.C.6 | Decimal and fraction equivalents |
| G4 | Thousandths as decimals | 4.NBT.A.1, 5.NBT.A.3 | Divide by a decimal, Add and subtract decimals, Divide decimals by integers, Multiply and divide decimals in context, Multiply decimals by integers, Multiply decimals by decimals |
| G4 | Thousandths on a place value chart | 4.NBT.A.1, 5.NBT.A.3 | Place value - integers and decimals, Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left, Place value within 1, Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern |
| G5 | Divide any fraction by an integer | 5.NF.B.7 | Mixed questions with fractions |

## Measurement (16 connections)

| Grade | Connection step | CCSS | Needed for |
|---|---|---|---|
| PK | Compare capacity | K.MD.A.2 | Explore capacity |
| PK | Explore length | K.MD.A.1 | Compare length |
| K | Heavier and lighter | K.MD.A.1, K.MD.A.2 | Measure mass |
| K | Compare volume | K.MD.A.2 | Measure capacity |
| G2 | Compare lengths | 2.MD.A.4 | Solve 'longer by' problems using bar models |
| G2 | Show measurement data on a line plot | 2.MD.D.9 | Build a line plot from inch measurements |
| G2 | Read time on a digital clock | 2.MD.C.7 | Convert between analogue and digital times |
| G2 | Years, months and days | 2.MD.C.7 | Years, months, weeks and days |
| G2 | Days and hours | 2.MD.C.7 | Convert from the 24 hour clock, Convert to the 24 hour clock |
| G2 | Minutes and seconds | 2.MD.C.7 | Hours, minutes and seconds |
| G3 | Count squares | 3.MD.C.6, 2.G.A.2 | Make shapes |
| G3 | Measure and estimate mass and liquid volume (g, kg, ml, l) | 3.MD.A.2 | Kilograms and kilometers, Millimeters and milliliters |
| G3 | Solve problems with money (US: dollars & cents) | 2.MD.C.8, 4.MD.A.2 | Measurement word problems: distance, time, mass, money and capacity |
| G4 | Area of rectangles | 4.MD.A.3, 3.MD.C.7 | Volume of a cuboid |
| G4 | Area of compound shapes | 4.MD.A.3 | Volume of composite solids |
| G5 | Volume - counting cubes | 5.MD.C.3, 5.MD.C.4 | Volume of a cuboid |

## Geometry (14 connections)

| Grade | Connection step | CCSS | Needed for |
|---|---|---|---|
| PK | Manipulate shapes | K.G.B.6 | Compose shapes |
| PK | Explain shape arrangements | K.G.B.6 | Decompose shapes |
| K | Recognize and name 3D shapes | K.G.A.2, K.G.A.3 | Count faces on 3D shapes, Count vertices on 3D shapes, Count edges on 3D shapes |
| K | Recognize and name 2D shapes | K.G.A.2, K.G.A.3 | Recognize 2D and 3D shapes |
| K | Build and draw shapes | K.G.B.5 | Draw 2D shapes |
| K | Compose shapes from smaller shapes | K.G.B.6 | Compose and recompose shapes |
| K | Sort 2D shapes | K.G.A.2, K.G.B.4 | Count vertices on 2D shapes, Count sides on 2D shapes, Sort 2D shapes |
| K | Sort 3-D shapes | K.G.A.2, K.G.A.3, K.G.B.4 | Sort 3D shapes |
| G1 | Describe turns | K.G.A.1 | Right angles, Turns and angles |
| G1 | Describe movement and turns | K.G.A.1 | Shape patterns with turns |
| G4 | Understand and use degrees | 4.MD.C.5 | Classify angles |
| G4 | Measure angles up to 180° | 4.MD.C.6 | Draw lines and angles accurately, Lengths and angles in shapes |
| G4 | Estimate angles | 4.MD.C.6 | Lengths and angles in shapes |
| G4 | Angles are additive: find an unknown angle in a decomposed angle | 4.MD.C.7 | Lengths and angles in shapes |

## Statistics and Data (1 connections)

| Grade | Connection step | CCSS | Needed for |
|---|---|---|---|
| G1 | Block diagrams | 1.MD.C.4, 2.MD.D.10 | Interpret bar charts |
