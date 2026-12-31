# Drive export

**Updated 30 Dec 2026.** The block folder names now come from the real school Drive, and every PDF on the site has a place: 6,368 files, 400 MB, 1,090 lessons.
Papers that the site makes only when somebody prints (slides, homework, Advanced Practice, keys, group packets) are made by
`lessons/_kit/drive_papers.js` and `drive_split.py`. The steps are at the top of each file. The report of 4 Dec is below.

---

# Drive export: report (4 Dec)

Branch `drive-export`. Run on main at `0aa726716` ("Commas in joined boxes must be big"). Nothing was uploaded to Drive and no existing file was changed.

## What was built
| File | What it is |
|---|---|
| `lessons/_kit/drive_export.py` | Reads the lesson pages, `lessons/tests/` and `lessons/intervention/pathways.json`; `--manifest FILE` writes the CSV, `--stage DIR` copies every file into the Drive folder tree (refuses a folder inside the repo), `--check` lists gaps. `--root DIR` runs it on another checkout. |
| `lessons/_kit/drive_blocks.json` | WRM block (lesson footer) to Drive block folder, plus the grade-to-Year map and the custom-lesson folder. |
| `handoff/drive-export/drive_manifest.csv` | One row per file: source path, Drive folder path, Drive file name, kind, grade, year, block, step. All paths are relative to "White Rose Maths Primary". |
| `lessons/_kit/tests/drive_export_test.py` | 16 checks: unique Drive paths (also ignoring case), every lesson mapped, every lesson has its practice sheet, Year 3 folders match Drive, no characters Drive dislikes, names use the word assessment. Passes (16 of 16). |

Re-run before the upload, on the main of that day:
```
python3 lessons/_kit/drive_export.py --check
python3 lessons/_kit/drive_export.py --manifest handoff/drive-export/drive_manifest.csv --stage /tmp/drive-stage
python3 lessons/_kit/tests/drive_export_test.py
```

## Counts (main today)
- **3,588 files, 180.4 MB, 1,208 folders.** 935 of 935 lessons mapped. Staged copy checked: 3,588 files, 1,208 folders.
- Lessons: 2,354 files, 110.6 MB (935 Practice sheet, 913 Extra practice, 506 No writing access cards).
- Training/Assessments 2026-27: 1,190 files, 69.8 MB (494 unit assessments + 494 keys in 85 unit folders; 86 rung assessments + 86 keys; 14 strand placement + 14 keys; 1 diagnostic + 1 key).
- Intervention pathway: 44 files, 0.1 MB (one "Steps and lessons" CSV per rung, made from pathways.json: 689 steps, each with its lesson folder on Drive; 15 steps have no lesson yet).
- Folders: 10 already exist (Lessons, the 7 Year folders, Training, Assessments 2026-27). 97 WRM block folders are expected to exist already (12 known, 85 guessed names, see below). About 1,101 are new: 935 lesson folders, 6 custom-lesson folders, 108 assessment folders, 52 Intervention pathway folders.
- Lessons per Year folder: Reception 110, Year 1 119, Year 2 129, Year 3 151, Year 4 141, Year 5 151, Year 6 134.

## Layout used
```
Lessons/<Year>/<NN Season Block K - Title>/<NN Lesson title>/<NN Lesson title> - Practice sheet.pdf
                                                            .../<NN Lesson title> - Extra practice.pdf
                                                            .../<NN Lesson title> - No writing access cards.pdf
Lessons/<Year>/90 Awsaj custom lessons/<NN Lesson title>/...          (68 lessons with no WRM step)
Training/Assessments 2026-27/<NN Grade>/<NN Unit>/<Grade> <Unit> - Standard pre-assessment.pdf (+ key, post, Priority, Essential)
Training/Assessments 2026-27/<NN Grade>/Rung assessments/<Grade> <Strand> rung - Pre-assessment.pdf (+ key, post)
Training/Assessments 2026-27/Strand placement/<NN Strand>/<Strand> - Strand placement Form A.pdf (+ key, Form B)
Training/Assessments 2026-27/Diagnostic/Place value check.pdf (+ key)
Intervention pathway/<NN Strand>/<NN Grade rung>/<Grade> <Strand> rung - Steps and lessons.csv
Weekly quizzes/<NN Grade>/<NN Unit>/Week WNN/<Grade> <Unit> - Standard WNN quiz.pdf (+ key)   (not on main yet)
```
Grade folders: 00 PK4, 01 Kindergarten, 02 Grade 1 ... 06 Grade 5. Unit folders are numbered in teaching order (the week of the Standard assessment). NN for a lesson is the WRM step, for a custom lesson its custom number. Names are made Drive-safe: "?" dropped, ":" becomes " - ", "&" becomes "and", " / " becomes ", ", and a fraction like 1/10 uses the fraction slash (1⁄10).

