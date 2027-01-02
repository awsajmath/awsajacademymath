# Second full audit, 26 December: rules for every audit thread
**For audit 3, `handoff/audit-3/README.md` comes first and wins where this file differs.** `old/`, `lists/features.md` and project memory named below are now `../audit-1/`, `../features-audit-2.md` and `../decisions.md`. Files marked "not in the repo" cannot be opened.

Lead: thread "Re-audit and grade the whole site". AUDIT ONLY: no site change, no pull request.
the owner, 26 Dec: "another full site audit testing and grading each part. Using the identical audit ... make sure to actually use the site as the basis of most of the audit ... covering every part and every lesson". And: "check all features that they work as they should, use the same categories".
VERSION: see VERSION.txt in this folder. If it is missing, the last updates are not live yet: read and prepare, do not test.

## Start here
1. Read `handoff/audit-3/audit-1/README.md` (the first audit's rules, layout and scale: they all still hold), the first audit's findings file for your part (`handoff/audit-3/audit-1/findings/`), `old/reasons.md` (the old score and reason for each area) and `old/recs.md` (recommendations 1 to 71). Project memory `comprehensive-audit.md` has what the owner decided since; the memory note named in `lists/features.md` says how each new feature should work.
2. `bash handoff/audit-3/tools/setup.sh "$(cat handoff/audit-3/audit-2/VERSION.txt)"` puts the PUBLISHED copy of that version at http://localhost:8123 (packed the way GitHub Pages gets it). `export NODE_PATH=$(npm root -g)`.
3. Use the site like a teacher: open pages, click, type, print, close. Read code only to explain or count a fault. Sizes: board 1920x1080 and HP or Chromebook 1366x768 (check every window at BOTH: all buttons in sight), iPad 1180x820.

## Who does what
| Thread | Lessons read whole | Parts and features | Findings files |
|---|---|---|---|
| 1 Pre-K, Kindergarten, Grade 1 | every pk-, k-, g1- (363) | part 2 pathway for these grades (F20, F21), F89 | 02a, 04a |
| 2 Grades 2 and 3 | every g2-, g3- (297) | part 2 for these grades, player features F25 to F40, F89, F91, F94 | 02b, 04b, player.md, hear-it.md |
| 3 Grades 4 and 5 | every g4-, g5- (292) | part 2 for these grades, F18, F34, F89, timing, fast finishers, all challenge problems joined | 02c, 04c, timing.md, fast-finishers.md, challenge.md |
| 4 Steps, Show me, tools | | parts 5, 6, 7: F41 to F49, F83, F84, F90, F92, F93, list of problems with no tool | 05, 06, 07, no-tool.md |
| 5 Intervention, tests, fluency, papers | | parts 3, 8, 10, 11: F22 to F24, F50 to F56, F62 to F81, do the tests work | 03, 08, 10, 11, tests-work.md |
| Lead | | parts 1 and 9 (F01 to F19, F57 to F61, F87, F88), Qatar, speed, live site, second look, report, mockups, classroom checklist | 01, 09, qatar.md, speed.md |

Everyone: F85 Feedback and F86 Help on the areas of your part.
Agent teams (the owner, 26 Dec: "Use agent teams for this"): split your lessons over helpers, about 20 to 25 lessons each, medium effort, 4 to 6 at a time. The thread itself checks a tenth of each helper's scores by eye, so that everyone scores alike. Make the contact sheets first: `LIST=file W=6 node rv3.js` needs about 9 seconds a lesson, in the background, about 100 lessons a run.

## Look closely at these (promised to the owner, 26 Dec)
1. The 1,706 challenge problems, one in You Do and one in Extra Practice: right answer, right level, can be started, really open. Readers judge both in every lesson (field `challenge`); thread 3 joins the counts.
2. The Arabic: words, sound, buttons, on slides and in the PDF view.
3. Answers hidden until Show answer, in every lesson, script over all and by eye in a sample.
4. Windows and buttons cut off at 1366 x 768.
5. A full list of problems with no tool: lesson, problem, why, and which tool would help.

## The scale and the nine areas are the same as before
Ease of use, Visual effectiveness, Teaching power, Curriculum coherence, Step by step explanations, ELL and SPED support, Math accuracy, Thinking and talk, Accessibility. Whole numbers 1 to 5, or "not applicable". A score is for the typical item, then lowered if a fault repeats: a serious fault in more than 1 in 10 items cannot score above 3. Any math error a student sees caps THAT ITEM's accuracy at 2. Do not raise a score to be kind, or because work was done: score what a teacher and a student meet today. The new score stands on its own evidence. Write it before you look at the old one, then say what moved it.

## What each findings file must hold (findings/NN-name.md, same names as last time)
1. What was checked: in full by script / by eye in the browser (count) / not checked.
2. Scores: area | old | new | why, with an example | what makes it a 5.
3. **Every old finding and recommendation of this part**: ID | fixed / partly / not fixed / the owner decided not to | what you saw now (open it again, do not trust a note that says it is done).
4. **Every feature of this part** from lists/features.md (and F13 feedback buttons and F82 interactive help on every area of your part): ID | works / works with a fault / broken | what you did, step by step, and what happened | nine area scores (one line, "n/a" allowed) | what would make it better.
5. Strengths to copy.
6. New findings: ID (26-NN-01 ...) | what is wrong | where (slug + slide or URL) | count site-wide | how counted | serious / medium / small | second look | screenshot.
7. Recommendations, new only: change | who it helps | impact H/M/L | size S/M/L | depends on | what could go wrong | group 1 Fix now, 2 Quick win, 3 Bigger improvement, 4 New addition. At least one large idea or one line on why none. Large ones need the full case (see the first README).
8. Remove, merge or simplify. 9. Worth rethinking (the owner's own rules that may hurt learning).
Save after every step, so nothing is lost if usage runs out.

## Not faults
- Everything under "Not faults" and "Settled facts" in the first README. Period = 45 minutes (the owner wrote it).
- the owner's choices: homework stays as it is (14 problems, 8 facts); Mastery stays as it is, for early finishers; no "Teach today" page; tools open in the Guide panel and the large window is only a pop-out; Intervention groups take both tests at the end of a domain; domain tests include every standard of the domain; the Guide's "Must say" view; no Arabic reader checks the Arabic, corrections come through "Arabic is wrong" in Feedback (the owner, 26 Dec), so check it with care: simple, right, no grammar endings; guided one-student strand page taken off; answers shown in Class echo; plain look, no games; no student data.
- The Base-ten blocks tool and the Must say view (Best tools, Show me and Class echo in it) were changed on 26 Dec, just before this audit. Grade the new look like everything else.
- Best tools that do not end on the answer ((not in the repo) tool-check/tools-to-fix.csv, 2,204 rows made by a script, some false alarms) are being fixed BEFORE this audit. Check that they are fixed: run the tool check on the audited version, open a sample, and report what is left as a finding.

## Checking faults
- Look again after the animation ends (Show answer needs 3.5 seconds) before you call a picture wrong.
- When you find a fault, search for the same one everywhere and give the count.
- Every serious fault gets a second look by a fresh reviewer who tries to prove it wrong. Write yes / no in the table.
- Helpers: medium effort, model Opus 5.6, higher only if the quality falls short, never max. Give each a narrow brief and a file to write to.
- Screenshots: shots/NN-short-name.png. Take the ones that will go into a before and after mockup at 2x size.

## Tools
rv3.js (contact sheets and words of whole lessons), one.js (one slide large, or its Steps: `node one.js SLUG SLIDE OUT.png answers steps:wedo-0`), lib.js (open pages at board / cb / ipad size), ax.js (accessibility scan), and the first audit's scripts in handoff/audit-3/audit-1/tools. 206 feature tests are in the repo (lessons/_kit/handoff/team/tests and others): run the ones for your features, and compare with the note in memory on which already failed.
