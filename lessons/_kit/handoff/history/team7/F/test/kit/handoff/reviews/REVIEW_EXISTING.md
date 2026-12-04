# Independent review and fix: EXISTING lessons (built earlier, never fully checked)

You did not build these lessons. Review them as a demanding curriculum coordinator and fix what is wrong. The teacher (Grade 5 teacher and curriculum coordinator, Awsaj Academy, Doha; SPED and ELL students 2 to 3 years below grade level, Arabic L1) asked: "make sure to check your work to make sure its quality: no errors, bugs, omissions, or gaps", "according to the MD specifications", and "make sure the warmup problems are truly different from the domains and high quality". These lessons are already live on the teacher's site, so every fix matters.

Repo /home/claude/awsajacademymath (branch drafts-w09). Read first:
- /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/BRIEF_W07.md (the build rules: format, Guide D notes, warm-up rules, house rules). Everything in it is a check item.
- lessons/README.md (player, sheet layout, grid paper).
- The lessons named in your message (defs files). Note which helper files they import.

## Teacher conventions (keep)
DMSB for long division (Divide, Multiply, Subtract, Bring down). The multiplication chart is read DOWN the columns. Never say "add a zero" or "move the decimal point" (use place value: digits move, the point stays). Tiny is "they". No guessed pronouns for named characters.

## Check every lesson for
1. Mathematics: every answer (`a`) correct, including warm-up, check, I Do, We Do, You Do, exit; numbers in pictures match the prompt and the answer; no picture gives the answer away; no ambiguous items.
2. Fidelity to White Rose: read the step's Teaching Guide (Guide D), slides and worksheet with mcp__Google_Drive__read_file_content (ids from `python3 -c "import fetch_step as f; print(f.step_files(KEY, BLOCK, STEP))"` in lessons/_kit, where KEY is ONE BELOW the WRM Year: Year 1 = 'K', Year 2 = 'G1', Year 3 = 'G2', Year 4 = 'G3', Year 5 = 'G4', Year 6 = 'G5'; read the block and step from the lesson's `wrm`; never fetch_step.download). Objective, models and representations match the step; nothing important missing; nothing from a later step. Custom CCSS lessons: match the standard.
3. Progression: Check items are the real prerequisites; I Do models, We Do guides, You Do goes ★ to ★★ to ★★★ in real steps (8 items: ★×3, ★★×3, ★★★×2); exit matches the Guide D exit ticket. No repeats between I Do / We Do / You Do / Exit; the guide's Exit show-call does not repeat any item or contradict "Avoid".
4. Warm-ups: the 6 warm-up rules in BRIEF_W07.md (these were reviewed once today; check again, fix only real problems). Compare with neighbouring lessons of the grade (pacing in /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/warm/pacing_<GRADE>.txt): no exact repeats.
5. Guide D: every problem's `_gd` has point, ell, tier2, watch (error AND response line), You Do also steps and tell; specific, short, curly-quoted key wording; the guide sections match the lesson as built.
6. Language and house rules: short plain sentences, sentence stems, no em dashes, no pig-related words, US money, contexts for a school in Qatar.
7. Pictures: render every svg to PNG (save under your OUT folder; `convert x.svg x.png`, or weasyprint then `pdftoppm -png`) and LOOK at each with the Read tool: labels not overlapping or cut off, equal intervals exact, readable sizes for SPED students, write-in pictures have data-write="1", nothing cluttered.
8. Sheet layout risk: long text or tall pictures that would cramp a page; at most 6 problems on a practice page.

## Fix
- Edit only the defs files of your lessons (named in your message). Do NOT edit shared helper files (files starting with `_`) or any file another lesson uses: if a helper picture is wrong for your lesson, write a small local function in your lesson's defs file instead. lessons.py: only the agent given the sample lessons edits it, and only those blocks.
- Make the smallest fix that solves each problem. Keep ids, titles, grade and wrm unchanged (the site links by title).
- Checks (from lessons/_kit):
  - `python3 -c "import lessons; print(len(lessons.LESSONS))"` (no "skipped defs" line),
  - `python3 -I /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/check_any.py ID ...` (every lesson OK; it renders nothing),
  - `python3 /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/mined/audit.py ID ...` ("problems missing something: 0").
- Do NOT render lesson folders (no render_site, check_new, drafts.sh, rebuild_sheets.sh, patch_site_lessons): the coordinator re-renders and checks sheets in a browser afterwards.
- No git, no browsers, no Chrome or Playwright or node, no mcp__hearthbot__ tools, no messages to anyone. Other agents edit other grades at the same time.

## Report
Write review_existing_<NAME>.md in /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/ (NAME given in your message): per lesson, what you found and fixed (one line each), the list of defs files you changed, and anything the teacher must decide. Final message: counts (issues found, fixed, left), the files you changed, and the items left, short.
