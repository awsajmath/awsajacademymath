# Claude Code plan: Grade level and Intervention streams, strand assessments and the student record

Repository: `timjmills/awsajacademymath` (GitHub Pages from `main`).
Student record template (Google Sheet): "Elementary Math Strand Record TEMPLATE 2026-27", in the school Drive folder
"Math Delivery Strategy (ELL and SPED)". Link: (link kept by the curriculum lead)
One record per school per school year, one tab per grade (PK to G5), one row per student, like the school's Math Data
and Reading Data sheets. The earlier per-teacher template is marked OLD and is not used.
Plan date: 28 Nov 2026 (revised the same day for Tim's corrections, Essential pacing, the student-based record, the
optional lower-grade check, Forms with no sign-in, one Form for all three versions and temporary Qatar IDs). Decisions below are Tim's unless marked **ASSUMPTION** (see section 14).

Read this whole file before you change anything. Build in the phase order in section 12, one pull request per phase,
each as a draft for Tim to review.

---

## 0. Hard rules (apply to every phase)

1. **Where data lives (technical constraint).** Student records live only in Google Workspace in the school Drive:
   Google Forms, the school's student record Sheet, the archive folders and the Student History workbook. The repo, GitHub
   Pages, browser storage and the tracker (`awsaj-math-tracker-api`, Cloudflare Worker + D1) hold no names, school IDs,
   scores, levels or group membership. The website holds lessons, blank assessments, answer keys, diagnostics and the
   group planner (grade levels only). This is a build rule for you; it does not need to appear in teacher-facing text.
1a. **Words to use.** Tim is the **curriculum lead** (never "curriculum coordinator"). Classroom support staff are
   **instructional assistants** (never "teaching assistants" or "TAs"). Grade band leaders are the **grade band
   teacher leaders**. The two streams are the **Grade level stream** and the **Intervention stream**.
   The three pacings on the pacing guide are **Standard pacing**, **Priority pacing** and **Essential pacing**
   (Tim, 28 Nov). Essential pacing is the grade-level pacing with 2 new lessons a week; it replaces the old
   "Intervention" track label. "Intervention" now means only the Intervention stream. Never call Essential pacing
   "reteach": its steps have not been taught before. See section 4.6.
2. **45 minutes of maths per day.** Lesson flow: 5 min launch, 3 rotations of 12 min, 4 min exit. Homework or a
   15-minute independent slot may exist but is not guaranteed, so nothing core may depend on them.
3. Content rules for anything a child or teacher sees:
   - No em dashes. Use a colon, comma or a new sentence.
   - No pig-related words or pictures (pig, hog, ham, pork, lard, sow, piglet, bacon).
   - US spelling. Qatari money: QR and dirhams (dh). No decimals before G4. No percentages before G6 in items
     (see section 14, item A8).
   - Long division uses the DMSB routine. Multiplication charts are read down columns.
   - Very little language: one short sentence per prompt, one command verb, word-bank words only, a picture or model
     wherever possible. Reading must not be the barrier.
   - Our lesson formatting: big and spacious, one problem per cell, large pictures, answer boxes sized from the answer.
   - Every item carries its CCSS code (teacher key and data; on the student page only if Tim asks).
   - Characters: Tiny is "they". Never guess anyone's pronouns.
4. Never commit real student names, school IDs or Qatar IDs, even in tests or fixtures. Use `SAMPLE-0001` style IDs and
   "SAMPLE Student A" style names.
5. Branch from `main`. Do not rewrite history on others' branches. Keep `ut-pilot`, `ut1`, `pl1`, `domain-sequence`
   untouched unless a phase says to merge from them.

---

## 1. What we are building (summary)

Every unit is taught through one of two streams:

| Stream | Who | Taught | Assessed | Report card |
|---|---|---|---|---|
| **Grade level stream** | Most students, including those 1 or 2 grades behind | The grade's White Rose unit. The teacher may use a lower-grade lesson for a student when needed (or work a grade up); no lesson level is recorded and the student stays on the Grade level stream | Grade-level lesson test, pre and post, always at grade level. Optional extra lower-grade check (section 5.7), which never replaces it | Marked as normal |
| **Intervention stream** | Students significantly behind: generally 3 or more grades behind in the unit's strand, and in the lower grades students who cannot access the current curriculum at all | Lessons from any grade PK to G5 in the same strand, starting where the strand test places them | Strand test plus lesson test at the taught level, pre and post | **Not marked**; the comment describes what they are learning and their level |

- **The assessment recommends; the teacher decides.** The strand pre-test recommends either the Grade level stream or
  a particular starting place in the strand's Intervention stream. The decision is the teacher's, in consultation with
  the grade band teacher leaders. It is made **per unit, at the start of the unit**. The Sheet shows the
  recommendation and a separate teacher decision column. The teacher picks the stream for each student for each
  unit on the student's grade tab (section 6.1, column O).
- Many teachers will want to keep the whole class together. That is the Grade level stream: the class works at grade
  level with a bit of flexibility (one or two grades up or down for a group or a lesson), and assessment stays at
  grade level.
- Allowed: mixed, some students on the Grade level stream, others on the Intervention stream.
- **Eligibility rule (Tim):** generally **3 or more grades behind** in the strand (setting `Lists!S3` = 3). In the lower
  grades a student cannot be 3 grades behind (a Grade 1 student can only be 2 behind), so the rule there is that the
  student **cannot access the current curriculum at all**. The Sheet encodes this as:
  - Intervention recommended when Grades below >= 3, or when the student passes no grade at all (Start at PK) and is
    in K or above.
  - "Teacher check" when a G1 or G2 student has not passed Kindergarten content (Start at K): the teacher decides
    whether grade level is accessible.
  - Otherwise Grade level stream ("support from <level>" when 1 or 2 behind).
  A class-level check also runs (section 6.4).

### 1.1 Who teaches which group
The instructional assistant may teach a group (often an Intervention group) while the teacher teaches the Grade level
group, or the other way round. This changes expectations: instructional assistants will teach groups, so every
lesson, script, group planner line and assessment must be usable by an instructional assistant as well as a teacher
(section 4.4). The Sheet records who teaches each group (grade tab column Q, "Taught by", kept per unit in Stream Decisions column N).

### 1.2 Professional development
Teachers **and instructional assistants** get PD throughout the year to become familiar with the new curriculum and
curriculum design: how lessons work, the assessments (strand and lesson, pre and post, three delivery modes), the
two streams and how recommendations and decisions work, the three pacings (Standard, Priority, Essential), and the 45-minute lesson flow on the Promethean board. Build
a "PD" page on the site (`/lessons/pd/`) that links one short guide per topic, written for both teachers and
instructional assistants, plus a printable one-page lesson flow. Content for the PD sessions themselves is owned by
the curriculum lead and is out of scope for the build, but the site pages they point to are in scope (Phase 5).
- Intervention units are **the same length** as the grade-level unit they run beside. Core small steps first, optional
  steps last. The post-assessment covers the core steps.
- **Grouping:** students placed near each other are grouped. A group starts at the **lowest placement in the group**
  by default; the teacher can override. The Sheet records both the test placement and the level actually taught.

---

## 2. The 7 strands (final, Tim)

