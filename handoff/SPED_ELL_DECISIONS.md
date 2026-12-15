# SPED and ELL design decisions (Tim, 4 Dec): build list for the other account

Students are SPED and ELL, and almost all of them are at the very **beginning** level of English.

| # | Suggestion | Tim's decision |
|---|---|---|
| 1 | Unit readiness check | Replaced by Tim's own design: **Preskills** at the start of every unit AND rung pre-assessment (2 questions per preskill, 4 to 8 in all), plus 2 to 4 **review lessons** per unit and rung. Pilot Counting and Place Value. See PRESKILLS_PLAN.md. |
| 2 | ELL language levels | **Beginning level only.** Picture word cards, pointing and gesture answers, and very short frames with a word bank. No Developing or Expanding levels. |
| 3 | Arabic glossary | Skip for now. |
| 4 + 5 | Weekly progress check + built-in review | **Weekly assessment quizzes on both pathways** (grade level units and Intervention rungs), used for assessment AND review. See below. |

## Weekly assessment quizzes
- **What's in them:** 6 to 8 questions, about 10 minutes. Most are on this week's lessons; 2 or 3 are spaced review from earlier units or rungs in the same strand (last week, 2 weeks ago, a month ago).
- **Both pathways:** one quiz per week per unit (grade level) and per rung (Intervention). Each follows its own pacing (Standard, Priority, Essential): the questions come from the lessons taught that week in that pacing.
- **Same parts as the other assessments:** paper, key, Google Form, read-aloud on every question, cut-out pictures (`paper_cutouts.py`), and the No-writing access options. Show them in the assessment strip as "Weekly quiz" in the unit's color, using teal like the unit and rung assessments.
- **Record:** each quiz is recorded in the TEST record like the other assessments, so teachers can graph a student's weeks. Real student data stays in the Sheet only, never on the site.
- **Pilot:** Counting and Place Value, both pathways. Show Tim before the other strands.
- **Wording:** "Weekly quiz" and "assessment", never "test"; US spelling, no em dashes.

## Decisions 6 to 16

| # | Suggestion | Tim's decision |
|---|---|---|
| 6 | The same lesson routine everywhere | **Audit and fix, and add a step strip.** Every lesson follows the same steps, icons and colors. A small "you are here" step strip on each slide shows where the class is. |
| 7 | One new idea per lesson; worked examples that fade | **Audit and fix.** A reviewer said lessons don't practice one problem type enough before moving on. Add the partly worked step; flag lessons with two new ideas so Tim can decide whether to split them. **This also starts Regenerate and Practice pages (see below).** |
| 8 | Concrete, then pictures, then numbers | **Audit and fix.** Also give a **picture option from the start** of every lesson, for when the teacher has no objects, and so older students can start from pictures with picture scaffolds and move to numbers. |
| 9 | Answering without writing | **Keep No-writing access as an option, not the default. Make sure it is high quality** (the cards audit continues). |
| 10 | A decision point after each check for understanding | **Add one to every check.** When students don't get it, name a **concrete prerequisite skill to teach** and give a ready reteach. Build it from the instructional assistant pre-teach pages as a starting point. |
| 11 | Vocabulary before the lesson | Key words stay part of the lesson. **Add good pictures to the key words on the slides** as lessons are worked on. Keep them off the student sheets, which would get too long. |
| 12 | Cut the language load, not the math | **Audit and rewrite** the word problems: short sentences, present tense, familiar Qatar settings and names, the same question verbs every time. The math stays identical. |
| 13 | One question per problem, white space, answer box always in the same place | **Audit and fix**, on sheets and assessments, together with the digit-box paper pilot. |
| 14 | Pictures that carry the math | **Add a "helps solve" rule** to the picture audits **and to the tools**: every picture shows the math, none is decoration. **Also: Show solution / Show steps for every problem.** See below. |
| 15 | Wrong answer choices that show the mistake | **Audit and fix** multiple-choice questions on assessments and quizzes. Each wrong choice is a common mistake, and the key names it. |
| 16 | Read-aloud and point/say/write answers | **Both.** A play button on every problem (slides, on-screen sheets, Forms), using the existing read-aloud lines. **The voice must be high quality (natural, clear, slow enough for beginning English learners); if it isn't, keep the play button off** (Tim). On all assessments students may point, say or write, and the key notes this. |

## Regenerate and Practice pages (Tim, from item 7)
- **Regenerate** button on each problem: a new problem of the same type.
- **Practice page** button: a full printable page of just that problem type. Alternatively, list every problem type in the lesson; the teacher prints them **in sections** or **mixed**.
- **Start with problems that are easy to generate** (numbers, pictures, models). Do word problems and other complex types later, from a checked bank of 12 to 15 versions each (Tim, 29 Nov).
- Pilot on Counting and Place Value first, the same strand as the other pilots.
- Regenerate engine answers (Tim, 4 Dec; handoff/TIM_ANSWERS_REGEN_DRIVE.md):
  - Hide the Easier button on a problem that is already the easiest kind (no gray-out, no same-level problem).
  - Counting pictures use the lessons' own objects (pencils, fish, apples ...) from a checked picture set, not only counters, cubes, stars and balls.
  - Trust the matching rules (lessons/regen/coverage.py) and turn the corner buttons on with no review pass first; run a report-first audit of the matches and fix the wrong ones from it.
  - Not built yet: wiring the engine into the player (the corner button and the Practice part). Plan: handoff/regen-engine/REPORT.md, "Integration plan".

## Show steps for every problem (Tim, from item 14)
- Where an answer is revealed ("Show answer", "Show solution", "Show steps"), the solution is **worked step by step**: each click shows the next step, cleanly animated, for **all** problems, on slides and in tools.
- This joins the tool frame work, which already has Show steps (tools-frame branch), and should reuse the same step engine.

## Warm-up, homework and quiz delivery (Tim, 4 Dec)
- **Weekly quizzes: each pacing gets its own quiz.** Standard, Priority and Essential each get a quiz built from the lessons that pacing taught that week. The 2 or 3 spaced review questions can be shared across pacings. They appear in the assessment strip for each week of each pacing tab.
- **Warm-up and homework go with each lesson:** every lesson gets a **Warm-up** button and a **Homework** button (lesson page and lesson row). It is the same paper whatever the pacing, because a slower pacing just reaches the lesson later.
- **Two levels per paper:** **Support** (more pictures, smaller numbers, fewer words) and **Core**. The teacher chooses per student. Keys for both.
- **Every homework page covers three parts** (Tim, 4 Dec):
  1. **Fluency:** facts and quick skills from the fluency curriculum;
  2. **Long-term recall from various domains:** earlier years and earlier units, across different domains;
  3. **Shorter-term learning from this year:** the prerequisites for the current lessons, and the recent lessons themselves.
- **Every daily warm-up starts with a fluency block** (Tim, 4 Dec):
  - 4 to 10 quick problems;
  - it follows a **fluency scope and sequence** per grade, moving a step each day;
  - earlier facts keep coming back, so everything is hit and then reviewed again over the year.
  - Base it on our fluency curriculum and the White Rose fluency materials.
