# Tools: touch-first redesign plan (Tim, 4 Dec)

Teachers and students use the tools by hand on a large Promethean board. Every tool must be simple, use touch only, and be obvious without instructions.

## Tim's decisions
| # | Topic | Decision |
|---|---|---|
| 1 | Who | Teacher **and** students at the board. Main controls within a child's reach. |
| 2 | Menus | **No pop-up menus, dropdowns or settings lists.** Every choice is a big button or +/- stepper, always visible. |
| 3 | Buttons on every tool | **Load this problem**, **Start again**, **Show answer**, plus Undo, pen and A+/A-. (Feedback stays, from the tool feedback work.) |
| 4 | Load this problem | Sets up **everything the problem gives**, with the answer hidden until Show answer. |
| 5 | Two models in one problem | **Both shown in one tool**, lined up for comparison (example: a ½ bar above a tenths bar for ½ = 5/10). |
| 6 | Button placement | **Along the bottom** of the tool; the picture fills the top. |
| 7 | Moving things | **Tap to add, drag to move**, drag off the tool to remove. |
| 8 | Entering numbers | **Big − / + buttons** (hold to go faster). No keyboard. |
| 9 | Success test | **Both tests:** (a) a teacher who has never seen the tool loads the problem and models it in 30 seconds with no help text; (b) a first grader at the board can do the problem after one demonstration. |
| 10 | Order | The tools used most in lessons come first. Also, **every problem is tagged with its 2 to 5 most effective tools**, best first. |

## Decision, 4 Dec: fix all the problems in `tools-audit/`
- **Keep the setting "Open tools with this problem's numbers" OFF.** Opening a tool never loads the problem by itself.
- **Every tool gets a "Load this problem" button.** It loads the whole setup (every given number and model) with the answer hidden until Show answer.
- **Also fix:**
  - the about 5,500 load gaps;
  - the about 1,500 problems that show the answer on load;
  - pop-up menus and keypads, replaced by big buttons and − / + steppers;
  - targets under 60 px;
  - controls moved to the bottom;
  - two models in one tool (for example the fraction bar showing ½ and tenths);
  - the 29 planned tools that aren't built.
- **The redesign runs at high effort.**
- **Show steps (Tim, 4 Dec):** a button that shows how the answer is reached, one step at a time, on the tool's picture. Each step has big plain words under it.
  - After the answer is shown, the steps play again automatically in a loop (about 1.5 s a step), with a big Pause / Play button. Start again stops it.
  - With reduced motion turned on, nothing loops; the steps are still tappable.
  - Steps come from the per-problem data, with the lesson guide's steps as a fallback.

## Tim, 4 Dec (later): too many buttons
Looking at the times chart (Row −, Column −, Product ?, 10 | 12, Undo, Again, Answer), Tim felt there were too many buttons at once. Put the less-used ones behind **one big settings gear per tool**.
- **Always visible:** the picture, plus Load this problem, Show answer, Show steps, Start again and **Feedback** (Tim, 4 Dec: Feedback is visible on every tool, never behind the gear).
- **Behind the gear:**
  - tool options such as 10 | 12 and Five frame | Ten frame;
  - Undo, pen, A− / A+.
- **The gear opens one large panel of big buttons on the tool,** not a small dropdown. It closes with one tap.


On a ½ vs 5/10 fraction bar problem, loading the problem drew only the 5/10 bar, not the ½. Rule from now on: **Load this problem must encode the whole problem.** A test checks that every number and model in the problem appears in the loaded tool.

## Work
1. **Inventory.**
   - For all 85 tools in `lessons/player/tk/`: how often each is planned in lessons, its menus and pop-ups, its targets under 60 px, and where its buttons sit.
   - Rank by use.
2. **Per-problem best tools.**
   - For every problem (slides, sheets, assessments), list its 2 to 5 most effective tools, best first, each with the full load config.
   - Store these in the lesson data. The player already has "best tools" (★ 3 best); widen it to 2 to 5 and the full problem.
   - Check every config against the problem text: every given number appears in it, and the answer is hidden.
3. **Shared tool frame in `tk.js`.**
   - A bottom control bar: Load this problem, Start again, Show answer, Undo, pen, A−/A+, Feedback.
   - Big − / + steppers.
   - No pop-up menus.
   - Every target at least 60 px on the board, and still at least 44 px on small screens.
4. **Redo tools in usage order.**
   - Top 15 first: remove the menus, move to tap to add and drag to move, add two-model support where problems need it (fraction bars, number lines, base 10 and more).
   - Then the rest.
5. **Tests.**
   - `tools_touch_test.js`, every tool:
     - no `select` elements and no pop-up menus;
     - all targets at least 60 px at 1920 × 1080;
     - the controls are in the bottom bar;
     - Load this problem reproduces every given number of a sample of problems;
     - Start again restores the loaded state.
   - `menus_test` 0 failed.
   - Screenshots for Tim of the top 15, before and after.
6. **Pilot with Tim** on the top 3 tools before rolling out.

## Note
The tool bar layout (where the strip of tools sits in the player) is a separate choice: `mockups/toolbar/`.
