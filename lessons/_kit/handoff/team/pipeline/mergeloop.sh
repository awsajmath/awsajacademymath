#!/bin/bash
cd "$REPO"
T="Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_0155K6GKFMbwnHerygqq1bUz"
S=$PIPE_STATE
render_pending() {   # re-render queued lessons 10 at a time; each chunk is committed and pushed, so a restart loses little
  while [ -s $S/pending_render.txt ]; do
    sort -u $S/pending_render.txt -o $S/pending_render.txt
    CH=$(head -10 $S/pending_render.txt | tr '\n' ' ')
    (cd lessons/_kit && python3 render_site.py $CH >/dev/null 2>&1)
    git checkout -- lessons/index.json 2>/dev/null
    git add -A lessons/ && git reset -q lessons/index.json
    git diff --cached --quiet || git commit -qm "Re-render lessons after a merge: $CH

$T"
    for i in 1 2 3; do git push -q origin drafts-w09 2>/dev/null && break; git pull -q --no-rebase origin drafts-w09; done
    tail -n +11 $S/pending_render.txt > $S/pending_render.tmp; mv $S/pending_render.tmp $S/pending_render.txt
    echo "rendered: $CH"
  done
}
while true; do
  echo "=== $(date -u) merge"
  render_pending
  git fetch -q origin 2>&1 | tail -1
  git add lessons/_kit/handoff/team/publish_cache*.json 2>/dev/null
  git diff --cached --quiet || git commit -qm "Update publish check cache

$T"
  for b in r7 r8 pl1 ut1 dc1 qw1 qw2 qw3 qw4 qw5 qw6 qw7; do
    git rev-parse -q --verify origin/$b >/dev/null || continue
    [ "$(git rev-list --count HEAD..origin/$b)" = 0 ] && continue
    if git merge -q --no-edit -m "Merge $b (round 7 / QA wave 3)

$T" origin/$b >/dev/null 2>&1; then echo "merged $b"
    else
      U=$(git diff --name-only --diff-filter=U)
      if [ -n "$U" ] && ! echo "$U" | grep -qv '^lessons/[^_][^/]*/'; then
        # only rendered lesson files clash: take the branch's files, then re-render those lessons from the merged defs
        for f in $U; do git checkout --theirs -- "$f" 2>/dev/null && git add -- "$f" || git rm -q -- "$f"; done
        SL=$(echo "$U" | cut -d/ -f2 | sort -u)
        IDS=$(python3 $PIPE_STATE/rerender_slugs.py $SL)
        git commit -qm "Merge $b (rendered files taken from $b, re-rendered)

$T"
        [ -n "$IDS" ] && echo $IDS | tr " " "\n" >> $S/pending_render.txt
        echo "auto-merged $b (rendered only): $IDS"
      else echo "CONFLICT $b: $(echo "$U" | head -5 | tr '\n' ' ')"; git merge --abort; fi
    fi
  done
  for i in 1 2 3 4; do git push -q origin drafts-w09 2>&1 | tail -1 && break; sleep $((i*5)); done
  sleep 600
done
