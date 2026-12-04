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
   Grid slides (warm-up, check, exit boxes) get no stems.
   Two switches (Tim): More > "I can" line (on by default) and More > "Say it" strip (on by default when My class has the
   ELL group, awsaj_class.groups includes "ell", else off); once the teacher sets one it is remembered
   (localStorage awsajPlayer:stemsIcan / stemsSay); both can be pinned to the toolbar. Turning one off gives its room back
   to the problem. Screenshots `09-stems-<pk4|g3>-more-two-switches.png`, `09-stems-<pk4|g3>-ican-on-sayit-off.png`.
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
   Test `simplify_coach_test.js` (125 passed). Screenshots `10-coach-<pk4|g3>-<1366|1920>-<open|wider|folded|plan|thin>.png`.
   - Update (Tim): the top folds to one thin strip (Back, the part track, the timer chip; one tap expands; remembered).
   - Update (Tim): the pacing timer is a small chip at the top right, left of Print ("We Do 5:48 / 10" with a thin line,
     gently green / blue / amber for on time / ahead / behind); a tap opens a popover with the lesson total, the pace,
     Pause and Plan. It stays in the thin strip. The timer block is gone from the Guide panel.
   - "I can" now comes from the lesson's objective (studentIntro), not the Title slide: 0 real contradictions left
     (was 3 slides in pk-compare-mass and 1 in pk-compare-amounts). Report: `ican_check.md`.

2. **Guide (item 2) + supports option C** (merged from the Guide agent, commit 0826e4a05): `lessons/player/guide3.js` +
   `guide3.css`. Top to bottom: best tool buttons; SAY / ASK / LOOK FOR (from `lessons/guide3/<slug>.json` first, field by
   field, else built from the lesson's notes); Supports: No writing access switch (off -> hides into Settings with a note,
   remembered), "Your groups: ... (change)" (awsaj_class.groups picker + Class setup link) and one ELL / Tier 2-3 line;
   "More help" holding ALL the original Guide D wording for the slide, unchanged, in the same order; every part pinnable
   (awsajPlayer:guidePins); Whole guide unchanged. The A+ "Additional supports" tab and support pills are hidden.
   Counts: `guide_counts.md` (PK4 + G3, 254 lessons: with guide3 nothing missing; notes-only fallback: no ASK 43.6%,
   no mistake 2.0%). Screenshots `02-guide-*.png` incl. `02-guide-g3-aplus-after-more-pinned.png` (More open, Point and
   Steps pinned). Test `simplify_guide_test.js` 96/0.

## Not done / next
- Guide: on slides with several problems the guide3 lines are per slide, so SAY / ASK / LOOK FOR do not change with the
  picked problem (only the box name does). The No writing access switch shows / hides itself; it does not change the
  board. At 1366x768 the supports sit partly below the fold (the panel scrolls). guide_counts.md covers PK4 + G3 fully,
  other grades only a 40-lesson sample.
- Remember the Guide panel width across lessons (A+ keeps it per lesson).

## Test results (4 Dec, after merging origin/main with assessment-player, and the Guide)
| Suite | Result | Note |
|---|---|---|
| menus_test | 110 / 0 | |
| tools_touch_test | 2216 / 0 | |
| tools_aplus_test | 256 / 0 | |
| guide_tabs_test | 660 / 0 | rewritten for option C: tools on top, SAY / ASK / LOOK FOR, Supports with groups, More help shows every part of the note, pins, no pills or tab, print unchanged |
| simplify_bar / stems / partbar / coach / guide | 330/0, 638/0, 271/0, 125/0, 96/0 | partbar test: in A+ the part bar is in the Coach row under the top bar |
| aplus_test | fails | the Guide's options and (change) buttons were under 44 px (647 "small targets" lines): fixed (44 x 44), re-checked on pk-1-more and g1-count-on-to-120. The rest are tool placement from tools-frame (tabs and split, number line as a band, base-ten split, objects band, crash after "slides") and "gaps g2-hundreds" (main crashes on g2-hundreds too). |
| pl1_player_test | stops | at the tool header Feedback button that tools-frame moved into the tool's bar (same on tools-frame alone; tools-frame is not on main yet) |
| nopencil_test | 16 fails, ran out of time at 40 min | the same 8 PK4 lessons as main ("right zone shows no ✓"), in both layouts; none from the bar or the Guide |

## Tests that fail on main itself (origin/main, 4 Dec, before any of this branch)
- `pl1_player_test`: "tool feedback" on pk-1-more, k-count-from-50-to-100, g2-the-3-times-table,
  g3-understand-improper-fractions, g4-multiples, g5-solve-multi-step-problems (1366 and 1920 each).
- `aplus_test`: crashes at "features g2-hundreds 1366x768 dark: crashed after back out" and runs past 25 min.
- `nopencil_test`: board "right zone shows no ✓" on pk-conceptual-subitising-to-10 (youdo-3), pk-make-pairs-odd-and-even
  (pre-1), pk-my-day-and-night (exit-0) and others (8 on main, 2 on tools-frame).
- On tools-frame alone (merged here as the brief asks): `aplus_test` 107 fails "tabs and split stay" / "number line as a
  band" (tools now dock as tabs), `pl1_player_test` stops at the tool header Feedback button (moved into the tool's bar).
  The coordinator has asked tools-frame to fix these.

## Questions for Tim
- (answered) Grid slides: no stems there (Tim approved).
- Practice pill: shows "coming" until the Regenerate pilot gives each lesson a Practice deck. OK?
