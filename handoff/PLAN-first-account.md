# Plan: finish the player, tools, menus, pictures and tests

## NOW (4 Dec): safe work alongside the other account (Tim chose all 4)

### Context
Tim's other account works on GitHub branches and merges into `main`; this session must not clash with it. Tim picked four jobs that only read GitHub or deploy it. None of them edit or push code.

### Steps
1. **Deploy main.**
   - Fetch `old-github/main` and note its commit.
   - `git archive` it into the scratchpad `deploy-main/` folder.
   - Remove `.github`, `.gitignore`, `.assetsignore`, `node_modules`, `*.bundle`, `*.lock`, `handoff/` and `lessons/tests/*/img`.
   - Stop if there are more than 19,000 files or any file is over 25 MB.
   - Check that `lessons/index.json` and `index.html` exist. Since 4 Dec, main is the full live tree; check main's index.html still lists lessons, i.e. that the published lesson list is intact.
   - Scan the staging folder for Qatar-ID-shaped numbers.
   - Run `npx wrangler@4.160.0 deploy --name awsaj-math`, then confirm the tracker Worker is still version 60932605.
   - Compare the live home page and 3 merged files (e.g. `lessons/tests/strand-fractions-decimals-percentages/paper/FDP-G5-A3.png`, a tool file, the grade page) with GitHub raw.
2. **Check the live Form pictures.**
   - For each of the 3,974 items in `lessons/tests/*/items.json`, check its live `image` URL returns 200.
   - For the strand items, also check each cut-out's printed question number matches the item's place on the paper. Use a small OCR-free check: compare each picture with a fresh cut-out from the live paper page (pixel hash).
   - Report only.
3. **Test main, report only.**
   - Run on a clean worktree of `old-github/main` at `/home/user/main-check`, served on a free port (8979).
   - Suites:
     - `menus_test`;
     - `tools_w0` to `tools_w4`;
     - `planned_a`, `planned_b` and `planned_c`;
     - `besttools`, `pl1` and `nopencil`;
     - `aplus --quick`.
   - Run them in the background, one at a time.
   - Record pass and fail counts plus the first failures. Change no files, and run `git checkout` on the qa folders afterwards.
4. **Review the unmerged branches.**
   - Branches: `tools-frame`, `paper-pilot`, `audit-assessments`, `checker-fixes` and the `picture-audit-*` branches.
   - For each, record: the diffstat against main, what it touches, files that overlap other branches (merge clash risk), obvious bugs or rule breaks (CRLF noise, `lessons/index.json`, "test" wording, em dashes, TA), and whether it is safe to merge.
5. **Report to Tim.**
   - Write the review and test results into `/home/user/awsajacademymath/REVIEW-4dec.md`. It is not committed; it sits in the session folder Tim can open.
   - Give him a short summary in chat, so he can pass findings to the other account.

### Verification
- The deploy prints "Deployed awsaj-math" with a version ID, and the tracker is unchanged.
- The live files match GitHub raw.
- 0 broken Form pictures, or a list of them.
- Every test suite has a recorded result.

## (earlier) 4 Dec, after the usage reset: this session stays paused
- **Tim's other account is working on GitHub,** starting from `handoff-4dec`. The work running there:
  - the hands;
  - the tool frame (with the gear and Show steps);
  - the assessment audit fixes and the assessment checker fixes;
  - the paper pilot;
  - the unit colors;
  - the picture audits for all 7 grades.
- **This session does no work until Tim asks.** Its only job then: deploy GitHub `main` to Cloudflare (`awsaj-math` only):
  1. Fetch `main` and stage its files, leaving out `.git`, `.github`, `.gitignore`, `node_modules`, `*.bundle`, `*.lock`, `handoff/` and `lessons/tests/*/img`.
  2. Stop if there are more than 19,000 files or any file is over 25 MB.
  3. Run `wrangler@4.160.0 deploy --name awsaj-math`.
  4. Check the tracker Worker is still version 60932605.
  5. Spot-check the live home page plus 2 changed files against GitHub raw.

## NOW (4 Dec): make GitHub match the live Cloudflare site

### Context
Tim (4 Dec) wants GitHub to hold exactly what is live on Cloudflare. This reverses his earlier "don't do anything with GitHub" rule.
- **What's live:** `awsaj-math`, version 2e37d8ef. It was deployed from commit **50e547ac** on branch `rel2`, in `/home/user/rel2-wt`. `deploy.sh` deploys committed HEAD only, so this commit is exactly what is live, minus the deploy exclusions.
- **The GitHub remote:** it is renamed `old-github`, with push disabled (`no-push-github-retired-use-cloudflare`).
- **GitHub access is blocked now.** `git ls-remote` returns 403 ("GitHub authentication required"). Tim must reconnect GitHub at https://claude.ai/connect-github before anything can be read or pushed.
- **No workflow will fire.** The tree has no `.github` folder, so pushing will not start an old GitHub Pages or Actions deploy.

### Steps (after Tim reconnects GitHub)
1. **Fetch and compare.**
   - Run `git fetch old-github main`, then compare `old-github/main` with `rel2` (50e547ac):
     - `git merge-base --is-ancestor old-github/main rel2`;
     - `git diff --stat old-github/main rel2 --ignore-cr-at-eol`.
   - Report the size of the gap: commits and files.
2. **Re-enable push** to the GitHub URL for this remote only: `git remote set-url --push old-github https://github.com/timjmills/awsajacademymath`. Optionally rename the remote back to `origin`.
3. **Make main equal the live tree, without rewriting history:**
   - **If GitHub main is an ancestor of rel2:** fast-forward push, `git push old-github rel2:main`.
   - **If not:** make a merge commit on rel2, `git merge -s ours old-github/main -m "Bring GitHub in line with the live site"`. Its tree stays identical to 50e547ac, which is live. Then push `rel2:main`. Never force-push.
4. **Guard rails before the push:**
   - Never push CRLF noise or uncommitted files; only committed HEAD goes up.
   - No real Qatar IDs or student data: grep the pushed range for 11-digit IDs and student fields.
   - `lessons/index.json` and the `.gitignore`d files stay out.
   - Tracker Worker untouched.
