# G5 key lessons (Grade 6 content): status

Three key lessons for struggling learners, built like the area model division lessons (PR 73):

- G5 Find a percent of a number with a percent bar (6.RP.A.3c)
- G5 Solve ratio problems with a ratio table (6.RP.A.3a)
- G5 Solve one-step equations with a bar model (6.EE.B.7)

## Done on this branch

- Defs in lessons/_kit/defs (pictures in _g6_key.py), slides, sheets, Extra Practice, answer keys (g6_key_keys.py)
- Class echo (students_say) and Tier 2-3, guide3, materials, warm-up and homework papers, group pages
- Rebuild everything with `bash lessons/_kit/g6_key_build.sh` from lessons/_kit
- Checks: students_say 0 faults, tier23 0 faults, check_guide3 0 failures, check_layout 0 FAIL

## In the calendar (14 Dec, branch claude/project-thread-55k2sr)

PR 66 merged, so the three lessons now have their option A slots (Tim, 13 Dec):

- Ratios: after "Multiplication as scaling" (Standard W14; Priority and Essential W15). Units tab: it joins that
  lesson's unit, "Awsaj supplement lessons" (Number & Operations: Fractions), which is right: the lesson it builds on lives there.
- Percents: after "Fractions as division" (W17, all three pacings, before the domain exam)
- Equations: after "1-step function machines" (W29, all three pacings)

Done, in order:

1. `python3 lessons/_kit/patch_site_g6_key.py` (pacing, Units tab, CCSS map in index.html; pacing.json; schedule.json)
2. `python3 lessons/_kit/patch_site_lessons.py index.html lessons/index.json` (READY links on the new rows)
3. `NODE_PATH=$(npm root -g) node home/build_sequence.js` (home/sequence.json; the intervention file changed only its date, so it was left out)
4. `python3 -I lessons/_kit/where_we_are.py --refresh` on the 3 lessons and their 6 neighbours (Last / Next cards)
5. Warm-up and homework papers: the 3 lessons are not prereq.json steps, so the warm-up builder used week 20 for them.
   Added them to WEEK_EXTRA in lessons/_kit/warmup/catalog.py (14, 17, 29) and re-rendered
   (`WARMUP_OUT=/tmp/x python3 -m warmup.render <slugs>`, then `land_papers.py --dir /tmp/x --only <slugs>`).
   The two area model division lessons (PR 73) had the same week 20 problem: added them too (G4 W7, G5 W4) and re-rendered.
6. `node lessons/_kit/build_lesson_res.js 8811` (lessons/player/res for the 3 lessons; no other file changed)

Left for later: the ratio and percent lessons' IXL links (Resources) are a weak G4 match and an IXL search;
an IXL_PIN entry in index.html with Grade 6 skills would be better.
