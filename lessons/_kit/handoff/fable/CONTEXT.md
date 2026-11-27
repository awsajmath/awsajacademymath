# Context: who uses the lesson player, where, and what Tim has asked for

Read after README.md. Facts here come from `lessons/HANDOFF.md`, `lessons/README.md` (Player section),
`lessons/_kit/handoff/team/PLAYER.md`, `team/BESTTOOLS.md`, `team/qa/player_qa_27nov.md` and Tim's messages up to 27 Nov 2026.

## 1. The people

- **Tim**: Grade 5 teacher and curriculum coordinator, Awsaj Academy, Doha (Asia/Qatar time). He owns the lessons and is
  the person who approves every design. He teaches with the player himself and hands it to colleagues PK to G5.
- **Teachers**: classroom teachers PK4, K, G1 to G5. Not technical. They open a lesson from the site
  (https://timjmills.github.io/awsajacademymath/, ▶ READY popup: Presentation / Student sheet / Extra Practice) and teach
  from the board. They must be able to teach a lesson they have never seen before, reading the guide as they go.
- **Students**: ages 4 to 11, mostly **ELL** (Arabic first language), with **SPED** and Tier 2 students in every class.
  They need short words, big clear pictures, one problem at a time, and concrete → pictorial → abstract (CPA) steps.
  Key words appear with Arabic script + English-letter transliteration (key words only, never sentences).
- **Setting**: Qatar. Money is Qatari: riyals (QR) notes and dirham (dh) coins (1, 5, 10, 25, 50 dh; 100 dh = QR 1),
  plain circles and notes, never real designs and never $ or ¢. K to G3 coins show whole dirhams (25 dh); G3 writes
  "QR 1 and 25 dh"; from G4 coins show riyal decimals (0.25) and amounts read QR 1.25 (decimals start where the CCSS does).
  US spelling. No pig-related words. Contexts fit a school in Qatar.

## 2. The hardware

| Where | Screen | Input | Notes |
|---|---|---|---|
| Classroom (main) | **Promethean interactive board**, about 1920×1080 (some 3840×2160) | finger touch + stylus, sometimes a mouse at the desk | Teacher stands at the board, students sit 2 to 6 m away. Top of the board is hard to reach for short teachers; the bottom bar is at arm height. Palm and sleeve touches happen. |
| Planning, small groups | laptop 1366×768 (also 1920×1080) | mouse / trackpad | Smallest common screen: everything must still fit. |
| Print | A4 | — | Student sheet, Extra Practice, teacher wording (Cards or Table). |

The internet in school is usually fine; ink, pieces and feedback are kept in localStorage and feedback is queued offline.

## 3. The lesson

Every lesson follows White Rose Maths (WRM) small steps, mapped to CCSS. About 935 lessons, PK to G5.

| Part | What happens | On the slide | On the student sheet |
|---|---|---|---|
| Title | goal, "I can ..." | title slide | page 1 header |
| **Warm-up** | ONE set of **4 boxes** (2×2), spaced review: last week / last month / last term or earlier grade / fluency; boxes 1-2 easier, 3-4 harder. Each box has its own guide note and tools (`warm4_guides`). | 4 boxes + answers slide | page 1 |
| **Check** | "What do I already know?" pre-check | problems + answers | page 1 |
| Learn | key words, the model | Let's learn | vocab box |
| **I Do** | teacher models (the guide's steps and Say lines) | one problem per slide | yes |
| **We Do** | together, students answer | one per slide | yes |
| **You Do** | independent ★ / ★★ / ★★★; a problem can be shown big in the **You Do pop-up** | list + answers | yes |
| **Exit ticket** | half a page, "I can do this." / "I need more practice." | one slide | last page |
| **Extra Practice** | problems that did not fit the page caps (PK4 2, K 4, G1-5 5 pages) | slides at the end | `extra.pdf` (max 2 pages) |

Each problem has a **teacher note** in the guide: a student-facing line first ("In this problem we ..."), then shaded
blocks with coloured headings (Point, Do, Say, Watch for, ELL / Tier 2), the **★ Best tools** row (2-3 ranked tools,
pre-loaded with the problem's values; planned tools are grey "coming soon" chips) and a closed **Visual / concrete
support card** (`details.gsupport`) with a concrete way and a visual way, each with its own tool (✋ Concrete tool,
👁 Visual tool). On screen the note is shown as a teacher script (Say biggest, numbered steps, tap chips; ▾ Expand all).

## 4. The player today (what Fable will audit)

- **Container**: `#wrap > #stage` holds the slides (1600×900, scaled to fit what is left after the guide, the dock
  column, the top bar (52 px) and the bottom bar (64 px)). **Student sheet** view (`#sheet`) shows `sheet.html` pages
  (or `sheet.pdf` via pdf.js) one under another, scrolling, each with its own ink canvas. Switching: 🖥 Slides / 📄 Student
  sheet segmented button (S key). PDFs open in new tabs (↗ Open sheet, Print menu "Just the PDF", Contents → Extra Practice).
- **Top bar** (`nav.js`): ☰ Contents (jump to any part/problem in slides or sheet), where-am-I, title, 🖨 Print
  (checklist: Warm-up, Lesson, Extra Practice, Teacher wording lesson / extra, Cards or Table; presets Lesson only /
  Everything; "Open in new tab" builds one document).
- **Bottom bar** (`#bar`, 64 px): ⛶ full screen · ◀ count ▶ · ▲ ▼ ⤢ (pick problem, You Do big) · Slides | Student sheet ·
  👆 pointer · ✏️ pen · 4 colour swatches · 3 sizes · 🖍 highlighter · 🧽 eraser · ↶ undo · 🗑 clear · 🧰 Tools ▾ ·
  👁 Answer · 📝 notes · (sheet view: 🖨 Print, ⬇ PDF / ↗ Open sheet) · ➕ Extra · 📘 Guide · ⚙ settings (dock.js) · 💬.
  About 30 controls in one row.
- **Pen palette** (`#penpal`): on touch screens a big 60 px palette at the screen edge (pointer, pen, highlighter,
  eraser, 4 colours, size, undo, clear, ⇆ side); folds to one ✏️ while the pointer is on.
- **Guide** (`#guide`): ONE guide, at the side, top or bottom (◧ ⬒ ⬓, remembered; also in ⚙). Never two.
- **Tools**: about 71 tool keys (52 tools). Open from the guide (best tools row, "Tools:" row, support card), or from
  🧰 Tools ▾ (this lesson's tools first, then all). A tool opens as a **floating window** (`body > .panel`: title bar with
  🔍 zoom-to-problem, ◫/⧉ dock, ⇆ side, 💬, A−, A+, ▾ fold, ✕; ⇲ corner resize) or as **pieces** on the slide (ten frame,
  counters, cubes, rods, place value chart pieces: draggable, under the pen). **Dock** (`dock.js`): "Side by side" puts
  every window in a column at the right/left edge and narrows the slide; Auto = docked on wide screens (≥ 1100 px).
  **Zoom to the problem**: when a tool opens, the view zooms on the current problem, dims the rest (`.dk-dim`) and shows
  that problem's wording in `#dockStrip` (the guide is used instead when open).
- **Ink**: pen, highlighter, eraser on the slide (`#ink`, 1600×900 logical), on each You Do pop-up problem (own ink),
  and on each sheet page (`canvas.sink`); saved per lesson in localStorage. Pointer Events, palm rejection, stylus beats
  finger, two fingers scroll the sheet. **Magic colour ink and magic answer pen**: in progress on branch `magicpen`.
- **Feedback 💬**: slide/page 💬 and a 💬 on every tool window: dialog shows "Feedback on: <problem>", quick tags, note;
  sent to the tracker (`TRACKER_FEEDBACK.md`), queued offline.
- **A+ / A−**: per tool window zoom (0.5× to 3×). There is no whole-lesson text size control.

## 5. Tim's requests and past bugs

Status: **fixed** (built and tested), **open** (not done), **in progress** (a branch is on it), **data** (built; lesson
data still being filled). Source in brackets. Quotes are Tim's words.

### Container, navigation, views
1. Smooth movement between slides, student sheet, PDFs, tools and writing; "the main container and the menu do not feel smooth" (PLAN.md, 27 Nov). **open** (the redesign).
2. READY opens a popup: Presentation / Student sheet / Extra Practice; prominent Print; ☰ Contents to jump to any part or problem, in slides or sheet (HANDOFF, 24 Nov). **fixed**
3. The whole current problem must always be visible on screen, no cut-off; scale or scroll to fit (HANDOFF new-requests 7, 25 Nov). **fixed** for slides (fitSlide) and the You Do pop-up (player_qa_27nov fix 2: pop-up cut off the bottom). Regressions from tools: see 22-24.
4. Picking a problem with ▲ ▼ / arrows even with the pen on; yellow glow on the picked problem; its guide note glows (README Player). **fixed**
5. You Do pop-up: one problem big, own ink, ◀ Back / Next ▶ cycling, ✕ Close (README). **fixed**
6. Arrow keys move through problems in the sheet's order in slides, sheet and pop-up (README). **fixed**
7. Extra Practice button on the slides and the sheet (HANDOFF plan 2). **fixed**
8. Every sheet problem links to its own teacher wording and tools (data-q per problem, sheet.html) (HANDOFF, 24 Nov). **fixed**
9. Print checklist: Warm-up, Lesson, Extra Practice, Teacher wording (lesson / Extra Practice; Cards or Table); presets; one document in a new tab (new-requests 12; PLAYER.md 10). **fixed**
10. Zoom to the problem when a tool is out (problem + tools + that problem's teacher wording; zoom back out on click or ✕), with a settings switch to turn it off for teachers who want just the PDF (HANDOFF, 24 Nov). **fixed** (dock.js), but see 22.

### Teacher guide and wording
11. Only ONE teacher guide at a time (two showed at once: side + top/bottom); setting side / top / bottom, remembered (new-requests 6). **fixed** (pl1)
12. Teacher wording layout: student-facing line first ("In this lesson we will ..."), then shaded blocks with coloured headings (Say, Do, Watch for, ELL / Tier 2), one short line each; "it's difficult to read all unbroken" (HANDOFF Q9, 24 Nov). **fixed**
13. On screen = teacher script (Say biggest, numbered steps, Watch / ELL / Tier 2 / Point as tap chips) with Expand all; print = Cards or Table (HANDOFF, 24 Nov). **fixed**
14. Teacher wording builds understanding, not only steps: Say lines also say WHY (HANDOFF, 24 Nov). **data** (content waves)
15. Guide steps lost numbers ("Start at 16. 2. Jump 4 to 20." showed "Start at") (player_qa_27nov fix 1). **fixed**
16. Warm-ups get their own teacher wording and tools per box (new-requests 2). **fixed** in the player; **data**: 319 lessons still lack per-box notes (player_qa_27nov_content_gaps.md).
17. Visual / concrete support card for every problem, opened only if needed, building understanding (new-requests 1). **fixed** (player); **data**: 136 lessons without cards.
18. Best tools: "for each lesson we need to identify the 2-3 best tools for each problem and have them automatically appear on the teacher guide side bar to open ... some of the best tools might not even be built OR conceived yet" (27 Nov). **fixed** (player row, catalogue, 3 pilots: k-part-whole-model, g3-fractions-on-a-number-line, g5-multiply-fractions-by-fractions); **data** being filled per lesson (BESTTOOLS.md wave, PK and K first).
19. "for the visual concrete portion try to have a tool that is made to correspond to each of these as well": ✋ Concrete tool / 👁 Visual tool on the support card (27 Nov). **fixed** (player); **data** being filled.
20. Arabic key words + transliteration in the guide (HANDOFF Q10). **fixed** (key words card)

### Tools: framework
21. "you pull it up and it automatically has the problem in it", free setting optional; every tool pre-loads the problem's values (place value chart with the exact number, number line range/marks, fraction bars, base-10, money, clock, arrays) (24-25 Nov; new-requests 3). **fixed** for the guide's tools (tools_preload_test.js); gaps remain per tool (TOOLS_INVENTORY.md).
22. **Highlight frame covering problems** (the zoom/picked frame or the dim sits over the problem). **in progress** (branch `hlfix`).
23. **Tools shrinking / clipping the lesson** (opening or docking a tool scales the slide down or cuts it). **in progress** (`hlfix`).
24. **Number line window not resizable** (it will not widen, so 0-1,000 is cramped). **in progress** (`hlfix`).
25. Docked tool can't be undocked/closed: the ✕ can go off screen; close/undock always visible (new-requests 4). **fixed** (pl1)
26. Dragging a tool resizes it: dragging must only move; resize only from a clear corner handle (new-requests 5). **fixed** (pl1); docked-drag jump in size fixed 27 Nov (player_qa_27nov fix 3).
27. Two tools at once (100 chart or multiplication chart beside another tool, or one tool while writing on the slide or PDF); a "Side by side" dock (HANDOFF, 24 Nov). **fixed** (dock.js)
28. Feedback 💬 on every tool window recording lesson, slide, problem, tool key and loaded values; every feedback identifies the problem; quick tags (PLAYER.md 13-14, 27 Nov). **fixed**
29. Fractions: a whole (10/10) shows a blue ring around all the parts (new-requests 8). **fixed** (fraction bars, circles, decimal grid, mixed numbers)
30. Number line: jumps appear one by one, with a "Show all" button (HANDOFF Q12). **fixed**
31. **Tim, 27 Nov, verbatim (the "not smooth" example):** "something that does not feel smooth as an example is when I was calling the decimal model up to change from 10ths to 100ths I had to scroll down and go to the bottom. it was not automatic. also the placing/spacing/and docking were a bit glitchy, also it did not remember that I used tenths before. Nor did it read/know from the problem that it should be in 10ths." **open**. Principles that follow (apply to every tool, see RUBRIC.md "Smooth tool" and journey j08):
    - (a) a tool's most-used controls are at the top and visible without scrolling (no "Change numbers" detour for the main switch);
    - (b) a tool infers its mode from the current problem (tenths vs hundredths, the denominator, the number range);
    - (c) a tool remembers the teacher's last settings per lesson / problem;
    - (d) placing, spacing and docking are predictable and stable (no jumps, no overlap, same place every time).

### Tools: requested tools (built unless marked)
32. Decimal place value to millions, with counters and the written number (24 Nov). **fixed** (pvchart)
33. Mixed numbers / improper fractions as squares or circles; fraction number lines and comparing them; 2D and 3D shapes; volume explorer (24 Nov). **fixed** (mixedfrac, fractionlines, shapes2d/3d, volume; volume turns in 90° steps only, no perspective)
34. Column method (+ − × ÷) lining up the problem with place value, "step by step OR manual write and solve", DMSB division (24 Nov). **fixed** (toolscol.js); open questions: regrouping above or below, decimal division.
35. Qatari money tool (QR notes, dh coins) replacing $ and ¢ (HANDOFF Q8). **fixed**
36. Tools that show "Coming soon" and are used by lessons get built (pattern blocks/tangram, ruler, unit measure, pattern maker, dice, fingers, bar model, dots) (24 Nov). **fixed**
37. Hundreds bucket in the bundles tool: make / break a hundred, bundles drop into a pail labelled with its value (27 Nov). **fixed** (commits 7cb8957d, 2fee3336)
38. PK and K: "effective visual tools for every PK and K lesson or at least conceptions of them" (27 Nov). **open**: planned early-years tools (countmat, flashdots, storymat, matchline, numeralwrite, partmat) in tools_catalog.py.
39. Planned tools (26+ in PLANNED, ranked): base10, areamodel, fractionstrips, doublenumberline, barbuilder, paperfold ... **open** (PLAN stage 1b / 6).

### Pen and ink
40. Pen on the Promethean was hard to use: rebuild on Pointer Events, touch-action none, no page scroll/zoom while drawing, palm rejection, big toolbar buttons ≥ 56 px, thick default stroke, eraser, clear, undo, finger + stylus + mouse, devicePixelRatio, resize without losing ink (PLAYER.md 15). **fixed** (pl1; tested with synthetic pointers, not yet on a real board by Fable)
41. Pencil size thin / medium / thick, [ and ] keys, remembered (24 Nov). **fixed**
42. Pen works on the student sheet view with a tool open (HANDOFF two-tools note). **fixed**
43. **Magic colour ink and magic answer pen** (27 Nov). **in progress** (branch `magicpen`; the harness skips these steps with "not built yet" until the feature is detected).

### Feedback, print, other
44. NOT approved: exit-ticket taps in the player. Leave out (HANDOFF, 24 Nov).
45. Teacher wording print for small groups: Lesson, Extra Practice, or both, as a clean A4 document (24 Nov). **fixed**
46. Zero errors: every lesson gets a fresh-eyes review and the site a full crawl (every link, lesson, slide, tool, print) before and after publishing (24 Nov). **ongoing** (crawler, qa/)

### Bugs fixed in the 27 Nov player QA (35 lessons, both sizes) — regression watch list
- guide steps lost numbers (15); You Do pop-up cut off the bottom of the problem (3); dragging a docked tool resized it (26); G2 doubling frames wrapped.
- Not defects but worth a design look: ten frame, counter and cube pieces sit on the slide with no window (no 💬, no ✕, cleared only by 🗑); dot paper toggles the background; a floating tool dragged past the left edge is clamped back.

## 6. What "good" means to Tim (his rules for the redesign)

- One calm space: the current problem is the centre of attention, whole and readable; tools and guide sit around it, never over it, and never shrink it below readable size.
- The right tool is one tap away, already showing the problem's numbers and the right mode.
- Fewer taps, bigger targets, nothing hidden that a teacher needs mid-lesson.
- Tools teach: they make the structure visible and bridge concrete → pictorial → abstract for ELL and SPED students.
- Keep the content rules: stacked fractions, landscape answer boxes, page caps, 4-box warm-up, US spelling, Qatari money.
