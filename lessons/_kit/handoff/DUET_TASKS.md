# Claude Duet tasks (Google Workspace side of the streams build)

These tasks run in Tim's own Chrome with the school Google account. The handoff requires that anyway: the curriculum lead owns every file, and the scripts run as the curriculum lead.

Claude Code writes the code and tests in the repo (`apps-script/`). Claude Duet sets things up, deploys and tests in Google Drive.

Give Duet one task at a time. Each prompt below stands on its own.

Every task follows these rules:
- **Use a TEST COPY of the record template.** Never touch a real record.
- **SAMPLE-0001 style students only.** Never enter real names or IDs.
- **Share nothing outside the school.**

---

## Task D1: Curriculum hub folders and a test copy (do now)
```
In my Google Drive, in the folder "Math Delivery Strategy (ELL and SPED)", create a folder "Curriculum hub (TEST)" with subfolders: Forms, Results, Archive, Responses.
Make a copy of the Google Sheet "Elementary Math Strand Record TEMPLATE 2026-27" (https://docs.google.com/spreadsheets/d/16wZFLWxWkMvx_bTMc6fcjYFCXMGZ9VcaLp_bWPH7RA4/edit) into "Curriculum hub (TEST)", named "Elementary Math Strand Record TEST 2026-27". Do not change the original template.
In the Responses folder create an empty Google Sheet "Central responses (TEST)" and in the hub a Google Sheet "Router log (TEST)" with one tab "Router log" and headers: Timestamp, Form, Row, Status.
Do not share any of these with anyone. When done, tell me the file IDs (the part of each URL between /d/ and /edit) for: the TEST record, Central responses (TEST), Router log (TEST), and the folder IDs of Forms, Results and Archive. Do not change any sharing settings.
```
Paste the IDs Duet reports back to Claude Code. They go only into the local `apps-script/config.json`, which git ignores; they are never committed.

## Task D2: Export Units and Strand Map (Phase 1 input; do now)
```
Open the Google Sheet "Elementary Math Strand Record TEMPLATE 2026-27" (https://docs.google.com/spreadsheets/d/16wZFLWxWkMvx_bTMc6fcjYFCXMGZ9VcaLp_bWPH7RA4/edit). It has hidden tabs "Units" and "Strand Map". Unhide them only in a copy if needed, never edit the template.
Download each of those two tabs as CSV (File > Download > Comma-separated values) and save them as units.csv and strand_map.csv. Also download the hidden "Lists" tab as lists.csv.
Tell me where the files are saved. Do not change the template.
```
Claude Code can also read these with its own Google Drive connector. Use D2 only if that fails.

## Task D3: Deploy the Apps Script (after Claude Code finishes Phase 6 code)
```
Open "Elementary Math Strand Record TEST 2026-27" in the Curriculum hub (TEST). Go to Extensions > Apps Script.
Create one script file per file in https://github.com/timjmills/awsajacademymath/tree/drafts-w09/apps-script (Forms.gs, Normalize.gs, Router.gs, StartUnit.gs, Archive.gs, Rollover.gs, History.gs, ReplaceId.gs, Printout.gs and appsscript.json), pasting each file's contents exactly.
Create config in Script Properties as described in apps-script/README.md, using the IDs from task D1 (TEST files only).
Run the function setupTriggers once and approve the permissions as the curriculum lead. Do not publish anything, do not share anything, do not enable "anyone with the link".
Then run the function selfTest and copy its output for me.
```

## Task D4: Generate the TEST Forms (after D3)
```
In the TEST record's Apps Script, run the function generateForms for the pilot only: the strand "Multiplication, Division, Operations" (pre and post) and the Grade 5 lesson test form.
Open each new Form (in Curriculum hub (TEST)/Forms) and check: no sign-in required, does not collect email addresses, does not limit to one response, the first question is "How is this being taken?", then Student ID, Name, Pre or Post.
Report each Form's title and edit link. Do not share the Forms outside the school.
```

