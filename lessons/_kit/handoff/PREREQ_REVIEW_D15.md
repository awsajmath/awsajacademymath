# Prerequisite review D15: Intervention pathway critical links

Task D15. Reviewed every connection on the critical path (CRITICAL_CONNECTIONS.md, 106 before this review) and every prerequisite link that feeds a critical step (608 links), against the CCSS K-5 progressions (Counting and Cardinality, Operations and Algebraic Thinking, Number and Operations in Base Ten, Number and Operations Fractions, Measurement and Data, Geometry) and the lessons themselves (`lessons/_kit/defs/`). Each link is marked KEEP, DROP (with the reason) or MISSING (a real prerequisite that was not linked, often in another strand).

Files changed: `lessons/_kit/strands/prereq.json` (only `requires` and `requires_kind`; added links have kind `review-d15`), `lessons/intervention/pathways.json` (rebuilt with `build_pathways.py`), `lessons/_kit/handoff/CRITICAL_CONNECTIONS.md` (regenerated in the same format; the generator reproduces the old file byte for byte from the old pathways.json).

## Summary

- 116 links dropped, 104 links added (MISSING), on 118 steps, in two rounds: round 1 (28 Nov, 105 steps) and round 2 (29 Nov, 14 steps, after the lead answered: weak keeps rechecked against the lessons, misfiled steps moved). No cycles.
- 5 steps moved to their content strand (round 2): G4 Angles are additive: find an unknown angle in a decomposed angle to Geometry; PK My day and night to Measurement; PK Explore simple patterns to Geometry; PK Copy and continue simple patterns to Geometry; PK Create simple patterns to Geometry.
- Made permanent in `build_prereq.py` (round 2): the links in `REVIEW_D15`, the strand moves in `STRAND_D15`, and a G4 Position and direction step in `EXTRA_TO_BUILD`. A rerun now reproduces every reviewed link.
- Connections: 106 before, 77 after.
- The pattern behind most drops: the Phase 2 script linked each step to the step before it in the same pacing unit (`wrm-order`) and to the best title or code match in the grade below (`cross-grade`). Where a unit mixes topics (money then measurement, data then length, capacity then mass) or the grade below has no lesson of that kind, the link was to an unrelated step. The flagged ones are all dropped: Even and odd sharing is kept only for Find a half (that lesson halves an amount by sharing into 2 groups); money conversion no longer feeds any measurement conversion; cross-strand links are kept only where the progression supports them, and several real cross-strand prerequisites were added.

## Counts per strand

| Strand | Critical steps before | Critical steps after | Connections before | Connections after | Links feeding critical steps before | after | Dropped | Added |
|---|---|---|---|---|---|---|---|---|
| Counting and Place Value | 102 | 102 | 18 | 15 | 151 | 150 | 22 | 21 |
| Addition and Subtraction | 54 | 54 | 12 | 9 | 99 | 99 | 15 | 15 |
| Multiplication, Division, Operations | 52 | 52 | 25 | 16 | 92 | 88 | 9 | 5 |
| Fractions, Decimals and Percentages | 45 | 45 | 8 | 6 | 84 | 81 | 19 | 16 |
| Measurement | 59 | 58 | 23 | 16 | 99 | 94 | 29 | 27 |
| Geometry | 42 | 43 | 15 | 14 | 63 | 63 | 17 | 14 |
| Statistics and Data | 12 | 12 | 5 | 1 | 20 | 21 | 5 | 6 |
| Total | 366 | 366 | 106 | 77 | 608 | 596 | 116 | 104 |

Critical steps come from the pacing guide; the only change is the 5 steps moved to another strand (round 2): Angles are additive (G4) from Statistics to Geometry, PK Explore simple patterns and Copy and continue simple patterns from Measurement to Geometry, PK My day and night from Geometry to Measurement.

"Links feeding critical steps" counts every `requires` link of a critical step, within the strand or not.

Connections that left the critical path, and steps that joined it as new connections:

- **Counting and Place Value**. Left: G2 Count in 50s; K Estimate on a number line to 20; K Estimate on a number line to 50; PK Bonds to 10 (3 parts); PK Create sorting rules; PK Double to 8 (make a double). Joined: G1 10s and 1s on the number line to 100; G1 Recognize tens and ones; G3 Represent numbers to 1,000.
- **Addition and Subtraction**. Left: G1 Add three 1-digit numbers; G1 Missing number problems; G2 Add up to four two-digit numbers; K Doubles. Joined: K Subtraction - counting back.
- **Multiplication, Division, Operations**. Left: G2 Multiply by 4; G2 The 4 times-table; G2 Use arrays; G3 Use factor pairs; G4 Efficient division; G4 Multiples of 10, 100 and 1,000; G4 Multiplicative comparison word problems: how many times as many? (unknown multiplier); G5 Add and subtract integers; G5 Common multiples. Joined: none.
- **Fractions, Decimals and Percentages**. Left: G4 Round to 1 decimal place; G5 Round decimals. Joined: none.
- **Measurement**. Left: G2 Measure lengths of a set of objects to the nearest whole unit; G3 Calculate with money (US: dollars & cents); G3 Convert between pounds and pence; G3 Perimeter of polygons; G4 Estimate capacity; G4 Line plots with fractions; K Compare mass; K Months of the year; K Sort into categories, count each group and find the total; PK Find a balance. Joined: G3 Measure and estimate mass and liquid volume (g, kg, ml, l); G4 Area of compound shapes; G4 Area of rectangles.
- **Geometry**. Left: G5 Draw shapes accurately; K Patterns with 2D and 3D shapes; PK Combine shapes with 4 sides; PK Replicate and build scenes and constructions; PK Shapes in the environment; PK Use 3-D shapes for tasks. Joined: K Compose shapes from smaller shapes; K Recognize and name 2D shapes; K Recognize and name 3D shapes; K Sort 3-D shapes.
- **Statistics and Data**. Left: G2 Draw pictograms; G2 Two-way tables; G5 The mean. Joined: none.

## Every change, with its reason

Grade and title of the step, then what was dropped and what was added. Slugs are in the appendix tables.

### Counting and Place Value

| Step | DROP | MISSING (added) | Reason |
|---|---|---|---|
| PK Compare amounts | PK Create sorting rules | PK Match objects | Comparing amounts (K.CC.C.6) is done by one-to-one matching or counting (CC progression); making up sorting rules is not needed. Match objects is the matching step. |
| PK Combine 2 groups | PK Double to 8 (make a double) | PK Composition of 6, 7 and 8 | Combining two groups (K.OA.A.1, put together) rests on composing numbers from parts, not on doubles; a double is a special case taught alongside, not before. |
| K Less than, greater than, equal to | PK Bonds to 10 (3 parts) | PK Compare numbers to 10 | Three-part bonds to 10 have nothing to do with comparison symbols. The PK step that compares numbers to 10 (K.CC.C.6/7) is the real precursor. |
| K 1 more | PK 1 less | PK 1 more | K 1 more builds on PK 1 more, not PK 1 less (same idea, same direction). |
| K Count backwards within 10 | PK Build numbers beyond 10 (10 -13) | PK 1 less | Counting back within 10 builds on 1 less (each number back is one less), not on building teen numbers. |
| K Order objects and numbers | PK Match objects | PK Compare numbers to 10 | Ordering numbers needs comparing numbers; matching objects is a sorting step. |
| K Compare numbers to 20 | K Estimate on a number line to 20 | K Count within 20 | Comparing numerals to 20 (K.CC.C.7) rests on knowing the count sequence to 20 (later in the count = more). Estimating a position on a number line is not needed. |
| K 1 more, 1 less | K Estimate on a number line to 50 | K Count from 20 to 50 | 1 more and 1 less within 50 needs the count sequence to 50 (K.CC.A.1/2), not estimation. |
| G1 Compare objects | G1 Estimate numbers on a number line | G1 Recognize tens and ones | 1.NBT.B.3 compares two-digit numbers "based on meanings of the tens and ones digits": tens and ones is the prerequisite, estimation is not. |
| G2 Number line to 100 | G2 Count in 50s | - | Counting in 50s is not needed for a 0 to 100 number line (2.NBT.A.2 skip counts in 5s, 10s and 100s); 10s on the number line to 100 (kept) is the real precursor. |
| G3 Round to the nearest 100 | G2 Number line to 100 | G2 Number line to 1,000 | Rounding 3-digit numbers to the nearest 100 uses a 0 to 1,000 number line, not 0 to 100. |
| G4 Numbers to 10,000 | G3 Round to the nearest 10, 100 or 1,000 | G3 Represent numbers to 1,000 | Place value to 10,000 (4.NBT.A.2) extends place value to 1,000 (2.NBT.A.1/3); rounding is not needed. |
| G4 Numbers to 100,000 | G3 Round to the nearest 10, 100 or 1,000 | G3 Represent numbers to 1,000 | As above: place value, not rounding. |
| G4 Numbers to 1,000,000 | G3 Number line to 1,000 | G3 Represent numbers to 1,000 | Reading and representing numbers to 1,000,000 extends place value to 1,000; the number line is not the prerequisite. |
| G4 Read and write numbers to 1,000,000 | G3 Number line to 1,000 | G3 Represent numbers to 1,000 | Reading and writing numbers extends reading and writing to 1,000 (2.NBT.A.3, in G3 Represent numbers to 1,000). |
| G4 Compare and order numbers to 100,000 | G3 Round to the nearest 10, 100 or 1,000 | G3 Number line to 1,000 | Comparing and ordering (4.NBT.A.2) uses place value and the number line; rounding is not needed. |
| G4 Powers of 10 | G3 Round to the nearest 10 | G3 Multiply by 10 (Multiplication, Division, Operations) | Powers of 10 (4.NBT.A.1: a digit is ten times the place to its right) builds on multiplying by 10 (3.NBT.A.3), not rounding. Cross-strand. |
| G4 10 / 100 / 1,000 / 10,000 / 100,000 more or less | G3 Round to the nearest 10, 100 or 1,000 | G3 Partition numbers to 1,000 | 10/100/1,000 more or less changes one digit: partitioning by place value is the prerequisite, not rounding. |
| G4 Place value: 10 times and one tenth of a digit's value | G3 Round to the nearest 10 | G3 Multiply by 10 (Multiplication, Division, Operations) | 10 times a digit's value (4.NBT.A.1) builds on multiplying by 10 (3.NBT.A.3). Cross-strand. |
| G4 Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) | G3 Round to the nearest 10 | G3 Multiply by 10 (Multiplication, Division, Operations) | Missing cross-strand prerequisite: 4.NBT.B.5/6 with multiples of 10 builds on 3.NBT.A.3 (multiply one-digit numbers by multiples of 10). Rounding is not needed. |
| G5 Numbers to 10,000,000 | G4 Numbers to 10,000 | G4 Numbers to 1,000,000 | Numbers to 10,000,000 extends numbers to 1,000,000, the last G4 step, not numbers to 10,000. |
| G5 Number line to 10,000,000 | G4 Place value: 10 times and one tenth of a digit's value | G4 Number line to 1,000,000 | A number line to 10,000,000 extends the number line to 1,000,000. |

### Addition and Subtraction

