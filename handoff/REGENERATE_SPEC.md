# Regenerate, Example and Practice page: Tim's spec (4 Dec, 20 questions)

## Goal
1. **Regenerate** a problem for **more practice on the same skill** and for **reteaching after a miss**.
2. **Example first:** show a worked twin problem before students do the real one, then go back to the original.

## Who
The teacher or instructional assistant, on the board (lesson player). Students don't use it on devices.

## What a regenerated problem changes
- **Numbers, the matching picture AND the context** (object, names, story), from checked lists. The skill, question type and steps stay the same.
- **Difficulty:** Easier / Same / Harder. Easier means smaller numbers, no regrouping, more picture support.
- **Word problems and puzzles:** start with a **checked bank of 3 to 5 versions** each (plain English, a picture for each, mistake-based choices); add more later if needed.
- **Everything updates with it:** the answer, the answer box digit count (joined dashed boxes), the mistake-based choices, Show steps, the teacher wording script, and the No-writing card. Nothing ever shows the old numbers.

## Buttons and navigation
- **A tiny button in the corner of each problem**, on the slides AND on the PDF in the viewer. Pressing it opens the options: **Same, Easier, Harder, Example, Practice page, Back, Forward, Original.**
- **Example:** makes a twin and plays its Show steps as a worked example; then Original returns to the real problem.
- **Back and Forward** step through the generated versions; **Original** always returns to the lesson's own problem.
- **Hidden when printed:** student paper stays clean.
- Tim asked for mockups of 3 placements: the corner button with a pop-up menu, buttons in the problem's tool row, and inside the gear menu.

## Practice page
- **Per problem:** a page of problems like this one. The teacher **chooses the count (4, 6, 8, 10) and the level (Easier, Same, Harder, Mixed).**
- **Per lesson:** a lesson-level Practice page; the teacher **chooses which problem types** to include.
- **Output:** a print PDF with a key, AND it opens on the board in the player (one problem per slide).

## Quick facts
A "Regenerate Quick facts" button on the warm-up's Quick facts row:
- **Press:** redraws the whole row from the same fluency step and spaced review mix, with no repeats, and the score box resets.
- **Small arrow:** picks the fluency step or level (it ties to the class fluency level).

## Which problems
**Everything:** lessons (slides and sheets), warm-ups, homework, review lessons, quizzes, pre-assessments and assessments.
- **On assessments**, Regenerate makes a labeled **"Retake version"** with its own key: the same skills and levels, new numbers. The original stays the official record and the Google Form.

## Repeatable
Each generated problem or page has a short **version code** (a seed, for example "v7"), printed small in the footer. The same lesson, problem and code always rebuild the same problems and key. **Nothing is stored for each page**, so it scales to thousands of pages.

## Success criteria
- **Main measure:** never wrong, always on-skill. Every generated problem is mathematically correct, practices the same skill and steps, and passes DESIGN_RULES (joined boxes, the picture matches the numbers, plain English, the focus picture big and centered). An automatic checker runs thousands of generations with **0 failures**.
- **Also checked:** it looks like the original's style, and it's fast (under 1 second).

## Good enough to release
**The pilot strand is perfect:**
- all Counting and Place Value problems work (Same, Easier, Harder, Example, Practice page, Back, Forward, Original) with 0 checker failures;
- Tim has looked and given his OK;
- problem types that can't generate safely yet show **no button** rather than a weak one.

## Order
1. **Static mockups:** the 3 placements; the corner button and its menu; a Practice page and key; a Quick facts redraw; an assessment Retake version.
2. **A working pilot on 3 CPV lessons** for Tim to click through.
3. **The whole CPV strand.**
4. **The other strands.**

## Tim's pick (4 Dec): Placement A, the tiny corner button
Mockups: branch `regenerate-mockups`, `handoff/regenerate-mockups/`. Build the pilot with Placement A.

Defaults for the mockup helper's open questions (first session's call; Tim can change them):
- **"New context" on a bare-number problem:** add one short story line ("Omar makes 427 with blocks.") and keep the same question.
- **After a change:** Back, Forward, Original and the version code show in the problem's title bar, and also in the corner menu.
- **Practice page output:** two buttons, Show on board and Print PDF + key.
- **The assessment corner menu:** Make retake version, Practice page, Original.
- **Problem types that can't generate safely yet:** no corner button on the problem; grayed out with "not ready yet" in the lesson Practice dialog.
- Keep the mockup `src/` scripts on the branch.
