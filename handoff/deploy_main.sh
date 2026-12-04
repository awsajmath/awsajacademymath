#!/bin/bash
# Deploy GitHub main (as fetched into /home/user/rel2-wt as old-github/main) to awsaj-math only.
set -e
S=/tmp/claude-0/-home-user-awsajacademymath/77a5f556-5d8c-5111-b6d4-f1e5f2de3585/scratchpad; D=$S/deploy-main
cd /home/user/rel2-wt && git fetch -q old-github main && M=$(git rev-parse old-github/main) && echo "main $M"
rm -rf "${D:?}"; mkdir -p "$D"; git archive "$M" | tar -x -C "$D"; cd "$D"
for x in .github .gitignore .assetsignore node_modules handoff deploy-cloudflare.bat deploy-log.txt lessons/_kit/handoff/team/qa; do rm -rf "./$x"; done
find . \( -name '*.bundle' -o -name '*.lock' \) -delete; rm -rf lessons/tests/*/img
N=$(find . -type f | wc -l); B=$(find . -type f -size +25M | wc -l); echo "files $N big $B"; [ "$N" -le 19000 ] && [ "$B" = 0 ]
cd /tmp && timeout 900 npx -y wrangler@4.160.0 deploy --name awsaj-math --assets "$D" --compatibility-date 2026-11-01 2>&1 | grep -E "Deployed|Version ID|rror"
sleep 240; timeout 120 npx -y wrangler@4.160.0 deployments list --name awsaj-math-tracker-api 2>&1 | grep -oE "60932605|ERROR" | head -1