| # | Strand | Absorbs from the old 12-strand map |
|---|---|---|
| 1 | Counting and Place Value | Counting & cardinality, Place value (compare, order, round, negative numbers) |
| 2 | Addition and Subtraction | Addition & subtraction |
| 3 | Multiplication, Division, Operations | Multiplication & division, Patterns, algebra & ratio |
| 4 | Fractions, Decimals and Percentages | Fractions, Decimals |
| 5 | Measurement (including money and time) | Measurement (all sub-strands), Money, Time |
| 6 | Geometry | Geometry |
| 7 | Statistics and Data | Data/statistics units |

The strand names are used **exactly as written** in the Sheet, Forms, site and data files. Use a slug for code:
`counting-place-value`, `addition-subtraction`, `multiplication-division-operations`,
`fractions-decimals-percentages`, `measurement`, `geometry`, `statistics-data`.

### 2.1 Unit to strand mapping
The Sheet's **Units** tab (96 rows) is the current source of truth for unit ID, grade, strand, unit name, weeks and
grade-level CCSS. Export it to `lessons/_kit/strands/units.json` in Phase 1 and keep both in step
(`build_strand_map.py` must fail if they disagree). Notable placements:

- PK.CC.1 and all counting units: Counting and Place Value. G4.NBT.5 Negative Numbers: Counting and Place Value.
- PK.G.7 (patterns) and G5.OA.1 Ratio, G5.OA.2 Algebra, G5.OA.3 Projects: Multiplication, Division, Operations.
- Data units G1.MD.5, G2.MD.5, G3.MD.5, G4.MD.2, G5.MD.3: Statistics and Data.
- All other MD units (length, mass, capacity, area, volume including G4.MD.4, money, time) and PK.G.1: Measurement.

### 2.2 Strand Map (where each grade's strand questions come from)
The Sheet's **Strand Map** tab lists 49 cells (7 strands x PK..G5) with the unit IDs whose content supplies that
grade's 3 strand-test questions. Four cells have no unit of their own and borrow:

| Strand | Grade | Borrowed from |
|---|---|---|
| Addition and Subtraction | G5 | G5.NBT.2 and G5.NBT.3 (multi-digit addition and subtraction inside Four Operations) |
| Fractions, Decimals and Percentages | PK | PK.CC.8 (fair sharing) |
| Statistics and Data | PK | PK.CC.1 (sorting and counting) |
| Statistics and Data | K | K.CC.1 (K.MD.B.3 classify and count) |

Status today: Counting and Place Value K to G5 is "Built (pilot)" on `ut-pilot`; the rest are "To build".

### 2.3 Coverage check (must pass before Phase 3 ships)
Script: `lessons/_kit/strands/coverage_check.py`.
- Input: every CCSS K-5 standard (cluster level and standard level; store the list in
  `lessons/_kit/strands/ccss_k5.json`, source the official CCSS codes) and every WRM small step on the site
  (from `lessons/_kit/lessons.py` / the site's units data and `unit_map.json`).
- Output `lessons/_kit/strands/coverage.md`: each standard and each small step with its strand, plus a **Leftovers**
  section listing anything with no strand, anything mapped to two strands, and any off-grade standard (for example
  6.NS, 6.RP). Fails CI if Leftovers is not empty, unless the item is listed in
  `lessons/_kit/strands/coverage_exceptions.json` with a reason Tim has approved.

---

## 3. Prerequisite chains (Tim: full chain for every lesson skill)

Every lesson skill (small step) on the site gets a **full prerequisite chain** down through the grades, used by both
lessons and assessments.

- Data file: `lessons/_kit/strands/prereq.json`, one entry per small step:
  ```json
  {
    "step": "g5-divide-4-digits-by-1-digit",
    "unit": "G5.NBT.2",
    "strand": "Multiplication, Division, Operations",
    "grade": "G5",
    "ccss": ["5.NBT.B.6"],
    "requires": ["g4-divide-3-digits-by-1-digit"],
    "chain": [
      {"grade": "G4", "step": "g4-divide-3-digits-by-1-digit"},
      {"grade": "G3", "step": "g3-divide-2-digits-by-1-digit"},
      {"grade": "G2", "step": "g2-make-equal-groups-sharing"},
      {"grade": "G1", "step": "g1-share-equally"},
      {"grade": "K",  "step": "k-share-objects"},
      {"grade": "PK", "step": "pk-fair-sharing"}
    ]
  }
  ```
  (Slugs above are illustrative. Use the real slugs from `lessons/`.)
- `requires` holds direct prerequisites only (edges). `chain` is computed by a build script, one step per grade, the
  nearest prerequisite in that grade. Do not hand-edit `chain`.
- Build: `lessons/_kit/strands/build_prereq.py`. First draft the edges from WRM order, CCSS progressions and
  `unit_map.json` `comes_from`/`flows_into`; write `prereq_review.md` for Tim with every edge that was inferred, not
  read from a source. Checks: no cycles, every step has a chain that reaches the lowest grade the strand exists in,
  every chain step exists on the site or is listed as "to build".
- Used by: the intervention unit builder (section 4.3), the strand test item picker (section 5.2), and the lesson page
  ("Builds on" links, teacher view only).

---

## 4. Website redesign

### 4.1 Two entry points per grade
The grade page shows two pathways:

1. **Grade level pathway**: the current units, unchanged in content.
2. **Intervention pathway**: opens to the **7 strand streams**. Each stream shows the strand's ladder PK to G5 (rungs
   by grade), each rung linking to that grade's units and steps for the strand. A banner says: "Give the strand
   pre-test. The result tells you where to start each student."

Routes (static, GitHub Pages):
- `/lessons/grade/<g>/` (existing or new grade landing) with two cards.
- `/lessons/intervention/` (all 7 streams) and `/lessons/intervention/<strand-slug>/` (one ladder).
- `/lessons/intervention/<strand-slug>/<grade>/` lists the steps at that rung, core first then optional.

### 4.2 Unit pairing
Each grade-level unit page gets a panel "Intervention stream for this unit": the strand, the strand test links
(pre and post, Forms/paper/read aloud), and, for each lower grade rung, the steps that make an intervention unit of the
same length (section 4.3).

### 4.3 Intervention unit builder
`lessons/_kit/strands/build_intervention_units.py` writes `lessons/_kit/strands/intervention_units.json`:
for each grade-level unit U (strand S, length N days at 1x pacing) and each lower grade rung R in S, the list of
steps to teach at R in N days: core steps first (2 days per small step, as the pacing model), then optional steps if
days remain. If R's core steps need more than N days, keep the steps nearest the prerequisite chain of U's core steps
and list the rest as "next unit". Output is rendered on the unit page panel and the strand rung page.

### 4.4 Group planner (levels only)
The existing group planner keeps three groups in one lesson flow. Change it so a group is described **only by its
level taught** (PK to G5), its stream and who teaches it (Teacher or Instructional assistant), never by student names.
The planner shows lines like "Grade level stream: G5, Teacher" and "Intervention group A: G2, Instructional
assistant". The Sheet's **Groups** tab produces exactly these lines so the teacher can copy them. The planner has no
field for student names.

Instructional assistant view: each lesson page gets a "Group view" that shows only what the adult leading one group
needs for their 12-minute rotations (the group's level, the small step, the model, the questions, the exit ticket and
a short script), printable on one page and readable on the Promethean board. The same view works whether a teacher or
an instructional assistant leads the group.