| Step | DROP | MISSING (added) | Reason |
|---|---|---|---|
| G1 Add by making 10 | K Doubles | K Number bonds to 10 | Making 10 (1.OA.C.6) needs bonds to 10 (K.OA.A.4), not doubles. Doubles is a separate strategy. |
| G1 Add to the next 10 | K Doubles | K Number bonds to 10 | Adding to the next 10 is a bond to 10. |
| G1 Add across a 10 | K Doubles | K Number bonds to 10 | Crossing 10 by bridging (make 10, then add the rest) needs bonds to 10. |
| G1 Subtract across 10 | K Doubles | K Number bonds to 10 | Subtracting across 10 (decompose to 10) needs bonds to 10. |
| G1 Add and subtract 1s | K Subtraction - finding the difference | K Add by counting on within 10; K Subtraction - counting back | 1.OA.C.5 relates counting to addition and subtraction: counting on and counting back are the prerequisites. Finding the difference (comparison) is kept only for Mixed addition and subtraction. |
| G1 10 more, 10 less | K Add by counting on within 10 | K Partition into tens and ones (Counting and Place Value) | 10 more and 10 less "without having to count" (1.NBT.C.5) needs tens and ones, not counting on in ones. Cross-strand. |
| G1 Solve one-step word problems within 20 using bar models | G1 Add three 1-digit numbers | G1 Fact families - addition and subtraction bonds within 20 | Adding three numbers (1.OA.A.2) is not needed for one-step problems; part-whole fact families (the bar model's whole and parts) are. |
| G1 Add and subtract 10s | K Add and subtract within 5 written vertically (column form) | K Tens to 100 (Counting and Place Value) | Adding and subtracting multiples of 10 (1.NBT.C.4/6) needs tens as units (count in tens to 100). Cross-strand. |
| G1 Add two 2-digit numbers (not across a 10) | K Add or subtract 1 or 2 | K Partition into tens and ones (Counting and Place Value) | Adding two 2-digit numbers adds tens and tens, ones and ones: tens and ones is the prerequisite. Cross-strand. |
| G1 Add two 2-digit numbers (across a 10) | K Add or subtract 1 or 2 | K Partition into tens and ones (Counting and Place Value) | As above. |
| G2 Add and subtract 100s | G1 Mixed addition and subtraction | G1 Add and subtract 10s | Adding 100s extends adding 10s (unit thinking), not mixed word problems. |
| G2 Apply number bonds within 10 | G2 Add up to four two-digit numbers | - | Adding four 2-digit numbers is harder than and not needed for applying bonds within 10 (2.OA.B.2); Bonds to 10 (kept) is the prerequisite. |
| G3 Add two 4-digit numbers - more than one exchange | G2 Inverse operations | G2 Add two numbers (across a 100) | More than one exchange builds on adding with exchanges across 10 and 100 in G2. |
| G3 Subtract two 3-digit numbers - more than one exchange | G2 Inverse operations | G2 Subtract two numbers (across a 100) | As above, for subtraction. |
| G1 Bonds to 100 (tens) | G1 Missing number problems | K Tens to 100 (Counting and Place Value) | The lesson turns bonds to 10 into bonds to 100 in tens ("Same digits. Now they are tens"): bonds to 10 (kept) and counting in tens are the prerequisites, not missing number problems. Cross-strand. |

### Multiplication, Division, Operations

| Step | DROP | MISSING (added) | Reason |
|---|---|---|---|
| G2 Multiples of 2 | G2 Use arrays | G2 Multiplication - equal groups | Multiples of 2 need equal groups and counting in 2s (kept); arrays are another model, not a prerequisite. |
| G2 Odd and even numbers | G2 Multiply by 4 | - | Odd and even (2.OA.C.3: pair objects or count by 2s) does not need the 4 times table; Count in 2s, 5s and 10s (kept) is the prerequisite. |
| G3 Correspondence problems | G3 Use factor pairs | - | Correspondence (for each, how many combinations) builds on equal groups (kept), not factor pairs. |
| G4 Multiplicative comparison: times as many | G4 Multiples of 10, 100 and 1,000 | - | Multiplicative comparison (4.OA.A.1) is about the meaning of multiplication; multiples of 10, 100 and 1,000 are not needed. |
| G4 Solve problems with multiplication | G4 Efficient division | G4 Multiply up to a 4-digit number by a 1-digit number | Solving multiplication problems needs written multiplication, not efficient division. |
| G4 Multi-step word problems: divide and interpret the remainder | G4 Multiplicative comparison word problems: how many times as many? (unknown multiplier) | G4 Divide with remainders | Interpreting the remainder (4.OA.A.3) needs division with remainders; the comparison lesson is not the prerequisite. |
| G5 Multiply up to a 4-digit number by a 2-digit number | G5 Add and subtract integers | - | The previous lesson on the pacing, not a prerequisite. 2-digit by 2-digit multiplication (kept) is. |
| G5 Mental calculations and estimation | G5 Common multiples | - | Common multiples are not needed for mental calculation and estimation; Round to check answers (kept) is. |
| G3 12 times-table and division facts | G2 The 4 times-table | G2 Multiples of 10; G2 Multiples of 2 | The lesson partitions 12 into 10 and 2 ("Each 12 is 1 ten and 2 ones"): the 10 and 2 times tables are the prerequisites, not the 4 times-table. |

### Fractions, Decimals and Percentages

| Step | DROP | MISSING (added) | Reason |
|---|---|---|---|
| G1 Introduction to parts and whole | PK Even and odd sharing (Multiplication, Division, Operations) | PK Composition to 10 (Counting and Place Value) | The lesson is parts joining to make a whole; PK composition (K.OA.A.3) is that idea. Odd and even is not needed. Cross-strand. |
| G1 Equal and unequal parts | PK Even and odd sharing (Multiplication, Division, Operations) | PK Sharing (Multiplication, Division, Operations) | Equal and unequal parts needs fair (equal) sharing in general, not odd and even. |
| G1 Recognize a half | PK Even and odd sharing (Multiplication, Division, Operations) | - | Recognizing a half of a shape or object (1.G.A.3) does not need odd and even; Equal and unequal parts (kept) is the prerequisite. |
| G1 Recognize a quarter | PK Even and odd sharing (Multiplication, Division, Operations) | - | Quarters are 4 equal parts; odd and even sharing (into 2) is not needed. |
| G1 Find a quarter | PK Even and odd sharing (Multiplication, Division, Operations) | PK Sharing (Multiplication, Division, Operations) | Finding a quarter of an amount is sharing into 4 equal groups: general sharing, not sharing into 2. |
| G1 Find the whole | PK Even and odd sharing (Multiplication, Division, Operations) | - | Finding the whole from a part (half or quarter) does not need odd and even. |
| G1 Unit fractions | PK Even and odd sharing (Multiplication, Division, Operations) | - | Not needed; the G1 half and quarter steps (kept) are. |
| G1 Recognize three quarters | PK Even and odd sharing (Multiplication, Division, Operations) | - | Not needed; Recognize a quarter and Unit fractions (kept) are. |
| G2 Partition a rectangle into rows and columns of squares | G1 Recognize three quarters | G1 Compose and recompose shapes (Geometry); G1 Equal and unequal parts | 2.G.A.2 builds on composing shapes (1.G.A.2) and equal parts (1.G.A.3) (Geometry progression), not on three quarters. Cross-strand. |
| G5 Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern | G5 Round decimals; G4 Round to 1 decimal place | G4 Thousandths on a place value chart; G5 Powers of 10 (Counting and Place Value); G5 Divide by 10, 100 and 1,000 (Multiplication, Division, Operations) | 5.NBT.A.2 needs decimal place value, powers of 10 with exponents and multiplying/dividing by 10, 100 and 1,000. Rounding is not needed. Two of the adds are cross-strand. |
| G5 Fractions as division | G4 Subtract fractions | G4 Convert improper fractions to mixed numbers | Fractions as division (5.NF.B.3) builds on improper fractions to mixed numbers (a division with remainder), not on subtracting fractions. |
| G4 Add fractions within 1 | G3 Fractions on a number line | G3 Equivalent fraction families | The lesson makes the denominators the same before adding: equivalent fractions are the prerequisite, not the number line. |
| G4 Subtract fractions | G3 Fractions on a number line | G3 Equivalent fraction families | As above, for subtraction. |
| G4 Add fractions with total greater than 1 | G3 Fractions on a number line | G3 Understand improper fractions | A total greater than 1 is written as a mixed number: improper fractions are the prerequisite. |
| G4 Add to a mixed number | G3 Fractions on a number line | G3 Understand improper fractions | Mixed numbers build on improper fractions (3.NF.A.3.C). |
| G4 Add two mixed numbers | G3 Fractions on a number line | G3 Understand improper fractions | As above. |
| G4 Subtract from a mixed number | G3 Fractions on a number line | G3 Understand improper fractions | As above. |
| G4 Subtract two mixed numbers | G3 Fractions on a number line | G3 Understand improper fractions | As above. |

### Measurement

| Step | DROP | MISSING (added) | Reason |
|---|---|---|---|
| PK Compare mass | PK Compare capacity | PK Compare mass | Comparing mass builds on the autumn Compare mass, not on capacity. |
| PK Explore capacity | PK Find a balance | PK Compare capacity | A balance measures mass. Explore capacity builds on Compare capacity. |
| K Compare lengths and heights | K Sort into categories, count each group and find the total | - | Sorting into categories is data, not length. PK Compare height (kept) is the prerequisite. |
| K Full and empty | K Compare mass | - | Mass is not needed for capacity. PK Explore capacity (kept) is the prerequisite. |
| G1 O'clock and half past | K Months of the year | K Count within 20 (Counting and Place Value) | Telling the time to the hour (1.MD.B.3) needs the numbers 1 to 12 in order, not the months. Cross-strand. |
| G1 Hours in a day | K Months of the year | - | Months are not needed; O'clock and half past (kept) is. |
| G1 Minutes in an hour | K Months of the year | G1 Count in 2s, 5s and 10s (Counting and Place Value) | Minutes on the clock are counted in 5s; months are not needed. Cross-strand. |
| G2 Add and subtract within 100 on a number line (jumps of tens and ones) | G1 Order lengths and heights | G1 10s and 1s on the number line to 100 (Counting and Place Value) | Jumps of tens and ones on a number line (2.MD.B.6) build on G1 10s and 1s on the number line, not on ordering lengths. Cross-strand. |
| G2 Add lengths | G2 Compare lengths | G2 Measure in meters and centimeters | Adding lengths (2.MD.B.5) needs measuring in standard units; comparing is not needed. |
| G2 Solve 'longer by' problems using bar models | G2 Show measurement data on a line plot | G2 Compare lengths | 'Longer by' is the difference of two lengths: Compare lengths (2.MD.A.4, how much longer) is the prerequisite; a line plot is not. |
| G2 Riyals and dirhams | G1 Minutes in an hour | G1 Count in 2s, 5s and 10s (Counting and Place Value) | Counting money (2.MD.C.8) needs counting in 2s, 5s and 10s, not minutes in an hour. Cross-strand. |
| G2 Convert riyals and dirhams | G1 Minutes in an hour | - | Minutes are not needed; Riyals and dirhams (kept) is. |
| G2 Add money (riyals and dirhams) | G1 Minutes in an hour | G1 Add two 2-digit numbers (across a 10) (Addition and Subtraction) | Adding money is 2-digit addition. Cross-strand. |
| G2 Subtract money (riyals and dirhams) | G1 Minutes in an hour | - | Minutes are not needed; Add money (kept) is. |
| G3 Partition shapes into equal areas | G2 Measure lengths of a set of objects to the nearest whole unit | G2 Understand the whole (Fractions, Decimals and Percentages); G2 Partition a rectangle into rows and columns of squares (Fractions, Decimals and Percentages) | 3.G.A.2 builds on 2.G.A.3 (equal shares) and 2.G.A.2 (rows and columns of squares), not on measuring lengths. Cross-strand. |
| G3 What is area? | G2 Solve 'shorter by' problems using bar models | G2 Partition a rectangle into rows and columns of squares (Fractions, Decimals and Percentages) | Area (3.MD.C.5) builds on partitioning a rectangle into unit squares (2.G.A.2), per the Geometry and MD progressions. Cross-strand. |
| G3 Make shapes | G2 Solve 'shorter by' problems using bar models | - | Length problems are not needed; Count squares (kept) is. |
| G3 Measure to the half and quarter inch | G3 Perimeter of polygons | G3 Fractions on a number line (Fractions, Decimals and Percentages) | A ruler marked in halves and quarters is a fraction number line (3.MD.B.4 with 3.NF.A.2); perimeter is not needed. Cross-strand. |
| G4 Kilograms and kilometers | G4 Line plots with fractions; G3 Convert between pounds and pence | G3 Measure and estimate mass and liquid volume (g, kg, ml, l); G4 Multiply by 10, 100 and 1,000 (Multiplication, Division, Operations) | Converting kg and km (4.MD.A.1) needs the units (3.MD.A.2) and multiplying by 1,000. Money and line plots are not needed. |
| G4 Millimeters and milliliters | G3 Convert between pounds and pence | G3 Measure and estimate mass and liquid volume (g, kg, ml, l) | Milliliters come from G3 mass and liquid volume; money is not needed. |
| G4 Customary capacity: cups, pints, quarts and gallons | G3 Convert between pounds and pence | - | Money is not needed. The G4 conversion steps before it (kept) carry the idea. |
| G4 Convert units of length | G3 Convert between pounds and pence | G2 Meters, centimeters and millimeters | Length conversion needs m, cm and mm and how they relate (G2); money is not needed. |
| G4 Convert units of time | G3 Convert between pounds and pence | G3 Hours, minutes and seconds; G3 Years, months, weeks and days | Time conversion builds on the G3 time units (3.MD.A.1); money is not needed. |
| G4 Customary length and weight - inches, feet, yards, ounces and pounds | G3 Convert between pounds and pence | G3 Measure to the half and quarter inch | Customary length builds on measuring in inches (3.MD.B.4). The pound here is a weight, not money. |
| G4 Convert between metric and imperial units | G3 Convert between pounds and pence | - | Money is not needed; the G4 metric and customary steps (kept) are. |
| G4 Calculate with timetables | G3 Calculate with money (US: dollars & cents) | G3 Convert from the 24 hour clock; G4 Read and interpret timetables (Statistics and Data) | Timetables use 24-hour times and durations; reading timetables (G4 Statistics) comes first. Money is not needed. |
| G5 Volume of a cuboid | G4 Estimate capacity | G4 Area of rectangles | Volume of a cuboid (5.MD.C.5: area of base times height) builds on area of rectangles (4.MD.A.3). Liquid capacity is a different idea. |
| G5 Volume of composite solids | G4 Estimate capacity | G4 Area of compound shapes | Composite solids (5.MD.C.5.C, add the parts) parallel compound-shape area (4.MD.A.3); capacity is not needed. |
| G5 Convert customary units of length (inches, feet, yards, miles) | - | G4 Customary length and weight - inches, feet, yards, ounces and pounds | Missing: customary length in G5 builds directly on G4 inches, feet and yards. |
| G5 Imperial measures | - | G4 Customary length and weight - inches, feet, yards, ounces and pounds | Missing: as above. |
| PK Talk about time | - | PK My day and night (Geometry) | My day and night (moved to Measurement) is the first time lesson: day and night, morning. Talk about time builds on it. |

### Geometry

| Step | DROP | MISSING (added) | Reason |
|---|---|---|---|
| PK Describe position | PK Shapes in the environment | - | Position words do not need shape names (first position lesson in PK4). |
| PK My day and night | PK Combine shapes with 4 sides | - | My day and night is a time (sequencing) lesson; shapes are not needed. See questions: it is filed in Geometry. |
| PK Copy and continue patterns | PK Use 3-D shapes for tasks | PK Copy and continue simple patterns (Measurement) | Patterns build on Copy and continue simple patterns (PK, filed in Measurement), not on 3-D shapes. Cross-strand. |
| PK Describe positions | PK Replicate and build scenes and constructions | PK Describe position | Describe positions builds on the first Describe position lesson, not on building scenes. |
| G1 Sort 3D shapes | K Sort 2D shapes | K Sort 3-D shapes | Sorting 3D shapes builds on K Sort 3-D shapes, not on 2D sorting. |
| G1 Compose and recompose shapes | K Sort 2D shapes | K Compose shapes from smaller shapes | 1.G.A.2 (compose shapes) builds on K.G.B.6 (compose shapes from smaller shapes). |
| G1 Count faces on 3D shapes | K Patterns with 2D and 3D shapes | K Recognize and name 3D shapes | Counting faces needs the 3D shapes named (K.G.A.2/3), not patterns. |
| G1 Recognize 2D and 3D shapes | K Patterns with 2D and 3D shapes | K Recognize and name 2D shapes | Builds on K Recognize and name 2D shapes (K.G.A.2/3), not patterns. |
| G1 Count edges on 3D shapes | K Patterns with 2D and 3D shapes | K Recognize and name 3D shapes | As for faces. |
| G1 Count vertices on 3D shapes | K Patterns with 2D and 3D shapes | K Recognize and name 3D shapes | As for faces. |
| G2 Right angles | G1 Count vertices on 3D shapes | G1 Describe turns | A right angle is introduced as a quarter turn (2.G.A.1 in the lesson); turns are the prerequisite, not 3D vertices. |
| G4 Classify angles | G3 Quadrilaterals | G2 Right angles | Acute and obtuse are defined against the right angle; quadrilaterals are not needed. G3 has no angle step. |
| G4 Lengths and angles in shapes | - | G4 Measure angles up to 180° | Missing: finding angles in shapes (4.MD.C.7) needs measuring angles (4.MD.C.6). Estimate angles (kept) is not enough on its own. |
| G5 Classify two-dimensional figures in a hierarchy | G5 Draw shapes accurately | - | Drawing accurately is not needed to classify; Regular and irregular polygons (kept, 4.G.A.2) is. |
| G4 Angles are additive: find an unknown angle in a decomposed angle | G4 Read and interpret timetables (Statistics and Data); G3 Comparison, sum and difference (Statistics and Data) | G4 Measure angles up to 180° | Moved to Geometry (an angle lesson: add and subtract to find a missing angle). Its old links were the data steps before it in the Statistics unit; finding an unknown angle needs measuring angles (4.MD.C.6). |
| G4 Lengths and angles in shapes | - | G4 Angles are additive: find an unknown angle in a decomposed angle (Statistics and Data) | Missing: both are 4.MD.C.7 (find unknown angles by addition and subtraction). Pacing: Angles are additive is taught in W27, after this step (W21); see questions. |
| PK Explore simple patterns | PK Compare size (Measurement) | - | Moved to Geometry with the other PK pattern steps. Comparing size is not needed for patterns. |
| G4 Draw lines and angles accurately | G3 Quadrilaterals | G3 Measure to the half and quarter inch (Measurement) | Drawing lines accurately needs measuring with a ruler (G3); quadrilaterals are not needed. Measure angles up to 180 degrees (kept) covers the protractor. Cross-strand. |

### Statistics and Data

| Step | DROP | MISSING (added) | Reason |
|---|---|---|---|
| G1 Draw pictograms (1-1) | G1 Block diagrams | G1 Make tally charts | A pictogram shows counted data; the tally chart is the step before. Block diagrams are a separate chart. |
| G2 Interpret bar charts | G2 Draw pictograms | G1 Block diagrams | A block diagram is the G1 form of a bar chart; pictograms are not needed. |
| G3 Comparison, sum and difference | G2 Two-way tables | G2 Interpret bar charts | 3.MD.B.3 "how many more, how many less" from bar graphs builds on interpreting bar charts, not two-way tables. |
| G4 Two-way tables | G4 Angles are additive: find an unknown angle in a decomposed angle | G4 Read and interpret tables | An angle lesson is not needed for two-way tables; reading tables is. |
| G4 Read and interpret timetables | - | G3 Convert from the 24 hour clock (Measurement) | Missing: timetables are written in 24-hour times. Cross-strand. |
| G5 Line graphs | G5 The mean | G5 The first quadrant (Geometry) | Line graphs (5.G.A.2) plot points in the first quadrant; the mean is not needed. Cross-strand. |

## Verdict on each of the 106 connections (before this review)

KEEP = the connection is a real prerequisite of at least one critical step and stays. DROP = every link that made it a connection was dropped, so it leaves the critical path (it stays in the full chain). PARTLY = some of its "needed for" links were dropped.

### Counting and Place Value

| Grade | Connection | Verdict | Needed for: kept | Needed for: dropped |
|---|---|---|---|---|
| PK | Identify a set | KEEP | PK Sort objects to a type | - |
| PK | Create sorting rules | DROP | - | PK Compare amounts |
| PK | Double to 8 (make a double) | DROP | - | PK Combine 2 groups |
| PK | Bonds to 10 (3 parts) | DROP | - | K Less than, greater than, equal to |
| K | Count on from any number | KEEP | K 1 more | - |
| K | Fewer, more, same | KEEP | K Less than, greater than, equal to | - |
| K | Estimate on a number line to 20 | DROP | - | K Compare numbers to 20 |
| K | Estimate on a number line to 50 | DROP | - | K 1 more, 1 less |
| K | Sort objects | KEEP | G1 Make tally charts; G1 Interpret pictograms (1-1); G1 Draw pictograms (1-1) | - |
| G1 | Flexibly partition numbers to 100 | KEEP | G2 Represent numbers to 100; G2 Hundreds, tens and ones; G2 Hundreds; G2 Partition numbers to 1,000; G2 Partition numbers to 100 | - |
| G1 | Write numbers to 100 in expanded form | KEEP | G2 Represent numbers to 1,000; G2 Read and write numbers to 1,000 in words, numerals and expanded form; G2 Flexible partitioning of numbers to 1,000 | - |
| G1 | 10s on the number line to 100 | KEEP | G2 Number line to 100 | - |
| G1 | Estimate numbers on a number line | PARTLY | G2 Number line to 1,000; G2 Estimate on a number line to 1,000 | G1 Compare objects |
| G1 | Count on to 120 | KEEP | G1 Order objects and numbers | - |
| G1 | Count in 2s, 5s and 10s | KEEP | G2 Odd and even numbers; G2 Multiples of 2 | - |
| G2 | Count in 50s | DROP | - | G2 Number line to 100 |
| G3 | Partition numbers to 1,000 | KEEP | G4 Partition numbers to 1,000,000 | - |
| G3 | Number line to 1,000 | PARTLY | G4 Number line to 1,000,000; G4 Compare and order numbers to 1,000,000; G3 Round to the nearest 10 | G4 Read and write numbers to 1,000,000; G4 Numbers to 1,000,000 |

### Addition and Subtraction

| Grade | Connection | Verdict | Needed for: kept | Needed for: dropped |
|---|---|---|---|---|
| PK | Take away | KEEP | PK How many did I take away | - |
| K | Number bonds to 10 | KEEP | G1 Bonds to 10; G1 Bonds to 100 (tens) | - |
| K | Fact families - the eight facts | KEEP | G1 Fact families - addition and subtraction bonds within 20 | - |
| K | Subtraction on a number line | KEEP | K Add or subtract 1 or 2 | - |
| K | Add by counting on within 10 | DROP | - | G1 10 more, 10 less |
| K | Doubles | DROP | - | G1 Add across a 10; G1 Subtract across 10; G1 Add by making 10; G1 Add to the next 10 |
| K | Subtraction - finding the difference | PARTLY | G1 Mixed addition and subtraction | G1 Add and subtract 1s |
| K | Missing number problems | KEEP | G1 Solve one-step word problems within 20 using bar models | - |
| G1 | Related facts | KEEP | G1 Add and subtract 1s | - |
| G1 | Add three 1-digit numbers | DROP | - | G1 Solve one-step word problems within 20 using bar models |
| G1 | Missing number problems | DROP | - | G1 Bonds to 100 (tens) |
| G2 | Add up to four two-digit numbers | DROP | - | G2 Apply number bonds within 10 |

### Multiplication, Division, Operations

| Grade | Connection | Verdict | Needed for: kept | Needed for: dropped |
|---|---|---|---|---|
| PK | Explore sharing | KEEP | PK Sharing | - |
| PK | Explore grouping | KEEP | PK Grouping | - |
| PK | Even and odd sharing | PARTLY | G1 Find a half | G1 Introduction to parts and whole; G1 Recognize a half; G1 Recognize a quarter; G1 Equal and unequal parts; G1 Unit fractions; G1 Find a quarter; G1 Find the whole; G1 Recognize three quarters |
| G2 | Multiples of 10 | KEEP | G3 11 times-table and division facts | - |
| G2 | Multiplication - equal groups | KEEP | G3 Correspondence problems | - |
| G2 | Use arrays | DROP | - | G2 Multiples of 2 |
| G2 | The 3 times table | KEEP | G3 Multiples of 3; G3 The 3, 6 and 9 times-tables; G3 Multiply and divide by 9; G3 6 times-table and division facts; G3 Multiply and divide by 6; G3 9 times-table and division facts | - |
| G2 | Multiply by 4 | DROP | - | G2 Odd and even numbers |
| G2 | The 4 times-table | DROP | - | G3 12 times-table and division facts |
| G2 | Reasoning about multiplication | KEEP | G3 Multiply and divide by 7; G3 7 times-table and division facts | - |
| G3 | Properties of multiplication: commutative, identity and distributive | KEEP | G4 Multiply a 2-digit number by a 2-digit number (area model); G4 Multiply up to a 4-digit number by a 1-digit number | - |
| G3 | Two-step word problems with the four operations | KEEP | G4 Multi-step word problems: divide and interpret the remainder; G4 Solve problems with multiplication and division; G4 Solve problems with multiplication | - |
| G3 | Use factor pairs | DROP | - | G3 Correspondence problems |
| G3 | Multiply by 10 | KEEP | G4 Divide by 10, 100 and 1,000; G4 Multiply a 2-digit number by a 2-digit number; G4 Multiply by 10, 100 and 1,000 | - |
| G4 | Short division | KEEP | G5 Short division | - |
| G4 | Divide a 4-digit number by a 1-digit number | KEEP | G5 Introduction to long division | - |
| G4 | Divide with remainders | KEEP | G5 Long division with remainders | - |
| G4 | Efficient division | DROP | - | G4 Solve problems with multiplication |
| G4 | Factors | KEEP | G5 Division using factors | - |
| G4 | Follow a given rule to extend a number pattern | KEEP | G5 1-step function machines; G5 2-step function machines; G5 Generate two sequences using two different rules; G5 Form ordered pairs from corresponding terms | - |
| G4 | Multiples of 10, 100 and 1,000 | DROP | - | G4 Multiplicative comparison: times as many |
| G4 | Multiplicative comparison word problems: how many times as many? (unknown multiplier) | DROP | - | G4 Multi-step word problems: divide and interpret the remainder |
| G5 | Add and subtract integers | DROP | - | G5 Multiply up to a 4-digit number by a 2-digit number |
| G5 | Common multiples | DROP | - | G5 Mental calculations and estimation |
| G5 | Solve multi-step problems | KEEP | G5 Order of operations | - |

### Fractions, Decimals and Percentages

| Grade | Connection | Verdict | Needed for: kept | Needed for: dropped |
|---|---|---|---|---|
| G3 | Equivalent fraction families | KEEP | G4 Recognize equivalent fractions; G4 Find fractions equivalent to a non-unit fraction; G4 Find fractions equivalent to a unit fraction | - |
| G3 | Fractions on a number line | PARTLY | G4 Add and subtract fractions with the same denominator; G4 Order fractions less than 1; G4 Decompose a fraction into a sum of fractions (equations and drawings); G4 Compare and order fractions greater than 1; G4 Compare fractions less than 1 | G4 Subtract two mixed numbers; G4 Add two mixed numbers; G4 Subtract from a mixed number; G4 Subtract fractions; G4 Add fractions within 1; G4 Add fractions with total greater than 1; G4 Add to a mixed number |
| G4 | Equivalent fractions and decimals | KEEP | G5 Decimal and fraction equivalents | - |
| G4 | Thousandths as decimals | KEEP | G5 Divide by a decimal; G5 Multiply and divide decimals in context; G5 Multiply decimals by decimals; G5 Add and subtract decimals; G5 Divide decimals by integers; G5 Multiply decimals by integers | - |
| G4 | Thousandths on a place value chart | KEEP | G5 Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left; G5 Place value - integers and decimals; G5 Place value within 1 | - |
| G4 | Round to 1 decimal place | DROP | - | G5 Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern |
| G5 | Round decimals | DROP | - | G5 Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern |
| G5 | Divide any fraction by an integer | KEEP | G5 Mixed questions with fractions | - |

### Measurement

| Grade | Connection | Verdict | Needed for: kept | Needed for: dropped |
|---|---|---|---|---|
| PK | Compare capacity | DROP | - | PK Compare mass |
| PK | Find a balance | DROP | - | PK Explore capacity |
| PK | Explore length | KEEP | PK Compare length | - |
| K | Sort into categories, count each group and find the total | DROP | - | K Compare lengths and heights |
| K | Heavier and lighter | KEEP | K Measure mass | - |
| K | Compare mass | DROP | - | K Full and empty |
| K | Compare volume | KEEP | K Measure capacity | - |
| K | Months of the year | DROP | - | G1 O'clock and half past; G1 Hours in a day; G1 Minutes in an hour |
| G2 | Compare lengths | DROP | - | G2 Add lengths |
| G2 | Measure lengths of a set of objects to the nearest whole unit | DROP | - | G3 Partition shapes into equal areas |
| G2 | Show measurement data on a line plot | PARTLY | G3 Build a line plot from inch measurements | G2 Solve 'longer by' problems using bar models |
| G2 | Read time on a digital clock | KEEP | G3 Convert between analogue and digital times | - |
| G2 | Years, months and days | KEEP | G3 Years, months, weeks and days | - |
| G2 | Days and hours | KEEP | G3 Convert to the 24 hour clock; G3 Convert from the 24 hour clock | - |
| G2 | Minutes and seconds | KEEP | G3 Hours, minutes and seconds | - |
| G3 | Count squares | KEEP | G3 Make shapes | - |
| G3 | Perimeter of polygons | DROP | - | G3 Measure to the half and quarter inch |
| G3 | Convert between pounds and pence | DROP | - | G4 Kilograms and kilometers; G4 Customary length and weight - inches, feet, yards, ounces and pounds; G4 Customary capacity: cups, pints, quarts and gallons; G4 Convert between metric and imperial units; G4 Convert units of time; G4 Millimeters and milliliters; G4 Convert units of length |
| G3 | Calculate with money (US: dollars & cents) | DROP | - | G4 Calculate with timetables |
| G3 | Solve problems with money (US: dollars & cents) | KEEP | G4 Measurement word problems: distance, time, mass, money and capacity | - |
| G4 | Line plots with fractions | DROP | - | G4 Kilograms and kilometers |
| G4 | Estimate capacity | DROP | - | G5 Volume of composite solids; G5 Volume of a cuboid |
| G5 | Volume - counting cubes | KEEP | G5 Volume of a cuboid | - |

### Geometry

| Grade | Connection | Verdict | Needed for: kept | Needed for: dropped |
|---|---|---|---|---|
| PK | Shapes in the environment | DROP | - | PK Describe position |
| PK | Combine shapes with 4 sides | DROP | - | PK My day and night |
| PK | Use 3-D shapes for tasks | DROP | - | PK Copy and continue patterns |
| PK | Manipulate shapes | KEEP | PK Compose shapes | - |
| PK | Explain shape arrangements | KEEP | PK Decompose shapes | - |
| PK | Replicate and build scenes and constructions | DROP | - | PK Describe positions |
| K | Build and draw shapes | KEEP | G1 Draw 2D shapes | - |
| K | Sort 2D shapes | PARTLY | G1 Sort 2D shapes; G1 Count sides on 2D shapes; G1 Count vertices on 2D shapes | G1 Sort 3D shapes; G1 Compose and recompose shapes |
| K | Patterns with 2D and 3D shapes | DROP | - | G1 Count edges on 3D shapes; G1 Recognize 2D and 3D shapes; G1 Count faces on 3D shapes; G1 Count vertices on 3D shapes |
| G1 | Describe turns | KEEP | G2 Turns and angles | - |
| G1 | Describe movement and turns | KEEP | G1 Shape patterns with turns | - |
| G4 | Understand and use degrees | KEEP | G4 Classify angles | - |
| G4 | Measure angles up to 180° | KEEP | G4 Draw lines and angles accurately | - |
| G4 | Estimate angles | KEEP | G4 Lengths and angles in shapes | - |
| G5 | Draw shapes accurately | DROP | - | G5 Classify two-dimensional figures in a hierarchy |

### Statistics and Data

| Grade | Connection | Verdict | Needed for: kept | Needed for: dropped |
|---|---|---|---|---|
| G1 | Block diagrams | DROP | - | G1 Draw pictograms (1-1) |
| G2 | Draw pictograms | DROP | - | G2 Interpret bar charts |
| G2 | Two-way tables | DROP | - | G3 Comparison, sum and difference |
| G4 | Angles are additive: find an unknown angle in a decomposed angle | DROP | - | G4 Two-way tables |
| G5 | The mean | DROP | - | G5 Line graphs |

## Decisions taken (29 Nov) and what is still open

- **Angles are additive: moved to Geometry (decided).** It is now in the G4 Geometry rung, builds on Measure angles up to 180 degrees, and is a prerequisite of Lengths and angles in shapes (both 4.MD.C.7). **Still open:** the pacing teaches it in W27 (G4 Statistics unit), after Lengths and angles in shapes (W21). The pacing guide should move it into G4 Shape (G4.G.1); until then the pathway points forward in the year here.
- **Line graphs (G5, W25) builds on The first quadrant (G5, W29): left as it is (no preference given).** The coordinate plane is the real prerequisite (5.G.A.2); the pacing teaches it 4 weeks later.
- **G4 Position and direction: added to the to-build list (decided).** `prereq.json` `to_build` and `prereq_review.md` now list it. Until it exists, The first quadrant (G5) still builds on Lengths and angles in shapes (weak).
- **PK My day and night: moved to Measurement (decided).** It is the first PK time lesson; Talk about time now builds on it.
- **PK patterns: one home, Geometry (decided).** Explore simple patterns, Copy and continue simple patterns and Create simple patterns moved from Measurement (their unit PK.G.1 is filed under Measurement on the Sheet) to join the other PK pattern steps in Geometry. Counting patterns (Counting and Place Value) and Patterns and relationships (Multiplication, Division, Operations) are number patterns and stay. **Still open:** the Sheet still files PK.G.1 under Measurement, so coverage.md shows these steps there; the override lives in `STRAND_D15`.
- **Weak keeps rechecked against the lessons (decided):** 12 times-table now builds on the 10 and 2 times tables (the lesson partitions 12 into 10 and 2); the G4 fraction steps that make denominators the same build on Equivalent fraction families, and the mixed-number steps on Understand improper fractions (Fractions on a number line stays for comparing, ordering, decomposing and same-denominator steps); Bonds to 100 (tens) builds on counting in tens, not Missing number problems; Draw lines and angles accurately builds on G3 ruler measuring, not Quadrilaterals. Kept after the recheck: Quadrilaterals for Points, lines, line segments and rays (G3 has no line step; sides are line segments) and Solve multi-step problems for Order of operations (the lesson combines the operations).
- **Even and odd sharing stays a connection, for Find a half only.** The G1 lesson finds half of an amount by sharing into 2 equal groups, exactly the PK lesson.
- **Measure to the half and quarter inch (G3) builds on Fractions on a number line (G3)**, a ruler being a fraction number line. Fractions on a number line is taught first (W07 against W20).
- **Still open: 15 steps the builder no longer sees.** G4 and G5 percentages (11 steps) and G4/G5 Common factors and Common multiples (4) have lessons and are on the pathway, but `build_prereq.py` no longer lists them as published steps (they carry off-grade codes: percent is 6.RP, common multiples 6.NS.B.4). A full rerun would take them off the pathway, so prereq.json keeps them as they were and only the chains of the other 674 steps were refreshed. Decide: keep them on the pathway (then the builder needs to include them) or take them off. The 4 HAND entries naming the common factor and multiple steps report the same thing.
- **`chain` refreshed.** Chains come from the builder run with the review applied (243 changed). One chain is still out of date, linked to the 15 steps above.
- **Rebuild reorders a few steps.** A plain `build_pathways.py` run on the unchanged rel2 inputs already differs from the committed pathways.json in the order of steps inside some rungs. The committed file came from an earlier build. This rebuild includes that reorder.

## Appendix: every link that fed a critical step before this review (608), with its verdict

Kind: `wrm-order` = the step before it in the same pacing unit; `cross-grade` = chosen in the grade below by script or by hand. Links into critical steps that were added by this review are listed as MISSING after each strand. Reasons for DROP and MISSING are in the change tables above; KEEP links within a unit follow the pacing order and the CCSS cluster.

### Counting and Place Value

| Critical step | Requires | Kind | Verdict |
|---|---|---|---|
| PK Sort objects to a type (`pk-sort-objects-to-a-type`) | PK Identify a set (`pk-identify-a-set`) | wrm-order | KEEP |
| PK Compare amounts (`pk-compare-amounts`) | PK Create sorting rules (`pk-create-sorting-rules`) | wrm-order | DROP |
| PK Subitise 1, 2 and 3 (`pk-subitise-1-2-and-3`) | PK Find 1, 2 and 3 (`pk-find-1-2-and-3`) | wrm-order | KEEP |
| PK Represent 1, 2 and 3 (`pk-represent-1-2-and-3`) | PK Subitise 1, 2 and 3 (`pk-subitise-1-2-and-3`) | wrm-order | KEEP |
| PK 1 more (`pk-1-more`) | PK Represent 1, 2 and 3 (`pk-represent-1-2-and-3`) | wrm-order | KEEP |
| PK 1 less (`pk-1-less`) | PK 1 more (`pk-1-more`) | wrm-order | KEEP |
| PK Composition of 1, 2 and 3 (`pk-composition-of-1-2-and-3`) | PK 1 less (`pk-1-less`) | wrm-order | KEEP |
| PK Subitise 4 and 5 (`pk-subitise-4-and-5`) | PK Find 4 and 5 (`pk-find-4-and-5`) | wrm-order | KEEP |
| PK Represent 4 and 5 (`pk-represent-4-and-5`) | PK Subitise 4 and 5 (`pk-subitise-4-and-5`) | wrm-order | KEEP |
| PK Composition of 4 and 5 (`pk-composition-of-4-and-5`) | PK Represent 4 and 5 (`pk-represent-4-and-5`) | wrm-order | KEEP |
| PK Composition of 1 - 5 (`pk-composition-of-1-5`) | PK Composition of 4 and 5 (`pk-composition-of-4-and-5`) | wrm-order | KEEP |
| PK Find 0 to 5 (`pk-find-0-to-5`) | PK Introduce zero (`pk-introduce-zero`) | wrm-order | KEEP |
| PK Subitise 0 to 5 (`pk-subitise-0-to-5`) | PK Find 0 to 5 (`pk-find-0-to-5`) | wrm-order | KEEP |
| PK Represent 0 to 5 (`pk-represent-0-to-5`) | PK Subitise 0 to 5 (`pk-subitise-0-to-5`) | wrm-order | KEEP |
| PK Composition (`pk-composition`) | PK Represent 0 to 5 (`pk-represent-0-to-5`) | wrm-order | KEEP |
| PK Conceptual subitising to 5 (`pk-conceptual-subitising-to-5`) | PK Composition (`pk-composition`) | wrm-order | KEEP |
| PK Represent 6, 7 and 8 (`pk-represent-6-7-and-8`) | PK Find 6, 7 and 8 (`pk-find-6-7-and-8`) | wrm-order | KEEP |
| PK Composition of 6, 7 and 8 (`pk-composition-of-6-7-and-8`) | PK Represent 6, 7 and 8 (`pk-represent-6-7-and-8`) | wrm-order | KEEP |
| PK Make pairs-odd and even (`pk-make-pairs-odd-and-even`) | PK Composition of 6, 7 and 8 (`pk-composition-of-6-7-and-8`) | wrm-order | KEEP |
| PK Double to 8 (find a double) (`pk-double-to-8-find-a-double`) | PK Make pairs-odd and even (`pk-make-pairs-odd-and-even`) | wrm-order | KEEP |
| PK Combine 2 groups (`pk-combine-2-groups`) | PK Double to 8 (make a double) (`pk-double-to-8-make-a-double`) | wrm-order | DROP |
| PK Compare numbers to 10 (`pk-compare-numbers-to-10`) | PK Find 9 and 10 (`pk-find-9-and-10`) | wrm-order | KEEP |
| PK Represent 9 and 10 (`pk-represent-9-and-10`) | PK Compare numbers to 10 (`pk-compare-numbers-to-10`) | wrm-order | KEEP |
| PK Conceptual subitising to 10 (`pk-conceptual-subitising-to-10`) | PK Represent 9 and 10 (`pk-represent-9-and-10`) | wrm-order | KEEP |
| PK Composition to 10 (`pk-composition-to-10`) | PK Conceptual subitising to 10 (`pk-conceptual-subitising-to-10`) | wrm-order | KEEP |
| PK Bonds to 10 (2 parts) (`pk-bonds-to-10-2-parts`) | PK Composition to 10 (`pk-composition-to-10`) | wrm-order | KEEP |
| PK Make arrangements of 10 (`pk-make-arrangements-of-10`) | PK Bonds to 10 (2 parts) (`pk-bonds-to-10-2-parts`) | wrm-order | KEEP |
| PK Continue patterns beyond 10 (10-13) (`pk-continue-patterns-beyond-10-10-13`) | PK Build numbers beyond 10 (10 -13) (`pk-build-numbers-beyond-10-10-13`) | wrm-order | KEEP |
| PK Build numbers beyond 10 (14-20) (`pk-build-numbers-beyond-10-14-20`) | PK Continue patterns beyond 10 (10-13) (`pk-continue-patterns-beyond-10-10-13`) | wrm-order | KEEP |
| PK Continue patterns beyond 10 (14-20) (`pk-continue-patterns-beyond-10-14-20`) | PK Build numbers beyond 10 (14-20) (`pk-build-numbers-beyond-10-14-20`) | wrm-order | KEEP |
| PK Verbal counting beyond 20 (`pk-verbal-counting-beyond-20`) | PK Continue patterns beyond 10 (14-20) (`pk-continue-patterns-beyond-10-14-20`) | wrm-order | KEEP |
| PK Verbal counting patterns (`pk-verbal-counting-patterns`) | PK Verbal counting beyond 20 (`pk-verbal-counting-beyond-20`) | wrm-order | KEEP |
| K Count objects (`k-count-objects`) | PK Find 9 and 10 (`pk-find-9-and-10`) | cross-grade | KEEP |
| K Count objects from a larger group (`k-count-objects-from-a-larger-group`) | K Count objects (`k-count-objects`) | wrm-order | KEEP |
| K Count objects from a larger group (`k-count-objects-from-a-larger-group`) | PK Build numbers beyond 10 (14-20) (`pk-build-numbers-beyond-10-14-20`) | cross-grade | KEEP |
| K Represent objects (`k-represent-objects`) | K Count objects from a larger group (`k-count-objects-from-a-larger-group`) | wrm-order | KEEP |
| K Represent objects (`k-represent-objects`) | PK Introduce zero (`pk-introduce-zero`) | cross-grade | KEEP |
| K 1 more (`k-1-more`) | K Count on from any number (`k-count-on-from-any-number`) | wrm-order | KEEP |
| K 1 more (`k-1-more`) | PK 1 less (`pk-1-less`) | cross-grade | DROP |
| K Count backwards within 10 (`k-count-backwards-within-10`) | K 1 more (`k-1-more`) | wrm-order | KEEP |
| K Count backwards within 10 (`k-count-backwards-within-10`) | PK Build numbers beyond 10 (10 -13) (`pk-build-numbers-beyond-10-10-13`) | cross-grade | DROP |
| K 1 less (`k-1-less`) | K Count backwards within 10 (`k-count-backwards-within-10`) | wrm-order | KEEP |
| K 1 less (`k-1-less`) | PK 1 less (`pk-1-less`) | cross-grade | KEEP |
| K Less than, greater than, equal to (`k-less-than-greater-than-equal-to`) | K Fewer, more, same (`k-fewer-more-same`) | wrm-order | KEEP |
| K Less than, greater than, equal to (`k-less-than-greater-than-equal-to`) | PK Bonds to 10 (3 parts) (`pk-bonds-to-10-3-parts`) | cross-grade | DROP |
| K Compare numbers (`k-compare-numbers`) | K Less than, greater than, equal to (`k-less-than-greater-than-equal-to`) | wrm-order | KEEP |
| K Compare numbers (`k-compare-numbers`) | PK Compare numbers to 10 (`pk-compare-numbers-to-10`) | cross-grade | KEEP |
| K Order objects and numbers (`k-order-objects-and-numbers`) | K Compare numbers (`k-compare-numbers`) | wrm-order | KEEP |
| K Order objects and numbers (`k-order-objects-and-numbers`) | PK Match objects (`pk-match-objects`) | cross-grade | DROP |
| K Count within 20 (`k-count-within-20`) | PK Verbal counting patterns (`pk-verbal-counting-patterns`) | cross-grade | KEEP |
| K 1 more and 1 less (`k-1-more-and-1-less`) | K Count within 20 (`k-count-within-20`) | wrm-order | KEEP |
| K 1 more and 1 less (`k-1-more-and-1-less`) | PK 1 less (`pk-1-less`) | cross-grade | KEEP |
| K Compare numbers to 20 (`k-compare-numbers-to-20`) | K Estimate on a number line to 20 (`k-estimate-on-a-number-line-to-20`) | wrm-order | DROP |
| K Compare numbers to 20 (`k-compare-numbers-to-20`) | PK Compare numbers to 10 (`pk-compare-numbers-to-10`) | cross-grade | KEEP |
| K Order numbers to 20 (`k-order-numbers-to-20`) | K Compare numbers to 20 (`k-compare-numbers-to-20`) | wrm-order | KEEP |
| K Order numbers to 20 (`k-order-numbers-to-20`) | PK Compare numbers to 10 (`pk-compare-numbers-to-10`) | cross-grade | KEEP |
| K Count from 20 to 50 (`k-count-from-20-to-50`) | PK Verbal counting beyond 20 (`pk-verbal-counting-beyond-20`) | cross-grade | KEEP |
| K 20, 30, 40 and 50 (`k-20-30-40-and-50`) | K Count from 20 to 50 (`k-count-from-20-to-50`) | wrm-order | KEEP |
| K 20, 30, 40 and 50 (`k-20-30-40-and-50`) | PK Verbal counting beyond 20 (`pk-verbal-counting-beyond-20`) | cross-grade | KEEP |
| K 1 more, 1 less (`k-1-more-1-less`) | K Estimate on a number line to 50 (`k-estimate-on-a-number-line-to-50`) | wrm-order | DROP |
| K 1 more, 1 less (`k-1-more-1-less`) | PK 1 less (`pk-1-less`) | cross-grade | KEEP |
| K Count from 50 to 100 (`k-count-from-50-to-100`) | PK Verbal counting patterns (`pk-verbal-counting-patterns`) | cross-grade | KEEP |
| K Tens to 100 (`k-tens-to-100`) | K Count from 50 to 100 (`k-count-from-50-to-100`) | wrm-order | KEEP |
| K Tens to 100 (`k-tens-to-100`) | PK Verbal counting patterns (`pk-verbal-counting-patterns`) | cross-grade | KEEP |
| K Understand 10 (`k-understand-10`) | K Order numbers to 20 (`k-order-numbers-to-20`) | wrm-order | KEEP |
| K Understand 10 (`k-understand-10`) | PK Build numbers beyond 10 (10 -13) (`pk-build-numbers-beyond-10-10-13`) | cross-grade | KEEP |
| K Understand 11, 12 and 13 (`k-understand-11-12-and-13`) | K Understand 10 (`k-understand-10`) | wrm-order | KEEP |
| K Understand 11, 12 and 13 (`k-understand-11-12-and-13`) | PK Build numbers beyond 10 (10 -13) (`pk-build-numbers-beyond-10-10-13`) | cross-grade | KEEP |
| K Understand 14, 15 and 16 (`k-understand-14-15-and-16`) | K Understand 11, 12 and 13 (`k-understand-11-12-and-13`) | wrm-order | KEEP |
| K Understand 14, 15 and 16 (`k-understand-14-15-and-16`) | PK Build numbers beyond 10 (14-20) (`pk-build-numbers-beyond-10-14-20`) | cross-grade | KEEP |
| K Understand 17, 18 and 19 (`k-understand-17-18-and-19`) | K Understand 14, 15 and 16 (`k-understand-14-15-and-16`) | wrm-order | KEEP |
| K Understand 17, 18 and 19 (`k-understand-17-18-and-19`) | PK Build numbers beyond 10 (14-20) (`pk-build-numbers-beyond-10-14-20`) | cross-grade | KEEP |
| K Understand 20 (`k-understand-20`) | K Understand 17, 18 and 19 (`k-understand-17-18-and-19`) | wrm-order | KEEP |
| K Understand 20 (`k-understand-20`) | PK Build numbers beyond 10 (14-20) (`pk-build-numbers-beyond-10-14-20`) | cross-grade | KEEP |
| K Count by making groups of tens (`k-count-by-making-groups-of-tens`) | K 1 more, 1 less (`k-1-more-1-less`) | wrm-order | KEEP |
| K Count by making groups of tens (`k-count-by-making-groups-of-tens`) | PK Build numbers beyond 10 (14-20) (`pk-build-numbers-beyond-10-14-20`) | cross-grade | KEEP |
| K Groups of tens and ones (`k-groups-of-tens-and-ones`) | K Count by making groups of tens (`k-count-by-making-groups-of-tens`) | wrm-order | KEEP |
| K Groups of tens and ones (`k-groups-of-tens-and-ones`) | PK Build numbers beyond 10 (14-20) (`pk-build-numbers-beyond-10-14-20`) | cross-grade | KEEP |
| K Partition into tens and ones (`k-partition-into-tens-and-ones`) | K Groups of tens and ones (`k-groups-of-tens-and-ones`) | wrm-order | KEEP |
| K Partition into tens and ones (`k-partition-into-tens-and-ones`) | PK Build numbers beyond 10 (14-20) (`pk-build-numbers-beyond-10-14-20`) | cross-grade | KEEP |
| G1 Compare objects (`g1-compare-objects`) | G1 Estimate numbers on a number line (`g1-estimate-numbers-on-a-number-line`) | wrm-order | DROP |
| G1 Compare objects (`g1-compare-objects`) | K Compare numbers to 20 (`k-compare-numbers-to-20`) | cross-grade | KEEP |
| G1 Compare numbers (`g1-compare-numbers`) | G1 Compare objects (`g1-compare-objects`) | wrm-order | KEEP |
| G1 Compare numbers (`g1-compare-numbers`) | K Compare numbers to 20 (`k-compare-numbers-to-20`) | cross-grade | KEEP |
| G1 Order objects and numbers (`g1-order-objects-and-numbers`) | G1 Count on to 120 (`g1-count-on-to-120`) | wrm-order | KEEP |
| G1 Order objects and numbers (`g1-order-objects-and-numbers`) | K Order numbers to 20 (`k-order-numbers-to-20`) | cross-grade | KEEP |
| G2 Represent numbers to 100 (`g2-represent-numbers-to-100`) | G1 Flexibly partition numbers to 100 (`g1-flexibly-partition-numbers-to-100`) | cross-grade | KEEP |
| G2 Partition numbers to 100 (`g2-partition-numbers-to-100`) | G2 Represent numbers to 100 (`g2-represent-numbers-to-100`) | wrm-order | KEEP |
| G2 Partition numbers to 100 (`g2-partition-numbers-to-100`) | G1 Flexibly partition numbers to 100 (`g1-flexibly-partition-numbers-to-100`) | cross-grade | KEEP |
| G2 Hundreds (`g2-hundreds`) | G2 Partition numbers to 100 (`g2-partition-numbers-to-100`) | wrm-order | KEEP |
| G2 Hundreds (`g2-hundreds`) | G1 Flexibly partition numbers to 100 (`g1-flexibly-partition-numbers-to-100`) | cross-grade | KEEP |
| G2 Represent numbers to 1,000 (`g2-represent-numbers-to-1000`) | G2 Hundreds (`g2-hundreds`) | wrm-order | KEEP |
| G2 Represent numbers to 1,000 (`g2-represent-numbers-to-1000`) | G1 Write numbers to 100 in expanded form (`g1-write-numbers-to-100-in-expanded-form`) | cross-grade | KEEP |
| G2 Read and write numbers to 1,000 in words, numerals and expanded form (`g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form`) | G2 Represent numbers to 1,000 (`g2-represent-numbers-to-1000`) | wrm-order | KEEP |
| G2 Read and write numbers to 1,000 in words, numerals and expanded form (`g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form`) | G1 Write numbers to 100 in expanded form (`g1-write-numbers-to-100-in-expanded-form`) | cross-grade | KEEP |
| G2 Partition numbers to 1,000 (`g2-partition-numbers-to-1000`) | G2 Read and write numbers to 1,000 in words, numerals and expanded form (`g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form`) | wrm-order | KEEP |
| G2 Partition numbers to 1,000 (`g2-partition-numbers-to-1000`) | G1 Flexibly partition numbers to 100 (`g1-flexibly-partition-numbers-to-100`) | cross-grade | KEEP |
| G2 Flexible partitioning of numbers to 1,000 (`g2-flexible-partitioning-of-numbers-to-1000`) | G2 Partition numbers to 1,000 (`g2-partition-numbers-to-1000`) | wrm-order | KEEP |
| G2 Flexible partitioning of numbers to 1,000 (`g2-flexible-partitioning-of-numbers-to-1000`) | G1 Write numbers to 100 in expanded form (`g1-write-numbers-to-100-in-expanded-form`) | cross-grade | KEEP |
| G2 Hundreds, tens and ones (`g2-hundreds-tens-and-ones`) | G2 Flexible partitioning of numbers to 1,000 (`g2-flexible-partitioning-of-numbers-to-1000`) | wrm-order | KEEP |
| G2 Hundreds, tens and ones (`g2-hundreds-tens-and-ones`) | G1 Flexibly partition numbers to 100 (`g1-flexibly-partition-numbers-to-100`) | cross-grade | KEEP |
| G2 Number line to 100 (`g2-number-line-to-100`) | G2 Count in 50s (`g2-count-in-50s`) | wrm-order | DROP |
| G2 Number line to 100 (`g2-number-line-to-100`) | G1 10s on the number line to 100 (`g1-10s-on-the-number-line-to-100`) | cross-grade | KEEP |
| G2 Number line to 1,000 (`g2-number-line-to-1000`) | G2 Number line to 100 (`g2-number-line-to-100`) | wrm-order | KEEP |
| G2 Number line to 1,000 (`g2-number-line-to-1000`) | G1 Estimate numbers on a number line (`g1-estimate-numbers-on-a-number-line`) | cross-grade | KEEP |
| G2 Estimate on a number line to 1,000 (`g2-estimate-on-a-number-line-to-1000`) | G2 Number line to 1,000 (`g2-number-line-to-1000`) | wrm-order | KEEP |
| G2 Estimate on a number line to 1,000 (`g2-estimate-on-a-number-line-to-1000`) | G1 Estimate numbers on a number line (`g1-estimate-numbers-on-a-number-line`) | cross-grade | KEEP |
| G3 Round to the nearest 10 (`g3-round-to-the-nearest-10`) | G3 Number line to 1,000 (`g3-number-line-to-1000`) | wrm-order | KEEP |
| G3 Round to the nearest 10 (`g3-round-to-the-nearest-10`) | G2 Estimate on a number line to 1,000 (`g2-estimate-on-a-number-line-to-1000`) | cross-grade | KEEP |
| G3 Round to the nearest 100 (`g3-round-to-the-nearest-100`) | G3 Round to the nearest 10 (`g3-round-to-the-nearest-10`) | wrm-order | KEEP |
| G3 Round to the nearest 100 (`g3-round-to-the-nearest-100`) | G2 Number line to 100 (`g2-number-line-to-100`) | cross-grade | DROP |
| G3 Round to the nearest 10, 100 or 1,000 (`g3-round-to-the-nearest-10-100-or-1000`) | G3 Round to the nearest 100 (`g3-round-to-the-nearest-100`) | wrm-order | KEEP |
| G3 Round to the nearest 10, 100 or 1,000 (`g3-round-to-the-nearest-10-100-or-1000`) | G2 Number line to 1,000 (`g2-number-line-to-1000`) | cross-grade | KEEP |
| G4 Numbers to 10,000 (`g4-numbers-to-10000`) | G3 Round to the nearest 10, 100 or 1,000 (`g3-round-to-the-nearest-10-100-or-1000`) | cross-grade | DROP |
| G4 Numbers to 100,000 (`g4-numbers-to-100000`) | G4 Numbers to 10,000 (`g4-numbers-to-10000`) | wrm-order | KEEP |
| G4 Numbers to 100,000 (`g4-numbers-to-100000`) | G3 Round to the nearest 10, 100 or 1,000 (`g3-round-to-the-nearest-10-100-or-1000`) | cross-grade | DROP |
| G4 Numbers to 1,000,000 (`g4-numbers-to-1000000`) | G4 Numbers to 100,000 (`g4-numbers-to-100000`) | wrm-order | KEEP |
| G4 Numbers to 1,000,000 (`g4-numbers-to-1000000`) | G3 Number line to 1,000 (`g3-number-line-to-1000`) | cross-grade | DROP |
| G4 Read and write numbers to 1,000,000 (`g4-read-and-write-numbers-to-1000000`) | G4 Numbers to 1,000,000 (`g4-numbers-to-1000000`) | wrm-order | KEEP |
| G4 Read and write numbers to 1,000,000 (`g4-read-and-write-numbers-to-1000000`) | G3 Number line to 1,000 (`g3-number-line-to-1000`) | cross-grade | DROP |
| G4 Powers of 10 (`g4-powers-of-10`) | G4 Read and write numbers to 1,000,000 (`g4-read-and-write-numbers-to-1000000`) | wrm-order | KEEP |
| G4 Powers of 10 (`g4-powers-of-10`) | G3 Round to the nearest 10 (`g3-round-to-the-nearest-10`) | cross-grade | DROP |
| G4 10 / 100 / 1,000 / 10,000 / 100,000 more or less (`g4-10-100-1000-10000-100000-more-or-less`) | G4 Powers of 10 (`g4-powers-of-10`) | wrm-order | KEEP |
| G4 10 / 100 / 1,000 / 10,000 / 100,000 more or less (`g4-10-100-1000-10000-100000-more-or-less`) | G3 Round to the nearest 10, 100 or 1,000 (`g3-round-to-the-nearest-10-100-or-1000`) | cross-grade | DROP |
| G4 Partition numbers to 1,000,000 (`g4-partition-numbers-to-1000000`) | G4 10 / 100 / 1,000 / 10,000 / 100,000 more or less (`g4-10-100-1000-10000-100000-more-or-less`) | wrm-order | KEEP |
| G4 Partition numbers to 1,000,000 (`g4-partition-numbers-to-1000000`) | G3 Partition numbers to 1,000 (`g3-partition-numbers-to-1000`) | cross-grade | KEEP |
| G4 Number line to 1,000,000 (`g4-number-line-to-1000000`) | G4 Partition numbers to 1,000,000 (`g4-partition-numbers-to-1000000`) | wrm-order | KEEP |
| G4 Number line to 1,000,000 (`g4-number-line-to-1000000`) | G3 Number line to 1,000 (`g3-number-line-to-1000`) | cross-grade | KEEP |
| G4 Compare and order numbers to 100,000 (`g4-compare-and-order-numbers-to-100000`) | G4 Number line to 1,000,000 (`g4-number-line-to-1000000`) | wrm-order | KEEP |
| G4 Compare and order numbers to 100,000 (`g4-compare-and-order-numbers-to-100000`) | G3 Round to the nearest 10, 100 or 1,000 (`g3-round-to-the-nearest-10-100-or-1000`) | cross-grade | DROP |
| G4 Compare and order numbers to 1,000,000 (`g4-compare-and-order-numbers-to-1000000`) | G4 Compare and order numbers to 100,000 (`g4-compare-and-order-numbers-to-100000`) | wrm-order | KEEP |
| G4 Compare and order numbers to 1,000,000 (`g4-compare-and-order-numbers-to-1000000`) | G3 Number line to 1,000 (`g3-number-line-to-1000`) | cross-grade | KEEP |
| G4 Round to the nearest 10, 100 or 1,000 (`g4-round-to-the-nearest-10-100-or-1000`) | G4 Compare and order numbers to 1,000,000 (`g4-compare-and-order-numbers-to-1000000`) | wrm-order | KEEP |
| G4 Round to the nearest 10, 100 or 1,000 (`g4-round-to-the-nearest-10-100-or-1000`) | G3 Round to the nearest 10, 100 or 1,000 (`g3-round-to-the-nearest-10-100-or-1000`) | cross-grade | KEEP |
| G4 Round within 100,000 (`g4-round-within-100000`) | G4 Round to the nearest 10, 100 or 1,000 (`g4-round-to-the-nearest-10-100-or-1000`) | wrm-order | KEEP |
| G4 Round within 100,000 (`g4-round-within-100000`) | G3 Round to the nearest 10, 100 or 1,000 (`g3-round-to-the-nearest-10-100-or-1000`) | cross-grade | KEEP |
| G4 Round within 1,000,000 (`g4-round-within-1000000`) | G4 Round within 100,000 (`g4-round-within-100000`) | wrm-order | KEEP |
| G4 Round within 1,000,000 (`g4-round-within-1000000`) | G3 Round to the nearest 10, 100 or 1,000 (`g3-round-to-the-nearest-10-100-or-1000`) | cross-grade | KEEP |
| G4 Place value: 10 times and one tenth of a digit's value (`g4-place-value-10-times-and-one-tenth-of-a-digit-s-value`) | G4 Round within 1,000,000 (`g4-round-within-1000000`) | wrm-order | KEEP |
| G4 Place value: 10 times and one tenth of a digit's value (`g4-place-value-10-times-and-one-tenth-of-a-digit-s-value`) | G3 Round to the nearest 10 (`g3-round-to-the-nearest-10`) | cross-grade | DROP |
| G4 Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) (`g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30`) | G4 Place value: 10 times and one tenth of a digit's value (`g4-place-value-10-times-and-one-tenth-of-a-digit-s-value`) | wrm-order | KEEP |
| G4 Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) (`g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30`) | G3 Round to the nearest 10 (`g3-round-to-the-nearest-10`) | cross-grade | DROP |
| G5 Numbers to 1,000,000 (`g5-numbers-to-1000000`) | G4 Numbers to 1,000,000 (`g4-numbers-to-1000000`) | cross-grade | KEEP |
| G5 Numbers to 10,000,000 (`g5-numbers-to-10000000`) | G5 Numbers to 1,000,000 (`g5-numbers-to-1000000`) | wrm-order | KEEP |
| G5 Numbers to 10,000,000 (`g5-numbers-to-10000000`) | G4 Numbers to 10,000 (`g4-numbers-to-10000`) | cross-grade | DROP |
| G5 Read and write numbers to 10,000,000 (`g5-read-and-write-numbers-to-10000000`) | G5 Numbers to 10,000,000 (`g5-numbers-to-10000000`) | wrm-order | KEEP |
| G5 Read and write numbers to 10,000,000 (`g5-read-and-write-numbers-to-10000000`) | G4 Read and write numbers to 1,000,000 (`g4-read-and-write-numbers-to-1000000`) | cross-grade | KEEP |
| G5 Powers of 10 (`g5-powers-of-10`) | G5 Read and write numbers to 10,000,000 (`g5-read-and-write-numbers-to-10000000`) | wrm-order | KEEP |
| G5 Powers of 10 (`g5-powers-of-10`) | G4 Powers of 10 (`g4-powers-of-10`) | cross-grade | KEEP |
| G5 Number line to 10,000,000 (`g5-number-line-to-10000000`) | G5 Powers of 10 (`g5-powers-of-10`) | wrm-order | KEEP |
| G5 Number line to 10,000,000 (`g5-number-line-to-10000000`) | G4 Place value: 10 times and one tenth of a digit's value (`g4-place-value-10-times-and-one-tenth-of-a-digit-s-value`) | cross-grade | DROP |
| PK Compare amounts (`pk-compare-amounts`) | PK Match objects (`pk-match-objects`) | review-d15 | MISSING |
| PK Combine 2 groups (`pk-combine-2-groups`) | PK Composition of 6, 7 and 8 (`pk-composition-of-6-7-and-8`) | review-d15 | MISSING |
| K Less than, greater than, equal to (`k-less-than-greater-than-equal-to`) | PK Compare numbers to 10 (`pk-compare-numbers-to-10`) | review-d15 | MISSING |
| K 1 more (`k-1-more`) | PK 1 more (`pk-1-more`) | review-d15 | MISSING |
| K Count backwards within 10 (`k-count-backwards-within-10`) | PK 1 less (`pk-1-less`) | review-d15 | MISSING |
| K Order objects and numbers (`k-order-objects-and-numbers`) | PK Compare numbers to 10 (`pk-compare-numbers-to-10`) | review-d15 | MISSING |
| K Compare numbers to 20 (`k-compare-numbers-to-20`) | K Count within 20 (`k-count-within-20`) | review-d15 | MISSING |
| K 1 more, 1 less (`k-1-more-1-less`) | K Count from 20 to 50 (`k-count-from-20-to-50`) | review-d15 | MISSING |
| G1 Compare objects (`g1-compare-objects`) | G1 Recognize tens and ones (`g1-recognise-tens-and-ones`) | review-d15 | MISSING |
| G3 Round to the nearest 100 (`g3-round-to-the-nearest-100`) | G2 Number line to 1,000 (`g2-number-line-to-1000`) | review-d15 | MISSING |
| G4 Numbers to 10,000 (`g4-numbers-to-10000`) | G3 Represent numbers to 1,000 (`g3-represent-numbers-to-1000`) | review-d15 | MISSING |
| G4 Numbers to 100,000 (`g4-numbers-to-100000`) | G3 Represent numbers to 1,000 (`g3-represent-numbers-to-1000`) | review-d15 | MISSING |
| G4 Numbers to 1,000,000 (`g4-numbers-to-1000000`) | G3 Represent numbers to 1,000 (`g3-represent-numbers-to-1000`) | review-d15 | MISSING |
| G4 Read and write numbers to 1,000,000 (`g4-read-and-write-numbers-to-1000000`) | G3 Represent numbers to 1,000 (`g3-represent-numbers-to-1000`) | review-d15 | MISSING |
| G4 Compare and order numbers to 100,000 (`g4-compare-and-order-numbers-to-100000`) | G3 Number line to 1,000 (`g3-number-line-to-1000`) | review-d15 | MISSING |
| G4 Powers of 10 (`g4-powers-of-10`) | G3 Multiply by 10 (Multiplication, Division, Operations) (`g3-multiply-by-10`) | review-d15 | MISSING |
| G4 10 / 100 / 1,000 / 10,000 / 100,000 more or less (`g4-10-100-1000-10000-100000-more-or-less`) | G3 Partition numbers to 1,000 (`g3-partition-numbers-to-1000`) | review-d15 | MISSING |
| G4 Place value: 10 times and one tenth of a digit's value (`g4-place-value-10-times-and-one-tenth-of-a-digit-s-value`) | G3 Multiply by 10 (Multiplication, Division, Operations) (`g3-multiply-by-10`) | review-d15 | MISSING |
| G4 Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) (`g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30`) | G3 Multiply by 10 (Multiplication, Division, Operations) (`g3-multiply-by-10`) | review-d15 | MISSING |
| G5 Numbers to 10,000,000 (`g5-numbers-to-10000000`) | G4 Numbers to 1,000,000 (`g4-numbers-to-1000000`) | review-d15 | MISSING |
| G5 Number line to 10,000,000 (`g5-number-line-to-10000000`) | G4 Number line to 1,000,000 (`g4-number-line-to-1000000`) | review-d15 | MISSING |

