# cpv-lesson-fixes: status (4 Dec)

Owner from 4 Dec: the coordinator's sub-session (brief: `handoff/subsessions/cpv-lesson-fixes.md` on main). Recipe: `RECIPE.md` in this folder (Tim approved it on 4 Dec; `SPED_ELL_DECISIONS.md`, "CPV lesson-fix recipe"). Nothing goes to main from here; the coordinator merges.

## Done: all 147 Counting and Place Value lessons
| Grade | Lessons | State |
|---|---|---|
| PK4 | 49 | done |
| K | 38 | done |
| G1 | 17 | done |
| G2 | 15 | done (by the stopped helper; re-rendered with the slide fix) |
| G3 | 6 | done |
| G4 | 15 | done |
| G5 | 7 | done |
| CPV intervention rungs | (same lessons) | done: every rung step in `lessons/intervention/intervention_units.json` is one of the PK4 to G5 CPV lessons above |

**1. The 4 older slide problems, fixed in the generator** (`lessons/_kit/render_html.py`, `render_site.py`), in every lesson that is re-rendered:
- "&amp;gt;" and "&amp;lt;" no longer show as text (Let's learn words, You Do answers, exit answers, slide notes, the guide panel's key words);
- letter choices under a picture ("A" "B") are choice boxes, like the sheet;
- word choices ("is less than" "is greater than") are two separate word boxes to circle;
- number lists to circle ("489 498 849 839") have even gaps.
The choice CSS is inlined only on slides that use it, so `player.css` is unchanged. Before/after: `g2-compare-numbers-to-1000/slidefix-{before,after}-slide{6,7,12,20}.png`.

**2. The recipe in every lesson's def file** (`lessons/_kit/defs/<lesson>.py`: wording edits in place plus a "CPV pilot" block at the bottom using `defs/_cpvfix.py`):
- a new, partly worked We Do 1 of the I Do type (the first step is shown; students do the last step); for PK4 and K, part of the action is shown (the first objects counted, the first part drawn);
- the first 3 You Do are ★ and one problem type; harder ones follow and go to Extra Practice;
- plain-English word problems (short sentences, present tense, "How many ...?"), Qatar names (Aisha, Mona, Amir, Noor, Rami, Omar ...); the math is unchanged;
- "Teacher words" and "If stuck" (the prerequisite to reteach, with a ready reteach) on every problem;
- "TA" to "instructional assistant", "test" to "assessment" or "check", US spelling.
No pictures had to be added: every I Do 1 already had one.

**Also fixed on the way** (existing errors): wrong support tools (quarter turns, geoboards) in K Count on from any number, Count within 20 and Groups of tens and ones; wrong No writing answers in PK 1 less (exit: answer 4 for "before 3", now 2) and a few garbled No writing prompts in PK4; a clipped We Do 1 line in K 1 more and 1 less.

## Tests
Main has 13 known "tool feedback" fails in `pl1_player_test.js` (12 FAIL lines on its 6 lessons). I ran a scratch copy of `pl1_player_test.js` with only its lesson list changed, on the changed lessons, and on the same lessons before this branch's work (a worktree of the branch's start):
| Lessons | After | Before | New |
|---|---|---|---|
| G2 (15) | 30 FAIL, all "tool feedback" | the same 30 | 0 |
| K (38) | 75 "tool feedback" | the same 75 | 0 |
| PK4 (49) | 97 "tool feedback" | the same 97 | 0 |
| G3 + G5 (13) | 25 "tool feedback" | the same 25 | 0 |
| G1 + G4 (32) | 63 "tool feedback" | the same 63 | 0 |
`menus_test.js`: 110 passed, 0 failed (after each grade and at the end).

