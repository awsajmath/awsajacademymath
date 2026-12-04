# Intervention tracker: mockups only (Tim, 4 Dec)

Nothing here is built. These are three ways to show it, for a grade level teacher with an intervention group. The live home page has the mockup HTML injected by Playwright (1366 x 768, deviceScaleFactor 2). Rebuild: serve the repo root, then `node build.js 8977`.

| Image | What it shows |
|---|---|
| `A-card-on-today.png` | **A: a card on Today.** G3, Counting and Place Value, Grade 2 Intervention, day 4 of 6: the levels (Grade 1 > Grade 2 > Grade 3 > grade level), a day-by-day bar (lessons, the Grade 2 Intervention assessment, Rejoin), the end date (Tue 15 Dec, the end of Unit: Place Value), the assessment day, Rejoin grade level Wed 16 Dec (Unit: Multiplication and Division B), and the choices after the assessment (rejoin, move up in the next Counting and Place Value unit, hold). |
| `A-behind.png` | A, behind: which lessons to teach in one day and which optional lesson to leave out, so the assessment still lands on Tue 15 Dec. |
| `A-this-week-list.png` | The Grade 2 Intervention assessment in the This week assessments list (the Assessment calendar shows it the same way). |
| `B-strip-prerequisites-on-off.png` | **B: a slim strip under the Today heading** (G4 group starting at Grade 1 Intervention, example dates). The same group with prerequisite lessons on: "3 lessons past the end of Place Value", with the four choices and their new dates (skip the prerequisites, start a level higher, carry the rest into the next unit, switch to Priority). With them off: fits. |
| `C-week-view-levels.png` | **C: a lane in the week view** (the grade lesson list). The 7-day example: Grade 1 Intervention (2 lessons), its assessment, then Grade 2 Intervention (4 of 8), with lessons 5 to 8 continuing in the strand's next unit. Move up now and Hold buttons. A second G4 group starting at Grade 3 Intervention, prerequisites off: fits. |
| `D-my-class-settings.png` | My class: "I teach" (Grade level / Grade level with an intervention group / Intervention only; the tracker shows only for the middle one), and per strand the start level ("from the pre-assessment") and an "Include prerequisite lessons" switch. Saved in `awsaj_class` and the setup link. |

The G3 numbers come from `lessons/intervention/intervention_units.json` (G3 Place Value: W11 to W14, 6 days, 2 days per step) and the G3 lesson list (Place Value post-assessment Tue 15 Dec). The G4 plans and dates are examples of the rules.
