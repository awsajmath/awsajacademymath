# qw4 reviewer brief, part 2 (G3, 27 Nov): parts p5 to p12

Repo root: /home/user/awsajacademymath. Your ids: lessons/_kit/handoff/team/qa/qw4/g3_pN.ids (N in your task).
id -> def file -> site folder: lessons/_kit/handoff/team/qa/qw4/map_rest.tsv.
Your log: lessons/_kit/handoff/team/qa/qw4/g3_pN_log.md (append one "## ID" section per lesson AS SOON AS that lesson is
finished, so the lead can commit it; end the file with "## Needs shared fix" and the COUNTS line).

READ FIRST: lessons/_kit/handoff/team/qa/qw4/BRIEF.md (per-lesson method: qa_lesson.sh, LOOK at PNGs, slashcheck.js,
recompute answers, fix in your def only), lessons/_kit/handoff/team/qa/QA_BRIEF.md (checks, log format and types),
lessons/_kit/handoff/team/QA2.md and QA3.md (INCLUDING the "Added 26 Nov" section: support card on EVERY problem,
L["warm4_guides"] = 4 _gd(...) with tools, every tool pre-loaded with that problem's values, practice level, long answers).
Model of a finished lesson (copy its pattern): lessons/_kit/defs/g3_6_times_table_and_division_facts.py lines 179-271
(_SUP dict per section -> _n["support"], then attach(); L["warm4_guides"] then attach to warm4 boxes) and its log section
in lessons/_kit/handoff/team/qa/qw4_log.md. Tool setup keys: lessons/README.md "Teacher notes and tools" (tools list) and
lessons/player/tools*.js. Tool check: node lessons/_kit/handoff/team/tests/tools_preload_test.js if useful.

NEW RULE 27 Nov (decimals start where CCSS does; branch dc1): Grade 3 has NO decimals anywhere. G3 money is written
"QR 4 and 50 dh" / "75 dh" / "QR 5" (no decimal point; lessons.money(amount_dh, 'Grade 3') gives this). If a warm-up,
fluency or Extra Practice item in your lesson uses a decimal (e.g. "QR 2.50", "0.5"), rewrite it without the decimal
(e.g. "QR 2 and 50 dh + QR 1 and 25 dh" or swap for another strand). Log as [money] or [practice-level].
If a lesson's OWN skill is decimals (it teaches decimal notation), do not review it: log "## ID\n- skipped: decimal content (dc1 owns)".

Hard rules: edit ONLY your ids' def files (map_rest.tsv). Never edit defs/_*.py, render_*.py, lessons.py, svg.py,
check_layout.py, audit.py, player/*. NEVER run git commands of any kind (the lead commits). Do not rename titles/ids/slugs.
Other reviewers render at the same time (4 CPUs, be patient; if a render crashes on index.json, re-run).
Scratch: /tmp/claude-0/-home-user-awsajacademymath/62778a2c-4ec4-5e15-9d0e-695439f6d66b/scratchpad/pN.
Per lesson done = audit "problems missing something: 0", check_layout 0 FAIL, slashcheck TOTAL 0 (or only non-fraction hits,
logged why), and you have LOOKED at the changed pages/slides. Work through ALL your ids, do not stop early.
Final answer (short): COUNTS line, ids still failing anything and why, Needs shared fix items.
