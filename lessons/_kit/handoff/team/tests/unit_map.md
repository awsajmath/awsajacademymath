# PK-5 unit progression map

Made by `build_unit_map.py` from the site (index.html Units tab + pacing), `schedule.json`, `lessons/index.json` and `coverage.json`. Data: `unit_map.json`. Unit id = grade.domain.unit number (as on the site's Units tab). Weeks = first and last week of the unit's steps. Built = lessons READY on the site / steps.

## 1. Strand by grade (read across a row to follow a strand PK to G5)

| Strand | PK | K | G1 | G2 | G3 | G4 | G5 |
|---|---|---|---|---|---|---|---|
| **Counting & cardinality** | Match, Sort & Compare (W01)<br>Numbers 1, 2 & 3 (W04)<br>Numbers 4 & 5 (W07)<br>Numbers 0 to 5 (W10)<br>Numbers 6, 7 & 8; Doubles (W13)<br>Numbers 9 & 10; Bonds to 10 (W20)<br>Numbers Beyond 10 (to 20 & Beyond) (W27) | Place Value within 10 (W01)<br>Place Value within 20 (W05) | · | · | · | · | · |
| **Place value (incl. compare, round, negative numbers)** | · | Place Value within 50 (W19)<br>Place Value within 100 (W20)<br>_also: Place Value within 20_ | Place Value (W04) | Place Value (W01) | Place Value (W11) | Place Value (W01)<br>Negative Numbers (W37) | Place Value (W01) |
| **Addition & subtraction** | Addition & Subtraction (W29)<br>_also: Numbers 6, 7 & 8; Doubles_<br>_also: Numbers 9 & 10; Bonds to 10_<br>_also: Sharing & Grouping; Doubles_ | Addition and Subtraction within 10 (W10)<br>Addition and Subtraction within 20 (W15) | Addition and Subtraction (W01) | Addition and Subtraction (W04) | Addition and Subtraction (W14) | Addition and Subtraction (W03) | _also: Four Operations_ |
| **Multiplication & division** | Sharing & Grouping; Doubles (W32) | Multiplication and Division (W08) | Multiplication and Division (W29) | Multiplication and Division B (W09)<br>Multiplication and Division A (W10) | Multiplication and Division A (W02)<br>Multiplication and Division B (W04) | Multiplication and Division A (W06)<br>Multiplication and Division B (W06) | Four Operations (W02)<br>_also: Ratio_ |
| **Fractions** | · | Fractions (W33) | Fractions (W16) | Fractions A (W26)<br>Fractions B (W35) | Fractions (W07) | Fractions A (W11)<br>Fractions B (W16) | Fractions A (W14)<br>Fractions B (W16)<br>Fractions, Decimals and Percentages (W19) |
| **Decimals & percentages** | · | · | · | · | Decimals A (W33)<br>Decimals B (W35) | Decimals (W05)<br>Decimals and Percentages (W17) | Decimals (W05)<br>_also: Fractions, Decimals and Percentages_ |
| **Patterns, algebra & ratio** | Consolidation: Patterns & Relationships (W39)<br>_also: Compare Size, Mass & Capacity; Patterns_<br>_also: 3-D Shapes & Patterns_<br>_also: Patterns, Position & Maps_ | · | · | · | · | · | Algebra (W12)<br>Ratio (W31)<br>Projects & Taskmaster (W38) |
| **Measurement: length** | Length, Height & Time (W18) | Length and Height (W21) | Length and Height (W20) | Length and Perimeter (W14) | Length and Perimeter (W20) | · | · |
| **Measurement: mass capacity** | Compare Size, Mass & Capacity; Patterns (W03)<br>Mass & Capacity (W12) | Mass and Volume (W22) | Mass, Capacity and Temperature (W22) | Mass and Capacity (W18) | · | · | · |
| **Measurement: area perimeter volume** | · | · | · | · | Area (W19) | Perimeter and Area (W26)<br>Volume (W32) | Area, Perimeter and Volume (W21) |
| **Measurement: conversion** | · | · | · | · | · | Converting Units (W29) | Converting Units (W20) |
| **Money** | · | Money (W36) | Money (W26) | Money (W19) | Money (W22) | · | · |
| **Time** | _also: Length, Height & Time_<br>_also: Shapes with 4 Sides; Day & Night_ | Time (W37) | Time (W22) | Time (W20) | Time (W24) | · | · |
| **Data & statistics** | _also: Match, Sort & Compare_ | · | Statistics (W23) | Statistics (W23) | Statistics (W26) | Statistics (W27) | Statistics (W25) |
| **Geometry: shape** | Circles & Triangles; Position (W06)<br>Shapes with 4 Sides; Day & Night (W09)<br>3-D Shapes & Patterns (W24)<br>Compose & Decompose Shapes (W30) | Shape (W27) | Shape (W12) | Shape (W28) | Shape (W28) | Shape (W21) | Shape (W26) |
| **Geometry: position** | Patterns, Position & Maps (W34) | Position and Direction (W25) | Position and Direction (W18) | · | Position and Direction (W38) | Position and Direction (W23) | Position and Direction (W29) |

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
| PK.G.4 | 3-D Shapes & Patterns | geometry/shape (+algebra) | W24-W27 | 7 (6) | K.G.A.1, K.G.A.2, K.G.A.3, K.G.B.4 | PK.G.3 | PK.G.5 | 0 |
| PK.CC.7 | Numbers Beyond 10 (to 20 & Beyond) | counting | W27-W28 | 6 (6) | K.CC.A.1, K.CC.A.2, K.CC.B.4, K.CC.B.5, K.NBT.A.1 | PK.CC.6 | K.CC.1, PK.OA.1 | 0 |
| PK.OA.1 | Addition & Subtraction | add_sub | W29-W29 | 4 (4) | K.OA.A.1, K.OA.A.2 | PK.CC.7 | K.OA.1, PK.CC.8, K.OA.3 | 0 |
| PK.G.5 | Compose & Decompose Shapes | geometry/shape | W30-W32 | 8 (8) | K.G.A.2, K.G.A.3, K.G.B.4, K.G.B.6 | PK.G.4 | K.G.1 | 0 |
| PK.CC.8 | Sharing & Grouping; Doubles | mult_div (+add_sub) | W32-W34 | 6 (6) | K.OA.A.1 | PK.OA.1 | K.OA.3, PK.G.7 | 0 |
| PK.G.6 | Patterns, Position & Maps | geometry/position (+algebra) | W34-W39 | 11 (11) | K.G.A.1, K.G.B.5 | · | K.G.3 | 0 |
| PK.G.7 | Consolidation: Patterns & Relationships | algebra | W39-W39 | 2 (2) |  | PK.CC.8 | G5.OA.2 | 0 |
| K.CC.1 | Place Value within 10 | counting | W01-W05 | 16 (6) | K.CC.A.1, K.CC.A.2, K.CC.A.3, K.CC.B.4, K.CC.B.5, K.CC.C.6, K.CC.C.7, K.MD.B.3 | PK.CC.7 | K.CC.2 | 9 |
| K.CC.2 | Place Value within 20 | counting (+place_value) | W05-W07 | 12 (7) | K.CC.A.3, K.CC.B.4, K.CC.B.5, K.CC.C.7, K.NBT.A.1 | K.CC.1 | K.OA.1, K.OA.2, K.NBT.1, K.NBT.2, K.MD.4, G1.OA.1, G1.NBT.1, G1.MD.4, G1.MD.5 | 0 |
| K.OA.3 | Multiplication and Division | mult_div | W08-W17 | 9 (4) | K.CC.A.1, K.OA.A.1 | PK.CC.8, PK.OA.1 | G1.OA.2, K.G.2, G1.G.2 | 0 |
| K.OA.1 | Addition and Subtraction within 10 | add_sub | W10-W15 | 17 (15) | K.OA.A.1, K.OA.A.2, K.OA.A.3, K.OA.A.4, K.OA.A.5 | PK.OA.1, K.CC.2 | K.OA.2 | 8 |
| K.OA.2 | Addition and Subtraction within 20 | add_sub | W15-W17 | 10 (2) | K.OA.A.1 | K.OA.1, K.CC.2 | G1.OA.1, K.MD.3 | 0 |
| K.OA.90 | Awsaj supplement lessons (domain tests) _(tested with K.OA.2)_ | add_sub | W15-W15 | 1 (1) | K.OA.A.5 | | | 0 |
| K.NBT.1 | Place Value within 50 | place_value | W19-W20 | 9 (8) | K.CC.A.1, K.CC.A.2, K.CC.B.4, K.NBT.A.1 | K.CC.2 | K.NBT.2 | 3 |
| K.NBT.2 | Place Value within 100 | place_value | W20-W20 | 8 (5) | K.CC.A.1, K.CC.A.2, K.CC.B.4, K.NBT.A.1 | K.NBT.1, K.CC.2 | G1.NBT.1, K.MD.1, K.MD.2, K.MD.3, K.MD.4, G1.OA.1 | 0 |
| K.MD.1 | Length and Height | measurement/length | W21-W22 | 3 (0) | K.MD.A.1, K.MD.A.2 | PK.MD.2, K.NBT.2 | G1.MD.2 | 4 |
| K.MD.90 | Awsaj supplement lessons (domain tests) _(tested with K.MD.1)_ | data (+counting) | W21-W21 | 1 (1) | K.CC.B.5, K.MD.B.3 | | | 0 |
| K.MD.2 | Mass and Volume | measurement/mass_capacity | W22-W25 | 7 (3) | K.MD.A.1, K.MD.A.2 | PK.MD.1, K.NBT.2 | G1.MD.3 | 0 |
| K.G.3 | Position and Direction | geometry/position | W25-W27 | 5 (5) | K.G.A.1 | PK.G.6 | G1.G.3 | 1 |
| K.G.1 | Shape | geometry/shape | W27-W29 | 5 (1) | K.G.A.2, K.G.A.3, K.G.B.4 | PK.G.5 | G1.G.1 | 3 |
| K.G.4 | Awsaj supplement lessons _(tested with K.G.1)_ | geometry/shape | W29-W29 | 2 (2) | K.G.B.5, K.G.B.6 | | | 2 |
| K.G.2 | Fractions | fractions | W33-W35 | 8 (1) |  | K.OA.3 | G1.G.2 | 0 |
| K.MD.3 | Money | money | W36-W37 | 4 (3) | K.CC.A.1 | K.OA.2, K.NBT.2 | G1.MD.1 | 0 |
| K.MD.4 | Time | time | W37-W38 | 6 (1) |  | K.CC.2, K.NBT.2 | G1.MD.4 | 0 |
| G1.OA.1 | Addition and Subtraction | add_sub | W01-W03 | 21 (17) | 1.NBT.B.2, 1.NBT.C.4, 1.NBT.C.5, 1.NBT.C.6, 1.OA.A.1, 1.OA.A.2, 1.OA.B.3, 1.OA.B.4, 1.OA.C.5, 1.OA.C.6, 1.OA.D.7, 1.OA.D.8 | K.OA.2, K.NBT.2, K.CC.2 | G2.NBT.2, G1.OA.2, G1.MD.1, G1.MD.5 | 18 |
| G1.OA.90 | Awsaj supplement lessons (domain tests) _(tested with G1.OA.1)_ | add_sub | W03-W03 | 1 (1) | 1.OA.A.1 | | | 0 |
| G1.NBT.1 | Place Value | place_value | W04-W08 | 16 (9) | 1.NBT.A.1, 1.NBT.B.2, 1.NBT.B.3 | K.NBT.2, K.CC.2 | G2.NBT.1, G1.OA.2, G1.MD.1, G1.MD.2, G1.MD.3, G1.MD.4 | 6 |
| G1.NBT.2 | Awsaj supplement lessons _(tested with G1.NBT.1)_ | place_value | W09-W09 | 1 (1) | 1.NBT.A.1 | | | 0 |
| G1.G.1 | Shape | geometry/shape | W12-W15 | 12 (11) | 1.G.A.1 | K.G.1 | G2.G.2 | 3 |
| G1.G.2 | Fractions | fractions | W16-W18 | 15 (9) | 1.G.A.3 | K.G.2, K.OA.3 | G2.G.1 | 3 |
| G1.G.4 | Awsaj supplement lessons _(tested with G1.G.3)_ | geometry/shape | W16-W16 | 1 (1) | 1.G.A.2 | | | 2 |
| G1.G.3 | Position and Direction | geometry/position | W18-W20 | 5 (5) | 1.G.A.1 | K.G.3 | G3.G.2 | 0 |
| G1.MD.2 | Length and Height | measurement/length | W20-W21 | 5 (3) | 1.MD.A.1, 1.MD.A.2 | K.MD.1, G1.NBT.1 | G2.MD.1 | 5 |
| G1.MD.3 | Mass, Capacity and Temperature | measurement/mass_capacity | W22-W22 | 9 (8) |  | K.MD.2, G1.NBT.1 | G2.MD.2 | 0 |
| G1.MD.4 | Time | time | W22-W23 | 8 (3) | 1.MD.B.3 | K.MD.4, K.CC.2, G1.NBT.1 | G2.MD.4 | 2 |
| G1.MD.5 | Statistics | data | W23-W25 | 7 (3) | 1.MD.C.4 | K.CC.2, G1.OA.1 | G2.MD.5 | 1 |
| G1.MD.1 | Money | money | W26-W27 | 14 (8) | 1.NBT.B.3, 1.NBT.C.4, 1.OA.A.1 | K.MD.3, G1.OA.1, G1.NBT.1 | G2.MD.3 | 0 |
| G1.OA.2 | Multiplication and Division | mult_div | W29-W33 | 17 (10) |  | K.OA.3, G1.OA.1, G1.NBT.1 | G2.OA.2 | 0 |
| G2.NBT.1 | Place Value | place_value | W01-W03 | 14 (9) | 2.MD.B.6, 2.NBT.A.1, 2.NBT.A.2, 2.NBT.A.3, 2.NBT.A.4, 2.NBT.B.8 | G1.NBT.1 | G3.NBT.1, G2.OA.1, G2.OA.2, G2.NBT.2, G2.MD.1, G2.MD.2, G2.MD.3, G2.MD.4, G3.OA.1, G3.OA.2 | 9 |
| G2.NBT.90 | Awsaj supplement lessons (domain tests) _(tested with G2.NBT.1)_ | place_value | W02-W02 | 1 (1) | 2.NBT.A.3 | | | 0 |
| G2.NBT.2 | Addition and Subtraction | add_sub | W04-W09 | 22 (18) | 2.NBT.B.5, 2.NBT.B.7, 2.NBT.B.8, 2.NBT.B.9, 2.OA.B.2 | G1.OA.1, G2.NBT.1 | G3.NBT.2, G2.OA.1, G2.OA.2, G2.MD.3, G2.MD.5, G3.OA.1, G3.OA.2 | 5 |
| G2.NBT.3 | Awsaj supplement lessons _(tested with G2.NBT.2)_ | add_sub | W09-W09 | 1 (1) | 2.NBT.B.6 | | | 1 |
| G2.OA.2 | Multiplication and Division B | mult_div | W09-W12 | 11 (7) | 2.NBT.A.2, 2.OA.C.4 | G1.OA.2, G2.NBT.2, G2.NBT.1 | G2.OA.1 | 0 |
| G2.OA.1 | Multiplication and Division A | mult_div | W10-W12 | 15 (9) | 2.NBT.A.2, 2.OA.C.3, 2.OA.C.4 | G2.OA.2, G2.NBT.2, G2.NBT.1 | G3.OA.1, G2.NF.1, G2.G.1 | 5 |
| G2.OA.3 | Awsaj supplement lessons _(tested with G2.OA.1)_ | add_sub (+mult_div) | W10-W12 | 3 (3) | 2.OA.A.1, 2.OA.C.3 | | | 3 |
| G2.MD.1 | Length and Perimeter | measurement/length | W14-W16 | 12 (4) | 2.MD.A.1, 2.MD.A.2, 2.MD.A.4, 2.MD.B.5 | G1.MD.2, G2.NBT.1 | G3.MD.2, G3.MD.1 | 5 |
| G2.MD.90 | Awsaj supplement lessons (domain tests) _(tested with G2.MD.1)_ | measurement/length (+add_sub) | W14-W14 | 2 (2) | 2.MD.A.2, 2.MD.A.3, 2.MD.B.6, 2.NBT.B.5 | | | 0 |
| G2.MD.6 | Awsaj supplement lessons _(tested with G2.MD.2)_ | measurement/length (+data) | W17-W18 | 6 (6) | 2.MD.A.3, 2.MD.B.5, 2.MD.D.9 | | | 2 |
| G2.MD.2 | Mass and Capacity | measurement/mass_capacity | W18-W18 | 11 (10) |  | G1.MD.3, G2.NBT.1 | · | 0 |
| G2.MD.3 | Money | money | W19-W20 | 5 (5) | 2.MD.C.8 | G1.MD.1, G2.NBT.2, G2.NBT.1 | G3.MD.3 | 1 |
| G2.MD.4 | Time | time | W20-W23 | 12 (5) | 2.MD.C.7 | G1.MD.4, G2.NBT.1 | G3.MD.4 | 1 |
| G2.MD.5 | Statistics | data | W23-W25 | 6 (4) | 2.MD.D.10 | G1.MD.5, G2.NBT.2 | G3.MD.5 | 1 |
| G2.G.1 | Fractions A | fractions | W26-W27 | 8 (4) | 2.G.A.3, 2.MD.B.6 | G1.G.2, G2.OA.1 | G2.NF.1 | 3 |
| G2.G.90 | Awsaj supplement lessons (domain tests) _(tested with G2.G.1)_ | measurement/area_perimeter_volume | W26-W26 | 1 (1) | 2.G.A.2 | | | 2 |
| G2.G.2 | Shape | geometry/shape | W28-W29 | 10 (6) | 2.G.A.1, 2.MD.A.1 | G1.G.1 | G3.G.1 | 2 |
| G2.NF.1 | Fractions B | fractions | W35-W38 | 8 (6) |  | G2.G.1, G2.OA.1 | G3.NF.1 | 0 |
| G3.OA.1 | Multiplication and Division A | mult_div | W02-W05 | 12 (2) | 3.OA.B.5, 3.OA.B.6, 3.OA.C.7, 3.OA.D.9 | G2.OA.1, G2.NBT.2, G2.NBT.1 | G3.OA.2 | 5 |
| G3.OA.2 | Multiplication and Division B | mult_div | W04-W07 | 17 (8) | 3.NBT.A.3, 3.OA.A.3, 3.OA.A.4, 3.OA.B.5, 3.OA.B.6, 3.OA.D.8 | G3.OA.1, G2.NBT.2, G2.NBT.1 | G4.OA.1, G3.NF.1, G3.MD.1 | 7 |
| G3.OA.90 | Awsaj supplement lessons (domain tests) _(tested with G3.OA.2)_ | mult_div | W05-W05 | 2 (2) | 3.OA.B.5, 3.OA.D.9 | | | 0 |
| G3.OA.3 | Awsaj supplement lessons _(tested with G3.OA.2)_ | mult_div | W06-W06 | 1 (1) | 3.OA.D.8 | | | 0 |
| G3.NF.1 | Fractions | fractions | W07-W11 | 16 (15) | 3.NF.A.1, 3.NF.A.2, 3.NF.A.3, 3.NF.A.3.A, 3.NF.A.3.B, 3.NF.A.3.C | G2.NF.1, G3.OA.2 | G4.NF.1, G3.NF.2, G3.NF.3, G4.NBT.4 | 11 |
| G3.NBT.1 | Place Value | place_value | W11-W14 | 18 (13) | 3.NBT.A.1 | G2.NBT.1 | G4.NBT.1, G3.NBT.2, G3.NF.2, G3.NF.3, G3.MD.1, G3.MD.2, G3.MD.3, G3.MD.4 | 4 |
| G3.NBT.2 | Addition and Subtraction | add_sub | W14-W17 | 10 (3) | 3.NBT.A.1, 3.NBT.A.2 | G2.NBT.2, G3.NBT.1 | G4.NBT.2, G3.MD.3, G3.MD.5 | 4 |
| G3.NBT.90 | Awsaj supplement lessons (domain tests) _(tested with G3.NBT.2)_ | add_sub (+mult_div) | W17-W17 | 1 (1) | 3.NBT.A.2, 3.OA.D.8 | | | 0 |
| G3.MD.1 | Area | measurement/area_perimeter_volume | W19-W19 | 4 (0) | 3.MD.C.5, 3.MD.C.6 | G3.NBT.1, G3.OA.2, G2.MD.1 | G4.MD.1 | 2 |
| G3.MD.2 | Length and Perimeter | measurement/length | W20-W22 | 9 (9) | 3.MD.D.8 | G2.MD.1, G3.NBT.1 | G4.MD.1, G4.MD.3, G4.MD.4 | 1 |
| G3.MD.6 | Awsaj supplement lessons _(tested with G3.MD.2)_ | measurement/area_perimeter_volume (+data, fractions) | W20-W28 | 6 (6) | 3.G.A.2, 3.MD.A.2, 3.MD.B.4, 3.MD.C.7, 3.MD.C.7.A, 3.MD.C.7.B, 3.MD.C.7.C, 3.MD.C.7.D | | | 7 |
| G3.MD.3 | Money | money | W22-W23 | 7 (0) | 3.NBT.A.1, 3.OA.D.8 | G2.MD.3, G3.NBT.2, G3.NBT.1 | · | 0 |
| G3.MD.4 | Time | time | W24-W26 | 6 (5) | 3.MD.A.1 | G2.MD.4, G3.NBT.1 | · | 1 |
| G3.MD.5 | Statistics | data | W26-W27 | 7 (2) | 3.MD.B.3 | G2.MD.5, G3.NBT.2 | G4.MD.2 | 1 |
| G3.G.1 | Shape | geometry/shape | W28-W30 | 8 (6) | 3.G.A.1 | G2.G.2 | G4.G.1 | 4 |
| G3.NF.2 | Decimals A | decimals | W33-W35 | 10 (3) | 3.NF.A.1, 3.NF.A.2 | G3.NBT.1, G3.NF.1 | G3.NF.3 | 0 |
| G3.NF.3 | Decimals B | decimals | W35-W37 | 8 (1) | 3.NF.A.1 | G3.NF.2, G3.NBT.1, G3.NF.1 | G4.NBT.4 | 0 |
| G3.G.2 | Position and Direction | geometry/position | W38-W38 | 5 (4) | 3.G.A.1 | G1.G.3 | G4.G.2 | 0 |
| G4.NBT.1 | Place Value | place_value | W01-W03 | 15 (0) | 4.NBT.A.1, 4.NBT.A.2, 4.NBT.A.3 | G3.NBT.1 | G4.NBT.5, G4.OA.1, G4.NBT.2, G4.NBT.3, G4.NBT.4, G4.NF.3, G4.MD.1, G4.MD.3, G4.MD.4 | 5 |
| G4.NBT.2 | Addition and Subtraction | add_sub | W03-W10 | 8 (2) | 4.NBT.A.3, 4.NBT.B.4, 4.OA.A.3 | G3.NBT.2, G4.NBT.1 | G4.OA.1, G4.NBT.3, G4.MD.2, G5.NBT.2, G5.MD.3 | 4 |
| G4.NBT.4 | Decimals | decimals | W05-W06 | 12 (3) | 4.NBT.A.1, 4.NBT.B.4, 4.OA.C.5 | G3.NF.3, G4.NBT.1, G3.NF.1 | G4.NF.3 | 2 |
| G4.NBT.90 | Awsaj supplement lessons (domain tests) _(tested with G4.NBT.1)_ | place_value (+mult_div) | W05-W06 | 2 (2) | 4.NBT.A.1, 4.NBT.B.5, 4.NBT.B.6 | | | 0 |
| G4.NBT.3 | Multiplication and Division B | mult_div | W06-W10 | 11 (9) | 4.NBT.B.5, 4.NBT.B.6, 4.OA.A.2, 4.OA.A.3 | G4.OA.1, G4.NBT.2, G4.NBT.1 | G5.NBT.2, G4.NF.1, G4.NF.2, G4.MD.1, G4.MD.3, G4.MD.4 | 7 |
| G4.OA.1 | Multiplication and Division A | mult_div | W06-W09 | 10 (7) | 4.NBT.A.1, 4.OA.B.4 | G3.OA.2, G4.NBT.2, G4.NBT.1 | G4.NBT.3 | 3 |
| G4.OA.2 | Awsaj supplement lessons _(tested with G4.OA.1)_ | algebra (+mult_div) | W09-W10 | 3 (3) | 4.OA.A.1, 4.OA.C.5 | | | 2 |
| G4.OA.90 | Awsaj supplement lessons (domain tests) _(tested with G4.OA.1)_ | mult_div (+algebra) | W10-W11 | 3 (3) | 4.OA.A.2, 4.OA.A.3, 4.OA.C.5 | | | 0 |
| G4.NF.1 | Fractions A | fractions | W11-W15 | 18 (12) | 4.NF.A.1, 4.NF.A.2, 4.NF.B.3 | G3.NF.1, G4.NBT.3 | G4.NF.2 | 6 |
| G4.NF.90 | Awsaj supplement lessons (domain tests) _(tested with G4.NF.1)_ | fractions (+decimals) | W13-W18 | 2 (2) | 4.NF.B.3, 4.NF.C.5 | | | 0 |
| G4.NF.2 | Fractions B | fractions | W16-W17 | 7 (0) | 4.NF.B.4 | G4.NF.1, G4.NBT.3 | G5.NF.1, G4.NF.3, G5.NBT.3 | 1 |
| G4.NF.3 | Decimals and Percentages | decimals | W17-W20 | 15 (11) | 4.NBT.A.1, 4.NF.C.5, 4.NF.C.6, 4.NF.C.7 | G4.NBT.4, G4.NBT.1, G4.NF.2 | G5.NBT.3, G4.MD.3 | 5 |
| G4.G.1 | Shape | geometry/shape | W21-W23 | 10 (4) | 4.G.A.1, 4.G.A.2, 4.MD.C.6, 4.MD.C.7 | G3.G.1 | G5.G.1 | 11 |
| G4.G.90 | Awsaj supplement lessons (domain tests) _(tested with G4.G.1)_ | geometry/shape | W21-W21 | 1 (1) | 4.G.A.1 | | | 0 |
| G4.G.2 | Position and Direction | geometry/position | W23-W25 | 6 (6) | 4.G.A.1, 4.G.A.3 | G3.G.2 | G5.G.2 | 2 |
| G4.MD.1 | Perimeter and Area | measurement/area_perimeter_volume | W26-W27 | 6 (3) | 4.MD.A.3 | G3.MD.1, G4.NBT.1, G4.NBT.3, G3.MD.2 | G4.MD.4 | 1 |
| G4.MD.2 | Statistics | data | W27-W34 | 5 (0) | 4.MD.A.2, 4.OA.A.3 | G3.MD.5, G4.NBT.2 | G5.MD.3 | 1 |
| G4.MD.5 | Awsaj supplement lessons _(tested with G4.MD.3)_ | measurement/conversion (+data) | W28-W31 | 4 (4) | 4.MD.A.1, 4.MD.A.2, 4.MD.B.4 | | | 1 |
| G4.MD.90 | Awsaj supplement lessons (domain tests) _(tested with G4.MD.2)_ | geometry/shape | W28-W28 | 1 (1) | 4.MD.C.7 | | | 0 |
| G4.MD.3 | Converting Units | measurement/conversion | W29-W31 | 7 (4) | 4.MD.A.1, 4.MD.A.2 | G4.NBT.1, G4.NBT.3, G4.NF.3, G3.MD.2 | G5.MD.1 | 2 |
| G4.MD.4 | Volume | measurement/area_perimeter_volume | W32-W32 | 4 (1) |  | G4.MD.1, G4.NBT.1, G4.NBT.3, G3.MD.2 | G5.MD.2 | 0 |
| G4.NBT.5 | Negative Numbers | place_value | W37-W38 | 5 (4) |  | G4.NBT.1 | G5.NBT.1 | 0 |
| G5.NBT.1 | Place Value | place_value | W01-W02 | 8 (1) | 5.NBT.A.1, 5.NBT.A.2 | G4.NBT.5 | G5.NBT.2, G5.NBT.3, G5.MD.1, G5.MD.2 | 2 |
| G5.NBT.2 | Four Operations | mult_div (+add_sub) | W02-W11 | 21 (11) | 5.NBT.A.2, 5.NBT.B.5, 5.NBT.B.6, 5.NBT.B.7, 5.OA.A.1, 5.OA.A.2 | G4.NBT.3, G4.NBT.2, G5.NBT.1 | G5.OA.1, G5.OA.2, G5.OA.3, G5.NF.1, G5.NF.2, G5.NF.3, G5.MD.1, G5.MD.2 | 3 |
| G5.NBT.3 | Decimals | decimals | W05-W09 | 9 (6) | 5.NBT.A.1, 5.NBT.A.2, 5.NBT.A.3, 5.NBT.A.4, 5.NBT.B.7 | G4.NF.3, G5.NBT.1, G4.NF.2 | G5.MD.1 | 3 |
| G5.NBT.90 | Awsaj supplement lessons (domain tests) _(tested with G5.NBT.3)_ | decimals (+place_value) | W06-W08 | 5 (5) | 5.NBT.A.1, 5.NBT.A.2, 5.NBT.A.3.A, 5.NBT.B.7 | | | 0 |
| G5.OA.90 | Awsaj supplement lessons (domain tests) _(tested with G5.OA.2)_ | algebra | W11-W11 | 2 (2) | 5.OA.A.1, 5.OA.A.2 | | | 0 |
| G5.OA.2 | Algebra | algebra | W12-W12 | 10 (7) | 5.OA.A.2 | PK.G.7, G5.NBT.2 | G5.OA.1 | 2 |
| G5.OA.4 | Awsaj supplement lessons _(tested with G5.OA.2)_ | algebra | W13-W13 | 2 (2) | 5.OA.B.3 | | | 1 |
| G5.NF.1 | Fractions A | fractions | W14-W16 | 9 (5) | 5.NF.A.1, 5.NF.A.2 | G4.NF.2, G5.NBT.2 | G5.NF.2 | 4 |
| G5.NF.2 | Fractions B | fractions | W16-W18 | 7 (2) | 5.NF.B.4, 5.NF.B.6, 5.NF.B.7 | G5.NF.1, G5.NBT.2 | G5.NF.3 | 4 |
| G5.NF.4 | Awsaj supplement lessons _(tested with G5.NF.2)_ | fractions | W16-W18 | 2 (2) | 5.NF.B.5, 5.NF.B.5.A, 5.NF.B.5.B, 5.NF.B.7, 5.NF.B.7.B, 5.NF.B.7.C | | | 0 |
| G5.NF.90 | Awsaj supplement lessons (domain tests) _(tested with G5.NF.2)_ | fractions | W17-W17 | 1 (1) | 5.NF.B.4.B | | | 0 |
| G5.NF.3 | Fractions, Decimals and Percentages | fractions (+decimals) | W19-W19 | 9 (1) | 5.NF.B.3 | G5.NF.2, G5.NBT.2 | · | 2 |
| G5.MD.1 | Converting Units | measurement/conversion | W20-W21 | 5 (1) | 5.MD.A.1 | G4.MD.3, G5.NBT.1, G5.NBT.2, G5.NBT.3 | · | 2 |
| G5.MD.2 | Area, Perimeter and Volume | measurement/area_perimeter_volume | W21-W23 | 8 (3) | 5.MD.C.4, 5.MD.C.5 | G4.MD.4, G5.NBT.1, G5.NBT.2 | · | 4 |
| G5.MD.90 | Awsaj supplement lessons (domain tests) _(tested with G5.MD.2)_ | measurement/conversion | W21-W21 | 1 (1) | 5.MD.A.1 | | | 0 |
| G5.MD.4 | Awsaj supplement lessons _(tested with G5.MD.2)_ | measurement/area_perimeter_volume (+data) | W24-W25 | 2 (2) | 5.MD.B.2, 5.MD.C.5, 5.MD.C.5.C | | | 1 |
| G5.MD.3 | Statistics | data | W25-W28 | 6 (2) | 5.G.A.2 | G4.MD.2, G4.NBT.2 | · | 0 |
| G5.G.1 | Shape | geometry/shape | W26-W28 | 11 (6) |  | G4.G.1 | · | 0 |
| G5.G.2 | Position and Direction | geometry/position | W29-W30 | 5 (1) | 5.G.A.1, 5.G.A.2 | G4.G.2 | · | 2 |
| G5.G.3 | Awsaj supplement lessons _(tested with G5.G.2)_ | geometry/shape | W29-W29 | 1 (1) | 5.G.B.3, 5.G.B.4 | | | 3 |
| G5.OA.1 | Ratio | algebra (+mult_div) | W31-W33 | 10 (9) | 5.NF.B.5 | G5.OA.2, G5.NBT.2 | G5.OA.3 | 2 |
| G5.OA.3 | Projects & Taskmaster | algebra | W38-W38 | 4 (0) | 5.OA.A.1 | G5.OA.1, G5.NBT.2 | · | 3 |
