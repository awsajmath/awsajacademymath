# print in 4 parts at the same time
cd /home/claude/awsajacademymath; printf '%s\n' "$@" | xargs -P4 -n3 python3 lessons/_kit/reprint_text.py 2>&1 | grep -v Warn
