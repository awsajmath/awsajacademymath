# Review 6 (27 Nov): teacher-note cards, quality skim for Tim

Branch `review6` (from drafts-w09 857c3def, merged with 6efd0710). Each lesson was read end to end: the def, the sheet and
Extra Practice PDFs (as images) and the slides with the guide panel. Gate after the re-render: `P.check + P.fractions` is
empty for all 9 changed lessons.

## Part 1: the six rewritten lessons

### G4_Multiply_by_10_100_and_1000: good (small fixes)
- The math, answers, 4.NBT.A.1 and the place value chart arrows are all correct. The teacher notes say "the digits move",
  never "add a zero". Support cards come with pvchart tools already set to each problem's numbers.
- Fixed 3 support cards that could not be done as written. You Do ★ 7 × 10/100/1,000 said "Put 1 counter for 7"; it now
  says 7 one counters, sliding to 7 tens, 7 hundreds and 7 thousands. The rope card's "lay 13 meter sticks" is now
  "13 m is 13 meter sticks end to end" (1 stick held up). The tree card's "draw a bar made of 100 plant bars" is now a
  long bar labeled 100 times as long, 15 × 100 = 1,500 cm.

### G5_Circles: math good; CCSS needs Tim (see below)
- The radius and diameter math is correct, the tables check, the decimals are within 5.NBT.B.7 (8.4 ÷ 2, 3.5 × 2, 7 ÷ 2).
- Fixed: warm-up box 4 said "Round 3.47 to 1 decimal place" (UK wording). It is now "to the nearest tenth" (5.NBT.A.4).
- Fixed: the radius and diameter support cards said "Cut a paper strip 4 long" (no unit) and "Cut a paper strip 12 m
  long". They now say "4 cm", and for m and km "a strip 12 cm long to stand for 12 m". The table cards say the strips
  stand for the lengths.
- Fixed: the gate flagged "1/5 of 40" in the warm-up slide text. It is now "1 fifth of 40" (the sheet still stacks it).
  The merged warm-up card said "quarter coins (25 dh each)"; it is now "4 coins of 25 dh".
- Not fixed, small: the exit "radius = □.□ m" answer box shows that the answer is a decimal. The ★★★ ring picture's
  "2 cm" label touches the ring (the label comes from the shared helper rings2).

### G5_Read_and_interpret_pie_charts: review only (moving to Enrichment)
- All answers check (3/5 of 30 = 18, 5/8 of 56 = 35, 30 trees, 3/10 of 1,200 = 360, 45 yellow, 60). Not changed.
- To note: Exit 2 (School A 64 and School B 96, football 3/8) repeats We Do 3 with the same numbers. If the lesson stays
  in Enrichment, change one set of totals.

### G5_Problem_solving_across_strands: good (fixes)
- Every answer was recomputed and is correct. Money is in QR and dirhams with real coins.
- CCSS: 5.OA.A.1 (parentheses) did not fit. It is now 5.MD.A.1 (conversions in multi-step problems), 5.NBT.B.7 and 5.NF.B.6
  (ccss, guide source and docstring).
- Fixed: the You Do QR 50 ÷ 4 steps had the false chain "QR 2 = 200 dirhams ÷ 4 = 50 dirhams". It is now
  "QR 2 = 200 dirhams. 200 ÷ 4 = 50 dirhams."
- Fixed: the warm-up net choice "cuboid" is now "rectangular prism" (fixed math words, G2+).
- Fixed: We Do 4 (Tiny, "Circle True or False. Explain.") had no line to write the explanation on. A line has been added.

### G5_Solve_2_step_equations: good (fixes)
- The order of undoing, the balance, cups and bar models, and every answer are correct. The CCSS is 6.EE.B.7 (WRM Y6
  content, like the other algebra lessons this year).
- Fixed: the exit ticket was 20 = 4b + 2, b = 4.5. A decimal answer adds a second difficulty to the check. It is now
  26 = 4b + 2, b = 6. The answer, steps, watch-for, guide exits, tools and support card were all updated.
- Fixed: the "−" support cards said "4 loose counters taken away: the total is 36". They now say "Take 4 counters out:
  36 are left."
- Fixed: You Do ★★ 10g − 2 = 46 (g = 4.8) had a support card that shared 48 counters into 10 cups (4.8 counters). It now
  adds 2 to both sides, then ÷ 10 on a place value chart (digits move 1 place right), with a pvchart tool.
