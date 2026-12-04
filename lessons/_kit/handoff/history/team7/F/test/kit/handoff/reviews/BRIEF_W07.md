# Brief: build Week 7 and Week 8 math lessons (one grade per agent) for the Awsaj Math Curriculum site

The teacher (a Grade 5 teacher and curriculum coordinator, Awsaj Academy, Doha) asked for these lessons to be built and checked. Quality matters most: no errors, bugs, omissions or gaps, and every lesson must LOOK GOOD on the slides and on the student sheet.

Repo: /home/claude/awsajacademymath (branch drafts-w09). Build kit: lessons/_kit/. Read lessons/README.md first (player, sheet layout, grid paper rules).
Your grade, lessons (exact titles, WRM block and step, CCSS), helper file name and style models are in the message that sent you here.

## Format: copy an existing finished lesson exactly
- Model: lessons/_kit/defs/g3_partition_numbers_to_1000.py plus the style models named in your message. `L = dict(...)` with id, warm_h, check_h, tools, grade, title, ican, ccss, wrm, warm_domains, warm (4 rows of low/high, each with q / a / slide), prereq (3), intro (vocab 3, svg or img, rule, stem), ido (2-3), wedo (4), youdo (8: ★×3, ★★×3, ★★★×2), exit (2, wide=True), then L["guide_src"], L["guide_url"], the L["guide"] section dict (Title, Warm-up, Check, Learn, I Do, We Do, You Do, Exit, Sheet), L["warm_guide"], L["learn_guide"], and a `_gd(...)` note on EVERY prereq / ido / wedo / youdo / exit problem.
- One lesson per defs file: lessons/_kit/defs/<clear_name>.py. Shared helpers for your lessons go in the ONE helper file named in your message (its name starts with `_`, so it is not loaded as a lesson; import it with `from defs._name import ...`). You may import from other finished defs and helper files but never edit them. Do not edit svg.py, lessons.py, render_*.py or any other shared file.
- `id`: like the others (e.g. "G4_Short_division", "K_Compare_numbers_to_20"). Check no existing lesson uses it.
- `grade`: Kindergarten, Grade 1, Grade 2, Grade 3, Grade 4 or Grade 5 (the site grade you were given, even when the WRM files come from another grade).
- `title`: EXACTLY the title in your message (the site links lessons by title).
- `wrm`: like the other lessons (e.g. "Year 5 · Spring Block 1 · Step 3"); check year, term and block from the WRM file names. Custom CCSS lessons: "Custom CCSS lesson · #N".
- Drawing helpers: lessons/_kit/svg.py (read it). A picture students write INTO gets `data-write="1"` on its root <svg>. Every svg needs width, height and viewBox (use svg._svg). Add your own small svg functions in your helper file if needed. Organised, uncluttered pictures. No Twinkl, no White Rose crops.
- `tools` (3-5 that fit): hundred, multchart, numberline, tenframe, rod, cube, counters, timer, grid, dots, flat, pv100, pv10, pv1, pvchart.
- Grid paper for multi-digit addition and subtraction is added automatically by the sheet renderer (README "Grid paper"); write those problems as a plain calculation with an answer box, like the existing g2 / g4 add and subtract lessons, so the grid can be added.

## Getting the White Rose (WRM) files
The direct download in fetch_step.py is blocked here. Do NOT run `fetch_step.py G B S OUT` or `fetch_step.download`. Instead:
1. File ids: `cd /home/claude/awsajacademymath/lessons/_kit && python3 -c "import fetch_step as f; print(f.step_files('G4', 5, 3))"` (use the WRM grade given in your message). Each entry has k (guide, slides, ws = worksheet, ans = answers, tf = true or false, tap = TA pre-teach, taw = TA worksheet) and id.
2. Read each file with the Google Drive tool `mcp__Google_Drive__read_file_content` (fileId = that id): the Teaching Guide (Guide D: prerequisites, vocab, stems, misconceptions, ELL / Tier 2 access, exit ticket), the Teaching slides, the Worksheet and the Answers. Do not use download_file_content (it returns huge base64).
3. guide_url = https://drive.google.com/file/d/<guide id>/view. guide_src: like the other lessons.
4. Content follows the WRM step: slides become I Do / We Do, the worksheet becomes You Do, the Guide D exit ticket becomes Exit. Simplify where WRM is too dense, keep the objective. Use the worksheet's pictures as ideas and redraw them yourself.

## Custom CCSS lessons (no White Rose step)
Write them from scratch in the same format. Source: the CCSS standard and its Essential Element (EE) for the SPED access notes, then MW4K worksheets the site lists (`fetch_step.site_data()['WORKSHEETS']`: `d['s']` is a list of [driveId, name, grade, folderId], `d['m']` maps 'GRADE|unit|lessonkey' to {c, p, r}); read a MW4K sheet with mcp__Google_Drive__read_file_content, reword and redraw anything you use. guide_src = "Awsaj custom guide (Guide D format) · <CCSS code>", guide_url = "". Write the Guide D yourself in the same format.