### 4.5 Tracker
`awsaj-math-tracker-api` keeps its feedback role. Review its schema and code and remove or refuse any field that could
hold student data. Add a test that posts a payload with a field named `student`, `name`, `id` or `score` and expects a
400. Document in `README.md`.

### 4.6 Pacing guide names: Standard, Priority, Essential
The pacing guide in `index.html` has three tracks, today labelled Standard (~4 new a week), Priority (~3) and
Intervention (~2). Tim's decision: the third is **Essential pacing**, the steps a student must have, taught in 2
grade-level lessons a week. It is part of the Grade level stream, not the Intervention stream.

- Rename every visible label: "INTERVENTION" and "Intervention" on track headers, legends, the support block line
  ("SUPPORT BLOCK · STANDARD n · PRIORITY n · ESSENTIAL n"), the track explainer cards, "down to Priority or
  Essential when they are struggling", the week and coverage explanations, and the PDF and print views.
- Rename the data key `intervention` to `essential` in the pacing data (`PACING ... weeks[].t`), in every loop over
  `["standard","priority","intervention"]` in `index.html`, in `lessons/_kit/patch_site_lessons.py`, and in any
  generator that writes the pacing data. Keep the old key readable for one release: when loading saved state,
  tracker records or browser storage that hold `intervention` as a track, treat it as `essential`.
- Use "Essential pacing" in the PD guides (section 1.2) and teacher-facing copy. Do not use "reteach" for it.
- While relabelling, replace "TA" and "TA pre-teach" in visible text with "instructional assistant" and
  "instructional assistant pre-teach" (section 0, rule 1a). Keep file names and data keys such as `ta` unless a
  rename is cheap; visible text is what matters.
- Accept: no visible "Intervention" remains on the pacing guide; "Intervention" appears only for the Intervention
  stream and pathway; old saved state still loads; the published pacing counts per track are unchanged.


---

## 5. Assessments

Two assessments per unit, each with a pre and a post. Both pre-tests on the unit's **first day**; both posts on the
**last day**.

### 5.1 Strand assessment (placement)
- Climbs grades low to high in the unit's strand, **3 questions per grade**.
- A grade is **passed with 2 of 3** right (setting `Lists!S2`).
- **Stop** after a grade with 0 or 1 right.
- Start grade: by default 3 grades below the student's grade, or PK if lower, so a student who is 3 or more grades
  behind is found. (A teacher can start lower on paper.) **ASSUMPTION**: see section 14, A2.
- Placement:
  - **Secure at** = the highest grade passed in an unbroken run from the lowest grade given. Grades below the lowest
    given count as passed. If the lowest grade given is PK and it is not passed: "None yet".
  - **Start at** = the next grade after Secure at (G5 secure gives "Beyond G5").
  - **Grades below** = student grade minus Start at, using PK -1, K 0, G1..G5 1..5, Beyond G5 6.
- About **12 minutes**.
- **Post strand test**: a parallel form (new items, same skills) covering the student's strand level (the level
  taught) **plus one grade above**.
- Forms: A (pre), B (post), C (diagnostic items reused from the `ut-pilot` ladders). Paper copies use the same items.

### 5.2 Item picking for strand tests
For strand S and grade G, the 3 items come from the units listed in Strand Map (section 2.2), chosen so they cover the
prerequisite chain of the unit being taught (section 3): one item at the chain step, two from the core of that grade's
strand units, all different problem types. Items come from `lessons/_kit/tests/defs/<UNIT>.py` `diag` lists (the
`ut-pilot` format) or new defs.

Change from the pilot: `ut-pilot` `ladders.py` makes **one rung per unit** (8 rungs for place value). The new design is
**one rung per grade** with 3 items. Rework `ladders.py` to group the chain by grade, keep 3 items per grade, and keep
the pilot's item gate checks.

### 5.3 Lesson-focused assessment (unit test)
- Covers the unit's core small steps at the **level taught** (grade level for the Grade level stream, the rung grade
  for the Intervention stream).
- About **8 minutes** pre; post the same length with a parallel form.
- Score is recorded as `Score` out of `Out of`. Bands: Secure at 80% or more (`Lists!S4`), Developing 50% or more
  (`Lists!S5`), else Beginning.

### 5.4 Three delivery modes for every test, both streams
1. **Google Form quiz** (auto-scored). Generated by Apps Script (section 7).
2. **Paper** copy for every student, printed from the site (HTML and PDF, as `ut-pilot` renders now), plus a teacher
   key.
3. **Teacher-read / verbal** version: same items with a read-aloud script on the teacher key.
**One Form per assessment covers all three versions** (Tim, 28 Nov). There is no separate teacher Form. The Form opens
with short directions for each version, then asks first **"How is this being taken?"**:
- **Student online:** the student fills in the Form on a device.
- **Teacher entered paper copy:** the student did the paper copy; the teacher enters the student's answers.
- **Teacher read aloud:** the teacher reads each item and enters the student's answers.
Directions at the top of the Form (one or two short lines each, written for teachers and instructional assistants):
"Student online: the student types their ID and name and answers. Paper copy: after the student finishes on paper,
you type the student's ID and name and enter their answers. Read aloud: read each question from the script on the
teacher key and enter the student's answer."
The answer is saved in the record's **Version** column (Strand Tests N, Lesson Tests I): `Student online`,
`Teacher entered paper copy` or `Teacher read aloud` (Lists!L2:L4). Typing the row straight into Strand Tests or Lesson
Tests also works.

### 5.5 Answer keys accept every correct form
Each item's key lists every correct way a child may write the answer, so the Form and the scorer accept them all.
Item schema addition (`items.py`):
```python
dict(id="G2_NBT_1_C2", ccss="2.NBT.A.1", prompt="How many?", answer="345",
     accept=["345", "3 hundreds 4 tens 5 ones", "300 + 40 + 5", "300+40+5"],
     normalize=["strip", "remove_commas", "collapse_spaces", "lowercase"],
     kind="number")   # number | text | choice | money | time | fraction | measure
```
Normalizers (`lessons/_kit/tests/normalize.py` and the same rules in Apps Script `Normalize.gs`): trim, lowercase,
remove thousands commas and spaces inside numbers, accept `1/2` and `½`, accept `QR 5`, `5 QR`, `5QR`, accept
`3:05`, `3.05` only where the item says so, units written in full or short (`cm`, `centimeters`). Unit tests must
cover every `kind`. AI may draft the `accept` lists; Tim's team reviews them in the key.

### 5.6 What is published
Blank tests, keys and read-aloud scripts are public on the site. Forms are created in the school Drive only. No
response data is ever exported to the repo.

### 5.7 Optional lower-grade check (Grade level stream)
Tim: a teacher may also give a Grade level stream student the lesson test for the **same or a similar unit from a
lower grade** (for example the Grade 4 test beside a Grade 5 unit) to see more about what the student knows.
- On the Form: the student (or teacher) opens the lower grade's lesson test form and picks the unit to test. The
  Router marks the row "Extra (lower grade)" and records the unit tested (section 7.2).
- In the record: Lesson Tests N "Assessment given" and O "Unit tested (if extra)". The result shows on the grade tab
  (column S, "Extra lower-grade check") and in Unit Results N.
- It is **extra information only**. It never replaces the grade-level lesson test, never counts in the lesson pre or
  post %, and never changes the report card line.

