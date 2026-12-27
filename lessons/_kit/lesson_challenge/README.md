# Challenge problems (Tim, 25 Dec)

One open ★★★ problem in You Do and one in Extra Practice, in every lesson. A plain ★★★ is swapped; where the ★★★ is an
"explain" problem, or there is none, one more problem is added.

1. `python3 run.py [slug ...]` writes slides, Guide, Class echo, Steps, sheet.html, extra.html (about 25 s for 35 lessons).
   It writes `applied.json` (problem id of each) and `ready.json.gz` (the same problems for `lessons.py`).
   A lesson that already has them is skipped.
   Then `python3 steps_draw.py`: the Steps of these problems draw as they speak (Pre-K, K, Grade 1; `steps_draw.json`), then
   `python3 ../publish.py --write`. A swapped or reworded problem is named and left as it is.
   The Class echo says the first answer in `lines`. When the Steps make another answer, write that one in `"echo"` (blanks in `[ ]`, chunks between ` / `, 7 words or fewer, a number and its unit in the same chunk).
2. `python3 fit.py [slug ...]` gives each new problem its room on paper (`fit_lines.js`, `balance_rows.js`) and prints the PDFs
   (about 2 min for 35 lessons). A problem with no room gets a page of its own.
3. `node steps_test.js PORT slug,slug` and `python3 ../students_say.py check <slug>`; then `../add_keys.py`, `../fit_cells.js --check`,
   and the usual site checks.

`data/` = the words, `pics/` + `lc_draw.py` = the pictures and the finished pictures (marks), `PICTURES.md` = how they are drawn,
`look.py` = see them on one sheet. run.py leaves the Show answer marks in /tmp/lc_marks.json.
