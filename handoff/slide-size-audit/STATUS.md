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

## Tests
- menus_test.js: 106 passed, 0 failed.

## Left
- Fixes wait for Tim (report first).

## Questions for Tim (each with a recommendation; also at the end of REPORT.md)
1. Fix approach: one player-side scale-up (content grows to the usable area, capped about 2x, centered) or per-kind CSS? Recommend the player scale-up, with 3 mockups first.
2. You Do list: rows share the height (2 columns over 6 problems)? Recommend yes.
3. Exit ticket: center each problem in its cell and enlarge (one cell full width when only one)? Recommend yes.
4. Prompt-only "Draw ..." slides: mark the space as a room-to-work box? Recommend yes (3 mockups).