## Slide content bugs (Tim, 4 Dec; `SPED_ELL_DECISIONS.md` "Slide fill on everywhere; slide content bugs"): pilot on G2 Compare numbers to 1,000
All six are fixed in the generator (`lessons/_kit/render_html.py`). **Only the pilot lesson is re-rendered; the rollout waits for Tim's OK.**
1. **You Do rows show the problem:** each row (You Do and You Do answers) shows the instruction and the problem itself: its work line ("757 ☐ 747") or a small copy of its picture.
2. **Inline choices are separate boxes to circle, no letters,** kept side by side on one line (also with slide fill on).
3. **Every "Which ...?" has a way to answer:** "Which is greater: 46 or 64?" becomes "Which is greater? Circle." (over the picture, or over the 2 numbers in boxes when there is no picture); other "Which ...?" lines get "Circle it." or a box.
4. **No stray "A B":** the A and B beside the options in the picture get the choice box, and the separate letter line goes (slides only; the sheet keeps its boxes).
5. **No "&amp;lt;" as text** (already fixed in step 1).
6. **"38 ☐ 83: write < or >"** becomes the instruction "Write < or >." over the problem "38 ☐ 83" (Check and Warm-up slides).
Before (main) and after, with slide fill on (`#fill=1`, player.js from `slide-size-audit`), 1366 x 768: `g2-compare-numbers-to-1000/content-fix/<slide>-{before,after}.png` for check, learn, ido-ab, wedo-words, youdo, youdo-answers, greatest.
Tests: `menus_test` 110 passed, 0 failed; `pl1_player_test` on the lesson: the 2 known "tool feedback" fails, as before.
Note for the slide-size audit script: it still counts items 2, 3 and 4 on this lesson because it looks only for `.sbox` (the new boxes are `.spick` and `.sch`) and flags every You Do row whatever the row shows (the problem is now in `.yw` or `.ymini`).

## Before/after screenshots (We Do 1 slide, 1366 x 768)
In this folder, `<lesson>/before-wedo1.png` and `after-wedo1.png`:
- PK4: `pk-1-more`, `pk-find-4-and-5`, `pk-represent-4-and-5`
- K: `k-compare-numbers`, `k-understand-11-12-and-13`, `k-1-more-and-1-less`
- G1: `g1-compare-numbers`, `g1-numbers-to-20`, `g1-partition-numbers-to-100`
- G3: `g3-round-to-the-nearest-10`, `g3-partition-numbers-to-1000`, `g3-represent-numbers-to-1000`
- G4: `g4-numbers-to-10000`, `g4-round-within-100000`, `g4-compare-and-order-numbers-to-100000`
- G5: `g5-powers-of-10`, `g5-compare-and-order-any-integers`, `g5-round-any-integer`
- G2: the stopped helper's `before-/after-slides.png` and `-sheet.png` in each G2 folder.

## Page limits (what does not fit on paper)
- **PK4 (2-page sheet):** page 2 holds 2 You Do beside the exit ticket. In about half the PK4 lessons the 3rd ★ is the first problem on Extra Practice (all 3 are on the slides). In 10 lessons (Represent, Subitise, Sort, Verbal counting) all 3 fit, because the helper made some existing **sheet** pictures smaller (for example the camels in Represent 4 and 5 from 96 to 54) and removed extra writing height; the slides are unchanged.
- **K (4-page sheet):** only 1 or 2 You Do fit, so the 3 ★ are complete on the slides only; a few lessons now print fewer You Do than before (the new We Do 1 takes room). See question 1.
- **G1 to G5 (5 pages):** all 3 ★ are on the sheet, except G1 Flexibly partition and G1 Order objects (2 of 3). To make room, later We Do problems moved to Extra Practice, as in the G2 pilot.
- **Slides only:** Extra Practice is capped at 2 pages, so in many lessons some late We Do and ★★/★★★ problems are now on the slides only.

## Small slides (for the slide-size fix; Tim's 4 Dec "problems fill the space" rule)
This branch makes nothing smaller on slides. Not fixed here (branch `slide-size-audit` leads that fix). Clearly small in the lessons this branch changed:
- every lesson: the You Do answer list and the Exit ticket cards;
- any problem whose work is a single text line with no picture, for example: G2 Compare numbers to 1,000 (We Do 5, Extra Practice 3, 4, 6); G4 10, 100, 1,000 more or less and Compare to 100,000 (You Do ★ 1 to 3, Exit 1); G5 Compare (You Do 1 to 3), Powers of 10 ("612 × 10", "58 × 100", "39,000 ÷ 100"), Round (You Do 3), Read and write ("Write in digits"); G1 Count on to 120 (We Do 1 and the other tracks).