- **Warm-up layout** (Tim, 4 Dec):
  - **top:** one row of **4 to 8 quick fluency problems**;
  - **underneath:** **3 or 4 larger problems**, the review and prior-knowledge mix (earlier this year, earlier years, and the current lesson's prerequisites).
- Content: a mix of recent learning, earlier this year, and the year or years before (see the warm-up audit, branch warmup-audit).

## Teacher wording (Tim, 4 Dec)
Every new warm-up, homework page, weekly quiz, preskills pre-assessment and review lesson has **teacher wording**, in the same format as the lessons' teacher guide:
- launch lines;
- the routine;
- a prompt for each problem, plus "if stuck, say or show..." naming the prerequisite to reteach;
- going over answers;
- what to do next from the results.

Homework also gets a short, picture-based note for families, with little English.

**Also (Tim, 4 Dec): teacher wording for everything a teacher runs:**
- Intervention rung lessons and review lessons;
- every tool, in the collapsible teacher-wording bar the tool frame redesign plans: what to say while modeling with the tool, and "if stuck" prompts;
- every support option: Additional supports, ELL access, Tier 2-3 access, Concrete/visual access, No-writing access.

Check which of these already have wording, and fill the gaps in the same format.

## The same options everywhere (Tim, 4 Dec)
Every new piece has **the same options and the same teacher wording format as the lesson problems**:
- warm-ups, homework, weekly quizzes, preskills pre-assessments and review lessons;
- Intervention rung lessons and tools.

The options are Additional supports, ELL access, Tier 2-3 access, Concrete/visual access, No-writing access, Show steps, Show answer and teacher wording. Reuse the lesson code for them; don't make new versions.

## Warm-up, homework and fluency decisions (Tim, 4 Dec, after the warm-up audit)
Report: `handoff/warmup-audit/REPORT.md` on branch `warmup-audit`.
1. **Quick facts row:** 6 facts on Core (1.2 cm boxes), 4 on Support.
2. **Fluency pace:** follows the school week (this week's step in the fluency sequence) plus spaced review, AND the teacher can set a lower fluency level for the class.
3. **PK4, G4 and G5 fluency sequences:** the helper's drafts are approved as drafts. Tim: **most of our G4 and G5 students don't know any of the facts in the four operations**, so the G4 and G5 sequences must start from the beginning: addition and subtraction facts first, then multiplication and division, with no assumed facts. **G4 and G5 must meet division facts written three ways:** the division sign (12 ÷ 3), the fraction bar (12 over 3), and the long division bracket (3 with 12 inside). Mix all three in the Quick facts rows.
4. **The lesson's Check merges into the warm-up**, as its "today's prerequisite" card; the decision point after it still names the reteach page.
5. **Weekly quiz day:** the full warm-up stays (warm-up and quiz both).
6. **Fluency Bee worksheet:** not used as it is. It's there for teachers to cut and use as they see fit. Our Quick facts row is the fluency practice.
7. **Homework:** Core 8 Facts + 3 This year + 3 Before; Support 6 + 3 + 2. One page, answers printed upside down. No Arabic line. (PK4 and K: Core 5 + 3 + 1, Support 2 + 3 + 2; see "PK and K homework" below.)
8. **Intervention rung papers:** no grade printed (the rung name only); the box size follows the rung's level.
9. **White Rose Flashback 4:** we don't use it. Where its problem sequences and visuals are good, we may take or replicate them in our warm-ups and homework (the site is private).
10. **"Which is longer?":** both layouts, depending on level and difficulty. Easier: lined up, starting at the same left line. Harder: objects not aligned (side by side or offset), so students must reason or measure.

## One player for every paper (Tim, 4 Dec)
Assessments, short pre-assessments, warm-ups, homework, weekly quizzes and review lesson sheets all open in **the same player as lessons**, one question per slide, with the same options as lesson problems. Student mode hides answers; key mode shows them step by step. It is built on branch `assessment-player`, and every paper builder outputs the shared item format in `handoff/assessment-player/PAPER_ITEM_FORMAT.md`.

## The lesson as four parts in order (Tim, 4 Dec)
Every lesson has four parts, always in this order: **Warm-up, Lesson, Exit ticket, Homework.**
- **On the lesson row** (grade pages, pathway pages) and in the player's top bar, each part has the same three choices: **PDF, Slides, Print.**
- **In the player,** the teacher moves **up or down** between the parts in that order (for example, the end of the Warm-up leads into the Lesson, and the end of the Lesson into the Exit ticket), and can print the current part from anywhere.
- All four parts open in the same player (see "One player for every paper").
- The warm-up includes the old Check as its prerequisite card. The exit ticket keeps its own No-writing card and decision point.
- **Lesson row layout: Option A, the part switch** (Tim, 4 Dec). The row keeps today's look. A 4-part switch (Warm-up | Lesson | Exit ticket | Homework, Lesson selected by default) replaces Sheet and Slides. Tapping a part pops up PDF, Slides and Print. Group stays. Mockup: `handoff/mockups/lesson-parts/lesson-row-options.png` (top row).
- **PK and K homework:** ONE printed page, with 2 cm boxes. Tim (5 Dec) cut it to **9 questions on Core and 7 on Support** (it was 6 facts + 3 This year + 3 Before = 12, and 4 + 3 + 2 = 9, and did not fit one page). Now Core has 5 facts + 3 This year + 1 Before; Support has 2 facts + 3 This year + 2 Before. Why this split: the 3 This year cards (today's lesson, a recent lesson, the Check) stay; Core facts are compact (3 to a row), so a Before card costs more room than a fact; Support facts carry pictures that often span 2 columns, so there a fact costs more than a Before card. The facts stay mixed (fluency facts and mental skills every week, current step and spaced review on Core).
- **Practice page output: one button makes the PDF and shows it on the board** (Tim, 4 Dec). In both Practice page dialogs (one problem and whole lesson), "Show on board" becomes "PDF + show on board": it makes the student page PDF and opens it on the board in the player. "Print PDF + key" stays. The key is never shown on the board. Matches `REGENERATE_SPEC.md` Output line. The mockups on `regenerate-mockups` still show the old label.
- **Regenerate placement: A, the corner button** (Tim, 4 Dec). A small round button in the top-right corner of each problem opens the menu (Same, Easier, Harder, Example, Practice page, Back, Forward, Original). The same button sits on PDF problems in the viewer (hidden when printed) and on assessment questions. Mockups: `handoff/regenerate-mockups/placement-A-corner*.png` on branch `regenerate-mockups`. This unblocks the Regenerate pilot (job 5 in `handoff/ORCHESTRATOR_PROMPT.md`).
- **Retake output matches the Practice page** (Tim, 4 Dec). The Retake panel's buttons are "PDF + show on board" and "Print retake + key". The key is never shown on the board.
- **Quick facts review mix: half and half** (Tim, 4 Dec). With spaced review on, 3 of the 6 facts are from the class level and 3 from earlier steps, so the menu's "3 of the 6" text is true. The mockup row (only 1 Step 6 fact) must be fixed to 3 + 3. Pilot checker: count facts by step on every row it makes.
- **Pilot check:** in `pdf-corner.png` the bottom bar says "Page 1 of 5" but the side bar says "p. 4/5". Check whether the real Sheet view has this mismatch and fix it if so.
- **Opening a Practice page in the player** (Tim, 4 Dec). Pressing "PDF + show on board" does four things:
  1. A temporary 5th part, **Practice**, appears in the part switch after Homework (Warm-up | Lesson | Exit ticket | Homework | Practice) and is selected. One problem per slide; the usual tools work. The teacher can switch back to the Lesson and return at any time. No tabs inside the player.
  2. The student page **PDF also opens in a new browser tab** (from the same click, so browsers allow it), so the teacher can save or print it and keep it after leaving the player.
  3. **Recent practice pages** are saved in that browser on that computer (last 10 per lesson), listed under the Practice part with date and version code. A new page is added to the list; it does not delete older ones.
  4. The **version code** (e.g. v7) remakes the same page and key on any computer. The saved list does not follow the teacher to other computers (that would need teacher accounts).
  **Mockup approved** (Tim, 4 Dec): `handoff/mockups/practice-part/` (green "5 Practice v7" after Homework; its menu has Open PDF, Print + key, Close Practice, Recent practice pages, Open by code). Build it in the Regenerate pilot.
- **File limit (19,000 files on Cloudflare): build papers in the player, skip cut-outs in the deploy** (Tim, 4 Dec). Keep one small JSON per paper (awsaj-paper/1); the player builds the slides and the printable page (Print or Save as PDF) on demand, instead of committing every HTML and PDF. Google Form cut-out pictures stay on GitHub but are left out of the deploy. Do this before merging `warmup-audit` and `weekly-quiz-pilot`.
- **Answer-choice fix answers** (Tim, 4 Dec, from `handoff/fix-answer-choices/STATUS.md`):
  1. The helper's own mistake notes are accepted; list them all in the report.
  2. G1 "Circle the odd one out" is split into two questions: circle the odd one out (choice), then "It is the only one with a ___" (choice of words).
  3. G2 bowls and plates stays as 3 questions (30 ÷ 6, 30 ÷ 5, then bowl or plate).
  4. Lettered-list choices and joined digit boxes go on every assessment in the same pass as "every number answer in a joined box", after Tim approves the pilot pages; Form pictures are re-cut once.
- **Weekly quiz answers** (Tim, 4 Dec, from `handoff/WEEKLY_QUIZ_PILOT_REPORT.md`):
  1. Rung pace: 2 lessons a week, core steps only.
  2. The first week of a grade's strand reviews last year's same strand (2 or 3 questions).
  3. Use the lessons' own problems now; swap them for Regenerate twins at the same level once the Regenerate pilot works.
  4. One Google Form per quiz.
- **Paper player answers** (Tim, 4 Dec, from `handoff/assessment-player/STATUS.md`):
  1. Keep two pills: "Slides" (student view) and "Key slides".
  2. **No read-aloud play button for now**, not even with a natural voice or a recording. Remove it from the player.
  3. The four-part lesson mockups 1 to 3 (`handoff/assessment-player/mockup-parts-*.png`) are approved. Build after `warmup-audit` is merged. Practice joins as a 5th part when open.
  4. The Exit ticket is its own short paper (half page, key, opens in the player, can feed a Form), built from the lesson's exit items.
  5. Questions with no HTML twin: the renderers add the structured version for every question (fits the file-limit plan); cut-outs then only feed the Forms.
- **Tool bar: Option 1** (Tim, 4 Dec), `handoff/mockups/toolbar/option-1-*.png`: a slim strip at the top right (3 best tools, All tools, Hide) and the teacher wording in a side panel with its own Hide. **Tool window placement is open:** Tim does not want a tool to cover the problem if at all possible. The `tools-frame` session makes 3 placement mockups (`handoff/tools-frame/tool-window-*.png`) for him to choose from.
- **Measurement strand assessment wording** (Tim, 4 Dec): plain wording with the math word kept, and "Circle" to match the paper, e.g. "Circle the container that holds more (greater capacity)." Apply the same pattern to the other 29 Nov changes, then re-render (`render_strand_test.py measurement`) and re-cut (`paper_cutouts.py <port> strand-measurement`).
- **Preskills pilot answers** (Tim, 4 Dec): the 9 PK4 links in `lessons/_kit/strands/cpv_preskills_links.json` are approved (they go into `prereq.json`); G4.NBT.5's 2 steps, their prerequisites and PS1 to PS3 are approved; for 3 of 3 unit questions keep both the page-1 box line and the key's faster-pacing note.
- **CPV lesson-fix recipe approved for rollout** (Tim, 4 Dec), from `cpv-lesson-fixes` (G2 Compare numbers to 1,000): partly worked We Do 1, 3 ★ of one type in You Do, harder problems to Extra Practice, plain-English word problems. In the same pass fix: "&gt;"/"&lt;" shown as text in Let's learn; loose "A B" under I Do pictures (use choice boxes like the sheet); "is less than is greater than" run together on slides (two word boxes to circle); numbers with no gaps in "Which is the greatest?" lists. Send Tim 2 or 3 before/after pairs per grade.
- **Slides: problems large and centered, using the full space** (Tim, 4 Dec), unless the problem needs room to work it out, then give room for that. Rule in `handoff/DESIGN_RULES.md`. A report-only slide-size audit comes first (`handoff/subsessions/slide-size-audit.md`).
- **One site for GitHub Pages and Cloudflare** (Tim, 4 Dec: compatible with both; push to GitHub only, never deploy to Cloudflare from a session). `lessons/_kit/publish.py` holds the one exclude list and writes `_config.yml` (GitHub Pages) and `.assetsignore` (Cloudflare); `--check` tests both limits (today 9,396 files, 0.96 GB: OK for both, but GitHub Pages is near its 1 GB limit, so the "papers built in the player" change must come before the warm-up and weekly-quiz merges). The Form cut-outs are left out of both and load from raw.githubusercontent.com (`COWORK_FORMS_PROMPT.md` updated). When the paper player merges, its cut-out fallback must use the same GitHub address. Checked: a local Jekyll 3.10 build, and the home page, grade list, a lesson, sheet, group page and PD mode served under `/awsajacademymath/` with 0 failed requests; menus_test 110/0. **Tim to do:** turn on GitHub Pages (Settings, Pages, branch main, folder root). Feedback and sign-in on the github.io copy need the tracker Worker to allow that address; sessions must not touch that Worker.

## Drive layout (Tim, 4 Dec)
- Fit the new resources into the existing White Rose Maths Primary folders: lessons in Lessons > Year > existing Block folder > NN Lesson; assessments in Training > Assessments 2026-27; new top-level folders Intervention pathway and Weekly quizzes. Upload when everything is finished.
- Drive export answers (Tim, 4 Dec; handoff/TIM_ANSWERS_REGEN_DRIVE.md):
  - Keep the existing Year folders (Reception, Year 1 to Year 6); add the US grade in brackets to folders we create, e.g. "Year 2 (Grade 1)". Existing folders cannot be renamed.
  - Before uploading, read the real Block folder names in each Year folder on Drive (read only), fix lessons/_kit/drive_blocks.json, then re-run drive_export.py --check and the unit checks.
  - Lessons with no White Rose footer (68) go in a new "90 Awsaj custom lessons" folder in each Year folder.
  - Each Intervention pathway folder gets Drive shortcuts to its assessments and keys; the files stay in Training/Assessments 2026-27.
- Rename "rung" (Tim, 4 Dec): everywhere teachers or students see it (site, pathway pages, assessments, keys, Drive folder names, reports), "rung" becomes "Grade N Intervention", and its assessment "Grade N Intervention assessment". Code and file names can follow later. One session does it, because other sessions own those files.

## Tool window placement (Tim, 4 Dec)
- Mockup A by default (the slide shrinks left, the panel sits on the right), but the tool docks INTO the teacher wording panel as a tab: the panel gets tabs (Guide, then one per open tool) and only widens when the tool needs more room. The current problem is never covered. Mockup to confirm before converting the 79 tools.

## Answer-box pilot (Tim, 4 Dec)
- Fix two things before rollout: multi-box lines stay on one line on the sheet (G4 item 3 "7,000 − [ ] = [ ]"), and the slide boxes get bigger with nothing cut off at 1366 x 768. New screenshots, then roll out one grade at a time, Grade 4 first.

## Slide size fix (Tim, 4 Dec)
- The player scales each problem UP to fill the usable area (cap about 2x) and centers it, mirroring today's shrink-to-fit. Go-ahead given after the round 2 pilot: now ON for every lesson. Slides that need working out keep NO labeled box: the work space is left blank or shown as grid paper (Tim, 4 Dec). Pilot on one lesson per grade first, with screenshots, before turning it on everywhere.

## Answer-box rollout approved (Tim, 4 Dec)
- Approved. Rule: every number answer with a known answer uses ONE large outer box split into digit spaces by dashed lines (the joined box), on sheets, slides, assessments and keys. No plain single box where the digit count is known. Roll out one grade at a time, Grade 4 first, with screenshots after each grade.

## Slide fill on everywhere; slide content bugs (Tim, 4 Dec)
- Slide fill (round 2 pilot): Tim said turn ON for every lesson; ?fill=0 switches it off. Merged to main 4 Dec (menus_test 110/0).
- Fix all six slide content bugs in the lesson builder (handoff/slide-size-audit/REPORT.md, "Content problems"): You Do rows show the real problem, choices become separate boxes to circle, every "Which...?" gets a way to answer, no stray "A B", no "&lt;" shown as text, no broken "38 [ ] 83: write". Pilot on g2 Compare numbers to 1,000 first, screenshots to Tim, then roll out. Owner: cpv-lesson-fixes session (it already edits render_html.py).

## Tool tabs approved (Tim, 4 Dec)
- The tool-as-a-tab layout (handoff/tools-frame/tool-window-tabs-1/2.png) is approved, with three fixes: draw the base-ten blocks bigger, keep only one Hide button, and let slide fill use the space left of the panel. Then convert the other 79 tools.

## Slide content fixes approved (Tim, 4 Dec)
- The 6 content fixes on g2 Compare numbers to 1,000 are approved. Make the You Do problems and the choice boxes bigger so they fill the space, then roll out to every lesson grade by grade (cpv-lesson-fixes session).

## Wording and small answers (Tim, 4 Dec)
- The verb "test" (try or check, e.g. "Test each corner") stays. Only the noun meaning an assessment changes.
- Lesson titles: rename to US spelling everywhere in one coordinated change (home app lookups included).
- Run the wording pass on the lesson and assessment generators too, so a re-render keeps it.
- G1 split question 8: number the shapes 1, 2, 3 in part 2; the choices stay A, B, C.
- K practice sheets: allow a 5th page, as in G1 to G5.
- PK4 and K: use "in all" everywhere (not "altogether").
- PK4 sheets: put the pictures back to full size; the 3rd star goes to Extra Practice.
- Tool size (Tim, 4 Dec): the size of layout B (handoff/tools-frame/base10-layout-b.png), but the tool stays a TAB beside the teacher directions in one panel (tab row: Guide, Additional supports, Contents, the tool). No collapsed icon strip. The picture (blocks, dots) fills the tool area.
- Base-ten blocks (Tim, 4 Dec): keep the tens upright but make the rods and cubes wider and chunkier so they fill the tool. They look too plain: 3 style mockups for Tim to choose from. Each tool's layout is fitted to its model type (tall, wide or grid) and to the problem type where it matters, for the best fit.

## Decimal answers and place-value shifts (Tim, 4 Dec)
- Decimal answers in joined boxes (circles must be BIG: diameter at least 40% of the digit height; the key fills it solid red; the decimal point on place value charts about 3x today's size): a blank circle sits between every pair of digit spaces, and the student fills the one where the point goes. On the key the right circle is filled red; on slides the Answer step fills it. Decimal points in given numbers are printed big and bold. Whole-number answers keep comma marks, with no circles.
- Every place-value shift (×/÷ 10, 100, 1,000) uses the hops (variant 1b), never the old diagonal arrows: assessments, keys, sheets and slides.
- G5 FDP rung key faults to fix everywhere: "1 tens" must be singular; Answer notes must read clearly; readable column headings and counter labels; the footer must not touch the page number; shorter titles.
- Base-ten style (Tim, 4 Dec): A, the slide look (handoff/tools-frame/base10-style-a.png): bright yellow tens and red ones with 3D faces, matching the slides and paper, used wherever the tools draw base-ten pieces. Layout per model type: tall models with the controls beside, wide models with the controls under, grids and arrays square.

## Picture fixes (Tim, 4 Dec)
- The picture audit is done (3,546 rows; branch picture-audit-all). Fix now, grade by grade, PK4 first. Any picture where you can't tell what the object is counts as misleading. Order: wrong, then misleading, then cosmetic. Every picture must be clearly recognizable, named in the words, and show the math (e.g. objects on a balance for heavier and lighter; no third figure between the choices). Before/after screenshots after each grade. Session: picture audits (session_013pHDnM4DJcYiH5ifWqzeCt), branch picture-fixes.
- Commas in joined boxes (Tim, 4 Dec): as big as the decimal circles. Each comma is bold, at least 40% of the digit height, on the baseline between digit spaces, on paper, keys and slides.

## Simplify (Tim, 4 Dec; mockups in handoff/simplify/)
- 1. Today card: home opens on Today + This week, for BOTH the grade-level pathway and the intervention pathway. Pacing is saved for each. The teacher's setup also saves which assessments are included or not: strand, unit, intervention, weekly quiz, CCSS domain assessments. Today/This week then shows only the included ones.
- 2. Guide: SAY, ASK, LOOK FOR per slide, plus a "More" button. An options menu lets each teacher pin anything else to always show (e.g. Best tools), remembered on the device.
- 3. Toolbar: 7 big labeled buttons (Back, Next, Pen, Eraser, Show answer, Tools, More). A teacher can pin any extra button from More onto the bar; remembered.
- 4. Print: "Print today's pack" as one PDF; the parts in it are set once and can be changed right there. "Print this week's pack" uses the same setting.
- 5. Assessments: a "This week" list by day (only the types the teacher included), plus a full-year assessment calendar page.
- 6. Lesson part bar: the 5 parts (Warm-up, I Do, We Do, You Do, Exit) plus Homework, Practice and, when there is one, Assessment. Tim chose option B (handoff/simplify/06-part-bar-B-chosen.png): a LESSON track with the 5 parts and a dot per slide ("slide 2 of 4" on the current part), plus separate pills for Homework, Practice and Assessment ("Today", with slide counts) that open their own decks. Slide stays full size.
- 7. One problem per slide, large and centered, except fluency sets (quick facts) stay together on one slide, each big, in a grid.
- 8. One look per manipulative everywhere (slides, sheets, assessments, tools): base-ten style A, counters, ten frames, place value counters, number lines, fraction bars. A shared style guide is made first.
- 9. "I can" under the title and a "Say it" stem strip on every slide, same place and style in every grade; a teacher can hide it from More.
- 10. Class setup (grade, pacing per pathway, assessments included) is saved on the device, with a "Copy my setup link" to restore it on another device. No logins, no student data.
- Supports in the Guide (Tim, 4 Dec; handoff/simplify/supports/supports-ABC.png): option C, set by group. No support pills or "Additional supports" tab. The teacher's groups (ELL, Tier 2-3) are set once (in Class setup); under LOOK FOR the Guide shows one line per group by itself, with "Your groups: ... (change)". "No writing access" stays a one-tap switch (always on view for PK4 to Grade 2). The top (best) tool buttons go at the VERY TOP of the Guide panel, above SAY.
- No writing access switch (Tim, 4 Dec): when a teacher turns it OFF, the switch disappears from the Guide into Settings, with a short note where it went ("No writing access is off. Turn it back on in Settings."). The choice is remembered for future lessons (saved on the device).
- Teach and Parts buttons (Tim, 4 Dec): on the Today card AND on every lesson (this week's or any other, chips and lesson rows), two buttons: Teach (opens the slides at once) and Parts beside it. Parts opens a pop-up listing Warm-up, Lesson, Exit ticket, Homework, Practice and Assessment (when there is one that day); each row has Slides, PDF and Print. The Today card also shows the day's assessments.
- Stems: off on grid slides (warm-up, check, exit) (Tim, 4 Dec).
- Teacher screen (Tim, 4 Dec; handoff/simplify/screen/A-pk4.png): layout A, the Coach panel: part bar on top, slide large on the left, Guide panel on the right (tool buttons, SAY, ASK, LOOK FOR, supports), 7-button toolbar at the bottom, top bar Back, title, Print. The panels are RESIZABLE (drag the edge between slide and Guide; the slide refits) and COLLAPSIBLE (the Guide panel and the bottom toolbar can each collapse to a small handle and come back with one tap). Sizes and collapsed states are remembered on the device.
- Pacing timer (Tim, 4 Dec): the Coach panel gets the pacing timer from mockup C (handoff/simplify/screen/screen-ABC.png): a timer for the current part ("We Do 5:48 of 10 min") and the whole lesson ("24:10 of 45 min"), set from what the teacher plans to go through (which parts, and minutes per part; sensible defaults per grade). It shows ahead/behind gently. Remembered on the device.
- Thin top (Tim, 4 Dec): in layout A the top bar can also collapse into a thin strip, like screen option B, if the teacher wants it. The thin strip keeps Back and the part bar track; one tap expands it. Remembered on the device.
- Timer place (Tim, 4 Dec): the pacing timer is a small chip in the top bar, top right next to Print ("We Do 5:48 / 10" with a thin progress line); tap for the lesson total, Pause and Plan. It stays visible when the top is thin.

## Regenerate round 2 (Tim, 4 Dec)
- Rounding problems draw a number line, like the lessons.
- Problems that ask students to circle or point get a "circle the answer" form (tap to circle on screen, pencil circle on paper).
- Missing counting objects (pom-poms, beads and others) are drawn first in our own style; Tim sees a picture sheet before they are used.
- Mixed numbers in answer keys read "2 3/4" (meta.answerText); treated as a bug fix.

## Fluency: full 12 × 12 facts (Tim, 4 Dec)
- Grade 4 and Grade 5 fluency sequences each cover ALL multiplication facts up to 12 × 12 during the year, after the addition and subtraction facts, with spaced review.
- Grade 5 also covers ALL the matching division facts (from the 12 × 12 table), written three ways (÷ sign, fraction bar, long-division bracket).
- The times-table facts start in Grade 3 (Tim): after addition and subtraction facts, G3 begins the multiplication facts and their matching division facts (within 100), working toward 12 × 12.
- Grade 2 starts the 2, 5 and 10 times tables (equal groups and skip counting, then the facts), after its addition and subtraction facts (Tim).
- A coverage check lists every fact per grade and fails if one is missing.

## Clock size (Tim, 4 Dec)
- Analog clocks are too small on the papers. Every clock (lessons, warm-ups, homework, practice) is at least 3.5 cm across on paper and fills at least 60% of its space; the numbers are large and never hidden by the hands; the hour hand is thick and clearly shorter. One shared clock drawing everywhere.

## Mixed skills in Quick facts (Tim, 4 Dec)
- The Quick facts row and homework Facts mix this week's fluency facts with rotating mental number skills (+10, +100, bonds, rounding, x10 and so on), like Mr Barton's Plenty in 20. Design: handoff/warmups-all/MIXED_SKILLS.md.

## Fluency is interleaved, not blocked (Tim, 4 Dec)
- Keep the content and times-table plan, but do NOT do addition and subtraction first in any grade. From week 1, every Quick facts row and homework Facts section mixes operations (add and subtract facts, the grade's times tables, rotating mental skills), with new facts in small sets and older ones spaced back (interleaving and spaced retrieval). G4 and G5 still assume nothing and grow every operation in parallel to the full 12 x 12 (G5 also every division fact).

## Operations and algebra back to the end of each grade; 8th strand (Tim, 4 Dec)
- Move the operations lessons and units, with any algebra, back to the end of each grade, as they were before the resequence (they had been moved next to Multiplication and Division).
- They become an 8th and final strand in the Intervention pathway.
- Report first (branch ops-algebra-strand, handoff/ops-algebra-strand/REPORT.md); Tim approves the list before data changes.

## When a class falls behind (Tim, 4 Dec)
- Catch-up per teacher only (no shared school calendar). Today follows the last lesson the teacher taught (a Taught mark), per pathway. If behind the calendar, a gentle "N lessons behind" opens suggestions: lessons safe to combine or skip (those Priority/Essential pacing leave out), a one-tap switch to Priority pacing, or jump to the calendar lesson. This week and assessments follow the teacher's position; the calendar's assessment shows as due.

## Intervention tracker for grade-level teachers (Tim, 4 Dec; mockups first)
- A grade-level class runs an intervention strand only while the grade-level units it follows are taught. Grade-level teachers with an intervention group see a tracker: day N of M, the level assessment day, the end date and the day they rejoin grade level. Intervention-only teachers do not get it (My class: "I teach: Grade level / Grade level with an intervention group / Intervention only").
- Start level is set per strand (Grade 1, 2, 3 ... Intervention, usually from the pre-assessment), with a per-strand "Include prerequisite lessons" switch. The dates are worked out from start level + prerequisites + pacing.
- Groups move through several levels within one grade-level unit (levels differ in size: e.g. 2 lessons, then 8, inside a 7-lesson unit). The plan flows level to level, with each level's assessment placed; the rest carries into the strand's next unit, or the group rejoins grade level at the class grade. The teacher can "Move up now" or hold.
- If the plan runs past the unit, it says so and offers: skip prerequisites, start a level higher, carry into the next unit, or switch to Priority pacing, each with new dates.

## Slide language help switches (Tim, 4 Dec)
- Two switches: "I can" and "Say it", each on or off, in More and pinnable. "Say it" starts on when My class has an ELL group, off otherwise, then follows the teacher's choice (remembered on the device). No stems on grid slides.

- Approved (Tim, 4 Dec, after the report): a new last block "Operations and Algebra" before Enrichment (21 lessons: PK 2, G2 2, G3 4, G4 4, G5 9; earlier versions never had them at the end, Tim chose the end anyway). Lesson in/out list as recommended; G1 equal-sign lessons stay in Addition and Subtraction (no K or G1 level); G5 "Add or multiply?" joins, Projects stays last in the new strand; the OA domain assessment stays after Multiplication and Division; strand 3 renamed "Multiplication and Division" (slug kept); new units go in the record template Sheet first; 30 new strand placement items reviewed by Tim before Forms.
- Update (Tim, 4 Dec): clocks bigger, at least 4.5 cm on paper and 70% of their space on slides. Blue hour hand (short, thick), red minute hand (long), matching the clock tool (Tim confirmed); they still differ by length and thickness in grayscale. One shared clock drawing (picture-fixes).
- Review lessons (Tim, 4 Dec): a review copy keeps its own slot labeled Review, moves to the last slot of its week, and never counts as a unit lesson (fixes the jumbled weeks; lesson counts unchanged).

## Intervention tracker look (Tim, 4 Dec)
- Tim likes **B (the slim strip under Today)** best, but found all three mockups (A, B, C on branch simplify-home, handoff/simplify-home/intervention-tracker/) confusing.
- Next: make B much simpler before building. One plain line, for example "Grade 2 Intervention: day 4 of 6. Assessment Tue 15 Dec. Back with the class Wed 16 Dec." The levels, prerequisites and over-run choices go behind a tap, and only show when the group is behind. Show Tim 3 simple versions of B first; build nothing until he picks.

## Keep the paperclips on the pacing guides (Tim, 4 Dec)
- Every lesson on the pacing guides (Weekly Pacing, lesson lists) keeps its paperclip: the hover panel with the original White Rose papers and the other resources (Twinkl, IXL, MW4K, prerequisites). New pages (Today, This week, Parts) must not replace it.
- Any change that moves lessons (the Operations and Algebra move, review lessons going last in the week) must keep each lesson's own paperclip: it follows the lesson, not the slot.
- Checked on main 4 Dec: G3 Weekly Pacing shows the clips. Each branch that touches the pacing guides adds a test: every lesson row on Weekly Pacing has its clip, and a moved lesson's clip still opens its own files.

## Small grids, graphs and charts on cards (Tim, 4 Dec)
- Picked **C with the question on the left** (mockup: `handoff/mockups/coord-grid/C-question-left.png`).
- The question sits in a left column with the answer boxes under it; the grid takes the full card height on the right.
- The grid is big: labels at least as big as the answer-box digits, a big point, thick axes.
- The **x axis is blue, the y axis red** (as in the Grid map tool), and the answer boxes match: blue box for x, red box for y, with "x across" and "y up" under them.
- Applies to every coordinate grid, graph and chart on warm-ups, homework, slides and papers: no small picture in a big card.
- **Picked (Tim, 4 Dec): B2**, the one plain line plus 6 small day dots (today ringed, the assessment day red). Mockup: branch simplify-home, `handoff/simplify-home/intervention-tracker/simple/B2-line-and-dots.png`. Build it, with the paperclip on Today's lesson.

## Practice engine (regen-strands round 3 questions, Tim, 4 Dec)
1. G5 factor pairs: keep the fixed rows with "Some rows may be empty." (no "write 0").
2. PK "First 4 ducks. Now 1." change problems: regenerate them with counters (`addsub_change`).
3. Two-part problems ("Find 10 less and 10 more than 32"): **C, one card with one number line**, the start number in the middle, a -10 hop and a +10 hop, the answer boxes where each hop lands (mockup `handoff/mockups/coord-grid/two-part-problems.png`). Use the same idea for other two-part problems where one picture shows both parts.
4. Long number sentences on small cards: an addition or subtraction with big numbers (like 4,527 + 1,386) is **written as column addition or subtraction** (in grades that have learned the column method); other long lines **wrap** onto a second line, only between boxes, never splitting a number.

## Fluency level switch on warm-ups and homework (Tim, 4 Dec)
- Each warm-up and homework paper in the player has three buttons for its fluency row: **Easier, Same, Harder**.
- Each press moves one more level: press Easier twice for 2 levels back, three times for 3, and so on (Harder the same way, forward). Same goes back to the lesson's own level.
- The fluency progression must have **at least 15 levels** per grade, and each level is a **mix** of facts and skills (interleaved, as decided), not one fact family.
- Only the fluency row changes; the rest of the page stays. The choice is remembered for that class.
- The same buttons work in the player too (the warm-up or homework shown on the board), not only before printing.

## Step by step (Tim, 4 Dec)
- **In the tools:** Show steps highlights one part at a time and says the running result (money: first coin "25", then "+10, 35", ...). All tools work this way.
- **On the problem itself (slide card and PDF):** picked **C** (mockups `handoff/mockups/step-by-step/`): each Next highlights the next part on the card and a number line under it grows hop by hop, with the spoken/written line ("10 more. 35 and 10 is 45.") and Back / Step N of M / Next. Use the number line where the problem is about counting on, adding or money; other problems highlight their parts with the running result.
- **Tools follow the problem:** with a tool open, choosing a new problem switches the tool to that problem's first best tool and loads it; a small "next tool" button cycles through that problem's best tools.
- **Tap a picture to see it big** (lightbox, pen still works); tap the problem card to make the problem big.
- **No sound button:** written notes for each step only.
- **All problems (Tim, 4 Dec, later):** "step by step demonstration (atomisation of steps) done with visuals and explanation for all problems". Each step is one small idea with a visual (hop, highlighted digit or box, column step, bar model, circled group, clock hand, coin total) and a written note. Owner: simplify-player (`lessons/player/probsteps.js`).
- **Fast facts and small problems:** step by step works there too; when the problem area is too small, Steps opens that problem full screen to play the steps, and closing returns to the same spot.
- **Fit rule:** steps play on the problem if they fit, otherwise in a full screen pop-up; if they are still too tall, the view scrolls, and each Next auto-scrolls the current step into view.
- **Always visual and color-coded:** every step has a visual (no text-only steps). Colors keep the same meaning everywhere (current part, running result, regrouping, given numbers), match between the problem, the visual and the note, and show the central idea (rods, groups, shaded parts, labeled hops). Earlier steps stay muted. AA contrast, never color alone.
- **On the student sheet:** Steps on a sheet problem opens its matching slide in a pop-up to play the steps; closing returns to the sheet in the same spot (one engine, the sheet keeps its look). Printed steps key: not decided.
- **Pen on the steps:** the full pen toolbar (pen, highlighter, colors, Magic color, eraser, Clear) works on the steps view and pop-up; ink is kept per step through Next/Back.
- **Guide follows the steps:** the teacher guide panel SAY / ASK / LOOK changes with each step (SAY every step, ASK at the start of each part, LOOK once per part); without step lines it shows the slide lines. Multi-part look (Tim picked): B, one number line per part with the result carried down, plus A's part tabs at the top showing where you are (Part 1 done, current part, Check). Mockups in `handoff/mockups/multistep/`. Guide panel: own arrows and part-grouped bubbles, linked to the stage by default with a link toggle.

## Help pages (Tim, 4 Dec, later)
- Build a help page for each tool and for each page of the site, once things are close to final. Not started.

## Station rotation (Tim, 4 Dec, idea, not built)
- Mixed classes rotate three groups (15 to 20 minutes each): teacher, instructional assistant, on their own.
- **New learning only at the teacher table.** The instructional assistant station practices what the teacher taught most recently (yesterday's lesson, guided, using the guide SAY lines). The on-their-own station is spaced review and fluency on older lessons (review-last, fluency ladders). No group meets new content without the teacher.
- Next: 3 mockups of a lesson "Stations" view for Tim to pick.

## Domain page look (Tim, 4 Dec, end)
- Tim prefers the OLD domain pacing page look (header card with strand pill, Standard/Priority/Essential tabs, "This domain at a glance" week strip, week timeline, unit cards with Checklist, lesson rows with Sheet/Slides/Print/Group, red Last day post-assessment row). Restore it as it was and just add a HW (homework) button to each lesson row. The warm-up stays part of the lesson (Slides opens on it, Print includes it); no Warm-Up button. Owner: simplify-home.

## Full-screen link (Tim, 5 Dec)
- A small full-screen link, icon only, on every page and in the lesson player. It opens the exact current page in a new tab: same lesson, same slide or PDF page, same view (Slides/PDF, guide panel, tool). Done in the player; still to add on every other page.

## Stations timing (Tim, 5 Dec)
- The whole station rotation fits about 45 minutes (3 groups x 15 minutes, or 2 groups x about 22 minutes).
- The independent station's FLOW is quite simple (Tim corrected: not the task itself): few steps, always in the same order, so students run it alone without an adult. The work can still be real practice.
- The independent flow is three steps (Tim, 5 Dec): get your sheet, answer, check (with the answer card). Same three steps every day.
- What students work on there can vary (Tim, 5 Dec): the lesson sheet, the warm-up, the homework, or IXL. The flow stays the same: get it, answer, check.
- Default independent work (Tim, 5 Dec): the warm-up (students already know how to try it), then fluency practice on the back of the same paper. Sheet, homework or IXL stay as teacher options.
- Independent paper (Tim, 5 Dec): warm-up on the front, a full page of fluency on the back, sized so the two together fill the whole 15-minute station.
- Keep the minutes-per-station buttons (15 / 18 / 20) as in the mockups (Tim, 5 Dec); 3 x 15 = 45 is the default.
- A working timer is on (Tim, 5 Dec): Start counts down each round from the chosen minutes, shows clearly when time is up, then moves to the next round of the rotation table.
- Layout picked (Tim, 5 Dec): mockup A, the three station cards side by side with the rotation table under them. Apply the decisions above (45 minutes, working timer, simple 3-step independent flow, warm-up front and fluency back).
- The station timer must also be in the lesson player itself (slides, sheets, papers), because the teacher teaches from there during the rotation (Tim, 5 Dec). Same timer as the Stations page: chosen minutes, counts down, clear time-up, shows which group rotates where; small, never covering content, and it keeps running when the teacher changes slide, page or view.

## Slides fit, pictures big, steps use the picture (Tim, 5 Dec: "I had said this before")
Tim's screenshots: a multiplication warm-up "8 x 7 =" with the 8 past the card's left edge; G5 equivalent fractions warm-up 2 "Write the coordinates of point A" with a small plane under the text (topic label under the Steps button); its Steps showing plain boxes (0, 3, 2, = (3, 2)) instead of moving on the plane.
These break rules ALREADY decided; they were not applied everywhere:
- Nothing cut off at 1366 x 768 (4 Dec, "Answer boxes" section above) and scale-to-fit (4 Dec).
- "Small grids, graphs and charts on cards" (4 Dec): question on the left, grid the full card height on the right, for EVERY grid, graph and chart on warm-ups, homework, slides and papers. The grids job only did the lesson slides of 11 coordinate lessons; warm-ups and items in other lessons were missed.
- "Step by step" (4 Dec): every step has a visual, no text-only steps, for all problems.
New (5 Dec):
- **Audit, not one-offs:** check every card in every grade (PK4 to G5) against these rules, with a measured list, so they stop coming back.
- **Coordinates in Steps:** start at 0 on the plane, hop across (labeled, blue), hop up (labeled, red), the point lights up, then write the pair.
- **PK4, K, G1, G2: Concrete/visual access directions always on** in the teaching script (guide panel and teacher wording) with each problem, not behind a toggle. The teacher can still close them. (Like "No writing access" always on view for PK4 to G2, 4 Dec.)

## Answers (Tim, 5 Dec, evening)
- **Assessment wording:** change only "test" to "assessment" on the existing assessment papers; keep every item the same (pre/post stay parallel, Google Forms unchanged). Full re-render waits for a new school year.
- **G5 Support homework:** drop the double ten frame on G5 Support facts so those papers fit one page.
- **G2 homework column sums:** 1.2 cm column digits on G2 paper.
- **G1/G2 homework when the lesson's question is a chart:** 2 Before cards instead of 3.
- **Practice (strands):** Easier / Same / Harder follow the lesson problem's own size (level rules like CPV).
- **Practice wording:** regenerated check problems follow the lesson's own wording (Yes / No when the lesson uses it).
- **Four-quadrant grids:** lesson marks (points, shapes) in a neutral dark colour; mirror lines green dashed; nothing red or blue that clashes with the axes.
- **Decimal circles:** only in answer boxes whose answer has a decimal point.
- **Strand assessments:** split: rebuild Multiplication and Division without the moved units, and make a new Operations and Algebra strand assessment (after Tim reviews the ops-algebra items).
- **Station timer button:** always in the player's top bar.

## Answers (Tim, 5 Dec, night)
- **Practice True or False cards:** statements that are not plain sums (comparisons, place-value words, fraction of an amount) also become 3-sentence cards, one kind of statement per card; a card follows the lesson's single operation.
- **Slide picture rule (replaces "40% of the card"):** the picture fills the slide's height beside the words (square and tall pictures) or its full width under them (wide pictures).
- **PK4 to G2 Concrete/visual card:** show only its Concrete and Visual lines by default so it fits without scrolling; the full card is one tap away.
- **Steps:** every step changes the picture, including "Write 4." (the box fills) and "Line them up." (matching lines).
- **Assessment shift charts:** re-flow those pages so the hop charts keep their old full size (drawing only, items unchanged).
- **G1 chart homework still over one page (tally charts, block diagrams, pictograms):** 1 Before card.
- **G4 guide:** write lesson-specific SAY / ASK / LOOK lines for the 35 slides left with neutral lines after the G4 re-render.
- **G2 sheet pictures (Tim, 5 Dec, night):** bigger pictures on paper come first; when that fills Extra Practice, the lowest-priority Extra We Do moves to slides only. G2 millimetres Exit 2 uses a shorter ruler (0 to 8 cm) drawn larger. Other grades opt in picture by picture (one line per def), not by raising the 80 mm cap for everyone.

## Interactive at-a-glance strips and buttons on the problem (Tim, 5 Dec, night)
- **Domain "at a glance" strip** (domain/pacing page: Standard, Priority and Essential pacing; lessons row, units row, other lessons, legend): every square, unit bar and dashed "other lesson" box opens a pop-up for what it stands for: the lesson (title, date or week, Slides / PDF / Print, Teach and Parts) or the unit (its lessons and its assessments). **Show the assessments on the strip too** (pre-assessment and post-assessment, and any rung or strand assessment, marked in place) for each pacing, also with pop-ups (open, print, Google Form).
- **Intervention pathway:** the same for its similar strip (critical path and full chain): each rung and lesson opens a pop-up with the lesson or assessment.
- **Buttons on the problem:** on slides, sheets and papers the Steps, Regenerate (Easier / Same / Harder) and Practice buttons sit inside the problem box they belong to. **PDF view: the side column is OK (Tim, 5 Dec, after a second look); keep it.**

## Steps start from the beginning (Tim, 5 Dec, night; screenshot: "Count in 5s. 35, 40, 45, [ ]" Steps started at 45)
1. **Sequences and patterns start from the first number:** the line starts at 35; one +5 hop to 40, one to 45, then the last hop lands on the empty box, which fills with 50.
2. **One hop per Next:** each press shows one hop with its rule label (+5) and the number it lands on; the matching number in the problem lights up at the same time.
3. **Predict before the answer:** a "What comes next?" step names the rule and shows a dashed hop to a "?" box; the next press reveals the answer and fills the problem's answer box.
4. **Every problem type starts from its starting point:** addition from the first number, counting from the first object, missing numbers from the first given number, coordinates from 0, column methods from the ones. No step skips ahead.
5. **Number lines in Steps:** ticks only where hops land, every landing labelled; given numbers in blue like the problem, the answer in green; no unlabelled ticks.
6. **Long sequences** (many given numbers, or big steps): the first 2 hops one per Next, then the rest of the given hops together in one step, then "What comes next?".
7. **Missing number in the middle** (35, __, 45, 50): find the rule from a known pair (45 to 50 is +5), start at 35, hop +5 into the box (40), then hop on to 45 to check it fits.
8. **Shape and colour patterns:** ring the first repeating part, then each next repeat one per Next, then "What comes next?" with a dashed box, then fill it.
9. **Printed steps key:** not now; Steps stays on screen. Revisit when the on-screen Steps are final.

## Regenerate buttons everywhere (Tim, 5 Dec, night)
- Warm-up and Check problems get the same Easier / Same / Harder / Practice buttons as the rest of the lesson ("like the rest of the lesson"). Warm-ups use the warm-up bank's own generators and levels; Checks are matched like lesson problems. Then raise coverage so every problem has them. Queue: right after slide fit part 3.

## Base-ten counting in Steps (Tim, 5 Dec, night; screenshot: Check 6 "4 hundreds = [ ]" had 2 steps and tiny overlapping flats)
- **Count each piece one by one:** one Next per piece: a big hundred flat appears, labelled 100; the next flat appears stacked on it, labelled 200; then 300; then 400. The running total shows with each one (and the matching digit lights in the place value chart). Same for tens rods (10, 20, 30 ...) and ones cubes. Long counts follow the long-sequence rule (first 2 one by one, then the rest together).
- **Big pictures:** the base-ten pieces fill the Steps area (as big as fits), never small thumbnails. The place value chart sits beside them, not above a tiny picture.
- **Then write the number:** the last step writes 400 in the answer box (green), after the counting.
- Applies to every base-ten, counter and place-value problem in Steps (flats, rods, cubes, place value counters).

## Regenerate: made and checked for each problem (Tim, 5 Dec, night)
Tim's screenshots: G3 "like I Do 1" (3-digit number shown with base-ten blocks): Harder v17 gave a 5-digit number with TTh/Th/H/T/O place value counters (out of G3's range and a different model); its Practice page was "Mixed" 2-digit to 3-digit base-ten (not like the Harder problem shown), item 8 drew 8 flats as a thin squashed strip, and the key's "common mistake: 28 = places swapped" for 820 makes no sense.
- **Every problem with buttons is made and checked:** for every lesson problem (and warm-up / Check once they get buttons), generate Easier, Same, Harder and the Practice page and check each against that problem: the **same model** (blocks stay blocks, counters stay counters), the **grade's number range** (G3 to 1,000), Same at the lesson problem's level and **Easier / Harder one step** from it, the **Practice page centred on the problem shown** (the level the teacher pressed, easy to hard around it, not mixed from other skills or grades), pictures at full size (never squashed strips), and every "common mistake" a real, sensible mistake for that number. Fix every failure, then a picture sheet per grade for Tim to eye-check. Do this before adding more coverage.
- **Practice from a regenerated problem:** pressing Practice while a regenerated problem (e.g. Harder v17) is shown makes the page at that problem's level and model.
- **Overlap (Tim, 5 Dec, night):** G3 "Represent numbers to 1,000" I Do 1: the big prompt "Count the candies." sits on top of the "I CAN show 3-digit numbers ..." line. Nothing may overlap anything on a slide: the I CAN line, title bar, prompt, picture, answer box and side buttons each keep their own space. Slide fit part 3 audits every slide for any two text or picture boxes that overlap (not only the card edge) and fixes them.

## Steps never give the answer early; use the problem's own picture; redo the Steps art (Tim, 5 Dec, night)
Screenshot: G3 "Count the candies" I Do 1 Steps, step 1 of 4 already showed the full place value chart 3 | 6 | 4 (the answer), drew generic grey base-ten pieces (an orange block for the hundreds), and shrank the problem's own jars and candies to a thumbnail in the corner.
- **Never give the answer early:** a digit, total or answer appears only at the step that finds it. The chart starts empty; "hundreds 3" fills in only after the jars of 100 are counted, and so on. Applies to every Steps model (charts, number lines, columns, bars, totals).
- **Use the problem's own picture, big:** Steps play on the problem's own objects (here the jars of 100, jars of 10 and candies), at full size, counting each one (100, 200, 300; 310, 320 ... 360; 361 ... 364). No generic stand-in pictures when the problem has its own; no thumbnails.
- **Redo the Steps art:** where Steps draw their own models (base-ten, counters, charts), use the site's approved look (base-ten style A: green hundred flats, bright yellow tens and red ones with 3D faces, as on the slides and tools), never grey or flat placeholder pieces.
- **No stray box characters in the Steps problem line:** "The number is □" shows a small empty square character for the answer box. In Steps the problem line shows the real answer box (the joined digit box, same as the slide), empty until the step that fills it; never a "□" glyph. Audit every Steps problem line for □ and other placeholder characters.

## Assessment pages: use the white space above the problems (Tim, 5 Dec, night)
On the hop-chart re-flow screenshot (G4 Multiplication and Division post-assessment), Tim: "there is still a lot of wasted white space above the problems that could be used." The standard chip (e.g. 4.NBT.A.1) sits on its own line under the prompt, and there is a gap before the picture. Fix: put the standard chip on the prompt's line (top right), close the gap between prompt and picture, and give that height back to the pictures, so the hop chart AND the other pictures (item 2 column grid, item 3 area model) are all full size without moving items. Only if a page still cannot fit everything at full size, move an item to the next page (items unchanged).

## Easier / Harder: a full ladder for every problem (Tim, 5 Dec, night)
Tim: "for the easier and harder practice make sure for each problem there is a full range of difficulty strands moving up and down." Every problem with Regenerate gets a full difficulty ladder, not one step each way: pressing Easier again keeps stepping down a level (smaller numbers, fewer steps, more support such as a picture or a filled part) down to the strand's lowest level; pressing Harder again keeps stepping up to the strand's top level (bigger numbers, regrouping, more steps, less support). Each press moves exactly one level, same model and problem type, and the current level is shown (e.g. "Level 3 of 7"). Same keeps the level. Printed practice matches the level shown. Levels come from the strand's grade-to-grade progression (it may go below or above the lesson's grade, labelled). Applies to job 5 (check every problem), 5b and 5c; No floor or ceiling exception (Tim: "even if it's at the bottom or the top you can still look at enrich lessons or think of prerequisite skills"): below the strand's lowest level, Easier steps into PREREQUISITE skills (the skill this one builds on, e.g. counting on before adding, skip counting before multiplying, unit fractions before non-unit, using the pathway's "Builds on" chain); above the top level, Harder steps into ENRICHMENT (the lesson's Extra/enrich problems, the next grade's skill, multi-step, reasoning "explain / is it always true", open problems; for G5 and other top-of-strand problems, Grade 6 CCSS standards, e.g. 6.NS (divide fractions by fractions, multi-digit decimals), 6.RP (ratios, rates, percent), 6.EE (expressions, exponents, one-step equations), 6.G (area of triangles, volume with fractional edges), 6.SP; tag each with its 6.x code). Label these levels "Prerequisite: <skill>" and "Enrichment: <skill>". Audit: every covered problem has at least 2 levels below and 2 above, with no exception, and no level jump skips or repeats.

## Intervention pathway answers (Tim, 5 Dec, night)
1. The 94 lessons with no paperclip (not in the weekly pacing): an agent finds matching White Rose, Twinkl and IXL links for each, marked "picked by agent, check" for Tim.
2. Numbering stays the same as the grade level (1 Before the unit, 2 First day, 3 Last day · STOP).
3. White Rose sign in stays in the paperclip; White Rose digital tools go only to TOOLS.csv.
4. Parts on the static strand pages opens the home app's full Parts dialog for that lesson (same everywhere), not the links-only pop-up.

## Homework and warm-up papers: fraction answers, buttons (Tim, 5 Dec, night)
On G3 homework "Understand the whole" (Core): item 9 "What fraction makes 1 whole? 5/8 + [ ] = 1" shows a single dotted box in the sum plus a separate big fraction answer box on the right. Tim: "this fraction bar is in the wrong place and there should not be the single answer box." Fix: the missing part is a fraction answer box IN the number sentence (numerator box, bar, denominator box, lined up with 5/8), and no separate answer box. Audit every paper (homework, warm-up, sheets, extra, exit) for an inline box plus a separate answer box for the same answer, and for fraction answers drawn as a single box.
Also: "buttons are out of place" (the feedback speech bubbles sit on the box borders, over the text of item 8, and in empty grid cells) and "we need the regeneration and practice page buttons included for the PDF, as well as step by step". Every problem on papers and their PDF view gets its own buttons inside its problem box: Steps, Regenerate (Easier / Same / Harder) and Practice, plus Feedback, all in a tidy row in the box corner, never on a border or over words.

## Warm-ups: per problem AND whole set (Tim, 5 Dec, night)
Both. Each warm-up problem keeps its own Steps and Regenerate (Easier / Same / Harder) for teaching one problem. Plus a whole-set Easier / Same / Harder bar at the top of the warm-up that makes a new fluency set at one level (each problem moves one level on its own ladder). Tim: "if it's the whole set then it should change on the actual PDF so that it can also print": the whole-set change redraws the warm-up page itself (the paper / PDF view), with a fresh answer key, so Print prints exactly the set on screen, labelled with its level. Per-problem regenerations also show on the printed page.
Also (same page): it runs onto two pages and has large blank areas. Every homework and warm-up paper fits on one page with rows packed (no large blank cells beside short items); items unchanged.

## Guide: No writing access under More help, "Always show" switches (Tim, 5 Dec, night)
No writing access moves under More help by default. Its switch now reads "Always show": on = it shows with every problem (saved as the default on this device, also in Settings); off = it waits under More help. Next: every section in the Guide (Best tools, Steps, Concrete/visual, No writing access, This part, ELL, Tier 2-3 ...) gets the same small "Always show" switch in its own heading, replacing the hidden pin menu (the sliders icon at the top of SAY). Tim also floated a second tab after "Guide" for these sections; default is the switches in the headings under More help.

## Warm-ups: answer after each problem (Tim, 5 Dec, night)
In the fluency warm-up (slides and PDF view), Show answer reveals the answer for the problem on screen, right after that problem, not all the answers together at the end.

## Fraction answers on slides and pictures (Tim, 5 Dec, night)
A fraction answer box is vertical: numerator box over a bar over denominator box (seen wrong on G3 homework slide "What fraction is shaded?", two boxes side by side). The Picture pop-up of "5/8 + [ ] = 1" must also show the missing part as a fraction with a top box and a bottom box, not one tall dashed box.

## Pen and Magic color (Tim, 5 Dec, night)
Magic color colors any part of a picture, a number, a box (answer boxes included), or a whole word (touching a word highlights the whole word). It has a transparency slider. Its direction line reads "Tap part of a picture, a number, a box or a word to color it in", with the transparency slider under it. Pen colors include all the Magic color colors. In the pen bar, the text "Two fingers move the page · size: medium (Settings)" is replaced by two small sliders: size and transparency. The color boxes get smaller so the extra colors fit.

## One corner button per problem (Tim, 5 Dec, night)
Each problem (slides, sheets, papers, warm-ups, Checks, PDF view) has ONE small square button in its corner. Touching it opens a small row/grid of small square icon buttons: Steps, Easier, Regenerate (Same), Harder, Practice, Feedback (only the ones that problem has). Each is a small square icon with a short label or tooltip. Tapping outside closes it. Replaces the column of separate buttons beside the problem. Shared component used everywhere.

## Bottom bar (Tim, 5 Dec, night)
Magic color on the bottom bar by default. Take the Tools button off the bottom bar. Show answer must work (it is usually greyed out / not working): enabled on every problem that has an answer, reveals that problem's answer.

## Slide fit part 3 answers (Tim, 5 Dec, night)
1. Words never shrink below 0.75x to make a picture bigger; pictures beside 2+ lines of words may stay under 85%.
2. Learn slides: change the renderer so the picture is its own block (follows the picture rule), then re-render every lesson. Queued as job 1d-2.
3. Papers: square/tall pictures go beside the words only when the paper still fits on one page (one page wins).

## Steps follow the lesson's strategy (Tim, 5 Dec, night)
On "4 + 4 + 4" Steps drew 8 + 4 as +2 to 10 then +2. Tim: "normally you would just add another 4." Steps use the strategy the lesson teaches: bridging through 10 only in bridging / make-10 lessons; otherwise one hop of the number added. Repeated addition, equal groups and skip counting: one hop per group of the group size, on one number line with a running total (no Part 1 / Part 2 with "carry down").

## Steps for equal / unequal parts (Tim, 5 Dec, night)
On "Are the parts the same size?" the picture sat in the corner with a "?" box in the middle. The picture goes in the centre, big. Each step shows what it says: "One is thin" highlights the thin part; next step "One is wide" highlights the wide part; next step shows they are not equal (side by side or overlaid, with a big ≠ sign), then the answer. Equal parts: matching overlay, a big =, "Yes".
Also: Pen, Eraser and Magic color work inside every pop-up (Steps view, Picture zoom, Regenerate / Practice view); today Magic color does not work on Steps.

## Steps redesign: the problem front and centre, worked on one step at a time (Tim, 5 Dec, night)
Seen on We Do 4 "Draw the lines across to make 4 rows. Count the squares." The problem's rectangle sat tiny in the corner and the middle showed 8 dots that have nothing to do with the problem. Tim:
- Layout: the actual problem (its own picture) is LARGE in the CENTRE. The step descriptions sit on the SIDE (a column beside the picture, words wrap as needed); the coloured step bar runs only beside the descriptions, not across the whole view.
- The steps are done ON the problem's picture, one by one: "Draw all the rows" then each row line appears one at a time (or a colour runs over each line); then "Draw the columns" and each column line appears; then count the squares (number them one by one, running total), then the answer.
- Same approach for every kind of math, including written methods: column addition and subtraction with regrouping (exchange shown: 10 ones become 1 ten, carried digit drawn and coloured, crossed-out and renamed digits for subtraction), multiplication (partial products, area model parts filled one at a time, carried digits), division (sharing, groups, remainder), fractions (parts shaded one at a time).
- Each step uses a clear colour (one colour per idea: e.g. ones, tens, the carried digit, the new part), one change per step, with a pedagogical sequence so every step is crystal clear.
- No unrelated stand-in drawings (dots, generic counters) when the problem has its own picture or written method.

## Lesson sequence timeline (Tim, 5 Dec, night): mockup B, centred
Chosen: handoff/sequence-dots/mock-B.png, a thin timeline at the very bottom under the tools, CENTRED (the strip is centred in the bar and the current lesson sits at the centre; ‹ › sit right beside the strip). Units side by side in pills, lessons as dots (filled = done, ring = today), assessments as diamonds (purple strand, green pre, red post · STOP), new colour at the next unit or next grade rung. Hover a dot: name, lesson n of N, unit, standard; click goes there. It runs through the whole pathway: grade level (units, all grades) and intervention (through the rungs, grade to grade), with the assessments the teacher needs to give.

## Placeholder Steps (Tim, 5 Dec, night)
Many Steps runs are placeholders (generic dots, a "?" box or a number badge instead of the problem's picture; text-only steps), e.g. warm-up "How many tally marks?" draws 7 gold dots. Identify every placeholder run in all lessons and replace it with a real run on the problem's own picture (tally: show the marks big, ring the gate of 5, highlight each single mark counting on, write the answer).

## Tally marks Steps (Tim, 5 Dec)

The Steps run for "Count the tally marks" must show the problem's own tally marks large in the centre, with a large number beside them that changes as each mark is made or counted (gate of 5 → 5, next mark → 6, next → 7), so the tally visibly equals the number. Then the answer goes in the box. No dots or stand-in pictures. The same pattern (real objects in the centre, plus a big running number) applies to every counting-type Steps run.

## Steps visuals match the problem (Tim, 5 Dec)

Every Steps run uses the problem's own picture: the same objects, count, arrangement and kind of picture. The audit flags any mismatch in type, count or layout and fixes it.

## Steps for "same amount" fractions (Tim, 5 Dec)

When a problem asks whether two shaded parts are the same amount, Steps shows the problem's own pictures large in the centre. One set of identical unit pieces is placed, one per Next, into each shaded area. The pieces fit both exactly, with no remainder. That proves both shaded parts are fourths (or whatever the fraction is), and the run ends with a big = and the answer circled. If the parts are not equal, the pieces leave a gap or overflow, and the run ends with a big ≠. No unrelated bars.

## Steps pedagogy: main idea and small steps (Tim, 5 Dec)

- **Main idea:** the Steps and visuals drive at the problem's main question, the idea the lesson teaches. The first step says what we are finding or deciding. The last step answers in the problem's own words and ties back to the idea.
- **Atomized:** one small thinking move per step, with no skipped reasoning. For example, a fraction run goes: name the whole, check the parts are equal, count the parts, count the shaded parts, write the fraction. There is no jump from the picture straight to the answer, and no padding.
- Each model's step sequence is written in MODELS.md, and the audit checks every run against it.

## Pedagogy source for the whole site (Tim, 6 Dec)

handoff/pedagogy/Atomisation_Lesson_Planner_V20.md holds the pedagogy every explanation, demonstration (visual and words) and support on the site follows. Follow its PEDAGOGY, not its lesson make-up: skip its T1-T6/S1-S5 page set, time budget, colour system and HTML. Key rules:
- ELL/SPED students 1 to 3 years behind are the baseline.
- Atomisation: one atom per step (Boulton; Barton).
- Rosenshine, cognitive load (no split attention), dual coding (a visual with every worked example), CRA, faded worked examples, self-explanation.
- Instructions have one action verb per line and at most 8 words.
- Vocabulary is shown visually first.
- Sentence frames don't give away the answer.
- No idioms.
- Work from the K-5 misconceptions list.
- The word problem routine is Read, Circle, Draw, Write, Solve.
The strategy audit checks both the Steps wording and the Steps demonstrations against it.

## Assessment pages: centre the problem when there is room (Tim, 6 Dec)

The standard chip stays on the prompt line. The picture stays full size and is centred in the space under the prompt, with the spare space split evenly above and below. Only when there is not enough room does the picture pack tight under the prompt. The "Grade · standard · Awsaj Academy" line must not run through the score bar.

## Teaching audit answers (Tim, 6 Dec)

Source: handoff/sped-strategy/AUDIT.md on branch sped-strategy-audit.
- **Addition:** count on from the LARGER number (7 + 9: start at 9, jump +7). Make-10 bridges from the larger number.
- **"Choose a method" lessons:** keep them for everyone.
- **Written subtraction:** follow each lesson; there is no single site-wide method.
- **Word problems:** use Read, Circle, Draw, Write, Solve site-wide, K to G5, with plain schema names (Put together, Take away, Compare, Equal groups, Times as many). Remove the key-word tricks.
- **House words:** "jump" on number lines everywhere; "groups of" replaces "lots of".
- **Long division:** keep the DMSB letters, with the full word and an icon under each letter. The family mnemonic "Daddy, Mother, Sister, Brother" may also be used.
- **Steps:** end with one Why prompt the student can answer by pointing. The "Not this" common mistake stays in the teacher's Guide card only.
- **8-word limit:** an equation counts as one word.
- **Multiplication and division facts 0-12:** skip counting, in general.
- **Daily fact routine:** Tim wants 2-3 mockups first.
- **Rewrite of the 383 flagged lessons:** Tim wants several before/after examples before we start.

## More answers (Tim, 6 Dec)

- **Harder ladder order above the grade:** bigger numbers or more steps in the same model, then reasoning (explain, missing number, true/false), then Grade 6 CCSS. Problems from the next lessons are used only when they are truly harder.
- **Whole-set warm-up bar:**
  - put a small "same" tag on boxes that did not change, and build engines so more boxes can change (5b/5c);
  - the bar also goes on the warm-up paper/PDF. Tim picks one of 3 mockups first.
- **Practice pages:** redraw number lines to print full size, with fewer per page if needed.
- **PDF corner button:** sits outside the page, labelled "Q n", when it would cover the problem.
- **The 18 two-page papers:** move the last items to an optional "Page 2: extra" so the main paper is one page.
- **The 23,153 paper questions with no ladder:** add engine types in 5b/5c, biggest groups first.
- **Assessments:**
  - g4-mult-div-a keeps its page count (pack or shrink slightly);
  - key pictures up to 7 mm smaller are OK.

## Number-line Steps show the number system around the jump (Tim, 6 Dec)

A number line in Steps covers a meaningful range, not just the start and end. Use 0 to 10 for K and within-10 problems (every tick labelled), 0 to 20 within 20, and otherwise the surrounding decade, hundred or thousand. The jumps then show inside that range, at true scale. If the problem's own number line has a range, use it.

## Daily fact routine (Tim, 6 Dec)

Tim picked design A1 ("my facts" strip). It is run whole class for now:
- An optional 1-2 minute timer, using A1's timer visual.
- No personal data.
- The teacher marks each fact for the class. A fact counts as known when at least a set share of the class gets it right: 90% by default, changeable in Settings.
- A class facts chart and a class progress bar replace the personal ones.

## Teaching rewrite approved for word problems (Tim, 6 Dec)

Tim approved the rewrite look (mockup rewrite-2) for word problems. The rewrite starts with G1-G3 word problems (G2 first), in batches, on branch rewrite-wordprob. Steps code is changed separately by the Steps job.

## House style for step wording (Tim, 6 Dec)

Tim likes this example (fractions mockup):

- We find: 1/3 + 1/6
  1. Look at the denominators: 3 and 6.
  2. Split each third into 2 sixths.
  3. Write 1/3 = 2/6.
  4. Add the sixths: 2/6 + 1/6 = 3/6.
  5. [Why?] Point to the 2 sixths in 1 third.

Every Steps run and every rewrite uses this style: a goal line, one short action per numbered step, stacked fractions, and a Why pill on the last step.

## Warm-up and problem buttons, final design (Tim, 6 Dec)

- **Fact routine:** A1-class is approved: whole class, an optional 1/2 minute timer, the teacher marks each fact, a 90% threshold, and a class chart.
- **Whole-set controls:** instead of the C1-C3 bars, use one tiny icon button (a gear) right after the timer and its 1 min / 2 min choice, on the right of the warm-up header. It opens Easier, Regenerate (Same), Harder, Print, back to Lesson, and so on. "Same" tags still mark boxes that did not change.
- **Magnify:** tap a problem (not its icons) to open it big and centred, with arrows for next/previous and Esc or × to go back. This only works in the pointer mode, not while Pen or Magic color is on.
- **On EVERY problem everywhere** (slides, sheets, papers, PDF and the magnified view): exactly 3 tiny icons in the top-right corner, the size of today's small feedback box:
  1. ⚙ Settings: Easier, Regenerate, Harder, Practice, Answer and the other options;
  2. Steps;
  3. Feedback.
  This replaces the single "Options" corner button from papers-fix.
- **PDF / paper view (Tim, 6 Dec):** the same design applies there. The warm-up header gets the tiny gear after the timer for the whole set; every problem gets the same 3 tiny icons (gear, Steps, Feedback); tap a problem to magnify it. When the icons would cover the problem, they sit just outside the page beside it, labelled "Q n". None of it prints.
- **Single-problem gear menu (Tim, 6 Dec):** no Print button. It has Practice, which builds a whole practice set from that problem type at the difficulty level currently shown. The set opens in a NEW TAB as a printable page with its answer key, which the teacher can print or save as PDF. Print belongs only to the whole-set warm-up gear.
- **Print choices (Tim, 6 Dec):** printing the whole warm-up set from its gear opens a print page in a new tab that offers two choices:
  1. "Only these problems": just the set's own problems, at the level shown;
  2. "Fill the page": the set's problems first, then similar problems of the same types and levels until the page is full.
  Both print with a matching answer key.

## Steps for "fraction of an amount" (Tim, 6 Dec; do later)

For problems like "1/4 of 16", the answer and Steps show a picture, not just the number. Use either of these:
- a double bar: the top bar is 16, the bar under it is cut into 4 equal parts, each part says 4, and the asked-for part is highlighted;
- a circle: 16 in the middle, cut into 4 equal parts, each part says 4, and one part is highlighted.

Then write the answer, 4. This goes to the Steps job's fractions models (MODELS.md) when work resumes.

## Pen colours (Tim, 6 Dec; small job, queued)

The Pen uses the Magic color palette's colours plus black, in place of its current set. The swatches stay small.

## Pictures fill the problem box (Tim, 6 Dec)

In every problem box (slides, warm-ups, Checks and the big view), the picture takes up most of the box, large and centred. The question wording goes at the very top, or on the left when the box is wide. Choice cards and answer boxes grow with the picture. No big empty areas. On the PDF, the picture is as large as fits on one page.

## Player layout (6 Dec)
- Left pen rail C (48 px): Pen and Magic pen each open their own flyout (colours, size, eraser, clear). Clear and erase act at once with no pop-up; Undo and Redo on the rail; Focus on the rail (it toggles); zoom + and -; two-finger pan and pinch in pen mode. No page navigation on the rail.
- No bottom menu: its remaining buttons are an icon row at the foot of the right panel (mockup A). Thin timeline strip kept.
- Text size: an "Aa" slider (100-160%) on the right panel, one setting for all lessons.
- PDF progress: the top lesson nav circles. Focus = current ring, earlier = done, ink = done for that one and all before it, tapping a circle focuses its problem.
- Printed student pages: page number = big white number in a blue circle, bottom right, number only, no "of N" (style B).

## Rule: check every fix across the curriculum (Tim, 6 Dec)
Whenever a bug or problem is found, fix the root cause. Then SPOT-CHECK the same issue across the curriculum in all its forms before calling it done:
- every grade, PK4 to G5, and intervention;
- every form: lesson slides, the sheet/PDF view, papers (warm-up, practice, homework, exit), assessments and keys, the big view, the Guide, and Steps.
Spot-check a sample from each grade and each form (not only the example Tim showed). Report what was checked and the counts before and after. Keep any scan tool in lessons/_kit/handoff/team/tests/ so it can be re-run.
- Word-problem vocabulary lines such as 'Less means take away.', 'Difference: take away.' and '135 fewer: subtract.' are GOOD vocabulary instruction. Keep them (Tim, 6 Dec). 'No key-word tricks' does not mean removing these.

## Concrete and visual in every K-3 problem; materials list (Tim, 7 Dec)
- K to G3: the concrete step (manipulatives) and the visual step (picture, bar model, number line) are part of the normal progression of every problem (concrete, pictorial, abstract), not an optional support. Mockups first. PLAN.md L6.
- Every lesson has a materials list (what the teacher must prepare, with amounts), opening near the front of the lesson: the Today screen, a pop-up at the start of the lesson, or similar. Mockups first. PLAN.md M9.
- Keep the teacher wording mostly as is; add the concrete and visual steps in front of it. The default flow is concrete, then visual, then abstract/written; teachers can skip straight to the abstract step if they want (Tim, 7 Dec).
- If a problem cannot be done with concrete materials (for example numbers too large, likely in G2 and G3), the flow is visual, then abstract. Before building, audit the K-3 curriculum and give Tim detailed guidance and an opinion per grade; discuss at length first (Tim, 7 Dec). PLAN.md L6.
- Materials are simple math objects found in most elementary schools (counters, linking cubes, base 10, ten frames, bead strings, number lines, fraction pieces, clocks, coins) plus printouts and cards that are reused across a whole unit or strand, not one-off items per lesson. Besides the lesson materials list (M9), make a materials list per unit and per strand so teachers prepare once (Tim, 7 Dec).
- The problems stay the same; only the teaching approach changes to suit the students. Skipping the concrete step must be easy, one tap, and remembered for the class (especially G2 and G3) (Tim, 7 Dec).
- The skip is a Concrete on/off switch (remembered per class). When it is off, the concrete step is not in the flow but appears as an extra support button on each problem, so the teacher can still show it for one problem or one group (Tim, 7 Dec).
- The site already has a concrete/visual support button. The S0 audit checks what it gives (picture, manipulative, which visual tool it opens) and recommends keep, merge into the new flow, or split into separate Concrete and Visual supports, before anything changes (Tim, 7 Dec).
- Missing-number problems (a + ? = c and the like): solve with the inverse operation and column subtraction, then check by adding back; only when the difference is 8 or less, count on with hops (Tim, 8 Dec). PLAN.md M12.
- Rounding (Tim, 8 Dec): every rounding problem shows the rule (circle the rounding digit, underline the decider, students decide Rest or Up first, 4 or less rests, 5 or more goes up, digits to the right become 0) AND the number line as a second way to check. Mockups A/B/C in handoff/mockups/rounding/; Tim to pick. PLAN.md M14.
- Rounding look LOCKED IN (Tim, 8 Dec): mockup D (handoff/mockups/rounding/D3.png, D4.png).

## Concrete, materials and wording decisions (Tim, 8 Dec, after the Duet reports)
1. Concrete is teacher-led on Learn, I Do and the first We Do; on the exit ticket it is an option (students build or show, then record on paper).
2. The Concrete switch is remembered per class and per unit, with a default per unit.
3. New concrete and visual steps are built from the existing Concrete/visual card text (trimmed); the card is retired. When Concrete is off, the steps go back to the support pill.
4. Tier 2-3 changes the task or works on the prerequisite needed to access it; it never repeats the concrete steps.
5. Teacher wording: light touch in every grade PK4-G5; one merged script only for the K-3 Steps.
6. House word: exchange (not swap, regroup or trade).
7. Students need both quarter and fourth (which leads is open).
8. Teachers have no manipulatives: a printable concrete library by grade, unit, lesson and intervention pathway; packs per lesson and per unit/rung, or one item alone; printouts in straight rows and columns for a paper cutter.
9. Classes have 10 students: amounts per student, 10 sets plus 1 teacher demo set.
10. Materials buttons for lesson, unit and pathway rung (also on the Today lesson card); a Materials page on by default in the print pack for instructional assistants; replaces the old "Support" line; no pop-up at lesson start.
- Every lesson (grade level and intervention pathway, PK4-G5) opens with a slide that reviews what came before, states today's essential question and previews what comes next, at the students' level (Tim, 8 Dec). PLAN.md M15.
- Opening slide frames (Tim, 8 Dec): "Last lesson we learned ...", "This lesson we will explore ...", "This will help us understand ...".
- Money and decimal addition and subtraction: explain with the column method, points lined up, from the right, exchange shown; never show the answer early (Tim, 8 Dec). PLAN.md M16.
- No pop-up tooltips anywhere; a small help (?) button per button/tool explains how to use it (Tim, 8 Dec). PLAN.md S7.
- When no existing tool helps students see a problem's logic and the answer's logic, build a new tool for it (mockup first, the most-used ones first) (Tim, 8 Dec). PLAN.md M18.
- Tools: "Load problem" button plus a tiny Auto-load switch beside it (green on, pink off). On: every tool loads the current problem automatically; off: only the button loads it. On by default (Tim, 8 Dec). PLAN.md S8.
- Every visual tool has two modes: Demonstrate (this problem step by step to the answer and why) and Explore (free use). Same switch on every tool (Tim, 8 Dec). PLAN.md M18.
- Step by step look LOCKED IN (Tim, 8 Dec): mockup A (handoff/mockups/steps-format/A.png) for all Steps and tool demonstrations, plus small A- / A+ buttons for the step text and auto-scroll to the current step. PLAN.md M11.
- 8 Dec: Steps problem line: no underline on given numbers (plain bold blue), current-step number gets a soft padded yellow background, more spacing (PLAN M11).
- 9 Dec: Page number stays the big blue circle, moved to the top right beside the date (date shifts left); no problem resized or moved. Every problem gets a big blue circle number (PLAN S10, S11).
- 10 Dec: Fraction word: "fourth" leads (the CCSS word); students still learn "quarter" as the same thing, e.g. "fourth (quarter)" on first use in each G2-G5 fractions lesson (D0 step 2).
- 10 Dec: Steps must never show an answer that is not on the problem card. Guide steps written for two problems are used only when they fit the card (D0 step 1 redo, with a check in the probsteps assessment).
- 10 Dec: Retire the yellow Teacher notes box (N key). All teacher notes live in the Guide panel, never one big block of text: the SAY, ASK, LOOK FOR cards per step (keep these, no new DO or WATCH FOR cards), and Watch for, ELL, Tier 2-3 under the support tabs.
- 10 Dec (working rule): Before starting ANY job or part of a job, ask Tim questions about it (one at a time, each with a suggestion) and show mockups of anything new: before/after, or 2-3 options to pick from. Build only after Tim picks; merge only after Tim says yes.
- 10 Dec: Extra pages: long answer choices shrink to fit the card (not below 55%). Later job: wrap long choices instead of shrinking (mockups first).
- 10 Dec: A random check of 12 live problems found the Steps fully right on only 3. Tim: keep the Steps button and the Guide panel step dots on the site, and fix them (PLAN S17). (A hide switch was built on branch hide-steps and not merged.)
- 10 Dec: Two different things: the Guide panel step dots walk the problem in teacher wording; the problem button DEMONSTRATES the problem step by step using visuals (a picture such as a number line, place-value chart, fraction bars or column layout, plus the written steps with a Why tag). Both use the same list of steps (the dots' SAY is mostly the same sentence as the button's step; the link button keeps them on the same step), so a fix to the steps fixes both. The button gets a new name ("Demonstration" may be too long; bring name options with mockups).
- 10 Dec (Steps fraction and decimal display, PLAN S17 fix 1): fractions stacked like the slide in the demonstration AND in the Guide panel SAY/ASK/LOOK FOR; mixed numbers as a whole number beside a stacked fraction; when an answer can be improper or mixed, the last step shows both (15/4 = 3 3/4); decimals and money shown whole like the slide (2.48, QR 0.25); SAY lines read decimals in place-value words (4.62 = "4 and 62 hundredths"); the quarter/fourth words are not changed in this job.
- 10 Dec (S10 page number): re-print only 6 sample pages first (sheet, extra page, warm-up, assessment, unit assessment, strand assessment) for before/after pictures; the rest only after Tim says yes.
- 10 Dec (S9 top bar on the PDF): problems that are on the PDF stay on the PDF; a top-bar item with no PDF page (for example the Learn slide) switches to that slide. The PDF view gets a clear "Back to slides" button (in words) that returns to the slide for the same problem.
- 10 Dec (S15 margins): cards.pdf: shrink only the long word until it fits (like the extra pages). sheet.pdf: shrink long choices, re-print those pages, run land_papers --parts-only, then check by script that every lesson problem link still lands on its problem.
- 10 Dec (S9 change): no "Back to slides" button (the Slides/PDF switch already does it). The existing Slides switch opens the slide of the problem in focus on the PDF.
- 10 Dec (S10): assessments keep the small gray "Page n of N" text, moved to the top right (no circle). Roll out to all papers after the 6 samples passed.
- 10 Dec (S15): G3 perimeter choice "the distance all the way around" becomes "the distance around". Sheets where a re-print would move a problem keep their published copy (left for S14). The 3 pages not caused by choices (g4-common-multiples p4, g5-numbers-to-1000000 p5, g5-read-and-write-numbers-to-10000000 p1) are fixed in S15. Fix the "10:11 p.m" card typo.
- 10 Dec ("Build this skill" ladders, PLAN L8): per-lesson intervention list in the paperclip, existing lessons in ascending grade; release a strand only after its chains are hand-checked; 1 lesson per grade, 2-3 where needed; map every lesson missing from prereq.json; build a K "equal parts" lesson before fractions ladders go live; pilot Counting and Place Value. Strand assessments stay as they are.
- 10 Dec (S4): every area-model problem, papers and screens: area model left, column addition of the parts right, then the equation line. Approved from mockup.
- 10 Dec (S5): Warm-up option B: answer in the top strip; pictures beside words on question slides.
- 10 Dec (S2, open): Tim wants a small Feedback button on every question (slides and PDFs); asked for one more mockup: a small feedback bubble plus a "+" for more options in the bottom right corner of each problem.
- 10 Dec (intervention levels): lesson intervention (paperclip ladder), unit intervention (3-6 prerequisite lessons per unit) for 1-2 grades behind, intervention pathway (faster strand walk) for 3+ grades behind; tier cut stays at 3 grades. Unit pre-test starts at PK on the unit's own chains with a stop rule; unit post-test covers only the unit and matches the pre-test New items. Details in PLAN L8.
- 10 Dec (S2): every problem gets a small pair in its bottom-right corner: a speech-bubble Feedback button and a "+" for the other options (Steps, Answer, Easier, Same, Harder, Practice); bubble alone where there are no other options and on Learn/title slides; size S (22 px drawn), thin outline. PDF: inside the corner when clear of content, else beside the page with the problem number. The old top-right Options button goes.
- 10 Dec (S13 Magic colour pen): fills only the tapped part (fraction circles, area grids, base ten flats); fills closed pen shapes, see-through (at least 50%); counters on a plate: only the open space tapped fills; gaps up to about 1 cm in a drawn line count as closed; ten rods still fill whole. Slides and PDFs (whiteboard later with M21).
- 11 Dec (Tim): S15, S13 and S10 approved to go live (each after the full test list passes on the merge). S15's 3 pages (g4-common-multiples p4, g5-numbers-to-1000000 p5, g5-read-and-write-numbers-to-10000000 p1) are OK.
- 11 Dec (Tim): the stray dot above decimals on PDFs is fixed now (one bigger decimal point on the line). The 2 G2 sheets S15 skipped (g2-turns-and-angles, g2-read-and-write-numbers-to-1000...) are fixed now, not in S14, with every problem kept.
- 11 Dec (Tim): a long number sentence that wraps onto 2 lines gets clear space between the lines (line-height about 2.1, as on g5-numbers-to-1000000 p5), wherever the problem has room. Not a site-wide redo: apply it only when we change or re-print problems (S18 standing rule).

## Short lesson: groups, My setup, homework box, one labeled packet, folded pages (Tim, 13 Dec)
Plan: /mnt/project-files/short-homework/PLAN.md (mockups 1-5). Built in lessons/player/short.js and shortprint.js.
- Groups switch: 2 groups (2 parts x 20 min) or 3 groups (3 tables x 15 min, rotate Review with the instructional
  assistant / Teach with the teacher / Practice on their own). The Stations timer follows when it is not running.
- 3 groups: Teach = the same 9 slides, Learn + I Do 5, We Do 5, You Do 1 3, Exit 2. Review A 5 + 10; B 5 + 5 + 5;
  C 4 + 7 + 4. Practice = the practice sheet (warm-up paper front, fluency page back; Get it, Answer, Check).
- D Teach + Practice: 2 groups as before; 3 groups = the Review / Teach / Practice rotation.
- My setup: tick grid (rows = lesson parts with a picture each, columns Review / Teach / Practice / Home, one tick per
  row, no tick = skip today); teaching parts never Home; minutes per group, over turns red; named, saved (awsajShort).
- Homework and practice box: the problems not reached by label (You Do 2, 3), the homework paper, "the rest the
  teacher says out loud", it comes back for the next day's Review; Practice this = the I can line. Only what was taught
  goes home: a cut teaching part moves to tomorrow's review. After class "What did we reach?" ticks change only
  tomorrow's Review (saved per lesson on the device), never today's print.
- Papers: Core / Support switch (default Core, saved).
- Print: ONE student packet = the long lesson's sheet pages, labeled at print time only (Review orange loop arrow,
  Teach blue board, Practice purple pencil, Homework green house, Not today gray dashed), then yesterday's practice,
  the practice sheet, the homework paper, the Extra practice sheet (when on) and the Extra Practice pages (when on).
  Adult set: teaching slides, folded pages (Review and Teach, several problems per page, page strip), the Practice
  table card, the homework note, keys. Double-sided: each paper starts on a new sheet. Show all prints unlabeled.