- Fixed: the perimeter label "2x + 1 cm" is now "(2x + 1) cm". The warm-up slide "Find 1/4 of 80" is now in words
  (gate).

### G5_Reasoning_tasks: good (fixes)
- All the statements and answers are correct, and the counterexamples fit G5 (5.NF.B.5: × 0.5 makes the number smaller).
- CCSS: 5.OA.A.1 did not fit. It is now 5.NBT.A.3.B, 5.NF.B.5, 5.G.B.3 and 4.OA.B.4.
- Fixed: the warm-up net choice "open box" ("box" is on the avoid list) is now "cube with no top".
- Fixed: the warm-up slide "3/8 + 4/8" and its answer "7/8" are now in words (gate). The sheet still stacks them.

## Part 2: content slips
- a) G2_Solve_longer_by_problems_bar_models: removed the older bar-model copy of "Ali runs from 17 m to 54 m" and its
  support card. The CCSS field version (★★ You Do 3) stays. The sheet has 5 pages plus 2 pages of Extra Practice, and
  the numbering runs on in order. A stray "★★" at the start of the field problem's teacher point was removed.
- b) G3_Convert_between_pounds_and_pence, You Do 7: the money tool had 100 dh coins. It now has 5 coins of 50 dh (with
  3 QR 1 notes), which matches the support card.
- c) G3_Lines_of_symmetry: the 2D shapes tool (player/tools3d.js `shape2`) has no heart, and no "scalene" either, so
  those tool shapes opened empty. The tool's plain "triangle" is equilateral (3 lines), but the sheet's triangle is
  isosceles (1 line). A name map in the def now gives heart → kite (1 vertical line), triangle → isosceles triangle and
  scalene → an irregular triangle (`regular: false`). The paper-heart folding on the support card stays.

## Coordinator add-on: G5_Endofyear_investigation_projects
- We Do 4 was "Which graph best shows parts of a whole? pie chart" (pie charts are now Enrichment). It is now a
  5.MD.B.2 garden line plot. 8 seedling heights in quarter inches; the item asks for the difference between the tallest
  and the shortest (1 − 1/4 = 3/4 inch). It has 3 choices, a stacked-fraction SVG, a lineplot tool and a fraction bar,
  and a new support card. The teacher route was updated.
- CCSS 5.OA.A.1 is now 5.NBT.B.7, 5.MD.B.2 and 5.MD.C.5. The warm-up slide "1/4 of 60" is now in words (gate).

## For Tim to decide
1. G5_Circles has no CCSS: circle parts are 7.G.B.4. Move it to Enrichment like the pie charts, or keep it as the
   year's WRM Y6 shape step?
2. G5 percent (6.RP) still appears in end-of-year support cards: the investigation's fraction cards say "25%" and "50%".
   Keep these, or move to fractions only?
3. If the pie chart lesson is kept in Enrichment, change its exit 2 numbers (the same as We Do 3).

## Tim's answers (27 Nov: "you can do everything as recommended"), done on branch review6b
1. G5_Circles is now Enrichment (beyond CCSS, 7.G.B.4): L['enrichment'] + ccss 7.G.B.4 in the def, patch_site_enrich.py run.
   It left G5 W37 standard (its only calendar slot); the slot now has the review lesson "Classify two-dimensional figures in
   a hierarchy" (5.G.B.3, 5.G.B.4, the G5 shape standard; added to REVIEW['G5']). It left the Units Shape unit; the White Rose
   G5 Shape paper says "skip the circle questions"; unit_map rebuilt (G5.G.1 Shape 10 steps); ENRICHMENT badge on the slides.
2. G5_Endofyear_investigation_projects: the 3 fraction-of-a-total support cards (We Do 1-2, You Do 5/20) no longer say
   "50%"/"25%" or use a decimal grid. They say 1 half / 1 quarter with a stacked 1/2 or 1/4 and a fraction bar tool.
3. G5_Read_and_interpret_pie_charts exit 2 is now School A 80 and School B 56 (3/8 football: 30 and 21, School A), with the
   answer, guide exit, teacher note steps and the support card (bars 80 and 56 in 8 parts) updated. We Do 3 keeps 64 and 96.
   Also: its warm-up slide "1/10 of 250" is now "1 tenth of 250" (gate; the sheet still stacks it).
Gate after the re-render: P.check + P.fractions is empty for all 3 lessons. lessons/index.json not committed.