5. **Going forward:** `deploy.sh` also pushes the same commit to GitHub main after a successful deploy, so the two stay in step. Add this only with Tim's OK, in one line.

### Verification
- `git rev-parse old-github/main^{tree}` equals `git rev-parse 50e547ac^{tree}`.
- Spot-check 5 changed files: the GitHub raw content matches the live site, e.g. `/lessons/tests/assess.js` and `index.html`.
- Tell Tim the commit and the GitHub link.

### 4 Dec, later: GitHub synced. Then Tim said "OK stop work"
- **Done.** GitHub main = live site, commit e9f5036b (tree dd1284f8 = the deploy-cur folder); push URL re-enabled on `old-github`.
- **Uncommitted, not live, in rel2-wt:**
  - `paper_cutouts.js`: the numbering fix, with the 7 strand folders re-cut;
  - `defs/_w07_g5.py` pv_shift: the arrows now run into their heads;
  - the FDP strand assessment re-rendered (0 FAIL).
- **Still to do:**
  - re-run `paper_cutouts.py 8977 strand-fractions-decimals-percentages` (the render replaced the paper pages);
  - look at FDP-G5-A3;
  - commit;
  - deploy;
  - push to GitHub the same way: commit-tree of deploy-cur on top of old-github/main.

### ON HOLD until GitHub works (done 4 Dec) (Tim, 4 Dec: "dont do any work right now just record what needs done")
- **Still blocked (4 Dec):** GitHub returns 403. The fix is the built-in GitHub connection, not a custom MCP connector:
  - https://claude.ai/customize/connectors?auth_start=github&auth_start_force=1&auth_start_org=a8a0aaf1-059c-48c3-aa39-0c7e8fe31d69
  - or https://claude.ai/connect-github
- **Done in the working tree, NOT committed or deployed: strand assessment cut-out fix.**
  - Strand Forms number each grade section from 1, but the paper numbers 1 to 21. So 252 of the 294 strand question pictures showed the wrong question; e.g. FDP Form A Q21 showed Q3.
  - The fix is in `lessons/_kit/paper_cutouts.js`: when the count of printed numbers matches the items, it uses the position on the paper.
  - All 7 strand folders were re-cut: 294 of 294, 0 problems.
  - Next: spot-check 3 images, commit (`paper_cutouts.js` plus `lessons/tests/strand-*/items.json` and `paper/`), then deploy.
  - Unit and rung tests have one numbering, so they are not affected; confirm with a spot-check.
- **FDP Q21 arrows:** `pv_shift` does move each digit 2 places (T→Tth, O→Hth, Tth→Thth), so the maths is right. Ask Tim what looks off: arrowheads? start points? Maybe draw short arrows like the lesson.

### Also waiting from Tim's recent messages (not started; next after this)
- **Tool bar:** it docked on the right instead of the top right. Give 3 options: fixed top-right with no docking, plus a collapsible tool bar and teacher-wording bar.
- **Audit:** every lesson assessment and every No-writing support card, checked for accuracy.
- **PK4 Numbers 1, 2 & 3 pre-assessment Q1:** the hand card is ambiguous (it reads as 1 or 3 fingers, not 2). Fix the picture, then re-render the test.
- **FDP strand assessment Form A Q21 (36.5 ÷ 10²):** the arrows shift only 1 place. They must move 2 places (to Hth). Fix the place value chart arrow drawing for ÷/× 10ⁿ.
- **The scheduled check, 1 Dec:** check that the TEST record copy appeared in the TEST Archive folder in Drive, and report found or missing to Tim.

## NOW: pathway buttons always visible at the top (Tim, 30 Nov)

### Context
Today the big Grade level / Intervention switch (`MaPathwaySwitch`, index.html) lives only in the home page's Lessons section.
- Its `position: sticky; top: 0` slides under the site's own sticky top bar (`MaTopBar`, `#maTop`, z-index 900), so it disappears as you scroll.
- It isn't there at all on grade pages, My Teaching or the other site pages.
- The strand pages (`lessons/intervention/pathway.js`, `.pw-switch`) have no site top bar, so theirs works.

Tim wants the two pathways always visible at the top, so you can switch anywhere.

### Change (index.html only)
1. **Add a compact two-part pathway switch inside `MaTopBar`.** It goes after the Grades chips, so it shows on every site page and stays at the top with the bar. The two parts are "Grade level pathway" and "Intervention pathway".
   - The current one is filled: black for Grade level, violet #6B4FBB for Intervention.
   - The current one is read from `awsaj_pathway` (maGet), on the home page and everywhere else.
2. **Clicking a part does four things:**
   - sets `awsaj_pathway` (maSet);
   - dispatches a `window` event `awsaj-pathway`;
   - goes home (`onGo(null)`);
   - scrolls to `#maLessons`.

   `MaLessons` listens for the event and updates its `pw` state, so the big switch and the content follow.
3. **Keep the big switch in the Lessons section** as it is, but remove its `position: sticky`, so it no longer hides under the bar.
4. **Phone (≤ 700 px):** the top-bar switch drops to its own full-width row in the bar (two equal buttons). Minimum height 44 px, no sideways scroll.

### Verification
- Playwright at 1366 and 390, on the home page, a grade page (G3) and after scrolling:
  - the top-bar switch is visible and in view;
  - clicking Intervention from G3 lands on the home Lessons view with Intervention selected;
  - no page errors and no horizontal scroll.
- `menus_test.js 8977` passes. Update it if it counts `[data-pathway]` buttons: give the top-bar buttons `data-top-pathway` instead.
- Commit index.html only, deploy with `scratchpad/deploy.sh`, and check the tracker is unchanged.

## NEXT WEEK: put the pictures into the Google Forms

### Context
Tim asked whether every Form question has its picture yet.
- **Ready and live now:** a cut-out of the actual paper problem for all 3,974 questions, at `/lessons/tests/<test>/paper/<item id>.png`. Each item's `image` field in `items.json` points to its cut-out. `lessons/tests/forms-manifest.json` lists all 142 Forms.
- **Not done:** the Forms themselves don't exist yet, apart from the earlier sample Multiplication, Division, Operations Form, which predates the cut-outs. The pictures get attached when Cowork builds each Form.

