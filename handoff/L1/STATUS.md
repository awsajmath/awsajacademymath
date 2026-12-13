# L1: word-problem bank (Tim, 11 Dec)

Branch `claude/project-thread-8q0x1t` (on top of L3). Merged origin/main 85a511873a. 41 G1 and G3 lesson files
conflicted (L3 re-renders). They take main's copy, then render_site.py and render_group.py re-render them.
lessons/index.json is restored. 2 guide3 files conflicted: they keep main's "fourths" and L3's "jump".
Then merged origin/main 2eb2336784 (M4, S11). That merge was clean. After it, regen_test, check_guide3, escape_scan,
wp_audit, publish.py --check, guide_tabs 693/0, menus 110/0 and regen_buttons 222/0 pass again.

## What changed
- **Story frames with number ranges** (Tim's decision 1). The engine fills the names, the numbers, the answer, the bar,
  the steps, the Why line and the key. Nothing is typed by hand.
  - `lessons/regen/banks/wp_style.json`: names (12 boys, 12 girls, Qatari), settings, things, grade ranges, banned words.
  - `lessons/regen/banks/wp_puttogether.json`, `wp_takeaway.json`, `wp_compare.json`, `wp_equalgroups.json`,
    `wp_timesmany.json`: 276 frames.
  - `lessons/regen/banks/build_wp_banks.js` builds `wp_banks.js` (the browser copy). Run it after a frame edit.
- **Engine**: `lessons/regen/types/wp.js`, 5 types (`wp_puttogether`, `wp_takeaway`, `wp_compare`, `wp_equalgroups`,
  `wp_timesmany`). Tiers are the bands: 0 easy, 1 medium, 2 hard. A Practice page uses each frame once.
  The bars port L3's Equal groups and Times as many bars (`_wordprob.py`). K shows pictures and "Teacher reads aloud."
  The stories say "riyals". The 207 dirham lesson files are not touched.
- **Checker**: `lessons/regen/types/wp_solve.js` (run by `regen_test.js`). It has its own solver. It checks that every
  number appears, the question names the unit, the answer recomputes, and the ranges fit the grade. It also checks
  12 frames per cell (5 easy, 5 medium, 2 hard), names, sentences of 8 words or fewer, US spelling, no QR or dirham
  in the story, and present tense. It makes 25 draws per frame and test Practice pages.
- **Cards and Practice pages** (`lessons/player/regenview.js`, `regenview.css`): big blue circled numbers.
  Every level (easy, medium, hard and the edge tiers) shows the full Read, Circle, Draw, Write, Solve rows (no fade;
  see "Edge tiers and full rows" below). The vocabulary line shows on screen and on the key. It is not on the printed
  student page.
  The key circles the numbers and the unit in red. It shows the equation, the bar and the common mistake.
- **Hand tags, not regex**: `lessons/regen/banks/wp_tags.json` has 102 lesson word problems, each with a schema,
  an unknown and a band. `lessons/player/build_regen_matches.py` (wp_tagged) gives only these the bank type.
  A tag replaces the old match (19 problems had one: multdiv_story 7, multdiv_share 4, addsub_objects 4, and 4 more).
  83 problems get a button for the first time. Left out on purpose: two-step problems, dirham money and change,
  remainders, 1 more and 1 less, unit changes, combinations, and two-question problems.
- **Ladders for bank matches** (build_regen_matches.py wp_ladder): the grade's 3 bands in the middle. 2 Prerequisite
  levels come from the grade below (Equal groups under G4 Times as many, Put together under G1 Compare). 2 Enrichment
  levels come from the grade above. 122 other ladders changed a little. The tagged problems no longer anchor
  skill ladders.
- **Match audit**: `python3 lessons/regen/wp_audit.py [--list]`. It checks that every tag points to a lesson problem
  with the same words. It checks the tag names a real bank cell and unknown, and agrees with the cue words. It also
  checks that only tagged problems have a wp_ button. It lists the 129 untagged word problems and their buttons now.
  Result: 0 failed, 1 note (G5 "QR 140 of the budget is left ..." is Equal groups, groups unknown).
- **Fix (also on main)**: `regenbtns.js` Practice page tab: `fitAll` stopped on a missing `#pagesFill`, so no
  Practice page was ever fitted. Now it skips the missing element.

## Edge tiers and full rows (Tim, 11 Dec, second round)
Tim rejected the first ladder-gap fix (53b2bef363), which stepped K Easier, G2 Equal groups Easier and every G5 Harder
to bare problems of other types ("4 + 1 = [ ]" on a ten frame, "Find 7,410 / 26"): "This does not seem to be a word
problem so should not be on the Harder." And on the G5 hard card (Write and Solve only): "we want to follow the same
Read, Circle, Write, Draw (using bar models) and Solve."
- **Edge tiers**: 96 new story frames, 6 per tier, same frame rules and checker as the bank. `wp_style.json` `edges` lists
  them. A frame with `"edge"` is never in its grade's bands; `params.edge` picks it.
  | Tier | Grade (params) | Schemas | Numbers | Ladder label |
  |---|---|---|---|---|
  | w3 | K | Put together, Take away | within 3 (a 1 only as "1 more", "eats 1", "gives 1 to") | Prerequisite: ... word problem, within 3 (Kindergarten) |
  | w5 | K | Put together, Take away | within 5 | Prerequisite: ... within 5 (Kindergarten) |
  | pic | G1 | Equal groups | groups with pictures, within 10 | Prerequisite: Equal groups word problem, with pictures, within 10 (Grade 1) |
  | small | G2 | Equal groups | small groups, bar, within 12 | Prerequisite: Equal groups word problem, small groups, within 12 (Grade 2) |
  | g6n | G5 | all 5 | 6-digit add and subtract; 3-digit by 2-digit; 4-digit by 2-digit divisors | Enrichment: ... word problem, Grade 6 numbers |
  | g6d | G5 | all 5 | decimals to hundredths (dec 2) | Enrichment: ... word problem, Grade 6 decimals to hundredths |
  K tiers show pictures and "Teacher reads aloud." Grade 6 tiers say "Grade 6" on the card (meta.gradeLabel).
- **Ladders** (`build_regen_matches.py wp_ladder`): K Put together and Take away: within 3, within 5, then the K bands.
  G2 Equal groups: pictures, small groups, then the G2 bands. Grade 5, every schema: the G5 bands, then Grade 6 numbers,
  Grade 6 decimals. WP_G6 and the old WP_BELOW fallbacks are gone. `ladder.js page`: a word problem's Practice page takes
  its neighbours from its own ladder levels of the same type (edge tiers too), so an edge-tier page is still easy to hard.
- **Full rows at every level**: `wp.js` meta.wp.rows is always "full". `regenview.js/.css`: Read | Circle, then Draw with
  a clear bar area (instruction left, bar right), then Write | Solve, with 16 px between rows, longer write lines and
  bigger answer boxes. A 5+ digit answer (6+ on paper) puts Write and Solve on rows of their own. The printed Practice
  page has 3 problems a page (was 4), every problem with all 5 rows; a long label in a bar gets a smaller font so it
  stays in its box.
- **Checks**: `wp_solve.js` reads numbers to hundredths, checks 6 frames per edge tier, the edge ranges, "1" only with
  no noun after it, the picture count of the pictures tier, full rows on every problem, and a Practice page of 6 per
  tier with every frame once. `wp_audit.py` check 5: every Easier and Harder level of a bank problem is a wp_ type,
  2 each way, an edge tier in the problem's own schema (the 53b2bef363 matches fail it 82 times).
- audit_ladder: main 40 LADDER; 53b2bef363 0; now 0 (5631 problems clean).
- Pictures: `/mnt/project-files/large/L1/ladder2/` a_K_put_together_same_vs_easier, b_G5_equal_groups_hard_same_card,
  c_G5_harder_step_story, d_printed_practice_hard (before = main e4c9a131b7, after = this branch).

## Frames per grade and schema (12 each: 5 easy, 5 medium, 2 hard)
| Grade | Put together | Take away | Compare | Equal groups | Times as many |
|---|---|---|---|---|---|
| K  | 12 | 12 | - | - | - |
| G1 | 12 | 12 | 12 | - | - |
| G2 | 12 | 12 | 12 | 12 | - |
| G3 | 12 | 12 | 12 | 12 | - |
| G4 | 12 | 12 | 12 | 12 | 12 |
| G5 | 12 | 12 | 12 | 12 | 12 |
Total 276 frames in 23 cells (the scope's 21 cells plus K Put together and Take away), plus 96 edge-tier frames
(16 tiers x 6): 372 in all.

Hand tags by grade: K 30, G1 7, G2 23, G3 12, G4 23, G5 7.

## Tests (on the branch merged with origin/main 85a511873a)
- regen_test 115125 problems, 0 failed. strands_test 72795 problems, 0 failed. wp_audit 0 failed.
- Pass: menus 110/0, lessonlist 3057/0, paper_player 189/0, papers_land 8238/0, home 167/0, guide_tabs 693/0,
  simplify_guide 98/0, probsteps 279/0, probsteps2 74/0, probsteps3 66/0, fullscreen_link 77/0, station_timer 87/0,
  regen_buttons 222/0, intervention_look 103/0, draw_tools 144/0, sequence_timeline 48/0, bigview 155/0, textsize 12/0,
  partdots 226/0, fb2_feedback 266/0, tools_replace 90/0, no_tool_tips 38/0, check_guide3 0 failures,
  escape_scan 0 failed, publish.py --check OK.
- Fail, the same on origin/main: slide_fit3 110/3 (g1-four-operations-with-mass slide 9 at 1366 and 1920, warm-up
  full row).
- probsteps, station_timer and no_tool_tips are slow here (4 to 7 minutes each).

## Pictures
`/mnt/project-files/large/L1/build/`: a_K_put_together_practice, b_G2_compare_practice, c_G4_times_as_many_hard,
d_lesson_regenerate, e_print_vs_key (before on main left, after right).

## Not done
- probsteps.js has its own engine list. Lesson Steps do not use the bank.
- The G4 and G5 bank does not cover hundredths money (QR 0.65). Those problems are not tagged.
