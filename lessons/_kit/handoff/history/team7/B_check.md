# Builder B: automatic layout check script
Read COMMON.md first. You own only the new file lessons/_kit/check_layout.py (and its outputs under scratchpad/team7/B). Read-only everything else.
Goal: a script that tests every sheet against the design rules in lessons/README.md before samples go to the teacher, so problems are caught by machine. Usage: `python3 check_layout.py [IDS...] [--all] [--json out.json]`, exit 1 on any FAIL. Use WeasyPrint's layout tree (see how render_sheet_weasy.py reads boxes and pages; reuse its functions, don't change them) to measure real positions in mm.
Rules to check (read the README "Design rules" and render_sheet2.py ANS_H, SQ_GRID, _answers for the numbers; another builder is changing pagination at the same time, so read values from the module at run time):
- Overflow: no content past the page.
- Page caps: PK4 2, K 4, G1 to G5 5 pages for the main sheet (an extra.pdf "Extra Practice" may hold the rest).
- Exit ticket at most half a page, on the last page, bottom half; the cut line above it.
- Answer boxes: height at least the grade's ANS_H (PK4 22, K 20, G1 18, G2 17, G3 16, G4 15, G5 15 mm) times 0.75 (warn below 0.9); boxes taller than wide or at least as tall as the digits need (flag boxes wider than ~2.2x their height); numbers printed beside boxes roughly the box height (font cap height vs box height ratio within a band; warn when the number text is under 0.5 of box height).
- Centering: answer lines (p.ans) and pictures centered in their cell (left and right gap within 3 mm of each other).
- No split problems: a cell (problem) never crosses a page; an answer line (p.ans) never wraps so that a box sits on a different line from its leading words in the same unit; a sequence line never splits over two lines when it could fit.
- Unused space: flag a page whose content ends more than 25% above the bottom (except a last page), and cells that are more than ~70% empty with no grid or work space.
- Grid paper (gridpad) runs to the sides of its cell (within 2 mm each side); G4/5 squares 8 mm.
- Text: no em dash, no banned words (pig, hog, ham, pork, lard, sow, bacon as whole words), no US coin names (penny, nickel, dime, quarter as coin), UK spellings (colour, centre, litre, metre, grey, favourite, -ise verbs like recognise/organise).
- Self-check reads "I can do this." and "I need more practice."
Output a readable table per lesson: PASS/WARN/FAIL lines with page number and the problem's label (e.g. "You Do 3"). Run it on the 7 samples and report what it finds (expect some fails right now while others work; that's useful). Keep it fast (parallel with -j).
