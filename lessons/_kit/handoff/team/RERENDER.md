# Full re-render (renderer locked v6b, 25 Nov)
1. `git fetch origin && git checkout -B rrb<i> origin/drafts-w09` (i = your shard number).
2. Install anything missing (weasyprint, pypdf). From lessons/_kit:
   `python3 -c "import lessons; ids=sorted(L['id'] for L in lessons.LESSONS if L.get('warm4') and L.get('student_intro')); print('\n'.join(ids[<i>::4]))" > /tmp/ids.txt`
3. Render in chunks of 10: `python3 render_site.py $(sed -n 'A,Bp' /tmp/ids.txt)` until all are done.
4. Run `python3 handoff/team/audit.py $(cat /tmp/ids.txt)` and `python3 check_layout.py -j 3 $(cat /tmp/ids.txt) > /tmp/cl.txt`.
5. Write lessons/_kit/handoff/team/qa/rerender_fails_<i>.txt: one line per lesson with any FAIL: id + the FAIL lines (short).
6. Commit ONLY lessons/<slug>/ folders and that fail list (not index.json, not index.html, not _kit code). Commit message ends with: Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
7. `git push -u origin rrb<i>`. Report: rendered, passed, failed (count by reason).
