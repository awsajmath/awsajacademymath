> **Latest (31 Dec): read `handoff/WHERE_WE_ARE.md` first.** This page is from 4 December. Its deploy steps are out of date: a merge to `main` publishes both sites by itself.

# Handoff, 4 Dec 2026: Awsaj Math site

> **GitHub only (Tim, 4 Dec).** This session works and pushes on GitHub only. **Do not deploy to Cloudflare.** Tim will have the other session update Cloudflare from GitHub later. Skip every deploy step below; finish each piece with tests and a push.

Start here. `PLAN.md` is the full history (newest at the top); this page is what you need to carry on.

## Where things are
- **Live site:** https://awsaj-math.tjm-my-worker.workers.dev (Cloudflare Worker `awsaj-math`, version 2e37d8ef).
- **GitHub `main`** (commit e9f5036b) holds exactly the files that are live. This branch (`handoff-4dec`) is `main` plus the unfinished work below plus this `handoff/` folder.
- **Deploying:** the old `handoff/deploy.sh` assumed folders from the old container (`/home/user/main-wt`, `/home/user/rel2-wt`). From now on, deploy straight from a checkout of this repo:
  1. Run `python3 lessons/_kit/publish.py --check` (both hosts' limits), then `python3 lessons/_kit/publish.py --stage <staging>`. The one exclude list is in `publish.py` (it also writes `_config.yml` for GitHub Pages and `.assetsignore`). The Form cut-outs (`lessons/tests/*/paper`) are not deployed: the Forms load them from raw.githubusercontent.com.
  2. `--check` stops at more than 19,000 files, any file over 25 MiB, or more than 1 GB for GitHub Pages.
  3. Run `npx -y wrangler@4.160.0 deploy --name awsaj-math --assets <staging> --compatibility-date 2026-11-01`. Cloudflare's token must be saved as a network secret for `api.cloudflare.com` in the new environment.
  4. Then check the tracker Worker is untouched: `npx -y wrangler@4.160.0 deployments list --name awsaj-math-tracker-api` must still show version 60932605.
  5. After each deploy, push the same commit to GitHub `main`, so GitHub always matches the live site.

## Design rules
**Every page follows `handoff/DESIGN_RULES.md`** (universal design rules and checks, 4 Dec).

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

## Unfinished work already on this branch (check, then deploy)
1. **Strand assessment Form pictures were wrong.**
   - Strand assessments number each grade section from 1, but the paper numbers questions 1 to 21 straight through. So 252 of the 294 question cut-outs showed the wrong question; Form A Q21 showed Q3.
   - Fixed in `lessons/_kit/paper_cutouts.js`, and all strand folders except Measurement were re-cut.
   - **This must be live before the Google Forms are built.**
2. **Arrows on the ÷/× 10ⁿ place value chart** (`pv_shift` in `lessons/_kit/defs/_w07_g5.py`): each line now runs into its arrowhead. The Fractions, Decimals and Percentages strand assessment was re-rendered and re-cut; it was checked by eye and looks right.
3. **Measurement strand assessment: left out on purpose.** The old container had wording changes from 29 Nov that Tim never approved, for example "Circle the container with the greater capacity" becoming "Choose the container that holds more". Ask Tim. Then:
   - re-render: `python3 lessons/_kit/render_strand_test.py measurement`;
   - re-cut: `python3 lessons/_kit/paper_cutouts.py 8977 strand-measurement`.

   Its live cut-outs still have the numbering bug.

Next steps:
- Spot-check 3 cut-outs from different grades.
- Run menus_test, deploy, and push to `main`.

## To do next (Tim's list, newest first)
1. **Tool bar:** it docked on the right instead of the top right. Tim doesn't want docking choices, but likes a collapsible tool bar and teacher-wording bar. **Give him 3 mockup options first.**
2. **Audit for accuracy:** every lesson assessment and every No-writing support card. Report the problems found before fixing.
3. **PK4 "Numbers 1, 2 & 3" pre-assessment Q1:** the hand card ("Circle the cards that show 2") doesn't clearly show 2 fingers. Redraw it and re-render that unit assessment.
4. **Tool audit leftovers:**
   - small text in the protractor and equal groups tools;
   - the times chart scrolls at A+ ×2;
   - A+ doesn't enlarge the picture in about 22 tools;
   - Start again in the place value tools.
5. **Assessment checker fixes 2, 3, 6 and 7**, and the "Review and support" lessons not yet mapped to a strand.
6. **Later, only when Tim says:**
   - Regenerate / "more like this";
   - the US-words re-render (on hold: re-rendering drifts content);
   - the Google Forms, which Tim builds with Cowork from `handoff/COWORK_FORMS_PROMPT.md` after fix 1 is live.

## Useful places
- Home page app: `index.html`. The React code is inside `<script id="__app" type="text/plain">`.
- Shared assessment strip, checklist and key pills: `lessons/tests/assess.js` and `assess.css`.
- Intervention strand pages: `lessons/intervention/pathway.js` and `pathway.css`.
- Lesson player and tools: `lessons/player/`, with the tool kit in `lessons/player/tk/`.
- Strand assessments: source in `lessons/_kit/tests/strand_items.json`, rendered by `lessons/_kit/render_strand_test.py`. Run `paper_cutouts.py` after every re-render.
- Tests: `lessons/_kit/handoff/team/tests/`.
