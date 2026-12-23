# HANDOFF: Awsaj WRM lessons (read this first)

Written 24 Nov 2026 so a fresh Claude Code session can carry on from cold. Teacher and owner: Tim (Grade 5 teacher and curriculum coordinator, Awsaj Academy, Doha; time zone Asia/Qatar). Keep this file and the branch pushed after every step.

## Fix next (Tim's last look, 24 Nov 21:20 Qatar; do these first)
Screenshots: lessons/_kit/handoff/tim-feedback-2026-11-24/ (calc-cells-too-small.png, money-box-tiny.png, double-number-line-one-line.png).
1. **Calculation cells still too small** (57 + 26 =, 506 − 248 = in the warm-up/check cells): small problem text, small answer box, small grid, lots of empty cell. Tim: "On these its still too small, not sure what rule we need or what design we need. Maybe no boxes? Maybe the whole area is graph paper within the box." Build each option on 2 or 3 sample cells (G2 and G4), show Tim, use his pick everywhere:
   - (a) Whole cell is grid paper edge to edge (G4/5 8 mm squares, bigger for lower grades), the problem in large type across the top, no answer box: the answer is written on the grid.
   - (b) Problem in large type (about 0.6 × ANS_H tall), a grid filling the rest of the cell width, and one large answer box under it about 2 × the digit height.
   - (c) No grid in small cells: problem large and centered, answer box the same height as the digits and wide enough for the answer; grid only in full-width cells.
   Add to check_layout.py: problem text, answer space and grid scale to the cell; FAIL when more than a set share (suggest 35%) of a calculation cell is empty.
2. **Money cell** ("1 dollar. [ ] ¢", G3 Understand improper fractions low warm-up, defs/g3_understand_improper_fractions.py line 29): box tiny, wording odd. Use "1 dollar = [ ] ¢" with a full-size box (ANS_H) and a generic money picture (plain $1 note or 100¢ circle, lessons.coins_svg).
3. **"Where is 5/4? Use the double number line."** (G3 Understand improper fractions, page 2): Tim reads it as an error, because the words say double number line but one line shows (labels above and below one line, plus a floating 1 1/4). Fix: draw two separate aligned lines (wholes and mixed numbers on the top line, quarters on the bottom line, dashed links between equal points), or change the wording to "Use the number line." Check every "double number line" item the same way: defs/g3_understand_improper_fractions.py, defs/g3_equivalent_fractions_on_a_number_line.py, defs/_w09_g3g4.py. New README rule: wording must match the picture.
4. **Page caps still over** (Tim not yet answered): K 5 pages (cap 4), G2 6 (cap 5). Suggested: shorten G2's exit to one × and one ÷ fact, and move more K We Do to Extra Practice. G5's two exit problems take more than half a page (one exit problem for G3 to G5 too?). Ask Tim.
5. **Teacher wording layout** (Tim): colored headings and shading per part, student-facing words first ("In this lesson we will ..."), teacher notes under. See README "Teacher wording layout". Not built.
6. Then the rest of "Next steps, in order" below, then rebuild the 7 samples (scripts/samp.sh), run check_layout.py, and send them to Tim. Push to main only on his yes.

## Tim's answers, 24 Nov evening (Q1 to Q15; these override older notes)
1. **Warm-up:** ONE set of 4 large boxes (no ★ / ★★ sides). Boxes 1 to 2 easier, 3 to 4 harder.
2. **Warm-up layout:** 2×2 grid of large boxes (about 90 × 65 mm); a box takes a full row only when its picture needs it.
3. **Calculation cells:** Option A everywhere. The whole cell is grid paper, edge to edge (G4/5 8 mm squares, bigger for lower grades), the problem in large type across the top, no answer box: the answer is written on the grid. Sample page: Tim saw A, B, C side by side.
4. **Answer boxes elsewhere** (sentence frames, number sentences, pictures): tall, at least the grade's box height, width fitted to the expected answer (option 1 of the box samples).
5. **K page cap:** hold 4 pages; move the last We Do and the ★★★ You Do problems to Extra Practice; pictures stay full size.
6. **Exit ticket (all grades):** if it fits in half a page, leave it; otherwise make it a little smaller; if still too tall, keep one exit problem (the other goes to Extra Practice).
7. **Money amounts of 100 or more:** up to G2 write the small unit (120 dirhams); from G3 write riyals with dirhams (QR 1.20).
8. **Currency:** Qatari money everywhere: generic riyal (QR) notes and dirham coins (1, 5, 10, 25, 50 dh; 100 dh = QR 1), plain circles and notes, no real designs. Replaces $ and ¢ in every lesson, the money tool and the word bank.
9. **Teacher wording layout:** student-facing line first ("In this lesson we will ..."), then shaded blocks with colored headings (Say, Do, Watch for, ELL / Tier 2), one short line each.
10. **Arabic key words** (Arabic script + English-letter transliteration, key words only): sheet vocab box, Learn slide, AND the teacher guide.
11. **Spaced warm-ups:** the 4 boxes rotate through time (last week, last month, last term or earlier grade, fluency) and through strands.
12. **Number-line tool:** jumps appear one by one, with a "Show all" button.
13. **Sign-off:** after Tim approves the 7 samples, publish each rollout batch once it passes check_layout.py and a visual review, then send Tim a short summary.
14. **Rollout order:** the current week (W11) first, then 3 weeks ahead (W12 to W14), then 4 weeks back (W07 to W10), then forward from W15 through the year, then back to W01.
15c. Coin labels (Tim, 24 Nov; changed 27 Nov, decimals start where the CCSS does): from G4 the generic coin circles show riyal decimals (0.01, 0.05, 0.10, 0.25, 0.50) and amounts read QR 1.25; K to G3 coins show whole dirhams (25 dh) and G3 amounts read "QR 1 and 25 dh" (no decimal point in G3). Still plain circles, no real designs.
15b. **Extra Practice PDF cap (Tim, 24 Nov):** at most 2 pages, every grade.
15. **Branches:** main stays frozen (live, 171 lessons) until Tim approves the samples; all work on drafts-w09. wip-lessons-w09-w13 deleted (its work is already on main).
Also 24 Nov: the pencil size control (thin / medium / thick, [ and ] keys) is live; nothing to build.

