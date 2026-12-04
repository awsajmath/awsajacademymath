# Preskills pilot report: Counting and Place Value (4 Dec)

Branch `preskills-pilot` (from GitHub main 2515c6e4). New files only: no existing assessment, key, items.json, lesson or `lessons/index.json` is changed. Spec: `handoff/PRESKILLS_PLAN.md` (with Tim's 4 Dec additions: critical path first, the short pre-assessment, and "the teacher decides").

**Start here:** `handoff/preskills-pilot/walkthrough.html`. It follows one sample student (SAMPLE-0001, Grade 2, G2.NBT.1 Place Value) through:
- the strand assessment;
- the short pre-assessment and its key;
- the review lesson;
- the unit on the grade page.

Step 6 (the Week 1 weekly quiz) is a marked placeholder. The quiz screenshots were not on `weekly-quiz-pilot` yet.

## What was built

| What | Where |
|---|---|
| Data (one source): 25 preskills and readiness checks, 50 questions, 24 units and rungs, 25 review lesson specs, guidance rules | `lessons/_kit/tests/preskills_cpv.json` |
| Builder and checker for the data | `lessons/_kit/preskills/build_preskills_cpv.py` |
| Review lesson specs (source) | `lessons/_kit/preskills/review_lessons.py` |
| Review lesson specs, readable | `handoff/preskills-pilot/review-lesson-specs.md` (generated) |
| Preskills per unit and rung, with reasons | `handoff/preskills-pilot/preskills-by-unit.md` (generated) |
| Short pre-assessment renderer (Preskills + 3 unit questions, and keys) | `lessons/_kit/preskills/render_preskills.py` |
| 3 sample sections | `lessons/tests/preskills-pilot/{g2-nbt-1, g4-nbt-1, rung-k}/preskills.html` and `preskills-key.html` |
| 2 real review lessons (slides, sheet, Group view) | `lessons/review-cpv-tens-and-ones/`, `lessons/review-cpv-count-to-20/` |
| Review lesson definitions and their builder | `lessons/_kit/preskills/review_defs.py`, `build_review_lessons.py` |
| Markdown generator | `lessons/_kit/preskills/make_specs.py` |
| Walkthrough and screenshots | `handoff/preskills-pilot/` |

### Rebuild
```
python3 lessons/_kit/preskills/build_preskills_cpv.py        # data + check (prints CHECK: PASS)
python3 lessons/_kit/preskills/render_preskills.py G2.NBT.1 G4.NBT.1 RUNG.counting-place-value.K
python3 lessons/_kit/preskills/build_review_lessons.py       # does not touch lessons/index.json
python3 lessons/_kit/preskills/make_specs.py
```

## Tim's decisions after the pilot (applied)
1. **Readiness checks (RC1, RC2)** for PK.CC.1 and the PK rung: "Match objects" and "Same or different" (pre-math: matching, same and different, pointing). Same "For the teacher" box, labeled RC. Sample: `lessons/tests/preskills-pilot/pk-cc-1/`.
2. **PK4 links:** new data file `lessons/_kit/strands/cpv_preskills_links.json` (`pk_unit_links`, each with a reason in `pk_unit_links_why`). The builder adds them to `requires`, and the PK4 preskills are now picked from them automatically (`how_picked`), with "needed for" computed. A new preskill "Count 1, 2 and 3" was added for PK.CC.3.
3. **G4.NBT.5:** its 2 critical-path steps are in the same new file (`g4_nbt_5_steps`, added to the Grade 4 rung). Its preskills are picked from them. Its short pre-assessment and its full unit assessment (the post-assessment, 8 questions from its 2 lessons) are in `lessons/tests/preskills-pilot/g4-nbt-5/` (`preskills.html`, `post.html` and keys). The lesson problems keep their own numbers; at merge, `render_unit_test.py` gives the post new numbers like every unit.
4. **New numbers** on all 22 reused strand questions (`NEW_NUMBERS` in the builder): same type and picture helper, answers worked out again.
5. **Unit questions hand-picked** for all 17 units and 7 rungs (`CORE_PICK`): the main ideas, easy to hard, one idea each. Four 2-part questions are split to their one-idea part (PK.CC.5 Q2, K.NBT.2 Q4, G4.NBT.1 Q1, G4 rung Q1). The checker fails on a unit question that starts "1. ...".
6. Assessment player view: a separate helper (not here). The preskills items carry id, prompt, read_aloud, answer/accept, kind, choices, picture and `render` (the picture helper call), so they map to an item format directly. Matched to `handoff/assessment-player/PAPER_ITEM_FORMAT.md` (branch assessment-player): the renderer also writes `paper.json` ("awsaj-paper/1", one item per question with svg, kind (`circle` for compare questions), choices, boxes, read_aloud, teacher.if_stuck, nowrite, source_lesson = the review lesson, and the key-only answer, accept, mistakes, picture_alt) in each sample folder. Open with `lessons/paper/?src=<folder>/paper.json`. No items.json is written there.
7. **Unit line,** word for word: "Unit questions show what is still to learn. No action needed. 3 of 3 right: this student may already know the unit; consider faster pacing or enrichment." It is in the box and on the key's Part 2.

Also: the K rung short pre is now 3 pages (K cards 2 a row); "Circle the bigger / smaller / warmer" questions are circled in place; review lessons use one answer box per number marked with its answer, so the shared joined digit strip (branch `answer-boxes-joined`, `lessons/_kit/answer_boxes.py`) styles them once that branch makes every number answer a digit strip (a shared-kit change, left to that branch).

## How the preskills were chosen
1. **Critical path first.** Every preskill is one or more steps marked critical (power standard) or connection in `lessons/intervention/pathways.json`. The checker fails if a step is not on the critical path.
2. **From earlier grades.** PK4 units, and a few Kindergarten units, use earlier units of the same grade; each one is flagged.
3. **Order:** earliest needed first, in pathway order (the build sorts them).
4. **"Needed for" is computed, not typed.** It lists the unit's or rung's critical steps whose prerequisite chain (`requires`) reaches the preskill step. The key prints it.
5. **Questions come from before the unit.** The checker fails if a question's source lesson is inside the unit or rung it serves. Because of this, the G1 and G2 strand questions that sit inside G1.NBT.1 or G2.NBT.1 were not used there; new questions from the earlier lesson were written instead.

**Question sources (50 in all).**
- **22 from strand questions,** with new numbers (decision 4): the same type, picture helper and read-aloud pattern.
- **28 new questions.** Each one is modeled on a problem in its source lesson and drawn with that lesson's own picture helper, with new numbers.
- **Every question carries:** `preskill`, `review_lesson`, `section: "preskills"`, `read_aloud`, `answer`/`accept` (letters accepted for choices), `ccss`, `source_lesson` and `how`. Choice items also name the mistake behind each wrong choice in `mistakes`.

## Preskill list per unit and rung
Full table with the critical-path step and "needed for": `handoff/preskills-pilot/preskills-by-unit.md`.

| Unit or rung | Preskills or readiness checks (earliest first) | Short pre: questions |
|---|---|---|
| PK.CC.1 | RC1 Match objects; RC2 Same or different | 7 |
| PK.CC.2 | PS1 Match objects; PS2 Find the group with more | 7 |
| PK.CC.3 | PS1 Count 1, 2 and 3; PS2 1 more (to 5) | 7 |
| PK.CC.4 | PS1 1 less (to 10); PS2 Count to 5 | 7 |
| PK.CC.5 | PS1 1 more (to 5); PS2 Count to 5 | 7 |
| PK.CC.6 | PS1 Find the group with more; PS2 1 more (to 5); PS3 Count 6, 7 and 8 | 9 |
| PK.CC.7 | PS1 1 more (to 5); PS2 Count to 10; PS3 Compare numbers to 10 | 9 |
| K.CC.1 | PS1 1 more (to 5); PS2 Count to 10; PS3 Compare numbers to 10 | 9 |
| K.CC.2 | PS1 1 less (to 10); PS2 Compare numbers to 10; PS3 Count to 20 | 9 |
| K.NBT.1 | PS1 1 less (to 10); PS2 Count to 20; PS3 Count past 20 | 9 |
| K.NBT.2 | PS1 Count to 20; PS2 Count past 20 | 7 |
| G1.NBT.1 | PS1 Compare numbers to 20; PS2 Count in 10s to 100; PS3 Tens and ones | 9 |
| G2.NBT.1 | PS1 Tens and ones; PS2 Split a number into tens and ones; PS3 Number line to 100 | 9 |
| G3.NBT.1 | PS1 Number line to 100; PS2 Hundreds, tens and ones; PS3 Number line to 1,000 | 9 |
| G4.NBT.1 | PS1 Number line to 1,000; PS2 Read 3-digit numbers; PS3 Round to the nearest 100 | 9 |
| G4.NBT.5 | PS1 1 less (to 10); PS2 Compare numbers to 100; PS3 Number line to 1,000 | 9 |
| G5.NBT.1 | PS1 Value of a digit to 1,000,000; PS2 Find 10,000 more; PS3 Number line to 1,000,000 | 9 |
| Rung PK | RC1 Match objects; RC2 Same or different | 7 |
| Rung K | PS1 1 more (to 5); PS2 Count to 10; PS3 Compare numbers to 10; PS4 Count to 20 | 11 |
| Rung G1 | PS1 Compare numbers to 20; PS2 Count in 10s to 100; PS3 Tens and ones | 9 |
| Rung G2 | PS1 Tens and ones; PS2 Split a number into tens and ones; PS3 Number line to 100 | 9 |
| Rung G3 | PS1 Number line to 100; PS2 Hundreds, tens and ones; PS3 Number line to 1,000 | 9 |
| Rung G4 | PS1 Number line to 1,000; PS2 Read 3-digit numbers; PS3 Round to the nearest 100 | 9 |
| Rung G5 | PS1 Value of a digit to 1,000,000; PS2 Find 10,000 more; PS3 Number line to 1,000,000 | 9 |

**Short pre-assessment** (Tim, 4 Dec). It takes about 10 minutes and has 2 parts:
- **Part 1, Preskills:** 2 questions per preskill.
- **Part 2:** 3 unit questions, one per key idea. They are taken read-only from the current unit or rung pre-assessment, by id.

How the 3 unit questions were picked:
- **G2.NBT.1 and G4.NBT.1:** chosen by hand (G2: read and write to 1,000, compare, partition; G4: 1,000 and 10 less, number line, round to 1,000).
- **The rest:** picked automatically, one per third of the unit's critical path. Check them by eye.

The full assessment stays as the post-assessment.

**PS naming and the "For the teacher" box** (Tim, 4 Dec). The preskills are PS1, PS2, PS3 in the score strip and section bars. Under the score strip on page 1 a small "For the teacher" box (larger on the key) gives Tim's rule word for word (`ps_rule`), the review lesson title for each PS, and "Unit questions show what is still to learn. No action needed." Also added to `handoff/PRESKILLS_PLAN.md` (main's latest version plus a new section).

