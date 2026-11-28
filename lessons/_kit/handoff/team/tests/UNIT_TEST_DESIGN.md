# Unit tests and vertical diagnostics: design (for Tim to approve)

Tim's request 11 (lessons/HANDOFF.md): custom pre- and post-tests in our style for every unit and grade, a vertical
diagnostic per domain across PK-5 that finds where a student's skills stop, and a map of how units flow between grades.
**This is the design only. Nothing is built until Tim says yes** (see "Decisions for Tim" at the end).

Files in this folder:
- `UNIT_TEST_DESIGN.md`: this document.
- `unit_map.json`: the unit progression map as data (129 site units: 98 core + 31 supplement).
- `unit_map.md`: the same map as readable tables (strand by grade, then every unit with its flows).
- `build_unit_map.py`: rebuilds both from the site, so the map never drifts from the Units tab.
  `python3 build_unit_map.py` (needs Node + Playwright, already on the build machine).
- `coverage.json`, `gaps_by_lesson.md`: the CCSS domain exam items (made 24 Nov). The tests reuse their problem types.

---

## Tim's requirements (27 Nov) — apply to every unit test and diagnostic, whatever the item source
1. **Every item carries its CCSS code** (shown in the teacher key and the data; on the student page only if Tim asks).
   This includes any item adapted from White Rose material (see WRM_ASSESSMENTS_REVIEW.md).
2. **Hit the CCSS**: every test covers its unit's CCSS standards, and only grade-appropriate CCSS content (e.g. no
   decimals before G4, no percentages in K-G5). A build check lists each unit's standards and fails a test that misses
   one or includes an off-grade standard.
3. **Our lesson formatting**: big and spacious like the lesson sheets (one problem per cell, large pictures, landscape
   answer boxes sized from the answer, digit strips for long numbers, graph-paper work areas for multi-step), not the
   dense WRM page layout.
4. **Very little language**: one short sentence per prompt, one command verb, word-bank words only, a picture or
   model wherever possible; reading must not be the barrier.

---

## 1. Unit progression map (PK-5)

### What a "unit" is
A unit is one core unit on the site's **Units** tab: grade > domain > unit (a White Rose block, e.g. G2 NBT unit 1
"Place Value", 14 steps). Id = `grade.domain.number`, e.g. `G2.NBT.1`. There are **98 core units**
(PK 18, K 14, G1 11, G2 12, G3 14, G4 15, G5 14). The 31 "Awsaj supplement lessons" units (1 to 6 steps each, mostly
the CCSS gap lessons) do not get their own tests: each is tested with the core unit named in its `test_with`
(same grade, domain and strand, nearest in time).

For each unit the map holds: strand (and sub-strand), the weeks it is taught (from the calendar, `schedule.json`),
steps and how many are built (READY), the grade-level CCSS codes and the other-grade codes, the pacing domain unit
and domain exam it sits under, the domain exam items it must prepare for (from `coverage.json`, 248 items matched),
and its flows: `comes_from` (units it builds on) and `flows_into` (units that build on it).

### Strands (the domains of the diagnostics)
The CCSS domains (CC, OA, NBT, NF, MD, G) mix very different skills (MD holds money, time, length, data), so the map
uses 12 maths strands, 2 with sub-strands:

| Strand | Sub-strands | Grades |
|---|---|---|
| Counting & cardinality | | PK-K |
| Place value (incl. compare, order, round, negative numbers) | | K-G5 |
| Addition & subtraction | | PK-G4 (G5 inside "Four Operations") |
| Multiplication & division | | PK-G5 |
| Fractions | | K-G5 |
| Decimals (no percentages: Grade 6) | | G4-G5 (CCSS: none in G3) |
| Patterns, algebra & ratio | | PK, G5 (K-G4 only as patterns inside other units) |
| Measurement | length & perimeter; mass & capacity; area & volume; converting units | PK-G5 |
| Money | | K-G3 |
| Time | | K-G3 |
| Data & statistics | | G1-G5 (PK sorting) |
| Geometry | shape; position & direction | PK-G5 |

### Strand by grade (unit id without the grade, and its first week)

| Strand | PK | K | G1 | G2 | G3 | G4 | G5 |
|---|---|---|---|---|---|---|---|
| Counting | CC.1 W01, CC.2 W04, CC.3 W07, CC.4 W10, CC.5 W13, CC.6 W20, CC.7 W27 | CC.1 W01, CC.2 W05 | · | · | · | · | · |
| Place value | · | NBT.1 W19, NBT.2 W20 | NBT.1 W04 | NBT.1 W01 | NBT.1 W11 | NBT.1 W01, NBT.5 W37 | NBT.1 W01 |
| Add & subtract | OA.1 W29 | OA.1 W10, OA.2 W15 | OA.1 W01 | NBT.2 W04 | NBT.2 W14 | NBT.2 W03 | · |
| Multiply & divide | CC.8 W32 | OA.3 W08 | OA.2 W29 | OA.2 W09, OA.1 W10 | OA.1 W02, OA.2 W04 | OA.1 W06, NBT.3 W06 | NBT.2 W02 |
| Fractions | · | G.2 W33 | G.2 W16 | G.1 W26, NF.1 W35 | NF.1 W07 | NF.1 W11, NF.2 W16 | NF.1 W14, NF.2 W16, NF.3 W19 |
| Decimals | · | · | · | · | · | NF.3 W17 | NBT.3 W05 |
| Patterns, algebra, ratio | G.7 W39 | · | · | · | · | · | OA.2 W12, OA.1 W31, OA.3 W38 |
| Length & perimeter | MD.2 W18 | MD.1 W21 | MD.2 W20 | MD.1 W14 | MD.2 W20 | · | · |
| Mass & capacity | G.1 W03, MD.1 W12 | MD.2 W22 | MD.3 W22 | MD.2 W18 | · | · | · |
| Area & volume | · | · | · | · | MD.1 W19 | MD.1 W26, MD.4 W32 | MD.2 W21 |
| Converting units | · | · | · | · | · | MD.3 W29 | MD.1 W20 |
| Money | · | MD.3 W36 | MD.1 W26 | MD.3 W19 | MD.3 W22 | · | · |
| Time | · | MD.4 W37 | MD.4 W22 | MD.4 W20 | MD.4 W24 | · | · |
| Data | · | · | MD.5 W23 | MD.5 W23 | MD.5 W26 | MD.2 W27 | MD.3 W25 |
| Shape | G.2 W06, G.3 W09, G.4 W24, G.5 W30 | G.1 W27 | G.1 W12 | G.2 W28 | G.1 W28 | G.1 W21 | G.1 W26 |
| Position | G.6 W34 | G.3 W25 | G.3 W18 | · | G.2 W38 | G.2 W23 | G.2 W29 |