### Steps
1. Tim runs `scratchpad/COWORK_FORMS_PROMPT.md` in Claude Cowork. For every question, Cowork adds an image item showing `https://awsaj-math.tjm-my-worker.workers.dev` + `image`, then the question.
2. Pilot of 3 Forms first (one strand, one rung, one unit). Check each picture shows the whole paper problem and reads at phone width.
3. Rebuild the sample Form from the manifest, so it has the cut-outs too. PD mode links to it.
4. After Tim's OK, Cowork builds the other 139.

### Verification
- In each pilot Form, every question shows its picture, and none is a broken image.
- Spot-check that 20 image URLs from the manifest return 200.

## STATUS UPDATE 8 (29 Nov, after the fourth restart): commit, push, Drive index

### Context
Tim: "keep going, make everything live asap". After the restart, the state is:
- **Committed, not live:**
  - Group view Short | Long;
  - the strand test chart fixes (Counting and Place Value, Fractions/Decimals/Percentages);
  - the assess-check merge (Form scoring of the final answer, answer line in the Form pictures, strand codes).
- **Uncommitted in rel2-wt:**
  - `tk.js`: Show answer is no longer an undoable move;
  - `turns.js` and `w3.css`: the turns drag and tap fix;
  - all unit tests re-rendered from the merged code (all 7 grades, 0 FAIL; 494 tests);
  - the MDO and STA strand tests re-rendered (0 FAIL);
  - the tests page and ALIGNMENT rebuilt.
- **Tool suites:** all 0 failed, except tools_w4 `sorter` with 2 fails. Its test expects Undo after hiding the answer to bring the answers back, which is the behavior the tool audit removed.
- **Drive:** folder "Assessments 2026-27" (1NubVVe8VchrcydTaoHEozRIeVobyWvFv) created. The index rows are built (`scratchpad/assess_rows.json`: 14 strand, 86 rung, 494 lesson tests, with links to the site PDFs and keys). The Sheet itself isn't made yet.

### Steps
1. **Sorter test:** update `lessons/_kit/handoff/team/tests/tools_w4_test.js` (sorterB) to the new rule. After 👁 then hide, Undo does not re-show the answers; it undoes the last real move.
   - Re-run sorterB: `ONLY=B BF=sorterB`.
2. **Commit, in pieces:**
   - tk.js + test: "Show answer is not a move (tool audit)";
   - turns.js + w3.css: "turns: drag and tap the picture (hit area tappable)";
   - the re-rendered tests: lessons/tests, ALIGNMENT.md, index.json under lessons/tests.
   - Before committing, check for no conflict markers: `git grep -I '^<<<<<<<' -- lessons`.
   - Never commit lessons/index.json.
3. **Deploy** with `scratchpad/deploy.sh` (awsaj-math only).
   - Check live: the Group view Long switch, the strand test A.pdf, a unit test PDF, and the turns tool file.
   - Check the tracker is still 60932605.
4. **Drive index Sheet:**
   - Write `scratchpad/Assessments index 2026-27.csv` from assess_rows.json.
   - Upload it as a Google Sheet into the Assessments 2026-27 folder (create_file with text/csv, converted).
5. **Tasks:** mark #11, #13 and #8 (Show answer part) done.
   - #5 stays open for the Forms: Apps Script, run by Tim.
6. **Tell Tim, briefly:** what is live, the Drive index link, and what remains:
   - Forms generation (needs his Apps Script run);
   - the 4 lesson-file assessment fixes;
   - the other tool audit items;
   - the 2 pacing moves in his Sheet.

### Verification
- sorterB passes.
- The tool suites already pass.
- The unit and strand gates are 0 FAIL.
- Deploy prints "Deployed awsaj-math", the live pages return 200 with the new content, and the tracker is unchanged.
- The Drive Sheet opens with 594 rows.

