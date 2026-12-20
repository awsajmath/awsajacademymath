# Student skills tracking sheets (Tim, 17 Dec): questions, one at a time

Ask: a per-student sheet to track, from the assessments, which skills each student can do on their own.
Two versions: CCSS and EE (Essential Elements), each spanning PK4 to Grade 5. Printable only (no student data on the site).
Data on main: home/std_index.json has cc (184 codes) and ee (104 codes) with full text, plus lesson tags.

Mockups: mockups/1-option-A-by-strand.png, 2-option-B-by-grade.png, 3-option-C-one-page-map.png (source src/gen.py).

1. Layout: A one page per strand, PK4 to G5 ladder (rec) / B one section per grade by domain / C one-page code map. ANSWERED 23:16: A (by strand).
2. Which standards: DECIDED by me (not asked): every code in home/std_index.json for K-5 (that list already holds nearly all CCSS K-5); drop G6/G7 codes.
3. Marks: 3 dated checks (on my own / with help / not yet) + "On my own" date (rec) / one tick only. ANSWERED 23:19: 3 dated checks + On my own date.
4. PK4 on the CCSS sheet: K standards marked "early" (rec) / leave PK4 out. ANSWERED 23:20: PK4 rows using K codes. (mockups/q3-pk4.png). Note: 110 PK lessons carry 23 codes, mostly K (plus 4.OA.C.5 patterns, 1.MD.B.3 time).
5. Where: PDF on the Assessments page (per strand + Print all) (rec) / Lessons tab too.
6. Skill words: short plain "I can" lines written for ELL/SPED, code chip beside (rec) / official standard text.

## Excel version (Tim 17 Dec 23:20)
Every CCSS and EE standard, each linked to the lessons that teach it, filled in through the year. Tim unsure of best design.
X1. Layout: A one class sheet (rows = standards, students across the top, ✓/H/– dropdown, "n of 10" column) + Summary tab (rec) / B one tab per student like the paper sheet (checks + dates) + Summary. ASKED 23:3x (mockups/x1-class-grid.png, x2-tab-per-student.png).
Lessons link: Excel allows one link per cell, so the row links to the site's Standards page (#std=<code>), which lists every lesson; the cell text names the first lessons.
Gotcha: some site tags look wrong (2.NBT.A.4 compare 3-digit numbers lists "Compare capacity and volume", "Compare mass"). Check tags before the build.
