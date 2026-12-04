# Tool design system: "Touch + Context" (WY)

Written 27 Nov 2026 (Opus 5.5) on `tool-design` from `drafts-w09` 2e204c8c. Design + prototype only: **no player code was changed** (another helper is editing the tool windows in `lessons/player`). The audit of every tool against this system is in [TOOL_AUDIT.md](TOOL_AUDIT.md). Teaching specs for the planned tools stay in [TOOL_SPECS.md](TOOL_SPECS.md); this document is the interaction and visual system they are built with.

**Tim's decision (27 Nov), verbatim:** "I really like the direct touch and the context actions maybe a mix of both. We will definitely need step by step how to use or help popups too - can we start to redesign all tools in these fashions? Audit and redesign design?"

**Tim's added core requirement (27 Nov):** "one thing with the tenths and tools in general is the need to be able to recolor things like 10 rods, or 10ths pieces etc. or to draw on the tool". Sections 5 and 6.

**Prototype:** `tool-looks/wy.html` (open `tool-looks/index.html`, option **WY · Touch + Context**, marked *Chosen*). Same 3 tools as options W, X, Y, Z (bundles + bucket, decimal grid, number line), rebuilt with the full system: gestures, bubbles with hints, header fields, 👁, Undo, recolour, ink, ? help with Show me, and first-time coach marks. Light and dark. Tested by `tool-looks/test_tool_looks.js` (452 WY checks at 1920×1080 and 1366×768, both themes, no console errors; 1,298 checks for the whole W / X / Y / Z / WY / index suite, all passing).

| Screenshot | Shows |
|---|---|
| `tool-looks/screens/wy-1920-bundles-help.jpg` | ? help popover, step 3 of 7 with its animated demo, Back / Show me / Next |
| `tool-looks/screens/wy-1920-grid-bubble.jpg` | Tap a tenth: bubble with 4 actions, each with its 1-line hint |
| `tool-looks/screens/wy-1366-line-coach.jpg` | First-time coach mark (tip 1 of 3) ringing the number it talks about |
| `tool-looks/screens/wy-1366-dark-bundles.jpg` | Dark theme, a ten's bubble (disabled "Make 1 hundred" explains why on tap) |
| `tool-looks/screens/wy-1920-recolor.jpg` | 0.3 + 0.4: 3 tenths red, 4 blue (🪄 drag), swatch view of the bubble |
| `tool-looks/screens/wy-1366-ink-on-tool.jpg` | ✎ ink bar; a red ring, a highlighter stroke and a pen line drawn on the tool |

---

## 1. Principles

1. **The picture is the tool.** Students act on the picture itself (W): tap, drag, circle, paint. No walls of buttons.
2. **Tap anything to learn what it can do** (Y). A tap opens a small bubble with 2 to 4 actions for exactly that part. The bubble is the discoverable path; the gesture is the fast path. **They always offer the same actions** (parity rule, 2.3).
3. **The values are the header.** Every number the tool shows or is set up with is a field in one header band: "?" until shown, tap to change. Nothing is folded away ("Change numbers" is gone), no pill rows.
4. **Help is built in, not bolted on.** Every tool has a ? (step-by-step, with a ghost finger that shows the gesture), three first-time tips, and a hint on every bubble action. Student words are short and simple (ELL / SPED); teacher tips are separate.
5. **Everything can be coloured and drawn on.** Any meaningful part can be recoloured; the pen writes on the tool and the ink belongs to the tool.
6. **One template.** All 71 tool keys are rebuilt on one shell (section 13), so every tool looks, sounds and behaves the same, and gets help, colour, ink, undo, tests and dark mode for free.

---

## 2. Interaction model

### 2.1 Gestures (the fast path)

One small vocabulary for every tool. A move of more than **12 px** after the finger goes down is a drag; anything less is a tap. **Never** double tap, long press or two-finger gestures (board pens and small hands; TOOL_SPECS 1.3).

