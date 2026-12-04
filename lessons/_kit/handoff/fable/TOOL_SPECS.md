# Teaching specs for the planned tools

Stage 1b of `PLAN.md`. Written 27 Nov 2026 (Opus 5.5). Documents only: no player code was changed.

**Who reads this**

- **Tim:** skim the top 10. Each tool opens with a short plain summary ("In one look") and a few teacher moments. Tell us what is wrong or missing.
- **Claude Fable:** designs the tool framework and builds the three model tools first: `base10`, `fractionstrips` and `countmat`. Every other tool follows one of these three. Each spec gives the detail you need: setup keys, modes, states, pitfalls and tests.

**Sources.** The tool list, keys and estimates come from `lessons/_kit/tools_catalog.py` (31 planned tools; copy in `../team/TOOLS_CATALOG.md`). Real problems are quoted from `lessons/_kit/defs` by lesson id and position (for example `wedo[0]` is the first We Do problem). House rules are in `lessons/HANDOFF.md` and `lessons/README.md`. Setup keys follow `lessons/_kit/TOOLS_SPEC.md`.

**How fractions are written here.** In this document, fractions are written in words ("3 quarters"). Inside setup data they are typed `"3/4"`, the same way the defs type them. On screen, every tool **always draws fractions stacked**: the numerator over a bar over the denominator. A mixed number is a whole number beside a stacked fraction.

---

## Contents

1. Shared requirements for every tool (the template)
2. Priority table
3. Top 10, in detail: `base10`, `fractionstrips`, `countmat`, `areamodel`, `barbuilder`, `paperfold`, `doublenumberline`, `partmat`, `storymat`, `arrowcards`
4. Tools 11 to 31, shorter specs
5. Notes for the catalogue

---

## 1. Shared requirements for every tool (the template)

Every planned tool, and every existing tool once it moves onto the new framework, meets these requirements. A tool spec below only lists what it adds or changes.

### 1.1 What every tool is for

A tool is a **digital version of real classroom material** (blocks, strips, counters, a balance). It shows the **problem's own numbers** as soon as it opens. Students can see and move the maths. The words and symbols are built from the picture, never handed over without it. Each tool supports three stages:

| Stage | What it means in the tool |
|---|---|
| Concrete | The tool looks and behaves like the real material the class has just used (same colors, same moves: break, fold, slide, share). |
| Pictorial | The same objects, simplified: drawn shapes, labels, a ring round "1 whole". |
| Abstract | Numbers and the number sentence are written **from** the picture, linked to it (tap a number and its part lights up, and the other way round). |

### 1.2 Opening, setup and state

- **Opens with the problem in it.** The lesson passes a setup dict `{"k": key, ...}` from `_gd(best=[...])`, the support card's `concrete_tool` / `visual_tool`, or `tools=[...]`. The tool draws that problem at once. Tim's rule: "you pull it up and it automatically has the problem in it".
- **Free mode.** Opened from the Tools menu with no setup, a tool opens with sensible defaults and its own controls. Free mode is always available but never needed.
- **Shared setup keys** that every tool accepts:
  - `label`: the button text.
  - `answer` / `answers`: the values behind every `"?"`.
  - `"?"`: any number can be `"?"`. It is drawn as an empty box with a "?" and opens when tapped.
  - `start`: which state to open in.
  - `show`: which readouts are visible at the start.
- **Unknown keys are ignored.** A missing value falls back to a default, and the tool never fails to open. A setup the tool cannot draw (for example 5 digits on a mat built for 3) opens in free mode with a small note ("Too big for this tool: 12,345"). It never shows an error.
- **Keeps its values.** State is saved per lesson, per problem and per tool. Close the tool and open it again on the same problem, and it comes back exactly as the class left it, ink included (see 1.4). This also holds after a page refresh, using localStorage wrapped in try/catch.
  - **Reset** (↺) goes back to the problem's starting setup.
  - Opening the tool on a different problem starts from that problem's own setup.
- **One step back.** Every move can be undone (↶), at least the last 20 moves.

### 1.3 Window, placement and size (the framework)

- **Fits its window.** It opens at the size its content needs, at the largest scale that fits the free space. It never opens clipped, and it never needs scrolling inside the tool. Resizing scales the content; it does not crop it.
- **Never covers the problem.** The current problem must stay whole and readable (house rule). If there is no free space beside it, the framework uses zoom-to-problem: it scales the problem and the tool to sit side by side. The settings switch can turn zoom-to-problem off. A tool is never placed on top of the problem rectangle.
- **Docked and floating.** Docked tools sit in a side column (the "side by side" dock), and floating tools sit wherever the teacher drags them. Both work the same way.
  - Dragging the title bar only moves the tool.
  - Resizing only happens from a clear corner handle.
  - Close (✕), dock/undock, Reset, Show answer and 💬 feedback always stay on screen, never off an edge.
  - Two tools can be open at once (for example `base10` and `column`), and neither covers the problem.
- **Big touch targets.** Every button and every draggable piece is **at least 64 × 64 CSS px** at a 1920 × 1080 board resolution, with at least 12 px between targets. The board is used by small fingers and a large pen. Drag pieces need a hit area at least as big as a button, even when the piece is drawn smaller. Nothing needs a double tap, a long press or a two-finger gesture.
- **Readable at the back of the room.**
  - Key numbers: at least 48 px.
  - Labels: at least 28 px.
  - Nothing below 22 px.
  - Lines: at least 3 px thick.
  - Shading: one strong fill with clear outlines. Color is never the only signal: an "equal" ring is a ring plus a word, not only green.
  - Contrast: at least 4.5 : 1.
  - A tool must still read when it is docked at its smallest width. Below that width it wraps or stacks, and it never shrinks the text further.
- **Calm motion.** Animations take 300 to 700 ms, can be replayed, and follow the "reduce motion" setting. Nothing flashes or moves on its own, except a flash in `flashdots` when the teacher starts it.

### 1.4 Pen and ink

- When the pen, highlighter or magic ink is active, strokes over a tool are **drawn as ink**: the tool does not take them as drags. When the hand or pointer is active, the tool takes the touches.
- Ink drawn over a tool **belongs to that tool**. It moves and scales with the tool panel, it is saved with the tool's state, and Reset or Clear ink removes it. Ink drawn on the slide stays on the slide. *(Recommendation: Fable to confirm with Tim.)*
- Magic color and magic answer ink work over a tool the same way they work over the slide.

### 1.5 Words, numbers and house rules

- **Fractions are always stacked.** The numerator sits over a bar over the denominator, and a mixed number is a whole number beside a stacked fraction. A fraction is never written as `a/b` in a tool. "1 whole" is shown with a blue ring around all its parts (Tim, 25 Nov).
- **No decimals before Grade 4.** The tool reads `LESSON.grade`. Decimal modes, decimal labels and decimal money are hidden or refused below G4. From G4, decimals follow the CCSS.
- **Money is Qatari.** Plain circles show dirham coins (1, 5, 10, 25, 50 dh), and plain notes show riyals (QR). Up to G2, amounts are written in dirhams (120 dirhams). G3 writes "QR 1 and 25 dh". From G4, amounts use riyal decimals (QR 1.25). No $, no ¢, no real coin or note designs.
- **Language.** US spelling. Short, consistent maths words from the word bank (`WORDBANK.md`). Each tool shows at most one short caption at a time ("10 ones make 1 ten."). Optionally, a tool can show an Arabic key word and its English-letter transliteration on its main label (key words only; ask Tim).
- **No tricks.** Never "add a zero", "move the decimal point", "cross-multiply" or "bigger number on top". The tool shows *why*.
- Contexts fit a school in Qatar. Names come from the lessons (Amir, Noor, Sara, Ali, Huda, Tiny "they").

### 1.6 Common modes and the Show answer button

| Mode or state | What it does |
|---|---|
| **Start** | The problem as set up: givens shown, unknowns as "?". |
| **Explore** | Students move pieces freely, with error-proofing on (see each tool). |
| **Step** | Next ▶ and ◀ Back walk through a worked model one action at a time, with one caption per step. |
| **Hide part** | A cover (a cup, card or shutter) hides one part, and students say what is hidden. A tap lifts the cover. |
| **Compare** | Two setups side by side, or one over the other, lined up on the same whole. |
| **Show answer** | Opens every "?", plays the model to its end state and writes the number sentence. **Hide answer** goes back to exactly where the class was, so the class's own work is never lost. It is never on at the start. |

### 1.7 Feedback and student interaction

- Feedback to students is **calm and specific**: a soft highlight, the piece snapping back, or a short caption ("These parts are not equal."). Tools give no score and never show a red cross. A "Check" button, where a tool has one, marks the parts that are right and asks a question about the rest.
- 💬 in the title bar sends Tim's feedback with the tool key, the lesson, the problem and a screenshot of the tool's state.

### 1.8 Acceptance tests every tool must pass (Playwright)

Use a sample lesson that names the tool in `best`, at a 1920 × 1080 viewport with touch emulation:

1. Tapping the best-tool chip opens the tool in under 500 ms, with no console errors.
2. **Preload:** the tool's DOM shows the setup values (for example a `data-*` attribute per piece, or a visible readout). Each "?" is a box that opens on tap to the `answer`.
3. **Fit and focus:**
   - The panel rectangle is inside the viewport.
   - It does not intersect the current problem's rectangle, in both slide view and sheet view, and when docked or floating.
   - The tool has no inner scrollbars.
4. **Targets and type:**
   - Every button and draggable has a rectangle of at least 64 × 64.
   - Key numerals have a computed font size of at least 48 px.
   - No text is under 22 px.
5. **Dock and float:**
   - Dock and undock both work.
   - Dragging the title bar changes x and y, not width and height.
   - The corner handle changes size.
   - ✕ and dock stay inside the viewport after dragging to each edge.
6. **State:**
   - Change something, close the tool and reopen it: the state is the same.
   - Reload the page: the state is the same.
   - Reset restores the setup.
   - Opening the tool on another problem shows that problem's setup.
7. **Show answer:** every "?" shows its answer. Hide answer restores the previous state exactly (deep-equal state snapshot).
8. **Pen:**
   - With the pen on, a drag across the tool adds an ink path, and the tool's state is unchanged.
   - Moving the tool moves the ink.
   - Reset clears that ink.
9. **House rules in the tool DOM:**
   - No text node matches `\d+/\d+`: fractions are rendered stacked.
   - In K to G3 lessons, no number has a decimal point.
   - No `$` or `¢`.
   - No banned words.
10. **Free mode:** opening from the Tools menu with no setup shows defaults and controls, with no errors.
11. The 💬 button is present.

Each tool below adds its own tests.

---

## 2. Priority table

**Build priority.** Tools are ranked mainly by the catalogue estimate: about how many of the ~21,000 problems in 935 lessons would have the tool in their top 3. Two changes:

- The three **model tools** come first, because Fable builds them with the framework in stage 5.
- `storymat` moves into the top 10, because `PLAN.md` stage 1b names it as a starter and Tim asked for strong PK/K tools.

So `countmat` moves up from catalogue #15, `storymat` moves up from #16, and `zoomline` and `pvslide` (catalogue #8 and #9) lead the second group. The catalogue's own `priority` field still has the old order (see section 5).

**Real counts.** "Chosen now" comes from `python3 best_tools_report.py`, run 27 Nov. Only 65 of the 21,141 problems (3 pilot lessons) have `best` set so far, so these counts do not rank anything yet. They only show which tools the pilots reached for. Rerun the report after the best-tools wave.

**"Follows".** This column names the model tool whose interaction pattern a tool reuses:

- **B = base10:** place-value pieces that exchange, with the written method linked step by step.
- **F = fractionstrips:** a partitioned whole or a line, with shading, an equal ring and a compare line.
- **C = countmat:** objects to tap, drag and count, early-years scale, speech.

| Rank | Tool (key) | Grades | Est. problems (catalogue) | Chosen now (best + support) | Follows |
|---|---|---|---|---|---|
| 1 | Base-ten blocks mat (`base10`) | K-4 | ~1,200 | 3 | **model B** |
| 2 | Fraction wall / strips (`fractionstrips`) | 1-5 | ~1,100 | 20 | **model F** |
| 3 | Counting mat (`countmat`) | PK-K | ~400 | 0 | **model C** |
| 4 | Area model (`areamodel`) | 3-5 | ~1,100 | 16 | B (F for fraction mode) |
| 5 | Bar model builder (`barbuilder`) | 1-5 | ~800 | 0 | F |
| 6 | Paper folding (`paperfold`) | 1-5 | ~700 | 35 | F |
| 7 | Double number line (`doublenumberline`) | 2-5 | ~650 | 0 | F |
| 8 | Part-whole mat with counters (`partmat`) | PK-2 | ~500 | 12 | C |
| 9 | Number story mat (`storymat`) | PK-1 | ~350 | 0 | C |
| 10 | Place value arrow cards (`arrowcards`) | K-4 | ~550 | 0 | B |
| 11 | Zoom number line (`zoomline`) | 3-5 | ~550 | 0 | F |
| 12 | Place value slider (`pvslide`) | 3-5 | ~500 | 0 | B |
| 13 | Geoboard (`geoboard`) | K-5 | ~450 | 1 | C |
| 14 | Partition shapes (`partition`) | K-3 | ~450 | 5 | F |
| 15 | Number balance (`equationbalance`) | K-5 | ~400 | 1 | C |
| 16 | Time number line (`timeline`) | 1-4 | ~400 | 0 | F |
| 17 | Area and perimeter explorer (`perimeter`) | 2-5 | ~320 | 0 | C |
| 18 | Fraction of an amount (`fractionofset`) | 2-5 | ~320 | 1 | C + F |
| 19 | Thousandths grid (`thousandgrid`) | 4-5 | ~260 | 0 | B |
| 20 | Ratio table (`ratiotable`) | 4-5 | ~250 | 0 | B |
| 21 | Subitizing flash (`flashdots`) | PK-1 | ~250 | 0 | C |
| 22 | Counting stick (`countingstick`) | K-4 | ~220 | 1 | F |
| 23 | Match and compare (`matchline`) | PK-K | ~200 | 0 | C |
| 24 | Venn and Carroll diagrams (`venn`) | 1-5 | ~150 | 0 | C |
| 25 | Write the number (`numeralwrite`) | PK-K | ~150 | 0 | C |
| 26 | Nets (`nets`) | 1-5 | ~130 | 0 | own (beside `shapes3d`) |
| 27 | Order of operations stepper (`expression`) | 4-5 | ~110 | 0 | B |
| 28 | Mirror and symmetry (`symmetry`) | 1-5 | ~90 | 0 | F |
| 29 | Line graph (`linegraph`) | 4-5 | ~60 | 0 | own (beside `barchart`) |
| 30 | Thermometer (`thermometer`) | 1-5 | ~50 | 0 | F |
| 31 | Percent grid (`percentgrid`) | 4-5 | ~50 | 0 | F |

---

## 3. Top 10 in detail

### 3.1 `base10`: Base-ten blocks mat (regroup) · rank 1 · MODEL TOOL B

**In one look.** The class's base-ten blocks on the board: hundreds (flats), tens (rods) and ones (cubes) on a place value mat. When a column has 10 or more, the class watches 10 ones snap together into 1 ten. When they need more ones, they break a ten into 10 ones. The written column method grows beside the blocks one step at a time, so every small "1" the students write matches something they saw happen.

**What it is for**