**Key guidance** (`miss_rule` = `{"1": "suggest", "2": "recommend"}`). The teacher decides; the key gives this guidance for each preskill:

| Result on a preskill | Key says |
|---|---|
| 2 right | No review needed. |
| 1 wrong | Weak. Best to do the review lesson. |
| 2 wrong | Do the review lesson before the unit. |
| Most of the class misses it | Teach it to the whole class. |

Unit questions: the box says "Unit questions show what is still to learn. No action needed." The key's Part 2 note keeps the plan's "3 of 3: may already know this unit; check with the post-assessment and consider faster pacing." (Tim: keep both, or only the box line?)

## Screenshots (`handoff/preskills-pilot/`)

**Sample Preskills sections** (student paper and key for each):
- G2.NBT.1: `sample-g2-nbt-1-preskills.png`, `sample-g2-nbt-1-preskills-key.png`.
- G4.NBT.1: `sample-g4-nbt-1-preskills.png`, `sample-g4-nbt-1-preskills-key.png`.
- Kindergarten rung: `sample-rung-k-preskills.png`, `sample-rung-k-preskills-key.png`.

**Review lesson: Tens and ones.**
- `review-tens-and-ones-slide1.png`: title.
- `-slide6.png`: Learn.
- `-slide7.png`: I Do, with objects.
- `-slide9.png`: We Do, with pictures.
- `-slide11.png`: You Do, with numbers.
- `-slide13.png`: Exit.
- `review-tens-and-ones-group.png`: Group view.
- `review-tens-and-ones-sheet.png`: the student sheet.

