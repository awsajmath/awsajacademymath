# Handoff: best-tool demonstrations and missing tools (M18, continued)

Repo: awsajmath/awsajacademymath. Read handoff/PLAN.md (M18, M17) first. Rules as always: own branch from origin/main, no push
to main without the owner, show the owner before/after side by side, and mockups with every question to the owner. US spelling, no em
dashes, "assessment", "instructional assistant".

## Already done (PR 38, branch claude/m18-tool-demos)
- Audit of every lesson's ★ best tools: 10,238 problems and 29,438 set-ups, opened in Chromium. Results are in
  handoff/tool-demos/LIST.md (counts by flag, grade and tool, with examples) and handoff/tool-demos/NEW_TOOLS.md (missing tools).
  The scripts are handoff/tool-demos/audit.js and analyze.py: serve the repo root on port 8977, run `node audit.js slugs.txt out.jsonl`,
  then `python3 analyze.py` (it reads /tmp/m18/a*.jsonl, so change that path).
- Fix: the fraction bar (lessons/player/tk/fractionbar.js) loads every fraction of a compare, add or subtract problem as
  stacked bars. For a compare, Show steps shades one bar per step and ends on the longer shaded part, lit green.
  The tests pass: `ONLY=fractionbar node lessons/_kit/handoff/team/tests/tools_touch_test.js 8977` (60/60).

## What the audit found (machine flags, so some are false alarms)
| Flag | Set-ups |
|---|---|
| No demo written for the problem (the tool's general steps only) | 28,032 |
| None of the problem's numbers loaded (some are false alarms, e.g. 12 loaded as 10 + 2) | 13,352 |
| Answer not in the set-up, so a demo cannot land on it | 4,496 |
| ★ chip names a tool the player does not have (32 tools) | 1,406 |
| Counting tool on a word or picture problem (may not fit) | 595 |
| Loads 1 fraction of several (fraction bar fixed; fraction strips not yet) | 95 |

## How the tools work (where to change things)
- Tool frame: lessons/player/tk/tk.js. Load this problem: `resolve()` picks the config. It looks first at `LESSON.best[key].tools[]`,
  then at the guide's `.gbest` `data-best` JSON (the ★ row), then at `.gtools`. `prepare()` then hides the answer through `def.hideAnswer`.
- Show steps: `mkSteps()`. It uses the problem data's own steps (`tools[].steps`, applied by `def.step`) when there are any.
  Otherwise it uses the tool's general `def.steps(ctx)`. Almost no problem has its own steps today, which is why most demos are generic.
- Each tool is one file, lessons/player/tk/<tool>.js, with `init`, `controls`, `step`, `steps`, `hideAnswer` and `hasAnswer`.
  The ★ data is written by the lesson build (lessons/_kit/lessons.py `_gd(best=...)`). See handoff/tools-audit/BEST_TOOLS_FORMAT.md.

## Next jobs, most useful first
1. **Written demos for the 5 most used tools**: number line, ten frame, base ten, bar model and array. Each demo runs 3 to 6
   steps, one action per Next: load the problem's own numbers, show the moves, land on the answer and say why it is right.
   It matches the Steps wording and colors (answers in blue, the owner 11 Dec). Either generate `tools[].steps` per problem from the
   numbers, or make each tool's `def.steps` read the problem's numbers. Mock up one tool first and show the owner (before/after).
   Coordinate with the other session's Steps redesign and with M17 (Part-whole), which that session owns.
2. **Problems whose numbers are not loaded** (13,352): split the real misses from the false alarms per tool, then fix the
   configs at the source (lessons.py best data), worst tools first. The per-tool table is in LIST.md.
3. **Missing tools** (NEW_TOOLS.md): 32 tool names on ★ chips that open nothing. The most used are flashdots 183,
   percentgrid 180, estimateline 171, ratiotable 161, storymat 146, perimeter 134, venn 124, shapehunt 120 and timeline 119.
   For each one, either swap it for an existing tool that fits or build it. Every new tool needs a mockup for the owner first,
   most problems covered first, and samples first for complex tools.
4. Small ones: fraction strips get the same all-fractions rule; array tool divider to column 0 and the answer boxes overlap
   (the owner's 4th example in PLAN.md M18); a Demonstrate / Explore switch on every tool (the owner's rule for all visual tools).

## Everything else from the audit and M18 that is not started (all yours)
5. **Answer not in the set-up** (4,496): the demo cannot land on the answer. Add the answer as a hidden "?" field in each config
   (the tool's `hideAnswer` then hides it), worst tools first (see the per-tool table in LIST.md).
6. **Counting tool on a word or picture problem** (595): check each one, and swap in a tool that shows the idea. An example is
   Check 7, "A slice is a ___ of the pizza": the Part-whole tool does not fit. Show Equal parts or a fraction circle with one slice
   lifted out and the words part and whole labelled (PLAN.md M18, second example; the Part-whole tool itself is M17).
7. **Fraction strips** (tk/fractionstrips.js): the same rule as the fraction bar in PR 38. Load every fraction of a compare,
   add or subtract problem, stacked, and end the demo on the longer part. Copy `allFracs()` and the compare steps from fractionbar.js.
8. **Array tool** (tk/array.js): the divider must drag to any column, including 0. The two answer boxes under the array
   ("3 x 1 = ?" and "3 x 3 = ?") overlap. Tidy the side panel buttons. Picture: handoff/steps-style/array-tool-unclear.png.
9. **Titles**: the guide's row of best-tool chips gets a title, "Best tools for this problem"
   (handoff/steps-style/best-tools-row-no-title.png). Every open tool panel shows what it is and what it shows for this problem.
10. **Hide button blank** (white text on grey) in the Part-whole tool's demo panel (PLAN.md M18).
11. **Demonstrate / Explore switch** on every visual tool, the same on all of them (the owner's rule in PLAN.md M18).
12. **Not audited yet**: the assessments (lessons/tests/, about 1,890 questions; their ★ tools come later per
    BEST_TOOLS_FORMAT.md), and lesson problems with no Steps button (the audit only walked problems that have Steps). Run the
    same audit there once they have ★ data.
