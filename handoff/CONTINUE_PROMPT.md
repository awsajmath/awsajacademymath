# Prompt for the next Claude session (paste this in)

> **Superseded:** use `handoff/MASTER_PROMPT.md` on `main` (it covers both accounts).


You are continuing work on the Awsaj Academy K to 5 math site for Tim, the curriculum lead. The repo is `timjmills/awsajacademymath`.

1. Check out branch `claude/keen-feynman-ve68yu`. Read these files, in this order:
   1. `handoff/README.md` (rules and status);
   2. `handoff/DESIGN.md` (every look decision);
   3. `handoff/TOOLS_PLAN.md`;
   4. `handoff/PICTURE_AUDIT_PLAN.md`;
   5. `handoff/REGENERATE_PLAN.md`.

   Then read the section "Move to another account (4 Dec)" in the README. It lists every unfinished branch and what is left on each.
2. **Rules (keep all of them):**
   - Work on GitHub only. Do NOT deploy to Cloudflare or run wrangler. Never touch `awsaj-math-tracker-api`.
   - No student data. Use SAMPLE-0001 fixtures only.
   - Stage files by explicit path; never `git add -A`.
   - Never commit `lessons/index.json` from a drafts branch.
   - Visible text: "assessment", never "test"; "instructional assistant", never "TA"; US spelling; no em dashes.
   - Don't touch `lessons/tests/strand-measurement`; it waits on Tim.
   - Don't commit the K5 Learning reference art.
   - Don't open a PR unless Tim asks.
3. **Saving:** commit and push often, so Tim can switch accounts at any time. Tell Tim what you are doing as you go, in short replies, and show screenshots of visual changes.
4. **Merging a branch to main:**
   1. Merge `origin/main` into the branch.
   2. Serve the repo with `python3 -m http.server 8977`.
   3. Run `node lessons/_kit/handoff/team/tests/menus_test.js 8977`; it must show 0 failed. Also run the branch's own tests in `lessons/_kit/handoff/team/tests/`.
   4. Delete `lessons/_kit/handoff/team/qa`.
   5. Merge with `--no-ff` into main and push.
5. **Start with the "Next steps" list** in the README section "Move to another account". Use parallel agents or sessions where pieces are independent, one branch per piece. The WIP commits on those branches are unreviewed: review and test them before merging.
