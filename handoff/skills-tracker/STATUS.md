# Student skills tracker (Tim, 17 Dec 2026)

Per-student record of which skills each student does on their own, from the assessments. CCSS and EE versions, PK4 to Grade 5.
No student data is kept on the site: paper PDFs and blank Excel workbooks the teacher keeps.

Tim's answers: layout A (one page per strand, PK4/K to G5 ladder); 3 dated checks (✓ on my own / H with help / – not yet) + gold On my own date;
PK4 rows use the K codes PK4 lessons carry; short plain "I can" lines; Excel: make BOTH designs (class sheet, one tab per student), teachers choose.

Files (lessons/tests/skills-tracker/): ccss-tracker.pdf (15 pages), ee-tracker.pdf (11), ccss-<strand>.pdf and ee-<strand>.pdf,
skills-tracker-class.xlsx (CCSS + EE tabs, Summary), skills-tracker-students-ccss.xlsx and -ee.xlsx (10 student tabs, Summary).
Shown on the Assessments page (home: Skills tracker box; each strand page: that strand's sheets). Code: lessons/tests/assess-lib.js (trackerHtml, trackerStrand).

Build (lessons/_kit/tracker/): map_strands.py (code -> strand from lesson tags on each strand path) -> code_strand.json; rows.py (rows + OVERRIDE strand picks,
EE codes with the same words merged, e.g. M.EE.3.NF.1-3); ican.json (the plain lines); render_pdf.py; build_xlsx.py.
Rebuild: python3 lessons/_kit/tracker/map_strands.py && python3 lessons/_kit/tracker/render_pdf.py && python3 lessons/_kit/tracker/build_xlsx.py
Rows: CCSS 174 (all top-level K-5 standards + 21 PK4 rows), EE 91. Lessons per code come from home/std_index.json (some tags look loose, e.g. 2.NBT.A.4 lists Compare mass).

## One class file per grade (Ana, 28 Dec 2026: picked "A: one file per class")
Class list (groups optional, pathway and pacing per group), scores for both pathways for the whole year, CCSS and EE standards, Summary by domain or unit.
Build: python3 lessons/_kit/tracker/build_class.py G3 [out folder]. Quizzes, assessments and points come from lessons/tests/*.json, so rebuild after they change.
Files: lessons/tests/skills-tracker/class-tracker-<grade>.xlsx and class-tracker-intervention.xlsx (Intervention only: every strand and step, PK4 to Grade 5).
Build all: build_class.py all. Then check_class.py fills copies with made-up scores and compares every Summary number (needs LibreOffice).
Shown on the Assessments page, each grade page and each strand page (assess-lib.js, ctBlock). Blank files only: never save student names or scores in this repository.