## Plan (agreed 24 Nov evening)
1. Samples (drafts-w09, not live): build the answers above into render_sheet2.py / render_sheet_weasy.py / render_html.py and the 7 sample defs: 4-box 2×2 spaced warm-up (sheet and slide), option-A grid calculation cells, fitted tall boxes, K cap 4, exit rule, Qatari money (lessons.coins_svg and notes, money tool), teacher wording layout (player guide panel + slide notes), Arabic key words in vocab box, Learn slide and guide, wording matches picture (double number line). Add check_layout.py rules: calc cells option A, empty share of a cell under 35%, box height and fit, money words (no $, ¢, US coin names). Rebuild with samp.sh, check, send to Tim.
2. Player and tools: Extra Practice button; number-line jumps one by one + Show all; dock / two tools at once; zoom to the problem with a settings switch; try tools3d and toolscol in a browser; update both tool catalogues.
3. Rollout in the Q14 order, batch by week: rewrite warm-ups to 4 spaced boxes, convert money in every def, teacher notes (intro, steps, tools) on every problem, word bank, Arabic, US spelling; render, check_layout, visual review, publish to main, summary to Tim.
4. Keep building new weeks and the CCSS build lessons to the final spec.

## Where things are
- Repo: timjmills/awsajacademymath. Live site: the Cloudflare Worker awsaj-math at https://awsaj-math.tjm-my-worker.workers.dev (GitHub is no longer used).
- Work branch: `drafts-w09` (draft PR #1). Everything below that is "not live" sits here. Push to main ONLY when Tim approves the samples.
- Lesson kit: lessons/_kit. Lesson data: lessons/_kit/defs/*.py (203 defs, 171 live). Rules and spec: lessons/README.md (read "Design rules (make and check)", "Teacher notes and tools", "Fixed math words", "Student sheet layout").
- Handoff material: lessons/_kit/handoff/ (briefs for the next builds, review reports with teacher-decide items, tools catalogue sources, samp.sh, pacing.json, old working notes).
- Copy of this file for Tim: /mnt/project-files/wrm-handoff/HANDOFF.md (Claude Duet project folder).

## How to build, check and publish
- Sheets: `cd lessons/_kit && python3 render_sheet_weasy.py OUT_DIR -j 4 ID ...` (WeasyPrint; never Chrome). Report prints pages, level and overflow per lesson.
- 7 sample lessons: PK_1_more, K_Count_from_50_to_100, G1_Count_on_to_120, G2_The_3_times_table, G3_Understand_improper_fractions, G4_Multiples, G5_Solve_multi_step_problems. Render them with `bash lessons/_kit/handoff/scripts/samp.sh /tmp/samples` (PNG contact sheets *_all.png to look at).
- Site pages (slides + player data + sheet.pdf + index.json): `python3 render_site.py [ID]`. Then draft-check overflow (lessons/draft-check.html) and look at sheets before pushing.
- Publish: merge drafts-w09 into main (or cherry-pick), re-render changed lessons, push main, check the live sheet view in a browser. Commit with explicit paths, never `git commit -a`, no force-push.
- Content rules: no em dashes; no pig-related words (pig, hog, ham, pork, lard, sow, bacon); DMSB long division; the multiplication chart is read down the columns; never "add a zero" or "move the decimal point"; no "Tiny": find-the-mistake problems use a local first name (lessons/_kit/tiny_names.py); don't guess pronouns; contexts fit a school in Qatar.

## State on drafts-w09 (24 Nov, evening)
Done and committed (samples only, NOT live):
- Sheet design per Tim's 10 points (render_sheet2.py `_answers`, `_pull`, ANS_H box heights PK4 22 / K 20 / G1 18 / G2 17 / G3 16 / G4 15 / G5 15 mm, centered answer lines, no split problems, merged sequences, page-1 step t4, G4/5 pictures 34 mm, grid to the sides, G4/5 8 mm squares, "I can do this." / "I need more practice."). Commit bd5c8d0.
- Last sample render: PK4 3, K 6, G1 8, G2 8, G3 7, G4 5, G5 5 pages, no overflow. These are over the new page caps (next step 1).
- Player tools that open preloaded with the problem's numbers (number line, hundred square, ten frame, counters, multiplication chart, place value chart, grid): commit 7c5f167.
- New tools in lessons/player/tools.js + tools.css (spec lessons/_kit/TOOLS_SPEC.md): bar model, part-whole, fraction bar, array, equal groups, clock, generic money ($ or QR notes, ¢ coins, QR coins show "25 dh"), rekenrek, number track, bundles, place value chart (millions to thousandths, counters, exchange, written number), mixed numbers (squares or circles), compare fraction number lines. Commit d63fc38.
- Teacher notes format (intro, steps, tools per problem) in the 7 samples: commit 136eb53.
- Generic coin pictures on sheets: lessons.coins_svg (plain circles with "25¢").
- 2D shapes, 3D shapes and volume explorer: lessons/player/tools3d.js + tools3d.css (keys shapes2d, shapes3d, volume; cfg in TOOLS_SPEC.md), loaded by render_site.py after tools.js. jsdom smoke test 56 checks, 0 failures; not yet tried in a real browser. Lesson pages need a re-render to load it. Volume turns in 90° steps only; 3D view has no perspective.

## Tim's decisions today (his words where quoted)
- Design: the 10 points, now README "Design rules (make and check)". "Put all these design directions in the MD to make and check for." "Ask me more question for the design if needed and record in MD."
- Money: "Don't have US money problems because we are in Qatar have generic money using circles with amounts of cents 25 cent sign." Then "and generic dollars or riyal": plain notes, $ or QR (QR 5), no real designs. About 30 other defs still use US coin helpers (e.g. g1_count_in_3s, g3_equivalent_fractions_on_a_number_line, defs/_g2_mult.py): convert in the rollout.
- Tools: "you pull it up and it automatically has the problem in it", free setting optional. Tools asked for: "decimal place value as well and all the way to millions. adding the counters and the show of the number"; "visualiser of mixed numbers/improper fractions as squares or circles"; "fraction number lines and comparing fraction number lines"; "3d versions of shapes and 2d versions of shapes"; "volume explorer". Each goes in the catalogue (lessons/_kit/TOOLS_CATALOGUE.md), the build list and the README tool list.
- Column method tool (Tim): "a column addition subtraction multiplication division tool that lines the given problem up, shows place value of each part, can be written the problem OR step by step shows the working out of the problem, including the crossing, writing above or below, etc. 2 settings: step by step or manual write and solve." Division uses DMSB. Brief: handoff/briefs/G_column.md (key `column`, files lessons/player/toolscol.js/css).
- Two tools at once (Tim): "two tools could be used at once so to show either the 100 chart or the multiplication chart as well while having this tool open OR just have one open while you write on the presentation or PDF." Now: player.js panel() already lets several different tools be open together; each panel moves, folds (▾), resizes and zooms, and the pen layer (#ink) works on the slide wherever no panel covers it. To do: a "Side by side" button that docks open panels in a column at the right edge so the writing area stays clear; check the pen also works on the student-page (PDF) view with a panel open; add a "Two tools at once" note to TOOLS_SPEC.md.
- Zoom to the problem (Tim): "if you have a tool out and you are using the presentation or the PDF have it zoom in just on that problem so that the one problem and the tool/tools can fit and then you can zoom back out when you click out or x out." Pen still writes on the zoomed problem. Tim: "also have a button in settings that can turn this off" (switch, on by default, remembered in localStorage), for teachers who want just the PDF. The zoomed view shows the problem, the tool(s) and that problem's teacher wording together. Tim: "teacher wording could go on the top or the bottom if needed to fit the problem and tool. Also the tool could be a popup as well." Built with the dock work (H_dock.md, dock.js).
- Corbett: "look at the 5 a day from corbett maths primary to get an idea of good problem types for grades 4-5 also note the spacing they have also let this influence the lower grades" and "corbett has nice visuals for most problems". What we took (read as text only; the PDFs and images were blocked): 5 short mixed-strand questions a day, bare calculations plus reasoning items, one problem per bordered box with mostly blank working space, short command-verb questions, units printed after the answer box, picture-led items with circle or tick answers for younger levels, levels by difficulty, spiral review. Use our own questions and our own drawings, never copies.
- Approved improvements (24 Nov 17:41): 1 page caps "yes, any extra problems come up on a second PDF sheet called Extra Practice. Put at end of presentation as Extra Practice"; 2 "Yes go ahead with automatic layout check"; 3 "standard language across grades, simple ELL SPED friendly but still accurate"; 4 "spaced warm-ups similar to corbett for all grades"; 5 "weekly decisions"; 6 "US spelling"; 7 "Arabic key words on student and presentation slides/teacher wording if appropriate". Caps used: PK4 2, K 4, G1 to G5 5 (suggested, Tim said yes without numbers).
- Arabic: "with the arabic have english letter equivalent for those who cannot read arabic script, only use for key words not sentences." Show Arabic script plus a transliteration, key words only.
- "make exit tickets half a page so the other half can be practice." Counts toward the caps.
- NOT approved: exit ticket taps in the player. Leave out.
- Teacher wording layout (24 Nov, 21:15): "using background shading and color headings to differentiate parts of teacher wording as it's difficult to read all unbroken"; "begin with student facing wording ('In this lesson we will') but teacher facing notes underneath student wording for lessons, explanations, problems etc." Rule in README "Teacher wording layout". NOT BUILT.
- Earlier standing asks: build and check with agent teams, then update the website; push to main only on Tim's approval of checked work; no errors, gaps or omissions against the spec; grid paper for problems that need ordered working; PK4 one lesson per topic, picture based; teacher notes introduce each problem and go step by step in minimal, consistent math language, list suggested tools per problem; samples first, then all lessons.

## Tonight's requests: done or not (24 Nov, 21:30 Qatar)
- Page caps PK4 2 / K 4 / G1-G5 5 + Extra Practice PDF + Extra Practice slides: DONE (1dac3c9). Tim's "Yes" trims (one exit problem K to G2, last We Do may move, PK4 keeps ★ and ★★) and the layout fixes (exit planned at half a page and never stretched, page-1 box floor 0.76 × ANS_H and at most 2.1× wider than tall, G4/5 page-1 grids kept at 8 mm, answer units split only at top level): DONE (bed3ed7). Rep `extra` is now a list of [kind, index] pairs (kind wedo/youdo/exit); Extra Practice runs in lesson order.
  Rebuilt samples (SPACED off, 24 Nov): lessons/_kit/handoff/samples/2026-11-24-page-caps/ (main PDF, _extra.pdf, *_all.png contact sheets, json). Pages main (cap) + extra: PK 2 (2) + 1, K 5 (4) OVER + 2, G1 5 (5) + 2, G2 6 (5) OVER + 2, G3 5 (5) + 3, G4 5 (5) + 0, G5 5 (5) + 0. check_layout.py: 1 PASS, 3 WARN, 3 FAIL (K over cap; G2 over cap and exit 169 mm, taller than half a page; G5 two-problem exit 160 mm). WARNs: G4/5 page-1 boxes 11.4 mm (want 13.5), digits small beside boxes, page-1 grids 9.3 mm and short of the sides. G1 once showed a page-1 overflow in one render and passed the next: recheck. With SPACED=1 two more page-1 Warm-up 3 boxes fail (G2 10.3 mm, G3 9.5 mm).
- Half-page exit ticket with "I can do this." / "I need more practice.": built, height cap fix in progress (above).
- Automatic layout check: DONE (check_layout.py, ae02d5f).
- Weekly decisions page: DONE (make_decisions.py, decisions/2026-11-23.md). Not yet sent to Tim. Rerun after the word bank is final (delete decisions/numbers.json first).
- US spelling: DONE (261d9af) except README colour/practises/neighbouring lines.
- Column method tool: DONE (toolscol.js/css) and loaded by render_site.py after tools3d (bed3ed7). Lesson pages need a re-render to pick it up.
- Two tools at once + zoom to the problem (problem, tools, teacher wording strip top or bottom; tool beside or as popup) + settings switch to turn zoom off (for teachers who want just the PDF): NOT DONE. lessons/player/dock.js/css is a partial first version (passes node --check, untested, not loaded). Finish per briefs/H_dock.md plus the README Player paragraph.
- Word bank + sentence frames + Arabic key words with English-letter transliteration: PARTIAL. wordbank.py (ar(), translit()) and WORDBANK.md exist; 6 sample defs got standard wording (G4_Multiples lives in lessons.py, not done). NOT DONE: showing Arabic + transliteration on the sheet vocab box and slides (render_sheet2 vocab box, render_html learn slide; needs an Arabic font for WeasyPrint, check `fc-list :lang=ar`). Key words only, never sentences.
- Spaced warm-ups (Corbett model with visuals): PARTIAL. spaced.py + schedule.json + hook in lessons.py, OFF by default (SPACED=1 to try). Not yet checked on the samples' page 1.
- Arabic transliteration rule, Corbett visuals rule, half-page exit rule, zoom rules: in README.

## All files and history (for Claude Code)
Everything from the 24 Nov session is on drafts-w09 under lessons/_kit/handoff/ (Tim asked for all of it on this branch):
- briefs/: build briefs (COMMON.md first, A_caps to H_dock, WARM_BRIEF).
- reviews/: review reports with teacher-decide items.
- tools/: tool spec, catalogue sources, tool list, vocab, lesson_tools.json, assign.json.
- scripts/: samp.sh (render the 7 samples), pacing.json (week dates), wtmpl.py.
- working-notes.md: the session's working notes (history of decisions and what was tried).
- spelling_render_files.patch: US spelling hunks still to apply.
- samples/2026-11-24-page-caps/: the 7 rebuilt samples (latest).
- samples/earlier-samp3, earlier-samp4, earlier-samp5: earlier sample rounds (PDF, json, contact sheets).
- samples/earlier-wrm-sheet-samples/, samples/earlier-wrm-size-preview/: the sets Tim saw in the project folder (new sizes, bigger PK to G3, fill the box, writing-space sizes by grade).
- history/team7/: the builder briefs and reports from tonight's team (A caps, B check, C words, D spaced, E spelling, F decisions, G column, H dock) as md/json/svg, plus A/final2 render PDFs and contact sheets.
- history/review-w09/: W09 G3/G4 review (PDFs, pages, html, scripts).
- history/scripts/: one-off scripts used while building (notes = teacher-note writers per grade, warm and warmK = warm-up builders, variety = problem-variety fixes).
- history/task-notes/: thread task notes from the project folder.
- tim-feedback-2026-11-24/: Tim's last three screenshots (see Fix next).
Design docs elsewhere in the repo: lessons/README.md (design rules), lessons/_kit/TOOLS_SPEC.md, lessons/_kit/TOOLS_CATALOGUE.md, lessons/_kit/WORDBANK.md, lessons/_kit/SPACED.md, lessons/_kit/decisions/.

## Next steps, in order
Each has a ready brief in lessons/_kit/handoff/briefs/ (COMMON.md first). Builders A to F were started and stopped at once, so none of them changed files.
1. Page caps, Extra Practice PDF and slides, half-page exit ticket (A_caps.md): BUILT (1dac3c9, bed3ed7); K and G2 still over the cap, G2 and G5 exits taller than half a page, pending Tim's answers (Open questions). Player still needs an Extra Practice button when LESSON.extra is set (player.js). Files: render_sheet2.py, render_sheet_weasy.py, render_html.py, render_site.py. Keep the first ★, ★★, ★★★ You Do on the main sheet; move the rest to extra.pdf and to an Extra Practice section after the exit ticket. Support an optional L['slug'] so title spelling changes keep live URLs.
2. Automatic layout check: BUILT, lessons/_kit/check_layout.py (commit ae02d5f; `cd lessons/_kit && python3 check_layout.py [IDS] [--all] -j 4`, exit 1 on FAIL). Findings sent to the renderer: exit too tall, page-1 boxes and G4/5 page-1 grids too small, nested answer units. Checker questions for Tim: digit size threshold (0.5 of box), page-1 exceptions, G4/5 grid squares growing past 8 mm, require taller-than-wide boxes? Original spec (B_check.md): overflow, caps, exit half page, box sizes vs ANS_H, box shape, number size vs box, centering, no splits, unused space, grid to the sides, banned words, UK spellings, US coin names. Run before any sample goes to Tim.
3. Rebuilt 7 samples sent to Tim 24 Nov (samples/2026-11-24-page-caps). Wait for his yes and his answers before the rollout.
4. US spelling: DONE in defs, lessons.py, svg.py, player.js and the catalogue (commit 261d9af; 3 titles changed and keep their old slug via L['slug'], which render_site.slug must honour). Still to apply: lessons/_kit/handoff/spelling_render_files.patch hunks for render_html.py and render_slides.py ("coloured pen"), and README colour/practises/neighbouring lines.
5. Word bank, sentence frames and Arabic key words (C_words.md): lessons/_kit/wordbank.py with ar(term), WORDBANK.md, apply to sample notes; Arabic plus an English-letter transliteration under key terms (key words only, never sentences) on the sheet vocab box and slides (needs an Arabic font for WeasyPrint; check `fc-list :lang=ar`). Flag unsure Arabic terms for Tim.
6. Spaced warm-ups (D_spaced.md): schedule (handoff/scripts/pacing.json has week dates), tag all problems by standard, rows from last week / last month / last term / fluency, mostly with visuals, hook in lessons.py.
7. Weekly decisions page: BUILT, lessons/_kit/make_decisions.py, page lessons/_kit/decisions/2026-11-23.md (copy in /mnt/project-files/wrm-decisions/). `python3 make_decisions.py` rebuilds; `--answer 2026-11-23 "1B 2A"` records Tim's reply; `--check` lists missed review points. After the word bank lands, delete decisions/numbers.json and rerun before Tim first sees it. Spec (F_decide.md): one page per week of teacher-decide items from handoff/reviews/*.md and the Arabic flags; copy to /mnt/project-files/wrm-decisions/.
8. Two tools at once: dock panels side by side, pen works under/around them on slides and PDF view (see decision above). Column method tool: BUILT, lessons/player/toolscol.js/css (416 jsdom checks pass), in TOOLS_SPEC.md; now loaded by render_site.py (bed3ed7); still add it to both tool catalogues. Questions: addition regrouping below or above; 0 on top when the first digit is too small; Tth/Hth headers; mark crossing out in manual mode; decimal division not built. Try tools3d (2D, 3D, volume) in a browser; update TOOLS_CATALOGUE.md and /mnt/project-files/wrm-tools/Digital tools catalogue.md with all new tools and generic money.
9. Teacher wording layout (README "Teacher wording layout"): in player.js guide panel and render_html.py teacher notes, each part (lesson intro, explanation, problem, exit) gets a colored heading and shaded background; student-facing words first ("In this lesson we will ..."), teacher notes underneath. Add a student-facing line to each sample def's intro if missing. Rebuild the 7 samples and send to Tim.
10. After Tim approves samples: roll out to all 171 lessons (new sheet layout, caps, extra practice, generic money in ~30 defs, teacher notes intro/steps/tools on every problem, spaced warm-ups, spelling, Arabic), render, check, publish to main, check live.

## Open questions for Tim
- From the rebuilt samples: may G2's exit problem be shorter (one × and one ÷ fact)? Should G3 to G5 also keep one exit problem on the sheet (G5's two 2-step problems are 160 mm)? K can't reach 4 pages even with We Do 4 moved: accept 5, or move more We Do?
- Page caps: ANSWERED 24 Nov 17:57Z, Tim said "Yes" to: one exit ticket problem on the K, G1 and G2 sheets (the rest go to Extra Practice); the last We Do may move to Extra Practice when a sheet is still over its cap; PK4 keeps only the first ★ and ★★ You Do. Built (bed3ed7).
- Box shape: "twice as tall as wide" literally (2:1), or taller than before with width fitted to the answer (current build)?
- Money amounts of 100¢ and more: write $1.00 or 100¢?
- Money tool: a plain-number price counts as whole dollars/riyals when notes are shown. OK?
- Number-line tool: jumps start hidden and appear one by one. OK, or show all at once?
- Old earlier question: rebuild all 171 sheets with the new layout and put them live, extra pages included?
- Teacher-decide items from reviews: in lessons/_kit/handoff/reviews/ (decisions page will gather them).

### Open question for Tim (from coin labels)
- From G3, amounts under 1 riyal are written "QR 0.75" (to match coins reading 0.25), not "75 dirhams". Confirm or change.

- Answer boxes (Tim, 24 Nov, replaces "tall" in Q4): landscape like a picture frame. Height = the grade box height; width = the bigger of the fitted answer width and 1.5 x height (G2: 17 mm tall, at least 26 mm wide).
- Fill the cell (Tim, 24 Nov): pictures (ten frames, counters, models) scale UP to fill the free space in their cell; choice and answer boxes grow with them. No big empty bands under a small picture.
- PK batch 1 (for Tim): CCSS labels written by us for Match objects, Match pictures and objects, Identify a set (K.MD.B.3 readiness) and Explore simple patterns (readiness, no code): confirm. Compare capacity uses a camel instead of WRM's giraffe. W01 warm-ups review colors and shapes from before school.
- PK batch 4 (for Tim): two PK lessons are titled "Compare capacity" (autumn B2 S3 and spring); the spring one has id PK_Compare_capacity_spring. Word bank needs Arabic for full, pair, short, different; "long" should be طويل (tawil) not الطول. "ladybird" written "ladybug", "pebbles" written "stones".
- PK batch 3 (for Tim): second "Compare mass" (spring, PK_Compare_mass_spring). PK warm-up count: brief says 2 boxes, PK_1_more sample has 4 (2x2); batches 1-4 mostly used 2. Tim to choose 2 or 4 for PK.
- PK batch 2 (for Tim): 10 of 11 built. Subitise 4 and 5 is an older lesson (title spelled "Subitize") still in the old design: to upgrade. Titles keep the site's "Subitise" spelling so links match; lesson text says "subitize". WRM horses drawn as sheep; "Mama Bear, Papa Bear".
- PK warm-up (Tim, 24 Nov): PK uses the same 4 boxes in a 2x2 grid as other grades (not 2).
- Picture + sentence in one cell (Tim, 24 Nov): stack them, picture big on top (full width), the number sentence below in large type with landscape boxes. Never a small picture beside small text. Digits at least half the box height.
- Samples (24 Nov): Tim approved the 7 samples; only flag was the picture+sentence stacking (being fixed). After that fix: roll out to live lessons in the Q14 order.
- CCSS batch 1 (for Tim): 8 lessons. G2 inch rulers on the sheet are not true size (guide says measure real objects with a real ruler). K sort and K build-shapes have 2 I Do to hold 4 pages.
- Every PDF is also saved as HTML (Tim, 24 Nov): sheet.html beside sheet.pdf, extra.html beside extra.pdf, so pages are easy to update. The real source is still the lesson defs file.
- Sheet HTML hooks (Tim, 24 Nov): every problem in sheet.html and extra.html links to its own teacher wording and tools in the player (data-q per problem).
- PK batch 8 (for Tim): sharing/grouping lessons (B16 S1-3) carry 'K.CC.B.5 (readiness)', pacing has no code: keep or blank? No pattern-block/tangram tool yet (uses 2D/3D shapes tools). Third duplicate title: Find 2-D shapes within 3-D shapes (W24 and W32).
- PK batch 7 (for Tim): Al Sadu woven band + floor tiles as Qatar pattern context; names Tiny (they), Amir, Noor, Mo, Ali, Sara; take-away uses 'Draw an X on' (Cross out not in verb list: add it?); WRM slide error fixed (11 comes after 10, not 12).

### Decisions taken as recommended (Tim, 24 Nov: "do everything as recommended")
- G3 up: amounts under 1 riyal written QR 0.75.
- Our CCSS readiness labels on PK lessons stay (incl. K.CC.B.5 readiness on sharing/grouping).
- Same-title lessons link by week on the site.
- "Cross out" added to the command-verb list.
- Titles keep site spelling where they are site titles, but UK spellings in site titles are changed to US in the site data too ("centimetres" -> "centimeters"), then lessons follow.
- CCSS build numbers follow the site's current PACING build order; older defs are renumbered.
- Missing Arabic words are added to the word bank and flagged "check" for Tim.
- K and G2 page caps: move more We Do to Extra Practice (keep 2 on the sheet).
- Tools that show "Coming soon" and are used by lessons get built (pattern blocks/tangram, ruler, unit measure, pattern maker, dice, fingers, bar model, dots).
- CCSS batch 4 (for Tim): G4 line plots label in one denominator (2/8 not 1/4) for easy subtraction; G3 line plot reduces (1 1/2).
- Navigation (Tim, 24 Nov): READY opens a popup (Presentation / Student sheet / Extra Practice); READY entries first in the paperclip; prominent Print button in the player (Student sheet or Extra Practice); a Contents menu to jump to any section/problem in the slides or the PDF.
- Print teacher wording (Tim, 24 Nov): Print menu also offers Teacher wording for the Lesson, the Extra Practice, or both (for small groups), as a clean A4 document.
- Teacher wording builds understanding, not only steps (Tim, 24 Nov): every note, and ELL / Tier 2 / SPED support above all, grows conceptual understanding along with procedural fluency. Steps say HOW; the Point and Say lines also say WHY (the model or picture shows the idea: "8 quarters make 2 wholes because 4 quarters fill 1 bar"). Supports keep the thinking (concrete, then picture, then symbols; ask "How do you know?"; link back to the model), they never replace it with a trick or a rule to memorize.
- Teacher wording formats (Tim, 24 Nov): on screen = Teacher script (Say biggest, numbered steps, Watch/ELL/Tier 2/Point as tap chips) with an Expand all toggle; print = choice of Cards (portrait) or Table (landscape), for Lesson / Extra Practice / Both.
- Spelling: WRM step titles with UK spelling (Recognise, Subitise, metres...) stay as-is in site data for now (resources match by title); later: US display with UK/US-tolerant matching. Word bank: 181 Arabic terms marked check for Tim (WORDBANK.md).
- Working grids (Tim, 24 Nov): graph paper in a cell always fills all the space left, down to the bottom edge and side to side. No blank band under the grid.
- Publishing (Tim, 24 Nov): push lessons to main as soon as they are checked and pass (audit 0 missing + check_layout 0 FAIL), batch by batch, via lessons/_kit/publish_main.py.
- Fractions (Tim, 24 Nov): NEVER write a fraction with a slash (4/6) anywhere students or teachers read: sheets, slides, answers, notes, prints. Always stacked: numerator over a bar over denominator; mixed numbers = whole number + stacked fraction. Fraction answer boxes are stacked too (box over bar over box). The renderer converts a/b in text; in SVG pictures draw fractions stacked (svg.py helpers).
- Unit books (Tim, 24 Nov): per grade, a printable student book PDF for each unit (cover, contents, lesson sheets each starting on a right-hand page, Extra Practice section, page numbers) plus a full-year book; built by lessons/_kit/build_books.py, re-run when lessons are added.
- CCSS tests (Tim, 24 Nov): every problem type on our CCSS domain tests must be explicitly taught and practised in the lessons (same format and skill). See lessons/_kit/handoff/team/tests/gaps_by_lesson.md (when present) and add the listed types to your lessons.
- Never overflow (Tim, 24 Nov): nothing crosses a cell edge. A number sentence that is too wide wraps so "= [box]" goes on its own line. Operators (+ - x / =) are the same size as the digits.
- Multi-step problems (Tim, 24 Nov): any multi-step problem (word problems with 2+ steps, change, compare-then-total, etc.) gets its own working area of grid paper next to it (full row: problem left, grid right; or grid below to the bottom). Mark it work=True in the problem dict. Amounts never break across lines (QR 1.35 stays together); numbers inside sentences stay the sentence size.
- Test formats (Tim, 24 Nov, from the CCSS test review): practise the test formats too: column (vertical) + and - from G1, 3-4 option multiple choice and "circle all that apply", "Explain why" items, true/false equations. Add the problem types listed for your lesson in lessons/_kit/handoff/team/tests/gaps_by_lesson.md.
- CCSS tests (for Tim): G2 money item and G4 OA items use US dollars/coins: change the test items to QR/dh? Answer-key errors: G3 OA '8 rows of 4 seeds' key says 5 (answer 32); G4 OA buses key says '60 chocolate cones' (answer 6 buses).
- Zero errors (Tim, 24 Nov): no errors, bugs, omissions or gaps. Every lesson gets an independent fresh-eyes review (answers, picture/word match, notes, sections, rules) and the site gets a full crawl (every link, lesson, slide, tool, print) before and after publishing; findings are fixed, logged in lessons/_kit/handoff/team/qa/.
- yb18 (for Tim): K_1_more_1_less kept on Y1 Spring B3 S8 (numbers to 50) though pacing lists B12 S5 (within 100): which? G1 support fraction lessons tagged 1.G.A.3 and use earlier WRM fraction steps.
- yb17 (for Tim): WRM Y5 add-fraction steps (related denominators, 5.NF level) carry the site tag 4.NF.B.3; G5 lessons carry 4.NF.A.1/A.2 site codes; Decimal sequences has no CCSS on the site.
- K page cap (decided as recommended, 24 Nov): K keeps the 4-page cap; at most 2 fact lines / number sentences per K problem; extra goes to later problems / Extra Practice. Boxes stay grade size.
- yb02 (for Tim): G1 lesson title kept as US 'Recognize tens and ones' (site list says Recognise). Word bank 'tens' = عشرات ('asharat) expected; check (bank had 'ashara).
- yb40 (for Tim): Ordinal numbers labelled K.CC.B.4 (readiness) (no site code): confirm. K 'groups of tens' uses '___ tens and ___ ones'.
- K page cap result (for Tim): K sheets now hold 2 I Do, 3-4 We Do, 4-6 You Do; some K problems ask for one sentence and students say the swapped fact aloud; pictures on pages 2-3 print smaller (part-whole ~26 mm); Systematic bonds ladder boxes ~12-15 mm (under the 20 mm K size). Alternative: allow K 5 pages. G3 Two-step now has 1 I Do.
- yb39 (for Tim): G2 support lessons use site codes 3.NF.A.1 + 3.OA.A.2/A.3; G4 Thousandths built from Guide D (slides did not convert).
- yb47 (for Tim): CCSS labels added for support lessons with no site code: Draw polygons 2.G.A.1; Use scales 2.MD.B.6; mass/capacity 2.MD.B.6 + 3.MD.A.2; equivalent mass/capacity 2.NBT.B.7 + 3.MD.A.2 (confirm). G3 rectilinear shapes not to scale (all lengths labeled).
- yb23 (for Tim): site title 'Recognise notes (US: dollars & cents)' must change (lesson uses QR notes): rename in site data to 'Recognise notes (QR riyals)' and keep slug. CCSS labels added: K Recognise notes 2.MD.C.8 (readiness); K Unitising K.CC.A.1 + 2.MD.C.8 (readiness); G1 Non-unit fractions 1.G.A.3 + 3.NF.A.1.
- yb48 (for Tim): 'Understand angles as turns' and 'Identify angles' built as G3 lessons (site also lists them in G4 W21). Support lesson CCSS: 4.MD.A.1; Convert units of length 4.MD.A.1 + 5.MD.A.1.
- yb56 (for Tim): Estimate volume labelled 5.MD.C.3, 5.MD.C.4 (readiness): confirm. G5 Dual bar charts keeps site code 3.MD.B.3. Text uses analog clock, double bar graph, rectangular prism, line of reflection.
- yb55 (for Tim): CCSS labels added: compare angles 4.MD.C.5 (readiness); K matching K.CC.C.6 (readiness); Make 3D shapes 2.G.A.1. Data lessons say bar graph / picture graph (titles keep 'bar charts'); 3D shapes says rectangular prism and clay balls (WRM: cuboid, marshmallows).
- yb57 (for Tim): CCSS left blank on K, G1 and three G2 support lessons (related standard named in each def); G3 Interpret charts and Comparison set to 3.MD.B.3, Polygons 3.G.A.1. G3 Interpret charts dropped 2 We Do to give bar-graph drawing room.
- yb58 (for Tim): G1 money amounts are all-dirhams or all-riyals (no mixing). G3 translation answers: number of squares + arrow box. G5 missing angles leaves out isosceles/decimal cases (not in G5 pacing); exit angles changed to 58 and 37 degrees so the triangle is drawn true.
- yb65 (for Tim): G1 thermometers drawn lying flat (upright ones shrank too small). K 'Less than, greater than, equal to' overlaps K Compare numbers (focus: say the sentence, draw to match a sign). G1 Divide by 5 uses batch codes 3.OA.A.2, 3.OA.C.7.
- yb67 (for Tim): G2 millilitres lesson labelled 2.MD.B.6 + 3.MD.A.2 (no site code). G1 Measure in litres coded 3.MD.A.2 but stays within 100 L, no conversion (WRM Y2).
- Slash fractions (Tim, 25 Nov): don't worry about them; no longer block publishing (WARN only). The renderer still stacks fractions.
- Stacked fractions stay (Tim, 25 Nov): keep rendering fractions stacked; only the publish block was removed.
- Slash fractions to fix later: lessons/_kit/handoff/team/qa/slash_fractions_to_fix.md (rendered pages that still show a/b) and slash_fractions_in_defs.txt (defs that type a/b). Not a publish blocker.

## STATUS at pause (25 Nov ~02:50 UTC, usage nearly out)
- Built in the new design (drafts-w09): ~915 lessons (PK 105, K 119, G1 128, G2 142, G3 140, G4 147, G5 134). All 78 year batches launched; nearly all merged.
- Renderer: locked v6b (lessons/_kit/render_sheet2.py, render_sheet_weasy.py); full re-render of all new-design lessons done and merged (rrb0-3). Round 7 (systemic fixes) was in progress: see lessons/_kit/handoff/team/qa/round7_status.md if present.
- Still failing layout: ~210 lessons, lists in lessons/_kit/handoff/team/qa/rerender_fails_0..3.txt (ignore slash-fraction lines). Main causes: cell-edge overflow ~5 mm, answer line off center, bare number sentences too small for box (num-size), calc cells, page caps.
- Slash fractions: not a blocker; to fix later: lessons/_kit/handoff/team/qa/slash_fractions_to_fix.md.
- Live (main): publish loop lessons/_kit/publish_main.py (gate v7). Re-run: `cd lessons/_kit && python3 publish_main.py -j 4 --every 15`. Checker caches: branches chkb0-5 (publisher reads origin/chk* automatically).
- Content QA wave 2 (qa3-qa6) was interrupted; qa3-qa5 partially merged; logs in lessons/_kit/handoff/team/qa/.
- Next steps: 1) finish round 7 renderer fixes + re-render the 210; 2) content fix teams on what still fails; 3) finish QA wave 2 (QA2.md); 4) merge any remaining yb*/qa* branches; 5) rebuild unit books (lessons/_kit/build_books.py) and host them (Drive suggested); 6) Tim decisions listed above in this file.
- Round 7 renderer edits (unfinished, in the tree): see lessons/_kit/handoff/team/qa/round7_status.md. Samples 0 FAIL; calc-cell grid rule untested; re-render of the 210 stopped partway.

