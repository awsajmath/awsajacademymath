# Independent review and fix: new W07/W08 lessons (one grade per reviewer)

You did not build these lessons. Review them as a demanding curriculum coordinator and fix what is wrong. The teacher (Grade 5 teacher and curriculum coordinator, Awsaj Academy, Doha; SPED and ELL students 2 to 3 years below grade level, Arabic L1) asked: "make sure to check your work to make sure its quality: no errors, bugs, omissions, or gaps", "according to the MD specifications", and "make sure the warmup problems are truly different from the domains and high quality".

Repo /home/claude/awsajacademymath (branch drafts-w09). Read first:
- /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/BRIEF_W07.md (the build rules: format, Guide D notes, warm-up rules, house rules). Everything in it is a check item.
- lessons/README.md (player, sheet layout, grid paper).
- The lessons named in your message (defs files and their helper file).

## Check every lesson for
1. Mathematics: every answer (`a`) correct, including warm-up, check, I Do, We Do, You Do, exit; numbers in pictures match the prompt and the answer; no picture gives the answer away; no ambiguous items (exactly one answer unless the item says otherwise).
2. Fidelity to White Rose: read the step's Teaching Guide, slides and worksheet with mcp__Google_Drive__read_file_content (ids from `python3 -c "import fetch_step as f; print(f.step_files(G, B, S))"` in lessons/_kit; never fetch_step.download). The objective, models and representations match the step; nothing important from the step is missing; nothing from a later step sneaks in. Custom CCSS lessons: match the standard.
3. Progression: Check items are the real prerequisites; I Do models, We Do guides, You Do goes ★ to ★★ to ★★★ in real steps; exit matches the Guide D exit ticket. No repeats between I Do / We Do / You Do / Exit, and the guide's Exit show-call does not repeat any item or contradict the guide's "Avoid" advice.
4. Warm-ups: the 6 warm-up rules in BRIEF_W07.md. Also compare with the other lessons of the grade (scratchpad/warm/warm_<GRADE>.json is from before today's fixes; read the current defs) and with the other new lessons: no exact repeats.
5. Guide D: every problem's `_gd` has point, ell, tier2, watch (error AND response line), and You Do also steps and tell; specific to that problem, short, curly-quoted key wording; the guide sections (Title, Warm-up "Rotate:" line, Check, Learn, I Do, We Do, You Do, Exit, Sheet) match the lesson as built.
6. Language and house rules: short plain sentences, sentence stems, no em dashes, no pig-related words, US money, contexts that fit a school in Qatar, no gendered pronouns guessed for named characters (Tiny is "they" unless the existing lessons say otherwise).
7. Pictures: render every svg to PNG (save under your OUT folder, `convert x.svg x.png` or weasyprint then `pdftoppm -png`) and LOOK at each with the Read tool: labels not overlapping or cut off, equal intervals exact, sizes readable for SPED students, write-in pictures have data-write="1", nothing cluttered.
8. Sheet layout risk: problems with long text or tall pictures that would cramp a page; at most 6 problems on a practice page.

## Fix
Edit only the new defs files of your grade's W07/W08 lessons and their helper file (named in your message). Make the smallest fix that solves each problem. Then from lessons/_kit:
- `python3 -c "import lessons"` (no skipped defs),
- `NOCHROME=1 python3 -I /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/check_new.py ID ...` (every lesson OK; it re-renders the lesson folders),
- `python3 /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/mined/audit.py ID ...` ("problems missing something: 0").
No git, no browsers, no Chrome or Playwright or node, no edits to any other file, no mcp__hearthbot__ tools, no messages to anyone.

## Report
Write review_<GRADE>.md in /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/: per lesson, what you found and what you fixed (one line each), and anything you could not fix or think the teacher must decide. Your final message: counts (issues found, fixed, left) and the items left, short.