### Addition and Subtraction

| Critical step | Requires | Kind | Verdict |
|---|---|---|---|
| PK How many did I add (`pk-how-many-did-i-add`) | PK Add more (`pk-add-more`) | wrm-order | KEEP |
| PK How many did I take away (`pk-how-many-did-i-take-away`) | PK Take away (`pk-take-away`) | wrm-order | KEEP |
| K Add and subtract within 5 written vertically (column form) (`k-add-and-subtract-within-5-written-vertically-column-form`) | PK Add more (`pk-add-more`) | cross-grade | KEEP |
| K Add or subtract 1 or 2 (`k-add-or-subtract-1-or-2`) | K Subtraction on a number line (`k-subtraction-on-a-number-line`) | wrm-order | KEEP |
| K Add or subtract 1 or 2 (`k-add-or-subtract-1-or-2`) | PK Add more (`pk-add-more`) | cross-grade | KEEP |
| G1 Bonds to 10 (`g1-bonds-to-10`) | K Number bonds to 10 (`k-number-bonds-to-10`) | cross-grade | KEEP |
| G1 Fact families - addition and subtraction bonds within 20 (`g1-fact-families-addition-and-subtraction-bonds-within-20`) | G1 Bonds to 10 (`g1-bonds-to-10`) | wrm-order | KEEP |
| G1 Fact families - addition and subtraction bonds within 20 (`g1-fact-families-addition-and-subtraction-bonds-within-20`) | K Fact families - the eight facts (`k-fact-families-the-eight-facts`) | cross-grade | KEEP |
| G1 Add and subtract 1s (`g1-add-and-subtract-1s`) | G1 Related facts (`g1-related-facts`) | wrm-order | KEEP |
| G1 Add and subtract 1s (`g1-add-and-subtract-1s`) | K Subtraction - finding the difference (`k-subtraction-finding-the-difference`) | cross-grade | DROP |
| G1 Add by making 10 (`g1-add-by-making-10`) | G1 Add and subtract 1s (`g1-add-and-subtract-1s`) | wrm-order | KEEP |
| G1 Add by making 10 (`g1-add-by-making-10`) | K Doubles (`k-doubles`) | cross-grade | DROP |
| G1 Solve one-step word problems within 20 using bar models (`g1-solve-one-step-word-problems-within-20-using-bar-models`) | G1 Add three 1-digit numbers (`g1-add-three-1-digit-numbers`) | wrm-order | DROP |
| G1 Solve one-step word problems within 20 using bar models (`g1-solve-one-step-word-problems-within-20-using-bar-models`) | K Missing number problems (`k-missing-number-problems`) | cross-grade | KEEP |
| G1 Subtract across 10 (`g1-subtract-across-10`) | G1 Solve one-step word problems within 20 using bar models (`g1-solve-one-step-word-problems-within-20-using-bar-models`) | wrm-order | KEEP |
| G1 Subtract across 10 (`g1-subtract-across-10`) | K Doubles (`k-doubles`) | cross-grade | DROP |
| G1 Bonds to 100 (tens) (`g1-bonds-to-100-tens`) | G1 Missing number problems (`g1-missing-number-problems`) | wrm-order | DROP |
| G1 Bonds to 100 (tens) (`g1-bonds-to-100-tens`) | K Number bonds to 10 (`k-number-bonds-to-10`) | cross-grade | KEEP |
| G1 Add to the next 10 (`g1-add-to-the-next-10`) | G1 Bonds to 100 (tens) (`g1-bonds-to-100-tens`) | wrm-order | KEEP |
| G1 Add to the next 10 (`g1-add-to-the-next-10`) | K Doubles (`k-doubles`) | cross-grade | DROP |
| G1 Add across a 10 (`g1-add-across-a-10`) | G1 Add to the next 10 (`g1-add-to-the-next-10`) | wrm-order | KEEP |
| G1 Add across a 10 (`g1-add-across-a-10`) | K Doubles (`k-doubles`) | cross-grade | DROP |
| G1 10 more, 10 less (`g1-10-more-10-less`) | G1 Add across a 10 (`g1-add-across-a-10`) | wrm-order | KEEP |
| G1 10 more, 10 less (`g1-10-more-10-less`) | K Add by counting on within 10 (`k-add-by-counting-on-within-20`) | cross-grade | DROP |
| G1 Add and subtract 10s (`g1-add-and-subtract-10s`) | G1 10 more, 10 less (`g1-10-more-10-less`) | wrm-order | KEEP |
| G1 Add and subtract 10s (`g1-add-and-subtract-10s`) | K Add and subtract within 5 written vertically (column form) (`k-add-and-subtract-within-5-written-vertically-column-form`) | cross-grade | DROP |
| G1 Add two 2-digit numbers (not across a 10) (`g1-add-two-2-digit-numbers-not-across-a-10`) | G1 Add and subtract 10s (`g1-add-and-subtract-10s`) | wrm-order | KEEP |
| G1 Add two 2-digit numbers (not across a 10) (`g1-add-two-2-digit-numbers-not-across-a-10`) | K Add or subtract 1 or 2 (`k-add-or-subtract-1-or-2`) | cross-grade | DROP |
| G1 Add two 2-digit numbers (across a 10) (`g1-add-two-2-digit-numbers-across-a-10`) | G1 Add two 2-digit numbers (not across a 10) (`g1-add-two-2-digit-numbers-not-across-a-10`) | wrm-order | KEEP |
| G1 Add two 2-digit numbers (across a 10) (`g1-add-two-2-digit-numbers-across-a-10`) | K Add or subtract 1 or 2 (`k-add-or-subtract-1-or-2`) | cross-grade | DROP |
| G1 Mixed addition and subtraction (`g1-mixed-addition-and-subtraction`) | G1 Add two 2-digit numbers (across a 10) (`g1-add-two-2-digit-numbers-across-a-10`) | wrm-order | KEEP |
| G1 Mixed addition and subtraction (`g1-mixed-addition-and-subtraction`) | K Subtraction - finding the difference (`k-subtraction-finding-the-difference`) | cross-grade | KEEP |
| G2 Add and subtract 1s (`g2-add-and-subtract-1s`) | G1 Add and subtract 1s (`g1-add-and-subtract-1s`) | cross-grade | KEEP |
| G2 Add and subtract 10s (`g2-add-and-subtract-10s`) | G2 Add and subtract 1s (`g2-add-and-subtract-1s`) | wrm-order | KEEP |
| G2 Add and subtract 10s (`g2-add-and-subtract-10s`) | G1 Add and subtract 10s (`g1-add-and-subtract-10s`) | cross-grade | KEEP |
| G2 Add and subtract 100s (`g2-add-and-subtract-100s`) | G2 Add and subtract 10s (`g2-add-and-subtract-10s`) | wrm-order | KEEP |
| G2 Add and subtract 100s (`g2-add-and-subtract-100s`) | G1 Mixed addition and subtraction (`g1-mixed-addition-and-subtraction`) | cross-grade | DROP |
| G2 Spot the pattern (`g2-spot-the-pattern`) | G2 Add and subtract 100s (`g2-add-and-subtract-100s`) | wrm-order | KEEP |
| G2 Spot the pattern (`g2-spot-the-pattern`) | G1 Mixed addition and subtraction (`g1-mixed-addition-and-subtraction`) | cross-grade | KEEP |
| G2 Add 1s across a 10 (`g2-add-1s-across-a-10`) | G2 Spot the pattern (`g2-spot-the-pattern`) | wrm-order | KEEP |
| G2 Add 1s across a 10 (`g2-add-1s-across-a-10`) | G1 Add across a 10 (`g1-add-across-a-10`) | cross-grade | KEEP |
| G2 Add 10s across a 100 (`g2-add-10s-across-a-100`) | G2 Add 1s across a 10 (`g2-add-1s-across-a-10`) | wrm-order | KEEP |
| G2 Add 10s across a 100 (`g2-add-10s-across-a-100`) | G1 Add and subtract 10s (`g1-add-and-subtract-10s`) | cross-grade | KEEP |
| G2 Subtract 1s across a 10 (`g2-subtract-1s-across-a-10`) | G2 Add 10s across a 100 (`g2-add-10s-across-a-100`) | wrm-order | KEEP |
| G2 Subtract 1s across a 10 (`g2-subtract-1s-across-a-10`) | G1 Subtract across 10 (`g1-subtract-across-10`) | cross-grade | KEEP |
| G2 Subtract 10s across a 100 (`g2-subtract-10s-across-a-100`) | G2 Subtract 1s across a 10 (`g2-subtract-1s-across-a-10`) | wrm-order | KEEP |
| G2 Subtract 10s across a 100 (`g2-subtract-10s-across-a-100`) | G1 Add and subtract 10s (`g1-add-and-subtract-10s`) | cross-grade | KEEP |
| G2 Make connections (`g2-make-connections`) | G2 Subtract 10s across a 100 (`g2-subtract-10s-across-a-100`) | wrm-order | KEEP |
| G2 Make connections (`g2-make-connections`) | G1 Mixed addition and subtraction (`g1-mixed-addition-and-subtraction`) | cross-grade | KEEP |
| G2 Add two numbers (no exchange) (`g2-add-two-numbers-no-exchange`) | G2 Make connections (`g2-make-connections`) | wrm-order | KEEP |
| G2 Add two numbers (no exchange) (`g2-add-two-numbers-no-exchange`) | G1 Add two 2-digit numbers (across a 10) (`g1-add-two-2-digit-numbers-across-a-10`) | cross-grade | KEEP |
| G2 Subtract two numbers (no exchange) (`g2-subtract-two-numbers-no-exchange`) | G2 Add two numbers (no exchange) (`g2-add-two-numbers-no-exchange`) | wrm-order | KEEP |
| G2 Subtract two numbers (no exchange) (`g2-subtract-two-numbers-no-exchange`) | G1 Mixed addition and subtraction (`g1-mixed-addition-and-subtraction`) | cross-grade | KEEP |
| G2 Add two numbers (across a 10) (`g2-add-two-numbers-across-a-10`) | G2 Subtract two numbers (no exchange) (`g2-subtract-two-numbers-no-exchange`) | wrm-order | KEEP |
| G2 Add two numbers (across a 10) (`g2-add-two-numbers-across-a-10`) | G1 Add across a 10 (`g1-add-across-a-10`) | cross-grade | KEEP |
| G2 Add two numbers (across a 100) (`g2-add-two-numbers-across-a-100`) | G2 Add two numbers (across a 10) (`g2-add-two-numbers-across-a-10`) | wrm-order | KEEP |
| G2 Add two numbers (across a 100) (`g2-add-two-numbers-across-a-100`) | G1 Add two 2-digit numbers (across a 10) (`g1-add-two-2-digit-numbers-across-a-10`) | cross-grade | KEEP |
| G2 Subtract two numbers (across a 10) (`g2-subtract-two-numbers-across-a-10`) | G2 Add two numbers (across a 100) (`g2-add-two-numbers-across-a-100`) | wrm-order | KEEP |
| G2 Subtract two numbers (across a 10) (`g2-subtract-two-numbers-across-a-10`) | G1 Subtract across 10 (`g1-subtract-across-10`) | cross-grade | KEEP |
| G2 Subtract two numbers (across a 100) (`g2-subtract-two-numbers-across-a-100`) | G2 Subtract two numbers (across a 10) (`g2-subtract-two-numbers-across-a-10`) | wrm-order | KEEP |
| G2 Subtract two numbers (across a 100) (`g2-subtract-two-numbers-across-a-100`) | G1 Add two 2-digit numbers (across a 10) (`g1-add-two-2-digit-numbers-across-a-10`) | cross-grade | KEEP |
| G2 Add 2-digit and 3-digit numbers (`g2-add-2-digit-and-3-digit-numbers`) | G2 Subtract two numbers (across a 100) (`g2-subtract-two-numbers-across-a-100`) | wrm-order | KEEP |
| G2 Add 2-digit and 3-digit numbers (`g2-add-2-digit-and-3-digit-numbers`) | G1 Add two 2-digit numbers (across a 10) (`g1-add-two-2-digit-numbers-across-a-10`) | cross-grade | KEEP |
| G2 Subtract a 2-digit number from a 3-digit number (`g2-subtract-a-2-digit-number-from-a-3-digit-number`) | G2 Add 2-digit and 3-digit numbers (`g2-add-2-digit-and-3-digit-numbers`) | wrm-order | KEEP |
| G2 Subtract a 2-digit number from a 3-digit number (`g2-subtract-a-2-digit-number-from-a-3-digit-number`) | G1 Add two 2-digit numbers (across a 10) (`g1-add-two-2-digit-numbers-across-a-10`) | cross-grade | KEEP |
| G2 Complements to 100 (`g2-complements-to-100`) | G2 Subtract a 2-digit number from a 3-digit number (`g2-subtract-a-2-digit-number-from-a-3-digit-number`) | wrm-order | KEEP |
| G2 Complements to 100 (`g2-complements-to-100`) | G1 Bonds to 100 (tens) (`g1-bonds-to-100-tens`) | cross-grade | KEEP |
| G2 Estimate answers (`g2-estimate-answers`) | G2 Complements to 100 (`g2-complements-to-100`) | wrm-order | KEEP |
| G2 Estimate answers (`g2-estimate-answers`) | G1 Mixed addition and subtraction (`g1-mixed-addition-and-subtraction`) | cross-grade | KEEP |
| G2 Inverse operations (`g2-inverse-operations`) | G2 Estimate answers (`g2-estimate-answers`) | wrm-order | KEEP |
| G2 Inverse operations (`g2-inverse-operations`) | G1 Mixed addition and subtraction (`g1-mixed-addition-and-subtraction`) | cross-grade | KEEP |
| G2 Make decisions (`g2-make-decisions`) | G2 Inverse operations (`g2-inverse-operations`) | wrm-order | KEEP |
| G2 Make decisions (`g2-make-decisions`) | G1 Mixed addition and subtraction (`g1-mixed-addition-and-subtraction`) | cross-grade | KEEP |
| G2 Apply number bonds within 10 (`g2-apply-number-bonds-within-10`) | G2 Add up to four two-digit numbers (`g2-add-up-to-four-two-digit-numbers`) | wrm-order | DROP |
| G2 Apply number bonds within 10 (`g2-apply-number-bonds-within-10`) | G1 Bonds to 10 (`g1-bonds-to-10`) | cross-grade | KEEP |
| G3 Add two 4-digit numbers - one exchange (`g3-add-two-4-digit-numbers-one-exchange`) | G2 Add 2-digit and 3-digit numbers (`g2-add-2-digit-and-3-digit-numbers`) | cross-grade | KEEP |
| G3 Add two 4-digit numbers - more than one exchange (`g3-add-two-4-digit-numbers-more-than-one-exchange`) | G3 Add two 4-digit numbers - one exchange (`g3-add-two-4-digit-numbers-one-exchange`) | wrm-order | KEEP |
| G3 Add two 4-digit numbers - more than one exchange (`g3-add-two-4-digit-numbers-more-than-one-exchange`) | G2 Inverse operations (`g2-inverse-operations`) | cross-grade | DROP |
| G3 Subtract two 4-digit numbers - one exchange (`g3-subtract-two-4-digit-numbers-one-exchange`) | G3 Add two 4-digit numbers - more than one exchange (`g3-add-two-4-digit-numbers-more-than-one-exchange`) | wrm-order | KEEP |
| G3 Subtract two 4-digit numbers - one exchange (`g3-subtract-two-4-digit-numbers-one-exchange`) | G2 Subtract a 2-digit number from a 3-digit number (`g2-subtract-a-2-digit-number-from-a-3-digit-number`) | cross-grade | KEEP |
| G3 Subtract two 3-digit numbers - more than one exchange (`g3-subtract-two-4-digit-numbers-more-than-one-exchange`) | G3 Subtract two 4-digit numbers - one exchange (`g3-subtract-two-4-digit-numbers-one-exchange`) | wrm-order | KEEP |
| G3 Subtract two 3-digit numbers - more than one exchange (`g3-subtract-two-4-digit-numbers-more-than-one-exchange`) | G2 Inverse operations (`g2-inverse-operations`) | cross-grade | DROP |
| G3 Solve addition and subtraction word problems within 1,000 using bar models (`g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models`) | G3 Subtract two 3-digit numbers - more than one exchange (`g3-subtract-two-4-digit-numbers-more-than-one-exchange`) | wrm-order | KEEP |
| G3 Solve addition and subtraction word problems within 1,000 using bar models (`g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models`) | G2 Inverse operations (`g2-inverse-operations`) | cross-grade | KEEP |
| G4 Mental strategies (`g4-mental-strategies`) | G3 Solve addition and subtraction word problems within 1,000 using bar models (`g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models`) | cross-grade | KEEP |
| G4 Add whole numbers with more than four digits (`g4-add-whole-numbers-with-more-than-four-digits`) | G4 Mental strategies (`g4-mental-strategies`) | wrm-order | KEEP |
| G4 Add whole numbers with more than four digits (`g4-add-whole-numbers-with-more-than-four-digits`) | G3 Add two 4-digit numbers - more than one exchange (`g3-add-two-4-digit-numbers-more-than-one-exchange`) | cross-grade | KEEP |
| G4 Subtract whole numbers with more than four digits (`g4-subtract-whole-numbers-with-more-than-four-digits`) | G4 Add whole numbers with more than four digits (`g4-add-whole-numbers-with-more-than-four-digits`) | wrm-order | KEEP |
| G4 Subtract whole numbers with more than four digits (`g4-subtract-whole-numbers-with-more-than-four-digits`) | G3 Subtract two 3-digit numbers - more than one exchange (`g3-subtract-two-4-digit-numbers-more-than-one-exchange`) | cross-grade | KEEP |
| G4 Round to check answers (`g4-round-to-check-answers`) | G4 Subtract whole numbers with more than four digits (`g4-subtract-whole-numbers-with-more-than-four-digits`) | wrm-order | KEEP |
| G4 Round to check answers (`g4-round-to-check-answers`) | G3 Solve addition and subtraction word problems within 1,000 using bar models (`g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models`) | cross-grade | KEEP |
| G4 Inverse operations (addition and subtraction) (`g4-inverse-operations-addition-and-subtraction`) | G4 Round to check answers (`g4-round-to-check-answers`) | wrm-order | KEEP |
| G4 Inverse operations (addition and subtraction) (`g4-inverse-operations-addition-and-subtraction`) | G3 Solve addition and subtraction word problems within 1,000 using bar models (`g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models`) | cross-grade | KEEP |
| G4 Multi-step addition and subtraction problems (`g4-multi-step-addition-and-subtraction-problems`) | G4 Inverse operations (addition and subtraction) (`g4-inverse-operations-addition-and-subtraction`) | wrm-order | KEEP |
| G4 Multi-step addition and subtraction problems (`g4-multi-step-addition-and-subtraction-problems`) | G3 Solve addition and subtraction word problems within 1,000 using bar models (`g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models`) | cross-grade | KEEP |
| G4 Compare calculations (`g4-compare-calculations`) | G4 Multi-step addition and subtraction problems (`g4-multi-step-addition-and-subtraction-problems`) | wrm-order | KEEP |
| G4 Compare calculations (`g4-compare-calculations`) | G3 Solve addition and subtraction word problems within 1,000 using bar models (`g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models`) | cross-grade | KEEP |
| G4 Find missing numbers (`g4-find-missing-numbers`) | G4 Compare calculations (`g4-compare-calculations`) | wrm-order | KEEP |
| G4 Find missing numbers (`g4-find-missing-numbers`) | G3 Solve addition and subtraction word problems within 1,000 using bar models (`g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models`) | cross-grade | KEEP |
| G1 Add by making 10 (`g1-add-by-making-10`) | K Number bonds to 10 (`k-number-bonds-to-10`) | review-d15 | MISSING |
| G1 Add to the next 10 (`g1-add-to-the-next-10`) | K Number bonds to 10 (`k-number-bonds-to-10`) | review-d15 | MISSING |
| G1 Add across a 10 (`g1-add-across-a-10`) | K Number bonds to 10 (`k-number-bonds-to-10`) | review-d15 | MISSING |
| G1 Subtract across 10 (`g1-subtract-across-10`) | K Number bonds to 10 (`k-number-bonds-to-10`) | review-d15 | MISSING |
| G1 Add and subtract 1s (`g1-add-and-subtract-1s`) | K Add by counting on within 10 (`k-add-by-counting-on-within-20`) | review-d15 | MISSING |
| G1 Add and subtract 1s (`g1-add-and-subtract-1s`) | K Subtraction - counting back (`k-subtraction-counting-back`) | review-d15 | MISSING |
| G1 10 more, 10 less (`g1-10-more-10-less`) | K Partition into tens and ones (Counting and Place Value) (`k-partition-into-tens-and-ones`) | review-d15 | MISSING |
| G1 Solve one-step word problems within 20 using bar models (`g1-solve-one-step-word-problems-within-20-using-bar-models`) | G1 Fact families - addition and subtraction bonds within 20 (`g1-fact-families-addition-and-subtraction-bonds-within-20`) | review-d15 | MISSING |
| G1 Add and subtract 10s (`g1-add-and-subtract-10s`) | K Tens to 100 (Counting and Place Value) (`k-tens-to-100`) | review-d15 | MISSING |
| G1 Add two 2-digit numbers (not across a 10) (`g1-add-two-2-digit-numbers-not-across-a-10`) | K Partition into tens and ones (Counting and Place Value) (`k-partition-into-tens-and-ones`) | review-d15 | MISSING |
| G1 Add two 2-digit numbers (across a 10) (`g1-add-two-2-digit-numbers-across-a-10`) | K Partition into tens and ones (Counting and Place Value) (`k-partition-into-tens-and-ones`) | review-d15 | MISSING |
| G2 Add and subtract 100s (`g2-add-and-subtract-100s`) | G1 Add and subtract 10s (`g1-add-and-subtract-10s`) | review-d15 | MISSING |
| G3 Add two 4-digit numbers - more than one exchange (`g3-add-two-4-digit-numbers-more-than-one-exchange`) | G2 Add two numbers (across a 100) (`g2-add-two-numbers-across-a-100`) | review-d15 | MISSING |
| G3 Subtract two 3-digit numbers - more than one exchange (`g3-subtract-two-4-digit-numbers-more-than-one-exchange`) | G2 Subtract two numbers (across a 100) (`g2-subtract-two-numbers-across-a-100`) | review-d15 | MISSING |
| G1 Bonds to 100 (tens) (`g1-bonds-to-100-tens`) | K Tens to 100 (Counting and Place Value) (`k-tens-to-100`) | review-d15 | MISSING |

