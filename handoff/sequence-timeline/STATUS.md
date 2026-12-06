# Lesson sequence timeline: status (branch `sequence-timeline`)

Tim, 5 Dec, night (handoff/SPED_ELL_DECISIONS.md "Lesson sequence timeline", mockup B, centred): a thin row at the very
bottom of the lesson screen, under the tool bar, so a teacher always sees where this lesson is in the sequence, what comes
next, where the assessments are, and where a unit or rung stops and the next one starts.

## What is built

- **The row** (`lessons/player/seqbar.js`, `seqbar.css`, loaded by `player.js` on the A+ layout): 44 px, a separate
  element (`#seqbar`) under the tool bar. The strip is centred and fills the row between ‹ and ›; this lesson sits at the
  centre (the strip moves smoothly to keep it there; the ends fade out). ‹ and › go to the previous or next lesson or
  assessment (one that has a page); their tooltips name the target.
- **Marks**: units in pills side by side ("Unit: Shape"); lessons as dots (filled = done, before this lesson; the ring =
  this lesson; dashed = not built yet); assessments as diamonds: purple = strand assessment (Form A, then Form B for the
  strand's next unit), green = pre-assessment, red = post-assessment · STOP, red outline = the CCSS assessment at the end
  of a domain. Colours: this unit green, the units after it blue, the next grade amber, earlier units muted; "Other
  lessons" (reviews, extra lessons, as on the home page's Lessons) and Enrichment in grey; a grade marker where a grade starts.
- **Tooltips** on hover, keyboard focus and a long press on touch: the name, "Lesson n of N", the unit, the standards, the
  grade and week; for an assessment what it is and when to give it (for example "Unit post-assessment · STOP. End of
  Unit: Shape (Standard). Last day of the unit (Grade 2, Week 28). Give it before the next unit."). Not built yet: "Coming".
- **Click** goes there: a lesson page (with `?pw=...&sq=<n>` so the next page knows the pathway and the exact place), an
  assessment in the paper player (`lessons/paper/?pdf=...`, the timeline goes on there with the diamond at the centre),
  or its PDF / Drive file in a new tab when the paper player cannot open it (the CCSS assessment, a strand assessment
  without items).
- **Keys**: Tab reaches this lesson's mark; ← → move along the marks (the slide does not change), Enter goes, Home comes back.
- **Which pathway**: `?pw=grade` or `?pw=<strand>` on the address, or `&pw=<strand>` in the hash (the intervention ladder,
  `lessons/intervention/pathway.js`, now opens Slides and Sheet as `#slides&pw=<strand>`, `#sheet&pw=<strand>`); else the home page's stored choice (`awsaj_pathway`) and the last
  strand (`awsajSeq:strand`); grade level by default.
  - Grade level: every grade PK4 to Grade 5 in one line, in the class's pacing (`awsajAssess:pace`: Standard, Priority or
    Essential), the same order as the home page's grade Lessons (its unit cards and STOP cards).
  - Intervention: the strand assessment first (Start), then each grade rung: rung pre-assessment, the rung's lessons, rung
    post-assessment · STOP, the next rung in blue; grade to grade, PK4 to Grade 5. It follows the ladder's view (critical
    steps, or the full chain: `awsajPathway:view`); a lesson outside the critical steps shows the full chain.
- **Where**: lesson slides, the Sheet (PDF) view, papers in the player (homework, warm-up, exit: the paper's lesson) and
  assessments in the player. The slide area, the sheet and the tool bar move up by the row's height (the A+ frame), so
  nothing is covered; it works with the Coach top, the folded tool bar and dark mode. Not on the classic player.
- **Settings**: "Lesson sequence timeline" switch (on by default; `awsajPlayer:seqbar`). Off gives the room back.
- **Data**: one JSON per pathway, `home/sequence.json` (~310 KB, ~38 KB gzipped; all grades, three pacings) and
  `home/sequence-intervention.json` (~115 KB, ~17 KB gzipped), built by `home/build_sequence.js`
  (`NODE_PATH=$(npm root -g) node home/build_sequence.js`; it opens the home page in Chromium and reads its own plan, so
  the order is the home page's). Re-run it after the pacing, units, pathways or assessment files change.

## Screenshots (deviceScaleFactor 2)

| | 1366x768 | 1920x1080 |
|---|---|---|
| Grade level, mid-unit (Grade 2, Unit: Shape) | grade-mid-unit-1366.png | grade-mid-unit-1920.png |
| Unit end, STOP next | grade-unit-end-stop-next-1366.png | grade-unit-end-stop-next-1920.png |
| Intervention, K rung to Grade 1 rung (Geometry) | intervention-rung-to-rung-1366.png | intervention-rung-to-rung-1920.png |
| Tooltip on a lesson | tooltip-lesson-1366.png | tooltip-lesson-1920.png |
| Tooltip on an assessment | tooltip-assessment-1366.png | tooltip-assessment-1920.png |
| Sheet view | sheet-view-1366.png | |
| Homework paper in the player | homework-paper-1366.png | |

Made by `handoff/sequence-timeline/shots.js PORT`.

## Tests

`lessons/_kit/handoff/team/tests/sequence_timeline_test.js PORT`: the data; the row at the very bottom under the tool bar,
nothing covered; the strip centred and this lesson at the centre (1366 and 1920); ‹ › beside the strip; all the
assessment kinds present; pills and colours; tooltips on a lesson and an assessment (and on focus); keys; › to the next
lesson and ‹ to the previous one; a click on a dot; at a unit's end › opens the post-assessment in the paper player with
the timeline centred on it; the Sheet view; a homework paper; intervention crossing from the K rung to the Grade 1 rung
and going on in the same strand; the stored pathway choice; the ladder's `&pw=` links; Settings off and on (remembered);
no row on the classic player; no page errors.

The full list (menus, lessonlist, paper_player, papers_land, home, guide_tabs, simplify_guide, probsteps,
fullscreen_link, station_timer, regen_buttons, intervention_look, slide_fit3, sequence_timeline, check_guide3,
escape_scan, publish --check) passes on this branch merged with origin/main.

## Notes for the next person

- The row is its own element under the tool bar; the `draw-tools` branch's tool bar changes do not touch it. The only
  shared rules: `#apbar` and `#sbar` sit at `bottom: var(--sq-h)` while the row is on (seqbar.css), and seqbar.js wraps
  `AwsajAplus.frame` so the A+ bottom room is the tool bar plus the row.
- A lesson that is in no pathway (not in the pacing, not in a ladder) has no row.
- The home page's grade level lesson links do not add `?pw=grade`; the stored choice covers them.
