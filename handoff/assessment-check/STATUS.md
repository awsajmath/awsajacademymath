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
- Questions above the grade, or asked before they are taught: `ABOVE_GRADE.md`. Not changed.
- Some step checks repeat questions between Before, After A and After B, and miss key skills: see the Intervention pathway audit.
