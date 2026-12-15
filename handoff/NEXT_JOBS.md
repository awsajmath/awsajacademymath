**REPLACED (7 Dec): the job order is now handoff/PLAN.md. Kept for history only.**

# Next jobs (written 5 Dec, for later this week)

Run one session at a time, in this order. Start each as a NEW session with **awsajmath/awsajacademymath** as its source (old sessions cannot attach it). Paste the "Prompt" block as the first message.

**Using another Claude account:** that account must have GitHub access to the awsajmath organization (connect GitHub in that account, and the Claude GitHub App must be allowed on awsajmath/awsajacademymath). Sessions on another account cannot message this account's sessions, so every job reports by pushing its branch and writing `handoff/<job>/STATUS.md` (head, test counts, screenshot paths, questions for Tim). The coordinator reads those files. Session ids below are from the 5 Dec account and are for reference only.

Every job uses the same rules and tests:

**Rules (all jobs):** work on your own branch from origin/main; never push to main (the coordinator merges). Never commit lessons/index.json. Never touch lessons/tests/strand-measurement. Use "assessment" and "instructional assistant". No em dashes. After any render run `python3 lessons/_kit/land_papers.py --parts-only`.

**Tests (all jobs, before reporting ready):** merge origin/main, serve the repo root with `python3 -m http.server <port>`, then with `NODE_PATH=$(npm root -g)`:
`node lessons/_kit/handoff/team/tests/<name>_test.js <port>` for menus, lessonlist, paper_player, papers_land, home, guide_tabs, probsteps (all 0 failed);
`python3 lessons/guide3/check_guide3.py` (0 failures); `python3 lessons/_kit/handoff/team/tests/escape_scan_test.py` (0 failed); `python3 lessons/_kit/publish.py --check` (OK). Then `git checkout -- lessons/_kit/handoff/team/qa`.
Main passed all of these on 5 Dec (menus 110, lessonlist 3057, paper_player 134, papers_land 3939, home 144, guide_tabs 660, probsteps 172). cards_test has 32 old PK fails that are also on main.

Each job writes `handoff/<job>/STATUS.md` and saves screenshots there.

---