## Task D5: Acceptance tests in the TEST record (after D4)
```
Use only SAMPLE students that already exist in the TEST record (SAMPLE-0001, SAMPLE-0003 and so on). Never type a real name or real ID.
Run these checks and report pass or fail for each, with a screenshot:
1. Submit the strand pre-test Form as SAMPLE-0003 (Student online). One new row appears in Strand Tests with the right scores, Version, Unit ID and Name typed; the G5 tab row for SAMPLE-0003 updates.
2. Submit the same Form as SAMPLE-0001 with "Teacher entered paper copy". Same kind of row, that Version.
3. Submit with the mistyped ID SAMPLE-0030. The row is kept and shows on the ID Check tab.
4. Submit the Grade 4 lesson test as SAMPLE-0001. Lesson Tests marks it "Extra (lower grade)", it shows in G5 column S and Unit Results N, and SAMPLE-0001's lesson % and report card line do not change.
5. Math record > Start a unit for SAMPLE Teacher 5A, G5.NBT.2: the Unit Plan row is added; the last unit's O, P, Q are saved to Stream Decisions; running it twice adds nothing.
6. Math record > Print a result for the row from check 1: a PDF appears in Curriculum hub (TEST)/Results/<year>/G5/SAMPLE-0003/ showing every question, the answer typed, right or wrong, and the CCSS code; the row's Printout link opens it.
7. Run archiveNow: a dated copy appears in Archive and nothing is overwritten.
```

## Task D6: Teacher walkthrough of the live site (any time; good use of spare credit)
```
Open https://timjmills.github.io/awsajacademymath/ in Chrome at full screen. Act as a Grade 3 teacher planning tomorrow's lesson.
1. Find Grade 3, open this week's unit and the first lesson. Try the lesson player: slides, student sheet, PDF, the Guide, three best tools from the guide sidebar, the pens, A- and A+ on a tool, dark mode, and the 💬 on a tool and on a problem (send one feedback note marked "Duet walkthrough test").
2. Repeat for one PK lesson and one Grade 5 lesson.
3. Report anything that is confusing, slow, cut off, too small to read on a classroom board, or broken, with a screenshot and the lesson name. Do not sign in with any student information.
```
Each D6 run costs only Duet credit, and it finds the kind of problems automated tests miss.

## What Claude Code still does (in the repo)
- Phases 1–5:
  - strand data and the coverage check;
  - prerequisite chains;
  - strand and lesson tests;
  - the website.
- Phase 6 code: the Apps Script files, Node tests on SAMPLE fixtures, `config.example.json` and `README.md`.
- Merging, testing and publishing.

---

## More tasks for Claude Duet (any time, no dependency on Claude Code)

## Task D7: Draft the PD guides (Google Docs)
```
In my Google Drive folder "Math Delivery Strategy (ELL and SPED)", read the files "Math_Delivery_Strategy_Leadership_Brief_v4", "Math_Delivery_Strategy_Two-Page_Summary_v4" and "Math_Delivery_Strategy_Committee_Deck_v4". Then create a folder "PD guides (draft)" with one Google Doc per topic, each written for BOTH teachers and instructional assistants:
1. The new curriculum: the two streams (Grade level stream, Intervention stream), the 7 strands, and who decides (the teacher, with the grade band teacher leaders).
2. The three pacings: Standard, Priority and Essential (Essential is 2 grade-level lessons a week, the steps a student must have; never call it reteaching or intervention).
3. How lessons work: the 45-minute lesson. Say clearly that the three-group lesson (5 min launch, three 12-minute rotations, 4 min exit) is ONE way to run it, not a requirement; whole-class teaching is also fine.
4. The assessments: strand test (3 questions per grade, pass 2 of 3, stop after a failed grade, about 12 min) and lesson-focused test (about 8 min), pre on the unit's first day, post on the last day; three ways to take them (student online, teacher-entered paper copy, teacher read aloud), all on one Google Form with no sign-in.
5. Using the record: what teachers type per unit (stream, group, taught by), what the Forms fill in, ID Check, printouts of results.
6. Lesson flow on the Promethean board: opening a lesson, slides and student sheet, the Guide, best tools, pens, feedback.
Rules for every guide: one page if possible, short sentences, no em dashes, words "curriculum lead", "instructional assistant" (never TA), "grade band teacher leaders". No student names. Tell me the Docs' links when done.
```
Claude Code turns the approved Docs into the site's `/lessons/pd/` pages.

## Task D8: Report card comment bank for the Intervention stream
```
Create a Google Doc "Intervention stream report card comments (draft)" in "Math Delivery Strategy (ELL and SPED)". Intervention stream work is not marked; the comment describes what the student is learning and at what level.
For each of the 7 strands (Counting and Place Value; Addition and Subtraction; Multiplication, Division, Operations; Fractions, Decimals and Percentages; Measurement (including money and time); Geometry; Statistics and Data) and each level PK, K, G1, G2, G3, G4, G5, write 2 short positive comment templates with a blank for the student's first name, e.g. "[Name] is learning to add and subtract within 20 using a number line and is now adding with a ten-frame on their own." Plain English for parents, no jargon, no em dashes, no grades or scores.
Also add 5 general sentences for "next steps". Tell me the link when done.
```