Full names, weeks, CCSS, step counts and flows for every unit: `unit_map.md` section 2.

### How the flows are made
1. **Same strand, through the grades**: the units of a strand (or sub-strand) are put in order by grade and week,
   and each one flows into the next: PK.CC.7 > K.CC.1 > K.CC.2; K.NBT.2 > G1.NBT.1 > G2.NBT.1 > G3.NBT.1 >
   G4.NBT.1 > G4.NBT.5 (negative numbers) > G5.NBT.1.
2. **Other strands it draws on** (rule table `PREREQ` in `build_unit_map.py`): place value draws on counting;
   add/subtract on place value; multiply/divide on add/subtract and place value; fractions on multiply/divide;
   decimals on place value and fractions; area/volume on multiply/divide and length; converting units on
   multiply/divide, decimals, length and mass. The link goes to the latest such unit taught before it in the same
   grade, or the previous grade if there is none. Example: G4.MD.3 Converting units comes from G4.NBT.1, G4.NBT.3,
   G4.NF.3 (decimals) and G3.MD.2 (length).
3. The pre-test "Ready?" part is built from the `comes_from` units, and the diagnostic ladders follow the
   same-strand chain.

### What the map shows (worth knowing before building)
- **Money and time stop after G3** (no G4-G5 unit). G4-G5 meet them only inside converting units and word problems.
  The diagnostics for money and time end at G3.
