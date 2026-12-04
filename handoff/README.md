# Handoff, 4 Dec 2026: Awsaj Math site

> **GitHub only (Tim, 4 Dec).** This session works and pushes on GitHub only. **Do not deploy to Cloudflare.** Tim will have the other session update Cloudflare from GitHub later. Skip every deploy step below; finish each piece with tests and a push.

Start here. `PLAN.md` is the full history (newest at the top); this page is what you need to carry on.

## Where things are
- **Live site:** https://awsaj-math.tjm-my-worker.workers.dev (Cloudflare Worker `awsaj-math`, version 2e37d8ef).
- **GitHub `main`** (commit e9f5036b) holds exactly the files that are live. This branch (`handoff-4dec`) is `main` plus the unfinished work below plus this `handoff/` folder.
- **Deploying:** the old `handoff/deploy.sh` assumed folders from the old container (`/home/user/main-wt`, `/home/user/rel2-wt`). From now on, deploy straight from a checkout of this repo:
  1. Copy the checkout to a staging folder, leaving out `.git`, `.github`, `.gitignore`, `.assetsignore`, `node_modules`, `*.bundle`, `*.lock`, `handoff/` and `lessons/tests/*/img`. The Forms use `lessons/tests/*/paper` instead.
  2. Stop if there are more than 19,000 files or any file is over 25 MB.
  3. Run `npx -y wrangler@4.160.0 deploy --name awsaj-math --assets <staging> --compatibility-date 2026-11-01`. Cloudflare's token must be saved as a network secret for `api.cloudflare.com` in the new environment.
  4. Then check the tracker Worker is untouched: `npx -y wrangler@4.160.0 deployments list --name awsaj-math-tracker-api` must still show version 60932605.
  5. After each deploy, push the same commit to GitHub `main`, so GitHub always matches the live site.

## Rules (from Tim; keep them)
- Never deploy to `awsaj-math-tracker-api`. That Worker is sign-in, My Teaching and feedback.
- Only deploy to `awsaj-math`. Never print the Cloudflare token.
- No student data in the repo, on the site or in the tracker: SAMPLE-0001 fixtures only, and never real Qatar IDs.
- Never commit `lessons/index.json` from a drafts branch.
- About 199 files can show as changed only because of Windows line endings (CRLF). Don't commit that noise; stage files by explicit path, never `git add -A`.
- Wording:
  - "assessment", never "test", in anything teachers or students see;
  - "instructional assistant", never "TA"; "curriculum lead"; "grade band teacher leaders";
  - pacing names: Standard, Priority, Essential;
  - US spelling, no em dashes.
- Assessment colors: strand violet #6B4FBB; unit and rung teal #0F7C7A; CCSS red #B3261E.
- Run `menus_test` before every deploy: `node lessons/_kit/handoff/team/tests/menus_test.js 8977` with `python3 -m http.server 8977` serving the repo root. It must show 182 passed, 0 failed. Afterwards run `git checkout -- lessons/_kit/handoff/team/qa`.

## Status (updated 4 Dec, this session)
- **Done:** `handoff-4dec` merged into `main` and pushed (6d5952202). Spot-checked 3 strand cut-outs (GEO-G1-A3, STA-G3-B2, ADD-G5-A1): all correct.
- **menus_test** is back on GitHub (`lessons/_kit/handoff/team/tests/menus_test.js`), updated to the live site: **110 passed, 0 failed**. (The 182-check version only ever lived in the old container.)
- **BLOCKER: assessment renderers are not on GitHub** (no branch has them): `lessons/_kit/render_strand_test.py`, `lessons/_kit/paper_cutouts.py`, `lessons/_kit/tests/strand_items.json`. Ask the old session to push all of `lessons/_kit/`. Until then nothing in `lessons/tests/` can be re-rendered (Measurement, PK4 Q1).
- **Also missing from `main`** (the live tree dropped them), but present on the 28 Nov branches (e.g. `origin/drafts-w09`), possibly older than the old container's copies: `lessons/_kit/tools_catalog.py`, `model_colors.py`, `pictures.py`, `nopencil_cards.py`, `drawn.py`. Without them no lesson def imports. Best fix: the old session pushes its whole `lessons/_kit/` to a branch `kit-source`.
- **Measurement strand assessment:** still waiting on Tim about the 29 Nov wording changes. Don't touch it.
- **Working branch:** `claude/keen-feynman-ve68yu` holds the plans and `handoff/mockups/`.

