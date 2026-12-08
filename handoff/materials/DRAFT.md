# Materials lists draft, K to G3 (M9)

Read-only draft for Tim, 8 Dec 2026. Nothing on the site was changed. Built from main at commit bea2b1f64.

## The short version

- **No materials field exists on the site today.** The closest thing is a short "Support" line in each lesson's Student sheet note (in the guide's Sheet section). It averages about 13 words and has no amounts. It shows only in the Sheet view or the whole guide.
- **This draft gives, for each grade:** a list per unit (reused objects first, then printouts), a "prepare once" list per strand, and 5 sample lesson lists. Every item names its source: a slide (path and slide number), a guide line, a paper (`lessons/papers/<slug>/...`), a site tool (`lessons/player/tools*.js`), the shared cards in `lessons/cards/`, or "added by the new concrete step" (from the Job 1 report).
- **Amounts are estimates** for a class of 12 to 16 students working in pairs (or groups of 3 or 4) with an instructional assistant. They come from the largest number each concrete step uses.
- **Big ideas from the four readers:** a per-pair "table kit" or "math tray" that stays out all unit (counters, ten frames, cubes, base 10, digit cards), so each lesson list shows only what is extra; one anchor material per unit; standard objects instead of toys and story objects.
- **New printouts needed:** K: +, - and = cards; number word cards; number cards 20 to 100; day and month cards; printed Qatar coins and notes. G3: a mat pack (Th H T O and O . t h mat, fraction strips, hundred square, number line strips, day line, coordinate mat). No printable mats were found in the repo (file-name search only, unsure).
- **Where the list shows (recommended):** one data source shown in up to four places: a Materials button on the Today lesson card (with "Today" and "This week"), a "Unit materials" list at the unit start in the lesson list, a quiet checklist in the Guide on the title slide (not a pop-up on the projector), and an optional Materials page in the print pack for instructional assistants. Details, pros and cons in Part 1.

## How this draft is laid out

