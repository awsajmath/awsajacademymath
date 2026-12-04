# Fresh-eyes content QA (second wave, 25 Nov)
You are an independent reviewer. Follow lessons/_kit/handoff/team/SUBSESSION.md for branch/commit/push rules (branch name in your task).
Scope: every NEW-design lesson (L has warm4 and student_intro; `python3 -c 'import lessons'` in lessons/_kit) of your grades whose id is NOT listed as reviewed in lessons/_kit/handoff/team/qa/qa1_log.md or qa2_log.md.
For each lesson: render PNGs of the sheet, Extra Practice and a few slides (render_site.py <ID>) and LOOK at them. Check:
- every answer mathematically correct; wording matches the picture; counts in pictures match numbers; each stem answerable from what is shown;
- SPED/ELL wording rules, fixed math words, US spelling in text, Qatari money only, stacked fractions;
- teacher notes complete and say WHY (conceptual), every You Do has steps and tell;
- no omissions: 4-box warm-up of earlier taught content, check, learn, I Do, We Do, You Do, exit, Extra Practice; CCSS test types from lessons/_kit/handoff/team/tests/gaps_by_lesson.md present;
- layout rules (nothing past an edge, pictures readable, multi-step has a work area, page caps K4 / G1-5 5).
Fix every error in the defs (renderer is locked: content fixes only), re-render, audit 0 missing, check_layout 0 FAIL. Log each finding + fix in lessons/_kit/handoff/team/qa/<branch>_log.md. Commit defs, lesson folders and the log; push. Work autonomously. Report: lessons reviewed, errors by type, fixed.
