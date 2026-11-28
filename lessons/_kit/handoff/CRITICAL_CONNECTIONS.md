# Critical connections: review list

Total: 106 connections.

The critical path on the Intervention pathway is every **power standard** step (the yellow highlight on the pacing guide;
PK4 has none marked, so its Essential steps stand in) plus every **connection**: a step that a power standard step directly
requires (from the Phase 2 prerequisite chains, `strands/prereq.json`). The chains were made automatically and are not
reviewed yet, so check these. To drop a connection, remove the link from `strands/prereq.json` (or mark the step as a power
standard to keep it), then run `python3 lessons/intervention/build_pathways.py`.

## Counting and Place Value (18 connections)

| Grade | Connection step | CCSS | Needed for |
|---|---|---|---|
| PK | Identify a set | K.MD.B.3 | Sort objects to a type |
| PK | Create sorting rules | K.MD.B.3 | Compare amounts |
| PK | Double to 8 (make a double) | K.OA.A.1 | Combine 2 groups |
| PK | Bonds to 10 (3 parts) | K.OA.A.1, K.OA.A.4 | Less than, greater than, equal to |
| K | Count on from any number | K.CC.A.2 | 1 more |
| K | Fewer, more, same | K.CC.C.6 | Less than, greater than, equal to |
| K | Estimate on a number line to 20 | K.CC.A.3 | Compare numbers to 20 |
| K | Estimate on a number line to 50 | K.CC.A.2, 1.NBT.A.1 | 1 more, 1 less |
| K | Sort objects | K.MD.B.3 | Make tally charts (Statistics and Data), Interpret pictograms (1-1) (Statistics and Data), Draw pictograms (1-1) (Statistics and Data) |
| G1 | Flexibly partition numbers to 100 | 1.NBT.B.2, 2.NBT.A.1 | Represent numbers to 100, Hundreds, tens and ones, Hundreds, Partition numbers to 1,000, Partition numbers to 100 |
| G1 | Write numbers to 100 in expanded form | 1.NBT.B.2, 2.NBT.A.3 | Represent numbers to 1,000, Read and write numbers to 1,000 in words, numerals and expanded form, Flexible partitioning of numbers to 1,000 |
| G1 | 10s on the number line to 100 | 1.NBT.A.1, 2.MD.B.6 | Number line to 100 |
| G1 | Estimate numbers on a number line | 1.NBT.A.1, 2.MD.B.6 | Number line to 1,000, Estimate on a number line to 1,000, Compare objects |
| G1 | Count on to 120 | 1.NBT.A.1 | Order objects and numbers |
| G1 | Count in 2s, 5s and 10s | 1.NBT.A.1, 2.NBT.A.2 | Odd and even numbers (Multiplication, Division, Operations), Multiples of 2 (Multiplication, Division, Operations) |
| G2 | Count in 50s | 2.NBT.A.2 | Number line to 100 |
| G3 | Partition numbers to 1,000 | 2.NBT.A.1, 2.NBT.A.3 | Partition numbers to 1,000,000 |
| G3 | Number line to 1,000 | 2.MD.B.6, 2.NBT.A.1 | Read and write numbers to 1,000,000, Numbers to 1,000,000, Number line to 1,000,000, Compare and order numbers to 1,000,000, Round to the nearest 10 |

## Addition and Subtraction (12 connections)

| Grade | Connection step | CCSS | Needed for |
|---|---|---|---|
| PK | Take away | K.OA.A.1, K.OA.A.2 | How many did I take away |
| K | Number bonds to 10 | K.OA.A.4 | Bonds to 10, Bonds to 100 (tens) |
| K | Fact families - the eight facts | K.OA.A.1, 1.OA.B.3, 1.OA.B.4 | Fact families - addition and subtraction bonds within 20 |
| K | Subtraction on a number line | K.OA.A.1 | Add or subtract 1 or 2 |
| K | Add by counting on within 10 | K.OA.A.2, K.OA.A.1, K.CC.A.2 | 10 more, 10 less |
| K | Doubles | K.OA.A.1, 1.OA.C.6 | Add across a 10, Subtract across 10, Add by making 10, Add to the next 10 |
| K | Subtraction - finding the difference | K.OA.A.1, 1.OA.C.5 | Add and subtract 1s, Mixed addition and subtraction |
| K | Missing number problems | K.OA.A.1, 1.OA.D.8 | Solve one-step word problems within 20 using bar models |
| G1 | Related facts | 1.OA.B.4, 1.NBT.C.4, 1.NBT.C.6 | Add and subtract 1s |
| G1 | Add three 1-digit numbers | 1.OA.A.2, 1.OA.B.3 | Solve one-step word problems within 20 using bar models |
| G1 | Missing number problems | 1.OA.D.8 | Bonds to 100 (tens) |
| G2 | Add up to four two-digit numbers | 2.NBT.B.6 | Apply number bonds within 10 |

## Multiplication, Division, Operations (25 connections)

