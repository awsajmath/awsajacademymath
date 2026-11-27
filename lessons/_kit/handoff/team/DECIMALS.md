# Decimals start where CCSS starts them, not where WRM does (Tim, 27 Nov). Branch dc1. Owner of decimal/percent content.
Tim: "decimals need to start both for lessons and also for assessment where they do in the CCSS not in WRM".
CCSS: G3 no decimals (fractions only; 3.NF). G4 decimal notation for tenths and hundredths only (4.NF.C.5-7:
fractions with denominators 10 and 100, decimal notation, compare to hundredths; 4.MD.A.2 money/measure word problems
may use decimals). G5 decimals to thousandths: read/write/compare/round (5.NBT.A.3-4), operations to hundredths
(5.NBT.B.7), powers of 10 (5.NBT.A.1-2). Percentages are G6 (6.RP.A.3c): not in K-G5.
Read lessons/HANDOFF.md, tests/unit_map.md (G3.NF.2, G3.NF.3 decimals; G4.NBT.4, G4.NF.3; G5.NBT.3 etc.).
1. `git fetch origin && git checkout -B dc1 origin/drafts-w09`.
2. Audit every lesson (built or only on the calendar) with decimals or percentages, PK-G5 (lessons.LESSONS, the
   site's units/calendar data in index.html and schedule data, grep the defs). Table: lesson, grade, week, content,
   CCSS grade of that content, action.
3. Actions (decided as recommended unless the audit shows a reason not to; write the reason):
   - G3: decimal lessons leave the G3 calendar and lessons (G3.NF.2, G3.NF.3 units). Fill the freed weeks with G3
     CCSS content that needs time (fraction gaps 3.NF, measurement/area 3.MD, multiplication fluency 3.OA; use
     tests/gaps_by_lesson.md and coverage.json "not covered" items). Keep the removed lessons' files (not linked) so
     nothing is lost. G3 warm-ups/practice/Extra Practice/exit: no decimals.
   - G4: decimals only as tenths and hundredths, introduced from fractions with denominators 10 and 100, money and
     measure. Thousandths and decimal operations beyond 4.NF.C move to G5. Percent lessons leave G4.
   - G5: add/keep the 5.NBT decimal lessons (thousandths, compare, round, +-x/ to hundredths, powers of 10), making
     sure what G4 no longer teaches is taught here. Percent lessons leave G5 (keep files, not linked) unless a CCSS
     G5 standard needs them (none does).
   - Warm-ups and practice in every grade must not use decimals before the grade CCSS introduces them.
4. Update everything that refers to these: lesson defs (lessons/_kit/defs), calendar/units on the site (use the
   existing patch scripts: patch_site_lessons.py etc.; index.html data is encoded, decode/replace/re-encode as the
   existing scripts do), tests/unit_map.json/.md (re-run build_unit_map.py if possible), and
   tests/UNIT_TEST_DESIGN.md (decimals ladder starts at G4; no G3 decimal tests).
5. Re-render changed lessons (render_site.py), audit 0 missing, check_layout 0 FAIL.
6. Merge origin/drafts-w09 into dc1 often (other sessions edit lessons). Commit and push dc1 often. Never commit
   lessons/index.json. Messages end with: Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
7. Write qa/DECIMALS_CHANGES.md: the audit table + every change made + anything for Tim to decide. Report briefly.
