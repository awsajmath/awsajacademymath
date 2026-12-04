# Regenerate a problem, and Make a worksheet: plan (4 Dec)

## What Tim wants
1. **Regenerate (tiny button on each problem).** Same type of problem, same kind of picture, new numbers. Students press it when they need another one.
2. **Worksheet (tiny button).** Opens a printable worksheet in a new tab:
   - name and date lines;
   - problems spread out nicely, with the digit-box answer areas;
   - an optional answer key page.

   A small menu lists every problem type in the lesson, grouped into sections. The teacher picks:
   - **Practice:** one type at a time, in its own section;
   - **Mixed:** types shuffled.

   Then **Print** or **Open in a new tab**.

## How it works (recommended: banks built ahead of time)
The site is static, and every picture is drawn by Python in `lessons/_kit/defs/` (1,105 files, numbers written in by hand). Rewriting all the drawings in JavaScript would take far too long. So:
1. **Problem types.**
   - Each problem in a def gets a small generator: rules for the numbers plus the existing drawing function.
   - Example: `pv_shift(num, k)` with `num` a 2 to 4 digit decimal and `k` in ±1..3, kept to the lesson's limits.
   - The answer is computed, never typed. Example: `shifted(num, k)`.
2. **Banks.**
   - At build time each type makes about 30 checked variants.
   - Output goes to `lessons/<lesson>/bank.json`: picture SVG, prompt, digit boxes, answer.
   - Every variant passes the automatic picture checks from `PICTURE_AUDIT_PLAN.md`.
3. **Regenerate button.** Swaps in the next unused variant from the bank, on the slide or on the screen copy of the sheet. A "Show answer" toggle is for teachers only.
4. **Worksheet page.** `lessons/_kit/worksheet.html?lesson=<id>&mode=practice|mixed&n=12`.
   - Lays out variants from the bank with the shared paper styles: digit boxes, lettered choices.
   - Fits whole problems to the page, never splitting one.
   - Uses print CSS, plus a key page in red.

Why banks, not live random numbers in the browser:
- each variant is checked before students see it;
- the drawings stay in one language;
- it still feels endless: 30 variants a type, and a worksheet picks at random.

## Order (answer to "now or after the answer layout and pictures?")
- **Do the shared parts first.** Every generated problem reuses the digit boxes, hands, lettered choices and hop charts. Building banks on today's pictures would copy today's faults 30 times over.
- **What can start now, in parallel:**
  - tag every problem with a problem type;
  - write the bank format and the worksheet page;
  - build one pilot lesson: G5 × and ÷ by 10, 100 and 1,000, once a hop chart option is chosen.
- **Then:** roll out grade by grade, right behind each grade's picture fix.

## Steps
1. Choose and build the shared parts (digit boxes, hands, lettered choices, hops).
2. Bank format plus generator API in `lessons/_kit/bank.py`; a checker that recomputes every answer.
3. Pilot: one G5 lesson. Regenerate on slides and sheet; worksheet page in practice and mixed modes, with the key. Tim reviews.
4. Generators for every problem type, by grade, after that grade's picture audit. Agent team: one agent per grade.
5. Tests:
   - every variant's answer recomputes correctly;
   - no repeated variants;
   - the worksheet prints on Letter and A4 with nothing split;
   - menus_test 0 failed.

## Open questions for Tim
- Should students see Regenerate, or only teachers?
- Worksheet length: a fixed number, or the teacher picks (6 / 12 / 20)?
- Should a worksheet ever mix in problems from earlier lessons in the same unit?