### Multiplication, Division, Operations

| Critical step | Requires | Kind | Verdict |
|---|---|---|---|
| PK Sharing (`pk-sharing`) | PK Explore sharing (`pk-explore-sharing`) | wrm-order | KEEP |
| PK Grouping (`pk-grouping`) | PK Explore grouping (`pk-explore-grouping`) | wrm-order | KEEP |
| PK Patterns and relationships (`pk-patterns-and-relationships`) | PK Deepen understanding (`pk-deepen-understanding`) | wrm-order | KEEP |
| K Count in 10s (`k-count-in-10s`) | PK Grouping (`pk-grouping`) | cross-grade | KEEP |
| G2 Solve one-step word problems using bar models (`g2-solve-one-step-word-problems-using-bar-models`) | G1 Solve one-step word problems within 20 using bar models (Addition and Subtraction) (`g1-solve-one-step-word-problems-within-20-using-bar-models`) | cross-grade | KEEP |
| G2 Solve two-step word problems identifying both operations (`g2-solve-two-step-word-problems-identifying-both-operations`) | G2 Solve one-step word problems using bar models (`g2-solve-one-step-word-problems-using-bar-models`) | wrm-order | KEEP |
| G2 Solve two-step word problems identifying both operations (`g2-solve-two-step-word-problems-identifying-both-operations`) | G1 Solve one-step word problems within 20 using bar models (Addition and Subtraction) (`g1-solve-one-step-word-problems-within-20-using-bar-models`) | cross-grade | KEEP |
| G2 Multiples of 2 (`g2-multiples-of-2`) | G2 Use arrays (`g2-use-arrays`) | wrm-order | DROP |
| G2 Multiples of 2 (`g2-multiples-of-2`) | G1 Count in 2s, 5s and 10s (Counting and Place Value) (`g1-count-in-2s-5s-and-10s`) | cross-grade | KEEP |
| G2 Odd and even numbers (`g2-odd-and-even-numbers`) | G2 Multiply by 4 (`g2-multiply-by-4`) | wrm-order | DROP |
| G2 Odd and even numbers (`g2-odd-and-even-numbers`) | G1 Count in 2s, 5s and 10s (Counting and Place Value) (`g1-count-in-2s-5s-and-10s`) | cross-grade | KEEP |
| G3 Multiples of 3 (`g3-multiples-of-3`) | G2 The 3 times table (`g2-the-3-times-table`) | cross-grade | KEEP |
| G3 Multiply and divide by 6 (`g3-multiply-and-divide-by-6`) | G3 Multiples of 3 (`g3-multiples-of-3`) | wrm-order | KEEP |
| G3 Multiply and divide by 6 (`g3-multiply-and-divide-by-6`) | G2 The 3 times table (`g2-the-3-times-table`) | cross-grade | KEEP |
| G3 6 times-table and division facts (`g3-6-times-table-and-division-facts`) | G3 Multiply and divide by 6 (`g3-multiply-and-divide-by-6`) | wrm-order | KEEP |
| G3 6 times-table and division facts (`g3-6-times-table-and-division-facts`) | G2 The 3 times table (`g2-the-3-times-table`) | cross-grade | KEEP |
| G3 Multiply and divide by 9 (`g3-multiply-and-divide-by-9`) | G3 6 times-table and division facts (`g3-6-times-table-and-division-facts`) | wrm-order | KEEP |
| G3 Multiply and divide by 9 (`g3-multiply-and-divide-by-9`) | G2 The 3 times table (`g2-the-3-times-table`) | cross-grade | KEEP |
| G3 9 times-table and division facts (`g3-9-times-table-and-division-facts`) | G3 Multiply and divide by 9 (`g3-multiply-and-divide-by-9`) | wrm-order | KEEP |
| G3 9 times-table and division facts (`g3-9-times-table-and-division-facts`) | G2 The 3 times table (`g2-the-3-times-table`) | cross-grade | KEEP |
| G3 The 3, 6 and 9 times-tables (`g3-the-3-6-and-9-times-tables`) | G3 9 times-table and division facts (`g3-9-times-table-and-division-facts`) | wrm-order | KEEP |
| G3 The 3, 6 and 9 times-tables (`g3-the-3-6-and-9-times-tables`) | G2 The 3 times table (`g2-the-3-times-table`) | cross-grade | KEEP |
| G3 Multiply and divide by 7 (`g3-multiply-and-divide-by-7`) | G3 The 3, 6 and 9 times-tables (`g3-the-3-6-and-9-times-tables`) | wrm-order | KEEP |
| G3 Multiply and divide by 7 (`g3-multiply-and-divide-by-7`) | G2 Reasoning about multiplication (`g2-reasoning-about-multiplication`) | cross-grade | KEEP |
| G3 7 times-table and division facts (`g3-7-times-table-and-division-facts`) | G3 Multiply and divide by 7 (`g3-multiply-and-divide-by-7`) | wrm-order | KEEP |
| G3 7 times-table and division facts (`g3-7-times-table-and-division-facts`) | G2 Reasoning about multiplication (`g2-reasoning-about-multiplication`) | cross-grade | KEEP |
| G3 11 times-table and division facts (`g3-11-times-table-and-division-facts`) | G3 7 times-table and division facts (`g3-7-times-table-and-division-facts`) | wrm-order | KEEP |
| G3 11 times-table and division facts (`g3-11-times-table-and-division-facts`) | G2 Multiples of 10 (`g2-multiples-of-10`) | cross-grade | KEEP |
| G3 12 times-table and division facts (`g3-12-times-table-and-division-facts`) | G3 11 times-table and division facts (`g3-11-times-table-and-division-facts`) | wrm-order | KEEP |
| G3 12 times-table and division facts (`g3-12-times-table-and-division-facts`) | G2 The 4 times-table (`g2-the-4-times-table`) | cross-grade | DROP |
| G3 Patterns on the multiplication table (`g3-patterns-on-the-multiplication-table`) | G3 12 times-table and division facts (`g3-12-times-table-and-division-facts`) | wrm-order | KEEP |
| G3 Patterns on the multiplication table (`g3-patterns-on-the-multiplication-table`) | G2 Odd and even numbers (`g2-odd-and-even-numbers`) | cross-grade | KEEP |
| G3 Correspondence problems (`g3-correspondence-problems`) | G3 Use factor pairs (`g3-use-factor-pairs`) | wrm-order | DROP |
| G3 Correspondence problems (`g3-correspondence-problems`) | G2 Multiplication - equal groups (`g2-multiplication-equal-groups`) | cross-grade | KEEP |
| G4 Multiply by 10, 100 and 1,000 (`g4-multiply-by-10-100-and-1000`) | G3 Multiply by 10 (`g3-multiply-by-10`) | cross-grade | KEEP |
| G4 Divide by 10, 100 and 1,000 (`g4-divide-by-10-100-and-1000`) | G4 Multiply by 10, 100 and 1,000 (`g4-multiply-by-10-100-and-1000`) | wrm-order | KEEP |
| G4 Divide by 10, 100 and 1,000 (`g4-divide-by-10-100-and-1000`) | G3 Multiply by 10 (`g3-multiply-by-10`) | cross-grade | KEEP |
| G4 Multiply up to a 4-digit number by a 1-digit number (`g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number`) | G3 Properties of multiplication: commutative, identity and distributive (`g3-properties-of-multiplication-commutative-identity-and-distributive`) | cross-grade | KEEP |
| G4 Multiply a 2-digit number by a 2-digit number (area model) (`g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model`) | G4 Multiply up to a 4-digit number by a 1-digit number (`g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number`) | wrm-order | KEEP |
| G4 Multiply a 2-digit number by a 2-digit number (area model) (`g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model`) | G3 Properties of multiplication: commutative, identity and distributive (`g3-properties-of-multiplication-commutative-identity-and-distributive`) | cross-grade | KEEP |
| G4 Multiply a 2-digit number by a 2-digit number (`g4-multiply-a-2-digit-number-by-a-2-digit-number`) | G4 Multiply a 2-digit number by a 2-digit number (area model) (`g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model`) | wrm-order | KEEP |
| G4 Multiply a 2-digit number by a 2-digit number (`g4-multiply-a-2-digit-number-by-a-2-digit-number`) | G3 Multiply by 10 (`g3-multiply-by-10`) | cross-grade | KEEP |
| G4 Multiplicative comparison: times as many (`g4-multiplicative-comparison-times-as-many`) | G4 Multiples of 10, 100 and 1,000 (`g4-multiples-of-10-100-and-1000`) | wrm-order | DROP |
| G4 Multiplicative comparison: times as many (`g4-multiplicative-comparison-times-as-many`) | G3 Correspondence problems (`g3-correspondence-problems`) | cross-grade | KEEP |
| G4 Solve problems with multiplication (`g4-solve-problems-with-multiplication`) | G4 Efficient division (`g4-efficient-division`) | wrm-order | DROP |
| G4 Solve problems with multiplication (`g4-solve-problems-with-multiplication`) | G3 Two-step word problems with the four operations (`g3-two-step-word-problems-with-the-four-operations`) | cross-grade | KEEP |
| G4 Multi-step word problems: divide and interpret the remainder (`g4-multi-step-word-problems-divide-and-interpret-the-remainder`) | G4 Multiplicative comparison word problems: how many times as many? (unknown multiplier) (`g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier`) | wrm-order | DROP |
| G4 Multi-step word problems: divide and interpret the remainder (`g4-multi-step-word-problems-divide-and-interpret-the-remainder`) | G3 Two-step word problems with the four operations (`g3-two-step-word-problems-with-the-four-operations`) | cross-grade | KEEP |
| G4 Solve problems with multiplication and division (`g4-solve-problems-with-multiplication-and-division`) | G4 Solve problems with multiplication (`g4-solve-problems-with-multiplication`) | wrm-order | KEEP |
| G4 Solve problems with multiplication and division (`g4-solve-problems-with-multiplication-and-division`) | G3 Two-step word problems with the four operations (`g3-two-step-word-problems-with-the-four-operations`) | cross-grade | KEEP |
| G5 Multiply up to a 4-digit number by a 2-digit number (`g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number`) | G5 Add and subtract integers (`g5-add-and-subtract-integers`) | wrm-order | DROP |
| G5 Multiply up to a 4-digit number by a 2-digit number (`g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number`) | G4 Multiply a 2-digit number by a 2-digit number (`g4-multiply-a-2-digit-number-by-a-2-digit-number`) | cross-grade | KEEP |
| G5 Solve problems with multiplication (`g5-solve-problems-with-multiplication`) | G5 Multiply up to a 4-digit number by a 2-digit number (`g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number`) | wrm-order | KEEP |
| G5 Solve problems with multiplication (`g5-solve-problems-with-multiplication`) | G4 Solve problems with multiplication (`g4-solve-problems-with-multiplication`) | cross-grade | KEEP |
| G5 Short division (`g5-short-division`) | G5 Solve problems with multiplication (`g5-solve-problems-with-multiplication`) | wrm-order | KEEP |
| G5 Short division (`g5-short-division`) | G4 Short division (`g4-short-division`) | cross-grade | KEEP |
| G5 Division using factors (`g5-division-using-factors`) | G5 Short division (`g5-short-division`) | wrm-order | KEEP |
| G5 Division using factors (`g5-division-using-factors`) | G4 Factors (`g4-factors`) | cross-grade | KEEP |
| G5 Introduction to long division (`g5-introduction-to-long-division`) | G5 Division using factors (`g5-division-using-factors`) | wrm-order | KEEP |
| G5 Introduction to long division (`g5-introduction-to-long-division`) | G4 Divide a 4-digit number by a 1-digit number (`g4-divide-a-4-digit-number-by-a-1-digit-number`) | cross-grade | KEEP |
| G5 Long division with remainders (`g5-long-division-with-remainders`) | G5 Introduction to long division (`g5-introduction-to-long-division`) | wrm-order | KEEP |
| G5 Long division with remainders (`g5-long-division-with-remainders`) | G4 Divide with remainders (`g4-divide-with-remainders`) | cross-grade | KEEP |
| G5 Solve problems with division (`g5-solve-problems-with-division`) | G5 Long division with remainders (`g5-long-division-with-remainders`) | wrm-order | KEEP |
| G5 Solve problems with division (`g5-solve-problems-with-division`) | G4 Multi-step word problems: divide and interpret the remainder (`g4-multi-step-word-problems-divide-and-interpret-the-remainder`) | cross-grade | KEEP |
| G5 Reason from known facts (`g5-reason-from-known-facts`) | G5 Solve problems with division (`g5-solve-problems-with-division`) | wrm-order | KEEP |
| G5 Reason from known facts (`g5-reason-from-known-facts`) | G4 Solve problems with multiplication and division (`g4-solve-problems-with-multiplication-and-division`) | cross-grade | KEEP |
| G5 Multiply by 10, 100 and 1,000 (`g5-multiply-by-10-100-and-1000`) | G5 Reason from known facts (`g5-reason-from-known-facts`) | wrm-order | KEEP |
| G5 Multiply by 10, 100 and 1,000 (`g5-multiply-by-10-100-and-1000`) | G4 Multiply by 10, 100 and 1,000 (`g4-multiply-by-10-100-and-1000`) | cross-grade | KEEP |
| G5 Divide by 10, 100 and 1,000 (`g5-divide-by-10-100-and-1000`) | G5 Multiply by 10, 100 and 1,000 (`g5-multiply-by-10-100-and-1000`) | wrm-order | KEEP |
| G5 Divide by 10, 100 and 1,000 (`g5-divide-by-10-100-and-1000`) | G4 Divide by 10, 100 and 1,000 (`g4-divide-by-10-100-and-1000`) | cross-grade | KEEP |
| G5 Mental calculations and estimation (`g5-mental-calculations-and-estimation`) | G5 Common multiples (`g5-common-multiples`) | wrm-order | DROP |
| G5 Mental calculations and estimation (`g5-mental-calculations-and-estimation`) | G4 Round to check answers (Addition and Subtraction) (`g4-round-to-check-answers`) | cross-grade | KEEP |
| G5 Order of operations (`g5-order-of-operations`) | G5 Solve multi-step problems (`g5-solve-multi-step-problems`) | wrm-order | KEEP |
| G5 Order of operations (`g5-order-of-operations`) | G4 Solve problems with multiplication and division (`g4-solve-problems-with-multiplication-and-division`) | cross-grade | KEEP |
| G5 Evaluate expressions with parentheses, brackets and braces (`g5-evaluate-expressions-with-parentheses-brackets-and-braces`) | G4 Solve problems with multiplication and division (`g4-solve-problems-with-multiplication-and-division`) | cross-grade | KEEP |
| G5 Write and interpret numerical expressions (words to expressions, expressions to words) (`g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words`) | G5 Evaluate expressions with parentheses, brackets and braces (`g5-evaluate-expressions-with-parentheses-brackets-and-braces`) | wrm-order | KEEP |
| G5 Write and interpret numerical expressions (words to expressions, expressions to words) (`g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words`) | G4 Multiplicative comparison: times as many (`g4-multiplicative-comparison-times-as-many`) | cross-grade | KEEP |
| G5 1-step function machines (`g5-1-step-function-machines`) | G5 Write and interpret numerical expressions (words to expressions, expressions to words) (`g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words`) | wrm-order | KEEP |
| G5 1-step function machines (`g5-1-step-function-machines`) | G4 Follow a given rule to extend a number pattern (`g4-follow-a-given-rule-to-extend-a-number-pattern`) | cross-grade | KEEP |
| G5 2-step function machines (`g5-2-step-function-machines`) | G5 1-step function machines (`g5-1-step-function-machines`) | wrm-order | KEEP |
| G5 2-step function machines (`g5-2-step-function-machines`) | G4 Follow a given rule to extend a number pattern (`g4-follow-a-given-rule-to-extend-a-number-pattern`) | cross-grade | KEEP |
| G5 Form ordered pairs from corresponding terms (`g5-form-ordered-pairs-from-corresponding-terms`) | G5 2-step function machines (`g5-2-step-function-machines`) | wrm-order | KEEP |
| G5 Form ordered pairs from corresponding terms (`g5-form-ordered-pairs-from-corresponding-terms`) | G4 Follow a given rule to extend a number pattern (`g4-follow-a-given-rule-to-extend-a-number-pattern`) | cross-grade | KEEP |
| G5 Generate two sequences using two different rules (`g5-generate-two-sequences-using-two-different-rules`) | G5 Form ordered pairs from corresponding terms (`g5-form-ordered-pairs-from-corresponding-terms`) | wrm-order | KEEP |
| G5 Generate two sequences using two different rules (`g5-generate-two-sequences-using-two-different-rules`) | G4 Follow a given rule to extend a number pattern (`g4-follow-a-given-rule-to-extend-a-number-pattern`) | cross-grade | KEEP |
| G5 Consolidation of arithmetic (`g5-consolidation-of-arithmetic`) | G4 Solve problems with multiplication and division (`g4-solve-problems-with-multiplication-and-division`) | cross-grade | KEEP |
| G5 End-of-year investigation projects (`g5-end-of-year-investigation-projects`) | G5 Consolidation of arithmetic (`g5-consolidation-of-arithmetic`) | wrm-order | KEEP |
| G5 End-of-year investigation projects (`g5-end-of-year-investigation-projects`) | G4 Solve problems with multiplication and division (`g4-solve-problems-with-multiplication-and-division`) | cross-grade | KEEP |
| G5 Problem solving across strands (`g5-problem-solving-across-strands`) | G5 End-of-year investigation projects (`g5-end-of-year-investigation-projects`) | wrm-order | KEEP |
| G5 Problem solving across strands (`g5-problem-solving-across-strands`) | G4 Multi-step word problems: divide and interpret the remainder (`g4-multi-step-word-problems-divide-and-interpret-the-remainder`) | cross-grade | KEEP |
| G5 Reasoning tasks (`g5-reasoning-tasks`) | G5 Problem solving across strands (`g5-problem-solving-across-strands`) | wrm-order | KEEP |
| G5 Reasoning tasks (`g5-reasoning-tasks`) | G4 Solve problems with multiplication and division (`g4-solve-problems-with-multiplication-and-division`) | cross-grade | KEEP |
| G2 Multiples of 2 (`g2-multiples-of-2`) | G2 Multiplication - equal groups (`g2-multiplication-equal-groups`) | review-d15 | MISSING |
| G4 Solve problems with multiplication (`g4-solve-problems-with-multiplication`) | G4 Multiply up to a 4-digit number by a 1-digit number (`g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number`) | review-d15 | MISSING |
| G4 Multi-step word problems: divide and interpret the remainder (`g4-multi-step-word-problems-divide-and-interpret-the-remainder`) | G4 Divide with remainders (`g4-divide-with-remainders`) | review-d15 | MISSING |
| G3 12 times-table and division facts (`g3-12-times-table-and-division-facts`) | G2 Multiples of 10 (`g2-multiples-of-10`) | review-d15 | MISSING |
| G3 12 times-table and division facts (`g3-12-times-table-and-division-facts`) | G2 Multiples of 2 (`g2-multiples-of-2`) | review-d15 | MISSING |

