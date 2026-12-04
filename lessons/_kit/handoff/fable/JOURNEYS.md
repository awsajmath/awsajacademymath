# Teacher journeys: teach it as a teacher

**Every pass is a lesson taught to real children, not a test script.** Before each pass, read its lesson-plan narrative
(what the teacher wants the class to understand today, and which students need support). At each step, the teacher
reads the guide first (the student line, the steps, the "Say" line), then acts: models on the slide with the pen,
opens the tool the guide suggests at the moment it suggests it, gives students think time on their sheet, checks
answers, and goes back to re-teach with the support card's concrete tool when "a student doesn't get it". Every step
logs the **teacher's intent** ("I want students to see 10 tens make 100") and the harness records whether the UI
helped or got in the way of that intent (invariants, taps, timings, screenshot, video). When you (Fable) play, judge
each step the same way: *did the screen help me teach this idea to these children, or did I fight it?*

## Passes

A **pass** = one full teaching run through one lesson, on a fresh browser (fresh localStorage), along one route. Each
sample lesson gets at least 3 passes, plus seeded free play:

| Pass | Route | Covers |
|---|---|---|
| `p1-slides-first` | teach from the slides | guide at the side; warm-up box notes and best tool; I Do with best tool 1 + pen (blue) + highlighter + dock; We Do tool, write on the slide, switch to the student sheet, ▼ to the problem, write with the stylus, back to the slides (ink still there?); You Do pop-up + pen; support card → ✋ concrete tool → 👁 visual tool; exit; Print ▸ Lesson only ▸ new tab and back; ➕ Extra |
| `p2-sheet-first` | teach from the student sheet | guide at the bottom; ▼ through problems reading each note; best tool beside the sheet; writing in black (stylus), blue (finger), red (mouse); undo; open `sheet.pdf` and `extra.pdf` in a tab and come back; to slides and back to the sheet (ink on the same page and problem?); ☰ Contents → You Do; 💬; Print ▸ Everything ▸ Cards |
| `p3-mixed-heavy` | lots of tools | guide at the top; ▾ Expand all; best tools 1 + 2 + 3 + a Tools-menu tool together; dock all; drag one out (undock); ⇲ resize; A+ ×3; magic colour ink; magic answer pen; pen around the tools; switch to the sheet with tools open, write, back (tools, values, focus kept?); highlighter, eraser, undo; tool 💬; 🗑 clear; support card visual tool; then 12 seeded free-play actions |
| `free` | `--free N --seed S` | N random but realistic teacher actions (weighted: next, problem ▼, view switch, best / guide / menu tools, pen in random colour and pointer type, highlighter, undo, eraser, magic ink, drag, resize, dock, A+, close, guide position, support card, You Do pop-up, 💬), reproducible by seed, invariants after every action |

A journey file may replace a pass with its own scripted lesson (j01, j02, j08, j16 replace p1). Features not built
yet (magic colour ink, magic answer: branch `magicpen`) are detected; their steps are logged **SKIP "not built yet"**,
not failures. Missing lesson data (no best tools, no support-card tools) is logged as SKIP "data not filled yet".

## The journeys (16)