### 5.8 Forms with no sign-in
Students may not have Google accounts, so no student Form requires sign-in or collects an email address.
- The student (or the teacher entering for them) types their **Student ID** and **name**. The Student ID is the
  school ID; a newer student who has no school ID yet uses their **Qatar ID** until the school ID is issued (Tim,
  28 Nov). The Form's ID question says so and accepts either format.
- The Router matches rows by **Student ID** only. The typed name is used to check the ID.
- A mistyped or unknown ID, or a name that does not match the ID, is never dropped: the row is kept and listed on the
  record's **ID Check** tab for the teacher or curriculum lead to fix.
- Teachers enter paper and read-aloud results on the same Form (section 5.4).
- When the school ID is issued, the curriculum lead replaces the Qatar ID with it (section 7.7). Every result and
  history row moves to the school ID, so nothing is lost.

---

## 6. Student record Sheet (Google Sheets)

One record **per school per school year**, student based, made by copying the template. It follows the layout of the
school's existing Math Data and Reading Data sheets: one tab per grade, one row per student, with the student's current
teacher in a column that can change. Most data comes in from the Google Form assessments; teachers type only a few
choices per unit. The template is built and verified; Claude Code's job is the Apps Script around it and any changes
Tim approves. **Do not change column positions without updating this section and the scripts.**

Template: "Elementary Math Strand Record TEMPLATE 2026-27",
(link kept by the curriculum lead)
(the earlier per-teacher template is marked OLD and must not be used).

### 6.1 Tabs and columns (template as built)
Blue headers are entry, grey headers are computed. `SAMPLE-` rows are examples; delete them before real use.
Tab order: Start Here, PK, KG, G1, G2, G3, G4, G5, Unit Plan, Groups, Student Report, Summary, ID Check, Stream
Decisions, Strand Tests, Lesson Tests, Unit Results. Hidden: Strand Levels, All Students, Strand Map, Units, Lists.

**Grade tabs (PK, KG, G1, G2, G3, G4, G5).** Identical layout, 19 columns, 2 header rows, rows 3 to 400 for students,
first 2 rows and 3 columns frozen.

| Col | Header | Type | What |
|---|---|---|---|
| A | Student ID (school ID, or Qatar ID until issued) | entry | Plain text format. School ID, or the Qatar ID for a newer student until the school ID is issued, then replaced with the script (section 7.7). Key for everything. |
| B | Class (current teacher) | entry | Dropdown from Lists!AC (teachers list kept by the curriculum lead). Can change during the year. |
| C | Student name | entry | |
| D | Support | entry | ELL, SPED, ELL and SPED (optional) |
| E..K | Where to start in each strand | computed | Latest strand test Start at per strand (blank if not tested). Heat map per grade: green at or above grade, amber 1 to 2 below, red 3 or more below. Each grade tab has its own literal level lists (conditional formats cannot reference other sheets). |
| L | Strands 3+ grades behind | computed | Count |
| M | Unit | computed | The class's current unit: latest Unit Plan row (by start date) whose Class (column N) matches B; "No unit yet" otherwise |
| N | Recommended | computed | From this unit's strand pre-test: "Give strand pre-test", "Intervention, start at X", "Teacher check", "Grade level, support from X", "Grade level" |
| O | Stream (teacher decides, with grade band leaders) | entry | Dropdown, strict: Grade level stream / Intervention stream |
| P | Intervention group | entry | A to D |
| Q | Taught by | entry | Teacher / Instructional assistant |
| R | Last strand test | computed | Date |
| S | Extra lower-grade check (optional) | computed | Latest extra lower-grade lesson result for this unit, e.g. "G4.NBT.3 post 70%" (section 5.7) |

Computed ranges on grade tabs (E1:N400, R1:S400) carry warning-only protection: "Calculated from the assessments: do
not type here".

**What teachers type, per unit:** O, P, Q on their grade tab, and the class's Grade level pacing on Unit Plan M. That is
all. Everything else comes from the Forms.

**Other tabs**

| Tab | Entry columns | Computed columns |
|---|---|---|
| Start Here | B3 School year, B4 Record status (Live/Archived) | Teacher-facing guide (rows 6 to 27) |
| All Students (hidden) | | One array formula in A1 stacks every grade tab: A School ID, B Student name, C Grade (PK, K, G1..G5, from the tab), D Class (current teacher), E Support, F Active ("Yes"), G Notes. Every lookup by School ID uses this tab. |
| Unit Plan | A Unit ID, B Start date, I Class decision (teacher, with grade band leaders), J Grade band leaders consulted, K Date decided, L Notes, M Grade level pacing (Standard, Priority or Essential; Lists!AA2:AA4), N Class (current teacher) | C Unit name, D Strand, E Students pre-tested (this class only, via Strand Tests W), F Recommended for Intervention (this class), G Share recommended, H Class recommendation |
| Stream Decisions | Written by script (section 7.3), one row per student per unit: A Unit ID, B School ID, H Teacher decision, I Group, J Level taught (only if different), K Notes, N Taught by, P Class teacher for this unit (kept for history) | C Name, D Student grade, E Strand pre: start at, F Grades below, G Recommended, L Group start (lowest in group), M Level taught, O Class (current teacher) |
| Strand Tests | A Date, B School ID, C Unit ID, D Strand, E Test (Pre/Post), F Form (A/B/C), G PK, H K, I G1, J G2, K G3, L G4, M G5 (right out of 3; blank if not given), N Version (how it was taken), O Notes, V Name typed | P Name (or "Check ID"), Q Student grade, R Grades given, S Secure at, T Start at, U Grades below, W Class (current teacher) |
| Lesson Tests | A Date, B School ID, C Unit ID (the class's unit), D Stream, E Level taught, F Test (Pre/Post), G Score, H Out of, I Version (how it was taken), J Notes, N Assessment given (Required (grade level) / Extra (lower grade); Lists!AG2:AG3), O Unit tested (if extra; dropdown from Units), P Name typed | K Name (or "Check ID"), L Percent, M Band, Q Class (current teacher) |
| Strand Levels (hidden) | | One row per active student from All Students: A School ID, B Name, C Grade, D Class (current teacher), E..K latest Start at per strand, L Strands 3+ grades behind, M Latest stream, N Last strand test |
| Unit Results | | A Unit ID, B School ID, C Name, D Stream, E Level taught, F Strand pre: start at, G Strand post: start at, H Grades gained, I Lesson pre %, J Lesson post %, K Lesson change (points), L Lesson post band, M Report card, N Extra lower-grade check (does not change the report card). I and J use only Required rows. |
| Groups | B1 Unit ID, B2 Class (current teacher) or All | Planner lines (stream, group, count, group start, level taught, taught by; no names) |
| Student Report | B1 School ID | Name, grade, class (current teacher); one row per strand (Secure at, Start at, Grades below, Last tested) |
| Summary | B1 Grade or All, B2 Class (current teacher) or All | Strand by level counts, students 3+ grades behind per strand |
| ID Check | | Every Strand Tests or Lesson Tests row whose School ID is not on any grade tab, or whose Name typed does not match that ID's name (first word of the typed name must appear in the record's name). Columns: Log, Row, Date, School ID entered, Name typed, Problem. "No problems found" when clean. Beside it (H to J): students still using a Qatar ID (any 11-digit Student ID), with grade and name, "None" when clean. |
| Strand Map (hidden) | | 49 rows: Strand, Grade, Questions come from, Unit names, Note, Status |
| Units (hidden) | | 96 units: Unit ID, Grade, Strand, Unit name, Weeks, CCSS |
| Lists (hidden) | Settings S2..S6 (leadership may change); AC2:AC60 Teachers (curriculum lead keeps this) | Drop-down lists: A levels, F stream, N group, W support, Y taught by, AA pacing, AE class filter (All + teachers), AG assessment given |

