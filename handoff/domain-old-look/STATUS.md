# domain-old-look: STATUS

Tim (4 Dec): "I like this old look better", and "we just need to add HW". The warm-up stays inside the lesson (Slides opens on it; Print includes it); there is no Warm-Up button.

## Done (index.html, MaGradeLessons)
- The Standard / Priority / Essential pacing tabs are back, with their lesson counts and help line. They replace the "pacing: … · change" chip from "Simplify 10" (c15a709e0). A tab also sets the class's pacing in My class, so Today and the list agree.
- Lesson rows have Sheet / Slides (dark) / Print / Group again, replacing Teach / Parts from 5f7749d12, plus a new **HW** button. HW opens the lesson's homework paper in the paper player (`lessons/paper/?src=lessons/papers/<slug>/homework-core.json`). Without one it shows "HW · coming" (disabled).
- The row buttons are one config list, `MA_ROW_BTNS`, so a Warm-Up button later is one line.
- HW reads `home/hw_index.json` (419 lessons), built by `home/build_hw_index.py` from `lessons/papers/*/parts.json`. That means no request per row and no 404s. Run it again when papers are added.
- Everything else on the domain page (header card and strand pills, This domain at a glance, the week timeline, unit cards and checklist, Before the unit / First day, Last day · STOP) was never removed and is unchanged.
- Today (home) still has Teach and Parts.

## Tests
lessonlist_test 3057 passed, 0 failed (it checks the tabs, and that rows have Sheet / Slides / Print / Group / HW with real files); home_test 144 passed, 0 failed; menus_test 110 passed, 0 failed.

## Screenshots (G3, Number & Operations in Base Ten, 1366 x 768)
`before-1.png`, `before-2.png` (main: pacing chip, Teach / Parts rows) and `after-1.png`, `after-2.png` (tabs; Sheet / Slides / Print / Group / HW rows).
