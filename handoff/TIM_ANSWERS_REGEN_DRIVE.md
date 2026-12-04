# Tim's answers: Regenerate engine and Drive export (4 Dec)

The same file is on branches `regen-engine` and `drive-export`. It answers the questions in `handoff/regen-engine/REPORT.md` and `handoff/drive-export/REPORT.md`.

## Regenerate
1. **Easier on a problem that is already the easiest kind** (for example ordering 3, 6, 9 in KG): **hide the Easier button** on that problem. Do not gray it out, and do not give another problem at the same level.
2. **Counting pictures:** use **the lessons' own objects** (pencils, fish, apples ...) from a checked picture set, not only counters, cubes, stars and balls.
3. **Matched problems:** **trust the matching rules** (`lessons/regen/coverage.py`) and turn the corner buttons on, with no review pass first. **Run an audit** of the matches (report first), and fix the wrong ones from it.

## Drive
4. **Year folders:** follow the folders that are already on Drive (Reception, Year 1 to Year 6), and **add the US grade in brackets** to the folders we create, for example "Year 2 (Grade 1)" style labels on new folders. Existing folders cannot be renamed.
5. **Block names:** before uploading, **read the real Block folder names** in each Year folder on Drive (read only), fix `lessons/_kit/drive_blocks.json`, then re-run `drive_export.py --check` and the unit checks.
6. **Lessons with no White Rose footer** (68): put them in a new **"90 Awsaj custom lessons"** folder in each Year folder.
7. **Intervention pathway folders:** yes, add **Drive shortcuts** to each one's assessments and keys. The files stay in Training/Assessments 2026-27.

## Rename "rung" across the site
Tim does not like "rung". The new name is based on the grade:
- **"Grade 3 Intervention"** for the folder or part (for example "Counting and Place Value > Grade 3 Intervention");
- **"Grade 3 Intervention assessment"** for its assessment.

Tim also suggested "Intervention Assessment 3"; the first form is recommended because a bare number is unclear. Rename it in everything teachers or students see: the site, pathway pages, assessments, keys, Drive folder names and reports. Code and file names can follow later. One person or session should do this, because other sessions own those files.