- **Length stops at G3**, then continues as converting units (G4-G5); mass and capacity stop at G2.
- **Fractions start in Geometry** in K-G2 (K.G.2, G1.G.2, G2.G.1) and move to NF in G2 unit "Fractions B".
- **Decimals start in G4, where the CCSS starts them** (Tim, 27 Nov: "decimals need to start both for lessons and
  also for assessment where they do in the CCSS not in WRM"). No G3 decimal unit, test, pre-test, ladder rung or
  item: Grade 3 tests (and every Grade 3 money item) use no decimal point (money is "QR 3 and 45 dh"). G4.NF.3 is
  tenths and hundredths only (4.NF.C.5-7, money and measures 4.MD.A.2), introduced from fractions with denominators
  10 and 100; its pre-test "Ready?" part draws on fractions (G4.NF.1/NF.2), not on decimals. Thousandths, rounding
  decimals and decimal + − × ÷ are G5.NBT.3 (5.NBT.A.1-4, 5.NBT.B.7). Percentages are Grade 6 (6.RP.A.3c): no
  percentage item in any K-G5 test. The decimals ladder starts at G4.NF.3.
- **Enrichment lessons are never tested** (Tim, 27 Nov): a lesson with L['enrichment'] (beyond the K-5 CCSS) is off
  its grade's calendar and Units tab and is listed on the site under "Enrichment (beyond CCSS)". It gets no unit-test,
  pre-test, ladder or domain-test item. First case: the G5 pie charts (Read and interpret pie charts, Pie charts with
  percentages, Draw pie charts; White Rose Year 6, 6.RP.A.3 / 6.SP): **no pie chart item in any G5 unit test**. G5.MD.3
  Statistics is tested on its CCSS lessons only (unit_map.json rebuilt without the pie chart steps; its domain-test
  exam_items never had a pie chart item). The White Rose G5 Statistics end-of-block paper is marked "skip the pie chart questions".
  Second case (review 6, 27 Nov): G5 Circles (parts of a circle, 7.G.B.4): **no circle item in any G5 unit test**; G5.G.1
  Shape is tested without it (unit_map.json rebuilt). The White Rose G5 Shape paper is marked "skip the circle questions".
- **Algebra has a gap K-G4**: patterns live inside other units (4.OA.C in the G4 OA supplement). The algebra ladder
  is short (PK patterns, then G4 patterns/rules, then G5).
- **Units split across the year**: some units have steps taught far from the rest (field `other_weeks`, e.g.
  G3.OA.2 W04-W07 plus W17-W18 and W32). The post-test tests only the main weeks; later steps are tested in the unit
  they are taught with.
- **Units taught after the domain exam** (e.g. K.MD.3 Money W36, K.G.2 Fractions W33): their
  post-tests are the only check; no exam items to mirror.
- One unit (G2.MD.3 Money) matched only 2 of 5 step titles to the calendar (the calendar uses "Count money - pence");
  its weeks W19-W20 are right.

---

## 2. Pre- and post-test per unit per grade

### Count
98 units: the 80 K-G5 units get a pre- and a post-test (**160 tests**); the 18 PK units get one teacher
observation card each, used before and after (see below). One blueprint per unit drives both.

### The blueprint (one per unit)
Each unit gets a list of **4 to 8 skills**. A skill = one or two steps of the unit (the lesson ids), its CCSS code
and its problem type in the domain exam format. Every item on both tests is tagged with its skill, so a student's
pre and post can be compared skill by skill. The domain exam items for that unit (`exam_items` in the map, from
`coverage.json`) must each appear as a skill, in the exam's format, so the post-test is also exam practice.

### Length and parts

| Grade | Pre-test | Post-test | Pages (A4, our sheet) | Time |
|---|---|---|---|---|
| PK | 5 "Show me" tasks, 1 to 1 | 6 tasks, 1 to 1 | teacher card + class record | 3-5 min each child |
| K | 2 Ready + 5 New = 7 | 6 New + 2 Exam style = 8 | 2 | 15 min, read aloud |
| G1-G2 | 3 Ready + 6-7 New = 10 | 7 New + 3 Exam style = 10 | 2 | 20 min, read aloud |
| G3-G5 | 3 Ready + 8 New = 11 | 8 New + 3 Exam style + 1 Explain = 12 | 2-3 (cap 3) | 30 min |

Parts (each a colored bar, like the sheet's sections):
- **Ready?** (pre only, grey bar): 2-3 items from the key skills of the `comes_from` units, at the earlier grade's
  level. Shows if the student can start the unit. A student with 0 or 1 here takes the diagnostic for that strand.
- **New** (both, blue bar): one item per skill, in the order the lessons teach them. Same skills, same picture
  model, same answer format on pre and post; only the numbers change (parallel forms).
- **Exam style** (post only, red bar, like the site's DOMAIN EXAM rows): 2-3 items copied in format from the domain
  exam (`coverage.json`: same problem type, same picture, same answer format, new numbers), so nothing on the exam
  is new to the student.
- **Explain** (post only, G3-G5; the last item): one True/False + "Explain" or "Who is right?" item with a sentence
  frame, as in our You Do. G1-G2 get one too if the exam has one (e.g. G2 NBT Q12).

### How pre and post differ

| | Pre-test (before the unit) | Post-test (after the unit) |
|---|---|---|
| When | Day 1 of the unit's first week, before lesson 1 (in place of the warm-up) | Last day of the unit, at least 2 days before the domain exam |
| Purpose | Who is ready, which skills some students already have, how to group | What was learned, what to reteach before the exam |
| Ready? part | Yes (2-3 items, earlier units) | No |
| New part | Easiest form of each skill (star 1) | The same skills, star 1 and star 2 (one step harder: crossing 100, a zero digit) |
| Exam style | No | Yes, 2-3 items |
| Explain | No | Yes (G3-5; G1-2 where the exam has one) |
| Numbers | Form A | Form B (new numbers, same types) |
| Reported as | Per skill: Got it / Not yet; "Ready" yes or no | Per skill: Got it / Nearly / Not yet; unit % and band; growth from pre |

Pre-tests for units taught before any lesson of that strand in the grade (e.g. G2.NBT.1 in W01) also serve as the
start-of-year check for that strand.

### Our style (same rules as the sheets)
- **Sheet look**: the student sheet's header (name, date, class, grade color), colored section bars, numbered cells,
  big plain pictures from `svg.py` and the batch helpers (base ten, place value tables, number lines, ten frames,
  arrays, clocks, coins and notes, shapes), Andika/Lexend fonts, the same page caps and `check_layout.py` checks.
  Title on the bar: "Before the unit: Place Value" / "After the unit: Place Value". No I-can box, no stars printed
  (stars stay in the answer key), no hints.
- **SPED/ELL wording**: one command verb per prompt (Write, Circle, Draw, Count, Match, Color, Find, Fill in),
  about 12 words or fewer, word bank terms only (`WORDBANK.md`; PK-K say the Early words), no idioms, the same
  wording as the lessons used for that skill, a picture or model with every K-G2 item. Names from our lessons
  (Tiny, Amir, Noor, Sara, Ali, Mo). Explain items give the sentence frame. Read-aloud is always allowed (the test
  checks maths, not reading); K-G2 are always read aloud.
- **Stacked fractions** everywhere (the `sfrac` markup from `fstack`, never a/b), mixed numbers with the whole beside.
- **Money** in QR and dh only, our coin and note pictures; no decimal point before Grade 4 (G3 writes "QR 3 and 45 dh").
- **Answer boxes**: landscape (wider than tall), sized from the answer (request 10: width >= characters x 9 mm
  in G3-5, 11 mm in K-2, plus margin); answers of 5+ characters or any decimal get the **digit strip** (one square
  per digit, printed comma or decimal point). Items that need working get the graph-paper work area beside them,
  as in the sheets (`render_sheet2.with_workspace`).
- **CCSS test problem types** from `coverage.json`: "write under bar" column sums, "symbol in circle" for > < =,
  "circle letter" multiple choice, "answer + label", "fill blank", "draw", "draw hands", "write True/False",
  "area with unit squared", "mixed number", and so on. The test uses the exam's own type for each skill.
- **No timers, no trick items.** Items go from easiest to hardest inside each part.

### Never the exam's own items
Exam style means the exam's **format and problem type with different numbers and contexts**, never the exam's own
numbers: students must not see real exam questions before the exam. `render_test.py` checks every test item against
the exam items in `coverage.json` (the item's numbers and the exam row's numbers) and refuses to build a test that
repeats any exam number set. The same rule applies to Ready, New and diagnostic items.

### Scoring
- 1 point per answer box. Items with 2 boxes (e.g. "___ tens ___ ones") score 1 only when both are right. Explain
  items score 0, 1 or 2 with a 3-line rubric in the key (2 = right answer + reason with the frame, 1 = one of them).
- Per skill (usually 1 item pre, 1-2 items post): **Got it** = all right, **Nearly** = some right or one slip
  marked in the key as "careless" (e.g. 1 more digit wrong), **Not yet** = none.
- Unit score = points / total, shown with a band: **80%+ secure**, **50-79% developing**, **below 50% reteach**.
- Pre to post: growth per skill (Not yet > Got it) and in points. The key lists, for every item, the lesson to
  reteach if it is wrong (from the item's skill > step > lesson id).
- Grouping from the pre-test, the same 3 tiers as our plans: Low = Ready 0-1 (go to the diagnostic), Mid = Ready
  2-3 and New below half, High = New half or more (give the stretch / star 3 tasks in those lessons).

### PK (observation, not a written test)
PK children do not take a written test. Each PK unit gets a **teacher card** of 5-6 "Show me" tasks with the real
objects or the slide picture (e.g. "Give me 4 bears", "Which tower has more? Point.", "Show me a triangle"), the
exact words to say (English + the Arabic key word), and what counts as a yes. Recording: tick / half / cross per
task on a class grid. The same card is used before and after (it is observation, so repeating it is fine). The PK
counting cards are the first rungs of the K counting diagnostic.

---

## 3. Vertical diagnostic per strand (PK-5)

### What it is
One **ladder** per strand. Each rung is one core unit of that strand in map order (the same-strand chain), from
the earliest grade to G5. A rung = **3 items** of that unit's key skills (its "anchor" skills), easiest first, in
Form C (new numbers, not the pre or post items). 12 ladders (measurement and geometry have one ladder that walks
through their sub-strands in order):

| Ladder | Rungs (unit ids in order) | Rungs |
|---|---|---|
| Counting | PK.CC.1-CC.7, K.CC.1, K.CC.2 | 9 (PK rungs oral) |
| Place value | K.CC.2*, K.NBT.1, K.NBT.2, G1.NBT.1, G2.NBT.1, G3.NBT.1, G4.NBT.1, G4.NBT.5, G5.NBT.1 | 9 |
| Add & subtract | PK.OA.1, K.OA.1, K.OA.2, G1.OA.1, G2.NBT.2, G3.NBT.2, G4.NBT.2 | 7 |
| Multiply & divide | PK.CC.8, K.OA.3, G1.OA.2, G2.OA.2, G2.OA.1, G3.OA.1, G3.OA.2, G4.OA.1, G4.NBT.3, G5.NBT.2 | 10 |
| Fractions | K.G.2, G1.G.2, G2.G.1, G2.NF.1, G3.NF.1, G4.NF.1, G4.NF.2, G5.NF.1, G5.NF.2, G5.NF.3 | 10 |
| Decimals | G4.NF.3, G5.NBT.3 (no G3 rung; no percentages) | 2 |
| Patterns, algebra, ratio | PK.G.7, (G4.OA.2 supplement), G5.OA.2, G5.OA.1 | 4 |
| Measurement | length PK-G3, mass/capacity PK-G2, area/volume G3-G5, converting G4-G5 | 17 |
| Money | K.MD.3, G1.MD.1, G2.MD.3, G3.MD.3 | 4 |
| Time | K.MD.4, G1.MD.4, G2.MD.4, G3.MD.4 | 4 |
| Data | G1.MD.5, G2.MD.5, G3.MD.5, G4.MD.2, G5.MD.3 | 5 |
| Geometry | shape PK-G5, position PK-G5 | 18 |

\* a rung shared with the counting ladder (teen numbers as 10 and some more).

### Stop rule
1. **Start** at the rung of the unit the student's grade taught last in that strand, minus one grade
   (a G4 student starts place value at G3.NBT.1). For a student known to be far behind (IEP / SPED list), start
   two grades down.
2. A rung is **passed** with 2 or 3 of its 3 items right, **failed** with 0 or 1.
3. **Go down** one rung at a time until 2 rungs in a row are passed (the floor). If the first rung is passed,
   the floor is that rung; go up.
4. **Go up** one rung at a time until 2 rungs in a row are failed (the ceiling), or the top rung, or 25 minutes
   (split into two sittings for K-G2).
5. For PK-K rungs the teacher reads every item and the student answers by pointing, saying or writing.

The teacher does not need to work this out live: the printed booklet has a **rung strip** on the cover
(boxes for each rung: tick passed / cross failed) and the rule printed under it: "2 ticks in a row going down:
stop going down. 2 crosses in a row going up: stop."

### How it reports "skills stop at"
For each student and ladder, one line:

> **Place value: skills stop at G2 Place Value (G2.NBT.1).** Secure up to G1 Place Value (to 100).
> Next to teach: 3-digit numbers (hundreds, tens, ones), lessons G2 "Hundreds", "Represent numbers to 1,000".
> Gaps inside the secure rungs: G1 "Compare numbers" (1 of 3 wrong).

- **Skills stop at** = the first failed rung above the highest passed rung (the unit where learning should start).
- **Secure up to** = the highest passed rung with the rung below it also passed.
- **Next to teach** = the failed rung's items that were wrong, each mapped to its lesson (step > lesson id), with
  links to those lessons' slides and sheets on the site (the READY lessons can be used as catch-up).
- A class view: one row per student, one column per rung, green / amber / red, sorted by "stops at", so the teacher
  can form catch-up groups. The same "stops at" line is shown on the pre-test report when a student took the
  diagnostic after a low Ready score.

### When it is given
- Start of year (W01-W02) for new students and SPED/ELL students, the 3-4 ladders of the strands their grade
  teaches first.
- Any time a pre-test Ready score is 0 or 1 (that strand only).
- Optional again in the spring to show growth (same ladders, Form C again is fine after 4+ months, or Form D).

---

## 4. How they render, where they live, keys, data entry

### Content as data (like the lessons)
- `lessons/_kit/tests/defs/<unit id>.py` (e.g. `G2_NBT_1.py`) defines `T = dict(unit="G2.NBT.1", skills=[...],
  pre=[...], post=[...])`. Each item is the same dict as a sheet problem (`q` or `prompt`/`svg`/`work`, `a`) plus
  `skill`, `part` (ready / new / exam / explain), `form` (A / B / C), `ccss`, `type` (the coverage.json answer
  format) and `exam` (the coverage row, e.g. "G2 NBT Q7") where it mirrors an exam item. Items use the existing
  helpers (`fr`, `frs`, `calc`, `mc`, `TF`, `tf_rows`, `table`, `pvt`, `nline`, `cg`, `b10`, money and clock SVGs,
  `fstack` for fractions), so they look exactly like lesson items.
- Numbers for computed items come from small functions with the answer computed in code (never typed twice), and
  each skill has Forms A, B, C (pre, post, diagnostic) from the same function with different seeds.
- `lessons/_kit/tests/ladders.py` lists each ladder's rungs (read from `unit_map.json`) and takes each rung's
  3 items from that unit's Form C anchor skills, so the diagnostics are assembled, not written again.

### Renderer (reuse the sheet renderer)
- `lessons/_kit/render_test.py`: a thin wrapper on `render_sheet2.build_html` (cells, answer boxes, digit strips,
  workspaces, flattened SVGs) and `print_sheet.js` (Chromium to PDF), with a test header (name, date, "Before / After
  the unit: <name>", a score box per part) and the part bars. `check_layout.py` runs on every test (page cap,
  box sizes, nothing cut).
- Outputs per unit: `pre.pdf`, `post.pdf`, `key.pdf`. Per ladder: `diagnostic.pdf` (cover with the rung strip,
  one section per rung with a grey "Rung 5 · G2 Place Value" label) and `diagnostic-key.pdf`.
- Optional later: the same items in the lesson player as a slide set (one item per slide) for whole-class oral
  pre-tests in K-G1. Not in the first build.

### Where they live on the site
- Files: `lessons/tests/<grade>-<unit slug>/pre.pdf, post.pdf, key.pdf` and
  `lessons/tests/diagnostic/<ladder>.pdf, <ladder>-key.pdf`; a list `lessons/tests/index.json`
  (unit id, grade, domain, unit name, files), written by the renderer like `lessons/index.json`.
- **Units tab**: each unit header gets a "TESTS" chip (Before / After / Key), added by a `patch_site_tests.py`
  step next to `patch_site_lessons.py`.
- **Weekly Pacing**: a grey "Pre-test" chip in the unit's first week and a blue "Post-test" chip in its last week
  (before the red DOMAIN EXAM row).
- **New page "Diagnostics"** (top bar, beside Common Core): the 12 ladders, each with booklet, key, how to give it,
  and the class "stops at" view when scores are entered.
- Keys open only for signed-in teachers (the My Teaching sign-in) if Tim wants them hidden from students;
  otherwise plain links like the sheets.

### Teacher answer keys
One `key.pdf` per test, the same layout as the student test with the answers in red in the boxes (like
`render_sheet.answer_key`), and beside each item: the skill, the lesson it was taught in, the stars, what counts
as right (and as "careless"), the common wrong answer and what it means (e.g. "537 for 573 ◯ 537: the student compared the ones
first"), and "If wrong, reteach: <lesson>". The last page is a **class record grid** (students down, items across,
part totals, band) to fill in by hand. Diagnostic keys add the stop rule and the rung strip.

### Data entry
Recommended: **My Teaching tracker** (the existing Cloudflare Worker + D1 behind the site's sign-in):
- a table `test_scores (teacher, class, student, test_id, form, item, score, date)` and a page in My Teaching:
  pick the class and test, a grid of students x items, tap 1 / 0 (or 0-1-2 for Explain); totals, bands,
  per-skill Got it / Nearly / Not yet and pre-to-post growth are worked out on the page.
- For a diagnostic: tick each rung's 3 items; the page applies the stop rule and writes the "stops at" line.
- Export to CSV for PowerSchool / a Google Sheet.
- Students are entered by first name or class number only (no full names on the server), as with feedback notes.

Fallback (no Worker change): a Google Sheet template per class with the same grid and formulas, linked from the
Diagnostics page. The paper record grid in every key works with either.

---

## 5. Worked sample: the place value strand

### 5.1 Plan for the whole strand
| Unit | Grade, weeks | Skills (blueprint) | Exam items mirrored (coverage.json) |
|---|---|---|---|
| K.NBT.1 Place Value within 50 | K W19-W20 | count 20-50; tens and ones (pictures); partition; number line to 50 | K NBT Q1-Q3 (tens and ones, 10 + __ = teen) |
| K.NBT.2 Place Value within 100 | K W20 | count 50-100; tens to 100; compare (same tens / any) | (K NBT exam W21) |
| G1.NBT.1 Place Value | G1 W04-W08 | tens and ones; place value chart; partition; words; number line; compare; count in 2s, 5s, 10s | G1 NBT Q1-Q6 |
| G2.NBT.1 Place Value | G2 W01-W03 | hundreds; H T O pictures; partition (expanded, words); 1/10/100 more or less; number line to 1,000; compare and order; count in 5s, 10s, 50s, 100s | G2 NBT Q1-Q7, Q11, Q12 |
| G3.NBT.1 Place Value | G3 W11-W14 | thousands; partition to 10,000; 1,000 more or less; number line; compare and order; round to 10, 100, 1,000 | G3 NBT Q1-Q4 (rounding) |
| G4.NBT.1 Place Value | G4 W01-W03 | numbers to 1,000,000 (read, write, words); value of a digit; x 10 relationship; partition; compare and order; round within 1,000,000 | G4 NBT Q1-Q5 |
| G4.NBT.5 Negative Numbers | G4 W37-W38 | negative numbers on a line; count through 0; compare | (none) |
| G5.NBT.1 Place Value | G5 W01-W02 | numbers to 10,000,000; powers of 10; compare and order any integers; round any integer; negative numbers | G5 NBT Q1-Q2 (x 10 / one tenth of a digit; powers of 10) |

Pre-test "Ready?" parts come from the unit before it in this chain (G2.NBT.1 Ready = G1.NBT.1 skills).
The diagnostic ladder is the 9 rungs in 5.4.

### 5.2 G2.NBT.1 Place Value (G2 W01-W03): pre-test (Form A, 10 items, 2 pages, read aloud)
Ready? (from G1.NBT.1)
1. [base ten: 4 tens, 7 ones] Write the number. **47**
2. Write the next 2 numbers. 98, 99, ___, ___ **100, 101**
3. Write <, > or = in the circle. 56 ◯ 65 **<**

New
4. [3 hundred flats] How many hundreds? ___ hundreds **3** (exam Q2)
5. [2 flats, 5 rods, 3 cubes] What number is it? ___ **253** (exam Q4)
6. 4 hundreds, 2 tens and 9 ones. Write the number. ___ **429** (exam Q1 type)
7. Partition 587. ___ + ___ + ___ **500 + 80 + 7** (exam Q6)
8. Count in 10s. 538, 548, ___, ___ **558, 568** (exam Q5 type)
9. 10 more than 296 is ___. **306** (exam Q11 type)
10. [number line 0 to 1,000, marked every 100, arrow at 600] Write the number. ___ **600**

### 5.3 G2.NBT.1: post-test (Form B, 10 items, 2 pages, read aloud)
New (same skills as pre items 4-10, new numbers, one step harder)
1. [4 hundred flats] How many hundreds? ___ hundreds **4**
2. [3 flats, 1 rod, 8 cubes] What number is it? ___ **318**
3. 7 hundreds, 0 tens and 4 ones. Write the number. ___ **704** (zero digit)
4. Write the number. six hundred seventy ___ **670** (exam Q6, words)
5. Count in 5s. 74, 79, ___, ___ **84, 89** (exam Q5 type)
6. Fill in. 645 − 100 = ___ **545** and 307 − 10 = ___ **297** (exam Q11 type)
7. Write the numbers in order. Start with the smallest. 352, 325, 235 **235, 325, 352**

Exam style (red bar)
8. Write >, < or = in the circle. 573 ◯ 537 **>** and 241 ◯ 250 **<** (exam Q7 type, "symbol in circle")
9. [23 tens rods] Circle groups of 10 tens. How many groups of 100? ___ **2** (exam Q3 type)
10. Explain why 418 = 400 + 10 + 8. Use the frame: "418 has ___ hundreds, ___ ten and ___ ones."
    **4, 1, 8**; rubric 2 / 1 / 0 (exam Q12 type)

Key notes (examples): item 3, wrong answer "74" = the zero was left out: reteach "Hundreds, tens and ones";
item 8, "<" for 573 ◯ 537 = compared the ones first: reteach "Compare numbers to 1,000".

### 5.4 G4.NBT.1 Place Value (G4 W01-W03): pre-test (Form A, 11 items, 2 pages)
Ready? (from G3.NBT.1)
1. Write the number. 4,000 + 300 + 20 + 6 = ___ **4,326**
2. Round 3,482 to the nearest 100. ___ **3,500**
3. Write <, > or = in the circle. 5,610 ◯ 5,061 **>**

New
4. [place value table HTh TTh Th H T O: 3 0 4 5 1 9] Write the number. [digit strip _ _ _ , _ _ _] **304,519**
5. What is the value of the 7 in 472,105? ___ **70,000**
6. Write 251,846 in expanded form. ___ **200,000 + 50,000 + 1,000 + 800 + 40 + 6** (exam Q3 type)
7. Find 10,000 more than 245,300. ___ **255,300**
8. Write >, < or = in the circle. 438,207 ◯ 437,207 **>** (exam Q4 type)
9. Round 362,718 to the nearest 1,000. ___ **363,000** (exam Q5 type)
10. [number line 0 to 1,000,000, marked every 100,000, arrow at 700,000] Write the number. ___ **700,000**
11. Write the numbers in order. Start with the smallest. 74,311; 74,131; 71,431 **71,431; 74,131; 74,311**

### 5.5 G4.NBT.1: post-test (Form B, 12 items, 2-3 pages)
New
1. [place value table: 6 0 2 0 7 3] Write the number. [digit strip] **602,073**
2. What is the value of the 5 in 358,914? ___ **50,000**
3. Write 71,254 in words. **seventy-one thousand, two hundred fifty-four** (exam Q3, word form)
4. Write the number. 500,000 + 40,000 + 7,000 + 60 + 1 = ___ **547,061** (exam Q3, expanded to standard)
5. Find 100,000 less than 1,023,000. ___ **923,000**
6. Write >, < or = in the circle. 58,342 ◯ 58,432 **<**
7. Round 676,052 to the nearest 10,000. ___ **680,000**
8. Write the numbers in order. Start with the greatest. 405,312; 450,312; 45,312 **450,312; 405,312; 45,312**

Exam style
9. Round 683,452 to the nearest: hundred ___ thousand ___ ten thousand ___ hundred thousand ___
   **683,500; 683,000; 680,000; 700,000** (exam Q5 type, table of 4)
10. Which number has a 6 worth <sup>1</sup>&frasl;<sub>10</sub> (stacked on the sheet) of the 6 in 15,673? Circle the letter.
    a) 61,205 b) 38,062 c) 6,140 d) 26,300 **b) 38,062** (the 6 is worth 60, one tenth of 600) (exam Q2 type, "circle letter")
