# HANDOFF: Awsaj WRM lessons (read this first)

Written 24 Nov 2026 so a fresh Claude Code session can carry on from cold. Teacher and owner: Tim (Grade 5 teacher and curriculum coordinator, Awsaj Academy, Doha; time zone Asia/Qatar). Keep this file and the branch pushed after every step.

## Where things are
- Repo: timjmills/awsajacademymath. Live site: GitHub Pages from `main` at https://timjmills.github.io/awsajacademymath/ (live commit ce52fb6, 171 lessons in lessons/index.json).
- Work branch: `drafts-w09` (draft PR #1). Everything below that is "not live" sits here. Push to main ONLY when Tim approves the samples.
- Lesson kit: lessons/_kit. Lesson data: lessons/_kit/defs/*.py (203 defs, 171 live). Rules and spec: lessons/README.md (read "Design rules (make and check)", "Teacher notes and tools", "Fixed math words", "Student sheet layout").
- Handoff material: lessons/_kit/handoff/ (briefs for the next builds, review reports with teacher-decide items, tools catalogue sources, samp.sh, pacing.json, old working notes).
- Copy of this file for Tim: /mnt/project-files/wrm-handoff/HANDOFF.md (Claude Duet project folder).

## How to build, check and publish
- Sheets: `cd lessons/_kit && python3 render_sheet_weasy.py OUT_DIR -j 4 ID ...` (WeasyPrint; never Chrome). Report prints pages, level and overflow per lesson.
- 7 sample lessons: PK_1_more, K_Count_from_50_to_100, G1_Count_on_to_120, G2_The_3_times_table, G3_Understand_improper_fractions, G4_Multiples, G5_Solve_multi_step_problems. Render them with `bash lessons/_kit/handoff/scripts/samp.sh /tmp/samples` (PNG contact sheets *_all.png to look at).
- Site pages (slides + player data + sheet.pdf + index.json): `python3 render_site.py [ID]`. Then draft-check overflow (lessons/draft-check.html) and look at sheets before pushing.
- Publish: merge drafts-w09 into main (or cherry-pick), re-render changed lessons, push main, check the live sheet view in a browser. Commit with explicit paths, never `git commit -a`, no force-push.
- Content rules: no em dashes; no pig-related words (pig, hog, ham, pork, lard, sow, bacon); DMSB long division; the multiplication chart is read down the columns; never "add a zero" or "move the decimal point"; Tiny is "they"; don't guess pronouns; contexts fit a school in Qatar.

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
- Corbett: "look at the 5 a day from corbett maths primary to get an idea of good problem types for grades 4-5 also note the spacing they have also let this influence the lower grades" and "corbett has nice visuals for most problems". What we took (read as text only; the PDFs and images were blocked): 5 short mixed-strand questions a day, bare calculations plus reasoning items, one problem per bordered box with mostly blank working space, short command-verb questions, units printed after the answer box, picture-led items with circle or tick answers for younger levels, levels by difficulty, spiral review. Use our own questions and our own drawings, never copies.
- Approved improvements (24 Nov 17:41): 1 page caps "yes, any extra problems come up on a second PDF sheet called Extra Practice. Put at end of presentation as Extra Practice"; 2 "Yes go ahead with automatic layout check"; 3 "standard language across grades, simple ELL SPED friendly but still accurate"; 4 "spaced warm-ups similar to corbett for all grades"; 5 "weekly decisions"; 6 "US spelling"; 7 "Arabic key words on student and presentation slides/teacher wording if appropriate". Caps used: PK4 2, K 4, G1 to G5 5 (suggested, Tim said yes without numbers).
- Arabic: "with the arabic have english letter equivalent for those who cannot read arabic script, only use for key words not sentences." Show Arabic script plus a transliteration, key words only.
- "make exit tickets half a page so the other half can be practice." Counts toward the caps.
- NOT approved: exit ticket taps in the player. Leave out.
- Earlier standing asks: build and check with agent teams, then update the website; push to main only on Tim's approval of checked work; no errors, gaps or omissions against the spec; grid paper for problems that need ordered working; PK4 one lesson per topic, picture based; teacher notes introduce each problem and go step by step in minimal, consistent math language, list suggested tools per problem; samples first, then all lessons.

## Running when this was last updated (24 Nov ~18:00 Qatar 21:00)
Builders on: A page caps + Extra Practice + half-page exit (render_sheet2/_weasy, render_html, render_site), B check_layout.py, C word bank + Arabic + transliteration (wordbank.py, 7 sample defs), D spaced warm-ups (spaced.py, lessons.py), F decisions page (make_decisions.py), G column tool (toolscol.js/css), H dock for two tools (dock.js/css). Uncommitted work in the tree belongs to them; if a session ends mid-way, check `git status` and finish from the briefs.

## Next steps, in order
Each has a ready brief in lessons/_kit/handoff/briefs/ (COMMON.md first). Builders A to F were started and stopped at once, so none of them changed files.
1. Page caps, Extra Practice PDF and slides, half-page exit ticket (A_caps.md): BUILT, commit 1dac3c9; 4 samples still over the cap pending Tim's answers (Open questions). Player still needs an Extra Practice button when LESSON.extra is set (player.js). Files: render_sheet2.py, render_sheet_weasy.py, render_html.py, render_site.py. Keep the first ★, ★★, ★★★ You Do on the main sheet; move the rest to extra.pdf and to an Extra Practice section after the exit ticket. Support an optional L['slug'] so title spelling changes keep live URLs.
2. Automatic layout check script lessons/_kit/check_layout.py (B_check.md): overflow, caps, exit half page, box sizes vs ANS_H, box shape, number size vs box, centering, no splits, unused space, grid to the sides, banned words, UK spellings, US coin names. Run before any sample goes to Tim.
3. Rebuild the 7 samples, run the check, send them to Tim with page counts (main + extra). Wait for his yes.
4. US spelling: DONE in defs, lessons.py, svg.py, player.js and the catalogue (commit 261d9af; 3 titles changed and keep their old slug via L['slug'], which render_site.slug must honour). Still to apply: lessons/_kit/handoff/spelling_render_files.patch hunks for render_html.py and render_slides.py ("coloured pen"), and README colour/practises/neighbouring lines.
5. Word bank, sentence frames and Arabic key words (C_words.md): lessons/_kit/wordbank.py with ar(term), WORDBANK.md, apply to sample notes; Arabic plus an English-letter transliteration under key terms (key words only, never sentences) on the sheet vocab box and slides (needs an Arabic font for WeasyPrint; check `fc-list :lang=ar`). Flag unsure Arabic terms for Tim.
6. Spaced warm-ups (D_spaced.md): schedule (handoff/scripts/pacing.json has week dates), tag all problems by standard, rows from last week / last month / last term / fluency, mostly with visuals, hook in lessons.py.
7. Weekly decisions page (F_decide.md): one page per week of teacher-decide items from handoff/reviews/*.md and the Arabic flags; copy to /mnt/project-files/wrm-decisions/.
8. Two tools at once: dock panels side by side, pen works under/around them on slides and PDF view (see decision above). Column method tool (G_column.md), then add it to render_site.py, TOOLS_SPEC.md and both tool catalogues. Try tools3d (2D, 3D, volume) in a browser; update TOOLS_CATALOGUE.md and /mnt/project-files/wrm-tools/Digital tools catalogue.md with all new tools and generic money.
9. After Tim approves samples: roll out to all 171 lessons (new sheet layout, caps, extra practice, generic money in ~30 defs, teacher notes intro/steps/tools on every problem, spaced warm-ups, spelling, Arabic), render, check, publish to main, check live.

## Open questions for Tim
- Page caps (asked 24 Nov 18:10Z): after caps (commit 1dac3c9) samples run PK 3 (cap 2), K 6 (cap 4), G1 5+2 extra, G2 6+2 (cap 5), G3 6+2 (cap 5), G4 5, G5 5. Over because K to G2 two-problem exit tickets need 175 to 235 mm (half page is about 125 mm), PK can't keep ★, ★★, ★★★ plus a half-page exit in 2 pages, and K/G2/G3 I Do + We Do already fill the pages. Asked: one exit problem in K to G2 (or smaller exit boxes)? PK keep only ★ and ★★? Let the last We Do move to Extra Practice?
- Box shape: "twice as tall as wide" literally (2:1), or taller than before with width fitted to the answer (current build)?
- Money amounts of 100¢ and more: write $1.00 or 100¢?
- Money tool: a plain-number price counts as whole dollars/riyals when notes are shown. OK?
- Number-line tool: jumps start hidden and appear one by one. OK, or show all at once?
- Old earlier question: rebuild all 171 sheets with the new layout and put them live, extra pages included?
- Teacher-decide items from reviews: in lessons/_kit/handoff/reviews/ (decisions page will gather them).
