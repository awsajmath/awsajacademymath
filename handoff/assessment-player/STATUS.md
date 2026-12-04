# Paper player: status (4 Dec, handoff)

Branch `assessment-player` (from main 16bb839ad). Merges cleanly with main 0b2a45317. Not deployed. Nothing merged to main.

## What is built
1. **Paper player** (`lessons/paper/`: `index.html`, `paper.js`, `paper.css`). Any paper opens in the lesson player (A+ by default), one question per slide:
   `lessons/paper/?pdf=lessons/tests/<folder>/<paper>.pdf` (student view) or the key PDF (key view), or `?src=<file.json>&form=<id>[&view=key]`.
   - It is an adapter only. It reads `items.json` (unit, rung and strand assessments, weekly quizzes) or the generic format, writes a lesson page (slides plus `window.LESSON`) and loads the unchanged `player.js` / `nav.js`. It writes the page with `document.open/write` because `tools.js` loads its own scripts with `document.write`.
   - **Layout**: each question is rebuilt from the paper's HTML twin (`standard-pre.html`, `A.html`, `rung-pre.html`): big words, the paper's own drawing as big as the room allows, its answer line with the joined digit box, or its choices to circle. Without a twin, the cut-out PNG is shown (for example, the `calcA` question in G2 Length).
   - **Student view**: no answer in the page or in `window.LESSON`. The paper's `data-an` only gives the number of digit spaces. No Answer button. The No writing board is always adult-checked (no key).
   - **Key view** (DESIGN_RULES 4b): **Show steps** beside the question, in one fixed numbered column whose room is kept from the start. Next step / Back a step / Start over, "Step k of n". The current step is marked and earlier steps are dimmed. The picture lights up in the step's color (`step.light` selectors; `pp-add` parts appear). The Guide's Say line follows the step. The answer fills the joined box on the last step. **Show answer** (the player's Answer button) is separate and shows only the final answer.
   - **Teacher wording** per question in the Guide: Introduce, Teacher words, ELL access, Tier 2-3 access, If stuck (the source lesson), and in the key view "The picture" and "Going over it". The title slide has the launch, the routine and the access line (defaults per paper kind; `paper.teacher` overrides them).
   - **Supports**: a Concrete/visual access card (with tools when the item has `supports.tools`) and a No writing access strip (point or say).
   - **Read-aloud**: a play button only with a recorded `audio` file or a natural/neural browser voice. Otherwise there is no speaker icon.
   - **Sheet view**: the paper PDF (student view) or the key PDF (key view).
2. **Item format**: `handoff/assessment-player/PAPER_ITEM_FORMAT.md`. The warm-up builder on `warmup-audit` already writes it (`awsaj-paper/1`), and its files open in the player (`<span>` and `<svg>` choices, index answers).
3. **Assessment strip**: `lessons/tests/assess.js` / `assess.css` add **Slides** after every paper pill and **Key slides** after every key pill. This happens only where `index.json` lists an `items.json`, so it skips the first pilot's `pre.pdf` / `post.pdf`. The change covers the home page, grade pages and Intervention strand pages.
4. **nav.js** (2 lines): a page may name its own parts (`LESSON.parts`, `LESSON.onePerSlide`). Lessons are unchanged.
5. **Sample**: `lessons/paper/samples/g2-warmup-core.json`, a sample warm-up in the generic format, with stepped keys that light the picture.
6. **Mockups** (1366 x 768) in this folder:
   - `mockup-assessment-student.png`
   - `mockup-warmup-key.png` (step 2 of 4)
   - `mockup-parts-1-lesson-row.png` (Option A: the 4-part switch with the PDF / Slides / Print pop-up; Group stays)
   - `mockup-parts-2-player-switcher.png` (▲ Warm-up | Lesson | Exit ticket | Homework ▼ + Print, in the switch's style)
   - `mockup-parts-3-warmup-to-lesson.png` (the end of the Warm-up leads into the Lesson; real data from `warmup-audit` `g2-compare-numbers-to-1000`)

## Not built: four-part navigation (only mockups so far)
1. Get Tim's OK on the 3 parts mockups.
2. Land the warm-up and homework papers on main (from `warmup-audit` `handoff/warmup-audit/pilot/papers/<slug>/`), at a fixed path per lesson. Suggestion: `lessons/<slug>/warmup-core.json`, `homework-core.json` (+ `-support`), with their PDFs.
3. Decide what the Exit ticket part is. Suggestion: the lesson's Exit slides, as their own paper `lessons/<slug>/exit.json` in the item format, so it opens in the paper player too.
4. Lesson row (`index.html` row at "ll-lb", and `lessons/intervention/pathway.js` "pw-lr"): replace Sheet and Slides with the 4-part switch (Lesson selected by default). Tapping a part opens the PDF / Slides / Print pop-up. Group stays. A part with no file shows as "coming".
5. Player part switcher: a band under the header (as in mockup 2), driven by a `LESSON.partsNav = [{name, url, pdf}]` list that the lesson page and `paper.js` both set. ▲ ▼ and Shift+↑ / Shift+↓ move between parts. Print prints the current part.
6. The end of a part: on the last slide, the "End of the Warm-up, Go to the Lesson ▼" card (mockup 3). The Lesson's last slide leads to the Exit ticket, and so on.
7. Tests: extend `paper_player_test.js` (part switch, order, print) and add a row test to `menus_test.js`. Run `lessonlist_test`, `menus_test`, `aplus_test` and `pl1_player_test`.

## Other paper player work left
1. Preskills: make `render_preskills.py` (preskills-pilot) write the generic format. There is no adapter for `preskills_cpv.json` itself.
2. Builders should add `steps` with `light` selectors (and class names on drawing parts) so every key's Show steps acts on the picture. Today assessment keys use the parts of `answer_full` only (no made-up working), so their steps do not light the picture.
3. `aplus_test.js` was stopped at the handoff, part way through with 0 FAIL lines so far. Run it once in full.
4. Clean-up: `lessons/paper/_mock/` (untracked, mockup data only) is not committed. Delete it.

## Tests (served from the worktree on port 8992, because 8982 was taken by another worktree's server)
- `paper_player_test.js` (new): **83 passed, 0 failed**. It covers A+ and classic, the title + one slide per question, Contents, → through every question, no key fields or full answers in the student page, no Answer button, no speaker icon, the key's Show steps (Next, Back, Start over, Step k of n, done only at the last step), Show answer showing only the final answer, the picture lighting with the Say line following, the strand, rung and generic shapes, a clear message for a paper with no question list, the strip's Slides / Key slides links (44 px, opening the player), no "test" in the shown text, and no console errors.
- `menus_test.js`: **110 passed, 0 failed**.
- `lessonlist_test.js`: **2480 passed, 0 failed**.
- `guide_tabs_test.js`: **828 passed, 0 failed**.
- `nopencil_test.js`: 2 fails in the full run under load (`pk-compare-size`, `pk-explore-sharing`, "board adult ✓"). A rerun of those 2 lessons gave **45 passed, 0 failed**, so the fails are flaky.
- `pl1_player_test.js`: 12 FAIL (all "tool feedback"). Main itself has 13 on the same test, and ours are a subset, so these were not caused by this branch.
- `aplus_test.js`: stopped at the handoff (see above).

## Overlap with tools-frame
`tools-frame` changes only `lessons/player/tk/tk.js`. This branch does not touch it, so there is **no overlap**.

## Questions for Tim
1. Do the paper Slides open in the student view by default, with "Key slides" as a separate pill (as built)? Or should there be one Slides pill with a Student / Key switch in the player?
2. Read-aloud: is a natural (neural) browser voice good enough to show the play button, or only recorded audio?
3. The four parts: approve mockups 1 to 3. Is the Exit ticket its own paper (suggested), or the lesson's Exit slides?
4. The questions with no HTML twin match show the cut-out picture (small on the slide). OK for now, or should the renderers add an HTML twin for every question?
