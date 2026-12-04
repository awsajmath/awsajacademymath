#!/bin/bash
# Runs the merge loop (merges fix branches into drafts-w09, re-renders queued lessons 10 at a time) and the
# publish loop (checks lessons and pushes passing ones to main every 2 minutes). Logs go to $PIPE_STATE.
export REPO=${REPO:-$(cd "$(dirname "$0")/../../../../.." && pwd)}
export PIPE_STATE=${PIPE_STATE:-$HOME/pipeline_state}
mkdir -p "$PIPE_STATE"; D=$(cd "$(dirname "$0")" && pwd)
cp "$D/rerender_slugs.py" "$PIPE_STATE/"
[ -f "$PIPE_STATE/pending_render.txt" ] || cp "$D/pending_render.start.txt" "$PIPE_STATE/pending_render.txt"
setsid nohup bash "$D/mergeloop.sh" >> "$PIPE_STATE/mergeloop.log" 2>&1 < /dev/null &
setsid nohup bash "$D/publoop.sh" >> "$PIPE_STATE/publoop.log" 2>&1 < /dev/null &
echo "started; logs in $PIPE_STATE"