## Sample tree, one lesson per grade
```
Lessons/Reception/05 Autumn Block 5 - 1, 2, 3, 4, 5/05 1 less/                      (PK4, pk-1-less)
    05 1 less - Practice sheet.pdf
    05 1 less - Extra practice.pdf
    05 1 less - No writing access cards.pdf
Lessons/Year 1/01 Autumn Block 1 - Place value within 10/09 1 less/                 (K, k-1-less)
    09 1 less - Practice sheet.pdf
    09 1 less - Extra practice.pdf
    09 1 less - No writing access cards.pdf
Lessons/Year 2/02 Autumn Block 2 - Addition and subtraction/09 Add across a 10/     (G1, g1-add-across-a-10)
    09 Add across a 10 - Practice sheet.pdf
    09 Add across a 10 - Extra practice.pdf
    09 Add across a 10 - No writing access cards.pdf
Lessons/Year 3/02 Autumn Block 2 - Addition and subtraction/07 Add 10s across a 100/ (G2, real Drive block folder)
    07 Add 10s across a 100 - Practice sheet.pdf
    07 Add 10s across a 100 - Extra practice.pdf
    07 Add 10s across a 100 - No writing access cards.pdf
Lessons/Year 4/04 Autumn Block 4 - Multiplication and division A/09 11 times-table and division facts/   (G3)
    09 11 times-table and division facts - Practice sheet.pdf
    09 11 times-table and division facts - Extra practice.pdf
Lessons/Year 5/01 Autumn Block 1 - Place value/07 10, 100, 1,000, 10,000, 100,000 more or less/            (G4)
    07 10, 100, 1,000, 10,000, 100,000 more or less - Practice sheet.pdf
    07 10, 100, 1,000, 10,000, 100,000 more or less - Extra practice.pdf
Lessons/Year 6/07 Spring Block 2 - Algebra/01 1-step function machines/             (G5)
    01 1-step function machines - Practice sheet.pdf
    01 1-step function machines - Extra practice.pdf
Lessons/Year 2/90 Awsaj custom lessons/07 Compose and recompose shapes/             (G1 custom CCSS lesson #7)
Training/Assessments 2026-27/03 Grade 2/01 Place Value/G2 Place Value - Standard pre-assessment.pdf
Training/Assessments 2026-27/00 PK4/Rung assessments/PK Counting and Place Value rung - Pre-assessment.pdf
Intervention pathway/01 Counting and Place Value/03 Grade 1 rung/G1 Counting and Place Value rung - Steps and lessons.csv
```

