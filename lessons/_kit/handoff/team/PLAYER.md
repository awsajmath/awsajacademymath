# Player + print fixes (owner: this session only; branch pl1). Tim's requests 2-8 and 12 in lessons/HANDOFF.md.
You own lessons/player/* and render_site.py / render_html.py player wiring (not the PDF renderer: render_sheet2.py,
render_sheet_weasy.py, svg.py, check_layout.py belong to round 7). Read lessons/HANDOFF.md first (all rules).
1. `git fetch origin && git checkout -B pl1 origin/drafts-w09`.
2. Docked tool: close (X) and undock buttons always visible on screen (clamp to viewport, any size/zoom).
3. Dragging a tool only moves it; resize only from a visible corner handle.
4. Only ONE teacher guide at a time. Setting: side / top / bottom (remember choice). Never two.
5. The whole current problem is always visible (scale to fit or scroll; never cut off), on any screen size.
6. Tools pre-load the problem's values: every tool in a guide's data-tools opens with them (place value chart shows the
   exact number, number line range/marks, fraction bars, base-10, money, clock, arrays, ...). Check each tool key
   accepts setup values; add what is missing. Document the setup keys per tool in lessons/README.md.
7. Fractions: when a model shows a whole (e.g. 10/10), draw a blue ring around all the parts ("one whole"), in player
   tools (and tell the lead which svg.py picture helpers need it; round 7 owns svg.py).
8. Visual / concrete support card: lessons.py _gd(support=...) now emits <details class="gsupport">. Style it as a
   card the teacher clicks to open (closed by default), in on-screen guide and in teacher-wording print (Cards/Table).
   Its data-tools open pre-loaded like the others.
9. Warm-up teacher wording + tools: support L['warm4_guides'] = list of 4 _gd(...) (one per warm-up box). Each warm-up
   box gets its own data-q hook, guide note and tools, like every other problem. Fall back to L['warm_guide'].
10. Print checklist (player Print button and site READY popup): tick parts -> "Open in new tab" -> one document to
    print / save as PDF. Parts: Warm-up / prerequisites, Lesson (student sheet), Extra Practice, Teacher wording
    (lesson / Extra Practice; Cards or Table). Presets: "Lesson only" (no warm-up, no Extra Practice), "Everything".
    Use sheet.html / extra.html (or the PDFs) as sources.
11. Test in Playwright on 6 lessons (PK, K, G2, G3, G4, G5) at 1366x768 and 1920x1080; screenshot each fix. Re-render
    lessons only as needed for player wiring (render_site.py) and commit lessons/<slug>/index.html changes.
12. Commit often, push pl1 (the lead merges). Never commit lessons/index.json. Messages end with:
    Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Report what changed, with screenshots paths.

## Added 27 Nov (Tim)
13. Feedback button on EVERY tool window (small 💬 in its title bar). It reuses the existing feedback flow in
    player.js (fbBtn / TRACKER /api/feedback, offline queue) and records automatically: lesson id, slide, the exact
    problem (data-q id + its label, e.g. "You Do 3"), the tool key and its loaded values.
14. Every feedback (slide button and tool button) identifies the specific problem when the slide/page shows one, and
    offers quick tags: Too hard · Too easy · Mistake/error · Tool problem · Wording · Other (+ free text). Show the
    problem in the feedback dialog ("Feedback on: You Do 3 — Round 3,748,215 ...") so the teacher can confirm it.
    Make sure the tracker side stores the new fields (look at the tracker code/API in the repo; if it lives elsewhere,
    send them inside the existing body fields so nothing is lost, and note it for the lead).
15. Pen tool on the Promethean board (large touch screen) was hard to use: rebuild it on Pointer Events
    (pointerdown/move/up with setPointerCapture, getCoalescedEvents for smooth lines), `touch-action: none` on the
    canvas, no page scroll/zoom while drawing, palm rejection (ignore extra simultaneous touches; pen > touch), big
    toolbar buttons (>= 56 px), thick default stroke, eraser, clear, undo, works with finger, stylus and mouse; canvas
    resolution follows devicePixelRatio and resizes without losing ink. Test with Playwright touch emulation at
    1920x1080 and 3840x2160.
