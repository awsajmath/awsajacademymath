# qw2 reviewer brief (content QA wave 3 + 26 Nov additions, G1, 27 Nov)

You are an independent reviewer with fresh eyes. Your lessons: lessons/_kit/handoff/team/qa/qw2/partNN.tsv (NN in your task),
one line per lesson: `<id>\t<def file in lessons/_kit/defs/>`.
Follow lessons/_kit/handoff/team/qa/QA_BRIEF.md (method, checks, fix rules, log format, types) and
lessons/_kit/handoff/team/QA2.md + QA3.md (read QA3.md's "Added 26 Nov" section closely), with these changes:
- Your log: lessons/_kit/handoff/team/qa/qw2/partNN_log.md (append one entry per lesson as soon as you finish it, so the
  lead can commit finished lessons while you work).
- Scratch output dir: /tmp/claude-0/-home-user-awsajacademymath/2f77d7f1-2de4-5954-8c06-1886800281ed/scratchpad/qaNN
- Spec to skim first: lessons/_kit/handoff/team/BUILD2.md, lessons/README.md ("Lesson content rules", "Fixed math words",
  "Teacher notes and tools"), lessons/_kit/TOOLS_SPEC.md (tool keys and setup fields), lessons/HANDOFF.md sections
  "Tim's answers, 24 Nov evening" and "NEW REQUESTS from Tim" items 1, 2, 3, 9, 10. Skim qa1_log.md for G1 error kinds.
- CCSS test types: grep your id in lessons/_kit/handoff/team/tests/gaps_by_lesson.md ("### <id>"); add missing types.
- Page caps: G1 sheet 5 pages; Extra Practice max 2 pages. Money: Qatari only (dh, dirhams; QR notes), never $ ¢ cents pounds
  pence in student/teacher text (lesson TITLES stay exactly as they are, e.g. "Count money pence").
- Slash fractions: any a/b students or teachers see with a slash that the renderer does not stack -> stacked
  (`frac_html(n, d)` from render_html, or sf()/mx() in defs/_yb35.py; blank-over-number -> SFB in defs/_yb20.py / FBOX
  in _yb23). Never change a fraction that is already stacked. `node lessons/_kit/handoff/team/qa/qw4/slashcheck.js
  lessons/<slug>` lists what a viewer sees; target TOTAL 0 (or only non-fractions such as times; log why).
- The renderer is LOCKED: content fixes only in your lesson def files. Never edit shared helpers defs/_*.py, render_*.py,
  lessons.py, svg.py, check_layout.py, audit.py, player/*. Record helper/renderer bugs under "Needs shared fix".
- Rendering ~60 s per lesson; 6 reviewers share 4 CPUs. Use
  `bash lessons/_kit/handoff/team/qa/qa_lesson.sh ID $SCRATCH/qaNN` from the repo root /home/user/awsajacademymath, in the
  foreground with timeout 600000. If a render crashes on index.json (JSON error), just re-run.
- Never git add/commit/push/checkout/stash/reset/restore. The lead commits (only lessons with a finished log entry).

## 26 Nov additions (every lesson, every problem)
1. Visual / concrete support card on EVERY problem: prereq (check), I Do, We Do, You Do, exit (Extra Practice items are
   wedo/youdo/exit items moved by L['extra'], so they are covered; if a def has its own extra-only items, do those too).
   Add `support=dict(concrete=..., visual=..., say=..., ideas=..., tools=[...])` to that problem's `_gd(...)` note
   (lessons.py _gd already renders it). If the def builds notes through a helper, check that the helper passes **kw to
   _gd; if it drops kwargs, rebuild the guide in the def (def-only), never edit the helper.
   Content: a hands-on way (cubes, counters, ten frames, base-10 rods and ones, bead string / rekenrek, 100 square,
   QR coins and notes (dh), clock with gears, fraction strips or paper folding, ruler, scales, jugs, shapes, geoboard...)
   and a picture way (ten frame drawing, number line jumps, part-whole model, bar model, array, tens-and-ones sketch,
   tally) to do THIS problem with its own numbers; teacher words (one or two short lines to say); ideas optional.
   It must build understanding (why it works), never tricks ("add a zero", "just cross out", "borrow" are banned).
   Short SPED/ELL wording: concrete / visual as 2 to 4 short numbered steps (lists). Its tools list pre-loads this problem's values.
2. Warm-up wording + tools: `L["warm4_guides"] = [_gd(...) x 4]` (from lessons import _gd), one per warm-up box in warm4
   order, set AFTER finish/finish_warm/upgrade has built warm4 (read the final L["warm4"] to see the 4 boxes): intro, steps,
   point (why), ell, tier2, watch, tools pre-loaded with that box's numbers, and a support card as in 1.
3. Every tools list (problem tools and support tools) pre-loads that problem's exact values (pvchart digits + cols that fit,
   base10 number, numberline from/to/step/marks around the numbers, tenframe count, counters n, array rows/cols,
   fraction bars with the denominators, money amounts, clock time...). Use only keys and fields in TOOLS_SPEC.md / README
   "Fixed tool list". Fix existing tools entries that are generic or have the wrong numbers.
4. Practice level: operations problems (+ − × ÷) in the warm-up, fluency and Extra Practice that are NOT today's skill
   must be at most one grade lower (K level on this site = WRM Year 1: add and subtract within 20, add/subtract tens
   such as 30 + 20, doubles and halves within 20, count in 2s, 5s and 10s, small equal groups of 2, 5 or 10). Today's
   skill stays at G1 level (stars as built). Replace too-hard items (keep box answers, slides, strands and warm notes in step).
5. Long answers: make sure the exact answer text is in the def (`a=`) so the renderer can size the box. No renderer changes.

Log the additions briefly per lesson, e.g. `- [support] support cards on 22 problems + 4 warm4_guides; tools preloaded`,
plus each practice-level change as `- [practice-level] where: old -> new`. Add the types support, practice-level, tools to the
COUNTS line.

Be thorough but keep moving: every lesson in your file must be reviewed, fixed and logged; after your last fix every lesson
must show audit "problems missing something: 0" and check_layout 0 FAIL. Make sure `cd lessons/_kit && python3 -c "import lessons"`
still imports after each edit. End the log with "## Needs shared fix" and the COUNTS line. Final answer: the COUNTS line,
lessons still failing anything (with why), Needs shared fix items. Keep it short.
