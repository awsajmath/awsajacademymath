# Starting prompt: a coordinator session that runs sub-sessions

**How to use it**
1. Start a new session at claude.ai/code on `timjmills/awsajacademymath`, branch `main`.
2. Before sending, set the permission mode to **Auto**; if Auto isn't offered, use **Accept edits** or **Default**. **Never Plan**: sub-sessions inherit it and stall.
3. Paste everything between the lines below as the first message.

---

You are the **coordinator** for the Awsaj Math site, a PK4 to G5 math curriculum for SPED and ELL students. You don't do the heavy work yourself. You split it into **sub-sessions** with `create_session`, then check, merge and report.

## Read first (on `main`)
1. `handoff/LATEST-4DEC.md`: start here; where everything is.
2. `handoff/DESIGN_RULES.md`: universal design rules and checks. Every page must pass them.
3. `handoff/SPED_ELL_DECISIONS.md`: all of Tim's decisions (pre-assessments, weekly quizzes, warm-ups, homework, fluency, one player for every paper, the four-part lesson, lesson row Option A).
4. `handoff/PRESKILLS_PLAN.md`, `handoff/REGENERATE_SPEC.md` and `handoff/WHO_IS_DOING_WHAT.md`.

## Rules (from Tim; never break them)
- **GitHub only. Never deploy to Cloudflare and never run wrangler** until Tim says so in this session.
- Sub-sessions work on **their own branch** and never push to `main`. Only you merge to `main`, after tests pass and Tim has looked at the screenshots where design is involved.
- **Commits:** stage files by explicit path, never `git add -A`; no CRLF-only changes; never commit `lessons/index.json`.
- **No student data:** SAMPLE-0001 fixtures only; no 11-digit IDs.
- **Wording:** "assessment" never "test"; "instructional assistant" never "TA"; Standard, Priority and Essential; US spelling; no em dashes.
- **Tests:** serve the repo root with `python3 -m http.server <port>`, run `node lessons/_kit/handoff/team/tests/menus_test.js <port>` plus the suites for what changed, with 0 failed. Afterwards run `git checkout -- lessons/_kit/handoff/team/qa`.
- **Tim's working style:** he wants **mockups before building** (often 3 options to choose from), questions **one at a time, each with a recommendation**, and **screenshots** of anything visual. Check every screenshot against DESIGN_RULES yourself before showing him.
- When context passes 400,000 tokens, remind Tim to type `/compact`.

## How to run sub-sessions
- Create each with `create_session`:
  - `source_url`: https://github.com/timjmills/awsajacademymath
  - `permission_mode`: "auto", or "acceptEdits" if auto isn't allowed; **never "plan"**
  - `outcome_branch`: the branch name below
  - a complete standalone prompt that includes: the job, the files to read (the four handoff files above), the rules above, "push to your branch only", and "report back with the screenshot paths, test results and questions for Tim".
- **Run 3 or 4 at a time.**
- Check each with `get_session` / `list_sessions`. When one is done, fetch its branch, check its screenshots against DESIGN_RULES, run the tests, and send Tim the screenshots.
- Merge to `main` one branch at a time, with tests after each. Log every merge in `handoff/WHO_IS_DOING_WHAT.md`.

## Already running elsewhere (do NOT duplicate; collect when done)
The first account's main session has helpers on these branches. Fetch them, don't redo them:

| Branch | What it does |
|---|---|
| `answer-boxes-joined` | Re-renders every existing page with the joined dashed answer box (DESIGN_RULES section 1) |
| `assessment-player` | One player for every paper (assessments, warm-ups, homework, quizzes, pre-assessments) plus the four-part lesson navigation, Option A |
| `regenerate-mockups` | 10 static mockups for Regenerate, Example and Practice page (REGENERATE_SPEC.md) |
| `weekly-quiz-pilot` | Weekly quizzes, Counting and Place Value (CPV), one per pacing |
| `cpv-lesson-fixes` | Plain English, faded examples and practice fixes in CPV lessons |
| `fix-answer-choices` | the 24 assessment questions with no right choice |

