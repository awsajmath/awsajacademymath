# qw3 reviewer brief (content QA wave 3 + 26 Nov additions, G2, branch qw3, 27 Nov)

You are an independent reviewer with fresh eyes. Your lessons: lessons/_kit/handoff/team/qa/qw3/qN.tsv (N in your task),
one line per lesson: `<id>\t<def file in lessons/_kit/defs/>`.
Follow lessons/_kit/handoff/team/qa/QA_BRIEF.md (method, checks, fix rules, log format, types) and
lessons/_kit/handoff/team/QA2.md + QA3.md (read QA3.md's "Added 26 Nov" section closely), with these changes:
- Your log: lessons/_kit/handoff/team/qa/qw3/qN_log.md (append one entry per lesson as soon as you finish it, AFTER its final re-render passes).
- Scratch output dir: /tmp/claude-0/-home-user-awsajacademymath/b9495ca3-e440-58c4-9be9-e8fbba69338d/scratchpad/qa/qN (own subdir)
- Spec to skim first: lessons/_kit/handoff/team/BUILD2.md, lessons/README.md ("Lesson content rules", "Fixed math words",
  "Teacher notes and tools"), lessons/_kit/TOOLS_SPEC.md (tool keys and setup fields), lessons/HANDOFF.md sections
  "Tim's answers, 24 Nov evening" and "NEW REQUESTS from Tim" items 1, 2, 3, 9, 10. Skim qa1_log.md (G2 section) for G2 error kinds.
- CCSS test types: grep your id in lessons/_kit/handoff/team/tests/gaps_by_lesson.md ("### <id>"); add missing types.
- Page caps: G2 sheet 5 pages; Extra Practice max 2 pages.
- Slash fractions: as in qw3/BRIEF.md (any a/b students see with a slash that the renderer does not stack, e.g. "___/6",
  SVG <text> "3/4" -> stacked helper: render_html.frac_html / frac_box, UNIT_BOX in defs/_yb18.py fr(), svg.py fraction helpers). Never change a fraction that is already stacked.
- The renderer is LOCKED: content fixes only in your lesson def files. Never edit shared helpers defs/_*.py, render_*.py,
  lessons.py, svg.py, check_layout.py, audit.py, player/*. Record helper/renderer bugs under "Needs shared fix".
- Rendering ~50 s per lesson; 6 reviewers share 4 CPUs. Use
  `bash lessons/_kit/handoff/team/qa/qa_lesson.sh ID $SCRATCH/qa` from the repo root /home/user/awsajacademymath, in the
  foreground with timeout 600000. If a render crashes on index.json (JSON error), just re-run.
- Never git add/commit/push/checkout/stash/reset/restore. The lead commits (only lessons with a finished log entry).

## 26 Nov additions (every lesson, every problem)
1. Visual / concrete support card on EVERY problem: prereq (check), I Do, We Do, You Do, exit (Extra Practice items are
   wedo/youdo/exit items moved by L['extra'], so they are covered; if a def has its own extra-only items, do those too).
   Add `support=dict(concrete=..., visual=..., say=..., ideas=..., tools=[...])` to that problem's note. Most helper N(...)/gd(...)
   pass **kw through to lessons._gd, so add `support=...` to the N(...) call (check the helper your def imports; if it drops
   kwargs, rebuild the guide in the def: `p["guide"] = lessons._gd(**{**p["guide"].kw, "support": ...})` or similar, def-only).
   Content: a hands-on way (manipulatives: counters on a place value chart, base-10, fraction strips, cubes, geoboard, ruler,
   protractor, coins/notes in dh...) and a picture way (bar model, number line, array, area model, sketch) to do THIS
   problem with its own numbers; teacher words (one or two short lines to say); ideas optional. It must build understanding
   (why it works), never tricks ("add a zero", "move the decimal point", "borrow" are banned). Short SPED/ELL wording:
   concrete / visual as 2 to 4 short numbered steps (lists are fine). Its tools list pre-loads this problem's values.
2. Warm-up wording + tools: `L["warm4_guides"] = [_gd(...) x 4]` (from lessons import _gd), one per warm-up box in warm4
   order, set AFTER finish_warm/upgrade: intro, steps, point (why), ell, tier2, watch, tools pre-loaded with that box's
   numbers, and a support card as in 1.
3. Every tools list (problem tools and support tools) pre-loads that problem's exact values (pvchart digits + cols that fit,
   numberline from/to/step/marks around the numbers, column op/a/b, fraction bars with the denominators, area grid size,
   money amounts, clock time...). Use only keys and fields in TOOLS_SPEC.md / README "Fixed tool list". Fix existing tools
   entries that are generic or have the wrong numbers.
4. Practice level: operations problems in the warm-up, fluency and Extra Practice that are NOT today's skill must be at most
   G1 level (e.g. + and − within 100, 2-digit + 2-digit, 2/5/10 times tables, halves/quarters; money in dh). Today's
   skill stays at G2 level. Replace too-hard items (keep box answers, slides, strands and warm notes in step).
5. Long answers (millions, 3-place decimals): make sure the exact answer text is in the def (`a=`) so the renderer can size
   the box. No renderer changes.

Log the additions briefly per lesson, e.g. `- [support] support cards on 22 problems + 4 warm4_guides; tools preloaded`,
plus each practice-level change as `- [practice-level] where: old -> new`. Add the types support, practice-level, tools to the
COUNTS line.

Be thorough but keep moving: every lesson in your file must be reviewed, fixed and logged; after your last fix every lesson
must show audit "problems missing something: 0" and check_layout 0 FAIL. Make sure `cd lessons/_kit && python3 -c "import lessons"`
still imports after each edit. End the log with "## Needs shared fix" and the COUNTS line. Final answer: the COUNTS line,
lessons still failing anything (with why), Needs shared fix items. Keep it short.

Also: Qatari money only (dh/dirham up to G2, never $, cents, dollars, pounds, pence in content; keep lesson TITLES/ids).
Do NOT touch any lesson in qa/r7_fail_ids.txt. Only edit your own lessons' def files; if a def file is shared with
lessons outside your list, change only your ids' parts.
