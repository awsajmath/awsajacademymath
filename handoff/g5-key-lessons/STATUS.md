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

## Waits for PR 66 (pacing lock) to merge

Tim picked option A on 13 Dec: each lesson goes right after the lesson it builds on.

- Ratios: after "Multiplication as scaling" (G5 W14/W15)
- Percents: after "Fractions as division" (G5 W17)
- Equations: after "1-step function machines" (G5 W29)

Steps after PR 66 merges:

1. Pull main, then `python3 lessons/_kit/patch_site_g6_key.py --dry` and check the result. The ratio lesson's unit currently lands in "Awsaj supplement lessons": check that is right.
2. Run it without --dry.
3. Fill where_we_are (slide 4 Before / Next) for the three lessons.
4. Run patch_site_lessons.py for the READY links.
5. Re-run the warm-up papers so fluency_week matches the slotted week.
6. Run build_lesson_res.js (local server on port 8811) for the Resources page.
7. Add the lessons to home/sequence.json if that file lists them.
