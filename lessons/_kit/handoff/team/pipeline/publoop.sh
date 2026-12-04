#!/bin/bash
cd $REPO/lessons/_kit
while true; do
  echo "=== $(date -u) run"
  python3 publish_main.py -j 4 --every 1000 --every-min 2 2>&1 | tail -25
  sleep 120
done
