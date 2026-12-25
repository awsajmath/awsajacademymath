# PK-5 unit progression map

Made by `build_unit_map.py` from the site (index.html Units tab + pacing), `schedule.json`, `lessons/index.json` and `coverage.json`. Data: `unit_map.json`. Unit id = grade.domain.unit number (as on the site's Units tab). Weeks = first and last week of the unit's steps. Built = lessons READY on the site / steps.

## 1. Strand by grade (read across a row to follow a strand PK to G5)

| Strand | PK | K | G1 | G2 | G3 | G4 | G5 |
|---|---|---|---|---|---|---|---|
| **Counting & cardinality** | Match, Sort & Compare (W01)<br>Numbers 1, 2 & 3 (W04)<br>Numbers 4 & 5 (W07)<br>Numbers 0 to 5 (W10)<br>Numbers 6, 7 & 8; Doubles (W13)<br>Numbers 9 & 10; Bonds to 10 (W20)<br>Numbers Beyond 10 (to 20 & Beyond) (W27) | Place Value within 10 (W01)<br>Place Value within 20 (W05) | · | · | · | · | · |
| **Place value (incl. compare, round, negative numbers)** | · | Place Value within 50 (W09)<br>Place Value within 100 (W09)<br>_also: Place Value within 20_ | Place Value (W01) | Place Value (W01) | Place Value (W01) | Place Value (W01) | Place Value (W01) |
| **Addition & subtraction** | Addition & Subtraction (W29)<br>_also: Numbers 6, 7 & 8; Doubles_<br>_also: Numbers 9 & 10; Bonds to 10_<br>_also: Sharing & Grouping; Doubles_ | Addition and Subtraction within 10 (W21)<br>Addition and Subtraction within 20 (W27) | Addition and Subtraction (W19) | Addition and Subtraction (W04) | Addition and Subtraction (W02) | Addition and Subtraction (W05) | _also: Four Operations_ |
| **Multiplication & division** | Sharing & Grouping; Doubles (W32) | Multiplication and Division (W29) | Multiplication and Division (W32) | Multiplication and Division A (W28)<br>Multiplication and Division B (?) | Multiplication and Division A (W05)<br>Multiplication and Division B (W07) | Multiplication and Division B (W08)<br>Multiplication and Division A (W33) | Four Operations (W03)<br>_also: Ratio_ |
| **Fractions** | · | · | Fractions (W12) | Fractions A (W24) | Fractions (W16) | Fractions A (W11)<br>Fractions B (W16) | Fractions A (W11)<br>Fractions B (W12)<br>Fractions and Decimals (W15) |
| **Decimals & percentages** | · | · | · | · | · | Decimals (tenths and hundredths) (W18) | Decimals (W05)<br>_also: Fractions and Decimals_ |
| **Patterns, algebra & ratio** | Consolidation: Patterns & Relationships (W39)<br>_also: Compare Size, Mass & Capacity; Patterns_<br>_also: 3-D Shapes & Patterns_<br>_also: Patterns, Position & Maps_ | · | · | Operations and Algebra (W30) | Operations and Algebra (W14) | Operations and Algebra (W36) | Ratio (W16)<br>Operations and Algebra (W28)<br>Projects & Taskmaster (W38) |
| **Measurement: length** | Length, Height & Time (W18) | Length and Height (W14) | Length and Height (W15) | Length and Perimeter (W12) | Length and Perimeter (W21) | · | · |
| **Measurement: mass capacity** | Compare Size, Mass & Capacity; Patterns (W03)<br>Mass & Capacity (W12) | Mass and Volume (W14) | Mass, Capacity and Temperature (W35) | · | · | · | · |
| **Measurement: area perimeter volume** | · | · | · | · | Area (W20) | Perimeter and Area (W28)<br>Volume (?) | Area, Perimeter and Volume (W18) |
| **Measurement: conversion** | · | · | · | · | · | Converting Units (W30) | Converting Units (W17) |
| **Money** | · | · | · | Money (W17) | Money (W14) | · | · |
| **Time** | _also: Length, Height & Time_<br>_also: Shapes with 4 Sides; Day & Night_ | Time (W37) | Time (W16) | Time (W19) | Time (W26) | · | · |
| **Data & statistics** | _also: Match, Sort & Compare_ | · | Statistics (W18) | Statistics (W22) | Statistics (W28) | Statistics (W29) | Statistics (?) |
| **Geometry: shape** | Circles & Triangles; Position (W06)<br>Shapes with 4 Sides; Day & Night (W09)<br>3-D Shapes & Patterns (W24)<br>Compose & Decompose Shapes (W30) | Shape (W18) | Shape (W09) | Shape (W21) | Shape (W31) | Shape (W22) | Shape (W25) |
| **Geometry: position** | Patterns, Position & Maps (W34) | Position and Direction (W17) | Position and Direction (?) | · | · | Position and Direction (W25) | Position and Direction (W23) |

## 2. Every unit

| Id | Unit | Strand | Weeks | Steps (built) | Grade CCSS | Comes from | Flows into | Exam items to mirror |
|---|---|---|---|---|---|---|---|---|
| PK.CC.1 | Match, Sort & Compare | counting (+data) | W01-W02 | 7 (7) | K.CC.C.6, K.MD.B.3 | · | PK.CC.2 | 0 |
| PK.G.1 | Compare Size, Mass & Capacity; Patterns | measurement/mass_capacity (+algebra) | W03-W04 | 6 (6) | K.MD.A.2 | · | PK.MD.1 | 0 |
| PK.CC.2 | Numbers 1, 2 & 3 | counting | W04-W06 | 6 (6) | K.CC.A.3, K.CC.B.4, K.CC.B.5, K.OA.A.3 | PK.CC.1 | PK.CC.3 | 0 |
| PK.G.2 | Circles & Triangles; Position | geometry/shape | W06-W07 | 4 (4) | K.G.A.1, K.G.A.2, K.G.B.4 | · | PK.G.3 | 0 |
| PK.CC.3 | Numbers 4 & 5 | counting | W07-W09 | 7 (7) | K.CC.A.3, K.CC.B.4, K.CC.B.5, K.OA.A.3 | PK.CC.2 | PK.CC.4 | 0 |
| PK.G.3 | Shapes with 4 Sides; Day & Night | geometry/shape (+time) | W09-W10 | 4 (4) | K.G.A.1, K.G.A.2, K.G.B.6 | PK.G.2 | PK.G.4 | 0 |
| PK.CC.4 | Numbers 0 to 5 | counting | W10-W12 | 8 (8) | K.CC.A.3, K.CC.B.4, K.CC.B.5, K.OA.A.3 | PK.CC.3 | PK.CC.5 | 0 |
| PK.MD.1 | Mass & Capacity | measurement/mass_capacity | W12-W13 | 4 (4) | K.MD.A.1, K.MD.A.2 | PK.G.1 | K.MD.2 | 0 |
| PK.CC.5 | Numbers 6, 7 & 8; Doubles | counting (+add_sub) | W13-W18 | 10 (10) | K.CC.A.3, K.CC.B.4, K.CC.B.5, K.OA.A.1, K.OA.A.2, K.OA.A.3 | PK.CC.4 | PK.CC.6 | 0 |
| PK.MD.2 | Length, Height & Time | measurement/length (+time) | W18-W19 | 6 (6) | K.MD.A.1, K.MD.A.2 | · | K.MD.1 | 0 |
| PK.CC.6 | Numbers 9 & 10; Bonds to 10 | counting (+add_sub) | W20-W24 | 13 (13) | K.CC.A.3, K.CC.B.4, K.CC.B.5, K.CC.C.6, K.CC.C.7, K.OA.A.1, K.OA.A.3, K.OA.A.4 | PK.CC.5 | PK.CC.7 | 0 |
| PK.G.4 | 3-D Shapes & Patterns | geometry/shape (+algebra) | W24-W27 | 7 (7) | K.G.A.1, K.G.A.2, K.G.A.3, K.G.B.4 | PK.G.3 | PK.G.5 | 0 |
| PK.CC.7 | Numbers Beyond 10 (to 20 & Beyond) | counting | W27-W28 | 6 (6) | K.CC.A.1, K.CC.A.2, K.CC.B.4, K.CC.B.5, K.NBT.A.1 | PK.CC.6 | K.CC.1, PK.OA.1 | 0 |
| PK.OA.1 | Addition & Subtraction | add_sub | W29-W29 | 4 (4) | K.OA.A.1, K.OA.A.2 | PK.CC.7 | K.OA.1, PK.CC.8 | 0 |
| PK.G.5 | Compose & Decompose Shapes | geometry/shape | W30-W32 | 8 (8) | K.G.A.2, K.G.A.3, K.G.B.4, K.G.B.6 | PK.G.4 | K.G.1 | 0 |
| PK.CC.8 | Sharing & Grouping; Doubles | mult_div (+add_sub) | W32-W34 | 6 (6) | K.OA.A.1 | PK.OA.1 | K.OA.3, PK.G.7 | 0 |
| PK.G.6 | Patterns, Position & Maps | geometry/position (+algebra) | W34-W39 | 11 (11) | K.G.A.1, K.G.B.5 | · | K.G.3 | 0 |
| PK.G.7 | Consolidation: Patterns & Relationships | algebra | W39-W39 | 2 (2) |  | PK.CC.8 | G2.OA.4 | 0 |
| K.CC.1 | Place Value within 10 | counting | W01-W05 | 16 (15) | K.CC.A.1, K.CC.A.2, K.CC.A.3, K.CC.B.4, K.CC.B.5, K.CC.C.6, K.CC.C.7, K.MD.B.3 | PK.CC.7 | K.CC.2 | 9 |
| K.CC.2 | Place Value within 20 | counting (+place_value) | W05-W11 | 12 (12) | K.CC.A.3, K.CC.B.4, K.CC.B.5, K.CC.C.7, K.NBT.A.1 | K.CC.1 | K.OA.1, K.OA.2, K.NBT.1, K.NBT.2, K.MD.4, G1.OA.1, G1.NBT.1, G1.MD.4, G1.MD.5 | 0 |
| K.NBT.1 | Place Value within 50 | place_value | W09-W12 | 9 (9) | K.CC.A.1, K.CC.A.2, K.CC.B.4, K.NBT.A.1 | K.CC.2 | K.NBT.2 | 3 |
| K.NBT.2 | Place Value within 100 | place_value | W09-W12 | 6 (6) | K.CC.A.1, K.CC.A.2, K.CC.B.4, K.NBT.A.1 | K.NBT.1, K.CC.2 | G1.NBT.1, K.OA.1, K.OA.2, K.OA.3, K.MD.1, K.MD.2, K.MD.4 | 0 |
| K.MD.1 | Length and Height | measurement/length | W14-W14 | 1 (1) | K.MD.A.1, K.MD.A.2 | PK.MD.2, K.NBT.2 | G1.MD.2 | 4 |
| K.MD.2 | Mass and Volume | measurement/mass_capacity | W14-W16 | 7 (7) | K.MD.A.1, K.MD.A.2 | PK.MD.1, K.NBT.2 | G1.MD.3 | 0 |
| K.MD.90 | Awsaj supplement lessons (domain tests) _(tested with K.MD.1)_ | data (+counting) | W14-W14 | 1 (1) | K.CC.B.5, K.MD.B.3 | | | 0 |
| K.G.3 | Position and Direction | geometry/position | W17-W18 | 5 (5) | K.G.A.1 | PK.G.6 | G1.G.3 | 1 |
| K.G.1 | Shape | geometry/shape | W18-W20 | 7 (5) | K.G.A.2, K.G.A.3, K.G.B.4 | PK.G.5 | G1.G.1 | 3 |
| K.G.4 | Awsaj supplement lessons _(tested with K.G.1)_ | geometry/shape | W20-W20 | 2 (2) | K.G.B.5, K.G.B.6 | | | 2 |
| K.OA.1 | Addition and Subtraction within 10 | add_sub | W21-W26 | 17 (17) | K.OA.A.1, K.OA.A.2, K.OA.A.3, K.OA.A.4, K.OA.A.5 | PK.OA.1, K.NBT.2, K.CC.2 | K.OA.2 | 8 |
| K.OA.2 | Addition and Subtraction within 20 | add_sub | W27-W29 | 5 (5) | K.OA.A.1 | K.OA.1, K.NBT.2, K.CC.2 | G1.OA.1, K.OA.3, G1.MD.5 | 0 |
| K.OA.90 | Awsaj supplement lessons (domain tests) _(tested with K.OA.2)_ | add_sub | W27-W27 | 1 (1) | K.OA.A.5 | | | 0 |
| K.OA.3 | Multiplication and Division | mult_div | W29-W29 | 2 (2) | K.CC.A.1, K.OA.A.1 | PK.CC.8, K.OA.2, K.NBT.2 | G1.OA.2, G1.G.2 | 0 |
| K.MD.4 | Time | time | W37-W38 | 3 (3) |  | K.CC.2, K.NBT.2 | G1.MD.4 | 0 |
| G1.NBT.1 | Place Value | place_value | W01-W05 | 16 (16) | 1.NBT.A.1, 1.NBT.B.2, 1.NBT.B.3 | K.NBT.2, K.CC.2 | G2.NBT.1, G1.OA.1, G1.OA.2, G1.MD.2, G1.MD.3, G1.MD.4 | 6 |
| G1.NBT.2 | Awsaj supplement lessons _(tested with G1.NBT.1)_ | place_value | W05-W05 | 1 (1) | 1.NBT.A.1 | | | 0 |
| G1.G.1 | Shape | geometry/shape | W09-W11 | 12 (11) | 1.G.A.1, 1.G.A.2 | K.G.1 | G2.G.2 | 5 |
| G1.G.2 | Fractions | fractions | W12-W14 | 9 (6) | 1.G.A.3 | K.OA.3 | G2.G.1 | 3 |
| G1.MD.2 | Length and Height | measurement/length | W15-W16 | 5 (4) | 1.MD.A.1, 1.MD.A.2 | K.MD.1, G1.NBT.1 | G2.MD.1 | 5 |
| G1.MD.4 | Time | time | W16-W17 | 3 (3) | 1.MD.B.3 | K.MD.4, K.CC.2, G1.NBT.1 | G2.MD.4 | 2 |
| G1.MD.5 | Statistics | data | W18-W18 | 5 (5) | 1.MD.C.4 | K.CC.2, K.OA.2 | G2.MD.5 | 1 |
| G1.OA.1 | Addition and Subtraction | add_sub | W19-W23 | 19 (17) | 1.NBT.B.2, 1.NBT.C.4, 1.NBT.C.5, 1.NBT.C.6, 1.OA.A.1, 1.OA.A.2, 1.OA.B.3, 1.OA.B.4, 1.OA.C.5, 1.OA.C.6, 1.OA.D.7, 1.OA.D.8 | K.OA.2, G1.NBT.1, K.CC.2 | G2.NBT.2, G1.OA.2 | 18 |
| G1.OA.90 | Awsaj supplement lessons (domain tests) _(tested with G1.OA.1)_ | add_sub | W23-W23 | 1 (1) | 1.OA.A.1 | | | 0 |
| G1.OA.2 | Multiplication and Division | mult_div | W32-W32 | 1 (1) |  | K.OA.3, G1.OA.1, G1.NBT.1 | G2.OA.1, G2.G.1 | 0 |
| G1.MD.3 | Mass, Capacity and Temperature | measurement/mass_capacity | W35-W35 | 3 (3) |  | K.MD.2, G1.NBT.1 | · | 0 |
| G1.G.3 | Position and Direction | geometry/position | ? | 4 (4) |  | K.G.3 | G4.G.2 | 0 |
| G1.G.4 | Awsaj supplement lessons _(tested with G1.G.3)_ | geometry/shape | ? | 0 (0) |  | | | 0 |
| G2.NBT.1 | Place Value | place_value | W01-W11 | 15 (14) | 2.MD.B.6, 2.NBT.A.1, 2.NBT.A.2, 2.NBT.A.3, 2.NBT.A.4, 2.NBT.B.8 | G1.NBT.1 | G3.NBT.1, G2.OA.1, G2.OA.2, G2.NBT.2, G2.MD.1, G2.MD.3, G2.MD.4 | 9 |
| G2.NBT.90 | Awsaj supplement lessons (domain tests) _(tested with G2.NBT.1)_ | place_value | W02-W02 | 1 (1) | 2.NBT.A.3 | | | 0 |
| G2.NBT.2 | Addition and Subtraction | add_sub | W04-W09 | 22 (21) | 2.NBT.B.5, 2.NBT.B.7, 2.NBT.B.8, 2.NBT.B.9, 2.OA.B.2 | G1.OA.1, G2.NBT.1 | G3.NBT.2, G2.OA.1, G2.OA.2, G2.MD.3, G2.MD.5 | 5 |
| G2.NBT.3 | Awsaj supplement lessons _(tested with G2.NBT.2)_ | add_sub | W09-W09 | 1 (1) | 2.NBT.B.6 | | | 1 |
| G2.MD.1 | Length and Perimeter | measurement/length | W12-W14 | 7 (7) | 2.MD.A.1, 2.MD.A.2, 2.MD.A.4, 2.MD.B.5 | G1.MD.2, G2.NBT.1 | G3.MD.2, G3.MD.1 | 5 |
| G2.MD.90 | Awsaj supplement lessons (domain tests) _(tested with G2.MD.1)_ | measurement/length (+add_sub) | W12-W15 | 2 (2) | 2.MD.A.2, 2.MD.A.3, 2.MD.B.6, 2.NBT.B.5 | | | 0 |
| G2.MD.6 | Awsaj supplement lessons _(tested with G2.MD.1)_ | measurement/length (+data) | W15-W16 | 6 (6) | 2.MD.A.3, 2.MD.B.5, 2.MD.D.9 | | | 2 |
| G2.MD.3 | Money | money | W17-W18 | 6 (5) | 2.MD.C.8 | G2.NBT.2, G2.NBT.1 | G3.MD.3 | 1 |
| G2.MD.4 | Time | time | W19-W20 | 7 (7) | 2.MD.C.7 | G1.MD.4, G2.NBT.1 | G3.MD.4 | 1 |
| G2.G.2 | Shape | geometry/shape | W21-W26 | 7 (5) | 2.G.A.1, 2.MD.A.1 | G1.G.1 | G3.G.1 | 2 |
| G2.MD.5 | Statistics | data | W22-W23 | 8 (8) | 2.MD.D.10 | G1.MD.5, G2.NBT.2 | G3.MD.5 | 1 |
| G2.G.90 | Awsaj supplement lessons (domain tests) _(tested with G2.G.1)_ | measurement/area_perimeter_volume | W23-W23 | 1 (1) | 2.G.A.2 | | | 2 |
| G2.G.1 | Fractions A | fractions | W24-W24 | 1 (1) | 2.G.A.3 | G1.G.2, G1.OA.2 | G3.NF.1 | 3 |
| G2.OA.1 | Multiplication and Division A | mult_div | W28-W29 | 11 (8) | 2.NBT.A.2, 2.OA.C.3, 2.OA.C.4 | G1.OA.2, G2.NBT.2, G2.NBT.1 | G2.OA.2, G2.OA.4 | 5 |
| G2.OA.3 | Awsaj supplement lessons _(tested with G2.OA.1)_ | mult_div | W29-W29 | 1 (1) | 2.OA.C.3 | | | 0 |
| G2.OA.4 | Operations and Algebra | algebra | W30-W31 | 2 (2) | 2.OA.A.1 | PK.G.7, G2.OA.1 | G3.OA.4 | 3 |
| G2.OA.2 | Multiplication and Division B | mult_div | ? | 2 (2) | 2.NBT.A.2, 2.OA.C.4 | G2.OA.1, G2.NBT.2, G2.NBT.1 | G3.OA.1 | 0 |
| G3.NBT.1 | Place Value | place_value | W01-W01 | 6 (6) | 3.NBT.A.1 | G2.NBT.1 | G4.NBT.1, G3.OA.1, G3.OA.2, G3.NBT.2, G3.MD.1, G3.MD.2, G3.MD.3, G3.MD.4 | 4 |
| G3.NBT.2 | Addition and Subtraction | add_sub | W02-W03 | 4 (4) | 3.NBT.A.2 | G2.NBT.2, G3.NBT.1 | G4.NBT.2, G3.OA.1, G3.OA.2, G3.MD.3, G3.MD.5 | 4 |
| G3.NBT.90 | Awsaj supplement lessons (domain tests) _(tested with G3.NBT.2)_ | add_sub (+mult_div) | W03-W03 | 1 (1) | 3.NBT.A.2, 3.OA.D.8 | | | 0 |
| G3.OA.1 | Multiplication and Division A | mult_div | W05-W10 | 27 (12) | 3.OA.A.1, 3.OA.A.2, 3.OA.B.5, 3.OA.B.6, 3.OA.C.7, 3.OA.D.9 | G2.OA.2, G3.NBT.2, G3.NBT.1 | G3.OA.2 | 9 |
| G3.OA.2 | Multiplication and Division B | mult_div | W07-W13 | 10 (10) | 3.NBT.A.3, 3.OA.A.3, 3.OA.A.4, 3.OA.B.5, 3.OA.B.6, 3.OA.D.8 | G3.OA.1, G3.NBT.2, G3.NBT.1 | G4.NBT.3, G3.OA.4, G3.NF.1, G3.MD.1 | 7 |
| G3.MD.3 | Money | money | W14-W14 | 6 (6) | 3.NBT.A.1, 3.OA.D.8 | G2.MD.3, G3.NBT.2, G3.NBT.1 | · | 0 |
| G3.OA.4 | Operations and Algebra | algebra | W14-W15 | 4 (4) | 3.OA.B.5, 3.OA.C.7, 3.OA.D.8, 3.OA.D.9 | G2.OA.4, G3.OA.2 | G4.OA.3 | 0 |
| G3.NF.1 | Fractions | fractions | W16-W18 | 8 (5) | 3.NF.A.1, 3.NF.A.2, 3.NF.A.3.A, 3.NF.A.3.B, 3.NF.A.3.C, 3.NF.A.3.D | G2.G.1, G3.OA.2 | G4.NF.1 | 6 |
| G3.MD.1 | Area | measurement/area_perimeter_volume | W20-W20 | 4 (4) | 3.MD.C.5, 3.MD.C.6 | G3.NBT.1, G3.OA.2, G2.MD.1 | G4.MD.1 | 2 |
| G3.MD.2 | Length and Perimeter | measurement/length | W21-W25 | 13 (7) | 3.MD.A.2, 3.MD.D.8 | G2.MD.1, G3.NBT.1 | G4.MD.1, G4.MD.3, G4.MD.4 | 2 |
| G3.MD.6 | Awsaj supplement lessons _(tested with G3.MD.2)_ | measurement/area_perimeter_volume (+data, fractions) | W21-W31 | 6 (6) | 3.G.A.2, 3.MD.A.2, 3.MD.B.4, 3.MD.C.7, 3.MD.C.7.A, 3.MD.C.7.B, 3.MD.C.7.C, 3.MD.C.7.D | | | 6 |
| G3.MD.4 | Time | time | W26-W28 | 8 (5) | 3.MD.A.1 | G2.MD.4, G3.NBT.1 | · | 1 |
| G3.MD.5 | Statistics | data | W28-W29 | 6 (3) | 3.MD.B.3 | G2.MD.5, G3.NBT.2 | G4.MD.2 | 1 |
| G3.G.1 | Shape | geometry/shape | W31-W32 | 3 (3) | 3.G.A.1 | G2.G.2 | G4.G.1 | 4 |
| G4.NBT.1 | Place Value | place_value | W01-W04 | 14 (13) | 4.NBT.A.1, 4.NBT.A.2, 4.NBT.A.3 | G3.NBT.1 | G5.NBT.1, G4.OA.1, G4.NBT.2, G4.NBT.3, G4.NF.3, G4.MD.1, G4.MD.3, G4.MD.4 | 5 |
| G4.NBT.90 | Awsaj supplement lessons (domain tests) _(tested with G4.NBT.1)_ | place_value (+mult_div) | W04-W04 | 2 (2) | 4.NBT.A.1, 4.NBT.B.5, 4.NBT.B.6 | | | 0 |
| G4.NBT.2 | Addition and Subtraction | add_sub | W05-W07 | 8 (8) | 4.NBT.A.3, 4.NBT.B.4, 4.OA.A.3 | G3.NBT.2, G4.NBT.1 | G4.OA.1, G4.NBT.3, G4.MD.2, G5.NBT.2, G5.MD.3 | 2 |
| G4.NBT.3 | Multiplication and Division B | mult_div | W08-W10 | 14 (10) | 4.NBT.B.5, 4.NBT.B.6, 4.OA.A.2, 4.OA.A.3 | G3.OA.2, G4.NBT.2, G4.NBT.1 | G4.OA.1, G4.NF.1, G4.NF.2, G4.MD.1, G4.MD.3 | 7 |
| G4.NF.1 | Fractions A | fractions | W11-W15 | 19 (17) | 4.NF.A.1, 4.NF.A.2, 4.NF.B.3, 4.NF.B.3.A | G3.NF.1, G4.NBT.3 | G4.NF.2 | 6 |
| G4.NF.90 | Awsaj supplement lessons (domain tests) _(tested with G4.NF.1)_ | fractions (+decimals) | W13-W15 | 2 (2) | 4.NF.B.3, 4.NF.C.5 | | | 0 |
| G4.NF.2 | Fractions B | fractions | W16-W17 | 7 (7) | 4.NF.B.4 | G4.NF.1, G4.NBT.3 | G5.NF.1, G4.NF.3, G5.NBT.3 | 1 |
| G4.NF.3 | Decimals (tenths and hundredths) | decimals | W18-W21 | 26 (15) | 4.MD.A.2, 4.NF.C.5, 4.NF.C.6, 4.NF.C.7 | G4.NBT.1, G4.NF.2 | G5.NBT.3, G4.MD.3 | 5 |
| G4.G.1 | Shape | geometry/shape | W22-W26 | 14 (11) | 4.G.A.1, 4.G.A.2, 4.MD.C.5, 4.MD.C.6, 4.MD.C.7 | G3.G.1 | G5.G.1 | 13 |
| G4.G.90 | Awsaj supplement lessons (domain tests) _(tested with G4.G.1)_ | geometry/shape | W22-W22 | 1 (1) | 4.G.A.1 | | | 0 |
| G4.G.2 | Position and Direction | geometry/position | W25-W25 | 1 (1) | 4.G.A.3 | G1.G.3 | G5.G.2 | 2 |
| G4.MD.1 | Perimeter and Area | measurement/area_perimeter_volume | W28-W28 | 6 (6) | 4.MD.A.3 | G3.MD.1, G4.NBT.1, G4.NBT.3, G3.MD.2 | G4.MD.4 | 1 |
| G4.MD.2 | Statistics | data | W29-W29 | 3 (3) | 4.MD.A.2, 4.OA.A.3 | G3.MD.5, G4.NBT.2 | G5.MD.3 | 1 |
| G4.MD.5 | Awsaj supplement lessons _(tested with G4.MD.1)_ | measurement/conversion (+data) | W29-W31 | 4 (4) | 4.MD.A.1, 4.MD.A.2, 4.MD.B.4 | | | 1 |
| G4.MD.90 | Awsaj supplement lessons (domain tests) _(tested with G4.MD.2)_ | geometry/shape | W29-W29 | 1 (1) | 4.MD.C.7 | | | 0 |
| G4.MD.3 | Converting Units | measurement/conversion | W30-W32 | 7 (4) | 4.MD.A.1, 4.MD.A.2 | G4.NBT.1, G4.NBT.3, G4.NF.3, G3.MD.2 | G5.MD.1 | 2 |
| G4.OA.1 | Multiplication and Division A | mult_div | W33-W34 | 6 (6) | 4.NBT.A.1, 4.OA.B.4 | G4.NBT.3, G4.NBT.2, G4.NBT.1 | G5.NBT.2, G4.OA.3, G4.MD.4 | 3 |
| G4.OA.2 | Awsaj supplement lessons _(tested with G4.OA.1)_ | mult_div | W34-W34 | 1 (1) | 4.OA.A.1 | | | 2 |
| G4.OA.90 | Awsaj supplement lessons (domain tests) _(tested with G4.OA.1)_ | mult_div | W34-W34 | 1 (1) | 4.OA.A.2 | | | 0 |
| G4.OA.3 | Operations and Algebra | algebra | W36-W36 | 4 (4) | 4.OA.A.3, 4.OA.C.5 | G3.OA.4, G4.OA.1 | G5.OA.1 | 4 |
| G4.MD.4 | Volume | measurement/area_perimeter_volume | ? | 1 (1) |  | G4.MD.1, G4.NBT.1, G4.OA.1, G3.MD.2 | G5.MD.2 | 0 |
| G5.NBT.1 | Place Value | place_value | W01-W02 | 7 (7) | 5.NBT.A.1, 5.NBT.A.2 | G4.NBT.1 | G5.NBT.2, G5.NBT.3, G5.MD.1, G5.MD.2 | 2 |
| G5.NBT.2 | Four Operations | mult_div (+add_sub) | W03-W05 | 18 (16) | 5.NBT.A.2, 5.NBT.B.5, 5.NBT.B.6, 5.NBT.B.7, 5.OA.A.2 | G4.OA.1, G4.NBT.2, G5.NBT.1 | G5.OA.1, G5.OA.2, G5.OA.3, G5.NF.1, G5.NF.2, G5.NF.3, G5.MD.1, G5.MD.2 | 3 |
| G5.NBT.3 | Decimals | decimals | W05-W09 | 20 (17) | 5.NBT.A.1, 5.NBT.A.2, 5.NBT.A.3, 5.NBT.A.4, 5.NBT.B.7, 5.OA.B.3 | G4.NF.3, G5.NBT.1, G4.NF.2 | G5.MD.1 | 3 |
| G5.NBT.90 | Awsaj supplement lessons (domain tests) _(tested with G5.NBT.3)_ | decimals (+place_value) | W07-W09 | 5 (5) | 5.NBT.A.1, 5.NBT.A.2, 5.NBT.A.3.A, 5.NBT.B.7 | | | 0 |
| G5.NF.1 | Fractions A | fractions | W11-W11 | 9 (9) | 5.NF.A.1, 5.NF.A.2 | G4.NF.2, G5.NBT.2 | G5.NF.2 | 4 |
| G5.NF.2 | Fractions B | fractions | W12-W14 | 7 (7) | 5.NF.B.4, 5.NF.B.6, 5.NF.B.7 | G5.NF.1, G5.NBT.2 | G5.NF.3 | 4 |
| G5.NF.4 | Awsaj supplement lessons _(tested with G5.NF.2)_ | fractions | W13-W15 | 3 (3) | 5.NF.B.5, 5.NF.B.5.A, 5.NF.B.5.B, 5.NF.B.7, 5.NF.B.7.B, 5.NF.B.7.C | | | 0 |
| G5.NF.90 | Awsaj supplement lessons (domain tests) _(tested with G5.NF.2)_ | fractions | W13-W13 | 1 (1) | 5.NF.B.4.B | | | 0 |
| G5.NF.3 | Fractions and Decimals | fractions (+decimals) | W15-W15 | 3 (3) | 5.NF.B.3 | G5.NF.2, G5.NBT.2 | · | 2 |
| G5.OA.1 | Ratio | algebra (+mult_div) | W16-W16 | 1 (1) | 5.NF.B.5 | G4.OA.3, G5.NBT.2 | G5.OA.2 | 2 |
| G5.MD.1 | Converting Units | measurement/conversion | W17-W17 | 5 (4) | 5.MD.A.1 | G4.MD.3, G5.NBT.1, G5.NBT.2, G5.NBT.3 | · | 2 |
| G5.MD.2 | Area, Perimeter and Volume | measurement/area_perimeter_volume | W18-W20 | 8 (7) | 5.MD.A.1, 5.MD.C.3, 5.MD.C.4, 5.MD.C.5 | G4.MD.4, G5.NBT.1, G5.NBT.2 | · | 6 |
| G5.MD.90 | Awsaj supplement lessons (domain tests) _(tested with G5.MD.2)_ | measurement/conversion | W18-W18 | 1 (1) | 5.MD.A.1 | | | 0 |
| G5.MD.4 | Awsaj supplement lessons _(tested with G5.MD.2)_ | measurement/area_perimeter_volume (+data) | W20-W20 | 2 (2) | 5.MD.B.2, 5.MD.C.5, 5.MD.C.5.C | | | 1 |
| G5.G.2 | Position and Direction | geometry/position | W23-W24 | 3 (1) | 5.G.A.1, 5.G.A.2 | G4.G.2 | · | 1 |
| G5.G.1 | Shape | geometry/shape | W25-W25 | 5 (4) | 5.G.A.2 | G4.G.1 | · | 1 |
| G5.G.3 | Awsaj supplement lessons _(tested with G5.G.1)_ | geometry/shape | W26-W26 | 1 (1) | 5.G.B.3, 5.G.B.4 | | | 3 |
| G5.OA.2 | Operations and Algebra | algebra | W28-W31 | 9 (9) | 5.OA.A.1, 5.OA.A.2, 5.OA.B.3 | G5.OA.1, G5.NBT.2 | G5.OA.3 | 6 |
| G5.OA.3 | Projects & Taskmaster | algebra | W38-W38 | 4 (4) | 5.OA.A.1 | G5.OA.2, G5.NBT.2 | · | 0 |
| G5.MD.3 | Statistics | data | ? | 1 (1) |  | G4.MD.2, G4.NBT.2 | · | 0 |
