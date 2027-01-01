# Handoff: printable materials library, one-PDF kits, M15, M16, M17 (11 Dec)

Merged today: PR 36 (materials data + print page) and PR 37 (193 slide answer boxes + the same fixes on 148 PDF boxes).

## Already built (on main)
- `lessons/_kit/materials/<slug>.json` for all 935 lessons. Builder: `python3 -I lessons/_kit/materials_build.py`. `index.json` has the item catalogue (ids, print/real, print stand-in). Each item has `sources` (the problems that use it).
- `lessons/_kit/materials/print.html?lesson=<slug>[,<slug>...]`: the materials list with tick boxes, "Used in" per item, and a Print button.
- `lessons/_kit/check_answer_boxes.py` (slide boxes) and `lessons/_kit/sync_paper_boxes.py` (copies slide fixes to sheet/extra papers). Still to check by hand: `handoff/answer-boxes-fix/REPORT.md` (8 slides need word answers, 28 flagged lines).

## 1. Printable materials library (the owner picked: top 15 first)
Mockup: `/mnt/project-files/m9-materials/one-pdf-kit-mockup.webp`. A4, straight dashed cut lines (paper cutter), circles inside square cells, amounts for 10 students + 1 teacher set.
Top 15, in this order: two-color counters (red sheet + yellow sheet), linking cubes (squares, 2 colors), base 10 (rods, units, flats, true to size with each other), ten frames, number line strips, number tracks, hundred / 120 chart, place value mats (T O, H T O, Th H T O), part-whole mat, digit / number cards + sign cards, Qatar coins and notes, paper clock, fraction strips, 25 cm ruler strip, square tiles / grid paper.
To-do after that: place value counters, fraction circles, 2D shape cards, 3D nets, dot paper (geoboard), right-angle checker, thermometer, calendar, word/picture cards, dice/spinner, and the rest of the `ITEMS` list in materials_build.py.

## 2. One-PDF lesson kit (the owner)
On the print page: every item ticked by default and the teacher unticks what they have. One Print button builds ONE PDF: the materials list, then each ticked printable item (enough sheets for the class), then the lesson's sheet.pdf, cards.pdf and extra.pdf. Real-only items stay on the list only. The owner also wants the teacher directions (guide) to say which problems use what; the data is in `sources`, but the guide is owned by another thread (do not touch guide3.js), so that was passed to the coordinator.

## 3. M15 "Where we are" slide (the owner picked look B, as a NEW slide AFTER the title slide)
Mockups: `/mnt/project-files/m15-mockups/` (k-find-a-part.webp, g3-round-to-nearest-10.webp, look B). Before -> Today ("We are here") -> Next cards using the owner's frames: "Last lesson we learned ...", "This lesson we will explore ...", "This will help us understand ...". Last/Next come from `home/sequence.json` (Standard pacing; for intervention, the rung order). Keep the Next text short (it overflowed in the G3 mockup).
WAIT until the guide work (lessons/guide3/*.json, keyed by 1-based slide number `n`) is merged: inserting a slide shifts every later slide by one. In one pass: insert the section after the title; insert one entry at index 1 in LESSON.notes / guideSlides / guideIntros; add 1 to every guide3 `n` >= 2; update `slides` in lessons/index.json. students_say and tier23 are keyed by hash (no change). Add a SAY/ASK line for the new slide.

## 4. M16 and M17
See handoff/PLAN.md. M16: money and decimal addition/subtraction with the column method (points lined up, exchange shown, never show the answer early). M17: the Part-whole model tool must really help (drag counters into the parts, hide a part or the whole, Steps say what makes the whole). Mockups first for both.

Rules: branch from the latest main; don't touch probsteps.js, guide3.js, students_say, tier23, or the nav.js print box; show before/after side by side for each change; run subagents at medium effort.

## 5. Center short problems in their box (the owner, 11 Dec)
On the papers, short problems such as the exit ticket on g4-square-numbers sheet p5 ("25 = [ ] × [ ] = [ ]²", "6² = [ ] × [ ] = [ ]") sit at the top of a tall box with empty space below. Center the work line vertically (and horizontally) in its box. Picture: /mnt/project-files/answer-boxes/pdf-before-after-g4-square.webp. Mockup before/after first, then re-render (S18 standing rule applies).
