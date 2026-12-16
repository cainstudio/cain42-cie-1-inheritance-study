#!/bin/bash
# the two versions added after review, on the same development lineages; NEVER is not repeated
cd /root/cain-work/cie1-inherit-20261216; export ARMS=EVOF,HAND
until [ $(wc -l < dev/ladder.log) -ge 8 ]; do pgrep -f 'bash dev/ladder.sh' >/dev/null || exit 1; sleep 5; done
for w in SAME DRIFT SWITCH FLAT; do for d in 0 1; do cain-heavy ./engine_v8 $d $w 1 4 8 200 12000 1 2>> dev/cpu.txt | grep -vP '\tNEVER\t' > dev/X_${d}_$w.txt; echo "$d $w"; done; done
python3 tests.py 12000 dev/L_[01]_*.txt dev/X_*.txt dev/L_blocks.tsv; python3 analyze.py 12000 dev/L_[01]_*.txt dev/X_*.txt
