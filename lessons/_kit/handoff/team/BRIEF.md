# Brief: build ONE customized SPED/ELL math lesson for the Awsaj Math Curriculum site

Repo: /home/user/awsajacademymath. Your own values (grade G, block B, step S, TITLE, ID, FILE, OUT) are in the message that sent you here.

## What exists
- Build kit: /home/user/awsajacademymath/lessons/_kit/ (read /home/user/awsajacademymath/lessons/README.md first).
- THE MODEL TO COPY: /home/user/awsajacademymath/lessons/_kit/defs/g3_partition_numbers_to_1000.py, a finished lesson. Copy its exact structure: `L = dict(...)` with id, warm_h, check_h, tools, grade, title, ican, ccss, wrm, warm_domains, warm (4 rows of low/high), prereq (3), intro (vocab 3, svg or img, rule, stem), ido (2-3), wedo (4), youdo (8: ★×3, ★★×3, ★★★×2), exit (2, wide=True), then L["guide_src"], L["guide_url"], the L["guide"] section dict, L["warm_guide"], L["learn_guide"], and a `_gd(...)` note on EVERY prereq/ido/wedo/youdo/exit problem.
- `grade` must be one of: Kindergarten, Grade 1, Grade 2, Grade 3, Grade 4, Grade 5. WRM year = grade + 1 (G1 = Year 2 ... G5 = Year 6, K = Year 1); confirm the year and term from the files.
- Drawing helpers: lessons/_kit/svg.py (dots, ten_frame, rod, cube, base10, number_line, track, frames, packs, speech, side_by_side, stack, dot_rows, frames_h, base10_hto, pv_counters, pv_chart, part_whole(whole, parts) where None = blank to fill, digit_cards, hundred_square). Read it. A picture that students write INTO should have `data-write="1"` on its root <svg> (part_whole already does) so the sheet gives it more room. Every svg needs width, height and viewBox (use svg._svg).
- Player tools for `tools`: hundred, multchart, numberline, tenframe, rod, cube, counters, timer, grid, dots, flat, pv100, pv10, pv1, pvchart. Pick 3-5 that fit.

## Your step
Download the step's real White Rose files from the Curriculum Hub:
`cd /home/user/awsajacademymath/lessons/_kit && python3 fetch_step.py G B S OUT`
It writes teaching-slides, worksheet, ta-worksheet, ta-preteach, answers, true-false, guide.pdf and guide.txt, plus PNG pages. LOOK at the slide and worksheet PNGs (they are images) and read guide.txt (Guide D: prerequisites and gate, vocab, stems, misconceptions, ELL / Tier 2 access moves, exit ticket).
guide_url: `python3 -c "import fetch_step as f;print(f.step_files('G',B,S))"`, entry with k='guide', url https://drive.google.com/file/d/<id>/view.
CCSS: find the step title in `fetch_step.site_data()['CURRICULUM']` for your grade and use its ccss codes.