11. Fill in. 400 ÷ 40 = ___ **10** and 70 × 60 = ___ **4,200** (exam Q1 type)

Explain
12. Tiny says: "58,342 is greater than 58,432. It ends in 2." Circle True or False. Explain.
    Frame: "I look at the ___ place first. ___ is greater." **False; the hundreds: 4 hundreds > 3 hundreds.**
    Rubric 2 / 1 / 0.

### 5.6 Place value diagnostic ladder (Form C, 3 items per rung; teacher reads K-G1 rungs)
| Rung | Unit | Item 1 | Item 2 | Item 3 |
|---|---|---|---|---|
| 1 | K.CC.2 (teen numbers) | [ten frame full + 3] 10 and 3 is ___ **13** | 10 + ___ = 16 **6** | [1 ten rod, 8 cubes] ___ **18** |
| 2 | K.NBT.1 (to 50) | [3 tens, 4 ones] ___ tens ___ ones **3, 4** | Write the number. [4 tens, 0 ones] **40** | Count in 10s. 10, 20, ___, ___ **30, 40** |
| 3 | K.NBT.2 (to 100) | Circle the greater number. 67  76 **76** | 1 more than 89 is ___. **90** | [7 tens, 5 ones] ___ **75** |
| 4 | G1.NBT.1 | Partition 58. 50 + ___ **8** | 10 more than 46 is ___. **56** | Write <, > or =. 81 ◯ 18 **>** |
| 5 | G2.NBT.1 | [2 flats, 5 rods, 3 cubes] ___ **253** | Write >, < or =. 693 ◯ 639 **>** | 7 hundreds, 0 tens, 4 ones **704** |
| 6 | G3.NBT.1 | Find 1,000 more than 6,450. **7,450** | Round 3,482 to the nearest 100. **3,500** | Write the numbers in order. 5,061; 5,610; 5,106 **5,061; 5,106; 5,610** |
| 7 | G4.NBT.1 | Value of the 7 in 472,105 **70,000** | Round 676,052 to the nearest 10,000 **680,000** | 519,340 ◯ 518,340 **>** |
| 8 | G4.NBT.5 | [thermometer −5 to 5, at −3] Write the temperature. **−3 °C** | Which is colder, −2 °C or 1 °C? Circle. **−2 °C** | Count back. 2, 1, 0, ___, ___ **−1, −2** |
| 9 | G5.NBT.1 | Write 4,250,000 in words. **four million, two hundred fifty thousand** | 10 × 10 × 10 = ___ **1,000** | Round 3,684,512 to the nearest 100,000 **3,700,000** |

