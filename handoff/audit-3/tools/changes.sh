#!/bin/bash
# Every change that reached main after audit 2. Run it from the repo: bash handoff/audit-3/tools/changes.sh [VERSION]
# Lines whose number is not in changes-since-audit-2.md are new: read that pull request and add its row.
V=${1:-origin/main}; D=$(cd "$(dirname "$0")/.." && pwd); git -C "$D" fetch -q origin main
git -C "$D" log --first-parent --reverse --format='%h|%cI|%s|%b' 9e7dcfd9d.."$V" | grep -E '^[0-9a-f]{7,}\|20' | while IFS='|' read -r h d s b; do
 n=$(echo "$s" | grep -oE '#[0-9]+' | head -1 | tr -d '#'); if [ -n "$n" ] && grep -q "^| $n |" "$D/changes-since-audit-2.md"; then m=listed; else m=NEW; fi
 echo "$m  ${n:-none}  $h  ${d:0:16}  ${b:-$s}"; done