## Task D9: A hand-made sample Form for the committee (before the script exists)
```
In "Curriculum hub (TEST)/Forms", make one Google Form by hand called "SAMPLE Strand test: Multiplication, Division, Operations (pre)". Settings: it is a quiz; do NOT require sign-in; do NOT collect email addresses; do NOT limit to one response; do not show scores to students.
Top description, three short lines: "Student online: the student types their ID and name and answers. Paper copy: after the student finishes on paper, you type the student's ID and name and enter their answers. Read aloud: read each question from the script on the teacher key and enter the student's answer."
Questions in order: 1) How is this being taken? (Student online / Teacher entered paper copy / Teacher read aloud), required. 2) Student ID: "Your school ID. No school ID yet? Type your Qatar ID." 3) Name. 4) Pre or Post.
Then one section per grade G2, G3, G4 with 3 short questions each about equal groups, multiplication facts and division (one short sentence each, simple numbers, answer key set with every correct form, e.g. "12" and "twelve"). No em dashes.
Submit it once yourself as SAMPLE-0001 "SAMPLE Student A" (Student online) to show a response. Do not share outside the school. Send me the edit link and a screenshot of the response summary.
```

## Task D10: Collect site feedback for Claude Code (weekly)
```
Open https://timjmills.github.io/awsajacademymath/ and sign in to My Teaching with my account. Open the 💬 FEEDBACK page. Filter to notes since last week, press "Copy for Claude", and paste the copied text into a new Google Doc "Feedback for Claude <today's date>" in "Math Delivery Strategy (ELL and SPED)". Tell me the link.
```
Then paste the Doc into Claude Code. Notes with student information must never be pasted.

## Task D11: Tool-by-tool check on the board size (split across several runs)
```
Open https://timjmills.github.io/awsajacademymath/ in Chrome at 1920x1080 (and once at 1366x768). Open a Grade 2 lesson, then open each tool from the toolbar's Tools menu in turn. For each tool:
1) Does it open with sensible numbers? 2) Tap a part: does a small bubble of actions appear, with clear words? 3) Try Show answer, Undo, Start again. 4) Try A- and A+: does ALL the text grow? 5) Switch to dark mode: is everything readable? 6) Is any button faint, too small, cut off, or unclear?
Write the results as a table in a Google Doc "Tool check <date>" (tool name, pass/fail per question, notes) with screenshots of problems. Do 10 tools per run; next run continue where you stopped.
```

## Task D12: Lesson spot-check per grade (one grade per run)
```
Open https://timjmills.github.io/awsajacademymath/, choose Grade <G>, and open 5 lessons from different units. For each lesson check: the student sheet prints on the expected pages with nothing cut off; pictures are clear (better than clip art); every fraction is written stacked, not with a slash; numbers in problems and answers match; the exit ticket matches the lesson; the teacher Guide's best tools open with the problem's own numbers.
Write findings in a Google Doc "Lesson check Grade <G> <date>" with the lesson name, slide or page, and a screenshot. Do not change anything on the site.
```

---

## Bigger jobs moved to Claude Duet (Tim, 28 Nov: "give more than 3% to Claude Duet")
These replace Claude Code work. Task D3 is replaced by D13, which writes AND deploys the Apps Script.

