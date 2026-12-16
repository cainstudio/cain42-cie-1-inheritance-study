#!/bin/bash
# Offline check of the published results. Needs g++ (C++20) and python3 only. usage: ./verify.sh [RAWDIR]
cd "$(dirname "$0")"; R=${1:-results/raw}; . ./settings.sh; e=0; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
[ -f SHA256SUMS ] && { sha256sum --quiet -c SHA256SUMS && echo "file hashes: match" || e=1; }
g++ -O2 -std=c++20 -o "$T/engine" engine.cpp || exit 1; n=0
for f in $R/*.tsv.gz; do b=$(basename $f .tsv.gz); IFS=_ read d w s <<< "$b"
 DUMP=1 "$T/engine" $d $w $s $s $GENS $TASKS $LIMIT $MULT > "$T/t" 2>/dev/null; grep ^B "$T/t" >> "$T/blocks.tsv"; python3 check.py "$T/t" $f $LIMIT > "$T/o" || { echo "$b FAILED"; cat "$T/o"; e=1; }; n=$((n+1)); done
echo "$n result files rechecked with separately written operations"
python3 analyze.py $LIMIT $R/*.tsv.gz > "$T/a"; [ -f results/ANALYSIS.txt ] && { cmp -s "$T/a" results/ANALYSIS.txt && echo "analysis: reproduced exactly" || { echo "analysis: DIFFERS"; e=1; }; }
python3 tests.py $LIMIT $R/*.tsv.gz "$T/blocks.tsv" > "$T/p"; [ -f results/TESTS.txt ] && { cmp -s "$T/p" results/TESTS.txt && echo "planned tests: reproduced exactly" || { echo "planned tests: DIFFER"; e=1; }; }
for a in HAND EVO2; do [ -f results/genome_$a.jsonl.gz ] && { python3 genome.py "$T/blocks.tsv" $a $R/*.tsv.gz 2>/dev/null | cmp -s - <(gzip -dc results/genome_$a.jsonl.gz) && echo "genome $a: reproduced exactly" || { echo "genome $a: DIFFERS"; e=1; }; }; done
[ $e = 0 ] && echo PASS || echo FAIL; exit $e
