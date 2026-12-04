# Warm-up review and fix brief (one grade per agent)

Repo: /home/claude/awsajacademymath (branch drafts-w09). Lesson sources: lessons/_kit/defs/*.py (one lesson per file, `L = dict(...)`), plus lessons/_kit/lessons.py, which holds two sample lessons (G1 Recognise tens and ones, G4 Multiples). Files starting with `_` are shared helpers: do not edit them.

The teacher (a Grade 5 teacher and curriculum coordinator, Awsaj Academy, Doha) asked: "make sure the warmup problems are truly different from the domains and high quality". The spec says: Warm-up = review of EARLIER skills in 4 rotating domains (not today's lesson), ★ easier side and ★★ harder side.

## Your inputs
- warm_<GRADE>.json in this folder: every lesson of your grade, in week order, with id, title, CCSS, I can, the "Check" (prereq) items, its source file, warm_domains and the 4 warm-up rows (low = ★ Try this, high = ★★ Challenge; q is the sheet text with pictures shown as [picture], slide is the slide text, a the answer).
- pacing_<GRADE>.txt: the grade's weekly pacing (lesson names and CCSS per week). A skill is "earlier" if it was taught in an earlier week this year or in an earlier grade.

## The rules each lesson's warm-up must meet
1. Four rows, four DIFFERENT warm domains, each a real strand of math (for example Number/place value, Addition and subtraction, Multiplication and division, Fractions, Measurement, Time, Money, Data, Geometry/Shapes). No two rows from the same strand under different names (for example "Times" and "Multiples" are the same strand; "Operations" and "Add" overlap).
2. Not today's lesson: no row may practice the lesson's own skill, its CCSS cluster (for example 4.OA.B for a multiples lesson), or the skill the I Do / We Do / You Do directly build on in this lesson (that is what the "Check" items are for). Also avoid the lesson's CCSS DOMAIN altogether where the grade has 4 other strands to draw from. Kindergarten: CC, OA, NBT, MD, G. Grade 1 has only OA, NBT, MD, G, so for Grade 1 split MD into length/height, time, and data, and keep only the row that is clearly NOT today's topic.
   Example of a failure: G4 Multiples has "5 + 5 + 5" and "4 × 6" (that is the times tables the lesson uses). G5 Factors rotating "times, divide, multiples, place value" (three of four are factor work).
3. Earlier skills: each row reviews something taught earlier (earlier weeks of this grade, or the grade below). Nothing from a later week or a later grade.
4. Grade-appropriate quality: the ★ side is accessible (about one grade below or early this year) but not babyish (for example "40 + 10" is too easy for Grade 4). The ★★ side is the SAME domain as its ★ partner but clearly harder (bigger numbers, a step more, reasoning). Each item is quick (under 1 minute), has one clear answer, and the answer in `a` is correct.
5. Rotation across the grade: neighbouring lessons in the same week should not have identical warm-ups. Vary the numbers and the contexts across lessons.
6. House rules: no pig-related words (pig, hog, ham, pork, lard, sow, bacon); US money ($ and cents); no em dashes (use commas, colons or periods); plain words for English learners; contexts fit a school in Qatar.
7. Consistency: the `slide` text must say the same thing as `q`. The lesson's guide must match: the "Warm-up" guide entry ("Rotate: a, b, c, d.") must list the new domains in order, and `warm_guide` (tier2 etc.) must not mention a problem that no longer exists. `warm_domains` must match the rows.

## What to do
1. Read WARM_BRIEF.md (this file), your warm_<GRADE>.json and pacing_<GRADE>.txt, and look at two or three of your defs files to see the exact format of `warm=[...]` rows (each row is {"low": {...}, "high": {...}} with q / a / slide; pictures use helpers from svg.py or the file's own helpers; reuse what the file already imports).
2. Judge every lesson against rules 1 to 7. Keep rows that already pass. Replace only rows (and their domain labels) that fail.
3. Edit the defs file for each failing lesson: the warm rows, warm_domains, the guide "Warm-up" Rotate line and warm_guide where needed. Keep the same HTML patterns the file already uses for boxes (`<span class="box sm"></span>`, `<p class="big">`), and keep text short so page 1 still fits: do not make a warm-up row taller than the one it replaces (no new big pictures; a simple inline SVG is fine if the row had one).
   lessons.py: only the G1 and G4 agents touch it, each only its own sample's block. Re-read the file right before each edit and keep edits small.
4. Check your work: `cd /home/claude/awsajacademymath/lessons/_kit && python3 -c "import lessons; print(len(lessons.LESSONS))"` must print 123 with no "skipped defs" line. Then run `python3 /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/mined/audit.py` from lessons/_kit if it runs; it must end with "problems missing something: 0". Recompute every answer you wrote.
5. Do NOT run render_site.py, drafts.sh, git commands, or anything that writes outside your grade's defs files (and your block of lessons.py). No browsers. Do not touch other grades' files.
6. Write your report to warm_<GRADE>_report.md in this folder: for each lesson, PASS (kept) or FIXED, and for FIXED the old and new domains and a one-line reason per replaced row. Finish with a count: lessons checked, lessons fixed, rows replaced. Mention anything you could not fix and why.

Your final message: the report's summary counts and anything you could not fix. Do not message anyone else.
