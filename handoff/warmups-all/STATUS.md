# Warm-ups and homework for every lesson: status (branch `warmups-all`, 5 Dec)

Nothing merged to main. No pull request, no Cloudflare deploy.

## Homework over one page, measured in a real browser at d8cc93106 (5 Dec, cloud session)
Counted with handoff/warmups-all/pagecount.html (the paper player's own print layout, papers=homework). Lists are in
over-one-page-<grade>-homework.txt; every paper with its pages and mm over (negative means room to spare) is in
pagecount-<grade>-homework-all.txt.

| Grade | Homework papers over one page, before (b36ebf062 / 3ba679555) | Now (d8cc93106) | Worst now |
|---|---|---|---|
| PK4 | 38 of 220 | 12 (all Core) | pk-give-instructions-to-build Core, 20 mm |
| K | 27 of 238 | 9 (Core 6, Support 3) | k-part-whole-model Core, 19 mm |
| G1 | 61 of 256 | 11 (Core 9, Support 2) | g1-block-diagrams Core, 29 mm |
| G2 | 60 of 298 | 14 (Core 12, Support 2) | g2-show-measurement-data-on-a-line-plot Core, 21 mm |
| G3 | 25 of 288 | 4 (all Core) | g3-interpret-charts Core, 15 mm |
| G4 | 48 of 300 | 8 (all Core) | g4-translation Core, 12 mm |
| G5 | 47 of 270 | 8 (all Core) at 2399e1c1a (19 at d8cc93106, Core 8, Support 11) | g5-read-and-plot-points-in-four-quadrants Core, 20 mm |

All 66 left are over by 29 mm or less. Most are tall charts and grids (pictograms, block diagrams, coordinate grids,
pie charts, bar charts). Tim's decision (5 Dec): G5 Support facts carry no double ten frames (fluency.year_plan), so every
G5 Support homework now fits on one page (2399e1c1a; G5 re-rendered and re-landed, verify G5 0 failures). paper_player_test, menus_test, lessonlist_test and check_pages.js NOT RUN
(no Chromium for Playwright in the cloud session).

## G1 to G5 homework: more papers on one page (5 Dec, cloud session)
Same questions and the same homework mix (Core 8 facts + 3 This year + 3 Before, Support 6 + 3 + 2); nothing assessed
changed and no drawing is smaller. PK4 and K papers are byte-identical. What changed:
- **Player (paper.js) and model (fit.py) together:** a 5- or 6-digit answer box stays a quick fact (answer line up to 24
  long; PK4 and K 18) instead of taking the full row; a "Fill in the box." fact puts its sentence beside the prompt when
  it fits; a card that is a question, one drawing and one answer (answer line, fraction boxes, word choices, words to
  circle) puts the drawing beside the answer when the drawing at its smallest fits (`.pbside`, `Card.beside`).
- **checkcard.py:** "Start measuring at [box] ..." (g1-measure-in-metres, g2-measure-and-estimate-in-inches-and-feet,
  homework Core) is now a "Fill in the box." fact with its sentence, not a card with an empty question line.
- **scheduler.py (G1 to G5 only):** scores a paper by the column mix the player picks (`fit.score`, not the tightest
  mix); puts This year's cards in the order that packs best; never ends worse than the mix it started from; Support
  keeps its picture-choice cards (`pcx`, `cpic`) while another card can be swapped; when no one swap helps, every Before
  card is swapped at once for a smaller one (a Before row packs as a facts grid only when every card is a quick fact); a
  paper still short of room tries again (other review cards, the Before swaps last, every Before card swapped first,
  and once the way the swaps ran before: the tightest mix, cards sized at half the row) and keeps the best try.
- Merged with warmups-all at d23587d00 (Support picture choices, the PK4 and K one-page work): PK4 and K run exactly
  their own code from there (renders identical to d23587d00's), G1 to G5 run `_fit_home_g15`.

Model (fit.paper_fit) over one page, homework Core / Support, landed papers before (78f2c89ea), then after:
G1 34/25 then 9/4; G2 38/19 then 12/2; G3 16/8 then 4/0; G4 30/24 then 9/1; G5 12/36 then 9/11 (242 then 61). Against
78f2c89ea, 80 papers now fit that did not; 2 that fit now do not (g5-measure-and-classify-angles and
g5-pie-charts-with-percentages homework Core, 1.2 and 7.3 mm over) and 3 over both times are further over
(g4-read-and-plot-coordinates, g5-find-the-area-of-a-rectangle-with-fractional-side-lengths, g5-the-first-quadrant,
homework Core): the model changed under them, and no swap order tried brings back the old mix.
Warm-ups 0 over before and after. Of the 11 G5 Support papers still over, 10 fit without their double ten frame fact
pictures (kept as they are). Still over: tall charts and grids (pictograms, block diagrams, coordinate grids, pie
charts) on Core. NOT measured in a browser (none in the cloud session): the side-by-side layouts need a pagecount.html run.

## PK4 and K papers onto one page: wide-picture facts on 2 columns, a wider card search (5 Dec, cloud session)
Goal: as many PK4 and K papers on one printed page as the layout allows, with nothing dropped and no picture smaller.
Composition unchanged (homework Core 5 Facts + 3 This year + 1 Before, Support 2 + 3 + 2; fluency every week; clocks
and the Support answer key unchanged). Only PK4 and K papers changed: G1 to G5 render byte-identical to before (all
five grades rendered with the old and the new code, diff -r empty), so only PK4 and K were re-landed.

What changed:
- **A wide-picture fact on 2 columns** (item field `pic_span`, handoff/assessment-player/PAPER_ITEM_FORMAT.md). An
  18 x 40 mm ten frame or a 12.6 x 51 mm dot row cannot have its 2 cm answer box beside it in a third-width card, so it
  stacked (48 to 55 mm tall). With `pic_span: 2` the card takes 2 columns of the facts grid and the box sits beside
  the picture (34.5 mm), the pair centered, 8 mm apart; a long dot row is then drawn at its full height (20 mm, at
  most 85 mm wide; it was 12.6 mm). Player: lessons/paper/paper.js (pickItem, data-span on the card, lay() gfSpan, a
  .pfside CSS rule). Model: fit.py (Card.span, gf_spans, the 8 mm gap). Scheduler: `_arrange_facts` tries every choice
  of such facts to widen with every fact order and keeps the shortest paper (it helps when 1 fact of 5 is wide: 6
  columns fill 2 rows exactly; 2 wide facts need 3 rows, so they stay stacked).
- **Smarter card choice (PK4 and K only):** the This year cards and the warm-up's first 3 cards (the Check stays last)
  are tried in every order; a swap that does not help alone is tried with the list reordered; a card's height is
  taken at its shortest width (3 or 2 to a row or the full row: the one Before card on Core homework is full width);
  32 draws of today's question and the 32 nearest earlier lessons; a second pass that also tries taller cards (a
  taller card can pair better in its row); a mental fact's swap re-arranges the facts; a swap that puts the paper on
  one page is kept even when it saves under .5 mm; a swapped card never repeats another card's words.
- A mental fact is never swapped in when it prints the same as another fact ("1 + 1 = □" and "1 + 1" both print
  "1 + 1 ="; found in a trial run; it never happened at G1 to G5).

Over one page (fit.py over_mm), landed at 78f2c89ea, then now:

| Paper | PK4 | K |
|---|---|---|
| Homework Core | 36 of 110, now 12 | 18 of 119, now 5 |
| Homework Support | 1, now 0 | 8, now 3 |
| Warm-up Core | 2, now 0 | 7, now 1 |
| Warm-up Support | 0, now 0 | 8, now 1 |
| All | 39 of 440, now 12 | 41 of 476, now 10 |

Still over (model, mm): PK4 homework Core pk-give-instructions-to-build 19.7, pk-create-own-maps-from-familiar-places
8.4, pk-copy-and-continue-simple-patterns 8.4, pk-explore-height 5.1, pk-compare-height 5.1, and 7 more at 1 to 3 mm
(pk-take-away, pk-continue-patterns-beyond-10-10-13, pk-create-simple-patterns, pk-create-own-maps-and-plans-from-
story-situations, pk-copy-and-continue-patterns, pk-verbal-counting-patterns, pk-build-numbers-beyond-10-14-20). K:
k-part-whole-model homework Core 18.6, homework Support 12.7, warm-up Core 12.5; k-tell-the-time-to-the-half-hour
homework Support 9.5 (its clock); k-count-backwards-within-10 homework Core 8.6; k-count-objects and
k-count-objects-from-a-larger-group homework Core 7.1; k-patterns-with-2d-and-3d-shapes warm-up Support 4.5, homework
Core 3.9; k-the-number-line-to-50 homework Support 1.0. These carry tall lesson questions (picture choices that need a
full row) or 3 or more picture facts; the next options are fewer facts with pictures in a week's PK4 Core homework, or
shorter variants of those lessons' own questions.

Not run: a real-browser page count of the new layout (no browser in the cloud session). The 2-column fact is modelled
from the player's CSS (picture and box side by side when they fit); Tim measures it with pagecount.html.
Seen, not changed: 30 PK4 and 12 K papers print one fact twice (same words, answer and picture), and 21 PK4 and 26 K
papers have two cards with the same words (fewer than before: 27 and 34); both come from the fluency and lesson banks.

## PK4 and K homework cut to 9 and 7 questions (5 Dec, cloud session)
Tim's decision: PK4 and K homework must fit ONE printed page, 9 questions on Core and 7 on Support (it was 6 Facts +
3 This year + 3 Before = 12 Core, 4 + 3 + 2 = 9 Support). The split, chosen by trying every option against the page-fit
model on all 229 PK4 and K lessons:
- **Core: 5 Facts + 3 This year + 1 Before = 9.** Core facts are compact (3 to a row), so a Before card costs more room
  than a fact. Model over one page: 5 + 3 + 1 PK4 56 of 110 and K 21 of 119 (worst 42 and 36 mm); 4 + 3 + 2 PK4 62 and
  K 27 (worst 47 and 41 mm); 3 + 3 + 3 PK4 53 and K 28 (worst 56 and 57 mm).