### Fractions, Decimals and Percentages

| Critical step | Requires | Kind | Verdict |
|---|---|---|---|
| G1 Introduction to parts and whole (`g1-introduction-to-parts-and-whole`) | PK Even and odd sharing (Multiplication, Division, Operations) (`pk-even-and-odd-sharing`) | cross-grade | DROP |
| G1 Equal and unequal parts (`g1-equal-and-unequal-parts`) | G1 Introduction to parts and whole (`g1-introduction-to-parts-and-whole`) | wrm-order | KEEP |
| G1 Equal and unequal parts (`g1-equal-and-unequal-parts`) | PK Even and odd sharing (Multiplication, Division, Operations) (`pk-even-and-odd-sharing`) | cross-grade | DROP |
| G1 Recognize a half (`g1-recognise-a-half`) | G1 Equal and unequal parts (`g1-equal-and-unequal-parts`) | wrm-order | KEEP |
| G1 Recognize a half (`g1-recognise-a-half`) | PK Even and odd sharing (Multiplication, Division, Operations) (`pk-even-and-odd-sharing`) | cross-grade | DROP |
| G1 Find a half (`g1-find-a-half`) | G1 Recognize a half (`g1-recognise-a-half`) | wrm-order | KEEP |
| G1 Find a half (`g1-find-a-half`) | PK Even and odd sharing (Multiplication, Division, Operations) (`pk-even-and-odd-sharing`) | cross-grade | KEEP |
| G1 Recognize a quarter (`g1-recognise-a-quarter`) | G1 Find a half (`g1-find-a-half`) | wrm-order | KEEP |
| G1 Recognize a quarter (`g1-recognise-a-quarter`) | PK Even and odd sharing (Multiplication, Division, Operations) (`pk-even-and-odd-sharing`) | cross-grade | DROP |
| G1 Find a quarter (`g1-find-a-quarter`) | G1 Recognize a quarter (`g1-recognise-a-quarter`) | wrm-order | KEEP |
| G1 Find a quarter (`g1-find-a-quarter`) | PK Even and odd sharing (Multiplication, Division, Operations) (`pk-even-and-odd-sharing`) | cross-grade | DROP |
| G1 Find the whole (`g1-find-the-whole`) | G1 Find a quarter (`g1-find-a-quarter`) | wrm-order | KEEP |
| G1 Find the whole (`g1-find-the-whole`) | PK Even and odd sharing (Multiplication, Division, Operations) (`pk-even-and-odd-sharing`) | cross-grade | DROP |
| G1 Unit fractions (`g1-unit-fractions`) | G1 Find the whole (`g1-find-the-whole`) | wrm-order | KEEP |
| G1 Unit fractions (`g1-unit-fractions`) | PK Even and odd sharing (Multiplication, Division, Operations) (`pk-even-and-odd-sharing`) | cross-grade | DROP |
| G1 Recognize three quarters (`g1-recognise-three-quarters`) | G1 Unit fractions (`g1-unit-fractions`) | wrm-order | KEEP |
| G1 Recognize three quarters (`g1-recognise-three-quarters`) | PK Even and odd sharing (Multiplication, Division, Operations) (`pk-even-and-odd-sharing`) | cross-grade | DROP |
| G2 Partition a rectangle into rows and columns of squares (`g2-partition-a-rectangle-into-rows-and-columns-of-squares`) | G1 Recognize three quarters (`g1-recognise-three-quarters`) | cross-grade | DROP |
| G2 Understand the whole (`g2-understand-the-whole`) | G2 Partition a rectangle into rows and columns of squares (`g2-partition-a-rectangle-into-rows-and-columns-of-squares`) | wrm-order | KEEP |
| G2 Understand the whole (`g2-understand-the-whole`) | G1 Find the whole (`g1-find-the-whole`) | cross-grade | KEEP |
| G3 Understand the whole (`g3-understand-the-whole`) | G2 Understand the whole (`g2-understand-the-whole`) | cross-grade | KEEP |
| G3 Understand improper fractions (`g3-understand-improper-fractions`) | G3 Understand the whole (`g3-understand-the-whole`) | wrm-order | KEEP |
| G3 Understand improper fractions (`g3-understand-improper-fractions`) | G2 Understand the whole (`g2-understand-the-whole`) | cross-grade | KEEP |
| G3 Equivalent fractions on a number line (`g3-equivalent-fractions-on-a-number-line`) | G3 Understand improper fractions (`g3-understand-improper-fractions`) | wrm-order | KEEP |
| G3 Equivalent fractions on a number line (`g3-equivalent-fractions-on-a-number-line`) | G2 Understand the whole (`g2-understand-the-whole`) | cross-grade | KEEP |
| G4 Find fractions equivalent to a unit fraction (`g4-find-fractions-equivalent-to-a-unit-fraction`) | G3 Equivalent fraction families (`g3-equivalent-fraction-families`) | cross-grade | KEEP |
| G4 Find fractions equivalent to a non-unit fraction (`g4-find-fractions-equivalent-to-a-non-unit-fraction`) | G4 Find fractions equivalent to a unit fraction (`g4-find-fractions-equivalent-to-a-unit-fraction`) | wrm-order | KEEP |
| G4 Find fractions equivalent to a non-unit fraction (`g4-find-fractions-equivalent-to-a-non-unit-fraction`) | G3 Equivalent fraction families (`g3-equivalent-fraction-families`) | cross-grade | KEEP |
| G4 Recognize equivalent fractions (`g4-recognise-equivalent-fractions`) | G4 Find fractions equivalent to a non-unit fraction (`g4-find-fractions-equivalent-to-a-non-unit-fraction`) | wrm-order | KEEP |
| G4 Recognize equivalent fractions (`g4-recognise-equivalent-fractions`) | G3 Equivalent fraction families (`g3-equivalent-fraction-families`) | cross-grade | KEEP |
| G4 Convert improper fractions to mixed numbers (`g4-convert-improper-fractions-to-mixed-numbers`) | G4 Recognize equivalent fractions (`g4-recognise-equivalent-fractions`) | wrm-order | KEEP |
| G4 Convert improper fractions to mixed numbers (`g4-convert-improper-fractions-to-mixed-numbers`) | G3 Understand improper fractions (`g3-understand-improper-fractions`) | cross-grade | KEEP |
| G4 Convert mixed numbers to improper fractions (`g4-convert-mixed-numbers-to-improper-fractions`) | G4 Convert improper fractions to mixed numbers (`g4-convert-improper-fractions-to-mixed-numbers`) | wrm-order | KEEP |
| G4 Convert mixed numbers to improper fractions (`g4-convert-mixed-numbers-to-improper-fractions`) | G3 Understand improper fractions (`g3-understand-improper-fractions`) | cross-grade | KEEP |
| G4 Compare fractions less than 1 (`g4-compare-fractions-less-than-1`) | G4 Convert mixed numbers to improper fractions (`g4-convert-mixed-numbers-to-improper-fractions`) | wrm-order | KEEP |
| G4 Compare fractions less than 1 (`g4-compare-fractions-less-than-1`) | G3 Fractions on a number line (`g3-fractions-on-a-number-line`) | cross-grade | KEEP |
| G4 Decompose a fraction into a sum of fractions (equations and drawings) (`g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings`) | G4 Compare fractions less than 1 (`g4-compare-fractions-less-than-1`) | wrm-order | KEEP |
| G4 Decompose a fraction into a sum of fractions (equations and drawings) (`g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings`) | G3 Fractions on a number line (`g3-fractions-on-a-number-line`) | cross-grade | KEEP |
| G4 Order fractions less than 1 (`g4-order-fractions-less-than-1`) | G4 Decompose a fraction into a sum of fractions (equations and drawings) (`g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings`) | wrm-order | KEEP |
| G4 Order fractions less than 1 (`g4-order-fractions-less-than-1`) | G3 Fractions on a number line (`g3-fractions-on-a-number-line`) | cross-grade | KEEP |
| G4 Compare and order fractions greater than 1 (`g4-compare-and-order-fractions-greater-than-1`) | G4 Order fractions less than 1 (`g4-order-fractions-less-than-1`) | wrm-order | KEEP |
| G4 Compare and order fractions greater than 1 (`g4-compare-and-order-fractions-greater-than-1`) | G3 Fractions on a number line (`g3-fractions-on-a-number-line`) | cross-grade | KEEP |
| G4 Add and subtract fractions with the same denominator (`g4-add-and-subtract-fractions-with-the-same-denominator`) | G4 Compare and order fractions greater than 1 (`g4-compare-and-order-fractions-greater-than-1`) | wrm-order | KEEP |
| G4 Add and subtract fractions with the same denominator (`g4-add-and-subtract-fractions-with-the-same-denominator`) | G3 Fractions on a number line (`g3-fractions-on-a-number-line`) | cross-grade | KEEP |
| G4 Add fractions within 1 (`g4-add-fractions-within-1`) | G4 Add and subtract fractions with the same denominator (`g4-add-and-subtract-fractions-with-the-same-denominator`) | wrm-order | KEEP |
| G4 Add fractions within 1 (`g4-add-fractions-within-1`) | G3 Fractions on a number line (`g3-fractions-on-a-number-line`) | cross-grade | DROP |
| G4 Add fractions with total greater than 1 (`g4-add-fractions-with-total-greater-than-1`) | G4 Add fractions within 1 (`g4-add-fractions-within-1`) | wrm-order | KEEP |
| G4 Add fractions with total greater than 1 (`g4-add-fractions-with-total-greater-than-1`) | G3 Fractions on a number line (`g3-fractions-on-a-number-line`) | cross-grade | DROP |
| G4 Add to a mixed number (`g4-add-to-a-mixed-number`) | G4 Add fractions with total greater than 1 (`g4-add-fractions-with-total-greater-than-1`) | wrm-order | KEEP |
| G4 Add to a mixed number (`g4-add-to-a-mixed-number`) | G3 Fractions on a number line (`g3-fractions-on-a-number-line`) | cross-grade | DROP |
| G4 Add two mixed numbers (`g4-add-two-mixed-numbers`) | G4 Add to a mixed number (`g4-add-to-a-mixed-number`) | wrm-order | KEEP |
| G4 Add two mixed numbers (`g4-add-two-mixed-numbers`) | G3 Fractions on a number line (`g3-fractions-on-a-number-line`) | cross-grade | DROP |
| G4 Subtract fractions (`g4-subtract-fractions`) | G4 Add two mixed numbers (`g4-add-two-mixed-numbers`) | wrm-order | KEEP |
| G4 Subtract fractions (`g4-subtract-fractions`) | G3 Fractions on a number line (`g3-fractions-on-a-number-line`) | cross-grade | DROP |
| G4 Subtract from a mixed number (`g4-subtract-from-a-mixed-number`) | G4 Subtract fractions (`g4-subtract-fractions`) | wrm-order | KEEP |
| G4 Subtract from a mixed number (`g4-subtract-from-a-mixed-number`) | G3 Fractions on a number line (`g3-fractions-on-a-number-line`) | cross-grade | DROP |
| G4 Subtract from a mixed number - breaking the whole (`g4-subtract-from-a-mixed-number-breaking-the-whole`) | G4 Subtract from a mixed number (`g4-subtract-from-a-mixed-number`) | wrm-order | KEEP |
| G4 Subtract from a mixed number - breaking the whole (`g4-subtract-from-a-mixed-number-breaking-the-whole`) | G3 Understand the whole (`g3-understand-the-whole`) | cross-grade | KEEP |
| G4 Subtract two mixed numbers (`g4-subtract-two-mixed-numbers`) | G4 Subtract from a mixed number - breaking the whole (`g4-subtract-from-a-mixed-number-breaking-the-whole`) | wrm-order | KEEP |
| G4 Subtract two mixed numbers (`g4-subtract-two-mixed-numbers`) | G3 Fractions on a number line (`g3-fractions-on-a-number-line`) | cross-grade | DROP |
| G5 Place value within 1 (`g5-place-value-within-1`) | G4 Thousandths on a place value chart (`g4-thousandths-on-a-place-value-chart`) | cross-grade | KEEP |
| G5 Place value - integers and decimals (`g5-place-value-integers-and-decimals`) | G5 Place value within 1 (`g5-place-value-within-1`) | wrm-order | KEEP |
| G5 Place value - integers and decimals (`g5-place-value-integers-and-decimals`) | G4 Thousandths on a place value chart (`g4-thousandths-on-a-place-value-chart`) | cross-grade | KEEP |
| G5 Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left (`g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left`) | G5 Place value - integers and decimals (`g5-place-value-integers-and-decimals`) | wrm-order | KEEP |
| G5 Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left (`g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left`) | G4 Thousandths on a place value chart (`g4-thousandths-on-a-place-value-chart`) | cross-grade | KEEP |
| G5 Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern (`g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern`) | G5 Round decimals (`g5-round-decimals`) | wrm-order | DROP |
| G5 Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern (`g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern`) | G4 Round to 1 decimal place (`g4-round-to-1-decimal-place`) | cross-grade | DROP |
| G5 Add and subtract decimals (`g5-add-and-subtract-decimals`) | G5 Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern (`g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern`) | wrm-order | KEEP |
| G5 Add and subtract decimals (`g5-add-and-subtract-decimals`) | G4 Thousandths as decimals (`g4-thousandths-as-decimals`) | cross-grade | KEEP |
| G5 Divide by a decimal (`g5-divide-by-a-decimal`) | G5 Add and subtract decimals (`g5-add-and-subtract-decimals`) | wrm-order | KEEP |
| G5 Divide by a decimal (`g5-divide-by-a-decimal`) | G4 Thousandths as decimals (`g4-thousandths-as-decimals`) | cross-grade | KEEP |
| G5 Multiply decimals by decimals (`g5-multiply-decimals-by-decimals`) | G5 Divide by a decimal (`g5-divide-by-a-decimal`) | wrm-order | KEEP |
| G5 Multiply decimals by decimals (`g5-multiply-decimals-by-decimals`) | G4 Thousandths as decimals (`g4-thousandths-as-decimals`) | cross-grade | KEEP |
| G5 Multiply decimals by integers (`g5-multiply-decimals-by-integers`) | G5 Multiply decimals by decimals (`g5-multiply-decimals-by-decimals`) | wrm-order | KEEP |
| G5 Multiply decimals by integers (`g5-multiply-decimals-by-integers`) | G4 Thousandths as decimals (`g4-thousandths-as-decimals`) | cross-grade | KEEP |
| G5 Divide decimals by integers (`g5-divide-decimals-by-integers`) | G5 Multiply decimals by integers (`g5-multiply-decimals-by-integers`) | wrm-order | KEEP |
| G5 Divide decimals by integers (`g5-divide-decimals-by-integers`) | G4 Thousandths as decimals (`g4-thousandths-as-decimals`) | cross-grade | KEEP |
| G5 Multiply and divide decimals in context (`g5-multiply-and-divide-decimals-in-context`) | G5 Divide decimals by integers (`g5-divide-decimals-by-integers`) | wrm-order | KEEP |
| G5 Multiply and divide decimals in context (`g5-multiply-and-divide-decimals-in-context`) | G4 Thousandths as decimals (`g4-thousandths-as-decimals`) | cross-grade | KEEP |
| G5 Mixed questions with fractions (`g5-mixed-questions-with-fractions`) | G5 Divide any fraction by an integer (`g5-divide-any-fraction-by-an-integer`) | wrm-order | KEEP |
| G5 Mixed questions with fractions (`g5-mixed-questions-with-fractions`) | G4 Convert mixed numbers to improper fractions (`g4-convert-mixed-numbers-to-improper-fractions`) | cross-grade | KEEP |
| G5 Decimal and fraction equivalents (`g5-decimal-and-fraction-equivalents`) | G4 Equivalent fractions and decimals (`g4-equivalent-fractions-and-decimals`) | cross-grade | KEEP |
| G5 Fractions as division (`g5-fractions-as-division`) | G5 Decimal and fraction equivalents (`g5-decimal-and-fraction-equivalents`) | wrm-order | KEEP |
| G5 Fractions as division (`g5-fractions-as-division`) | G4 Subtract fractions (`g4-subtract-fractions`) | cross-grade | DROP |
| G1 Introduction to parts and whole (`g1-introduction-to-parts-and-whole`) | PK Composition to 10 (Counting and Place Value) (`pk-composition-to-10`) | review-d15 | MISSING |
| G1 Equal and unequal parts (`g1-equal-and-unequal-parts`) | PK Sharing (Multiplication, Division, Operations) (`pk-sharing`) | review-d15 | MISSING |
| G1 Find a quarter (`g1-find-a-quarter`) | PK Sharing (Multiplication, Division, Operations) (`pk-sharing`) | review-d15 | MISSING |
| G2 Partition a rectangle into rows and columns of squares (`g2-partition-a-rectangle-into-rows-and-columns-of-squares`) | G1 Compose and recompose shapes (Geometry) (`g1-compose-and-recompose-shapes`) | review-d15 | MISSING |
| G2 Partition a rectangle into rows and columns of squares (`g2-partition-a-rectangle-into-rows-and-columns-of-squares`) | G1 Equal and unequal parts (`g1-equal-and-unequal-parts`) | review-d15 | MISSING |
| G5 Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern (`g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern`) | G4 Thousandths on a place value chart (`g4-thousandths-on-a-place-value-chart`) | review-d15 | MISSING |
| G5 Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern (`g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern`) | G5 Powers of 10 (Counting and Place Value) (`g5-powers-of-10`) | review-d15 | MISSING |
| G5 Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern (`g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern`) | G5 Divide by 10, 100 and 1,000 (Multiplication, Division, Operations) (`g5-divide-by-10-100-and-1000`) | review-d15 | MISSING |
| G5 Fractions as division (`g5-fractions-as-division`) | G4 Convert improper fractions to mixed numbers (`g4-convert-improper-fractions-to-mixed-numbers`) | review-d15 | MISSING |
| G4 Add fractions within 1 (`g4-add-fractions-within-1`) | G3 Equivalent fraction families (`g3-equivalent-fraction-families`) | review-d15 | MISSING |
| G4 Subtract fractions (`g4-subtract-fractions`) | G3 Equivalent fraction families (`g3-equivalent-fraction-families`) | review-d15 | MISSING |
| G4 Add fractions with total greater than 1 (`g4-add-fractions-with-total-greater-than-1`) | G3 Understand improper fractions (`g3-understand-improper-fractions`) | review-d15 | MISSING |
| G4 Add to a mixed number (`g4-add-to-a-mixed-number`) | G3 Understand improper fractions (`g3-understand-improper-fractions`) | review-d15 | MISSING |
| G4 Add two mixed numbers (`g4-add-two-mixed-numbers`) | G3 Understand improper fractions (`g3-understand-improper-fractions`) | review-d15 | MISSING |
| G4 Subtract from a mixed number (`g4-subtract-from-a-mixed-number`) | G3 Understand improper fractions (`g3-understand-improper-fractions`) | review-d15 | MISSING |
| G4 Subtract two mixed numbers (`g4-subtract-two-mixed-numbers`) | G3 Understand improper fractions (`g3-understand-improper-fractions`) | review-d15 | MISSING |