## NEW REQUESTS from Tim (25 Nov, queued for the restart after the weekly limit resets 26 Nov 22:00 UTC)
Do these together with round 7 (R7.md) and QA wave 3 (QA3.md); those sessions stopped on the weekly limit.
1. **Visual / concrete support card** for EVERY problem (warm-up, I Do, We Do, You Do, exit, Extra Practice): a new
   card the teacher opens only if needed, "Visual / concrete support": a concrete (manipulatives) way and a visual way to
   do the same problem for students who are not getting pen and paper, with directions, teacher wording, the player tool
   to open (pre-loaded) and ideas. It must build understanding (why), not tricks.
2. **Warm-ups get their own teacher wording and tools**, like every other problem (data-q hooks too).
3. **Tools pre-load the problem's values**: a place value chart opens with that problem's exact number; same for every
   tool (number line range/marks, fraction bars, base-10, money, clocks, arrays...).
4. **Docked tool can't be undocked/closed**: the X can go off screen. Keep the close/undock buttons always visible.
5. **Dragging a tool resizes it**: dragging must only move; resize only from a clear corner handle.
6. **Only ONE teacher guide at a time** (two showed at once: side + top/bottom). Setting: side, top or bottom; one guide.
7. **The whole current problem must always be visible** on screen (no cut-off; scale or scroll to fit).
8. **Fractions: a whole** (e.g. 10/10) shows a blue ring around all the parts to show it makes one whole.
9. **Practice too hard**: for operations problems, practice (warm-up, Extra Practice, fluency) is from at least one grade
   lower. Grade-level stars stay for the lesson's own skill.
