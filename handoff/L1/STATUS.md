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
  Easy and medium show full Read, Circle, Draw, Write, Solve rows. Hard shows the story, Write and Solve.
  The vocabulary line shows on screen and on the key. It is not on the printed student page.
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

## Ladder gaps fixed (11 Dec)
audit_ladder.js found 40 wp problems with fewer than 2 levels below or above (K: no grade below; Equal groups starts in
Grade 2; nothing above Grade 5). build_regen_matches.py wp_ladder now falls back, with no new frames:
- K Put together below: Prerequisite addsub_objects (Kindergarten) within 3, then within 5. K Take away: the same with take away.
- G2 Equal groups below: Prerequisite Count in 2s (Grade 1), then Equal groups with counters, within 10 (Grade 2).
- Grade 5, every schema, above: 2 Grade 6 CCSS levels (Equal groups: 6.NS.B.2 Long division, 6.NS.B.3 Multiply decimals).
audit_ladder: 40 LADDER before, 0 after (5631 problems clean). Picture: /mnt/project-files/large/L1/ladder/.

## Frames per grade and schema (12 each: 5 easy, 5 medium, 2 hard)
| Grade | Put together | Take away | Compare | Equal groups | Times as many |
|---|---|---|---|---|---|
| K  | 12 | 12 | - | - | - |
| G1 | 12 | 12 | 12 | - | - |
| G2 | 12 | 12 | 12 | 12 | - |
| G3 | 12 | 12 | 12 | 12 | - |
| G4 | 12 | 12 | 12 | 12 | 12 |
| G5 | 12 | 12 | 12 | 12 | 12 |
Total 276 frames in 23 cells (the scope's 21 cells plus K Put together and Take away).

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
