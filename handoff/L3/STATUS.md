# L3 status: word problems for G1 and G3 (the same rewrite as G2)

Branch `claude/project-thread-8q0x1t` (merged with origin/main 5049a8acd8, S10 page numbers). Not merged to main.
Built to Tim's decisions of 11 Dec. Before/after pictures: /mnt/project-files/large/L3/build/ (5 PNG pairs).

## What changed
- `lessons/_kit/defs/_wordprob.py` (reusable; the word-problem bank can import it):
  - `steps_for(..., g="g1"|"g3")`: G1 step 1 is "Read it two times. Class echo: teacher reads, class says it back."
    The Learn guide Routine line for G1 says the same in full (teacher reads a short chunk, the class says it back, two times).
  - M12 for missing parts (6 + ? = 11, ? + 6 = 11, 11 − ? = 6): gap 8 or less: "Solve: count on from 6 to 11: 5 small
    jumps." with a number line tool showing both numbers in jumps of 1; otherwise "Solve: use the inverse, ? = 75 − 58.",
    "Subtract in columns: ...", "Check: add back, 58 + 17 = 75.", "Why? Addition and subtraction undo each other."
    with a column tool.
  - × and ÷: "Draw an Equal groups bar." / "Draw a Times as many bar.", Check with the inverse, Why? Point to one group /
    one bar; a small bar picture under the lines (`bar_svg`, `muldiv_parts`, `each_of`) and an Equal groups bar model tool
    (equal / share / group mode).
  - `auto(L, g)`: the routine on every one-step story the tool can parse (answer equation, or the story's 2 numbers when
    only one operation fits); skips two-step, time, fractions, decimals, money with QR and dh, area, perimeter,
    place value and how-many-ways problems.
  - `house(L)`: "lots of" to "groups of", "hop" to "jump", in text only (tags, attributes, tool keys stay).
  - G2 output is exactly the same (all 149 G2 lessons compared before and after: identical).
- `lessons/_kit/lessons.py`: runs `auto` and `house` on every G1 and G3 lesson after the defs load. The 7 G3 multiply
  and divide by 10 / 100 lessons keep "hops" (DESIGN_RULES 4 digit pictures).
- Hand-written routine lines (two-step, change, money, half/double): G1 two-step problems (15), find change (16),
  calculate with money (2), four operations with lengths (4), mass (3), volume (4); G3 two-step four operations (10),
  solve problems with money (16), within 1,000 bar models (2), multiply and divide by 9 (1), 3 Times as many stories
  (multiples of 3, multiply and divide by 6, multiply by 10). Learn rule and Learn Routine line in 12 lessons.
- Key-word rules ("Total means add", "Left means take away", "How many more: subtract", "Spend means add" ...) rewritten
  as schema lines ("Put together: add.", "Take away: find the part left.", "Compare: find the gap, subtract.") in 27
  G1/G3 defs, 20 papers files and 9 guide3 files. Vocabulary lines kept ("Difference: subtract.", "10 more: add 1 ten.").
- Papers and guide3: "groups of" (345) and "jump" (29) in G1 and G3 JSON. Warm-up bank measure.py: "jump each interval".
- Re-rendered the 91 changed lessons (42 G1, 49 G3: index, sheet, extra, cards, group), land_papers.py --parts-only,
  then again after merging main (S10). guide3 realigned for 18 lessons whose slides changed (You Do now one problem
  per slide with the current renderer); about 60 new entries made from the old combined-slide entries.

## Counts
| | problems with the routine | lessons | by the automatic pass | M12 count on | M12 inverse | Equal groups | Times as many |
|---|---|---|---|---|---|---|---|
| G1 | 105 | 19 | 61 | 5 | 11 | 28 | 3 |
| G3 | 68 | 15 | 36 | 0 | 2 | 32 | 4 |

wordprob_scan (hits: key-word / lots of / hop / routine lines), before -> after:
- G1 slides+guide: 176 / 37 / 245 / 0 -> 44 / 0 / 0 / 348; papers 6 / 110 / 0 -> 0 / 0 / 0; guide3 20 / 0 / 3 -> 2 / 0 / 0; sheet 8 / 0 / 1 -> 5 / 0 / 0
- G3 slides+guide: 136 / 245 / 642 / 0 -> 46 / 0 / 0 / 227; papers 58 / 226 / 1 -> 12 / 0 / 0; guide3 0 / 9 / 15 -> 0 / 0 / 0; sheet 3 / 8 / 2 -> 3 / 0 / 0
The key-word hits left are vocabulary lines (kept on purpose), place-value lines ("More: add 1 counter"), the
24-hour clock rule ("Hour 13 or more: subtract 12") and a few misconceptions quoted in Watch for.

## Tests (on the branch merged with origin/main 5049a8acd8)
Pass: menus 110/0, lessonlist 3057/0, paper_player 189/0, papers_land 8238/0, home 167/0, guide_tabs 693/0,
simplify_guide 98/0, probsteps 279/0, probsteps2 74/0, probsteps3 66/0, station_timer 87/0, intervention_look 103/0,
sequence_timeline 48/0, bigview 155/0, textsize 12/0, partdots 226/0, fb2_feedback 266/0, tools_replace 90/0,
no_tool_tips 38/0, check_guide3 0 failures (935 lessons), escape_scan 0 failed, publish.py --check OK.
Fail, the same on origin/main (not from L3):
- draw_tools 143/1: "pen rail: ... icons only" (known).
- slide_fit3 110/3: g1-four-operations-with-mass slide 9 picture fill (1366 and 1920), warm-up full row. Same 3 on main.
- regen_buttons 206/16: 44 px buttons on g2-compare-numbers-to-1000 and g3-round-to-the-nearest-10. Same 16 on main.
- fullscreen_link: times out waiting for the Today part dots (same on main; drive.google.com is blocked here).
Not run: simplify_bar and nopencil (known failures on main).

## Notes and things to check
- No G1 or G3 assessment (lessons/tests, quizzes, rungs, diagnostic) has "lots of" or "hop", so assessments needed no
  change and there is no assessment before/after picture.
- The re-render uses the current renderer, so the 91 lessons also pick up renderer changes made on main since they
  were last printed: You Do one problem per slide, 41 G1 lessons gain an Exit ticket part (exit.json, as every
  G2-G5 lesson has), g1-two-step-problems sheet 5 -> 6 pages and g1-the-10-times-table extra 1 -> 2 pages (the same
  page counts come out of main's own def, so it is renderer drift, not L3).
- Not done by hand: stories whose numbers are only in a picture (scales, price tags), G3 correspondence (how many
  ways) problems, and stories with QR and dh outside the money lesson. They keep their old How to do it lines.
- The guide3 entries made for split-out You Do slides use generic lines for the 2nd and later problems
  ("Now the next problem, on your own." / "What is your answer to problem N?"); worth a hand pass.
