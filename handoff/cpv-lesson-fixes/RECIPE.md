# CPV lesson-fix recipe (approved by Tim, 4 Dec)

This is how each Counting and Place Value (CPV) lesson is fixed. The 15 Grade 2 lessons are the worked examples: see the bottom of `lessons/_kit/defs/g2_compare_numbers_to_1000.py` and `g2_hundreds.py`, and the commits `ecc400c3` to `c2f8551c`.

## What changes in each lesson (in its def file only)
1. **Partly worked We Do 1.** Add a new first We Do problem of the I Do type, with the first step(s) already done (shown as lines in the work, e.g. `fr("Hundreds: 5 and 5. The same.")`), so students finish only the last step. Its note starts "In this problem we finish the last step." and its `notes` say "Partly worked: ...". Use `add_problem(L, "wedo", prob, note, support, best=..., tools=..., nopencil=..., at=0)` from `defs/_cpvfix.py`.
2. **3 ★ of one type in a row.** The first 3 You Do problems are ★ (stars=1) and the same problem type, ideally the I Do 1 type. Move one (`move`) or add one (`add_problem`), and re-star the others (`set_stars`). Harder problems (★★, ★★★) come after; the ones that don't fit on the sheet go to Extra Practice automatically. Mark `for _p in L["youdo"][3:]: _p["extra"] = True`.
3. **Plain-English word problems** (decision 12). Short sentences, present tense, one fact per sentence, Qatar names (Aisha, Mona, Amir, Noor, Rami, Omar, Fatima, Yousef, Mariam, Hamad, Salma, Khalid), the same question verbs: "How many ... ?", "How many ... in all?", "How many ... are left?", "What is ...?". No "Find how many", "Work out", "altogether", "in total", conditionals or past tense. **The math stays identical.** Change the name in the note, the student line and the No writing prompt too.
4. **Picture option from the start** (decision 8). If I Do 1 has no picture, give it one that shows the math (base 10, counters, ten frame, number line). Never decoration.
5. **Teacher wording.** Every problem's note has "Teacher words" and "If stuck" ("Reteach the prerequisite: <skill>: <a ready reteach>"). Use `fill_teacher(L, {...})`, one (say, stuck) pair per problem in list order, None to skip one that has it.
6. **Words:** "instructional assistant", never "TA"; "assessment", never "test"; US spelling; no em dashes.

The 4 slide problems (`&gt;` text in Let's learn, loose "A B" under pictures, run-together word choices, numbers with no gaps) are fixed in the generator (`render_html.py`), so a re-render fixes them.

## Do not change
- Answer box styles (another branch does joined boxes).
- Warm-ups (`warm`, `warm4`) or homework (branch `warmup-audit`).
- Shared helper modules (`defs/_*.py`, `lessons.py`), which other lessons use.

## Build and check
- `cd lessons/_kit && python3 render_site.py <LessonId> && python3 render_group.py <LessonId>`
- The sheet stays within its pages (PK4 2, K 4, others at most 5). Look at the slides (1366 x 768) against `handoff/DESIGN_RULES.md`.