### Measurement

| Critical step | Requires | Kind | Verdict |
|---|---|---|---|
| PK Explore simple patterns (`pk-explore-simple-patterns`) | PK Compare size (`pk-compare-size`) | wrm-order | DROP |
| PK Compare mass (`pk-compare-mass-spring`) | PK Compare capacity (`pk-compare-capacity`) | wrm-order | DROP |
| PK Copy and continue simple patterns (`pk-copy-and-continue-simple-patterns`) | PK Explore simple patterns (`pk-explore-simple-patterns`) | wrm-order | KEEP |
| PK Explore capacity (`pk-explore-capacity`) | PK Find a balance (`pk-find-a-balance`) | wrm-order | DROP |
| PK Compare length (`pk-compare-length`) | PK Explore length (`pk-explore-length`) | wrm-order | KEEP |
| PK Compare height (`pk-compare-height`) | PK Compare length (`pk-compare-length`) | wrm-order | KEEP |
| K Compare lengths and heights (`k-compare-lengths-and-heights`) | K Sort into categories, count each group and find the total (`k-sort-into-categories-count-each-group-and-find-the-total`) | wrm-order | DROP |
| K Compare lengths and heights (`k-compare-lengths-and-heights`) | PK Compare height (`pk-compare-height`) | cross-grade | KEEP |
| K Measure mass (`k-measure-mass`) | K Heavier and lighter (`k-heavier-and-lighter`) | wrm-order | KEEP |
| K Measure mass (`k-measure-mass`) | PK Compare mass (`pk-compare-mass-spring`) | cross-grade | KEEP |
| K Full and empty (`k-full-and-empty`) | K Compare mass (`k-compare-mass`) | wrm-order | DROP |
| K Full and empty (`k-full-and-empty`) | PK Explore capacity (`pk-explore-capacity`) | cross-grade | KEEP |
| K Measure capacity (`k-measure-capacity`) | K Compare volume (`k-compare-volume`) | wrm-order | KEEP |
| K Measure capacity (`k-measure-capacity`) | PK Explore capacity (`pk-explore-capacity`) | cross-grade | KEEP |
| G1 Measure length with cubes (`g1-measure-in-centimetres`) | K Compare lengths and heights (`k-compare-lengths-and-heights`) | cross-grade | KEEP |
| G1 Compare lengths and heights (`g1-compare-lengths-and-heights`) | G1 Measure length with cubes (`g1-measure-in-centimetres`) | wrm-order | KEEP |
| G1 Compare lengths and heights (`g1-compare-lengths-and-heights`) | K Compare lengths and heights (`k-compare-lengths-and-heights`) | cross-grade | KEEP |
| G1 Order lengths and heights (`g1-order-lengths-and-heights`) | G1 Compare lengths and heights (`g1-compare-lengths-and-heights`) | wrm-order | KEEP |
| G1 Order lengths and heights (`g1-order-lengths-and-heights`) | K Compare lengths and heights (`k-compare-lengths-and-heights`) | cross-grade | KEEP |
| G1 O'clock and half past (`g1-o-clock-and-half-past`) | K Months of the year (`k-months-of-the-year`) | cross-grade | DROP |
| G1 Hours in a day (`g1-hours-in-a-day`) | G1 O'clock and half past (`g1-o-clock-and-half-past`) | wrm-order | KEEP |
| G1 Hours in a day (`g1-hours-in-a-day`) | K Months of the year (`k-months-of-the-year`) | cross-grade | DROP |
| G1 Minutes in an hour (`g1-minutes-in-an-hour`) | G1 Hours in a day (`g1-hours-in-a-day`) | wrm-order | KEEP |
| G1 Minutes in an hour (`g1-minutes-in-an-hour`) | K Months of the year (`k-months-of-the-year`) | cross-grade | DROP |
| G2 Add and subtract within 100 on a number line (jumps of tens and ones) (`g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones`) | G1 Order lengths and heights (`g1-order-lengths-and-heights`) | cross-grade | DROP |
| G2 Measure in meters and centimeters (`g2-measure-in-metres-and-centimetres`) | G2 Add and subtract within 100 on a number line (jumps of tens and ones) (`g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones`) | wrm-order | KEEP |
| G2 Measure in meters and centimeters (`g2-measure-in-metres-and-centimetres`) | G1 Measure length with cubes (`g1-measure-in-centimetres`) | cross-grade | KEEP |
| G2 Measure in millimeters (`g2-measure-in-millimetres`) | G2 Measure in meters and centimeters (`g2-measure-in-metres-and-centimetres`) | wrm-order | KEEP |
| G2 Measure in millimeters (`g2-measure-in-millimetres`) | G1 Measure length with cubes (`g1-measure-in-centimetres`) | cross-grade | KEEP |
| G2 Measure in centimeters and millimeters (`g2-measure-in-centimetres-and-millimetres`) | G2 Measure in millimeters (`g2-measure-in-millimetres`) | wrm-order | KEEP |
| G2 Measure in centimeters and millimeters (`g2-measure-in-centimetres-and-millimetres`) | G1 Measure length with cubes (`g1-measure-in-centimetres`) | cross-grade | KEEP |
| G2 Meters, centimeters and millimeters (`g2-metres-centimetres-and-millimetres`) | G2 Measure in centimeters and millimeters (`g2-measure-in-centimetres-and-millimetres`) | wrm-order | KEEP |
| G2 Meters, centimeters and millimeters (`g2-metres-centimetres-and-millimetres`) | G1 Order lengths and heights (`g1-order-lengths-and-heights`) | cross-grade | KEEP |
| G2 Add lengths (`g2-add-lengths`) | G2 Compare lengths (`g2-compare-lengths`) | wrm-order | DROP |
| G2 Add lengths (`g2-add-lengths`) | G1 Order lengths and heights (`g1-order-lengths-and-heights`) | cross-grade | KEEP |
| G2 Subtract lengths (`g2-subtract-lengths`) | G2 Add lengths (`g2-add-lengths`) | wrm-order | KEEP |
| G2 Subtract lengths (`g2-subtract-lengths`) | G1 Order lengths and heights (`g1-order-lengths-and-heights`) | cross-grade | KEEP |
| G2 Solve 'longer by' problems using bar models (`g2-solve-longer-by-problems-using-bar-models`) | G2 Show measurement data on a line plot (`g2-show-measurement-data-on-a-line-plot`) | wrm-order | DROP |
| G2 Solve 'longer by' problems using bar models (`g2-solve-longer-by-problems-using-bar-models`) | G1 Order lengths and heights (`g1-order-lengths-and-heights`) | cross-grade | KEEP |
| G2 Solve 'shorter by' problems using bar models (`g2-solve-shorter-by-problems-using-bar-models`) | G2 Solve 'longer by' problems using bar models (`g2-solve-longer-by-problems-using-bar-models`) | wrm-order | KEEP |
| G2 Solve 'shorter by' problems using bar models (`g2-solve-shorter-by-problems-using-bar-models`) | G1 Order lengths and heights (`g1-order-lengths-and-heights`) | cross-grade | KEEP |
| G2 Riyals and dirhams (`g2-pounds-and-pence-us-dollars-cents`) | G1 Minutes in an hour (`g1-minutes-in-an-hour`) | cross-grade | DROP |
| G2 Convert riyals and dirhams (`g2-convert-pounds-and-pence-us-dollars-cents`) | G2 Riyals and dirhams (`g2-pounds-and-pence-us-dollars-cents`) | wrm-order | KEEP |
| G2 Convert riyals and dirhams (`g2-convert-pounds-and-pence-us-dollars-cents`) | G1 Minutes in an hour (`g1-minutes-in-an-hour`) | cross-grade | DROP |
| G2 Add money (riyals and dirhams) (`g2-add-money-us-dollars-cents`) | G2 Convert riyals and dirhams (`g2-convert-pounds-and-pence-us-dollars-cents`) | wrm-order | KEEP |
| G2 Add money (riyals and dirhams) (`g2-add-money-us-dollars-cents`) | G1 Minutes in an hour (`g1-minutes-in-an-hour`) | cross-grade | DROP |
| G2 Subtract money (riyals and dirhams) (`g2-subtract-money-us-dollars-cents`) | G2 Add money (riyals and dirhams) (`g2-add-money-us-dollars-cents`) | wrm-order | KEEP |
| G2 Subtract money (riyals and dirhams) (`g2-subtract-money-us-dollars-cents`) | G1 Minutes in an hour (`g1-minutes-in-an-hour`) | cross-grade | DROP |
| G2 Find change (riyals and dirhams) (`g2-find-change-us-dollars-cents`) | G2 Subtract money (riyals and dirhams) (`g2-subtract-money-us-dollars-cents`) | wrm-order | KEEP |
| G2 Find change (riyals and dirhams) (`g2-find-change-us-dollars-cents`) | G1 Mixed addition and subtraction (Addition and Subtraction) (`g1-mixed-addition-and-subtraction`) | cross-grade | KEEP |
| G3 Partition shapes into equal areas (`g3-partition-shapes-into-equal-areas`) | G2 Measure lengths of a set of objects to the nearest whole unit (`g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit`) | cross-grade | DROP |
| G3 What is area? (`g3-what-is-area`) | G2 Solve 'shorter by' problems using bar models (`g2-solve-shorter-by-problems-using-bar-models`) | cross-grade | DROP |
| G3 Make shapes (`g3-make-shapes`) | G3 Count squares (`g3-count-squares`) | wrm-order | KEEP |
| G3 Make shapes (`g3-make-shapes`) | G2 Solve 'shorter by' problems using bar models (`g2-solve-shorter-by-problems-using-bar-models`) | cross-grade | DROP |
| G3 Years, months, weeks and days (`g3-years-months-weeks-and-days`) | G2 Years, months and days (`g2-years-months-and-days`) | cross-grade | KEEP |
| G3 Hours, minutes and seconds (`g3-hours-minutes-and-seconds`) | G3 Years, months, weeks and days (`g3-years-months-weeks-and-days`) | wrm-order | KEEP |
| G3 Hours, minutes and seconds (`g3-hours-minutes-and-seconds`) | G2 Minutes and seconds (`g2-minutes-and-seconds`) | cross-grade | KEEP |
| G3 Convert between analogue and digital times (`g3-convert-between-analogue-and-digital-times`) | G3 Hours, minutes and seconds (`g3-hours-minutes-and-seconds`) | wrm-order | KEEP |
| G3 Convert between analogue and digital times (`g3-convert-between-analogue-and-digital-times`) | G2 Read time on a digital clock (`g2-read-time-on-a-digital-clock`) | cross-grade | KEEP |
| G3 Convert to the 24 hour clock (`g3-convert-to-the-24-hour-clock`) | G3 Convert between analogue and digital times (`g3-convert-between-analogue-and-digital-times`) | wrm-order | KEEP |
| G3 Convert to the 24 hour clock (`g3-convert-to-the-24-hour-clock`) | G2 Days and hours (`g2-days-and-hours`) | cross-grade | KEEP |
| G3 Convert from the 24 hour clock (`g3-convert-from-the-24-hour-clock`) | G3 Convert to the 24 hour clock (`g3-convert-to-the-24-hour-clock`) | wrm-order | KEEP |
| G3 Convert from the 24 hour clock (`g3-convert-from-the-24-hour-clock`) | G2 Days and hours (`g2-days-and-hours`) | cross-grade | KEEP |
| G3 Measure to the half and quarter inch (`g3-measure-to-the-half-and-quarter-inch`) | G3 Perimeter of polygons (`g3-perimeter-of-polygons`) | wrm-order | DROP |
| G3 Measure to the half and quarter inch (`g3-measure-to-the-half-and-quarter-inch`) | G2 Measure in meters and centimeters (`g2-measure-in-metres-and-centimetres`) | cross-grade | KEEP |
| G3 Build a line plot from inch measurements (`g3-build-a-line-plot-from-inch-measurements`) | G3 Measure to the half and quarter inch (`g3-measure-to-the-half-and-quarter-inch`) | wrm-order | KEEP |
| G3 Build a line plot from inch measurements (`g3-build-a-line-plot-from-inch-measurements`) | G2 Show measurement data on a line plot (`g2-show-measurement-data-on-a-line-plot`) | cross-grade | KEEP |
| G4 Kilograms and kilometers (`g4-kilograms-and-kilometres`) | G4 Line plots with fractions (`g4-line-plots-with-fractions`) | wrm-order | DROP |
| G4 Kilograms and kilometers (`g4-kilograms-and-kilometres`) | G3 Convert between pounds and pence (`g3-convert-between-pounds-and-pence`) | cross-grade | DROP |
| G4 Millimeters and milliliters (`g4-millimetres-and-millilitres`) | G4 Kilograms and kilometers (`g4-kilograms-and-kilometres`) | wrm-order | KEEP |
| G4 Millimeters and milliliters (`g4-millimetres-and-millilitres`) | G3 Convert between pounds and pence (`g3-convert-between-pounds-and-pence`) | cross-grade | DROP |
| G4 Customary capacity: cups, pints, quarts and gallons (`g4-customary-capacity-cups-pints-quarts-and-gallons`) | G4 Millimeters and milliliters (`g4-millimetres-and-millilitres`) | wrm-order | KEEP |
| G4 Customary capacity: cups, pints, quarts and gallons (`g4-customary-capacity-cups-pints-quarts-and-gallons`) | G3 Convert between pounds and pence (`g3-convert-between-pounds-and-pence`) | cross-grade | DROP |
| G4 Convert units of length (`g4-convert-units-of-length`) | G4 Customary capacity: cups, pints, quarts and gallons (`g4-customary-capacity-cups-pints-quarts-and-gallons`) | wrm-order | KEEP |
| G4 Convert units of length (`g4-convert-units-of-length`) | G3 Convert between pounds and pence (`g3-convert-between-pounds-and-pence`) | cross-grade | DROP |
| G4 Convert units of time (`g4-convert-units-of-time`) | G4 Convert units of length (`g4-convert-units-of-length`) | wrm-order | KEEP |
| G4 Convert units of time (`g4-convert-units-of-time`) | G3 Convert between pounds and pence (`g3-convert-between-pounds-and-pence`) | cross-grade | DROP |
| G4 Customary length and weight - inches, feet, yards, ounces and pounds (`g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds`) | G4 Convert units of time (`g4-convert-units-of-time`) | wrm-order | KEEP |
| G4 Customary length and weight - inches, feet, yards, ounces and pounds (`g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds`) | G3 Convert between pounds and pence (`g3-convert-between-pounds-and-pence`) | cross-grade | DROP |
| G4 Measurement word problems: distance, time, mass, money and capacity (`g4-measurement-word-problems-distance-time-mass-money-and-capacity`) | G4 Customary length and weight - inches, feet, yards, ounces and pounds (`g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds`) | wrm-order | KEEP |
| G4 Measurement word problems: distance, time, mass, money and capacity (`g4-measurement-word-problems-distance-time-mass-money-and-capacity`) | G3 Solve problems with money (US: dollars & cents) (`g3-solve-problems-with-money-us-dollars-cents`) | cross-grade | KEEP |
| G4 Convert between metric and imperial units (`g4-convert-between-metric-and-imperial-units`) | G4 Measurement word problems: distance, time, mass, money and capacity (`g4-measurement-word-problems-distance-time-mass-money-and-capacity`) | wrm-order | KEEP |
| G4 Convert between metric and imperial units (`g4-convert-between-metric-and-imperial-units`) | G3 Convert between pounds and pence (`g3-convert-between-pounds-and-pence`) | cross-grade | DROP |
| G4 Calculate with timetables (`g4-calculate-with-timetables`) | G4 Convert between metric and imperial units (`g4-convert-between-metric-and-imperial-units`) | wrm-order | KEEP |
| G4 Calculate with timetables (`g4-calculate-with-timetables`) | G3 Calculate with money (US: dollars & cents) (`g3-calculate-with-money-us-dollars-cents`) | cross-grade | DROP |
| G5 Metric measures (`g5-metric-measures`) | G4 Convert units of length (`g4-convert-units-of-length`) | cross-grade | KEEP |
| G5 Convert metric measures (`g5-convert-metric-measures`) | G5 Metric measures (`g5-metric-measures`) | wrm-order | KEEP |
| G5 Convert metric measures (`g5-convert-metric-measures`) | G4 Convert units of length (`g4-convert-units-of-length`) | cross-grade | KEEP |
| G5 Calculate with metric measures (`g5-calculate-with-metric-measures`) | G5 Convert metric measures (`g5-convert-metric-measures`) | wrm-order | KEEP |
| G5 Calculate with metric measures (`g5-calculate-with-metric-measures`) | G4 Convert units of length (`g4-convert-units-of-length`) | cross-grade | KEEP |
| G5 Convert customary units of length (inches, feet, yards, miles) (`g5-convert-customary-units-of-length-inches-feet-yards-miles`) | G4 Convert units of length (`g4-convert-units-of-length`) | cross-grade | KEEP |
| G5 Miles and kilometers (`g5-miles-and-kilometres`) | G5 Calculate with metric measures (`g5-calculate-with-metric-measures`) | wrm-order | KEEP |
| G5 Miles and kilometers (`g5-miles-and-kilometres`) | G4 Convert units of length (`g4-convert-units-of-length`) | cross-grade | KEEP |
| G5 Imperial measures (`g5-imperial-measures`) | G5 Miles and kilometers (`g5-miles-and-kilometres`) | wrm-order | KEEP |
| G5 Imperial measures (`g5-imperial-measures`) | G4 Convert units of length (`g4-convert-units-of-length`) | cross-grade | KEEP |
| G5 Volume of a cuboid (`g5-volume-of-a-cuboid`) | G5 Volume - counting cubes (`g5-volume-counting-cubes`) | wrm-order | KEEP |
| G5 Volume of a cuboid (`g5-volume-of-a-cuboid`) | G4 Estimate capacity (`g4-estimate-capacity`) | cross-grade | DROP |
| G5 Volume of composite solids (`g5-volume-of-composite-solids`) | G5 Volume of a cuboid (`g5-volume-of-a-cuboid`) | wrm-order | KEEP |
| G5 Volume of composite solids (`g5-volume-of-composite-solids`) | G4 Estimate capacity (`g4-estimate-capacity`) | cross-grade | DROP |
| PK Compare mass (`pk-compare-mass-spring`) | PK Compare mass (`pk-compare-mass`) | review-d15 | MISSING |
| PK Explore capacity (`pk-explore-capacity`) | PK Compare capacity (`pk-compare-capacity`) | review-d15 | MISSING |
| G1 O'clock and half past (`g1-o-clock-and-half-past`) | K Count within 20 (Counting and Place Value) (`k-count-within-20`) | review-d15 | MISSING |
| G1 Minutes in an hour (`g1-minutes-in-an-hour`) | G1 Count in 2s, 5s and 10s (Counting and Place Value) (`g1-count-in-2s-5s-and-10s`) | review-d15 | MISSING |
| G2 Add and subtract within 100 on a number line (jumps of tens and ones) (`g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones`) | G1 10s and 1s on the number line to 100 (Counting and Place Value) (`g1-10s-and-1s-on-the-number-line-to-100`) | review-d15 | MISSING |
| G2 Add lengths (`g2-add-lengths`) | G2 Measure in meters and centimeters (`g2-measure-in-metres-and-centimetres`) | review-d15 | MISSING |
| G2 Solve 'longer by' problems using bar models (`g2-solve-longer-by-problems-using-bar-models`) | G2 Compare lengths (`g2-compare-lengths`) | review-d15 | MISSING |
| G2 Riyals and dirhams (`g2-pounds-and-pence-us-dollars-cents`) | G1 Count in 2s, 5s and 10s (Counting and Place Value) (`g1-count-in-2s-5s-and-10s`) | review-d15 | MISSING |
| G2 Add money (riyals and dirhams) (`g2-add-money-us-dollars-cents`) | G1 Add two 2-digit numbers (across a 10) (Addition and Subtraction) (`g1-add-two-2-digit-numbers-across-a-10`) | review-d15 | MISSING |
| G3 Partition shapes into equal areas (`g3-partition-shapes-into-equal-areas`) | G2 Understand the whole (Fractions, Decimals and Percentages) (`g2-understand-the-whole`) | review-d15 | MISSING |
| G3 Partition shapes into equal areas (`g3-partition-shapes-into-equal-areas`) | G2 Partition a rectangle into rows and columns of squares (Fractions, Decimals and Percentages) (`g2-partition-a-rectangle-into-rows-and-columns-of-squares`) | review-d15 | MISSING |
| G3 What is area? (`g3-what-is-area`) | G2 Partition a rectangle into rows and columns of squares (Fractions, Decimals and Percentages) (`g2-partition-a-rectangle-into-rows-and-columns-of-squares`) | review-d15 | MISSING |
| G3 Measure to the half and quarter inch (`g3-measure-to-the-half-and-quarter-inch`) | G3 Fractions on a number line (Fractions, Decimals and Percentages) (`g3-fractions-on-a-number-line`) | review-d15 | MISSING |
| G4 Kilograms and kilometers (`g4-kilograms-and-kilometres`) | G3 Measure and estimate mass and liquid volume (g, kg, ml, l) (`g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l`) | review-d15 | MISSING |
| G4 Kilograms and kilometers (`g4-kilograms-and-kilometres`) | G4 Multiply by 10, 100 and 1,000 (Multiplication, Division, Operations) (`g4-multiply-by-10-100-and-1000`) | review-d15 | MISSING |
| G4 Millimeters and milliliters (`g4-millimetres-and-millilitres`) | G3 Measure and estimate mass and liquid volume (g, kg, ml, l) (`g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l`) | review-d15 | MISSING |
| G4 Convert units of length (`g4-convert-units-of-length`) | G2 Meters, centimeters and millimeters (`g2-metres-centimetres-and-millimetres`) | review-d15 | MISSING |
| G4 Convert units of time (`g4-convert-units-of-time`) | G3 Hours, minutes and seconds (`g3-hours-minutes-and-seconds`) | review-d15 | MISSING |
| G4 Convert units of time (`g4-convert-units-of-time`) | G3 Years, months, weeks and days (`g3-years-months-weeks-and-days`) | review-d15 | MISSING |
| G4 Customary length and weight - inches, feet, yards, ounces and pounds (`g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds`) | G3 Measure to the half and quarter inch (`g3-measure-to-the-half-and-quarter-inch`) | review-d15 | MISSING |
| G4 Calculate with timetables (`g4-calculate-with-timetables`) | G3 Convert from the 24 hour clock (`g3-convert-from-the-24-hour-clock`) | review-d15 | MISSING |
| G4 Calculate with timetables (`g4-calculate-with-timetables`) | G4 Read and interpret timetables (Statistics and Data) (`g4-read-and-interpret-timetables`) | review-d15 | MISSING |
| G5 Volume of a cuboid (`g5-volume-of-a-cuboid`) | G4 Area of rectangles (`g4-area-of-rectangles`) | review-d15 | MISSING |
| G5 Volume of composite solids (`g5-volume-of-composite-solids`) | G4 Area of compound shapes (`g4-area-of-compound-shapes`) | review-d15 | MISSING |
| G5 Convert customary units of length (inches, feet, yards, miles) (`g5-convert-customary-units-of-length-inches-feet-yards-miles`) | G4 Customary length and weight - inches, feet, yards, ounces and pounds (`g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds`) | review-d15 | MISSING |
| G5 Imperial measures (`g5-imperial-measures`) | G4 Customary length and weight - inches, feet, yards, ounces and pounds (`g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds`) | review-d15 | MISSING |
| PK Talk about time (`pk-talk-about-time`) | PK My day and night (Geometry) (`pk-my-day-and-night`) | review-d15 | MISSING (feeds a non-critical step) |

