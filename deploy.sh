#!/bin/bash
# 📰 Build the pages and put them on sentientsystems.live/since/ .
# Run from this folder:  bash deploy.sh
set -e
cd "$(dirname "$0")"
PYTHONIOENCODING=utf-8 python build.py
ssh thereny@192.168.4.200 "mkdir -p /home/Ace/since"
scp -q site/* thereny@192.168.4.200:/home/Ace/since/
# Count on the far side: a copy that half-finished looks the same as one that worked.
echo "local files:  $(ls site | wc -l)"
echo "server files: $(ssh thereny@192.168.4.200 'ls /home/Ace/since | wc -l')"
echo "live check:   $(curl -s -m 20 https://sentientsystems.live/since/all.txt | head -2 | tail -1)"
