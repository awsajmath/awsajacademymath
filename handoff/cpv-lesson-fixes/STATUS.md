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
| PK4 | 49 | in progress (28 pushed) |
| K | 38 | **done** (see below) |
| G1 | 17 | in progress |
| G3 | 6 | in progress |
| G4 | 15 | in progress |
| G5 | 7 | in progress |

## Small slides (for the slide-size fix; Tim's 4 Dec "problems fill the space" rule)
This branch makes nothing smaller: the choice boxes and gaps keep the slide's existing text size. Not fixed here (the slide-size audit, branch `slide-size-audit`, leads that fix). Clearly small in the slides this branch changes:
- every lesson: the You Do answer list and the Exit ticket cards;
- G2 Compare numbers to 1,000: We Do 5 "153 ☐ 160", Extra Practice 3 "392 ☐ / 300 + 90 + 2", 4 "489 498 849 839", 6 "621 > 6☐4";
- in general, any problem whose work is a single text line with no picture (it shows at the "huge" text size, about a third of the slide).
More from the rollout will be listed here.

### K (38 lessons, done)
- Every lesson: a partly worked We Do 1 of the I Do type, the first 3 You Do are ★ and one type (later ones after them), teacher words and "If stuck" (with a reteach) on every problem, plain-English word problems with Qatar names, "TA" to "instructional assistant", "test" to "check" or "assessment".
- Also fixed (outside the recipe): wrong support tools (quarter turns, geoboards) in Count on from any number, Count within 20 and Groups of tens and ones.
- **Page limit:** the 4-page K sheet holds only 1 or 2 You Do, so the 3 ★ in a row are complete on the slides, and the rest go to Extra Practice. Some late We Do and ★★/★★★ problems are now on the slides only (Extra Practice is capped at 2 pages). See the question below.
- Tests: menus_test 110 passed, 0 failed. pl1_player_test on the 38 K lessons: 75 "tool feedback" fails, the same 75 as before the rollout; 0 new.
- Before/after (We Do 1 slide): `k-compare-numbers/`, `k-understand-11-12-and-13/`, `k-1-more-and-1-less/` (`before-wedo1.png`, `after-wedo1.png`).

## Left
- The answer boxes stay in the old style until the joined-box job lands (not this branch).
- Warm-ups and homework are not touched here (branch `warmup-audit`).

## Questions for Tim
1. **K sheets: allow a 5th page?** The 4-page K sheet fits only 1 or 2 You Do, so the 3 ★ of one type are not all on paper, and a few lessons now print fewer You Do than before because the new We Do 1 takes room. **Recommendation: yes, 5 pages for K** (as G1 to G5 have), then re-render K.
2. **"altogether" to "in all":** in PK4, helpers changed "altogether" to "in all" also where it was a taught key word and in the "I can" line (Bonds to 10 with 3 parts, Combine 2 groups, the subitising lessons). **Recommendation: keep "in all"** (the same question verb everywhere, DESIGN_RULES 5); say so and I will make it consistent.