**Review lesson: Count to 20.**
- `review-count-to-20-slide1.png`: title.
- `-slide7.png`: with objects.
- `-slide9.png`: with pictures.
- `-slide11.png`: with numbers.
- `review-count-to-20-sheet.png`: the student sheet.

**Walkthrough:** `walkthrough-1` to `walkthrough-5` `*.png`, including `walkthrough-3-teacher-wording.png` (the key's teacher wording page).

## Steps to merge Preskills into the unit and rung pre-assessments, keys and Forms (later)
Do this after `audit-assessments` is merged: it owns `items.json` and the keys.

1. **Data.** Run `build_preskills_cpv.py` and get `CHECK: PASS`. For each target, the Preskills items are `targets[].preskills[]`, looked up in `preskills[].questions`. The unit questions are `targets[].core[]`.
2. **Unit pre-assessments** (`lessons/_kit/render_unit_test.py`).
   - In `build_items()`, for form `pre` only, replace the item list with:
     - the Preskills items, in target order;
     - then the 3 core items, matched by id from the current pre list.
   - `post` stays the full assessment.
   - Draw the Preskills items with `render_strand_test.to_test_item()`, as `render_preskills.py` does.
   - **Gate:** exempt items with `section == "preskills"` from the alignment and on-grade rules. They are earlier-grade on purpose. Keep the answers and language rules.
   - **Limits:** the pre has 6 to 11 items.
     - Raise `CAP` for `pre`, or skip it for `pre`.
     - Check the `time` warning: it fires above 11 minutes, and PK counts 1.2 minutes an item.
     - Check `PAGE_CAP`: the K rung Preskills alone took 4 pages at K size.
     - Set `DESIGN_PAGES` for pre.
3. **Rung pre-assessments** (`lessons/_kit/render_rung_test.py`, which reuses `render_unit_test`). Make the same change for target `RUNG.counting-place-value.<grade>`.
4. **Numbering.**
   - Number every question 1 to N straight through: Preskills first, then the unit questions.
   - Item ids keep their own namespaces: `PS-CPV-<preskill>-<n>`, and the original ids for the core items.
   - The paper cut-out must find each question by its printed number across sections. Never number from 1 inside a section: the strand cut-out bug (252 wrong pictures) came from exactly that.
   - After rendering, check 3 cut-outs from different sections.
5. **Keys.**
   - Print the "For the teacher" box under the score strip (paper small, key larger) from `ps_rule`, with PS1, PS2 ... and each review lesson title: copy it from `render_preskills.py`.
   - For the core questions, print the `core_rule` lines.
   - Add a class record column for each preskill (right out of 2) and the review lessons chosen.
   - The miss rule is one field (`miss_rule`). If Tim changes it, change the data, not the renderer.
6. **Forms** (`handoff/COWORK_FORMS_PROMPT.md`, `lessons/tests/forms-manifest.json`).
   - In each pre Form, the Preskills section comes first. Each question carries `section: "preskills"`, `preskill` and `review_lesson`.
   - Score Preskills separately from the 3 unit questions.
   - The record Sheet counts the wrong answers per preskill and lists suggested (1 wrong) and recommended (2 wrong) review lessons per student. The teacher decides.
   - Regenerate `forms-manifest.json` counts.
7. **Cut-outs.** After each re-render, run `python3 lessons/_kit/paper_cutouts.py <port> <folder>` for that folder, then check 3 cut-outs show their own question number.
8. **Review lessons on the site.**
   - Build them with `build_review_lessons.py`. They stay out of `defs/`: a file there joins `LESSONS` for every builder and the lesson list.
   - List them under the unit as "Before the unit: review lessons", in the unit's color, in `index.html` and `lessons/tests/assess.js`.
   - Give them a `review_lesson: true` flag in the index entry. Make `lessonlist_test` skip them in unit counts: never count them as unit lessons.
9. **The other 21 review lessons.** Build each one from its spec in `review_lessons.py` with the same pattern as `review_defs.py`. Each takes about 30 to 60 minutes.
10. **Tests.**
    - `menus_test`, then `git checkout -- lessons/_kit/handoff/team/qa`.
    - `lessonlist_test`.
    - The unit and rung assessment gates.
    - `build_preskills_cpv.py --check`.

## Checks before push (DESIGN_RULES.md on main, read again at a34524ee5), on what this branch adds

| Check | Result |
|---|---|
| 1 Render and look | Done for the 3 sections and keys, both review lessons (slides, sheets, Group view) and the walkthrough. Screenshots in `handoff/preskills-pilot/`. |
| 2 Answer boxes | Short pre-assessments and keys: every number answer is one joined box (Option 2: thick border, light gray dashed dividers), one space per digit, commas on the dividers, red digits on keys, no wide box (checked: no `class="box"` left). Measured with getBoundingClientRect: G2 1.50 cm, G4 1.20 cm, K rung 2.00 cm. Review lessons: one box per digit, but the engine's separate boxes and size (see "Not done"). |
| 3 Choices | A, B, C list at the bottom (option 5) where the choices are answers to work out. "Circle the bigger / smaller / row" questions: the numbers big, centered, on one line, circled in place, no letters. Picture rows to compare: boxed rows, no letters, kept one above the other so the one-to-one lining up shows. |
| 3b Focus picture | The pictures are centered and fill the card width or height (the packer grows them). PS2 counters on the G4 page and some strand pictures stay smaller than the card. |
| 4 No dead space, clipping, arrows | G2.NBT.1 and G4.NBT.1 papers are 2 full pages; the unit questions share page 2 evenly. Keys add a teacher wording page. The K rung paper is now 3 pages (K cards 2 a row). No clipping. Arrows meet their heads. Headings use Lexend. |
| 5 Picture counts | Checked by eye on every sample question. Q3 (G2) now shows one picture (the part-whole model), not two. |
| 6 Wording scan | PASS on all rendered pages and on the data (the checker now also scans `ps_rule`, `teacher`, `if_stuck`, `no_writing`). |
| 7 Speaker icons | None. |
| 8 Paper cut-outs | Not run: no real assessment was re-rendered (merge step 7). |
| 9 Tests | `menus_test` 110 passed, 0 failed; `lessonlist_test` 2,480 passed, 0 failed (run before the last changes, which touch only new files). |
| 10 Data | No 11-digit numbers; `lessons/index.json` not changed; SAMPLE-0001 only. |

## Teacher wording and supports (Tim, 4 Dec)
- **Short pre-assessment:** the key's last page is the teacher wording: launch lines, routine, point/say/write, recording, and for every question the read-aloud, the No-writing way, "if stuck, say or show" (naming the prerequisite and its review lesson) and what counts as right; then going over answers and what to do next. The data is in `teacher` and in each question's `if_stuck` and `no_writing`.
- **Review lessons (built):** the lesson code is reused, nothing new. Every problem has `_gd` teacher notes (intro, steps, say, students say, watch for, if stuck, ELL access, Tier 2-3 access, tools) and the Concrete / visual support card; `set_nopencil` gives every problem its No-writing way (cards.pdf is built); `L["guide"]` has the tabs (Title, Warm-up, Check, Learn, I Do, We Do, You Do, Exit, Sheet) with launch, routine, going over answers and what to do next; the Group view is the instructional assistant's script. Show answer is the player's Answer button. Show steps is on the tools-frame branch, not on main.
- **Review lesson specs (not built):** each spec in `review-lesson-specs.md` has the same teacher wording parts and the 4 support options (ELL, Tier 2-3, Concrete / visual, No-writing).
- **Assessment questions in the player:** the short pre-assessment is paper and Form, like the other assessments, so it has no slide player; its supports are in the key. Giving assessment questions the player's support buttons would be a new feature for all assessments (Tim to decide).

## Not done, or partly done
- **Review lesson sheets and slides** have one box per digit (each answer box repeated per digit), but as the engine's separate boxes at the engine's size, not the joined Option 2 box: the engine and the player drop inline styles, so the joined box needs the shared box component in `render_sheet2` and the player (DESIGN_RULES audit, phase 1); the shared digit-box component (`PICTURE_AUDIT_PLAN.md`, phase 1) does not exist yet, so the size is the engine's, not 1.5 cm. On the Grade 1 sheet the line "tens ones = " wraps before the "=" (the 2 digit boxes stay together). Warm-up and Check numbering is still the engine's (Check is lettered A).
- **Part 2 unit questions** are drawn again from their lesson problems with `render_unit_test` / `render_rung_test` (same ids and numbers as the current pre-assessments, read-only), with one box per digit. Where the answer is drawn inside the lesson picture (the circle in "Write <, > or =" with Hundreds | Tens | Ones tables), the key gives the answer in a red note under the picture, not inside the circle.
  - Some of the auto-picked core questions ask 2 things (PK "1. ... 2. ..."), which breaks "one question per problem".
- **Page fill:** the pages use the lesson sheet packer, set to try tighter card sizes whenever that saves a page; a card grows only into room left at the end of its page (work room). G2.NBT.1 and G4.NBT.1 are 2 pages each (paper and key). The K rung (11 questions, K-size full-width cards) is 4 pages, and its last page is not full.
- **22 of 24 review lessons** are complete specs, not built lessons.
- **"Before the unit: review lessons"** is not on the grade page yet (merge step 8).
- **Weekly quiz step** in the walkthrough is a placeholder.
- **The existing strand page** in walkthrough step 1 still says "Strand test" in its title. It is not edited here; `audit-assessments` owns it.

- **Count to 20 sheet:** 5 pages plus 1 Extra Practice page; the second exit problem moved to Extra Practice (the lesson engine's page cap for Kindergarten).
- **"Teen numbers"** was dropped from the library: after the choices were re-aligned to the critical path, no unit or rung used it (the checker now fails on an unused preskill).

## What Tim must decide
1. The PK4 links in `cpv_preskills_links.json` (9 links, each with a reason): check them before they go into `prereq.json`.
2. G4.NBT.5's 2 steps and their prerequisites (count back, number line to 1,000, compare numbers): OK?
3. Review lesson answer boxes: they become joined digit strips when `answer-boxes-joined` makes every number answer a strip in `render_sheet2` (that branch's change).
