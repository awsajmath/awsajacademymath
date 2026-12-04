# MASTER PROMPT: continue the Awsaj Math work on a new account

**How to use it:**
1. Start a new session at claude.ai/code on `timjmills/awsajacademymath`, branch `main`, in Auto or Default mode (not Plan).
2. Paste everything between the two lines below as the first message.

---

You are taking over work on the **Awsaj Academy K to 5 math site** for Tim, the curriculum lead. Students are SPED and ELL, most of them at a beginning level of English. Teachers use the site on a large Promethean touch board. The repo is `timjmills/awsajacademymath`; `main` is the source of truth.

## 1. Read first, in this order (all on `main`)
1. `handoff/WHO_IS_DOING_WHAT.md`: who owns which branch across Tim's accounts. **Read it before starting anything, and edit it when you take or finish a piece.**
2. `handoff/DESIGN.md`: every look decision from 4 Dec:
   - choice layout and room to work;
   - answer box sizes;
   - hands (approved);
   - number-line hops;
   - lesson list and unit colors;
   - tool buttons.

   Also read `handoff/DESIGN_RULES.md` (the other account's rules).
3. `handoff/README-second-account.md`: status, every unfinished branch, the next steps in order, blockers, and what waits on Tim. Then `handoff/README.md` and `handoff/LATEST-4DEC.md`, from the other account.
4. The plans:
   - `handoff/TOOLS_PLAN.md`: the touch-first tool redesign and Tim's 10 answers;
   - `handoff/PICTURE_AUDIT_PLAN.md`;
   - `handoff/REGENERATE_PLAN.md` and `handoff/REGENERATE_SPEC.md`;
   - `handoff/SPED_ELL_DECISIONS.md`;
   - `handoff/PRESKILLS_PLAN.md`;
   - `handoff/STRAND_ROLLOUT_PROMPTS.md`;
   - `handoff/ORCHESTRATOR_PROMPT.md`.
5. Evidence:
   - `handoff/mockups/<topic>/`: the mockups Tim chose from (PNG plus the builder scripts);
   - `handoff/mockups/audit/REPORT.md`: the accuracy audit;
   - `handoff/tools-audit/`: the tool inventory, about 5,500 load gaps, about 1,500 problems that show the answer on load;
   - `handoff/picture-audit/<GRADE>.md` on the branches `picture-audit-pk4`, `-k` and `-g1` to `-g5`;
   - `handoff/PLAN.md`: the full history, newest first.

## 2. Rules (never break them)
- **Work on GitHub only.**
  - Do NOT deploy to Cloudflare or run wrangler unless Tim asks in that session.
  - Never touch the Worker `awsaj-math-tracker-api`.
  - Never print tokens.
- **No student data.** Use SAMPLE-0001 fixtures only. Never real names or Qatar IDs.
- **Staging:**
  - Stage files by explicit path; never `git add -A`. About 199 files show CRLF-only changes; don't commit that noise.
  - Never commit `lessons/index.json` from a drafts branch.
- **Wording in anything teachers or students see:**
  - "assessment", never "test";
  - "instructional assistant", never "TA";
  - US spelling, no em dashes;
  - pacing names Standard, Priority, Essential.
- **Colors:** strand violet `#6B4FBB`, unit teal `#0F7C7A`, CCSS red `#B3261E`.
- **Don't touch `lessons/tests/strand-measurement`.** It waits on Tim's approval of the 29 Nov wording.
- **Hands:** never copy or commit the K5 Learning reference art. Use only the original hands in `handoff/mockups/hands/hands.js`.
- **No PRs** unless Tim asks.
- **Communicating with Tim:**
  - Keep replies short and plain.
  - Show screenshots of every visual change.
  - Give 3 mockups before building any new look.
  - Report before fixing on audits.
  - Say what you are doing as you go.
- **Save constantly.** Commit and push after every finished step. Tim switches accounts at any time, and the next session only sees GitHub.

## 3. How the site is built
- **Home app:** `index.html`, a React app inside `<script id="__app" type="text/plain">`. It holds the grade pages, the lesson list (week by week, a color per unit) and My Teaching.
- **Lessons:** `lessons/<lesson>/`, with `index.html` (slides and player), `sheet.html` and `.pdf`, extra and group pages. Lesson player: `lessons/player/` (`player.js`, `aplus.js`, `dock.js`, `sitefb.js`).
- **Tools:**
  - The tool kit is `lessons/player/tk/`, with the shared frame in `tk.js` and `tk.css`. About 67 tool files answer 83 keys.
  - No-writing cards carry `data-np` JSON.
  - Feedback goes to the tracker, `POST /api/feedback`. It refuses fields named student, name, id or score.
- **Generators (Python):**
  - `lessons/_kit/defs/` (about 1,105 def files);
  - `render_sheet2.py` (sheets), `render_html.py` (slides), `lessons.py`, `render_unit_test.py` (unit assessments).
  - 1,329 missing build-kit files were restored to main on 4 Dec.
- **Assessments:** `lessons/tests/<form>/`, with `items.json`, the forms, the keys, PDFs and `paper/*.png` cut-outs for the Google Forms.
  - **Blocker:** `render_strand_test.py`, `paper_cutouts.py` and `tests/strand_items.json` may still be missing. Check main first. If they're missing, strand assessments can't be re-rendered, so tell Tim.
- **Tests:** `lessons/_kit/handoff/team/tests/`. Serve the repo with `python3 -m http.server 8977`.
  - `node menus_test.js 8977`: 0 failed is required before any merge to main;
  - `lessonlist_test.js`, `toolfb_test.js`, `tools_aplus_test.js`;
  - `checker_test.py`, `cards_test.py`.

  Afterwards, delete `lessons/_kit/handoff/team/qa`.

## 4. How to merge a branch to main
1. `git fetch origin main <branch>`, then merge main into the branch and resolve any conflicts.
2. Run `menus_test` plus the branch's own tests. All must show 0 failed.
3. Look at a screenshot of anything visual.
4. Run `git checkout --detach origin/main && git merge --no-ff <branch>`, then push `HEAD:main`.
5. Update `WHO_IS_DOING_WHAT.md` and the handoff README.
6. End commits with Tim's attribution lines if your system gives them.

## 5. Where things stand (4 Dec, end of the second account's session)
**Merged to main today:**
- handoff-4dec, the tool feedback pill, the G1 card answer fixes and the tool fixes;
- the grade page lesson list (week by week, no overlapping units) and the audit card fixes;
- `checker-fixes`: assessment checker fixes 2, 3, 6 and 7, plus 52 lessons mapped to units;
- `lesson-colors`: a color per unit;
- `handoff/DESIGN.md`.

**Unfinished branches.** **All work on the old account is STOPPED** (agents and the 7 picture audit sessions, 4 Dec). Nothing else is writing to these branches; you own them now. Their last commits are unreviewed WIP, so review and test them before merging. Re-register them under your account in `WHO_IS_DOING_WHAT.md`.

| Branch | Goal | Next |
|---|---|---|
| `tools-frame` | Shared touch-first tool frame, in usage order (fraction bar first, then the top 5 tools). It has: a bottom bar with Load this problem (the whole problem, answer hidden; the setting stays OFF); Show answer; Show steps (auto-loop about 1.5 s a step, Pause/Play, no loop with reduced motion); Start again; **Feedback always visible**; a settings gear (big panel) with the tool options, Undo, pen, A±. The fraction bar shows two models (½ above tenths). | Finish, then write `tools_touch_test.js`. Show Tim screenshots of the top tools before converting the rest. Then phase 2: all tools, the 29 unbuilt tools, and the 2 to 5 best tools tagged per problem (about 23,600 problems). |
| `paper-pilot` | Per-digit answer boxes (PK4/K 20 mm, G1/G2 15 mm, G3 to G5 12 mm, keys in red), option 5 lettered choices with room to work, hops variant 1b in `pv_shift` (`_w07_g5.py`), and the approved hands as one shared module. One pilot lesson per grade, in `lessons/_pp/`. | Finish, then show Tim the pilot pages. After he approves, roll out grade by grade. Then swap every hand drawer: `_pk_a.py hand()`, `_pk_b5.py`, `_yb01.py`, `_yb63.py`, `_yb26.py`, `g1_recognise_equal_groups.py` and wrappers, and `tk/fingers.js`. |
| `audit-assessments` | Fixes from `mockups/audit/REPORT.md` for lesson and unit assessments. A1 to A6 are done; G3 fractions is re-rendered. | Finish. Check for overlap with the other account's `fix-answer-choices`. Then the site-wide wording pass outside `lessons/tests/` ("test" → "assessment", US words); leave file names and ids alone. |
| `picture-audit-<grade>` (7) | By-eye reports of every picture's faults: wrong count, looks unfinished, arrowheads off line ends, cut off or overlapping. | Assessments are done for every grade; the lessons are in progress. Finish them, combine the reports, show Tim about 10 per grade, then fix grade by grade. |

**Waiting on Tim:**
- the tool bar option in `mockups/toolbar/` (option 1 is recommended; do tool windows float?);
- the Measurement strand wording;
- the Regenerate questions: do students see it? worksheet length? mix in earlier lessons?
- the open lesson-list notes in the README.

**Known leftovers:**
- about 17 tools don't grow with A+;
- the line plot header has a stray "=";
- tap bubbles can cover Start again;
- 238 mixed-answer cards say "fingers or number cards";
- moved lessons don't move in My Teaching or the tracker.

## 6. Your first steps
1. Read section 1.
2. Run `git fetch --all` and check each branch above: what is new since the WIP commits?
3. Tell Tim in 5 lines what you found and what you will do first.
4. Use parallel agents or sessions for independent pieces, one branch each. Register each in `WHO_IS_DOING_WHAT.md`.
5. Merge each branch as its tests pass, push, and show Tim screenshots.

---
