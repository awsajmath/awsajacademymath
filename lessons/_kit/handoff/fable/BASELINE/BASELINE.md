# Baseline ("before" evidence)

**Status, 27 Nov 2026:** the full multi-pass baseline is NOT run yet. Tim moved the Fable audit to after stage 0
(hlfix and magicpen merged, best tools assigned to the 26 sample lessons; about 3 Dec). Run it then with
[HOW_TO_RUN.md](HOW_TO_RUN.md) and replace this file with its summary.

## Smoke test (`smoke/`, committed)
`node run.js --out ../BASELINE/smoke --configs laptop --journeys j01,j02 --passes p1 --video --mp4`
(drafts-w09 at 420fbc8b, 1366×768, mouse). Open `smoke/index.html` (steps, intents, checks, timings, taps, both
videos with a clickable chapter list).

| Pass | Lesson | Steps | Failing | Skipped | Taps | Video |
|---|---|---|---|---|---|---|
| j01 p1-slides-first | g2-hundreds | 28 | 0 | 4 | 65 | `videos/g2-hundreds_p1-slides-first_laptop-1366x768.mp4` (2.2 MB) |
| j02 p1-slides-first | k-part-whole-model | 26 | 1 | 0 | 67 | `videos/k-part-whole-model_p1-slides-first_laptop-1366x768.mp4` (2.4 MB) |

- **Fail (1):** j02 step 3: opening the K picture-counters tool (`objects`, best tool 1 on warm-up box 1) makes the
  whole page scroll sideways by 245 px (`no-hscroll`).
- **Warnings (125):** controls under 44 px (50: bar buttons 38×40 and 30×28 at 1366, tool title-bar buttons), ✕ on tool
  windows 12-18 px (32), slide drawn at 34-44% while a tool is open (19: "tools shrinking the lesson", **known, fix in
  progress (hlfix)**), main thread blocked 0.3-2.6 s on slide changes with the pen palette / guide (13), tools that
  need an inner scroll (6), the pen palette covering 11-17% of the problem (5).
- **Skipped (4):** j01 support card has no ✋ / 👁 tools yet (data), the docked number line has no ⇲ resize handle and
  no A+ (docked tools hide them: the "number line window not resizable" bug, **known, fix in progress (hlfix)**).
  Magic ink steps are not in p1; in p3 they log "not built yet (magicpen)".

## Harness validation (scratch, not committed)
p2-sheet-first, p3-mixed-heavy and free play were run once on `j08` (G4 tenths and hundredths) on the touch config:
all four passes complete (79 steps, 24 failing). What they caught (to confirm in the real baseline):
- Decimal grid: opens in hundredths on a tenths + hundredths problem; switching to the tenths / hundredths grid
  **clears the shading** (3 tenths cannot be renamed 30 hundredths on the same grid); reopening does not remember the
  last grid (Tim's example, principles b and c). Its colours (tenths yellow, hundredths blue) differ from the slide's
  model (tenths blue, hundredths orange).
- With a tool open on the student sheet, the page scrolls sideways (640-890 px).
- Dragging a docked tool out of the column: a 0.54 layout shift, and the floating tool covers 36-50% of the problem.
- Two tools open + free play: the picked problem was 100% covered (tool + guide + `.dk-dim`) so the teacher could not
  tap it (**known: highlight frame / dim covering problems, hlfix**).
- ▼ on the sheet starts at warm-up 1 whatever the slide was; the guide follows, the open tool does not.

## Observed while building the pack (first look; Fable to confirm and score)
1. **Any tool shrinks the lesson.** At 1366×768 the slide goes from 72% to 34% as soon as a tool opens (Auto layout
   docks it in a 464 px column and zoom-to-problem re-fits); at 1920 to about 61%. The tool itself is drawn at 0.5-0.6×,
   so its ✕ is 12-18 px. (hlfix)
2. **Main tool controls fall below the fold.** In the docked column 16 of 60 windowed tools hide buttons below the
   fold (12 hide all of them: clock, volume, turns, pattern blocks, tangram, jug, position, gridmap, coordgrid ...);
   21 need an inner scroll. Exactly Tim's decimal-model complaint, everywhere.
3. **Tools do not infer, keep or remember.** No tool remembers its last settings; switching representation loses the
   amount (decimal grid); an open tool keeps the previous problem's values when the teacher moves on.
4. **The menu changes with the screen.** Under 1500 px the bar hides the colour swatches and pen sizes (colour only
   via the pen palette, which then sits over the left of the problem); the top bar (☰ Contents, 🖨 Print) disappears
   while a tool zooms; about 30 controls in one row, most 38×40 px or smaller at 1366.
5. **Docked tools lose controls:** no ⇲ resize and no A+ / A− when docked, so a teacher cannot enlarge a docked tool for
   the back row (and the number line cannot widen).
6. **Floating tools are big:** a floating bundles window covers 83-100% of the slide at 1366; dragged-out tools 36-50%.
7. **Sideways page scroll** after opening some tools (objects 245 px; tools in the sheet view 640-890 px).
8. **Answers shown or hidden inconsistently:** part-whole opens with 5, 3 and 2 filled in while the slide asks for them;
   pvchart hides all 25 readouts behind "?"; bundles hides the counts.
9. **Guide notes are long:** 100-262 words per problem; at 1366 most I Do / We Do notes must be scrolled; the Say line
   sits under the best-tools row, the steps and chips.
10. **Pieces with no window:** counters, ten frames, rods, cubes open as slide pieces with no ✕ or 💬; only 🗑 removes
    them, and 🗑 also clears the teacher's ink on that slide.
Also: the first guide open shifts the layout (CLS ≈ 0.1); support-card tools and best tools are missing in most lessons
(data, stage 0); the K pilot's ✋ concrete tool (`partmat`) is a planned chip only.
