# cpv-lesson-fixes: status

Owner from 4 Dec: the coordinator's sub-session (brief: `handoff/subsessions/cpv-lesson-fixes.md` on main). Recipe: `RECIPE.md` in this folder (Tim approved it on 4 Dec; `SPED_ELL_DECISIONS.md`, "CPV lesson-fix recipe"). Nothing goes to main from here; the coordinator merges.

## Done
1. **The 4 older slide problems, fixed in the generator** (`lessons/_kit/render_html.py`, `render_site.py`), for every lesson that is re-rendered:
   - "&gt;" and "&lt;" no longer show as text (Let's learn words, You Do answers, exit answers, slide notes, the guide panel's key words);
   - letter choices under a picture ("A" "B") are choice boxes, like the sheet;
   - word choices ("is less than" "is greater than") are two separate word boxes to circle;
   - number lists to circle ("489 498 849 839") have even gaps.
   The choice CSS is inlined only on slides that use it, so `player.css` is unchanged.
2. **The 15 Grade 2 lessons** (done before 4 Dec by the stopped helper) re-rendered with the fix. Only `index.html` changed; sheets did not change.
   Before/after: `g2-compare-numbers-to-1000/slidefix-{before,after}-slide{6,7,12,20}.png` (6 Let's learn, 7 I Do A/B, 12 word boxes, 20 number gaps).

## Tests (4 Dec, step 1-2)
- `menus_test.js`: 110 passed, 0 failed.
- `pl1_player_test.js` on main's 6 lessons: 12 fails, all "tool feedback" (the known main failures).
- `pl1_player_test.js` run on the 15 changed G2 lessons (a scratch copy with only the lesson list changed): 30 fails, all "tool feedback", exactly the same 30 as before the fix. **0 new failures.**

## Rollout (step 3)
The CPV intervention rungs use the grade lessons themselves (`lessons/intervention/intervention_units.json`: every rung step is a PK4 to G5 CPV lesson), so fixing the grades covers the rungs.

| Grade | Lessons | State |
|---|---|---|
| G2 | 15 | done |
| PK4 | 49 | in progress |
| K | 38 | in progress |
| G1 | 17 | to do |
| G3 | 6 | to do |
| G4 | 15 | to do |
| G5 | 7 | to do |

## Small slides (for the slide-size fix; Tim's 4 Dec "problems fill the space" rule)
This branch makes nothing smaller: the choice boxes and gaps keep the slide's existing text size. Not fixed here (the slide-size audit, branch `slide-size-audit`, leads that fix). Clearly small in the slides this branch changes:
- every lesson: the You Do answer list and the Exit ticket cards;
- G2 Compare numbers to 1,000: We Do 5 "153 ☐ 160", Extra Practice 3 "392 ☐ / 300 + 90 + 2", 4 "489 498 849 839", 6 "621 > 6☐4";
- in general, any problem whose work is a single text line with no picture (it shows at the "huge" text size, about a third of the slide).
More from the rollout will be listed here.

## Left
- The answer boxes stay in the old style until the joined-box job lands (not this branch).
- Warm-ups and homework are not touched here (branch `warmup-audit`).

## Questions for Tim
- None yet.