## Check results
- **Unmapped blocks: none.** 97 distinct "Year N · Season Block K" footers, all in the map.
- **No WRM footer: 68 lessons** (64 "Custom CCSS lesson · #N", 4 "Custom end-of-year lesson", all filed in "90 Awsaj custom lessons"): K 4, G1 3, G2 14, G3 11, G4 16, G5 20. The 4 end-of-year lessons have no number, so they get 65 to 68 after the highest Year 6 custom number.
- Missing PDFs: none. Duplicate Drive names: none. Unsafe names: none.
- **Off-grade lessons (5)**, filed by the footer's Year with the grade added to the folder name, e.g. `Lessons/Year 3/06 Spring Block 3 - Fractions A/03 Understand the numerators of non-unit fractions (Grade 3)`: g2-doubling-and-halving (Year 2), g3-compare-and-order-non-unit-fractions, g3-fractions-on-a-number-line, g3-understand-the-numerators-of-non-unit-fractions (Year 3), g5-factors (Year 5).
- **Two lessons on one WRM step (9)**. Each still gets its own folder, but some look like footer slips or near-copies worth a look:
  - Year 1 Autumn Block 3 Step 2: k-sort-3-d-shapes and k-sort-3d-shapes (two lessons, almost the same title).
  - Year 2 Spring Block 1 Step 2: g1-count-money-notes-and-coins-us-dollars-cents and g1-count-money-pounds-notes-and-coins-us-dollars-cents.
  - Year 2 Spring Block 1 Step 6: g1-compare-amounts-of-money and g1-use-arrays (Use arrays is WRM Year 2 Spring Block 2, Multiplication and division; its footer looks wrong, as do the 5 and 10 times-table lessons in the same block).
  - Year 4 Summer Block 2 Step 1: g3-pounds-tens-ones-and-pence-us-dollars-cents and g3-write-money-using-decimals.
  - The other 5 are the off-grade pairs above (G1/G2 doubling and halving, three G2/G3 fractions, G4/G5 factors).
- Skipped on purpose (28 PDFs): the old place value pilot papers `pre.pdf`, `post.pdf` and keys in lessons/tests/ g1 to g5 place-value and k-place-value-within-50 / -100. They were replaced by the Standard, Priority and Essential unit assessments in the same folders.
- Longest Drive path is 287 characters (a G5 powers of 10 lesson). Fine on Drive; only a problem if someone syncs it to a Windows PC.

## Block folder guesses (flag every one)
Only Year 3's folders were seen on Drive; its 12 names in the map match them exactly (the checks confirm this). **The other 85 block folder names are guesses**: the WRM block title, numbered in year order (Reception 01 to 18, Year 1 01 to 14, Year 2 01 to 11, Year 4 01 to 14, Year 5 01 to 15, Year 6 01 to 13). All 85 carry `"status": "guess"` in drive_blocks.json. Weakest guesses (titles not in the lesson sources, taken from the lesson titles):
- Reception Autumn Block 4 "Circles and triangles" (sources name the theme "Light and dark"), Autumn Block 6 "Shapes with 4 sides", Spring Block 1 "Alive in 5!", Summer Block 1 "To 20 and beyond", Summer Block 2 "How many now" (the "?" is dropped), Summer Block 3 "Manipulate, compose and decompose", Summer Block 6 "Make connections".
- Year 1 Autumn Block 2 "Addition and subtraction within 10".
- Year 6 Autumn Block 2 "Four operations" (sources also say "Addition, subtraction, multiplication and division").
- WRM's own titles keep UK spelling ("Visualise, build and map") so they match the existing folders; our own names use US spelling.
- Year 3's Drive also has "00 Supporting Materials" and "13 Taskmaster"; nothing is filed there yet. The custom-lesson folder "90 Awsaj custom lessons" is new and also a guess.

## On other branches only (not on main, so not in the manifest)
- **Weekly quizzes**: 456 PDFs on `weekly-quiz-pilot` (Counting and Place Value, lessons/tests/quiz-cpv-*). Tried with `--root` on that branch: all 456 file into `Weekly quizzes/<Grade>/<Unit>/Week WNN/` with no gaps or duplicates. The papers-in-player brief says weekly quizzes become JSON only, so there may be no quiz PDFs to upload.
- **Warm-up, exit ticket and homework PDFs**: not built (warmup-audit has JSON and mockups only). The script already picks up `warmup.pdf`, `exit.pdf`, `homework.pdf` and their `-key.pdf` files in a lesson folder, and any other lesson PDF is filed and flagged.
- **Review (preskills) lessons**: 2 lessons on `preskills-pilot` (lessons/review-cpv-*). The script files them under `Intervention pathway/<Strand>/Review lessons/`.
- `paper-pilot` adds alternate sheets in lessons/_pp/ (pilot only, ignored).

