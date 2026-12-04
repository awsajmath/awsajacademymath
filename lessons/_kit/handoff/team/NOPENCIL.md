# ✋ No writing access (code name: nopencil; PK pilot, 28 Nov)

**Name (Tim, 29 Nov):** teachers see **"No writing access"** everywhere: the Supports tab and strip ("✋ No writing
access"), the classic guide, the board's heading, the A+ header button, the Lesson menu ("No writing access cards"), the
cards sheets, the master sets and the teacher guide. The old name was "No-pencil way". Behind the scenes the code keeps
nopencil / np (file names, CSS classes, data keys, the W key) on purpose, so saved settings and tests keep working;
teachers never see those names. This document still uses "No-pencil way" in its older sections.


Tim (curriculum lead): "the lessons for grades PK-2 need to be designed whereby they can be taught to students who cannot
write. So we will keep the writing/papers/sheets/assessments BUT ... the lesson/problems can be done without writing if
needed, as well as having the additional supports you already have given ... a new name/place as it's a bit different
than the visual concrete help." Name: **No-pencil way** (icon ✋). Pilot: all 110 PK lessons. Next: K, G1, G2.

## What a teacher sees
- **Guide**: every problem (4 warm-up boxes, checks, I Do, We Do, You Do, exit ticket) has a purple "✋ No-pencil way"
  strip, next to (just before, never inside) its Visual / concrete support card: the mode (👉 Point, 👆 Tap, ✋ Hold up,
  🧱 Build, 🗂 Sort, 🔗 Match, 💬 Say), the child's prompt (one short sentence), the choices, the sentence frame (say),
  **Correct when** (one line for the adult or instructional assistant), and buttons: Open <tool> (pre-loaded with the
  problem's numbers), ✋ On the board, 🖨 Answer cards.
- **Slides**: ✋ in the bar (classic) or "✋ No-pencil" in the header (A+), on every slide that has a No-pencil way (key W).
  It opens the problem as tap-to-answer on the board: big tiles (≥ 150 px) for numbers (with a ten-frame dot pattern),
  yes / no, same / different, more / fewer, words, pictures and colors; or the problem's own picture with tap zones (the
  pictures are found as columns or rows of drawn shapes; equal parts when they cannot be found); or cards to drag to
  their match or group (tap a card, then its place, works too); or the sentence frame (say). Build opens the tool
  pre-loaded with a banner showing the prompt. A right tap gets a gentle ✓ (1.6 s); a wrong one wobbles. No score is
  kept, nothing is stored or sent. A slide with several problems (warm-up, You Do) shows tabs 1, 2, 3 ... (≥ 56 px).
  Problems with no single right answer to tap (say, open points) show "Adult: ✓ Right / Try again".
- **Answer cards**: lessons/<slug>/cards.pdf (and cards.html): the cards that lesson's No-pencil ways need, 6 per A4
  page, dashed cut lines, black-and-white friendly: number cards (digit + ten frame of dots), yes ✓ / no ✗, same /
  different, more / fewer, word cards, picture cards (the PK pictures, pictures.py / defs/_pk_a.pkpic) and color cards.
  Linked from each guide strip, the A+ Lesson menu (Whole lesson) and the classic bar ("✋🖨 Cards" after Extra).

## Data (lessons/_kit/lessons.py)
`lessons.set_nopencil(L, {"warm": [4 entries], "prereq": [...], "ido": [...], "wedo": [...], "youdo": [...], "exit": [...]})`
at the END of each def (after set_best / set_support_tools), one entry per problem in the def's final order; None skips.
It checks every entry (`nopencil_check`), adds `pics` (PK pictures for picture choices, match and sort items) and `key`
(the player's problem key: warm-0, pre-0, ido-0, wedo-0, youdo-0, exit-0), appends
`<div class="gnopencil" data-np="JSON">` to the problem's note (ASCII JSON: the guide's quote styling must not touch it)
and writes `L["nopencil"]` (render_site.py builds cards.pdf from it via nopencil_cards.py).

| field | when | meaning |
|---|---|---|
| mode | always | point, tap, hold_up, build, sort, match, say |
| prompt | always | one short child-facing sentence ("Point to the heavier one.") |
| correct_when | always | one line for the adult: what counts as right (from the problem's answer) |
| choices, answer | point (optional), tap, hold_up | the options incl. the right one (numbers, words, picture kinds, colors) |
| card | tap, hold_up | number, fingers, yesno, samediff, morefewer, word, picture: the printed card set |
| at | point | where the answer is on the picture: left, middle, right, top, bottom, or its place 1, 2, 3 ... in the row |
| pairs | match | [[thing, its match], ...] (2 or more) |
| groups | sort | {group: [things]} (2 or more groups) |
| frame | say | a sentence frame with ___ |
| tool | optional | a BUILT tool setup from tools_catalog.py, pre-loaded with the problem's numbers (build always has one) |

Rules checked: no em dashes, never "TA" (instructional assistant), one sentence per prompt, answer in choices, tool
key built (not planned). No student data anywhere.

## Generator rules (scratch script, rule-based; then every lesson checked by hand)
Input per problem: its slide text (or prompt), its answer `a`, its best tools (first BUILT one = the tool). The problem's
**main sentence** is its last instruction or question. In order:
1. **yes / no** (hold_up, card yesno): the answer starts yes / no / fair / not fair / double / not double and the problem
   asks a question. Prompt "Show yes or no: is it fair?".
2. **same / different, more / fewer** (hold_up cards) when the problem says "X or Y" with those words; **word cards**
   (hold_up, card word) for any other "X or Y?" question whose answer starts with X or Y; "Compare ..." with no number →
   say ("Tell me what you see.").
3. **pattern next** (tap, card picture): "red, blue, red, ... what comes next" → the pattern's items as picture / color tiles.
4. **match**: "match" / "draw a line" and the answer lists 2+ "X to Y" pairs.
5. **sort**: "sort" and the answer lists 2+ "Group: a, b" groups (or "the straw goes in the long box"); otherwise say
   "I sorted by ___.".
6. **numbers**: the answer starts with a number and the main sentence asks how many / count / which number / comes
   next / before / after / altogether / double / 1 more / 1 less. "Circle the number", "which number", "next", "after N"
   → **tap** (choices: the answer and its neighbours, e.g. 3, 4, 5); otherwise **hold_up**: fingers for 1 to 10
   ("Show how many apples on your fingers."), a number card for 0 and above 10. "What number is it?" with a quoted
   answer uses the number in the quote; "4 counters drawn; 8 altogether" uses the last number.
7. **build**: the main sentence starts draw / color / show / make / put / build / fold / cut / copy / order / ...
   "Draw 2 more apples" → "Put 2 more counters."; "Draw counters to make 10" → "Put counters to make 10."; other draw /
   color → "Use <material of the tool> to show ..." (counters on the ten frame, cubes, the bead string, shape blocks, a
   counter on the map ...); other verbs keep the sentence (two short ones joined with ", then"). Color shapes / objects →
   point instead.
8. **say**: the main sentence asks what / where / why / how do / explain / tell / describe: the prompt becomes "Tell me
   ..." (joined to "Point to the cone and tell me how you know." when there is a find), the frame is the problem's own
   "___" frame or the answer's first quote with the key word (position, comparison word, else the last number) blanked.
   "Find another way: 5 and ___" → say with that frame.
9. **point** (everything else): "Circle / Find / Touch the X" → "Point to the X."; "Which X is Y?" → "Point to the X that
   is Y."; `at` from the answer's (left / middle / right / top / bottom / first / second / last); "feather or brick"
   in the problem → choices. No position and a quoted answer → say. No position at all → the adult checks.
Correct when = the problem's answer, shortened at a word to about 90 characters, after "Shows 4 (fingers or the 4
card):", "Points to", "Builds it:", "Says it (or points while the adult says it):".

PK result (1853 problems): point 776 (414 with tap zones or choices, 362 adult-checked), hold_up 366, build 281,
tap 218, say 167, match 33, sort 12. Cards: fingers 289, number 218, yes/no 30, word 26, picture 17, same/different 4.
Tests (28 Nov): nopencil_test.js 265 passed / 0 failed on 12 PK lessons (A+ and classic, 1366x768 and 1920x1080);
pl1_player all pass; aplus_test --quick 4682 / 0; fb2_feedback 266 / 0; besttools 246 / 4 (the same 4 fail at the base
commit: "a slide with a planned tool" on g3-fractions-on-a-number-line and g5-multiply-fractions-by-fractions).
Gate: publish_main check + fractions + warnings empty for all 110 PK lessons (as at HEAD).

## Files
- `lessons/_kit/lessons.py`: set_nopencil, nopencil_check, _np_pics. `lessons/_kit/nopencil_cards.py`: cards.html / .pdf.
- `lessons/_kit/render_site.py`: LESSON.cards = "cards.pdf" (built when L has nopencil).
- `lessons/player/nopencil.js` + `nopencil.css` (loaded by player.js). Player edits are one line each: player.js loads
  the script and keeps `.gnopencil` at the top of a note (shapeHost); nav.js shapeHost does the same. Nothing in tk/*,
  aplus.js or tools.js changed: the A+ header button and the Lesson-menu row are added by nopencil.js.
- Defs: the `# ---------- No-pencil way` block at the end of each `defs/pk_*.py`.
- Test: `lessons/_kit/handoff/team/tests/nopencil_test.js PORT [--shots DIR] [slugs]` (serve the repo root with
  `python3 -m http.server PORT`). Screenshots: `lessons/_kit/handoff/team/qa/nopencil/`.

## Scale to K, G1, G2 (exact steps)
1. `cd lessons/_kit`; dump the grade's problems (id, slug, each problem's slide text / prompt, answer, best tools) from
   `lessons.LESSONS` (grade "Kindergarten", "Grade 1", "Grade 2"), as the PK dump did (see "Generator rules"; the
   scratch generator is not committed, re-create it from the rules above or ask the lead for the PK scratch copy).
2. Generate entries per problem with the rules above. Grade notes: K like PK. G1 / G2: numbers above 10 are always number
   cards (hold_up) or tap; add **base-ten build** (tool `base10` is planned, so use `rod` / `bundles` / `pvchart`),
   number line tap (tap the point; choices = the answer and neighbours on the line), money (tap the coins: QR / dh
   cards), time (tap the clock face among 3), fractions (tap the picture that shows 1/2), and "Correct when" for
   2-step stories names both steps. Never a column method or written algorithm as a No-pencil way.
3. Write the literal block at the end of every def (marker `# ---------- No-pencil way`, replaced if it exists):
   `from lessons import set_nopencil` then `set_nopencil(L, {...})`, after set_best / set_support_tools / no_slash.
4. Hand-check every lesson: print `q => MODE prompt [answer]` per problem; fix prompts that are not one short sentence,
   build prompts that do not name a real material, and points whose answer position is wrong. Edit the def literal.
5. Render in chunks of 10: `python3 render_site.py IDS` and ALWAYS `git checkout -- lessons/index.json` after.
6. Gate: `import publish_main as P` → `P.check(x) + P.fractions(x)` and `P.warnings(x)` empty for each (no new failures
   against HEAD).
7. Tests: `node lessons/_kit/handoff/team/tests/nopencil_test.js PORT <10+ slugs>` (A+ and classic, 1366x768 and
   1920x1080), then besttools_test.js, pl1_player_test.js PORT (then `git checkout -- lessons/_kit/handoff/team/qa/pl1`),
   aplus_test.js PORT --quick, fb2_feedback_test.js.
8. For G1-2 add the new card kinds to `nopencil_cards.py` (coin cards, clock cards, fraction picture cards) and to
   `NOPENCIL_CARDS` in lessons.py, and the tile faces to `face()` in nopencil.js.

## Grade K (28 Nov, branch nopencil-k)
All 119 K lessons (2682 problems) have a No-pencil way: the `# ---------- No-pencil way` block at the end of each
`defs/k_*.py`, generated by rule (the PK rules plus the K rules below), then every lesson checked by hand.
Tim's decisions for K-G2 (applied here; G1 / G2 use the same):
- **Adult-checked points stay** where the answer has no position (the board shows the picture and the adult ✓).
- **Hold up = fingers AND cards**: "Show how many apples with your fingers or a card." (number card above 10:
  "Hold up the number card for ...").
- **Prompts are child-facing**, one short sentence, read aloud by the adult.
- **Word cards get a small picture** beside the word: `lessons/_kit/wordpics.py` (full / empty / nearly full, heavier /
  lighter, longer / shorter, taller, more / less / fewer, same / different, above / below, on / under, up / down, left /
  right, forwards / backwards, before / after, first / last, morning / evening, the 4 turns, seconds / minutes / hours,
  number words as dots). `lessons._np_pics` adds them to `pics` for `card: "word"`, so the board's tiles and cards.pdf
  both show them (this also applies to PK word cards the next time a PK lesson is rendered).
- **One cards sheet per lesson AND a laminated master set**: `lessons/cards/master.pdf` (+ .html), built by
  `nopencil_cards.build_master(out)`: number cards 0-20 (digit + ten frames; 11-20 a full frame and a second one),
  yes / no, same / different, more / less / fewer, each with its picture. G1 / G2 link to it (`../cards/master.pdf`
  from a lesson). Per-lesson number cards 11-20 now also show two ten frames.

K generator rules (on top of "Generator rules" above):
- **True or False / "Is Tiny right?"** → hold_up yesno ("Show yes or no: is Tiny right?"); true = yes.
- **2-step stories**: the number is the final total ("Then 5 + 4 = 9", "9 sweets altogether", "1 more", "now 2");
  Correct when keeps both steps.
- **Multiple answers on one slide** (·), **number sentences, facts, swap the parts** → say with the first fact's
  last number blanked ("Say the number sentence." / "5 + 5 + 5 = ___").
- **Write <, > or =, "Circle the words that fit"** → say "Say greater than, less than or equal to." frame
  "40 is ___ 70." (never the symbol written).
- **Circle the word** with a comparison / position / time word → hold_up word with its opposite (heavier / lighter,
  above / below, on / under, before / after, morning / evening ...); more / fewer / same → 3 word cards; **units** →
  seconds / minutes / hours; **turns** → the 4 turn cards; **positions** (1st, 2nd ...) → 3 ordinal word cards;
  **number words** → tap the word and its neighbours (three, four, five).
- **Options printed after the question** ("Circle the heavier one. cube melon", "Sunday Tuesday", "a) 34 b) 43") →
  tap those choices; **"Which number is 25: 52 or 25?"** → tap the 2 numbers; circle-a-number with no options shown →
  tap the answer and its neighbours (step 5 / 10 when counting in 5s / 10s); "Circle the greater number" with no
  options → hold_up (neighbours would confuse "greater").
- **Letters A / B / C** in the answer → point with `at` = 1, 2, 3 (tap zones on the picture).
- **Order / greatest first** → point "Point to them in order." (adult ✓).
- **Part-whole** answers ("5 is a part. 3 is a part. The whole is 8.") → say "Tell me the parts and the whole." with
  every number blanked; "Find 2 ways to make 4" → "___ and ___ make 4."
- **Time**: "What time is it?" → say "It is ___ o’clock."; "Circle the time" → tap 3 times (hour and neighbours);
  "Draw the hands" → build "Move the clock hands to show 4 o’clock." (tool clock).
- **Money** (dh / QR): coin and note pictures → point (`at` from "2nd coin"); totals → number card.
- **Build** always names a material from the tool (counters on the ten frame, cubes, straw bundles, shape blocks,
  paper, the geoboard bands, the clock hands, water in the jug, a counter on the number line ...); "Draw it" after
  "Move the star 3 squares" → "Move a counter 3 squares to the right."; "Draw counters to ..." → "Put counters to ...".
- About 15 hand overrides (shape drawing, number line estimates, a wrong fact to fix, "before or after the middle").

K result (2682 problems, 119 lessons): hold_up 1480, point 475 (238 with tap zones or choices, 237 adult-checked),
say 320, tap 241, build 145, sort 16, match 5. Cards: fingers 866, number 472, yes/no 256, word 124 (all with a
picture where wordpics.py has one), picture 3.
Gate (28 Nov): publish_main check + fractions + warnings empty for all 119 K lessons.
Tests (28 Nov): nopencil_test.js 261 passed / 4 failed on 12 K lessons (A+ and classic, 1366x768 and 1920x1080), plus
an earlier run of 10 more lessons; the 4 fails are k-addition-problems wedo-2, a guide / slide mismatch that predates
the No-pencil way (see below). pl1_player all pass; aplus_test --quick 4682 / 0; besttools 246 / 4 (the same 4 as at
the base commit). No player code changed. Renders need `pip install weasyprint` (README) in a fresh container.

**For Tim / the lead**: k-addition-problems marks We Do 2 `extra` (moved to Extra Practice). render_site.py builds
the per-slide guides from every We Do problem in order, so the We Do slide that shows problem 3 carries problem 2's
guide (and its No-pencil strip). Not changed here (render_site.py); this is the only K def with an `extra` We Do.

## For Tim to decide before K-G2 (decided 28 Nov: see "Grade K")
## Grade 2 (branch nopencil-g2, 28 Nov)
All 149 G2 lessons (incl. enrichment) have the block, generated by rule (the PK rules, adapted) and checked by hand.
Tim's K-G2 decisions applied: adult-checked points kept; hold_up offers fingers AND cards (1 to 10: "on your fingers or a
card"; above 10: number cards; 100 and above: "number cards, arrow cards or base ten" in Correct when); prompts
child-facing, read aloud; word cards carry a small picture where one exists; one cards sheet per lesson, which links the
shared master set `lessons/cards/master.html` (made by the Grade K session) in its footer (K, G1, G2 sheets only).
- G2 rules added in front of the PK ones: true / false (word cards with tick / cross); a calculation in the problem whose
  value is in the answer ("Work out 380 + 50", "465 + ___ = 525") → hold_up that value ("Show the answer to 380 + 50 with
  your number cards."), tap when "circle" / number line; 2-step stories use the last number and Correct when keeps both
  steps; money → tap amounts (answer ± 10 dh / 1 QR); times → tap clocks (± 1 hour, 5 or 1 minutes); one fraction
  ("3 sevenths", "a/b = c/d") → tap fraction pictures; signs <, =, > → hold_up sign cards; several answers, remainders
  ("2 r 1"), compound measures ("3 kg 800 g") and missing digits → say with blanks for every number; "Circle all ..." → point
  (adult). Column method is never the tool or the prompt (the next best tool is used).
- Slash fractions never appear: prompts, Correct when, frames and choices say "3 quarters"; fraction cards draw the bar
  in equal parts with the fraction stacked under it.
- New file `nopencil_pics.py` (clock faces, fraction bars, QR note / dh coin, tick / cross); `lessons._np_pics` adds them
  to word / picture choices. `nopencil_cards.py`: word cards print the picture beside the word (smaller font for long
  words); numbers above 20 print 2 sets of digit cards 0-9 (20 per page) and, when a number is 100 or more, place value
  arrow cards (100-900, 10-90, 1-9); footer link to the master set. No player change: the board's tiles already draw
  `pics` beside the word.
- Result (3484 problems): hold_up 2179, say 481, tap 471, point 202 (194 adult-checked), build 151. Cards: number 1403,
  word 517 (money, times, signs, true / false, units, shape words), fingers 504, yes / no 121, picture (fractions) 105.
- Player change (one CSS rule pair, `nopencil.css`): in the A+ dark theme the strip's Open / Answer cards buttons kept a
  white face with light text (aplus_test "low contrast np-open", 1.20 on g2-tell-the-time-to-5-minutes); they now get a
  dark face. No JS changed. `nopencil_test.js`: a number above 20 counts as covered by the digit cards.
- Tests (28 Nov): nopencil_test.js 286 passed / 0 failed on 13 G2 lessons; besttools 246 / 4 (the same 4 as at the base);
  pl1_player all pass; aplus_test --quick 4679 / 3 before the CSS fix (all 3 that contrast case; 317 / 0 on that lesson
  in dark after it); fb2_feedback 266 / 0. Gate: check + fractions for all 149: 2 failures, both also at HEAD (slash
  fractions in the slides of G2_Fractions_and_scales and G2_Partition_the_whole, not from the No-pencil data); warnings
  identical to HEAD for all 149.
- For Tim: 194 G2 points stay adult-checked ("Circle all ...", "Circle the heavier parcel"); word cards for units and
  words like cm / m, odd / even, acute / obtuse have no picture yet (only clocks, fractions, money, true / false do);
  number lessons print 2 digit-card sets + arrow cards per lesson, which the master set could replace.

## Grade 1 (branch nopencil-g1, 28 Nov)
All 75 G1 lessons that are not enrichment (1747 problems) have the `# ---------- No-pencil way` block at the end of their
`defs/g1_*.py`. They were generated by rule (the PK / K / G2 rules, adapted) and checked by hand, then re-rendered with
cards.pdf. The 53 enrichment G1 defs (`L["enrichment"]`) are left alone. Tim's K-G2 decisions apply: adult-checked points
are kept; hold up means fingers or a card (1 to 10) and number cards above 10; prompts are for the child and read aloud;
word cards show a picture where wordpics / nopencil_pics has one; the per-lesson cards sheet links the master set.
G1 rules on top of the K / G2 ones:
- **Printed options** after the question or on the work line (`melon apple`, `47 74`, `a) 94 b) 67`, `A. one quarter B. two
  quarters`, `left of right of`, `heavier lighter`, names `Ali Mona`) become tap or word cards with those options. Answers with
  several items ("A and C", "Circle all ...", "Circle the parts of the house") are adult-checked points.
- **Missing number** (`43 + ___ = 50`, `17 − ___ = 10 + 2`) is solved, and its value is held up or tapped. "Write it in columns"
  and "under the line" become one number held up (the column method is never the No-pencil way).
- **Fractions** ("Write the fraction that is shaded", `3/4`, "one half") become a tap on fraction picture cards (1 half /
  1 third / 1 quarter, or 1 / 2 / 3 quarters). No slash fraction appears in a prompt, a frame or Correct when.
- **Number words** ("Write 83 in words") become a tap on 3 word cards (eighty-two, eighty-three, eighty-four).
- **Time**: tap 3 clock cards (the hour before and after, half past, quarter past and quarter to); "Draw the hands" means
  moving the clock hands. **Turns**: quarter / half / full turn cards, or the printed turn phrases. **Moves**: "3 squares
  right" is said (`___ squares ___.`); "Draw a dot where it stops" means putting a counter there.
- **Signs**: one comparison means holding up a <, = or > sign card; several comparisons are said ("56 is ___ 65.").
- **Builds** name the material: pictograms use picture cards in the rows, block diagrams use stacked cubes, tallies use sticks,
  thermometers use a counter at the temperature, "Draw the jumps" means jumping a counter along the number line, halves
  mean folding a paper shape, and "Write 60 in the chart" means counters on the place value chart.
- **Several blanks** on the work line, or several answers: say, with the problem's own frame ("10 less than 32 is ___, 10 more
  than 32 is ___."). One blank (`The number is ___.`) means the final number is held up. In 2-step stories the final number
  is held up and Correct when keeps both steps. "Make your own rule" and "Write the sorting rule" become "I sorted by ___.".
Result (1747 problems): hold_up 889, say 352, tap 216, point 147 (75 adult-checked), build 128, sort 11, match 4. Cards:
number 385, fingers 327, word 257 (true / false 60, signs 35, times 13, turns 12, number words 9), yes / no 100, picture
(fractions) 36.
Tests (28 Nov): nopencil_test.js 287 passed / 0 failed on 13 G1 lessons (A+ and classic, 1366x768 and 1920x1080).
Screenshots of the Supports tab: `qa/nopencil/g1_*_supports.png` (compare mass, o'clock and half past, numbers in words).
guide_tabs_test.js 416 / 8 on 4 G1 lessons: all 8 are g1-10-more-10-less "How to do it" (in neither Teach nor Supports),
the same 8 fail at the base commit (rel2), not from the No-pencil data. besttools_test.js 244 / 0.
Gate (28 Nov): publish_main check + fractions empty and warnings empty for all 75 lessons (the same as at rel2).
For Tim: 75 G1 points are adult-checked (mostly "Circle all ...", "Circle the shapes with ..."); "Complete the table",
"Fill in the number line" and number tracks are said with one blank per missing number (each number can also be held up);
match ways for "Match the shape to its name" pair the name with the shape's letter.

## Tim's decisions, 29 Nov (all grades PK to G2)
- **Several answers become tappable.** A problem with several right answers ("Circle all the shapes with 4 sides",
  "Circle the parts of the house") now shows tiles: the shape letters on its picture, the printed words or numbers, or the
  printed options ("a) 9 + 4 ..."). Each right tile turns green ("2 of 3 found") and the ✓ comes when all are found.
  Data: `answers=[...]` (2 or more of the choices) on a tap entry. 76 problems: PK 0, K 22, G1 34, G2 20.
- **Several blanks, one number at a time.** A problem with several number blanks ("10 less: ___ 10 more: ___", "Complete
  the table", "___ tens ___ ones", "1 kg ___ g") and letter orders ("Order the lengths: B, A, C") now goes step by step.
  The board shows buttons 1, 2, 3 and a tile row for each blank, moves on after a right tile, and gives the ✓ when all
  blanks are done. Data: `steps=[{prompt, choices, answer, card}, ...]` on a hold_up or tap entry; the strip shows
  "· 3 steps" and each step's answer. 772 problems: PK 2, K 17, G1 525, G2 228.
- **Master set + lesson extras.** `lessons/cards/master.pdf` (laminate once) now has number cards 0-20, yes / no,
  same / different, more / less / fewer, true / false, the signs <, =, >, fraction cards (1 half, 1 third, 2 thirds,
  1 quarter, 2 quarters, 3 quarters) and clocks (o'clock and half past, 1 to 12). `master_digits.pdf` has 2 sets of digit
  cards 0-9 and the arrow cards. Each lesson's cards.pdf opens with "From the master set: 4 · 5 · 6 · yes · no" and then
  prints only the cards the master set lacks (word cards, pictures, coins, other times and fractions). A lesson that needs
  nothing else gets the one list page. nopencil_test.js looks for each card in the lesson sheet or the master set.
- **More word-card pictures** (wordpics.py): 2D and 3D shape names, the signs (dots on each side), odd / even, equal /
  unequal, clockwise / counterclockwise (a clock face with a curved arrow going the right way round), turn phrases (the
  counterclockwise ones are mirrored), left of / right of, behind, add / subtract, part / whole, fraction words, acute /
  obtuse, units (cm, m, kg, g, mL, L, minute, hour), noon / midnight, a.m. / p.m., 1st / 2nd / 3rd, hot / cold.
- **Grade 1 enrichment** (53 lessons, 1223 problems) now has the No-pencil way too, made the same way. The money rules
  are new: tap the printed amounts, solve the missing note ("QR 10 + QR ___ = QR 15"), and "Circle coins that make 30 dh"
  means building it with the coins tool. All 128 Grade 1 lessons are done.
- **The "How to do it" test fail** (guide_tabs, g1-10-more-10-less, 8 fails, also at rel2) was the test, not the guide:
  the step numbers (1, 2, 3, 4) sat between the steps' words in its text match. The test now leaves them out.
- Player: `nopencil.js` (answers, steps, the strip's step list) and `nopencil.css` (the counts, step buttons, a smaller
  picture on the steps board). Data checks: `lessons.nopencil_check` and `_np_pics` handle answers and steps;
  `nopencil_cards.needs` counts each step's cards.
- Re-rendered (29 Nov): all 506 lessons with a No-pencil way (PK 110, K 119, G1 128, G2 149), render_group for each grade.
- Tests (29 Nov): nopencil_test.js 287 / 0 on 16 lessons (PK, K, G1 incl. enrichment, G2; A+ and classic, 1366x768 and
  1920x1080); guide_tabs_test.js 515 / 0 on 5 lessons (the 8 "How to do it" fails are gone); besttools_test.js 244 / 0.
- Gate (29 Nov): audit + fractions + warnings for all 506: no new failures. Only G2_Fractions_and_scales and
  G2_Partition_the_whole fail, and they fail the same way at rel2 (slash fractions in their slides). Full check
  (with layout) is empty on 6 sample lessons (PK, K, G1, G2).
- Still adult-checked: single-answer points whose answer gives no position on the picture (PK 362, K 213, G1 67, G2 174).

## 29 Nov, later
- **Master set: core + extras.** `lessons/cards/master.pdf` is the core set for every child (6 pages: numbers 0-20,
  yes / no, same / different, more / less / fewer, true / false, <, =, >). `master_time_fractions.pdf` (5 pages: fraction
  cards and o'clock / half past clocks) and `master_digits.pdf` (2 pages: digit and arrow cards) are for Grade 1 and 2.
  The card rows are 80 mm now (84 mm pushed each page's footer onto a page of its own); all 506 cards sheets were rebuilt.
- **Teacher guide:** `lessons/cards/nopencil_guide.pdf` (one A4 page, made by `_kit/nopencil_guide.py`): before the
  lesson, in the lesson, several answers and steps, the 7 ways, the adult or instructional assistant, tips, where to find it.
- **Step wording:** a blank with no words around it now says "Show the 2nd missing number." (94 lessons re-rendered).
- Coverage check (29 Nov): every problem in all 506 PK-G2 lessons (PK 110, K 119, G1 128, G2 149) has a No writing
  access way; 0 problems without one.

## For Tim to decide before K-G2
- **Adult-checked points** (362 PK problems: "Find the cone", "Circle the heavier one" where the answer gives no position):
  the board shows the picture and an adult ✓. Add an explicit `at` by hand (about 2 minutes a lesson), or keep.
- **Fingers or cards for 1 to 10**: hold_up uses fingers (cards printed too). Some teachers prefer cards only.
- **Prompt voice**: prompts are for the child ("Point to the bigger group."); the adult reads them aloud. OK for K-G2?
- **Word cards** (full / empty, heavy / light ...) print words only; PK children cannot read them: add a small picture?
- **Cards per lesson vs one master set**: one sheet per lesson (asked for) repeats 1-10 often; a laminated master
  set of 0-20 + yes/no + same/different could replace most of it.
