#!/bin/bash
# QA one lesson: render, audit, check_layout, PNG contact sheets to look at.
#   bash lessons/_kit/handoff/team/qa/qa_lesson.sh LESSON_ID OUT_DIR [--norender]
# Writes OUT_DIR/ID/{sheet-N.png, extra-N.png, slides_0.png.., report.txt}
set -u
ID=$1; OUT=$2/$ID; NR=${3:-}
K=$(cd "$(dirname "$0")/../../.." && pwd)        # lessons/_kit
mkdir -p "$OUT"; rm -f "$OUT"/*.png
cd "$K"
SLUG=$(python3 -c "import sys;sys.path.insert(0,'.');import lessons,render_site as r;print([r.slug(L) for L in lessons.LESSONS if L['id']=='$ID'][0])" 2>/dev/null)
D="$K/../$SLUG"
{
[ "$NR" != "--norender" ] && python3 render_site.py "$ID" 2>&1 | grep -v "^index.json"
python3 handoff/team/audit.py "$ID"
python3 check_layout.py "$ID" 2>&1 | grep -E "FAIL|sheets:"
} > "$OUT/report.txt"
pdftoppm -r 60 -png "$D/sheet.pdf" "$OUT/sheet"
[ -f "$D/extra.pdf" ] && pdftoppm -r 60 -png "$D/extra.pdf" "$OUT/extra"
( cd "$OUT" && montage sheet-*.png $(ls extra-*.png 2>/dev/null) -tile 3x -geometry +4+4 pages.png && rm -f sheet-*.png extra-*.png )
mkdir -p "$OUT/sl"; rm -f "$OUT"/sl/*.png
timeout 180 node "$K/handoff/team/all.js" "file://$D/index.html" "$OUT/sl" >/dev/null 2>&1
( cd "$OUT/sl" && rm -f tools.png && montage s*.png -tile 3x4 -geometry 800x480+4+4 -pointsize 22 -label '%f' ../slides_%d.png )
echo "slug: $SLUG"; cat "$OUT/report.txt"; ls "$OUT"/*.png