## Not filed (on main, no agreed place)
- Master No writing access cards: lessons/cards/*.pdf (4 PDFs). Suggest `Lessons/<Year>/00 Supporting Materials`.
- PD quick guides: lessons/pd/guides/*.pdf (8 PDFs). Suggest a `Training` subfolder.
- Slides are web pages (the player), not PDFs, so they are not uploaded.

## Questions for Tim
1. **Grade to Year**: PK4 = Reception, K = Year 1, G1 = Year 2 ... G5 = Year 6, by each lesson's WRM footer. OK? Recommendation: yes; the 5 off-grade lessons stay in their WRM block with "(Grade N)" in the folder name.
2. **Block folder names**: 85 of 97 are guesses. Recommendation: before uploading, the coordinator lists the real block folders in each Year (read only), fixes drive_blocks.json, re-runs the script and the checks. Nothing new is made at block level.
3. **Lessons with no WRM step (68)**: new folder "90 Awsaj custom lessons" in each Year. Recommendation: yes; one clear folder beats guessing a block for each.
4. **Intervention pathway folder**: main has no pathway PDFs, so each rung folder gets a "Steps and lessons" list (CSV) pointing to the lesson folders, and the rung assessments sit in Training. Recommendation: also add Drive shortcuts to each rung's assessments in its rung folder, and upload weekly quizzes only if they stay as PDFs.

## Update: names that Windows can open (30 December 2026)

- Google Drive for desktop puts about 94 characters in front of each path, and Windows opens 260 at most. Lesson folder names are now cut at a word (48 characters or fewer), and a file inside a long folder is called "Lesson 07 - Homework.pdf". The longest whole path is 255.
- Three Grade 1 lessons (Use arrays, The 5 times-table, The 5 and 10 times-tables) name Spring Block 1 (Money) in their own label. They are filed in Spring Block 2 (Multiplication and division) through `lesson_fixes` in `drive_blocks.json`. The labels on the site are not changed.
- 13,308 files without the group packets.

## Update: one folder that works without the site (30 December 2026, evening)

Ana asked for the White Rose originals to stay in a folder of their own, and for a full copy that runs the curriculum apart from the site.
Everything now goes in a new folder, **Awsaj Math Curriculum 2026-27**, beside White Rose Maths Primary. This replaces the layout above.

- Lessons are filed by grade, unit and lesson. Units and their numbers come from the calendars (`home/sequence.json`), and lessons and assessments share the same unit folder names.
- New: a calendar workbook for each grade (every row names its folder), an index of every lesson and paper, Number Fluency packets (`drive_fluency.js`, 375), teacher guides and a Start here page.
- The site opens about 11,000 Drive files by their ids, including the handbooks, pacing guides and the 2 mapping sheets. Moving one keeps its link. Deleting one breaks it.
- The calendars name 6 domain assessments (K to Grade 5) that are only on the Drive, in "Elementary Math Standards and Assessments > 2025-2026 Math Assessments (K-5)". After the load, copy them to `04 Assessments/Domain assessments/` with the same names (`copy_on_drive` in `drive_blocks.json`).
- With the group packets: 18,092 files, 3.45 GB. Ana uploads them in the browser from 8 zip files. Part 1 makes the whole folder; parts 2 to 7 are one grade folder each and go inside its `02 Lessons`; part 8 is the folders 05 to 09 and goes inside the main folder. No part repeats a folder, because Drive's help page doesn't say what it does with a second folder of the same name.
- 31 December, after PR 652 (first January week is 4 to 7 January): only `01 Calendars and pacing` changed, so part 9 replaces that folder. The 6 "CCSS Build Lessons" lists (lessons still to be written) are left out now, because those lessons exist. The PD book is in `10 Teacher guides/Getting started`. After PR 656 (school calendar) that folder and 10 week cells of the PK4 rows in the index changed again. The total is 18,087 files.
- To make it all again: `drive_papers.js`, `drive_split.py`, `drive_fluency.js`, `drive_start.js`, then `drive_export.py --stage`, then `drive_zips.py`.
- The browser upload skipped 49 of the files, mostly large Lesson slides. Compare the Drive with `drive_manifest.csv` by folder and name after an upload. Those 49 were added afterwards.