### Geometry

| Critical step | Requires | Kind | Verdict |
|---|---|---|---|
| PK Describe position (`pk-describe-position`) | PK Shapes in the environment (`pk-shapes-in-the-environment`) | wrm-order | DROP |
| PK My day and night (`pk-my-day-and-night`) | PK Combine shapes with 4 sides (`pk-combine-shapes-with-4-sides`) | wrm-order | DROP |
| PK Copy and continue patterns (`pk-copy-and-continue-patterns`) | PK Use 3-D shapes for tasks (`pk-use-3-d-shapes-for-tasks`) | wrm-order | DROP |
| PK Compose shapes (`pk-compose-shapes`) | PK Manipulate shapes (`pk-manipulate-shapes`) | wrm-order | KEEP |
| PK Decompose shapes (`pk-decompose-shapes`) | PK Explain shape arrangements (`pk-explain-shape-arrangements`) | wrm-order | KEEP |
| PK Describe positions (`pk-describe-positions`) | PK Replicate and build scenes and constructions (`pk-replicate-and-build-scenes-and-constructions`) | wrm-order | DROP |
| K Describe turns (`k-describe-turns`) | PK Describe positions (`pk-describe-positions`) | cross-grade | KEEP |
| K Describe position - left and right (`k-describe-position-left-and-right`) | K Describe turns (`k-describe-turns`) | wrm-order | KEEP |
| K Describe position - left and right (`k-describe-position-left-and-right`) | PK Describe position (`pk-describe-position`) | cross-grade | KEEP |
| K Describe position - forwards and backwards (`k-describe-position-forwards-and-backwards`) | K Describe position - left and right (`k-describe-position-left-and-right`) | wrm-order | KEEP |
| K Describe position - forwards and backwards (`k-describe-position-forwards-and-backwards`) | PK Describe position (`pk-describe-position`) | cross-grade | KEEP |
| K Describe position - above and below (`k-describe-position-above-and-below`) | K Describe position - forwards and backwards (`k-describe-position-forwards-and-backwards`) | wrm-order | KEEP |
| K Describe position - above and below (`k-describe-position-above-and-below`) | PK Describe position (`pk-describe-position`) | cross-grade | KEEP |
| G1 Count sides on 2D shapes (`g1-count-sides-on-2d-shapes`) | K Sort 2D shapes (`k-sort-2d-shapes`) | cross-grade | KEEP |
| G1 Count vertices on 2D shapes (`g1-count-vertices-on-2d-shapes`) | G1 Count sides on 2D shapes (`g1-count-sides-on-2d-shapes`) | wrm-order | KEEP |
| G1 Count vertices on 2D shapes (`g1-count-vertices-on-2d-shapes`) | K Sort 2D shapes (`k-sort-2d-shapes`) | cross-grade | KEEP |
| G1 Draw 2D shapes (`g1-draw-2d-shapes`) | G1 Count vertices on 2D shapes (`g1-count-vertices-on-2d-shapes`) | wrm-order | KEEP |
| G1 Draw 2D shapes (`g1-draw-2d-shapes`) | K Build and draw shapes (`k-build-and-draw-shapes`) | cross-grade | KEEP |
| G1 Sort 2D shapes (`g1-sort-2d-shapes`) | G1 Draw 2D shapes (`g1-draw-2d-shapes`) | wrm-order | KEEP |
| G1 Sort 2D shapes (`g1-sort-2d-shapes`) | K Sort 2D shapes (`k-sort-2d-shapes`) | cross-grade | KEEP |
| G1 Count faces on 3D shapes (`g1-count-faces-on-3d-shapes`) | G1 Sort 2D shapes (`g1-sort-2d-shapes`) | wrm-order | KEEP |
| G1 Count faces on 3D shapes (`g1-count-faces-on-3d-shapes`) | K Patterns with 2D and 3D shapes (`k-patterns-with-2d-and-3d-shapes`) | cross-grade | DROP |
| G1 Recognize 2D and 3D shapes (`g1-recognise-2d-and-3d-shapes`) | G1 Count faces on 3D shapes (`g1-count-faces-on-3d-shapes`) | wrm-order | KEEP |
| G1 Recognize 2D and 3D shapes (`g1-recognise-2d-and-3d-shapes`) | K Patterns with 2D and 3D shapes (`k-patterns-with-2d-and-3d-shapes`) | cross-grade | DROP |
| G1 Count edges on 3D shapes (`g1-count-edges-on-3d-shapes`) | G1 Recognize 2D and 3D shapes (`g1-recognise-2d-and-3d-shapes`) | wrm-order | KEEP |
| G1 Count edges on 3D shapes (`g1-count-edges-on-3d-shapes`) | K Patterns with 2D and 3D shapes (`k-patterns-with-2d-and-3d-shapes`) | cross-grade | DROP |
| G1 Count vertices on 3D shapes (`g1-count-vertices-on-3d-shapes`) | G1 Count edges on 3D shapes (`g1-count-edges-on-3d-shapes`) | wrm-order | KEEP |
| G1 Count vertices on 3D shapes (`g1-count-vertices-on-3d-shapes`) | K Patterns with 2D and 3D shapes (`k-patterns-with-2d-and-3d-shapes`) | cross-grade | DROP |
| G1 Sort 3D shapes (`g1-sort-3d-shapes`) | G1 Count vertices on 3D shapes (`g1-count-vertices-on-3d-shapes`) | wrm-order | KEEP |
| G1 Sort 3D shapes (`g1-sort-3d-shapes`) | K Sort 2D shapes (`k-sort-2d-shapes`) | cross-grade | DROP |
| G1 Compose and recompose shapes (`g1-compose-and-recompose-shapes`) | K Sort 2D shapes (`k-sort-2d-shapes`) | cross-grade | DROP |
| G1 Shape patterns with turns (`g1-shape-patterns-with-turns`) | G1 Describe movement and turns (`g1-describe-movement-and-turns`) | wrm-order | KEEP |
| G1 Shape patterns with turns (`g1-shape-patterns-with-turns`) | K Describe turns (`k-describe-turns`) | cross-grade | KEEP |
| G2 Measure and draw accurately (`g2-measure-and-draw-accurately`) | G1 Draw 2D shapes (`g1-draw-2d-shapes`) | cross-grade | KEEP |
| G2 Turns and angles (`g2-turns-and-angles`) | G2 Measure and draw accurately (`g2-measure-and-draw-accurately`) | wrm-order | KEEP |
| G2 Turns and angles (`g2-turns-and-angles`) | G1 Describe turns (`g1-describe-turns`) | cross-grade | KEEP |
| G2 Recognize and describe 2D shapes (`g2-recognise-and-describe-2d-shapes`) | G2 Turns and angles (`g2-turns-and-angles`) | wrm-order | KEEP |
| G2 Recognize and describe 2D shapes (`g2-recognise-and-describe-2d-shapes`) | G1 Recognize 2D and 3D shapes (`g1-recognise-2d-and-3d-shapes`) | cross-grade | KEEP |
| G2 Recognize and describe 3D shapes (`g2-recognise-and-describe-3d-shapes`) | G2 Recognize and describe 2D shapes (`g2-recognise-and-describe-2d-shapes`) | wrm-order | KEEP |
| G2 Recognize and describe 3D shapes (`g2-recognise-and-describe-3d-shapes`) | G1 Recognize 2D and 3D shapes (`g1-recognise-2d-and-3d-shapes`) | cross-grade | KEEP |
| G2 Make 3D shapes (`g2-make-3d-shapes`) | G2 Recognize and describe 3D shapes (`g2-recognise-and-describe-3d-shapes`) | wrm-order | KEEP |
| G2 Make 3D shapes (`g2-make-3d-shapes`) | G1 Count vertices on 3D shapes (`g1-count-vertices-on-3d-shapes`) | cross-grade | KEEP |
| G2 Right angles (`g2-right-angles`) | G2 Make 3D shapes (`g2-make-3d-shapes`) | wrm-order | KEEP |
| G2 Right angles (`g2-right-angles`) | G1 Count vertices on 3D shapes (`g1-count-vertices-on-3d-shapes`) | cross-grade | DROP |
| G2 Draw polygons (`g2-draw-polygons`) | G2 Right angles (`g2-right-angles`) | wrm-order | KEEP |
| G2 Draw polygons (`g2-draw-polygons`) | G1 Draw 2D shapes (`g1-draw-2d-shapes`) | cross-grade | KEEP |
| G3 Polygons (`g3-polygons`) | G2 Draw polygons (`g2-draw-polygons`) | cross-grade | KEEP |
| G3 Triangles (`g3-triangles`) | G3 Polygons (`g3-polygons`) | wrm-order | KEEP |
| G3 Triangles (`g3-triangles`) | G2 Draw polygons (`g2-draw-polygons`) | cross-grade | KEEP |
| G3 Quadrilaterals (`g3-quadrilaterals`) | G3 Triangles (`g3-triangles`) | wrm-order | KEEP |
| G3 Quadrilaterals (`g3-quadrilaterals`) | G2 Draw polygons (`g2-draw-polygons`) | cross-grade | KEEP |
| G4 Points, lines, line segments and rays (`g4-points-lines-line-segments-and-rays`) | G3 Quadrilaterals (`g3-quadrilaterals`) | cross-grade | KEEP |
| G4 Classify angles (`g4-classify-angles`) | G4 Understand and use degrees (`g4-understand-and-use-degrees`) | wrm-order | KEEP |
| G4 Classify angles (`g4-classify-angles`) | G3 Quadrilaterals (`g3-quadrilaterals`) | cross-grade | DROP |
| G4 Draw lines and angles accurately (`g4-draw-lines-and-angles-accurately`) | G4 Measure angles up to 180° (`g4-measure-angles-up-to-180`) | wrm-order | KEEP |
| G4 Draw lines and angles accurately (`g4-draw-lines-and-angles-accurately`) | G3 Quadrilaterals (`g3-quadrilaterals`) | cross-grade | DROP |
| G4 Regular and irregular polygons (`g4-regular-and-irregular-polygons`) | G4 Draw lines and angles accurately (`g4-draw-lines-and-angles-accurately`) | wrm-order | KEEP |
| G4 Regular and irregular polygons (`g4-regular-and-irregular-polygons`) | G3 Polygons (`g3-polygons`) | cross-grade | KEEP |
| G4 Lengths and angles in shapes (`g4-lengths-and-angles-in-shapes`) | G4 Estimate angles (`g4-estimate-angles`) | wrm-order | KEEP |
| G4 Lengths and angles in shapes (`g4-lengths-and-angles-in-shapes`) | G3 Quadrilaterals (`g3-quadrilaterals`) | cross-grade | KEEP |
| G5 The first quadrant (`g5-the-first-quadrant`) | G4 Lengths and angles in shapes (`g4-lengths-and-angles-in-shapes`) | cross-grade | KEEP |
| G5 Classify two-dimensional figures in a hierarchy (`g5-classify-two-dimensional-figures-in-a-hierarchy`) | G5 Draw shapes accurately (`g5-draw-shapes-accurately`) | wrm-order | DROP |
| G5 Classify two-dimensional figures in a hierarchy (`g5-classify-two-dimensional-figures-in-a-hierarchy`) | G4 Regular and irregular polygons (`g4-regular-and-irregular-polygons`) | cross-grade | KEEP |
| PK Copy and continue patterns (`pk-copy-and-continue-patterns`) | PK Copy and continue simple patterns (Measurement) (`pk-copy-and-continue-simple-patterns`) | review-d15 | MISSING |
| PK Describe positions (`pk-describe-positions`) | PK Describe position (`pk-describe-position`) | review-d15 | MISSING |
| G1 Sort 3D shapes (`g1-sort-3d-shapes`) | K Sort 3-D shapes (`k-sort-3-d-shapes`) | review-d15 | MISSING |
| G1 Compose and recompose shapes (`g1-compose-and-recompose-shapes`) | K Compose shapes from smaller shapes (`k-compose-shapes-from-smaller-shapes`) | review-d15 | MISSING |
| G1 Count faces on 3D shapes (`g1-count-faces-on-3d-shapes`) | K Recognize and name 3D shapes (`k-recognise-and-name-3d-shapes`) | review-d15 | MISSING |
| G1 Recognize 2D and 3D shapes (`g1-recognise-2d-and-3d-shapes`) | K Recognize and name 2D shapes (`k-recognise-and-name-2d-shapes`) | review-d15 | MISSING |
| G1 Count edges on 3D shapes (`g1-count-edges-on-3d-shapes`) | K Recognize and name 3D shapes (`k-recognise-and-name-3d-shapes`) | review-d15 | MISSING |
| G1 Count vertices on 3D shapes (`g1-count-vertices-on-3d-shapes`) | K Recognize and name 3D shapes (`k-recognise-and-name-3d-shapes`) | review-d15 | MISSING |
| G2 Right angles (`g2-right-angles`) | G1 Describe turns (`g1-describe-turns`) | review-d15 | MISSING |
| G4 Classify angles (`g4-classify-angles`) | G2 Right angles (`g2-right-angles`) | review-d15 | MISSING |
| G4 Lengths and angles in shapes (`g4-lengths-and-angles-in-shapes`) | G4 Measure angles up to 180° (`g4-measure-angles-up-to-180`) | review-d15 | MISSING |
| G4 Lengths and angles in shapes (`g4-lengths-and-angles-in-shapes`) | G4 Angles are additive: find an unknown angle in a decomposed angle (Statistics and Data) (`g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle`) | review-d15 | MISSING |
| G4 Draw lines and angles accurately (`g4-draw-lines-and-angles-accurately`) | G3 Measure to the half and quarter inch (Measurement) (`g3-measure-to-the-half-and-quarter-inch`) | review-d15 | MISSING |