| Grade | Connection step | CCSS | Needed for |
|---|---|---|---|
| PK | Explore sharing | K.CC.B.5 | Sharing |
| PK | Explore grouping | K.CC.B.5 | Grouping |
| PK | Even and odd sharing | K.OA.A.3 | Introduction to parts and whole (Fractions, Decimals and Percentages), Recognize a half (Fractions, Decimals and Percentages), Recognize a quarter (Fractions, Decimals and Percentages), Equal and unequal parts (Fractions, Decimals and Percentages), Find a half (Fractions, Decimals and Percentages), Unit fractions (Fractions, Decimals and Percentages), Find a quarter (Fractions, Decimals and Percentages), Find the whole (Fractions, Decimals and Percentages), Recognize three quarters (Fractions, Decimals and Percentages) |
| G2 | Multiples of 10 | 2.NBT.A.2, 3.NBT.A.3 | 11 times-table and division facts |
| G2 | Multiplication - equal groups | 2.OA.C.4, 3.OA.A.1 | Correspondence problems |
| G2 | Use arrays | 2.OA.C.4 | Multiples of 2 |
| G2 | The 3 times table | 2.OA.C.4, 3.OA.C.7 | Multiples of 3, The 3, 6 and 9 times-tables, Multiply and divide by 9, 6 times-table and division facts, Multiply and divide by 6, 9 times-table and division facts |
| G2 | Multiply by 4 | 2.OA.C.4, 3.OA.A.1, 3.OA.C.7 | Odd and even numbers |
| G2 | The 4 times-table | 2.OA.C.4, 3.OA.C.7 | 12 times-table and division facts |
| G2 | Reasoning about multiplication | 2.OA.C.4, 3.OA.B.5 | Multiply and divide by 7, 7 times-table and division facts |
| G3 | Properties of multiplication: commutative, identity and distributive | 3.OA.B.5 | Multiply a 2-digit number by a 2-digit number (area model), Multiply up to a 4-digit number by a 1-digit number |
| G3 | Two-step word problems with the four operations | 3.OA.D.8 | Multi-step word problems: divide and interpret the remainder, Solve problems with multiplication and division, Solve problems with multiplication |
| G3 | Use factor pairs | 3.OA.B.5, 4.OA.B.4 | Correspondence problems |
| G3 | Multiply by 10 | 3.NBT.A.3 | Divide by 10, 100 and 1,000, Multiply a 2-digit number by a 2-digit number, Multiply by 10, 100 and 1,000 |
| G4 | Short division | 4.NBT.B.6 | Short division |
| G4 | Divide a 4-digit number by a 1-digit number | 4.NBT.B.6 | Introduction to long division |
| G4 | Divide with remainders | 4.NBT.B.6 | Long division with remainders |
| G4 | Efficient division | 4.NBT.B.6 | Solve problems with multiplication |
| G4 | Factors | 4.OA.B.4 | Division using factors |
| G4 | Follow a given rule to extend a number pattern | 4.OA.C.5 | 1-step function machines, 2-step function machines, Generate two sequences using two different rules, Form ordered pairs from corresponding terms |
| G4 | Multiples of 10, 100 and 1,000 | 4.OA.B.4 | Multiplicative comparison: times as many |
| G4 | Multiplicative comparison word problems: how many times as many? (unknown multiplier) | 4.OA.A.2 | Multi-step word problems: divide and interpret the remainder |
| G5 | Add and subtract integers | 4.NBT.B.4 | Multiply up to a 4-digit number by a 2-digit number |
| G5 | Common multiples | 4.OA.B.4, 6.NS.B.4 | Mental calculations and estimation |
| G5 | Solve multi-step problems | 4.OA.A.3 | Order of operations |

## Fractions, Decimals and Percentages (8 connections)

| Grade | Connection step | CCSS | Needed for |
|---|---|---|---|
| G3 | Equivalent fraction families | 3.NF.A.3.B, 4.NF.A.1 | Recognize equivalent fractions, Find fractions equivalent to a non-unit fraction, Find fractions equivalent to a unit fraction |
| G3 | Fractions on a number line | 3.NF.A.2 | Subtract two mixed numbers, Add two mixed numbers, Add and subtract fractions with the same denominator, Subtract from a mixed number, Order fractions less than 1, Decompose a fraction into a sum of fractions (equations and drawings), Subtract fractions, Compare and order fractions greater than 1, Add fractions within 1, Add fractions with total greater than 1, Add to a mixed number, Compare fractions less than 1 |
| G4 | Equivalent fractions and decimals | 4.NF.C.6 | Decimal and fraction equivalents |
| G4 | Thousandths as decimals | 4.NBT.A.1, 5.NBT.A.3 | Divide by a decimal, Multiply and divide decimals in context, Multiply decimals by decimals, Add and subtract decimals, Divide decimals by integers, Multiply decimals by integers |
| G4 | Thousandths on a place value chart | 4.NBT.A.1, 5.NBT.A.3 | Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left, Place value - integers and decimals, Place value within 1 |
| G4 | Round to 1 decimal place | 5.NBT.A.4 | Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern |
| G5 | Round decimals | 5.NBT.A.4 | Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern |
| G5 | Divide any fraction by an integer | 5.NF.B.7 | Mixed questions with fractions |

