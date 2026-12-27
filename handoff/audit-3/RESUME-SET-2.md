# Audit 3 fixes, set 2: where it stands (27 Dec 2026, 22:10 UK)
Branch `claude/audit-3-fixes-2`, from main 073db93c (set 1 is live). No pull request yet. NOTHING here is live, and the owner must say yes again before it goes live. Work stopped because the week's Claude usage ran out: only the grade plans go on until he says carry on. Working files of the job are in `handoff/audit-3/set-2/`.

## The owner's answers (all 14)
1, 2 Harder stays as it is. 3 Every group always takes the strand retest and the domain test. 4 Intervention stops at the group's own grade, then moves to the grade level group: BUILD (pictures approved). Path words: Catch-up "Short version of each lesson, about 15 minutes" (1 or 2 grades behind), Short "Whole lessons, key ones only" (3 or more), Full after a step check that is not passed; step check required for 3 or more. 5 Google Forms score like the paper: Get scores, a level for each student under every standard, the total beside it; levels At Target 80%+, Approaching 60 to 79%, Emerging 59% or less on ALL test keys, Minimal help too; Forms for the Minimal help domain tests A and B. 6 One Essential lesson each for K.G.B.4 and 2.NBT.B.9. 7 Priority lessons before their test. 8 No mixed review; lessons to about week 35 or on to the end; from January this year (weeks 1 to 14 stay). PLAN FIRST, nothing goes in until his yes. 9 Swap the 4 strand questions above Grade 5. 10 Story sounds: later, not now. 11 Arabic key words: an Arabic speaker checks the list first; `set-2/arabic_apply.py` applies and undoes them, NOT applied. 12 Arabic word endings stay. 13 A broken player or a wrong homework answer stops a publish; the message names page, question and fault; mend what it finds. 14 "Tell time to the next hour" (address stays) and two Pre-K challenge pages say or build.

## Finished and committed before the helpers
D5 questions in Steps come where the answer is found (player/probsteps.js askEarly, askAt). D4 "Now find another way." (826). D8 661 goals, D6 245 questions (_kit/steps_ask). Hand-written tool endings D3: _kit/gaps/d61.js (434) and d62.js (234).

## In the last commit, as the disk was (half-done work, NOT second-read)
- Finished by a helper, its report was not read by the lead: Intervention cards (home/nextstep.js, teaching.js, catchstore.js, test next_step_paths_test.js); Get scores and Minimal help Forms (lessons/student/form-scores.js, minimal_tests/forms.py, tests form_scores_test.js); level words on the test keys, D28, the 4 strand swaps (_kit/score_levels.py; about 3,600 key files printed again); small site and player faults (section E, C3 title, US spelling of pathway titles); content faults (D15, D42, D43, C4, E22, Arabic list).
- STOPPED in the middle:
  1. Publish checks (_kit/before_publish.py, before_publish_test.py, player_check.js, homework_answers.py, true_sums.py, check_copies.py, both workflows). Unknown: does the clean site pass, how long it takes. `set-2/before_publish_test.yml.txt` (if there) is a check-only workflow. Do not merge the workflow change before a planted fault has stopped a test run.
  2. Papers, cards, printables (B18, D29, D21, D23, D24, D25, D27, E17, E20, E21). Some html may be changed with its PDF not printed again: compare times, or print every changed html again.
  3. Tool rows and steps (d61 to d68, kit/newrows.py, best_new_rows.json, marks.json, D1, D2, D32, E11, E12). Unknown: were d61 to d68 built into player/tk/gaps, and are the marks proven.

## Next
1. `git diff 073db93c --stat` and read each area above. 2. Print again any PDF older than its html (`set-2/reprint.sh`; cards.pdf loses its footer, see COMMON.md). 3. Checks: check_copies.py, build_assess_help.py --check, steps_ask.py --check, publish.py --write then --check, showmore_test.js, form tests, next_step tests, before_publish.py. 4. A second reader for each area. 5. Browser tests on GitHub on a check-only branch, before and after. 6. Draft pull request, before and after pictures, then ask "Should this set go live?". 7. The calendar plans go in only after the owner's yes: they change the page data in index.html (PACING), home/calendar.js (_kit/build_calendar.js) and home/sequence.json (home/build_sequence.js).
Tools without a browser: `set-2/gc.js` (tool steps of a gaps file as text), `set-2/shim.js` with `fake_playwright.js` (jsdom in place of playwright), `set-2/COMMON.md` (rules for helpers), `set-2/plan/` (the grade plans: spec files, pack and show scripts).

## January plans, second version (27 December, late evening)
The owner's words: "I don't want any of our changes to change the order we are doing things, I don't want our domain test order or unit orders ect to change." This replaces the first version (jan.json files, janplan.py, janshow.py), which put Operations before MAP. Do not use the first version.
- Use `set-2/plan/*.keep.json` (one a grade), made by `keep.py`, shown by `keepshow.py`, checked by `keepcheck.py`: the order of every domain test, strand test, unit test and lesson from the site is the same in all 21 lists.
- Grade 4, Grade 5 and Pre-K: no domain test moves. Grade 4 and Pre-K only lose the mixed review.
- Kindergarten: Measurement 16 or 17 to 18, Geometry 20 to 25, Operations 30 to 35. Grade 1: Measurement 19 to 23, Operations 25 to 35. Grade 2: Measurement 23 to 26, Geometry 27 or 28 to 31, Operations 31 to 35. Grade 3: Measurement 30 or 31 to 33, Geometry 32 to 35.
- MAP: the site has it in week 25 for Grade 1 and week 32 for Grade 4. The plans use week 30 for Grade 1 and leave Grade 4 as on the site.
- Lessons that the site repeats after the last domain test are left out (they were taught before).
- Nothing goes on the site without the owner's yes.

## Whole-year plans, weeks 1 to 38 (27 December, last version)
The owner's words: "But the plan should be fro weeks 1-38 as I want the coherent order and we will use for next year too".
- `set-2/plan/*.year.json`, made by `year.py`, shown by `yearshow.py`, checked by `yearcheck.py`. In all 21 lists the tests and lessons keep the site's order; only added lessons, and lessons the site taught after their domain test, are in new places.
- Domain test weeks, now to new: Kindergarten 10, 13, 16 or 17, 20, 30 to 11, 14, 19, 23, 35. Grade 1: 8, 14, 19, 25 to 10, 18, 26, 35. Grade 2: 9 or 10, 23, 27 or 28, 31 to 13, 27, 31, 35. Grade 3: 15, 16, 19, 30 or 31, 32 to 15, 16, 20, 32, 35. Grade 4: no change. Grade 5: 10, 16, 21, 26, 29 to 14, 20, 26, 29, 33. PK4 has no domain tests; the Term 1 assessment stays in week 15.
- MAP is in week 30 in every plan. The site shows it in week 25 for Grade 1 and week 32 for Grade 4.
- After the last test on purpose: Grade 1 Temperature (no standard) and, in Grade 5, the three Grade 6 lessons and four end-of-year lessons.
- `jan-change.json`: what classes would repeat or miss if this plan went on the site in January, in the middle of the year. Grade 5 is the worst: up to 15 repeated and 12 missed.
- The `*.keep.json` plans (weeks 1 to 14 as on the site, new from week 15) stay as the choice for this school year.
- Nothing goes on the site without the owner's yes.
