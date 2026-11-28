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
