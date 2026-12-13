# Mockup brief: wiring the rebuilt assessments into the site

Mockups only. Do NOT edit `index.html`, `lessons/tests/assess.js`, `lessons/tests/assess.css`, `lessons/intervention/pathway.js` or any site file. Everything you make goes in `handoff/mockups/assess-wiring/` (HTML sources in `src/`, PNGs at the folder top level).

## How to render (no browser in this environment)
- There is no Chromium here, and installing one is not allowed. Build each mockup as **static HTML + CSS** and render it with
  `python3 handoff/mockups/assess-wiring/src/render.py <in.html> <out.png> <width_px>` (run from the repo root).
  It uses WeasyPrint, then pdftoppm at 192 dpi, so the PNG is 2x (the same as deviceScaleFactor 2). The page height fits the content.
- WeasyPrint runs no JavaScript. Write the markup by hand. Use flexbox or grids with explicit `grid-template-columns`
  (`repeat(auto-fit, ...)` does not work). `place-items` on tiny circles is unreliable: center circle numbers with
  `display:inline-block; text-align:center; line-height:<height>px`.
- Link the site's real CSS so "before" looks like today: `home/fonts.css` (Archivo), `home/lessonlist.css`, `lessons/tests/assess.css`,
  with absolute paths, for example `/home/claude/awsajacademymath/home/lessonlist.css`. Site colors: `--bg #FBF7EF`, `--ink #1A1614`,
  `--ink-2 #3B322A`, `--paper #fff`, `--line #E5DED1`. Assessment colors in assess.css: violet strand `#6B4FBB`, teal unit/rung `#0F7C7A`, red STOP `#B3261E`.
- **Each mockup is ONE PNG with "Before (today)" on the left and "After (proposed)" on the right, side by side**, each column headed in large
  type, about 1300 to 1500 px wide per column (so the PNG is about 2800 px wide at 1x). Under the two columns, a short "What changes" list
  (3 to 6 lines, plain words). If you make options (A/B/C) for one question, make one PNG per option, each with the same Before.
- Look at every PNG you make (Read tool) and fix overlaps, clipped text and bad wraps before you finish.

## Tim's rules for wording and look
- Plain words for ELL and SPED teachers. Never "test", "intervention" or "reteach" on a student page (teacher pages may say "assessment").
  Say "assessment", "placement check", "step check", "weekly quiz", "domain exam". Use "instructional assistant", not TA. No em dashes anywhere.
  US spelling. Money is Qatari riyals. Uncluttered, big touch targets (44 px), no hover tooltips (a small "?" help button is fine).
- The site today shows every assessment as a step in a strip: number badge, WHEN (caps), WHAT, then buttons (filled = paper, outline = key,
  plus "Slides" / "Key slides"). Keep that family look; extend it rather than inventing a new style.

## Today's site (Before), read from the code
- **Pacing timeline** (`index.html`, function around line 940 to 1100): a teacher picks a grade and a domain block (D1, D2, ...). The page shows
  1. an **At a glance** grid: rows "Weeks" (W12, W13, ...), "Lessons" (one square per lesson), "Units" (one bar per unit), "Assessments"
     (buttons in place: "Strand" + "Pre" where a unit starts, "Post" where it ends, and a red "CCSS" column after the last lesson for the domain exam);
  2. a **week-by-week list**: each week has a rail (W12) and items. Where a unit starts there is a unit card (`ll-ub`) with
     "Unit 1 of 3 starts", the unit name, "4 lessons · W12 to W13", a Checklist button, and a strip: (1) BEFORE THE UNIT, Strand assessment,
     Form A / Form B; (2) FIRST DAY · W12, Unit pre-assessment + Key. Then lesson rows (`ll-ls`: title, "Unit: Fractions A · 5.NF.A.1",
     buttons Slides / Sheet / Print / Group / HW). Where a unit ends: a STOP card (`ll-ue`), (3) LAST DAY · STOP, "End of Unit: Fractions A.
     Unit post-assessment" + Key. The domain exam ("CCSS assessment") is a link to a Google Drive file, shown only in the glance grid and the checklist.
  3. A "When to give the assessments" box (Grade level pathway: Day 1 unit pre in the student's pacing version; last day unit post and,
     at the end of the domain, the CCSS assessment. Intervention pathway: Day 1 strand assessment then rung pre; last day rung post).
  The class's pacing (Standard, Priority or Essential) is chosen in My class; the page shows that pacing only.
