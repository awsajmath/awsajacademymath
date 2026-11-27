# Round 7 status (r7 branch, 27 Nov)

Done in this round (session R7). Everything is on branch `r7` (from drafts-w09), pushed in chunks.

## Results
- The 199 lessons in r7_fail_ids.txt: 135 FAIL / 64 WARN-only at the start of the round; 35 still FAIL.
- 777 lessons checked (the 199 + every new-design lesson whose boxes are now sized from the answer): 728 pass
  (0 FAIL), 49 FAIL (35 from the list, 10 that also failed on drafts-w09 but were not listed, 4 new with the
  answer-sized boxes). Details and reasons: fails_after_r7.txt.
- The 728 passing lessons were re-rendered with render_site.py and committed (lessons/<slug>/, 9 commits).
  The 49 failing ones were not re-rendered.
  lessons/index.json and index.html were NOT committed.
- Regression gate before every renderer commit: 58 lessons that passed on drafts-w09 (all grades,
  /tmp list in the session; picked at random, seed 7): 0 new FAIL at every commit.

## Renderer changes (render_sheet2.py, render_sheet_weasy.py, svg.py, check_layout.py)
- Request 10: answer boxes sized from the answer (data-an read from p['a']); width >= chars x 9 mm (G3-5) /
  11 mm (K-2) + 4 mm; answers of 5+ characters or with a decimal point print as a digit strip (one square per
  digit, comma / point printed). Boxes sized by hand in defs are now sized by the renderer.
- Request 8: svg.whole_ring (blue ring around a whole) in the common fraction-picture helpers
  (_cc_b2.frac_rect, _w07_g2.frac_pic, _yb15.halves, _yb18 rect/square/circle parts, _yb37.frac_bar,
  _yb11_g2.frac_bar, _yb63.fbar, _g3_fractions.cbar/wbars, _w07_g3.rparts, _yb37_g5.split_bar).
  Other helpers (about 80 more in defs/) do not draw it yet.
- Width estimate (the main cause of the cell-edge overflows): styled boxes, word boxes, longest words in wrapped
  number sentences, boxes in the "sum / = [ ]" wrap and re-enlarged sentence boxes are all counted; sums break
  at their signs (never before =); "2 tens = [ ]" wraps like a number sentence.
- Pictures: a def's min-height never makes a picture wider than its cell; bare work pictures max 100% wide;
  two pictures in one cell share the row in halves.
- Check row: two checks too wide for a third: the first takes a row, the others share halves.
  Calc cells without a strand tag use a narrow band (one line).
- New def flags: sheet=False on an I Do (slides only); extra=True on a We Do / You Do (always Extra Practice).
- check_layout: digit strips checked by square size; CL_DEBUG=1 names the element crossing a cell edge;
  side-by-side pictures are limited by their own half.

## Not done / for the next round
- Picture-fill: some pictures stay small in a tall cell (the .vis box does not stretch); ~10 lessons FAIL
  "picture uses under 50% of the free height". Needs a look at how .vis grows in the fill pass.
- Page 1 packed: a few warm-up calc cells get too little grid at the tightest page-1 step (content).
- PK_3_D_shapes_in_the_environment, PK_Play_with_and_build_doubles: 3 pages (cap 2) unless the ★★ You Do
  leaves the sheet (against the PK rule): needs Tim.
- K_Addition_problems: Extra Practice needs 3 pages (multi-step grids): needs Tim.
- Boxes drawn inside SVG pictures are not resized by the answer rule.