| Id | Lesson | Lesson plan in one line | Special checks |
|---|---|---|---|
| j01 | g2-hundreds | 10 tens make 100: bundles → hundreds bucket → place value chart → number line in 100s | "Make a hundred" reachable; dock; write 100 on slide and sheet; ink survives the view switch; number line window wide enough (hlfix) |
| j02 | k-part-whole-model | 6 is 4 and 2: best tools 1→2→3 (CPA), support card concrete → visual | 3 tool windows on a K screen; docking; finger writing |
| j03 | pk-1-more | 3 and 1 more is 4 with objects | pieces without a window: removing them without clearing ink |
| j04 | g1-add-across-a-10 | 8 + 5 = 8 + 2 + 3 with ten frames and a number line | You Do pop-up fits (old bug) |
| j05 | g1-choose-notes-and-coins | pay 15 riyals with QR notes and dh coins | Qatari money tool values |
| j06 | g2-tell-the-time-to-5-minutes | count in 5s round the clock | dragging clock hands by touch |
| j07 | g3-fractions-on-a-number-line | 3/4 is 3 hops of 1/4 (best-tools pilot) | planned chips: is "use today instead" clear? |
| j08 | g4-add-tenths-and-hundredths-rename-tenths-as-hundredths | 3 tenths = 30 hundredths on one decimal grid | **Tim's "not smooth" example**: (a) tenths ↔ hundredths switch reachable without scroll, (b) mode from the problem, (c) remembers on reopen, (d) dock stable; amount kept across the switch |
| j09 | g4-multiply-…-area-model | 23 × 14 as four rectangles, then the column method | two tools that must agree |
| j10 | g4-divide-a-4-digit-number-by-a-1-digit-number | DMSB with exchange shown on the place value chart | column tool mode switch at the top? |
| j11 | g5-multiply-fractions-by-fractions | 2/3 × 4/5 is 8 of 15 parts (pilot) | planned area model / paper folding chips |
| j12 | g5-volume-of-composite-solids | split into two cuboids | heavy 3D tool timings |
| j13 | g2-draw-bar-charts | draw a bar from a table | data tools side by side |
| j14 | g3-understand-improper-fractions | 5/4 = 1 1/4 with squares and the whole ring | wording matches the picture |
| j15 | g2-measure-in-centimetres-and-millimetres | measure from 0 | ruler drag / rotate by touch |
| j16 | g3-tenths-as-decimals | 1 tenth = 0.1, three ways | decimal grid must open in **tenths** (Tim's example b) |

The other SAMPLE.md lessons run the 3 standard passes: `node run.js --journeys none --lessons <slug>,<slug>`.

## Checks after EVERY step (journeys/lib.js `check()`)

| Check id | Level | What it means |
|---|---|---|
| `problem-visible` | fail | the problem in focus (picked problem, You Do pop-up, `.sfocus` on the sheet, or the slide) is ≥ 97% on screen between the top bar and the bottom bar |
| `problem-not-covered` | fail | ≤ 5% of a 6×6 grid of points on it is under a tool window, the guide, the dock strip, a dim, a bar, the pen palette or a menu |
| `problem-readable` | warn | the slide is drawn at ≥ 50% (stage scale × fit-zoom) |
| `one-guide` | fail | at most one of `#guide`, `#dockStrip`, `#notes` visible, and exactly one when the teacher has the guide on |
| `tool-in-view` / `tool-close-reachable` | fail | each tool window inside the screen; its ✕ hit-testable |
| `tool-no-inner-hscroll` | fail | no sideways scroll or clipped SVG inside a tool |
| `tool-fits` / `tool-close-size` | warn | the tool needs a vertical scroll; ✕ under 44 px |
| `tool-values` | warn | the set-up numbers appear in the tool (graphical tools: check the screenshot) |
| `tool-control-reachable` / `tool-mode-inferred` / `tool-remembers` / `tool-keeps-amount-on-switch` / `dock-stable` | warn | Tim's smooth-tool principles (a)-(d) |
| `touch-targets` | warn | toolbar, top bar, tool title bar, best-tools and pop-up controls under 44 px |
| `ink-drawn` / `ink-anchored` | fail | writing leaves ink; earlier ink is still at the same place on the same slide / page / pop-up whenever that view is back on screen |
| `room-to-write` | fail | the teacher can find a free spot on the problem to write (not all covered) |
| `no-console-errors` | fail | no page errors or console errors |
| `no-hscroll` | fail | the page never scrolls sideways |
| `smooth-layout-shift` / `smooth-long-tasks` / `smooth-time-to-ready` | warn | per step: layout shift (CLS-like) > 0.1; main thread blocked > 300 ms; screen still moving > 1.5 s after the tap |
| `print-doc`, `pdf` | fail | the print tab has content; the PDFs answer 200 |

Each step also records: `taps` (every tap / click / key / stroke the teacher made), `ms` (whole step), `readyMs`
(until stage, sheet, guide and tools stop moving for 3 frames), `perf` (`cls`, `shifts`, `longMs`, `slowFrames`),
guide reading (`Say` line, word count, "must scroll to read it all"), the view (`mode`, slide, picked problem,
pop-up, sheet problem), dock state and open tools.

## The helper library (journeys/lib.js)
`serve()` (python http.server on a free port, never 8765) · `newRun({out, shots, video, mp4, pace, slowMo})` ·
`run.pass({config, journey, pass, lesson, narrative})` → a `Teacher` `t` with:
- moving: `next() prev() problemDown() problemUp() pickProblem(n) nextUntil(sec) contents(part, item) slides() sheet() sheetProblem(n) closePop() extraPractice()`
- guide: `guideOpen(on) guidePos('side'|'top'|'bottom') readGuide() expandAll() chip(kind)`
- tools: `bestTool(rank) guideTool(key) menuTool(key) supportCard() supportTool('concrete'|'visual') panels() pieces() closeTool(k) closeAllTools() dragTool(k,dx,dy) resizeTool(k,dx,dy) toolZoom(k,'+',n) toolFold(k) dock(k) float(k) dockToggle(k) zoomToggle(k) toolBtn(k,text) toolText(k) toolState(k) controlReach(k,re) reopenRemembers(k,how) toolFeedback(k)`
- ink: `penTool('pen'|'hl'|'eraser') color('black'|'blue'|'red'|'green') pointer() write({text, fx, fy, type:'mouse'|'touch'|'pen'}) highlight() erase() undo() clearInk() magicInk() magicAnswer() pointerDrag(points, type)`
- print / PDF / feedback: `printMenu('lesson'|'all', 'cards'|'table') openPdf('sheet'|'extra') slideFeedback()`
- teacher pacing for video: `say(text) think(text, ms) wait(ms) caption({...})`
- `step(intent, fn, {say, action})` runs one step with checks; `freePlay(t, n, seed)`.
`t.write` draws digits in a simple handwriting at handwriting speed (when recording), and moves to a free spot if a
tool covers the planned one (logged: that is a finding). Feedback POSTs are intercepted (never reach the tracker).

## Configs
`board` 1920×1080 mouse · `laptop` 1366×768 mouse · `touch` 1920×1080 with touch (`hasTouch`), taps by touch, ink by
`pointerType` touch / pen. All at deviceScaleFactor 1.

## Running
See `BASELINE/HOW_TO_RUN.md`. Short version:
```
cd lessons/_kit/handoff/fable/journeys
node run.js --out ../BASELINE/run-YYYYMMDD --configs board,laptop,touch --journeys all --passes all --free 25 --seed 1
node run.js --out /tmp/one --configs laptop --journeys j08 --passes p1 --video --mp4     # one pass, with video
```
Output: `results.json`, `summary.json`, `index.html` (steps, intents, checks, screenshots, timings, taps; videos with a
clickable chapter list that seeks), `shots/*.jpg`, `videos/<lesson>_<pass>_<config>.{webm|mp4,chapters.json,vtt}`.

## Videos (for Fable and Tim)
`--video` records every pass: a cursor / touch dot with a ripple on each press, a caption bar (step number · lesson
part · teacher intent · the guide's Say line as the teacher's words · ⏳ think time), a small red "⚠ UI: <check>" badge
when an invariant fails (secondary: the lesson stays the focus), natural pauses (~0.7-0.9 s after each action, longer
while the teacher "says" a line), handwriting-speed ink. `--pace 1.5` slows it; `--slowmo 100` slows every Playwright
action. The `.vtt` file is the caption track; `.chapters.json` maps step → second.
