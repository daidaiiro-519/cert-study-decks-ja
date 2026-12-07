#!/bin/bash
# usage: build.sh deck  (patch -> extract -> compose -> awspatch -> checks)
cd /tmp/aws2; D=$1
python3 patches.py $D >/dev/null && python3 extract.py /tmp/aws2/$D.src.html $D.ext.json >/dev/null && python3 compose.py $D | grep pairs
[ -f spec/$D.py ] && python3 awspatch.py $D 2>/dev/null
F=/tmp/aws2/$D.final.html; [ -f spec/$D.py ] || F=/tmp/aws2/$D.merged.html
python3 ov.py $F; python3 ck.py $F --rr | tail -1
