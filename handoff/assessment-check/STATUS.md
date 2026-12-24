# Every assessment question solved fresh (22 December)

Tim asked for every quiz, assessment and key to be checked. All 3,785 different questions (9,840 places, 535 forms) were
solved without looking at the key, then compared with the printed key, the teacher table and the online question.

- 948 questions corrected, listed in `lessons/_kit/tests/test_key_fixes.json` with the reason for each one.
- `lessons/_kit/fix_test_keys.py` puts them in. `--check` must say 0. Every builder (unit, quiz, domain, step check,
  strand) calls `fix_built` last, so a rebuild keeps them. A question is found by its own words and picture: if a builder
  changes a question, its entry no longer applies, so solve that question again.
- Two rules for all keys: the decimal point is marked in the answer box, and "Circle all" online has one tick per right choice.
- No page moved and every page count is the same, except the teacher notes of 28 keys (one page more or less).

Open, for Tim:
- Questions above the grade, or asked before they are taught: `ABOVE_GRADE.md`. Swapped, see below.
- Some step checks repeat questions between Before, After A and After B, and miss key skills: see the Intervention pathway audit.

## Questions swapped (23 December)

Tim chose "Swap them all". 378 places in the grade assessments, weekly quizzes and step checks have a new question (181 table rows).
- Table: `lessons/_kit/tests/test_swaps.json` (question, key, online version, picture, for each place). `lessons/_kit/swap_questions.py` puts them in;
  `fix_test_keys.py` runs it after the corrections, so a rebuild keeps them and `--check` covers them.
- A place is found by the words and picture of the OLD question. If a builder puts another question there, look at that place again.
- Part 1 questions of a unit are shared by its 3 Before forms, so all 3 get the same new question.
- WeasyPrint widens a box when a picture or answer line nearly fills it: leave 46 px beside a picture and 20 px beside a line.
- In a weekly quiz a new question can come from an earlier lesson: the key says which one ("Taught in").
- Two more wrong keys corrected (8,130,562 in 4 Grade 5 forms; the 10 degree angle in Grade 4 week 26).

Grade 4 geometry step check (Before) asked one question twice: question 10 is now a new one (`NW-ANG`, 50 + 20 = 70). A place with `at` swaps only that printed number.

Left as it was: 23 strand assessment places (they cover many grades).

## 23 Dec: the rebuilt step checks (Short path) and the read-aloud lines
- All 1,422 questions of the 57 rebuilt step checks were compared with the ones already solved; 189 were new and were solved fresh. 82 corrections (`test_key_fixes.json`) and 16 swaps (`test_swaps.json`) wait for that rebuild; on the pages of main they change nothing.
- `Read aloud` now follows a corrected question, in the list and in the key's teacher table, and a blank is read as "blank". 119 keys printed again.
- New fields: `line` (the answer line on the page changed), `say` (own read-aloud line); `refit` in a swap place gives a question already swapped its new size.
- A swapped picture never gets less room than its own height, so it no longer stands on the words.

