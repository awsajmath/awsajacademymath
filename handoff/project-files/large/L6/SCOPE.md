# L6 scope: Build and See steps plus the Concrete switch (K to G3)

Scoping only, 11 Dec 2026. Nothing on the site was changed. Read from main at 8fdb03654a, branch duet-reports (cpa-audit/REPORT.md, materials/DRAFT.md, steps-style/COVERAGE.md), handoff/PLAN.md (L6, D0), SPED_ELL_DECISIONS.md ("Concrete and visual in every K-3 problem", lines 613 to 653) and d0/D0_PLAN_11DEC.md.

## What L6 is (the owner's decisions, 7 and 8 Dec)
- K to G3: each problem runs concrete (Build), then visual (See), then the existing abstract step (Write). Problems stay the same.
- A clear skip control to go straight to the abstract step.
- Build and See are made from the existing Concrete/visual card text (trimmed); the card is then retired.
- Concrete switch remembered per class and per unit, with a default per unit. Off: Build leaves the flow and shows as a support pill on each problem.
- Teacher-led on Learn, I Do and the first We Do. Exit ticket: optional "build or show, then record on paper".
- Problems that cannot sensibly be built (big numbers, number line position, scales, charts): See, then Write only.

## Where the Concrete/visual card lives today
| Layer | Where | Notes |
|---|---|---|
| Data | `window.LESSON.guideSlides` in each `lessons/<slug>/index.html`, one `<div class="gq">` per problem, `<details class="gsupport">` "Concrete/visual access" | Parts: Tools row, h5 "Concrete (hands-on)" + `.gstool[data-role=concrete]`, h5 "Visual" + `.gstool[data-role=visual]`, h5 "Teacher words", sometimes "More ideas" |
| Builder | `lessons/_kit/lessons.py` `_gd(support=...)` (line 383, card at 430) and `set_support_tools()` (line 654, asserts every note has a card) | |
| Guide panel | `lessons/player/guide3.js` lines 350 to 395: `EARLY` (PK to G2) shows the card with each problem, `cvDecorate()`, "Full card", close saved per device as `awsajPlayer:cvGuide` | G3 to G5: under More help, `nav.js` `supportItems` / `supportChips` (lines 533 to 595) |
| A+ tab | `aplus.js` `renderSupport` (lines 652 to 731), hidden by `guide3.js` `noSupTab()` | Dead code once L6 lands |
| Print | `nav.js` lines 199, 644 to 731 (teacher wording prints the card) | Student "pages" option exists, 0 lessons use it |
| Slides, Steps | Not used. `probsteps.js` never reads the card | |

Example (G1 Add by making 10, slide 7): Concrete "Put 8 red counters on a ten frame and 5 blue on another. Move 2 blue to fill the first frame. Count the full frame as 10, then 3 more: 13." Visual "Draw a part-whole model: 5 is 2 and 3. Draw a jump from 8 to 10, then 3 more to 13." The visual names a different model from the slide's ten frames, the kind of slip the D0 step 3 edit pass must catch.

## How many K-3 problems have it (Duet audit script, not re-run)
| Grade | Lessons | Unique problems | With card | Concrete tool is really a picture tool | Lessons with no tool buttons |
|---|---|---|---|---|---|
| K | 119 | 2,892 | 2,773 | 5% | 0 |
| G1 | 128 | 3,141 | 3,011 | 13% | 52 |
| G2 | 149 | 3,659 | 3,510 | 35% | 55 |
| G3 | 144 | 3,560 | 3,416 | 58% | 50 |
| All | 540 | 13,252 | 12,710 (95.9%) | | 157 |

Only the Learn slide of each lesson has no card. Rough visual-only count (See, then Write, no Build): about 450 to 600 G2-G3 problems by the card check; the G3 reader's lesson split puts it higher (686 G3 problems in visual-only lessons plus part of 589 mixed). Needs a hand pass.

## How the new steps would be carried
One list of steps per problem feeds both the Steps view and the Guide panel step dots (SPED_ELL_DECISIONS, 10 Dec), so Build and See are added once.

