# M6: Interactive strips (local branch `m6-build`)

Spec: handoff/SPED_ELL_DECISIONS.md "Interactive at-a-glance strips and buttons on the problem (Tim, 5 Dec, night)".
"Buttons on the problem" was already done by slide-fit-3 (handoff/slide-fit-3/STATUS.md: 4,544 buttons moved inside their
problem box, audit at 0); not repeated here.

## What changed

- **Domain "at a glance" strip** (index.html, `MaGradeLessons`, every grade, Standard / Priority / Essential pacing):
  - every lesson square, unit bar and dashed "other lesson" box is now a button (50 px tall, 45 px at the site's 0.9 zoom);
  - a tap or click opens a pop-up (never hover; the strip's hover `title` tooltips are gone);
  - **lesson pop-up:** title, week and dates (from the pacing calendar), Teach and Parts (home.js `TeachParts`), the row's own
    Sheet / Slides / Print / Group / HW (the same code as the row: `rowBtns`, so the links are identical), Previous / Next lesson;
  - **unit pop-up:** its lessons (each opens its lesson pop-up, with Slides) and its assessments (the unit card's strand,
    pre- and post-assessment blocks);
  - **assessments on the strip, in place** (new "Assessments" row): Strand and Pre where a unit starts, Post where it ends, CCSS
    in its own column after the last lesson. Each opens a pop-up with the same open / Slides / Key / Key slides buttons as the
    unit card, plus **Print** (prints the PDF from a hidden frame, `AwsajAssess.printBtn`) and **Google Form**.
  - Legend explains the markers; the word on each marker says what it is (never color alone). Phone: "S" for Strand.
- **Intervention pathway strip** (lessons/intervention/pathway.js, strand pages and the home app): new "This strand at a
  glance" above the ladder: Start (strand assessment), then one line per grade rung: the grade button, Pre, one numbered
  square per lesson in chain order (Critical filled, Connection dashed, other steps outlined), Post. Critical path and Full
  chain each have their own strip (the existing switch shows one).
  - lesson pop-up: the ladder's own lesson row (Sheet, Slides, Print, Group, HW, Parts, paperclip) and Previous / Next;
  - rung pop-up: its lessons (each opens its pop-up, with Slides), its pre- and post-assessment, "Show these lessons in the ladder below";
  - assessment pop-ups: the ladder's own blocks plus Print and Google Form.
- **One pop-up at a time**, closes on a tap outside, Escape (Escape no longer also leaves the home app page) or the x; Parts
  closes it and opens the Parts dialog; a paperclip opened from a pop-up replaces it.
- Pop-ups are placed by measuring where they show (the home app zooms the page to 0.9, which put the old paperclip pop-ups
  about 10% off; `AwsajPathway.place`, now used by both).
- Files: index.html, home/lessonlist.css, lessons/intervention/pathway.js, lessons/intervention/ladder.css,
  lessons/tests/assess.js (printBtn, printPdf, formOf, formBtn; loads forms-manifest.json), lessons/tests/assess.css,
  new test lessons/_kit/handoff/team/tests/strips_test.js.

## Tests (python3 -m http.server, node <test> PORT)

All pass on m6-build: strips_test 1161/0, menus 110/0, lessonlist 3057/0, home 167/0, intervention_look 103/0 (origin/main lessonlist: 3057/0). strips_test: G1, G3, G5 domains x 3 pacings (every unit bar, every
assessment marker, a lesson square, an other lesson box, Next, Escape, outside tap, Parts, Print) and geometry, measurement,
statistics-data (both views, every rung, its first and last lesson, Pre, Post, strand assessment, paperclip), plus the home app.

## Open questions for Tim

1. **Google Forms:** no live Form links are in the repo (lessons/tests/forms-manifest.json lists the 142 Forms to build; the
   links go in the Google Sheet "Assessments index 2026-27"). The pop-ups show "Google Form: coming". Once a manifest entry has
   a `url`, the button links to it by itself. Should the links be copied from the Sheet into the manifest?
2. **44 px wide squares:** a domain with 40 lessons gives squares about 22 px wide (they are 50 px tall). Each lesson pop-up has
   Previous / Next so a near miss is one tap away. OK, or make the strip scroll sideways with wider squares?
3. **CCSS assessment:** it is a Google Drive file, so its pop-up has Open only (print from Drive).

Pictures: /mnt/project-files/m-jobs/m6-after/ (BEFORE origin/main left, AFTER right).