| Gesture | Means | Examples |
|---|---|---|
| **Tap** a part | Select it and open its bubble (2.2). Never changes the model on its own. | tap a ten, a tenth, a number, a jump, a counter, a hand of the clock |
| **Drag a part to a zone** | Move it; moving into a neighbouring place regroups | ten → Ones (break), ten → bucket (make 100), one → Tens (make 10), coin → purse, counter → part of the mat |
| **Circle (ring)** around parts | Group them; 10 of a kind regroup at once, fewer open a group bubble (colour them, take them away) | ring 10 ones → 1 ten; ring 4 ones → "4 ones circled" bubble |
| **Paint** (drag across cells) | Shade or fill every cell the finger passes | decimal grid, fraction bar, hundred square, array, area tiles |
| **Drag from A to B** | Make the thing that joins them | number-line jump, ruler measure, bar length, angle arm |
| **Drag a handle** | Change a size or turn | clock hands, angle arm, jug water level, bar end, scale pointer |
| **Tap a "?"** (on the picture or in the header) | Show it | hidden tick, hidden jump size, hidden total |

While dragging, a **ghost label** under the finger says what will happen on release ("Break into 10 ones", "Make 1 hundred"), and the target zone lights up. Releasing where nothing would happen puts the part back.

### 2.2 Context bubbles (the discoverable path)

- **Opens above the finger** (flips below if no room), never over the header band, max width 320 px. One bubble at a time.
- **Title** names the thing in plain words ("1 ten", "This tenth", "Jump +300", "Tens", "4 ones circled").
- **2 to 4 actions**, the most likely first (the *primary*, filled in the accent colour). `Colour ▸` counts as one action and opens the swatch view (section 5).
- **Every action has a 1-line hint** under its label, usually the gesture that does the same ("Or drag it to the Ones"), or what it will do ("Takes the shading off from here on").
- **Stays open and repeats**: tap "Break" again to break another ten, "Add 1 ten" five times for +5. The selection follows (if the part is gone, the bubble acts on its neighbour or closes).
- **Disabled actions stay visible** (dimmed) and explain why on tap, as a toast: "You need 10 ones to make a ten".
- Closes on a tap outside, on Esc, or when the part disappears; closing never redraws, so the tap that closed it still lands.
- Bubbles exist for: **a part** (one ten), **a column / zone** (the Tens), **a group** (after a ring), **the whole** (tap the empty background, optional per tool).

### 2.3 Parity rule (gesture = bubble action)

Every gesture that changes the model must also exist as a bubble action, and every bubble action that has a gesture names it in its hint. The template enforces it: a tool def lists its actions once; gestures call the same action functions. In the prototype:

| Tool | Gesture | Same bubble action (part) |
|---|---|---|
| Bundles | drag a ten to the Ones | **Break into 10 ones** (a ten) |
| Bundles | drag a ten into the bucket | **Make 1 hundred** (a ten, the Tens) |
| Bundles | ring 10 ones | **Make 1 ten** (a one, the Ones) |
| Bundles | drag a hundred to the Tens | **Break into 10 tens** (a hundred, the Hundreds) |
| Bundles | + / − in a column heading | **Add 1 ten / Take 1 ten** (the Tens) |
| Grid | paint across | **Shade up to here** (a tenth / hundredth) |
| Grid | Tenths / Hundredths switch in the header | **Cut into hundredths / Join into tenths** (a part) |
| Number line | drag from 500 to 800 | **Jump here from 500** (a number) |
| Number line | tap the faint next jump | (the next step of the model; Next ▶ in Step mode) |
| All | 🪄 Colour parts (ink bar) | **Colour ▸** (any part) |

### 2.4 Why a tap opens the bubble and does not act

