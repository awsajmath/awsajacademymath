#!/bin/bash
# usage: runtests.sh REPO PORT OUTDIR
R=$1; P=$2; O=$3; mkdir -p $O
cd $R
python3 -m http.server $P >/dev/null 2>&1 &
SP=$!
sleep 2
export NODE_PATH=/opt/node22/lib/node_modules
for t in menus lessonlist paper_player papers_land home guide_tabs simplify_guide probsteps probsteps2 probsteps3 fullscreen_link station_timer regen_buttons intervention_look slide_fit3 draw_tools sequence_timeline bigview textsize partdots fb2_feedback tools_replace no_tool_tips; do
  f=lessons/_kit/handoff/team/tests/${t}_test.js
  if [ ! -f $f ]; then echo "$t MISSING" >> $O/summary.txt; continue; fi
  timeout 1500 node $f $P > $O/$t.log 2>&1; rc=$?
  echo "$t rc=$rc :: $(tail -2 $O/$t.log | tr '\n' ' ' | cut -c1-200)" >> $O/summary.txt
done
kill $SP