- **Strand ladder page** (`lessons/intervention/pathway.js`, `lessons/intervention/<strand>/`): one page per strand (8 strands). At the top a
  "Start · Before each unit" card: Strand assessment, Form A / Form B, "Alternate the forms from unit to unit". Then one card per grade rung
  (PK4 to Grade 5), each with "Grade rung 3 of 7 · First day to Last day", the grade name, "12 lessons · 5 critical + 2 connections",
  a strip (2) FIRST DAY, Rung pre-assessment + Key, a fold "12 lessons, open to see them, in order", and at the bottom
  (3) LAST DAY · STOP, Rung post-assessment + Key. A "More assessments" fold lists grade level unit pre/post.
- Weekly quizzes are not on the site at all. The rung "After B" form exists as a file but no button shows it.
- **Bug to show:** the Grade 4 and Grade 5 rungs of Fractions, Decimals and Percentages have TWO step checks each
  (Fractions: `rung-fractions-decimals-percentages-g4`; Decimals and Percents: `rung-decimals-percents-g4`, same for G5). pathway.js only
  finds the Fractions one, because the Decimals and Percents files are filed under the strand id `decimals-percents`, which is not a strand on
  the pathway. So today the Decimals and Percents step checks never show.

## What exists now (After), Tim's final decisions
1. **Domain exam**, one per domain per grade (K to G5), the same paper for all pacings, items flagged S/P/E. **Pre on day 1 of the domain block**,
   **post at the end of the block**. Files `lessons/tests/domain-g5-nf/pre.pdf`, `pre-key.pdf`, `post.pdf`, `post-key.pdf`. (PK keeps its White Rose block tests.)
   Operations and Algebra in G3 to G5 is taught in two blocks: one exam, its post in the second block (W30 in G3, W32 in G4, W30 in G5).
2. **Unit pre-assessment and post-assessment**, per pacing (Standard, Priority, Essential). **The unit pre comes on day 2** (the domain exam pre takes day 1).
   The pre has **Part 1** (the unit's 2 to 4 key skills, starting 3 grades below and climbing, stop after 2 grades missed in a row; whole class on paper
   from G2 up, a small-group read-aloud for PK to G1) and **Part 2** (the unit's lessons for that pacing). Post at the unit's last day.
3. **Weekly quiz**, per pacing: title "Week N quiz", 1 question per new lesson that week plus a 2-question Review from lessons taught 1, 2 and 4 weeks
   earlier. Given at the end of each teaching week. Approved look already; this job is only WHERE it shows.
4. **Pathway review-day quiz**: on the pathway, on each week's review day, the week's 3 new lessons with 2 questions each.
5. **Placement check** (was "strand assessment"), 8 strands, Form A and Form B. **Given once per strand, at the first domain block that uses that strand**
   (not before every unit any more). Placement is per domain. A student 3 or more grades below generally goes to the pathway (the teacher decides);
   a student rejoins grade level when within 2 grades.
6. **Step checks** (was "rung assessment"), one per grade rung: **Before** (first day of the rung), **After A** (last day), and **After B**
   (only for a student who missed: redo only the missed key skills, then take Form B). **Exit bar: 80% overall AND every key skill passed (at least 1 of 2 right).**
   Each has a key and an exit-bar tally sheet. Files: `rung-pre.pdf` (Before), `rung-post.pdf` (After A), `rung-postb.pdf` (After B), each with `-key.pdf`.
7. CCSS codes are on every problem and every key (nothing to wire, but a link label can say "with CCSS").
8. Later, after domain exams are live, the UK termly and end-of-year papers K-5 may be retired (Tim decides). Not part of these mockups.

Every paper also opens as Slides (one question per slide) and its key as Key slides, and has a Print button; keep those.

## Realistic sample data
`src/sample_g5_nf.json`: Grade 5, block D3 "Number & Operations: Fractions", W12 to W17, lessons per week for Standard, Priority and Essential,
with unit names (Fractions A, Fractions B, Fractions and Decimals). W17 ends with the domain exam. Use it for the pacing timeline mockups.
For the pathway page use Fractions, Decimals and Percentages: rungs K, G1, G2, G3, G4 (51 steps), G5 (40 steps).
