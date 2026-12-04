# Brief: build PK4 (White Rose Reception) lessons for the Awsaj Math Curriculum site

The teacher (Grade 5 teacher and curriculum coordinator, Awsaj Academy, Doha; SPED and ELL students, Arabic L1) asked for PK4 lessons:
"use the lesson resources it can be interactive class activity, picture based, but have a lesson for each of the topic."
Quality matters most: no errors, bugs, omissions or gaps, and every lesson must LOOK GOOD on the slides and the sheet.

Repo: /home/claude/awsajacademymath (branch drafts-w09). Kit: lessons/_kit/. Read lessons/README.md first, ALL of it,
especially the new section "PK4 lessons (White Rose Reception)": that is the spec and every line is a rule.
Then read the general build brief /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/BRIEF_W07.md:
its Format, Getting the WRM files, Rules, Check your work and Do not sections apply to you too, EXCEPT where the PK4 spec differs
(counts, warm-up, sheet). Where they differ, the PK4 spec wins.

## Format
- Copy the structure of a finished Kindergarten lesson: lessons/_kit/defs/k_compare_numbers_to_20.py and its helper defs/_w07_k.py;
  K picture helpers (shapes, towers, lines, pencils) are in defs/k_number_bonds_to_10.py. Import from them; never edit them.
- `grade="PK4"`, `title` EXACTLY as given in your message, `id` like "PK_Find_4_and_5", `wrm` like "WRM Reception · Autumn Block 5 · Step 1".
- Counts: warm 2 rows (each low/high with q/a/slide), warm_domains 2 different areas, prereq 2, ido 1 or 2, wedo 3 or 4, youdo 4 with
  stars 1, 1, 2, 3, exit 1 (wide=True). `L["sheet_skip"] = {"learn", "ido", "wedo"}`.
- I Do / We Do are whole-class activities on the slides: a big clear picture (svg) per slide, a short prompt the teacher reads, `a` = what
  children should say or show, and `notes` = the teacher's steps for the activity (what to hold up, what children do: point, stand up,
  clap, sort into hoops, find in the room, feely bag), using the WRM step's adult-led ideas and slides.
- You Do (on the sheet): picture items children do alone, with one short prompt the teacher reads: circle, colour, draw, match with a line,
  trace. Big objects, at most about 8 objects in a picture, lots of space. Numerals only where the step itself teaches them
  (Reception steps say "not writing numerals yet" in most early blocks: check the step's Guide D "Avoid").
- Exit: the Guide D exit ticket, as one picture item the teacher marks while the child points and says.
- Guide: L["guide"] sections as in the K model (Title, Warm-up "Rotate: a, b.", Check, Learn, I Do, We Do, You Do, Exit, Sheet), warm_guide,
  learn_guide, and `_gd(...)` on EVERY prereq / ido / wedo / youdo / exit problem (point, ell, tier2, watch with error AND response; You Do
  also steps and tell). Short, specific, curly quotes for key wording.
- tools (3 to 5 that fit): tenframe, counters, cube, dots, timer, numberline, rod.

## WRM files (Reception)
`cd /home/claude/awsajacademymath/lessons/_kit && python3 -c "import fetch_step as f; print(f.step_files('PK', BLOCK, STEP))"` gives
k = guide (the Guide D Teaching Guide), slides (Teaching slides), lesson (the WRM step page: notes and guidance, key questions, sentence
stems, books, adult-led activities). Read all three with mcp__Google_Drive__read_file_content. guide_url = https://drive.google.com/file/d/<guide id>/view.
guide_src like the other lessons ("White Rose Teaching Guide (Guide D) · Reception · ...").

## Warm-up (PK4)
Two rows, two DIFFERENT areas, both taught in EARLIER PK4 weeks (see the PK pacing:
`python3 -c "import fetch_step as f; d=f.site_data()['PACING']['grades']['PK']['weeks']; [print(i+1,[e['n'] for e in w['t']['standard']['st']]) for i,w in enumerate(d[:14])]"`),
never today's area (a counting lesson has no counting row; a shape lesson no shape row). ★ easy, ★★ same area a step harder. Picture items,
one clear answer, quick. Vary across your lessons: no two lessons share a warm-up item.

## Check your work
As in BRIEF_W07.md: `python3 -c "import lessons"` (no skipped defs for your files), then
`NOCHROME=1 python3 -I /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/check_new.py ID ...` (it knows the PK4 counts; every lesson OK),
then `python3 /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/mined/audit.py ID ...` ("problems missing something: 0").
Render every svg to PNG in your OUT folder and look at each with the Read tool. Recompute every count and answer.

## Do not
git, browsers, Chrome, Playwright, node, direct drive.google.com downloads, fetch_step.download, download_file_content, any mcp__hearthbot__ tool,
messages to anyone. Edit only your new PK defs files, your ONE helper file (named in your message) and your OUT folder. Other agents work in the repo at the same time.

## Report back (short)
Per lesson: file, id, slug, slide count, warm areas, anything the teacher should check. Then anything you could not do.
