# M14: Rounding Steps teach the rule (mockup D) - status

Branch `m14-build` (not pushed). Tim locked in mockup D on 8 Dec (`handoff/mockups/rounding/D3.png`, `D4.png`).

## What a rounding problem's Steps do now
18 Dec: this mountain run now serves papers, assessment keys and any problem with no Write it entry. Every lesson problem the L6
rounding template claims has a Write it entry (halfway steps, number line alone); see handoff/L5/STATUS.md "No rhyme".
Code: `lessons/player/probsteps.js` (`rpTasks`, `rpItem`, `roundModel`, `drawRound`, `decideHTML`), `probsteps.css`.
- Full screen Steps (like the mockup), goal line "We find: 27 to the nearest 10", one step per Next, earlier steps grey.
- Picture: the number written large, the place we round to circled (blue, "round this"), the digit next to it underlined
  (orange, "decider"); the rule card "5 or more: round up." / "4 or less: it stays." (Tim, 18 Dec: no rhyme; was a rhyme card before); the Rounding mountain
  (0 to 4 rest, 5 to 9 roll over), the decider's ball on it from the decide step.
- Step 1 circle the place; step 2 underline the decider; step 3 "You decide: is 7 Rest or Up?" with Rest and Up buttons
  (Yes! / Look again, kept until Start over); step 4 "7 is 5 or more: Up! 2 tens rolls up to 3 tens." with C's place
  value chart (the number, then the new row; the digits after it are empty dashed boxes); step 5 "Every digit after it
  turns to 0. So 27 rounds to 30." (the zeros fill, the answer box fills, the number line's jump to the answer turns
  green), and the Why pill "Check on the number line: 27 is nearer 30 than 20." Both ways are shown.
- 9 rolling up exchanges ("9 tens rolls up to 10 tens: exchange 10 tens for 1 hundred"); decimals drop the zeros
  ("5.50, so 5.5"); money "QR 6 and 55 dh" rounds to the riyal; 10,000, 100,000 and 1,000,000 work.
- Several numbers ("Round each number ...", "64,500 → □ 185,000 → □") or one number to several places ("to the nearest
  10: □ to the nearest 100: □"): the first number gets all 5 steps, each next one 3 (circle and underline, decide, roll
  and check); each box fills at its own number's last step.
- Routing at the source: every rounding problem goes to this model whatever its Steps came from (paper steps 976, lesson
  guide 183, engine 97). Problems with no steps of their own now get them from their own numbers (65), instead of a
  worked example of another problem (the G3 You Do rows used to show "Round 88"). An engine answer that was wrong
  ("Round 728 to the nearest 10" answered 10) is replaced by the answer the steps find, checked against the page's key.
- Assessments: rounding questions get Steps in the key view only (the student view has no answer, so no Steps).
- No PDFs re-printed (Steps is on screen).

## Counts (handoff/rounding-steps/LIST.md)
1,471 rounding problems found (lessons, papers, assessment keys); 1,333 routed to the new model, 1,333 pass the script
check (answer equals the problem's own, nothing early, nothing overflows at 1366 x 768). Before: 1,127 used the old
number-line model. 138 not routed, all other shapes of task: estimate a sum or difference (61), which numbers round to a
number (41), true / false or explain (24), several places with given parts (5), other (7); 19 of them have no Steps.

## Tests (port 8794, one at a time)
| Test | Result |
|---|---|
| rounding_steps (new) | 351 passed, 0 failed |
| probsteps / probsteps2 / probsteps3 | 279/0, 74/0, 66/0 |
| menus, lessonlist, paper_player, papers_land, home, guide_tabs, simplify_guide, fullscreen_link, station_timer, regen_buttons, intervention_look, draw_tools, sequence_timeline, bigview, textsize, partdots, fb2_feedback, tools_replace, no_tool_tips | all 0 failed |
| slide_fit3 | 110 passed, 3 failed: the same 3 fail on origin/main (g1-four-operations-with-mass slide 9, the warm-up picture row) |
| check_guide3.py, escape_scan_test.py, publish.py --check | 0 failures, 0 failed, OK |
| rounding scan (1,219 pages) | 1,333 routed, 1,333 pass, 0 fail; 6 legacy assessment key PDFs (g3/g4/g5-place-value pre-key, post-key) do not open in the paper player on main either |

New: `rounding_steps_test.js` (351 checks), `rounding_scan.js` + `rounding_list.py` (the
full scan and LIST.md).

## Questions for Tim
1. Mockup D shows 9 | 0 at step 4. To keep "never show the answer before the last step", step 4 shows the rolled digit
   (9) with the digits after it as empty dashed boxes; the 0s fill on step 5. OK?
2. Should Next wait until a student taps Rest or Up? Now the buttons answer (Yes / Look again) but Next still works.
3. The 138 other rounding tasks (estimate first, which numbers round to X, true / false) keep their Steps. Give them the
   rhyme and mountain too (for example on each number checked)?
4. Several numbers: full 5 steps for the first, 3 for each next one. OK, or 5 each?

## Pictures for Tim
`/mnt/project-files/m-jobs/m14-after/`: m14-g3-round-to-10-decide.png, m14-g3-round-to-10-last.png,
m14-g4-round-to-1000.png, m14-g4-round-to-1000-rollup.png, m14-g5-decimal-tenth.png, m14-g5-decimal-decide.png
(BEFORE origin/main left, AFTER right; 1366 x 768, deviceScaleFactor 2, aplus, bar=simple, cropped to the Steps view).
