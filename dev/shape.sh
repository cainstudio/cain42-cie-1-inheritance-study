cd /root/cain-work/cie1-inherit-20261216
for d in 0 1; do ./engine $d SAME 1 1 5 200 12000 3 > dev/t2.txt; diff <(cut -f1-9 dev/t.txt) <(awk -F'\t' '$5!~/SHAPE|EVO2|TRUES/' dev/t2.txt | cut -f1-9) >/dev/null && echo regression ok || echo "regression (expected ok only for d=0): differs"
for k in 4 30; do KB=$k ARMS=ALL,TRUE,TRUEI,TRUES,INV,SHAPEF,SHAPE ./engine $d SAME 1 3 5 200 12000 3 > dev/sh_${d}_$k.txt; echo KB $k; python3 ../heartbeat-20261216/cycle1/look.py dev/sh_${d}_$k.txt 12000; done; done