## Rules (from the teacher)
- SPED/ELL students: clarity and spacing first; every problem big enough with enough room to solve that type of problem. Short plain sentences. Sentence stems.
- Content follows the WRM step (slides → I Do / We Do, worksheet → You Do, the Guide D exit ticket → Exit). Simplify where WRM is too dense, keep the objective. Warm-up = review of EARLIER skills in 4 rotating domains (not today's lesson), ★ easier side and ★★ harder side.
- Pictures: draw them with svg.py helpers; add your own small svg functions INSIDE your def file if needed. Do NOT edit svg.py or any other shared file. Organised, uncluttered pictures. No Twinkl.
- Guide D notes: key them to the PROBLEM TYPE, never to WRM slide numbers. Draw on the whole guide: teaching point, teacher words, student words, ELL access, Tier 2 access, watch for (misconception + response), if stuck, this shows, as appropriate per problem.
- No em dashes (—) in any text you write. Use commas, colons or "·".
- `title` must equal the WRM step title exactly (the site links lessons by title).

## Files you may write
ONLY /home/user/awsajacademymath/lessons/_kit/defs/FILE.py (lessons.py auto-loads every defs/*.py). Do not edit any other repo file. Do not commit or push. Other agents build other lessons at the same time.

## Check your work visually
1. `cd /home/user/awsajacademymath/lessons/_kit && python3 render_site.py ID`. It writes lessons/<slug>/ (index.html, sheet.pdf) and prints the sheet's page count. The sheet must be 4 pages (5 only if truly needed), with no overflow, every page full, and at most 6 problems on a practice page.
2. Look at the sheet: `pdftoppm -r 60 -png <sheet.pdf> OUT/sh`, then combine with `montage OUT/sh-*.png -tile 2x2 -geometry +4+4 OUT/sheet.png` and view it. Fix anything cramped, tiny, badly wrapped or empty.
3. Slides: a static server runs at http://localhost:8765/ from the repo root (if not, start `python3 -m http.server 8765` there in the background). Screenshot every slide: `mkdir -p OUT/slides && node /tmp/claude-0/-home-user-awsajacademymath/77a5f556-5d8c-5111-b6d4-f1e5f2de3585/scratchpad/all.js http://localhost:8765/lessons/<slug>/ OUT/slides`, then `montage OUT/slides/s*.png -tile 4x -geometry 400x240+3+3 OUT/slides/grid.png` and view it. Fix problems. Check every answer is correct.

## Report back (short)
File path, slug, slide count, sheet pages, CCSS, tools chosen, and anything you could not do or think the teacher should check. Do not paste the file content.

## Notes for round 2 (read these too)
- You may be given SEVERAL lessons. Build them one after another, each in its own defs file. Shared helpers for your lessons can go in a file in defs/ whose name starts with an underscore (for example defs/_g3_place_value.py); it will not be auto-loaded as a lesson, so import it with `from defs._g3_place_value import ...`.
- You may also import helpers from finished lessons in defs/ (for example `from defs.g4_recognise_equivalent_fractions import ...`) but never edit those files.
- TITLE: use the step title exactly as the site's CURRICULUM data lists it for the site grade you were given (the site links by title). If WRM writes it differently (for example "2-D" vs "2D"), the site's spelling wins.
- The screenshot script all.js is fixed and no longer times out at the end.
- Exit slides show text only (that is how the player works); put the pictures on the sheet.
- On answer slides answers now appear one at a time; that needs nothing from you.

## CCSS BUILD lessons (custom: no White Rose step exists)
These are required by Common Core but not in White Rose, so you write them from scratch, in exactly the same lesson format.
- Source material, in this order: the CCSS standard and its Essential Element (EE, for the SPED access notes); MW4K worksheets the site lists for it, when they have good problems; then anything you make yourself. You may use SVG, HTML and CSS (and inline JS-free markup) for pictures and work layouts; the teacher explicitly allows any custom drawing. No Twinkl. No White Rose crops.
- MW4K: `d = fetch_step.site_data()['WORKSHEETS']`; `d['s']` is a list of [driveId, name, grade, folderId]; `d['m']` maps 'GRADE|unit|lessonkey' to {c: core, p: prereq, r: [[idx, '', reason]]} (indexes into s). Search `d['m']` keys and `d['s']` names for your topic. Download a sheet with `fetch_step.download(driveId, path)` then `pdftoppm -r 70 -png` to look at it. Reword and redraw problems you use (do not paste MW4K images).
- TITLE: find the lesson's exact name as the site's PACING data lists it for that grade (`fetch_step.site_data()['PACING']`, search for words of the title; also CURRICULUM). The site links lessons by title, so it must match. Report the exact title you used.
- wrm field: "Custom CCSS lesson · #N" (N = the build-order number you were given). ccss: the standard codes.
- Guide: there is no Guide D for these. Write one yourself in the same Guide D format as the model lesson (L["guide"] sections Title, Warm-up, Check, Learn, I Do, We Do, You Do, Exit, Sheet; warm_guide, learn_guide, and a `_gd` note on every problem with teaching point, teacher words, student words, ELL access, Tier 2 access, watch for, if stuck, this shows, as fits). Use the EE text for the Tier 2 / SPED access ideas. guide_src = "Awsaj custom guide (Guide D format) · <CCSS code>"; guide_url = "".
- fetch_step.py G B S does not apply; there are no WRM files.

## REQUIRED in every problem's Guide D note (teacher request, applies to every lesson from now on)
Every prereq / ido / wedo / youdo / exit problem's `_gd(...)` must include, specific to THAT problem:
- `ell=`: ELL language access (key words to pre-teach or point to, a sentence frame, gesture, choral/partner rehearsal).
- `tier2=`: Tier 2 / SPED learning access (manipulative or model to use, chunking, cover-up, forced choice, reduced numbers, what to give them).
- `watch=`: the likely misconception or error for this problem AND the teacher's response line.
- plus `point=` and, where useful, `say=` (teacher words), `student=`, `stuck=`, `reveals=`.
Put key teacher wording and student sentence stems in curly quotes “like this”: the player shows quoted wording in bold. Keep each field to one or two short sentences. Draw on the lesson's Guide D (guide.txt) or, for CCSS lessons, the EE text.
- For EVERY You Do (independent work) problem also add:
  - `steps=`: "How to do it": the process for this problem type as short numbered steps with anchor wording, e.g. "1. Build it. 2. Say “___ hundreds, ___ tens, ___ ones.” 3. Write the values."
  - `tell=`: "Tell students": what to tell students to look for and look out for before they start, in student-friendly words in curly quotes, e.g. “Check the tens: is it 30 or 3?”
  (I Do / We Do may use steps= too where a process is modelled.)
- Guide wording (teacher request): step by step, starting from what students already know (e.g. "500 is halfway, label the rest in 100s, the arrow is between 200 and 300, so 250"), but SHORT: no needless words. One short line per field.