### Statistics and Data

| Critical step | Requires | Kind | Verdict |
|---|---|---|---|
| G1 Make tally charts (`g1-make-tally-charts`) | K Sort objects (Counting and Place Value) (`k-sort-objects`) | cross-grade | KEEP |
| G1 Draw pictograms (1-1) (`g1-draw-pictograms-1-1`) | G1 Block diagrams (`g1-block-diagrams`) | wrm-order | DROP |
| G1 Draw pictograms (1-1) (`g1-draw-pictograms-1-1`) | K Sort objects (Counting and Place Value) (`k-sort-objects`) | cross-grade | KEEP |
| G1 Interpret pictograms (1-1) (`g1-interpret-pictograms-1-1`) | G1 Draw pictograms (1-1) (`g1-draw-pictograms-1-1`) | wrm-order | KEEP |
| G1 Interpret pictograms (1-1) (`g1-interpret-pictograms-1-1`) | K Sort objects (Counting and Place Value) (`k-sort-objects`) | cross-grade | KEEP |
| G2 Interpret pictograms (`g2-interpret-pictograms`) | G1 Interpret pictograms (1-1) (`g1-interpret-pictograms-1-1`) | cross-grade | KEEP |
| G2 Interpret bar charts (`g2-interpret-bar-charts`) | G2 Draw pictograms (`g2-draw-pictograms`) | wrm-order | DROP |
| G2 Interpret bar charts (`g2-interpret-bar-charts`) | G1 Interpret pictograms (1-1) (`g1-interpret-pictograms-1-1`) | cross-grade | KEEP |
| G2 Draw bar charts (`g2-draw-bar-charts`) | G2 Interpret bar charts (`g2-interpret-bar-charts`) | wrm-order | KEEP |
| G2 Draw bar charts (`g2-draw-bar-charts`) | G1 Draw pictograms (1-1) (`g1-draw-pictograms-1-1`) | cross-grade | KEEP |
| G3 Interpret charts (`g3-interpret-charts`) | G2 Interpret bar charts (`g2-interpret-bar-charts`) | cross-grade | KEEP |
| G3 Comparison, sum and difference (`g3-comparison-sum-and-difference`) | G3 Interpret charts (`g3-interpret-charts`) | wrm-order | KEEP |
| G3 Comparison, sum and difference (`g3-comparison-sum-and-difference`) | G2 Two-way tables (`g2-two-way-tables`) | cross-grade | DROP |
| G4 Read and interpret tables (`g4-read-and-interpret-tables`) | G3 Interpret charts (`g3-interpret-charts`) | cross-grade | KEEP |
| G4 Read and interpret timetables (`g4-read-and-interpret-timetables`) | G4 Read and interpret tables (`g4-read-and-interpret-tables`) | wrm-order | KEEP |
| G4 Read and interpret timetables (`g4-read-and-interpret-timetables`) | G3 Interpret charts (`g3-interpret-charts`) | cross-grade | KEEP |
| G4 Two-way tables (`g4-two-way-tables`) | G4 Angles are additive: find an unknown angle in a decomposed angle (`g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle`) | wrm-order | DROP |
| G4 Two-way tables (`g4-two-way-tables`) | G3 Interpret charts (`g3-interpret-charts`) | cross-grade | KEEP |
| G5 Line graphs (`g5-line-graphs`) | G5 The mean (`g5-the-mean`) | wrm-order | DROP |
| G5 Line graphs (`g5-line-graphs`) | G4 Two-way tables (`g4-two-way-tables`) | cross-grade | KEEP |
| G1 Draw pictograms (1-1) (`g1-draw-pictograms-1-1`) | G1 Make tally charts (`g1-make-tally-charts`) | review-d15 | MISSING |
| G2 Interpret bar charts (`g2-interpret-bar-charts`) | G1 Block diagrams (`g1-block-diagrams`) | review-d15 | MISSING |
| G3 Comparison, sum and difference (`g3-comparison-sum-and-difference`) | G2 Interpret bar charts (`g2-interpret-bar-charts`) | review-d15 | MISSING |
| G4 Two-way tables (`g4-two-way-tables`) | G4 Read and interpret tables (`g4-read-and-interpret-tables`) | review-d15 | MISSING |
| G4 Read and interpret timetables (`g4-read-and-interpret-timetables`) | G3 Convert from the 24 hour clock (Measurement) (`g3-convert-from-the-24-hour-clock`) | review-d15 | MISSING |
| G5 Line graphs (`g5-line-graphs`) | G5 The first quadrant (Geometry) (`g5-the-first-quadrant`) | review-d15 | MISSING |
| G4 Angles are additive: find an unknown angle in a decomposed angle (`g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle`) | G4 Measure angles up to 180° (Geometry) (`g4-measure-angles-up-to-180`) | review-d15 | MISSING (feeds a non-critical step) |