10. **Answer boxes too small for long numbers** (millions, 3-place decimals). Recommended solution (decided as
    recommended unless Tim says otherwise):
    a. Size every answer box from its answer: width >= characters x 9 mm (G3-5; 11 mm K-2) + margin, still landscape.
    b. Answers of 5+ characters (or any decimal) get a **digit strip**: one square per digit, printed comma / decimal
       point, which also teaches place value. Short answers keep a box.
    c. Problems that need working keep the graph-paper work area beside them.
    Alternatives offered: (ii) graph paper only, no boxes; (iii) answer on a long line.
11. **Unit tests (design first, with Tim)**: custom pre- and post-tests in our style for every unit and grade; plus a
    vertical diagnostic per domain that runs across grades (PK-5) to find where a student's skills stop; needs a map
    of how units flow between grades (unit progression map). Design doc first, then build.
    DESIGN DONE (branch ut1, for Tim to approve): lessons/_kit/handoff/team/tests/UNIT_TEST_DESIGN.md (decisions at the
    end), unit_map.json / unit_map.md (98 core units, 12 strands, flows; rebuild with tests/build_unit_map.py). Not built yet.
12. **Print checklist** (player Print button and site READY popup): a small checklist of parts, then "Open in new tab"
    to print or save as PDF. Parts: Warm-up / prerequisites, Lesson (student sheet), Extra Practice, Teacher wording
    (lesson / Extra Practice; Cards or Table). Presets: "Lesson only" (no warm-up, no Extra Practice), "Everything",
    or tick any mix. One combined document opens in a new tab.

