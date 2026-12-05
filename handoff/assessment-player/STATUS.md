# Paper player: status (4 Dec, papers-in-player job)

Branch `assessment-player`, merged with origin/main (b76b0cf04) and origin/weekly-quiz-pilot. Not deployed. Nothing merged to main.

## Latest (4 Dec, evening): stopped here at the coordinator's request
**Done (all on assessment-player, merged with main):**
- Print view (`lessons/paper/paper.js`, print mode `&print=sheet.html`), one-page fit for warm-ups, homework, exit tickets and quizzes:
  - The page count is decided at minimum sizes, and drawings grow afterwards. Minimums: fact boxes 1.2 cm (PK4 and K 2 cm), clocks 4.5 cm, other drawings 15 mm, labels 3.5 mm, picture choices 2.5 cm (2 cm in a 2 x 2 block).
  - Facts go 4 to a row (3 in PK4 and K), all one width. Each review block picks 2 or 3 to a row; a card takes a full row only when its drawing can't keep its minimum size in a column.
  - Drawings share the room by need: one common height, at most half the card (two thirds when room is left). Spare room goes into the drawings, then into the last review block; never a blank band.
  - Long thin picture choices sit one under the other from the same left edge. Four or more roundish ones go 2 x 2.
  - (5 Dec) A Support choice that is a picture with its number (base-ten blocks or a ten frame, K to G4 "Circle the greater number") prints both: the picture 12 mm tall at its own width (one scale for the question, so the rods match), the number under or over it at the answer line's size, side by side on one line. Before, only the number printed. fit.py measures it the same way; `check_prompt_text.js` flags a dropped choice picture (PIC).
  - Pages fill in order. The header is one line.
- Homework answer strip: the answers upside down at the bottom of the student paper only.
- Shared clock: every clock in a paper is redrawn with `AwsajClock.clockSVG` (hour hand blue, minute hand red), on slides and in print. The player loads `lessons/paper/clock.js`, an exact copy of `lessons/_kit/clock.js` (lessons/_kit is not on the live site); a test checks the two files are the same.
- Part bar: `lessons/papers/<slug>/` holds the warm-up, homework and exit papers (147 lessons, 588 papers). `parts.json` (awsaj-parts/1) is agreed with simplify-player. `land_papers.py --parts-only` rebuilds the manifests after a render writes exit.json.
- Font sweep (partial) and the font-link renderer change: merged earlier.

**Results:**
- Audit (`papers_print_audit.js`, 588 papers): 0 pictures over other content, 0 missing, 0 blank space, 0 pages but the last over 15% empty.
- 151 papers still need 2 pages (147 homework). The list with mm over each, for warmups-all to trim: `papers-over-one-page.md`.
- Tests: paper_player_test 112/0, papers_land_test 1216/0, menus_test 110/0.
- Screenshots in this folder: `homework-answer-strip.png` (one page), `warmup-print-one-page.png`, `pk-warmup-one-page.png`, `homework-two-pages-filled.png`.

**Not done / next:**
1. Load simplify-player's `lessons/player/partbar.js` in paper decks once it is on main (paper decks already set `LESSON.partsNav`).
2. The rest of the font sweep (about 163 MB) once the other branches merge: `python3 lessons/_kit/unembed_fonts.py --skip <list>`.
3. When warmups-all trims the 151 papers: re-land them (`land_papers.py`), then re-run `papers_print_audit.js <port> --list`.
4. A question's text is fixed at 15 pt; the fit never shrinks text. Rows of cards with very different heights could still be balanced better.

