# Independent review and fix: the 7 PK4 lessons

You did not build these lessons. Review them as a demanding early-years curriculum coordinator and fix what is wrong. The teacher (Grade 5 teacher and curriculum coordinator, Awsaj Academy, Doha; SPED and ELL students, Arabic L1) asked for PK4: "use the lesson resources, it can be interactive class activity, picture based, but have a lesson for each of the topic", "make sure each PK4 lesson has a student sheet to go along with it as well like the others but also include activities visuals appropriate for that age", "look at the resources to use or make them as well", and in general "no errors, bugs, omissions or gaps".

Repo /home/claude/awsajacademymath (branch drafts-w09). Read first:
- lessons/README.md, the PK4 section and the content rules (the spec).
- /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/BRIEF_W07.md (general build rules; PK4 differs where the README PK4 section says so).
- The 7 lessons: lessons/_kit/defs/pk_find_4_and_5.py, pk_shapes_in_the_environment.py, pk_describe_position.py, pk_subitise_4_and_5.py, pk_represent_4_and_5.py, pk_1_more.py, pk_1_less.py, and their helper lessons/_kit/defs/_pk_a.py.
- The builder's renders: /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/out_PK/.

## Check every lesson for
1. Age fit (4-year-olds, many with little English): every task is one an adult can explain in a few words and a child can do by circling, colouring, tracing, drawing, matching with a line, crossing out, pointing or counting objects. No small write-in boxes, no reading needed beyond a picture, numerals only traced or matched. Pictures big, bold, simple, countable (objects clearly separate), familiar in Qatar.
2. Mathematics: every answer correct; counts in pictures match the prompt and answer; nothing ambiguous (exactly one right answer unless the item says otherwise); no picture gives the answer away. Known item: the warm-up balance pictures (heavier / lighter) render very small on the sheet; make them big enough for PK4.
3. Fidelity: White Rose Reception (WRM) step where `wrm` names one: read the step's guide/slides with mcp__Google_Drive__read_file_content (ids from `python3 -c "import fetch_step as f; print(f.step_files('PK', B, S))"` or the KEY the lesson uses; never fetch_step.download). Custom lessons: match the CCSS (K) standard at a PK level. Nothing from a later step.
4. Interactive class activity: I Do / We Do are picture-based whole-class activities with something to do (touch, move, show fingers, act out). The exit is something the teacher can check quickly with each child.
5. Resources: each lesson's guide names the WRM activities used, sheet ideas and the physical materials, and every material named is one a PK classroom has or the lesson makes.
6. Warm-ups: earlier PK skills only, two different areas, not the lesson's own area; ★★ harder than ★ in the same area; varied across the 7 lessons (no exact repeats).
7. Guide D: every problem's `_gd` has point, ell, tier2, watch (error AND response), You Do also steps and tell; short, specific, curly-quoted key wording.
8. House rules: no em dashes, no pig-related words (pig, hog, ham, pork, lard, sow, bacon), no guessed pronouns (Tiny is "they"), US money if any.
9. Pictures: render every svg to PNG under your OUT folder (/tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/out_PKrev/) and LOOK at each with the Read tool.

## Fix
- Edit only those 7 defs files and _pk_a.py (no other lesson uses _pk_a.py). Smallest fix per problem. Keep ids, titles, grade and wrm.
- Checks from lessons/_kit: `python3 -c "import lessons"` (no skipped defs); `NOCHROME=1 python3 -I /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/check_new.py PK_Find_4_and_5 PK_Shapes_in_the_environment PK_Describe_position PK_Subitise_4_and_5 PK_Represent_4_and_5 PK_1_more PK_1_less` (all OK; it re-renders them); `python3 /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/mined/audit.py` with the same ids ("problems missing something: 0").
- No git, no browsers, no Chrome, Playwright or node, no mcp__hearthbot__ tools, no messages to anyone. Other agents edit other grades at the same time.

## Report
Write review_PK.md in /tmp/claude-0/-home-user/9df72b80-4f4e-5508-8995-9c97b85de58c/scratchpad/build/: per lesson what you found and fixed (one line each), files changed, and anything the teacher must decide. Final message: counts (found, fixed, left), files changed, items left, short.
