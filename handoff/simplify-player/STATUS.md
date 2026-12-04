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
   - Fix (coordinator): the A+ top bar is now Back, the lesson title and Print (No writing access goes up there when a
     teacher pins it). Answer, Extra, Full screen, Lesson and Settings are in More.
3. **Stems (item 9)**: `lessons/player/stems.js` + `stems.css`. "I can" (the lesson's own line from its Title slide) under
   the title bar; "Say it" strip at the bottom: "I know ___ because ___." plus this problem's ELL frame from the Guide
   (only a frame with a blank, so it never gives the answer). One layer over the slide (taps go through to the pens).
   The slide's fill area leaves their room through CSS variables (fillSlide is untouched), so the problem still fills
   the rest, large and centered (test: at least 60% of its size without stems, centered, never touching the stems).
   Grid slides (warm-up, check, exit boxes) get no stems. More > Stems hides or shows them (localStorage awsajPlayer:stems).
   Test `simplify_stems_test.js`. Screenshots `09-stems-<pk4|g3>-<aplus|classic>-<before|after>.png`.
4. **Part bar (item 6, Tim's option B)**: `lessons/player/partbar.js` + `partbar.css`, in the top bar so the slide keeps
   its full size. LESSON track Warm-up, I Do, We Do, You Do, Exit (Check folded into Warm-up, Learn into I Do; no dots
   for the Title and Extra Practice), a dot per slide (done filled, current ringed, "slide k of n"); tap a part or a dot to
   go there. Pills Homework, Practice, Assessment (Assessment only when parts.json says today: "Today · 5 slides"), each
   opening the paper player (lessons/paper/?src=<levels.core>&back=lessons/<slug>/). Decks from LESSON.partsNav or
   lessons/papers/<slug>/parts.json (format agreed with the papers session); no deck = "coming". The warm-up paper is a
   small paper icon on the Warm-up part. It replaces Contents (classic button and the A+ Contents tab).
   Test `simplify_partbar_test.js`. Screenshots `06-partbar-<pk4|g3>-<aplus|classic>-<before|after>.png` (after = with a
   sample parts.json: Homework 15 slides, Assessment today).

5. **Teacher screen, layout A "Coach panel" (Tim's choice) + pacing timer**: `lessons/player/coach.js` + `coach.css`, on the
   A+ layout with the simple toolbar. Top bar Back, title (centered), Print; the part bar in its own row under it; slide left,
   Guide panel right. Resizable: drag the panel's edge, the slide refits (A+ deck edge). Collapsible: the Guide folds to a
   rail (one tap back), the toolbar folds to a "Buttons" handle (one tap back). No Contents, breadcrumb or toolbar counter.
   Pacing timer at the foot of the Guide panel: this part ("We Do 5:48 of 10 min", a bar) and the lesson ("Lesson 24:10 of
   45 min"), gently On time / N min ahead / N min behind (after the first minute), Pause, Plan (parts on/off and minutes,
   defaults per grade: PK4 25 min, K 30, G1-G2 40, G3-G5 45; Defaults; Restart the clock), folds to one line.
   Remembered: plan, folds, toolbar (localStorage awsajPlayer:coach); the clock per lesson for the day. `aplus.js`: HDR/BAR
   became adjustable (`AwsajAplus.frame(hdr, bar)`), nothing else changed there.
   Test `simplify_coach_test.js` (97 passed). Screenshots `10-coach-<pk4|g3>-<1366|1920>-<open|wider|folded|plan>.png`.

## Left
2. Guide (item 2) with Tim's supports design C (tools at the top, SAY / ASK / LOOK FOR, No writing access switch,
   one line per group from Class setup, More fold): in progress.

## Tests (step 1)
See the table at the end (updated after each step).

## Questions for Tim
- Grid slides (warm-up, check, exit boxes): no room for the Say it strip without shrinking the boxes. I recommend no
  stems there (they stay on Learn, I Do, We Do, You Do).
- Practice pill: shows "coming" until the Regenerate pilot gives each lesson a Practice deck. OK?