### Done after update 8 (29 Nov)
- **Live, version 3b30eb63:** sorter Undo test, the turns fix, Show answer not a move, and all tests re-rendered.
- **Drive:** "Assessments index 2026-27" Sheet (1finZCUDyEfKKspYyQV4Z97Jkdet-iAW41VtYr_nKAJc), 594 tests.
- **Live, version ca7cc33e:** every Form question (3,974) has a cut-out of the actual paper problem (`lessons/_kit/paper_cutouts.py`), set as `image` in items.json.
  - Run it after any test re-render.
  - tests/*/img are not deployed.

### Live later on 29 Nov (versions 850c574e to f596ba2a)
- Pathway lesson buttons: Sheet, Slides, Print, Group.
- Group page: a Print menu (this page, or the lesson's print list) and a note pointing to the full lesson.
- Tool audit fixes:
  - A3 to A7: button words, A− and A+ in tabs, window titles, tab names, accent contrast;
  - C11 and C12: All tools lists each tool once;
  - D17: die and dice wording;
  - E: dark mode borders;
  - D14: Show answer only when something is hidden, invisible but keeping its place;
  - A2: the tap bubble closes after an action, but repeat steps keep it open;
  - D15: fraction strips readable; wide tools open in the band and squarer ones in the split (tools_catalog PLACE).
- Forms manifest: lessons/tests/forms-manifest.json. The Cowork prompt is in scratchpad/COWORK_FORMS_PROMPT.md.

### Not done yet
- **US words (Tim said fix now).** The defs and lessons.py text pass is in the working tree, uncommitted.
  - Re-rendering drifts content: render_site drops the later patches (data-meta), and the rung and unit test generators changed. So nothing was shipped.
  - Waiting for Tim's OK to restore the published files and patch only their text, which then needs PDF re-print and new cut-outs.
- **Kit-wide auto text size:** tried and reverted. It broke picture fitting in about 70 checks.
- **Tool audit items left:**
  - A8: A+ doesn't enlarge the picture in 22 tools;
  - D16: Start again in the place value tools;
  - item 18: the times chart scrolls at A+ ×2;
  - equal groups and the protractor still have small text.

### Later (Tim: not now)
- **Regenerate button** on each problem, and a **"more like this" PDF**.
  - Number and picture problems: number rules per problem type.
  - Word problems and puzzle-type problems: a bank of 12 to 15 checked versions each, to cycle through (Tim, 29 Nov).
  - Start with one strand pilot.

## STATUS UPDATE 7 (29 Nov): Intervention pathway rungs collapsible; tests marked prominently

### Context
Tim's two requests:
1. Each rung on an Intervention pathway strand page should be collapsible, and collapsed by default.
2. Both kinds of test should be marked prominently (his choice: the strand test plus the rung tests):
   - the strand test for the whole pathway;
   - the rung tests for each rung.

### Changes (only `lessons/intervention/pathway.js` and `pathway.css`)
1. **Collapsible rungs.**
   - Each `li.pw-rung` becomes `<details class="pw-rung">`, closed by default.
   - Its `<summary>` holds the existing rung header: grade chip, name and counts, plus a chevron.
   - The steps list sits inside.
   - Each rung's open state is remembered per device (localStorage `awsajPathway:open:<strand>`, in try/catch).
   - An `#step-…` link in the URL opens its rung and scrolls to the step.
   - Add "Open all | Close all" buttons next to the Critical path | Full chain switch.
2. **Rung tests, prominent.**
   - Move the rung-test bar into the summary, so it is visible while the rung is collapsed.
   - Style it as a colored band: "📝 Rung test", then big Pre / Post / Key buttons (at least 48 px).
   - Clicking a test link must not toggle the rung.
   - The optional grade-level unit tests stay inside, when open.
3. **Strand test, prominent.**
   - At the top of the strand page, the strand test becomes a large colored panel (accent border and background): "📝 Strand test: give it at the start of each unit".
   - It has big Form A / Form B / Key buttons.
   - Keep the existing "When to give the assessments" text under it.
4. Light and dark both readable; no page sideways scroll at 390 px.

### Verification
- Playwright on a strand page (e.g. `lessons/intervention/counting-place-value/`), at 1366 and 390:
  - rungs start closed and the rung test buttons are visible;
  - clicking a summary opens the rung;
  - a test link opens without toggling the rung;
  - the open state persists after a reload;
  - `#step-x` opens the right rung;
  - no console errors.
- Run `menus_test.js 8977`; it checks the ladder and may need a small update for the closed `details`.
- Then commit, deploy with `scratchpad/deploy.sh` (awsaj-math only), and check the live page and that the tracker is unchanged.

## STATUS UPDATE 6 (29 Nov, after the third container restart): what's live, what's waiting, finish and deploy

### Context
Tim asked for the status of all work: what is live and what still needs pushing. He also flagged that my sheet screenshot "looks like the old lesson viewer". That is true. The test browser (navigator.webdriver) opens the classic player on purpose (`player.js:29-31`), while real teachers get A+ by default. I'll re-take the screenshots in A+.

### Live on awsaj-math now (release 1, version 028888db)
- A+ is the default layout.
- Tools redesigned (waves 0 to 4), plus 3 new tools.
- Pictures rounds 1 and 2.
- Menu A, with the Pathway switch and the strand ladders.

Not live yet (confirmed by checking the live site):
- the lesson tests page (`/lessons/tests/unit-tests.html` returns 404);
- the new lesson-row buttons;
- everything in release 2.

### Release 2: built and committed locally (rel2-wt, head e74e1141), NOT live
**Merged:**
- icons (Lucide);
- strand tests (Form A/B, one answer box, Form questions);
- 482 unit tests and 43 rung tests;
- No-pencil G1 batch 1.

**Fixed this round:**
- No-pencil zones no longer overlap;
- 56 px tool buttons in the deck;
- the nopencil test card rule;
- 4 tools (place value chart, bundles, times chart, hundred square) reverted to their tested drawings, with US spelling kept.

**Earlier in release 2:**
- lesson fixes;
- No-pencil K and G2;
- Group view, PD page, planner;
- the Essential relabel;
- blank tools;
- the sheet focus;
- the critical path;
- the tracker CORS mirror;
- menu fixes.

**Uncommitted:** index.html lesson rows now read **Sheet · Slides · Print · Group**.
- Sheet opens `#sheet` in the lesson viewer.
- Print opens `#print`, the print checklist.
- It was checked at 1366. At 390 the page scrolls sideways, and I still have to check whether that predates this change.

**Tests passing (0 FAIL):** menus 184, guide_tabs 828, tools_planned_a 1,985, besttools 244 (classic and A+), pl1.

**Still to run or fix:**
- tools_w0 to w4 after the revert. The run was stopped by the restart.
- nopencil and fb2_feedback. The earlier nopencil crash was the browser being closed, and fb2 ran under the wrong file name.
- aplus --quick.
- **turns drag:** fails even with release 1's turns.js, tk.css, player.js and magic.js.

### Cloud sessions
| Session | State | What it needs |
|---|---|---|
| No-pencil G1 (…BrCEZ6FiYGW4nBex) | Done: all 128 G1 lessons, tests pass | Fetch its final bundle from R2 (I have only batch 1 of 4). Tim decides 3 things: adult-checked positions, the "Show missing number" wording, printing the master set |
| No-pencil PK/K/G2 update (Tim asked a session) | Not visible among my child sessions | Ask Tim which session he messaged; collect its bundle from R2 when it lands |
| Print builder (…MFq3rdkEvRGLaQAtX) | Review-ready; idle since 03:59, waiting on its own tests | Collect `results/print-builder.*` from R2; nudge it if it has nothing there |
| Assessment checker (…LDEFZVf8Enyp135Li) | Blocked: asks whether to do all 8 fixes now or the online-scoring ones (1, 4, 5) first | Recommend 1, 4 and 5 now (budget), the rest after the reset |
| D15 prerequisite review (…NhjZjZEKegzqxM5L4) | Blocked: keep or drop 15 skipped G4/G5 steps (11 percentages, 4 factors/multiples); approve pacing-order changes | Tim decides |
| Tool audit (…N54SFQ8P45PT5LTUr) | Review-ready | Collect its report from R2 and merge the safe fixes later |

### Steps
1. **Finish the lesson-row change.**
   - Check whether the 390 px overflow predates it; if not, let the row wrap.
   - Re-take the screenshots in A+ (localStorage layout=aplus) to show Tim the real viewer: the lesson row, Sheet and Print.
   - Commit.
2. **Re-run the remaining suites, one at a time, in the background:** tools_w0 to w4, nopencil, fb2_feedback, aplus --quick.
   - Fix any real failures.
   - turns: one bounded attempt (swap aplus.js and tk.js together). If that doesn't fix it, ship and note it.
3. **Pull from R2 and merge** (one at a time, then tests):
   - the full G1 No-pencil bundle;
   - print-builder, if ready.
4. **Build and deploy.**
   - Offline build onto main-wt.
   - Deploy to **awsaj-math only** with wrangler@4.160.0.
   - curl the home page, a lesson `#sheet`, `/lessons/tests/unit-tests.html` and a strand test.
   - Check the tracker version is still 60932605.
5. **Hand over to Tim:**
   - the release bundle for his laptop;
   - the A+ screenshots;
   - the decision list from the cloud sessions.

### Verification
- Every suite reports 0 failed, except a turns failure noted openly.
- Wrangler prints "Deployed awsaj-math".
- The live lesson row shows Sheet, Slides, Print, and Sheet opens the A+ viewer on the sheet.
- The tests page returns 200.
- The tracker version is unchanged.

## STATUS UPDATE 5 (29 Nov, after the second container restart)

### Context
- All three helpers finished before the restart. Their work is committed in their worktrees.
- The No-pencil G1 cloud session also finished, and its bundle came back through R2, so the round trip works.
- The release 2 test rerun was killed partway, at the nopencil suite. pl1 printed nothing, and aplus --quick never ran.

### Ready to merge into rel2 (`/home/user/rel2-wt`, head c96dee78)

| Branch | Worktree | Head | What it has |
|---|---|---|---|
| icons | icons-wt | f8e58d85 | Lucide icons on player, tools and site; A−/A+ kept as text; before/after screenshots in `lessons/_kit/handoff/team/qa/icons/` |
| strand-tests | st-wt | 75ca4919 | Form A/B alternating unit to unit; one answer box below the picture; form_prompt/help on every item; menus_test fixed to prerequisite order |
| lesson-tests | lt-wt | e377f288 | 482 unit tests (PK to G5) plus 43 rung tests across 7 strands; Form fields rephrased |
| nopencil-g1 | `scratchpad/ex/ng1.bundle` | — | 13 G1 lessons; 287 nopencil tests pass |

Open flag: the strand helper left the decimal place value charts and the long-division grid with an empty answer row. I'll leave them as they are and mention it to Tim.

### Steps
1. **Check out the NG1 bundle.** Verify ng1.bundle and fetch it into the branch `nopencil-g1`.
2. **Merge one at a time** into rel2: icons, strand-tests, lesson-tests, nopencil-g1.
   - Resolve rendered-lesson conflicts by re-rendering (render_site.py, then render_group.py), as before.
   - Never commit lessons/index.json, and never commit CRLF noise.
3. **Fix the known failures on the merged rel2:**
   - **planned_a:** areamodel and zoomline openTool small text (6 and 5 small labels) at 1160 dark. Apply the tk.js fit/minFs to these tools.
   - **besttools:** the null classList crash. Find the selector that is missing after the icons and menu changes, and guard it.
   - **nopencil PK:** cards.pdf is missing card "9" in 2 lessons. Regenerate cards via nopencil_cards.py.
   - **nopencil PK:** zone ✓ in pk-compare-numbers-to-10 (exit-0) and pk-find-0-to-5 (youdo-1). Check the zone answer data.
   - **Earlier:** bundles magic, pvchart ? digit, multB, mount svg, turns bubble. Re-check these after the merges.
   - **pl1:** rerun it alone to get its result.
   - **guide_tabs:** 8 failures on g1-10-more-10-less (reported by NG1).
4. **Full gate on port 8977**, run in the background with setsid so a restart loses less:
   - `tools_w0`, `w1a`, `w1b`, `w2`, `w4`, `planned_a`;
   - `besttools`, `pl1`, `nopencil`, `menus`, `guide_tabs`, `fb2`;
   - `aplus --quick`.

   All must pass with 0 FAIL.
5. **Build and deploy.**
   - Build offline with `AWSAJ_OFFLINE=1 python3 publish_main.py -j 3 --no-push` onto main-wt.
   - Copy with `git archive`, using the exclusions.
   - Deploy with `wrangler@4.160.0 deploy --name awsaj-math` only.
   - Then curl the home page, one lesson, `tests/unit-tests.html` and a strand test.
   - Check that the tracker version is still 60932605.
6. **Hand over to Tim:** the release bundle for his laptop, and the icon screenshots.
7. **Next jobs:**
   - the tool-polish cloud job (D11 list plus A−/A+ on popup tools);
   - the Drive Index Sheet and Forms for the assessments.

### Verification
- The gate reports 0 failed.
- Wrangler prints "Deployed awsaj-math" with a version ID.
- The live pages show the new icons and the tests pages.
- The tracker version is unchanged.

## STATUS UPDATE 4 (after the container restart, 28 Nov late)

**What survived the restart:** all files.
- `rel2-wt` (release 2, head `d87728ac`).
- `icons-wt`: 27 uncommitted icon changes, not committed yet.
- `lt-wt`: lesson tests, with G3 and G4 committed and 55 files uncommitted.
- `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` are now visible, so deploys from here can work (only `awsaj-math`, and only when Tim says).

**Lost:** the test rerun (`bc0afelm5`), and the helpers' test servers.

**Next, in order:**
1. **Resume the icons helper** (`a903af8900e68922f`) with SendMessage. Its 27 changes are intact. It should commit what works, finish the remaining areas, run its tests and take before/after screenshots. Then merge `icons` into `rel2` and send Tim the screenshots.
2. **Resume the lesson tests helper** (`ac8165efce5c8c587`) with SendMessage. G3 and G4 are done; it continues with the other grades.
3. **Re-run the release 2 test rerun** in the background on `rel2-wt`, on port 8977 (`tools_w0/w1a/w1b/w2/w4/planned_a`, `besttools`, `pl1`, `nopencil`, `aplus --quick`). Fix failures.
4. **After the icons merge:** the tool-polish helper (Duet's D11 runs 2 to 4 list, plus A−/A+ on popup tools), then an automated re-check of all tools at 1366 and 1920, light and dark.
5. **Deploy:** only when Tim says. Then `wrangler deploy --name awsaj-math`, check the tracker version is unchanged, and send Tim a bundle so his laptop matches.

## STATUS UPDATE 3: deploy to Cloudflare automatically from this session

### Context
- Tim wants my updates to go live on https://awsaj-math.tjm-my-worker.workers.dev automatically, without him running `deploy-cloudflare.bat`.
- Today that's impossible: the Cloudflare sign-in exists only on his laptop.
- The secure key form couldn't be saved from this session (the session is too long), so Tim was told to add the key in the environment's settings himself.

### What Tim does once (about 3 minutes)
1. **Make the token.** In Cloudflare: My Profile → API Tokens → Create Token → template "Edit Cloudflare Workers".
   - Account Resources: his account only.
   - Zone Resources: none needed (the site is on workers.dev).
2. **Save it in claude.ai.** Open the cloud environment settings → Default environment → Network secrets → add:
   - host `api.cloudflare.com`
   - header `Authorization`, value `Bearer <token>`
3. **Start the next session.** A new session picks the key up right away. This long session may need a restart to see it. If that happens, a fresh session continues from this plan file and the handoff notes.

The new personal environment "awsajacademymath" also exists: api.cloudflare.com and the site host are allowed, and it is tied to this repo. Tim can put the key there instead of Default and start new sessions on it. That keeps the key away from his other projects. **This is the recommended place.**

### What I do after that, on every release
1. **Build.** Run the release offline as now:
   - `AWSAJ_OFFLINE=1 python3 publish_main.py -j 3 --no-push` onto `/home/user/main-wt` main;
   - all test gates must pass first.
2. **Mirror Tim's script.** Copy main-wt to a scratch folder, leaving out what `deploy-cloudflare.bat` leaves out:
   - `.git`, `.github`, `node_modules`, `*.bundle`, `*.lock`, `.gitignore`, `.assetsignore`, `deploy-cloudflare.bat`, `deploy-log.txt`.

   Also refuse any file over 25 MB, and stop if the count is over 19,000.
3. **Deploy.**
   - Get the account ID from `GET https://api.cloudflare.com/client/v4/accounts`; the proxy adds the key.
   - Run `npx wrangler@<pinned version> deploy --name awsaj-math --assets <copy> --compatibility-date <fixed>`, with a dummy `CLOUDFLARE_API_TOKEN`; the proxy swaps in the real one.
   - **The Worker name is hard-coded to `awsaj-math`. Never `awsaj-math-tracker-api`.**
4. **Check it went live.**
   - Look for "Deployed awsaj-math" and a Version ID.
   - Then `curl` the live home page and 3 changed lessons, and check they show the new content.
5. **Tell Tim in one line:** version ID, and what changed for teachers.
6. **Keep his laptop the source of truth.**
   - Still send a bundle of each release, for his laptop Claude to fast-forward his `main`.
   - Once the device bridge works, write it straight into his folder instead.
   - The live site is never ahead of what he's been sent.

### Queue for the next releases
- **Release 1** (sent as `release-1.bundle`): deploy it from here as soon as the key works, if Tim hasn't already run the .bat.
- **Release 2:**
  - `stranded-52.bundle` (No-pencil K and G2, `streams-p5` website remainder). I have its base `55d9ace1`; waiting for Tim to attach the file.
  - `lesson-fixes` (`c0fc8ff1`), plus meter/metre and liter/litre matching so US titles keep their links.
  - Then `tool-read` and `streams-p36` when their helpers report.
  - Full suites (`aplus` full, `fb2`, `besttools`, `pl1`, `tools_w*`), then build and deploy.
- **Then:** No-pencil G1 (redo), Group view, planner, Essential relabel, PD page, lesson tests Phase 4, UI button audit.

### Verification
- The first automatic deploy is checked three ways:
  - wrangler output;
  - the live pages;
  - Tim opens one PK lesson and sees the ✋ chip and the "Additional supports" tab.
- Check the tracker Worker was not touched: `GET` its version list before and after, and the version must be unchanged.

## STATUS UPDATE 2 (28 Nov, about 12:50 UTC, after a worker restart)

**Resume these immediately, in order:**
1. **Publish check.** The background publish of the 12 planned tools, the w3.css tap fix and the 15 Enrichment moves (task b7eidpedv) may have been cut off by the restart. Check main for the new tool files (`lessons/player/tk/` on main-wt, or the publish cache time). If it isn't complete, re-run `publish_main.py -j 3 --every 60 --every-min 10` in the background.
2. **Merge `guide-tabs`.** Guide = Teach; "Additional supports" deck tab with a count badge and the strip; classic folds supports. Its tests passed (828 / 0 plus the suites). Then run besttools, fb2, pl1 and aplus --quick on the combined drafts, then publish.
3. **No-pencil K–G2.** The Grade K cloud session started (branch `nopencil-k`). **The G1 and G2 `create_session` calls did not run because of the restart: launch them again**, with the same prompts as the K session but for G1 and G2:
   - source `nopencil-pk`; outcome branches `nopencil-g1` and `nopencil-g2`;
   - Tim's defaults: adult ✓ for points with no position; fingers and cards; child-facing prompts read aloud; pictures on word cards; per-lesson cards plus a link to `lessons/cards/master.html`, which the K session creates.
4. **Merge `nopencil-pk`.** Merge it after guide-tabs: guide-tabs already handles `.gnopencil` and the ✋ chip. Run the full suites, then publish. Send Tim the pilot screenshots.
5. **Still running in the cloud:**
   - `ui-audit`;
   - `streams-p4` (lesson tests; afterwards convert `unit3-k2` with `P4_CONVERT_K2.md`);
   - `streams-p5` (website remainder: unit panel, planner, Group view, Essential relabel, PD page, tracker, scans).

   Merge each as it lands.
6. **Claude Duet** (Tim drives it):
   - D1 (TEST hub);
   - D13 (Apps Script);
   - D14 (strand-test questions);
   - the PD style samples from `PD_HANDOFF.md`.

**Budget:** 73% at Tim's last reading. Ask again after this merge batch; hard stop at 88%.

## STATUS UPDATE (28 Nov, about 10:05 UTC): what is done, and the next steps

**Live on the site (935 lessons, 0 failed):**
- A+ is the default layout.
- All built tools are redesigned (waves 0 to 4).
- 3 new tools: base-ten blocks, fraction strips, counting mat.
- Pictures rounds 1 and 2 (0 real clips).
- Quick fixes: tray ➕, A−/A+ scales all text, no stray "=".
- Menu A with the Pathway switch and the 7 strand ladder pages.

**Finished on branches, waiting to merge (in this order, one merge at a time, combined tests, then publish):**
1. `planned-a`: barbuilder, doublenumberline, areamodel, zoomline. Already merged with drafts and tested in its session (1,985 / 0). PR #14 was opened by the session.
2. `planned-b`: arrowcards, countingstick, sharemat, partmat. Already merged with drafts.
3. `planned-c`: geoboard, paperfold, partition, matchline. Already merged with drafts; PR #16. It flags a bug on the base branch: a `w3.css` rule switches off taps on wave 2 pictures. Fix this in the merge.
4. `streams-p12`: Phase 1 coverage check and Phase 2 prerequisite chains. Read its report; Tim reviews `prereq_review.md` and coverage Leftovers; Duet D15 pre-reviews.
5. `unit3-k2`: K–G2 tests in the old format. Convert with `P4_CONVERT_K2.md` (from streams-p4) after streams-p4 lands.

**Still running:**
- `ui-audit` (cloud session): the button and visual audit of all tools and the player.
- `streams-p4` (cloud session): lesson tests, final run in progress.
- Claude Duet: D1 (TEST hub) and then D13/D14 (Apps Script, strand-test questions).

**Next jobs after the merges (Claude Code), in order:**
1. Merge `ui-audit` when it lands, then a final UI pass over the 12 new tools (they were built before the audit rules) and the menus.
2. Phase 3 strand tests: import Duet's D14 Sheet, check every answer, render paper, key and read-aloud, items.json. The test starts at PK (A2).
3. Phase 5 website remainder:
   - unit-page "Intervention stream for this unit" panel;
   - `build_intervention_units.py`;
   - planner by level only;
   - printable Group view per lesson;
   - Essential relabel (rename the pacing key `intervention` to `essential`; old key still readable);
   - PD pages from Duet's D7 Docs;
   - tracker refuses student fields;
   - site scans.
4. Phase 6: import Duet's Apps Script source into `apps-script/`, add Node tests on the SAMPLE fixtures, `config.example.json`, README.
5. Planned tools batch 2: the next most-used of the remaining 29, as budget allows.

**Budget:** Tim's last reading was 71%. Ask for a fresh reading after this merge batch. Hard stop at 88%.

## Context
Tim likes the new design and wants it to **replace** the old one. Still open:
- Tools: 25 of ~71 built tools redesigned; ~46 still to do; 41 of 44 planned tools not built.
- Button and visual quality is uneven across tools and the player UI (Tim's screenshot):
  - a stray "=" in the Picture counters header;
  - A−/A+ doesn't enlarge the header text ("How many?", "=");
  - faint icons, empty-looking buttons, a tiny "Tray" label.
- Picture counters: no way to add pictures to the tray. Fixed locally (➕ slot and picture chooser, browser-tested); its wave 2 test is still running.
- Menus (⚙ settings, ▾ menu, site lesson lists, My Teaching) are not redesigned yet.
- Pictures round 2 and models are in progress.
- Unit tests: only the place value pilot exists (8 tests plus a diagnostic, out of 119 units).

**Sheet answer for Tim:** the Student sheet and the sheet PDF are the same pages. The PDF is printed from the student sheet, so the two match. Slides are the separate one.

**Speed fix:** this one cloud machine (4 cores) is the bottleneck; that is why work went in sequence. Heavy work moves into **separate cloud sessions**, each with its own machine. This session stays the coordinator: merge, test, publish.

## Team

### A. Quick fixes (this session, now)
1. Picture counters:
   - publish the ➕ tray chooser once `tools_w2_test` passes;
   - the tray wraps or scrolls when the window is narrow, so every tray picture stays visible.
2. Kit header (`lessons/player/tk/tk.js` ~line 277, `tk.css`):
   - remove the stray "=" (shown when a big field is not first);
   - make A−/A+ (`ctx.setZoom`, CSS `--z`) scale **all** tool text: header labels, fields, bubbles and the picture.
3. Make A+ the default layout. Keep the classic layout under ⚙ as a fallback for now.

### B. Already running (merge and publish as each passes)
- Wave 3 tools: measures, shapes, fractions.
- Wave 4 tools: everything else built.
- New tools: base-ten blocks, fraction strips, counting mat.
- Pictures and models round 2: clips to 0, every model family, shared colours, the last weak pictures.

### C. New cloud sessions (each on its own machine, own branch, same test gates)
1. **UI visual audit and fix.** Starts after waves 3 and 4 merge, to avoid file clashes.
   - Screenshot every tool and all player and A+ chrome at 1160/1366/1920, light and dark.
   - Score every button against the rubric (`handoff/fable/RUBRIC.md`): icon weight and contrast, filled vs empty states, ≥56 px, labels readable on the board, consistent icon set, disabled states visible.
   - Fix in the shared kit/player CSS and icons first, then per tool.
   - Before/after contact sheets for Tim.
2. **Menus redesign.**
   - Mockups first (2–3 options) for ⚙ settings, ▾ menu, lesson lists and My Teaching. Tim picks.
   - Then build and test.
3. **Planned tools, batch 2 and later:** the 41 remaining, 6–8 per session, 3 sessions at a time, in the order of the best-tools usage report (`best_tools_report.py`). Each session builds, tests and flips the tool from planned to built in `tools_catalog.py`.
4. **Unit tests, the other strands.** Only after Tim answers: review the pilot first, or build all now. Same alignment gate (`render_test.py`, `lessons/tests/ALIGNMENT.md`).
5. **Optional:** best tools for the 214 Enrichment lessons.

### Rules for every helper
- Branch from the latest `drafts-w09`; never push to `main`.
- Never commit `lessons/index.json`.
- Commit trailer as usual.
- Tests that must pass: their own suite plus `tools_w*`, `besttools`, `pl1`, `aplus --quick`.
- Merges are serial in this session; no merge while a publish runs.

## Order
1. Now: A.1–A.3. Merge B items as they finish, one publish per merge batch.
2. After waves 3 and 4: C.1 (UI audit).
3. Now in parallel: C.2 (menus mockups) and C.3 (first 3 planned-tool sessions).
4. On Tim's answer: C.4 (unit tests).

## Verification
- Each branch passes the full tool, player and A+ test suites in a combined worktree before merge.
- `publish_main.py` gate reports 0 failed.
- Screenshots for Tim after each publish: tools, menus, before/after.

## Paused helpers (plan mode stopped them partway; their work is safe, uncommitted, in their worktrees)
Each has a written resume plan in `/root/.claude/plans/mutable-wondering-crown-agent-*.md`; resume each (SendMessage) instead of starting over:
- **Wave 3 tools:** 5 tools working (converter, jug, angle/protractor, ruler, scale/balance); 5 written but not yet loaded; 5 not started; no tests yet.
- **New tools:** base-ten blocks written (not yet opened in a browser). Fraction strips and the counting mat not started. Every lesson setup shape is already catalogued.
- **Pictures round 2:**
  - Clip causes fixed in source in 41 lessons. One reported clip was a measuring error, so the sweep tool was also corrected.
  - Audit found what to fix:
    - place-value colours don't match the tools;
    - green ones on base-ten pictures, black ten-frame counters;
    - scale pointers hiding numbers, "cm" labels colliding on rulers;
    - thin thermometers and number lines.
- **Wave 4 tools:** 9 of 12 written (dice, position, tally, line plot, rule table, function machine, factor pairs, sorter, bar chart); turns, volume, timer not started; no styles, loader or tests yet.

## Usage rate (measured, 52% → 64%)
- **Helper tokens:** 13 finished helper runs used about 4.37M tokens, from their own reports:

  | Run | Tokens |
  |---|---|
  | Best tools G1 | 411k |
  | Best tools G2 | 295k |
  | Best tools G3 | 400k |
  | Best tools G4 | 363k |
  | Best tools G5 | 303k |
  | Pictures round 1 | 441k |
  | Answer-line fix | 141k |
  | A+ gaps | 320k |
  | Wave 2 tools | 503k |
  | Session archive | 346k |
  | Wave 3 (partial) | 337k |
  | New tools (partial) | 277k |
  | Pictures round 2 (partial) | 229k |
  | Wave 4 (partial) | 304k |

  Total 4.67M helper tokens, plus this coordinating session.
- **12% ≈ $336.** So 1% ≈ 365k helper tokens including coordination, or about $77 per 1M helper tokens.
- **An average helper run (~335k tokens) costs about 0.9% (about $25).** A large one (500k) costs about 1.4%.
- **This session's own share is real:** every check-in re-reads a long conversation. To save, check in less often, merge in batches, and keep replies short.
- I'll re-measure after each merge batch, using Tim's meter reading against the helper totals.

## Budget (Tim: 64% now, was 52%; stop by 90%, so about 26% ≈ $730 left)
Each job's cost is estimated from the measured runs above: 1% ≈ $28 ≈ 365k helper tokens, including coordination.

| # | Job | Basis | Helper tokens | ≈ % | ≈ $ | Cumulative % |
|---|---|---|---|---|---|---|
| 1 | Quick fixes: tray, A−/A+ all text, stray "=", A+ default (this session) | small edits plus the w2/aplus tests | ~150k | 0.4 | 11 | 64.4 |
| 2 | Finish wave 3 tools (10 of 15 left, plus tests) | wave 2 took 503k; part done | ~450k | 1.2 | 34 | 65.6 |
| 3 | Finish wave 4 tools (3 tools, styles, tests) | about half done | ~350k | 1.0 | 27 | 66.6 |
| 4 | Finish the new tools (base-ten blocks, fraction strips, counting mat, tests) | about 1/3 done | ~450k | 1.2 | 34 | 67.8 |
| 5 | Finish pictures round 2 (7 families, re-render about 150 lessons, gate) | round 1 took 441k | ~450k | 1.2 | 34 | 69.0 |
| 6 | Merge, combined tests, publish (×4, this session) | coordination | ~300k | 0.8 | 23 | 69.8 |
| 7 | UI/button visual audit and fix, all tools and chrome | like wave 2 | ~600k | 1.6 | 46 | 71.4 |
| 8 | Menus: 2–3 mockup options, then build | like the A+ gaps plus mockups | ~600k | 1.6 | 46 | 73.0 |
| 9 | Planned tools, the next 12 most-used (3 helpers × 4 tools) | like the new tools: ~550k for 3 | ~1.8M | 4.9 | 138 | 77.9 |
| 10 | Unit tests, all other strands (111 units, 4 helpers) | best-tools runs were ~350k per grade | ~1.6M | 4.4 | 123 | 82.3 |
| 11 | Merge, test, publish for 7–10 (this session) | coordination | ~500k | 1.4 | 38 | 83.7 |
| | **Total** | | **~7.3M** | **~20%** | **~$560** | **~84%** |

Margin left: about 4–6% (about $110–170) before the 88% hard stop, for retries and fixes.

Not covered by this budget:

| Job | ≈ % | ≈ $ |
|---|---|---|
| The other ~26 planned tools | 7 | 200 |
| Best tools for 214 Enrichment lessons | 3 | 85 |

How I'll keep it accurate:
- Each helper's actual tokens are logged when it reports.
- After each merge batch I'll ask Tim for his meter reading and re-fit the $/% rate.
- If the real rate is worse than planned, the bottom rows are cut, in this order: 10, then 9, then 8.
- Run at most 3–4 helpers at a time; heavy rendering goes in separate cloud sessions.
- This session checks in less often, merges in batches and keeps replies short.
- Hard stop at 88%.