Option W broke a ten on a tap. In WY a tap **selects and opens the bubble**, and the bubble's primary action sits right under the finger: tap, tap = the old one-tap action. Reasons: board pens and small fingers mis-tap; a mis-tap must never break or delete (no tool punishes looking); one meaning of "tap" across all 71 tools is easier for ELL and SPED students and for substitutes; and the tap is how every student discovers the gestures (the hint). Teachers who want the W speed get it from the gestures (drag, ring, paint), which act at once. *Option for later (not in the prototype): a per-tool teacher setting "Quick tap: tap does the main action" (default off).*

**The one exception:** a tap acts at once when it only **adds or toggles with nothing lost** and that *is* the real material's move: filling an empty ten-frame box, raising a finger, sliding a rekenrek bead, adding a tally mark or a line-plot X, turning a number card over. The tool def marks those parts `tapActs: true`; tapping an already filled / raised part opens its bubble as usual (where Take away lives).

### 2.5 Selection and highlight

The tapped part gets a soft accent fill and a 3 px accent outline; a zone gets a 5 px accent outline. A ring selection highlights each caught part. Nothing else on screen changes while a bubble is open.

### 2.6 Feedback and toasts

- One short line at the bottom of the tool, 1.9 s, `role="status"` (read by screen readers), never covers the header.
- **Explains, never scolds.** Say what is needed, in the tool's words: "You need 10 ones to make a ten", "Too many ones to break another ten", "The bucket is full", "Use 2 to 20 equal steps", "That number does not fit", "You are already there".
- **Confirms the maths** after a regroup: "10 ones make 1 ten", "1 hundred makes 10 tens", "Jump +300".
- No red crosses, no scores, no sounds by default (TOOL_SPECS 1.7). A part that cannot move snaps back with a short shake (reduced motion: no shake).

---

## 3. Header band: values as fields

```
[ Hundreds ?  Tens ?  Ones ?  =  Number ? ]                 [mode / range fields] [↶ Undo] [⟲ Start again] [👁 Show answer]
```

