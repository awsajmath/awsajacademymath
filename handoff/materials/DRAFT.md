# Materials lists draft, K to G3 (M9)

Read-only draft for Tim, 8 Dec 2026. Nothing on the site was changed. Built from main at commit bea2b1f64.

## The short version

- **No materials field exists on the site today.** The closest thing is a short "Support" line in each lesson's Student sheet note (in the guide's Sheet section). It averages about 13 words and has no amounts. It shows only in the Sheet view or the whole guide.
- **This draft gives, for each grade:** a list per unit (reused objects first, then printouts), a "prepare once" list per strand, and 5 sample lesson lists. Every item names its source: a slide (path and slide number), a guide line, a paper (`lessons/papers/<slug>/...`), a site tool (`lessons/player/tools*.js`), the shared cards in `lessons/cards/`, or "added by the new concrete step" (from the Job 1 report).
- **Amounts are estimates** for a class of 10 students: per student, and a class total of 11 sets (10 students plus 1 teacher demo set). Items that are really one per group or per class say so. Amounts come from the largest number each concrete step uses. (Updated 8 Dec from the first draft's 12 to 16 students in pairs.)
- **Every item is marked print or real.** Tim's rule is that a teacher may have nothing, so each real object names its closest printable stand-in. Each unit has a note on paper-cutter-friendly layout.
- **Big ideas from the four readers:** a per-pair "table kit" or "math tray" that stays out all unit (counters, ten frames, cubes, base 10, digit cards), so each lesson list shows only what is extra; one anchor material per unit; standard objects instead of toys and story objects.
- **New printouts needed:** K: +, - and = cards; number word cards; number cards 20 to 100; day and month cards; printed Qatar coins and notes. G3: a mat pack (Th H T O and O . t h mat, fraction strips, hundred square, number line strips, day line, coordinate mat). No printable mats were found in the repo (file-name search only, unsure).
- **Where the list shows (Tim decided, 8 Dec):** a Materials button on the Today lesson card (with a This week view), a Materials page on by default in the print pack, the new list replaces the old "Support" line, no pop-up at lesson start, and a Materials button for each lesson, unit and pathway rung. Part 1 keeps the original options with pros and cons for the record.

## How this draft is laid out

1. Where the list should show (placement, pros and cons).
2. Grade 1 (Tim's priority), then Kindergarten, Grade 2, Grade 3.

## Tim's decisions, 8 Dec 2026

1. **Assume a teacher has nothing:** "assume a teacher has nothing and then build a concrete library; teachers can then print what they need; have the library organized by grade, unit, lesson, intervention pathway. Also have printouts per lesson and unit/rung prepared to print at once. Or just the option to print 1 thing."
2. **Paper cutter:** "please make it easy to cut most things so we can use a paper cutter. We don't want to be cutting around images very much." So: cards, strips and counters in straight rows and columns (counters drawn as circles inside square cells), cut lines on every sheet. Each unit below flags printouts that would need cutting around a shape (clock faces, circles to fold, pattern blocks, 3D nets, plates and rings) with a square-cell version suggested.
3. **Class size and amounts:** 10 students per class. Per student, so the class total is 10 student sets plus 1 teacher demo set. Pairs can still share when a lesson wants it.
4. **Where it shows:** a Materials button on the Today lesson card, a Materials page on by default in the print pack for instructional assistants, the new list replaces the old "Support" line, no lesson-start pop-up. Tim added: "there can be a materials button for lesson, unit, and pathway rung."

## The printable concrete library (proposed shape, not built)

- **Organized by** grade, unit, lesson and intervention pathway rung, from one item list so each place stays in step.
- **Print options:** one item alone; a lesson pack; a unit or rung pack, all ready to print at once.
- **Layout rules:** A4, straight rows and columns, cut lines, no cutting around pictures; two-color counters printed as two one-color sheets; a 30 cm ruler does not fit on A4, so print 25 cm; laminate items reused all unit (unsure: laminate or reprint is still open).
- **Real objects** stay only where printing cannot work (a balance scale, jugs and water or rice, a meter stick). Each names a printable stand-in.

## Still open for Tim (Job 2)

1. **Real objects:** buy the short list of real-only items (balance scales, jugs, meter sticks), or use only printed stand-ins?
2. **Laminate or reprint** the items reused across a unit?
3. **Table kit:** OK to treat the basic printed kit (counters, ten frame, base 10 cards, digit cards) as always on the table, so lesson lists show only extras?
4. **Real-only items:** 1 per group of 3 or 4, or 1 teacher demo only?

The grade parts below have their own short question lists; answered ones were removed on 8 Dec.


---

## Part 1. Where the Materials list should show

> **Decided by Tim, 8 Dec:** Materials button on the Today lesson card (with This week), Materials page on by default in the print pack, the new list replaces the old "Support" line, no lesson-start pop-up, and a Materials button for each lesson, unit and pathway rung. The options below are kept for the record.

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
- Class of 10 students (decision 9). **Amounts are per student**; "class" = 10 student sets + 1 teacher demo set = **11 sets**. Pairs can still share. "Per group" = 3 or 4 students: 3 groups + 1 demo = **4**. Per student amounts are the biggest build one student makes in the unit.
- **Type** (decision 8, "assume a teacher has nothing"): **[Print]** = from the printable concrete library (card counters, cube squares, ten frames, base 10 cards, tracks and lines, coin and note cards, paper clocks, fraction strips, mats, word cards). **[Real]** = only where printing cannot work; the closest print stand-in follows "print:".
- **Paper cutter:** default layout is square or rectangle cells on a no-gap grid (cut rows, then columns). Round things (counters, coins, plates, clock faces) print as a circle inside a square cell. Each unit has a one-line note.
- Reused objects first, then printouts. Laminate printouts; one envelope per student per unit or strand.
- Sources (unchanged from v1): **Support line** = window.LESSON.guide["Sheet"] "Support" in lessons/<slug>/index.html. **Panel, slide n** = the "Concrete (hands-on)" line in the Concrete/visual panel for slide n (window.LESSON.guideSlides). **Guide3, slide n** = lessons/guide3/<slug>.json. **Slide n** = the slide. **Paper** = lessons/papers/<slug>/... . **Tool** = window.LESSON.tools (lessons/player/player.js, tools.js, tools3d.js). **Cards** = lessons/<slug>/cards.html. **Added** = new concrete step in j1-G1.md.

### The G1 table kit (out every lesson, all year)
Why: every warm-up support item says "Counters, ten frames or base 10 on the table. Build it, then count." (Paper: e.g. lessons/papers/g1-add-by-making-10/warmup-support.json, item teacher.tier2.) Warm-up and Check panels on slides 2 to 5 use ten frames and counters even in Time and Shape lessons (e.g. O'clock and half past, panel slide 2: "Put 8 red counters on a ten frame").

| Item | Type | Per student | Class (11) | Source |
|---|---|---|---|---|
| Two-color counters | Print (card counters) | 20 | 220 | Panel lines in every unit; Add by making 10 Support line "2 colors of counters" |
| Ten frames | Print | 2 | 22 | Add by making 10 Support line "Ten frames (2 per student)"; tool tenframe |
| Base 10 rods | Print (base 10 cards) | 10 | 110 | Partition numbers to 100 Support line; panel lines "Build 79 with 7 ten rods and 9 one cubes" (slide 11) |
| Base 10 unit cubes | Print (unit squares) | 20 | 220 | Same as above |
| Linking cubes, 2 or more colors | Print (cube squares); real cubes optional | 25 | 275 | Panel lines in Statistics (Tables, up to 25 cubes) and word problems (towers of 15) |
| Digit cards 0 to 9 (2 sets) | Print | 1 envelope | 11 | Cards: last page of cards.html in 121 of 128 G1 lessons (same set) |
| True/False and Yes/No cards | Print | 1 set | 11 | Cards: in 76 (True/False) and 71 (Yes/No) lessons |
| Mini whiteboard and pen | Real (print: laminated blank card, unsure) | 1 | 11 | Make tally charts and Tables Support lines |

**Cutter:** all straight. Base 10 rods as 1 by 10 strips of squares and units as single squares on one grid.

### Per unit

#### Place Value (G1.NBT.1, Autumn Block 1, 16 lessons + Count on to 120)
Reused objects:
- [Print] Base 10: 10 rods + 20 units per student (table kit); 1 flat card for the teacher. Source: Support lines of Recognize tens and ones, Use a place value chart, Partition numbers to 100.
- [Real; print: base 10 rod cards] Straws and rubber bands: 30 straws + 3 bands per student (330 straws, 33 bands; pairs can share); teacher demo set of 12 bundles + 10 loose. Source: Count objects to 100 by making 10s Support line "Straws and bands"; Count on to 120 panel slide 9 "Put out 11 bundles and 4 straws".
- [Print] Ten frames and counters: table kit. Source: Numbers to 20 Support line.
- [Real; print: 20-bead strip card with a paper clip marker, unsure] 20-bead rekenrek: 1 each (11). Source: Numbers to 20 Support line; tool rekenrek.
- [Print: plate mats] Paper plates: 7 each (77) (Count in 3s, "plates of 3 counters"). Source: Count in 3s Support line.
- [Real; print: 10 strips of 10 beads, laid end to end] 100 bead string: 1 each (11). Source: added (concrete model for 10s and 1s on the number line, Estimate numbers on a number line).
Printouts (laminate, keep all unit), each 1 each (11):
- [Print] Tens | Ones place value mat. Source: Use a place value chart Support line; tool pvchart.
- [Print] Part-whole mat. Source: Partition numbers to 100 Support line; tool partwhole.
- [Print] Hundred square; 120 chart. Source: Count in 2s, 5s and 10s and Count on to 120 Support lines; tool hundred.
- [Print] 0 to 20 number track and 0 to 100 number line; plus 1 long class line on the wall. Source: Numbers to 20 and 10s on the number line Support lines.
- [Print] < and > card with an open mouth. Source: Compare objects Support line.
- [Print] Numeral and word cards 0 to 100 (1 set per student, 11; a pair can share, 6). Source: Numbers to 20 and Write numbers to 100 in words Support lines.

**Cutter:** all straight. Print the < and > "mouth" as a symbol on a square card, not a cut-out mouth shape.

#### Addition and Subtraction (G1.OA.1, Autumn Block 2, 21 lessons + Solve one-step word problems within 20 using bar models)
Reused objects:
- [Print] Ten frames: 2 each (table kit). Source: Add by making 10 Support line.
- [Print] Two-color counters: 20 each (220); add a third color sheet, 10 each (110), for Add three 1-digit numbers. Source: Add three 1-digit numbers Support line "counters in 3 colors".
- [Print] Base 10: 10 rods + 20 units per student. Source: Add two 2-digit numbers Support lines.
- [Print: cube squares] Linking cubes, 2 colors: 20 each (220). Source: Solve one-step word problems Support line "Cubes in two colors"; panel slide 8 "Make a cube tower of 15".
- [Real; print: 20-bead strip] Rekenrek: 1 each (reuse). Source: Subtract across 10 Support line.
Printouts, each 1 each (11):
- [Print] Part-whole mat. Source: Fact families and Missing number problems Support lines.
- [Print] Tens | Ones mat (same as Place Value). Source: Add two 2-digit numbers Support lines.
- [Print] 0 to 20 number line; 0 to 100 line and hundred square (same as Place Value). Source: Bonds to 10, Mixed addition and subtraction Support lines.
- [Print] Bonds to 10 strip. Source: Add across a 10 and Add to the next 10 Support lines.
- [Print] Bar model strips or bar mat. Source: Compare number sentences Support line "bar strips"; tool barmodel.

**Cutter:** all straight.

#### Shape (G1.G.1, Autumn Block 3, 12 lessons)
Reused objects:
- [Print; see flags] 2D shape tiles (circle, triangle, square, rectangle, pentagon, hexagon, about 12 per set): 1 set each (11). Source: Sort 2D shapes and Count sides on 2D shapes Support lines; tool shapes2d.
- [Real; print: solid picture cards] 3D solids (cube, cuboid, sphere, cylinder, cone, pyramid, prism): 1 set per group (4, incl. teacher). Source: Count faces, edges and vertices on 3D shapes Support lines "Real solids"; tool shapes3d.
- [Print: sorting mats] Hoops or string circles: 2 each (22). Source: Sort 2D shapes Support line.
- [Real; stand-in: a large envelope, unsure] Feely bag: 1 per class. Source: Recognize 2D and 3D shapes Support line.
- [Real; print: dot grid paper to draw on] Geoboards and bands: 1 each (11; a pair can share, 6). Source: Draw 2D shapes Support line.
- [Real; print: fold-and-check shape cards, unsure] Small mirrors: 1 each (11; a pair can share, 6). Source: Lines of symmetry on shapes Support line.
- [Real; print: pattern block cards, see flags] Pattern blocks: 1 tub per group (4). Source: Use lines of symmetry to complete shapes Support line.
- [Real; print: card counters on the corners] Sticky dots: 1 sheet per student (11, used up). Source: Count vertices on 2D and 3D shapes Support lines.
Printouts: squared paper (used up), shape cards, cut-out shapes to fold, pattern strips, 1 set each (11). Source: Support lines of Count vertices on 2D shapes, Lines of symmetry, Make patterns with 2D and 3D shapes.

**Cutter (flags):** squares, rectangles and right triangles (one diagonal cut) are straight. **Circles, pentagons, hexagons, pattern block trapezoids and rhombuses need cutting around.** Square-cell version: print them in square cards for sorting and naming. For sides, corners and symmetry the card edges mislead, so cut true shapes for the demo set only, or keep real pattern blocks (unsure).

#### Money (Spring Block 1, 11 lessons; Measurement (inferred))
Reused objects:
- [Print: coin cards, coin inside a square cell] Play dirham coins per student: 10 x 1 dh, 6 x 5 dh, 10 x 10 dh, 4 x 25 dh, 2 x 50 dh (32 cards; class 11 sets, 352 cards). Source: panel lines, e.g. Count money (dirhams) slide 9 "Put out 6 coins of 5 dh"; Find change slide 8 "10 coins of 10 dh"; Count money notes and coins "4 coins of 25 dh".
- [Print: note cards] Play riyal notes per student: 2 x QR 1, 1 x QR 5, 1 x QR 10, 1 x QR 50 (5 cards; 11 sets). Source: Find change Support line "QR 1, 5, 10 and 50 notes".
- [Print: tray mat] Sorting tray by value: 1 each (11). Source: Choose notes and coins Support line.
- [Real; print: bead strips] 100 bead string: 1 each (same as Place Value). Source: Find change Support line.
- [Print] Base 10 rods: table kit. Source: Make QR 1 Support line "base 10 tens".
Printouts, 1 set each (11): coin value cards, price tags, QR 1 = 100 dh mat, number tracks in 5s, 10s, 25s and 50s, hundred square, bar model mats, compare symbol cards. Source: Support lines of Count money (dirhams), Count money notes and coins, Calculate with money, Two-step problems, Compare amounts of money.
Note: the Support lines say "plain coins" and "play coins". Printed coin cards are now the default (decision 8); plastic coins are optional.

**Cutter:** all straight if notes are one rectangle size and price tags are square cards (not tag shapes).

#### Multiplication and Division (Spring Block 2, 14 lessons; plus The 5 times table, The 5 and 10 times tables, Use arrays)
Reused objects:
- [Print] Counters: 30 each (330); 45 for Divide by 5 (495). Source: panel lines, e.g. Make equal groups (sharing) slide 9 "Count out 20 counters. Put out 4 plates."
- [Print: plate mats or sorting mats] Paper plates or hoops: 5 each (55); teacher set of 10. Source: Recognize equal groups, Divide by 5 Support lines; Divide by 10 panel slide 8 (10 plates).
- [Print: cube squares, towers laid flat] Linking cubes for towers of 2, 5 and 10: 30 each (330). Source: The 5 times table panel slide 7 "Make 3 towers of 5 cubes".
- [Print] Ten rods: 10 each (table kit). Source: Divide by 10, The 10 times table Support lines.
- [Real; print: base 10 rod cards] Cups or jars of 10: 4 per class. Source: The 10 times table Support line.
- [Print] 5 dh and 10 dh coins: from the Money kit. Source: Divide by 5, The 5 and 10 times tables Support lines.
- [Real; print: dot cards 1 to 6] Dice: 1 each (11). Source: Make equal groups Support line.
Printouts, 1 set each (11): number lines in 2s, 5s and 10s, 10 by 10 array mat or grid paper, 2-part mats and sharing boxes, bar model strips, 1 to 30 square, a stem card. Source: Support lines of Make equal groups (grouping), Use arrays, Divide by 2, Doubling and halving, Odd and even numbers, Make equal groups. Tool: multchart, equalgroups, array.

**Cutter:** all straight.

#### Length and Height (G1.MD.2, Spring Block 3, 5 lessons)
Reused objects:
- [Print: cube squares, all one size] Same-size linking cubes: 20 each (table kit). Source: Measure length with cubes Support line "Real cubes (all the same size)".
- [Print: paper ruler strip; print at 100% and check against one real ruler, unsure] Centimeter rulers: 1 each (11). Source: Compare lengths and heights Support line.
- [Real; print: 1 m strip of joined 10 cm strips, unsure] Meter stick: 1 per group (4, incl. teacher). Source: Measure in meters Support line.
- [Real] Classroom objects to measure (pencils, crayons, glue sticks): collect from the room. Source: Measure length with cubes Support line.
Printouts and supplies: [Print] paper strips cut to length (6 per student, 66); [Real] masking tape with 0 m, 1 m, 2 m, 3 m marks on the floor and a start line on the table (1 roll per class); [Print] key word card (altogether, difference, double, half), 1 each (11). Source: Order lengths and heights, Measure in meters, Four operations with lengths and heights Support lines.

**Cutter:** all straight; rulers and length strips are long rectangles.

#### Mass, Capacity and Temperature (G1.MD.3, Spring Block 4, 9 lessons)
Printing only covers the visual step here. Real objects, by group (3 groups + teacher = 4):
- [Real, no true print stand-in (coat hanger balance, unsure)] Balance scale: 1 per group (4). Source: Compare mass, Measure in grams Support lines.
- [Real] Gram weights: 1 set per group (4); kg weights or 1 kg bags of rice: 2 per group (8). Source: Measure in grams and Measure in kilograms Support lines.
- [Real; print: dial face cards for reading only] Kitchen dial scale: 1; bathroom scale: 1. Source: same Support lines.
- [Real] Paper clips (about 1 g each): 50 per group (200). Source: Measure in grams Support line.
- [Real] Clear beakers with mL scale: 1 per group (4); measuring jug: 1 per group (4); 1 L and 2 L bottles: 1 each per group (4 each); bucket with a liter scale: 1. Source: Measure in milliliters, Measure in liters, Compare volume and capacity Support lines.
- [Real] Same-size clear glasses: 3 per group (12); cup, spoon, teaspoon: 1 each per group (4); water or rice. Source: Compare volume and capacity Support line.
- [Real; print: paper thermometer below] Real thermometer: 1 per class. Source: Temperature Support line.
Printouts, 1 each (11): paper thermometer (with a sliding red strip), number line strips in 2s, 5s, 10s to 100 (1 set), bar model mat. Source: Temperature, Measure in kilograms, Four operations with mass Support lines.

**Cutter:** all straight; the thermometer is a rectangle with a slot (unsure: the slot needs 2 small cuts by hand, or tape the strip behind).

#### Fractions (G1.G.2, Summer Block 1, 15 lessons)
Reused objects:
- [Print] Counters: 24 each (264). Source: Find three quarters panel slide 14 (24 counters); Find a half Support line.
- [Print: plate mats] Paper plates: 4 each (44). Source: Find a quarter Support line "4 paper plates".
- [Print: cube squares] Linking cubes in 2 colors: 12 each (132). Source: Recognize a third Support line "12 cubes and 3 plates".
- [Print; see flag] Fraction circles: 1 set each (11). Source: Recognize three quarters Support line; tool fractioncircles.
- [Real] Scissors: 1 each (11).
Printouts and supplies:
- [Print; see flag] Paper squares, circles, rectangles and strips to fold: about 6 per student per lesson (66, used up). Source: Equal and unequal parts, Recognize a quarter Support lines; panel lines "Fold a paper circle in half, then in half again" (Recognize a quarter, slide 7).
- [Print] Fraction strips (whole, halves, thirds, quarters, fifths): 1 set each (11). Source: added (for parts G1 students cannot fold).
- [Print] Bar mats with 2, 3 and 4 boxes: 1 set each (11). Source: Find the whole Support line.
- [Print] Fraction cards (1 half, 1 quarter, 1 third, 3 quarters): 1 set each (11). Source: Unit fractions Support line; Find a half cards.html page 3.
- [Print] 0 to 1 number line: 1 each (11). Source: Count in fractions up to a whole Support line.

**Cutter (flags):** **circles need cutting around.** Square-cell version: each quarter circle in its own square cell, halves in 2 rectangle cells (straight cuts). **Thirds of a circle cannot be cut straight**: use fraction strips. To fold, print the circle on a square sheet and fold the square (unsure).

#### Time (G1.MD.4, Summer Block 2, 7 lessons)
Reused objects:
- [Real; print: big paper clock, face on a square sheet] Geared demo clock: 1. Source: O'clock and half past Support line.
- [Print: paper clock, face in a square card, 2 strip hands; real optional] Pupil clocks: 1 each (11). Source: same; panel lines "Set a pupil clock" (slide 11).
- [Print: cube squares] Linking cubes for a 24-cube day train and towers of 5: table kit. Source: Hours in a day panel slide 16; Minutes in an hour Support line.
Printouts, 1 each (11): digital time cards and clock picture cards (1 set; the same cards repeat across Time lessons, cards.html), clock faces with 5s labels and a past / to face, 0 to 60 number line or track in 5s, day bar strip with 24 marks, picture cards of the day (1 set). Source: Support lines of Tell the time to 5 minutes, Tell time past the hour, Hours in a day; O'clock and half past cards.html pages 3 to 6.

**Cutter:** straight. Hands are strips; a brad fastener (real) joins them, or they lie loose on the face (unsure which).

#### Statistics (G1.MD.5, Summer Block 3, 7 lessons)
Reused objects:
- [Print: cube squares] Linking cubes: 25 each (table kit; Tables panel uses up to 25). Source: Block diagrams, Tables Support lines.
- [Print] Counters: 20 each (table kit). Source: Draw pictograms (1-1) Support line.
- [Print] Shape tiles to sort: from the Shape kit. Source: Make tally charts Support line.
Printouts, 1 each (11) unless marked: tally chart, table and pictogram frames with the key written (1 each per lesson), a big printed pictogram (1 per class), grid paper, number tracks in 2s, 5s and 10s (same as Multiplication and Division), paper circles to fold in half (flag: use the square-sheet version), small stickers ([Real; print: picture squares]), a card to cover rows. Source: Support lines of Draw pictograms (1-1), Interpret pictograms (1-1), Draw pictograms (2, 5 and 10), Tables.

**Cutter:** straight, apart from the circles flagged above. Pictogram pictures should print as square tiles.

#### Position and Direction (G1.G.3, Summer Block 4, 5 lessons + Compose and recompose shapes)
Reused objects: [Print: arrow counter card, arrow in a square cell] counters with an arrow sticker (1 per student, 11); [Real; print: pattern block cards, flagged] pattern blocks (1 tub per group, 4); [Print] cubes (table kit); [Real] objects to place and space to turn bodies. Source: Describe movement, Compose and recompose shapes, Language of position Support lines.
Printouts, 1 each (11) unless marked: 6 by 4 grid mat, floor grid (1 per class: printed sheets laid as a grid) or hoops, paper arrow on a spot, clock face for turns, turn cards and arrow cards (1 set), L-hand card, word bank card (left, right, above, below, between), cut-out 2D shapes. Source: Support lines of Describe movement, Describe turns, Describe movement and turns, Shape patterns with turns, Language of position.

**Cutter:** straight, except cut-out 2D shapes (same flags as Shape). Print the arrow on a square card, not as an arrow shape.

### Per strand: prepare once
Class = 11 sets (10 students + demo); groups = 4 sets.

| Strand (G1 units) | Print (per student, class of 11) | Real objects (print stand-in) |
|---|---|---|
| Counting and Place Value (Place Value) | Base 10 cards (10 rods, 20 units), plate mats (7), Tens \| Ones mat, part-whole mat, hundred square, 120 chart, 0 to 20 track, 0 to 100 line, numeral and word cards, < > card, digit cards | Straws and bands (base 10 cards); rekenrek (20-bead strip); 100 bead string (bead strips) |
| Addition and Subtraction | Ten frames (2), counters (20, 3 colors), base 10 cards, cube squares (20), part-whole mat, Tens \| Ones mat, 0 to 20 and 0 to 100 lines, bonds to 10 strip, bar mat | Rekenrek (20-bead strip) |
| Multiplication and Division | Counters (30), plate mats (5), cube squares (30), ten rods, 5 dh and 10 dh coin cards, dot cards, number lines in 2s, 5s, 10s, array mat, sharing mats, bar strips | Cups of 10, 4 per class (base 10 cards); dice (dot cards) |
| Fractions | Counters (24), plate mats (4), cube squares (12), fraction circles in square cells, fraction strips, bar mats (2, 3, 4 boxes), fraction cards, 0 to 1 line; paper to fold (used up) | Scissors, 1 per student (11) |
| Measurement (Length, Mass/Capacity/Temperature, Time, Money (inferred)) | Paper rulers, paper clocks, number line strips (5s, 10s, to 100), paper thermometer, time cards, clock faces in 5s, coin and note cards, coin value cards, price tags, QR 1 mat | Balance scales, weights, jugs, beakers, bottles, glasses (per group, 4); meter sticks (4; 1 m paper strip, unsure); thermometer and geared clock (1 per class); paper clips |
| Geometry (Shape, Position and Direction) | Shape cards (flagged), sorting mats, squared and dot paper, grid mat 6 by 4, arrow counter cards, turn and arrow cards, word bank card | 3D solids and pattern blocks (per group, 4); geoboards and mirrors (per student or pair); feely bag (1 per class) |
| Statistics and Data | Cube squares (25), counters (20), tally, table and pictogram frames, number tracks in 2s, 5s, 10s | Stickers (picture squares) |

Shared across strands: the table kit, the hundred square and the number lines. Plate mats serve Place Value, Multiplication and Division and Fractions. Coin cards serve Money and Multiplication and Division.

### Five sample lessons

#### 1. Add by making 10 (lessons/g1-add-by-making-10/)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Ten frames | Print | 2 (22) | Support line; slide 7 picture; panel slide 7 "Put 8 red counters on a ten frame and 5 blue on another"; guide3 slide 6 SAY "Fill the ten frame first, then add the rest."; tool tenframe |
| Counters, 2 colors (red, blue) | Print | 20 (10 + 10) (220) | Support line; panel slide 7; guide3 slide 7 ASK "How many blue counters fill the first frame?" |
| 0 to 20 number line | Print | 1 (11) | Support line; slide 8 picture (jump to 10); tool numberline |
| Part-whole mat | Print | 1 (11) | Support line; panel slide 7 Visual line; tool partwhole |
| Base 10 rod | Print | 1 (11) | Panel slide 20 "Swap the full frame for 1 rod" |
| Digit cards 0 to 9, number cards to 16, true/false cards | Print | 1 set (11) | Cards (5 pages) |

#### 2. Partition numbers to 100 (lessons/g1-partition-numbers-to-100/)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Base 10 rods | Print | 10 (110) (79 needs 7; 93 needs 9) | Support line; panel slides 11 and 25; tool rod |
| Base 10 unit cubes | Print | 10 (110) | Support line; panel slide 11 |
| Part-whole mat | Print | 1 (11) | Support line; panel slide 7 "Put the rods in one part circle on a mat"; slide 10 picture; tool partwhole |
| Tens \| Ones place value chart | Print | 1 (11) | Support line; tool pvchart |
| Ten frame and counters (warm-up) | Print | table kit | Panel slide 2 "Put 7 red counters on a ten frame" |
| Digit cards | Print | 1 set (11) | Panel slide 24 "Pick 2 digit cards"; guide3 slide 24 SAY "The first card is the tens."; Cards (6 pages) |

#### 3. Make equal groups (sharing) (lessons/g1-make-equal-groups-sharing/)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Counters | Print | 30 (330), enough for You Do 3 | Support line; panel slide 9 "Count out 20 counters"; panel slide 23 (30 items); guide3 slide 11 SAY "Share 18 counters into 2 equal groups." |
| Paper plates or hoops | Print (plate mats) | 5 (55) | Support line; panel slides 7 and 21 (5 groups); guide3 slide 6 SAY "Give 1 to each plate" |
| Ten rods | Print | 6 (66) | Support line; panel slide 10 "Lay 6 ten rods"; guide3 slide 10 SAY "Share the tens like counters." |
| Paper strips (bar) | Print | 5 (55) | Support line "bar model strips"; panel slide 16 "Put 20 counters on 5 paper strips"; tool barmodel |
| Ten frames (warm-up) | Print | table kit | Panel slide 2 |
| Number cards 1 to 12 | Print | 1 set (11) | Cards (5 pages) |
Note: panel slides 12, 21, 23 name story objects (dates, friends, pencils, pots, flowers, vases). Use counters and plate mats.

#### 4. Find a half (lessons/g1-find-a-half/)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Counters | Print | 20 (220) | Support line; panel slide 23 "Count out 20 counters"; slide 7 picture of 8 candies |
| Paper plates or hoops | Print (plate mats) | 2 (22) | Support line; panel slide 7 "Share them onto 2 plates"; guide3 slide 4 ASK "How many are on each plate?" |
| Paper strips, rectangles and shapes to fold | Print (circles flagged: square-sheet version) | 4 (44, used up) | Support line; panel slides 4, 12, 24 |
| Pencil (as a dividing line for arrays) | Real | 1 (11) | Panel slide 9 "Put a pencil down the middle" |
| Fraction cards (1 half, 1 quarter, 1 third, 1 whole) and yes/no cards | Print | 1 set (11) | Cards page 3 |
| Fraction bar / equal groups / array (on screen) | Tool | teacher | Tools fractionbar, equalgroups, array |

#### 5. O'clock and half past (lessons/g1-o-clock-and-half-past/)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Geared demo clock | Real (print: big paper clock) | 1 per class | Support line; panel slide 7 "Set a geared clock to 2 o'clock. Turn the long hand slowly to 6." |
| Pupil clocks | Print (paper clock); real optional | 1 (11); slide 20 sets 2 clocks, so pairs share | Support line; panel slide 11; panel slide 20 "Set 2 pupil clocks" (2 per pair for that problem) |
| Digital time cards and clock picture cards | Print | 1 set (11) | Support line; Cards pages 3 to 6 (o'clock and half past cards, 1:00, 2:00 ...) |
| Paper circle to fold in half | Print (flag: circle on a square sheet) | 1 (11) | Added (the panel Visual line "Draw a line from 12 down to 6: 2 halves"; tool fractioncircles) |
| Ten frames and counters (warm-up) | Print | table kit | Panel slide 2 "Put 8 red counters on a ten frame" |

### Where the list shows (decided 8 Dec, decision 10)
Materials buttons on the Today lesson card (with This week) and for each lesson, unit and pathway rung; a Materials page on by default in the print pack for instructional assistants; the new list replaces the "Support" line; no pop-up. The library prints per lesson, unit or rung, or 1 item (decision 8).

### Open questions for Tim
1. Is the "table kit" idea right for G1 (counters, ten frames, base 10, cube squares, digit cards out every lesson), so each lesson list shows only what is extra?
2. For the real objects with no print stand-in (balance scales, weights, jugs and beakers, 3D solids), should the list ask for 1 per group (4) or only 1 teacher demo set?
3. Should paper to fold (used up) be in the list with a count per student, or just "paper to fold"?
4. Should story objects in the concrete lines (dates, cars, flowers) always be replaced by counters in the lists?

### Method
- Script scan of all 128 G1 lessons: window.LESSON.tools, the Support line in guide["Sheet"], every panel Concrete line (2,749 lines; counts of items with a number, e.g. "15 counters", to set amounts), guide3 JSON and paper JSON word counts, cards.html contents.
- Hand-read the 5 sample lessons in full (slides, guide3, panel lines, cards.html), and the 27 lessons listed in j1-G1.md.
- v2: amounts are per student for 10 students + 1 demo set (decision 9), from the largest build one student makes in each unit. Print or real, stand-ins and cutter notes are my judgment (decision 8); "unsure" stand-ins are untested. Panel lines on warm-up and Check slides review other units; I used those for the table kit only.

---

## Part 3. Kindergarten

### Assumptions and how to read this

- **Class:** 10 students (decision 9). **Amounts are per student**; brackets give the class total for 10 student sets + 1 teacher demo set (**11 sets**). Pairs can still share. "Per group" = 3 or 4 students: 3 groups + 1 demo = **4**. Per student amounts are the largest build one student makes in the unit. **All amounts are estimates.**
- **Type** (decision 8, "assume a teacher has nothing"): **Print** = from the printable concrete library (card counters, cube squares, ten frames, base 10 cards, tracks and lines, coin and note cards, paper clocks, mats, word cards); laminate what is reused. **Real** = only where printing cannot work, with the closest print stand-in after "print:".
- **Paper cutter:** default layout is square or rectangle cells on a no-gap grid (cut rows, then columns). Round things (counters, coins, plates, clock faces) print as a circle inside a square cell. Each unit has a one-line note.
- **Order:** reused objects first, then printouts. "(reuse)" = made for an earlier unit.
- **Sources** (unchanged from v1): **SUP** = the Sheet tab "Support" line, `window.LESSON.guide.Sheet` in lessons/&lt;slug&gt;/index.html (all 119 K lessons). **CC n** = the Concrete (hands-on) step in the Concrete/visual card for slide n (`guideSlides`). **CARDS** = lessons/&lt;slug&gt;/cards.pdf or lessons/cards/master.pdf (0 to 20, yes, no, same, different, more, less, fewer, true, false, &lt;, =, &gt;), master_digits.pdf, master_time_fractions.pdf. **PAPER** = lessons/papers/&lt;slug&gt;/warmup-support.json. **TOOL** = lessons/player/tk/&lt;name&gt;.js. **NEW** = added by the new concrete step in j1-K.md, or not in the site yet.

### Per unit

#### Autumn Block 1, K.CC.1 Place Value within 10 (15 lessons)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Two-color counters | Print (card counters) | 10 (110) | CC (Count objects, CC 11: "Put 9 counters on a ten frame"); SUP Count objects; TOOL counters.js |
| Linking cubes, 2 colors | Print (cube squares); real cubes optional | 20 per student, 10 of each color (220) | CC (Compare numbers, CC 7 to 16: towers up to 9); SUP Compare numbers |
| Sorting trays or hoops | Print (sorting mat, full sheet) | 2 (22) | SUP Sort objects ("2 or 3 hoops or trays") |
| Tray of small real objects (buttons, toy animals, crayons) | Real (print: object picture cards) | 1 per group (4) | SUP Sort objects, Count objects |
| Dice (dot) | Real (print: dot cards 1 to 6, drawn from a pile) | 1 (11) | SUP Count on from any number, 1 less |
| Ten frame card | Print | 2 (22) | SUP Compare numbers; TOOL tenframe.js |
| Number track 0 to 10 | Print | 1 (11) | SUP 1 more, Order objects and numbers |
| Number cards 0 to 10 with &lt;, =, &gt;, more, fewer, same | Print | 1 set (11) | CARDS master.pdf pages 1, 2, 4 to 6 |
| Number word cards zero to ten | Print | 1 set (11) | SUP Recognise numbers as words ("word cards, digit cards"); NEW full set (lesson cards.pdf has answers only) |
| Floor number line 0 to 10 | Print (1 number per sheet) | 1 per class | SUP The number line ("A big 0 to 10 floor number line") |

**Cutter:** all straight. Counters as circles in square cells, cube squares, cards and dot cards in a grid; ten frames 2 per sheet; tracks as long strips. Nothing to cut around.

#### Autumn Block 2, K.OA.1 Addition and Subtraction within 10 (17 lessons)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Two-color counters (reuse) | Print | 10 (110) | SUP Number bonds to 10; CC Number bonds to 10, slides 8 to 25 |
| Linking cubes, 2 colors (reuse) | Print (cube squares) | 10 (110) | CC Number bonds to 10, slide 7 ("a tower of 10 cubes: 4 red, 6 green") |
| Small cup | Real (print: a cover card folded into a tent) | 1 (11) | SUP Find a part, Subtraction - take away cross out ("a cup to hide the ones taken away") |
| Part-whole mat | Print | 1 (11) | SUP Find a part, Fact families; CC Part-whole model, slides 7 to 16 |
| Ten frame card (reuse) | Print | 2 (22) | SUP Number bonds to 10 |
| +, −, = cards | Print | 1 set (11) | SUP Fact families - the eight facts, Write number sentences; NEW print (master.pdf has &lt;, =, &gt; only) |
| Number track 0 to 10 (reuse); floor number line (reuse) | Print | 1 (11); 1 per class | SUP Subtraction on a number line, Add or subtract 1 or 2 |

**Cutter:** all straight. Print the part-whole mat as one full sheet (no cutting).

#### Autumn Block 3, K.G.1 Shape (6 lessons) plus custom shape lessons (2)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| 3-D solids set (cube, cuboid, sphere, cone, cylinder, pyramid) | Real (print: solid picture cards) | 1 set per group (4) | SUP Recognise and name 3D shapes, Sort 3D shapes |
| Everyday solids box (ball, can, box, dice, party hat) | Real, no print stand-in (collect from home) | 1 per class | SUP Recognise and name 3D shapes |
| Feely bag | Real (stand-in: a large envelope, unsure) | 1 per group (4) | SUP Sort 3-D shapes, Sort 2D shapes |
| 2-D shape tiles or pattern blocks | Print (shape cards; see flags) | about 20 pieces (220) | SUP Sort 2D shapes, Compose shapes from smaller shapes |
| Sticks or straws to lay on sides | Print (thin stick strips) | 10 (110) | CC Recognize and name 2D shapes, slides 7 to 23; SUP Build and draw shapes |
| Hoops and label cards | Print (sorting mats + label cards) | 2 (22) | SUP Sort 2D shapes; CC Recognize and name 2D shapes, slides 9, 10, 20 |
| Play dough | Real (print: stick strips do the same job) | 1 small ball (11) | CC Recognize and name 2D shapes, slides 12, 24, 25; SUP Build and draw shapes |
| Paper shape set (triangle, square, rectangle, circle), cut once | Print (see flags) | 1 set (11) | CC Recognize and name 2D shapes, slides 9 and 10 ("Give paper copies of the shapes") |
| Dot paper; pattern strip with dashed boxes | Print | 1; 1 (11 each) | SUP Build and draw shapes; SUP Patterns with 2D and 3D shapes |

**Cutter (flags):** squares, rectangles, stick strips and right triangles (one diagonal cut across a square) are straight. **Circles, pentagons and hexagons need cutting around.** Square-cell version: print them in square cards for sorting and naming. For counting sides the card edges mislead, so cut true shapes for the demo set only (unsure if enough).

#### Spring Block 1, K.CC.2 Place Value within 20 (12 lessons)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Counters, red and yellow (reuse, top up) | Print | 20 (220) | SUP Understand 17, 18 and 19; CC max 19 |
| Linking cubes (reuse) | Print (cube squares) | 20 (220) | CC Understand 11, 12 and 13, slides 7 to 26 ("Fill 1 ten frame with 10 cubes") |
| Ten rod (or 10 snapped cubes) | Print (base 10 rod card) | 2 (22) | SUP Understand 10 to Understand 20 |
| 20-bead string (rekenrek) | Real (print: 20-bead strip card, unsure) | 1 (11) | SUP Understand 11, 12 and 13; CC slide 11; TOOL rekenrek.js |
| Ten frame card (reuse) | Print | 2 (22) | SUP Count within 20 ("Two ten frames") |
| Number track 0 to 20 and number line 0 to 20 | Print | 1 of each (11 each) | SUP 1 more and 1 less, Use a number line to 20 |
| Number cards 0 to 20 | Print | 1 set (11) | CARDS master.pdf pages 1 to 4 |
| Floor number line 0 to 20 | Print (1 number per sheet) | 1 per class | SUP The number line to 20 |

**Cutter:** all straight. Base 10 rods print as 1 by 10 strips of squares, units as single squares, all on one grid.

#### Spring Block 2, K.OA.2 Addition and Subtraction within 20 (10 lessons; 5 off the pathway)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Counters, 2 colors; cubes, 2 colors (reuse) | Print | 20 of each (220 each) | SUP Near doubles, Subtraction - finding the difference; CC max 20 counters |
| Dice | Real (print: dot cards 1 to 6) | 2 (22) | SUP Doubles |
| Dominoes | Print (domino cards) | 1 set per group (4) | SUP Near doubles |
| Mini whiteboard and pen | Real (print: laminated blank card, unsure) | 1 (11) | SUP Subtraction - finding the difference |
| Ten frames, part-whole mat, number track 0 to 20, bead string (reuse) | Print; bead string as above | as before | SUP Add ones using number bonds, Missing number problems |
| Bar model strip | Print | 1 (11) | SUP Find and make number bonds to 20 |

**Cutter:** all straight. Dominoes are 1 by 2 rectangles on a grid.

#### Spring Block 3, K.NBT.1 Place Value within 50 (8 lessons)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Straws and rubber bands (5 bundles of 10 plus 10 loose) | Real (print: the base 10 cards below) | 60 straws (660; pairs can share) | SUP Count by making groups of tens ("Straws and bands"); CC max 5 bundles |
| Base 10: rods and unit cubes | Print (base 10 cards) | 5 rods and 10 units (55 rods, 110 units) | SUP Groups of tens and ones, Partition into tens and ones; CC Partition, slide 7 ("4 rods and 7 cubes") |
| Counters (top up) | Print | 30 (330) | CC max 30 |
| Ten frame cards (3 more) | Print | 5 (55) | SUP 20, 30, 40 and 50 |
| Tens and ones mat; part-whole mat (reuse) | Print | 1 (11) | SUP Count by making groups of tens, Partition into tens and ones |
| 1 to 50 grid; number line 0 to 50 | Print | 1 of each (11 each) | SUP Count from 20 to 50, The number line to 50 |
| Number cards 20 to 50 for the floor | Print | 1 class set | CC Estimate on a number line to 50, slides 8 and 9 ("Lay number cards 30 to 40 in a row on the floor"); NEW (master.pdf stops at 20) |

**Cutter:** all straight.

#### Spring Block 4, Length and height (3 lessons: Compare lengths and heights; Measure length using objects and in centimetres, inferred Measurement)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Linking cubes (reuse) | Print (cube squares, all one size) | 12 (132) | CC Measure length using objects, slide 7 ("Lay cubes end to end"); max 11 |
| Paper clips | Real (print: clip-length strips, unsure) | 20 (220) | SUP Measure length using objects |
| 15 cm ruler | Print (paper ruler; print at 100%, unsure) | 1 (11) | SUP Measure length in centimetres |
| Things to measure: pencils, crayons, ribbons | Real (print: strips of different lengths) | 1 small set (11) | SUP Compare lengths and heights; CC slides 7 to 13 |
| Masking tape for a start line | Real (print: a start-line strip) | 1 roll per class | SUP Compare lengths and heights |

**Cutter:** all straight. Ruler and length strips are long rectangles.

#### Spring Block 5, K.MD.2 Mass and Volume (7 lessons)
Print covers only the visual step; hands-on needs real objects.
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Balance scale | Real (no true print stand-in; coat hanger balance, unsure) | 1 per group (4, incl. demo) | SUP Heavier and lighter, Measure mass, Compare mass; NEW as the first concrete step in Compare mass (j1-K.md, group E) |
| Linking cubes as mass units (reuse) | Real (paper is too light; paper clips instead, unsure) | 20 per group (80) | CC Compare mass, slide 16 ("Add cubes until level") |
| Objects to weigh (fruit, book, cup, spoon, can, paper clip, crayon, balloon) | Real (collect from the room) | 1 set per group (4) | SUP Measure mass, Compare mass, Heavier and lighter |
| Same-size plastic cups; scoop cup | Real | 6 per group (24); 1 per group (4) | SUP Measure capacity, Compare capacity |
| Clear glasses (2 the same, 1 wide, 1 thin); jug | Real | 1 set per group (4) | SUP Compare volume, Full and empty |
| Tray with rice (or water) | Real | 1 per group (4) | SUP Measure capacity (rice is easier to clean up: unsure what Tim prefers) |
| Word cards: heavier, lighter, heavy, light, full, empty, nearly full, half full, more, less | Print | 1 set (11) | SUP Full and empty, Compare volume; CARDS k-compare-mass/cards.pdf page 3 (heavier, lighter, heavy) |

**Cutter:** only the word cards; straight.

#### Summer Block 1, Multiplication and Division (9 lessons; K.OA.3 plus 7 inferred)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Counters (top up) | Print | 30 (330) | CC max 30 counters and 40 cubes in this block |
| Paper plates | Print (plate mats: a circle in a square card) | 5 (55) | CC Make equal groups - sharing, slides 20 to 23 (up to 5 plates) |
| Hoops or grouping mat (reuse) | Print (sorting mats) | 3 (33) | SUP Make equal groups - grouping |
| Small zip bags of 10 counters | Real, storage (print: base 10 rods) | 5 (55) | SUP Count in 10s ("bags of 10 counters") |
| Straw bundles (reuse); pairs of socks or gloves (optional) | Real (print: base 10 cards) | as before | SUP Count in 2s, Make doubles |
| Array mat (grid) | Print | 1 (11) | SUP Make arrays |
| Hundred square | Print | 1 (11) | SUP Count in 5s, Add equal groups |

**Cutter:** all straight. Plate mats are square cards, 4 or 6 per sheet.

#### Summer Block 2, Fractions: a half and a quarter (8 lessons, inferred Fractions, Decimals and Percentages)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Counters (reuse) | Print | 16 (176) | CC max 16 |
| Paper plates (reuse) | Print (plate mats) | 4 (44) | SUP Recognise a quarter of a quantity ("4 paper plates each") |
| String rings or hoops (reuse) | Print (sorting mats) | 2 (22) | SUP Recognise a half of a quantity |
| Scissors; colored pencils | Real | 1 (11) | SUP Recognise a quarter of an object or a shape, Find a half of a quantity |
| Paper circles, squares and rectangles to fold (used up) | Print (see flag) | about 8 per student for the block (88) | SUP Recognize a half of an object or a shape; CC Find a half of an object, many slides |
| Paper strip to fold into 4 | Print | 1 (11) | SUP Find a quarter of a quantity |
| "1 half" and "1 quarter" cards | Print | 1 set (11) | CARDS master_time_fractions.pdf page 1 (made for G1 and G2; fine at K: unsure) |

**Cutter (flag):** **circles to fold need cutting around.** Square-cell version: print the circle on a square sheet and fold through the center; both circle halves still show (unsure).

#### Summer Block 3, K.G.3 Position and Direction (5 lessons)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Shape tiles, cubes, hoops (reuse) | Print | as before | SUP Describe position - left and right, above and below |
| Toy car (or a counter) | Print (counter card with a car or arrow on it) | 1 (11) | SUP Describe position - forwards and backwards |
| Cup and a small toy | Real (print: a folded tent card and a counter, unsure) | 1 (11) | SUP Describe position - above and below |
| 6-square track | Print | 1 (11) | SUP Describe position - left and right |
| "left" and "right" cards | Print | 1 pair of cards (11) | SUP Describe position - left and right |
| Arrow card on a pin (spinner) | Print base; real paper clip and pencil as the spinner | 1 (11) | SUP Describe turns |
| Ordinal cards (first to sixth, last, 1st to 6th) and a "front" flag card | Print | 1 set (11) | SUP Ordinal numbers |

**Cutter:** all straight. Spinner base is a square card.

#### Summer Block 4, K.NBT.2 Place Value within 100 (5 lessons; 2 inferred Counting and Place Value)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Straws in bundles (top up) | Real (print: base 10 rod cards) | 10 bundles (110 bundles; pairs can share) | SUP Tens to 100; CC Tens to 100, slide 9 ("6 bundles"); max 8 |
| Base 10 (top up) | Print | 10 rods and 10 units (110 each) | SUP Compare any two numbers; CC Compare any two numbers, slide 11 ("7 rods and 8 rods") |
| Hundred square (reuse); number line 0 to 100 | Print | 1 (11) | SUP The number line to 100, Count from 50 to 100 |
| &lt;, =, &gt; cards (reuse); tens and ones mat (reuse); cover card | Print | 1 (11) | SUP Compare numbers with the same number of tens |
| Number cards 50 to 100 for the floor | Print | 1 class set | CC The number line to 100, slides 7 and 8; NEW |

**Cutter:** all straight.

#### Summer Block 5, Money (4 lessons, inferred Measurement)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Play dirham coins: 1 dh x10, 5 dh x6, 10 dh x5, 25 dh x2, 50 dh x2; printed (Qatar) | Print (coin cards); plastic optional | 1 set (25 coins) (11 sets) | CC Count in coins, slides 7, 8, 11; CC Recognize coins (dirhams), slide 7 ("1, 5, 10, 25, 50 dh"); SUP Recognise coins; NEW: I found no coin printout in the site (unsure); TOOL coins.js shows them on screen |
| Play riyal notes: QR 1, 5, 10, 50, 3 of each | Print (note cards) | 1 set (12 notes) (11 sets) | CC Recognise notes (QR riyals), slides 7 to 9 |
| Big counters and cubes (reuse) | Print | 4 counters, 20 cubes (44; 220) | CC Unitising, slides 7 and 8 |
| Trays | Real (print: tray mats) | 2 (22) | CC Recognize coins (dirhams), slide 8 |

**Cutter:** all straight if coins print inside square cells and notes as rectangles of one size.

#### Summer Block 6, K.MD.4 Time (6 lessons; 3 inferred)
| Item | Type | Per student (class of 11) | Source |
|---|---|---|---|
| Geared demo clock | Real (print: big paper clock) | 1 per class | SUP Tell the time to the hour, to the half hour |
| Pupil clocks | Print (paper clock); real optional | 1 (11) | SUP Tell the time to the hour; NEW (each pair sets the time in the new Hands step) |
| Timer; real calendar | Real timer; print calendar page | 1 per class | SUP Hours, minutes and seconds; Months of the year |
| O'clock and half past cards | Print | 1 set (11) | CARDS master_time_fractions.pdf pages 2 to 5 |
| Day cards (7) and month cards (12) | Print | 1 set (11) | SUP Days of the week, Months of the year; NEW full sets (lesson cards.pdf has only some days and months) |
| Routine picture cards; 1 to 12 number line strip | Print | 1 set; 1 (11 each) | SUP Before and after; Tell the time to the hour |

**Cutter:** straight. Clock hands need a brad fastener (real) or lie loose on the face (unsure which is better at K).

### Per strand: prepare once

Amounts are per student, class total (11 sets) in brackets; groups = 4 sets. Laminate every reused printout.

**Counting and Place Value** (K.CC.1, K.CC.2, K.NBT.1, K.NBT.2; 40 lessons with the 2 inferred)
- Print: card counters 30 (330); cube squares 20 (220); base 10 cards 10 rods + 20 units (110; 220); 20-bead strip cards 1 (11); dot cards 1 to 6 1 set (11); sorting mats 2 (22); ten frame cards 5 (55); number tracks and lines 0 to 10, 0 to 20, 0 to 50, 0 to 100 (1 of each, 11 each); hundred square and 1 to 50 grid (11 each); tens and ones mat (11); master.pdf number cards and number word cards (11 sets each); floor line 0 to 20 and a 20 to 100 floor card set (1 per class).
- Real (optional once print exists): straws and bands, a rekenrek and dice for the teacher demo.

**Addition and Subtraction** (K.OA.1, K.OA.2 and the custom vertical lesson; 28 lessons)
- Print: counters and cube squares (shared above); cover tent cards (11); dot cards 2 sets (22); domino cards 1 set per group (4); part-whole mat (11); +, −, = cards (11 sets); bar model strip (11).
- Real: mini whiteboards and pens 1 (11), or laminated blank cards (unsure).

**Multiplication and Division** (Summer Block 1; 9 lessons)
- Print: counters 30 (shared); plate mats 5 (55); grouping mats 3 (33); array mat (11); hundred square (shared).
- Real: zip bags for storage only.

**Fractions** (Summer Block 2, inferred; 8 lessons)
- Print: folding shapes about 8 (88, used up); paper strips (11); half and quarter cards (11 sets); plate and sorting mats (shared).
- Real: scissors and colored pencils 1 (11).

**Measurement** (length, mass and capacity, money, time, and Sort into categories; 21 lessons)
- Print: paper rulers (11); length strips (11 sets); coin cards and note cards (11 sets each); tray mats (22); paper clocks (11) and 1 big demo paper clock; measure word cards, o'clock and half past cards, day and month cards, routine cards (11 sets each).
- Real, no print stand-in: balance scales, mass objects, cups, jug, glasses, scoop and a rice tray (1 set per group, 4); paper clips 20 (220); timer and calendar 1 per class.

**Geometry** (shape, position and direction; 13 lessons)
- Print: shape cards about 20 (220, circles flagged); stick strips 10 (110); paper shape sets, dot paper, pattern strip, 6-square track, left and right cards, spinner base, ordinal cards, car counter cards (11 each).
- Real: 3-D solids set and feely bag per group (4); everyday solids box per class; play dough 1 (11).

### Five sample lessons
Amounts are per student, class total (11 sets) in brackets.

#### 1. Number bonds to 10 (lessons/k-number-bonds-to-10/, Autumn Block 2)
- Two-color counters, **print**: 10 (110) (CC slides 8 to 25; SUP "Ten frames, two-color counters and cubes on the tables").
- Ten frame card, **print**: 2 (22) (CC slides 8 to 25; slide 25 needs 2 frames: "make 2 bonds to 10").
- Linking cubes in 2 colors, **print** cube squares: 10 (110) (CC slide 7, tower of 4 red and 6 green); 1 ten rod card (11) (CC slide 19).
- Part-whole mat, **print**: 1 (11) (lesson tools include partwhole; NEW in the Hands step for slide 10).
- 10 chairs for the swings story, **real**: 1 class demo (CC slides 12 and 23; optional; print stand-in: 10 counters in a row).
- Answer cards, **print**: 1 set per student who needs No writing access (CARDS lessons/k-number-bonds-to-10/cards.pdf, 4 pages: 1 to 12, 17, yes, no, digit cards).

#### 2. Understand 11, 12 and 13 (lessons/k-understand-11-12-and-13/, Spring Block 1)
- Linking cubes, **print** cube squares: 13 (143) (CC slides 7 to 26: "Fill 1 ten frame with 10 cubes... Put 3 cubes in a second frame").
- Ten frame card, **print**: 2 (22) (same CC; SUP "Two ten frames").
- 20-bead string, **real** (print: 20-bead strip card, unsure): 1 (11) (CC slides 11, 16, 23; SUP).
- Ten rod, **print** base 10 card: 1 (11) (CC slide 20; SUP "a ten rod").
- Number cards 10 to 13, **print**: 1 set (11) (SUP; Tier 2-3 line on slide 8: "Use number cards 10 and 2, then lay the 2 over the 0"; CARDS master.pdf).

#### 3. Compare mass (lessons/k-compare-mass/, Spring Block 5)
- Balance scale, **real**, no true print stand-in: 1 per group (4, incl. demo) (SUP; CC slides 16 and 18; NEW as the first Hands step on slide 7).
- Linking cubes, **real** (paper is too light): 20 per group (80) (CC slides 7 to 25 use towers up to 9; slide 16 balances a toy car with 7 cubes).
- Objects to weigh, **real**: an apple, an orange (or 2 other fruits), a ball, a book, a crayon, a toy car: 1 set per group (4) (SUP "an apple, a ball, a book, a crayon"; CC slides 7, 16; "More ideas" on slide 7).
- Word cards heavier, lighter, **print**: 1 set (11) (CARDS lessons/k-compare-mass/cards.pdf page 3).

#### 4. Make equal groups - sharing (lessons/k-make-equal-groups-sharing/, Summer Block 1)
- Counters, **print**: 20 (220) (CC slide 21 shares 20; slides 7 to 23 use 4 to 20).
- Paper plates, **print** plate mats: 5 (55) (CC slides 20 to 23; SUP "paper plates or hoops").
- Toy fruit, **real**, optional (counters work): 1 tray per group (4) (SUP).
- Mini whiteboard, **real** (stand-in: laminated blank card, unsure): 1 (11) (SUP).
- Answer cards, **print** (CARDS lessons/k-make-equal-groups-sharing/cards.pdf).

#### 5. Recognize and name 2D shapes (lessons/k-recognise-and-name-2d-shapes/, Autumn Block 3)
- Shape tiles or paper shapes (triangle, square, rectangle, circle, a 5-sided house shape), **print**: 1 set (11) (CC slides 7 to 23; SUP "Real flat shape cards"). Flag: this lesson counts sides, so cut true shapes; the circle needs cutting around, the house is a square with 2 corners cut off.
- Sticks or straws, **print** stick strips: 5 (55) (CC slides 7 to 22: "Lay 3 sticks on its sides").
- Hoops, **print** sorting mats: 4 per group (16) for the sort (CC slide 20: "Sort them into 4 hoops").
- Play dough, **real**: 1 (11); a can and a cube, **real**: 1 per group (4) (CC slides 12, 24, 25; SUP "a can and a box").
- Feely bag, **real**: 1 per group (4) (SUP).

### Notes for the build

- The Sheet > Support line is a ready first draft of every K lesson's list (119 of 119) but has no amounts; the concrete steps give them.
- New library printouts K needs: card counters, cube squares, base 10 cards, sorting and plate mats, dot cards, 20-bead strip, stick strips, paper ruler, paper clock, coin and note cards, plus v1's 5 card sets (+, −, = cards; number words; number cards 20 to 100; day and month cards). All on a no-gap grid.

### Open questions for Tim

1. Rice or water for capacity at K?
2. For the few real objects with no print stand-in (balance scales, cups and jugs, 3-D solids), should the list ask for 1 per group (4) or only 1 teacher demo set?
3. Two-color counters as print: print each sheet double-sided (red and yellow back to back, needs exact alignment, unsure) or print red and yellow on separate sheets?

### Method

- Read the Sheet > Support line of all 119 K lessons (script), and every Concrete (hands-on) step in I Do to Exit (script: material words and the largest amounts per WRM block), plus papers and lesson cards (script, keyword counts and first lines).
- Hand-checked the five sample lessons slide by slide, and the money and time lessons' coin, note and card contents.
- v2: amounts are per student for 10 students + 1 demo set (decision 9), from the largest build one student makes in the unit. Print or real, stand-ins and cutter notes are my judgment (decision 8); "unsure" stand-ins are untested. Strands for the 31 lessons with no pathway strand are inferred from the WRM block and title.

---

## Part 4. Grade 2

### Planning assumptions

- **10 students per class** (decision 9). Amounts are **per student** and are **estimates**. **Class total = 11 sets** (10 student sets + 1 teacher demo set). Where an item is naturally one per pair (5 pairs + teacher = 6), one per group of 3 to 4 (3 groups + teacher = 4) or one per class, I say so and give that total. Pairs can still share when a lesson wants it.
- Per-student amount = what one student needs for the biggest problem with a concrete step (J1 rule: Learn, I Do, We Do 1). It is the old per-pair amount, now one set each.
- **Type** (decision 8, "assume a teacher has nothing"): **P** = print, from the printable concrete library. **R** = real object, only where printing cannot work, with the closest printable stand-in.
- Reused objects come first, then printouts. Every lesson also prints its own student sheet (lessons/<slug>/sheet.pdf), warm-up and exit ticket (lessons/papers/<slug>/warmup-core.json, warmup-support.json, exit.json), homework (homework-core.json, homework-support.json) and No-writing access cards (lessons/<slug>/cards.pdf). I do not repeat these below.
- All 149 G2 lessons have a short materials line, the "Support" line in the Guide's Sheet section (`window.LESSON.guide.Sheet` in lessons/<slug>/index.html). The lists start from those lines, the Concrete lines and the "You Do" lines, then add amounts.
- **Paper cutter rule:** one card size per sheet, cards touching on a grid (shared cut lines), cut in rows, then columns. Round things (counters, coins, clock faces) print as a circle inside a square cell.

Source keys used below:
- **Guide Support** = the Sheet "Support" line; **Guide You Do** = the You Do section line; **C line** = the Concrete line of the Guide's Concrete/visual access card on that slide.
- **Slide** = lessons/<slug>/index.html, slide N.
- **Tool** = the site tool (virtual, on the board; no preparation), named in the lesson's `LESSON.tools`: player.js (flat, rod, pv100, numberline, tenframe, hundred, multchart, counters), tools.js (pvchart, clock, coins, equalgroups, fractionbar, partwhole), tools2.js (ruler, jug, scale, angle, barchart), toolscol.js (column), tools3d.js (shapes2d, shapes3d), all in lessons/player/.
- **New** = added by the new concrete step (J1), not named today.

---

### 1. Per unit (amounts; class total of 11 sets in brackets)

#### G2.NBT.1 Place Value (15 lessons)
Reused objects:
- Place value counters (100, 10, 1), P card counters: 10 hundreds, 20 tens, 20 ones (110, 220, 220). Source: Guide Support of Compare numbers to 1,000, Hundreds, tens and ones, Find 1, 10 or 100 more or less; New (replaces flats for pairs, J1).
- Base 10 (flats, rods, cubes), P base 10 cards: 6 flats, 12 rods, 20 cubes (66, 132, 220); the teacher set has 10 flats. Source: Represent numbers to 1,000, slides 7 (548: 5 flats), 21 (573), 22 ("1 flat, 12 rods, 2 cubes"); Guide Support "Base 10 and a Hundreds, Tens, Ones chart on the tables."
- Bead string to 100, straws in bundles of 10, R: 1 per group (4), optional. Stand-in P: a printed 100-bead strip (beads in colored 10s) or base 10 cards. Source: Guide Support of Represent numbers to 100.
- Play 50 dh coins, P coin cards: 20 (220). Source: Guide Support of Count in 50s ("play 50 dh coins on the tables").
Printouts (laminate, reuse all year):
- H T O place value chart mat, P: 1 (11). Source: Guide Support (8 of 15 lessons name a chart); tool pvchart.
- Part-whole mat, P: 1 (11). Source: Guide Support of Partition numbers to 100 and to 1,000.
- 0 to 1,000 number line strip (500 in red), P: 1 (11), and a big one for the board. Source: Guide Support of Estimate on a number line to 1,000 and Compare numbers to 1,000.
- Number word cards (one to nineteen, twenty to ninety, hundred), P: 1 set (11). Source: Guide Support of Read and write numbers to 1,000.
- Paper strips to fold for halfway, P: 2 per lesson (22, consumable). Source: C lines, Estimate on a number line to 1,000, slides 8 and 9.
Cutting: all straight.

#### G2.NBT.2 Addition and Subtraction (23 lessons)
Reused objects:
- Place value counters, P (same kit as Place Value). Source: Guide Support of all eight column lessons (each names base 10, place value counters and a place value chart); C lines, Add two numbers (across a 10), slides 7 to 13.
- Base 10 rods and cubes, P (in the Place Value kit): 10 rods, 20 cubes (110, 220). Source: Add 1s across a 10, slides 7 and 9 (C lines: "2 rods, 5 cubes", "3 rods, 6 cubes"); Guide Support.
- Ten frames, P: 2 (22). Source: Guide Support of Add 1s across a 10, Subtract 1s across a 10, Complements to 100.
Printouts:
- H T O mat, part-whole mat (reused from Place Value).
- Write-on blank number line strip, P: 1 (11). Source: Guide Support of Add 1s across a 10, Add 10s across a 100; tool numberline.
- Bar model strip mat (whole on top, parts below), P: 1 (11). Source: Guide Support of Inverse operations, Make decisions ("Bar model strips").
- Hundred square, P: 1 (11). Source: Guide Support of Complements to 100, Estimate answers.
- Grid paper for column work, P: 1 sheet per lesson (11). Source: Guide You Do of Add two numbers (across a 10) ("Plain additions are on grid paper").
Cutting: all straight.

#### Multiplication and Division A (G2.OA.1, 9 lessons; plus WRM Autumn Block 3 steps not on a pathway, 7 lessons, unit inferred; Doubling and halving)
Reused objects:
- Counters, P card counters: 30 (330). Source: Multiplication equal groups, slides 7 to 18 (largest: 5 groups of 4, 24); Guide Support of every lesson in the unit.
- Paper plates, R: 8 (88; 8 for Divide by 8). Stand-in P: groups mat (8 boxes on one A4), 1 (11). Source: Guide Support of Divide by 4 ("4 paper plates") and Divide by 8 ("8 paper plates"); C lines, Multiplication equal groups, slides 7 and 11.
- Cups, R: 4 (44). Stand-in P: the groups mat. Source: C line, Multiplication equal groups, slide 15.
- Linking cubes, R: 30 (330), for towers and arrays. Stand-in P: card tiles in rows (no stacking; unsure). Source: Guide Support of Multiply by 3 and 4, The 2, 4 and 8 times tables.
- Play 5 dh coins, P: 6 (66); 10 dh coins, P: 10 (110). Source: C line, Multiplication equal groups, slide 15; Guide Support of Multiples of 5 and 10.
Printouts:
- Multiplication chart (read down the columns), P: 1 (11). Source: Guide Support of Divide by 4, Multiply by 8, Divide by 8, The 8 times table.
- Number tracks in 2s, 3s, 4s, 8s, P: 1 set (11). Source: Guide Support of The 3 times table, The 8 times table.
- Array mat and 3-part mats, P: 1 each (11). Source: Guide Support of The 2, 4 and 8 times tables, Divide by 3.
- Paper rings (or drawn circles) for grouping, P: use the groups mat (11). Source: Guide Support of Sharing and grouping.
Cutting: flagged: paper rings and plates are circles. Use the groups mat (nothing cut out).

#### Multiplication and Division B (G2.OA.2, 2 lessons; plus WRM Spring Block 1, 9 lessons, unit inferred)
Reused objects:
- Place value counters, tens and ones only, P (from the Place Value kit): 20 tens, 20 ones (220, 220). Source: Multiply a 2-digit number by a 1-digit number (with exchange), slides 7 to 9 (4 x 24: 8 tens, 16 ones); Guide Support.
- Base 10 rods and cubes, P (from Addition and Subtraction): for sharing in division. Source: C line, Divide ... flexible partitioning, slide 7 ("4 ten rods and 2 cubes").
- Counters P, cups and plates (groups mat P, from MD A). Source: Guide Support of Divide ... with remainders ("Counters and cups").
Printouts:
- Tens | Ones mat: use the T and O columns of the H T O mat. Source: Guide Support.
- Multiplication chart (reused). Part-whole mat (reused).
- Blank table grid for How many ways, P: 1 (11). Source: Guide Support of How many ways.
Cutting: nothing new; all straight.

#### G2.MD.1 Length and Perimeter (15 lessons; plus 5 WRM Spring Block 2 steps, unit inferred)
Reused objects:
- 30 cm ruler with cm and mm, R: 1 (11). Stand-in P: card ruler printed at 100% (mm accuracy unsure). Source: Guide Support of Measure in centimeters and millimeters ("Real cm/mm rulers"); C lines, slides 7 to 14.
- Inch and cm ruler (12 inch), R: 1 (11), pairs may share. Stand-in P: card inch ruler. Source: Guide Support of Measure and estimate in inches and feet, Compare units.
- Meter stick, R: 1 per group (4); yardstick R: 1; tape measure R: 1. Stand-in P: four 25 cm card strips taped end to end. Source: Guide Support of Measure in meters and centimeters, Compare units.
- Object tray, R from the room (eraser, crayon, pencil, glue stick, straw, ribbon): about 6 objects (66). Source: C lines, Measure in centimeters and millimeters, slides 7, 8, 9, 10, 11, 16.
- Paper clips, R: 20 (220). Stand-in P: card unit strips the length of a clip. Source: Guide Support of Measure and estimate in inches and feet.
- Small and big cubes (1 cm and 2 cm, or linking cubes), R: 20 (220). Stand-in P: 1 cm and 2 cm card squares. Source: Guide Support of Compare units.
- String, R: 1 m (11 m); straws cut to 2, 3 and 5 cm, R: 4 x 2 cm, 2 x 3 cm, 2 x 5 cm (44, 22, 22), stand-in P card strips of those lengths; square tiles, P: 12 (132). Source: C lines, What is perimeter?, slides 7, 8, 9, 10.
Printouts:
- Big "1 cm = 10 mm" card and "1 m = 100 cm" strip, P: 1 each for the board. Source: Guide Support of Measure in millimeters, Measure in meters and centimeters.
- Bar model strip mat (reused). Squared paper P. Source: Guide Support of Add lengths, What is perimeter?
Cutting: all straight strips and squares. Flag: a 30 cm ruler does not fit on A4 (29.7 cm); print a 25 cm card ruler (unsure if any lesson needs more).

#### Mass and Capacity (WRM Spring Block 4, 11 lessons, unit inferred)
Concrete switch default Off (J1): one **demo station** per class, not.
- Kitchen dial scale R: 1 to 2 per class; balance scale R: 1 per class; weights R: two 1 kg, ten 100 g, two 50 g; a 1 kg bag of rice R. Stand-in P: printed dial faces (reading only). Source: Guide Support of Measure mass in grams, in kilograms and grams, Compare mass, Equivalent masses.
- Measuring jugs R: 1 L and 500 mL, 1 each per group (4) or 1 teacher pair; ten 100 mL cups R; water or rice; sticky notes. Stand-in P: printed jug scale strips (reading only). Source: Guide Support of the capacity lessons; C line, Measure capacity and volume in milliliters, slide 7.
Printouts:
- Jug scale strip (a vertical 0 to 1,000 number line) and a 0 to 1,000 g line, P: 1 (11). Source: Guide Support ("a vertical number line", "a 1 kg number-line strip").
- Bar model strip mat, part-whole mat (reused).
Cutting: strips only; nothing flagged.

#### Fractions A (G2.G.1, 2 lessons; plus WRM Spring Block 3, 9 lessons, unit inferred)
Reused objects:
- Pattern blocks, R: 1 hexagon and 6 triangles (11, 66). Stand-in P: hexagon mat with the 6 triangles drawn. Source: C line, Understand the denominators of unit fractions, slide 8.
- Counters, P: 10 to jump along a 0 to 1 line (reused). Source: Guide Support of Fractions on a number line.
Printouts:
- Paper strips of one length (A4 cut lengthwise in 4), P: about 5 per lesson (55, about 14 A4 sheets a lesson, consumable). Source: C lines, Fractions on a number line, slides 7 to 12; Guide Support of Compare and order unit fractions.
- Paper circles and squares to fold, P: 3 in the first two lessons (33). Source: C lines, Understand the denominators, slides 7 and 9.
- Fraction strip set (1, halves to tenths), laminated, P: 1 (11), reused all of Fractions A and B. Source: Guide Support and Guide You Do ("Fraction strips on the tables").
- 0 to 1 number line strip, P: 1 (11); a big floor line R (tape) once, stand-in P: printed strips joined. Source: Guide Support of Fractions on a number line.
Cutting: flagged: paper circles and cut pattern blocks. Use squares and rectangles to fold, and the drawn hexagon mat.

#### Fractions B (WRM Summer Block 1, 6 lessons, unit inferred)
- Fraction strip set, P (reused). Source: Guide Support of Add fractions, Subtract fractions.
- Counters, P: 20 (220), two colors for non-unit fractions; plates: groups mat P (reused). Source: C lines, Unit fractions of a set of objects, slides 7 to 13 (largest CVA whole: 15); Guide Support.
- Base 10 rods and cubes, P (reused): 8 rods, 6 cubes. Source: C lines, Unit fractions of a set, slides 9 and 21.
- Paper bar strips P and colored pencils R (basic supply). Source: Guide Support.
Cutting: print two-color counters as two single-color sheets, not double-sided.

#### G2.MD.3 Money (5 lessons)
Reused objects:
- Play money, plain designs (the guide says "no real designs"), P coin and note cards,: QR 1 x 10, QR 5 x 2, QR 10 x 2 notes; 50 dh x 6, 25 dh x 6, 10 dh x 10, 5 dh x 6, 1 dh x 10 coins (class: 110, 22, 22 notes; 66, 66, 110, 66, 110 coins). Source: Guide Support of all 5 lessons; denominations counted across the 5 lessons' slides (QR 1 to QR 10; 50, 25, 10, 5, 1 dh).
- 100 dh bead string, R: 1 per group (4), optional. Stand-in P: printed bead strip. Source: Guide Support of Find change.
Printouts:
- Part-whole mat, H T O mat, hundred square, 0 to 100 number line (all reused). Source: Guide Support of Add money, Convert.
- A 2-part sorting mat (riyals | dirhams), P: 1 (11). Source: Guide Support of the first money lesson.
Cutting: notes are rectangles; coins are circles in square cells, one coin per sheet.

#### G2.MD.4 Time (7 lessons; plus 5 WRM Summer Block 3 steps, unit inferred)
Reused objects:
- Clock with 60 minute marks and 5s round the outside, P paper clock (hands joined with a paper fastener): 1 (11). Teacher: geared clock R (stand-in a large paper clock). Source: C lines, Tell the time to 5 minutes, slides 7 to 10; Guide Support of Tell the time to the minute.
- Stopwatch or timer, R: 1 per class (no print stand-in). Calendar, P printed: 1 per group (4). Source: Guide Support of Minutes and seconds, Years, months and days.
Printouts:
- Clock face with Roman numerals and a Roman / number table, P: 1 (11). Source: Guide Support of Roman numerals to 12.
- Blank time line strips with the o'clock marked, a 60-minute strip in 5s, P: 1 (11). Source: Guide Support of Hours and minutes (both lessons).
- Day time line (a.m. and p.m. in 2 colors), event cards, months chart, unit ladder cards, P: 1 set (11). Source: Guide Support of Use a.m. and p.m., Units of time, Years, months and days.
Cutting: flagged: clock faces. Print each face on a square card, hands as straight strips.

#### G2.G.2 Shape (7 lessons; plus 3 WRM Summer Block 4 steps, unit inferred)
Reused objects:
- Plastic 3D solids (cube, rectangular prism, pyramid, cone, cylinder, sphere), R: 1 set per group (4); a cereal box per group; stickers. Stand-in: boxes and cans from home (printed nets are flagged). Source: C lines, Recognize and describe 3D shapes, slides 7 to 11.
- Straws (20, 220) and modeling clay; interlocking cubes (20, 220), R. No good print stand-in for building 3D shapes (unsure). Source: Guide Support of Make 3D shapes.
- Geoboard and bands, R: 1 (11). Stand-in P: dot paper. Source: Guide Support of Recognize and describe 2D shapes, Draw polygons.
- 2 rulers or geostrips joined with a pin, P card geostrips and a paper fastener: 1 (11). Source: Guide Support of Compare angles, Parallel and perpendicular.
- String with a weight, R: 1 per class. Source: Guide Support of Horizontal and vertical.
Printouts:
- Right-angle checkers, P: 1 (11). Fold any scrap rectangle twice instead of a cut circle (made in Right angles, slide 7, kept for Compare angles and Parallel and perpendicular).
- Shape cards (regular and irregular, card rectangle and house shape), P: 1 set (11). Source: C lines, Right angles, slides 9 and 11; Guide Support.
- Dot paper and squared paper. N, E, S, W wall cards, P. Source: Guide Support of Draw polygons, Turns and angles.
Cutting: flagged: 3D nets and the house shape. Print every shape on a rectangular card; use real boxes, not nets.

#### G2.MD.5 Statistics (6 lessons)
- Linking cubes, R (reused): 20 for towers (1 cube = 1). Stand-in P: card square tiles in a column. Source: C lines, Interpret bar charts, slides 7 and 8.
- Rulers (reused) to read across from the bar. Source: Guide Support and You Do of Interpret bar charts.
- Number tracks in 2s, 5s and 10s, P: 1 set (11). Source: Guide Support of Interpret and Draw pictograms.
- Grid paper P; a printed pictogram frame P; highlighters R. Source: Guide Support of Draw bar charts, Draw pictograms, Two-way tables.
Cutting: nothing flagged.

#### G2.OA.4 Operations and Algebra (2 lessons)
- Base 10 rods and cubes, P (reused): 10 rods, 20 cubes for "cube trains" to 99. Source: C lines, Solve one-step word problems using bar models, slides 7 to 9 ("rods and cubes").
- Blank bar strips mat P (reused); coins P (reused). Source: Guide Support of both lessons.
Cutting: nothing new.

---

### 2. Per strand: prepare once (per student unless noted; class = 11 sets)

| Strand (G2 units) | Prepare once | Reused in |
|---|---|---|
| Counting and Place Value (Place Value) | P: place value counters 10/20/20; base 10 cards 6 flats, 12 rods, 20 cubes; H T O mat; part-whole mat; 0 to 1,000 line strip | Addition and Subtraction, MD B, Money |
| Addition and Subtraction | P: 2 ten frames; write-on number line; bar model strip mat; hundred square | Length, Money, Ops and Algebra, Statistics |
| Multiplication and Division (A, B) | P: counters 30; groups mat (for plates and cups); multiplication chart; number tracks 2s, 3s, 4s, 5s, 8s, 10s. R: linking cubes 30 (stand-in card tiles) | Fractions B, Statistics |
| Fractions, Decimals and Percentages (Fractions A, B) | P: fraction strip set; 0 to 1 line strip; hexagon mat; paper strips (consumable). R: pattern blocks (optional) | Length (fraction of a meter, unsure) |
| Measurement (Length, Mass and Capacity, Money, Time) | P: coin and note cards; paper clock; card square tiles. R: ruler per student (stand-in card ruler); meter stick per group; one demo station for scales and jugs per class | Geometry (rulers), Statistics (rulers) |
| Geometry (Shape) | P: shape cards; card geostrips; folded right-angle checker. R: 3D solids per group; geoboard (stand-in dot paper) | none |
| Statistics and Data (Statistics) | Nothing new beyond cubes or tiles, rulers and number tracks; grid paper | none |
| Operations and Algebra | Nothing new: base 10 cards and bar strip mat | none |

**One G2 card kit per student** (an envelope, 11 per class) holds almost everything: place value counters, base 10 cards, counters, ten frames, coin and note cards, a paper clock, a groups mat and the laminated mats. Real objects stay at a group or teacher station.

---

### 3. Five sample lessons (per student; class = 11 sets)

#### Represent numbers to 1,000 (lessons/g2-represent-numbers-to-1000/)
| Item | Type | Amount (estimate) | Source |
|---|---|---|---|
| Base 10 flats, rods, cubes | P | 6 flats, 12 rods, 20 cubes (class 66, 132, 220) | Slides 7 (548), 12 (327), 21 (573), 22 ("12 rods"); Guide Support "Base 10 and a Hundreds, Tens, Ones chart on the tables" |
| Place value counters (100, 10, 1) | P | 6 / 12 / 10 (class 66, 132, 110) | New (pairs build with counters, J1) |
| Cloth or card to cover pieces | P (blank card) | 1 (11) | C lines, slides 12 and 21 ("Cover some pieces with a cloth") |
| H T O place value chart mat | P | 1 (11) | Guide Support; tool pvchart |
| Part-whole mat | P | 1 (11) | Slides 13 and 19; tool partwhole |
| Site tools | none | none | pvchart, flat, rod, cube, partwhole (`LESSON.tools`) |

#### Add two numbers (across a 10) (lessons/g2-add-two-numbers-across-a-10/)
| Item | Type | Amount (estimate) | Source |
|---|---|---|---|
| Place value counters | P | 6 hundreds, 14 tens, 18 ones (class 66, 154, 198) | C lines, slides 7 to 11 (138 + 124, 243 + 108, 256 + 128, 225 + 147, 456 + 134) |
| Base 10 rods and cubes | P | 10 rods, 20 cubes, Tier 2-3 students only (about 3 sets + teacher) | Tier 2-3 lines, slide 7 ("swap 10 real cubes for a rod") and slide 13 ("Base 10 on the desk"); Guide You Do "Keep base 10 and a chart on the tables" |
| Ten frames | P | 2 (22), You Do 2 | C line, slide 14 |
| H T O place value chart mat | P | 1 (11) | Guide Support; tools pvchart, column |
| Grid paper | P | 1 sheet (11) | Guide You Do |
| Not needed | none | Scale and 526 g / 239 g bags | C line, slide 18: drop (J1) |

#### Multiplication: equal groups (lessons/g2-multiplication-equal-groups/)
| Item | Type | Amount (estimate) | Source |
|---|---|---|---|
| Counters | P | 24 (264) | C lines, slides 7 (3 x 5), 8 (5 x 4), 11 (12), 23 (5 rows of 3, then 1 more in each row: 20) |
| Paper plates | R; stand-in P groups mat | 5 plates (55), or 1 groups mat (11) | C lines, slides 7, 8, 16 ("5 empty plates") |
| Cups | R; stand-in P groups mat | 4 (44) | C lines, slides 10, 15, 21 |
| Play 5 dh coins | P | 6 (66) | C line, slide 15 |
| Word cards (4 groups of 5 ...) | P | 1 set (11) | C line, slide 10 ("Hold up each card"); print from the slide |
| Site tools | none | none | equalgroups, counters, array, coins (`LESSON.tools`) |

#### Unit fractions of a set of objects (lessons/g2-unit-fractions-of-a-set-of-objects/)
| Item | Type | Amount (estimate) | Source |
|---|---|---|---|
| Counters | P | 20 (220); wholes to 20; 30 and 60 are visual only | C lines, slides 7 (12), 10 (15), 18 (20); slides 15 and 22 tagged VA (J1) |
| Paper plates | R; stand-in P groups mat | 5 (55), or 1 groups mat (11) | C lines, slides 7, 10, 13 (5 plates) |
| Base 10 rods and cubes | P | 8 rods, 6 cubes (88, 66) | C lines, slides 9 (84) and 21 (36) |
| Paper bar strips | P | 2 (22) | Guide Support; Tier 2-3 line slide 7 ("Deal 12 real counters into a paper bar") |
| Multiplication chart | P | 1 (11) | Guide Support "a multiplication chart (read down the columns)" |
| Site tools | none | none | counters, equalgroups, barmodel, fractionbar, pv10 (`LESSON.tools`) |

#### Measure in centimeters and millimeters (lessons/g2-measure-in-centimetres-and-millimetres/)
| Item | Type | Amount (estimate) | Source |
|---|---|---|---|
| 30 cm ruler with mm | R; stand-in P 25 cm card ruler | 1 (11) | Guide Support "Real cm/mm rulers"; "Do not miss" (slide pictures are not true size) |
| Object tray: eraser, crayon, straw (95 mm), pencil, ribbon, glue stick, stick | R (from the room) | about 7 objects (77) | C lines, slides 7, 8, 9, 10, 11, 16, 18 |
| Meter stick | R; stand-in P four 25 cm strips | 1 per class (teacher) | C line, slide 9 ("Compare with a meter stick") |
| Big 1 cm card with 10 mm spaces | P | 1 for the board | Guide Support |
| Sticky dots | R (supply) | 1 sheet per class | Tier 2-3 line, slide 22 |
| Site tools | none | none | ruler, numberline, unitmeasure (`LESSON.tools`) |

---

### 4. Where the list shows

Decided by Tim (8 Dec): Materials buttons for lesson, unit and pathway rung; a Materials page in the print pack; replaces the "Support" line; no pop-up.

### Open questions for Tim

1. Real objects: will the school buy the short G2 list (rulers, a meter stick per group, linking cubes, geoboards, 3D solids, one scale and jug station per class), or should the library offer only the printed stand-ins?
2. Should the lesson list show only what the concrete step needs, or also Tier 2-3 extras (ten frames, sticky dots)?
3. Card kits: laminate them once, or print on plain card and reprint each year?

### Method

- Read every G2 lesson's Guide Sheet "Support" line, "Key model" and "You Do" lines (149 of 149 have a Support line), all Concrete and Tier 2-3 lines on main slides (2,838 slides), `LESSON.tools`, and the money denominations on all 5 Money lessons (script).
- Hand-read the five sample lessons slide by slide, plus the 19 other lessons read for J1.
- v2: amounts moved from per pair to per student (11 sets). Type, stand-ins and cutting notes are my judgment.
- Unsure: card ruler accuracy; towers from flat card tiles; whether "fraction of a meter" (Fractions and scales) needs a meter stick per group.

---

## Part 5. Grade 3

### Assumptions and how to read the sources

- **10 students per class** (decision 9). Amounts are **per student** and are **estimates**, sized to the largest problem in the unit that gets a concrete step (Job 1 file, /tmp/w/out/j1-G3.md). **Class total = 11 sets** (10 student sets + 1 teacher demo set), shown in brackets. Per pair = 6, per group of 3 to 4 = 4 (teacher included). Pairs can still share.
- **Type** (decision 8, "assume a teacher has nothing"): **P** = print, from the printable concrete library. **R** = real object, only where printing cannot work, with the closest printable stand-in.
- Reused objects first, then printouts. A P item marked "laminate" is made once and kept for the year.
- **Paper cutter rule:** one card size per sheet, cards touching on a grid (shared cut lines), cut in rows, then columns. Round things print as a circle inside a square cell.
- Source codes. A lesson name means its page lessons/g3-<slug>/index.html.
  - **S**: slide (lesson, slide number).
  - **G**: the lesson's guide note in window.LESSON.guide inside index.html: the "Sheet" note's Support line, the "You Do" note's Independent work line, or a problem's Tier 2-3 access line.
  - **P** (in the Source column): paper, lessons/papers/<slug>/exit.json (item teacher.tier2).
  - **T**: site tool named in window.LESSON.tools, drawn by lessons/player/tools.js (pvchart, pv1, pv10, pv100, base10, array, coins, clock, fractionbar, decimalgrid, geoboard, ruler, scale, jug, grid, coordgrid and others).
  - **N**: added by the new concrete step (not asked for today).
- I found no printable mats or strip sets in the repo (searched file names; unsure). Every printout below needs making once.

### Per unit

#### Place Value (G3.NBT.1 + Autumn Block 1, 17 lessons)
| Item | Type | Per student (class) | Source |
|---|---|---|---|
| Place value counters 1, 10, 100, 1,000 | P | 20 ones, 20 tens, 20 hundreds, 10 thousands (220, 220, 220, 110) | G Represent numbers to 1,000 Support: "Base 10, place value counters and an H \| T \| O chart on the tables."; S Represent numbers to 1,000, slide 13 (counters 100, 10, 1); T pv1, pv10, pv100 |
| Base 10 | P cards; thousand cube R | 10 flats, 20 rods, 20 cubes (110, 220, 220). Thousand cube: 1 per class, stand-in 10 flat cards stacked | S Represent numbers to 1,000, slide 8 (flats, rods, cubes); G Thousands You Do: "Keep a thousand cube ... on show." |
| Mini whiteboards and pens | R; stand-in P laminated blank card | 1 (11) | G Partition numbers to 10,000 Support |
| Counting stick or tape for one floor line | R; stand-in P joined line strips | 1 per class | G Round to the nearest 100 Support: "A 0 to 1,000 counting stick" |
| Th H T O mat (laminate) | P | 1 (11) | G Represent numbers to 10,000 Support: "a Th \| H \| T \| O chart"; T pvchart |
| Number line strips 0-1,000 (100s) and 0-10,000 (1,000s) | P | 1 of each (11 each) | G Number line to 1,000 You Do; G Round to the nearest 1,000 You Do: "Number lines 0 to 10,000 ... on the tables." |
| Digit cards 0-9 | P | 1 set (11) | G Order numbers to 10,000 Support: "number cards" |
| Hundred square; I V X L C card | P | 1 each (11 each) | G Round to the nearest 10 Support; G Roman numerals Support |

Cutting: all straight rows and columns.

#### Addition and Subtraction (G3.NBT.2 + Autumn Block 2, 11 lessons)
| Item | Type | Per student (class) | Source |
|---|---|---|---|
| Place value counters 1, 10, 100 (from Place Value) | P | 20, 20, 10 (220, 220, 110) | S Add two 3-digit numbers - one exchange, slide 7: "Use the counters."; G Support: "Place value counters and an H T O chart." |
| Base 10 (from Place Value) | P | 9 flats, 20 rods, 20 cubes (99, 220, 220) | G Solve addition and subtraction word problems ... bar models, You Do: "Base 10 blocks and a place value chart on the tables." |
| Linking cubes | R; stand-in P card square tiles | 20 (220) | G Efficient subtraction Support: "Blank number lines, cubes and squared paper." |
| H T O mat (back of the Th H T O mat) | P | 1 (11) | P lessons/papers/g3-add-two-4-digit-numbers-one-exchange/exit.json item 1: "Chart on the desk" |
| 1 cm grid paper | P | 1 sheet per lesson (11) | G Add two 3-digit numbers - one exchange, You Do: "... have grid paper" |
| Bar model strips (laminate), blank number lines | P | 1 each (11 each) | G Checking strategies Support: "Bar model cards"; T barmodel, numberline |

Cutting: nothing new; all straight.

#### Area (G3.MD.1, 4 lessons; plus the 3 area lessons filed under Length and Perimeter)
| Item | Type | Per student (class) | Source |
|---|---|---|---|
| Square tiles | P card tiles | 30 (330); largest built: 4 × 7 = 28 | G What is area? You Do: "Squared paper and square tiles on every desk."; G Area as multiplication Support |
| Colored pencils, sticky notes, scissors | R (basic supplies) | 1 set (11) | G Count squares Support; G Distributive and additive area You Do |
| 1 cm squared paper | P | 2 sheets per lesson (22) | G What is area? Support; T grid |
| Multiplication chart 1-12 (laminate) | P | 1 (11), shared with M&D | G Area as multiplication Support |

Cutting: card tiles are the ideal paper cutter job.

#### Multiplication and Division A (G3.OA.1, 11 lessons)
| Item | Type | Per student (class) | Source |
|---|---|---|---|
| Counters | P card counters | 40 (440) | G Multiply and divide by 6 Support: "Counters, plates, a multiplication chart, arrays on grid paper." |
| Paper plates or cups | R; stand-in P groups mat (8 boxes on one A4) | 8 plates (88), or 1 mat (11) | Same line; S Multiply and divide by 6, slide 9 (share 24 into 6 groups) |
| Linking cubes | R; stand-in P card tiles (unsure for towers) | 30 (330) | G Multiples of 3 Support: "cube towers of 3"; G Multiply three numbers Support |
| Egg boxes (optional) | R; stand-in P 2 × 6 grid mat | 2 (22) | G 12 times-table and division facts Support |
| Ten frames | P | 4 (44) | S Multiply and divide by 9, slide 7 ("Each ten frame has 9"); G Support |
| Multiplication chart 1-12 | P | 1 (11) | G 7 times-table and division facts You Do: "Multiplication charts on the tables." |
| Number tracks in 3s, 6s, 7s, 9s, 11s; hundred square | P | 1 set (11) | G Support lines of 6, 7, 9, 11 times-table lessons |

Cutting: flagged: plates are circles; use the groups mat.

#### Multiplication and Division B (G3.OA.2 + Spring Block 1, 17 lessons)
| Item | Type | Per student (class) | Source |
|---|---|---|---|
| Place value counters 1, 10, 100 | P | 25 ones, 20 tens, 10 hundreds (275, 220, 110) | S Multiply a 3-digit number by a 1-digit number, slide 7: "Work out 243 × 4 with place value counters." (12 ones, 16 tens); S Divide a 2-digit number by a 1-digit number (1), slide 9 (51 ÷ 3 gives 21 ones) |
| Base 10 rods and cubes | P | 20 rods, 20 cubes, 10 flats (220, 220, 110) | S Informal written methods for multiplication, slide 7: "Find 24 × 3 with base 10."; G Divide by 10 Support |
| Counters, plates, cubes in 2 colors | P counters; plates R (groups mat P); cubes R (2-color card tiles P) | 40 counters, 8 plates, 20 cubes (440, 88, 220) | G Divide a number by 1 and itself Support; G Correspondence problems Support: "Cubes in two colors" |
| Play QR 100 notes | P note cards | 10 (110) | G Multiply by 100 Support: "plain QR 100 notes" |
| T O sharing mat with 6 rows (laminate) | P | 1 (11) | N (slides 7 to 22 of Divide ... (1) share into 2 to 6 rows); G Support: "a Tens \| Ones chart" |
| Part-whole mat (laminate) | P | 1 (11) | G Divide a 3-digit number by a 1-digit number Support; T partwhole |
| H T O mat, multiplication chart, grid paper | P (from earlier units) | none new | G Multiply a 2-digit number by a 1-digit number Support |

Cutting: two-color tiles: print two single-color sheets, not double-sided.

#### Operations and Algebra (G3.OA.4, 4 lessons)
| Item | Type | Per student (class) | Source |
|---|---|---|---|
| Counters | P | 40 (440) | G Properties of multiplication Support; S slide 7 (turn a 4 × 6 array) |
| Linking cubes | R; stand-in P card tiles | 30 (330) | G Patterns on the multiplication table Support |
| Play QR 1 notes | P | 10 (110) | G Two-step word problems Support |
| Number line 0-50; multiplication chart | P | 1 each (11 each) | G Find the rule in an input-output table Support; G Two-step word problems Support |
| In / Out table mat (laminate) | P | 1 (11) | N (the existing concrete card for Find the rule ..., slide 7, puts counters in an In box and an Out box) |

Cutting: nothing new.

#### Length and Perimeter (G3.MD.2 + Spring Block 2, 15 lessons; includes mass, inches and line plots)
| Item | Type | Per student (class) | Source |
|---|---|---|---|
| Ruler with cm and inch (half and quarter marks) | R; stand-in P 25 cm card ruler (unsure) | 1 (11) | G Perimeter of a rectangle Support; G Measure to the half and quarter inch You Do: "Real inch rulers and pencils on the tables." |
| Meter stick | R; stand-in P four 25 cm card strips taped | 1 per class | G Measure in kilometers and meters Support |
| Kitchen scale, measuring jug, 1 kg bag, 1 L bottle, paper clips | R; stand-in P dial and jug strips | 1 class set (or 1 per group, 4) | G Measure and estimate mass ... You Do: "A scale, a jug and a 1 L bottle at the front."; T scale, jug |
| String and straws (equal lengths) | R; straws stand-in P equal card strips | 1 m string, 12 straws (11 m, 132) | G Perimeter on a grid Support: "string"; G Perimeter of regular polygons Support: "Straws of equal length" |
| Crayons and pencils to measure | R (from the room) | 6 (66) | G Build a line plot from inch measurements Support |
| Square tiles (from Area) | P | 30 (330) | G Area as multiplication Support |
| Card rectangles and shape cards | P | 4 (44) | G Perimeter of a rectangle Support: "rectangles cut from card to trace around" |
| 1 cm grid paper; 1 inch paper strip; 1 km bar in 4 parts | P | 1 each (11 each) | G Perimeter on a grid; G Measure to the half and quarter inch; G Equivalent lengths Support |

Cutting: straight. Flag: a 30 cm ruler does not fit on A4; print 25 cm. Draw other shapes on grid paper, not cut out.

#### Fractions (G3.NF.1 + Spring Block 3, 18 lessons)
| Item | Type | Per student (class) | Source |
|---|---|---|---|
| Fraction strip pieces, cut from card (laminate) | P | 3 wholes each of halves, thirds, quarters, fifths, sixths, eighths, tenths, twelfths; 2 wholes each of sevenths, ninths, elevenths (11 sets) | G Understand the whole You Do: "Fraction strips on the tables."; P lessons/papers/g3-add-two-or-more-fractions/exit.json: "Fraction strips on the table"; N for 7, 9, 11 (folding is not practical) |
| Paper circles; pattern blocks (hexagon, rhombus) | Circles P; blocks R, stand-in P hexagon mat with the parts drawn | 4 circles (44); 1 small tub of blocks per pair (6) | G Understand the whole Support; Tier 2-3 line, slide 10: "Use pattern blocks for C" |
| Fraction wall | P | 1 (11) | G Equivalent fraction families Support: "a fraction wall" |
| Plain paper strips 20 cm long, to fold | P | 5 per lesson (55) | G Fractions on a number line Support: "Paper strips to fold" |
| Number lines 0-1, 0-2, 0-3 (same length) | P | 1 each (11 each) | G Understand improper fractions Support: "a 0 to 3 number line"; G Equivalent fractions on a number line Support: "printed lines of the same length" |
| Part-whole mat (from M&D B) | P | 1 (11) | G Partition a mixed number Support |

Cutting: strips are straight. Flagged: paper circles; fold squares or rectangles instead (unsure for thirds).

#### Decimals (Spring Block 4 + Summer Block 1, 18 lessons, no pathway unit)
| Item | Type | Per student (class) | Source |
|---|---|---|---|
| Place value counters 1, 0.1, 0.01 | P | 10, 20, 20 (110, 220, 220) | G Hundredths on a place value chart Support: "Decimal counters (1, 0.1, 0.01)"; G Tenths on a place value chart Support |
| Play dirham coins (25 dh as 0.25) | P | 10 (110) | G Halves and quarters as decimals Support; G Divide a 1- or 2-digit number by 100 Support |
| 100-bead rack (optional, unsure if the school has them) | R; stand-in P hundred square | 1 per class | G Hundredths as fractions Support |
| O . t h mat (back of the Th H T O mat) | P | 1 (11) | G Partition decimals Support; T pvchart |
| Hundred squares (10 × 10) | P | 1 laminated + 2 paper per lesson (11, 22) | G Hundredths as decimals Support; T decimalgrid |
| Ten frames, 10-part bars, number lines 0-1 and 0-2 in tenths | P | 1 each (11 each) | G Tenths as fractions Support; G Order decimals Support |

Cutting: nothing flagged.

#### Money (G3.MD.3, 7 lessons)
| Item | Type | Per student (class) | Source |
|---|---|---|---|
| Play QR notes | P | 1 × QR 10, 2 × QR 5, 10 × QR 1 (11, 22, 110) | G Calculate with money Support: "Plain QR notes and coins"; S Calculate with money, slide 12 (pays QR 10) |
| Play dirham coins | P | 6 × 50 dh, 6 × 25 dh, 10 × 10 dh, 6 × 5 dh, 10 × 1 dh (66, 66, 110, 66, 110) | S Calculate with money, slide 7 (19 dh + 54 dh); G You Do: "Keep notes, coins and number lines on the tables." |
| Price tags | P | 10 (110) | G Estimate with money Support |
| Riyals and dirhams mat (QR 10, QR 1, 10 dh, 1 dh) | P | 1 (11) | G Compare amounts of money Support |
| Part-whole mat, blank number lines, bar strips, hundred square | P (from earlier units) | none new | G Calculate with money Support; G Solve problems with money Support |

Cutting: notes and tags are rectangles; coins are circles in square cells.

#### Time (G3.MD.4, 5 lessons)
| Item | Type | Per student (class) | Source |
|---|---|---|---|
| Geared clocks | P paper clock and fastener; teacher geared clock R (stand-in large paper clock) | 1 (11) | G Convert between analogue and digital times You Do: "Geared clocks on desks." |
| Timer; real calendar | Timer R; calendar P | 1 each per class | G Hours, minutes and seconds Support; G Years, months, weeks and days Support |
| Day line strip (12-hour above, 24-hour below) | P | 1 (11) | G Convert to the 24 hour clock Support |
| Digital display cards (4 boxes), week strips, months chart, conversion strip | P | 1 set (11) | G Support lines of the 24 hour clock, Years ... and Hours ... lessons |

Cutting: flagged: clock faces. Print each face on a square card, hands as straight strips.

#### Shape (G3.G.1 + Summer Block 4, 8 lessons)
| Item | Type | Per student (class) | Source |
|---|---|---|---|
| Right angle checker (folded paper circle, kept) | P; fold a scrap rectangle twice | 1 (11) | G Identify angles You Do: "Each student has a right angle checker." |
| Angle maker (2 card strips + paper fastener); arrow card on a fastener | P | 1 each (11 each) | G Identify angles Support; G Understand angles as turns Support |
| Straws in 2 lengths | R; stand-in P card strips in 2 lengths | 12 (132) | G Triangles Support |
| Geoboard and bands (or dot paper) | R; stand-in P dot paper | 1 (11) | G Quadrilaterals Support; T geoboard |
| Small mirrors | R; stand-in: fold the shape | 1 (11), or 1 per pair (6) | G Lines of symmetry You Do: "Paper shapes and mirrors on desks." |
| Shape cards, dot paper, grid paper, tracing paper | P; tracing paper R | 1 set; 2 sheets each (11; 22 each) | G Polygons Support; G Complete a symmetric figure Support |

Cutting: flagged: paper circles, arrows and symmetry shapes. Print each on a square or rectangular card.

#### Statistics (G3.MD.5 + Summer Block 5, 4 lessons)
| Item | Type | Per student (class) | Source |
|---|---|---|---|
| Counters for the key | P | 20 (220) | G Interpret charts Support: "counters for the key"; S Interpret charts, slide 7 (key 1 circle = 4) |
| Rulers | R; stand-in P card ruler (reused) | 1 (11) | G Interpret line graphs Support |
| Squared paper, bar model template, paper circles for keys | P | 1 each (11 each) | G Comparison, sum and difference Support; paper circles from the existing concrete card, Interpret charts slide 7 |

Cutting: flagged: paper circles for keys; use card counters.

#### Position and direction (Summer Block 6, 5 lessons; strand inferred: Geometry)
| Item | Type | Per student (class) | Source |
|---|---|---|---|
| Counters; red and green pens | Counters P; pens R (supply) | 2 counters; 1 of each pen (22; 11 each) | G Translate on a grid Support |
| Coordinate grid mat 0-8 with colored axes (laminate) | P | 1 (11) | G Describe position using coordinates Support: "Grids with colored axes"; T coordgrid |
| Arrow cards (left, right, up, down); tracing paper | Cards P (arrow on a square card); tracing paper R | 1 set (11) | G Describe translation on a grid Support; G Translate on a grid You Do |

Cutting: all straight once arrows sit on square cards.

### Per strand: prepare once (per student; class = 11 sets; stand-ins for R items are in the unit tables)

- **Counting and Place Value**: P: place value counters (1, 10, 100, 1,000) and base 10 cards; one double-sided mat (Th H T O / O . t h); number line strips 0-1,000 and 0-10,000; digit cards; hundred square. R: mini whiteboards; one thousand cube per class.
- **Addition and Subtraction**: nothing new; add grid paper, bar model strips, blank number lines; 20 linking cubes R.
- **Multiplication and Division**: P: 40 counters, 4 ten frames, groups mat (for plates or cups), multiplication chart, T O sharing mat, part-whole mat, number tracks, QR 100 notes. R: 30 linking cubes.
- **Fractions, Decimals and Percentages**: P: card fraction strip set, fraction wall, decimal counters (0.1, 0.01), hundred squares, paper strips, number lines in fractions and tenths. R: pattern blocks, 1 tub per pair.
- **Measurement**: P: square tiles (30), coin and note cards, paper clock, day line strip, riyals and dirhams mat. R: ruler per student; meter stick, scale, jug, 1 kg bag, 1 L bottle per class; string and straws; timer.
- **Geometry**: P: folded right angle checkers, angle makers, coordinate grid mat, shape cards, dot and grid paper. R: straws, geoboards, mirrors, tracing paper.
- **Statistics and Data**: counters and rulers (already in the kit); squared paper and bar templates.
- **Operations and Algebra**: counters, multiplication chart (already in the kit); number line 0-50; In / Out table mat.

About 25 kinds of item cover the G3 year; all but about 10 can be printed.

### Five sample lessons (per student; class = 11 sets)

#### 1. Add two 3-digit numbers - one exchange (lessons/g3-add-two-4-digit-numbers-one-exchange)
| Item | Type | Amount | Source |
|---|---|---|---|
| Place value counters 1, 10, 100 | P | 20 ones, 20 tens, 10 hundreds (220, 220, 110); 427 + 355 needs 12 ones | S slide 7 "Use the counters."; G Support "Place value counters and an H T O chart."; T pv1, pv10, pvchart |
| H T O mat | P | 1 (11) | G You Do "Counters and an H T O chart on the tables."; P exit.json item 1 "Chart on the desk" |
| Grid paper | P | 1 sheet (11) | G You Do "... the stickers problem have grid paper" |
| Mini whiteboard (for the Draw step) | R; stand-in P laminated card | 1 (11) | N |

#### 2. Divide a 2-digit number by a 1-digit number (1) (lessons/g3-divide-a-2-digit-number-by-a-1-digit-number-1)
| Item | Type | Amount | Source |
|---|---|---|---|
| Place value counters 10 and 1 | P | 10 tens, 25 ones (110, 275); 51 ÷ 3 needs 21 ones after the exchange | S slides 7 to 9 ("Share the tens. Then share the ones."); G Support "Place value counters, a Tens \| Ones chart and a multiplication chart."; P exit.json "Counters allowed" |
| T O sharing mat with 6 rows | P | 1 (11) | N (slide 22 shares 84 among 6 friends); T pvchart |
| Part-whole mat | P | 1 (11) | S slides 12 to 17 (partition, then divide); T partwhole |
| Multiplication chart | P | 1 (11) | G You Do "multiplication chart on show" |

#### 3. Area as multiplication (lessons/g3-area-as-multiplication)
| Item | Type | Amount | Source |
|---|---|---|---|
| Square tiles | P | 25 (275); largest built: 4 × 6 = 24, slide 8; 5 × 7 and 9 × 6 stay visual | G Support "Square tiles, grid paper, a multiplication chart."; S slides 7, 10, 14 |
| Grid paper | P | 1 sheet (11) | G Support; P exit.json item 2 "let them sketch a rectangle on grid paper" |
| Multiplication chart | P | 1 (11) | G You Do |
| cm ruler | R; stand-in P card ruler | 1 (11), optional | T ruler; S slide 8 (6 cm by 4 cm) |

#### 4. Add two or more fractions (lessons/g3-add-two-or-more-fractions)
| Item | Type | Amount | Source |
|---|---|---|---|
| Card fraction strip pieces | P | 2 wholes each of fifths, sevenths, eighths, ninths, elevenths (11 sets); 14/11 needs 2 wholes | G You Do "Keep fraction strips on the tables."; P exit.json "Fraction strips on the table"; S slides 7 to 23; N for 7, 9, 11 |
| Colored pencils, 2 colors | R (supply) | 2 (22) | G Support "Fraction strips and colored pencils for shading." |
| Number line 0-2 in ninths | P | 1 (11) | S slide 12 (count on 8 ninths from 4/9); T numberline |

#### 5. Calculate with money (lessons/g3-calculate-with-money-us-dollars-cents)
| Item | Type | Amount | Source |
|---|---|---|---|
| Play QR notes | P | 1 × QR 10, 1 × QR 5, 8 × QR 1 (11, 11, 88) | S slide 12 (pays QR 10); G Support "Plain QR notes and coins ..." |
| Play dirham coins | P | 4 × 50 dh, 4 × 25 dh, 6 × 10 dh, 4 × 5 dh, 10 × 1 dh (44, 44, 66, 44, 110) | S slide 7 (QR 3 and 19 dh + QR 1 and 54 dh); P exit.json "Notes and coins on the table."; T coins |
| Riyals and dirhams mat | P | 1 (11) | N (from G Compare amounts of money Support) |
| Part-whole mat, blank number lines, H T O column frame | P | 1 each (11 each) | G Support; S slide 9 (count up on a line), slide 11 (add in columns) |

### Open questions for Tim

1. Real objects: will the school buy the short G3 list (rulers, linking cubes, geoboards, mirrors, one scale and jug set and one meter stick per class), or should the library offer only the printed stand-ins?
2. Should play money include 1 dh and 5 dh coins? The slides use them (19 dh, 54 dh), but they are rare in real life (unsure).
3. One double-sided mat (Th H T O / O . t h) for the whole year, or separate mats per unit?
4. Card kits: laminate them once, or print on plain card and reprint each year?

### Method

- Script scan of all 144 G3 lessons: window.LESSON.tools and the guide notes (Sheet Support line, You Do line, each problem's Tier 2-3 access line) in lessons/<slug>/index.html; exit.json teacher.tier2 lines in lessons/papers/<slug>/; slide text for the largest numbers built in each unit.
- Hand-read the 5 sample lessons slide by slide, and the 53 lessons listed in the Job 1 file.
- v2: amounts moved from per pair to per student (11 sets). Type, stand-ins and cutting notes are my judgment. Where the guide names no object, the item is marked N.
- Not checked: whether sheet.html or extra.html hold any mats (I read the text of 4 sheet.html files and found none); accuracy of printed rulers (unsure).
