# simplify-player: STATUS

Brief: `handoff/subsessions/simplify-player.md`. Tim's decisions: `handoff/SPED_ELL_DECISIONS.md`, "Simplify" items 2, 3, 6, 9.
Branch `simplify-player` (off main, with `origin/tools-frame` merged in).

## Done
1. **Toolbar (item 3)**: `lessons/player/simplebar.js` + `simplebar.css` (loaded at the end of `player.js`).
   - 7 big labeled buttons: Back, Next, Pen, Eraser, Show answer, Tools, More. Same bar in both layouts (A+, the default,
     and classic); it sits over the old bar's room, and the old bar stays in the page, hidden. Each new button presses the
     old one, so every function and keyboard shortcut is unchanged (P, H, E, Esc, A, N, G, K, X, S, F, arrows, Ctrl+Z, [ ]).
   - Pen and Eraser: tap again for the pointer. Show answer is greyed on slides with no answer; it reads "Hide answer" when shown.
   - More: one grouped menu. Writing (Pointer, Highlight, Color and size with the 4 colors and 3 sizes, Undo, Clear,
     Magic color, Magic answer); Lesson (Student sheet / Back to slides, Last problem, Next problem, Show problem big,
     Teacher notes, Guide, Extra Practice, No writing access, Answer cards, Lesson menu and Tidy tools in A+);
     Other (Full screen, Print, Open the PDF, Settings, Feedback). Items that do not apply right now are greyed.
   - Pin: the pin on each More item puts it on the bar (dashed border), remembered on this device
     (`localStorage awsajPlayer:barPins`). "Reset toolbar" at the foot of More puts back the 7.
   - Escape hatch: `?bar=full` shows the old bar again (remembered); `?bar=simple` turns the new one back on.
     Automated test browsers keep the old bar unless the URL asks for `?bar=simple`, so the older suites are unchanged.
   - Fits 1366 px with room for about 4 pins; past that the pinned buttons drop their words.
   - Screenshots: `handoff/simplify-player/03-toolbar-<pk4|g3>-<aplus|classic>-<before|after|after-more>.png`.
   - Test: `lessons/_kit/handoff/team/tests/simplify_bar_test.js` (both layouts, 3 lessons).

## Left
2. Guide (item 2): in progress.
3. Stems (item 9).
4. Part bar (item 6): WAITING for Tim's choice of the 3 mockups (coordinator sends it).

## Tests (step 1)
See the table at the end (updated after each step).

## Questions for Tim
- None yet.