Settings on Lists: S2 = 2 (grade passed with 2 of 3), S3 = 3 (grades behind to recommend Intervention), S4 = 0.8
(Secure), S5 = 0.5 (Developing), S6 = 0.75 (whole-class Intervention share).

### 6.2 Key formulas (keep these behaviours)
- Secure at (Strand Tests S2):
  `=ARRAYFORMULA({"Secure at"; BYROW(G2:M, LAMBDA(r, IF(COUNT(r)=0, "", LET(seq, SEQUENCE(1,7), g, ISNUMBER(r), h, IFERROR(MIN(FILTER(seq, g*(r<Lists!$S$2)))-1, MAX(seq*g)), IF(h=0, "None yet", INDEX(Lists!$A$2:$A$8, h))))))})`
  Start at is the same with `INDEX(Lists!$A$2:$A$9, h+1)`.
- Latest result per student and unit: `INDEX(SORT(FILTER({dates, values}, ...), 1, FALSE), 1, 2)`.
- Grade tab strand columns (E3): `VLOOKUP(A3:A, 'Strand Levels'!$A$2:$L, {5,6,7,8,9,10,11,12}, FALSE)` with "Not
  tested" shown as blank.
- Grade tab Unit (M3): latest Unit Plan row for the student's class (`FILTER` on Unit Plan N = B, sorted by start date).
- Recommended (grade tab N, and Stream Decisions G in full words), in this order:
  1. No pre-test for this unit: "Give strand pre-test".
  2. Grades below >= `Lists!S3`, or Start at is PK for a student in K or above: "Intervention, start at <Start at>".
  3. Student in G1 or G2 with Start at K: "Teacher check" (Intervention at K only if grade level is not accessible).
  4. 1 or 2 grades behind: "Grade level, support from <Start at>".
  5. Otherwise "Grade level".
  The teacher's decision (grade tab O, logged to Stream Decisions H) is a separate dropdown; every downstream tab uses
  the decision, never the recommendation.
- **Grade level stream:** the teacher may use lower-grade lessons for a student when needed, but there is **no
  per-lesson level to record**. Level taught for the Grade level stream is always the student's grade, and the unit
  assessment is always the grade-level one.
- Level taught (Intervention stream): override (J) if set; else the group start (lowest Start at among students in the
  same unit, group and Intervention stream), or the student's own Start at if no group.
- Required versus extra: Unit Results I and J (lesson pre and post %) filter `'Lesson Tests'!N <> "Extra (lower
  grade)"`. Extra rows show only in grade tab S and Unit Results N.
- Report card: "Marked on report card" for the Grade level stream; "Not marked: comment on work at <level>" for the
  Intervention stream. An extra lower-grade check never changes this line.
- Class filters: Unit Plan E and F count only Strand Tests rows whose W (current class) matches Unit Plan N; Groups and
  Summary filter by B2 (a class, or All).

### 6.3 Worked example (sample rows, verified)
| Student | Strand pre (G1..G5 scores) | Secure at | Start at | Grades below | Recommended |
|---|---|---|---|---|---|
| SAMPLE A (G5) | G1 3, G2 3, G3 2, G4 1 | G3 | G4 | 1 | Grade level, support from G4 |
| SAMPLE B (G5) | G3 3, G4 3, G5 2 | G5 | Beyond G5 | -1 | Grade level |
| SAMPLE C (G5) | G1 2, G2 1 | G1 | G2 | 3 | Intervention, start at G2 |
All three are in SAMPLE Teacher 5A's class on the G5 tab. Unit Plan for G5.NBT.2: 3 pre-tested, 1 recommended for
Intervention, share 0.33, recommendation "Mixed". SAMPLE C is in Intervention group A, taught by the instructional
assistant; the Grade level stream is taught by the teacher. Lesson post: A 80%, B 90% (both Required); A also took the
optional Grade 4 check G4.NBT.3 (post 70%), which shows in G5!S3 and Unit Results N and does not change A's 80% or
report card line. Post strand for C: G2 3, G3 1 gives Start at G3, so Grades gained = 1. A Lesson Tests row with the
mistyped ID `SAMPLE-0030` shows on ID Check as "School ID is not on any grade tab". Use these as fixtures in Apps
Script tests, and add lower-grade fixtures: a G1 student who fails PK (Intervention, start at PK) and a G1 student
secure at PK only (Start at K: Teacher check).

### 6.4 Class recommendation (Unit Plan H)
- No pre-tests yet: "Give strand pre-test".
- Nobody recommended for Intervention: "Whole class grade level".
- Share recommended >= `Lists!S6` (0.75): "Whole class intervention".
- Otherwise: "Mixed".
This is a recommendation only. The teacher records the class decision in I (after consulting the grade band teacher
leaders, named in J) and the date in K. Keeping the whole class on the Grade level stream is always a valid choice.

---

## 7. Google Apps Script (school Drive, owned by the curriculum lead)

Put all script source in the repo under `apps-script/` (code only, no data, no IDs of real files: use a
`config.example.json` and keep the real `config.json` out of git via `.gitignore`). Deploy with `clasp` from the
curriculum lead's account. `config.json` holds the current year's record ID, the archive folder ID, the Student
History ID, the central responses ID and the School ID pattern (a regex for response validation). Scripts:

