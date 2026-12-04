# slide-size-audit: status
Branch: slide-size-audit. REPORT ONLY: no lesson or renderer was changed.

## Done
- Checker: `lessons/_kit/handoff/team/tests/slide_fill_audit.js` (Playwright, 1366 x 768, every slide of every lesson; `--shots` mode for screenshots).
- Report generator: `lessons/_kit/handoff/team/tests/slide_fill_report.py`.
- Ran on all 935 lessons (17,853 slides, title slides left out), 0 errors.
- `handoff/slide-size-audit/REPORT.md`: counts by grade, part and kind; renderer code + proposed fix per kind; G2 Compare numbers to 1,000 worked example; worst 30.
- Screenshots (1366 x 768, guide closed; blue dashed = usable area, pink = content box): `handoff/slide-size-audit/examples/01..30-*.png`, `handoff/slide-size-audit/examples/g2/`.
- Every slide's numbers: `handoff/slide-size-audit/slides.csv`.

## Headline
- 6,860 of 17,853 slides (38%) too small or off-center; 3,029 with text under 28 px; 6,491 with answer boxes under 40 px tall.
- Worst kinds: You Do list and answers (26-32 px text, at the top), exit ticket (one problem high in a half-width cell), prompt-only and work-line problems (fixed 66 px line, sits high), check grid (problem in a band across 700 px cells).
- Every slide comes from render_html.py build(); no hand-made slides. No slide has a marked room-to-work area today.

## Content problems (coordinator pass, 4 Dec)
- `lessons/_kit/handoff/team/tests/slide_content_audit.py` reads all 935 lessons' slide HTML; section "Content problems" in REPORT.md; every hit in `handoff/slide-size-audit/content.json`.
- Slides: 1 answers hidden on arrival 2,805 (every answer slide; 0 answers actually missing from the files; questions keep an empty box beside the answer); 2 You Do rows with only the instruction 1,870; 3 choices run together as text 811; 4 stray "A B" letters 191; 5 broken "38 ☐ 83: write < or >" prompts 13; 6 "Which ...?" with no way to answer 455; 7 double-escaped "&lt;" shown as text 144.
- NOT DONE: the 2 example screenshots per kind (list ready in `handoff/slide-size-audit/content_shots.json`; `--shots` mode now has `raw` = as the slide opens). Starting the local web server was refused by this session's permission check, so no screenshots could be taken. Run: `python3 -m http.server 8977` then `node lessons/_kit/handoff/team/tests/slide_fill_audit.js 8977 --shots=handoff/slide-size-audit/examples --list=handoff/slide-size-audit/content_shots.json`, then rerun slide_content_audit.py to link them.

## Slide fill: ON by default (Tim approved round 2, relayed by the coordinator, 4 Dec; off with ?fill=0 or #...&fill=0). Not yet written in SPED_ELL_DECISIONS.md on main.
- Checked with the default on: 7 pilot lessons 537 passed, 0 failed; plus 3 more per grade (28 lessons, every slide, 1366 and 1920) 2,216 passed, 0 failed after a fix for stacked fractions hanging past the area (g5-divide-a-whole-number-by-a-unit-fraction slide 13). menus_test: the coordinator runs it before merging.

## Fill pilot (Tim chose the scale-up, SPED_ELL_DECISIONS "Slide size fix", 4 Dec)
- Built in `lessons/player/player.js` (fillSlide, fillScale, inkBox; called from fitSlide) and `lessons/player/player.css` (body.fill rules). OFF unless the lesson is opened with `?fill=1` or `#...&fill=1` (or body.fill): the live site is unchanged.
- Each slide's content block grows to the usable area under the bar (margins kept, at most 2x, never below 0.35x) and is centered; grid slides (warm-up, warm-up answers, check, exit) grow and center each problem in its own box; a single exit problem takes the full width; prompt-only problems show the prompt large over a work space with NO label and no dashed box (Tim, 4 Dec): grid paper in the sheets' faint grid colors (#C5D5E6 lines, #9FB6CF edge, 56 px squares) when the prompt has numbers to work out; blank for "Draw ..." and "... in words" (and any prompt with no numbers). Pictures and fonts that load late trigger a re-fit.
- Check: `lessons/_kit/handoff/team/tests/slide_fill_pilot_test.js` (opens from disk, no server): 7 pilot lessons (pk-match-objects, k-count-objects, g1-recognise-tens-and-ones, g2-compare-numbers-to-1000, g3-add-up-to-two-4-digit-numbers-no-exchange, g4-multiply-a-2-digit-number-by-a-2-digit-number, g5-the-mean), every slide at 1366 x 768 and 1920 x 1080: nothing off the slide, under the bar, out of its box or over the badge; switch off without fill=1; no page errors. **537 passed, 0 failed** (again after the work-space change). Slide zoom range 0.81 to 2.
- Before / after screenshots (1366 x 768, guide closed): `handoff/slide-size-audit/pilot/<lesson>-sNN-before.png` / `-after.png` (all G2 slides; 6 to 8 key slides per other lesson).
- Round 2 (coordinator review of the G2 shots): each block grows on its own (instruction up to 2x, problem line up to 2.5x, picture up to 3x), and when they do not fit together the growth is pulled back evenly, so "621 > 6 ☐ 4" and "489 498 849 839" now grow like "153 ☐ 160". You Do and You Do answers: rows share the full height, text 48-52 px. Warm-up / check answers: the question is centered in the whole box; only if it would touch the pinned answer does it keep clear of the answer's band (then it sits slightly high). Let's learn: larger vocabulary chips. Grid paper snaps to whole squares (the test checks this and that it is not collapsed).
- Known limit: in a cell with a long line of text, the picture grows only as much as the text allows (warm-up "How many corners does a triangle have?"). A next step could size the picture apart from the text.
- menus_test NOT run for this step: the session's permission check refused to start the local web server. It must be run before any merge (`python3 -m http.server 8977`, `node lessons/_kit/handoff/team/tests/menus_test.js 8977`).

## Tests
- menus_test.js: 106 passed, 0 failed.

## Left
- Fixes wait for Tim (report first).

## Questions for Tim (each with a recommendation; also at the end of REPORT.md)
1. Fix approach: one player-side scale-up (content grows to the usable area, capped about 2x, centered) or per-kind CSS? Recommend the player scale-up, with 3 mockups first.
2. You Do list: rows share the height (2 columns over 6 problems)? Recommend yes.
3. Exit ticket: center each problem in its cell and enlarge (one cell full width when only one)? Recommend yes.
4. Prompt-only "Draw ..." slides: mark the space as a room-to-work box? Recommend yes (3 mockups).
