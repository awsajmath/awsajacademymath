# ELL box: a clean Class echo with the answer always shown (Tim, 22 December 2026)

Branch `claude/project-thread-piiots`, built on PR 245.

- **Fault:** the Support tab's ELL box printed the raw Class echo script, code marks included, in every grade.
- **Tim's choice:** layout A (idea line, answer line, bold blue), and the answer is always shown on the Class echo. No blanks.
- **Player:** `echoLine` in `lessons/player/guide3.js` draws the script as the strip does (`stems.js` sayHtml). `ALWAYS = true`
  in `stems.js` fills the answers in on the ELL box, the slide strip and the PDF banner, so Next moves on with one press.
- **Scripts:** about 6,700 scripts in `lessons/_kit/students_say/` got more `[ ]`, so each answer shows bold blue every time
  it is said. 467 problems that still had an old "Frame:" line now have a script. The rule is in `STUDENTS_SAY_GUIDE.md` (rule 3).
- **After a merge or re-render:** on a conflict take main's `index.html`, then run `students_say.py apply` and `card_text_k3.py apply`.
- **Test:** `node lessons/_kit/handoff/team/tests/ell_box_test.js PORT`.
- **Not changed:** the No writing box ("Correct when: ...") and the Tier 2-3 box still state the answer.