### 7.1 `Forms.gs`: generate quizzes (no sign-in)
Students may not have Google accounts, so **no student Form requires sign-in**: turn off "Restrict to users in the
domain", do not collect email addresses, do not limit to one response.
- Read item JSON published by the site build (`/lessons/tests/<slug>/items.json`, blank items and keys only) and
  create, in the curriculum hub's `Forms/` folder:
  - **Strand test forms**, one per strand: pre (Form A) and post (Form B), one section per grade, 3 items each.
  - **Lesson test forms**, one per grade: first a Unit question (dropdown of that grade's units) that branches to that
    unit's pre or post section. Because each grade has its own form, a teacher can give any grade's unit test: the
    G4 form gives the Grade 4 version of a similar unit (section 5.7).
- **One Form per assessment for all three versions** (section 5.4). The Form description holds the short directions
  for each version. First questions:
  1. How is this being taken? (Student online / Teacher entered paper copy / Teacher read aloud), required.
  2. Student ID, typed: "Your school ID. No school ID yet? Type your Qatar ID." Response validation accepts the
     school ID pattern or an 11-digit Qatar ID (both patterns in `config.json`; the Form holds no list of IDs).
  3. Name (typed; used only to check the ID, section 7.2).
  4. Pre or Post.
  Teacher and class are not asked: the record knows each student's current teacher.
- The item questions are the same for every version. For a paper or read-aloud entry the teacher enters the
  student's answers, so scoring and routing are the same.
- Quiz settings: auto-grade with all `accept` answers; do not show scores to students.
- The stop rule is **not** enforced in the Form (all grade sections are shown and the student may stop; the teacher
  tells them to stop after a grade they find hard). The Sheet applies the rule from the scores. **ASSUMPTION**: A3.

### 7.2 `Router.gs`: Form responses into the record, by School ID
- All Forms write to one central responses Spreadsheet in the hub.
- An installable `onFormSubmit` trigger normalizes answers (`Normalize.gs`), scores each grade section (right out of
  3) or the lesson test (score out of total), and writes **one row** to the current year's record:
  - Strand tests to **Strand Tests** A..O plus V (Name typed).
  - Lesson tests to **Lesson Tests** A..J plus N, O, P.
  - Write at the **first empty row** of the entry columns. Do not use `appendRow`, because the computed columns run
    to the bottom of the sheet.
- **Matching:** trim and upper-case the School ID, then look it up on the grade tabs (via All Students). The record
  shows the student's grade tab row by itself once the log row exists, so the Router never writes to a grade tab.
  - ID found: fill C (Unit ID) with the student's current unit from the grade tab (column M), and for lesson tests D
    Stream and E Level taught from the grade tab (O) and Stream Decisions.
  - ID not found, or Name typed does not match: **still write the row** (never drop a response) with the ID as typed.
    It appears on the **ID Check** tab, where the curriculum lead or teacher fixes the ID in that log row. Also list
    it in the hub's `Router log` with status "Check ID".
- **Required or extra (lesson tests):** the Router sets N and O from the form's unit and the student's stream for
  the current unit:
  - Grade level stream, unit at the student's grade: N "Required (grade level)", O blank.
  - Grade level stream, unit from a lower grade (the optional check, section 5.7): N "Extra (lower grade)", O the
    unit tested, C the student's current grade-level unit.
  - Intervention stream: the test at the level taught is their required test, so N "Required (grade level)" (the
    label just means "required"; E Level taught shows the grade), O blank.
  The teacher can correct N on Lesson Tests by hand.
- The first answer (version) goes to Strand Tests N or Lesson Tests I. Typing the row straight into Strand Tests or
  Lesson Tests is also fine and goes through the same ID Check.
- A Qatar ID is matched exactly like a school ID. A Qatar ID that is not yet on a grade tab shows on ID Check as
  "School ID is not on any grade tab" until the student is added.
- Log each routed response (timestamp, form, row, status) to the `Router log` sheet in the hub. Retry once on a lock
  timeout; on failure leave the response in the central sheet with status "Not routed" for the curriculum lead.

### 7.3 `StartUnit.gs`: unit set-up and per-unit decisions
- Menu "Math record" > "Start a unit", for a class: asks for the class (teacher), Unit ID, start date and Grade level
  pacing, and adds the Unit Plan row (A, B, M, N).
- Before the new unit shows on the grade tab, it **saves the old unit's decisions**: for every student in that class
  on the grade tab, it writes or updates a Stream Decisions row for the old unit (A Unit ID, B School ID, H from grade
  tab O, I from P, N from Q, P the class teacher at that time), then clears O, P and Q on the grade tab for those
  students. Never overwrite a Stream Decisions row for another unit.
- `onEdit` (installable) on grade tabs columns O to Q: keeps the current unit's Stream Decisions row in step as the
  teacher types, so Groups, Unit Results and Summary are always current. It writes nothing else.
- Running "Start a unit" twice for the same class and unit adds nothing new.

### 7.4 `Archive.gs`: automatic saves
- Time-driven trigger every 2 months (1 Sep, 1 Nov, 1 Jan, 1 Mar, 1 May) and at year end (last school day, set in
  config). **ASSUMPTION**: A5 on the dates.
- `makeCopy` of the record into `Archive/<school year>/<YYYY-MM-DD>/` with the name
  `Elementary Math Strand Record <year> (saved <date>)`. Never overwrite or delete an archive copy.
- The year-end copy is set to view-only for everyone except the curriculum lead.

### 7.5 `Rollover.gs`: new school year (students move up a grade tab)
- Run once by the curriculum lead after the year-end archive.
- Set the old record's Start Here B4 to "Archived" and protect every tab (view only). The old record is never edited
  again, so the history stays exactly as it was.
- Copy the **template** to a new record for the new year and fill Start Here B3.
- For every student still at the school, copy A School ID, C Student name and D Support to the **next grade tab**
  (PK to KG, KG to G1, ... G4 to G5). Leave B Class blank until assigned (the curriculum lead fills it, or a teacher
  picks it). G5 students leave the elementary record (they stay in Student History). New students are added by hand.
- Students who stay in the same grade (retained): the curriculum lead lists their School IDs in a prompt; they are
  copied to the same grade tab.
- Update `config.json` (current record ID). Students still on a Qatar ID move up like everyone else.

### 7.6 `History.gs`: Student History workbook
- One workbook in the hub, "Student Math History". Tabs: `Students` (School ID, latest name, latest grade),
  `Strand Tests (all years)`, `Lesson Tests (all years)`, `Stream Decisions (all years)`, `Student lookup`.
- Nightly trigger rebuilds the "all years" tabs from every year's record (the live one and archived year-end copies),
  adding a School year column. Rows are keyed by School ID, so moving grade tabs or changing teachers never breaks a
  student's history. Stream Decisions P gives the teacher for each unit.
- `Student lookup`: enter a School ID, see every year's strand placements, streams, levels taught, lesson results and
  extra lower-grade checks.

### 7.7 `ReplaceId.gs`: swap a Qatar ID for the school ID
- Menu "Math record" > "Replace a temporary ID", curriculum lead only. Asks for the old ID (the Qatar ID) and the new
  school ID.
- Checks: the old ID is on exactly one grade tab; the new ID is not already used on any grade tab; the new ID matches
  the school ID pattern. Stops with a message if not.
- Replaces the ID, in one locked run, in: the grade tab row (A), Strand Tests B, Lesson Tests B, Stream Decisions B,
  the hub's central responses and `Router log`, and every earlier year's record and archive copy (the curriculum lead
  owns them; archives are view-only to others, so the script runs as the curriculum lead). Student History picks up
  the change on its next nightly rebuild.
- Writes one line to a `ID changes` sheet in the hub (date, old ID shown as its last 4 digits only, new ID, who ran
  it), so a later lookup can find the student. The full Qatar ID is not kept anywhere after the swap.
- After a run, ID Check's temporary ID list no longer shows the student.

### 7.8 Tests for Apps Script
- Pure functions (normalize, scoring, placement, required-or-extra, ID matching, rollover mapping) are written so they
  also run in Node (`apps-script/test/`, Jest or node:test) with the sample fixtures in section 6.3. CI runs them.

---

## 8. Permissions and ownership

| Item | Owner | Teachers and instructional assistants | Grade band teacher leaders and leadership |
|---|---|---|---|
| Template | Curriculum lead | View | View |
| The year's record | Curriculum lead | Each grade's teachers edit **their grade tab** (the whole tab: Tim agreed teachers may see the grade's other students) and Unit Plan; other tabs view only. Instructional assistants view (Tim to confirm) | View all tabs |
| Central responses, Router log | Curriculum lead | None | View |
| Archive folders | Curriculum lead | View year-end copy | View |
| Student History workbook | Curriculum lead | View (or none, Tim to decide) | View |
| Forms | Curriculum lead | Use; edit own unit Forms if needed | View |

How to set it (curriculum lead, by hand or with a one-off `Permissions.gs` that only sets sheet protections, never
sharing): share the record with all elementary teachers as editors; then protect each grade tab so only that grade's
teachers, the grade band teacher leaders and the curriculum lead can edit it; protect Stream Decisions, Strand Tests,
Lesson Tests and every computed tab so only the curriculum lead (and the scripts, which run as the curriculum lead)
can edit. Per-row protection is not used because teachers change during the year. Calculated columns on the grade tabs
keep warning-only protection.

All of it lives in the curriculum hub folder in the school Drive. Nothing is shared outside the school domain. Scripts
do not change sharing settings.

---

## 9. Data flow (one unit)

1. The teacher runs "Start a unit" for their class (Unit Plan row; last unit's decisions saved and cleared).
2. Day 1: students take the strand pre-test and the lesson pre-test on the Forms, with no sign-in (or paper or read
   aloud, entered by the teacher on the same Form).
3. The Router writes rows to Strand Tests and Lesson Tests by School ID. The grade tab shows where each student starts
   in every strand and the recommendation. Unmatched IDs show on ID Check.
4. The teacher decides with the grade band teacher leaders and picks O Stream, P Group and Q Taught by on the grade tab,
   and the class decision and pacing on Unit Plan.
5. During the unit, Grade level stream teachers may use lower-grade lessons for a student (section 1) with no change
   to the record.
6. The Groups tab gives the planner lines (levels only) for the website planner.
7. Last day: both post-tests (grade level). Optionally, a Grade level stream student also takes a lower-grade unit test
   (section 5.7). Unit Results shows gains and the report card line.
8. Every 2 months and at year end the record is archived. Each night Student History updates.

---

## 10. Build checks (CI)

- `coverage_check.py` (section 2.3) passes.
- `build_prereq.py` checks (section 3) pass.
- Every test: covers its unit's CCSS, no off-grade standard, every item has `ccss` and `accept`, no em dashes, no
  banned words (pig, hog, ham, pork, lard, sow, piglet, bacon; whole words), no decimals before G4, US spelling list.
- Strand tests: exactly 3 items per grade rung; parallel post forms share skills but not items.
- Site scan: no input fields accepting names; no strings matching `SAMPLE-\d{4}` outside fixtures; no fetch or
  storage call that sends test answers anywhere.
- Apps Script unit tests (section 7.8).

---

## 11. Files to add or change

| Path | What |
|---|---|
| `lessons/_kit/strands/units.json` | Unit to strand mapping (from the Sheet's Units tab) |
| `lessons/_kit/strands/strand_map.json` | The 49 Strand Map cells |
| `lessons/_kit/strands/ccss_k5.json` | CCSS K-5 list |
| `lessons/_kit/strands/coverage_check.py`, `coverage.md`, `coverage_exceptions.json` | Coverage check |
| `lessons/_kit/strands/prereq.json`, `build_prereq.py`, `prereq_review.md` | Prerequisite chains |
| `lessons/_kit/strands/build_intervention_units.py`, `intervention_units.json` | Intervention units |
| `lessons/_kit/tests/ladders.py` | Rework to one rung per grade, 3 items |
| `lessons/_kit/tests/items.py`, `normalize.py` | `accept`, `normalize`, `kind`; normalizers |
| `lessons/_kit/tests/defs/*.py` | Item defs for every unit and rung |
| `lessons/_kit/render_test.py` | Strand pre/post (A/B), lesson pre/post, keys, read-aloud scripts, `items.json` |
| `lessons/intervention/...` | Strand stream pages |
| Grade and unit pages | Two pathway cards; "Intervention stream for this unit" panel |
| Group planner | Levels only, no names |
| `index.html`, `lessons/_kit/patch_site_lessons.py` | Pacing tracks: Standard, Priority, Essential (section 4.6) |
| Tracker Worker | Refuse student fields; test |
| `apps-script/*.gs` (Forms, Normalize, Router, StartUnit, Archive, Rollover, History, ReplaceId), `apps-script/test/`, `config.example.json` | Section 7 |
| `README.md` | How the pieces fit, and where data lives |

---

## 12. Build phases and acceptance tests

Each phase is one draft pull request. Do not start a phase until the one before is merged, unless Tim says so.

**Phase 1: Strand data and coverage**
- Export Units and Strand Map from the Sheet into `strands/`. Write `coverage_check.py`.
- Accept: `coverage.md` lists every CCSS K-5 standard and every small step with one strand; Leftovers is empty or every
  leftover has an approved exception.

**Phase 2: Prerequisite chains**
- `prereq.json` for every small step; `prereq_review.md` lists inferred edges for Tim.
- Accept: no cycles; every chain reaches the strand's lowest grade; Tim has reviewed one full strand
  (Multiplication, Division, Operations suggested).

**Phase 3: Strand tests**
- Rework `ladders.py` to grade rungs; items with `accept` for all 7 strands, PK to G5, Forms A and B.
- Render paper, key and read-aloud for each strand. Publish `items.json`.
- Accept: place value strand matches the pilot's item quality; each strand has 3 items per grade for every grade it
  exists in; a sample paper test prints in under 4 pages per strand at G5; placement on the section 6.3 fixtures gives
  the same Secure at and Start at as the Sheet.

**Phase 4: Lesson tests**
- Pre and post for every unit at every level, about 8 minutes.
- Accept: CCSS coverage check passes for every unit; parallel forms.

**Phase 5: Website pathways**
- Grade level and Intervention pathway cards; strand stream pages; unit page panel; intervention units; planner levels
  and taught-by only; Essential pacing relabel (section 4.6); Group view for instructional assistants; PD pages (section 1.2); tracker hardening.
- Accept: every grade page shows both pathways; every lesson has a printable Group view; the PD page links a guide
  for each topic in section 1.2; every strand page shows PK to G5 rungs with links; the planner accepts
  no names; tracker test returns 400 for student fields; no student data anywhere in the built site (scan passes).

**Phase 6: Apps Script**
- Forms generation (one Form per assessment for all three versions, no sign-in), Router, StartUnit, Archive, Rollover, History, ReplaceId.
- Accept, in a test copy of the template with SAMPLE rows only:
  1. A student Form submission for SAMPLE-0003, with no sign-in, lands as one row in Strand Tests or Lesson Tests with
     the right scores, Version, Unit ID and Name typed, and the G5 tab row for SAMPLE-0003 updates by itself.
  2. A submission on the same Form with "Teacher entered paper copy" for SAMPLE-0001 writes the same kind of row
     with that Version.
  2a. A student added with a sample 11-digit test ID (`00000000001`, never a real Qatar ID) shows in ID Check's
     temporary ID list; after "Replace a temporary ID" with `SAMPLE-0040`, every log and Stream Decisions row uses
     `SAMPLE-0040`, the list shows "None", and the student's results and Recommended are unchanged.
  3. A submission with the mistyped ID SAMPLE-0030 is kept and shows on ID Check; nothing is dropped.
  4. A G4 lesson test taken by SAMPLE-0001 (Grade level stream, G5 unit) is marked "Extra (lower grade)", shows in
     G5!S and Unit Results N, and leaves SAMPLE-0001's lesson % and report card line unchanged.
  5. "Start a unit" adds the Unit Plan row, saves the last unit's O, P, Q for that class to Stream Decisions with the
     class teacher, clears O to Q, and running it twice adds nothing new.
  6. Changing a student's Class (current teacher) keeps their history: earlier Stream Decisions rows keep the old
     teacher in P.
  7. An archive run makes a dated copy and never overwrites.
  8. Rollover makes a new-year record, moves each student to the next grade tab with Class blank, drops G5, and locks
     the old record.
  9. Student History shows SAMPLE-0003 across two test years.

**Phase 7: Pilot**
- One G5 class, one unit (G5.NBT.2 suggested), both streams, with the instructional assistant teaching the
  Intervention group after PD. Collect teacher feedback through the site's feedback
  button (no student data in feedback).

---

## 13. Things not to do

- Do not break the data rule in section 0 (records live only in the school Drive).
- Do not make any Form or Sheet public or shared outside the school.
- Do not add homework or extra-time dependencies to the core flow.
- Do not change the Sheet's column layout without updating sections 6 and 7 and the Router.
- Do not mark Intervention stream work on the report card.
- Do not let the Sheet or the site make the stream decision: they recommend, the teacher decides.
- Do not delete or overwrite archive copies.
- Do not use "Intervention" for a pacing track, or "reteach" for Essential pacing.
- Do not require sign-in or collect email addresses on student Forms.
- Do not make separate teacher Forms: one Form per assessment covers online, paper and read-aloud.
- Do not keep a Qatar ID once the school ID is issued, and never put a Qatar ID in the repo, a fixture or a log.
- Do not drop a response because its School ID or name does not match: keep it for ID Check.
- Do not let the optional lower-grade check replace the grade-level score or change the report card.
- Do not go back to one record per teacher: the record is one per school per year, by grade tab.

---

## 14. Assumptions for Tim to check

- **A1. Lower-grade rule.** In K to G2, "cannot access the current curriculum at all" is read as: Intervention is
  recommended when the student passes no grade at all (fails PK), and "Teacher check" is shown when a G1 or G2 student
  has not passed Kindergarten content. "3 grades behind" is measured from Start at (a G5 student starting at G2 is 3
  behind).
- **A2. Where the strand test starts.** Default start is 3 grades below the student's grade (or PK), and any grade
  below the lowest one given counts as passed.
- **A3. Stop rule.** Applied in the Sheet from the scores, not enforced inside the Google Form.
- **A4. Whole class intervention.** Recommended when 75% or more of the class is eligible (setting on Lists).
- **A5. Archive dates.** 1 Sep, 1 Nov, 1 Jan, 1 Mar, 1 May and the last school day.
- **A6. Strand placements.** G5 Ratio, Algebra and Projects and PK patterns in Multiplication, Division, Operations;
  Negative Numbers in Counting and Place Value.
- **A7. Borrowed question sources** for the 4 Strand Map cells with no unit of their own (section 2.2).
- **A8. Percentages.** The strand is named Fractions, Decimals and Percentages, but percentages are CCSS Grade 6, so
  K-G5 items include fractions and decimals only (decimals from G4).
- **A9. Group letters.** Intervention groups are labelled A to D.
- **A10. Support column.** ELL and SPED flags are kept only in the school Drive record (optional column), never on the
  site.
- **A11. Student History access.** Teachers view only, or no access (section 8).
- **A12. Student ID entry.** Students (or teachers entering for them) type the ID; there is no ID list in the Form.
- **A13. Name check.** A row shows on ID Check when the first word of the typed name is not in the record's name.
- **A14. Instructional assistants.** View access to the record (section 8). Edit access is the other choice.
- **A15. Grade tab edits.** Each grade's teachers edit the whole grade tab, so they can see that grade's other
  students (Tim agreed). Stream, group and taught by are typed on the grade tab and kept per unit by script.
- **A16. Qatar ID pattern.** A Qatar ID is taken to be 11 digits, and a school ID is never 11 digits. If school IDs
  can also be 11 digits, the temporary ID list on ID Check needs another way to tell them apart (for example a
  "Temporary ID" tick on the grade tab).

---
## Tim's additions (28 Nov, after this handoff)
- The three-group lesson (launch, 3 rotations, exit) is ONE way to run a lesson, not a requirement. Nothing may assume a class always has three groups.
- Every Google Form result is kept and can be printed: see lessons/_kit/handoff/STREAMS_PLAN.md section 2 (Printout.gs, Results folder, "Response row" and "Printout" columns appended to Strand Tests and Lesson Tests).
- Lesson tests (Phase 4) come in one version per pacing (Standard, Priority, Essential), each covering only the lessons that pacing taught in the unit; CCSS next to every problem; large SPED student-sheet format.
- Claude Duet does the Google Workspace side (deploy, Forms, acceptance tests): lessons/_kit/handoff/DUET_TASKS.md.

## Tim's answers to the assumptions (28 Nov)
- A1 Lower-grade rule: as written.
- **A2 CHANGED: every strand test starts at PK for every student** (no "3 grades below" start; no grades counted as passed below the start). The stop rule still ends the test after a grade with 0 or 1 right. Phase 3 and Forms: sections PK upward; Strand Tests placement formulas unchanged (lowest grade given is always PK).
- A3 Stop rule applied in the Sheet, not enforced in the Form. **Every paper test must also be entered in the Google Form** ("Teacher entered paper copy"); there are no paper-only results.
- A4 Whole class intervention at 75%: as written.
- **A5 CHANGED: archive dates are 1 Oct, 1 Dec, 1 Feb, 1 Apr and 1 Jul** (plus the year-end copy).
- A6 Strand placements: as written.
- A7 Borrowed question sources: as written.
- A8 No percentages in K–5 items: as written.
- **A9 Groups A to D, and the record SUGGESTS groupings from the strand scores**; the teacher can override them (new computed suggestion; the teacher's P column stays the decision).
- A10 Support flag only in the Drive record: as written.
- A11 Student History: teachers view only.
- A12 Student ID typed, no list in the Form: as written.
- A13 Name check on the first word: as written.
- A14 Instructional assistants: view only.
- A15 Teachers edit their whole grade tab: as written.
- A16 School IDs are never 11 digits; an 11-digit ID is a temporary Qatar ID: as written.

## More decisions (28 Nov, afternoon)
- **Strand test questions come from real lessons (Tim).** Every strand-test item is taken from a real lesson problem at that grade: it uses that lesson's exact picture or model, and only the numbers change. Items record their source lesson and picture. Where a lesson problem has no number to change (PK balance scales, matching, odd one out, counting sides), the item is a reordered or re-pictured copy of the lesson problem. Where a strand cell has no lesson (K Fractions: the Strand Map's K unit K.G.2 has no lessons), use the nearest on-grade lessons (the three K halves lessons) and record that.
- **Suggested groups A to D (A9).** Within a class, for the unit's strand, students recommended for the Intervention stream are sorted by their strand pre-test "Start at" (lowest first). Students with the same Start at share a group; group letters go A (lowest Start at) to D. If there are more than 4 different Start at levels, the two closest levels nearest the bottom merge until 4 remain. A group's level taught defaults to its lowest Start at (section 1). Grade level stream students are not lettered. This is a suggestion column only; the teacher's group (grade tab P) is the decision.
- **Paper tests always entered in the Form** (A3) and **strand tests start at PK** (A2), as recorded above.
