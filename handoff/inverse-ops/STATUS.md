# M12 inverse operations: status (12 Dec)

Branch `m12-build`, built on the Steps thread's PR 31 branch (`claude/project-thread-j52j5e`, head 3f7a6c1050). Not pushed.

## What changed
`lessons/player/probsteps.js` only (the Steps thread owns the file; these are the agreed hooks):
- New `invGrade`, `invParse`, `invModel`, `drawInv`, placed just before the rounding block.
- `resolve()`: `invModel(src)` is tried after `decAtoms` and before `buildModel`, the same way decAtoms is added. A count-on run brings its own steps (`inv.steps`, and the lesson's steps are kept as `src.lesson`).
- The goal line (`src.goal = ...`) takes `model.goal` for the new kind, as rounding does.
- `drawPart`: one line, `vis 'inv'` goes to `drawInv`.
- `AwsajSteps._resolve` also returns `inv`, `invSkip` and `key` (for the scan and the browser check).
Nothing in the do-not-edit list was changed. drawColumn is called as it is (its views format); the count-on part is the agreed `{vis:'hops', start, hops:[{from,to,size,step}], end, ans, op:'+', blank:'b'}` and passes nlMisfit.

## The rule as built
- Forms: a + ? = c, ? + b = c, c = a + ?, c = ? + b, a − ? = c, c = a − ? (?, □, ___ or the slide's joined box), and "find the difference" / "how many more" word problems with exactly two numbers (the sentence "smaller + ? = larger" is written first). The missing number must be the problem's own key.
- Gap over 8 (G2 and up): (1) "We find the missing number: we use the inverse. 58 + ? = 75, so ? = 75 − 58." with the part-whole bar; (2) "Write 75 − 58 in columns"; one column a step, "Not enough ones. Exchange 1 ten for 10 ones: 6 tens and 15 ones."; (last) "Check: add back. 58 + 17 = 75." with the tick and the Why "Addition and subtraction undo each other." The answer box fills on the last step only.
- Gap of 8 or less (G2 and up): "86 and 92 are close together." / "Start at 86." / "Jump 1 at a time to 92: 6 jumps. So 86 + 6 = 92." The jumps (numbered) come on the last step, so the answer never shows early.
- Left as they are: K and G1 (count on, make 10), bonds to 10/20/100/1,000, place value splits (57 = 50 + ?, 522 = 500 + ?, "partition"/"split" lessons), decimals and fractions, choices and claims, more than one box, G2 numbers over 99, an exchange across a zero (drawColumn does not draw the 9 in the middle column), and G2 "missing digit" items.

## Counts (LIST.md, from the browser)
343 routed: G2 146 (slides 10, papers 136), G3 93 (1, 92), G4 82 (2, 80), G5 22 (2, 20). 111 columns, 232 count on. No assessment key routed: no G2 to G5 assessment item has a missing addend or subtrahend that is not a bond or split.

## Tests (after; base = branch head)
All on the change, one at a time, `timeout 580`: menus, lessonlist, paper_player, papers_land, home, guide_tabs, simplify_guide, probsteps, probsteps2, probsteps3, fullscreen_link, station_timer, regen_buttons, intervention_look, slide_fit3, draw_tools, sequence_timeline, bigview, textsize, partdots, fb2_feedback, tools_replace, no_tool_tips, rounding_steps, probsteps_fractions, probsteps_guidefit, inverse_steps: 0 failures. escape_scan 0 failures; publish.py --check OK. check_guide3.py: 37 failures, the same 37 on the branch head.
The full sweep `inverse_steps_test.js PORT --all i/10 --record` (758 pages, 343 routed problems, 10 shards of about 5 minutes): 0 failures.

## Open
- **Stray full-screen X**: Chrome's own full-screen exit button covers the Steps bar's Back. Moving the bar below the strip is in the Steps layout (`placePop` / probsteps.css), which the Steps thread owns, so it is not changed here. Hook needed: when `document.fullscreenElement` is set, give `#pspop` a top offset of about 64 px (or put Back away from the top center).
- 9 + ? = 18 style problems in G3 and up go to columns (gap over 8); Tim may want facts within 20 kept as facts.
- The mockups show "hops"; the Steps house words change "hop" to "jump", so the run says "jumps".
- An exchange across a zero (300 − 158) needs drawColumn to show the middle 9; then those 2 problems can be routed.
- Guide SAY lines in the lesson guides were not rewritten; the Steps guide panel shows the new steps' SAY / ASK / LOOK FOR.
