#!/bin/bash
# Fast deploy: live main + release 2 site files (overlay.py), keeping main's published lesson list. Only ever awsaj-math.
set -e
S=/tmp/claude-0/-home-user-awsajacademymath/77a5f556-5d8c-5111-b6d4-f1e5f2de3585/scratchpad
B=$S/deploy-cur; R=$S/rsrc-cur
rm -rf "$S"/deploy-old-* "$S"/rsrc-old-* "$S"/excluded-*   # keep only one staging copy (the disk filled twice)
[ -d "$B" ] && mv "$B" "$S/deploy-old-$(date +%s)"
[ -d "$R" ] && mv "$R" "$S/rsrc-old-$(date +%s)"
mkdir -p "$B" "$R"
git -C /home/user/main-wt archive HEAD | tar -x -C "$B"
git -C /home/user/rel2-wt archive HEAD | tar -x -C "$R"
python3 "$S/overlay.py" "$B" "$R"
(cd "$B" && python3 lessons/_kit/patch_site_lessons.py index.html lessons/index.json | tail -1)
cd "$B"
for x in .github .gitignore .assetsignore deploy-cloudflare.bat deploy-log.txt node_modules; do [ -e "$x" ] && mv "$x" "$S/excluded-$(date +%s)-$x"; done
find . \( -name '*.bundle' -o -name '*.lock' \) -exec mv {} "$S/" \;
rm -f lessons/tests/quiz-*/*.html lessons/tests/quiz-*/items.json   # weekly quizzes: the site serves the 2 PDFs per week only (Tim, 13 Dec)
rm -f lessons/tests/*/*-key.html lessons/*/cards.html   # nothing on the site opens these (publish.py, 14 Dec)
rm -rf lessons/tests/*/img      # drawn-only Form pictures: the Forms use the paper cut-outs (lessons/tests/*/paper), so these stay in git only
N=$(find . -type f | wc -l); echo "files $N big $(find . -type f -size +25M | wc -l)"; [ "$N" -le 19000 ] || { echo "too many files: $N"; exit 1; }
cd /tmp && timeout 900 npx -y wrangler@4.160.0 deploy --name awsaj-math --assets "$B" --compatibility-date 2026-11-01 2>&1 | grep -E "Success|Deployed|Version ID|rror"
timeout 120 npx -y wrangler@4.160.0 deployments list --name awsaj-math-tracker-api 2>&1 | grep -o "(100%) [0-9a-f-]*" | tail -1