- **Support: 2 Facts + 3 This year + 2 Before = 7.** Support facts carry pictures (ten frames, part-whole) that often
  span 2 columns, so there a fact costs more room than a Before card. Model over: 2 + 3 + 2 PK4 3 and K 10; 3 + 3 + 1
  PK4 10 and K 39.
- The 3 This year cards (today's lesson, a recent lesson, the Check) stay on both. Fluency stays mixed: every week has
  fluency facts and mental skills on homework, every fluency step still comes up, and Core keeps a spaced-review fact.
  Warm-ups are unchanged (same papers), and so is every G1 to G5 paper (G1 rendered before and after: identical).
- PK4 and K homework now keep swapping cards until 15 mm to spare (`scheduler.HOME_LEAN_SMALL`; G1 to G5 keep
  `fit.LEAN`, 5 mm), for real slack where the model reads young papers short.
- Code: `fluency.HOME_SMALL` (facts), `scheduler.n_before` (Before cards); verify checks 9 and 7.

Fit model (fit.tightness) on the landed PK4 and K homework, before, then after:

| Paper | Over one page | 15 mm or more to spare | Median | Worst |
|---|---|---|---|---|
| PK4 homework Core | 110 of 110, then 56 | 0, then 16 | +65 mm, then +0.5 | +112 mm, then +42 |
| PK4 homework Support | 74 of 110, then 3 | 6, then 95 | +13 mm, then -24 | +66 mm, then +14 |
| K homework Core | 111 of 119, then 21 | 0, then 66 | +42 mm, then -17 | +100 mm, then +36 |
| K homework Support | 78 of 119, then 10 | 2, then 77 | +13 mm, then -19 | +77 mm, then +36 |

Still open: PK4 homework Core is about one page at 9 questions (half the papers still over in the model, by up to
42 mm). A real-browser page count is NOT RUN (no browser in the cloud session); Tim measures it with pagecount.html.
If PK4 Core still spills, the next options are fewer questions on PK4 Core, or smaller PK4 pictures.

Checks after the re-land: verify PK4 0 failures (440 papers), K 0 failures (476 papers), "facts in number order" on
every paper; land_papers 0 problems (PK4 110 lessons, K 119), --landed 0 problems (935 lessons, 3,740 papers);
check_choice_agree --papers 5,071 choice items, 0 failures; publish --check OK.

## Latest: all grades re-landed at 3bd3bcda4 (5 Dec, cloud session)
Fit round 3 (merged at efad732d0) gives quick facts compact pictures (18 mm, 20 mm count dots for PK4 and K) that stay
in the facts grid, lets the scheduler try every fact order and keep the best one, and makes fit.py model the picture
facts. All 7 grades were then re-rendered and re-landed in one commit (3bd3bcda4, 2,903 paper files).

Python checks at 3bd3bcda4: verify FAILURES 0 for every grade (PK4 440 papers, K 476, G1 512, G2 596, G3 576, G4 600,
G5 540; "facts in number order" passes on every paper); land_papers 0 problems for every grade; check_choice_agree
--papers 5,437 choice items, 0 failures; publish --check OK (Cloudflare 15,327 of 19,000 files, GitHub Pages 0.936 of
1 GB). Browser checks (paper_player_test, menus_test, lessonlist_test, check_pages.js, papers_print_audit, drawing
audit) NOT RUN: the cloud session cannot download Playwright's Chromium. Tim runs them in his own Claude Code.

One page, measured in a real browser (raw.githack.com, paper player print view) at 3bd3bcda4:

| Grade | Over one page | Homework Core | Homework Support | Warm-up Core | Warm-up Support | Worst |
|---|---|---|---|---|---|---|
| PK4 | 191 of 440 (was 300) | 110 | 74 | 7 | 0 | pk-create-simple-patterns homework Core, 110 mm |
| K | 202 of 476 (was 279 before the fact pictures) | 110 | 76 | 10 | 6 | k-compare-groups-by-matching homework Core, 99 mm |
| G1 | 65 of 512 (was 92) | 38 | 27 | 0 | 0 | g1-interpret-pictograms-2-5-and-10 homework Core, 59 mm |
| G2 | 59 of 596 (was 104) | 42 | 17 | 0 | 0 | g2-flexible-partitioning-of-numbers-to-1000 homework Core, 85 mm |
| G3 | 26 of 576 (was 50) | 16 | 9 | 1 | 0 | g3-translate-on-a-grid homework Support, 56 mm |
| G4 | 48 of 600 (was 77) | 30 | 18 | 0 | 0 | g4-draw-lines-and-angles-accurately homework Core, 50 mm |
| G5 | 50 of 540 (was 62) | 15 | 35 | 0 | 0 | g5-common-multiples homework Support, 69 mm |

Lists: over-one-page-<grade>.txt (sorted by mm over), every paper in pagecount-<grade>-all.txt. From G1 up, every
warm-up fits on one page except one G3 warm-up Core. What is left is homework. For PK4 and K homework Core it is structural: 12 questions at the
large young print size, plus 6 facts 3 to a row in 20 mm boxes, do not fit one page. Tim decided (5 Dec): cut PK4
and K homework to 9 questions Core and 7 Support (done, see "PK4 and K homework cut to 9 and 7" above). Many of the
other homework Support papers that spill have 3 of their 4 facts spanning 2 columns.

The grade rows below are the round 2 record; their page counts are superseded by the table above.

## Grade by grade (round 2, 4 Dec, cloud session)
This round ran in a cloud session with no web browser (the browser download is blocked there), so the browser checks
(paper_player_test, menus_test, lessonlist_test, papers_print_audit, check_pages.js, the drawing audit) and the
screenshots were NOT run. Tim runs them in his own Claude Code before anything goes to main. Python checks were run.

| Grade | Python checks (verify, choice, land_papers --landed, publish --check) | Browser checks and screenshots | Commit |
|---|---|---|---|
| G2 | verify 0 failures (2,233 bank items, 3,576 facts, 0 fallback); choice 0 on G2 papers; land 0 problems; publish OK | NOT RUN | this commit |
| G3 | verify 0 failures (2,164 bank items, 3,456 facts, 2,736 items, 576 papers, 0 fallback); choice 0 on G2 and G3 papers; land 0 problems (419 lessons, 1,676 papers); publish OK (0.90 of 1 GB) | One page measured in a real browser (raw.githack.com, paper player print view): 202 of 576 papers over one page, list in over-one-page-g3.txt, every paper in pagecount-g3-all.txt. paper_player_test, menus_test, lessonlist_test, check_pages.js, drawing audit NOT RUN. Screenshots: screens/G3/ | this commit |
| G1 | verify 0 failures (1,924 bank items, 3,072 facts, 2,428 items, 512 papers, 0 fallback); choice 0 on G1 papers (the only FAIL lines are the old K pilot papers); land 0 problems (530 lessons, 2,120 papers); publish OK (0.905 of 1 GB) | One page measured in a real browser at 3a5321f9d: 155 of 512 papers over one page (123 homework Core, 20 homework Support, 7 warm-up Core, 5 warm-up Support), by up to 119 mm; list in over-one-page-g1.txt, every paper in pagecount-g1-all.txt. paper_player_test, menus_test, lessonlist_test, check_pages.js, drawing audit NOT RUN. Screenshots: screens/G1/ | this commit |
| G4 | verify 0 failures (2,248 bank items, 3,600 facts, 2,850 items, 600 papers, 0 fallback); choice 0 on G4 papers; land 0 problems (665 lessons, 2,660 papers); publish OK | One page measured in a real browser at e1ecadaf1: 77 of 600 papers over one page (53 homework Core, 7 homework Support, 6 warm-up Core, 11 warm-up Support), by up to 64 mm; list in over-one-page-g4.txt, every paper in pagecount-g4-all.txt. paper_player_test, menus_test, lessonlist_test, check_pages.js, drawing audit NOT RUN. Screenshots: screens/G4/ (area of rectangles, calculate with timetables) | e1ecadaf1 (papers), this commit (lists) |
| G5 | verify 0 failures (2,027 bank items, 3,240 facts, 2,565 items, 540 papers, 0 fallback); choice 0 on G5 papers; land 0 problems (793 lessons, 3,172 papers); publish OK (0.912 of 1 GB) | One page measured in a real browser at 4bfbbb3e4: 62 of 540 papers over one page (29 homework Core, 21 homework Support, 8 warm-up Core, 4 warm-up Support), by up to 55 mm; list in over-one-page-g5.txt, every paper in pagecount-g5-all.txt. paper_player_test, menus_test, lessonlist_test, check_pages.js, drawing audit NOT RUN. Screenshots: screens/G5/ (angles in a triangle, percentage of an amount one step) | 4bfbbb3e4 (papers), 5c95a7a7a (lists), this commit |
| K | verify 0 failures (1,786 bank items, 2,380 facts, 2,261 items, 476 papers, 0 fallback); choice 0 on all papers; land 0 problems (119 K lessons, 476 papers, re-landed at 7c536cfe4 with the fact pictures); publish OK (0.934 of 1 GB) | One page measured in a real browser at dbdc8568e (before the fact pictures came back, so the real count is a little higher): 279 of 476 papers over one page (118 homework Core, 52 homework Support, 90 warm-up Core, 19 warm-up Support), by up to 110 mm; the page-fit model badly underestimates K cards, handed to fit round 2. List in over-one-page-k.txt, every paper in pagecount-k-all.txt. paper_player_test, menus_test, lessonlist_test, check_pages.js, drawing audit NOT RUN. Screenshots: screens/K/ (tell the time to the hour, count objects), taken at 7c536cfe4 | 6b148aa30 (papers), dbdc8568e (lists), 7c536cfe4 (re-land), this commit |
| PK4 | verify 0 failures (1,648 bank items, 2,200 facts, 2,090 items, 440 papers, 0 fallback); choice 0 on all papers; land 0 problems (110 PK4 lessons, 440 papers, re-landed at 7c536cfe4 with the fact pictures); publish OK (0.934 of 1 GB) | One page measured in a real browser at 7c536cfe4: 300 of 440 papers over one page (110 homework Core, 88 homework Support, 59 warm-up Core, 43 warm-up Support), by up to 154 mm; fit round 3 (compact fact pictures) is working on it. List in over-one-page-pk.txt, every paper in pagecount-pk-all.txt. paper_player_test, menus_test, lessonlist_test, check_pages.js, drawing audit NOT RUN. Screenshots: screens/PK/ (subitize 4 and 5, compare capacity), taken at 5e0186f91 | 7c536cfe4 (re-land), 329ce6620 (lists), 5e0186f91 (fit round 2), this commit |

G2: paper_player_test fixture moved from g2-compare-numbers-to-1000 (the re-landed paper has no clock, and its answers
changed) to g2-tell-the-time-to-the-minute homework Core (two "What time is it?" clocks; strip answers 1: 81, 9: 9:36).
The 3 failures were fixture mismatches: the new paper is right. Still to confirm in a browser: 112/0.

G3: all banks written (no fallback). Fixes on the way: fraction answers print as stacked boxes (whole, top, bottom) with
a fraction bar (render.py sets frac_boxes, paper.js draws them; documented in PAPER_ITEM_FORMAT.md); quick facts pack
densely and a Fill in the box fact puts its number sequence under its words. One page is the open item: 202 of 576
papers spill onto a second page in the player (122 homework Core, 67 homework Support, 12 warm-up Core, 1 warm-up
Support), by up to 99 mm. The cause is that warmup/fit.py (which the generator uses to swap cards so a page fits)
does not model the player's real layout (2-column Fill in the box facts, wrapped prompts, full-width picture cards).
Next: fit.py is being matched to the player, then G2 and G3 are re-rendered, re-landed and measured again. Papers
that still do not fit after the swaps the generator already does need a content decision from Tim.
Page count tool: handoff/warmups-all/pagecount.html?list=pagecount-g3.txt&n=8&all=1 (served from a pushed commit).

G1: all banks written (no fallback). Fixes in this grade: a Support quarter-turn question no longer has two right
answers (no way is named, so only one choice is a quarter turn, and the choices are shuffled); the homework answer
strip reads a stacked fraction choice as 1/2 (it read 12). Lesson data noted, not changed: the tell-time-to-the-hour
Check is about minutes past, and its if_stuck names Order lengths and heights (from prereq.json). One page is still the
open item, as for G3: fit.py is being matched to the player, then G1 to G3 are re-rendered and measured again.

Re-measure after the page-fit model was matched to the player (commit e2cc3a63a, G1 to G3 re-rendered and re-landed):
G1 92 of 512 over one page (was 155), G2 104 of 596, G3 50 of 576 (was 202). About half are over by 10 mm or less.
Lists: over-one-page-g1.txt, -g2.txt, -g3.txt; every paper in pagecount-g1-all.txt, -g2-all.txt, -g3-all.txt.

G4: all banks written (no fallback); the K, G4 and G5 bank audits were merged first. Found in the G4 screenshots
and being fixed for the next re-land: (1) narrow quarter-width cards can be too small for what is in them (a 4 or
5 digit answer box pokes past the card border, a prompt like "930 + ? = 1,000" runs into the next card); fit.py is
getting a minimum card width from its widest line. (2) A compare fact said "Fill in the box." with no hint to write a
sign: it now says "Write <, > or =." (render.py; fit.py and paper.js treat it like Fill in the box). Lesson data noted,
not changed: calculate-with-timetables' prerequisite card's if_stuck names Convert between metric and imperial units.

G5: all banks written (no fallback). Found in the G5 screenshots and fixed for the next re-land: (1) big numbers in
mental and division facts had no commas ("8100 ÷ 9"); mental.py, render.py and steps.py now print 8,100 (a39fa8bac).
(2) Fractions that come from lesson data (class sfrac) printed flat, so "1/4 of 20" read "14 of 20"; paper.js now
stacks them (2431cd187, player only, no re-land needed). Still open: dense fact order can read 1, 2, 3, 5, 4 (fit
round 2 is fixing it); the protractor arm crosses its 120 label; a point label can sit on the axis numbers.

K: all banks written (no fallback). Found in the K screenshots and fixed: (1) quick facts lost their pictures in the
paper JSON, so "How many?" showed no dots and Support facts had no ten frames (render.py, c13f810aa; K and PK4 re-landed
at 7c536cfe4, G1 to G5 Support get them at the next re-land). (2) A picture choice built from nested SVGs (the capacity
cups) was counted as several pictures and drawn tiny (paper.js sizes only the outer SVG, 7f699cee1). Still open: K papers
often spill one or two cards onto page 2; picture choices like the cups and straws print small. (Support clocks showing the key is correct: the
key belongs on PK4 to G2 Support papers.)
Lesson data noted, not changed: the slug k-measure-length-in-centimetres uses UK spelling.

PK4: all banks written (no fallback). The screenshots at 5e0186f91 show the fact pictures back (dot cards, ten
frames, Support part-whole frames). The papers are still the 7c536cfe4 landing; facts in number order arrive with
the next re-land. Still open: almost every PK4 paper spills one card onto
page 2, because each Support fact with a picture takes a whole card and some take a full row; fit round 3 makes those
pictures compact. Content to look at: "Is it full or empty?" shows a full and an empty cup side by side, so the question
has no single answer; a one-dot "How many?" sometimes draws one large loose counter instead of a dot card.

## Done
- **Shared generator** (`lessons/_kit/warmup/`):
  - `catalog.py`: all 935 lessons. The 689 calendar lessons take their strand from prereq.json. The 246 enrichment lessons get a strand from their title and standards, and a week from their White Rose block. Each lesson is assigned to a bank, and the catalog gives its school day.
  - `bank/`: one item bank per strand under a written contract (`bank/__init__.py`). Each bank provides `make`, `review` and `solve`, and gives every picture a `min_h_mm`.
  - `checkcard.py`: the lesson's own Check is today's prerequisite card. 931 of 935 lessons have one; the rest get a generated question.
  - `fluency.py` and `mental.py`: fluency is interleaved and spaced from week 1 (Tim's update). Each row is about half facts from the plus and times strands run side by side, and about half rotating mental skills (MIXED_SKILLS.md forms, our own items).
  - `fit.py`: a one-page budget in mm. It swaps cards when a page would not fit.
  - `verify.py`: recomputes every answer.
  - `check_pages.js`: checks overflow, small pictures (under 60% fill) and drawings cut off.
  - `audit.py`: renders random papers to PNG with a contact sheet.
  - `land_papers.py --dir/--only/--landed`, and `check_choice_agree.py --papers`.
- **Banks:**
  - CPV (coordinator, from the pilot, plus Roman numerals, negative numbers and number words).
  - Written by the strand agents: addsub, muldiv, fdp, measure, geometry, stats, algebra. Each covers its G2 lessons, plus review domains for PK to G1 content (algebra covers all 21 of its G4 and G5 lessons).
- **Fluency coverage** (`FLUENCY_COVERAGE.md`): G3, G4 and G5 reach all 78 facts from 1 × 1 to 12 × 12. G5 reaches all 144 ÷ facts, written three ways. Each mental skill comes back every 2 weeks.
  - All 31,200 planned facts recompute, with no repeats in a row.
  - The file has the G2 and G4 week-by-week mix.
- **Clocks:** the shared `clock.py` `clock_svg` everywhere, 4.5 cm. The key is on PK4 to G2 Support only.
- **G2 landed:** 149 lessons, 596 papers, plus parts.json, in `lessons/papers/<slug>/`.
- **Checks at the last commit (G2):**
  - verify: 0 failures, 2,233 bank items recomputed, 0 fallback.
  - Facts: 3,576, all recomputed.
  - Choice check: 618 items, 0 failures.
  - check_pages: 300 papers, overflow 0, cut 0, small 12.
  - `land_papers --landed`: 281 lessons, 1,124 papers, 0 problems.
  - menus_test 106/0, lessonlist_test 2879/0, paper_player_test 107/0.
- **Screenshots:** `screens/`, Core and Support warm-up and homework for two G2 lessons.

## Not done
- **G2 drawing audit:**
  - The measure re-run was not done. Two items are open: clock choices are under 4.5 cm on homework (the plan is "Write the time" with one clock), and the week and 24-hour strips have small labels. The measure first-pass PNGs are only in that agent's worktree, not committed.
  - The CPV audit has no re-run.
  - The algebra re-run was not checked page by page by eye.
  - `DRAWING_AUDIT.md` is not written yet. The per-strand notes are in `audit/<bank>/list.md`.
- **The 12 small G2 pictures:** mostly the lessons' own Check drawings. 8 homework pages are estimated 2 to 6 mm over by `fit.py`, but measure as fitting in the browser.
- **All other grades (PK, K, G1, G3 to G5):** most banks have only their G2 lessons. Lessons of other grades fall back to the pilot generators (verify counts these). The previously landed CPV pilot papers of other grades are not re-rendered.
- **`papers_print_audit.js`** (on assessment-player) has not been run.
- **Merge origin/main:** main was merged in at f786fe467. A final merge is still to do.

## Next
0. assessment-player is on main now. Merge origin/main first: paper_player_test then fails 3 (109/3), all on the shared clock and the homework answer strip in the re-landed g2-compare-numbers-to-1000 papers. Fix the papers, or update the test fixture if the new paper is right, until the test passes 112/0.
1. Phase 2, per bank: every lesson of every grade. Send each agent its Phase 2 (they keep their worktree branches `warmups-<bank>`).
2. Move the two times-table lessons filed under measure to muldiv in `catalog.py`.
3. Run the full audit with 30 papers per strand, then write `DRAWING_AUDIT.md`.
4. Render all 935 lessons, land them (`land_papers.py --dir ... --only ...`) and run all the checks.
5. Merge origin/main, run the tests, and message the coordinator with screenshots per grade.