## 27 Nov — Best tools per problem (Tim)
"for each lesson we need to identify the 2-3 best tools for each problem and have them automatically appear on the teacher guide side bar to open. Note- some of the best tools might not even be built OR conceived yet. But these are the best tools for pedagogy for teaching, visualising, and bridging student understanding."
Plan: tool catalogue (existing + planned with build specs) in lessons/_kit/tools_catalog.py; per-problem `best=[...]` (2–3, ranked) in `_gd`; "Best tools" row at the top of the guide side bar (planned tools as greyed "coming soon" chips); build-priority report of planned tools. Infrastructure + 3 pilot lessons on branch besttools; then a wave assigns best tools to every lesson (brief: lessons/_kit/handoff/team/BESTTOOLS.md).
Also (Tim, 27 Nov): "for the visual concrete portion try to have a tool that is made to correspond to each of these as well." Each support card's concrete idea and visual idea gets its own matching tool button (existing, pre-loaded with the problem's values, or a planned tool chip).
PK/K (Tim, 27 Nov): effective visual tools for every PK and K lesson "or at least conceptions of them". Catalogue now has early-years planned tools (countmat, flashdots, storymat, matchline, numeralwrite, partmat); PK and K go first in the best-tools wave (BESTTOOLS.md).
Player/tools redesign plan (27 Nov): lessons/_kit/handoff/fable/PLAN.md — stages 0–8 (stabilise → prep pack → tool specs → baseline → Fable audit → redesign incl. the lesson container and menu ("do not feel smooth") → Fable builds the foundation + 3 model tools → Opus builds the rest to the template → Fable review → release).
- Stage 1b (27 Nov): planned-tool teaching specs written, lessons/_kit/handoff/fable/TOOL_SPECS.md (shared template, priority table, top 10 in detail: base10, fractionstrips, countmat, areamodel, barbuilder, paperfold, doublenumberline, partmat, storymat, arrowcards; 21 shorter specs). For Tim: skim the top 10 and confirm the order (countmat and storymat moved up). Branch toolspecs.
Tool spec decisions (Tim, 27 Nov): ink over a tool belongs to the tool; English only in tools; percent = a mode of the decimal grid; build order base10, fractionstrips, countmat, areamodel, barbuilder, paperfold, doublenumberline, partmat, storymat, arrowcards. See fable/TOOL_SPECS.md.
27 Nov — Tim: "you can do everything as recommended". Accepted: plan approved; Fable audit ~3 Dec after stage 0 is live; G5 pie charts → enrichment; unit tests: all 7 decisions = recommended (A), pilot = place value strand; the 6 rewritten-card lessons get an independent quality review instead of Tim's skim.