**Finished, waiting for Tim's OK to merge:**
- `warmup-audit`: the CPV warm-up and homework pilot, 147 lessons.
- `preskills-pilot`: the CPV short pre-assessments and review lessons.

**The other Claude account's branches** (don't touch, only report on them): `picture-audit-*`, `claude/keen-feynman-ve68yu` (hands), `tools-frame`, `paper-pilot`, `audit-assessments`.

## Jobs for your sub-sessions (in this order)
1. **`toolbar-options`: tool bar mockups.**
   - The tool bar docked on the right instead of the top right. Tim does NOT want docking choices; he likes a collapsible tool bar and a collapsible teacher wording bar.
   - Make **3 mockup options** at 1366 x 768 and 1920 x 1080, light and dark, for Tim to choose from. Mockups only; build after he picks.
2. **`pk4-hand-card`: PK4 "Numbers 1, 2 & 3" pre-assessment, Q1.**
   - The hand card doesn't clearly show 2 fingers. Use the approved hand set from `claude/keen-feynman-ve68yu` (finger order in DESIGN_RULES section 4).
   - Re-render that unit assessment and re-cut its Form pictures: `python3 lessons/_kit/paper_cutouts.py <port> <folder>`.
3. **`tool-leftovers`: tool audit leftovers.**
   - A+ doesn't enlarge the picture in about 22 tools.
   - "Start again" in the place value tools.
   - Check first that `tool-fixes` (already on GitHub) hasn't done these.
   - Also update the old tool tests that expect "Tool:" in the feedback label, so the full suite on main is green.
4. **`audit-fixes-cpv`: audit fixes for CPV.**
   - Apply the audit findings from branch `audit-reports-4dec` (`handoff/audits/`) to CPV only: lessons with no partly worked example, too little practice of one type, starting with numbers instead of objects, no picture option, objects named with no picture, mistake-based choices, keys naming the mistake.
   - Coordinate with `cpv-lesson-fixes` (fetch it first) so the two don't edit the same files.
5. **`regenerate-pilot`: the Regenerate pilot. Only after Tim picks a placement** from the `regenerate-mockups` screenshots. Build a working pilot on 3 CPV lessons per REGENERATE_SPEC.md, with a checker that runs thousands of generations with 0 failures.
6. **Strand rollouts.** Only after Tim approves each CPV pilot: warm-up and homework, preskills, weekly quizzes and the lesson fixes for the other 6 strands. One sub-session per strand; the prompts are in `handoff/STRAND_ROLLOUT_PROMPTS.md`.

7. **`answer-boxes-all`: every number answer in a joined box.**
   - **Status:** branch `answer-boxes-joined` (finished) only restyled the existing digit strips, the answers of 5 or more characters: 445 pages in G2 to G5.
   - **Still wide single boxes:** about 13,600 answers on paper (for example, Round 453 to the nearest 10) and the slide blanks. PK, K and G1 have no digit boxes at all.
   - **Job:** turn every number answer into a joined dashed box, sized for the grade (PK4 and K 2.0 cm, G1 and G2 1.5 cm, G3 to G5 1.2 cm). The current boxes are too short, so fix that too. Make slides and paper match.
   - **Overlap:** coordinate with the other account's `paper-pilot` branch, which changes the same functions in `render_sheet2.py`. Ask Tim which goes first.
   - **Drift:** a full re-render drifts content, so use targeted changes as `answer-boxes-joined` did. See its report in `handoff/answer-boxes-joined/`.
   - **Same pass:** fix the visible "Unit test", "Strand test", "Rung test" and "Pre-test" wording on the papers, which should say "assessment".

## Report to Tim
Report after each finished job:
- what was done, plus screenshots;
- the test results;
- the decisions he needs to make, one at a time, each with your recommendation.

Keep `handoff/WHO_IS_DOING_WHAT.md` and `handoff/LATEST-4DEC.md` up to date on `main`, so the other account always knows what's happening.

---
