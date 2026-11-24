#!/bin/bash
# Rebuild the student sheets (sheet.pdf and the guide's page map) with Chrome, then relist the lessons on the site.
# Needs Python 3, Node and Playwright with its Chromium:  npm install -g playwright && npx playwright install chromium
#   bash lessons/_kit/rebuild_sheets.sh              # every lesson
#   bash lessons/_kit/rebuild_sheets.sh G4_Multiples # only these lesson ids
# Run it from the repo root on the drafts-w09 branch, then check a few sheets and commit.
set -e
cd "$(dirname "$0")"
python3 render_site.py "$@"
python3 patch_site_lessons.py ../../index.html ../index.json
cd ../..
rm -f lessons/*/sheet-draft.html lessons/*/sheet.html lessons/draft-check.html
echo "Done. Changed files:"; git status --short | head -40
