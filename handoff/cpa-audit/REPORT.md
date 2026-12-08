# K-3 concrete, visual, abstract audit (S0, for L6)

Read-only report for Tim, 8 Dec 2026. Nothing on the site was changed. Built from main at commit bea2b1f64.

## The short version

- **The concrete and visual wording already exists.** Almost every K-3 problem (about 96%, all slides except the Learn slide) has a "Concrete/visual access" card with a "Concrete (hands-on)" part and a "Visual" part written for that problem, with its own numbers. It lives in `window.LESSON.guideSlides` inside each `lessons/<slug>/index.html` (built by `_gd(support=...)` in `lessons/_kit/lessons.py`). So L6 is mostly moving, trimming and checking these lines, not writing new ones.
- **Today the flow is mostly abstract.** The Steps (`lessons/player/probsteps.js`) take their text from the guide's "How to do it" list (86% to 95% of runs, by grade) and never start with a hands-on build. The card shows open with each problem in K, G1 and G2, but sits under "More help" in G3 (`lessons/player/guide3.js`, line 342).
- **Proposed rule for all four grades:** the new "Build" (concrete) and "See" or "Draw" (visual) lines go in front of the existing SAY/ASK/LOOK and as the first Steps. The existing wording stays as the abstract step. Concrete is teacher-led on Learn, I Do and the first We Do; after that it is "build it if you need to" from a table kit. No concrete step on the exit ticket (assessment); there it is the support button only.
- **Where concrete stops being useful:** reading scales (mL, g, kg, degrees), number-line position and rounding, counting past about 50 in K, past 100 in G1, fact recall above about 5 x 6, kilometers, seconds and 24-hour time, charts and coordinate grids, and anything needing more than about 30 pieces. Number size matters less than expected if place value counters are used in G2 and G3 (4,516 is only 16 counters).
- **Rough split (estimates, unsure):** K and G1: concrete almost everywhere. G2: concrete on early problems in most units, off by default for Mass and Capacity and for Statistics. G3: about 60% of problems get a concrete step; off by default for Length and Perimeter, Time, Statistics, and Position and Direction.
- **The existing support card: merge it into the new flow.** Its Concrete part becomes the concrete step and its Visual part the visual step. When the Concrete switch is off (per class), only the Concrete part comes back, as a "Concrete" button on each problem. Today the card's open or closed state is remembered per device (`awsajPlayer:cvGuide`), not per class, and the "Additional supports" tab in `aplus.js` is built but hidden.
- **The card text needs an edit pass first.** Quality falls with grade. In G2 and G3 some concrete steps use 4-digit numbers (80 in G2, 361 in G3), ask for 60 counters per bag, folding strips into 7, 9 or 11 parts, or a whole-class floor number line (221 G3 problems). In K, 74% of visual steps ask students to draw when the slide already shows the picture. A rough check (unsure) finds 13% to 22% of tool buttons open a different material from the one the text names, and 157 G1-G3 lessons not on a pathway have no tool buttons.

## How this report is laid out

1. Grade sections: Kindergarten, Grade 1, Grade 2, Grade 3. Each covers items 1, 2, 3, 5 and 6 of the brief: groups of lessons, manipulatives and where concrete stops, how the steps fit, worked examples, recommendation and open questions.
2. The existing support card (item 4), across all four grades, with counts, quality and the keep / merge / split recommendation.

The grade sections were written by separate readers working in parallel, so their wording differs a little ("Build it / See it", "Hands / Picture", "Build / Draw"). One set of names should be chosen before L6 (see the open questions).

## Tim's decisions, 8 Dec 2026

These answer the open questions below in this report and in each grade section. Where a grade section's own question is answered here, this list wins.

1. **How far concrete goes when the switch is on:** teacher-led on Learn, I Do and the first We Do. Tim added: "Concrete might also be on exit ticket to have students build or show something as an option ... and then record on paper." So the exit ticket gets an optional build or show step, then students record on paper.
2. **The switch:** "Per class and unit." Each unit has a default (for example on for G2 Fractions, off for G2 Mass and Capacity), and a class can change it.
3. **The old Concrete/visual card:** lift its text into the new steps and retire it: "lift and retire, although if they turn it off it will go back to the support tab/pill." When Concrete is off, the concrete step shows as a support pill on each problem.
4. **Tier 2-3:** "redo Tier 2-3 to change task/work on prerequisite needs to access." It no longer repeats the concrete steps.
5. **Stock:** "assume a teacher has nothing." Every concrete step must work with printouts from a printable concrete library (organized by grade, unit, lesson and intervention pathway), laid out for a paper cutter. See handoff/materials/DRAFT.md.
6. **Class size:** 10 students per class. Amounts are per student, plus 1 teacher demo set.

## Still open for Tim (Job 1)

1. **Names for the two new steps.** The grade sections use "Build it / See it", "Hands / Picture" and "Build / Draw". Suggested: "Build" and "See".
2. **K visual step:** point to the slide picture (no student drawing), or keep drawing as the bridge to paper? Suggested: point, with drawing as a choice in You Do.
3. **Story objects in concrete lines** ("Count out 12 dates", "5 toy birds"): replace with counters plus the story ("These are the dates")? Suggested: yes.
4. **G3 floor number line:** one whole-class routine at the start of the rounding and number line lessons, dropped from the 221 per-problem lines? Suggested: yes.
5. **Possible slips to check:** G1 O'clock and half past, slide 7 answer key (6 or 2).


---

## Part 1. Kindergarten

Site grade K = WRM Year 1. 119 lessons, 2,773 problems on the slides (handoff/player-requests/probsteps_missing.md, K row).

### The short version

1. **K already has almost all of the content.** 4,132 of the 4,136 problem blocks in the K guides carry a written "Concrete (hands-on)" step list and a "Visual" step list (the "Concrete/visual access" card inside `window.LESSON.guideSlides` in each lessons/k-*/index.html). The 4 without one are Learn slides (vocabulary), not problems. So for K the job is moving and trimming, not writing from nothing.
2. **Every K slide problem is already visual.** Each problem slide has a picture (`div.pvis`, an SVG of cubes, ten frames, apples and so on) above the answer boxes. The slide is the visual and abstract step together. The concrete step lives only in the Guide.
3. **Today the concrete step is a side card, not the flow.** It sits after "How to do it", "Teacher words", "ELL access", "Tier 2-3 access" and "Watch for". The same idea is said again in the Tier 2-3 line (2,342 of 4,251 Tier 2-3 lines already name a concrete material, for example "Students build the same tower with real cubes").
4. **Two things need fixing before the steps move to the front:** 74% of the visual steps (3,065 of 4,132) start with "Draw", which is slow for 5 and 6 year olds when the slide already shows the picture; and some concrete steps ask for things a class will not have ("5 toy birds", "8 children stand in it", "6 bug pictures": 66 steps ask for toys, 140 for acting out).
5. **Recommendation:** at K, every I Do and We Do problem gets concrete, then visual, then abstract, led by the teacher. You Do problems get a one-line "Build it first" (students choose). The Exit ticket gets no concrete step (it is an assessment; use the concrete step in the reteach). Warm-up and prerequisite Check boxes keep concrete as a support only (4 minutes is too short). Concrete stops being the default only in about 6 number-line and counting-to-100 lessons (group C).

### What K has now (the starting point)

| Item | Count (all 119 K lessons) | Where |
|---|---|---|
| Problems on the slides | 2,773 | probsteps_missing.md, K row |
| Problems with a Steps button | 2,616 (94%); 2,556 of them from the guide's "How to do it" list, 427 also from the Regenerate engine | same file |
| Guide problem blocks (warm-up and check boxes count twice: they are on 2 slides each) | 4,136: Warm-up 952, Check 714, I Do 250, We Do 494, You Do 1,589, Exit 133, Learn 4 | script over `guideSlides` |
| Blocks with a "Concrete (hands-on)" list and a "Visual" list | 4,132 | `details.gsupport` |
| Concrete lists with 2 or 3 actions | 3,768 of 4,132 (1 action: 48; 4 or 5: 316) | same |
| Visual lists that start with "Draw" | 3,065 (74%); "Write" 173, "Put" 130, "Point" 116 | same |
| Distinct concrete materials per lesson (I Do to You Do) | median 3, maximum 6 (for example Doubles, Count on from any number) | tool kinds in `data-role="concrete"` |
| Speaker-note "WATCH FOR" lines that hold the concrete and visual steps instead of a mistake to watch for | 991 of 2,065, in 81 lessons, cut off with "..." | `window.LESSON.notes` (shown by player.js line 243) |