1. **Data.** A new per-problem block next to the card, made by a script from the card text after the D0 step 3 edit: `cpa: {flow: "bsw" | "sw", build: [{text, say, ask, look, mat, tool}], see: [...]}`. `mat` names the material key (counters, ten frame, base 10) for M9; `tool` keeps the card's `.gstool` setup. Built into `window.LESSON` by `lessons.py` so the player needs no extra fetch. The card's own "Teacher words" line is dropped (two SAY lines today in more than 99% of problems).
2. **Steps (`lessons/player/probsteps.js`).** Steps gain a `stage` field (build, see, write). Order: "We find" goal line, Build steps, See steps, the existing steps (Write), Why last (COVERAGE.md: the runs grow in the middle). Stage tabs Build, See, Write reuse the multi-part tabs; "Skip to Write" jumps to the first Write step. The `probsteps:step` event carries the stage. Build pictures show the material as real objects (shaded counters, plates); See shows the slide's own picture.
3. **Guide panel (`guide3.js`).** Each Build and See step brings its own SAY, ASK, LOOK FOR card, the same way `guide(q)` already returns `say`, `ask`, `look` per step (PROBSTEPS.md part 3). Write steps keep the existing guide3 lines word for word. `cvDecorate`, `cvGuide` and the "Concrete/visual access in the Guide" setting are removed.
4. **Slides.** The problem, picture and answer boxes stay as they are (the slide picture is the See step in most K-G1 problems). Suggested: a small Build, See, Write chip row on teacher-led problem slides that opens Steps at that stage (question 2).
5. **Switch off.** Build steps leave the list; a "Build" pill sits in the supports strip on each problem (`nav.js` supportItems) and opens the Build steps on their own. Visual-only problems show no pill.
6. **Lesson part rules.** Learn, I Do, first We Do: full Build steps, teacher-led. Later We Do and You Do: one collapsed line "Build it if you need to" (question 3). Exit ticket: optional "Build or show, then record on paper" pill. Warm-up and Check: pill only.
7. **Print.** The teacher print pack prints Build and See lines in place of the card (`nav.js`).

## Where the switch is stored
- `localStorage awsaj_class` (per grade through `awsaj_class_by_grade`), new field `cpa: {"G2.MD.3": false, ...}` holding only the units the class changed; missing means the unit default.
- Unit key: `lessons/intervention/intervention_units.json` `lesson_unit` maps lesson to unit (K 12 units, G1 10, G2 11, G3 12). Lessons not on a pathway (31 K, 157 G1-G3) have no unit code: use their WRM block as the key.
- Unit defaults: one small table (for example `lessons/_kit/strands/cpa_defaults.json`) built into the lesson. Duet proposal: K and G1 all on; G2 off for Mass and Capacity and Statistics; G3 off for Length and Perimeter, Time, Statistics, Position and Direction (plus Place Value number lines, rounding).
- Set in two places: the toggle on the Steps bar and Guide panel (saves for this class and unit) and a list of units in the home Class setup.
- Watch: `home.js` `clean()` rebuilds the setup from `blank()` and drops unknown fields, so `cpa` must be added there; `fullscreen-link.js` only fills `awsaj_class` on a device that has none (the switch will not follow a full-screen link to a device with its own setup).
- Not stored: "Skip to Write" on one problem is a one-off (question 4).

## Dependencies
- **D0 step 3 (card text edit pass) first.** L6 lifts the card text, so 4-digit concrete steps (80 G2, 361 G3), bags of 60 counters, folds into 7, 9 or 11, the 221 G3 floor number line lines, K "Draw" visual steps (74%) and tool/text mismatches (13% to 22%) must be fixed or marked visual-only before the lift. D0 questions 3 to 5 decide how.
- **M11 (Steps layout A) before the Steps UI.** Layout A (visual left, step list right, A-/A+, auto-scroll, blue circle badge) is locked but not built. Build the stage tabs and skip control on layout A, so M11 and the Steps part of L6 should be one job or M11 first. The data and Guide parts of L6 do not wait.
- **D0-1b / S17 (Steps guard).** Steps must never show an answer that is not on the card. Build steps stop before the answer ("How many fill it?"), Write gives it. Run the probsteps assessment over the new steps.
- **L5 (full Steps pass).** D0 puts L6 (step 4) before L5 (step 7). Keep Build and See in their own `cpa` block, apart from the Write steps, so L5 can rewrite Write and Why later without touching them; each problem is then touched twice, but cleanly. L5 house-form questions (D0 12 to 15) do not block L6.
- **M9 and the printable library (D0 steps 5 and 6).** M9 lists come from the Build steps' `mat` keys, so L6 should tag materials as it lifts. Wording in Build lines should name printable items (ten frame card, place value counters) per DRAFT.md, and wait for D0 question 8 (table kit) only for how lists show, not for L6.
- **Tools (S8, M18).** Build and See keep one tool button each with the card's setup; Demonstrate and Explore modes come later.

