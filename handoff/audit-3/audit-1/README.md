# Comprehensive audit, 25 December: shared rules for the five audit threads
Version: main 5fffb4e9a. Audit only, no site change. the owner's full prompt: first message of "Audit the whole site and curriculum".

## Who writes what
One file per part in findings/: `NN-name.md` (01 site, 02 grade level, 03 intervention, 04 slides, 05 steps, 06 show me, 07 tools, 08 fluency, 09 teacher support, 10 papers, 11 assessments), and whole-site checks: `timing.md`, `tests-work.md`, `qatar.md`, `speed.md`, `fast-finishers.md`. Save as you go.

## The same layout in every file, so scores join evenly
1. **What was checked**: in full by script / looked at by eye (count) / not checked.
2. **Scores**: a table with one row per area (Ease of use, Visual effectiveness, Teaching power, Curriculum coherence, Step by step explanations, ELL and SPED support, Math accuracy, Thinking and talk, Accessibility): score, reason with an example, what makes it a 5. Whole numbers only. "Not applicable" where it does not fit.
3. **Strengths to copy**.
4. **Findings**: table: ID (e.g. 04-07), what is wrong, where (lesson slug + slide, or URL), count site-wide, how counted, severity (serious / medium / small), second look (yes / no), screenshot file.
5. **Recommendations**: ID, change, who it helps, impact H/M/L, size S/M/L, depends on, what could go wrong, group (1 Fix now, 2 Quick win, 3 Bigger improvement, 4 New addition). At least one Large per part (or why not), with: why a small fix is not enough, first small version, steps, rough usage, how we know it worked, effect on files and storage.
6. **Remove, merge or simplify**.
7. **Worth rethinking**: the owner's own rules that may hurt learning (never listed as faults).

## Same scale
5 ready to teach from. 4 strong, small fixes only. 3 usable, teacher works around problems. 2 weak, likely to confuse. 1 wrong or unusable. A score is for the typical item in the sample, then lowered if a fault repeats: a serious fault in more than 1 in 10 items cannot score above 3. Any math error a student sees caps THAT ITEM's accuracy at 2; for the part, give the share of items with an error. Every serious fault needs a second look by a fresh reviewer who tries to prove it wrong.

## Settled facts
- Class period: the site's own plan says 45 minutes (index.html "Lesson flow (45 min)", lesson clock "/ 45 min"; 3 groups x 15). the owner has not confirmed.
- Not faults, the owner chose them: Base Ten first and one unbroken block per domain, Class echo shows the answer, short plain Class echo wording, Standard/Priority/Essential, no student data, no pop-up tips, no game look.
- Known, do not report as new: unclear quiz names and covered Assign buttons ("Name quizzes by their content"), Mastery Practice wording and charts (its thread).
- A fault seen while an animation is still moving is not a fault: wait and look again.

## Tools (tools/)
- lib.js: opens pages at board / Chromebook / iPad size, logs errors. Serve the repo on port 8123.
- rv2.js SLUG...: contact sheets of a lesson's slides (answers shown), Steps windows and paper, plus a text pack. About 40 s a lesson, 4 at once. Edit the paths at the top.
- ax.js: axe accessibility check. cnt.js: domains and lesson counts per grade and pacing.
- data/sample.json: 193 lessons, 2 per unit and 2 per strand, picked at random (seed 25). data/pacing.txt: whole teaching order. data/lessons.json: slides per part. data/story.json: story and reasoning problems per lesson (word match, so a guide only).
