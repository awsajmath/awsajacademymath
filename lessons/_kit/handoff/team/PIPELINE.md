# Pipeline runner (keeps merging and publishing while the lead's session sleeps)
1. `cd lessons/_kit/handoff/team/pipeline && bash run.sh` (from the repo clone on branch drafts-w09:
   `git fetch origin && git checkout -B drafts-w09 origin/drafts-w09` first). Install weasyprint/pypdf if missing.
   It starts mergeloop.sh (merges r7 pl1 ut1 dc1 qw1-qw7 into drafts-w09 every 10 min; rendered-file clashes are
   resolved automatically and the lessons queued for re-render, 10 per committed chunk) and publoop.sh (checks lessons
   and pushes passing ones to main every 2 min). Logs: ~/pipeline_state/*.log.
2. Stay active: repeat every ~9 minutes until 22:00 UTC: wait with a bounded loop (e.g.
   `timeout 540 bash -c 'while pgrep -f mergeloop.sh >/dev/null && pgrep -f publoop.sh >/dev/null; do sleep 20; done'`),
   then check both loops are alive (if not, `bash run.sh` again), that no merge is stuck (`.git/MERGE_HEAD` older than
   20 min: `git merge --abort`), and print one status line (pending_render.txt lines, last "CONFLICT"/"merged"/
   "rendered" lines, last main commit). Do not edit lessons or code. If mergeloop.log shows a CONFLICT in
   lessons/_kit/defs (a content clash) that repeats, leave it and list it in your final report.
3. Final report: lessons pushed to main, conflicts left, queue length.
