# Job: get the Drive upload ready (branch: drive-export)
Separate account. Other sessions are editing lessons, assessments and the player at the same time, so this job only READS the site and writes NEW files. It uploads nothing to Drive.

Create branch `drive-export` from origin/main.

## Goal
When all the work is finished, the coordinator uploads every new resource to the school shared drive, fitted into the folders that already exist (Tim, 4 Dec; see "Drive layout" in handoff/SPED_ELL_DECISIONS.md and the FINAL JOB entry in handoff/WHO_IS_DOING_WHAT.md). Build the tool that sorts the site's files into that layout, so the upload is one quick pass.

## The Drive layout (shared drive "Awsaj Elementary Curriclum Hub" > Math Curriculum PK-5 > White Rose Maths Primary)
- Lessons/<Year folder>/<existing Block folder>/<NN Lesson title>/. The Year folders are Reception (PK4), Year 1 (K), Year 2 (G1), Year 3 (G2), Year 4 (G3), Year 5 (G4), Year 6 (G5). Each lesson page's footer gives its block and step, e.g. "WRM Year 5 · Autumn Block 2 · Step 4". Block folders are named like "01 Autumn Block 1 - Place value", "05 Spring Block 2 - Length and perimeter", "13 Taskmaster", "00 Supporting Materials". NN is the step number, zero-padded.
- Each lesson folder holds the printable PDFs: sheet.pdf ("Practice sheet"), extra.pdf ("Extra practice"), plus the warm-up, homework and exit-ticket PDFs when a lesson has them, with keys. Use clear names: "<NN> <Lesson title> - Practice sheet.pdf".
- Training/Assessments 2026-27/: unit, strand and rung assessment PDFs and keys, ordered Grade > Unit.
- New top-level folders: "Intervention pathway" (strand > rung) and "Weekly quizzes" (grade > unit > week).

## Build
1. `lessons/_kit/drive_export.py`:
   - reads lessons/*/index.html, lessons/tests/*/ and the strand and rung data;
   - writes `--manifest drive_manifest.csv` (source path, Drive folder path, Drive file name, kind, grade, year, block, step);
   - `--stage DIR` copies the files into that folder tree locally;
   - `--check` reports lessons with no WRM footer, missing PDFs, duplicate names, and block names it can't map;
   - it must not change any existing file.
2. A block-name map: list every distinct "Year N · Season Block K" in the lessons, and map each to the Drive block folder name format. Put the map in `lessons/_kit/drive_blocks.json`. Where the Drive name is unknown (only Year 3's folders were seen: 00 Supporting Materials, 01 Autumn Block 1 - Place value, 02 Autumn Block 2 - Addition and subtraction, 03 Autumn Block 3 - Multiplication and division, 04 Spring Block 1 - Multiplication and division B, 05 Spring Block 2 - Length and perimeter, 06 Spring Block 3 - Fractions A, 07 Spring Block 4 - Mass and capacity, 08 Summer Block 1 - Fractions B, 09 Summer Block 2 - Money, 10 Summer Block 3 - Time, 11 Summer Block 4 - Shape, 12 Summer Block 5 - Statistics, 13 Taskmaster), use the White Rose block title from the lesson pages and number blocks in year order. Flag every guess in the report.
3. Run it on today's main. Report the counts (files, MB, folders) in handoff/drive-export/REPORT.md, with a sample tree for one lesson per grade.
4. A unit test: `lessons/_kit/tests/drive_export_test.py` checks that the paths are unique, every lesson is mapped, and file names have no characters Drive dislikes.

## Rules
- GitHub only. Push to `drive-export` only; never to main, and no PRs. Don't commit staged PDFs or the stage folder: only the script, the map, the test, the report and the manifest.
- Don't edit any existing file. The other sessions own lessons/, lessons/tests/, lessons/player/, lessons/paper/, index.html and lessons/_kit/render_*.py.
- No student data. US spelling, no em dashes; say "assessment", never "test", in the names you write.
- Stage files by explicit path, never `git add -A`.
- Commit and push after each step.
- When done, reply in 5 lines: what's done, the counts, any unmapped blocks, the report path, and questions for Tim, each with a recommendation.