## Measurement (23 connections)

| Grade | Connection step | CCSS | Needed for |
|---|---|---|---|
| PK | Compare capacity | K.MD.A.2 | Compare mass |
| PK | Find a balance | K.MD.A.2 | Explore capacity |
| PK | Explore length | K.MD.A.1 | Compare length |
| K | Sort into categories, count each group and find the total | K.MD.B.3, K.CC.B.5 | Compare lengths and heights |
| K | Heavier and lighter | K.MD.A.1, K.MD.A.2 | Measure mass |
| K | Compare mass | K.MD.A.2 | Full and empty |
| K | Compare volume | K.MD.A.2 | Measure capacity |
| K | Months of the year | K.CC.A.1 | O'clock and half past, Hours in a day, Minutes in an hour |
| G2 | Compare lengths | 2.MD.A.4 | Add lengths |
| G2 | Measure lengths of a set of objects to the nearest whole unit | 2.MD.D.9 | Partition shapes into equal areas |
| G2 | Show measurement data on a line plot | 2.MD.D.9 | Solve 'longer by' problems using bar models, Build a line plot from inch measurements |
| G2 | Read time on a digital clock | 2.MD.C.7 | Convert between analogue and digital times |
| G2 | Years, months and days | 2.MD.C.7 | Years, months, weeks and days |
| G2 | Days and hours | 2.MD.C.7 | Convert to the 24 hour clock, Convert from the 24 hour clock |
| G2 | Minutes and seconds | 2.MD.C.7 | Hours, minutes and seconds |
| G3 | Count squares | 3.MD.C.6, 2.G.A.2 | Make shapes |
| G3 | Perimeter of polygons | 3.MD.D.8 | Measure to the half and quarter inch |
| G3 | Convert between pounds and pence | 2.MD.C.8, 4.MD.A.1 | Kilograms and kilometers, Customary length and weight - inches, feet, yards, ounces and pounds, Customary capacity: cups, pints, quarts and gallons, Convert between metric and imperial units, Convert units of time, Millimeters and milliliters, Convert units of length |
| G3 | Calculate with money (US: dollars & cents) | 3.OA.D.8, 4.MD.A.2 | Calculate with timetables |
| G3 | Solve problems with money (US: dollars & cents) | 2.MD.C.8, 4.MD.A.2 | Measurement word problems: distance, time, mass, money and capacity |
| G4 | Line plots with fractions | 4.MD.B.4 | Kilograms and kilometers |
| G4 | Estimate capacity | 3.MD.A.2 | Volume of composite solids, Volume of a cuboid |
| G5 | Volume - counting cubes | 5.MD.C.3, 5.MD.C.4 | Volume of a cuboid |

## Geometry (15 connections)

| Grade | Connection step | CCSS | Needed for |
|---|---|---|---|
| PK | Shapes in the environment | K.G.A.1 | Describe position |
| PK | Combine shapes with 4 sides | K.G.B.6 | My day and night |
| PK | Use 3-D shapes for tasks | K.G.B.4 | Copy and continue patterns |
| PK | Manipulate shapes | K.G.B.6 | Compose shapes |
| PK | Explain shape arrangements | K.G.B.6 | Decompose shapes |
| PK | Replicate and build scenes and constructions | K.G.B.5 | Describe positions |
| K | Build and draw shapes | K.G.B.5 | Draw 2D shapes |
| K | Sort 2D shapes | K.G.A.2, K.G.B.4 | Sort 2D shapes, Count sides on 2D shapes, Sort 3D shapes, Compose and recompose shapes, Count vertices on 2D shapes |
| K | Patterns with 2D and 3D shapes | K.G.A.2 | Count edges on 3D shapes, Recognize 2D and 3D shapes, Count faces on 3D shapes, Count vertices on 3D shapes |
| G1 | Describe turns | K.G.A.1 | Turns and angles |
| G1 | Describe movement and turns | K.G.A.1 | Shape patterns with turns |
| G4 | Understand and use degrees | 4.MD.C.5 | Classify angles |
| G4 | Measure angles up to 180° | 4.MD.C.6 | Draw lines and angles accurately |
| G4 | Estimate angles | 4.MD.C.6 | Lengths and angles in shapes |
| G5 | Draw shapes accurately | 4.G.A.1, 4.MD.C.6 | Classify two-dimensional figures in a hierarchy |

## Statistics and Data (5 connections)

| Grade | Connection step | CCSS | Needed for |
|---|---|---|---|
| G1 | Block diagrams | 1.MD.C.4, 2.MD.D.10 | Draw pictograms (1-1) |
| G2 | Draw pictograms | 2.MD.D.10 | Interpret bar charts |
| G2 | Two-way tables | 2.MD.D.10 | Comparison, sum and difference |
| G4 | Angles are additive: find an unknown angle in a decomposed angle | 4.MD.C.7 | Two-way tables |
| G5 | The mean | 5.MD.B.2 | Line graphs |
