# Best tools for every problem (brief for the all-lessons wave)

Tim (teacher, curriculum lead), 27 Nov: "for each lesson we need to identify the 2-3 best tools for each problem and have
them automatically appear on the teacher guide side bar to open. Note- some of the best tools might not even be built OR
conceived yet. But these are the best tools for pedagogy for teaching, visualising, and bridging student understanding."
And: "also for the visual concrete portion try to have a tool that is made to correspond to each of these as well."

Your job, per lesson def: give EVERY problem (4 warm-up boxes, checks, I Do, We Do, You Do, exit) its 2-3 best tools,
ranked, pre-loaded with that problem's values; and give its Visual / concrete support card a concrete tool and a visual
tool. Read lessons/HANDOFF.md first (all rules). Branch: your own, from drafts-w09. Touch only your lessons' defs.

## What is built (infrastructure, branch besttools)
- `lessons/_kit/tools_catalog.py`: every tool the player opens today (EXISTING, 71 keys incl. variants) and the PLANNED
  tools (26, ranked). Human copy: `handoff/team/TOOLS_CATALOG.md` (regenerate: `cd lessons/_kit && python3 tools_catalog.py`,
  which also checks the catalogue against the keys registered in lessons/player/*.js). Each entry: key, name, what it
  shows, best for (concepts / CCSS / grades), setup keys and an example. Planned entries add a build spec, priority,
  estimated use and "use today instead".
- `lessons._gd(..., best=[...])`: the problem's best tools (same dicts as `tools=`). `lessons.set_best(L, {...})` does
  the same after the def is built (for defs that pop / patch notes later). Unknown key = ValueError at render.
- `lessons._gd(..., support=dict(concrete=..., concrete_tool={...}, visual=..., visual_tool={...}, ...))`: the support
  card's own tools. `lessons.set_support_tools(L, {...})` does it after the def is built.
- Player (lessons/player/player.js, nav.js, dock.js, player.css): the current problem's row "★ Best tools" is FIRST in
  the teacher guide (side, top or bottom; one guide), buttons 1-2-3 in rank order, 56 px touch targets, each opens its
  tool pre-loaded (the existing open code). Planned tools are grey "coming soon" chips: tap for what the tool will do and
  a 💬 button that opens the feedback dialog on that tool and problem. Several problems on one slide (warm-up, You Do):
  each box has its own row, and the picked problem's row is pinned on top ("★ Best tools · Warm-up 2"). The support card
  shows "✋ Concrete tool" and "👁 Visual tool" rows under its Concrete and Visual parts. A note with no best shows its
  first 3 tools on top as "Tools" (fallback). Print (teacher wording, Cards and Table): "Best tools: 1. ... · 2. ... ·
  3. ... (coming soon)" and each support part's "Tool: ...".
- Checks: `publish_main.py` prints `WARN <id>: best tools: ... | support tools: ...` (WARNING only, not a gate failure
  yet; the cache is not touched). `python3 best_tools_report.py [--missing] [--all] [IDS]`: coverage and how often each
  tool is chosen, planned tools first (the build-priority list for the tool builders).
- Pilots (done, copy their style): defs/k_part_whole_model.py, defs/g3_fractions_on_a_number_line.py,
  defs/g5_multiply_fractions_by_fractions.py (see the `set_best` / `set_support_tools` blocks at the end of each).

## How to choose the best tools (pedagogy first)
1. **Make the problem's structure visible.** Ask: what is the mathematical structure of THIS problem (part-whole,
   equal groups, comparison, place value exchange, fraction of a whole, intervals on a line, area as rows × columns,
   time as a duration...)? The best tool is the one where a student SEES that structure, not the one that just shows
   the answer. 7 + 2 = ? is part-whole; 45 − 28 "how many more" is comparison (bar model compare, not take-away
   counters); 2/3 × 4/5 is an area; 3/4 on a line is 3 hops of 1/4.
2. **Rank 1 = the lesson's own model** (the picture on the sheet / slide: the lesson's number line, bar, part-whole,
   array, grid). The teacher's words and the tool then match the page.
3. **Rank 2 = the bridge one step more concrete or one step more abstract** (concrete → pictorial → abstract, CPA).
   For a picture problem, rank 2 is usually the concrete twin (ten frame with two colors, base-ten blocks, fraction
   strips, paper folding). For a calculation, rank 2 is the written method that the model explains (column method
   after base-ten blocks; equation after the bar).
4. **Rank 3 = a different view of the same idea** that deepens it (a number line beside a bar, a fraction wall to see
   equivalence, a hundred square for patterns), or the non-example tool (unequal parts, a balance that does not level).
5. **Grade-appropriate.** PK-K: concrete and pictures (objects, counters, fingers, ten frames, dot cards, number track,
   part-whole mat, balance, shapes). G1-2: ten frames, rekenrek, bundles / base-ten, number line with jumps, bar model,
   hundred square, money, clock. G3-5: number lines (fractions, decimals), fraction bars / wall, arrays → area model,
   place value chart (counters, exchange), column method, double number line, grids, protractor, coordinate grid. Do not
   give G5 a counting tool when the structure is multiplicative; do not give K a column method.
6. **CCSS.** The tool must serve the standard the problem practises (lesson `ccss`, and warm-up `strand`). Warm-up
   boxes review older skills: choose tools for THAT skill, at THAT grade level, not today's lesson.
7. **Planned tools are allowed and wanted** when they are truly the best (e.g. `areamodel` for fraction × fraction,
   `base10` for regrouping, `fractionstrips` for equivalence, `doublenumberline` for improper fractions and
   conversions, `barbuilder` for word problems). But ALWAYS include at least one BUILT tool in the 2-3, so the teacher
   has something to open today (the catalogue's "use today instead" names it). A planned key that is the best goes
   first; the built stand-in goes second.
8. **Not the same tool three times.** Two setups of one tool are fine only when the problem has two parts (8 and 10
   intervals). Prefer three different views.
9. **New tool idea?** If the best tool for a problem does not exist and is not in PLANNED, add it to PLANNED in
   tools_catalog.py (key, name, est, grades, CCSS, one-line purpose, build spec, setup keys, example, bridges, near) in
   your branch, re-run `python3 tools_catalog.py`, and say so in your report (tool ideas are merged by the lead). Keys:
   lowercase letters/digits, short, no spaces.

## The support card's concrete and visual tools
- `concrete_tool`: the VIRTUAL TWIN of the hands-on way the card describes: paper strips folded → `paperfold`
  (planned); counters on a part-whole mat → `partmat` (planned); base-ten rods and cubes → `base10` (planned) or `rod`,
  `bundles`, `pvchart` (counters); a real clock → `clock`; cubes → `cube`; coins → `coins`; folding a paper square →
  `paperfold` (square mode). If the card's materials have no tool, add a planned one (rule 9).
- `visual_tool`: the picture way the card asks students to draw: a number line, bar, drawn part-whole model, dot
  picture, grid, array, place value chart.
- One setup or a list of up to 2 each (two parts of one problem). Pre-load the same values as the card's words.
- Every support card should get both. If a problem has no support card, `set_support_tools` asserts: write the card
  first (HANDOFF "Visual / concrete support card").

## How to write it in a def
Inline, when the note is built with `_gd(...)` and never changed later:
```python
_gd(intro="In this problem we find 3/4 on the number line.", steps=[...], ...,
    tools=[{"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends"}],
    best=[{"k": "numberline", "from": 0, "to": 1, "den": 4, "labels": "ends", "marks": [{"at": "3/4", "show": "?"}]},
          {"k": "fractionbar", "den": 4, "shaded": 3},
          {"k": "fractionstrips", "dens": [1, 4], "shade": {"4": 3}}],
    support=dict(concrete=["Fold a strip into 4.", "..."], concrete_tool={"k": "paperfold", "shape": "strip", "parts": 4, "shade": 3, "line": True},
                 visual=["Draw the line in quarters.", "..."], visual_tool={"k": "numberline", "from": 0, "to": 1, "den": 4},
                 say="...", tools=[...]))
```
At the END of the def (safest for defs that pop problems, patch notes, call `finish`, `add_support`, `no_slash`, ...):
one list per problem in the FINAL order of each section (check with a quick print); `None` skips a problem.
```python
from lessons import set_best, set_support_tools
set_best(L, {"warm": [[...], [...], [...], [...]], "prereq": [...], "ido": [...], "wedo": [...], "youdo": [...], "exit": [...]})
set_support_tools(L, {"warm": [(concrete, visual), ...], "prereq": [...], ..., "exit": [...]})
```
Put both AFTER `no_slash(L)` (it rewrites fractions in notes). Fraction values in setups are strings "3/4", "1 1/4"
(drawn stacked by the tools). Any number may be "?" with `answer` / `answers` (tap to show). Setup keys per tool:
TOOLS_CATALOG.md, then TOOLS_SPEC.md and lessons/README.md "Tool setup keys" for the full contract. Set the values from
the problem itself (its numbers, its denominator, its range), never a generic default: the teacher should open it and
see THIS problem. For a planned tool, use the setup keys in its catalogue spec (the builder will honour them).

## How to verify (every lesson, before you report)
1. `cd lessons/_kit && python3 best_tools_report.py --missing <IDS>`: 0 missing for your lessons.
2. `python3 render_site.py <IDS>` then ALWAYS `git checkout -- lessons/index.json` (never commit it).
3. Gate: `python3 -c "import publish_main as P; print([(x['id'], P.check(x)) for x in P.load() if x['id'] in {...}])"`:
   every check empty; `P.warnings(x)` empty too.
4. Player: `node lessons/_kit/handoff/team/tests/besttools_test.js <slug> ... -- <other slugs>` (Playwright, 1920x1080
   and 1366x768): best row first, buttons in rank order open the right tool pre-loaded, planned chips, warm-up rows,
   support card rows, top/bottom guide, print text, no console errors. Look at one slide per lesson yourself.
5. Commit only your defs and the re-rendered lessons/<slug>/ folders (and tools_catalog.py + TOOLS_CATALOG.md if you
   added a planned tool). Report: lessons done, planned tools you chose most, new tool ideas.

## Examples (from the pilots)
- K Part-whole model, You Do "5 is a part, 4 is a part, the whole is ?": best = partwhole (whole "?", parts [5, 4],
  answer 9) → tenframe (count 5, count2 4: both parts seen inside one ten frame) → numbertrack (count on from 5).
  Support: concrete = partmat (whole 9, parts [5, 4]: drag counters out and back), visual = partwhole.
- K "Tiny says: 7 is a part, 2 is a part, the whole is 5": best = partwhole (9, [7, 2]) → equationbalance (planned:
  7 + 2 does not balance 5, cubes) → cube towers [7, 2].
- G3 Fractions on a number line, "Hop 3 intervals from 0": best = numberline (0 to 1, den 4, a "?" at 3/4, jumps of
  1/4) → fractionbar (den 4, 3 shaded: the bar laid on its side) → fractionstrips (planned). Support: concrete =
  paperfold strip in 4 laid on a line (planned), visual = the same number line.
- G3 "Mo says each interval is 1/5" (unequal intervals): best = numberline in true fifths → partition (planned,
  unequal: the non-example) → fractionbar 5.
- G5 Multiply fractions by fractions, "2/3 × 4/5": best = areamodel (planned, fraction mode) → grid 3 × 5 (built
  stand-in) → fractionbar 15 with 8 shaded. Support: concrete = paperfold square (3 columns, 2 shaded; 5 rows, 4
  shaded), visual = grid 3 × 5.
- G5 warm-up "4,600 − 1,250": best = column (steps) → open number line counting up (+750, +2,600) → pvchart 4,600.

## PK and K (Tim, 27 Nov): "make sure for PK and KG as well we have effective visual math tools for every lesson ... or at least conceptions of them"
- Do PK and K FIRST in the all-lessons wave. Every PK/K problem (and warm-up box) gets 2–3 best tools.
- Prefer hands-on, picture-based tools that mirror real classroom materials: counters/objects, five and ten frames, fingers,
  dot cards, dice, rekenrek, number track, cube towers, balance, shapes2d/3d, pattern blocks, patternmaker, position, unitmeasure.
- Early-years planned tools (use them where they are the best fit; they show as "coming soon" and count toward build priority):
  countmat (one-to-one + how many), flashdots (subitising quick looks), storymat (act out number stories),
  matchline (one-to-one compare, more/fewer, towers/lengths), numeralwrite (number formation with amount), partmat.
- Never choose abstract tools (column method, multiplication chart, coordinate grid) for PK/K.

## Also fix while doing G1 (found 27 Nov)
- G1 warm-up boxes that are NOT one grade lower (2-digit column add/subtract "last term": 65 − 23, 47 − 25, 58 − 23, 36 + 22; count on to 120): replace with K/early-G1 level items (within 10 / 20, count to 100 by 1s and 10s), update answers, guides and tools to match.
- G1_Find_three_quarters: replace bare tool setups (e.g. {"k":"barmodel"} with no values) with problem-loaded ones.

## Exit tickets too (Tim, 27 Nov): "even do exit tickets for best tools as teachers might go over the exit ticket"
- Every exit ticket problem gets its 2–3 best tools and support-card concrete/visual tools, pre-loaded with its values, exactly like other problems — for the teacher going over the exit ticket afterwards.
- Earlier gap-fill waves put exit-ticket tools only inside the support card (so students do it alone). The best-tools wave must add the best row on exit tickets as well; the tools stay teacher-side (guide), nothing extra on the student's exit ticket.