## Existing issues found, not fixed (outside the recipe)
- PK Double to 8 (make a double), I Do 2: the No writing answer is "2" (choices 1, 2, 3) for "double 4 is 8".
- PK Composition to 10, exit: the No writing prompt reads 'Say: "The whole is 8?'.
- K Count by making groups of tens: the You Do support cards point to the geoboard tool.
- G1 Count in 2s, 5s and 10s and Count in 3s; G3 Partition: a number track or number sentence in a problem's work area does not show on the slide (generator). The new We Do 1s put it in the picture instead.
- G5 Powers of 10: the × 1,000 chart in the new We Do 1 uses the lesson's existing long-arrow chart; it changes with the other charts when `pv_shift` gets hops (DESIGN_RULES).

## Slide builder rollout (4 Dec, evening): state when work stopped (usage limit)
Builder (`render_html.py`, `render_site.py`): the 6 content fixes, bigger You Do problems and choice boxes, one You Do problem per slide (Simplify 7), joined answer boxes on slides (paper-pilot's `jbox`, merged from `paper-pilot`; blanks mapped from the answer's words; one clause per line; joined end and halfway boxes on rounding lines), `lessons/papers/<slug>/exit.json` (awsaj-paper/1) per lesson. Tim's answers: K sheets 5 pages, "in all" across PK4 and K, PK4 sheet pictures full size.
Grade split with paper-pilot: **PK4 and K are this branch's; G1 and G2 are paper-pilot's; G3 to G5 are on paper-pilot.**
- **K (119 lessons): done** with the current builder (full renders: 5-page sheets, "in all", one You Do per slide, joined boxes, exit.json). Content audit 1 hit (k-recognise-notes-us-dollars-cents "Which note is worth more?", not CPV). No lost Tier 2 notes or tool data (distinct texts compared with HEAD; only duplicate copies from the old You Do list went). menus_test 110/0; pl1 on the 38 CPV K lessons: the same 75 "tool feedback" fails as before, 0 new. No embedded fonts.
- **PK4: NOT yet re-rendered with the newest builder.** Its pages have the content fixes and bigger You Do row pictures, but not one-You-Do-per-slide, joined boxes or exit.json; pk-1-more and pk-represent-6-7-and-8 have them. Next: `rollout.py pk` (slides) plus full renders for pk-find-1-2-and-3, pk-find-6-7-and-8, pk-play-with-and-build-doubles (dot card fix in the defs, not yet on the pages).
- Lesson-error fixes in the defs: PK4 dot cards (3 lessons), G1 Recognise tens and ones exit ("Is Tiny right?"; paper-pilot renders G1).
Screenshots: `content-rollout/`, `one-problem-per-slide/` (PK4, G2, K), `joined-boxes/` (G3 slides 10 and 11, G2, G5, PK4).

## Left
- The answer boxes stay in the old style until the joined-box job lands (not this branch).
- Warm-ups and homework are not touched here (branch `warmup-audit`); some warm-ups still say "Find how many altogether".
- Merge to main: the coordinator.

## Questions for Tim
1. **K sheets: allow a 5th page?** The 4-page K sheet fits only 1 or 2 You Do, so the 3 ★ of one type are not all on paper. **Recommendation: yes, 5 pages for K** (as G1 to G5 have), then re-render K.
2. **"altogether" or "in all"?** Some PK4 and K lessons teach "altogether" as a key word and stem ("There are ___ altogether."). Helpers changed it to "in all" in Bonds to 10 (3 parts), Combine 2 groups, the subitising lessons and K Count by making groups of tens, but kept it in Represent 1 to 3, 4 and 5, 9 and 10 and Find 0 to 5. **Recommendation: "in all" everywhere** (the same question verb, DESIGN_RULES 5); say so and I will make it consistent.
3. **PK4 sheet pictures made smaller to fit 3 ★:** keep (all 3 ★ on paper) or put the pictures back at their old size (the 3rd ★ goes to Extra Practice)? **Recommendation: put them back**, because the focus picture should be big (DESIGN_RULES 3), and the 3rd ★ is still on the slides.
