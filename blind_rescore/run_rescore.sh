#!/bin/bash
# usage: run_rescore.sh RAWDIR   frozen scorers, in pieces that fit in memory: (1) every answer rerun, lineage by lineage; (2) the 13 tests over all lineages; (3) learning costs
cd "$(dirname "$0")"; R=$1; sha256sum -c --quiet RESCORE_FROZEN.sha256 || exit 1; [ $(ls $R/*.tsv.gz | wc -l) = 192 ] || { echo "not 192 files"; exit 1; }
sha256sum $R/*.tsv.gz | sed 's# .*/#  #' > raw.sha256; : > out_answers.txt; : > out_costs.txt
for f in $R/*.tsv.gz; do b=$(basename $f .tsv.gz); echo "$b $(python3 -B rescore.py tasks/$b.gz $f 2>&1 | grep -m1 -E "^\{|Error")" >> out_answers.txt; python3 -B costs.py $f 2>&1 | sed "s/^/$b /" >> out_costs.txt; done
python3 -B rescore.py blocks.tsv $R/*.tsv.gz > out_tests.txt 2>&1
python3 -B - <<'P'
import re,ast,collections
n=collections.Counter(); k=0
for l in open('out_answers.txt'):
    b,r=l.split(' ',1)
    try: n.update(ast.literal_eval(r)); k+=1
    except Exception: print('PROBLEM',l.strip())
print('lineages',k,dict(n)); c=collections.Counter()
for l in open('out_costs.txt'):
    m=re.search(r'generations (\d+) charge differs (\d+) inventions differ (\d+)',l)
    if m: c.update(generations=int(m[1]),charge_differs=int(m[2]),inventions_differ=int(m[3]))
    else: print('PROBLEM',l.strip())
print('learning costs',dict(c))
P
cat out_tests.txt
