# Whole-site check: do the tests work? (the part that needs no browser)

Version 6b2c26af. Every script ran in a scratch copy, at most 2 at a time, 150 seconds each. Nothing in the audited copy changed.

**Score: 3 out of 5.** The copy check is strong and it does stop a publish. But a wrong slide, a wrong homework answer and a broken player all pass every check that can stop a publish (tried below), the slide check reaches about 1 in 14 of its waiting lessons in each run, and one check that nobody runs has been red since the Extra Practice reorder: on 52 Catch-up lessons the board and the paper show different problems.

## 1. The tests there are

| Group | Files | Need a browser | No browser |
|---|---|---|---|
| lessons/_kit/handoff/team/tests (.js and .py) | 243 | 216 (197 of the 199 `_test.js` files) | 27 |
| Checks and tests elsewhere in lessons/_kit, with their helper modules | 77 | 13 | 64 |
| Total | 320 | **229: not run, neither passed nor failed** | 91 |

"Need a browser" includes a few scans and helpers that open pages. `slide_check_test.js` needs a browser for one lesson; its rules part ran (52 passed). I also ran the `--check` switch of 45 or so builders, the Regenerate tests, the Guide check and the tracker test. 64 of the 91 is not all tests: about 30 are builders or modules with nothing to run.

## 2. What happened (109 different runs)

| Result | Runs |
|---|---|
| Ended clean (exit 0) | 62 |
| Ended with a fault (exit 1) | 33 |
| Could not be judged here | 14 |

The 14: no browser on this computer (check_nfpages_a, b, c, test_tool_looks, test_mockups); a Python library is missing (margin_scan, check_layout, render_strand_test and render_test check-only, name_fit, fix_box_words, quiz_names); us_math_words passed 150 seconds; warmup/verify is a module, not a test.

Strong passes, worth trusting:

| Check | Result |
|---|---|
| check_copies --check | 24,602 problems and 10,682 test questions, 0 differ |
| check_copies_test | 400 of 400 swaps found |
| mixed_review_check | 1,104 answers worked out again, 0 faults |
| showmore_test | 2,092 passed, 0 failed |
| regen_test | 7,451,295 checks passed, 0 failed |
| strands_test (20 runs a kind, not the full 60) | exit 0 |
| Number Fluency: facts, extra skills, Number of the Day, print, repeats, written | 0 wrong answers |
| mw4k steps and own steps | 45,530 problems, 0 wrong |
| extra_order, extra_new, extra_numbers, steps_ask, homework_steps, exit_corrections, build_assess_help | 0 faults |
| publish.py --check | pass: 16,808 of 19,000 files, 0.831 of 1 GB |

## 3. Every run that ended with a fault: is the site wrong or the test?

**The site is wrong**

| Check | What it says | Proof and severity |
|---|---|---|
| check_catchup | 71 wrong: 60 problems in 52 lessons, and 11 three-star problems in a check | **Serious.** See fault 1 |
| fix_test_keys --check | 12 files (6 keys and their items lists) | Small. The key says 6/7 and should also say 2/7 × 3 = 6/7. The answers are right |
| key_actions --check | 12 domain keys have an old "Recommended action" table (G1 OA, G3 NBT, G3 NF, G4 NF, G5 NF, K MD, both versions) | Medium. I could not print the new table here, so I did not see how far the old one is off |
| key_rings --check | rings.json is behind on 14 questions in 10 papers | Small. The player then finds the choice from the answer word |
| explain_papers --check | 26 of 469 printed "explain" problems have no sentence start, or another one than the slide | Small |
| talk_first --check | 142: 138 are mixed review days (no Talk first there). 4 real: g4-multiples-of-10-100-and-1000, g5-division-using-factors, g5-find-a-percent-of-a-number-with-a-percent-bar, g5-percentage-of-an-amount-multi-step | Small |
| check_nf_today | 6 lessons: today's fluency uses a fact of the exit ticket (such as 19 ÷ 5) | Small |
| fix_paper_answers | 2 warm-ups (G4 add fractions, same denominator): "3 fifths (3/5)" goes in a box that already has "fifths" after it | Small |
| final_audit_fixes, exchange_words, fit_letter_boxes, unique_ids, wordcards | 4 pages, 6 lines, 1 cut letter box, 2 slides with a repeated id, units.json is old | Small |
| hearit lines and problems --check | 7 and 155 sound lists out of date, 0 sounds missing, 2 lines have no Arabic | Small |
| cards_complete_check (exit 0, but it lists faults) | 67 of 513 lessons: a choice of a No-writing card is not in the lesson's cards.pdf | Medium. See fault 5 |

**The builder and the page do not agree**

| Check | What it says |
|---|---|
| add_keys --check | 1 page: k-subtract-ones-using-number-bonds, Extra Practice You Do 6. The page is right ("The ones are the same in both facts"). The builder still makes "The same 3 numbers go in both facts", which is false for 8 − 5 = 3 and 18 − 5 = 13. The next run of add_keys puts the false sentence back on the key |

**The test is wrong or old**