## Task D13: Write, deploy and test the whole Apps Script (Phase 6), in the TEST record
Run it in parts (one message per part); each part ends with a test.
```
You are building Google Apps Script for a school maths record, as the curriculum lead, in Google Drive. Read the spec first: https://github.com/timjmills/awsajacademymath/blob/drafts-w09/lessons/_kit/handoff/streams/HANDOFF_STREAMS.md (sections 0, 5, 6, 7, 8, 12 Phase 6, 13, 14) and section 2 of https://github.com/timjmills/awsajacademymath/blob/drafts-w09/lessons/_kit/handoff/STREAMS_PLAN.md (result printouts).
Work ONLY in "Elementary Math Strand Record TEST 2026-27" inside "Curriculum hub (TEST)" (made in task D1). Never touch the original template or any real record. Use only SAMPLE students (SAMPLE-0001 style, "SAMPLE Student A" style names). Never type a real name, school ID or Qatar ID. Share nothing; change no sharing settings.
Open Extensions > Apps Script on the TEST record and build these files, one part at a time, testing each before moving on:
Part 1: Normalize.gs (section 5.5 normalizers) and a test function testNormalize() covering every kind (number, text, choice, money, time, fraction, measure). Run it; show me the log.
Part 2: Router.gs (section 7.2): an installable onFormSubmit handler that scores and writes ONE row to Strand Tests or Lesson Tests at the first empty row (never appendRow), matches by School ID through All Students, never drops a row (unknown IDs go to ID Check and the Router log), sets Required/Extra (lower grade). Also add two columns at the end of Strand Tests and Lesson Tests: "Response row" (link to the central response) and "Printout" (filled by Part 4). Test with SAMPLE-0003, SAMPLE-0001 (Teacher entered paper copy) and the mistyped SAMPLE-0030.
Part 3: StartUnit.gs (section 7.3): menu "Math record" > "Start a unit", onEdit on grade tabs O to Q keeping Stream Decisions in step; running twice adds nothing. Test with SAMPLE Teacher 5A, G5.NBT.2.
Part 4: Printout.gs (STREAMS_PLAN section 2): menu "Math record" > "Print a result": from a Strand Tests or Lesson Tests row, build a 1 to 2 page PDF of that real attempt (student, grade, unit, test, form, pre or post, date, how taken; every question with the answer typed, the accepted answers, right or wrong and the CCSS code; section scores and placement, or score, percent and band). Save it in Curriculum hub (TEST)/Results/<school year>/<grade>/<School ID>/ and put its link in the row's Printout column. Add a setting to auto-print every post-test. Test on the SAMPLE-0003 row.
Part 5: Archive.gs (7.4), Rollover.gs (7.5), History.gs (7.6), ReplaceId.gs (7.7, test with the sample ID 00000000001 replaced by SAMPLE-0040). Test each on the TEST record only.
Part 6: Forms.gs (7.1): generate the pilot Forms only (strand "Multiplication, Division, Operations" pre and post; Grade 5 lesson test) from items JSON at a URL I will give you later; until then make them from 3 placeholder items per grade. One Form per assessment, no sign-in, no email collection, first question "How is this being taken?".
After each part: copy every .gs file's full text into a Google Doc "Apps Script source <date>" in Curriculum hub (TEST) (I will copy it into the repo), and report what passed and failed with screenshots.
Rules for anything a teacher sees: no em dashes; words "curriculum lead", "instructional assistant", "grade band teacher leaders"; never "Intervention" for a pacing (Standard, Priority, Essential pacing).
```
Claude Code then copies the source from the Doc into `apps-script/` in the repo, adds the Node tests for the pure functions, and keeps `config.json` out of git.

## Task D14: Draft the strand-test questions in a Google Sheet (Phase 3 content)
One strand per run (7 runs). Claude Code imports the Sheet, checks every answer and renders the paper tests, keys and read-aloud scripts.
```
Create a Google Sheet "Strand test items (draft)" in "Math Delivery Strategy (ELL and SPED)" (or add a tab to it if it exists). One tab per strand; this run: <STRAND NAME>.
Strand map (which units the questions come from, per grade): https://github.com/timjmills/awsajacademymath/blob/drafts-w09/lessons/_kit/strands/strand_map.json and unit names: https://github.com/timjmills/awsajacademymath/blob/drafts-w09/lessons/_kit/strands/units.json. Lessons are at https://timjmills.github.io/awsajacademymath/ (open the units for the grade to see what is taught).
For each grade PK, K, G1, G2, G3, G4, G5 that this strand has, write 3 questions for Form A (pre) and 3 different questions on the same skills for Form B (post): 42 rows per strand. Columns: Strand | Grade | Form (A/B) | Item (1-3) | Unit ID | CCSS | Prompt | Answer | Accept (every correct way a child might write it, separated by " ; ") | Kind (number, text, choice, money, time, fraction, measure) | Choices (if choice) | Picture or model needed (describe it) | Read-aloud line.
Rules: each grade's 3 items are different problem types; one item at the prerequisite step, two from the core of that grade's units. One short sentence per prompt, one command verb, a picture or model wherever possible, reading must not be the barrier. No em dashes. No pig-related words. US spelling. Money is QR and dirhams (dh). No decimals before G4. No percentages at all (K to 5). Fractions written like 3/4 in this sheet (the site draws them stacked). Use the lesson's own models (ten frames, base ten, number lines, bar models). Never copy a lesson problem exactly.
Tell me the link when the tab is done.
```

## Task D15: Pre-review the prerequisite chains (after Claude Code writes Phase 2)
```
Open https://github.com/timjmills/awsajacademymath/blob/drafts-w09/lessons/_kit/strands/prereq_review.md. For the strand <STRAND NAME>, check each inferred link "B needs A": open both lessons on https://timjmills.github.io/awsajacademymath/ and judge whether A really comes before B and is the nearest step in that grade. Make a Google Doc "Prereq review <strand> <date>" with a table: link, OK / change, suggested step, reason. Do not change the repo.
```