## 27 Nov — Redesign mockups A/B/C (branch mockups)
Clickable mockups of the lesson container, menu/toolbar, guide and tool windows for Tim to compare: lessons/_kit/handoff/fable/mockups/index.html (A Calm stage, B Split board, C Focus mode; real G2 Hundreds + G4 tenths content; rebuild content with build_content.py; check with test_mockups.js).
Enrichment (Tim, 27 Nov): G5 pie charts (Read and interpret, With percentages, Draw) are not K-5 CCSS (WRM Y6), so they are ENRICHMENT: still published, off the G5 calendar/Units/unit tests, listed under "Enrichment (beyond CCSS)" at the end of the grade's Weekly Pacing and Units tabs, ENRICHMENT badge on the title slide and READY menu. Mechanism: L['enrichment'] = "why" in the def -> `python3 patch_site_enrich.py ../../index.html` (pacing all tracks + Units + ASSESS rename + window.ENRICH; freed slots get REVIEW[grade] lessons, rv) -> render_site.py -> publish. Freed G5 slots: W36 std + W38 priority = Fraction line plots (5.MD.B.2), W37 std = The first quadrant (5.G.A.2). G5_Circles warm-up 2 (was "pie charts last week") now decimal sequences. Branch enrich.
Review 6 decisions (Tim, 27 Nov: "you can do everything as recommended"; branch review6b): G5 Circles (parts of a circle, 7.G.B.4) -> Enrichment (L['enrichment'], ccss 7.G.B.4; patch_site_enrich.py: out of G5 W37 standard, slot filled by Classify two-dimensional figures in a hierarchy (5.G.B.3/4, rv), out of the Units Shape unit, WRM G5 Shape paper "skip the circle questions", unit_map rebuilt). G5 End-of-year investigation fraction support cards: no "25%"/"50%" (percent is G6); now 1 half / 1 quarter with stacked 1/2, 1/4 and fraction bar tools. G5 Read and interpret pie charts exit 2: new totals (School A 80, School B 56: 30 and 21, School A) so it no longer repeats We Do 3.
RULE (Tim, 27 Nov): "all off grade level material must be moved into enrichment and cannot be tested." Above-grade content (beyond that grade's CCSS) → Enrichment (L["enrichment"], patch_site_enrich.py), off the calendar and Units tab, never on unit tests, pre-tests, diagnostics or domain items. Below-grade review (warm-ups one grade lower) is fine.
Off-grade audit done (27 Nov, branch offgrade; qa/OFFGRADE_27nov.md): 250 more lessons → Enrichment (K 33, G1 54, G2 56, G3 54, G4 20, G5 33; PK none), 44 mixed lessons' above-grade items replaced, 41 debatable cases listed for Tim (kept). patch_site_enrich.py now: an enrichment lesson leaves every grade below its real CCSS grade (calendar copies, support pills, Units support lists); review slots = on-grade lessons taught before that week (enrich_review.json). render_test.py gate 'alignment' (enrichment never tested; curriculum, progression, school standards) + lessons/tests/ALIGNMENT.md; unit_map rebuilt; pilot G2/G5 items fixed.
27 Nov — Tim: no Fable for now; Opus implements A+ layout + Touch+Context tools (see fable/PLAN.md 'Change of plan').

## Rule: check every fix across the curriculum (Tim, 6 Dec)
Whenever a bug or problem is found, fix the root cause. Then SPOT-CHECK the same issue across the curriculum in all its forms before calling it done:
- every grade, PK4 to G5, and intervention;
- every form: lesson slides, the sheet/PDF view, papers (warm-up, practice, homework, exit), assessments and keys, the big view, the Guide, and Steps.
Spot-check a sample from each grade and each form (not only the example Tim showed). Report what was checked and the counts before and after. Keep any scan tool in lessons/_kit/handoff/team/tests/ so it can be re-run.
