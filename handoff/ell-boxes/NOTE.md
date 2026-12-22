# ELL box: no answers before Show answer (Tim, 22 December 2026)

Branch `claude/project-thread-piiots`, built on PR 245.

- **Fault:** the Support tab's ELL box printed the raw Class echo script, answer and code marks included, in every grade.
- **Player:** `echoLine` in `lessons/player/guide3.js` draws the script as the strip does (`stems.js` sayHtml): idea line,
  answer line, blanks until Show answer. Warm-up boxes count as shown when their own answer is out (`stems.js` boxOn).
- **Scripts:** about 6,700 scripts in `lessons/_kit/students_say/` got more `[ ]`, so nothing outside a blank gives the answer
  away. 467 problems that still had an old "Frame:" line now have a script. The rule is in `STUDENTS_SAY_GUIDE.md` (rule 3).
- **After a merge or re-render:** on a conflict take main's `index.html`, then run `students_say.py apply` and `card_text_k3.py apply`.
- **Test:** `node lessons/_kit/handoff/team/tests/ell_box_test.js PORT`.
- **Not changed:** the No writing box ("Correct when: ...") and the Tier 2-3 box can still state an answer.