## 0. Coordinator (run first, or alongside any job)
Prompt:
> You are the coordinator for the Awsaj Academy K-5 math site (repo awsajmath/awsajacademymath, main is the source of truth; site https://awsajmath.github.io/awsajacademymath/). Read handoff/COORD_PROGRESS.md, handoff/SPED_ELL_DECISIONS.md and handoff/NEXT_JOBS.md. Then: (1) read each job's handoff/<job>/STATUS.md; merge `grids` and `picture-fixes` (G2) only after the full test list in NEXT_JOBS.md passes on the merge (picture-fixes ran only check_guide3 and menus); (2) merge warmups-all when it passes the tests, then warmups-fitloop-2. Ask Tim one question at a time with a recommendation, show screenshots, keep replies short.

## 1. Stations view (mockup A): branch `stations`
DONE 5 Dec: station timer in the lesson player merged (branch station-timer-player, shared lessons/player/stationtimer.js, station_timer_test 87/0). Tim questions in handoff/station-timer-player/STATUS.md.
MERGED to main 5 Dec (Tim approved; all merge-rule tests pass, home 167/0). Was branch `stations` (f54768e30), screenshots handoff/stations/8-stations.png and 8-stations-time-up.png, STATUS in handoff/stations/STATUS.md. Passed: home 167/0, check_guide3 0, escape_scan 0, publish --check OK. LEFT: Tim looks at the screenshots; then run menus, lessonlist, paper_player, papers_land, guide_tabs, probsteps on the branch and merge. Use the prompt below only for changes Tim asks for. ALSO TO DO (Tim, 5 Dec): put the same station timer in the lesson player (slides, sheets, papers), since teachers teach from there during the rotation; small, never covering content, keeps running across slide/page/view changes and when the full-screen link opens a new tab (carry the timer state in the URL). See SPED_ELL_DECISIONS.md "Stations timing".
Prompt:
> Build the Stations view for every lesson, from mockup A (handoff/mockups/stations/A.png, build.js there injects it into the home page). Follow handoff/SPED_ELL_DECISIONS.md sections "Station rotation", "Stations timing" exactly: three cards side by side (Lesson with the teacher; Small group instruction with the instructional assistant = the previous lesson on Standard pacing, its guide SAY lines; Independent practice) with the rotation table under them. Groups 2 or 3; minutes buttons 15 / 18 / 20, 15 default (3 x 15 = 45). A working round timer: Start counts down from the chosen minutes, shows clearly when time is up, then moves the rotation table to the next round. Independent station: the same 3 steps every day (get it, answer, check), replacing the 7-picture checklist; default work is the warm-up on the front and a full page of fluency on the back, sized to fill the station; the teacher can switch to the lesson sheet, the homework or IXL. Reach it from each lesson (a Stations button on the lesson row and in the player). Push a first screenshot to handoff/stations/ early so Tim can check the look. Use branch `stations`. [Then the shared Rules and Tests from handoff/NEXT_JOBS.md; report in STATUS.md.]

## 1b. Slide fit, big pictures, steps on the picture, PK-2 concrete on: branch `slide-fit-steps` (Tim, 5 Dec, high value: run right after job 1)
PART DONE 5 Dec (slide-fit-steps merged): audit (AUDIT.md, hits.csv: 48,002 hits), coordinates Steps on the plane, warm-up/check/exit fit 18,872 to 0. NEXT: (b) lesson slide pictures beside words via fillSide (13,890), (c) Steps on the card picture (5,649, half PK4/K), PK4-G2 Concrete/visual on by default. See handoff/slide-fit-steps/STATUS.md.
Mostly rules Tim already decided on 4 Dec that were not applied everywhere (fit at 1366x768, "Small grids, graphs and charts on cards", "Step by step" always visual). See SPED_ELL_DECISIONS.md "Slides fit, pictures big, steps use the picture". Audit first, then fix by type.
Prompt:
> Audit and fix every lesson slide (warm-up, lesson, exit ticket, homework, PK4 to G5) for the rules in handoff/SPED_ELL_DECISIONS.md "Slides fit, pictures big, steps use the picture". Examples from Tim: the "8 x 7 =" multiplication warm-up with the 8 past the card's left edge; G5 g5-equivalent-fractions-and-simplifying warm-up 2 (coordinates of point A: small plane under the text; the topic label under the Steps button); its Steps (lessons/player/probsteps.js) showing plain boxes instead of hops on the plane. (1) AUDIT in Chromium at 1366x768 and 1920x1080: for every problem card, any text or picture box outside the card or under the Steps button; any card with a picture placed under the words where it could sit beside them and be bigger (picture area under 40% of the card); open Steps on every problem with a picture and flag any step that has no drawing of that picture (plain token boxes). Write handoff/slide-fit-steps/AUDIT.md with counts by grade and type and a CSV of every hit. Show Tim the counts and 3 example screenshots before fixing. (2) FIX at the source (defs, generators, CSS, probsteps.js; never hand-edit output): shrink-to-fit for big equation text; a side-by-side layout (words left, picture right, as big as fits) for picture problems; Steps visuals for each problem type found without one, starting with coordinates (hop across, hop up, labeled, point lights, then write the pair), then the next biggest groups in the audit. (3) PK4, K, G1, G2: show the Concrete/visual access directions by default in the teaching script (guide panel and teacher wording; lessons/player/aplus.js and nav.js) with each problem. (4) Re-render, re-run the audit to 0, realign guide3 (check_guide3 0), extend probsteps_test for the new visuals. Before/after screenshots for each fix type. [Shared Rules and Tests above; report in STATUS.md.]

## 1c. Steps: comprehensive audit and fix: branch `steps-audit` (Tim, 5 Dec, night; FIRST after the reset)
Rules: SPED_ELL_DECISIONS.md "Step by step" (4 Dec), "Steps start from the beginning", "Base-ten counting in Steps", "Steps never give the answer early ...", and DESIGN_RULES 4b. Run every Steps run in every lesson (warm-up, Check, I Do, We Do, You Do, Exit, Extra; PK4 to G5) in Chromium, step by step, and check each step against this list. Write handoff/steps-audit/AUDIT.md (counts per check, grade, problem type) and hits.csv; picture sheets per grade (every step of a sample per type) for Tim.
Checklist (each is a hit when it fails):
1. Coverage: the problem has a Steps button (count problems without one).
2. Every step has a visual that CHANGES the picture (no text-only step, no step that leaves the picture unchanged: "Write 4." fills the box, "Line them up." draws lines).
3. Uses the problem's OWN picture (its objects, jars, counters, blocks, grid, clock), big; no generic stand-in when the problem has a picture; no thumbnail.
4. Starts from the beginning: sequences from the first number; addition from the first number; counting from the first object; coordinates from 0; columns from the ones. No step skips ahead.
5. One hop / one piece per Next (long runs: first 2 one by one, then the rest together); counting shows a running total (100, 200, 300; 310 ... 360; 361 ... 364).
6. Never gives the answer early: no digit, total, chart value or answer before the step that finds it (charts start empty).
7. Predict step before the answer for sequences and patterns ("What comes next?" with a dashed hop to "?").
8. Number lines: ticks only where hops land, every landing labelled, given numbers blue, answer green, rule label on each hop; middle gaps: rule from a known pair, fill, then check hop.
9. Shape and colour patterns: ring each repeat, then predict, then fill.
10. Art: site look (base-ten style A: green flats, yellow tens, red ones, 3D faces; clocks as the shared clock; counters as the slides); no grey or flat placeholder pieces; pictures fill the Steps area.
11. Problem line: the real answer box (joined digit box), no "□" or other placeholder glyphs; the text matches the problem.
12. The last step writes the answer in the problem's answer box (green) and the answer is CORRECT (check against the lesson key).
13. Fit: nothing overlaps or runs past the Steps view at 1366x768 and 1920x1080; the current step scrolls into view.
14. Guide panel SAY / ASK / LOOK follows each step.
Fix at the source (lessons/player/probsteps.js and its models; the steps data where it is wrong), grouped by cause, biggest groups first; re-audit to 0 or list what is left with reasons. Extend probsteps_test.js with a check per rule. Before/after screenshots of Tim's examples: G3 "Count in 5s. 35, 40, 45, [ ]" warm-up 2; G3 Check 6 "4 hundreds = [ ]"; G3 "Count the candies" I Do 1 (lesson g3 represent numbers to 1,000).

## 1c-2. Steps: full audit of all 935 lessons, then fix: branch `steps-audit-2` (Tim, 5 Dec: "check the problems on every lesson because most likely there are errors on every lesson")
After steps-audit merges. Run handoff/steps-audit/tools audit on ALL 935 lessons (not the 161 sample), split by grade into 4 parallel shards, run as a script in the background (no agent tokens while it runs), when fewer agents are running. Then fix every hit by cause, biggest first (per-lesson steps data included), re-run the full audit to 0 or list what is left with reasons. Include the picture-fill rule (problem's own picture fills the Steps area). Add these checks to the full audit (Tim, 5 Dec night: "check for these types of things in all of the step-by-step problems"):
15. Picture placement: the problem's picture is in the centre and big; never a corner thumbnail with a "?" placeholder in the middle.
16. Every step SHOWS what it SAYS: each noun in the step line ("the thin part", "the tens", "the 3rd jar", "the remainder", "the shaded parts", "the numerator") is highlighted / drawn / labelled in the picture at that step; a step whose words name something the picture does not show is a hit.
17. Comparisons end with a clear visual verdict: side by side or overlaid, with a big =, ≠, <, > sign, before the answer.
18. Strategy matches the lesson: no bridging through 10, partitioning or other method the lesson does not teach; repeated addition / equal groups as one hop per group on one line; no unneeded Part 1 / Part 2 splits.
19. Arrows: filled arrowhead, ends on the target tick, arc inside the view, labels not overlapping.
Group hits by problem type and by grade; for each type write the model step sequence (what each step shows) in handoff/steps-audit/MODELS.md and make the code follow it.

## 1d. Slide fit part 3: branch `slide-fit-3`
New picture rule (fill height beside the words, or full width under), no overlaps anywhere on a slide (audit any two text/picture boxes that overlap, e.g. G3 "Count the candies" prompt over the I CAN line), Steps / Regenerate / Practice buttons inside their own problem box on slides, sheets and papers (PDF view side column stays), PK4-G2 Concrete/visual card shows only its Concrete and Visual lines, warm-up picture problems a full row, square/tall paper figures beside the words (pp-side). See handoff/slide-fit-2/STATUS.md.

## 1d-2. Learn slides picture block: branch `learn-pictures` (Tim, 5 Dec: yes)
Renderer change so the Learn slide picture is its own block and follows the picture rule (224 misses in handoff/slide-fit-3/STATUS.md); re-render every lesson; full tests; before/after screenshots. Words floor 0.75x.

## 1e. Intervention pathway redesign to match the grade level pathway: branch `intervention-look` (Tim, 5 Dec, night)
Full plan: handoff/intervention-look/PLAN.md
Tim: "these intervention lessons still look the old way. I want them to look like the grade level pathway as much as possible. Redesign the look and organization to look more like the grade level."
Why (Tim): "I like the grade level pathway much better because it's much easier to see the organization." Goal: at a glance, a teacher sees the order (assessment first, then lessons in order, then the stop), where each group starts and ends, and what to click. Organization and styling both matter. Tim: "the styling of the grade level helps, like the side color bar for example." Copy the styling exactly: coloured left bar on every lesson row in its unit/grade colour, tinted unit card background, purple Before block / green First day / red Last day · Stop blocks with their thick left borders, dashed Slides / Key slides buttons, week-style markers on the left timeline.
Also (Tim): "the smaller lesson chips etc." Use the grade level's compact lesson rows (title, small Unit/standard line, buttons on the same line) and match every other detail of the grade level view; where unsure, do what the grade level page does.
Buttons (Tim): "all of the options immediately available: Sheet, Slides, Print, etc. Only thing that needs adding is the paperclips." Every intervention lesson row shows Sheet, Slides, Print, Group, HW right on the row (nothing behind a Teach click or a menu), plus the same paperclip attachments each lesson has in the grade level weekly pacing (Tim: "I mean the paper clips attached to every lesson in the weekly pacing"); reuse that code. Keep the Parts button too. One paperclip for EACH lesson, holding that lesson's outside resources (Tim, 5 Dec): the WR4K sheets, the Twinkl link, the IXL link, and the original lesson from WRM (White Rose Maths). Use the same links the weekly pacing already has for that lesson; where an intervention lesson has none in the pacing, list it as missing in STATUS.md (do not invent links). What goes in the paperclip (Tim, 5 Dec): keep everything the weekly pacing paperclip has EXCEPT the items already on the row (presentation, student sheet, print, extra practice). Keep all the White Rose items (WR4K sheets, the original WRM lesson, any other White Rose material), Twinkl, and IXL skills and standards. Leave out the Tools. Do not lose the tools: record every tool listed in the pacing paperclips (lesson, tool name, link) in handoff/intervention-look/TOOLS.csv as a source of ideas for future lessons and problems.
Page: lessons/intervention/pathway.js (Critical path / Full chain, per-grade cards with a FIRST DAY rung pre-assessment, LAST DAY STOP rung post-assessment, then standard rows with Teach / Parts / Group). Model to copy: the grade level pacing view (unit card with 1 BEFORE THE UNIT strand assessment Form A/B, 2 FIRST DAY unit pre-assessment, Checklist, then one row per lesson with Sheet / Slides / Print / Group / HW buttons, Unit and standard under the title, week markers on the left, 3 LAST DAY STOP row at the end of the unit).
Do: same card styling, colours, numbered First day / Last day blocks, Checklist chip, one row per lesson with the same button set (Sheet, Slides, Print, Group, HW) in the same order, Unit/standard sub-line, "Builds on" kept as a small sub-line, the strand assessment block first (Form A/B alternating per the "When to give the assessments" note), rung pre/post inside the grade card like the unit pre/post. Keep Critical path / Full chain and Open all / Close all. Share CSS/markup with the grade level view where possible rather than copying it. Combine with job 4 (interactive pacing/pathway strips) only if it runs at the same time; otherwise keep the strip work separate.
Check: every link still opens (lessonlist, menus, home tests plus a new intervention_look_test.js that clicks each button on 3 strands), before/after screenshots of the same strand at 1366x768 and 1920x1080 in handoff/intervention-look/.

## 1f. Assessment white space: branch `assess-space` (Tim, 5 Dec, night)
See SPED_ELL_DECISIONS.md "Assessment pages: use the white space above the problems". Every assessment (lessons/tests): standard chip on the prompt line, no gap above the picture, height given to pictures; re-run hops_reflow so hop charts are full size with no other picture shrinking (G4 Mult/Div post-assessment item 2 grid and item 3 area model back to full size); g4-multiplication-and-division-a charts full size too. Items unchanged (check items.json identical). Re-print PDFs, re-cut paper parts, before/after screenshots of the G4 Mult/Div post-assessment page 1.

## 2. Full-screen link on every page: branch `fullscreen-link-2`
DONE 5 Dec: merged (every remaining page, fullscreen_link_test 77/0). Tim questions in handoff/fullscreen-link-2/STATUS.md.
DONE in the player and paper player (merged 5 Dec: lessons/player/fullscreen-link.js, window.AwsajFullLink, test fullscreen_link_test.js 23/0). LEFT: the home app (index.html) and the other non-player pages (domain/pacing, tools, tracker, pd, guides) need the same file loaded (`<script src="lessons/player/fullscreen-link.js">`) plus their own state in the URL. Use the prompt below for those pages only.
Prompt:
> Add a small full-screen link, icon only (aria-label and tooltip "Open full screen in a new tab"), to EVERY page and in the lesson player. It opens the exact current page in a new tab: same lesson, same slide or PDF page, same view (Slides/PDF, guide panel, open tool). The player already has one (find it in lessons/player/, grep for fullscreen / target=_blank) and reuse its icon and state-to-URL logic so all pages match. Where a page keeps state only in memory, put it in the URL so the new tab restores it. Same corner everywhere, never covering content, AA contrast, touch friendly. Cover every HTML entry page (home app, domain/pacing pages, lesson pages, paper player, tools, tracker, pd, guides); for generated pages change the template and re-render. Add lessons/_kit/handoff/team/tests/fullscreen_link_test.js (open a sample of each page type, click the icon, check the new tab is on the same slide/page/view). Screenshots: home, a slide, the PDF view, a tool. [Shared Rules and Tests in handoff/NEXT_JOBS.md; report in STATUS.md.]

## 3. K and PK4 warm-up pictures that overflow: branch `kpk-warmup-overflow`
Known: paper-pilot measured 107 cells in about 95 lessons (e.g. k-1-less, k-count-objects, k-doubles, k-number-bonds-to-10, pk-compare-amounts, pk-composition): counter rows and number lines wider than the warm-up card, crossing its left edge.
Prompt:
> Fix the K and PK4 warm-up pictures that overflow their card. Measure every K and PK4 warm-up slide in Chromium at 1366x768 (picture/svg box vs its card); list them in handoff/kpk-warmup-overflow/LIST.md (expect about 107 cells in about 95 lessons). Fix at the source (generator, defs or CSS, never hand-edit output) so pictures scale to fit with all content visible; keep paper-pilot's joined answer boxes intact (k-order-numbers-to-20 and k-subtraction-on-a-number-line put the box under the picture). Re-render K and PK4, re-measure to 0. Before/after screenshots. [Shared Rules and Tests in handoff/NEXT_JOBS.md; report in STATUS.md.]

## 4. Picture fixes G3, G4, G5: one session per grade, branches `picture-fixes-g3`, `-g4`, `-g5`
G3 DONE 5 Dec (picture-fixes-g3-2 merged; questions in handoff/picture-fixes-g3/STATUS.md). G4, G5 left.
The old branches conflict with main on 400 to 1,700 generated files each. Do not hand-merge PDFs.
Prompt (change the grade):
> Finish the G3 picture fixes. Start from origin/main. The old work is on branch picture-fixes-g3 (also see picture-fixes for G1/G2 and the shared clock in lessons/_kit/clock.py); the faults list is handoff/picture-audit/G3.md and handoff/picture-audit/SUMMARY.md (fix the "wrong" rows first, then "misleading"). Take the SOURCE changes (defs, helpers, guide3 files) from the old branch onto a fresh branch from main, keep main's version of every generated file, then re-render all G3 lessons and realign guide3 (check_guide3 must be 0). Before/after crops for 5 fixes. [Shared Rules and Tests in handoff/NEXT_JOBS.md; report in STATUS.md.]

## 5. Small leftovers (one session): branch `leftovers-1`
DONE 5 Dec (leftovers-1 merged) EXCEPT (d): the assessment re-render changed 311 items, so it was held back (commit ff8faf809 reverted on merge) until Tim decides: wording-only on old papers, or the full re-render. Questions in handoff/leftovers-1/STATUS.md.
Prompt:
> Do these small items, one commit each: (a) lessons/_kit/render_site.py: after writing exit.json, call land_papers.write_parts(slug) so parts.json never goes stale (papers_land failed 123 on 5 Dec for this reason). (b) G4 Multiplication and Division level post-assessment item 3 (area model 31 x 12): the five-part joined answer runs past the page; fix in paper-pilot's renderer and rebuild that assessment. (c) PD guides still say "7 strands": fix in lessons/pd/build_pd.py, build_quick_guides.py, streams.html (there are 8 strands now, with Operations and Algebra), rebuild. (d) Wording: assessment papers still say "Unit test", "Pre-test", "Post-test"; change the generators to Tim's wording (see handoff/us-titles-wording/STATUS.md and handoff/audit-assessments/STATUS.md) and re-render the assessments. (e) Grid slides for the 3 four-quadrant G5 lessons not covered by grids (g5-read-and-plot-points-in-four-quadrants, g5-solve-problems-with-coordinates, g5-reflections: grid line colour #b9c6d3, axes in the middle); extend lessons/_kit/grid_slides.py (see handoff/grids/STATUS.md). (f) k-add-or-subtract-1-or-2 extra page 1: card 2 runs past the right margin. [Shared Rules and Tests in handoff/NEXT_JOBS.md; report in STATUS.md.]

## 5b. Done 5 Dec, also merged
- warmups-all-2 (warm-ups and homework for every lesson, re-rendered on main; Phase B, homework to one page, in progress).
- regen-practice-3 (sequence rule type, practice borrowing, True or False family, coverage 42% to 44%; questions in handoff/regen-practice-3/STATUS.md).

Full ladder rule for 5, 5b, 5c: see SPED_ELL_DECISIONS "Easier / Harder: a full ladder for every problem".

## 5b. Regen coverage, number strands: four branches `regen-cover-cpv`, `-addsub`, `-fdp`, `-multdiv` (after job 5 regen check)
Coverage today 3,533 / 7,960 (44%): CPV 1,192/2,836 (picture, choose, two-ask items), add/sub 641/1,493 (G3 46, G4 69), FDP 1,201/2,274 (G2 6), mult/div 499/1,357 (PK 0, G1 8). Target 80%+ per strand, each new generator made-and-checked (same model, grade range, one step Easier/Harder, full-size picture, matching printed practice). One agent per strand.

## 5c. Regen coverage, other strands: measurement, geometry, time, money, statistics (after 5b; two rounds)
Start from near zero. Add these strands to coverage.py, build generators, same made-and-checked rules. Checkpoint with Tim at 55% weekly.

## 6. Needs Tim (no session until he decides)
- Ops-algebra: review handoff/ops-algebra-strand/review/review.pdf (30 new strand items + 2 G3 replacements), then a session runs strand_items_build.py and render_strand_test.py; Record Sheet changes (SHEET_CHANGES.md); Google Forms for new/renamed assessments.
- Printed steps key: not decided.
- Drive upload at the end; Cloudflare deploy needs a token.

## 7. Later: help pages
> Build a help page for each tool and each page of the site (SPED_ELL_DECISIONS.md "Help pages"). Only when the pages above are final.

## Usage caps (Tim, 6 Dec)

- Weekly: never over 70%. At 46% on 6 Dec with 64% of the 5-hour window used.
- 5-hour window: the 6 Dec window (until about 05:00 UTC) may go to 90%. From the next window on, use at most 60% of each window.
- Plan for the next windows:
  1. Merge the nearly-done jobs: batch-6dec, regen-check, assess-space-2, papers-fix-3.
  2. Mockups for Tim.
  3. Steps full audit, grades 1-3 first.
- The teaching rewrite and the queued jobs (1d-2, Guide section pins, 5b/5c and the rest) wait until next week.

## Break (Tim, 6 Dec, about 03:30 UTC; usage was 70% of the 5-hour window and 47% weekly)

- Tim takes a break after this 5-hour window ends (about 05:00 UTC). Every job pushes its work, reports and stops by about 04:50 UTC. The 05:10 wake-up was cancelled.
- On return:
  1. Ask Tim for his usage numbers.
  2. Merge the tested branches: batch-6dec, regen-check, assess-space-2, papers-fix-3, steps-audit and rewrite-wordprob.
  3. Ask Tim to pick a whole-set bar design: C1, C2 or C3 (mockups on branch mockups-teach).
  4. Build the A1 whole-class fact routine.
- First job after the break: the warm-up and problem buttons in their final design (SPED_ELL_DECISIONS.md "Warm-up and problem buttons, final design"). Change probmenu.js from one Options button to the 3 tiny icons; add the warm-up header gear and tap-to-magnify; build the A1-class fact routine.

## Paused (Tim, 6 Dec, about 03:40 UTC)

Tim said "stop and pause work now", and all jobs were stopped part way through.
- **Done but not merged:** batch-6dec (3f2516bec). The jobs' own tests passed; it needs one full test run, then a push to main.
- **Stopped mid-work, each in its own worktree:**
  - steps-audit batch 3;
  - regen-check (merging batch-6dec, Tim's answers);
  - papers-fix-3 (the 18 two-page papers);
  - assess-space-2 (centre pictures, header line);
  - rewrite-wordprob (G2 word problems, first batch).
- **On resume:**
  1. Check that origin/main has not moved.
  2. Run the full tests on batch-6dec and push it to main.
  3. Resume each job by message from where it stopped, within the caps: 60% of each 5-hour window, weekly under 70%.

## To discuss with Tim later

- Should the Steps wording and the teacher Guide wording (SAY / ASK / LOOK FOR) be unified, or at least correlated? Options to bring:
  1. one shared source, where the Guide's SAY lines are the Steps lines;
  2. the Guide points to the Steps (for example "Steps 2-3");
  3. a check that flags differences in the method or the vocabulary.

## Resumed (Tim, 6 Dec; usage 3% of the 5-hour window and 50% weekly)

- Caps for this run: at most 50% of the 5-hour window, and weekly at most 70%.
- Resumed, each set to finish and stop:
  - steps-audit batch 3;
  - regen-check;
  - assess-space-2;
  - papers-fix-3;
  - pen-colours (new, small).
- Still held: rewrite-wordprob and the 3-icons/gear job.

## Paused 6 Dec ~11:00 at 68% 5-hour / 58% weekly (caps: 75% 5-hour, 70% weekly; reset 1 PM)
On main: bigview-fix (84b8467d7), assess-space-2 (08384aca0).
Paused, branches pushed with work in progress. Resume each:
- steps-audit: batch 3, merge when tests pass.
- pen-sidebar (Tim picked mockup A, the slim icon rail on the LEFT):
  - Instant clear with no pop-up, stroke eraser, clear basket, Undo/Redo.
  - Colour flyout: 7 colours + 3 sizes.
  - Focus button on the rail; it toggles.
  - Zoom + and -, keeping the focused problem centred.
  - Two-finger pan and pinch while one finger or the pen draws; wheel scrolls, Ctrl+wheel zooms, Space+drag pans.
  - Remove the old left navigation (the top lesson nav replaces it).
- bigview-fix agent (a2c7):
  - Text size B: one "Aa" button on the right tabs panel with a 100-160% slider, ONE site-wide setting kept across all lessons.
  - Then 3 mockups for removing the bottom menu: the remaining buttons go to the foot of the right panel.
  - Then PDF circles (the top lesson-nav circles): focus = current ring, earlier = done, ink = done for that one and all before it, tapping a circle focuses its problem (slides and PDF).
  - Then papers-fix-3.
- assess keys: shrink the pictures on the g4-fractions-a priority/standard pre keys, page 2, which run 11 px into the margin.
- Open: Check (49) and Learn (41) slides with small pictures (picfill_audit.js).
Tim OK'd the PK4/K assessment pictures up to 11 mm smaller.

### Layout decision (Tim, 6 Dec, before the reset): build full layout C
- Left rail C, 48 px, one thin column: Pointer, Pen, Magic pen (each with a colour dot; each opens its own flyout with colours, size, Transparency, Eraser, Clear), Zoom + and -, Focus (toggle), Undo, Redo. NO page up/down or other navigation on the rail.
- No bottom menu bar. Bottom-menu A: one compact icon row at the foot of the right panel (Full screen, Slides|PDF, Back, count, Next, Show answer, More).
- Thin 24 px timeline strip at the very bottom.
- "Aa" text size (B) in the right panel tab bar, site-wide.
- Top lesson nav circles follow the PDF (branch textsize-dots).
- "Page" button on the rail: Tim unsure, ignore for now.
- Mockups: scratchpad rail2-C.png and rail2-C-pdf.png; script mock3.js.
- Build on pen-sidebar after merging textsize-dots. Fix fb2_feedback_test. Run the full test list.

### Page numbers on printed student pages (Tim, 6 Dec): style B
- A big white number in a blue circle (about 12 mm, #2b6cb0) at the bottom right, with NO "of N" (Tim: take it out). Do not resize anything else.
- Applies to student sheets, practice papers and homework (the .pfoot .pn "Page n of N"), then re-print the PDFs.
- Mockup CSS: scratchpad pn/m.js; shots pn-B.png.

### State at ~78% (6 Dec, before the 1 PM reset)
On main 1f83b2204: steps-audit batch 3, textsize-dots (Aa text size + PDF circles), papers-fix-3.
Next after the reset, in order:
1. Full layout C on pen-sidebar (merge main first; fix fb2_feedback_test; run the full test list). Tim: the Pen and Magic color flyouts both use the SAME two sliders, Size and Transparency, laid out the same way (same order, labels and style).
2. Bug: an empty Supports card in the Guide (Tim's screenshot: Guide D, Sheet page 1, Facts, Q4, "The missing part is 9", ELL + Tier 2-3). Not reproduced in g1-count-on-to-120/warmup-core. Suspect cvDecorate: a gsupport card with no Concrete/Visual H5 has every line hidden; leave such cards under More help.
3. Bug: the focus frame is offset on the K Homework sheet (Q6 "How many more in row B?"); the frame drops ~30 px when the page is zoomed or scrolled sideways. The frame must track the problem rect; add a bigview_test check.
4. Page numbers style B (number only, no "of N").
5. The assessment key overflow on g4-fractions-a pre keys page 2 (pictures are not the cause).
6. Small pictures: Check (49) and Learn (41) boxes.
7. The Steps full pass, G1-G3 first, waits for Tim's go; plus the bar model for word problems, skip-count multiplication, DMSB division and fractions of an amount.

## Rule: check every fix across the curriculum (Tim, 6 Dec)
Whenever a bug or problem is found, fix the root cause. Then SPOT-CHECK the same issue across the curriculum in all its forms before calling it done:
- every grade, PK4 to G5, and intervention;
- every form: lesson slides, the sheet/PDF view, papers (warm-up, practice, homework, exit), assessments and keys, the big view, the Guide, and Steps.
Spot-check a sample from each grade and each form (not only the example Tim showed). Report what was checked and the counts before and after. Keep any scan tool in lessons/_kit/handoff/team/tests/ so it can be re-run.

### Answer keys: re-render all to the student plan (found 6 Dec by keys-fit-2)
- Of 642 assessment keys, 303 still have the taller header (" · ANSWER KEY" in the title) and 172 have blocks that don't match the student page plan. Scan: tests/key_plan_scan.py.
- Fix: run assessment_space.py --pdf on each (about 20 s each). This gives the red "Answer key" pill on the subtitle line plus match_student. Only 2 keys have it so far (on main e1b1444e4).

> **7 Dec: see handoff/NEXT_SESSION.md for the current job list and how to run it.**