Example: a G4 student starts at rung 6 (G3). Rung 6 passed (3 of 3), so it is the floor; go up. Rung 7 failed
(1 of 3), rung 8 failed (0 of 3): 2 crosses in a row going up, stop. Report: **"Place value: skills stop at G4 Place Value (G4.NBT.1). Secure up to G3 Place Value. Next to
teach: value of a digit in 6-digit numbers, rounding to 10,000 (lessons G4 'Numbers to 1,000,000', 'Round within
1,000,000')."**

---

## Build plan (after Tim's yes)
1. Blueprints for all 98 units (skills, steps, exam items) as `tests/defs/*.py` skeletons, made from `unit_map.json`
   and `coverage.json`; Tim checks 2 (one K, one G4).
2. `render_test.py` + keys + `check_layout.py` rules; build the place value strand (7 units, 14 tests, 1 ladder)
   as the pilot; send PDFs to Tim.
3. Then the other strands in pacing order (the units coming up next first, like the lesson rollout), the ladders
   as each strand's units are done.
4. Site: `lessons/tests/index.json`, chips on Units and Weekly Pacing, the Diagnostics page.
5. Data entry in My Teaching (Worker table + grid page) or the Sheets fallback.
Size: about 1,600 student items (160 K-G5 tests x ~10) plus 18 PK cards; the ladders need no new writing
(they take each unit's Form C anchor items, about 300).

## Decisions for Tim (recommended choice first)
1. **Test lengths** (section 2 table). A: as proposed (K 7-8, G1-2 10, G3-5 11-12 items). B: shorter (6-8 items
   in every grade, 1 page where it fits).
2. **Pre-test day**: A: day 1 of the unit, in place of the warm-up. B: the Thursday before the unit starts.
3. **Read aloud**: A: always allowed, K-G2 always read aloud. B: G3-5 only with an IEP / ELL plan.
4. **Scores**: A: My Teaching tracker (needs the Worker table, like the feedback table). B: Google Sheet per class.
   C: paper record grid only.
5. **Keys**: A: plain links on the site like the sheets. B: only for signed-in teachers.
6. **PK**: A: observation cards, no written test. B: a 1-page picture test for the last 4 PK units.
7. **Pilot**: A: the place value strand (G2 and G4 samples above first). B: the units coming up next (W12-W14).

## Tim's answers (27 Nov): "you can do everything as recommended"
All seven decisions take the recommended choice (A): 1 test lengths as proposed; 2 pre-test on day 1 of the unit in place of the warm-up; 3 read aloud always allowed, K-G2 always read aloud; 4 scores in the My Teaching tracker; 5 keys as plain links on the site; 6 PK observation cards, no written test; 7 pilot = the place value strand.
Next: build plan steps 1-2 for the place value strand only (blueprints + 14 tests + 1 ladder) as the pilot for Tim's in-depth review; other strands wait for that review.

## Pilot built (27 Nov, branch ut-pilot): place value strand
- Build: `cd lessons/_kit && python3 render_test.py` (content gate, then PDFs + HTML copies, then the layout check;
  `--check-only` for the gate alone). Content: `lessons/_kit/tests/defs/*.py`, helpers `tests/items.py`, ladder
  `tests/ladders.py`; layout rules `check_test_layout.py` (reuses `check_layout.check_sheet`).
- Output: `lessons/tests/<grade>-<unit slug>/pre.pdf, post.pdf, pre-key.pdf, post-key.pdf` (+ .html each),
  `lessons/tests/diagnostic/place-value.pdf, place-value-key.pdf`, `lessons/tests/index.json`, review page
  `lessons/tests/pilot.html` (not linked from the site).
- 7 units = K.NBT.1, K.NBT.2, G1.NBT.1, G2.NBT.1, G3.NBT.1, G4.NBT.1, G5.NBT.1. G4.NBT.5 Negative Numbers has no K-5
  CCSS (6.NS): blueprint only, no test, no ladder rung (ladder = 8 rungs, K.CC.2 first).
- Requirement 2 applied strictly: G3 tests are rounding only (3.NBT.A.1; 4-digit place value and rounding to 1,000
  are Grade 4); K tests leave out 2-digit compare and tens and ones above 20 (Grade 1). G5 uses Grade 4 codes as review.
- The design's own sample items (253, 587, 676,052, 3 hundreds) repeat exam numbers; the gate refuses them and the
  pilot uses new numbers.
- Pages: K-G2 are 2 pages where they fit; several K-G2 tests need 3 at the big K-G2 type (WARN, Tim to decide).
Pilot follow-up (27 Nov, recommended choices under Tim's "do everything as recommended"): K–G2 tests may run to 3 pages to keep the big K–G2 type (do not shrink type); G4.NBT.5 Negative Numbers gets no test (6.NS, beyond grade); G3 place value tests stay rounding-only (3.NBT.A.1), the unit's other steps are beyond-grade review. Pilot is for Tim's in-depth review before other strands.

## Alignment rule (Tim, 27 Nov): "make sure that our testing is in accordance with the actual curriculum including the CCSS builds and our CCSS standards"
Every test item must be traceable three ways, and render_test's gate enforces it:
1. **Our curriculum:** the item's skill is taught in a published, on-grade lesson of that unit (lesson id recorded on the item), scheduled on the calendar before the test (pre-tests: the Ready part comes from earlier units/grades actually taught).
2. **CCSS builds (progressions):** items and diagnostic rungs follow the CCSS progression order for the domain (each rung/skill only assumes standards from earlier grades/steps); the post-test does not assume a later step of the progression.
3. **Our CCSS standards:** the item's code is in the school's standards list for that grade (the Awsaj CCSS domain exams / standards map in the repo), and each unit test covers that unit's school standards; nothing outside the list, nothing above grade (enrichment excluded).
A coverage report per unit lists: standard → lessons that teach it → test items that assess it, and flags gaps both ways (taught but untested, tested but not taught).

### Implemented (27 Nov, branch offgrade)
- **Gate** (`render_test.py`, rule `alignment`; ladders in `tests/ladders.py`): an item whose skill's lesson is an enrichment lesson FAILS ("never tested"); each skill needs a published, on-grade lesson on the calendar by the **test week** (the unit's last week, or its supplements' last week when `test_with` adds them); New skills are steps of the unit (or its supplements), Ready skills come from earlier units / grades; every item code is in the school's standards list (`window.CURRICULUM.standards` in index.html); an item's grade-level code must be taught by a unit of that grade starting by the test week (**progression**); ladder rungs climb the grades and no rung item is above its rung's grade. Coverage asks only for the unit's standards its lessons teach by the test week (later ones: WARN, not tested here); a domain-exam item whose lessons are taught after the unit is carried by the unit that teaches it (WARN).
- **Lesson ids per item**: each item's skill names its teaching steps; the gate resolves them to lesson ids (shown in the report and in the keys' reteach column).
- **Report**: `lessons/tests/ALIGNMENT.md`, written by every full gate run: per unit, standard → teaching lessons (id, week) → items, then taught-but-not-tested and tested-but-not-taught.
- **Pilot fixes** (gaps the gate found): G2.NBT.1 number line (2.MD.B.6, MD Q7) is taught in W13, so its 2 number line items became a hundreds item (S1, pre) and a partition item (S4, post); G5.NBT.1 decimal digit values (W06) and powers of 10 with exponents and decimals (W07, NBT Q2) are taught after the unit, so its items are whole numbers (x and ÷ 10, 100, 1,000; digit value, 10 times / one tenth) and its Explain item is about 45 x 100. G3.NBT.90 (3-digit word problems, W17) is no longer tested with G3.NBT.1: the G3 Addition and Subtraction unit was 4-digit (4.NBT.B.4) and is now Enrichment (build_unit_map TEST_WITH_OVERRIDE); a G3 add/sub unit test (3.NBT.A.2, on the review lessons W14-W17) is still to be designed.
- **Off-grade audit** (qa/OFFGRADE_27nov.md): the lessons above their grade's CCSS are Enrichment; unit_map.json is rebuilt without them, so no unit test, pre-test, ladder or domain item can draw on them.

## Tim's decisions, 28 Nov: two kinds of assessment
**1. Curriculum unit tests (Grade Level Pathway): straight through the curriculum.**
- One test per unit, in THREE versions, one per path: **intervention**, **priority**, **normal**.
- Each covers only the lessons that unit actually taught (published, on-calendar, not enrichment). The alignment gate (render_test.py, ALIGNMENT.md) stays.
- The CCSS code is printed next to every problem.
- They use the large SPED format of the student lesson sheets (render_sheet2.py look: big type, one problem per cell, answer boxes), not a separate test style.
- This replaces the single pre/post of the place value pilot. The pilot's items and ladders are reused.

**2. Strand Intervention Pathway (separate pathway; Tim's handoff document is coming).**
- Each student takes a **strand pathway assessment** for each strand. It places them at a grade level for that strand.
- Instruction then runs at that strand level, about one unit's worth: 10–15 lessons at 2 per week.
- Then a **post-test for that strand at the priority level**.
- Seven strands, to be confirmed in Tim's handoff. The site's pathway switch reads them from lessons/intervention/pathways.json (provisional for now).

### Built (28 Nov, branch unit3): three-version unit tests, place value pilot
- `lessons/_kit/render_unit_test.py` + `tests/tracks.py` + `tests/banks/<unit>.py`; recipe for the other units: `UNIT3_SCALE.md`.
- Each version = exactly the lessons that track's calendar (index.html PACING, standard = normal) gives it in the unit by its
  test week (slower tracks: the week they finish the unit, never past the domain exam); 2 items per lesson for short
  lists, else 1; CCSS pill on every problem; key = answers in red on the same pages + table with the teaching lesson
  id and week (reteach) + class record. Gate: item rules + alignment (lesson taught by that track, published, on-grade,
  not enrichment, item code one of the lesson's codes, in the school list, every lesson tested) + layout.
- Output: `lessons/tests/<unit>/{intervention,priority,normal}.pdf` (+ keys, HTML), review page `lessons/tests/unit-tests.html`,
  `ALIGNMENT.md` (per unit and track: lesson -> week -> codes -> items, calendar notes; then the pilot pre-tests).
- Pre-tests (`pre.*`) and the diagnostic are unchanged; the single post-tests (`post.*`) are superseded by the three
  versions and kept until Tim confirms.
- Page cap: K-G2 5 pages (G1 normal has 17 lessons: 5 pages at the big type; Tim may prefer two sittings), G3-G5 4.

### Phase 4 (28 Nov, branch streams-p4): lesson tests, pre and post per pacing
- Standard / Priority / Essential pacing, each a pre-test and a parallel post-test of about 8 minutes (cap K-G1 6,
  G2 8, G3-G5 10 items), only the lessons that pacing taught; CCSS on every problem; `accept` / `kind` / `normalize`
  per item (`tests/normalize.py`, tested); read-aloud script in the key; `items.json` per unit for the Forms generator.
- Built: the 7 place value pilot units reworked, and every G3-G5 unit (G3.NBT.2 skipped: its lesson names, ids and
  codes disagree, for Tim). Recipe: UNIT3_SCALE.md (Phase 4 block at the top); K-G2 conversion: P4_CONVERT_K2.md.
