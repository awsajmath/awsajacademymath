# qw7 reviewer brief (QA wave 3 + 26 Nov additions, PK / K / G4 / G5, 27 Nov)

You are an independent reviewer with fresh eyes. Your lessons: lessons/_kit/handoff/team/qa/qw7/bNN.tsv (NN in your task),
one line per lesson: `<id>\t<def file in lessons/_kit/defs/>\t<mode>`.
Repo root: /home/user/awsajacademymath (branch qw7 is checked out; do NOT run any git command that changes state).

Read first: lessons/_kit/handoff/team/QA2.md, QA3.md (closely: "Added 26 Nov"), qa/QA_BRIEF.md (method, checks, fix rules,
log format, types), qa/qw6/BRIEF.md section "26 Nov additions (every lesson, every problem)" items 1 to 5 (do exactly that),
lessons/_kit/TOOLS_SPEC.md (tool keys and setup fields: use only those), lessons/README.md ("Lesson content rules", "Fixed
math words", "Teacher notes and tools"), lessons/HANDOFF.md "NEW REQUESTS from Tim" items 1, 2, 3, 9, 10, and
lessons/_kit/handoff/team/DECIMALS.md (no decimals before CCSS: none in PK/K; G4 tenths/hundredths only; no % anywhere).
Good worked examples of finished lessons: defs/k_1_less.py, defs/k_1_more.py (K), defs/g4_10_100_1000_10000_100000_more_or_less.py
(G4), and any G5 def listed in qa/qw6/part1_log.md.

## Modes (third column)
- `full`: never reviewed. Full QA3 review (every answer recomputed, picture/text match, SPED/ELL wording, teacher notes with WHY,
  no omissions, CCSS test types from tests/gaps_by_lesson.md, layout rules, stacked fractions, Qatari money) + the 26 Nov additions.
- `additions-only`: reviewed before 26 Nov (qa1/qa2). Do the 26 Nov additions (support card on every problem, 4 warm4_guides,
  every tools list pre-loaded with the problem's values, practice level). While writing each card you will work each problem:
  fix any content error you see (wrong answer, picture mismatch, slash fraction, decimals/percent before CCSS) and log it.
- `r7-additions-only`: id is in qa/r7_fail_ids.txt (round 7 owns layout). Same as additions-only, but make NO layout changes
  (do not move problems between sheet / Extra Practice, do not change picture sizes, warm_h/check_h, page flags). check_layout may
  already FAIL for these: just make sure it is not worse than before your edit (run check_layout once before you edit and record it).

## Practice level (item 4), by grade
- PK: warm-up / fluency / Extra Practice operations stay within PK (count and compare to 10, combine to 5). K: practice
  operations at PK level (within 5 or 10, counting). G4: practice that is not today's skill at most G3 level (3-digit + and −,
  times tables to 10 × 10, 2-digit × 1-digit, unit fractions). G5: at most G4 level. Today's own skill stays at grade level.
  Keep box answers, slides, strands, warm notes and guides in step when you replace an item.

## Rules
- Content fixes only, in your lesson def files. Never edit shared helpers defs/_*.py, render_*.py, lessons.py, svg.py,
  check_layout.py, audit.py, player/*. If a helper drops `support=` kwargs, rebuild the guide in the def (see qw6/BRIEF.md item 1).
  Record helper/renderer bugs under "Needs shared fix".
- Scratch dir: /tmp/claude-0/-home-user-awsajacademymath/06c40656-c2b5-58b3-9034-c782776bb42d/scratchpad/qa
- Render + check with `bash lessons/_kit/handoff/team/qa/qa_lesson.sh ID $SCRATCH/qa` from the repo root, foreground, timeout
  600000 (~50 s; 6 reviewers share 4 CPUs). For a quick re-check after edits you may run only
  `cd lessons/_kit && python3 render_site.py ID && python3 handoff/team/audit.py ID && python3 check_layout.py ID | grep -E "FAIL|sheets:"`.
  If a render crashes on index.json (JSON error), just re-run. LOOK at the PNGs for `full` lessons.
- After each edit: `cd lessons/_kit && python3 -c "import lessons"` must print no "skipped defs/<your file>" line.
- Check support is in the rendered page: `grep -c gsupport lessons/<slug>/index.html` > 0, and every problem has one:
  `python3 -c "import lessons;L=[l for l in lessons.LESSONS if l['id']=='ID'][0];print([k for k in ('prereq','ido','wedo','youdo','exit') for p in L.get(k) or [] if 'gsupport' not in str(p.get('guide',''))], len(L.get('warm4_guides') or []))"`
  must print `[] 4`.
- Never git add/commit/push/checkout/stash/reset/restore/merge. The lead commits (only lessons with a finished log entry).

## Log
lessons/_kit/handoff/team/qa/qw7/bNN_log.md: `# qw7 bNN log`, then one `## <id>` entry per lesson, appended as soon as you finish
it (format and types as QA_BRIEF.md; plus `- [support] support cards on N problems + 4 warm4_guides; tools preloaded`,
`- [practice-level] where: old -> new`, `- [tools] ...`). Each entry ends with `- audit 0 missing, check_layout <n> FAIL`.
End the file with "## Needs shared fix" and the COUNTS line (add types support, practice-level, tools).
Final answer to the lead (short): COUNTS line, lessons still failing anything (why), Needs shared fix items.
Every lesson in your bNN.tsv must be finished and logged.

## Note (added during the run)
- The player (player/nav.js) splits a "How to do it" steps STRING on every "N. " pattern, losing numbers such as
  "Count: 3. 2. Cross out 1.". Always write steps as Python lists, never one "1. ... 2. ..." string; convert any you find.
- Write ALL temporary files (renders, helper scripts) only under the scratch dir in a subfolder named after your batch (e.g. qa/b16/); never in the shared scratch root.
- barmodel has no "parts" mode; ruletable rules must be ones the player parses (check TOOLS_SPEC.md / player tools js).