| Check | Why |
|---|---|
| cards_test (68) | Old. It looks for problems of 4 December that were changed since |
| checker_test | Old. It opens g1-position-and-direction, which is gone |
| check_choice_agree (1,084) | 1,016 are domain papers with another file name. The "other question" ones come from Part 1 questions it does not count. I matched all 10,682 questions with their paper by number: 10,654 match, 28 differ only by a sign such as ½ or >. 44 keys have no ring but print the answer in words |
| check_choice_agree --papers (10) | It allows one ring. "6 and 15" and "2, 4, 8" are right, and the player's own code reads lists |
| check_prompt_text (540) | It wants the numbers twice ("8, 10, 12," is printed once and complete) or cannot read a drawn fraction. I read one lesson's lines and the pattern of the rest |
| check_guide3 (5,019) | Mostly style limits now passed (16 words, one sentence). It has 1,447 "answer" lines; I read about 10 and all were right examples, not wrong answers |
| fix_box_sums (6) | It reads 12 ÷ 5 = 2 2/5 as 12 ÷ 5 = 2 |
| check_answer_boxes (exit 0, 48 worst lines) | I opened 7 lessons: all right. Open problems and split answers confuse it |
| check_decimals | Percent bar lesson (a planned lesson), and drawing numbers such as 206.0 in 3 review days |
| check_number_fluency | 0 wrong. 2 facts about faces and vertices it cannot work out (6 and 8, both right) |
| strand_check (44) | 42 say a unit is not on the old Strand Map |
| strands/coverage_check, drive_export_test, clip_test | Old maps and lists: they do not know the 138 review days or the moved lessons |
| us_words | "Go round the outside", "all round" and "hop": style only |
| audit_answers, key_plan_scan, minimal_tests | 1 double box, 6 taller key titles, 1 question that is the same in A and B |

About 14 of the 33 red runs are only the test. A person who runs them cannot tell the real alarm from the old ones.

## 4. What stops a publish, what only reports, what never runs

| Check | When | Stops a publish? |
|---|---|---|
| publish.py --check (file count, size, old packed files, conflict marks) | Every push, Cloudflare | **Yes, on Cloudflare.** The GitHub Pages workflow does not run it (its --stage step only stops on conflict marks) |
| Copy check | Every push, both sites | **Yes, both** |
| Tool check | Every push, changed lessons only, 8 minutes | No. It takes a bad tool off the live lesson. If the check itself fails, the site goes live unchecked |
| Answer slide check | Every push, in its own run | No. It starts with or after the publish and only writes a note in the run. Twice on 27 December it noted new faults (3, then 1), and the site was already live |
| The 229 browser tests and all the other checks above | Never by a machine | No. The notes name one, menus_test, to run by hand before a deploy |

There is no check when a pull request is opened. Everything runs only after the merge.

**The slide check cannot keep up.** At this version 815 of 1,090 lessons wait to be read (`slide_check.js --changed`). It has 12 minutes and its own note says all lessons take about 4 hours, so one run reads about 1 in 14 of them. It also never saves what it read, so the next run starts from the same 815. In 68 changed pages that I compared, the slides were word for word the same: only tool data had changed. So tool work fills the list and hides real slide changes. This does not mean that 815 lessons have faults. Also, a change in the player's own code does not put any lesson on the list.

**6,064 lines wait in the tool list** (handoff/tool-check/to-fix.csv): 3,166 tools stay on with the note "a script cannot tell, read it". No tool known to end wrong is on a lesson.

## 5. Four faults put in on purpose

I put 4 faults in the scratch copy, packed it, and ran the two checks that can stop a publish.

| Fault | Found? |
|---|---|
| Test question answer 782 changed to 789 | **Yes**, the copy check stops it |
| Slide answer box 22 changed to 23 (g1-add-across-a-10) | No |
| Homework answer 9 changed to 10 (g2-divide-by-3) | No |
| The main player file broken so that no lesson opens | No. publish.py --check passed too. The script squeeze would probably fail (not run), and the workflow says to publish the plain files then |
| (Swaps of whole problems, by the site's own test) | Yes, 400 of 400 |

The slide fault could be seen by the slide check later, if that lesson is reached. The broken player would also show there, after it is live.

## 6. Faults

1. **Serious. Catch-up lessons: the board and the paper show different problems.** 52 of 236 Catch-up lessons, 60 places (40 in the 2 question check, 20 in the problems). Example, g1-add-across-a-10, Check 2: the board shows 18 + 4 = 22, the paper asks 5 + 6 = 10 + __ . g1-count-objects-to-100-by-making-10s: the board shows 46 cubes, the paper asks for groups of 10 in 32. The check decides "Pass" or "Not yet". Cause: Extra Practice was put in a new star order, and lessons/intervention/catchup.json still counts slides in the old order. The player finds the slide by its place and the paper finds it by its key. I compared the words of 3 lessons myself; the site's own check gives the other 49 and I listed both answers for all 60. In 11 more places the check question is a three-star challenge.
2. **Serious gap. A broken player goes live.** No check that can stop a publish opens a single page or reads the script for errors.
3. **Medium. A wrong homework or warm-up answer has no check.** The copy check reads slides, sheets, keys, Steps, Guide, tests and tools, not the papers' own answers.
4. **Medium. The slide check reads about 1 in 14 of what waits, after the site is live, and saves nothing.**
5. **Medium. 67 of 513 No-writing card files lack a card the lesson now asks for** (g1-numbers-to-20 asks for "eight, eighty, eighteen"; none is in its cards.pdf). I checked 5 by hand.
6. **Medium. About 14 checks are out of date and always red**, so nobody sees the real alarm. Fault 1 is the proof.
7. **Small. add_keys will bring a false sentence back** (section 3).

## 7. Most useful first

1. Run `check_catchup.py --write`, read the 60 places, and let the publish stop when check_catchup fails.
2. Before a publish, open one lesson and the home page, and stop if they do not open.
3. Let the slide check look at slides only, not at tool data, and save what it read.
4. Work out homework and warm-up answers again by machine where the sum is plain.
5. Put the good no-browser checks (about 25 that are clean today) in one command, and retire the old ones.

## Not checked

The 229 browser tests. The 14 runs in section 2. The full 60 runs of strands_test. The new "Recommended action" tables. Most of the 5,019 Guide lines and the 540 paper lines. The links from slides to sheets: links_land_scan lists 321 of 18,739 that may hold words of a neighbour problem, and I did not open them.