Note on the existing support (another worker audits it): for PK4 to G2 the Concrete/visual card shows with each problem in the Guide by default; its X is remembered per device, not per class (lessons/player/guide3.js lines 344 to 350). Its tools open virtual manipulatives (lessons/player/tk/*.js): on K, mostly cube and tenframe (715 each) for concrete, dotcards (583) and numberline (516) for visual. Some do not match their words: "Lay 3 sticks on its sides" opens the geoboard (Recognize and name 2D shapes, slide 7).

### The flow I propose for K

| Lesson part | Concrete (hands) | Visual (picture) | Abstract (written) |
|---|---|---|---|
| I Do, We Do | Teacher leads; pairs build with the unit's anchor material | Point to the slide picture; it matches what they built | Existing How to do it, Teacher words, answer boxes |
| You Do | One line: "Build it first if you need to." Tray on the table | The printed picture on the sheet | The sheet |
| Exit ticket | None during the ticket | Printed picture | The ticket; concrete step used in the reteach |
| Warm-up, Check | Support only (button) | Printed picture | The boxes |

With the Concrete switch off, the "Hands" step leaves the flow and shows as a Concrete support button on that problem (Tim, 7 Dec, SPED_ELL_DECISIONS.md line 613 onward).

### By kind of lesson

#### A. Counting, comparing and ordering within 10 and 20 (27 lessons)
Units: K.CC.1 Place Value within 10 (WRM Autumn Block 1, 15 lessons) and K.CC.2 Place Value within 20 (Spring Block 1, 12 lessons). Strand: Counting and Place Value.

**1. Which problems.** All I Do, We Do and You Do problems: concrete, visual, abstract. The numbers are 0 to 20, and the whole point at K is one object, one number. Concrete is the core skill here, not an extra.

**2. Materials.** Anchor: two-color counters and ten frames (Autumn 1); two ten frames plus a 20-bead string (Spring 1); cubes for towers when comparing (Compare numbers, slides 7 to 16). Printouts: ten frame card, number tracks 0 to 10 and 0 to 20, number cards (lessons/cards/master.pdf has 0 to 20 and <, =, >). Concrete stays useful all unit (largest amounts: 10 cubes, 19 counters).

**3. How it fits.** The slide already shows the objects. Example: Count objects (lessons/k-count-objects/index.html, slide 7, I Do).

- Existing guide line (lessons/guide3/k-count-objects.json, slide 7): SAY "Let's count the cubes and touch each one." ASK "How many cubes in total?" LOOK "The last number is 6, so 6 in total."
- Existing How to do it (feeds Steps): "Start at 1. Touch each cube once: 1, 2, 3, 4, 5, 6. The last number is 6. Say: “There are 6 in total.”"
- New in front: **HANDS:** "Put 6 cubes in a line. Move each one as you count it." **PICTURE:** "Now point to each cube on the slide. Count again." Then the existing SAY, ASK and LOOK, unchanged. (The existing card's visual step is "Draw a dot for each of the 6 cubes on a ten frame". At K, drop the drawing: the slide picture is the visual.)

#### B. Addition and subtraction within 10 and 20 (28 lessons)
Units: K.OA.1 Addition and Subtraction within 10 (Autumn Block 2, 17), K.OA.2 Addition and Subtraction within 20 (Spring Block 2, 5 on the pathway plus 5 with no strand: Add ones using number bonds, Find and make number bonds to 20, Near doubles, Subtract ones using number bonds, Related facts, all Addition and Subtraction (inferred)), and the custom lesson Add and subtract within 5 written vertically (also K.OA.2).

**1. Which problems.** All: concrete, visual, abstract. Totals stay at 20 or below (the largest concrete amount is 20 counters, Spring 2). Part-whole, take away and difference are the actions the slide pictures show as a frozen moment; the hands make the action visible.

**2. Materials.** Anchor: two-color counters, two ten frames and a laminated part-whole mat. Also a cup to hide a part (Find a part, guide Sheet > Support) and cubes in 2 colors for difference (Subtraction - finding the difference, slides 7 to 12: "Snap off the extra cubes"). Printouts: part-whole mat, ten frame, +, − and = cards, number track 0 to 20.

**3. How it fits.** Example: Doubles (lessons/k-doubles/index.html, slide 8, I Do).

- Existing guide line: SAY "Let's double 4: 2 rows of 4." ASK "What is double 4?" LOOK "Double 4 is 8. (4 + 4 = 8)"
- Existing How to do it: "Count the top row: 4. Count the bottom row: 4. The same. Count all: 8. Write 8."
- New in front: **HANDS:** "Make a row of 4 red cubes. Make a row of 4 blue cubes under it. Count all." **PICTURE:** "Find the 2 rows on the slide. Are they the same?" Then the existing lines.

The new HANDS line is the existing concrete step, shortened (it said "Match them in pairs. Count all: 8."). Fix the story-object asks in this group: Subtraction - take away (How many left), slides 7 to 14, asks for "5 toy birds", "8 children stand in [a hoop]" and "10 toy cars". At K, say "counters" and let the story stay on the slide: "Put 5 counters. They are the birds."

#### C. Place value to 50 and to 100 (13 lessons)
Units: K.NBT.1 Place Value within 50 (Spring Block 3, 8) and K.NBT.2 Place Value within 100 (Summer Block 4, 3 on the pathway, plus Compare numbers with the same number of tens and Compare any two numbers, Counting and Place Value (inferred)).

**1. Which problems.** Tens and ones problems (Count by making groups of tens, Groups of tens and ones, Partition into tens and ones, Tens to 100, both Compare lessons): concrete, visual, abstract, with bundles of straws first, then base 10 rods. Counting along a line and estimating on a line (The number line to 50 and to 100, Estimate on a number line to 20 and to 50, Count from 50 to 100, and the counting-by-ones problems in Count from 20 to 50): **visual, then abstract** by default. Their concrete steps are a floor walk ("Lay number cards 80 to 90 in a row on the floor... Walk along", The number line to 100, slide 7) or a big build ("Build 95 with 9 rods and 5 cubes", Count from 50 to 100, slide 8). Do the floor walk once in the I Do; keep the rest as the Concrete support button.

**2. Materials.** Bundles of 10 straws with bands (up to 5 per pair in Spring 3, up to 10 in Summer 4), base 10 rods and unit cubes, tens and ones mat, part-whole mat, hundred square, number lines 0 to 50 and 0 to 100. **Concrete stops being useful** when students count by ones past about 30, and for placing numbers on a line.

**3. How it fits.** Example: Partition into tens and ones (lessons/k-partition-into-tens-and-ones/index.html, slide 7, I Do).

- Existing guide line: SAY "Let's partition 47." ASK "What are the parts?" LOOK "40 and 7"
- Existing How to do it: "Build 47: 4 rods, 7 cubes. Move the tens to one part: 40. Move the ones to the other part: 7. Say the stem."
- New in front: **HANDS:** "Put 4 rods and 7 cubes in the whole. Slide the rods to one part. Count in tens: 10, 20, 30, 40." **PICTURE:** "Point to the 4 rods on the slide, then the 7 cubes." Then the existing lines. Here the How to do it already starts with a concrete action ("Build 47"), so the new HANDS step replaces that first How line rather than repeating it.

#### D. Shape, position and direction (13 lessons)
Units: K.G.1 Shape (Autumn Block 3, 6 lessons, plus the custom lessons Compose shapes from smaller shapes and Build and draw shapes) and K.G.3 Position and Direction (Summer Block 3, 5).

**1. Which problems.** All: concrete, visual, abstract. At K, naming a shape without touching it is the most common gap. Abstract here means naming, circling or writing the number of sides.

**2. Materials.** 3-D solids and everyday objects, a feely bag, shape tiles, sticks to lay on sides, hoops, play dough (Recognize and name 2D shapes, slides 12, 24, 25). Position: shape tiles, a 6-square track, left and right cards, a toy car. Concrete stays useful all through.

**3. How it fits.** Example: Recognize and name 2D shapes (lessons/k-recognise-and-name-2d-shapes/index.html, slide 7, I Do).

- Existing guide line: SAY "Let's count the sides of this shape." ASK "What is the name of this shape?" LOOK "3 sides · triangle"
- Existing How to do it: "Trace each side: 1, 2, 3. Write 3. 3 straight sides: a triangle. Circle triangle."
- New in front: **HANDS:** "Hold a triangle tile upside down. Lay a stick on each side. Count the sticks: 3." **PICTURE:** "Trace each side of the shape on the slide with your finger." Then the existing lines.

Position lessons need shorter concrete wording. Describe position - left and right, slide 7, has a 5-sentence concrete step ("Hold up both hands, backs to you. The thumb and finger that make an L is the left hand..."). Teach the L-hand trick once in the I Do, then the HANDS line is just "Put the triangle tile on your left side."

#### E. Measurement: length, mass, capacity, sorting (11 lessons)
Units: K.MD.1 Length and Height (Compare lengths and heights, Sort into categories, plus Measure length using objects and Measure length in centimetres, Measurement (inferred)) and K.MD.2 Mass and Volume (Spring Block 5, 7 lessons).

**1. Which problems.** All: concrete, visual, abstract. Here concrete means really measuring, and the slides cannot do that.

**2. Materials.** Cubes and paper clips as units, 15 cm rulers, a balance per group, same-size cups, a jug, a rice or water tray. The Sheet > Support lines name them (Compare mass: "A balance scale, interlocking cubes, an apple, a ball, a book, a crayon").

**3. How it fits.** Watch out: in Compare mass the existing concrete step is not a measurement. Slide 7 says "Build a tower of 5 cubes for the apple and 7 cubes for the orange... The taller tower has more cubes: the orange is heavier." That turns a mass problem into a counting problem. The real concrete step is already written, but hidden under "More ideas": "Hold a real apple and orange in two hands: which hand goes down?" Only 2 of the 25 concrete steps in that lesson use the balance (slides 16 and 18).

- Existing guide line (lessons/guide3/k-compare-mass.json, slide 7): SAY "Let's compare the apple and the orange." ASK "Is the apple heavier or lighter?" LOOK "lighter"
- New in front: **HANDS:** "Put the apple on one side of the balance and the orange on the other. Which side goes down?" (If there is no fruit, use any 2 classroom objects, then balance each with cubes.) **PICTURE:** "On the slide, the apple balances 5 cubes and the orange 7." Then the existing How to do it ("Count the apple cubes: 5. Count the orange cubes: 7. 5 is fewer. Circle lighter.").

#### F. Equal groups and fractions (17 lessons)
Units: K.OA.3 Multiplication and Division (Summer Block 1: Count in 10s, Make doubles on the pathway; Count in 2s, Count in 5s, Recognize equal groups, Add equal groups, Make arrays, Make equal groups (grouping and sharing) with no strand, Multiplication and Division (inferred)) and Summer Block 2 (8 lessons on a half and a quarter, Fractions, Decimals and Percentages (inferred)).

**1. Which problems.** Sharing, grouping, arrays, halves and quarters of shapes and of 4 to 20 objects: concrete, visual, abstract. Counting in 2s, 5s and 10s up to 20 or 50: concrete for the first problems (counters in pairs, hands, bundles), then visual (hundred square, number line), then abstract. Past 50, visual then abstract.

**2. Materials.** Counters (up to 30 counters and 40 cubes in Summer 1), paper plates, hoops, an array mat, a hundred square. Fractions: paper shapes to fold (used up), counters with 2 or 4 plates.

**3. How it fits.** Example: Make equal groups - sharing (lessons/k-make-equal-groups-sharing/index.html, slide 7, I Do).

- Existing guide line: SAY "Let's share 8 candies between 2 plates." ASK "How many candies does each plate have?" LOOK "4"
- Existing How to do it: "Give 1 sweet to each plate. Cross off 2 candies. Again and again until none are left. Count 1 plate: 4. Check the other plate: 4."
- New in front: **HANDS:** "Put 2 paper plates and 8 counters. Say “one for you, one for you” until none are left." **PICTURE:** "On the slide, cross off the candies 2 at a time as we share." Then the existing lines.

Small wording fix: the How to do it says "sweet" in one line and "candies" in the next (slide 7). Use one word (US: "candy").

#### G. Money and time (10 lessons)
Units: Summer Block 5 Money (Unitising, Recognize coins (dirhams), Recognise notes (QR riyals), Count in coins (dirhams); Measurement (inferred)) and K.MD.4 Time (Summer Block 6: Before and after, Days of the week, Months of the year on the pathway, plus Hours, minutes and seconds, Tell the time to the hour, Tell the time to the half hour).

**1. Which problems.** All: concrete, visual, abstract. Coins and clocks are physical objects, so concrete is natural. Days and months use cards to order, which is concrete for sequence.

**2. Materials.** Play dirham coins (1, 5, 10, 25, 50 dh) and riyal notes (QR 1, 5, 10, 50), cubes to show value (Recognise notes, slide 7), a demo clock and pupil clocks, day and month cards, a timer. Full amounts per unit are in j2-K.md.

**3. How it fits.** Example: Tell the time to the hour (lessons/k-tell-the-time-to-the-hour/index.html, slide 7, I Do).

- Existing guide line: SAY "Let's read 3 o’clock." ASK "What time is it?" LOOK "3; 3"
- Existing How to do it: "Point to the long hand: 12. Point to the short hand: 3. Write 3 and 3."
- New in front: **HANDS:** "Set your clock: long hand to 12, short hand to 3." **PICTURE:** "Find the short hand on the slide. Follow it to the number." Then the existing lines.

### Worked examples

#### Example 1: Number bonds to 10, slide 10 (We Do)
lessons/k-number-bonds-to-10/index.html, slide 10. Slide: "Find the missing part of 10" (a ten frame with 2 red, a part-whole model with 10 and 2). Anchor material for the unit: ten frame card and two-color counters.

1. **Concrete (new, from the existing card):** Teacher: "Put 2 red counters on your ten frame." Pairs do it. "Fill the empty squares with yellow. Count the yellow." Pairs count 8.
2. **Visual (new):** Teacher points to the slide: "Here is our frame. Point to the empty squares. Count them with me: 8."
3. **Abstract (existing, unchanged):** SAY "Let's find the missing part of 10." ASK "How many more to make 10?" LOOK "8. 2 + 8 = 10". How to do it: "The whole is 10. One part is 2. Count the empty squares: 8. Write 2 + 8 = 10." Teacher words: “The whole is 10. One part is 2. How many more to make 10?”

#### Example 2: Subtraction - take away (How many left), slide 7 (I Do)
lessons/k-subtraction-take-away-how-many-left/index.html, slide 7. Slide: "5 birds. 3 fly away. Write how many are left."

1. **Concrete (new, rewritten from "First: put out 5 toy birds (or counters). Then: move 3 away into a cup."):** "Put 5 counters. They are the birds. Move 3 into the cup: they fly away. Count the ones left: 2."
2. **Visual (new):** "On the slide, 3 birds are crossed out. Point to the birds that are left. Count them: 2."
3. **Abstract (existing, unchanged):** SAY "Let's count the birds that fly away." ASK "What is the number sentence?" LOOK "5 − 3 = 2. 2 birds are left." How to do it: "First there were 5 birds. Then 3 flew away: they are crossed out. Count the birds left: 2. Write 5 − 3 = 2." Teacher words: “5 take away 3 is equal to 2. The whole, 5, comes first because we start with it.”

#### Example 3: Understand 11, 12 and 13, slide 8 (I Do)
lessons/k-understand-11-12-and-13/index.html, slide 8. Slide: "Write the number. 1 ten and 2 ones is □□."

1. **Concrete (new, from the existing card):** "Fill one ten frame with 10 cubes: 1 ten. Put 2 cubes on the second frame: 2 ones. Say “10”, then count on: 11, 12."
2. **Visual (new):** "On the slide, point to the full frame: 1 ten. Point to the 2 on the other frame: 2 ones."
3. **Abstract (existing, unchanged):** SAY "Let's write the number." ASK "What is 1 ten and 2 ones?" LOOK "12". How to do it: "Say “1 ten and 2 ones.” Write 1 for the ten. Write 2 for the ones." Teacher words: “1 ten and 2 ones. Which digit is the ten?”

### Recommendation for K

1. **Promote, do not rewrite.** Build the K Hands and Picture steps from the existing Concrete (hands-on) and Visual lists. Put them in the Guide before "How to do it", and in Steps as Step 1 "Build" and Step 2 "See", before the steps that come from How to do it. Leave SAY, ASK, LOOK, How to do it and Teacher words as they are.
2. **Trim to K size.** HANDS: at most 2 short sentences, ending on the number the slide asks for. PICTURE: point to the slide picture; do not ask K students to draw (74% of visual steps do now). Keep drawing for the teacher in I Do, or as a choice in You Do.
3. **One anchor material per unit.** Name it in the unit materials list (see j2-K.md) and use it for most problems. Today a lesson uses 3 different materials (median), up to 6.
4. **Standard objects only.** Replace "toy", "real" and "paper [thing]" asks with counters or cubes plus the slide's story ("They are the birds"). Keep the real objects where they are the point: measurement (balance, rulers), shapes (solids), money (play coins), time (clocks).
5. **Where concrete is not the default.** Exit ticket (assessment), Warm-up and Check (time), and the number-line, estimate and counting-past-50 problems in group C. There the concrete step is the support button.
6. **Clean the duplicates when moving.** The Tier 2-3 line often repeats the concrete step ("Students build the same tower with real cubes"); once Hands is in the flow, the Tier 2-3 line can say what to do if the student still cannot do it. Also fix the 991 speaker-note "WATCH FOR" lines that hold the concrete and visual steps instead of a mistake (81 lessons).

### Open questions for Tim

1. For You Do at K, should the concrete step be teacher-led for the first ★ problem (then "build it first if you need to"), or only a choice for students from the start?
2. Is it OK that the K visual step is "point to the slide picture", with no student drawing? This saves a lot of time, but some teachers may want the drawing as a bridge to paper.
3. Measurement: do classrooms have one balance per group (about 4 per class)? If not, the Compare mass concrete step has to be a teacher demo plus cube towers (unsure what stock there is).
4. Should the Concrete switch at K default to on and be hidden (K always concrete), or work the same as G1 to G3?
5. The concrete card today is remembered per device, not per class (guide3.js, `awsajPlayer:cvGuide`). The new switch is per class: is it fine to retire the old device setting?

### Method

- Script scan (python3 -I) of all 119 K lessons: parsed `window.LESSON` in lessons/k-*/index.html (notes, guide, guideSlides, tools), the `<section data-sec>` slides, lessons/guide3/k-*.json and lessons/papers/k-*/*.json. Counted problem blocks, Concrete and Visual lists, their tool kinds, first verbs, lengths, toy and acting asks, Tier 2-3 lines and note lines. Steps counts are from handoff/player-requests/probsteps_missing.md (not re-run). Strand and unit from /tmp/w/shared/k3_lessons.json; for the 31 lessons with no strand I used the WRM block and marked the strand "(inferred)".
- Hand-read 23 lessons across all 14 WRM blocks and the custom lessons (I Do, We Do and some You Do slides with SAY, ASK, LOOK, How to do it, Concrete and Visual), including the example lessons above, plus Part-whole model, Find a half of a quantity, Describe position - left and right, Compare any two numbers, Tens to 100, Count from 50 to 100 and Add and subtract within 5 written vertically. Also read lessons/player/PROBSTEPS.md, guide3.js lines 340 to 460, and lessons/cards/.
- Unsure: whether the speaker notes panel (player.js line 243) is shown to teachers in the current A+ player; whether the "storymat" tool named in many take-away steps is built (its data says `"planned": true`).

---

## Part 2. Grade 1

Grade 1 on the site = WRM Year 2. 128 lessons (75 on a pathway, 53 optional steps with no strand; those are grouped here by their WRM block and the strand is marked "(inferred)").

### Summary
- G1 numbers stay at or below 100 in almost every problem (the exception is Count on to 120). So base 10, ten frames, counters and coins can show nearly every G1 problem. The limit in G1 is class time and handling, not number size.
- Every G1 problem slide already has a written concrete step and a visual step. They sit in a closed "Concrete/visual access" panel inside the lesson guide (2,749 panels across 128 lessons). The new flow can mostly promote these lines, shortened, into the main flow. Little needs writing from nothing.
- The slides themselves are already the visual step for most problems (62% to 95% of problem slides have a picture, depending on the unit). The gap is the abstract-only slides (no picture), mostly in Addition and Subtraction, and the You Do slides, which hold 3 problems on one slide.
- Steps today start at the picture or the equation, never at the hands-on build, and sometimes draw a different model from the card (number line hops on a ten frame card).
- Recommendation: concrete + visual + abstract by default for every G1 unit, with the concrete step led by the teacher on I Do and the first We Do problem, and "on the table" (students build if needed) for the rest. Concrete becomes a one-time demo for scale reading (mL, g, kg, °C), number line position and numbers beyond 100.

### What every G1 lesson already has (baseline)

| Layer | Where | What it does now |
|---|---|---|
| Slide | lessons/<slug>/index.html | The problem, usually with a drawn model (ten frames, base 10, coins, clock). This is already the visual step. |
| Steps | lessons/player/probsteps.js; text comes from the guide's "How to do it" list in window.LESSON.guideSlides (source 3 in lessons/player/PROBSTEPS.md) unless the Regenerate engine rebuilds the problem (source 1) | Short steps with a picture (hops, base 10, groups, clock). Visual and abstract only. |
| Guide lines | lessons/guide3/<slug>.json | One SAY, one ASK, one LOOK FOR (right, mistake) per slide. |
| Concrete/visual access | window.LESSON.guideSlides, h5 "Concrete (hands-on)", "Visual", "Teacher words" | Closed panel per problem slide. Present in all 128 lessons. In 76 lessons each part also has a tool button (class "gstool", data-role "concrete" or "visual"); in 52 lessons (mostly optional steps: money, times tables, g/kg/L/mL, time to 5 minutes, thirds) the text is there but no tool buttons. Another worker audits this support. |
| Support line | window.LESSON.guide["Sheet"], "Support" | One line of materials per lesson, e.g. "Ten frames (2 per student), 2 colors of counters, a 0 to 20 number line, a part-whole mat." (Add by making 10). Present in all 128. |
| Cards | lessons/<slug>/cards.html | 3 to 10 pages of "No writing access cards" per lesson; 121 of 128 include the same 0 to 9 digit cards. |

Problem slides with a picture, by WRM block (script count): Autumn 1 Place value 77%, Autumn 2 Addition and subtraction 62%, Autumn 3 Shape 95%, Spring 1 Money 71%, Spring 2 Multiplication and division 66%, Spring 3 Length 65%, Spring 4 Mass and capacity 74%, Summer 1 Fractions 93%, Summer 2 Time 80%, Summer 3 Statistics 92%, Summer 4 Position 92%.

### By group of lessons

#### A. Counting and place value to 100 (Autumn Block 1, 16 lessons; plus Count on to 120)
1. **C + V + A:** Numbers to 20, Count objects to 100 by making 10s, Recognize tens and ones, Use a place value chart, Partition and Flexibly partition numbers to 100, Expanded form, Compare objects, Compare numbers, Order objects and numbers, Count in 2s, 5s and 10s, Count in 3s. All numbers fit in 10 rods and 9 cubes. **V + A, with one concrete demo:** 10s on the number line, 10s and 1s on the number line, Estimate numbers on a number line (position on a line is the idea, so the line is the model; a 100 bead string or a floor line once per lesson, then the drawn line), Write numbers to 100 in words (a language task), Count on to 120 past 100 (bundles of straws work as a teacher demo, 12 bundles, but not for every pair).
2. **Materials:** base 10 rods and cubes, ten frames, straw bundles, place value (Tens | Ones) mat, part-whole mat, digit cards, hundred square, 0 to 100 line, 100 bead string (added). Concrete stops being useful at hundreds: the guide itself says so in Related facts slide 20: "400 would be 40 rods: far too many."
3. **Fit (Recognize tens and ones, lessons/g1-recognise-tens-and-ones/index.html, slide 8, "Write the number", picture of 4 rods and 7 cubes).** Existing guide3: SAY "Tens first, then ones." ASK "How many tens are there?" Existing Steps (How to do it): "Touch each rod: 10, 20, 30, 40. Count on the cubes: 41 ... 47. Write 47." New lines in front:
   - Build it (concrete): "Build 47: 4 rods and 7 cubes. Touch each rod: 10, 20, 30, 40. Then the cubes: 41 to 47." (from the panel's Concrete line, shortened)
   - See it (visual): "Look at the picture. Is it the same as your build?" (the slide picture is the visual)
   - Then the existing SAY, ASK and Steps.
   The lesson already shows the visual on 7 of 10 problem slides; Learn slide 6 shows rods and cubes.

#### B. Addition and subtraction within 20 (Autumn Block 2: Bonds to 10, Fact families, Related facts, Add by making 10, Add three 1-digit numbers, Add to the next 10, Add across a 10, Subtract across 10, Subtract from a 10, Compare number sentences, Missing number problems; plus Solve one-step word problems within 20 using bar models)
1. **C + V + A for every problem.** This is the strongest place for concrete in G1. The panel lines are already good: "Put 8 red counters on a ten frame and 5 blue on another. Move 2 blue to fill the first frame." Bar model word problems use cube towers: "Make a cube tower of 15: the whole. Break off 6 cubes." (lessons/g1-solve-one-step-word-problems-within-20-using-bar-models, slide 8).
2. **Materials:** 2 ten frames per student, two-color counters (20 per pair), linking cubes in 2 colors, part-whole mat, 0 to 20 number line, rekenrek (Subtract across 10 support line), bonds to 10 strip. Concrete stays useful the whole unit.
3. **Fit (Add by making 10, slide 10, "Complete the sentence. 9 + 7 is the same as 10 + ___", no picture on the slide).** Existing guide3: SAY "Make 10 from the bigger number." ASK "9 + 7 is the same as 10 plus what?" Existing Steps: "How many fill the 10? How many are left? Write the number left." New lines in front:
   - Build it: "Put 9 and 7 on two ten frames. Move 1 to fill the first frame: 10 and 6." (panel line)
   - See it: "Draw it: 7 is 1 and 6. Write 10 + 6." (panel Visual line; this slide needs a drawn part-whole or two ten frames added, because it has none)
   - Then the existing SAY, ASK, Steps.
   38% of problem slides in this block have no picture (sentence, True/False, missing number). Each needs a visual added in front.

#### C. Addition and subtraction with 2-digit numbers (10 more 10 less, Add and subtract 1s, Add and subtract 10s, Bonds to 100 (tens), Add and Subtract two 2-digit numbers across or not across a 10, Subtract a 1-digit number across a 10, Mixed addition and subtraction)
1. **C + V + A** on I Do and We Do. Base 10 on a Tens | Ones mat is the concrete model; the drawn sticks and dots are the visual; the column is the abstract. For You Do, concrete "on the table".
2. **Materials:** base 10 (10 rods, 20 cubes per pair), Tens | Ones mat, ten frame (exchange), hundred square, 0 to 100 line. Concrete stays useful up to 100. It gets slow on mixed problems with 4 numbers, so one build per slide.
3. **Fit (Add two 2-digit numbers across a 10, slide 9, "Use base 10. Find 38 + 24", picture of base 10).** Existing guide3: SAY "Ask yourself if you need to swap." ASK "Do the ones make 10 or more?" Existing Steps: "Ones: 8 + 4 = 12. Exchange: 1 ten and 2 ones. Tens: 3 + 2 + 1 = 6. Write 62." New in front: Build it "Build 38 and 24 on a tens and ones mat. Push the ones together: 12. Swap 10 cubes for 1 rod." See it "Ring 10 ones in the picture. Draw them as 1 new rod."

#### D. Multiplication and division (Spring Block 2, 14 lessons, mostly optional; plus The 5 times table, The 5 and 10 times tables, Use arrays from Spring Block 1)
1. **C + V + A** for equal groups, sharing, grouping, doubling and halving, odd and even, 2, 5 and 10 times tables up to 12 groups. The panel already uses plates and counters ("Deal 1 to each plate, then go around again", Make equal groups (sharing), slide 7) and towers of cubes. **V + A** only where the panel asks for 100 loose items: Divide by 10 slide 22 "Count out 100 cubes" should become 10 rods.
2. **Materials:** counters, paper plates, linking cubes (towers of 2, 5, 10), ten frames, number lines in 2s, 5s and 10s, array mat or grid paper, 5 dh and 10 dh coins. Concrete stops being useful above about 30 loose items (Divide by 5 slide 19 uses 45 counters).
3. **Fit (The 2 times table, slide 9, "Count the shoes. Write the fact", picture of 7 pairs).** Existing guide3: SAY "One finger for each pair." ASK "How many pairs are there?" Existing Steps: "Count the pairs: 7. Count in 2s: 2, 4 ... 14. Write 7 × 2 = 14." New in front: Build it "Make 7 pairs of cubes. Count in 2s: 2, 4, 6 ... 14." See it "Ring each pair of shoes in the picture."

#### E. Money (Spring Block 1: Count money, Notes and coins, Choose notes and coins, Make the same amount, Compare amounts, Calculate with money, Make QR 1, Find change, Two-step problems; Measurement (inferred))
1. **C + V + A** for every problem: play dirham coins and riyal notes are the concrete, the coin picture is the visual. Find change uses exchange ("Swap QR 1 for 10 coins of 10 dh", slide 8), which works by hand. Two-step problems go V + A on You Do (more than 5 coins and 2 steps).
2. **Materials:** play coins (1, 5, 10, 25, 50 dh) and notes (QR 1, 5, 10, 50), coin value cards, price tags, hundred square, number tracks in 5s and 10s, 100 bead string (Find change support line). Concrete stops being useful when a slide shows many coins and notes at once (counting the money already on the picture is quicker).
3. **Fit (Count money, dirhams, lessons/g1-count-money-pence-us-dollars-cents, slide 8, "How much money?", picture of coins).** Existing guide3: SAY "Start with the coin worth the most." ASK "Which coin is worth the most?" Existing Steps: "Order: 10, 10, 10, 5, 1. Count 10, 20, 30. Then 35, 36. 36 dh." New in front: Build it "Take the same coins. Put them in a line, the coin worth the most first." See it "Point to each coin in the picture and say the running total."

#### F. Fractions (Summer Block 1, 15 lessons)
1. **C + V + A** for halves, quarters, thirds and three quarters of shapes (fold paper) and of amounts (counters on plates, up to 24). **V + A** for Count in fractions up to a whole and Unit or Non-unit fractions when the parts are 5 or more: the panel says "Fold a paper strip into 5 equal parts" (Recognize a quarter, slide 11), which G1 students cannot do. Use printed fraction strips instead (still concrete, no folding).
2. **Materials:** paper squares, circles and strips to fold (used up), scissors, counters, 4 plates per pair, printed fraction strips (1, 2, 3, 4 parts), fraction circles, bar mats with 2, 3 and 4 boxes.
3. **Fit (Recognize a quarter, slide 7, "Write the fraction that is shaded").** Existing guide3: SAY "Let's check the parts are equal, then count them." ASK "How many equal parts are there?" Existing Steps: "Check: the 4 parts are equal. Count the equal parts: 4. Count the shaded parts: 1. Write 1 over 4." New in front: Build it "Fold a paper circle in half, then in half again. Open it. Lay the parts on top of each other: same size? Color 1." See it "Find the fold lines in the picture. Number the parts 1 to 4."

#### G. Measurement: length, mass, capacity, temperature (Spring Blocks 3 and 4, 14 lessons)
1. **Concrete once per lesson, then V + A per problem.** The problem is usually reading a scale in a picture (Measure in milliliters slide 9: read 35 mL). Pouring real water for every problem is slow and wet. A real demo on I Do 1 (pour, weigh, measure) and then the picture is the better G1 flow. **C + V + A per problem** for nonstandard units and comparing: Measure length with cubes, Compare mass (balance and cubes), Compare volume and capacity, Compare and order lengths. Four operations with length, mass and capacity: V + A (bar model), concrete only for the first problem.
2. **Materials:** same-size linking cubes, cm rulers, meter stick, paper strips, balance scale, gram and kg weights (or 1 kg rice bags), measuring jugs and beakers, water or rice, thermometer. Concrete stops at reading a given scale value.
3. **Fit (Measure in milliliters, slide 9, "Read the volume", picture of a beaker at 35 mL).** Existing guide3: SAY "Count the jumps from 30 to 40." ASK "What is each small line worth?" Existing Steps: "Count the lines from 30 to 40. Each is 5. Write 35 mL." New in front (visual only, because the concrete demo was on slide 7): See it "Turn the beaker into a number line standing up: 30 at the bottom, 40 at the top. Count in 5s." The panel's line "Pour water into a real beaker with an mL scale" stays as the one demo on I Do 1.

#### H. Time (Summer Block 2, 7 lessons)
1. **C + V + A** for o'clock, half past, quarter past and to, telling time to 5 minutes: a pupil clock is the concrete and the clock picture is the visual. **V + A** for Hours in a day and Minutes in an hour beyond the first problem (the panel's "Make a train of 24 cubes" is fine once).
2. **Materials:** geared demo clock, pupil clocks (1 per student), digital time cards, 0 to 60 number line in 5s, day strip.
3. **Fit (O'clock and half past, slide 8, "Draw the hands. Show 4:30").** Existing guide3: SAY "The minute hand goes to 6." ASK "Where is the hour hand at 4:30?" Existing Steps: "Read 4:30: half past 4. Draw the long hand to 6. Draw the short hand between 4 and 5." New in front: Build it "Set your clock to 4 o'clock. Turn the long hand slowly to 6. Watch the short hand move halfway to 5." See it "Look at the picture: where is the short hand now?"

#### I. Geometry: shape (Autumn Block 3, 12 lessons) and position and direction (Summer Block 4, 5 lessons; plus Compose and recompose shapes)
1. **C + V + A** for every problem: shape tiles, real solids, hoops for sorting, geoboards, mirrors, paper arrows on a clock face, body turns. Shape is about the objects, so concrete never stops being useful here. Count vertices or faces of 3D shapes: the panel's counter-based lines are odd (Count faces on 3D shapes slide 17: "Put 6 counters on each cube, 1 on each face" for a warm-up item); sticky dots on real solids are better.
2. **Materials:** 2D shape tiles, 3D solids sets, sticky dots, hoops or string circles, feely bag, geoboards and bands, small mirrors, squared paper, pattern blocks, grid mat, paper arrows, turn cards.
3. **Fit (Sort 2D shapes, slide 7, "Sort: triangles and squares").** Existing guide3: SAY "Count the sides of each shape." ASK "How many sides does a square have?" Existing Steps: "1. Read the labels. 2. Count the sides of A. 3. Write A in its hoop. 4. Do B, C, D." New in front: Build it "Put 2 hoops on the table. Pick up a tile, run a finger round it and count the sides. Put it in its hoop." See it "Write the number of sides next to each shape in the picture."

#### J. Statistics (Summer Block 3, 7 lessons)
1. **C + V + A** for tally charts, tables, block diagrams and 1-to-1 pictograms (sort real cubes, build towers, then draw). **Concrete once, then V + A** for pictograms with a key of 2, 5 or 10 (the panel's "Make towers of 5 cubes for each row" is good for problem 1; 40 counters on later problems is too many).
2. **Materials:** linking cubes to sort and build towers, counters, shape tiles, printed tally, table and pictogram frames, mini whiteboards, stickers, number tracks in 2s, 5s and 10s.
3. **Fit (Make tally charts, slide 8, "Draw tally marks for 12").** Existing guide3: SAY "The 5th mark goes across." ASK "How many gates make 10?" Existing Steps: "Draw 4 marks. Draw the 5th across. Draw a 2nd gate. Draw 2 more marks. Count: 5, 10, 11, 12." New in front: Build it "Count out 12 cubes. Make towers of 5: 2 towers and 2 left." See it "Draw 1 gate for each tower and 1 mark for each cube left."

### Where concrete stops in G1

| Kind of problem | Flow | Why |
|---|---|---|
| Add and subtract within 20, bonds, make 10 | C + V + A, every problem | Small numbers, ten frames fit exactly |
| Place value, add and subtract to 100 | C + V + A (I Do, We Do); concrete on the table for You Do | Base 10 fits; slow for many numbers |
| Number line position, estimate | Concrete once (bead string or floor line), then V + A | The line is the model |
| Count on past 100 (Count on to 120) | Teacher demo with 12 bundles, then V + A | Too many straws for every pair |
| Hundreds (Related facts "30 + 10 = 400?") | V + A | The guide itself says 40 rods is "far too many" |
| Equal groups, sharing, times tables | C + V + A up to about 30 items; V + A above | Handling time |
| Fractions of shapes and amounts | C + V + A; printed strips for 5 or more parts | G1 students cannot fold fifths |
| Reading scales (mL, L, g, kg, °C) | Concrete once per lesson, then V + A | The problem is reading the given scale |
| Money, time, shape, position, statistics | C + V + A | The objects are the idea |

### Worked examples (existing teacher wording kept)

#### Example 1: Add by making 10, I Do 1 (lessons/g1-add-by-making-10/index.html, slide 7: "Find 8 + 5. Fill the ten frame first.")
1. **Concrete (new).** Teacher: "Put 8 red counters on a ten frame. Put 5 blue counters on the other frame." Ask: "How many blue counters fill the first frame?" Students move 2 blue. Look for: 2. "3 blue are left." (built from the panel's Concrete line for slide 7).
2. **Visual (new, uses the existing slide picture of 2 ten frames).** Teacher: "Look at the picture. It is the same as your frames." Point to the full frame: "10." Point to the 3: "and 3." Optional drawing from the panel: "5 is 2 and 3" part-whole.
3. **Abstract (existing, kept).** Guide3 SAY "Let's find how many more make 10." ASK "How many blue counters fill the first frame?" LOOK "2; 3; 13", mistake "Writes 10 + 5 = 15, forgetting 2 were used." Steps (How to do it): "Show 8 red. Move 2 blue to fill the frame. 3 blue are left. 10 + 3 = 13." Students write 8 + 2 = 10, 10 + 3 = 13.
Note: in the Steps audit sample (handoff/steps-audit/hits.csv) this problem's Steps draw number line hops while the card shows ten frames ("visual mismatch"). With the new flow the Steps picture for steps 1 and 2 should be the ten frames, then the hops can come after.

#### Example 2: Partition numbers to 100, We Do 1 (lessons/g1-partition-numbers-to-100/index.html, slide 9: "Partition 56.")
1. **Concrete (new).** "Build 56: 5 rods and 6 cubes. Put the rods in one circle of the part-whole mat and the cubes in the other." Ask: "How many tens?" Look for: 5 rods, counted "10, 20, 30, 40, 50".
2. **Visual (existing picture).** "Look at the picture: 5 sticks and 6 dots. 5 tens is 50." The slide already writes "5 tens is 50. Now the ones."
3. **Abstract (existing, kept).** Guide3 SAY "5 tens is 50, so count the ones." ASK "How many ones are there?" LOOK "6 (56 = 50 + 6)", mistake "Writes 56: copies the whole, not the ones part." Steps: "Count the rods: 5 tens is 50. Count the cubes: 6. Write 50 and 6."

#### Example 3: Solve one-step word problems within 20 using bar models, I Do 2 (lessons/g1-solve-one-step-word-problems-within-20-using-bar-models/index.html, slide 8: "There are 15 dates. Ali eats 6. Find how many dates are left.")
1. **Concrete (new).** "Make a tower of 15 cubes. That is all the dates." "Ali eats 6: break off 6 cubes." Ask: "How many cubes are still in the tower?" Look for: 9.
2. **Visual (existing bar picture).** "The tower is the bar. 15 on top. 6 is one part. The other part is ?" From the panel: "Draw the bar: 15 on top, 6 and ? below."
3. **Abstract (existing, kept).** Guide3 SAY "15 is the whole, so take away." ASK "What is 15 − 6?" LOOK "15 − 6 = 9 dates", mistake "Writes 21, adding." Steps: "The whole is 15. One part is 6 (eaten). A part is missing: subtract. 15 − 6 = 9."

#### Example 4 (visual + abstract): Measure in milliliters, I Do 3 (lessons/g1-measure-in-millilitres/index.html, slide 9: "Read the volume", 35 mL)
1. **Concrete:** not on this slide. The demo happened on slide 7 (pour water into a real beaker). With the Concrete switch on, this slide shows only a small "Build it" support button.
2. **Visual (new line):** "The beaker is a number line standing up. 30 at the bottom, 40 at the top."
3. **Abstract (existing):** SAY "Count the jumps from 30 to 40." ASK "What is each small line worth?" Steps "Count the lines from 30 to 40. Each is 5. Write 35 mL."

### The existing support on G1 (brief, not audited here)
On every G1 problem slide the guide has a closed "Concrete/visual access" panel: a Concrete (hands-on) list, a Visual list and Teacher words. In 76 lessons it also has tool buttons (e.g. Add by making 10 slide 7: concrete tool "tenframe" 8 and 5, visual tool "partwhole" 5 = 2 + 3). In 52 lessons there are no tool buttons. The You Do panels cover only the first problem on the slide (e.g. Recognize tens and ones slide 14 holds 3 problems; the panel builds only 72).

### Problems found while reading (not part of the audit; please check)
- O'clock and half past, slide 7: the answer box key is 6 (data-an="6", "It is half past 6") but the answer line says "half past 2". Looks like a wrong key.
- Some panel Concrete lines use the story objects as if they were on the table: "Stand a real plant pot on the table" (Measure length with cubes, slide 11), "Count out 12 dates. Put out 3 friends" (Make equal groups (sharing), slide 12). For the main flow these should say "counters" or "cubes".
- Some Concrete lines ask for too much: "Count out 100 cubes" (Divide by 10, slide 22), "Fold a paper strip into 5 equal parts" (Recognize a quarter, slide 11).

### Recommendation for G1
1. Concrete switch ON by default for G1, all units.
2. Build the new concrete line from the existing panel line, cut to 1 or 2 short sentences, and always name the manipulative and the amount first ("Put 8 red counters on a ten frame").
3. Teacher-led concrete on Learn, I Do and the first We Do problem; on the other We Do, You Do and Exit slides the concrete line shows as "Build it if you need to" (students use the table kit). This keeps the lesson in time.
4. Add a visual to the 38% of Autumn Block 2 problem slides that have none (use the panel's Visual line: part-whole or two ten frames).
5. For scale reading, number line position and numbers past 100: concrete once per lesson, then visual + abstract.
6. Steps: add "Build it" and "See it" as steps 1 and 2 with the card's own model, before the existing How to do it steps.
7. Guide3: add 2 short lines (Build it, See it) above SAY; keep SAY, ASK and LOOK FOR word for word.
8. You Do slides with 3 problems: give each problem its own Build it line, or build only problem 1.

### Open questions for Tim
1. On You Do and Exit slides, should the concrete step be teacher-led, or "on the table" for students who need it (my suggestion)?
2. Should "Build it" and "See it" be new lines in the guide (above SAY), or replace the closed "Concrete/visual access" panel entirely?
3. For reading scales (mL, g, kg, °C), is one real demo per lesson enough, with pictures after?
4. Is a 100 bead string available in G1 classrooms? It is the best concrete model for number lines to 100, but the site only names it in Find change.
5. O'clock and half past slide 7: confirm the answer key (6 vs 2).

### Method
- Script scan of all 128 G1 lessons (lessons/<slug>/index.html slides and window.LESSON, lessons/guide3/<slug>.json, lessons/papers/<slug>/*.json, cards.html) for manipulative words, tool keys, Concrete and Visual panel lines, problem slides with pictures, and the largest number on each slide.
- Hand-read, slide by slide (slide text, guide3 SAY/ASK/LOOK, How to do it, panel Concrete and Visual): Add by making 10, Recognize tens and ones, Partition numbers to 100, 10s and 1s on the number line to 100, Compare numbers, Count in 3s, Estimate numbers on a number line, Count on to 120, Bonds to 10, Subtract across 10, Add two 2-digit numbers across a 10, Solve one-step word problems within 20 using bar models, Count money (dirhams), Find change, Make equal groups (sharing), The 2 times table, The 5 times table, Find a half, Recognize a quarter, Measure length with cubes, Compare mass, Measure in milliliters, O'clock and half past, Make tally charts, Draw pictograms (2, 5 and 10), Sort 2D shapes, Describe turns (27 lessons).
- Steps evidence from handoff/steps-audit/hits.csv (24 G1 lessons in the sample) and lessons/player/PROBSTEPS.md. I did not open each lesson in a browser, so the Steps text above is the guide's How to do it list; where the Regenerate engine rebuilds a problem the Steps may differ (unsure).
- "Max number" counts include lesson codes, so I checked numbers over 100 by hand; only Count on to 120 truly goes past 100.

---

## Part 3. Grade 2

Site grade G2 = WRM Year 3 content plus custom CCSS lessons. 149 lessons (the K-3 map, filtered to G2). I script-scanned all 149 and hand-read 24 (list in Method).

### The short answer

- The concrete step is already written for almost every G2 problem. It sits in the Guide's "Concrete/visual access" card (the `gsupport` block in `LESSON.guideSlides` inside each `lessons/<slug>/index.html`). 2,689 of 2,838 main slides (Learn to Exit, 95%) have both a "Concrete (hands-on)" line and a "Visual" line. The job is mostly to **move these lines into the flow, trim them to one action per tap, and switch them off where they do not fit**, not to write them from scratch.
- The Steps are almost all abstract. In the Steps audit sample (handoff/steps-audit/hits.csv, 25 G2 lessons, 583 problems), 504 problems (86%) take their steps from the Guide's "How to do it" list. Only 12 Steps pictures show base 10 and 5 show a bar model; the rest are boxes of numbers (158), number line hops (114), groups (42), columns (35), place value charts (32) and clocks (28). So the new concrete and visual steps go in front of "How to do it".
- G2 numbers are big. On the main slides, 894 of 2,838 slides have a number between 101 and 1,000 (and 20 above 1,000), mostly in Place Value (251 of 327 slides), Addition and Subtraction (323 of 430) and Mass and Capacity (183 of 213). Concrete still works for 3-digit numbers with **place value counters** (cheap, light) but not with a full set of base 10 flats for every pair, and not for scales read in hundreds of grams or milliliters.
- My rule for G2: **Concrete + Visual + Abstract (CVA) on Learn, I Do and the first We Do of a lesson; Visual + Abstract (VA) from the second We Do onward, You Do and Exit.** The concrete step stays one tap away as the support button on every VA problem. Some units are VA all the way (see the table at the end).

### How to read the groups

For each group: (1) which problems get CVA or VA and why, (2) manipulatives and reusable printouts, and where concrete stops, (3) how the new lines fit in front of the existing slide, Steps and SAY/ASK/LOOK lines. "C line" below means the existing Concrete line in the Guide card; "V line" the existing Visual line.

---

### A. Place value (G2.NBT.1 Place Value, 15 lessons)

**1. CVA or VA.**
- CVA: representing and partitioning numbers. Represent numbers to 1,000 (lessons/g2-represent-numbers-to-1000/index.html, slides 7 to 13: 548, 316, 362, 605, 342, 327, 275), Hundreds, Partition numbers to 100 and to 1,000, Hundreds, tens and ones, Find 1, 10 or 100 more or less. The concrete model IS the lesson ("Key model: Base 10 (flats, rods, cubes), then boxes of 100 and 10, then the part-whole model").
- VA: number lines and estimating (Number line to 1,000, Estimate on a number line to 1,000, Count in 50s). A number line is already the visual. The C lines here are "Make a floor line with tape" (lessons/g2-estimate-on-a-number-line-to-1000/index.html, slide 7) and "Fold a paper strip in half to find halfway" (slides 8 and 9). The fold is a good concrete step once in Learn; per problem it is slow. VA, with the fold as the support.
- VA after the first problems: Compare numbers to 1,000 and Order numbers to 1,000. Build the first pair with counters in a chart, then compare the digits in the chart picture.

**2. Manipulatives.** Base 10 (flats, rods, cubes) for numbers to 100 and for the teacher's model; **place value counters (100, 10, 1)** for 3-digit numbers by pairs. A pair building 548 needs 5 flats; a pair doing slide 22 (Aisha's 1 flat, 12 rods, 2 cubes) needs 12 rods. Most schools do not have 40+ flats. Reusable printouts: H T O place value chart mat, part-whole mat, 0 to 1,000 number line strip. Concrete stops being useful at number lines and estimation (the line is the model) and once a student reads the chart picture without counting.

**3. Fit.** Example, Represent numbers to 1,000, slide 7 (I Do 1):
- Existing SAY: "Let's count the flats, the rods, then the cubes." ASK: "What number is shown?"
- New C (in front): SAY "Build it: 5 flats, 4 rods, 8 cubes." ASK "What is one flat worth?" LOOK ✓ "100" ✗ "Counts every piece as 1."
- New V: SAY "Draw it in the chart: squares, sticks and dots." (from the V line "Draw a place value chart. Draw squares, sticks and dots in the columns.")
- Then the existing SAY, ASK and Steps ("Count the flats: 100, 200 … 500. Count on the rods...").

---

### B. Addition and subtraction (G2.NBT.2, 23 lessons)

Three kinds of lesson, three answers.

**B1. Mental steps with small parts (Add and subtract 1s, 10s, 100s; Add 1s across a 10; Subtract 1s across a 10; Add or subtract 10s across a 100; Complements to 100; Apply number bonds within 10).**
- CVA, but **build only the small part**. In Add 1s across a 10 (lessons/g2-add-1s-across-a-10/index.html), slide 7 is 25 + 7 (fine to build whole: 2 rods, 5 cubes). Slide 8 is 418 + 7: the C line already says "Make 7 cubes. Split them: 2 and 5", not "build 418". That is the right pattern for every 3-digit mental problem: build the part that changes.
- Manipulatives: base 10 rods and cubes, ten frames, a 10s track. Concrete stops when the slide's number line shows the split.

**B2. Column methods (Add two numbers no exchange, across a 10, across a 100; Subtract the same three; Add 2-digit and 3-digit numbers; Subtract a 2-digit number from a 3-digit number).**
- CVA on I Do and We Do 1 only. Add two numbers (across a 10) (lessons/g2-add-two-numbers-across-a-10/index.html) has a C line on every one of its 16 problem slides, including the Exit ticket (slide 17, "Build 136 and 457") and slide 18 ("Put a 526 g bag and a 239 g bag on a scale together"). Building every You Do problem with counters doubles the lesson. The Exit is meant to be done alone, so its concrete step should be off.
- VA from We Do 2: the V line "Draw the chart. Ring 10 ones" (slide 10) or "Draw 451 as squares, sticks and dots. Cross out 1 stick and draw 10 dots" (Subtract two numbers (across a 10), slide 7) is the visual; then the column.
- Subtraction: the Guide already says "Make only the top number" (Subtract two numbers (across a 10), Key model). Keep that: the concrete step builds one number, not two.
- Manipulatives: place value counters on an H T O mat for pairs; base 10 for the teacher. **One model per unit.** Today the lines mix them inside one problem: slide 7's C line says "Use counters", its Tier 2-3 line says "swap 10 real cubes for a rod", the Key model says "Base 10 or place value counters". Pick place value counters for G2 pairs and say so once.

**B3. Reasoning lessons (Estimate answers, Inverse operations, Make decisions, Make connections, Spot the pattern).**
- VA. In Make decisions (lessons/g2-make-decisions/index.html) the point is choosing a quick method (67 + 28 as 67 + 30, back 2). The C line on slide 7 ("Build 67 and 28 with rods and cubes. Push the 2 parts together... Count the rods, then the cubes") pulls students back to counting, against the lesson's aim. Bar model, then jumps.

**3. Fit (B2).** Add two numbers (across a 10), slide 7, written out in Worked example 1.

---

### C. Multiplication and division (28 lessons: G2.OA.1, G2.OA.2, plus 16 WRM Autumn Block 3 and Spring Block 1 steps not on a pathway, strand inferred; and Doubling and halving)

**C1. Equal groups, arrays, multiples of 2, 5 and 10, multiply by 3 and 4 (Multiplication equal groups, Use arrays, Multiply by 3, Multiply by 4).**
- CVA on almost every problem. Numbers stay at or under 20 to 30. Multiplication equal groups (lessons/g2-multiplication-equal-groups/index.html): slide 7 "3 paper plates, 5 counters on each", slide 11 "12 counters and 3 plates. Deal one at a time", slide 15 "6 play 5 dh coins and 3 cups". Fast, clear, cheap.
- Manipulatives: counters, paper plates or cups, linking cubes for towers and arrays.

**C2. Times tables and their division facts (The 3, 4 and 8 times tables; Divide by 3, 4 and 8; The 2, 4 and 8 times tables; Sharing and grouping).**
- CVA for the first fact of each lesson (build 3 groups of 4); then VA. The 8 times table needs up to 96 counters per fact (12 x 8). Concrete stops at about 30 counters per pair; above that the array picture, the number track in 8s and the multiplication chart (read down the column, as the guides already say) take over.

**C3. 2-digit by 1-digit (Multiply a 2-digit number by a 1-digit number, no exchange and with exchange; Divide a 2-digit number by a 1-digit number, three lessons; Link multiplication and division; Related calculations).**
- CVA on I Do and We Do 1, with place value counters (tens and ones) on a Tens | Ones mat, one row per group. Multiply a 2-digit number by a 1-digit number (with exchange) (lessons/g2-multiply-a-2-digit-number-by-a-1-digit-number-with-exchange/index.html), slide 8: "Make 3 groups of 26... 18 ones: exchange 10 ones for 1 ten". 4 x 24 is 8 ten-counters and 16 one-counters: fine for a pair.
- Flexible partitioning (Divide ... flexible partitioning, slide 7, 42 ÷ 3): the C line "Share the rods into 3 groups. If a rod is left, swap it for 10 cubes" shows WHY 42 splits into 30 and 12. Keep it CVA for I Do 1 and 2; VA after.

**C4. Reasoning (Scaling, How many ways, Reasoning about multiplication).** VA, with a quick concrete start (cubes and counters for How many ways).

---

### D. Fractions (17 lessons: G2.G.1 Fractions A, plus WRM Spring Block 3 and Summer Block 1, strand inferred)

**1. CVA or VA.** Fractions are the strongest case for concrete in G2: numbers are small (all 168 main slides in Spring Block 3 have numbers at or under 20) and paper folding costs nothing.
- CVA: Understand the denominators of unit fractions (lessons/g2-understand-the-denominators-of-unit-fractions/index.html, slides 7 to 12: fold a paper circle, a hexagon of pattern-block triangles, a paper square, strips), numerators, compare and order, Fractions on a number line (fold a strip, lay it on the 0 to 1 line, slides 7 to 12), equivalent fractions, add and subtract fractions (fraction strips).
- Fractions of a set (Unit and non-unit fractions of a set of objects): CVA when the whole is 20 or less (slide 7: 12 counters onto 4 plates). VA when the whole is bigger. Slide 15 (1 fifth of 30) and slide 22 (C line: "Fill 2 plates with 30 each. Count all the counters: 60") need 60 counters; a bar split into parts is clearer there.
- VA: Fractions and scales (a jug or kitchen scale per problem is not practical; one demo in Learn).

**2. Manipulatives.** Paper strips of one length (folded each lesson: consumable), paper circles and squares, fraction strips or a fraction wall (printed once, reused all unit), a 0 to 1 number line strip, counters and plates. Concrete stops when students can split a drawn bar into equal parts without folding.

---

### E. Measurement

**E1. Length and perimeter (G2.MD.1 Length and Perimeter, 15 lessons, plus 5 WRM Spring Block 2 steps).**
- CVA: all measuring lessons. The guide itself warns "the rulers on the sheet and slides are pictures, NOT true size. ... measure REAL objects with a REAL ruler" (Measure in centimeters and millimeters, Title "Do not miss"). Slides 7 to 11 of that lesson each name a real object (eraser, crayon, straw, pencil, ribbon). Inches, feet and yards lessons: real rulers, paper clips, a yardstick. What is perimeter? (slides 7 to 10: string, straws, square tiles).
- VA: Add lengths, Subtract lengths, Compare lengths, equivalent lengths (m and cm, cm and mm), Calculate perimeter. These are calculations with lengths such as 1 m 25 cm; the bar model and the column are the right models. Bar model lessons (Solve longer-by and shorter-by problems) are CVA for I Do 1 only (cube trains).

**E2. Mass and capacity (WRM Spring Block 4, 11 lessons, strand inferred).**
- **VA per problem, one concrete demo per lesson.** Scales read in 100s of grams and jugs read in 250 mL steps cannot be matched by real equipment for each problem. Measure capacity and volume in milliliters (lessons/g2-measure-capacity-and-volume-in-millilitres/index.html) has C lines like "Put a sticky note on every mark of a real jug (1,000 mL top, 4 parts)... Pour water to 750 mL" (slide 8) and "(200 mL top, 10 parts)" (slide 11). A class will have one or two kinds of jug. Add and subtract mass, slide 10, swaps the scale for base 10 ("Make 450 with 4 flats and 5 rods"): a mixed model that I would drop. See Worked example 3.

**E3. Money (G2.MD.3, 5 lessons; titles are riyals and dirhams, the slugs still say pounds and US dollars).**
- CVA on most problems. Amounts stay under about QR 10 (money words counted across the 5 lessons: QR 1 to QR 10 notes, 50, 25, 10, 5 and 1 dh coins). Play money on a part-whole mat (Add money, slides 7 to 11) and "play shop" for change (Find change, slides 7 to 10) are quick and real.

**E4. Time (G2.MD.4 Time, 7 lessons, plus 5 WRM Summer Block 3 steps).**
- CVA: Tell the time to 5 minutes, to the minute, Roman numerals, start and end times, durations. A geared clock per pair is the concrete step (Tell the time to 5 minutes, slides 7 to 11: "Set a geared clock to 2:00. Turn the minute hand to 2, counting in 5s").
- VA: Years, months and days; Days and hours; Minutes and seconds; Units of time; Use a.m. and p.m. These are conversions and number facts (24 x 3). A calendar or stopwatch is a one-off demo, not a per-problem step.

---

### F. Geometry (G2.G.2 Shape, 7 lessons, plus 3 WRM Summer Block 4 steps)

- CVA on every problem: the objects ARE the content. Right angles (lessons/g2-right-angles/index.html): make a paper right-angle checker (slide 7), turn your body (slide 8), check a card rectangle (slide 9). Recognize and describe 3D shapes: real solids, a cereal box opened flat (slides 7 and 8). Draw polygons and Measure and draw accurately: ruler, dot paper, geoboards.
- The visual step is the slide picture itself; the new V line is short ("Mark the square symbol on each angle that fits").

### G. Statistics (G2.MD.5, 6 lessons)

- VA, with concrete only on Learn and I Do 1. Interpret bar charts (lessons/g2-interpret-bar-charts/index.html), slide 7: "Build the apple bar with cubes: 1 cube for each 1" is good. Slide 9's C line, "Build 4 cube towers... (1 cube for 10)", makes a cube stand for 10 children: that is already abstract. Scales in 2s, 5s and 10s are better read with a ruler across the chart (the existing Key model).

### H. Word problems (G2.OA.4 Operations and Algebra, 2 lessons)

- One-step: CVA on I Do (cube trains for 24 and 15, lessons/g2-solve-one-step-word-problems-using-bar-models/index.html, slides 7 to 9), VA after. Two-step: VA; the two stacked bar models are the visual.

---

### 3. How the new steps fit (all groups)

One pattern, the same everywhere:

| Layer | Today | With Concrete on | With Concrete off |
|---|---|---|---|
| Slide | Problem with its picture (often already a chart or line) | Unchanged | Unchanged |
| Guide card SAY/ASK/LOOK (`lessons/guide3/<slug>.json`) | One slide-level SAY, ASK, LOOK | New C line(s), then new V line, then the existing line | New V line, then the existing line |
| Steps (`probsteps.js`, from the Guide's "How to do it") | Numbered abstract steps | Step "Build" (1 or 2 taps), Step "Draw" (1 tap), then the existing steps | Step "Draw", then the existing steps; "Concrete" as a support button |
| Guide "Concrete/visual access" card | Shown with every problem in PK4 to G2 (`guide3.js` line 304) | Not needed: its lines are now in the flow | Its Concrete line is the support button |

Rules for writing the new lines:
- One action per tap. Today's C lines often carry 3 to 4 actions and the answer ("Build 548 ... Count the flats in 100s, the rods in 10s, the cubes in 1s. 5 hundreds, 4 tens, 8 ones: 548."). Split them, and do not give the answer in the concrete step: the abstract step gives it.
- Same name for the same object across C line, Tier 2-3 line and Key model (counters OR base 10, not both).
- Fix the template slips while moving them: 28 C lines say "1 cubes", "1 tens", "1 rods" or "1 hundreds" (for example Represent numbers to 1,000, slide 14: "4 flats, 3 rods, 1 cubes").
- No concrete step on Exit slides (they are done alone).

---

### 5. Worked examples

#### Worked example 1 (CVA): Add two numbers (across a 10), I Do 1
lessons/g2-add-two-numbers-across-a-10/index.html, slide 7. "Ali earns 138 dirhams on Sunday. Ali earns 124 dirhams on Monday. Find the total."

**Concrete (new, from the existing C line "Use counters: 138 and 124 on a place value chart. 12 ones: swap 10 ones for 1 ten.")**
- Step C1. SAY: "Build 138 and 124 with counters on the chart." ASK: "How many ones are there altogether?" LOOK ✓ "12 ones." ✗ "Counts the 10 counters as ones."
- Step C2. SAY: "12 ones. Swap 10 one-counters for 1 ten-counter." ASK: "What is 10 ones the same as?" LOOK ✓ "1 ten." ✗ "Leaves 12 counters in the ones."

**Visual (new, from the existing V line "Draw the counters in H T O. Ring 10 ones. Draw an arrow to the tens.")**
- Step V1. SAY: "Now draw it: dots in the chart. Ring 10 ones and draw an arrow to the tens." ASK: "Where does the new ten go?" LOOK ✓ "In the tens." ✗ "Draws a 12th dot in the ones."

**Abstract (existing, kept as it is)**
- Slide SAY: "8 + 4 = 12 ones, so I exchange 10 ones for 1 ten." ASK: "What is the total?" LOOK ✓ "262 dirhams" ✗ "Writing 2512: putting 12 in the ones." (lessons/guide3/g2-add-two-numbers-across-a-10.json, n 7)
- Steps (existing "How to do it"): 1. "Ones: 8 + 4 = 12." 2. "Ring 10 ones. Exchange them for 1 ten." 3. "Write 2 ones. Write a small 1 under the tens." 4. "Tens: 3 + 2 + 1 = 6. Hundreds: 1 + 1 = 2."

Note: existing step 2 ("Ring 10 ones") repeats V1. Keep it; it links the drawing to the digits.

#### Worked example 2 (CVA): Unit fractions of a set of objects, I Do 1
lessons/g2-unit-fractions-of-a-set-of-objects/index.html, slide 7. "Eva has 12 cars. Find 1 quarter of the cars."

**Concrete (new, from the C line "Count out 12 counters: the whole. Deal them 1 at a time onto 4 plates.")**
- Step C1. SAY: "Count out 12 counters. This is the whole. The bottom number is 4: put out 4 plates." ASK: "How many plates?" LOOK ✓ "4." ✗ "Puts out 12 plates."
- Step C2. SAY: "Deal the counters one at a time onto the plates." ASK: "How many are on 1 plate?" LOOK ✓ "3." ✗ "Says 12: counts all the counters." (the existing slide mistake "Gives the whole", lessons/guide3/g2-unit-fractions-of-a-set-of-objects.json, n 6)

**Visual (new, from the V line "Draw a bar split into 4 equal parts. Write 12 above it.")**
- Step V1. SAY: "Draw a bar in 4 equal parts. Write 12 above it and 3 in each part." ASK: "Do the parts make 12?" LOOK ✓ "3 + 3 + 3 + 3 = 12."

**Abstract (existing)**
- SAY: "Share 12 cars into 4 equal groups." ASK: "What is 1 quarter of 12?" LOOK ✓ "12 ÷ 4 = 3, so 1 quarter of 12 is 3." ✗ "Writes 4: gives the number of groups, not one part." (guide3 n 7)
- Steps: "The whole is 12. The bottom number is 4: 4 equal parts. Deal 12 into 4 parts: 3 each. 12 ÷ 4 = 3."

#### Worked example 3 (VA only): Measure capacity and volume in milliliters, I Do 2
lessons/g2-measure-capacity-and-volume-in-millilitres/index.html, slide 8. "Read the volume." A 1,000 mL jug in 4 parts; the water is at 750 mL.

**Why no concrete step:** a class jug will not have a 4-part scale, and pouring water for every problem (slides 7 to 12 use 4, 5 and 10 parts and tops of 1,000 and 200 mL) is slow and wet. Do one real jug in Learn. The existing C line ("Put a sticky note on every mark of a real jug...") becomes the support button.

**Visual (new, from the V line "Draw the scale as a number line from 0 to 1,000.")**
- Step V1. SAY: "Turn the jug on its side: the scale is a number line from 0 to 1,000. Put a finger in each gap." ASK: "How many equal parts?" LOOK ✓ "4." ✗ "Counts the 3 marks inside, not the 4 gaps."

**Abstract (existing)**
- SAY: "Count the 4 parts, then share 1,000 mL between them." ASK: "What is the volume?" LOOK ✓ "250 mL; 750 mL" ✗ "Reading 300: counting each mark as 100." (lessons/guide3/g2-measure-capacity-and-volume-in-millilitres.json, n 8)
- Steps: "Count the parts: 4." "1,000 ÷ 4 = 250." "250, 500, 750."

#### Short example 4 (CVA, build only the small part): Add 1s across a 10, I Do 2
lessons/g2-add-1s-across-a-10/index.html, slide 8: 418 + 7.
- C1 (new): SAY "Take 7 cubes. Split them: 2 and 5." ASK "How many to get from 418 to 420?" LOOK ✓ "2." ✗ "Splits 7 into 3 and 4."
- V: the slide's own number line (418, 420, 425) is the visual; no new drawing needed.
- Existing: SAY "I split 7 into 2 and 5, so I land on a ten." ASK "What is 418 + 7?" LOOK ✓ "425".

---

### Note on the existing support (not audited here)

On G2 the Guide shows the "Concrete/visual access" card with every problem by default (`lessons/player/guide3.js` line 304, "PK4 to G2"), with Concrete and Visual lines on 95% of main slides. Some C lines name objects no class has to hand per problem (scales with 526 g bags, jugs with 4-part scales).

---

### 6. Recommendation for G2

1. **Lift, do not write.** Build the new C and V steps from the existing Concrete and Visual lines: trim to one action per tap, remove the answer, use one manipulative name per unit.
2. **Tag each problem CVA or VA** (data, per problem). Default rule: Learn, I Do and We Do 1 are CVA; later problems VA, with the concrete step as the support button. Units below override this.
3. **Use place value counters (paper or plastic) for 3-digit work by pairs**; base 10 flats for the teacher's demo and for numbers to 100.
4. **Concrete switch default per unit:**

| Unit | Default | Why |
|---|---|---|
| Place Value (G2.NBT.1) | On | The concrete model is the lesson; number line lessons tagged VA |
| Addition and Subtraction (G2.NBT.2) | On | Mental and first column lessons need it; reasoning lessons tagged VA |
| Multiplication and Division A (G2.OA.1 and Autumn Block 3) | On | Small numbers, cheap objects |
| Multiplication and Division B (G2.OA.2 and Spring Block 1) | On | I Do and We Do 1 only; tables above about 30 tagged VA |
| Fractions A and B (G2.G.1, Spring Block 3, Summer Block 1) | On | Paper folding is fast; sets above 20 tagged VA |
| Length and Perimeter (G2.MD.1, Spring Block 2) | On | Real rulers; calculation lessons tagged VA |
| Mass and Capacity (Spring Block 4) | Off | One demo per lesson; per problem VA |
| Money (G2.MD.3) | On | Small totals, play money |
| Time (G2.MD.4, Summer Block 3) | On | Geared clocks; conversion lessons tagged VA |
| Shape (G2.G.2, Summer Block 4) | On | Objects are the content |
| Statistics (G2.MD.5) | Off | Concrete on Learn and I Do 1 only |
| Operations and Algebra (G2.OA.4) | On for one-step, Off for two-step | Numbers to 100 build well |

### Open questions for Tim

1. Is the switch remembered per class only, or per class per unit? G2 needs it on in Fractions and off in Mass and Capacity for the same class.
2. Do you agree with "CVA on Learn, I Do and We Do 1; VA after", or do you want the concrete step on every G2 problem when the switch is on?
3. Place value counters for 3-digit work: do Awsaj G2 classes have them, or should we print card counters (100, 10, 1)? (unsure what stock the school has)
4. Should the Guide's Concrete/visual access card disappear when its lines move into the flow, or stay as a short reference?
5. Exit tickets: OK to never show a concrete step there (support button only)?

### Method

- Map: /tmp/w/shared/k3_lessons.json, 149 G2 lessons. Strand inferred from the WRM block for the 55 lessons with strand null (marked "inferred").
- Script scan of all 149 lessons: slide text by section (`data-sec`) in lessons/<slug>/index.html; the embedded `window.LESSON` object (guide sections, `guideSlides` with "How to do it", "Tier 2-3 access", the `gsupport` Concrete and Visual lines and per-problem tools); lessons/guide3/<slug>.json; papers in lessons/papers/<slug>/ (warm-up, exit, homework: no manipulative instructions found in their teacher notes); handoff/steps-audit/hits.csv for Steps sources and picture kinds (G2 sample only, 25 lessons, 583 problems).
- Counts: 2,838 main slides (Learn, I Do, We Do, You Do, Exit); 2,689 with Concrete and Visual lines; number size = the biggest number written on each slide (a rough count; digit boxes are not joined).
- Hand-read (24): Represent numbers to 1,000; Estimate on a number line to 1,000; Add 1s across a 10; Add two numbers (across a 10); Subtract two numbers (across a 10); Make decisions; Multiplication equal groups; Multiply a 2-digit number by a 1-digit number (with exchange); Divide a 2-digit number by a 1-digit number (flexible partitioning); Understand the denominators of unit fractions; Fractions on a number line; Unit fractions of a set of objects; Measure in centimeters and millimeters; What is perimeter?; Add and subtract mass; Measure capacity and volume in milliliters; Add money; Find change; Tell the time to 5 minutes; Hours and minutes (use durations); Right angles; Recognize and describe 3D shapes; Interpret bar charts; Solve one-step word problems using bar models.
- Unsure: how the Steps engine would show a "Build" step picture (no base 10 or counters picture exists for most problems); the share of Steps from the guide is from the 25-lesson sample, not all 149.

---

## Part 4. Grade 3

Grade 3 on the site is WRM Year 4 plus 11 custom CCSS lessons: 144 lessons, 14 units, all 8 strands. I looked at every G3 lesson by script and hand-read 53 lessons (see Method).

### Summary

- **Today G3 problems run visual, then abstract.** 1,709 of the 2,391 teaching slides (I Do, We Do, You Do, Exit, Extra Practice) carry a drawn model: counters, base 10, bars, grids, clocks. Only 51 slides in 19 lessons ask students to handle anything ("Use the counters", Add two 3-digit numbers - one exchange, slide 7). The guide SAY/ASK/LOOK lines and the Steps are almost all written method.
- **The concrete wording already exists, but it is hidden.** All 2,500 G3 teaching problems have a "Concrete/visual access" card with a "Concrete (hands-on)" list and a "Visual" list. For G3 it sits under More help; only PK to G2 show it with each problem (lessons/player/guide3.js, line 342).
- **About 60% of G3 problems suit concrete, visual, abstract (estimate).** By lesson: 71 lessons (1,225 problems) are concrete + visual + abstract, 39 lessons (686 problems) are visual + abstract only, and 34 lessons (589 problems) are mixed (concrete for the first problems, then visual + abstract).
- **Number size is not the main limit in G3 if we use place value counters.** 4,516 is only 16 counters. Concrete stops when the problem is about position on a line (number lines to 10,000, rounding, estimating), fact recall (9 × 7), large measures (km, seconds, 24-hour time), data and coordinates, or when it needs more than about 30 loose pieces.
- **Recommendation:** add a Build step (concrete) and a Draw step (visual) in front of the existing written Steps, reusing the existing card text after an edit pass. Default the Concrete switch On for 9 units and Off for 5 (table in section 6).

### What G3 has today

| Layer | What it holds now | Evidence |
|---|---|---|
| Slides | Mostly drawn models + boxes to write in. 51 slides name a manipulative in the problem text. | Add two 3-digit numbers - one exchange (lessons/g3-add-two-4-digit-numbers-one-exchange/index.html, slide 7: "Work out 151 + 352. Use the counters.") |
| Steps | Built from the guide's "How to do it" list in 544 of 602 sampled G3 problems; 14 from papers, 10 worked examples, 32 none. | handoff/steps-audit/hits.csv (25 G3 lessons) |
| Guide card | One SAY/ASK/LOOK per slide, written-method wording. | lessons/guide3/g3-add-two-4-digit-numbers-one-exchange.json, slide 8: SAY "I add 125 and 346 in columns." |
| Concrete/visual card | Concrete (hands-on) + Visual lists + a tool, on all 2,500 problems; under More help for G3. | window.LESSON.guideSlides in each lessons/g3-*/index.html |

Problems with the hidden card text, if we promote it as is:
- 221 problems in 33 lessons use a "floor line" walk (e.g. Round to the nearest 1,000, slide 7: "Make a floor line from 2,000 to 3,000"). That is a whole-class routine, not a pair task per problem.
- Some lines are not manipulatives: "Put a finger on 0. Slide 4 lines across" (Describe position using coordinates, slide 7); "Use 4 digit cards: 0, 8, 4, 5" (Convert to the 24 hour clock, slide 7).
- Some need far too many pieces: "Make 3 bags of 60 counters" (Hours, minutes and seconds, slide 7); "Make 10 rows of 7, take 1 row away" (7 times-table and division facts, slide 13); "Take 48 counters. Make groups of 6" (The 3, 6 and 9 times-tables, slide 10).
- Some ask students to fold paper into 7, 9 or 11 equal parts (Add two or more fractions, slide 7: "Fold paper strips into 7 equal parts"). Folding works for 2, 4, 8 (and roughly 3, 6); for others use printed strips.

### The G3 rule: when concrete, when visual first

Give a problem a concrete step when both are true:
1. The problem is about a structure students build or move: exchange, equal groups, sharing, equal parts, square units, an angle, money, a clock time.
2. A pair can build it with about 30 pieces or fewer in about 2 minutes.

Go visual, then abstract when:
- The idea is position or distance on a line (number lines to 10,000, rounding, estimating, counting on to subtract).
- It is fact recall or a fact over about 5 × 6 (9 × 7 = 63 needs 63 counters; the array on dot paper or the multiplication chart is the right model).
- The measure is too big or abstract to hold (1 km = 1,000 m, 180 seconds, 15:15).
- The page is already the model (bar charts, line graphs, coordinate grids).

Place value counters are the key G3 object. Base 10 works to 999 (9 flats); past that it needs thousand cubes, which most schools have one or two of. Place value counters scale to 4 digits and to decimals (1, 0.1, 0.01 counters) with the same mat.

### 1 and 2. By kind of lesson

| Group (units) | Flow | Concrete objects and reused printouts | Where concrete stops |
|---|---|---|---|
| Represent, partition, compare to 10,000 (Place Value) | C+V+A | Place value counters (1, 10, 100, 1,000); base 10 to 999; Th H T O mat; digit cards | Ordering 4+ numbers: write in the chart (visual) |
| Number lines, rounding, estimating, Roman numerals (Place Value) | V+A | Number line strips 0-1,000 and 0-10,000; one class counting stick | All of it; a class floor line once per unit at most |
| Column add and subtract with exchange (Addition and Subtraction) | C+V+A, then V+A | Place value counters on the H T O mat; grid paper | After 2 or 3 problems per lesson; missing-digit and "which column" problems are V+A |
| Mental strategies, estimate, check, bar model word problems | V+A (bar model is the visual) | Blank number lines; bar model strips | Counting on 2,990 to 3,008 is a line, not counters |
| Times-table facts (M&D A, O&A patterns) | C+V+A in "Multiply and divide by N"; V+A in "N times-table and division facts" | Counters, cups or plates, ten frames, linking cube towers; multiplication chart; number tracks | Products over about 30 |
| Bigger multiply and divide (M&D B) | C+V+A to 2-digit × 1-digit and ÷; mixed for 3-digit | Place value counters on a T O or H T O mat with rows; base 10 rods and cubes; part-whole mat | 243 × 4 is 36 counters: build once, then the bar or part-whole |
| Area (Area unit, area lessons in Length and Perimeter) | C+V+A | Square tiles; 1 cm squared paper | Rectangles over about 30 squares (6 × 9, 9 × 6 m floor) |
| Perimeter, km, mass, inches (Length and Perimeter) | Mostly V+A; measuring lessons are hands-on by nature | Rulers, meter stick, scale, jug; grid paper; card shapes | Perimeter with side lengths only; km conversions |
| Fractions (Fractions unit + Spring Block 3) | C+V+A for parts, wholes, improper, add/subtract; V+A for number lines | Printed fraction strip pieces, fraction wall, paper strips to fold, paper circles | Mixed numbers past 3 wholes; equivalence on two number lines |
| Decimals (Spring Block 4, Summer Block 1) | C+V+A for tenths, hundredths, making a whole; V+A for compare, order, round | Decimal counters (1, 0.1, 0.01); O . t h mat; hundred squares | Ordering and rounding decimals |
| Money (Money unit) | C+V+A | Play QR notes and dirham coins; riyals and dirhams mat | Estimating with prices |
| Time (Time unit) | C+V+A for clock reading; V+A for 24-hour, seconds, calendar | Geared clocks; day line strip (12-hour over 24-hour) | All conversions |
| Shape, angles, symmetry (Shape + Summer Block 4) | C+V+A | Right angle checkers, angle makers, straws, geoboards, mirrors, paper shapes | Never really; cheap objects |
| Statistics, position (Statistics, Summer Block 6) | V+A; C only for the first key or translation problems | Counters on paper circles for a key; counter on a grid mat | Line graphs, plotting |

#### Notes with evidence

- **Place value.** Represent numbers to 1,000 already pictures jars of candies and base 10 (slides 7 to 14). The Build step is simply "make it with the blocks or counters on the mat". Partition numbers to 10,000, slide 7 (2,144 = 2,000 + 100 + 40 + 4) works with 11 place value counters. Thousands, slide 7 (7 jars of 1,000) only has stand-ins ("cups with a 1,000 card"), so treat it as visual.
- **Rounding and number lines.** Round to the nearest 100 (slides 7 to 16) and Number line to 10,000 (slides 7 to 14) are about distance and halfway. A pair cannot build 384 as a position. The slide's line is the model; the visual step is "count the jumps to each end".
- **Add and subtract.** The pathway lessons were scaled to 3 digits for CCSS 3.NBT.A.2 (the page title of lessons/g3-add-two-4-digit-numbers-one-exchange is "Add two 3-digit numbers - one exchange"; the WRM title says 4-digit). At 3 digits, counters on a mat are ideal: 427 + 355 needs 12 one counters at most. Subtract two 3-digit numbers - more than one exchange, slide 8 (402 - 119, exchange across a zero) is exactly where counters pay off. The optional 4-digit lessons still work (2,151 + 4,312 is 23 counters, Add up to two 4-digit numbers - no exchange, slide 7).
- **Facts.** Multiply and divide by 6, slide 7 (4 boxes of 6 eggs) and slide 9 (share 24 into 6 groups) are good concrete. 7 times-table and division facts, slide 13 (3 × 7 and 9 × 7, "Recall or derive") is fluency: visual (array, chart) then recall.
- **Multiply and divide.** Divide a 2-digit number by a 1-digit number (1), slides 7 to 10 ("Share the tens. Then share the ones.") are built for counters. Multiply a 3-digit number by a 1-digit number, slide 7 (243 × 4) needs 36 counters: fine once in I Do, then the bar split into 200, 40 and 3.
- **Area.** What is area?, Count squares and Area as multiplication use 7 to 24 squares in I Do and We Do: square tiles fit. Area as multiplication, slide 24 (a 9 m by 6 m floor) and Distributive and additive area, slide 10 (6 × 9) are visual.
- **Perimeter.** The existing Build line "Make the rectangle with straws or strips: 2 of 7 cm and 2 of 5 cm. Lay them end to end" (Perimeter of a rectangle, slide 10) needs straws cut to exact cm for each problem. Too slow per problem. Use string around a card shape once (Perimeter on a grid), then grid and labeled sides.
- **Fractions and decimals.** Understand the whole and Understand improper fractions are strong concrete lessons. Equivalent fractions on a number line, slide 7 (thirds and twelfths) is a visual lesson: lining up two strips is a bridge, then the lines.
- **Money and time.** Calculate with money, slide 7 (QR 3 and 19 dh + QR 1 and 54 dh) is concrete with play money. Convert between analogue and digital times, slide 7 (6:10 a.m.) is concrete with a geared clock. Convert to the 24 hour clock and Hours, minutes and seconds are visual (day line, table).

### 3. How the added steps fit in front of what is there

Per problem, the flow becomes three parts:

1. **Build** (concrete, new): 1 to 3 short steps. Pairs build with objects; the Steps picture shows the same objects (the place value chart, base 10 in style A, counters in rows, tiles).
2. **Draw** (visual, new or the slide's own picture): 1 or 2 steps. When the slide already draws the model, the Draw step points at it ("Find the flats in the picture") rather than asking for a new drawing.
3. **Write** (abstract, existing): the existing "How to do it" Steps and the existing guide SAY/ASK/LOOK, unchanged.

Suggested build: reuse the Steps multi-part tabs (lessons/player/PROBSTEPS.md, "Multi-part") as Build / Draw / Write, and add a `stage` field ("concrete", "visual") to the step format, with `say`, `ask` and `look` per step, so the Guide card follows each new step (PROBSTEPS.md part 3). When the Concrete switch is off, the Build part is skipped and shows as a "Build it" support button on the problem. Source text: the existing Concrete (hands-on) and Visual lists, edited.

Existing lines (lessons/guide3/<slug>.json) with new lines placed in front:

**Represent numbers to 1,000, slide 8 (I Do)**
- New Build: SAY "Make the same number with your blocks on the H T O mat." ASK "How many flats, rods and cubes?" LOOK right "2 flats, 5 rods, 8 cubes in the right columns." mistake "Puts the cubes in the tens."
- New Draw: SAY "Now look at the picture. Point to the flats, rods and cubes." ASK "Does the picture match your mat?"
- Existing: SAY "A flat is 100, a rod is 10 and a cube is 1." ASK "What number do the blocks show?" LOOK right "2 hundreds, 5 tens, 8 ones: 258."

**Multiply and divide by 6, slide 9 (We Do)**
- New Build: SAY "Put out 6 plates. Deal 24 counters, 1 to each plate, round and round." ASK "How many on 1 plate?" LOOK right "4 on each plate." mistake "Stops before all 24 are dealt."
- New Draw: SAY "Draw 6 circles. Draw 1 dot in each, again and again, to 24."
- Existing: SAY "Let's share 24 strawberries into 6 equal groups." ASK "How many in each group?" LOOK right "4"; mistake "Writes 6: gives the number of groups, not the number in each."

**Count squares, slide 7 (I Do)**
- New Build: SAY "Cover the rectangle with square tiles. No gaps." ASK "How many tiles in 1 row?" LOOK right "5." mistake "Leaves gaps between tiles."
- New Draw: SAY "Write 5 at the end of each row of the picture."
- Existing: SAY "I count the squares inside, row by row." ASK "How many squares are in each row?" LOOK right "20 squares."

**Calculate with money, slide 7 (I Do)**
- New Build: SAY "Make QR 3 and 19 dh, then QR 1 and 54 dh. Notes in one row, coins in another." ASK "How many riyals in all? How many dirhams?" LOOK right "QR 4; 73 dh." mistake "Counts each coin as 1 dirham."
- New Draw: SAY "Write riyals under riyals and dirhams under dirhams."
- Existing: SAY "I add the riyals, then the dirhams." ASK "What is 19 dh + 54 dh?" LOOK right "QR 4 and 73 dh."

**Perimeter of a rectangle, slide 10 (We Do), visual + abstract only**
- New Draw (from the problem's own Tier 2-3 line, "Write 7 and 5 on all 4 sides first"): SAY "Write 7 and 5 on all 4 sides. Tick each side as you add." ASK "How many sides are 7 cm?" LOOK right "2." mistake "Labels only 2 sides."
- Existing: SAY "Let's double each side, then add." ASK "What is 2 × 7 + 2 × 5?" LOOK right "24 cm."

### 5. Worked examples

#### Example 1: concrete + visual + abstract
Add two 3-digit numbers - one exchange, slide 8: "Work out 125 + 346." (lessons/g3-add-two-4-digit-numbers-one-exchange/index.html; guide lessons/guide3/g3-add-two-4-digit-numbers-one-exchange.json, n 8)

Build (pairs, place value counters, H T O mat)
1. Make 125 on the top row and 346 under it. ASK "How many hundreds, tens and ones in each?" LOOK right "1, 2, 5 and 3, 4, 6." mistake "Puts the 5 ones in the tens."
2. Push the ones together: 11 ones. Swap 10 ones for 1 ten counter. ASK "Can 11 ones stay in the ones column?" LOOK right "1 one stays; 1 new ten." mistake "Keeps 11 counters in the ones."
3. Push the tens together (2 + 4 + 1 = 7), then the hundreds (4). Read 471.

Draw (Steps picture: the place value chart with dots)
4. Draw the counters as dots. Ring 10 ones; draw 1 dot in the tens. ASK "Where does the ringed 10 go?" LOOK mistake "Draws it in the hundreds."

Write (existing, unchanged)
5. Ones: 5 + 6 = 11.
6. Write 1, small 1 under the tens. (New link line: "The small 1 is the ten you swapped.")
7. Tens: 2 + 4 + 1 = 7.
8. Hundreds: 1 + 3 = 4. Write 471.
Existing guide: SAY "I add 125 and 346 in columns." ASK "What is 5 + 6?" LOOK right "471"; mistake "Writes 461: forgets the small 1 in the tens."

#### Example 2: concrete + visual + abstract (fractions)
Add two or more fractions, slide 7: "Add 2/7 + 4/7. Shade both on one bar." (lessons/g3-add-two-or-more-fractions/index.html)

Build (printed sevenths strip cut into pieces; folding into 7 is not practical)
1. Lay the whole strip. Put 2 sevenths pieces on it, then 4 more in another color. ASK "How many pieces? What is each piece?" LOOK right "6 pieces, each 1 seventh." mistake "Says 7: counts the marks."

Draw
2. Draw a bar in 7 equal parts. Shade 2 blue and 4 red. ASK "How many parts in the whole bar?" LOOK mistake "Draws 2 bars (14 parts)."

Write
3. Same denominator: sevenths.
4. Add the numerators: 2 + 4 = 6. Keep the 7: 6/7.
Existing guide: SAY "I shade 2 sevenths, then 4 more sevenths on one bar." ASK "How many sevenths are shaded in all?" LOOK right "6/7"; mistake "Writes 6/14: adds the denominators."
Note: this slide's "How to do it" is empty in window.LESSON.guideSlides, so steps 3 and 4 are new written Steps too.

#### Example 3: visual + abstract only
Round to the nearest 1,000, slide 7: "Round 2,400 to the nearest 1,000." (lessons/g3-round-to-the-nearest-1000/index.html; lessons/guide3/g3-round-to-the-nearest-1000.json, n 7)

Why no Build: 2,400 cannot be built as a position. Base 10 shows 2 thousands and 4 hundreds but not distance to 2,000 and 3,000. The current card's floor line from 2,000 to 3,000 is a whole-class routine; use it once at the start of the rounding lessons, not per problem.

Draw (Steps picture: the rounding line)
1. The line goes 2,000 to 3,000 in hundreds. Mark halfway, 2,500, in red. ASK "Where is halfway?" LOOK right "2,500." mistake "Puts halfway at 2,050."
2. Put 2,400 on the line. Count the jumps: 4 back to 2,000, 6 on to 3,000. ASK "Which end is closer?" LOOK right "2,000: 4 jumps." mistake "Looks only at the thousands digit."

Write (existing)
3. The two thousands: 2,000 and 3,000. Halfway: 2,500.
4. 2,400 is before halfway. It rounds to 2,000.
Existing guide: SAY "2,400 is between 2,000 and 3,000." ASK "Is 2,400 before or after 2,500?" LOOK right "2,000"; mistake "Writes 3,000: rounds up every time."

### The existing support button on G3 (brief, not audited here)
Every G3 problem has the "Concrete/visual access" card: a "Concrete (hands-on)" list, a "Visual" list, "Teacher words", and a virtual tool for each (most often pvchart, numberline, equalgroups, paperfold, array, areatiles). For G3 it opens under More help only. It is the best source for the new Build and Draw text, after the fixes listed above.

### 6. Recommendation for G3

1. Use Build, Draw, Write for the 71 C+V+A lessons and the first 2 or 3 problems of the 34 mixed lessons. Use Draw, Write for the 39 V+A lessons.
2. Make place value counters (with decimal counters) the default G3 object; base 10 for 3-digit work only.
3. Inside a lesson, keep Build in I Do and We Do; in You Do it shows as the support button. G3 students practice the written method on their own, but the object is one tap away.
4. Write the new lines from the existing card text, with an edit pass: no floor lines per problem, no more than about 30 pieces, printed strips for odd fractions, no finger-only "concrete" lines.

Concrete switch default per unit:

| Unit | Default | Why |
|---|---|---|
| Place Value (G3.NBT.1 + Autumn Block 1) | On | Building with counters is the lesson; rounding lessons have no Build step anyway |
| Addition and Subtraction (G3.NBT.2 + Autumn Block 2) | On | Exchange is the idea |
| Area (G3.MD.1) | On | Tiles are quick |
| Multiplication and Division A (G3.OA.1) | On | Equal groups in the "Multiply and divide by N" lessons |
| Multiplication and Division B (G3.OA.2 + Spring Block 1) | On | ×10 and sharing on the mat |
| Operations and Algebra (G3.OA.4) | On | Arrays for properties |
| Fractions (G3.NF.1 + Spring Block 3) | On | Parts and wholes |
| Decimals (Spring Block 4, Summer Block 1) | On | Tenths and hundredths counters |
| Money (G3.MD.3) | On | Play money |
| Shape (G3.G.1 + Summer Block 4) | On | Checkers and straws are cheap |
| Length and Perimeter (G3.MD.2) | Off | Grid and labeled sides are enough; measuring lessons stay hands-on because measuring is the task |
| Time (G3.MD.4) | Off | Clock as the button; conversions are visual |
| Statistics (G3.MD.5 + Summer Block 5) | Off | The chart is the model |
| Position and direction (Summer Block 6) | Off | The grid is the model |

### Open questions for Tim

1. Fade inside a lesson: Build in I Do and We Do only, with the button in You Do? Or Build on every problem when the switch is on?
2. Place value counters or base 10 as the G3 default object? Counters scale to 4 digits and decimals; base 10 for 8 pairs needs about 80 flats (estimate).
3. Floor number line: keep as one whole-class routine at the start of the rounding and number line lessons, and drop it from the 221 per-problem lines?
4. May we build the new Build and Draw text from the existing Concrete/visual access card text (edited), rather than writing it fresh?
5. G3 has no printable mats in the repo (unsure: I searched file names only). Should we make a G3 mat pack (Th H T O and O . t h mat, fraction strip set, hundred square, number line strips, day line, coordinate mat)?

### Method

- Read: handoff/PLAN.md (S0, M9, L5, L6), handoff/SPED_ELL_DECISIONS.md (line 613 to end), lessons/player/PROBSTEPS.md, handoff/steps-audit/AUDIT.md and hits.csv (G3 rows), lessons/player/guide3.js (lines 340 to 365).
- Script scan (python3 -I) of all 144 G3 lessons: slide text and section from lessons/<slug>/index.html; window.LESSON (tools, guide notes, guideSlides with "How to do it", Tier 2-3 access and the Concrete/visual access card); lessons/guide3/<slug>.json; papers in lessons/papers/<slug>/.
- Counts: 2,391 teaching slides; 2,500 teaching problems (guide blocks), all with a concrete card; 1,709 slides with an SVG model; 51 slides naming a manipulative; 221 problems with a "floor line".
- Hand-read 53 lessons (first I Do, We Do and You Do problem of each, with all guide and Steps text), covering every unit; skimmed the 1st, 4th and 7th problem of 20 more.
- The C+V+A / V+A / mixed split is my judgement per lesson, so the problem counts are estimates. The Steps picture types for the examples follow PROBSTEPS.md rules; I did not open the Steps view in a browser (unsure exactly which picture each shows).

---

## Part 5. The existing Concrete/visual support (item 4, K to G3)

### Summary

- Almost every K-3 problem already has a problem-specific **Concrete/visual access** card: 12,710 of 13,252 unique problems (95.9%). The only problems without one are the Learn slide (slide 6) of each of the 540 lessons.
- Each card has two short parts, **Concrete (hands-on)** and **Visual**, written for that problem with its own numbers (91% to 97% of the concrete steps contain the problem's numbers). Under each part there is usually a button that opens a virtual tool already loaded with the problem.
- It is not really a "button" any more. Since 4 to 5 Dec it shows as part of the Guide: open with each problem in K, G1 and G2 (closable, remembered per device), and folded under "More help" in G3. The old "Additional supports" tab in A+ is hidden.
- Quality is good in K and G1, mixed in G2 and weaker in G3. In G3 more than half of the "concrete" tools are really pictures (place value chart, number line, arrays), and a few hundred concrete steps use 4-digit numbers or folds into 7 or 9 parts that will not work in class.
- **Recommendation: merge it into the new flow.** The Concrete part becomes the concrete step and the Visual part becomes the visual step. When the Concrete switch is off, only the Concrete part comes back as a "Concrete" support button. This reuses 12,700 written cards instead of writing new ones.

### How it works in the code

#### Where the content lives

- Each lesson's teacher notes are in `window.LESSON.guideSlides` inside `lessons/<slug>/index.html` (one HTML string per slide; a slide with several problems has one `<div class="gq">` per problem).
- The card is a `<details class="gsupport">` block, summary "Concrete/visual access". It is built by `_gd(support=...)` in `lessons/_kit/lessons.py` (lines 383 to 436) and `set_support_tools()` (line 654). Its parts, in order:
  1. a **Tools** row (`.gtools`, preloaded tool setups);
  2. `<h5>Concrete (hands-on)</h5>` with numbered steps, then a **✋ Concrete tool** row (`.gstool data-role="concrete"`, up to 2 tools);
  3. `<h5>Visual</h5>` with steps, then a **👁 Visual tool** row (`.gstool data-role="visual"`);
  4. `<h5>Teacher words</h5>` (one quoted line);
  5. sometimes `<h5>More ideas</h5>`.
- Tool buttons are drawn by `bestFill()` in `lessons/player/player.js` (around line 2119). Each opens the tool from `lessons/player/tools*.js` with the problem's own setup (for example `{"k":"tenframe","count":8,"frames":2,"count2":5}`). 99% of tool rows carry a setup, not a bare tool. A tool that is planned but not built shows "coming soon".

#### Where the teacher sees it (today)

| Place | What shows | Code |
|---|---|---|
| Guide, K/G1/G2 (A+ and classic) | The card moves up under "Supports" with every problem, showing only the Concrete and Visual lines. "Full card" adds the tools and Teacher words. ✕ closes it (saved on this device as `awsajPlayer:cvGuide`); Settings has "Concrete/visual access in the Guide". | `lessons/player/guide3.js` lines 344 to 391 (`EARLY = PK, PK4, K, G1, G2`) |
| Guide, G3 (and G4-G5) | Folded under "More help", in the "Additional supports" section with a chip strip: ✋ No writing access, ELL access, Tier 2-3 access, Concrete/visual access, If stuck. | `lessons/player/nav.js` lines 533 to 595 (`supportItems`, `supportChips`) |
| A+ "Additional supports" deck tab | Built (`renderSupport`, `aplus.js` lines 652 to 731) but hidden: `guide3.js` `noSupTab()` sends the deck back to the Guide (Tim, 4 Dec, option C). A+ is the default layout (`player.js` line 23). | `aplus.js`, `guide3.js` line 453 |
| Print, teacher wording | The card prints with each problem (switches "Additional supports" and "Concrete/visual access"). | `nav.js` lines 199, 644 to 731 |
| Print, student pages | An option "Concrete/visual access: pages" exists but no lesson has these pages (0 of 935). | `nav.js` line 184 |
| Slides and Steps | Not used. `probsteps.js` does not read the card. | |

So in practice, for K to G2 the card is already "always on" in the Guide, and for G3 it is two taps away.

### How often it appears (script counts)

Unique problems = problem notes with teacher wording, duplicates removed (the same note repeats on the answer slide).

| Grade | Lessons | Unique problems | With card | Cards with Concrete and Visual tool buttons | "Concrete" tool is really a picture tool | Cards with "More ideas" |
|---|---|---|---|---|---|---|
| K | 119 | 2,892 | 2,773 (95.9%) | 2,773 (100%) | 5% | 188 |
| G1 | 128 | 3,141 | 3,011 (95.9%) | 1,811 (60%) | 13% | 130 |
| G2 | 149 | 3,659 | 3,510 (95.9%) | 2,213 (63%) | 35% | 42 |
| G3 | 144 | 3,560 | 3,416 (96.0%) | 2,227 (65%) | 58% | 2,336 |

- Every card has both a Concrete and a Visual part (100%).
- The 157 lessons with no tool buttons (52 in G1, 55 in G2, 50 in G3) are exactly the lessons that are not on a pathway (strand null in `k3_lessons.json`). Their cards still have the general Tools row, but no matched Concrete tool / Visual tool buttons.
- **Generic or specific:** only 0.2% to 1.1% of concrete texts appear 5 or more times across K-3, and those are mostly the same warm-up problem reused in several lessons. Visual texts repeat a little more (2% to 4%; for example "Draw a part-whole model: 2 parts, 1 whole. Write the riyals in one row and the dirhams in another" appears 12 times). The card is tailored, not a template.
- Length: concrete steps average 21 to 23 words, visual steps 15 to 16 words. Short imperative sentences.

#### Which tools it opens (first tool of each row, unique problems)

| Grade | Concrete tool (top) | Visual tool (top) |
|---|---|---|
| K | cubes 457, ten frame 453, bundles 194, number track 149, part-whole mat 129, counting mat 109 | number line 384, dot cards 347, number track 301, ten frame 242, 2D shapes 162 |
| G1 | base 10 369, ten frame 229, cubes 134, bundles 123, 2D shapes 96, 3D shapes 94 | number line 320, bundles 187, part-whole 154, fraction bar 103, bar model 90 |
| G2 | base 10 638, coins 167, ruler 167, bar model 142, number line 138, equal groups 128 | number line 723, place value chart 252, bar model 156, part-whole 118, bundles 112 |
| G3 | place value chart 255, number line 227, equal groups 221, array 216, paper fold 209, base 10 156 | number line 514, place value chart 342, array 292, bar model 186, grid 149 |

The same tool is used for both parts in 277 K problems, 202 G1, 62 G2 and 744 G3 problems (for example `k-count-in-10s`, slide 4: ten frame and ten frame). Planned, not built, tools appear on a few hundred buttons, mostly "pour" (K, G1), "shape hunt" (G1), "estimate line" (G2) and "perimeter" (G3).

### What it gives, by kind of problem

| Kind of problem | Concrete part usually says | Visual part usually says | Fit |
|---|---|---|---|
| Counting and place value, K-G1 | counters on a ten frame, cube towers, bundles of straws, rods and cubes | draw dots in a frame, tens sticks, mark on a number line or track | Strong |
| Addition and subtraction to 20 | two ten frames, move counters to make 10 | number line jumps, part-whole model | Strong |
| Addition and subtraction, 3-digit (G2-G3) | base 10 or place value counters with exchanges | open number line, or "draw the counters in a chart" | Concrete good to 3 digits; visual often a different method from the written column |
| Multiplication and division | cups or plates of counters, rows of counters | equal-group circles, arrays, jumps of n | Good for small facts; vague for 9s and above |
| Fractions | fold or cut paper strips, paper circles | bars, number lines with dashed lines | Good for halves, quarters, thirds; impractical for 5ths to 10ths |
| Measurement | real rulers, cube trains, clocks, coins, jugs, floor lines | draw the scale, read the mark | Good, but heavy setup for some (floor lines, water) |
| Geometry | real solids, card shapes, straws, geoboards, stickers | draw and number sides, dot paper | Strong in K-G2 |
| Statistics and data | cube towers stood by the scale | lay a ruler across from the bar top | Good bridge; visual often equals the written method |

### Quality: hand-read sample

I hand-read 62 cards across all grades and strands (51 seeded-random, one per grade and strand per draw; 11 picked for large numbers and fractions). Selected examples:

| Lesson (path, slide) | What the card says | Verdict |
|---|---|---|
| Make equal groups - grouping (`lessons/k-make-equal-groups-grouping/index.html`, slide 21) | Fill 2 ten frames, count the frames: 2. Visual: 2 rows of 10 dots, ring each row. | Matches. Real CPA. |
| Count objects (`lessons/k-count-objects/index.html`, slide 23) | 9 counters on a ten frame. Visual: frame with 9 dots, tick each. | Matches the "1 empty space" trap exactly. |
| Describe position - above and below (`lessons/k-describe-position-above-and-below/index.html`, slide 20) | Circle tile, put a star tile higher, then draw it. | Strong for ELL: action shows the word "above". |
| Bonds to 10 (`lessons/g1-bonds-to-10/index.html`, slide 13) | 6 red counters, fill the frame with yellow: 4. Visual: part-whole and ten frame. | Model card. |
| Count edges on 3D shapes (`lessons/g1-count-edges-on-3d-shapes/index.html`, slides 7 to 17) | Real solids, a sticker on each edge, top, bottom, sides. | Strong; it is the lesson's own key model. |
| Recognise a quarter (`lessons/g1-recognise-a-quarter/index.html`, slide 8) | Cut a strip into the 4 unequal parts, lay them on top: not a quarter. | Strong concept work. |
| Measure length with cubes (`lessons/g1-measure-in-centimetres/index.html`, slide 9) | Visual: "Put a finger on the first cube. Touch each cube once." | Weak: the visual part is not a picture. |
| Draw bar charts (`lessons/g2-draw-bar-charts/index.html`, slide 8) | Cube towers 5, 2, 4 on graph paper, each bar as tall as its tower. | Strong. |
| Subtract a 2-digit number from a 3-digit number (`lessons/g2-subtract-a-2-digit-number-from-a-3-digit-number/index.html`, slide 12) | Concrete: exchange 400 with base 10. Visual: open number line, jump back 20 then 6. | Concrete matches; visual teaches a different method from the column the note teaches. |
| Multiples of 10 (`lessons/g2-multiples-of-10/index.html`, slide 10) | Text says rods; Concrete tool button opens a number line; Visual text says number line but its button opens a hundred square. | Tool and text do not match. |
| Compare capacity and volume (`lessons/g2-compare-capacity-and-volume/index.html`, slide 13) | "Write each amount on a card in mL. Order the cards." | Not concrete (cards with numbers). No tool buttons. |
| Compare units (`lessons/g2-compare-units-inches-feet-yards-and-centimetres/index.html`, slide 23) | 3 rulers by a yard stick. | Good idea; needs foot rulers and a yard stick (unsure the school has them). |
| Subtract two 3-digit numbers (`lessons/g3-subtract-two-4-digit-numbers-more-than-one-exchange/index.html`, slide 8) | 402 with place value counters; visual: draw the counters, cross out, write the small digit. | Strong; visual leads into the written column. |
| Equivalent fractions on a number line (`lessons/g3-equivalent-fractions-on-a-number-line/index.html`, slides 15 and 20) | Fold strips into 6 and 3 parts; slide 20: into 5 and 10 parts. | Sixths and thirds possible; fifths and tenths will not be accurate. |
| Compare and order non-unit fractions (`lessons/g3-compare-and-order-non-unit-fractions/index.html`, slide 13) | Fold 4 strips into 3, 9, 5 and 7 parts. | Not practical. Should be visual first. |
| Divide a 1- or 2-digit number by 100 (`lessons/g3-divide-a-1-or-2-digit-number-by-100/index.html`, warm-up, slide 2) | Build 4,215 with base 10 blocks, take away 1,342. | Not practical (4 thousand cubes). |
| 9 times-table and division facts (`lessons/g3-9-times-table-and-division-facts/index.html`, slide 22) | "Make cups of 9 counters. Add 1 cup each time." Concrete tool opens a number line. | Vague, and the tool is a picture. |
| Round to the nearest 100 (`lessons/g3-round-to-the-nearest-100/index.html`, slide 19, Exit 2) | Floor line for each number, walk to the nearer hundred. | Good for SPED, but heavy setup for one exit item. |

#### Patterns

**Strengths:** tailored to each problem with its numbers; almost complete coverage; short sentences an instructional assistant can follow; ordinary school materials; tool buttons give a virtual twin already loaded with the numbers.

**Weaknesses**
1. **Concrete drifts into pictorial with age.** A "concrete" tool that is really a picture tool: 5% in K, 13% in G1, 35% in G2, 58% in G3. Some concrete texts are "write on cards" or "shade a hundred square".
2. **Impractical concrete steps in G2-G3.** 80 G2 and 361 G3 concrete steps use 4-digit numbers; fraction folds into 5ths to 10ths; floor lines for single items. These should be visual, then abstract.
3. **Tool and text do not always match.** A rough script check (the material named in the text against the tool opened) flags 13% to 22% of cards per grade. Many are near matches (a ruler for a paper strip), but some are clear mismatches (Multiples of 10 above). Rough figure, unsure.
4. **Visual sometimes is not a picture,** or is the same as the abstract step, or uses a different method from the note's written method.
5. **157 off-pathway lessons in G1-G3 have no matched tool buttons.**
6. **A second "Teacher words" line.** The card's Teacher words line is different from the note's main Teacher words in more than 99% of problems, so the teacher has two "say" lines per problem (overlaps with Job 4).
7. **Language.** Steps are teacher directions with no student sentence frame (frames sit in ELL access) and no picture of the materials. The action carries the meaning for Arabic-L1 students, which is good.
8. **Saved per device, not per class** (`awsajPlayer:cvGuide`, not `awsaj_class`).

### The other supports on the same strip (overlap only)

Counted on all K-3 problems (script):

- **Tier 2-3 access** (every problem): 63% (K, G1), 57% (G2) and 44% (G3) name a manipulative ("Build both with base 10"). It often repeats the card's Concrete part in one line.
- **If stuck** (29% of K problems down to 6% in G3): a reteach gate; some name a manipulative.
- **No writing access** (96% of K-G2 problems, none in G3): how students answer, not how they think. Often names the same tool.
- **ELL access** (every problem): frames and choral work. No overlap, but it is the natural partner of the concrete step (say the frame while doing the action).

### Recommendation

#### Options

| Option | Pros | Cons |
|---|---|---|
| **A. Keep as is** (card in the Guide; on for K-G2, under More help in G3) | No work. Teachers who know it keep it. | It stays an "extra" the teacher reads, not part of the problem's flow. Slides and Steps never show it. Does not meet Tim's 7 Dec decision. |
| **B. Merge into the new flow** (Concrete part becomes the concrete step, Visual part becomes the visual step, before the existing abstract step) | Reuses 12,700 tailored cards: no need to write new steps. One place for the teacher to look. Lowers teacher load: one sequence per problem instead of Teach plus a card. | Needs a clean-up pass (items 1 to 5 above). The card's own Teacher words and the main SAY must be joined into one line per step. |
| **C. Split into separate Concrete and Visual supports** (two buttons) | Fits the Concrete switch well: Concrete can be a button by itself. | Visual as a button contradicts "visual is part of every problem". Two more chips on an already full strip (cognitive load). |

#### Recommended: B, with the Concrete part split out only when the switch is off

1. **Default (Concrete switch on):** each K-3 problem runs Concrete (the card's Concrete part, with its ✋ tool), then Visual (the card's Visual part, with its 👁 tool), then the existing abstract/written step and wording. The card disappears as a separate block.
2. **Concrete switch off (saved per class in `awsaj_class`, like the groups):** Visual, then abstract. The card's Concrete part shows as one **Concrete** support chip on each problem, so the teacher can still use it for one group. This is the only "split" that is needed.
3. **Visual-only problems:** where the concrete step is impractical (4-digit numbers, folds past sixths, setup-heavy single items), mark the problem as visual-only in the data. The flow is then visual, then abstract, and no Concrete chip appears. My script finds roughly 450 to 600 such G2-G3 problems (unsure; needs a hand pass).
4. **Before merging, fix the data:** tool buttons for the 157 off-pathway G1-G3 lessons; tool and text mismatches; visual parts that are not pictures; G3 "concrete" parts that are really pictures (move them to Visual, or mark visual-only).
5. **Retire** the "Concrete/visual access" name, the hidden A+ tab code (`aplus.js` lines 652 to 731) and the `awsajPlayer:cvGuide` device switch once the flow is live. Keep the other supports as they are.

Pros: one flow, written content reused, one switch, and G3 gets the same treatment as K-G2 (today it is under More help). Cons: the clean-up is real work (most in G2-G3), and the merge touches `guide3.js`, `nav.js`, `probsteps.js` and the slides together, so do it with the L5 Steps pass, as PLAN.md suggests.

### Open questions for Tim

1. Is B (merge, with a Concrete chip only when the switch is off) the direction you want, or do you want a separate Visual chip as well?
2. In G3, should "place value counters" and "paper strip folds" count as concrete, or should G3 number work default to visual, then abstract, with concrete only for measurement, geometry and small facts?
3. Should the card's own "Teacher words" line be dropped when it merges, keeping only the main SAY line, to cut teacher reading?
4. Should the Concrete switch be per class only, or also per unit (for example off for G2 place value to 1,000, on for G2 fractions)?
5. Do teachers use the virtual tool buttons in class, or the real objects? This decides whether each step keeps one button or two.

### Method

- Code read: `lessons/player/aplus.js`, `nav.js`, `guide3.js`, `player.js`, `nopencil.js` (the parts cited above), `lessons/_kit/lessons.py` (`_gd`, `set_support_tools`), `lessons/_kit/tools_catalog.py`.
- Script (python3 -I) over all 540 K-G3 lessons: parsed `window.LESSON.guideSlides`, split slides into problems by `<div class="gq">`, removed duplicate notes, read each `details.gsupport` card's parts and tool rows. 19,534 slide-problem notes, 13,252 unique problems, 12,710 cards.
- "Picture tool used as concrete" uses my own list of pictorial tool keys (number line, bar model, place value chart, array, equal groups, hundred square and others). The tool and text mismatch check is a rough keyword match. Both are approximate.
- Hand-read 62 cards (seeded random sample by grade and strand, plus targeted large-number and fraction cases).
- Unsure: whether teachers use the Guide's Full card tools; whether the school has foot rulers and yard sticks; the exact number of visual-only problems.