- Part 1: where the list should show (placement, pros and cons).
- Parts 2 to 5: Grade 1 (Tim's priority), then Kindergarten, Grade 2, Grade 3.

## Top open questions for Tim (Job 2)

1. **Amount unit:** per pair, per group or per student (K teachers may want one ten frame each)?
2. **School stock:** place value counters, square tiles, balance scales, pupil clocks, 100 bead strings, plastic or printed coins. What exists now?
3. **Table kit:** OK to treat basic objects as always out, so lesson lists show only extras?
4. **Printouts:** should the site make the new printouts and a per-grade mat pack (one PDF printed in August), or will the school buy them?
5. **Placement:** Today card button as the main place, with or without a lesson-start pop-up? And should the new list replace the old "Support" line so there is only one?


---

## Part 1. Where the Materials list should show

### What exists today

There is no "Materials" or "You will need" field anywhere in the site (searched the lesson data, `lessons/index.json`, `lessons/papers/*/parts.json`, `home/`, `lessons/player/` and `handoff/PLAN.md` for "materials", "you will need", "resources", "prepare"). The closest data:

| Data | Where | Shown today | Limits |
|---|---|---|---|
| **"Support" line** of the lesson's Student sheet note, e.g. "Ten frames, counters and a number line on the tables." (Subtract from a 10, G1) | `window.LESSON.guide.Sheet`, `<h4>Support</h4>`, in all 540 K-G3 `lessons/<slug>/index.html` | In the player's Guide only in Sheet view or "Whole guide" (`lessons/player/player.js` `renderGuide`, around line 2190) | About 13 words, no amounts, misses the warm-up and many card items. Script: card steps use base 10 rods in 408 lessons, the Support line names them in only 92; cubes 432 vs 120; clocks 138 vs 31 (many misses are warm-up items, so this is the upper bound) |
| **Concrete part of each problem's support card** | `details.gsupport` in `guideSlides` (see j1-support.md) | Guide, with each problem (K-G2) | Per problem, not a list; amounts only as numbers in the step |
| **"Key model"** line of the Lesson snapshot, e.g. "A real solid in the hand" | `window.LESSON.guide.Title` | Guide on the Title slide | One item, prose |
| **Tier 2-3 access** lines | per problem | Guide | Extra items for groups |
| **Stations "materials"** | `home/stations.js` line 118 | Stations dialog | Printed papers per station (warm-up, sheet, homework, IXL), not objects |

So a Materials list (PLAN.md M9) has to be built as new data, best as one field per lesson (unsure of the format: a `materials` field in `window.LESSON` or `lessons/<slug>/materials.json`), so every place below reads the same list.

### The places the list could show

| Option | Pros | Cons | Code it would touch |
|---|---|---|---|
| **1. Materials button on the Today lesson card** (next to Teach, Parts, Stations) | Seen at planning time, before class. One tap. Can offer "This week" (the week's chips are already on the card) so materials are gathered once. | Only teachers who use Today (class setup) see it. The card already has 5 actions (Teach, Parts, Stations, Mark taught, Choose another). | `home/home.js` `TodayCard` (line 420) and `TeachParts` (line 879); a dialog like `PartsDialog`/`openParts` (line 815); `home/home.css` |
| **2. Pop-up at the start of the lesson** | Every route into the lesson hits it. Last check before teaching. | Too late to prepare: the class is already there. A modal on the projector is seen by students. Teachers learn to dismiss pop-ups. | `lessons/player/player.js` (load, Title slide), `aplus.js` (deck), `guide3.js` |
| **2b. Quiet checklist in the Guide on the Title slide** (no modal) | Teacher-only screen. Sits with "For the class" and "Key words" (`lessonCard()`, `player.js` line 2080). Tick boxes can be remembered. | Still at lesson time; easy to miss if the teacher starts on slide 2. | `player.js` `lessonCard`, `guide3.js`, `guide3.css` |
| **3. Lesson row in the lesson list** (Sheet, Slides, Print, Group, HW) | Planning a week or unit ahead. Works without class setup. | The row already has 5 buttons; one more crowds small screens. Per lesson only, no gathering. | `index.html` `MA_ROW_BTNS` (line 884), `home/lessonlist.css` |
| **3b. Unit start card in the lesson list** (the "Unit 1 of 3 starts" card) | The natural home for the **per-unit** list Tim asked for: prepare once per unit. | Not per lesson. | `index.html` `unitCard` (line 962, class `ll-ub`) |
| **4. Print pack** (a "Materials" page first in the PDF) | Paper for the instructional assistant who prepares the room. "Print this week's pack" can gather the week's list on one page. | Needs a text page drawn with pdf-lib (more work than links). Only for teachers who print. | `home/pack.js` `PARTS` and `build()`; the part picker in `home/home.js` `PrintPack` (line 463) |

### Recommendation

A combination from **one data source**, in this order of value:

1. **Today card: a "Materials" button** that opens a small sheet with two tabs, "Today" and "This week" (gathered, reused objects first, then printouts, with amounts). This is where planning happens, so it lowers the teacher's load most.
2. **Unit start card: "Unit materials"** for the per-unit list, and the strand list on the grade's Overview tab later.
3. **Guide, Title slide: a quiet checklist**, not a modal pop-up. It catches teachers who open a lesson from the lesson list and keeps the list off the projector.
4. **Print pack: an optional "Materials" part**, off by default, for instructional assistants.

Leave the lesson row as it is for now (crowded); add an icon later only if teachers ask.

Link with the Concrete on/off switch (L6): when the class has Concrete off, the list should mark concrete items "for groups only" instead of hiding them, since the Concrete support button can still be used for one group.

### Open questions for Tim

1. Is the Today card (with a "This week" view) the main place, or do you want a pop-up at the lesson start as well?
2. Should the print pack have a Materials page on by default, for instructional assistants?
3. Amounts: per pair, per group or per class as the default unit?
4. Should the old "Support" line in each lesson's Sheet note be replaced by the new list, so there is only one?

### Method

- Read `home/home.js` (Today card, TeachParts, PrintPack, PartsDialog), `home/pack.js` (header and PARTS), `home/stations.js` (around line 118), `home/lessonlist.css` (header), `index.html` (`MA_ROW_BTNS`, lesson row, unit card), `lessons/player/player.js` (`lessonCard`, `renderGuide`).
- Searched the repo for "materials", "you will need", "resources", "prepare".
- Script (python3 -I) over all 540 K-G3 lessons: read the Sheet note's Support line (540 of 540 have one) and compared it with the materials named in the problems' Concrete parts (keyword match, approximate).
- Unsure: the best storage format for the new list; whether teachers open lessons more from Today or from the lesson list (no usage data in the repo).

---

## Part 2. Grade 1

### Assumptions (all amounts are estimates)
- A class of 12 to 16 students, working in pairs (up to 8 pairs) or groups of 4 (up to 4 groups), with one instructional assistant leading a small group.
- "Per pair" amounts cover the biggest build in the unit. "Class" = 8 pairs + 1 teacher demo set, rounded up.
- Reused objects first, then printouts. Printouts should be laminated and kept in one envelope or tub per pair for the whole unit or strand.
- Sources are shortened as follows:
  - **Support line**: the lesson's own materials line, window.LESSON.guide["Sheet"] "Support", in lessons/<slug>/index.html.
  - **Panel, slide n**: the "Concrete (hands-on)" line in the closed Concrete/visual access panel for slide n (window.LESSON.guideSlides).
  - **Guide3, slide n**: lessons/guide3/<slug>.json.
  - **Slide n**: the slide itself.
  - **Paper**: lessons/papers/<slug>/... .
  - **Tool**: the site tool named in window.LESSON.tools (code in lessons/player/player.js, tools.js, tools3d.js).
  - **Cards**: lessons/<slug>/cards.html ("No writing access cards").
  - **Added**: added by the new concrete step proposed in j1-G1.md.

### The G1 table kit (out every lesson, all year)
Why: every G1 warm-up mixes review from other units, and every warm-up support item says "Counters, ten frames or base 10 on the table. Build it, then count." (Paper: e.g. lessons/papers/g1-add-by-making-10/warmup-support.json, item teacher.tier2.) Warm-up and Check panels on slides 2 to 5 use ten frames and counters even in Time and Shape lessons (e.g. O'clock and half past, panel slide 2: "Put 8 red counters on a ten frame").

| Item | Per pair | Class | Source |
|---|---|---|---|
| Two-color counters | 20 | 180 | Panel lines in every unit; Add by making 10 Support line "2 colors of counters" |
| Ten frames (laminated) | 4 (2 per student) | 34 | Add by making 10 Support line "Ten frames (2 per student)"; tool tenframe |
| Base 10 rods | 10 | 90 | Partition numbers to 100 Support line; panel lines "Build 79 with 7 ten rods and 9 one cubes" (slide 11) |
| Base 10 unit cubes | 20 | 180 | Same as above |
| Linking cubes, 2 or more colors | 30 | 250 | Panel lines in Statistics (Tables, up to 25 cubes) and word problems (towers of 15) |
| Digit cards 0 to 9 (2 sets) | 1 envelope per student | 16 | Cards: last page of cards.html in 121 of 128 G1 lessons (same set) |
| True/False and Yes/No cards | 1 set per student | 16 | Cards: in 76 (True/False) and 71 (Yes/No) lessons |
| Mini whiteboard and pen | 1 per student | 16 | Make tally charts and Tables Support lines |

### Per unit

#### Place Value (G1.NBT.1, Autumn Block 1, 16 lessons + Count on to 120)
Reused objects:
- Base 10: 10 rods + 20 cubes per pair (table kit); 1 flat for the teacher. Source: Support lines of Recognize tens and ones, Use a place value chart, Partition numbers to 100.
- Straws and rubber bands: 30 straws + 3 bands per pair; teacher demo set of 12 bundles + 10 loose. Source: Count objects to 100 by making 10s Support line "Straws and bands"; Count on to 120 panel slide 9 "Put out 11 bundles and 4 straws".
- Ten frames and counters: table kit. Source: Numbers to 20 Support line.
- 20-bead rekenrek: 1 per pair. Source: Numbers to 20 Support line; tool rekenrek.
- Paper plates: 7 per pair (Count in 3s, "plates of 3 counters"). Source: Count in 3s Support line.
- 100 bead string: 1 per pair. Source: added (concrete model for 10s and 1s on the number line, Estimate numbers on a number line).
Printouts (laminate, keep all unit):
- Tens | Ones place value mat: 1 per pair. Source: Use a place value chart Support line; tool pvchart.
- Part-whole mat: 1 per pair. Source: Partition numbers to 100 Support line; tool partwhole.
- Hundred square: 1 per pair; 120 chart: 1 per pair. Source: Count in 2s, 5s and 10s and Count on to 120 Support lines; tool hundred.
- 0 to 20 number track and 0 to 100 number line: 1 each per pair; 1 long class line on the wall. Source: Numbers to 20 and 10s on the number line Support lines.
- < and > card with an open mouth: 1 per pair. Source: Compare objects Support line.
- Numeral and word cards 0 to 100: 1 set per pair. Source: Numbers to 20 and Write numbers to 100 in words Support lines.

#### Addition and Subtraction (G1.OA.1, Autumn Block 2, 21 lessons + Solve one-step word problems within 20 using bar models)
Reused objects:
- Ten frames: 2 per student (table kit). Source: Add by making 10 Support line.
- Two-color counters: 20 per pair, 3 colors for Add three 1-digit numbers. Source: Add three 1-digit numbers Support line "counters in 3 colors".
- Base 10: 10 rods + 20 cubes per pair. Source: Add two 2-digit numbers Support lines.
- Linking cubes, 2 colors: 20 per pair. Source: Solve one-step word problems Support line "Cubes in two colors"; panel slide 8 "Make a cube tower of 15".
- Rekenrek: 1 per pair. Source: Subtract across 10 Support line.
Printouts:
- Part-whole mat: 1 per pair. Source: Fact families and Missing number problems Support lines.
- Tens | Ones mat: 1 per pair (same as Place Value). Source: Add two 2-digit numbers Support lines.
- 0 to 20 number line: 1 per pair; 0 to 100 line and hundred square: 1 each per pair (same as Place Value). Source: Bonds to 10, Mixed addition and subtraction Support lines.
- Bonds to 10 strip: 1 per pair. Source: Add across a 10 and Add to the next 10 Support lines.
- Bar model strips or bar mat: 1 per pair. Source: Compare number sentences Support line "bar strips"; tool barmodel.

#### Shape (G1.G.1, Autumn Block 3, 12 lessons)
Reused objects:
- 2D shape tiles (circle, triangle, square, rectangle, pentagon, hexagon, about 12 per set): 1 set per pair. Source: Sort 2D shapes and Count sides on 2D shapes Support lines; tool shapes2d.
- 3D solids (cube, cuboid, sphere, cylinder, cone, pyramid, prism): 1 set per group of 4 + teacher set (5 sets). Source: Count faces, edges and vertices on 3D shapes Support lines "Real solids"; tool shapes3d.
- Hoops or string circles: 2 per pair. Source: Sort 2D shapes Support line.
- Feely bag: 1 per class. Source: Recognize 2D and 3D shapes Support line.
- Geoboards and bands: 1 per pair. Source: Draw 2D shapes Support line.
- Small mirrors: 1 per pair. Source: Lines of symmetry on shapes Support line.
- Pattern blocks: 1 tub per group. Source: Use lines of symmetry to complete shapes Support line.
- Sticky dots: 1 sheet per pair (used up). Source: Count vertices on 2D and 3D shapes Support lines.
Printouts: squared paper (used up), shape cards, cut-out shapes to fold, pattern strips. Source: Support lines of Count vertices on 2D shapes, Lines of symmetry, Make patterns with 2D and 3D shapes.

#### Money (Spring Block 1, 11 lessons; Measurement (inferred))
Reused objects:
- Play dirham coins per pair: 10 x 1 dh, 6 x 5 dh, 10 x 10 dh, 4 x 25 dh, 2 x 50 dh. Source: panel lines, e.g. Count money (dirhams) slide 9 "Put out 6 coins of 5 dh"; Find change slide 8 "10 coins of 10 dh"; Count money notes and coins "4 coins of 25 dh".
- Play riyal notes per pair: 2 x QR 1, 1 x QR 5, 1 x QR 10, 1 x QR 50. Source: Find change Support line "QR 1, 5, 10 and 50 notes".
- Sorting tray by value: 1 per pair. Source: Choose notes and coins Support line.
- 100 bead string: 1 per pair (same as Place Value). Source: Find change Support line.
- Base 10 rods: table kit. Source: Make QR 1 Support line "base 10 tens".
Printouts: coin value cards (1 set per pair), price tags (1 set per pair), QR 1 = 100 dh mat (1 per pair), number tracks in 5s, 10s, 25s and 50s (1 set per pair), hundred square, bar model mats, compare symbol cards. Source: Support lines of Count money (dirhams), Count money notes and coins, Calculate with money, Two-step problems, Compare amounts of money.
Unsure: the Support lines say "plain coins" and "play coins". I am not sure whether these are plastic coins or printed coin cards.

#### Multiplication and Division (Spring Block 2, 14 lessons; plus The 5 times table, The 5 and 10 times tables, Use arrays)
Reused objects:
- Counters: 30 per pair (more for Divide by 5: 45). Source: panel lines, e.g. Make equal groups (sharing) slide 9 "Count out 20 counters. Put out 4 plates."
- Paper plates or hoops: 5 per pair; teacher set of 10. Source: Recognize equal groups, Divide by 5 Support lines; Divide by 10 panel slide 8 (10 plates).
- Linking cubes for towers of 2, 5 and 10: 30 per pair. Source: The 5 times table panel slide 7 "Make 3 towers of 5 cubes".
- Ten rods: 10 per pair (table kit). Source: Divide by 10, The 10 times table Support lines.
- Cups or jars of 10: 4 per class. Source: The 10 times table Support line.
- 5 dh and 10 dh coins: from the Money kit. Source: Divide by 5, The 5 and 10 times tables Support lines.
- Dice: 1 per pair. Source: Make equal groups Support line.
Printouts: number lines in 2s, 5s and 10s (1 set per pair), 10 by 10 array mat or grid paper (1 per pair), 2-part mats and sharing boxes (1 per pair), bar model strips, 1 to 30 square, a stem card. Source: Support lines of Make equal groups (grouping), Use arrays, Divide by 2, Doubling and halving, Odd and even numbers, Make equal groups. Tool: multchart, equalgroups, array.

#### Length and Height (G1.MD.2, Spring Block 3, 5 lessons)
Reused objects:
- Same-size linking cubes: 20 per pair (table kit). Source: Measure length with cubes Support line "Real cubes (all the same size)".
- Centimeter rulers: 1 per student. Source: Compare lengths and heights Support line.
- Meter stick: 1 per group of 4 (4) + teacher. Source: Measure in meters Support line.
- Classroom objects to measure (pencils, crayons, glue sticks): collect from the room. Source: Measure length with cubes Support line.
Printouts and supplies: paper strips cut to length (about 6 per pair), masking tape with 0 m, 1 m, 2 m, 3 m marks on the floor, a start line on the table, key word card (altogether, difference, double, half). Source: Order lengths and heights, Measure in meters, Four operations with lengths and heights Support lines.

#### Mass, Capacity and Temperature (G1.MD.3, Spring Block 4, 9 lessons)
Reused objects (shared, by group):
- Balance scale: 1 per group of 4 (4) + teacher. Source: Compare mass, Measure in grams Support lines.
- Gram weights: 1 set per group; kg weights or 1 kg bags of rice: 2 per group. Source: Measure in grams and Measure in kilograms Support lines.
- Kitchen dial scale: 1; bathroom scale: 1. Source: same Support lines.
- Paper clips (about 1 g each): 50 per group. Source: Measure in grams Support line.
- Clear beakers with mL scale: 1 per group; measuring jug: 1 per group; 1 L and 2 L bottles: 1 each per group; bucket with a liter scale: 1. Source: Measure in milliliters, Measure in liters, Compare volume and capacity Support lines.
- Same-size clear glasses: 3 per group; cup, spoon, teaspoon: 1 each per group; water or rice. Source: Compare volume and capacity Support line.
- Real thermometer: 1 per class. Source: Temperature Support line.
Printouts: paper thermometer (1 per pair), number line strips in 2s, 5s, 10s to 100 (1 set per pair), bar model mat. Source: Temperature, Measure in kilograms, Four operations with mass Support lines.

#### Fractions (G1.G.2, Summer Block 1, 15 lessons)
Reused objects:
- Counters: 24 per pair. Source: Find three quarters panel slide 14 (24 counters); Find a half Support line.
- Paper plates: 4 per pair. Source: Find a quarter Support line "4 paper plates".
- Linking cubes in 2 colors: 12 per pair. Source: Recognize a third Support line "12 cubes and 3 plates".
- Fraction circles: 1 set per pair. Source: Recognize three quarters Support line; tool fractioncircles.
- Scissors: 1 per student.
Printouts and supplies (used up):
- Paper squares, circles, rectangles and strips to fold: about 6 per student per lesson. Source: Equal and unequal parts, Recognize a quarter Support lines; panel lines "Fold a paper circle in half, then in half again" (Recognize a quarter, slide 7).
- Printed fraction strips (whole, halves, thirds, quarters, fifths): 1 set per pair, laminated. Source: added (for parts G1 students cannot fold).
- Bar mats with 2, 3 and 4 boxes: 1 set per pair. Source: Find the whole Support line.
- Fraction cards (1 half, 1 quarter, 1 third, 3 quarters): 1 set per pair. Source: Unit fractions Support line; Find a half cards.html page 3.
- 0 to 1 number line: 1 per pair. Source: Count in fractions up to a whole Support line.

#### Time (G1.MD.4, Summer Block 2, 7 lessons)
Reused objects:
- Geared demo clock: 1. Source: O'clock and half past Support line.
- Pupil clocks: 1 per student (16). Source: same; panel lines "Set a pupil clock" (slide 11).
- Linking cubes for a 24-cube day train and towers of 5: table kit. Source: Hours in a day panel slide 16; Minutes in an hour Support line.
Printouts: digital time cards and clock picture cards (1 set per pair; the same cards repeat across Time lessons, cards.html), clock faces with 5s labels and a past / to face (1 per pair), 0 to 60 number line or track in 5s (1 per pair), day bar strip with 24 marks, picture cards of the day. Source: Support lines of Tell the time to 5 minutes, Tell time past the hour, Hours in a day; O'clock and half past cards.html pages 3 to 6.

#### Statistics (G1.MD.5, Summer Block 3, 7 lessons)
Reused objects:
- Linking cubes: 30 per pair (table kit; Tables panel uses up to 25). Source: Block diagrams, Tables Support lines.
- Counters: 20 per pair. Source: Draw pictograms (1-1) Support line.
- Shape tiles to sort: from the Shape kit. Source: Make tally charts Support line.
Printouts: tally chart, table and pictogram frames with the key written (1 per pair per lesson), a big printed pictogram, grid paper, number tracks in 2s, 5s and 10s (same as Multiplication and Division), paper circles to fold in half, small stickers, a card to cover rows. Source: Support lines of Draw pictograms (1-1), Interpret pictograms (1-1), Draw pictograms (2, 5 and 10), Tables.

#### Position and Direction (G1.G.3, Summer Block 4, 5 lessons + Compose and recompose shapes)
Reused objects: counters with an arrow sticker (1 per pair), pattern blocks (1 tub per group), cubes (table kit), real objects to place, space to turn bodies. Source: Describe movement, Compose and recompose shapes, Language of position Support lines.
Printouts: 6 by 4 grid mat (1 per pair), floor grid or hoops (1 per class), paper arrow on a spot (1 per student), clock face for turns (1 per pair), turn cards and arrow cards (1 set per pair), L-hand card, word bank card (left, right, above, below, between), cut-out 2D shapes. Source: Support lines of Describe movement, Describe turns, Describe movement and turns, Shape patterns with turns, Language of position.

### Per strand: prepare once

| Strand (G1 units) | Prepare once (reused objects) | Prepare once (printouts, laminated) |
|---|---|---|
| Counting and Place Value (Place Value) | Base 10 (10 rods, 20 cubes per pair), straws and bands, rekenrek, 100 bead string, plates | Tens \| Ones mat, part-whole mat, hundred square, 120 chart, 0 to 20 track, 0 to 100 line, numeral and word cards, < > card, digit cards |
| Addition and Subtraction | Ten frames (2 per student), two-color counters, base 10, linking cubes, rekenrek | Part-whole mat, Tens \| Ones mat, 0 to 20 and 0 to 100 lines, bonds to 10 strip, bar mat (shared with Place Value) |
| Multiplication and Division | Counters (30 per pair), plates (5 per pair), cubes, ten rods, 5 dh and 10 dh coins, dice | Number lines in 2s, 5s, 10s; array mat; sharing mats; bar strips |
| Fractions | Counters, 4 plates per pair, cubes, fraction circles, scissors | Fraction strips, bar mats (2, 3, 4 boxes), fraction cards, 0 to 1 line; paper to fold (used up) |
| Measurement (Length, Mass/Capacity/Temperature, Time, Money (inferred)) | Cubes, rulers, meter sticks, balance scales, weights, jugs and beakers, thermometer, geared clock, pupil clocks, play coins and notes | Number line strips (5s, 10s, to 100), paper thermometer, time cards, clock faces in 5s, coin value cards, price tags, QR 1 mat |
| Geometry (Shape, Position and Direction) | 2D tiles, 3D solids, hoops, geoboards, mirrors, pattern blocks, feely bag, arrow counters | Shape cards, squared paper, grid mat 6 by 4, turn and arrow cards, word bank card |
| Statistics and Data | Cubes, counters, shape tiles | Tally, table and pictogram frames, number tracks in 2s, 5s, 10s |

Shared across strands: the G1 table kit (counters, ten frames, base 10, cubes, digit cards, True/False and Yes/No cards, whiteboards), the hundred square and the number lines. Plates serve Place Value, Multiplication and Division and Fractions. Coins serve Money and Multiplication and Division.

### Five sample lessons

#### 1. Add by making 10 (lessons/g1-add-by-making-10/)
| Item | Amount | Source |
|---|---|---|
| Ten frames | 2 per student | Support line; slide 7 picture; panel slide 7 "Put 8 red counters on a ten frame and 5 blue on another"; guide3 slide 6 SAY "Fill the ten frame first, then add the rest."; tool tenframe |
| Counters, 2 colors (red, blue) | 20 per pair (10 + 10) | Support line; panel slide 7; guide3 slide 7 ASK "How many blue counters fill the first frame?" |
| 0 to 20 number line | 1 per pair | Support line; slide 8 picture (jump to 10); tool numberline |
| Part-whole mat | 1 per pair | Support line; panel slide 7 Visual line; tool partwhole |
| Base 10 rod | 1 per pair | Panel slide 20 "Swap the full frame for 1 rod" |
| Digit cards 0 to 9, number cards to 16, true/false cards | 1 set per student | Cards (5 pages) |

#### 2. Partition numbers to 100 (lessons/g1-partition-numbers-to-100/)
| Item | Amount | Source |
|---|---|---|
| Base 10 rods | 10 per pair (79 needs 7; 93 needs 9) | Support line; panel slides 11 and 25; tool rod |
| Base 10 unit cubes | 10 per pair | Support line; panel slide 11 |
| Part-whole mat | 1 per pair | Support line; panel slide 7 "Put the rods in one part circle on a mat"; slide 10 picture; tool partwhole |
| Tens \| Ones place value chart | 1 per pair | Support line; tool pvchart |
| Ten frame and counters (warm-up) | table kit | Panel slide 2 "Put 7 red counters on a ten frame" |
| Digit cards | 1 set per pair | Panel slide 24 "Pick 2 digit cards"; guide3 slide 24 SAY "The first card is the tens."; Cards (6 pages) |

#### 3. Make equal groups (sharing) (lessons/g1-make-equal-groups-sharing/)
| Item | Amount | Source |
|---|---|---|
| Counters | 20 per pair (30 for You Do 3) | Support line; panel slide 9 "Count out 20 counters"; panel slide 23 (30 items); guide3 slide 11 SAY "Share 18 counters into 2 equal groups." |
| Paper plates or hoops | 5 per pair | Support line; panel slides 7 and 21 (5 groups); guide3 slide 6 SAY "Give 1 to each plate" |
| Ten rods | 6 per pair | Support line; panel slide 10 "Lay 6 ten rods"; guide3 slide 10 SAY "Share the tens like counters." |
| Paper strips (bar) | 5 per pair | Support line "bar model strips"; panel slide 16 "Put 20 counters on 5 paper strips"; tool barmodel |
| Ten frames (warm-up) | table kit | Panel slide 2 |
| Number cards 1 to 12 | 1 set per student | Cards (5 pages) |
Note: panel slides 12, 21, 23 name story objects (dates, friends, pencils, pots, flowers, vases). Use counters and plates.

#### 4. Find a half (lessons/g1-find-a-half/)
| Item | Amount | Source |
|---|---|---|
| Counters | 20 per pair | Support line; panel slide 23 "Count out 20 counters"; slide 7 picture of 8 candies |
| Paper plates or hoops | 2 per pair | Support line; panel slide 7 "Share them onto 2 plates"; guide3 slide 4 ASK "How many are on each plate?" |
| Paper strips, rectangles and shapes to fold | 4 per student (used up) | Support line; panel slides 4, 12, 24 |
| Pencil (as a dividing line for arrays) | 1 per pair | Panel slide 9 "Put a pencil down the middle" |
| Fraction cards (1 half, 1 quarter, 1 third, 1 whole) and yes/no cards | 1 set per student | Cards page 3 |
| Fraction bar / equal groups / array (on screen) | teacher | Tools fractionbar, equalgroups, array |

#### 5. O'clock and half past (lessons/g1-o-clock-and-half-past/)
| Item | Amount | Source |
|---|---|---|
| Geared demo clock | 1 | Support line; panel slide 7 "Set a geared clock to 2 o'clock. Turn the long hand slowly to 6." |
| Pupil clocks | 1 per student | Support line; panel slide 11; panel slide 20 "Set 2 pupil clocks" (2 per pair for that problem) |
| Digital time cards and clock picture cards | 1 set per pair | Support line; Cards pages 3 to 6 (o'clock and half past cards, 1:00, 2:00 ...) |
| Paper circle to fold in half | 1 per student | Added (the panel Visual line "Draw a line from 12 down to 6: 2 halves"; tool fractioncircles) |
| Ten frames and counters (warm-up) | table kit | Panel slide 2 "Put 8 red counters on a ten frame" |

### Where the list could show (short)
| Place | Pros | Cons |
|---|---|---|
| Materials button on the Today lesson card | Seen the day before, while planning; one tap | Teachers who open the lesson directly miss it |
| Pop-up at the start of the lesson | Cannot be missed | Comes too late to fetch things; one more tap before teaching |
| Print pack (first page) | On paper for the instructional assistant | Only if the pack is printed |
| Unit and strand list on the unit page | Prepare once, fewer daily lists | Needs a unit page or pathway view |
My suggestion: the unit and strand list on the unit or pathway page (prepare once), plus a lesson list on the Today card that shows only what is NEW beyond the table kit.

### Open questions for Tim
1. Is the "table kit" idea right for G1 (counters, ten frames, base 10, cubes, digit cards out every lesson), so each lesson list shows only what is extra?
2. Are play coins plastic, or printed coin cards? The Support lines say "plain coins" and "play coins" (unsure).
3. Do G1 classes have a 100 bead string and pupil clocks for every student? The lists assume yes.
4. Should paper to fold (used up) be in the list with a count per student, or just "paper to fold"?
5. Should story objects in the concrete lines (dates, cars, flowers) always be replaced by counters in the lists?

### Method
- Script scan of all 128 G1 lessons: window.LESSON.tools, the Support line in guide["Sheet"], every panel Concrete line (2,749 lines; counts of items with a number, e.g. "15 counters", to set amounts), guide3 JSON and paper JSON word counts, cards.html contents.
- Hand-read the 5 sample lessons in full (slides, guide3, panel lines, cards.html), and the 27 lessons listed in j1-G1.md.
- Amounts are estimates from the largest build in each unit's panel lines, rounded for 8 pairs plus a teacher set. The panel lines include warm-up and Check slides, which review other units; I used those for the table kit only.

---

## Part 3. Kindergarten

### Assumptions and how to read this

- **Class:** about 12 to 16 students, working in pairs (6 to 8 pairs) or in 3 to 4 small groups, one group often with the instructional assistant. Amounts are written "per pair" or "per group"; the class total is for 8 pairs or 4 groups, plus 1 teacher demo set. **All amounts are estimates.**
- **Order:** reused objects first, then printouts and cards. Things already bought for an earlier unit are marked "(reuse)".
- **Sources** (where each item comes from):
  - **SUP:** the guide's Sheet tab, "Support" line: `window.LESSON.guide.Sheet` in lessons/&lt;slug&gt;/index.html. All 119 K lessons have one, for example Compare numbers: "Cubes, 2 ten frames and a 0 to 10 number track on the tables."
  - **CC n:** the Concrete (hands-on) step in the Concrete/visual card for slide n (`guideSlides` in the same file). The largest amounts in these steps set the per-pair amounts.
  - **CARDS:** lessons/&lt;slug&gt;/cards.pdf (the lesson's No writing access answer cards; every K lesson has one) or the shared set lessons/cards/master.pdf (0 to 20, yes, no, same, different, more, less, fewer, true, false, &lt;, =, &gt;), master_digits.pdf, master_time_fractions.pdf.
  - **PAPER:** the support warm-up teacher line in lessons/papers/&lt;slug&gt;/warmup-support.json, for example "Use real counters, cubes or a number track first, then the paper."
  - **TOOL:** the matching on-screen tool, lessons/player/tk/&lt;name&gt;.js (a virtual version the teacher can show on the board).
  - **NEW:** added by the new concrete step in my Job 1 recommendation (j1-K.md), or not found anywhere in the site yet.

### Per unit

#### Autumn Block 1, K.CC.1 Place Value within 10 (15 lessons)
| Item | Amount | Source |
|---|---|---|
| Two-color counters | 20 per pair (180) | CC (Count objects, CC 11: "Put 9 counters on a ten frame"); SUP Count objects; TOOL counters.js |
| Linking cubes, 2 colors | 20 per pair, 10 of each color (180) | CC (Compare numbers, CC 7 to 16: towers up to 9); SUP Compare numbers |
| Sorting trays or hoops | 2 per group (8 to 10) | SUP Sort objects ("2 or 3 hoops or trays") |
| Tray of small real objects (buttons, toy animals, crayons) | 1 per group | SUP Sort objects, Count objects |
| Dice (dot) | 1 per pair | SUP Count on from any number, 1 less |
| Ten frame card, laminated | 2 per pair | SUP Compare numbers; TOOL tenframe.js |
| Number track 0 to 10, laminated | 1 per pair | SUP 1 more, Order objects and numbers |
| Number cards 0 to 10 with &lt;, =, &gt;, more, fewer, same | 1 set per pair | CARDS master.pdf pages 1, 2, 4 to 6 |
| Number word cards zero to ten | 1 set per pair | SUP Recognise numbers as words ("word cards, digit cards"); NEW full set (lesson cards.pdf has answers only) |
| Floor number line 0 to 10 | 1 per class | SUP The number line ("A big 0 to 10 floor number line") |

#### Autumn Block 2, K.OA.1 Addition and Subtraction within 10 (17 lessons)
| Item | Amount | Source |
|---|---|---|
| Two-color counters (reuse) | 20 per pair | SUP Number bonds to 10; CC Number bonds to 10, slides 8 to 25 |
| Linking cubes, 2 colors (reuse) | 20 per pair | CC Number bonds to 10, slide 7 ("a tower of 10 cubes: 4 red, 6 green") |
| Small cup | 1 per pair (9) | SUP Find a part, Subtraction - take away cross out ("a cup to hide the ones taken away") |
| Part-whole mat, laminated | 1 per pair | SUP Find a part, Fact families; CC Part-whole model, slides 7 to 16 |
| Ten frame card (reuse) | 2 per pair | SUP Number bonds to 10 |
| +, − and = cards | 1 set per pair | SUP Fact families - the eight facts, Write number sentences; NEW print (master.pdf has &lt;, =, &gt; only) |
| Number track 0 to 10 (reuse); floor number line (reuse) | 1 per pair; 1 per class | SUP Subtraction on a number line, Add or subtract 1 or 2 |

#### Autumn Block 3, K.G.1 Shape (6 lessons) plus custom shape lessons (2)
| Item | Amount | Source |
|---|---|---|
| 3-D solids set (cube, cuboid, sphere, cone, cylinder, pyramid) | 1 set per group (4 to 5) | SUP Recognise and name 3D shapes, Sort 3D shapes |
| Everyday solids box (ball, can, box, dice, party hat) | 1 per class | SUP Recognise and name 3D shapes |
| Feely bag | 1 per group | SUP Sort 3-D shapes, Sort 2D shapes |
| 2-D shape tiles or pattern blocks | about 20 pieces per pair | SUP Sort 2D shapes, Compose shapes from smaller shapes |
| Sticks or straws to lay on sides | 10 per pair | CC Recognize and name 2D shapes, slides 7 to 23; SUP Build and draw shapes |
| Hoops and label cards | 2 per group | SUP Sort 2D shapes; CC Recognize and name 2D shapes, slides 9, 10, 20 |
| Play dough | 1 small ball per pair | CC Recognize and name 2D shapes, slides 12, 24, 25; SUP Build and draw shapes |
| Paper shape set (triangle, square, rectangle, circle), cut once | 1 set per pair | CC Recognize and name 2D shapes, slides 9 and 10 ("Give paper copies of the shapes") |
| Dot paper; pattern strip with dashed boxes | 1 per student; 1 per pair | SUP Build and draw shapes; SUP Patterns with 2D and 3D shapes |

#### Spring Block 1, K.CC.2 Place Value within 20 (12 lessons)
| Item | Amount | Source |
|---|---|---|
| Counters, red and yellow (reuse, top up) | 20 per pair | SUP Understand 17, 18 and 19; CC max 19 |
| Linking cubes (reuse) | 20 per pair | CC Understand 11, 12 and 13, slides 7 to 26 ("Fill 1 ten frame with 10 cubes") |
| Ten rod (or 10 snapped cubes) | 2 per pair | SUP Understand 10 to Understand 20 |
| 20-bead string (rekenrek) | 1 per pair (1 per group if short) | SUP Understand 11, 12 and 13; CC slide 11; TOOL rekenrek.js |
| Ten frame card (reuse) | 2 per pair | SUP Count within 20 ("Two ten frames") |
| Number track 0 to 20 and number line 0 to 20, laminated | 1 of each per pair | SUP 1 more and 1 less, Use a number line to 20 |
| Number cards 0 to 20 | 1 set per pair | CARDS master.pdf pages 1 to 4 |
| Floor number line 0 to 20 | 1 per class | SUP The number line to 20 |

#### Spring Block 2, K.OA.2 Addition and Subtraction within 20 (10 lessons; 5 off the pathway)
| Item | Amount | Source |
|---|---|---|
| Counters, 2 colors; cubes, 2 colors (reuse) | 20 of each per pair | SUP Near doubles, Subtraction - finding the difference; CC max 20 counters |
| Dice | 2 per pair | SUP Doubles |
| Dominoes | 1 set per group | SUP Near doubles |
| Mini whiteboard and pen | 1 per student | SUP Subtraction - finding the difference |
| Ten frames, part-whole mat, number track 0 to 20, bead string (reuse) | as before | SUP Add ones using number bonds, Missing number problems |
| Bar model strip | 1 per pair | SUP Find and make number bonds to 20 |

#### Spring Block 3, K.NBT.1 Place Value within 50 (8 lessons)
| Item | Amount | Source |
|---|---|---|
| Straws and rubber bands (5 bundles of 10 plus 10 loose) | 60 straws per pair | SUP Count by making groups of tens ("Straws and bands"); CC max 5 bundles |
| Base 10: rods and unit cubes | 5 rods and 10 cubes per pair | SUP Groups of tens and ones, Partition into tens and ones; CC Partition, slide 7 ("4 rods and 7 cubes") |
| Counters (top up) | 30 per pair | CC max 30 |
| Ten frame cards (3 more) | 5 per pair | SUP 20, 30, 40 and 50 |
| Tens and ones mat; part-whole mat (reuse) | 1 per pair | SUP Count by making groups of tens, Partition into tens and ones |
| 1 to 50 grid; number line 0 to 50 | 1 of each per pair | SUP Count from 20 to 50, The number line to 50 |
| Number cards 20 to 50 for the floor | 1 class set | CC Estimate on a number line to 50, slides 8 and 9 ("Lay number cards 30 to 40 in a row on the floor"); NEW (master.pdf stops at 20) |

#### Spring Block 4, Length and height (3 lessons: Compare lengths and heights; Measure length using objects and in centimetres, inferred Measurement)
| Item | Amount | Source |
|---|---|---|
| Linking cubes (reuse) | 20 per pair | CC Measure length using objects, slide 7 ("Lay cubes end to end"); max 11 |
| Paper clips | 20 per pair | SUP Measure length using objects |
| 15 cm ruler | 1 per student | SUP Measure length in centimetres |
| Things to measure: pencils, crayons, ribbons | 1 small set per pair | SUP Compare lengths and heights; CC slides 7 to 13 |
| Masking tape for a start line | 1 roll per class | SUP Compare lengths and heights |

#### Spring Block 5, K.MD.2 Mass and Volume (7 lessons)
| Item | Amount | Source |
|---|---|---|
| Balance scale | 1 per group (4) plus 1 demo | SUP Heavier and lighter, Measure mass, Compare mass; NEW as the first concrete step in Compare mass (j1-K.md, group E) |
| Linking cubes as mass units (reuse) | 20 per group | CC Compare mass, slide 16 ("Add cubes until level") |
| Objects to weigh (fruit, book, cup, spoon, can, paper clip, crayon, balloon) | 1 set per group | SUP Measure mass, Compare mass, Heavier and lighter |
| Same-size plastic cups; scoop cup | 6 per group; 1 per group | SUP Measure capacity, Compare capacity |
| Clear glasses (2 the same, 1 wide, 1 thin); jug | 1 set per group | SUP Compare volume, Full and empty |
| Tray with rice (or water) | 1 per group | SUP Measure capacity (rice is easier to clean up: unsure what Tim prefers) |
| Word cards: heavier, lighter, heavy, light, full, empty, nearly full, half full, more, less | 1 set per group | SUP Full and empty, Compare volume; CARDS k-compare-mass/cards.pdf page 3 (heavier, lighter, heavy) |

#### Summer Block 1, Multiplication and Division (9 lessons; K.OA.3 plus 7 inferred)
| Item | Amount | Source |
|---|---|---|
| Counters (top up) | 40 per pair | CC max 30 counters and 40 cubes in this block |
| Paper plates | 5 per pair | CC Make equal groups - sharing, slides 20 to 23 (up to 5 plates) |
| Hoops or grouping mat (reuse hoops) | 3 per group | SUP Make equal groups - grouping |
| Small zip bags of 10 counters | 5 per pair | SUP Count in 10s ("bags of 10 counters") |
| Straw bundles (reuse); pairs of socks or gloves (optional) | as before | SUP Count in 2s, Make doubles |
| Array mat (grid) | 1 per pair | SUP Make arrays |
| Hundred square | 1 per pair | SUP Count in 5s, Add equal groups |

#### Summer Block 2, Fractions: a half and a quarter (8 lessons, inferred Fractions, Decimals and Percentages)
| Item | Amount | Source |
|---|---|---|
| Counters (reuse) | 20 per pair | CC max 16 |
| Paper plates (reuse) | 4 per pair | SUP Recognise a quarter of a quantity ("4 paper plates each") |
| String rings or hoops (reuse) | 2 per pair | SUP Recognise a half of a quantity |
| Scissors; colored pencils | 1 per student | SUP Recognise a quarter of an object or a shape, Find a half of a quantity |
| Paper circles, squares and rectangles to fold (used up) | about 2 per student per shape lesson, about 8 per student for the block | SUP Recognize a half of an object or a shape; CC Find a half of an object, many slides |
| Paper strip to fold into 4 | 1 per student | SUP Find a quarter of a quantity |
| "1 half" and "1 quarter" cards | 1 set per pair | CARDS master_time_fractions.pdf page 1 (made for G1 and G2; fine at K: unsure) |

#### Summer Block 3, K.G.3 Position and Direction (5 lessons)
| Item | Amount | Source |
|---|---|---|
| Shape tiles, cubes, hoops (reuse) | as before | SUP Describe position - left and right, above and below |
| Toy car (or a counter) | 1 per pair | SUP Describe position - forwards and backwards |
| Cup and a small toy | 1 per pair | SUP Describe position - above and below |
| 6-square track | 1 per pair | SUP Describe position - left and right |
| "left" and "right" cards | 1 pair of cards per student | SUP Describe position - left and right |
| Arrow card on a pin (spinner) | 1 per pair | SUP Describe turns |
| Ordinal cards (first to sixth, last, 1st to 6th) and a "front" flag card | 1 set per pair | SUP Ordinal numbers |

#### Summer Block 4, K.NBT.2 Place Value within 100 (5 lessons; 2 inferred Counting and Place Value)
| Item | Amount | Source |
|---|---|---|
| Straws in bundles (top up) | 10 bundles per pair | SUP Tens to 100; CC Tens to 100, slide 9 ("6 bundles"); max 8 |
| Base 10 (top up) | 10 rods and 10 cubes per pair | SUP Compare any two numbers; CC Compare any two numbers, slide 11 ("7 rods and 8 rods") |
| Hundred square (reuse); number line 0 to 100 | 1 per pair | SUP The number line to 100, Count from 50 to 100 |
| &lt;, =, &gt; cards (reuse); tens and ones mat (reuse); cover card | 1 per pair | SUP Compare numbers with the same number of tens |
| Number cards 50 to 100 for the floor | 1 class set | CC The number line to 100, slides 7 and 8; NEW |

#### Summer Block 5, Money (4 lessons, inferred Measurement)
| Item | Amount | Source |
|---|---|---|
| Play dirham coins: 1 dh x10, 5 dh x6, 10 dh x5, 25 dh x2, 50 dh x2 | 1 set per pair | CC Count in coins, slides 7, 8, 11; CC Recognize coins (dirhams), slide 7 ("1, 5, 10, 25, 50 dh"); SUP Recognise coins |
| Play riyal notes: QR 1, 5, 10, 50, 3 of each | 1 set per pair | CC Recognise notes (QR riyals), slides 7 to 9 |
| Big counters and cubes (reuse) | 4 counters, 20 cubes per pair | CC Unitising, slides 7 and 8 |
| Trays | 2 per pair | CC Recognize coins (dirhams), slide 8 |
| Printed coins and notes (Qatar), laminated | the amounts above | NEW: I found no coin printout in the site (unsure); TOOL coins.js shows them on screen |

#### Summer Block 6, K.MD.4 Time (6 lessons; 3 inferred)
| Item | Amount | Source |
|---|---|---|
| Geared demo clock | 1 per class | SUP Tell the time to the hour, to the half hour |
| Pupil clocks | 1 per pair | SUP Tell the time to the hour; NEW (each pair sets the time in the new Hands step) |
| Timer; real calendar | 1 per class | SUP Hours, minutes and seconds; Months of the year |
| O'clock and half past cards | 1 set per pair | CARDS master_time_fractions.pdf pages 2 to 5 |
| Day cards (7) and month cards (12) | 1 set per pair | SUP Days of the week, Months of the year; NEW full sets (lesson cards.pdf has only some days and months) |
| Routine picture cards; 1 to 12 number line strip | 1 set per pair; 1 per pair | SUP Before and after; Tell the time to the hour |

### Per strand: prepare once

Assumes 8 pairs, 4 groups, plus 1 demo set. Laminate every printout that is reused.

**Counting and Place Value** (K.CC.1, K.CC.2, K.NBT.1, K.NBT.2; 40 lessons with the 2 inferred)
- Objects: two-color counters 30 per pair; linking cubes 20 per pair in 2 colors; straws 100 per pair with bands; base 10 (10 rods, 20 unit cubes) per pair; 20-bead string 1 per pair; dice 1 per pair; trays or hoops 2 per group.
- Printouts: ten frame cards 5 per pair; number tracks and lines 0 to 10, 0 to 20, 0 to 50, 0 to 100 (1 of each per pair); hundred square and 1 to 50 grid 1 each per pair; tens and ones mat 1 per pair; master.pdf number cards 1 set per pair; number word cards 1 set per pair; floor number line 0 to 20 and a 20 to 100 floor card set (1 per class).

**Addition and Subtraction** (K.OA.1, K.OA.2 and the custom vertical lesson; 28 lessons)
- Objects: counters and cubes in 2 colors (from the strand above); cup 1 per pair; dice 2 per pair; dominoes 1 set per group; mini whiteboards 1 per student.
- Printouts: part-whole mat 1 per pair; ten frame cards (shared); +, −, = cards 1 set per pair; bar model strip 1 per pair; number track 0 to 20 (shared).

**Multiplication and Division** (Summer Block 1; 9 lessons)
- Objects: counters 40 per pair; paper plates 5 per pair; zip bags 5 per pair; hoops 3 per group.
- Printouts: array mat 1 per pair; hundred square (shared).

**Fractions** (Summer Block 2, inferred; 8 lessons)
- Objects: counters, plates and rings (shared); scissors 1 per student.
- Printouts: folding shapes, about 8 per student (used up); paper strips 1 per student; half and quarter cards 1 set per pair.

**Measurement** (length, mass and capacity, money, time, and Sort into categories; 21 lessons)
- Objects: linking cubes (shared); paper clips 20 per pair; 15 cm rulers 1 per student; balance scale 1 per group plus 1 demo; cups, jug, glasses, scoop and a rice tray per group; things to measure and weigh per group; play coins and notes per pair; pupil clocks per pair; demo clock, timer and calendar per class.
- Printouts: measure word cards per group; printed coins and notes per pair; o'clock and half past cards, day and month cards, routine cards per pair.

**Geometry** (shape, position and direction; 13 lessons)
- Objects: 3-D solids set per group; everyday solids box per class; feely bag per group; shape tiles or pattern blocks 20 per pair; sticks or straws 10 per pair; play dough per pair; toy car, cup and small toy per pair.
- Printouts: paper shape set per pair; dot paper; pattern strip; 6-square track; left and right cards; spinner; ordinal cards.

### Five sample lessons

#### 1. Number bonds to 10 (lessons/k-number-bonds-to-10/, Autumn Block 2)
- Two-color counters: 10 per pair (CC slides 8 to 25; SUP "Ten frames, two-color counters and cubes on the tables").
- Ten frame card: 2 per pair (CC slides 8 to 25; slide 25 needs 2 frames: "make 2 bonds to 10").
- Linking cubes in 2 colors: 10 per pair (CC slide 7, tower of 4 red and 6 green); 1 ten rod or 10 snapped cubes (CC slide 19).
- Part-whole mat: 1 per pair (lesson tools include partwhole; NEW in the Hands step for slide 10).
- 10 chairs for the swings story: 1 class demo (CC slides 12 and 23; optional).
- Answer cards: 1 set per student who needs No writing access (CARDS lessons/k-number-bonds-to-10/cards.pdf, 4 pages: 1 to 12, 17, yes, no, digit cards).

#### 2. Understand 11, 12 and 13 (lessons/k-understand-11-12-and-13/, Spring Block 1)
- Linking cubes: 13 per pair (CC slides 7 to 26: "Fill 1 ten frame with 10 cubes... Put 3 cubes in a second frame").
- Ten frame card: 2 per pair (same CC; SUP "Two ten frames").
- 20-bead string: 1 per pair (CC slides 11, 16, 23; SUP).
- Ten rod or 10 snapped cubes: 1 per pair (CC slide 20; SUP "a ten rod").
- Number cards 10 to 13: 1 set per pair (SUP; Tier 2-3 line on slide 8: "Use number cards 10 and 2, then lay the 2 over the 0"; CARDS master.pdf).

#### 3. Compare mass (lessons/k-compare-mass/, Spring Block 5)
- Balance scale: 1 per group plus 1 demo (SUP; CC slides 16 and 18; NEW as the first Hands step on slide 7).
- Linking cubes: 20 per group (CC slides 7 to 25 use towers up to 9; slide 16 balances a toy car with 7 cubes).
- Objects to weigh: an apple, an orange (or 2 other fruits), a ball, a book, a crayon, a toy car: 1 set per group (SUP "an apple, a ball, a book, a crayon"; CC slides 7, 16; "More ideas" on slide 7).
- Word cards heavier, lighter: 1 set per pair (CARDS lessons/k-compare-mass/cards.pdf page 3).

#### 4. Make equal groups - sharing (lessons/k-make-equal-groups-sharing/, Summer Block 1)
- Counters: 20 per pair (CC slide 21 shares 20; slides 7 to 23 use 4 to 20).
- Paper plates: 5 per pair (CC slides 20 to 23; SUP "paper plates or hoops").
- Toy fruit (optional; counters work): 1 tray per group (SUP).
- Mini whiteboard: 1 per student (SUP).
- Answer cards (CARDS lessons/k-make-equal-groups-sharing/cards.pdf).

#### 5. Recognize and name 2D shapes (lessons/k-recognise-and-name-2d-shapes/, Autumn Block 3)
- Shape tiles or paper shapes (triangle, square, rectangle, circle, a 5-sided house shape): 1 set per pair (CC slides 7 to 23; SUP "Real flat shape cards").
- Sticks or straws: 5 per pair (CC slides 7 to 22: "Lay 3 sticks on its sides").
- Hoops: 4 per group for the sort (CC slide 20: "Sort them into 4 hoops").
- Play dough and a can and a cube: 1 per pair, 1 can and 1 cube per group (CC slides 12, 24, 25; SUP "a can and a box").
- Feely bag: 1 per group (SUP).

### Notes for the build

- The guide's Sheet > Support line is a ready first draft of every K lesson's list (119 of 119 have one), but it has no amounts. The concrete steps give the amounts (the largest number of each object used on any slide).
- The per-lesson cards.pdf files hold only that lesson's answer cards. For reuse across a unit, the master sets in lessons/cards/ are the better print, plus 5 new sets this draft asks for: +, −, = cards; number word cards; number cards 20 to 100; day and month cards; printed Qatar coins and notes.

### Open questions for Tim

1. Is "per pair" the right default at K, or do K teachers want each student to have their own ten frame and counters (doubles counters and frames)?
2. How many balance scales and pupil clocks does a K room have now? These two set what can be hands-on for every group.
3. Should the site make the 5 new printouts (operation cards, number words, number cards 20 to 100, day and month cards, Qatar coins and notes), or will the school buy them?
4. Rice or water for capacity at K?

### Method

- Read the Sheet > Support line of all 119 K lessons (script), and every Concrete (hands-on) step in I Do to Exit (script: material words and the largest amounts per WRM block), plus papers and lesson cards (script, keyword counts and first lines).
- Hand-checked the five sample lessons slide by slide, and the money and time lessons' coin, note and card contents.
- Amounts are my estimates for 12 to 16 students; "per pair" lists assume 8 pairs. Strands for the 31 lessons with no pathway strand are inferred from the WRM block and title.

---

## Part 4. Grade 2

### Planning assumptions

- A G2 class of about 12 to 16 students, working in **8 pairs** (or 4 groups of 3 to 4), with the teacher and one instructional assistant. All amounts are **estimates** for that class; "per pair" x 8 gives the class total.
- Built on the J1 rule: concrete objects are needed on Learn, I Do and We Do 1 (and on more problems in units where the Concrete switch defaults to On). So amounts cover the biggest number a pair builds in those problems, not every You Do problem.
- Reused objects come first, then printouts. Every lesson also prints its own student sheet (lessons/<slug>/sheet.pdf), warm-up and exit ticket (lessons/papers/<slug>/warmup-core.json, warmup-support.json, exit.json), homework (homework-core.json, homework-support.json) and No-writing access cards (lessons/<slug>/cards.pdf). I do not repeat these below.
- Good news: every one of the 149 G2 lessons already has a short materials line, the "Support" line in the Guide's Sheet section (inside `window.LESSON.guide.Sheet` in lessons/<slug>/index.html). Example, Add two numbers (across a 10): "Support: Base 10, place value counters and a place value chart." The lists below start from those lines, the Concrete lines and the "You Do" lines ("Keep base 10 and a chart on the tables."), then add amounts.

Source keys used below:
- **Guide Support** = the Sheet "Support" line; **Guide You Do** = the You Do section line; **C line** = the Concrete line of the Guide's Concrete/visual access card on that slide.
- **Slide** = lessons/<slug>/index.html, slide N.
- **Tool** = the site tool (virtual, on the board; no preparation), named in the lesson's `LESSON.tools`: player.js (flat, rod, pv100, numberline, tenframe, hundred, multchart, counters), tools.js (pvchart, clock, coins, equalgroups, fractionbar, partwhole), tools2.js (ruler, jug, scale, angle, barchart), toolscol.js (column), tools3d.js (shapes2d, shapes3d), all in lessons/player/.
- **New** = added by the new concrete step (J1), not named today.

---

### 1. Per unit

#### G2.NBT.1 Place Value (15 lessons)
Reused objects:
- Place value counters (100, 10, 1): 10 hundreds, 20 tens, 20 ones per pair (80, 160, 160 for the class). Source: Guide Support of Compare numbers to 1,000, Hundreds, tens and ones, Find 1, 10 or 100 more or less; New (replaces flats for pairs, J1).
- Base 10 (flats, rods, cubes): 6 flats, 12 rods, 20 cubes per group of 4 (24, 48, 80), plus a teacher set of 10 flats. Source: Represent numbers to 1,000, slides 7 (548: 5 flats), 21 (573), 22 ("1 flat, 12 rods, 2 cubes"); Guide Support "Base 10 and a Hundreds, Tens, Ones chart on the tables."
- Bead string to 100, straws in bundles of 10: 1 per group (optional). Source: Guide Support of Represent numbers to 100.
- Play 50 dh coins: 20 per pair. Source: Guide Support of Count in 50s ("play 50 dh coins on the tables").
Printouts (laminate, reuse all year):
- H T O place value chart mat: 1 per pair. Source: Guide Support (8 of 15 lessons name a chart); tool pvchart.
- Part-whole mat: 1 per pair. Source: Guide Support of Partition numbers to 100 and to 1,000.
- 0 to 1,000 number line strip (500 in red), and a big one for the board. Source: Guide Support of Estimate on a number line to 1,000 and Compare numbers to 1,000.
- Number word cards (one to nineteen, twenty to ninety, hundred): 1 set per pair. Source: Guide Support of Read and write numbers to 1,000.
- Paper strips to fold for halfway: 4 per pair per lesson (consumable). Source: C lines, Estimate on a number line to 1,000, slides 8 and 9.

#### G2.NBT.2 Addition and Subtraction (23 lessons)
Reused objects:
- Place value counters (same kit as Place Value). Source: Guide Support of all eight column lessons (each names base 10, place value counters and a place value chart); C lines, Add two numbers (across a 10), slides 7 to 13.
- Base 10 rods and cubes: 10 rods, 20 cubes per pair (for 2-digit mental work). Source: Add 1s across a 10, slides 7 and 9 (C lines: "2 rods, 5 cubes", "3 rods, 6 cubes"); Guide Support.
- Ten frames: 2 per pair. Source: Guide Support of Add 1s across a 10, Subtract 1s across a 10, Complements to 100.
Printouts:
- H T O mat, part-whole mat (reused from Place Value).
- Write-on blank number line strip: 1 per pair. Source: Guide Support of Add 1s across a 10, Add 10s across a 100; tool numberline.
- Bar model strip mat (whole on top, parts below): 1 per pair. Source: Guide Support of Inverse operations, Make decisions ("Bar model strips").
- Hundred square: 1 per pair. Source: Guide Support of Complements to 100, Estimate answers.
- Grid paper for column work. Source: Guide You Do of Add two numbers (across a 10) ("Plain additions are on grid paper").

#### Multiplication and Division A (G2.OA.1, 9 lessons; plus WRM Autumn Block 3 steps not on a pathway, 7 lessons, unit inferred; Doubling and halving)
Reused objects:
- Counters: 30 per pair (240). Source: Multiplication equal groups, slides 7 to 18 (largest: 5 groups of 4, 24); Guide Support of every lesson in the unit.
- Paper plates: 8 per pair (64; 8 for Divide by 8). Source: Guide Support of Divide by 4 ("4 paper plates") and Divide by 8 ("8 paper plates"); C lines, Multiplication equal groups, slides 7 and 11.
- Cups: 4 per pair (32). Source: C line, Multiplication equal groups, slide 15.
- Linking cubes: 30 per pair (240), for towers and arrays. Source: Guide Support of Multiply by 3 and 4, The 2, 4 and 8 times tables.
- Play 5 dh coins: 6 per pair; 10 dh coins: 10 per pair. Source: C line, Multiplication equal groups, slide 15; Guide Support of Multiples of 5 and 10.
Printouts:
- Multiplication chart (read down the columns): 1 per pair. Source: Guide Support of Divide by 4, Multiply by 8, Divide by 8, The 8 times table.
- Number tracks in 2s, 3s, 4s, 8s: 1 set per pair. Source: Guide Support of The 3 times table, The 8 times table.
- Array mat and 3-part mats: 1 each per pair. Source: Guide Support of The 2, 4 and 8 times tables, Divide by 3.
- Paper rings (or drawn circles) for grouping: 8 per pair. Source: Guide Support of Sharing and grouping.

#### Multiplication and Division B (G2.OA.2, 2 lessons; plus WRM Spring Block 1, 9 lessons, unit inferred)
Reused objects:
- Place value counters, tens and ones only (from the Place Value kit): 20 tens, 20 ones per pair. Source: Multiply a 2-digit number by a 1-digit number (with exchange), slides 7 to 9 (4 x 24: 8 tens, 16 ones); Guide Support.
- Base 10 rods and cubes (from Addition and Subtraction): for sharing in division. Source: C line, Divide ... flexible partitioning, slide 7 ("4 ten rods and 2 cubes").
- Counters, cups, plates (from MD A). Source: Guide Support of Divide ... with remainders ("Counters and cups").
Printouts:
- Tens | Ones mat: use the T and O columns of the H T O mat. Source: Guide Support.
- Multiplication chart (reused). Part-whole mat (reused).
- Blank table grid for How many ways: 1 per pair. Source: Guide Support of How many ways.

#### G2.MD.1 Length and Perimeter (15 lessons; plus 5 WRM Spring Block 2 steps, unit inferred)
Reused objects:
- 30 cm ruler with cm and mm: 1 per student (16). Source: Guide Support of Measure in centimeters and millimeters ("Real cm/mm rulers"); C lines, slides 7 to 14.
- Inch and cm ruler (12 inch): 1 per pair. Source: Guide Support of Measure and estimate in inches and feet, Compare units.
- Meter stick: 1 per group of 4; yardstick: 1; tape measure: 1. Source: Guide Support of Measure in meters and centimeters, Compare units.
- Object tray per pair: eraser, crayon, pencil, glue stick, straw, ribbon (about 6 objects). Source: C lines, Measure in centimeters and millimeters, slides 7, 8, 9, 10, 11, 16.
- Paper clips: 20 per pair. Source: Guide Support of Measure and estimate in inches and feet.
- Small and big cubes (1 cm and 2 cm, or linking cubes): 20 per pair. Source: Guide Support of Compare units.
- String: 1 m per pair; straws cut to 2, 3 and 5 cm: 4 x 2 cm, 2 x 3 cm, 2 x 5 cm per pair; square tiles: 12 per pair. Source: C lines, What is perimeter?, slides 7, 8, 9, 10.
Printouts:
- Big "1 cm = 10 mm" card and "1 m = 100 cm" strip: 1 each for the board. Source: Guide Support of Measure in millimeters, Measure in meters and centimeters.
- Bar model strip mat (reused). Squared paper. Source: Guide Support of Add lengths, What is perimeter?

#### Mass and Capacity (WRM Spring Block 4, 11 lessons, unit inferred)
Concrete switch default Off (J1): one **demo station**, not per pair.
- Kitchen dial scale: 1 to 2; balance scale: 1; weights: two 1 kg, ten 100 g, two 50 g; a 1 kg bag of rice. Source: Guide Support of Measure mass in grams, in kilograms and grams, Compare mass, Equivalent masses.
- Measuring jugs: 1 L and 500 mL, 1 each per group of 4 (or 1 for the teacher); ten 100 mL cups; water or rice; sticky notes. Source: Guide Support of the capacity lessons; C line, Measure capacity and volume in milliliters, slide 7.
Printouts:
- Jug scale strip (a vertical 0 to 1,000 number line) and a 0 to 1,000 g line: 1 per pair. Source: Guide Support ("a vertical number line", "a 1 kg number-line strip").
- Bar model strip mat, part-whole mat (reused).

#### Fractions A (G2.G.1, 2 lessons; plus WRM Spring Block 3, 9 lessons, unit inferred)
Reused objects:
- Pattern blocks: 1 hexagon and 6 triangles per pair. Source: C line, Understand the denominators of unit fractions, slide 8.
- Counters: 10 per pair to jump along a 0 to 1 line (reused). Source: Guide Support of Fractions on a number line.
Printouts:
- Paper strips of one length (A4 cut lengthwise in 4): about 5 per student per lesson (consumable, about 20 A4 sheets a lesson). Source: C lines, Fractions on a number line, slides 7 to 12; Guide Support of Compare and order unit fractions.
- Paper circles and squares to fold: 3 per student in the first two lessons. Source: C lines, Understand the denominators, slides 7 and 9.
- Fraction strip set (1, halves to tenths), laminated: 1 per pair, reused all of Fractions A and B. Source: Guide Support and Guide You Do ("Fraction strips on the tables").
- 0 to 1 number line strip: 1 per pair; a big floor line (tape) once. Source: Guide Support of Fractions on a number line.

#### Fractions B (WRM Summer Block 1, 6 lessons, unit inferred)
- Fraction strip set (reused). Source: Guide Support of Add fractions, Subtract fractions.
- Counters: 20 per pair, two-color for non-unit fractions; plates: 5 per pair (reused). Source: C lines, Unit fractions of a set of objects, slides 7 to 13 (largest CVA whole: 15); Guide Support.
- Base 10 rods and cubes (reused): 8 rods, 6 cubes per pair. Source: C lines, Unit fractions of a set, slides 9 and 21.
- Paper bar strips and colored pencils. Source: Guide Support.

#### G2.MD.3 Money (5 lessons)
Reused objects:
- Play money, plain designs (the guide says "no real designs"): per pair QR 1 x 10, QR 5 x 2, QR 10 x 2 notes; 50 dh x 6, 25 dh x 6, 10 dh x 10, 5 dh x 6, 1 dh x 10 coins. Source: Guide Support of all 5 lessons; denominations counted across the 5 lessons' slides (QR 1 to QR 10; 50, 25, 10, 5, 1 dh).
- 100 dh bead string: 1 per group (optional). Source: Guide Support of Find change.
Printouts:
- Part-whole mat, H T O mat, hundred square, 0 to 100 number line (all reused). Source: Guide Support of Add money, Convert.
- A 2-part sorting mat (riyals | dirhams): 1 per pair. Source: Guide Support of the first money lesson.

#### G2.MD.4 Time (7 lessons; plus 5 WRM Summer Block 3 steps, unit inferred)
Reused objects:
- Geared clock with 60 minute marks and 5s round the outside: 1 per pair (8), plus a teacher clock. Source: C lines, Tell the time to 5 minutes, slides 7 to 10; Guide Support of Tell the time to the minute.
- Stopwatch or timer: 1. Calendar: 1 per group. Source: Guide Support of Minutes and seconds, Years, months and days.
Printouts:
- Clock face with Roman numerals and a Roman / number table: 1 per pair. Source: Guide Support of Roman numerals to 12.
- Blank time line strips with the o'clock marked, a 60-minute strip in 5s: 1 per pair. Source: Guide Support of Hours and minutes (both lessons).
- Day time line (a.m. and p.m. in 2 colors), event cards, months chart, unit ladder cards: 1 set per pair. Source: Guide Support of Use a.m. and p.m., Units of time, Years, months and days.

#### G2.G.2 Shape (7 lessons; plus 3 WRM Summer Block 4 steps, unit inferred)
Reused objects:
- Plastic 3D solids (cube, rectangular prism, pyramid, cone, cylinder, sphere): 1 set per group of 4; a cereal box per group; stickers. Source: C lines, Recognize and describe 3D shapes, slides 7 to 11.
- Straws (20 per pair) and modeling clay; interlocking cubes (20 per pair). Source: Guide Support of Make 3D shapes.
- Geoboard and bands: 1 per pair. Source: Guide Support of Recognize and describe 2D shapes, Draw polygons.
- 2 rulers or geostrips joined with a pin: 1 per pair. Source: Guide Support of Compare angles, Parallel and perpendicular.
- String with a weight: 1. Source: Guide Support of Horizontal and vertical.
Printouts:
- Paper circles to fold into right-angle checkers: 1 per student (made in Right angles, slide 7, kept for Compare angles and Parallel and perpendicular).
- Shape cards (regular and irregular, card rectangle and house shape): 1 set per pair. Source: C lines, Right angles, slides 9 and 11; Guide Support.
- Dot paper and squared paper. N, E, S, W wall cards. Source: Guide Support of Draw polygons, Turns and angles.

#### G2.MD.5 Statistics (6 lessons)
- Linking cubes (reused): 20 per pair for towers (1 cube = 1). Source: C lines, Interpret bar charts, slides 7 and 8.
- Rulers (reused) to read across from the bar. Source: Guide Support and You Do of Interpret bar charts.
- Number tracks in 2s, 5s and 10s: 1 set per pair. Source: Guide Support of Interpret and Draw pictograms.
- Grid paper; a printed pictogram frame; highlighters. Source: Guide Support of Draw bar charts, Draw pictograms, Two-way tables.

#### G2.OA.4 Operations and Algebra (2 lessons)
- Base 10 rods and cubes (reused): 10 rods, 20 cubes per pair for "cube trains" to 99. Source: C lines, Solve one-step word problems using bar models, slides 7 to 9 ("rods and cubes").
- Blank bar strips mat (reused); coins (reused). Source: Guide Support of both lessons.

---

### 2. Per strand: prepare once

| Strand (G2 units) | Prepare once (per pair unless noted) | Reused in |
|---|---|---|
| Counting and Place Value (Place Value) | Place value counters 10/20/20; base 10 group kit (6 flats, 12 rods, 20 cubes per group of 4); H T O mat; part-whole mat; 0 to 1,000 line strip | Addition and Subtraction, MD B, Money |
| Addition and Subtraction | Base 10 rods 10, cubes 20; 2 ten frames; write-on number line; bar model strip mat; hundred square | Length, Money, Ops and Algebra, Statistics |
| Multiplication and Division (A, B) | Counters 30; plates 8; cups 4; linking cubes 30; multiplication chart; number tracks 2s, 3s, 4s, 5s, 8s, 10s | Fractions B, Statistics |
| Fractions, Decimals and Percentages (Fractions A, B) | Fraction strip set; 0 to 1 line strip; pattern blocks (1 hexagon, 6 triangles); paper strips (consumable) | Length (fraction of a meter, unsure) |
| Measurement (Length, Mass and Capacity, Money, Time) | Rulers (1 per student), object tray, meter stick per group; play money set; geared clock; demo station for scales and jugs | Geometry (rulers), Statistics (rulers) |
| Geometry (Shape) | 3D solids per group; geoboard; shape cards; paper right-angle checker per student; joined rulers or geostrips | none |
| Statistics and Data (Statistics) | Nothing new beyond cubes, rulers and number tracks; grid paper | none |
| Operations and Algebra | Nothing new: base 10 and bar strip mat | none |

**One G2 "math tray" per pair** would hold almost everything: place value counters, base 10 rods and cubes, 30 counters, 30 linking cubes, 2 ten frames, 8 plates, a geared clock, a ruler, play money, and a folder of laminated mats (H T O, part-whole, bar strip, number lines, multiplication chart, fraction strips, number tracks). Base 10 flats, 3D solids, scales and jugs stay at a group or teacher station.

---

### 3. Five sample lessons

#### Represent numbers to 1,000 (lessons/g2-represent-numbers-to-1000/)
| Item | Amount (estimate) | Source |
|---|---|---|
| Base 10 flats, rods, cubes | 6 flats, 12 rods, 20 cubes per group of 4; teacher demo set | Slides 7 (548), 12 (327), 21 (573), 22 ("12 rods"); Guide Support "Base 10 and a Hundreds, Tens, Ones chart on the tables" |
| Place value counters (100, 10, 1) | 6 / 12 / 10 per pair | New (pairs build with counters, J1) |
| Cloth or card to cover pieces | 1 per pair | C lines, slides 12 and 21 ("Cover some pieces with a cloth") |
| H T O place value chart mat | 1 per pair | Guide Support; tool pvchart |
| Part-whole mat | 1 per pair | Slides 13 and 19; tool partwhole |
| Site tools | pvchart, flat, rod, cube, partwhole | `LESSON.tools` |

#### Add two numbers (across a 10) (lessons/g2-add-two-numbers-across-a-10/)
| Item | Amount (estimate) | Source |
|---|---|---|
| Place value counters | 6 hundreds, 14 tens, 18 ones per pair | C lines, slides 7 to 11 (138 + 124, 243 + 108, 256 + 128, 225 + 147, 456 + 134) |
| Base 10 rods and cubes | 10 rods, 20 cubes per pair (Tier 2-3 students) | Tier 2-3 lines, slide 7 ("swap 10 real cubes for a rod") and slide 13 ("Base 10 on the desk"); Guide You Do "Keep base 10 and a chart on the tables" |
| Ten frames | 2 per pair (You Do 2) | C line, slide 14 |
| H T O place value chart mat | 1 per pair | Guide Support; tools pvchart, column |
| Grid paper | 1 sheet per student | Guide You Do |
| Not needed | Scale and 526 g / 239 g bags | C line, slide 18: drop (J1) |

#### Multiplication: equal groups (lessons/g2-multiplication-equal-groups/)
| Item | Amount (estimate) | Source |
|---|---|---|
| Counters | 24 per pair | C lines, slides 7 (3 x 5), 8 (5 x 4), 11 (12), 23 (5 rows of 3, then 1 more in each row: 20) |
| Paper plates | 5 per pair | C lines, slides 7, 8, 16 ("5 empty plates") |
| Cups | 4 per pair | C lines, slides 10, 15, 21 |
| Play 5 dh coins | 6 per pair | C line, slide 15 |
| Word cards (4 groups of 5 ...) | 1 set per pair | C line, slide 10 ("Hold up each card"); print from the slide |
| Site tools | equalgroups, counters, array, coins | `LESSON.tools` |

#### Unit fractions of a set of objects (lessons/g2-unit-fractions-of-a-set-of-objects/)
| Item | Amount (estimate) | Source |
|---|---|---|
| Counters | 20 per pair (wholes to 20; 30 and 60 are visual only) | C lines, slides 7 (12), 10 (15), 18 (20); slides 15 and 22 tagged VA (J1) |
| Paper plates | 5 per pair | C lines, slides 7, 10, 13 (5 plates) |
| Base 10 rods and cubes | 8 rods, 6 cubes per pair | C lines, slides 9 (84) and 21 (36) |
| Paper bar strips | 4 per pair | Guide Support; Tier 2-3 line slide 7 ("Deal 12 real counters into a paper bar") |
| Multiplication chart | 1 per pair | Guide Support "a multiplication chart (read down the columns)" |
| Site tools | counters, equalgroups, barmodel, fractionbar, pv10 | `LESSON.tools` |

#### Measure in centimeters and millimeters (lessons/g2-measure-in-centimetres-and-millimetres/)
| Item | Amount (estimate) | Source |
|---|---|---|
| 30 cm ruler with mm | 1 per student | Guide Support "Real cm/mm rulers"; "Do not miss" (slide pictures are not true size) |
| Object tray: eraser, crayon, straw (95 mm), pencil, ribbon, glue stick, stick | 1 tray per pair | C lines, slides 7, 8, 9, 10, 11, 16, 18 |
| Meter stick | 1 (teacher) | C line, slide 9 ("Compare with a meter stick") |
| Big 1 cm card with 10 mm spaces | 1 for the board | Guide Support |
| Sticky dots | 1 sheet | Tier 2-3 line, slide 22 |
| Site tools | ruler, numberline, unitmeasure | `LESSON.tools` |

---

### 4. Where the list should show (short)

| Place | Pros | Cons |
|---|---|---|
| Materials button on the Today lesson card | Seen while planning, before the lesson | One more button on a busy card |
| Pop-up at the start of the lesson | Cannot be missed | Too late to fetch a scale or jugs; teachers will close it |
| Print pack (first page) | Goes to the instructional assistant who sets up | Not seen by teachers who do not print |
| Unit page (unit and strand lists) | Prepare once for a whole unit | Needs a unit page that teachers open |

My view: unit list on the unit page and in the print pack (the instructional assistant prepares trays once), the lesson list behind a Materials button on the Today card, and no automatic pop-up.

### Open questions for Tim

1. Does Awsaj have place value counters and enough base 10 flats for G2, or should we print card counters? (unsure)
2. Is a per-pair "math tray" realistic in G2 rooms, with the instructional assistant refilling it per unit?
3. Mass and Capacity: one demo station for the class, or a scale and jug per group of 4?
4. Should the lesson list show only what the concrete step needs, or also Tier 2-3 extras (ten frames, sticky dots)?
5. Play money: print plain QR notes and dirham coins in-house, or buy a set?

### Method

- Read every G2 lesson's Guide Sheet "Support" line, "Key model" and "You Do" lines (149 of 149 have a Support line), all Concrete and Tier 2-3 lines on main slides (2,838 slides), `LESSON.tools`, and the money denominations on all 5 Money lessons (script).
- Hand-read the five sample lessons slide by slide, plus the 19 other lessons read for J1.
- Amounts are my estimates from the biggest number built on the CVA problems (J1 rule), for 8 pairs. Papers (warm-up, exit, homework) name no manipulatives in their teacher notes; they are printouts only.
- Unsure: school stock; whether "fraction of a meter" (Fractions and scales) needs a meter stick per group.

---

## Part 5. Grade 3

### Assumptions and how to read the sources

- Class of 12 to 16 students working in pairs (up to 8 pairs), with an instructional assistant running one small group. "Class total" = 8 pairs + 1 teacher set. **All amounts are estimates**, sized to the largest problem in the unit that gets a concrete step (Job 1 file, /tmp/w/out/j1-G3.md).
- Reused objects first, then printouts. A printout marked "laminate" is made once and kept for the year.
- Source codes. A lesson name means its page lessons/g3-<slug>/index.html.
  - **S**: slide (lesson, slide number).
  - **G**: the lesson's guide note in window.LESSON.guide inside index.html: the "Sheet" note's Support line, the "You Do" note's Independent work line, or a problem's Tier 2-3 access line.
  - **P**: paper, lessons/papers/<slug>/exit.json (item teacher.tier2).
  - **T**: site tool named in window.LESSON.tools, drawn by lessons/player/tools.js (pvchart, pv1, pv10, pv100, base10, array, coins, clock, fractionbar, decimalgrid, geoboard, ruler, scale, jug, grid, coordgrid and others).
  - **N**: added by the new concrete step (not asked for today).
- I found no printable mats or strip sets in the repo (searched file names; unsure). Every printout below needs making once.

### Per unit

#### Place Value (G3.NBT.1 + Autumn Block 1, 17 lessons)
| Item | Amount | Source |
|---|---|---|
| Place value counters 1, 10, 100, 1,000 | Per pair: 20 ones, 20 tens, 20 hundreds, 10 thousands. Class: about 180, 180, 180, 90 | G Represent numbers to 1,000 Support: "Base 10, place value counters and an H \| T \| O chart on the tables."; S Represent numbers to 1,000, slide 13 (counters 100, 10, 1); T pv1, pv10, pv100 |
| Base 10 | Per pair: 10 flats, 20 rods, 20 cubes. Class: 1 thousand cube | S Represent numbers to 1,000, slide 8 (flats, rods, cubes); G Thousands You Do: "Keep a thousand cube ... on show." |
| Mini whiteboards and pens | 1 per student | G Partition numbers to 10,000 Support |
| Counting stick or tape for one floor line | 1 per class | G Round to the nearest 100 Support: "A 0 to 1,000 counting stick" |
| Printout: Th H T O mat (laminate) | 1 per pair | G Represent numbers to 10,000 Support: "a Th \| H \| T \| O chart"; T pvchart |
| Printout: number line strips 0-1,000 (100s) and 0-10,000 (1,000s) | 1 of each per pair | G Number line to 1,000 You Do; G Round to the nearest 1,000 You Do: "Number lines 0 to 10,000 ... on the tables." |
| Printout: digit cards 0-9 | 1 set per pair | G Order numbers to 10,000 Support: "number cards" |
| Printout: hundred square; I V X L C card | 1 each per pair | G Round to the nearest 10 Support; G Roman numerals Support |

#### Addition and Subtraction (G3.NBT.2 + Autumn Block 2, 11 lessons)
| Item | Amount | Source |
|---|---|---|
| Place value counters 1, 10, 100 (from Place Value) | Per pair: 20, 20, 10 | S Add two 3-digit numbers - one exchange, slide 7: "Use the counters."; G Support: "Place value counters and an H T O chart." |
| Base 10 (from Place Value) | Per pair: 9 flats, 20 rods, 20 cubes | G Solve addition and subtraction word problems ... bar models, You Do: "Base 10 blocks and a place value chart on the tables." |
| Linking cubes | 20 per pair | G Efficient subtraction Support: "Blank number lines, cubes and squared paper." |
| Printout: H T O mat (back of the Th H T O mat) | 1 per pair | P lessons/papers/g3-add-two-4-digit-numbers-one-exchange/exit.json item 1: "Chart on the desk" |
| Printout: 1 cm grid paper | 1 sheet per student per lesson | G Add two 3-digit numbers - one exchange, You Do: "... have grid paper" |
| Printout: bar model strips (laminate), blank number lines | 1 each per pair | G Checking strategies Support: "Bar model cards"; T barmodel, numberline |

#### Area (G3.MD.1, 4 lessons; plus the 3 area lessons filed under Length and Perimeter)
| Item | Amount | Source |
|---|---|---|
| Square tiles | 30 per pair (largest built: 4 × 7 = 28). Class: about 250 | G What is area? You Do: "Squared paper and square tiles on every desk."; G Area as multiplication Support |
| Colored pencils, sticky notes, scissors | Per student | G Count squares Support; G Distributive and additive area You Do |
| Printout: 1 cm squared paper | 2 sheets per student per lesson | G What is area? Support; T grid |
| Printout: multiplication chart 1-12 (laminate) | 1 per student (shared with M&D) | G Area as multiplication Support |

#### Multiplication and Division A (G3.OA.1, 11 lessons)
| Item | Amount | Source |
|---|---|---|
| Counters | 40 per pair | G Multiply and divide by 6 Support: "Counters, plates, a multiplication chart, arrays on grid paper." |
| Paper plates or cups | 8 per pair | Same line; S Multiply and divide by 6, slide 9 (share 24 into 6 groups) |
| Linking cubes | 30 per pair | G Multiples of 3 Support: "cube towers of 3"; G Multiply three numbers Support |
| Egg boxes (optional) | 2 per pair | G 12 times-table and division facts Support |
| Printout: ten frames | 4 per pair | S Multiply and divide by 9, slide 7 ("Each ten frame has 9"); G Support |
| Printout: multiplication chart 1-12 | 1 per student | G 7 times-table and division facts You Do: "Multiplication charts on the tables." |
| Printout: number tracks in 3s, 6s, 7s, 9s, 11s; hundred square | 1 set per pair | G Support lines of 6, 7, 9, 11 times-table lessons |

#### Multiplication and Division B (G3.OA.2 + Spring Block 1, 17 lessons)
| Item | Amount | Source |
|---|---|---|
| Place value counters 1, 10, 100 | Per pair: 25 ones, 20 tens, 10 hundreds | S Multiply a 3-digit number by a 1-digit number, slide 7: "Work out 243 × 4 with place value counters." (12 ones, 16 tens); S Divide a 2-digit number by a 1-digit number (1), slide 9 (51 ÷ 3 gives 21 ones) |
| Base 10 rods and cubes | Per pair: 20 rods, 20 cubes; 10 flats | S Informal written methods for multiplication, slide 7: "Find 24 × 3 with base 10."; G Divide by 10 Support |
| Counters, plates, cubes in 2 colors | 40 counters, 8 plates, 20 cubes per pair | G Divide a number by 1 and itself Support; G Correspondence problems Support: "Cubes in two colors" |
| Play QR 100 notes | 10 per pair | G Multiply by 100 Support: "plain QR 100 notes" |
| Printout: T O sharing mat with 6 rows (laminate) | 1 per pair | N (slides 7 to 22 of Divide ... (1) share into 2 to 6 rows); G Support: "a Tens \| Ones chart" |
| Printout: part-whole mat (laminate) | 1 per pair | G Divide a 3-digit number by a 1-digit number Support; T partwhole |
| Printout: H T O mat, multiplication chart, grid paper | From earlier units | G Multiply a 2-digit number by a 1-digit number Support |

#### Operations and Algebra (G3.OA.4, 4 lessons)
| Item | Amount | Source |
|---|---|---|
| Counters | 40 per pair | G Properties of multiplication Support; S slide 7 (turn a 4 × 6 array) |
| Linking cubes | 30 per pair | G Patterns on the multiplication table Support |
| Play QR 1 notes | 10 per pair | G Two-step word problems Support |
| Printout: number line 0-50; multiplication chart | 1 per pair; 1 per student | G Find the rule in an input-output table Support; G Two-step word problems Support |
| Printout: In / Out table mat (laminate) | 1 per pair | N (the existing concrete card for Find the rule ..., slide 7, puts counters in an In box and an Out box) |

#### Length and Perimeter (G3.MD.2 + Spring Block 2, 15 lessons; includes mass, inches and line plots)
| Item | Amount | Source |
|---|---|---|
| Ruler with cm and inch (half and quarter marks) | 1 per student | G Perimeter of a rectangle Support; G Measure to the half and quarter inch You Do: "Real inch rulers and pencils on the tables." |
| Meter stick | 1 per class | G Measure in kilometers and meters Support |
| Kitchen scale, measuring jug, 1 kg bag, 1 L bottle, paper clips | 1 class set (1 per group of 4 if the school has them) | G Measure and estimate mass ... You Do: "A scale, a jug and a 1 L bottle at the front."; T scale, jug |
| String and straws (equal lengths) | 1 m string and 12 straws per pair | G Perimeter on a grid Support: "string"; G Perimeter of regular polygons Support: "Straws of equal length" |
| Crayons and pencils to measure | 6 per pair | G Build a line plot from inch measurements Support |
| Square tiles (from Area) | 30 per pair | G Area as multiplication Support |
| Printout: card rectangles and shape cards | 4 per pair | G Perimeter of a rectangle Support: "rectangles cut from card to trace around" |
| Printout: 1 cm grid paper; 1 inch paper strip; 1 km bar in 4 parts | Per student | G Perimeter on a grid; G Measure to the half and quarter inch; G Equivalent lengths Support |

#### Fractions (G3.NF.1 + Spring Block 3, 18 lessons)
| Item | Amount | Source |
|---|---|---|
| Fraction strip pieces, cut from card (laminate) | Per pair: 3 wholes each of halves, thirds, quarters, fifths, sixths, eighths, tenths, twelfths; 2 wholes each of sevenths, ninths, elevenths | G Understand the whole You Do: "Fraction strips on the tables."; P lessons/papers/g3-add-two-or-more-fractions/exit.json: "Fraction strips on the table"; N for 7, 9, 11 (folding is not practical) |
| Paper circles; pattern blocks (hexagon, rhombus) | 4 circles per student; 1 small tub per pair | G Understand the whole Support; Tier 2-3 line, slide 10: "Use pattern blocks for C" |
| Printout: fraction wall | 1 per student | G Equivalent fraction families Support: "a fraction wall" |
| Printout: plain paper strips 20 cm long, to fold | 10 per pair per lesson | G Fractions on a number line Support: "Paper strips to fold" |
| Printout: number lines 0-1, 0-2, 0-3 (same length) | 1 each per pair | G Understand improper fractions Support: "a 0 to 3 number line"; G Equivalent fractions on a number line Support: "printed lines of the same length" |
| Printout: part-whole mat (from M&D B) | 1 per pair | G Partition a mixed number Support |

#### Decimals (Spring Block 4 + Summer Block 1, 18 lessons, no pathway unit)
| Item | Amount | Source |
|---|---|---|
| Place value counters 1, 0.1, 0.01 | Per pair: 10, 20, 20 | G Hundredths on a place value chart Support: "Decimal counters (1, 0.1, 0.01)"; G Tenths on a place value chart Support |
| Play dirham coins (25 dh as 0.25) | 10 per pair | G Halves and quarters as decimals Support; G Divide a 1- or 2-digit number by 100 Support |
| 100-bead rack (optional, unsure if the school has them) | 1 per class | G Hundredths as fractions Support |
| Printout: O . t h mat (back of the Th H T O mat) | 1 per pair | G Partition decimals Support; T pvchart |
| Printout: hundred squares (10 × 10) | 1 laminated per pair + 4 paper per pair per lesson | G Hundredths as decimals Support; T decimalgrid |
| Printout: ten frames, 10-part bars, number lines 0-1 and 0-2 in tenths | 1 each per pair | G Tenths as fractions Support; G Order decimals Support |

#### Money (G3.MD.3, 7 lessons)
| Item | Amount | Source |
|---|---|---|
| Play QR notes | Per pair: 1 × QR 10, 2 × QR 5, 10 × QR 1 | G Calculate with money Support: "Plain QR notes and coins"; S Calculate with money, slide 12 (pays QR 10) |
| Play dirham coins | Per pair: 6 × 50 dh, 6 × 25 dh, 10 × 10 dh, 6 × 5 dh, 10 × 1 dh | S Calculate with money, slide 7 (19 dh + 54 dh); G You Do: "Keep notes, coins and number lines on the tables." |
| Price tags | 10 per pair | G Estimate with money Support |
| Printout: riyals and dirhams mat (QR 10, QR 1, 10 dh, 1 dh) | 1 per pair | G Compare amounts of money Support |
| Printout: part-whole mat, blank number lines, bar strips, hundred square | From earlier units | G Calculate with money Support; G Solve problems with money Support |

#### Time (G3.MD.4, 5 lessons)
| Item | Amount | Source |
|---|---|---|
| Geared clocks | 1 per pair + 1 teacher clock | G Convert between analogue and digital times You Do: "Geared clocks on desks." |
| Timer; real calendar | 1 each per class | G Hours, minutes and seconds Support; G Years, months, weeks and days Support |
| Printout: day line strip (12-hour above, 24-hour below) | 1 per pair | G Convert to the 24 hour clock Support |
| Printout: digital display cards (4 boxes), week strips, months chart, conversion strip | 1 set per pair | G Support lines of the 24 hour clock, Years ... and Hours ... lessons |

#### Shape (G3.G.1 + Summer Block 4, 8 lessons)
| Item | Amount | Source |
|---|---|---|
| Right angle checker (folded paper circle, kept) | 1 per student | G Identify angles You Do: "Each student has a right angle checker." |
| Angle maker (2 card strips + paper fastener); arrow card on a fastener | 1 each per student | G Identify angles Support; G Understand angles as turns Support |
| Straws in 2 lengths | 12 per pair | G Triangles Support |
| Geoboard and bands (or dot paper) | 1 per pair | G Quadrilaterals Support; T geoboard |
| Small mirrors | 1 per pair | G Lines of symmetry You Do: "Paper shapes and mirrors on desks." |
| Printout: shape cards, dot paper, grid paper, tracing paper | 1 set per pair; 2 sheets each per student | G Polygons Support; G Complete a symmetric figure Support |

#### Statistics (G3.MD.5 + Summer Block 5, 4 lessons)
| Item | Amount | Source |
|---|---|---|
| Counters for the key | 20 per pair | G Interpret charts Support: "counters for the key"; S Interpret charts, slide 7 (key 1 circle = 4) |
| Rulers | 1 per student | G Interpret line graphs Support |
| Printout: squared paper, bar model template, paper circles for keys | Per student | G Comparison, sum and difference Support; paper circles from the existing concrete card, Interpret charts slide 7 |

#### Position and direction (Summer Block 6, 5 lessons; strand inferred: Geometry)
| Item | Amount | Source |
|---|---|---|
| Counters; red and green pens | 2 counters per pair; 1 of each pen per student | G Translate on a grid Support |
| Printout: coordinate grid mat 0-8 with colored axes (laminate) | 1 per pair | G Describe position using coordinates Support: "Grids with colored axes"; T coordgrid |
| Printout: arrow cards (left, right, up, down); tracing paper | 1 set per pair | G Describe translation on a grid Support; G Translate on a grid You Do |

### Per strand: prepare once

- **Counting and Place Value**: place value counters (1, 10, 100, 1,000) and base 10 per pair; one double-sided mat per pair (Th H T O / O . t h); number line strips 0-1,000 and 0-10,000; digit cards; hundred square; mini whiteboards.
- **Addition and Subtraction**: nothing new to buy; add grid paper, bar model strips, blank number lines and 20 linking cubes per pair.
- **Multiplication and Division**: 40 counters, 30 linking cubes, 8 plates or cups and 4 ten frames per pair; a multiplication chart per student; T O sharing mat and part-whole mat per pair; number tracks; QR 100 notes.
- **Fractions, Decimals and Percentages**: card fraction strip set per pair and fraction wall per student; decimal counters (0.1, 0.01) per pair; hundred squares; paper strips and circles; number lines in fractions and tenths; pattern blocks.
- **Measurement**: square tiles (30 per pair); rulers (cm and inch) per student; meter stick, scale, jug, 1 kg bag, 1 L bottle per class; string and straws; play QR notes and dirham coins per pair; geared clocks per pair; timer and calendar; day line strip; riyals and dirhams mat.
- **Geometry**: right angle checkers and angle makers per student; straws, geoboards, mirrors per pair; coordinate grid mat; shape cards; dot, grid and tracing paper.
- **Statistics and Data**: counters and rulers (already in the kit); squared paper and bar templates.
- **Operations and Algebra**: counters, cubes and multiplication chart (already in the kit); number line 0-50; In / Out table mat.

The whole G3 year needs only about 25 kinds of object. Place value counters, counters, cubes, the mat and the multiplication chart cover more than half of the lessons.

### Five sample lessons

#### 1. Add two 3-digit numbers - one exchange (lessons/g3-add-two-4-digit-numbers-one-exchange)
| Item | Amount | Source |
|---|---|---|
| Place value counters 1, 10, 100 | Per pair: 20 ones, 20 tens, 10 hundreds (427 + 355 needs 12 ones) | S slide 7 "Use the counters."; G Support "Place value counters and an H T O chart."; T pv1, pv10, pvchart |
| H T O mat | 1 per pair | G You Do "Counters and an H T O chart on the tables."; P exit.json item 1 "Chart on the desk" |
| Grid paper | 1 sheet per student | G You Do "... the stickers problem have grid paper" |
| Mini whiteboard (for the Draw step) | 1 per student | N |

#### 2. Divide a 2-digit number by a 1-digit number (1) (lessons/g3-divide-a-2-digit-number-by-a-1-digit-number-1)
| Item | Amount | Source |
|---|---|---|
| Place value counters 10 and 1 | Per pair: 10 tens, 25 ones (51 ÷ 3 needs 21 ones after the exchange) | S slides 7 to 9 ("Share the tens. Then share the ones."); G Support "Place value counters, a Tens \| Ones chart and a multiplication chart."; P exit.json "Counters allowed" |
| T O sharing mat with 6 rows | 1 per pair | N (slide 22 shares 84 among 6 friends); T pvchart |
| Part-whole mat | 1 per pair | S slides 12 to 17 (partition, then divide); T partwhole |
| Multiplication chart | 1 per student | G You Do "multiplication chart on show" |

#### 3. Area as multiplication (lessons/g3-area-as-multiplication)
| Item | Amount | Source |
|---|---|---|
| Square tiles | 25 per pair (largest built: 4 × 6 = 24, slide 8; 5 × 7 and 9 × 6 stay visual) | G Support "Square tiles, grid paper, a multiplication chart."; S slides 7, 10, 14 |
| Grid paper | 1 sheet per student | G Support; P exit.json item 2 "let them sketch a rectangle on grid paper" |
| Multiplication chart | 1 per student | G You Do |
| cm ruler | 1 per student (optional) | T ruler; S slide 8 (6 cm by 4 cm) |

#### 4. Add two or more fractions (lessons/g3-add-two-or-more-fractions)
| Item | Amount | Source |
|---|---|---|
| Card fraction strip pieces | Per pair: 2 wholes each of fifths, sevenths, eighths, ninths, elevenths (14/11 needs 2 wholes) | G You Do "Keep fraction strips on the tables."; P exit.json "Fraction strips on the table"; S slides 7 to 23; N for 7, 9, 11 |
| Colored pencils, 2 colors | Per student | G Support "Fraction strips and colored pencils for shading." |
| Number line 0-2 in ninths | 1 per pair | S slide 12 (count on 8 ninths from 4/9); T numberline |

#### 5. Calculate with money (lessons/g3-calculate-with-money-us-dollars-cents)
| Item | Amount | Source |
|---|---|---|
| Play QR notes | Per pair: 1 × QR 10, 1 × QR 5, 8 × QR 1 | S slide 12 (pays QR 10); G Support "Plain QR notes and coins ..." |
| Play dirham coins | Per pair: 4 × 50 dh, 4 × 25 dh, 6 × 10 dh, 4 × 5 dh, 10 × 1 dh | S slide 7 (QR 3 and 19 dh + QR 1 and 54 dh); P exit.json "Notes and coins on the table."; T coins |
| Riyals and dirhams mat | 1 per pair | N (from G Compare amounts of money Support) |
| Part-whole mat, blank number lines, H T O column frame | 1 each per pair | G Support; S slide 9 (count up on a line), slide 11 (add in columns) |

### Open questions for Tim

1. Does Awsaj have class sets of place value counters (including 0.1 and 0.01) and square tiles, or should we print them on card?
2. Is a pair the right unit for amounts in G3, or do your classes work in groups of 3 or 4 with the instructional assistant?
3. Should play money include 1 dh and 5 dh coins? The slides use them (19 dh, 54 dh), but they are rare in real life (unsure).
4. One double-sided mat (Th H T O / O . t h) for the whole year, or separate mats per unit?
5. Should the printout pack (mats, strips, number lines, day line, coordinate mat) be one G3 PDF printed in August, or printed per unit?

### Method

- Script scan of all 144 G3 lessons: window.LESSON.tools and the guide notes (Sheet Support line, You Do line, each problem's Tier 2-3 access line) in lessons/<slug>/index.html; exit.json teacher.tier2 lines in lessons/papers/<slug>/; slide text for the largest numbers built in each unit.
- Hand-read the 5 sample lessons slide by slide, and the 53 lessons listed in the Job 1 file.
- Amounts are my estimates for 8 pairs, sized to the largest problem with a Build step. Item names follow the guide lines; where the guide names no object, the item is marked N.
- Not checked: what Awsaj owns, and whether sheet.html or extra.html hold any mats (I read the text of 4 sheet.html files and found none).
