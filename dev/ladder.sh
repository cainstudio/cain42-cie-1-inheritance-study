#!/bin/bash
# development only: seeds 1-4, number lists and words, 8 generations (G0-G7). Grids stay unscored.
cd /root/cain-work/cie1-inherit-20261216
export ARMS=FRESH,ALL,GUARD,INV,SHAPEF,SHAPE,EVO2,META2,TRUE,TRUES
for w in SAME DRIFT SWITCH FLAT; do for d in 0 1; do f=dev/L_${d}_$w.txt; [ -s $f ] || { cain-heavy ./engine_v7 $d $w 1 4 8 200 12000 3 > $f.tmp 2>> dev/cpu.txt && mv $f.tmp $f; echo "$d $w $?"; }; done; done
