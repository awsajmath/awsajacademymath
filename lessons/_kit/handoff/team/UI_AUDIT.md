# UI audit: buttons and controls across the tools and the player chrome

Tim (28 Nov): "some of the button visuals are subpar — this is across the tools and UI; these all need audited and fixed
where not good". His example: Picture counters docked in a narrow A+ tab — a faint, empty-looking 💬, outline-only icon
buttons that look disabled, a tiny "Tray" label, mixed emoji and text glyphs, buttons with no words, mixed sizes.
Later the same day: "the hands need redesigned … they need to look nice" (the Fingers tool).

Scope: every tool on the Touch + Context kit (`lessons/player/tk/*`), the kit window chrome in both layouts (A+ deck tab,
A+ floating window, classic floating / docked window), the A+ deck tab bar and bottom bar, the classic dock buttons, the
kit's popups (bubble, keypad, choice list, help, coach marks, ink bar). Not the ⚙ settings sheet, the ≡ / ▾ Lesson menu
or the lesson list (branch menus-a).

## Rubric (base: fable/RUBRIC.md dimensions K and A, TOOL_DESIGN.md 7)

Each control is scored pass / fail on each line, in light and dark.

| # | Check | Pass |
|---|---|---|
| R1 | Icon stroke and contrast | one SVG icon set (`AwsajTK.icon`, 24 px, stroke 2.4); icon vs its own button fill ≥ 3:1 |
| R2 | Text contrast | ≥ 4.5:1 (≥ 3:1 for bold ≥ 18.66 px or ≥ 24 px) |
| R3 | States | a plain button is a soft **filled** chip (`--btn`, with `--btn-line` edge) — never outline-only; only `disabled` looks faint (opacity .38); pressed / on = accent fill + accent-ink; the primary action (Show answer) = accent fill |
| R4 | Target | ≥ 56 px; ≥ 44 px only in title bars (A+ tool title bar, deck tab bar) where that size is established |
| R5 | Words | icon + word wherever space allows; under 600 px the word sits under the icon at 13 px; words hide only under 360 px (a very thin window) |
| R6 | One icon set | no text glyphs or emoji standing in for icons in the chrome (⤢ ⤡ ⇱ ⇲ ▾ ⊟ ✕ ⧉ ◫ 🔍 ⇆ 💬 A− A+ ▶ ▮▮ ◯◯); emoji stay only as a tool's identity icon in its title / tab |
| R7 | Labels | every label ≥ 13 px at the size it is drawn (SVG labels scaled down in a narrow tab count at their drawn size) |
| R8 | Shape | radius 12–16 px for chips, 28–30 px for the round primary; gaps 3–8 px |
| R9 | Fit | nothing clipped or overlapping in a 448 px A+ tab |
| R10 | Focus | a visible focus ring (`.wy :focus-visible`: 3 px accent outline) |

## Findings (before) and fixes

Contact sheets: `qa/ui_audit/` (before_*.jpg / after_*.jpg). Automated check: `tests/ui_audit_test.js`
(54 tools × A+ tab / A+ float / classic × light / dark, plus the popups): **before 338 of 346 checks failed, after 0**.

| Area | Before | Fix |
|---|---|---|
| Kit title bar (all tools, both layouts) | 💬, A−, A+, ✕ were text / emoji; ⤢ ⇱ ⇲ (A+), ◫ ⧉ 🔍 ⇆ (classic dock) were Unicode arrows that render thin and grey; icons in `--muted` on no fill, so they read as disabled; the ? had a heavy 3 px ring, the rest nothing (R1 R3 R6) | one SVG set: `chat textsm textlg grow shrink popout popin side float zoom swap close`; every title-bar button is a filled chip in ink; ? = accent-soft fill with a 2 px accent edge; pressed (✎ drawing, Side by side, Zoom on) = accent fill |
| A+ deck: Show answer, pressed segments | `html.aplus .ap-ui button{color:inherit}` beat the kit's button colours: Show answer and every pressed segment were ink on blue, **2.86:1** (R2) | the A+ rule is wrapped in `:where()`, so a tool's own colours win |
| Undo / Start again / ink bar | outline-only (white on white, 1 px grey line) and wordless under 1700 px (`.compact`) and in every A+ tab (R3 R5) | filled chips; words always; in a narrow window the word sits under the icon at 13 px |
| Show answer in a narrow tab | a blue circle with no word (R5) | "Show answer" under the eye; "Hide answer" state = chip with an accent edge |
| Resize handle | ⇲ text (R6) | `grip` icon |
| Classic dock column (~400 px) | the title bar wrapped onto 3 rows | 44 px title-bar chips in two rows (title + ? ✎, then the window buttons); the yellow "on" ring of Side by side replaced by the accent fill |
| A+ deck tab bar | ⊟ ▾ ⟩ and the tab's ⤢ ✕ as text glyphs (R6) | `two down fwd grow close` icons |
| A+ bottom bar | ↶ Undo, ⇲ Tidy, 💬 Feedback as text / emoji; "Tidy" at 10 px (R6 R7) | `undo popin chat` icons; "Tidy" 12 px (the 13 px rule needs a taller bar: left) |
| Objects (Picture counters) | "Tray" drawn at 20 of 840 units = ~10 px in a tab; "◯ ◯ Hoops" text glyphs (R6 R7) | "Tray" 30 units, bold; `hoops` icon + word |
| Coins | "Bank" ~10 px in a tab (R7) | 30 units, bold |
| Compare / Rule table / Grid map / Turns / Fraction bar | "▮▮ Towers", "Next ▶", "▶", "▶ Show the turn", bare "½ on" text in toolbar buttons (R5 R6) | `towers` / `next` / `play` icons + words in spans |
| Keypad | "OK ✓" glyph (R6) | `check` icon |
| Fingers | flat rectangles: square palm, straight bars, a 3 px near-black outline (Tim: "need to look nice") | redrawn (two passes): a shaped palm with a thumb mound, palm lines and a sleeve cuff with a soft shadow; tapered fingers fanned out, each with a nail, two joint creases and a highlight; the thumb grows out of the thumb mound at an angle; curled fingers fold over the top of the palm with a middle-joint crease, and a folded thumb lies across the palm with its nail showing; warm brown outline; the right hand is the left mirrored. Same taps, parts, colours and hit areas (tools_w2 fingers gestures: 122 / 122) |

## Left (not done here)

- The A+ bottom bar's TEACH pens (👆 ✏️ 🖍️ 🧽 🪄 ✨) and 🧰 stay emoji: they are the pens' identity and that bar is shared
  with the menus work; a matching SVG pen set would be its own small task.
- The classic player's top bar and the old (non-kit) tools keep their own chrome (they are the fallback with
  ⚙ New tools off).
- "Tidy" under its icon is 12 px; 13 px needs the bottom bar 4 px taller.
- An active A+ tool tab shows its ⤢ and ✕ (44 px each), so a long tool name is cut short in a narrow deck.