## Rough plan and effort (estimates, unsure)
| Part | Work | Effort |
|---|---|---|
| 0. Mockups to the owner | the two below, plus a switch-off view and a Class setup list if asked | done / 0.5 day |
| 1. Shared build | lift script (card to `cpa`), `lessons.py` build, `probsteps.js` stage + tabs + skip, `guide3.js` per-step cards, pill when off, storage + home Class setup, print, retire card code, assessment checks | 4 to 5 days |
| 2. K | 2,773 problems: Visual becomes "point to the slide picture"; story objects become counters; one anchor material per unit; group C number line lessons visual-only | 2 days |
| 3. G1 | 3,011 problems: easiest grade (numbers to 100); add tool buttons for 52 off-pathway lessons; scale reading and past-100 problems: one demo then See | 1.5 days |
| 4. G2 | 3,510 problems: mark visual-only (Mass and Capacity, Statistics, 80 4-digit steps); 55 lessons without tools; See often a different method from Write | 2.5 days |
| 5. G3 | 3,416 problems: most work: 58% "concrete" tools are pictures, 361 4-digit steps, 221 floor lines, folds, 5 units off by default; place value counters as the key object | 3.5 days |
| Total | after D0 step 3 and with M11 | about 14 days of build, then the owner checks each grade |

Roll out K, G1, G2, G3 as the owner asked, each grade merged only after the owner's look. A random 12-problem check per grade before and after, as for the Steps fix.

## Mockups
- `/mnt/project-files/large/L6/L6-mockup-G1-add-by-making-10.webp`: G1 Add by making 10, slide 7 (I Do), on Build step 2.
- `/mnt/project-files/large/L6/L6-mockup-G3-multiply-and-divide-by-6.webp`: G3 Multiply and divide by 6, slide 9 (We Do), on See step 3 with Build done.

Both on layout A: big blue circle problem number, Build, See, Write stage tabs, "Skip to Write" button, the Concrete switch for the unit in the bar, the three stages side by side, the step list with the current step in yellow, a Guide strip with the step's new SAY, ASK, LOOK FOR, and a note on what the switch off does. Text is the card text, trimmed. Sources: /tmp/l6mock/gen.js (not in the repo).

## Questions for the owner before building (most important first)
1. **Names (D0 question 7):** call the steps "Build" and "See", and the existing step "Write"? Suggested: yes.
2. **Slides:** keep problem slides as they are and run the flow in Steps and the Guide panel, with a small Build, See, Write chip row on teacher-led slides? Suggested: yes; no new slides.
3. **After the first We Do:** on later We Do and You Do problems, show Build as one collapsed line "Build it if you need to" (tap to open), and on the exit ticket as an optional "Build or show, then record on paper" pill? Suggested: yes.
4. **Skip control:** "Skip to Write" skips Build and See for this problem only (not saved); the Concrete switch is the saved choice for the class and unit? Suggested: yes.
5. **Unit defaults:** accept the Duet defaults (K and G1 on; G2 off for Mass and Capacity, Statistics; G3 off for Length and Perimeter, Time, Statistics, Position and Direction), with the switch shown in K too? Suggested: yes, and K shows the switch like other grades.
6. **Visual-only problems:** where Build does not work (about 450 to 600 or more G2-G3 problems), show See then Write with no Build pill at all, and drop the card's second "Teacher words" line everywhere? Suggested: yes to both; the owner gets the visual-only list per grade to scan.
