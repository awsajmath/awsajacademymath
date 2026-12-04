# cards-complete: STATUS

Tim (4 Dec): each lesson's "No writing access cards" file (`lessons/<slug>/cards.html` and `cards.pdf`) holds EVERY card the lesson needs, ready to cut. That means number, digit and arrow cards, yes / no, true / false and the other pairs, and the lesson's word and picture cards. There is no "From the master set" page and no link to it. The master set page itself (`lessons/cards/master.html`, master_digits, master_time_fractions) stays.

## Done
- `lessons/_kit/nopencil_cards.py` `build()`: prints all of `needs(L)`; no master list page or master footer. Digit card rows are 46 mm (was 50 mm), so 20 digit cards and a two-line title fit on one A4 page.
- `lessons/_kit/rebuild_cards.py` (new): rebuilds only the cards files from the defs, without a full `render_site.py` run, and flags any PDF whose page count is not its sheet count (overflow). It rebuilt 505 lessons: 0 overflow.
- `g1-the-5-and-10-times-tables`: its def does not load (an existing check fails: wedo[3] prompt "3 × 10 = ___ × 5. Show the missing number ..." is two sentences). Its cards were rebuilt once with that check relaxed; the def is not changed. Fix the prompt in `lessons/_kit/defs/g1_the_5_and_10_times_tables.py` so later builds include it.
- `lessons/_kit/nopencil_guide.py` and `lessons/cards/nopencil_guide.*`: the guide now says the lesson's cards are complete; the master set is optional.
- No lesson cards file mentions the master set (0 of 506).

## Page counts (506 lessons)
1 page: 36 · 2: 76 · 3: 70 · 4: 112 · 5: 114 · 6: 54 · 7: 20 · 8: 10 · 9: 11 · 10: 1 · 12: 1. The longest are money and number word lessons (g2-add-money-us-dollars-cents 12 pages, 105 cards; g1-write-numbers-to-100-in-words 10). Lessons with numbers above 20 now carry their own 20 digit cards (1 page) and, from 100, 27 arrow cards (1 page).

## Examples (`handoff/cards-complete/`)
- `pk4-pk-1-less.png` (2 pages), `g2-g2-solve-one-step-word-problems-using-bar-models.png` (5 pages; it was 2 pages with "From the master set", `before-g2-from-main.png`), `g1-g1-10-more-10-less.png` (5 pages).
- No G5 lesson has No-pencil cards (cards exist for PK4, K, G1 and G2 only), so the third example is G1.

## Tests
- cards_test: 27010 passed, 32 failed (the 32 known PK fails).
- menus_test: 110 passed, 0 failed.
- nopencil_test: its cards check is now stricter (the lesson's own cards.pdf must hold every card and must not mention the master set). Its board checks crash on some PK lessons on main as well (TypeError reading 'k'; pk-copy-and-continue-simple-patterns, after pk-deepen-understanding), and 2 board fails (pk-compare-amounts pre-1, pk-conceptual-subitising-to-10 youdo-3) are the same on main. 
- nopencil_test one lesson at a time: 40 PK lessons, 0 cards fails, 1 crash (pk-copy-and-continue-simple-patterns, same on main). It is slow (about 1 min a lesson), so the run stopped at the 30 min limit.
- `cards_complete_check.py` (new, no browser): nopencil_test's card rule on all 506 lessons, the lesson's own cards.pdf alone. 3 lessons flag, none caused by this change:
  - g1-shape-patterns-with-turns: the long turn cards wrap onto two lines, so the text match misses them (same on main; the cards are printed).
  - g1-make-patterns-with-2d-and-3d-shapes: the def now says "rectangular prism" (US wording); the lesson page still says "cuboid" until the page is re-rendered. The cards follow the def.
  - g2-reasoning-about-multiplication: a word card on the lesson page has an empty choice (`['', '5 + 4']`, "Show the card:  or 5 + 4?"). This is a content bug in that lesson.
  On main the same check (lesson file plus master set) flags 26 lessons.

## Merge with main (4 Dec, later)
- origin/main merged; 161 cards files conflicted (G1 and K re-renders on main). Took main's side for those, then ran `rebuild_cards.py` on the merged defs: all 506 lessons rebuilt, 0 overflow, 0 skipped (`g1_the_5_and_10_times_tables` loads on main now).
- Tests after the merge: check_guide3 935 lessons, 19637 slides, 0 failures; cards_test 27056 passed, 32 failed (the known PK fails); menus_test 110 passed, 0 failed; cards_complete_check the same 3 known flags (see above). 0 cards files mention the master set.

## Merge with main again (after lesson-errors-4 and player-requests)
- origin/main merged; 20 cards files conflicted, took main's side, then `rebuild_cards.py` again: 506 lessons, 0 overflow, 0 skipped.
- check_guide3 935 lessons, 19808 slides, 0 failures; cards_test 27053 passed, 32 failed (the known PK fails); menus_test 110 passed, 0 failed; cards_complete_check the same 3 known flags.
