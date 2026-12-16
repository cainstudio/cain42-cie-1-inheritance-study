cd /root/cain-work/cie1-inherit-20261216
for d in 0 1; do for k in 4 30 100; do KA=$k KB=$k ARMS=FRESH,ALL,INV,SHAPEF,SHAPE ./engine_v4 $d SAME 1 4 5 200 12000 1 > dev/sm_${d}_$k.txt; echo smoothing $k; python3 ../heartbeat-20261216/cycle1/look.py dev/sm_${d}_$k.txt 12000 | grep -v NEVER; done; done