- **CCSS:** K.NBT.A.1, 1.NBT.B.2, 1.NBT.C.4-6, 2.NBT.A.1, 2.NBT.B.5-9, 3.NBT.A.2, 4.NBT.B.4. Decimal mode for 4.NF.C.6 and 5.NBT.B.7 (G4 and up only).
- **Grades:** K-4.
- **Lesson types:** teen numbers and "tens and ones", 10 more and 10 less, adding and subtracting 1s, 10s and 100s, column addition and subtraction with exchange, partitioning, comparing.
- **Estimate:** ~1,200 problems (catalogue #1); chosen 3 times in the pilots.
- **Stands in today:** `rod`, `cube`, `flat` (loose pieces), `bundles`, `pvchart` (counters), `column`.

**Concrete → pictorial → abstract**

- **Real material:** Dienes / base-ten blocks on a laminated H | T | O mat. Bundled straws in K.
- **On screen:**
  - A mat with 2 to 4 columns, ones on the right.
  - The blocks look like the real ones: a flat is a 10 × 10 square with faint grid lines, a rod is a 1 × 10 strip, a cube is a single square.
  - Same colors as the class set (one neutral wood or cream tone, or the class's own color if Tim names it).
  - For a + or − problem, the first number sits in the top row and the second number in a lower row.
  - Under each column is a digit box showing how many pieces are in it. Under the mat is the number in digits and, optionally, in words.
- **Link to symbols:**
  - The `column` method sits beside the mat (or below it when docked narrow), with the same columns lined up.
  - Each action on the mat writes its step in the column: "6 + 7 = 13 ones" then "write 3, exchange 1 ten" then the small 1.
  - Tapping a digit in the column lights up its blocks, and tapping blocks lights up the digit.
- **What a static picture can't show:** the **exchange itself**. Ten separate cubes become one rod (and one rod becomes ten cubes) *and the total stays the same*. A printed picture shows only the before or the after. The animation is what shows "10 ones are 1 ten".

**Teacher moves**

1. Build the number first: "Show me 46. How many tens? (4.) How many ones? (6.)" Tap each column's digit box to show it.
2. Count the ones together: "6 ones and 7 ones. How many ones? (13.) Can we have 13 in the ones? (No.) We exchange: 10 ones make 1 ten." Tap Exchange and watch the snap.
3. Subtraction with a break: "253 take away 27. 3 ones. Can I take 7? (No.) Break a ten." Tap a rod: "1 ten is 10 ones. Now we have 13 ones."
4. Link to the written method: point at the small 1 in the column. "Where is this ten on the mat?" A student taps the new rod.
5. Hide and check: cover the column method and ask a student to write the next step from the blocks. Then tap Show step.

**Student interaction (touch)**

- Drag blocks from a tray (+ buttons under each column also add one) and drag them off the mat to the bin to take away.
- Drag 10 cubes onto the tens column (or tap **Exchange** under the ones column) to make a rod. Tap a rod (or drag it onto the ones column) to break it into 10 cubes. Hundreds work the same way.
- **Error-proofing:**
  - Blocks snap into their own column only. A rod dropped in the ones column asks "Break this ten into ones?" and does not drop silently.
  - Exchange is enabled only when a column has 10 or more pieces.
  - Pieces line up in neat fives (the rekenrek pattern), so 7 is seen as 5 and 2.
  - A column holds at most 19 pieces.
- **Feedback:**
  - The digit box under each column updates live.
  - A column with 10 or more pieces glows softly with the caption "10 or more: exchange?".
  - On subtraction, if the class tries to take more than there are, it says "Not enough ones. Break a ten." (no failure sound).

**Setup values**

| Key | Meaning |
|---|---|
| `a`, `b` | The numbers (any may be `"?"`). |
| `op` | `"+"`, `"-"` or `"show"` (build `a` only). |
| `cols` | Default from the numbers, e.g. `["H","T","O"]`. |
| `whole` | `"cube"` (default) or `"flat"`: decimal mode, where a flat is 1 whole, a rod is a tenth and a cube is a hundredth. G4 and up only. |
| `steps` | `true`: step mode with the column method beside the mat. |
| `column` | `true`/`false`: show the written method (default true when `op` is + or −). |
| `answer` | The answer. |
| `start` | `"built"` (both numbers on the mat, default) or `"empty"` (students build). |
| `tray` | `true`/`false`: show the block tray. |
| `words` | `true`: number in words. |

Real problems:

- `G2_Subtract_2digit_from_3digit` `wedo[0]`: "Use base 10. Work out 253 − 27." Answer: exchange to 4 tens 13 ones, then 226.
  Setup: `{"k": "base10", "a": 253, "b": 27, "op": "-", "steps": true, "answer": 226}`
- `G1_Add_and_subtract_10s` `ido[0]`: "Use base 10. Find 20 more than 42." Answer: 6 tens and 2 ones, so 62.
  Setup: `{"k": "base10", "a": 42, "b": 20, "op": "+", "cols": ["T","O"], "answer": 62}`
- Already used in a def (`g3_fractions_on_a_number_line.py`): `{"k": "base10", "a": 389, "b": 398, "op": "show"}` (compare two numbers).

**Modes and states**

| Mode | What happens |
|---|---|
| Start | Both numbers built in two rows (or `a` only for `show`). |
| Combine (+) | "Put together" slides the second row up into the first, and the columns total. |
| Step | Next ▶: ones first, then exchange if needed, then tens, and so on. Each step has one caption and writes its column step. |
| Explore | Free drag, exchange and break. |
| Hide part | Cover a column's digit, or the whole column method. |
| Compare (`show` with `b`) | The two numbers side by side; the tool lights up the highest place where they differ ("4 hundreds and 3 hundreds: 4 hundreds is more"). |
| Show answer | Plays all remaining steps quickly, writes the answer under the mat and in the column. Hide answer goes back. |

**UX notes beyond the template**

- A mat with 3 columns and up to 19 pieces each must fit a half-width dock at 1080p.
- Pieces stack in fives. Rods stand side by side, flats stack in a staggered pile.
- With the column method beside it, the pair needs about 900 × 600 px. When docked narrow, the column method moves below the mat.

**Pitfalls and misconceptions it should expose**

- "Take the smaller from the bigger" (53 − 27, saying 7 − 3 = 4): the blocks show there are only 3 ones to take 7 from.
- Forgetting the exchanged ten (writing 46 + 27 = 613): 13 ones cannot stay in one column.
- Zero as "nothing to show" (307 read as 37): an empty tens column is drawn as an empty, labeled place with a 0 in its digit box.
- Ten as "a long cube" rather than 10 ones: tap a rod to see its 10 cubes outlined.
- Decimal mode: 0.3 vs 0.25 ("25 is bigger"): 3 rods are more than 2 rods and 5 cubes.

**Relation to built tools**

- **Replaces** `rod`, `cube` and `flat` as lesson tools. Keep those keys as aliases that open `base10` in free mode with one piece of that kind, so old defs keep working.
- **Works with** `column`: the column panel is reused, not rebuilt. `base10` drives it step by step through a shared state.
- **Stays separate from** `pvchart` (place value counters) and `bundles` (sticks): different materials, same exchange behaviour. Build the exchange engine once and use it for all three.

**Acceptance tests (extra)**

- Opening `{"a":253,"b":27,"op":"-"}` shows 2 flats, 5 rods and 3 cubes in the top row, and 2 rods and 7 cubes in the second row. The digit boxes read 2, 5, 3.
- Tapping Exchange with fewer than 10 ones does nothing (the button is disabled). With 13 ones it makes 1 rod and 3 cubes, and the digit boxes go from 5 tens 13 ones to 6 tens 3 ones.
- Tapping a rod in subtraction makes 10 cubes. The total value is the same before and after (check the readout).
- In step mode, every step adds exactly one line to the column panel, and Back removes it.
- `whole: "flat"` in a G3 lesson opens whole-number mode with a note and shows no decimal points. In G4 it reads 1.35 as 1 flat, 3 rods and 5 cubes.
- A dropped rod in the ones column asks "Break this ten?" and does not change the total until confirmed.

---

### 3.2 `fractionstrips`: Fraction wall / strips · rank 2 · MODEL TOOL F

**In one look.** The class's fraction wall on the board: one whole strip at the top, then strips cut into halves, thirds, quarters and so on, all the same length. Students shade parts, slide a ruler line down the wall to find fractions that are the same size ("1 half is the same as 2 quarters"), and pull pieces off to add or compare. It shows *why* 1 third is bigger than 1 quarter: the pieces are right there, side by side.

**What it is for**

- **CCSS:** 1.G.A.3, 2.G.A.3 (halves, thirds, fourths), 3.NF.A.1, 3.NF.A.3a-d (equivalent and compare), 4.NF.A.1-2, 4.NF.B.3a-d (add and subtract like denominators, decompose), 5.NF.A.1 (unlike denominators via equivalents).
- **Grades:** 1-5.
- **Lesson types:** unit and non-unit fractions, equivalent fractions and fraction families, compare and order, add and subtract fractions, fractions greater than 1 (with more than one whole row).
- **Estimate:** ~1,100 (catalogue #3); chosen 20 times in the pilots, the most of any planned tool in `best`.
- **Stands in today:** `fractionbar` (single bars), `fractionlines` (aligned number lines).

**Concrete → pictorial → abstract**

- **Real material:** a printed fraction wall, plastic fraction strips (tiles), or paper strips folded in class (`paperfold` is the folding twin).
- **On screen:**
  - A stack of strips, each exactly one whole long, lined up at the left.
  - The top strip says "1 whole" and has the blue whole ring.
  - Each row is cut into equal parts. Each part can show its unit fraction (stacked), a word ("quarter"), or nothing.
  - One color per row, in the soft tones of a real set.
- **Link to symbols:**
  - The shaded amount in a row is written beside it as a stacked fraction ("3 quarters").
  - When the ruler line lines up with ends in several rows, those fractions are ringed and written as an equation: 1 half = 2 quarters = 4 eighths, all stacked.
  - When pieces are dragged into the build tray, the sum is written: 3 eighths + 2 eighths = 5 eighths.
- **What a static picture can't show:**
  - Moving the ruler line and seeing *every* row that lines up at once.
  - Lifting a piece out and laying it over another to compare sizes directly.
  - Building a sum that runs past 1 whole, which shows a new whole beginning.

**Teacher moves**

1. Name the whole: "This strip is 1 whole. How many quarters make 1 whole? (4.) 4 quarters is 1 whole." Tap the row. The ring shows and "4 quarters = 1" appears.
2. Unit fractions: "Which is bigger, 1 third or 1 quarter?" Drag one piece of each onto the tray. "More parts means smaller parts."
3. Equivalent fractions: "Shade 3 quarters." Drag the ruler line to its end. "Which other rows end here? 6 eighths. 3 quarters is the same as 6 eighths."
4. Compare non-unit fractions: "5 eighths or 5 sevenths?" Shade both rows. "Same number of parts. Which parts are bigger? Sevenths. So 5 sevenths is more."
5. Adding: "3 eighths and 2 eighths." Drag the pieces together. "How many eighths? 5 eighths. The pieces are still eighths: the bottom number stays 8."

**Student interaction (touch)**

- **Shade** a part with a tap (tap again to clear). An optional second color makes "part and part" visible.
- **Ruler line:** a big vertical handle at the top of the wall that students drag sideways. It snaps to part ends when it is close (within 12 px), and the rows that line up are ringed.
- **Pieces:** a part can be dragged off the wall into the build tray below. It snaps end to end from the left, and a copy stays on the wall.
- **Error-proofing:**
  - Parts in a row are always exactly equal: there is no free cutting here (that is `partition`).
  - Pieces in the tray always start at 0 and snap end to end, with no gaps or overlaps.
  - The tray has a 1-whole marker. Pieces that run past it start a second whole, with its own ring.
- **Feedback:**
  - Shading updates the fraction beside the row.
  - When two shaded rows end at the same place, an "equal" ring appears with the word "equal".
  - In compare mode, the bigger amount gets "more" written beside it, with no color judgment.

**Setup values**

| Key | Meaning |
|---|---|
| `dens` | Which rows, e.g. `[1, 2, 4, 8]`. Any denominator from 1 to 12 is standard; up to 100 with labels hidden when the parts get thin. The pilots already use `[1, 20, 40]`. |
| `shade` | Parts shaded per row, e.g. `{"4": 3, "8": 6}`. |
| `line` | A fraction where the ruler line starts, e.g. `"3/4"`. |
| `pieces` | Pieces placed in the tray at the start, e.g. `["3/8", "2/8"]`. |
| `labels` | `"fraction"` (default), `"word"` or `"none"`. |
| `wholes` | 1 (default) or 2 to 3 for fractions greater than 1. |
| `compare` | Two fractions, e.g. `["5/8", "5/7"]`: shades them in their rows and lines the rows up. |
| `ask` | A row whose shaded fraction is a "?". |
| `answer` | The answer. |

Real problems:

- `G3_Equivalent_fraction_families` `wedo[1]`: "Use the fraction wall. Read straight down." Answer: 2 thirds = 4 sixths = 8 twelfths.
  Setup: `{"k": "fractionstrips", "dens": [1, 3, 6, 12], "shade": {"3": 2}, "line": "2/3"}`
- `G3_Compare_and_order_non_unit_fractions` `ido[1]`: "Compare 5 eighths and 5 sevenths. Write < or >." Answer: 5 eighths < 5 sevenths.
  Setup: `{"k": "fractionstrips", "dens": [1, 7, 8], "compare": ["5/8", "5/7"]}`
- `G4_Add_fractions_within_1` `ido[1]`: "Find 3 quarters + 1 twelfth." Answer: 9 twelfths + 1 twelfth = 10 twelfths.
  Setup: `{"k": "fractionstrips", "dens": [1, 4, 12], "shade": {"4": 3}, "line": "3/4", "pieces": ["9/12", "1/12"]}`
- Used in a pilot def: `{"k": "fractionstrips", "dens": [1, 4, 8], "shade": {"8": 6, "4": 3}}`.

**Modes and states**

| Mode | What happens |
|---|---|
| Start | The rows from `dens`, shading and line as given. |
| Explore | Free shading, line and pieces. |
| Compare | Two fractions shaded, with a dashed line at each end. |
| Build (add/subtract) | Pieces in the tray, with a running total. Subtraction removes pieces from the end and leaves an outline of what was taken. |
| Hide part | Hide labels ("What is each part called?") or hide one row's shaded fraction. |
| Show answer | Shows every "?", runs the ruler line to the answer point, and writes the equation (equal fractions, comparison or sum). |

**UX notes**

- The wall is wide and short. Docked narrow, its rows keep full width and the labels shrink to the row number only ("eighths" on tap), never smaller than 22 px.
- Each row is at least 56 px tall so a part is easy to tap. Twelfths at a 600 px strip width are 50 px wide: fine.
- Above 12 parts, part outlines stay but labels hide, and tapping a part shows its label.

**Pitfalls and misconceptions it should expose**

- **Bigger denominator = bigger piece** ("1 eighth is more than 1 quarter because 8 > 4"): the pieces side by side show the opposite.
- Comparing only numerators across different denominators (5 eighths vs 5 sevenths).
- Adding denominators (3 eighths + 2 eighths = 5 sixteenths): the pieces stay eighths in the tray.
- Unequal parts still called "quarters": the wall only ever makes equal parts. `partition` handles non-examples.
- "A fraction is always less than 1": with `wholes: 2`, 5 quarters runs past the ring.

**Relation to built tools**

- **Replaces** `fractionbar` for most uses: one row is a fraction bar. Keep `fractionbar` as an alias that opens `fractionstrips` with `dens: [den]` and the bars as wholes.
- **Keeps** `fractionlines` (number lines) and `mixedfrac` (squares and circles) as different representations. They should share `fractionstrips`' shading, stacked label and equal-ring components.
- `paperfold`, `partition`, `barbuilder`, `zoomline`, `doublenumberline` and `countingstick` reuse this tool's row, snap-line and ring parts.

**Acceptance tests (extra)**

- `dens [1, 3, 6, 12]` gives 4 rows of equal total width (±1 px), with 1, 3, 6 and 12 parts of equal width within each row.
- `shade {"3": 2}` with `line "2/3"`: the rows 3, 6 and 12 are ringed, and the equation reads 2 thirds = 4 sixths = 8 twelfths in `.sfrac` elements, with no slash text.
- Dragging the line snaps only to part ends. At a point where only one row has an end, no ring appears.
- Tray: dragging 3 eighths then 2 eighths gives a contiguous run starting at 0, and the readout is 5 eighths. Adding 4 more eighths starts a second whole with its own ring.
- The whole ring is present on the "1 whole" row and around any complete whole in the tray.

---

### 3.3 `countmat`: Counting mat (one-to-one and how many) · rank 3 · MODEL TOOL C

**In one look.** A mat of pictures (apples, ducks, cubes) for the youngest children. Each tap counts one object: it lights up, its number appears above it and is said aloud, and it cannot be counted again. The last number grows big: "How many? 7." Children see that the last number they say tells how many, and that moving the objects around does not change it.

**What it is for**

- **CCSS:** K.CC.B.4a (one number per object), K.CC.B.4b (the last number tells how many), K.CC.B.4c (each next number is one more), K.CC.B.5 (count up to 20 in a line, array or circle, up to 10 scattered; count out a number). PK readiness.
- **Grades:** PK-K.
- **Lesson types:** count objects, count out a number ("give me 5"), count in different arrangements, 1 more and 1 less, counting before comparing.
- **Estimate:** ~400 (catalogue #15). Promoted to model tool because PK and K need a strong touch-and-count tool and every early-years tool reuses it.
- **Stands in today:** `objects` (picture counters), `counters`, `numbertrack`.

**Concrete → pictorial → abstract**

- **Real material:** real objects or counters on a mat, touched and moved one by one while counting aloud; a "counted" tray.
- **On screen:**
  - Large friendly pictures in a line, a ring, a 2-row array or scattered.
  - Counted objects keep a soft glow and a small number above them.
  - A "done" side (a tray at the right) can hold counted objects.
- **Link to symbols:**
  - Each tap shows the numeral above the object and says the number word (speech on or off).
  - After the last object, the last numeral moves down into a big "How many? 7" box with 7 dots in a ten frame beside it, so the count, the numeral and the amount all line up.
  - A number track along the bottom can light up in step (optional).
- **What a static picture can't show:**
  - The one-to-one *process*: every object gets exactly one number, none are skipped and none are counted twice. Children usually lose track in scattered pictures.
  - Rearranging the same objects and counting again (the count is the same: conservation).

**Teacher moves**

1. Model: "Watch me. I touch each one and say a number." Tap slowly: "1, 2, 3, 4, 5, 6." "The last number is 6. There are 6 apples."
2. Student counts: "Noor, count the ducks. Touch each one." The mat will not count a duck twice. "Did you miss any? Look, this one is not lit."
3. Count again in a new order: tap Mix. "I moved them. Are there more now? Let's count." (Still 7.)
4. Count out: "Give me 5." The student drags 5 objects from the pile to the plate, and the tool counts each one as it lands. "Stop at 5."
5. Hide and say: cover the mat with Hide. "How many were there?" Students say 7, then tap to check.

**Student interaction (touch)**

- **Tap** an object to count it. **Drag** it to the done side (scatter mode) or onto a plate (count-out mode).
- **Error-proofing:**
  - A counted object cannot be counted again: a second tap does a small wiggle and says the number it already has.
  - In scatter mode, uncounted objects pulse once at the end if any are left ("1 more to count").
  - Count-out mode stops accepting objects at the target and offers "Is that 5? Count to check."
- **Feedback:**
  - Number word spoken in English (optionally Arabic: ask Tim) in a calm voice.
  - Numeral above the object.
  - The big "How many?" box at the end.
  - No sounds for errors.
- **Undo** takes back the last count.

**Setup values**

| Key | Meaning |
|---|---|
| `n` | How many objects. |
| `kind` | Picture: `"apple"`, `"duck"`, `"cube"`, `"counter"`, any picture-counter kind from `objects`. |
| `layout` | `"line"`, `"ring"`, `"array"` or `"scatter"`. |
| `speak` | `true`/`false`. |
| `done_side` | `true`/`false`. |
| `target` | Count-out mode: "give me 5". |
| `pile` | How many are in the pile (count-out). |
| `track` | `true`: number track under the mat. |
| `start_from` | Counts on from this number, for K count-on readiness. |
| `ask` | `"how many"` (default) or `"which number"`. |
| `answer` | The answer. |

Real problems:

- `K_Count_objects` `ido[0]`: "Count the cubes. Touch each one. The last number I said was ___. There are ___ in total." Answer: 6; 6.
  Setup: `{"k": "countmat", "n": 6, "kind": "cube", "layout": "line", "speak": true}`
- `K_Count_objects` `ido[1]`: "Count the apples from the left. Then count from the right." Answer: 4 (the same both ways).
  Setup: `{"k": "countmat", "n": 4, "kind": "apple", "layout": "line"}` (the "Count again" button restarts from the other end).
- `PK_1_more` `prereq[0]`: "How many strawberries? Touch and count." Answer: 4.
  Setup: `{"k": "countmat", "n": 4, "kind": "strawberry", "layout": "scatter", "done_side": true}`

**Modes and states**

| Mode | What happens |
|---|---|
| Start | Objects uncounted. |
| Counting | Taps in progress. |
| Counted | Big "How many?" box. |
| Mix | Rearranges and clears the counts. |
| Count again | From the other end or a new order. |
| Count out | A pile and a plate, up to `target`. |
| Hide part | Cover all ("How many were there?") or cover some ("I hid some. There were 7. Now I see 4."): readiness for `partmat`. |
| Show answer | Counts every object in order with speech, then shows the big total. |

**UX notes**

- Objects are at least 80 px, because PK fingers are imprecise, with at least 16 px between them.
- Up to 20 objects fit in a half-width dock.
- Speech uses the browser's speech synthesis, with no network calls. It can be muted from the tool bar and is off by default when a lesson is in "quiet" settings. Words are short ("seven").
- The big total is at least 96 px.

**Pitfalls and misconceptions it should expose**

- Counting an object twice or skipping one in scattered sets: prevented and shown.
- Saying the count words without touching ("rote counting"): one tap, one word.
- Not knowing the last word is the amount (re-counting to answer "how many"): the big box ties the last word to "how many".
- "Spread out means more" (conservation): Mix, then count again.
- Starting the count at 0, or counting the first object as "2": the first tap is always "1". The Tiny-style True/False problems use this.

**Relation to built tools**

- **Reuses** the picture set and drag code of `objects`. `objects` stays as the free-play picture tool.
- `partmat`, `storymat`, `matchline`, `flashdots`, `numeralwrite`, `equationbalance` (cube mode), `fractionofset` (sharing) and `perimeter` (tap-to-count units) all reuse countmat's "count once" engine, speech and big-total box.

**Acceptance tests (extra)**

- `n: 6` shows 6 objects. Tapping each once shows 1 to 6 above them and the total box reads 6.
- Tapping a counted object again does not change the count.
- `layout: "scatter"`: no two objects' hit areas overlap. Each object is at least 80 px.
- Mix clears the counts and changes positions but not `n`.
- Count-out with `target: 5` accepts exactly 5 drops, and the 6th object returns to the pile.
- With `speak: true`, speechSynthesis.speak is called with "one", "two" and so on (stub in the test). With it muted, no calls.

---

### 3.4 `areamodel`: Area model (grid method) · rank 4 · follows B (F for fraction mode)

**In one look.** A rectangle whose sides are the two numbers being multiplied, for example 34 by 23. Each side is split into tens and ones, so the rectangle breaks into four smaller boxes: 30 × 20, 30 × 3, 4 × 20 and 4 × 3. Students find each box and add them up. For small numbers the rectangle is a real array of squares, so they see that multiplying *is* finding the area. The same picture also works for division and for fractions times fractions.

**What it is for**

- **CCSS:** 3.OA.B.5 (distributive property), 3.MD.C.7c-d (area and the distributive property), 4.NBT.B.5 (multiply up to 4 digits by 1 digit, 2 digits by 2 digits), 4.NBT.B.6 (divide, with area models), 5.NBT.B.6, 5.NF.B.4b (fractional side lengths).
- **Grades:** 3-5.
- **Lesson types:** times tables by splitting (7 × 12 = 7 × 10 + 7 × 2), multiplying 2-digit by 1-digit and 2-digit by 2-digit, partial quotients, area of rectangles with fractional sides, multiplying fractions.
- **Estimate:** ~1,100 (catalogue #2); chosen 16 times in the pilots (15 as first choice).
- **Stands in today:** `array` (with `split`), `grid`, `areatiles`, `column`.

**Concrete → pictorial → abstract**

- **Real material:** square tiles or base-ten pieces laid out as a rectangle (flats, rods, cubes); grid paper; folded paper for fractions.
- **On screen:**
  - **Units mode** (small numbers, up to about 15 × 15): a real array of unit squares, with the split lines drawn through it.
  - **Sketch mode** (bigger numbers): a proportional rectangle, roughly to scale, split into regions with base-ten shading (a 30 × 20 region looks like 6 flats).
  - Side labels sit on the outside edges: 30 and 4 across, 20 and 3 down.
- **Link to symbols:**
  - Each region shows its multiplication (30 × 20) and, on tap, its partial product (600).
  - "Add the parts" lists 600 + 90 + 80 + 12 = 782 under the rectangle.
  - Optionally, the column method opens beside it with the same partial products, so the class sees the same four numbers in both.
- **What a static picture can't show:**
  - Dragging the split line moves the parts while the total area stays the same. 7 × 6 = 5 × 6 + 2 × 6 = 4 × 6 + 3 × 6: the distributive property made visible.
  - Growing from unit squares to a sketch shows that the sketch still means squares.

**Teacher moves**

1. Start with squares: "7 rows of 12. Let's split 12 into 10 and 2." Drag the split line to 10. "7 × 10 is 70. 7 × 2 is 14. 70 and 14 is 84."
2. Name the sides: "This side is 34. Split it into 30 and 4. This side is 23: 20 and 3." Tap each edge.
3. Find one part: "This box is 30 by 20. 3 tens times 2 tens is 6 hundreds: 600." Tap to show.
4. Add the parts: "600, 90, 80, 12. Add them." Tap "Add the parts" and compare with the column method.
5. Fraction mode: "A square, 1 by 1. Shade 1 half one way and 1 third the other way. The overlap is 1 sixth of the square."

**Student interaction (touch)**

- Drag a split line along a side. It snaps to whole numbers in units mode and to place-value splits in sketch mode.
- Tap a region to show its product. In "students write" mode, tapping a region opens a large number pad, and the answer box goes calm green when it is right, or shows "Check 30 × 3" when it is not.
- **Error-proofing:**
  - Side labels must add up to the side. If a split is typed by hand, the tool refuses 30 + 5 on a side of 34 ("30 + 5 is 35, not 34").
  - Regions keep proportion in sketch mode, so a 4 × 3 region is never drawn bigger than 30 × 20.
- **Feedback:**
  - Each region's product appears inside it.
  - The running total updates.
  - A region left blank stays outlined dashed.

**Setup values**

| Key | Meaning |
|---|---|
| `a`, `b` | The factors (any may be `"?"`). |
| `split` | `"place"` (default) or explicit, e.g. `[[30, 4], [20, 3]]` or `[[7], [10, 2]]`. |
| `mode` | `"multiply"`, `"divide"` or `"fraction"`. |
| `area` | Divide mode. |
| `units` | `true`: unit squares; default true when a × b ≤ 225. |
| `showParts` | `true`/`false`. |
| `write` | `true`: students fill the parts. |
| `column` | `true`: open the column method beside it. |
| `answer` | The answer. |

Real problems:

- `G4_Multiply_2digit_by_2digit_area_model` `wedo[1]`: "Find 34 × 23. Complete the area model." Answer: 600 + 90 + 80 + 12 = 782.
  Setup: `{"k": "areamodel", "a": 34, "b": 23, "split": "place", "write": true, "answer": 782}`
- `G3_7_times_table_and_division_facts` `wedo[1]`: "Find 7 × 12. Split 12 into 10 + 2." Answer: 70; 14; 84.
  Setup: `{"k": "areamodel", "a": 7, "b": 12, "split": [[7], [10, 2]], "units": true, "answer": 84}`
- `G5_Area_rectangle_fractional_sides` `ido[0]`: "Square: 1 unit by 1 unit. Find the shaded area: 1 half × 1 third = ___ square units." Answer: 1 sixth.
  Setup: `{"k": "areamodel", "mode": "fraction", "a": "1/2", "b": "1/3"}`
- Pilot def already uses: `{"k": "areamodel", "a": 7, "b": 9, "split": [[7], [5, 4]]}`.

**Modes and states**

| Mode | What happens |
|---|---|
| Start | Rectangle with side labels, parts blank (or shown with `showParts`). |
| Split | The split lines can be dragged. |
| Parts | Each product revealed on tap. |
| Total | "Add the parts" is shown. |
| Divide | One side and the area are given. The missing side builds up in chunks: "How many 7s fit in 91? 10 × 7 = 70, 21 left, 3 × 7 = 21, so 13". |
| Fraction | Unit square, one fraction shaded across and the other down, the overlap cross-hatched, and the product written stacked. |
| Hide part | Hide a side label (missing factor) or a region. |
| Show answer | Fills every region, the total, and the equation. |

**UX notes**

- Sketch mode keeps the smallest region at least 64 × 64 px even when it is not strictly to scale. In that case it is marked "not to scale" and the proportions are kept as close as possible.
- Labels sit outside the rectangle so they never cover the shading.

**Pitfalls and misconceptions it should expose**

- 34 × 23 = 30 × 20 + 4 × 3 (missing the two cross parts): four boxes, all four must be filled.
- 30 × 20 = 60: in sketch mode the region looks like 6 flats (6 hundreds).
- Multiplying makes bigger, so a fraction times a fraction should be bigger: in fraction mode the overlap is visibly smaller than both strips.
- Splitting a side into numbers that do not add to it.

**Relation to built tools**

- **Extends** `array`, whose `split` becomes this tool's units mode. Keep `array` for "rows of" and equal-groups meaning, where this tool is for area and the distributive property.
- Uses the `column` panel beside it, like `base10`.
- Fraction mode overlaps with `paperfold` square mode. `paperfold` shows the folding, while `areamodel` shows the rectangle with its side lengths. Share the shading code.
- `areatiles` stays for counting area by tiles.

**Acceptance tests (extra)**

- `{a:34, b:23}` has 4 regions with widths in the ratio 30 : 4 and heights in the ratio 20 : 3 (or the minimum size flag set), labeled 600, 90, 80, 12 after tapping, and the total is 782.
- Dragging the split on a 7 × 12 units array from 10 to 6 changes the parts to 42 and 42, and the total stays 84.
- `mode: "fraction"` with 1 half and 1 third: the overlap is 1 sixth of the square's area (±1%), and the product is written as a stacked fraction.
- A typed split that does not add up to the side is refused with a caption.

---

### 3.5 `barbuilder`: Bar model builder (students draw it) · rank 5 · follows F

**In one look.** A blank space under a word problem where students build the bar model themselves: drag out bars, stretch them, split them into parts, write the numbers in, and put the "?" where the unknown is. The teacher can check it against the right model or build it step by step. This is the bridge from the story's words to the number sentence, which a finished picture skips.

**What it is for**

- **CCSS:** 1.OA.A.1-2, 2.OA.A.1, 3.OA.D.8, 4.OA.A.2-3, 4.MD.A.2, 5.NF.B.6, and fraction-of-amount problems (4.NF.B.4, 5.NF.B.4).
- **Grades:** 1-5.
- **Lesson types:** word problems of every kind (join, separate, part-part-whole, compare "how many more", two-step), multiplicative comparison ("3 times as many"), fraction of an amount, find the whole.
- **Estimate:** ~800 (catalogue #4).
- **Stands in today:** `barmodel` (a finished model from setup), `bar`.

**Concrete → pictorial → abstract**

- **Real material:** cube trains or Cuisenaire-style rods laid side by side to act out the story, then paper strips.
- **On screen:**
  - The story sentence across the top, split into short lines.
  - A workspace below with a bar tray: whole bar, part bar, equal-part bar, brace and "?".
  - Bars are thick (at least 64 px), with big number boxes inside.
- **Link to symbols:**
  - Once the model is complete, "Write the equation" offers the number sentence built from it (45 − 28 = ?), with the bars lighting up as each number is read.
  - Tapping a number in the story highlights where it goes in the model, and the other way round.
- **What a static picture can't show:** *building* the model is the thinking. Students decide which bar is longer, whether the parts are joined or compared, and where the unknown sits. Check and Show model let a wrong model be compared with the right one without wiping it.

**Teacher moves**

1. Read and find the things: "Who is in the story? Amir and Noor. Who has more? Amir." Tap the names in the story to make two labeled bars.
2. Size the bars: "Amir has 45. Noor has 28. Which bar is longer?" A student stretches the bars.
3. Find the unknown: "What do we want to know? How many more." Drag the "?" brace onto the gap.
4. Write the equation: "The bar shows 45 take away 28." Tap Write the equation.
5. Compare models: Tiny's wrong model (`"tiny"` setup) next to the class's model: "What is different?"

**Student interaction (touch)**

- Drag a bar from the tray and stretch it by its end handle. It snaps to a scale grid when `scale` is set (one tick = 1, 5, 10...) or moves freely.
- Tap "Split" on a bar and choose 2 to 10 equal parts. Tap a part or bar to type its number on a large pad. Drag a brace to cover a bar or a gap, and drag the "?" into any box.
- **Error-proofing:**
  - Bars align at the left automatically (compare models line up).
  - Equal parts are always equal.
  - A number larger than the whole in a part shows "This part is bigger than the whole?" (a question, not a block).
- **Feedback:** "Check" compares the model with `target`.
  - It ticks what matches (bars, labels, the unknown's place) and asks one question about the first difference ("Is the ? on the whole or a part?").
  - It is never right/wrong red and green.

**Setup values**

| Key | Meaning |
|---|---|
| `story` | The problem text. |
| `target` | A `barmodel` setup to check against. |
| `start` | `"blank"`, `"bars"` (bars placed, no numbers) or `"partial"`. |
| `parts` | Allowed bar kinds. |
| `scale` | Tick value, or false. |
| `allowSplit` | Allow splitting bars. |
| `tiny` | A wrong model to show beside. |
| `equation` | The number sentence to build. |
| `answer` | The answer. |

Real problems:

- `G3_Solve_addition_and_subtraction_word_problems_within_1000_using_bar_models` `youdo[5]`: "Ali has 386 marbles. Khalid has 147 more than Ali. Find how many Khalid has." Answer: 533 marbles.
  Setup: `{"k": "barbuilder", "story": "Ali has 386 marbles. Khalid has 147 more than Ali. Find how many Khalid has.", "target": {"mode": "compare", "bars": [{"label": "Ali", "value": 386}, {"label": "Khalid", "value": "?"}], "diff": 147}, "answer": 533}`
- `G1_Add_two_2digit_not_across_10` `wedo[3]`: "Mariam has 12 marbles. Khalid has 13 more than Mariam. How many does Khalid have? How many altogether?" Answer: 25; 37.
  Setup: `{"k": "barbuilder", "story": "...", "start": "bars", "target": {"mode": "compare", "bars": [{"label": "Mariam", "value": 12}, {"label": "Khalid", "value": 25}], "diff": 13}, "answer": "25, 37"}`
- `G4_Find_the_whole` `wedo[0]`: "1 third of a number is 8. Complete the bar model. Find the whole." Answer: 24.
  Setup: `{"k": "barbuilder", "start": "bars", "target": {"mode": "equal", "groups": 3, "each": 8, "total": "?"}, "answer": 24}`

**Modes and states**

| Mode | What happens |
|---|---|
| Blank | Students build from scratch. |
| Bars | Bars placed for younger students. |
| Check | Compares the model with `target`. |
| Show model | Builds the `target` model step by step beside the students' model, using Next. |
| Equation | Writes the number sentence from the model. |
| Hide part | Hide one bar's number. |
| Show answer | Builds the full model, fills the "?" and writes the equation with its answer. |

**UX notes**

- The workspace grows with the bars. Docked, the story collapses to one line with a ▾ to expand.
- Typing uses a big on-screen number pad, never the OS keyboard.

**Pitfalls and misconceptions it should expose**

- Keyword traps ("more" means add): in "Ali has 386, Khalid has 147 more, how many does Ali have?" the bar shows who is longer.
- Putting the unknown on the wrong bar or on the whole.
- Bars not to relative size, which hides the structure.
- Two-step problems done as one step.

**Relation to built tools**

- **Builds on** `barmodel`: the same drawing, and the same setup as `target`, so `barmodel` setups in defs become checkable. `barmodel` stays as the "finished model" view.
- Shares its bar, split, brace and "?" components with `fractionofset` and `doublenumberline`.

**Acceptance tests (extra)**

- Blank start: drag 2 bars, set 386 and "?", add a brace of 147 on the gap, then Check gives a full match for the `G3...youdo[5]` target.
- Moving the "?" to Ali's bar makes Check report exactly one difference, the unknown's position.
- Split into 3 gives three parts of equal width (±1 px).
- Show model works without deleting the student model (both visible, or a toggle).

---

### 3.6 `paperfold`: Paper folding (strips and squares) · rank 6 · follows F

**In one look.** The paper-strip activity on the board. A strip of paper folds in half, then in half again, then opens to show 4 equal parts with crease lines. Students shade parts and lay the strip on a number line so the creases become the tick marks. A square folds one way and then the other, to show a fraction of a fraction. It is the same thing the class just did with real paper, slowed down and kept on the board.

**What it is for**

- **CCSS:** 1.G.A.3, 2.G.A.3, 3.NF.A.1 (unit fractions as one part), 3.NF.A.2 (fractions on a number line from folded strips), 3.NF.A.3, 4.NF.A.1, 5.NF.B.4 (fraction × fraction by folding).
- **Grades:** 1-5.
- **Lesson types:** halves, quarters and eighths by repeated halving; thirds and sixths; fractions on a number line; equivalent fractions by folding again; multiplying fractions.
- **Estimate:** ~700 (catalogue #5); chosen 35 times in the pilots, all as the support card's **concrete** tool. That is exactly its job: the virtual twin of paper.
- **Stands in today:** `fractionbar`, `numberline` with `den`, `grid`.

**Concrete → pictorial → abstract**

- **Real material:** paper strips and paper squares, folded and creased by the students.
- **On screen:**
  - A paper-white strip or square with a light shadow.
  - Folding animates: the right half lifts and lies on the left.
  - Unfolding leaves crease lines (dashed).
  - Parts are shaded in pencil-like colors.
- **Link to symbols:**
  - The parts are counted ("4 equal parts") and each part is labeled with its stacked unit fraction.
  - In line mode, the strip slides down onto a 0 to 1 number line, and the creases become ticks labeled 0, 1 quarter, 2 quarters, 3 quarters, 1.
  - In square mode, the overlap count ("8 of the 15 small parts") becomes the stacked product.
- **What a static picture can't show:**
  - Folding *again* makes twice as many parts, each half the size (1 quarter becomes 2 eighths). That is equivalence by action.
  - The fold count (n − 1 creases) against the part count (n).
  - In square mode, the second fold cutting across the first shading.

**Teacher moves**

1. "Fold the strip in half." Tap Fold. "Open it. How many equal parts? (2.) Each part is 1 half."
2. "Fold it in half, and in half again." Fold twice. "Open. How many parts now? (4.) Each part is 1 quarter."
3. "Shade 3 parts. We shaded 3 quarters." Tap On the line: "The creases are the marks. 3 quarters is here."
4. "Fold the quarters in half. How many parts? (8.) Our 3 quarters is now 6 eighths. The same amount of paper."
5. Square: "Fold in thirds this way and shade 2. Now fold in fifths the other way and shade 4. The double-shaded part is 8 fifteenths."

**Student interaction (touch)**

- Tap **Fold in half**, **Fold in 3**, or "Fold into n", or drag the strip's right edge over to the left edge (a big handle). Tap **Open**.
- Tap parts to shade (two colors) and tap **On the line**.
- **Error-proofing:** folds are always equal (the tool folds exactly). Each fold step can be undone.
- **Feedback:**
  - After opening, "4 equal parts" with each part outlined briefly.
  - The shaded fraction updates.
  - "Count the creases: 3. Count the parts: 4."

**Setup values**

| Key | Meaning |
|---|---|
| `shape` | `"strip"` or `"square"`. |
| `parts` | n, or `folds` as a list, e.g. `["half", "half"]` to animate repeated halving. |
| `shade` | Number of parts shaded. |
| `line` | `true`: lay the strip on a 0 to 1 number line. |
| `cols`, `rows`, `shadeCols`, `shadeRows` | Square mode. |
| `refold` | `true`: offer "fold again" for equivalents. |
| `answer` | The answer. |

Real problems:

- `G3_Fractions_on_a_number_line` `ido[0]`: "How many equal intervals from 0 to 1? What is each interval?" Answer: 4 equal intervals, each 1 quarter.
  Setup: `{"k": "paperfold", "shape": "strip", "folds": ["half", "half"], "line": true}` (pilot def form: `{"k": "paperfold", "shape": "strip", "parts": d, "line": True}`)
- `G2_Equivalent_fractions_as_bar_models` `ido[1]`: "How many eighths are equivalent to 1 half?" Answer: 1 half = 4 eighths.
  Setup: `{"k": "paperfold", "shape": "strip", "folds": ["half"], "shade": 1, "refold": true}`
- `G5_Area_rectangle_fractional_sides` `prereq[2]`: "3 quarters × 2 fifths = ___". Answer: 6 twentieths.
  Setup: `{"k": "paperfold", "shape": "square", "cols": 4, "shadeCols": 3, "rows": 5, "shadeRows": 2}`

**Modes and states**

| Mode | What happens |
|---|---|
| Flat | The strip or square before folding. |
| Folded (k folds) | Shows the folded paper. |
| Open | Creases visible. |
| Shaded | Parts shaded. |
| On the line | The strip on the number line. |
| Fold again | Equivalent fractions. |
| Square: first fold and shade, second fold and shade, overlap | The two folds and the overlap. |
| Hide part | Hide labels ("Name each part"). |
| Show answer | Plays the folds, shading and the line or overlap, and writes the fraction or product. |

**UX notes**

- The fold animation is at most 700 ms per fold. Students can replay it.
- The strip is at least 640 px wide when floating. Docked, the strip shrinks but its parts stay at least 48 px.

**Pitfalls and misconceptions it should expose**

- Counting creases as the denominator (3 creases, "3 parts").
- Thinking folding again changes the amount.
- Unequal folds by hand: the twin shows what equal means. `partition` shows the non-examples.
- "Multiplying fractions makes bigger": the overlap is smaller than either shading.

**Relation to built tools**

- **New.** Shares the strip and part model with `fractionstrips` (same rendering) and the number line with `numberline`.
- Square mode shares shading with `areamodel` fraction mode. The difference is that `paperfold` shows the folding action.

**Acceptance tests (extra)**

- `folds ["half", "half"]` then Open gives 4 equal parts and 3 crease lines.
- With `line: true`, the crease x positions equal the number line's quarter ticks (±1 px).
- `refold` turns 1 shaded half into 4 shaded eighths, and the shaded area is unchanged.
- Square 4 × 5 with 3 and 2 shaded gives an overlap of 6 cells out of 20, written stacked.

---

### 3.7 `doublenumberline`: Double number line · rank 7 · follows F

**In one look.** Two number lines, one above the other, lined up so that matching values sit at the same place: meters on top and centimeters underneath (1 m with 100 cm, 2 m with 200 cm), or wholes on top and quarters underneath. Dashed lines join the matching points. It shows "for every 1 on top there are 100 underneath" as a picture, before it becomes "× 100".

**What it is for**

- **CCSS:** 3.MD.A.1, 3.MD.A.2, 3.NF.A.3 (equivalents, wholes as fractions), 4.MD.A.1-2 (convert units), 4.NF.B.4, 5.MD.A.1, 5.NF.B.3-5, 5.OA.B.3 (two related patterns).
- **Grades:** 2-5.
- **Lesson types:** equivalent lengths, masses and volumes (cm and mm, m and cm, km and m, kg and g); improper fractions and mixed numbers; fraction of an amount; scaling; time (hours and minutes).
- **Estimate:** ~650 (catalogue #6).
- **Stands in today:** `numberline`, `fractionlines`, `convert`.

**Concrete → pictorial → abstract**

- **Real material:** a meter stick with a cm tape stuck beside it; a ruler with cm on one edge and mm on the other; two paper strips folded the same way.
- **On screen:**
  - Two parallel horizontal lines with their unit labels at the left ("m", "cm").
  - Matching ticks are joined by dashed links.
  - Values can be "?".
- **Link to symbols:**
  - Each linked pair can be written as an equation (4 cm = 40 mm).
  - A jump drawn on both lines (× 3 on top, × 3 below) shows the rule, and "Show the rule" writes "× 100" between the lines.
- **What a static picture can't show:**
  - Adding a pair anywhere and watching the link land where it should.
  - Drawing the same jump on both lines at once.
  - Fixing Tim's 24 Nov flag: two separate aligned lines, so the words "double number line" match the picture.

**Teacher moves**

1. "The top line is meters. The bottom line is centimeters. 1 meter is 100 centimeters." Tap the link at 1.
2. "So 2 meters is...?" A student taps 2 on the top line, and the matching "?" appears below. "200."
3. "What about 700 centimeters?" A student taps the bottom line at 700: "7 meters."
4. "Each jump on top is 1 meter. Each jump below is 100 centimeters. The jumps match." Tap Show the rule.
5. Fractions: "The top line has wholes and mixed numbers. The bottom line has quarters. 1 and 1 quarter is 5 quarters."

**Student interaction (touch)**

- Tap a tick on either line to add a linked pair, and the partner value appears as a "?" box to tap. Drag a jump handle on one line, and the matching jump draws on the other.
- **Error-proofing:**
  - The lines are always proportional. Pairs can only be placed at values that exist on both lines (snap to the step).
  - Labels are always given with units.
- **Feedback:** the partner value reveals on tap, and a wrong typed value (in write mode) gives "Look at the link: 2 m is above 200."

**Setup values**

| Key | Meaning |
|---|---|
| `top`, `bottom` | `{from, to, step, label, den}` for each line. |
| `pairs` | e.g. `[[1, 100], ["?", 350]]`. |
| `jumps` | Jumps to draw on both lines. |
| `rule` | e.g. `"× 100"`. |
| `write` | `true`: students write the values. |
| `answers` | The answers. |

Decimal values (for example 2.5 m) only appear in G4 and up.

Real problems:

- `G2_Equivalent_lengths_m_and_cm` `ido[1]`: "Use the double number line. Find 700 cm in m." Answer: 7 m.
  Setup: `{"k": "doublenumberline", "top": {"from": 0, "to": 8, "step": 1, "label": "m"}, "bottom": {"from": 0, "to": 800, "step": 100, "label": "cm"}, "pairs": [[1, 100], ["?", 700]], "answers": [7]}`
- `G3_Equivalent_fractions_on_a_number_line` `ido[1]`: "Use the double number line. 1 and 2 quarters = 1 and ___ eighths. 2 and 3 quarters = 2 and ___ eighths." Answer: 4 eighths, 6 eighths.
  Setup: `{"k": "doublenumberline", "top": {"from": 0, "to": 3, "den": 4, "label": "quarters"}, "bottom": {"from": 0, "to": 3, "den": 8, "label": "eighths"}, "pairs": [["1 2/4", "?"], ["2 3/4", "?"]], "answers": ["1 4/8", "2 6/8"]}`
- `G3_Equivalent_lengths_kilometres_and_metres` `ido[0]`: "Complete the double number line. 2 km = ___ m, 3 km = ___ m." Answer: 2,000 m; 3,000 m.

**Modes and states**

| Mode | What happens |
|---|---|
| Start | The lines and given pairs; unknowns as "?". |
| Explore | Tap to add pairs. |
| Jumps | Jumps drawn on both lines at once. |
| Rule | "Show the rule" writes it between the lines. |
| Hide part | Hide all of the bottom labels. |
| Show answer | Opens every "?" and writes each pair as an equation. |

**UX notes**

- The lines are at least 120 px apart so the links are clear. Labels sit above the top line and below the bottom line, never between them.
- Long lines (0 to 1,000) show only the labeled ticks, plus faint minor ticks.

**Pitfalls and misconceptions it should expose**

- "Bigger unit means bigger number" (700 m > 7 km).
- Dividing when multiplying is needed, or the other way round: the picture shows which line has more.
- Mixed number to improper fraction as "1 and 2 quarters is 3 quarters".
- Words that don't match the picture (one line with two rows of labels): this tool fixes that.

**Relation to built tools**

- **New.** It reuses the `numberline` renderer for each line and the `fractionlines` equal-point ring.
- **Partly replaces** `convert` (the conversion table) for teaching. `convert` stays for quick reference.
- `ratiotable` is its table twin, and `timeline` its time twin.

**Acceptance tests (extra)**

- Top 0 to 8 m and bottom 0 to 800 cm: the x of 1 m equals the x of 100 cm (±1 px), and so on for each step.
- Tapping 700 on the bottom line shows a link and the top "?". Tapping the "?" shows 7.
- In a G2 or G3 lesson, a decimal pair (2.5) is refused or hidden. In G4 it is drawn.
- Mixed-number labels render as a whole number plus a stacked fraction.

---

### 3.8 `partmat`: Part-whole mat with counters · rank 8 · follows C

**In one look.** The class's paper part-whole mat on the board: a big circle for the whole joined to two smaller circles for the parts. The counters (or pictures) start in the whole. Children drag some into one part and the rest into the other: "6 is the whole, 5 is a part, 1 is a part." Then "Slide back" puts them all back in the whole, to show the whole has not changed. It sits between real counters and the drawn part-whole model.

**What it is for**

- **CCSS:** K.OA.A.1-5 (put together and take apart, decompose numbers to 10, make 10), 1.OA.B.3-4 (commutative property, subtraction as an unknown addend), 1.OA.C.6, 2.OA.B.2. Also 1.NBT and 2.NBT partitioning (46 = 30 + 16) with tens pieces.
- **Grades:** PK-2.
- **Lesson types:** number bonds, part-whole model, add together, find a part, fact families, bonds to 10 and 20, flexible partitioning.
- **Estimate:** ~500 (catalogue #10); chosen 12 times as a concrete tool in the pilots.
- **Stands in today:** `partwhole` (a drawn model), `counters`, `tenframe`.

**Concrete → pictorial → abstract**

- **Real material:** a laminated part-whole mat with counters, cubes or small toys.
- **On screen:**
  - Three circles joined by lines (the whole on top by default, as on the class mat).
  - Counters or pictures arranged in fives inside the whole.
  - A number box beside each circle.
- **Link to symbols:**
  - Number boxes update as counters move.
  - The sentence frame under the mat reads "___ is a part. ___ is a part. The whole is ___."
  - "Write the facts" shows 5 + 1 = 6, 1 + 5 = 6, 6 − 1 = 5, 6 − 5 = 1, each lighting up its circles.
- **What a static picture can't show:**
  - The *same* counters moving out and back: the whole is conserved, and the parts can change (5 and 1, then 4 and 2) while the whole stays 6.
  - A hidden part under a cup, for the missing-part problem.

**Teacher moves**

1. "Here are 6 counters. This is the whole." Tap the whole's number box: 6.
2. "Move 5 into this part. How many are left? Move them here." "5 is a part. 1 is a part. The whole is 6."
3. "Slide back. Is it still 6?" (Yes.) "Now make a different pair." (4 and 2.)
4. Missing part: "The whole is 10. I hide one part under the cup. I can see 7. How many are hiding?" Lift the cup to check.
5. "Write the facts. 5 and 1 make 6. 6 take away 1 is 5."

**Student interaction (touch)**

- Drag counters between circles (one at a time, or a "move 5" button for speed with bigger numbers). Tap "Slide back". Tap the cup to lift it.
- **Error-proofing:**
  - Counters can only land in a circle. They never get lost on the mat.
  - The whole's count is fixed in "parts" mode: you cannot add counters, only move them.
- **Feedback:**
  - The numbers update live.
  - The sentence frame fills in.
  - The count is spoken with `countmat` speech, optional.

**Setup values**

| Key | Meaning |
|---|---|
| `whole` | The whole. |
| `parts` | e.g. `[a, b]`. |
| `kind` | `"counter"`, a picture kind, or `"ten"` (tens rods for G1 and G2 partitioning). |
| `start` | `"whole"` or `"parts"`. |
| `side` | `"top"`, `"left"`, `"right"` or `"bottom"`. |
| `hide` | `"part"` (one part under a cup) or `"whole"`. |
| `facts` | `true`: show "Write the facts". |
| `answer` | The answer. |

Real problems:

- `K_Addition_add_together` `wedo[3]`: "Tiny says the whole is 10. Find the whole. 2 + 3 = ___." Answer: 5. Tiny is wrong.
  Setup: `{"k": "partmat", "whole": 5, "parts": [2, 3], "start": "parts"}`
- `PK_Bonds_to_10_2_parts` `ido[0]`: "Count the strawberries. Show 2 parts for 2 children." Answer: 10 strawberries; 6 and 4.
  Setup: `{"k": "partmat", "whole": 10, "parts": [6, 4], "kind": "strawberry", "start": "whole"}`
- `G1_Flexibly_partition_numbers_to_100` `ido[2]`: "Complete the part-whole model. 46 = 30 + ___." Answer: 16.
  Setup: `{"k": "partmat", "whole": 46, "parts": [30, "?"], "kind": "ten", "answer": 16}`
- Pilot def form: `{"k": "partmat", "whole": w, "parts": [a, b], "start": "whole"}`.

**Modes and states**

| Mode | What happens |
|---|---|
| Whole | All counters in the whole. |
| Parts | Counters split into the parts. |
| Slide back | Animated return to the whole. |
| New pair | Try another split of the same whole. |
| Hidden part | One part under a cup. |
| Facts | The number sentences written from the mat. |
| Show answer | Moves the counters to the target parts, lifts the cup and fills the numbers. |

**UX notes**

- Circles are at least 220 px across. Counters are at least 56 px and arranged in fives.
- With `kind: "ten"`, rods and cubes come from `base10`, and the whole can break a rod.

**Pitfalls and misconceptions it should expose**

- Thinking the whole gets bigger when the parts are moved apart.
- Thinking the larger part must be on the left (commutativity: swap the parts).
- Subtraction seen only as "take away", not as "find the missing part".
- Partitioning only as tens and ones (46 = 40 + 6, but also 30 + 16).

**Relation to built tools**

- **Concrete twin of** `partwhole` (the drawn model). Keep `partwhole` for the pictorial and abstract step, and use the same circle layout so moving from one to the other looks natural.
- Uses `countmat`'s counters, speech and count-once engine, and `base10` pieces in tens mode. `factfamily` shares the facts list.

**Acceptance tests (extra)**

- `whole: 6, parts: [5, 1], start: "whole"`: 6 counters in the whole. Dragging 5 to part A and 1 to part B makes the boxes read 5, 1 and 6, and the frame fills.
- Slide back returns all of them, and the whole box is still 6.
- With `hide: "part"`, the cup hides part B's counters and number, and a tap lifts it.
- A counter dropped outside the circles returns to where it came from.

---

### 3.9 `storymat`: Number story mat · rank 9 · follows C

**In one look.** A picture scene, such as a pond, a bus, a tree or a beach, where the teacher acts out a number story. 4 ducks are on the pond, 2 more swim in, and the class counts how many now. Or 5 buns are on a plate, 1 is eaten, and the class counts how many are left. Below the scene, the story turns into pictures, then numbers, then "4 + 2 = 6". Children act out the story before they write it.

**What it is for**

- **CCSS:** K.OA.A.1-2 (add and subtract within 10 by acting out stories), K.CC.B.4c (1 more), 1.OA.A.1 (word problems within 20: add to, take from, put together, compare). PK readiness for 1 more and 1 less.
- **Grades:** PK-1.
- **Lesson types:** 1 more and 1 less, add more, take away, put together (combine 2 groups), compare, first-then-now stories.
- **Estimate:** ~350 (catalogue #16). Moved into the top 10 by `PLAN.md` stage 1b and Tim's PK/K request.
- **Stands in today:** `objects`, `partwhole`, `balance`.

**Concrete → pictorial → abstract**

- **Real material:** toys acted out on a story mat (a felt pond, a toy bus); children acting it out themselves.
- **On screen:**
  - A simple, calm scene with large characters.
  - A three-step strip under it: **First** (picture), **Then** (picture with arrows in or out), **Now** (picture).
  - Each step gets a number box, and finally the number sentence.
- **Link to symbols:**
  - The strip fills one step at a time: pictures, then numbers in the boxes, then "4 + 2 = 6".
  - Tapping a number in the sentence lights up its group in the scene.
- **What a static picture can't show:** the *change*. Ducks swim in and birds fly away. A printed picture shows two moments that young children often cannot connect, and the animation shows the action that the + or − stands for.

**Teacher moves**

1. "First, 4 ducks are on the pond." Tap First. "Count them with me."
2. "Then 2 more ducks come." Tap Then: 2 ducks swim in. "Now how many? Count on: 5, 6."
3. "Let's write it. 4 and 2 more makes 6. 4 + 2 = 6." Tap Sentence.
4. Take away: "5 buns. 1 is eaten. How many now?" (4.) "1 less than 5 is 4."
5. Children act: "Huda, you make 3 birds fly away." Huda drags 3 birds off the tree.

**Student interaction (touch)**

- Drag characters in or out of the scene, or tap Then to play the change. Tap the strip's boxes to show numbers.
- **Error-proofing:**
  - Characters snap into the scene area. They can't overlap or be lost.
  - In story mode, the scene only accepts the change the story says. Dragging the wrong way says "The story says 2 more come."
  - Free mode accepts any change.
- **Feedback:** the count is shown and spoken (`countmat` engine) for each group, and the strip fills in.

**Setup values**

| Key | Meaning |
|---|---|
| `scene` | `"pond"`, `"bus"`, `"tree"`, `"beach"`, `"plate"` or `"park"`. |
| `item` | e.g. `"duck"`, `"bun"`, `"bird"`, `"child"`. |
| `start` | How many at first. |
| `change` | How many join or leave. |
| `action` | `"join"`, `"leave"`, `"together"` (two groups) or `"compare"`. |
| `start2` | The second group, for together and compare. |
| `show` | `"pictures"`, `"numbers"` or `"sentence"` (how far the strip goes). |
| `unknown` | `"result"`, `"change"` or `"start"`, for G1 change-unknown stories. |
| `speak` | `true`/`false`. |
| `answer` | The answer. |

Real problems:

- `PK_1_less` `ido[0]`: "5 buns. 1 is taken away. How many now?" Answer: 4. "1 less than 5 is 4."
  Setup: `{"k": "storymat", "scene": "plate", "item": "bun", "start": 5, "change": 1, "action": "leave", "answer": 4}`
- `K_Add_by_counting_on_within_20` `exit[1]`: "First 6 birds. Then 7 more come. Circle the number you count on from. How many now?" Answer: 6 + 7 = 13.
  Setup: `{"k": "storymat", "scene": "tree", "item": "bird", "start": 6, "change": 7, "action": "join", "show": "sentence", "answer": 13}`
- `K_Addition_add_together` `ido[1]`: "How many animals altogether?" Answer: 5 dogs and 1 cat, so 5 + 1 = 6.
  Setup: `{"k": "storymat", "scene": "park", "item": "dog", "start": 5, "start2": 1, "action": "together"}`

**Modes and states**

| Mode | What happens |
|---|---|
| First | The starting group. |
| Then | The change, animated. |
| Now | The result. |
| Sentence | The number sentence. |
| Replay | Plays the story again. |
| Hide part | Cover the result ("How many now?") or the start (G1 start-unknown). |
| Compare | Two rows matched, using `matchline` behaviour. |
| Show answer | Plays First, Then and Now, then fills the strip and the sentence. |

**UX notes**

- Characters are at least 80 px. The scene uses calm colors, with no busy backgrounds, so counts stay clear.
- Up to 20 characters. Above 10, they line up in fives.
- The strip stays below the scene. Docked narrow, the strip becomes a single row of 3 small boxes.

**Pitfalls and misconceptions it should expose**

- Counting all again instead of counting on (6, then 7, 8 ... 13): the "count on from" step lights up the first group as one number.
- Confusing join and leave.
- "Take away" always meaning the answer is smaller (with 0: 5 − 0).
- Writing numbers in story order regardless of meaning (2 + 6 for "6 birds, 2 fly away").

**Relation to built tools**

- **New.** Uses `objects` pictures and `countmat`'s counting. `partmat` is its static part-whole twin.
- `equationbalance` and `matchline` cover the compare-story structures in more depth.

**Acceptance tests (extra)**

- `start 5, change 1, leave`: First shows 5 buns. Then animates 1 leaving (the item count goes from 5 to 4). Now shows 4, and the sentence is "5 − 1 = 4".
- Dragging a bun in, while the story says leave, is rejected with a caption.
- `show: "pictures"` stops the strip before numbers until the teacher taps on.
- Hide covers the Now count, and a tap reveals it.

---

### 3.10 `arrowcards`: Place value arrow cards · rank 10 · follows B

**In one look.** Number cards that stack into one number and pull apart into its parts. 347 pulls apart into 300, 40 and 7. Students see the zeros hiding under the digits, so they understand that the 4 in 347 means 40. Pushing the cards back together rebuilds 347, and expanded form (300 + 40 + 7) is written underneath.

**What it is for**

- **CCSS:** K.NBT.A.1 (teens as 10 and some ones), 1.NBT.B.2, 2.NBT.A.1, 2.NBT.A.3 (expanded form), 4.NBT.A.2 (expanded form to 1,000,000). Decimal cards (0.4, 0.03) only from G4 (4.NF.C.6, 5.NBT.A.3a).
- **Grades:** K-4 (G5 with decimals).
- **Lesson types:** read and write numbers, value of a digit, partition into place value, expanded form, numbers in words, numbers with zeros (307, 4,050).
- **Estimate:** ~550 (catalogue #7).
- **Stands in today:** `pvchart`, `partwhole`.

**Concrete → pictorial → abstract**

- **Real material:** printed arrow cards (each card's length matches its place: 300 is the longest), stacked on the table by lining up the arrows.
- **On screen:**
  - Cards like the paper ones, with an arrow tab at the left edge, one color per place.
  - Stacked, they read as 347.
  - Pulled apart, they sit in a row, with optional base-ten pictures above each card.
- **Link to symbols:**
  - Expanded form (300 + 40 + 7) and words (three hundred forty-seven) are written below. Each card lights up its addend and its word.
  - "Value of the digit" mode: tapping a digit in the stacked number lifts just that card out ("the 4 is worth 40").
- **What a static picture can't show:** the zeros *under* the digits. The cards slide out and the hidden zeros appear. With 407, the missing tens card shows as an empty slot.

**Teacher moves**

1. "Here is 347." Tap Pull apart. "300, 40 and 7. 347 is 300 and 40 and 7."
2. "What is the 4 worth?" A student taps the 4 and its card lifts out: "40. 4 tens."
3. "Push them together. Where did the zeros go? They are hiding under the digits."
4. Zero: "Build 407. Which card do we need for the tens? None: 0 tens." The empty tens slot shows.
5. Build: "Make 526 with the cards." Students drag 500, 20 and 6 into the stack.

**Student interaction (touch)**

- Tap **Pull apart** or **Push together**, or drag a single card out of the stack. Drag cards from a card bank into the stack to build a number.
- **Error-proofing:**
  - Cards snap into the stack by their arrow, right-aligned, so they always line up by place.
  - Only one card per place can be in the stack. A second tens card swaps with the first.
- **Feedback:**
  - The number, expanded form and words update live.
  - Building to a `target` gives "You made 526" when it matches, or "You made 562. Look at the tens." when it does not.

**Setup values**

| Key | Meaning |
|---|---|
| `n` | The number. |
| `split` | `true`: start pulled apart. |
| `words` | `true`: show the number in words. |
| `cols` | Places to offer in the bank. |
| `target` | Build mode: the number to make. |
| `blocks` | `true`: base-ten pictures above the cards, up to 999. |
| `ask` | A place whose value is "?". |
| `answer` | The answer. |

Real problems:

- `G2_Add_and_subtract_1s` `prereq[2]`: "Write the number. 5 hundreds, 2 tens and 6 ones." Answer: 526.
  Setup: `{"k": "arrowcards", "target": 526, "cols": ["H","T","O"], "blocks": true}`
- `G2_Add_2digit_and_3digit_numbers` `exit[1]`: "Work out 307 + 84. Which column does the 8 go in?" Answer: tens (value 80); 391.
  Setup: `{"k": "arrowcards", "n": 84, "split": true}` beside `{"k": "arrowcards", "n": 307, "split": true}` (shows the empty tens in 307)
- `K_Count_by_making_groups_of_tens` `ido[0]`: "Count the groups of ten. Count the ones. ___ tens and ___ ones, ___ in total." Answer: 4; 2; 42.
  Setup: `{"k": "arrowcards", "n": 42, "split": true, "blocks": true}`

**Modes and states**

| Mode | What happens |
|---|---|
| Stacked | The cards read as one number. |
| Apart | The cards in a row, zeros showing. |
| Value of a digit | One card lifted out. |
| Build | Students drag cards to make `target`. |
| Hide part | Hide the expanded form or the words. |
| Show answer | Builds the target (or pulls apart), and writes the expanded form and words. |

**UX notes**

- Cards are at least 72 px tall. Card widths grow with their place, so 300,000 is long. Up to millions this needs about 900 px. Docked narrow, the apart view stacks the cards vertically, still right-aligned.
- Commas appear in numbers of 1,000 and more, on the stacked number and the cards.

**Pitfalls and misconceptions it should expose**

- Reading 347 as "3, 4, 7" without values.
- Writing "three hundred forty-seven" as 30047.
- Dropping the zero placeholder (407 written 47).
- "The 4 is 4" (the face value instead of 40).

**Relation to built tools**

- **New.** Complements `pvchart` (counters in columns). Arrow cards show the *value*, while counters show the *quantity*.
- Uses `base10` pieces for `blocks`. `partwhole` can show the same split as a bond.

**Acceptance tests (extra)**

- `n: 347`: stacked, the visible digits read 347. Pull apart shows cards 300, 40 and 7, and the expanded form reads "300 + 40 + 7".
- `n: 407`: apart shows 400, an empty tens slot and 7, and the expanded form reads 400 + 7 (with an optional "0 tens" note).
- Build `target: 526`: dragging 500, 60 and 2 gives a "Look at the tens" message. Fixing it gives "You made 526".
- In a G3 lesson, decimal cards are not offered.

---

## 4. Tools 11 to 31

Each spec keeps the same headings in a shorter form. Everything in section 1 applies.

### 4.11 `zoomline`: Zoom number line (rounding, decimals) · rank 11 · follows F

**In one look.** A number line you can zoom into. Tap the part between 3 and 4, and it opens into a new line from 3 to 4 split into tenths (3.1, 3.2 ...). Tap again to open hundredths. In rounding mode, it marks the number, the two "round" numbers on either side and the halfway point, so students can see which one is nearer.

**Details**

- **For:** 3.NBT.A.1 (round to 10 and 100), 4.NBT.A.3 (round multi-digit), 4.NF.C.6, 5.NBT.A.3-4 (decimals, rounding decimals). Grades 3-5. Lesson types: rounding, estimating, decimals on a number line, comparing decimals. Est ~550.
- **Grade rule:** in G3, only whole-number lines (zoom from 400 to 500 into tens). Decimal zoom from G4.
- **Concrete → abstract:**
  - Real material: a ruler in cm and mm, a meter stick.
  - On screen: a line with a zoom "funnel" drawn from the small interval to the new line below, so the small piece and the big line are clearly the same stretch.
  - Link to symbols: digits gain one place per zoom level (3, then 3.4, then 3.47). In rounding mode, "437 is nearer 400" and then "437 rounds to 400".
  - What a static picture can't show: the zoom itself, and seeing that a hundredth sits inside a tenth.
- **Teacher moves:**
  - "437. Is it nearer 400 or 500?" Tap Halfway: "450 is halfway. 437 is before it, so it rounds to 400."
  - "Between 3 and 4. Zoom in. Now we see tenths." Tap: "3.4 is here."
  - "5.47. Zoom to the hundredths. Is it nearer 5.4 or 5.5?"
- **Interaction:** tap an interval to zoom (one big target per interval) and ◀ to zoom out. Drag the number marker. It snaps to the step at each level.
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `n` | The number. |
  | `from`, `to` | The line's ends. |
  | `levels` | Zoom levels to open. |
  | `round` | `"10"`, `"100"`, `"1000"`, `"1"` or `"0.1"`. |
  | `showHalf` | Show the halfway point. |
  | `answer` | The answer. |

  Real problems:

  - `G3_Estimate_answers` `prereq[0]`: "437 to the nearest 100: ___". Answer: 400.
    Setup: `{"k":"zoomline","n":437,"from":0,"to":1000,"levels":1,"round":"100","showHalf":true}`
  - `G5_Round_decimals` `ido[1]`: "Round 5.47 to the nearest tenth." Answer: 5.5.
    Setup: `{"k":"zoomline","n":5.47,"from":5,"to":6,"levels":2,"round":"0.1"}`
- **Modes:** Start (the top line) · Zoomed (level k) · Rounding (neighbours and halfway) · Hide part (hide the number's label) · Show answer (zooms to the level, marks the nearer neighbour and writes "rounds to").
- **UX:** the zoom funnel and both lines fit at once (at least 2 levels visible). Labels never overlap: thinned ticks at small widths.
- **Pitfalls:** rounding 437 to 440 when asked for the nearest 100; halfway cases (450 rounds up); 3.47 thought bigger than 3.5 because "47 > 5"; rounding by "look at the next digit" with no meaning.
- **Relation:** extends `numberline` (reuse its renderer), shares its funnel with `thousandgrid`, and complements `decimalgrid`.
- **Tests:**
  - Tapping the interval 3 to 4 makes a second line from 3 to 4 with 11 ticks, and the funnel endpoints match the interval ends.
  - Rounding 437 to the nearest 100 marks 400, 450 and 500, and the answer is 400.
  - In a G3 lesson, decimal zoom is disabled.

### 4.12 `pvslide`: Place value slider (× and ÷ by 10, 100, 1,000) · rank 12 · follows B

**In one look.** A place value chart with the number in digit cards. Press "× 10" and every digit slides one place to the left, so each digit is worth 10 times more, and a zero appears to hold the empty place. "÷ 100" slides the digits two places to the right. This replaces the wrong rule "add a zero" with the right picture: the digits move, the decimal point stays still.

**Details**

- **For:** 3.NBT.A.3 (multiply by multiples of 10, whole numbers), 4.NBT.A.1 (a digit is 10 times the digit to its right), 5.NBT.A.1-2, 5.NBT.B.7. Grades 3-5 (decimals from G4). Lesson types: multiply and divide by 10, 100 and 1,000; unit conversion; compare digit values. Est ~500.
- **Concrete → abstract:**
  - Real material: exchanging 10 counters for 1 in the next place on the place value chart.
  - On screen: digit cards in a chart (columns up to millions and thousandths) with a fixed, bold decimal point.
  - Link to symbols: the readout "3.7 × 100 = 370" builds as the digits land.
  - What a static picture can't show: every digit moving together the same number of places, and placeholder zeros appearing.
- **Teacher moves:**
  - "3.7 times 100. Each digit moves 2 places left. The point does not move." Tap × 100.
  - "Why is there a 0 here? To hold the ones place."
  - "43.4 divided by 100. Which way do the digits move?" (Right, 2 places.)
- **Interaction:** big × 10, × 100, × 1,000, ÷ 10, ÷ 100, ÷ 1,000 buttons, plus Step (one place at a time with "× 10" each step). Digits can also be dragged across by students, all together as one group.
- **Error-proofing:** the decimal point cannot be dragged. Digits past the chart's end widen the chart.
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `n` | The number. |
  | `op` | `"×"` or `"÷"`. |
  | `by` | 10, 100 or 1000. |
  | `cols` | The chart's columns. |
  | `steps` | `true`: one place at a time. |
  | `answer` | The answer. |

  Real problems:

  - `G5_Divide_by_10_100_and_1000` `wedo[0]`: "Draw the arrows. Find 43.4 ÷ 100." Answer: 0.434.
    Setup: `{"k":"pvslide","n":43.4,"op":"÷","by":100}`
  - `G4_Divide_by_10_100_and_1000` `ido[0]`: "Find 2,400 ÷ 100." Answer: 24.
    Setup: `{"k":"pvslide","n":2400,"op":"÷","by":100}`
- **Modes:** Start · Moving (animated) · Result (readout) · Steps · Hide part (hide the result) · Show answer (plays the move and writes the equation).
- **UX:** 9 columns at least 72 px each. Docked narrow, only the columns used are shown (plus one on each side).
- **Pitfalls:** "add a zero" (3.7 × 10 = 3.70); "move the decimal point"; dropping zeros in 2,400 ÷ 100; dividing moving the wrong way.
- **Relation:** new, built on the `pvchart` layout. `base10` and `pvchart` show the exchange that explains it.
- **Tests:**
  - 3.7 × 100: the digit 3 ends in the hundreds column and the 7 in the tens column, a 0 appears in the ones column, and the decimal point x is unchanged.
  - 43.4 ÷ 100 = 0.434, with a leading 0 in the ones column.
  - In a G3 lesson, only whole numbers are accepted.

### 4.13 `geoboard`: Geoboard · rank 13 · follows C

**In one look.** A board of pegs where students stretch "rubber bands" from peg to peg to make shapes. The tool counts the sides and corners, marks right angles, and can show the area (squares inside) and perimeter (units around).

**Details**

- **For:** K.G.B.5-6, 1.G.A.1-2, 2.G.A.1, 3.G.A.1, 3.MD.C.5-7, 3.MD.D.8, 4.G.A.1-2. Grades K-5. Lesson types: draw and build 2D shapes, sides and vertices, quadrilaterals, right angles and parallel lines, area and perimeter. Est ~450.
- **Concrete → abstract:**
  - Real material: a plastic geoboard and bands; dot paper.
  - On screen: a peg grid with thick colored bands.
  - Link to symbols: counts ("4 sides, 4 vertices"), right-angle squares, "Area: 6 squares" and "Perimeter: 10 units".
  - What a static picture can't show: stretching a vertex and watching the shape change while you count.
- **Teacher moves:**
  - "Make a square, 3 pegs by 3 pegs."
  - "How many sides? Tap each side as we count."
  - "Move one corner. Is it still a square?"
- **Interaction:** tap peg to peg to place a band (tap the first peg to close the shape). Drag a vertex to move it. Several bands, each in its own color.
- **Error-proofing:** bands snap to pegs. Self-crossing shapes are allowed but flagged "Sides cross".
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `size` | Pegs per side. |
  | `shapes` | A list of shapes, each a list of pegs. |
  | `show` | `["sides","vertices","area","perimeter","angles"]`. |
  | `copy` | `true`: the shape shown beside an empty board. |
  | `answer` | The answer. |

  Real problems:

  - `G2_Draw_polygons` `wedo[1]`: "Draw a square. Each side is 3 squares long." Setup: `{"k":"geoboard","size":6,"show":["sides"]}`
  - `G1_Draw_2D_shapes` `youdo[1]`: "Draw a rectangle. Make the long sides 6 squares and the short sides 2 squares." Setup: `{"k":"geoboard","size":8,"show":["sides","vertices"]}`
  - Pilot def: `{"k":"geoboard","size":5,"shapes":[[[0,0],[4,0],[2,3]]],"show":["sides"]}`
- **Modes:** Build · Copy · Change ("make it a rectangle with area 6") · Hide part (hide the counts) · Show answer (draws the target shape and its counts).
- **UX:** pegs are at least 48 px apart on a 5 × 5 board. An 11 × 11 board is only used floating or full width.
- **Pitfalls:** a turned square "is not a square"; counting pegs as the side length (4 pegs = 3 units); confusing area with perimeter.
- **Relation:** new. `shapes2d` names shapes, `dots` gives dot paper and `perimeter` handles area and perimeter in depth. Shares the right-angle marker with `shapes2d`.
- **Tests:**
  - A 3 × 3 square from 4 taps reads sides 4, vertices 4, area 9, perimeter 12.
  - Dragging a vertex updates the counts.
  - Pegs and bands are at least 64 px targets.

### 4.14 `partition`: Partition shapes (equal parts) · rank 14 · follows F

**In one look.** Cut a shape (rectangle, circle, square) into parts by drawing lines. The tool checks whether the parts are equal. It shows one part as 1 quarter and all of them as 4 quarters, and it shows "not equal" examples side by side so children learn that fractions need equal parts.

**Details**

- **For:** 1.G.A.3, 2.G.A.3, 3.G.A.2, 3.NF.A.1. Grades K-3. Lesson types: halves and quarters, equal and unequal parts, thirds, the same shape cut different ways. Est ~450; 5 uses in the pilots.
- **Concrete → abstract:**
  - Real material: folding and cutting paper shapes, sharing a sandwich.
  - On screen: the shape with draggable cut lines that snap to "equal" positions.
  - Link to symbols: each part labeled with its stacked unit fraction, and the whole ringed: 4 quarters = 1 whole.
  - What a static picture can't show: moving a cut line and seeing "equal" turn into "not equal".
- **Teacher moves:**
  - "Cut the rectangle into 4 equal parts. Is each part a quarter?"
  - "Look at this one. Are the parts equal? No: these are not quarters."
  - "Cut it another way. Still quarters?"
- **Interaction:** drag cut lines from the edge, or tap "Into 4". Tap parts to shade.
- **Error-proofing:** lines snap to positions that give equal areas, unless "free cut" is on.
- **Feedback:** an "equal" or "not equal" badge with the part areas shown as a bar beside it.
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `shape` | The shape. |
  | `parts` | How many parts. |
  | `ways` | Different cuts shown. |
  | `unequal` | `true`: a non-example. |
  | `shade` | Parts shaded. |
  | `free` | `true`: free cut lines. |

  Real problems:

  - `G2_Equivalent_fractions_as_bar_models` `prereq[2]`: "Circle the bar with equal parts." Setup: `{"k":"partition","shape":"rectangle","parts":4,"unequal":true}`
  - `G1_Count_in_fractions_up_to_a_whole` `wedo[2]`: "Sam cuts some apples in half. How many halves? How many whole apples?" Setup: `{"k":"partition","shape":"circle","parts":2,"ways":1}`
  - Pilot def: `{"k":"partition","shape":"rectangle","parts":5,"unequal":True}`
- **Modes:** Cut · Check · Compare (equal next to unequal) · Ways (the same fraction cut several ways) · Show answer.
- **UX:** shapes are at least 280 px. The badges never cover the parts.
- **Pitfalls:** any 4 pieces called quarters; halves must look the same (a diagonal cut is still halves); more parts thought of as bigger parts.
- **Relation:** new. `fractionstrips` and `paperfold` only make equal parts, and this is the tool for non-examples. Shares labels and the ring.
- **Tests:**
  - "Into 4" on a rectangle gives 4 areas equal within 1%.
  - Dragging a line off its snap point gives "not equal".
  - Labels are rendered stacked.

### 4.15 `equationbalance`: Number balance (equations) · rank 15 · follows C

**In one look.** A pan balance with an expression on each side, such as 8 + 4 on one side and ? + 5 on the other. The beam tips while the sides are not equal and levels when they match. It teaches that "=" means "the same as", not "the answer comes next".

**Details**

- **For:** K.OA.A.3, 1.OA.D.7-8, 2.OA.B.2, 3.OA.A.4, 4.OA.A.3, 5.OA.A.2. Grades K-5. Lesson types: true or false equations, missing numbers, related facts, inverse operations. Est ~400.
- **Concrete → abstract:**
  - Real material: a classroom pan balance with cubes; a number balance (a hanging beam).
  - On screen: a beam with two pans; cubes in towers of 5 (cube mode) or number blocks (number mode).
  - Link to symbols: the equation is shown above the balance, with the "=" lighting up only when level.
  - What a static picture can't show: the beam *moving* as values change, so equality is felt rather than recited.
- **Teacher moves:**
  - "Is 8 + 6 the same as 10 + 5? Watch the balance." (It tips: false.)
  - "What goes in the box to make it balance?" Try 7: level.
  - "Take 2 from both sides. Does it still balance?"
- **Interaction:** tap the "?" to try values (+ and − steppers or a number pad), or drag cubes onto the pans.
- **Error-proofing:** the beam angle is limited, and the numbers stay readable when tipped.
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `left`, `right` | The two expressions. |
  | `unknown` | Which value is "?". |
  | `show` | `"cubes"` or `"numbers"`. |
  | `answer` | The answer. |

  Real problems:

  - `G1_Add_by_making_10` `wedo[2]`: "Circle True or False. 8 + 6 = 10 + 5. 9 + 3 = 10 + 2." Answer: False (8 + 6 = 10 + 4). True.
    Setup: `{"k":"equationbalance","left":"8 + 6","right":"10 + 5","show":"cubes"}`
  - `G1_Add_and_subtract_10s` `exit[1]`: "Circle True or False. 77 − 20 = 37 + 20." Answer: True, both are 57.
    Setup: `{"k":"equationbalance","left":"77 − 20","right":"37 + 20","show":"numbers"}`
  - Pilot def: `{"k":"equationbalance","left":"7 + 2","right":"5","show":"cubes"}`
- **Modes:** Start · Try (the beam moves) · Level · Hide part · Show answer (sets the unknown and levels the beam).
- **UX:** cube mode only up to 20 a side. Above that, number mode. The beam is at least 600 px.
- **Pitfalls:** "=" read as "the answer is" (8 + 4 = 12 + 5 judged true); thinking only one number can go on the right; inverse operations done on one side only.
- **Relation:** new. `balance` (objects and mass) stays for measurement. Uses `countmat` cubes.
- **Tests:**
  - 8 + 6 vs 10 + 5 tilts toward the right. Setting the right to 10 + 4 levels the beam (angle 0).
  - The "=" is highlighted only when level.

### 4.16 `timeline`: Time number line (elapsed time) · rank 16 · follows F

**In one look.** A number line for time, from a start time to an end time, beside a clock whose hands move as you hop. Hop to the next o'clock first, then whole hours, then the leftover minutes: 9:40 to 10:00 is 20 minutes, 10:00 to 11:00 is 1 hour, 11:00 to 11:15 is 15 minutes. That makes 1 hour 35 minutes.

**Details**

- **For:** 2.MD.C.7, 3.MD.A.1, 4.MD.A.2. Grades 1-4. Lesson types: durations, start and end times, minutes later or earlier, a.m. and p.m. Est ~400.
- **Concrete → abstract:**
  - Real material: turning the hands on a real geared clock.
  - On screen: a line with hour labels and 5-minute ticks (15 or 30 for younger grades), arcs for the hops, and an analog clock synced to the marker.
  - Link to symbols: each hop is labeled (20 min, 1 h, 15 min), then the total is written.
  - What a static picture can't show: the clock hands moving in step with the hop.
- **Teacher moves:**
  - "Start at 9:40. Hop to the next o'clock. How many minutes? 20."
  - "Now a big hop of 1 hour."
  - "Add the hops: 1 hour and 35 minutes."
- **Interaction:** drag hop handles that snap to the ticks, or tap Next hop. The clock follows.
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `start` | Start time. |
  | `end` | End time. |
  | `duration` | The duration. |
  | `ticks` | 5, 15 or 30. |
  | `jumps` | Times to hop through. |
  | `clock` | Show the clock. |
  | `ampm` | Show a.m. and p.m. |
  | `answer` | The answer. |

  Real problems:

  - `G2_Hours_and_minutes_use_start_and_end_times` `ido[1]`: "Find the duration. Use the time line. From 3:35 to 4:12 is ___ minutes." Answer: 25 + 12 = 37 minutes.
    Setup: `{"k":"timeline","start":"3:35","end":"4:12","ticks":5,"jumps":["4:00"]}`
  - `G3_Convert_between_analogue_and_digital_times` `wedo[3]`: "Aisha starts reading at 9:40 a.m. Aisha reads for 70 minutes. Find the end time." Answer: 10:50 a.m.
    Setup: `{"k":"timeline","start":"9:40","duration":70,"end":"?","ampm":true,"answer":"10:50 a.m."}`
- **Modes:** Start · Hops · Total · Unknown start, end or duration · Show answer.
- **UX:** the line and clock sit side by side when floating and stacked when docked.
- **Pitfalls:** treating time as base 10 (9:40 + 70 = 9:110, or 10:10); counting ticks instead of minutes; crossing noon.
- **Relation:** new. Reuses `numberline` jumps and the `clock` renderer, and replaces the `clock` `to` time line for teaching.
- **Tests:**
  - 3:35 to 4:12 with hop 4:00 gives hops of 25 and 12, total 37.
  - The clock reads 4:00 at the hop point.

### 4.17 `perimeter`: Area and perimeter explorer (rectilinear shapes) · rank 17 · follows C

**In one look.** L-shapes and other "corner" shapes on squared paper. Tap inside to count the squares (area). Tap the edges to walk around the shape (perimeter), and each side lights up as it is added. A split line cuts an L-shape into two rectangles. Missing sides are worked out from the opposite sides.

**Details**

- **For:** 3.MD.C.5-7, 3.MD.D.8, 4.MD.A.3. Grades 2-5. Est ~320.
- **Concrete → abstract:**
  - Real material: square tiles on a table and a string around them.
  - On screen: a shape on a grid, or a not-to-scale sketch with labeled sides.
  - Link to symbols: "Area = 4 × 3 + 2 × 5" from the split; "Perimeter = 6 + 4 + 2 + 2 + 4 + 2".
  - What a static picture can't show: tap-to-count with no double counting (`countmat` engine), the walk around, and reshaping with the same area but a different perimeter.
- **Teacher moves:**
  - "Walk around the shape. Tap each side."
  - "What is the missing side? The top is 8. The bottom parts are 5 and ___."
  - "Split it into 2 rectangles. Find each area."
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `cells` | The shape as a list of squares, or `sides` as side lengths. |
  | `show` | `"area"`, `"perimeter"` or `"both"`. |
  | `split` | Where to split. |
  | `unknown` | The index of the missing side. |
  | `units` | e.g. cm. |
  | `answer` | The answer. |

  Real problems:

  - `G3_Calculate_the_perimeter_of_rectilinear_shapes` `ido[1]`: "Find the perimeter. Missing side = ___ cm. Perimeter = ___ cm." Answer: 3 cm; 38 cm.
  - `G3_Area_as_multiplication` `youdo[5]`: "The area is 24 square cm. Find the missing side length. 3 × ___ = 24." Answer: 8 cm.
    Setup: `{"k":"perimeter","sides":[3,"?"],"show":"area","answer":8}`
- **Modes:** Area count · Perimeter walk · Split · Missing side · Reshape · Show answer.
- **Pitfalls:** counting corner squares twice for perimeter; mixing up area and perimeter; missing sides found by guessing.
- **Relation:** new. `areatiles` stays for simple tile counting, and `geoboard` makes free shapes.
- **Tests:**
  - The 6-4-2-2-4-2 shape has perimeter 20. The walk highlights each side once.
  - The split gives two rectangles whose areas add up to the total.

### 4.18 `fractionofset`: Fraction of an amount · rank 18 · follows C + F

**In one look.** Counters shared one by one into equal groups to find a fraction of a number. To find 3 quarters of 12, share 12 into 4 groups of 3, then shade 3 of the groups, which is 9. A bar model under the counters shows the same split with numbers, which leads to "÷ 4, then × 3".

**Details**

- **For:** 2.G.A.3 readiness (half and quarter of a quantity), 3.NF.A.1, 4.NF.B.4, 5.NF.B.4a, 5.NF.B.6. Grades K-5 (halves and quarters from K, where a lesson uses them). Est ~320.
- **Concrete → abstract:**
  - Real material: sharing real counters onto plates.
  - On screen: counters dealt one at a time onto den plates, with the bar beneath split into den parts.
  - Link to symbols: "12 ÷ 4 = 3", "3 × 3 = 9", and "3 quarters of 12 = 9" (stacked).
  - What a static picture can't show: the *dealing*, one to each plate in turn, which shows why we divide by the denominator.
- **Teacher moves:**
  - "Share 12 into 4 equal groups. One each, one each..."
  - "1 quarter is one group: 3."
  - "3 quarters is 3 groups: 9."
- **Error-proofing:** dealing always goes round the plates in order, so the groups are equal. A remainder is flagged.
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `total` | The amount. |
  | `num`, `den` | The fraction. |
  | `unknown` | `"part"` or `"whole"`. |
  | `item` | The picture. |
  | `answer` | The answer. |

  Real problems:

  - `G4_Fraction_of_an_amount` `ido[0]`: "Find 1 fifth of 35. Use the bar model." Answer: 7.
    Setup: `{"k":"fractionofset","total":35,"num":1,"den":5}`
  - `K_Find_a_quarter_of_a_quantity` `ido[0]`: "A quarter of 12 is ___." Answer: 3.
    Setup: `{"k":"fractionofset","total":12,"num":1,"den":4,"item":"apple"}`
  - Pilot def: `{"k":"fractionofset","total":6,"num":1,"den":3}`
- **Modes:** Deal · Shade · Bar · Unknown whole (1 quarter is 3, so what is the whole?) · Show answer.
- **Pitfalls:** dividing by the numerator; 3 quarters of 12 worked out as 12 ÷ 3; unequal shares.
- **Relation:** new. `equalgroups` shows the groups statically, and the `barmodel` share mode shows the bar. This tool links both, with `countmat` counters.
- **Tests:**
  - 12 with 3 quarters gives 4 plates of 3 and 3 shaded plates, readout 9.
  - The bar has 4 equal parts and 3 shaded.

### 4.19 `thousandgrid`: Thousandths grid · rank 19 · follows B

**In one look.** A square that is 1 whole, split into 10 columns (tenths), 100 small squares (hundredths), and each small square can open into 10 slivers (thousandths). Shading 0.347 shows 3 columns, 4 squares and 7 slivers.

**Details**

- **For:** 4.NF.C.6-7, 5.NBT.A.1, 5.NBT.A.3-4. Grades 4-5. Est ~260.
- **Concrete → abstract:**
  - Real material: base-ten blocks with the big cube as 1.
  - On screen: the grid with a zoom on one hundredth.
  - Link to symbols: the readout as a stacked fraction (347 thousandths) and a decimal (0.347). Each place is colored to match the `pvchart`.
  - What a static picture can't show: the zoom into a hundredth, and comparing 0.3 and 0.25 by area.
- **Teacher moves:**
  - "Shade 3 tenths."
  - "0.016: how many hundredths? 1. How many thousandths more? 6."
  - "Which is more, 0.3 or 0.25? Look at the shading."
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `shaded` | Thousandths shaded. |
  | `shaded2` | A second amount to compare. |
  | `view` | `"grid"` or `"cube"`. |
  | `show` | `"hidden"` hides the readout. |

  Real problems:

  - `G4_Thousandths_on_a_place_value_chart` `wedo[1]`: "Partition 0.016. 0.016 = 0.01 + ___ = ___ thousandths." Answer: 0.006; 16 thousandths.
    Setup: `{"k":"thousandgrid","shaded":16}`
  - `G4_Thousandths_as_decimals` `exit[1]`: "Write the number: 2 ones, 4 tenths and 2 thousandths." Answer: 2.402.
    Setup: `{"k":"thousandgrid","shaded":402}` (with 2 whole grids beside it)
- **Modes:** Shade · Zoom · Compare · Show answer.
- **Pitfalls:** 0.25 > 0.3 ("25 is more than 3"); 0.05 read as 5 thousandths; trailing zeros changing the value.
- **Relation:** new. Extends `decimalgrid` (hundredths) and links to `pvchart` columns.
- **Tests:**
  - `shaded: 347` gives 3 full columns, 4 squares and 7 slivers, readout 0.347.
  - In a G3 lesson, the tool refuses to open (a note saying "from Grade 4").

### 4.20 `ratiotable`: Ratio table · rank 20 · follows B

**In one look.** A two-row table that grows by doubling, × 10, or adding columns: 1 pack has 6 cups, 2 packs have 12, 10 packs have 60. Arrows show each move on both rows, so students see that the same thing happens to the top and the bottom.

**Details**

- **For:** 4.OA.A.2, 4.MD.A.1-2, 5.OA.B.3, 5.MD.A.1. Grades 4-5. Est ~250.
- **Concrete → abstract:**
  - Real material: grouping real packs of objects.
  - On screen: a table with "?" cells and arrows between the columns labeled "× 2", "× 10" or "+".
  - Link to symbols: each move written as a calculation.
  - What a static picture can't show: building the table with chosen moves (strategy), not just reading a finished one.
- **Teacher moves:**
  - "1 lap is 400 m. 2 laps? Double both."
  - "3 laps: add the 1-lap and 2-lap columns."
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `rows` | e.g. `["laps","m"]`. |
  | `pairs` | e.g. `[[1,400],[3,"?"]]`. |
  | `moves` | Show the arrows. |
  | `answers` | The answers. |

  Real problems:

  - `G5_Calculate_with_metric_measures` `ido[0]`: "A running track is 400 m. Jack runs 3 laps. How far does Jack run? Write it in m and in km." Answer: 1,200 m = 1.2 km.
    Setup: `{"k":"ratiotable","rows":["laps","m"],"pairs":[[1,400],[3,"?"]],"answers":[1200]}`
  - `G4_Multiply_4digit_by_2digit` `youdo[5]`: "A school buys 24 boxes of paper. 1 box costs QR 1,250. Find how much the school pays." Answer: QR 30,000.
    Setup: `{"k":"ratiotable","rows":["boxes","QR"],"pairs":[[1,1250],[10,"?"],[20,"?"],[4,"?"],[24,"?"]],"answers":[12500,25000,5000,30000]}`
- **Modes:** Build · Moves · Show answer.
- **Pitfalls:** adding the same number to both rows (additive thinking); doing the move on only one row.
- **Relation:** new. A table twin of `doublenumberline`. `convert` and `ruletable` stay.
- **Tests:**
  - Doubling the column [1, 400] adds [2, 800] with a × 2 arrow on both rows.
  - Adding columns works.

### 4.21 `flashdots`: Subitizing flash (quick looks) · rank 21 · follows C

**In one look.** The teacher flashes a dot pattern, ten frame, fingers or domino for 1 to 3 seconds, then hides it: "How many did you see? How did you see it?" Then the pattern comes back with its parts ringed ("I saw 3 and 2").

**Details**

- **For:** K.CC.B.5, K.OA.A.3, K.OA.A.5. Grades PK-1. Est ~250.
- **Concrete → abstract:**
  - Real material: dot cards flashed by hand.
  - On screen: one big pattern on a plain card, then a shutter.
  - Link to symbols: the numeral, and "3 and 2 make 5".
  - What a static picture can't show: the *timed* look (a picture on a page lets children count one by one), and the reveal with the parts ringed.
- **Teacher moves:**
  - "Quick look! (flash) How many?"
  - "How did you see it? I saw 4 and 1."
  - "Show again. Were you right?"
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `n` | How many dots. |
  | `style` | `"dice"`, `"tenframe"`, `"fingers"`, `"domino"` or `"random"`. |
  | `seconds` | Flash time. |
  | `parts` | e.g. `[a, b]`, the parts to ring. |

  Real problems:

  - `PK_Combine_2_groups` `prereq[1]`: "How many dots? Do not count." Answer: 4.
    Setup: `{"k":"flashdots","n":4,"style":"dice","seconds":2}`
  - `PK_Combine_2_groups` `wedo[1]`: "Can you see other groups?" Answer: 3 here and 3 here, 6 altogether.
    Setup: `{"k":"flashdots","n":6,"style":"domino","parts":[3,3]}`
- **Modes:** Ready · Flash · Hidden · Reveal with parts · Show answer.
- **UX:** the only tool that animates on its own, and only after the teacher taps Flash. Dots are at least 60 px.
- **Pitfalls:** counting one by one instead of seeing groups; random arrangements being harder than structured ones.
- **Relation:** new. Wraps `dotcards`, `dice`, `fingers` and `tenframe` rendering with a timed shutter.
- **Tests:**
  - With seconds = 2, the pattern is visible for 2,000 ms ±100, then hidden.
  - Reveal shows the part rings.

### 4.22 `countingstick`: Counting stick · rank 22 · follows F

**In one look.** A stick of 10 equal sections for counting in steps (0, 7, 14 ... 70). The teacher hides marks, points to one and asks "What is here?". Students use the middle (5 × 7) and the end (10 × 7) to work out nearby facts.

**Details**

- **For:** K.CC.A.1 (count by 10s), 2.NBT.A.2 (skip counting), 3.OA.C.7, 4.OA.B.4. Grades K-4. Est ~220.
- **Concrete → abstract:**
  - Real material: a wooden counting stick with colored sections.
  - On screen: the same stick in alternating colors, with labels on tap.
  - Link to symbols: "6 × 7 = 42", worked out from 5 × 7 = 35 and 7 more.
  - What a static picture can't show: hiding and revealing single marks, and jumping from the middle.
- **Teacher moves:**
  - "Count in 7s with me."
  - "What is in the middle? 5 sevens: 35."
  - "One more jump: 42. So 6 × 7 = 42."
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `step` | The counting step. |
  | `from` | The start (default 0). |
  | `hide` | `true`: start with the marks hidden. |
  | `marks` | Which marks to show. |
  | `ask` | Marks shown as "?". |

  Real problems:

  - `G4_Multiples` `youdo[1]`: "Count in 7s. Complete the number track." Answer: 28, 35, 56, 63.
    Setup: `{"k":"countingstick","step":7,"hide":true,"ask":[4,5,8,9]}`
  - `G3_6_times_table_and_division_facts` `ido[0]`: "Count in 6s. Look at the shaded numbers. Are they odd or even?" Answer: even.
    Setup: `{"k":"countingstick","step":6}`
  - Pilot def: `{"k":"countingstick","step":10}`
- **Modes:** Count · Hide · Ask · Derive (middle and end highlighted) · Show answer.
- **Grade rule:** decimal steps from G4, fraction steps from G3 (labels stacked).
- **Pitfalls:** starting the count at the step instead of 0; not using known facts.
- **Relation:** new. Similar to `numbertrack` and `numberline`. Reuses the line component.
- **Tests:**
  - Step 7 shows 11 marks, 0 to 70.
  - Hiding and tapping mark 6 reveals 42.

### 4.23 `matchline`: Match and compare (one-to-one) · rank 23 · follows C

**In one look.** Two rows of objects, such as cups and saucers. Children drag lines to match them one to one, and any objects left over glow: "2 more saucers". The rows can start spread out so the longer row is not always the bigger number.

**Details**

- **For:** K.CC.C.6, K.CC.C.7, K.MD.A.2. Grades PK-K. Est ~200.
- **Concrete → abstract:**
  - Real material: pairing real cups and saucers.
  - On screen: two rows of pictures and drawn matching lines.
  - Link to symbols: "more", "fewer", "the same", and later 5 < 7.
  - What a static picture can't show: the matching action, and the "tricky spread" where the longer row has fewer.
- **Teacher moves:**
  - "Give each cup a saucer. Draw a line."
  - "Are any saucers left? 2 more saucers. Fewer cups."
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `a`, `b` | How many in each row. |
  | `kind_a`, `kind_b` | The pictures. |
  | `spread` | `"even"` or `"tricky"`. |
  | `mode` | `"objects"`, `"towers"` or `"lengths"`. |

  Real problems:

  - `PK_1_less` `prereq[1]`: "Which group has fewer buns?" Answer: the group on the right (4 buns).
    Setup: `{"k":"matchline","a":5,"b":4,"kind_a":"bun","kind_b":"bun","spread":"tricky"}`
  - `K_Add_or_subtract_1_or_2` `prereq[2]`: "Circle the row with fewer." Answer: the bottom row (3).
- **Modes:** Match · Leftovers · Line up · Show answer.
- **Pitfalls:** a longer row seen as more; matching two to one.
- **Relation:** new. `compare` (towers and signs) is the later step. Uses `countmat` pictures.
- **Tests:**
  - Matching lines only connect one-to-one, and a second line from the same object replaces the first.
  - Leftovers are highlighted.

### 4.24 `venn`: Venn and Carroll diagrams · rank 24 · follows C

**In one look.** Two overlapping circles (Venn) or a 2 × 2 grid (Carroll) with a rule on each, such as "multiple of 3" and "even". Students drag numbers or shapes into the right place, and Check shows the ones that are in the wrong place. The overlap means "both".

**Details**

- **For:** K.MD.B.3, 3.G.A.1, 4.OA.B.4, 4.G.A.2. Grades 1-5. Est ~150.
- **Concrete → abstract:**
  - Real material: sorting real objects into hoops on the floor.
  - On screen: hoops or a grid, with cards in a tray.
  - Link to symbols: the rules written as sentences.
  - What a static picture can't show: moving a card into the overlap and seeing why it fits both rules.
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `rules` | The two (or three) rules. |
  | `items` | The cards. |
  | `type` | `"venn"` or `"carroll"`. |
  | `answers` | The right place for each item. |

  Real problems:

  - `G4_Multiples` `wedo[3]`: "Circle the multiples of 3: 23, 6, 13, 18, 21, 32." Answer: 6, 18, 21.
    Setup: `{"k":"venn","rules":["multiple of 3","even"],"items":[23,6,13,18,21,32],"type":"venn"}`
  - `G1_Recognise_2D_and_3D_shapes` `wedo[0]`: "Sort the shapes. Write the letters." Answer: 2D A, E, F; 3D B, C, D.
    Setup: `{"k":"venn","rules":["2D","3D"],"type":"carroll","items":["A","B","C","D","E","F"]}`
- **Modes:** Sort · Check · Show answer.
- **Pitfalls:** items that fit neither rule left out (the outside region); the overlap not understood.
- **Relation:** new. `sorter` covers simple grouping. Uses `countmat` drag.
- **Tests:**
  - Dropping 6 in the overlap counts as right. Dropping 23 inside a circle gets flagged by Check.

### 4.25 `numeralwrite`: Write the number (formation) · rank 25 · follows C

**In one look.** Shows how to write a number with a start dot and arrows, animated stroke by stroke, next to the amount (dots or a ten frame) and the number word. Children trace it with a finger or pen, then write it on their own.

**Details**

- **For:** K.CC.A.3. Grades PK-K. Est ~150.
- **Concrete → abstract:**
  - Real material: numerals made with playdough or traced in sand.
  - On screen: a big numeral with an animated stroke, beside its ten frame.
  - What a static picture can't show: the order and direction of the strokes.
- **Teacher moves:**
  - "Start at the dot. Down, and round."
  - "5 is this many." Point to the ten frame.
- **Interaction:** trace with pen ink. The tool checks the strokes against the path and gives a gentle "Start at the dot". Common reversals (2, 3, 5, 7, 9) get a "Which way?" picture.
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `n` | The numeral, 0 to 20. |
  | `show_amount` | Show the dots or ten frame. |
  | `style` | `"trace"` or `"free"`. |

  Real problems:

  - `K_1_more` `exit[0]`: "Draw 1 more counter. Write the number. 1 more than 6 is ___." Answer: 7.
    Setup: `{"k":"numeralwrite","n":7,"show_amount":true}`
  - `K_1_less` `prereq[2]`: "Write the number before 5." Answer: 4.
    Setup: `{"k":"numeralwrite","n":4}`
- **Modes:** Watch · Trace · Free · Show answer (replays the stroke).
- **Pitfalls:** reversals; starting at the bottom; a numeral not linked to an amount.
- **Relation:** new. The only tool that reads pen ink as input, so the framework must let ink go to the tool in trace mode. Fable to design this.
- **Tests:**
  - The stroke animation runs in the correct order. A trace near the path is accepted, and a reversed 5 triggers "Which way?".

### 4.26 `nets`: Nets (fold and unfold) · rank 26 · follows its own pattern (beside `shapes3d`)

**In one look.** A flat net folds up into a 3D shape on screen and unfolds again, with faces colored to match. For cubes, students can drag squares to make their own net and press "Fold" to see if it closes.

**Details**

- **For:** 1.G.A.2, 2.G.A.1, 5.MD.C readiness (6.G.A.4). Grades 1-5. Est ~130.
- **Concrete → abstract:**
  - Real material: unfolding a real box.
  - On screen: the net on a grid, with a fold slider from 0 to 1.
  - Link to symbols: faces, edges and vertices counted on both the net and the solid.
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `shape` | The 3D shape. |
  | `net` | Cell list for the net. |
  | `fold` | 0 to 1, how far folded. |
  | `test` | `true`: test whether a student net closes. |

  Real problems:

  - `G5_Nets_of_3D_shapes` `ido[0]`: "Circle all the nets that fold to make a cube." Answer: A and C.
    Setup: `{"k":"nets","shape":"cube","test":true}`
  - `G5_Nets_of_3D_shapes` `ido[1]`: "Which 3D shape does this net make?" Answer: a triangular prism.
    Setup: `{"k":"nets","shape":"triangular prism","fold":0}`
- **Modes:** Flat · Folding · Folded · Test · Show answer.
- **Pitfalls:** any 6 squares make a cube; overlapping faces.
- **Relation:** extends `shapes3d` "show net" (the same 3D renderer in tools3d.js).
- **Tests:**
  - The cross-shaped net closes. The 1-4-1 "T" with a wrong flap reports the overlap.

### 4.27 `expression`: Order of operations stepper · rank 27 · follows B

**In one look.** An expression in large type, for example 20 − (3 + 5) × 2. Each "Next" underlines the next thing to do, says why (parentheses first, then × and ÷, then + and −), and writes the result on a new line below.

**Details**

- **For:** 5.OA.A.1-2. Grades 4-5. Est ~110.
- **Concrete → abstract:** an optional picture (bar or array) of what the expression means, e.g. "(8 + 4) × 3" as 3 groups of 8 and 4.
- **Teacher moves:**
  - "What do we do first? The parentheses: 3 + 5 = 8."
  - "Then × 2: 16. Then 20 − 16 = 4."
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `expr` | The expression. |
  | `steps` | `true`: one step at a time. |
  | `model` | `true`: show the picture. |
  | `answer` | The answer. |

  Real problems:

  - `G5_Consolidation_of_arithmetic` `wedo[0]`: "Find the value. 20 − (3 + 5) × 2 =". Answer: 4.
    Setup: `{"k":"expression","expr":"20 − (3 + 5) × 2"}`
  - `G5_Consolidation_of_arithmetic` `ido[0]`: "(8 + 4) × 3 =". Answer: 36.
    Setup: `{"k":"expression","expr":"(8 + 4) × 3","model":true}`
- **Modes:** Step · Model · Show answer.
- **Pitfalls:** working left to right regardless of order; × always before ÷.
- **Relation:** new. Uses `barmodel` and `array` for the picture.
- **Tests:**
  - Step 1 underlines "(3 + 5)". After 3 steps the result is 4. Each line is aligned under the previous one.

### 4.28 `symmetry`: Mirror and symmetry · rank 28 · follows F

**In one look.** A grid with a mirror line. Shade squares on one side and the reflection appears, or students complete it and press Check. In fold mode, a shape folds along a line to show whether the two halves match.

**Details**

- **For:** 4.G.A.3; G1 readiness. Grades 1-5. Est ~90.
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `line` | `"vertical"`, `"horizontal"` or `"diagonal"`. |
  | `cells` | Squares already shaded. |
  | `complete` | `true`: students finish the reflection. |
  | `shape` | Fold mode. |

  Real problems:

  - `G4_Lines_of_symmetry` `ido[0]`: "Draw all the lines of symmetry. Write how many." Answer: 2.
    Setup: `{"k":"symmetry","shape":"rectangle"}`
  - `G1_Lines_of_symmetry_on_shapes` `ido[0]`: "Fold on the line. Do both halves match?" Answer: Yes.
    Setup: `{"k":"symmetry","shape":"heart","line":"vertical"}`
- **Concrete:** folding paper; a mirror.
- **Pitfalls:** a diagonal of a rectangle as a line of symmetry; "2 equal parts means symmetric" (Tiny, `G4_Lines_of_symmetry` `youdo[7]`).
- **Relation:** extends `shapes2d` "symmetry", and shares the fold animation with `paperfold`.
- **Tests:**
  - Folding a rectangle on its diagonal reports "do not match". Folding on its vertical line reports "match".

### 4.29 `linegraph`: Line graph · rank 29 · own pattern (beside `barchart`)

**In one look.** Axes with a scale. Points are plotted from a table (or by the students) and joined with lines. Tap two points to see the change, and read between points ("about what temperature at 11:30?").

**Details**

- **For:** 5.G.A.2, 4.MD readiness. Grades 4-5. Est ~60.
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `xs`, `ys` | The data. |
  | `step` | The y-axis scale. |
  | `xlabel`, `ylabel` | Axis titles. |
  | `plot` | `true`: students plot the points. |
  | `title` | The graph title. |

  Real problems:

  - `G4_Draw_line_graphs` `youdo[3]`: "Draw a line graph of the temperature." Answer: points 24, 27, 30, 33, 35, 34 joined.
  - `G5_Line_graphs` `wedo[3]`: "Draw a line graph of the data on the grid. Draw the axes. Write the axis titles."
    Setup: `{"k":"linegraph","xs":[1,2,3,4,5],"ys":[8,6,7,9,5],"xlabel":"Day","plot":true}`
- **Pitfalls:** an uneven scale; joining points for data that are not continuous; misreading between points.
- **Relation:** a sibling of `barchart` (reuse its axes) and `coordgrid`.
- **Tests:**
  - Plotting snaps to grid intersections. The change between two tapped points equals the difference of their ys.

### 4.30 `thermometer`: Thermometer · rank 30 · follows F

**In one look.** An upright thermometer in °C with a scale. Drag the red liquid to a temperature, read it, and show the change between two readings as a jump, including below zero.

**Details**

- **For:** 2.MD.B.6 readiness and 3.MD readiness (reading scales); negatives as 6.NS readiness (G5 only). Grades 1-5. Est ~50.
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `min`, `max` | The scale's ends. |
  | `step` | The interval. |
  | `value` | The temperature. |
  | `value2` | A second reading, for the change. |
  | `unit` | `"°C"`. |

  Real problems:

  - `G1_Temperature` `ido[0]`: "Read the thermometer. 1 mark = ___ °C. It is ___ °C." Answer: 2; 14 °C.
    Setup: `{"k":"thermometer","min":0,"max":40,"step":2,"value":14}`
  - `G1_Temperature` `ido[2]`: "Color the thermometer to show 30 °C."
    Setup: `{"k":"thermometer","min":0,"max":50,"step":5,"value":"?","answer":30}`
- **Grade rule:** negatives only from G5.
- **Pitfalls:** assuming each mark is 1; reading the wrong end of the liquid.
- **Relation:** a vertical `numberline`. The `scale` dial stays for mass.
- **Tests:**
  - The liquid snaps to steps, and the readout matches.
  - In a G1 lesson, min is never below 0.

### 4.31 `percentgrid`: Percent grid · rank 31 · follows F

**In one look.** A 10 × 10 grid of 100 squares. Shade some squares and read the amount three ways at once: 25% = 25 hundredths = 0.25. Quick buttons give 50%, 25% and 10%.

**Details**

- **For:** 5.NBT readiness, 6.RP.A.3c readiness. The lessons that use it are G4 and G5 (`G4_Equivalent_fractions_decimals_and_percentages`, `G5_Equivalent_fractions_decimals_and_percentages`). Grades 4-5 (the catalogue says 5; G4 lessons use it too). Est ~50.
- **Setup:**

  | Key | Meaning |
  |---|---|
  | `shaded` | Squares shaded. |
  | `show` | `"all"` or `"hidden"`. |

  Real problems:

  - `G5_Equivalent_fractions_decimals_and_percentages` `ido[0]`: "Write the shaded part 3 ways. ___% = ___ hundredths = ___". Answer: 56% = 56 hundredths = 0.56.
    Setup: `{"k":"percentgrid","shaded":56,"show":"hidden"}`
  - `G4_Equivalent_fractions_decimals_and_percentages` `prereq[2]`: "What percentage is shaded?" Answer: 30%.
    Setup: `{"k":"percentgrid","shaded":30,"show":"hidden"}`
- **Pitfalls:** 0.3 read as 3%; percent not understood as "out of 100".
- **Relation:** a variant of `decimalgrid`. It could be built as `decimalgrid` with `percent: true` instead of a new tool (Fable to decide).
- **Tests:**
  - `shaded: 56` gives 56 cells shaded, readouts 56%, 56 hundredths (stacked) and 0.56.
  - The tool is refused below G4.

---

## 5. Notes for the catalogue

These are follow-ups for whoever next edits `tools_catalog.py`. This document changes no code.

1. **Priority field.** `tools_catalog.py` sorts by estimate alone, so `countmat` (#15) and `storymat` (#16) sit below `zoomline` and `pvslide`. If Tim agrees with the order in section 2, set an explicit priority override in the catalogue: model tools first, then the stage 1b starters. Then rerun `python3 tools_catalog.py`.
2. **Grade ranges.**
   - `percentgrid` is used in G4 lessons, so set its grades to "4-5".
   - `fractionofset` is used from K (`K_Find_a_quarter_of_a_quantity`), so set "K-5".
   - `zoomline` and `pvslide` list "3-5": keep them, but they must show no decimals in G3 (whole-number modes only).
3. **New setup keys proposed here.** These are not yet in the catalogue's `setup` strings:
   - `base10`: `column`, `start`, `tray`, `words`
   - `fractionstrips`: `wholes`, `compare`, `ask`; denominators past 12
   - `countmat`: `target`, `pile`, `track`, `start_from`
   - `areamodel`: `write`, `column`
   - `barbuilder`: `start`, `tiny`, `equation`
   - `paperfold`: `refold`
   - `doublenumberline`: `den` on each line, `rule`, `write`
   - `partmat`: `kind: "ten"`, `facts`
   - `storymat`: `start2`, `unknown`, `speak`
   - `arrowcards`: `target`, `blocks`, `ask`
   - `timeline`: `ampm`
   - `partition`: `free`

   Add them to the catalogue and to `TOOLS_SPEC.md` when the tools are built.
4. **Aliases.** When `base10` and `fractionstrips` are built, keep `rod`, `cube`, `flat` and `fractionbar` as keys that open the new tool, so every existing def keeps working.
5. **Real counts.** Rerun `python3 best_tools_report.py` after the best-tools wave (`BESTTOOLS.md`), and reorder ranks 11 to 31 by the real counts.

## Tim's decisions (27 Nov)
1. Ink drawn over a tool belongs to the tool: it moves with it, stays when the tool is reopened, and clears with the tool's Reset or Close.
2. English only: no Arabic speech or labels in the tools.
3. Percent grid is a "percent" mode of the existing decimal grid (toggle tenths / hundredths / percent at the top), not a separate tool.
4. Build order confirmed as listed: base10, fractionstrips, countmat (model tools), then areamodel, barbuilder, paperfold, doublenumberline, partmat, storymat, arrowcards, then the rest.
