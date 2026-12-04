# For a separate Claude Code session building a batch

You are in your own container with this repo. Do this:
1. `git fetch origin && git checkout -B <your-branch> origin/drafts-w09` (your branch name is in your task, e.g. pk-b3). Never touch main.
2. Read lessons/_kit/handoff/team/BUILD2.md and follow it. Paths in it that start with /tmp/claude-0/... mean the copies in lessons/_kit/handoff/team/ (STEP1.md, BRIEF.md, audit.py). Use your own scratch dir for outputs. The repo root here is your checkout (not /home/user/awsajacademymath if different).
3. Build only the lessons in your batch file (lessons/_kit/handoff/team/<batch>.txt). Create only your defs files and your own helper file.
4. Commit ONLY your files: your lessons/_kit/defs/*.py and your lessons/<slug>/ folders. Do NOT commit lessons/index.json or index.html (the lead links lessons). Push your branch: `git push -u origin <your-branch>`. Commit lines end with:
   Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
5. Finish with a short report (lesson IDs, slugs, pages, anything for Tim). Do not open a pull request.
