#!/bin/bash
# Serves the published copy of one version at http://localhost:8123 . Run it from the repo: bash handoff/audit-3/tools/setup.sh VERSION
# Everything goes in /tmp/a3. Your own checkout is not touched. Needs about 6 GB, node with Playwright, and python3.
set -e
V=$1; HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(git -C "$HERE" rev-parse --show-toplevel); A=/tmp/a3
mkdir -p $A/one $A/an $A/shots; cp "$HERE"/*.js $A/
[ -d $A/repo ] || git -C "$REPO" worktree add --detach $A/repo "$V"
cd $A/repo; git log -1 --format='audited version %H %cI %s'
[ -f $A/site/index.html ] || python3 lessons/_kit/publish.py --stage $A/site --compress | tail -2
ls lessons | grep -E '^(g[1-5]|k|pk)-' > $A/all.txt; wc -l $A/all.txt
curl -s -o /dev/null localhost:8123/index.html || (nohup node $A/serve.js $A/site 8123 > $A/serve.log 2>&1 &)
sleep 2; curl -s -o /dev/null -w 'site answers %{http_code}\n' localhost:8123/index.html