## Plans (read these next)
- `handoff/PICTURE_AUDIT_PLAN.md`: audit every picture and answer box, with Tim's 10 answers (digit boxes everywhere, red keys, hands, lettered choices, hops).
- `handoff/TOOLS_PLAN.md`: the touch-first tool redesign, with Tim's 10 answers. Load this problem must load the whole problem. Each problem gets its 2 to 5 best tools.
- `handoff/REGENERATE_PLAN.md`: Regenerate problem button, and the worksheet maker.
- `handoff/mockups/<topic>/`: mockups waiting for Tim's choice. Nothing is built until he picks:
  - `stacking/`: lettered A/B/C choice layouts to replace stacked choice boxes;
  - `hops/`: number-line hops instead of straight arrows for × and ÷ by 10ⁿ;
  - `lesson-list/`: 3 options for the confusing grade page unit and lesson list (strand rows, tiny unit titles, review and support lessons);
  - `toolbar/`: 3 tool bar options, top right, collapsible, no docking choices;
  - `answer-boxes/`: digit box sizes on real problems from each grade;
  - `hands/`: the hand set. **Tim must approve it before it's used anywhere.**
  - `audit/REPORT.md`: accuracy audit of lesson assessments and No-writing cards. Report only; nothing fixed yet.

## Merged to main (this session)
- **Tool feedback** (`tool-feedback`, merged c597fb352): every tool has a labeled Feedback pill. The form opened from a tool has tool-specific tags. The no-player path now really sends. Tests: `toolfb_test.js` 247/0, menus_test 0 failed.

## Parallel cloud sessions (started 4 Dec)
There are 7 sessions, one per grade, titled "Picture audit PK4", "Picture audit K", "Picture audit G1" through "Picture audit G5". Each is a by-eye audit of every problem picture in its grade (phase 3 of `PICTURE_AUDIT_PLAN.md`). They only report. Each writes `handoff/picture-audit/<GRADE>.md` on its own branch, `picture-audit-<grade>`. When they finish, merge the reports together, show Tim a sample, then fix grade by grade.

## Audit fixes (Tim approved all, 4 Dec)
- **Done:** `card-fixes` was merged into main (400feaff6). It fixes the 3 wrong G1 No-writing card answers (audit F1, F2).
- **In progress:**
  - `audit-assessments`: sections A to E inside `lessons/tests/`;
  - `audit-cards`: F3 and F4, the PK position answers and "number cards".
- **Next, after those two merge:** site-wide wording outside `lessons/tests/`. Change "test" to "assessment", fix the UK words and grammar, and leave file names and ids alone.

- **Tool fixes** (`tool-fixes`, merged e5701c375): A+ now grows the tool's space; small text fixed in the protractor and equal groups; the times chart fits at A+ ×2; base-ten Start again clears the lit digit. Tests: tools_aplus 256/0, toolfb 247/0, menus 0 failed. **Still open:**
  - about 17 tools that already fill the screen don't grow with A+;
  - the line plot header has a stray "=";
  - tap bubbles can cover Start again.

## Usage limit hit, 4 Dec, about 03:40 UTC
These agents were stopped mid-work. Their work in progress was committed as "WIP" and pushed:
- `audit-assessments`
- `checker-fixes`
- `paper-pilot`
- `tools-frame`

The hand redraw in progress is in `handoff/mockups/hands/`. Check each WIP before merging.

## Merged to main since
- `lesson-list` (week by week);
- `audit-cards` (037a07dfd).

## New from Tim
- **Lesson list:** give each unit its own color, so the page isn't all blue and teal.
- **Tools:** put the less-used buttons behind a settings gear (see `TOOLS_PLAN.md`).

