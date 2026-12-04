# player-requests: STATUS (Tim's player requests, 5 Dec)

Branch `player-requests`, from origin/main after simplify-player landed.

## Done
1. **Tap a problem -> it shows big** (`player.js` openPop): on any slide with several problems (warm-up, check, exit,
   answers, You Do) a tap on a problem opens it in the big view, with Back / Next / Close (Esc), its own ink, the Guide
   following it. Before, only the You Do list did this. Screenshots `1-tap-big-*.png`.
2. **PDF inside the player**: the bar's PDF switch shows the student sheet's pages in the stage, with the same toolbar
   and pens (the player's sheet view: sheet.html, or sheet.pdf drawn page by page when a lesson has no sheet.html).
   "Open the PDF" in a new tab is gone from More. Screenshots `2-pdf-in-player-*.png`.
3. **Always on the bar**: a Slides | PDF two-way switch and Full screen, next to the 7 buttons (Full screen, Slides |
   PDF, Back, Next, Pen, Eraser, Show answer, Tools, More). Fits 1366 px in both layouts. Screenshots `3-bar-*.png`.
4. **Full screen opens the lesson in a NEW tab**, at the same slide (?fs=1). Browsers only allow full screen after a tap,
   so the new tab shows "Tap to go full screen" over the lesson; one tap and it is full screen. The F key still makes the
   current tab full screen. Screenshots `4-fullscreen-new-tab-*.png`.

## Tests
See the coordinator message (head commit) for the numbers.

## Question for Tim
- PDF view: it shows the sheet's pages from sheet.html (the same pages as sheet.pdf, with the problem map, so the Guide
  and the tools follow the problem). Recommend keeping that; the PDF file itself is only drawn when there is no
  sheet.html.