## Rules (from the teacher)
- SPED / ELL students: clarity and spacing first; every problem big enough with room to solve that type of problem. Short plain sentences. Sentence stems.
- No pig-related words anywhere (pig, hog, ham, pork, lard, sow, bacon): Muslim school. Contexts that fit a school in Qatar. US money ($ and cents). No em dashes (—): use commas, colons or periods.
- Exit slides show text only; pictures go on the sheet.
- The You Do and Exit must not repeat an I Do / We Do item or each other (different numbers). Guide "Exit" show-call examples must not repeat a You Do or Exit item, and must not contradict the guide's "Avoid" advice.
- Guide D notes are keyed to the PROBLEM TYPE, never to WRM slide numbers. Every problem's `_gd(...)` includes, specific to THAT problem: `point=`, `ell=` (key words, a sentence frame, gesture, choral or partner rehearsal), `tier2=` (manipulative or model, chunking, cover-up, forced choice, reduced numbers), `watch=` (the likely error AND the teacher's response line), and where useful `say=`, `student=`, `stuck=`, `reveals=`. Every You Do problem also has `steps=` (short numbered steps with anchor wording) and `tell=` (what to look for, in student words). Put key teacher wording and student stems in curly quotes “like this”. Step by step from what students know, but SHORT: one short line per field.

## Warm-up rules (the teacher: "make sure the warmup problems are truly different from the domains and high quality")
1. Four rows, four DIFFERENT warm domains, each a real strand (Number/place value, Addition and subtraction, Multiplication and division, Fractions, Measurement, Time, Money, Data, Geometry/Shapes). No two rows from the same strand under different names ("Times" and "Multiples" are one strand).
2. Not today's lesson: no row may practise the lesson's own skill, its CCSS cluster, or what the I Do / We Do / You Do build on (that is what the Check is for). Avoid the lesson's CCSS DOMAIN altogether where the grade has 4 other strands. Kindergarten: CC, OA, NBT, MD, G. Grade 1: split MD into length/height, time and data.
3. Earlier skills only: taught in an earlier week this year or an earlier grade (see /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/warm/pacing_<GRADE>.txt). Nothing from a later week or later grade.
4. Quality: ★ accessible (about one grade below or early this year) but not babyish ("40 + 10" is too easy for Grade 4). ★★ is the SAME domain as its ★ partner but clearly harder. Each item under a minute, one clear answer, `a` correct.
5. Vary numbers and contexts across your lessons: neighbouring lessons must not have the same warm-up. Look at the warm-ups of the other lessons of your grade in weeks 6 and 9 too (/tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/warm/warm_<GRADE>.json) and do not copy them.
6. `slide` says the same as `q`; the guide "Warm-up" entry is "Rotate: a, b, c, d." with the four domains in order; `warm_domains` matches the rows; `warm_guide` mentions only problems that exist.

## Check your work (no browsers, no Chrome, no Playwright, no node)
1. `cd /home/claude/awsajacademymath/lessons/_kit && python3 -c "import lessons"` must print no "skipped defs" line.
2. `NOCHROME=1 python3 -I /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/check_new.py ID [ID ...]` renders each NEW lesson (index.html, img, and sheet-draft.html instead of a PDF) into lessons/<slug>/ and runs the text checks. Every lesson must say OK. It refuses lessons that already exist; never render existing lessons, never run render_site.py on its own, drafts.sh or patch_site_lessons.py, and never write index.json.
3. `python3 /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/mined/audit.py ID [ID ...]` (from lessons/_kit) must end with "problems missing something: 0".
4. Look at your pictures: for each new svg, save it to a file under your OUT folder, turn it into a PNG (`convert pic.svg pic.png` with ImageMagick, or weasyprint to PDF then `pdftoppm -png`), and view the PNG with the Read tool to check labels do not overlap, nothing gives the answer away, and numbers match the prompt and answer. Recompute every answer you wrote, including warm-up and check answers.
5. Re-read every lesson against these rules before you report.
The coordinator checks the slides and sheets in a browser afterwards and will send back anything that looks wrong.

## Do not
- git (no add, commit, checkout, stash, push), browsers, Chrome, Playwright, node scripts, or anything that downloads from drive.google.com directly.
- Edit any file outside your new defs files, your one helper file, and your OUT folder (/tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/out_<GRADE>/). Other agents build other grades at the same time.
- Use any mcp__hearthbot__ tool or message anyone.

## Report back (short)
For each lesson: file, id, slug, slide count, CCSS, warm domains, and anything the teacher should check. Then anything you could not do. Do not paste file contents.