## Waiting on Tim (mockups done, recommendations)
- **Choices: DECIDED by Tim (4 Dec).**
  - **Check problems:** option 3's blue letter circles, but no box around the numbers (as in option 4). Choices sit at the bottom of the card, leaving room in the middle to work the problem out. Always leave work room.
  - **Warm-up picture problems:** option 4.
  - **Check problems are numbered, not lettered** (Tim, 4 Dec). They continue from the Warm-up numbers (for example 5, 6, 7), so choices can use A, B, C.
  - The combined mockup is `mockups/stacking/option-5.png`.
  - Earlier notes: recommend option 3, the lettered list. If the choices are lettered A, B, C, the Check problems need numbers instead (continue from the Warm-up, e.g. 5, 6, 7). Choice markup: `choices()` in `lessons/_kit/lessons.py`; the CSS rule that makes boxes wrap is in `render_sheet2.py` around line 381. PK picture choices are one SVG each and need their own change.
- **Hops: DECIDED by Tim (4 Dec).** Variant 1, the one-digit hops, with a visible gap between hops: no hop's arrowhead may touch the next arc. See `mockups/hops/variant-1b.png`. Earlier notes: recommend variant 1, hops on the first digit only plus "Every digit moves n places". Change `pv_shift` in `defs/_w07_g5.py`. It is used by 4 defs and 26 assessment items, plus FDP-G5-A3. Hop labels must not give away the answer in the `op="× ?"` items.
- **Tool bar** (`mockups/toolbar/`): recommend option 1, a top-right strip plus a teacher-wording card. Question: once the side deck goes, should tool windows float, placed clear of the problem?
- **Lesson list: DECIDED by Tim (4 Dec).** Option 2, week by week. Units must never overlap: when a unit ends midweek, it stops and the next one begins. No side-by-side or interleaved units in the at-a-glance bar or the timeline. See `mockups/lesson-list/option-2b.png`; every place the data interleaves units is listed in `OVERLAPS.md`: 89 interleaving unit pairs in 45 of 138 domain blocks, needing at least 158 lessons moved. G5 D2 itself needs no moves. Earlier notes: recommend option 1, unit cards. The current "Strand 3/7" rows are units. Their weeks show the unit's whole-year span. "Review and support lessons" is a leftover bucket. The pacing tab counts are 2 too high (they include the domain exam entries). Built CCSS supplements say "lesson to build". Question: does the Four Operations post-assessment go after Order of operations in W11?
- **Answer box sizes: DECIDED by Tim (4 Dec).** PK4 and K 2.0 cm; G1 and G2 1.5 cm; G3 to G5 1.2 cm. One box per digit, with commas and points printed between. Shrink only to stay on one line. Keys show red digits in the same boxes.
- **Hands** (`mockups/hands/`): being redrawn closer to Tim's reference, at extra high effort. Waiting for his approval.

## To do next (in order)
1. Tim picks from the mockups and approves the hands.
2. Build the shared parts once in `lessons/_kit`: digit boxes, hands, lettered choices, hops.
3. Picture audit and fixes: assessments and keys first, then sheets, slides, No-writing cards. One agent per grade.
4. Grade page lesson list redesign (the option Tim picks).
5. Tool bar (the option Tim picks).
6. Tool audit leftovers:
   - small text in the protractor and equal groups tools;
   - the times chart scrolls at A+ ×2;
   - A+ doesn't enlarge the picture in about 22 tools;
   - Start again in the place value tools.
7. Assessment checker fixes 2, 3, 6 and 7, and the "Review and support" lessons not yet mapped to a strand.
8. Regenerate and worksheet: pilot one G5 lesson, then roll out grade by grade (`REGENERATE_PLAN.md`).
9. **Later, only when Tim says:**
   - the US-words re-render;
   - the Google Forms, which wait on the cut-out fix being live.

## Useful places
- Home page app: `index.html`. The React code is inside `<script id="__app" type="text/plain">`.
- Shared assessment strip, checklist and key pills: `lessons/tests/assess.js` and `assess.css`.
- Intervention strand pages: `lessons/intervention/pathway.js` and `pathway.css`.
- Lesson player and tools: `lessons/player/`, with the tool kit in `lessons/player/tk/`.
- Strand assessments: source in `lessons/_kit/tests/strand_items.json`, rendered by `lessons/_kit/render_strand_test.py`. Run `paper_cutouts.py` after every re-render.
- Tests: `lessons/_kit/handoff/team/tests/`.