- **Every value is a field** (label + a 60 px tall button with the number in 32 px × zoom, Andika). The *answer* field (the one the problem asks for) is wider and bigger (38 px) and comes last after "=".
- **"?" until shown.** A hidden value is a dashed orange "?" box; a tap shows it; a tap on a shown value changes it:
  - big **keypad** (3×4 keys of 60 px, a display, Cancel, OK) for numbers, with "." only where decimals are allowed (G4+);
  - **digit picker** (0 to 9 in one row) for a single digit (hundreds count, place value digit);
  - a 2 to 4 option **choice list** for words (unit, shape, layout).
  - A value that cannot be edited goes back to "?" on a second tap.
  - A number that does not fit is refused with a toast ("How many tens? (0 to 30)" is in the keypad's title, so the limit is visible before typing).
- **One 👁 Show answer toggle** (60 px pill, accent). Show = every "?" in the header and on the picture opens, and the model plays to its end state where the tool has one. **Hide answer goes back exactly** to what was shown before (the class's own reveals are kept).
- **Range and set-up fields** (a number line's "from 0 to 1,000 by 100", a clock's "to" time, a bar's whole) sit at the right of the header as quiet dotted-underline numbers; tap to change with the keypad. They are values too, not settings.
- **A mode switch** (max 3 options, e.g. Tenths / Hundredths, Length / Height) is one segmented control in the header. If a tool has more than 3 modes, the mode is a field with a choice list.
- **↶ Undo** (last 30 moves, all moves including set-up changes and colours) and **⟲ Start again** (back to the problem's own setup; clears colours and the tool's ink; can itself be undone).
- **No collapsed sections, no pill walls.** If a tool seems to need more than ~6 fields, the extra ones are parts of the picture (tap them) or belong to a different mode.
- In a narrow window (tab / docked, < 600 px) the header wraps to 2 rows; Undo / Start again become icon-only (with tooltips and aria-labels).

### 3.1 Steppers (+ / −): when, and only when

Small round 56 px +/− steppers are allowed **only** where all of these hold:

1. adding or taking away **one unit of a place / group** is itself the maths move (place value columns, counters on a frame, dice count, groups in equal groups, beads), **and**
2. the stepper sits **on the picture's own heading** for that place (not in a toolbar), **and**
3. there is at most **one pair per heading**.

Never for set-up values (use the field), never for mode, never more than one pair per column. In the docked tab the heading word hides and only the pair stays.

---

## 4. Window chrome

```
[icon] Title ............................................  ( ? )  ✎  💬  A−  A+  ⫿  ✕
```

| Control | Behaviour |
|---|---|
| **icon + title** | The tool's name only ("Hundreds, tens and ones"), never an instruction (today's titles carry "tap a bundle to break it": that text moves into the help). Drag the title bar to move / dock (A+ deck). |
| **?** | Help popover (section 6). Accent ring so it is always findable. First in the row. |
| **✎** | Draw on this tool (section 5.2). Pressed = ink mode. |
| **💬** | Feedback to the team: free text + the tool key, the lesson, the problem and the tool state (TOOL_SPECS 1.7). |
| **A− / A+** | Zoom the tool's type and controls (×0.7 to ×1.45, steps of 0.15); the picture re-fits. Remembered per tool. |
| **⫿ dock** | Dock to the deck / undock to the stage (A+: tab ↔ band / split / overlay). |
| **✕** | Close. Keeps the tool's values for this problem (re-opening brings them back), **clears its ink** (Tim). |

All 56 × 56 px or more, round hover, ✕ turns red on hover. The bar is 64 px tall. Every control has a `title` and `aria-label`.

---

## 5. Recolour and ink (Tim's core requirement)

### 5.1 Recolour any part

**What can be coloured:** every *meaningful part* a tool draws: a stick or ten bundle or hundred, a cube or rod or flat, a counter, a tenth strip or hundredth square, a fraction piece, a bar segment, a bead, a coin or note, a jump arc, a number on the line, a tick, a shape, a face, a tally group, a bar of a bar graph, a cell of a table. Background, text and controls are never coloured.

**Palette:** the player's magic-colour palette (`lessons/player/magic.js` COLORS): Red #E53935, Orange #FB8C00, Yellow #FDD835, Green #43A047, Blue #1E88E5, Pink #D81B60, plus **No colour**. The same 6 in light and dark (they are fills on the material, not UI). Colour is never the only signal: the readout and words still carry the meaning.

**Two ways in (same result):**

1. **Bubble → Colour ▸** on any part: the bubble turns into 6 big 56 px swatches + No colour + Back. The current colour is ringed. A zone bubble offers **Colour them all**, a group bubble (after a ring) **Colour them**.
2. **🪄 Colour parts** in the ink bar (and the player's own 🪄 magic pen over a tool): tap a part to colour it in the ink colour (tap again with the same colour to clear), or **drag across parts** to colour them all (0.3 + 0.4 in two strokes).

**Stable part ids.** Each part has an id that does not change on redraw: `t3` (the 4th ten), `o17`, `c37` (hundredth 37 of a grid), `u2` (tenth strip 2), `j0` (first jump), `v300` (the number 300). Colours are stored on the model by id and re-applied after every render, so a colour **survives redraws, zoom, docking, theme changes and value changes where the part still exists**:

- **Colour follows the material.** Break a red ten → 10 red ones. Ring 10 ones of one colour → a ten of that colour (mixed colours → no colour). Tenths cut into hundredths keep their colour on each hundredth; hundredths joined into tenths keep a tenth's colour if all 10 agree, otherwise the hundredths show inside the strip.
- Taking a part away drops its colour; adding a part adds an uncoloured one; setting a count by keypad keeps the colours of the parts that remain.
- Colours are part of the state: in Undo, saved with the problem's tool state, cleared by Start again.
- **Player magic pen API** (for `magic.js`): every tool exposes `tool.partAt(el) → id|null`, `tool.getColour(id)`, `tool.setColour(id, colour|null)`. The magic pen over a tool window calls these instead of painting the SVG node, so the colour belongs to the tool and survives redraws (today magic.js paints the smallest SVG shape under the finger, which the next tool redraw wipes).

### 5.2 Draw on the tool (✎)

- **✎ in the title bar** toggles ink mode for that tool. In ink mode the header band is replaced by the **ink bar**: Pen · Highlighter · Eraser · 🪄 Colour parts · colour (ink black + the 6 colours) · Clear · **Done**. Done (or ✎ again) returns to pointer mode.
- **Pen mode = draw, pointer mode = interact.** In ink mode the picture takes strokes, not gestures; the column-heading steppers and the title bar still work. The player's own pen / highlighter / eraser, when active over a tool window, behaves the same (its strokes go to the tool's ink, not the slide).
- **The ink belongs to the tool** (Tim): it is stored in the tool state in the **drawing's own units** (the SVG viewBox), so it **moves with the window, scales with resize and A+/A−, and stays on the right sticks when the drawing grows**. It is **kept** when the tool goes back into its tab, when another tool is shown and when it is re-opened on the same problem (and after a page refresh, with the rest of the state); it is **cleared by Start again and by ✕ Close**.
- Eraser removes whole strokes it touches. Clear removes all the tool's ink (toast "Ink cleared"). The ink tool and colour are remembered per device.
- Strokes are 6 units (pen) and 28 units at 35% (highlighter), round caps; pen black is `--ink`, so it reads in both themes.

---

## 6. Help system

All help text lives **in each tool's def** (13.4) and is rendered by **one shared help component**, so every tool's help looks the same and is written in one place.

### 6.1 "?" How to use (popover)

- Opens under the ? button, 480 px wide, `role="dialog"`. Two tabs: **For students** and **For the teacher**.
- **For students: 3 to 7 steps**, one at a time:
  - a **tiny animated demo** (a 320×150 SVG loop, 2.6 s: the finger taps, drags, rings or paints a sketch of the tool; a still picture when "reduce motion" is on);
  - the **step words** in 23 px, with a big step number;
  - **Back · Show me · Next** (60 px; Next becomes Done on the last step), dots and "Step 3 of 7".
- **Show me** closes the popover and **plays the step's gesture on the real tool**: a ghost hand (64 px, white with a blue edge) moves along the real path (from the real ten to the real Ones column), a dotted trail shows the path, and a toast says the step. It does **not** change the tool. When it ends, the popover comes back at the same step. Reduced motion: the hand jumps to the end points in 0.5 s.
- **For the teacher:** 3 to 6 short teaching tips (what to ask, when to hide what, how to use colour), and **Show the first-time tips again**.
- **Student words** follow the word bank (WORDBANK.md): present tense, imperative, ≤ 15 words, one action per step, the tool's own nouns (ten, ones, bucket, tenth, jump), no idioms. "Tap a ? to see the number. Tap the number to change it."

### 6.2 First-time coach marks

- The first time a tool opens **on this device**, up to **3 tips** appear **one at a time**: a dark card next to the thing it talks about, with a pulsing accent ring around that thing, "Tip 1 of 3", **Skip tips** and **Next tip ✓ / Got it ✓** (56 px).
- Order: (1) the main tap ("Tap a ten to see what you can do"), (2) the main gesture ("Fast way: draw a ring around 10 ones"), (3) "Stuck? Tap ? any time".
- They never block the tool (the rest of the window still works) and never cover their target. They close when the tool closes.
- **Remembered per tool** (`localStorage` key `awsajPlayer:coach:<tool>`; prototype `wy:coach:<tool>`). Reset per tool from the help's teacher tab, and for all tools in **Settings → "Show the tool tips again"**. Settings also has **"Tool tips: on / off"** (off for a substitute who has seen them).

### 6.3 Hints in every bubble

Each bubble action has a 1-line hint (14 px, muted): the gesture that does the same, or the effect. These hints are the main way students learn the fast path, so they are written with the same rules as the help steps.

### 6.4 Teacher words vs student words

| Where | Audience | Style |
|---|---|---|
| Help steps (`say`), coach marks, bubble labels and hints, toasts, field labels | **students** (on the board) | word-bank words, ≤ 15 words, US spelling, no maths tricks, Arabic key word optional later |
| Help teacher tab (`tips`), 💬 feedback, Settings | **teacher** | full sentences, the teaching move and the why |

---

## 7. Sizes, type, tokens, motion, accessibility

### 7.1 Sizes and type (the tool is drawn 1:1, never transform-scaled)

| Item | Size |
|---|---|
| Every button, field, swatch, stepper, key | **≥ 56 × 56 px** (checked by the tests); primary buttons 60 px; ≥ 8 px apart |
| Draggable parts | hit area ≥ 56 px even when drawn smaller (the ones' hit rects are 24 × 124 drawing units ≈ 60 px tall on a 1366 board) |
| Value numbers | 32 px × zoom (answer field 38 px), Andika 700 |
| Field labels | 17 px × zoom, Lexend, muted |
| Bubble labels / hints | 17 px bold / 14 px |
| Help step words | 23 px |
| Toasts | 17 px |

TOOL_SPECS 1.3 asks 64 px targets and 48 px key numbers *on the 1920 board*; at 1920 the deck tab is ~560 px wide, so 56/32 px is the floor and A+ (×1.45) reaches 46 px numbers and 81 px targets. *Recommendation:* open tools at A+ ×1.15 on 1920 screens by default (remembered per tool).

### 7.2 Tokens (light / dark)

From `tool-looks/shared/base.css` (the deck mockup uses the same values): `--bg --win --win2 --ink --muted --line --accent --accent-ink --accent-soft --good --bad --q --q-soft`, material tokens `--stick --band10 --band100 --pail* --grid-* --nl-* --jump*`, and fonts `--ui` (Lexend) / `--num` (Andika). Dark mode redefines every token on `:root[data-theme="dark"]`; tools never hard-code a UI colour (only the 6 part colours are fixed). WY adds `--wy-go` / `--wy-go-ink` and darkens the light "?" orange (below).

**Contrast (AA), measured:** ink on window 14.5:1 (dark 14.0), muted 5.7:1 (dark 7.0), accent buttons 5.1:1 (dark 6.4). Two misses in base.css are fixed in WY: the light "?" orange #d9731a on its soft fill was **2.99:1** → #b45f0e (4.2:1, large bold text); white on the dark green was **2.2:1** → dark ink on green. The player's tokens must take the same fixes.

### 7.3 Motion

UI (bubble, keypad, toast, coach card) 150 to 250 ms rise; regroup / new parts 380 ms pop; model animations 300 to 700 ms (TOOL_SPECS 1.3); demo loops 2.6 s; Show me 1.4 to 2 s. `prefers-reduced-motion` (and the player's own setting): no pop, no pulse, static demos, Show me jumps. Nothing moves on its own.

### 7.4 Accessibility

- **Keyboard:** Tab reaches the title bar, the header fields and **every tappable part** (`tabindex=0`, `role=button`, `aria-label` "1 ten", "Tenth 3", "Number 300", "Jump 2"); **Enter / Space** opens its bubble (focus moves into it); Esc closes any popover; keypad takes digits, ".", Backspace, Enter.
- Popovers have roles (`menu` / `menuitem`, `dialog`), toasts `role=status`, coach cards `aria-live=polite`; hidden values read "Tens, hidden, tap to show".
- Colour is never the only signal; every coloured part keeps its outline; focus ring 3 px accent.
- Works with A+ up to ×1.45 without clipping (the header wraps, the picture re-fits).

---

## 8. Loading values and remembering

| Source (first wins) | What |
|---|---|
| 1. The problem's setup `{"k": key, ...}` (`_gd(best=...)`, support card, `tools=[...]`) | the model's start state, which values are "?" (`answer` / `answers`), mode, range. Tim: "you pull it up and it automatically has the problem in it". |
| 2. The saved state for this lesson + problem + tool | the class's moves, reveals, colours and ink, if the tool was used on this problem before (TOOL_SPECS 1.2). |
| 3. Per-tool preferences (device) | zoom (A±), placement / edge / size (A+ deck), ink tool and colour, last free-mode setup (e.g. grid tenths/hundredths, line range when opened from the Tools menu), coach marks done. |
| 4. Defaults in the tool def | free mode. |

Unknown keys are ignored; anything the tool cannot draw opens free mode with a short note (never an error). Start again = back to source 1 (or 4). Grades gate features (no decimals before G4; money rules) from `LESSON.grade`.

---

## 9. Placement in the A+ tabbed deck

The tool def declares its catalogue `place` (`tab | band | split | overlay`, as in `mockups/build_content.py` and `mockups/shared/a2.js`); the teacher can move it (remembered per tool). The same tool adapts:

| Place | Size | WY layout |
|---|---|---|
| **tab** (in the side deck, ~460 to 600 px wide) | compact, upright tools: bundles, grid, ten frame, clock, dice | header wraps to 2 rows; heading words and button labels hide; bubbles and help float over the stage (fixed, never clipped by the deck) |
| **band** (full stage width, ~30% height) | wide tools: number line, fraction bar, bar model, rekenrek, number track | header is one row; picture fills the width; bubbles open above the band onto the stage edge |
| **split** (half the stage) | workspaces: base-ten mat, money, story mat, sorter, gridmap | as the full window |
| **overlay** (see-through layer on the problem) | ruler, protractor, grid paper, (ink) | no window background; a floating title pill with ?, ✎, ✕; header fields only on tap of the pill |

Help popovers, coach marks, keypads and bubbles are positioned in the viewport, so they work the same in every place. One tool holds the stage at a time (A+ rule); the problem always stays visible.

---

## 10. Tool template API (every tool is built the same way)

### 10.1 The shell provides

Window chrome (4), header band (3), bubble + swatches (2.2, 5.1), ink layer and ink bar (5.2), help popover + Show me + coach marks (6), keypad / digit picker / choice list, toasts, undo stack, state save / load (8), keyboard focus on parts (7.4), theme, zoom, placement hooks (9), and the player's magic-pen bridge (5.1). A tool never draws its own buttons for these.

### 10.2 A tool def

```js
AwsajTool.define({
  key: 'bundles', aliases: [], title: 'Hundreds, tens and ones', icon: '🥢',
  place: 'tab', grades: 'K-3', headH: 84,                       // headH: room for part headings (steppers)

  // ---- model: plain data, JSON-safe; the shell snapshots it for undo / save
  init(cfg, ctx) { return { h: 2, t: 6, o: 10, rev: {}, all: false, col: { h: [], t: [], o: [] } }; },
  reset(s) {},                                                  // back to s.start (the shell keeps s.start)
  read(s) { return [{ k: 't', label: 'Tens', val: '6' }, /* ... */ { k: 'n', label: 'Number', val: '270', big: true }]; },
  edit: { t: s => ({ title: 'How many tens? (0 to 30)', value: s.t, ok: n => n <= 30 && set(s, 't', n) }) },
  settings: { /* range fields, same shape as edit */ },
  extras(ctx) { return '<segmented mode control html>'; },     // optional header extras (max one mode switch)
  answer(s) {},                                                 // optional: play to the end state on 👁

  // ---- picture
  draw(ctx) {},                                                 // render the SVG into ctx.v.box; apply colours by id
  parts: '.it',                                                 // CSS selector of tappable parts (keyboard + magic pen)
  part(ctx, el) { return 't3'; },                               // element -> stable part id (or null)
  partLabel(ctx, el) { return '1 ten'; },
  getCol(s, id) {}, setCol(s, id, colour) {},                   // recolour by id

  // ---- actions (shared by gestures and bubbles: the parity rule)
  actions: { brk(ctx, part) {}, make(ctx, part) {}, add(ctx, zone, d) {} },
  bubble(ctx, part) { return { title: '1 ten', acts: [
    { id: 'brk', ic: 'brk', label: 'Break into 10 ones', hint: 'Or drag it to the Ones', pri: true, run: () => {} },
    { id: 'col', ic: 'palette', label: 'Colour', hint: 'Colour this ten', colour: { get() {}, set(c) {} } },
    { id: 'take', ic: 'minus', label: 'Take it away', dis: false, why: 'That column is empty', run: () => {} }] }; },
  gestures: [                                                   // declarative where possible; mount(ctx) for custom ones
    { kind: 'drag', from: '.it[data-it=t]', toZone: 'o', run: 'brk', ghost: 'Break into 10 ones' },
    { kind: 'ring', in: 'o', min: 10, run: 'make', fewer: 'group' },
    { kind: 'paint', over: '[data-u]', run: 'shadeTo' },
    { kind: 'fromTo', between: '[data-tick]', run: 'jump' }],
  steppers: { h: true, t: true, o: true },                      // column-heading +/- (3.1)

  // ---- help (one shared component renders all of it)
  help: [{ say: 'Drag a ten to the Ones. It breaks into 10 ones.', demo: 'drag', show: ctx => ({ pts: [[x, y], [x2, y2]] }) } /* 3-7 */],
  tips: ['Ask "How many ones are in 1 ten?" before you break a ten.' /* 3-6, teacher */],
  coach: [{ at: ctx => rect, say: 'Tap a ten to see what you can do.', side: 'right' } /* max 3 */],

  // ---- remember (device, per tool) and toasts
  remember: ['zoom', 'place', 'mode'],
  why(s, op, part) { return 'You need 10 ones to make a ten'; },
});
```

`ctx` (one per open tool window) gives `ctx.s` (state), `ctx.act(fn)` (snapshot → run → redraw; a `false` return drops the snapshot), `ctx.undo()`, `ctx.reset()`, `ctx.draw()`, `ctx.toast(msg)`, `ctx.bubble(at, specFn)`, `ctx.svg()`, `ctx.toScreen(x, y)` (drawing units → screen, for help / coach targets), `ctx.sel` (the highlighted part).

The prototype `tool-looks/wy.js` implements this shape: `shell()` is the shell, and `bundles`, `grid`, `line` are three tool defs (gestures there are hand-written in `mount(ctx)`, the declarative `gestures` list is the target for the player build).

### 10.3 Every tool's acceptance tests (added to TOOL_SPECS 1.8)

From one shared Playwright helper, per tool: opens with the problem's values; every gesture and its bubble action give the same state (parity); every bubble action has a hint; disabled actions toast a reason; header "?" → shown → keypad; 👁 show / hide restores; Undo; Start again; recolour by bubble and by 🪄 survives a redraw and a value change; ink: draws without changing the state, scales with A+, kept on re-open, cleared by ✕; help: every step has words, a demo and a Show me target; coach marks: one at a time, remembered, reset; ≥ 56 px targets inside the window at 1920 and 1366, light and dark; no console errors.

---

## 11. Migration (what the next helper builds)

1. **Shell in the player**: `lessons/player/tool.js` + `tool.css` with the 10.1 parts (from `tool-looks/wy.js` / `wy.css`), registered next to `AwsajTools.open` so a tool can be moved over one key at a time. Keys stay the same, so every `best` keeps working.
2. **Token fixes** (7.2) in the player's tool tokens; tools drawn 1:1 (no `transform: scale`), fixing the 15 px ✕ (TOOLS_INVENTORY).
3. **magic.js bridge** (5.1) and the player pen routing into the tool's ink (5.2).
4. **Wave 1 tools** (TOOL_AUDIT.md, rollout plan), then the rest; aliases become cfg presets of their base tool.
5. **Planned tools** (43) are built directly as tool defs (TOOL_AUDIT.md, planned list).