## Part bar decks (coordinator, 4 Dec, after the merge to main 16f28128d)
- **Warm-up and homework papers landed:** `lessons/_kit/land_papers.py` copies the warmup-audit pilot's papers (awsaj-paper/1, Core and Support) into `lessons/papers/<lesson-slug>/{warmup,homework}-{core,support}.json`: 147 lessons, 588 papers, 13 MB, JSON only (no HTML or PDF; the player prints on demand). Not inside the lesson folders, so no lesson or generator file changes.
- **Manifest for the part bar:** `lessons/papers/<slug>/parts.json`, format `awsaj-parts/1`: `{lesson, parts: [{key, name, slides, levels: {core, support}}]}`. `slides` = questions + the title slide. Open a deck: `lessons/paper/?src=<level path>&back=lessons/<slug>/` (+ `&view=key`, `&print=sheet.html`). Proposed to simplify-player (it draws the bar); Practice stays with regen-engine; Assessment entries can be added to parts.json later.
- **Agreed with simplify-player (4 Dec):** it reads `lessons/papers/<slug>/parts.json` in the lesson player and builds `LESSON.partsNav` the same way. Pills: Homework, Practice, Assessment (Assessment only with `today: true`, labelled "Today"); a pill with no entry shows "coming"; Practice comes later from regen-engine (`{"key": "practice", "url": ...}` in parts.json). The warm-up paper is a small "Paper warm-up" link on the Warm-up part of the lesson track, not a pill. Its bar is `lessons/player/partbar.js` (reads `LESSON.partsNav`, no fetch). **Left for this branch:** once partbar.js is on main, load it from paper.js so paper decks show the same bar.
- **paper.js sets `LESSON.partsNav`** in a paper deck: `[{key, name, url, slides, level, levels, current}]`, the lesson first (`key: "lesson"`), this deck marked `current`.
- **Print:** 1 to 4 pages as needed (more pages only when something would be cut off; small drawings alone move a paper onto 2 pages); a run of quick facts prints three to a row.
- Tests: `papers_land_test.js` (new; every parts.json, 30 papers opened in both views, partsNav, print, no "test", no console errors): **1216 passed, 0 failed**. `paper_player_test.js` 107/0.
- **Not built yet:** the Exit ticket paper (Tim: its own short paper from the lesson's exit items). It needs the lesson's exit problems from the lesson defs; suggest the warm-up builder (warmup-audit) or render_html's owner writes `lessons/papers/<slug>/exit.json` in the same format, and land_papers.py adds it to parts.json.

## Papers built in the player (brief `handoff/subsessions/papers-in-player.md`): done
1. **Tim's paper player answers:** the read-aloud play button is gone (code and CSS). Cut-outs load from `RAW_BASE` (`https://raw.githubusercontent.com/timjmills/awsajacademymath/main/`, as in publish.py), with the site's own copy as a fallback while a cut-out is not on main yet. The two pills "Slides" and "Key slides" stay.
2. **Print on demand:** `lessons/paper/?src=<file.json>[&view=key]&print=sheet.html` builds the printable paper or key from the JSON: 210 x 279 mm pages (fit A4 and Letter, `@page` margin 0), joined digit boxes at the grade size (DESIGN_RULES 1), choices and words circled in place, key answers in red plus an "Answer:" note per question. A paper with no PDF uses it as its Sheet view and Print (player and Print menu), so nothing is committed.
3. **Weekly quizzes, JSON only:** `render_weekly_quiz.py` writes one `awsaj-paper/1` file per quiz (`lessons/tests/quiz-cpv-*/<pacing>-wNN.json`, 228 files) plus `items.json` for the Google Forms (one Form per quiz; `paper` now names the JSON, `player` the player link, `image` is empty). All 23 quiz folders re-rendered: 228 quizzes, 1,512 questions, 0 FAIL. 2,424 old HTML, PDF and PNG files deleted. The quiz list (`lessons/tests/quiz-cpv-list/`) opens each quiz in the paper player: Slides, Key slides, Print, Print key.
   - The JSON keeps the paper's own answer area (`work`: answer lines, boxes by digit count, words to circle, write lines) and the key-only `box_answers` / `pick_answers`. Show steps goes one box at a time (235 questions); others use the answer's parts. 31 questions have a box whose answer could not be read safely: their key boxes stay blank and the "Answer:" note gives the answer.
   - **Weekly quiz answers applied:** rung pace 2 lessons a week, core steps only (as built); the first week of a grade's strand now reviews last year's same strand (2 or 3 questions from the end of the grade below, same pacing; PK4 has no grade below); the lessons' own problems; one Form per quiz.
4. **Size** (`python3 lessons/_kit/publish.py --check`, passes): before 9,400 files, 963.5 MB (0.964 GB). After, with all 228 quizzes: 9,653 files, 973.3 MB (0.973 GB). The quizzes as HTML, PDF and PNG would have added about 148 MB (over 1 GB). No change to publish.py was needed.
5. **Screenshots** (G2 Place Value, Standard W01): `quiz-slides.png` (Slides, 1366 x 768), `quiz-key-slides-steps.png` (Key slides, Show steps at step 2 of 4), `quiz-print-paper.png` and `quiz-print-key.png` (print preview, 2 pages each).

## check_choice_agree (coordinator's job 1, done)
`lessons/_kit/tests/check_choice_agree.py` reads a paper built in the player (a form whose `paper` is an awsaj-paper/1 .json) instead of its HTML pages: the JSON's choices must match items.json and the key must ring the Form's right option(s). It found 4 real quiz problems, now fixed in the renderer: 2 "put in order" items are a typed answer on the Form (not single choice), 2 "circle 2 numbers" items are checkbox questions, and the player's key rings both. Result: 352 choice items, **0 failures** (was 80 + 4).

## Tests (port 8993)
- `paper_player_test.js`: **107 passed, 0 failed** (new: no play button, cut-outs from RAW_BASE, quiz folders hold no HTML/PDF/PNG, 228 awsaj-paper/1 files, the list opens the player, quiz slides and key slides, last step fills the boxes, print paper and key: page size, nothing cut off, red answers only on the key).
- `menus_test.js`: **110 passed, 0 failed**.

## Size plan (coordinator's job 2, 4 Dec): REPORT ONLY, nothing changed yet
Measured on this branch: 9,653 published files, 973.3 MB (the coordinator's merged copy: 0.981 GB).
| Where | MB | Can it go? |
|---|---|---|
| **Fonts embedded as base64 in 3,080 HTML pages** (lesson `sheet.html` 935, `extra.html` 913, assessment papers and keys about 1,230): 4 fonts, about 92 KB a page | **285.7** | **Yes.** The 4 embedded fonts are byte-identical to `lessons/player/fonts/andika-400.woff`, `andika-700.woff`, `lexend-latin-400-normal.woff`, `lexend-latin-700-normal.woff`, already published. Replace each `url('data:font/woff;base64,...')` with a relative `url(../player/fonts/...)` (`../../player/fonts/` under `lessons/tests/`). Nothing a teacher sees changes. |
| Identical inline CSS repeated in each sheet (about 34 KB a page) | 107 (repeated copies) | Not now: the player copies only `<style>` (not `<link>`) when it shows a sheet, so this needs a player change (tools-frame / player owners). |
| PDFs (lesson sheets 74, Extra Practice 25.5, cards 11, assessments 71.4, docs 8) | 190.5 | **Not recommended.** raw.githubusercontent.com serves PDFs as `application/octet-stream` with a sandbox CSP and `nosniff`: "Open the PDF" would download instead of opening, and printing from the tab breaks. pdf.js in the Sheet view would still work (CORS is open). |
| Duplicate files (same bytes) | 0.2 | Nothing to gain (1 pair). |
| Cut-out PNGs | 0 | Already left out (`lessons/tests/*/paper`). |

**Plan:** fonts only. Saves about **286 MB**: 0.973 to about **0.688 GB** here (0.981 to about 0.695 on the coordinator's merge), with no file removed and no change to what teachers use.
1. A new one-off script `lessons/_kit/unembed_fonts.py` rewrites the 3,080 HTML files (exact byte match on the 4 fonts; anything else is left alone; `--check` lists any page that still embeds a font). Commit only those HTML files (no CRLF noise).
2. **Needs the owners of the renderers** (render_sheet2.py / render_test.py and the sessions that re-render sheets and assessments): write the font `url()` instead of base64 in the HTML they save, or re-run the script after every render. WeasyPrint PDFs keep their fonts (they are built from the same CSS with `base_url`, or keep base64 in memory for the PDF only and save the HTML with the link).
3. Check: `publish.py --check`, menus_test, lessonlist_test, the player's Sheet view and Print of a lesson sheet and an assessment (fonts load through the player's `<base href>`), and a screenshot of one sheet before and after (must be identical).
Risk: a sheet.html saved alone (for example to Drive) shows a system font instead of Andika; the PDFs are unchanged.

## Needs the coordinator
- `forms-manifest.json` and the Forms builder: the quiz Forms now have no cut-out pictures (`image` is empty). Suggestion: cut each question's picture from the print view (`&print=sheet.html`, one `.pp-card[data-q]` per question) when the Forms are built, and keep them out of the deploy as now.
- `assess.js` / `index.html` / `pathway.js` "Weekly quiz" step (weekly-quiz-pilot's left item 1): link it to `lessons/paper/?src=<quiz json>` (Slides) and `&view=key` (Key slides).

## Questions for Tim
1. **One page or two?** 7 questions with their pictures do not fit one page at a readable size (pictures under about 2 cm). Built: one page when the pictures still fit, else two (the old quiz PDFs were 2 pages too). Recommend keeping this rule.
2. **Show steps:** the boxes fill in red only on the last step. Recommend filling each box on its own step (tens 3, then ones 7). Small change, if you agree.

## Earlier (handoff before this job)

### What is built
1. **Paper player** (`lessons/paper/`: `index.html`, `paper.js`, `paper.css`). Any paper opens in the lesson player (A+ by default), one question per slide:
   `lessons/paper/?pdf=lessons/tests/<folder>/<paper>.pdf` (student view) or the key PDF (key view), or `?src=<file.json>&form=<id>[&view=key]`.
   - It is an adapter only. It reads `items.json` (unit, rung and strand assessments, weekly quizzes) or the generic format, writes a lesson page (slides plus `window.LESSON`) and loads the unchanged `player.js` / `nav.js`. It writes the page with `document.open/write` because `tools.js` loads its own scripts with `document.write`.
   - **Layout**: each question is rebuilt from the paper's HTML twin (`standard-pre.html`, `A.html`, `rung-pre.html`): big words, the paper's own drawing as big as the room allows, its answer line with the joined digit box, or its choices to circle. Without a twin, the cut-out PNG is shown (for example, the `calcA` question in G2 Length).
   - **Student view**: no answer in the page or in `window.LESSON`. The paper's `data-an` only gives the number of digit spaces. No Answer button. The No writing board is always adult-checked (no key).
   - **Key view** (DESIGN_RULES 4b): **Show steps** beside the question, in one fixed numbered column whose room is kept from the start. Next step / Back a step / Start over, "Step k of n". The current step is marked and earlier steps are dimmed. The picture lights up in the step's color (`step.light` selectors; `pp-add` parts appear). The Guide's Say line follows the step. The answer fills the joined box on the last step. **Show answer** (the player's Answer button) is separate and shows only the final answer.
   - **Teacher wording** per question in the Guide: Introduce, Teacher words, ELL access, Tier 2-3 access, If stuck (the source lesson), and in the key view "The picture" and "Going over it". The title slide has the launch, the routine and the access line (defaults per paper kind; `paper.teacher` overrides them).
   - **Supports**: a Concrete/visual access card (with tools when the item has `supports.tools`) and a No writing access strip (point or say).
   - **Read-aloud**: removed (Tim, 4 Dec): no play button.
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

## Earlier questions (answered by Tim, 4 Dec: see SPED_ELL_DECISIONS.md "Paper player answers")
1. Do the paper Slides open in the student view by default, with "Key slides" as a separate pill (as built)? Or should there be one Slides pill with a Student / Key switch in the player?
2. Read-aloud: is a natural (neural) browser voice good enough to show the play button, or only recorded audio?
3. The four parts: approve mockups 1 to 3. Is the Exit ticket its own paper (suggested), or the lesson's Exit slides?
4. The questions with no HTML twin match show the cut-out picture (small on the slide). OK for now, or should the renderers add an HTML twin for every question?
