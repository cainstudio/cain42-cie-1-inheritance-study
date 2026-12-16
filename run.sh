#!/bin/bash
# Runs the study: one file per domain, world and seed. Stop it at any time and start it again: finished files are kept and skipped.
# usage: ./run.sh FIRST_SEED LAST_SEED OUTDIR     (RUNNER="cain-heavy" makes each run wait its turn on a shared machine)
cd "$(dirname "$0")"; mkdir -p "$3"; [ -x ./engine ] || g++ -O2 -std=c++20 -o engine engine.cpp || exit 1
. ./settings.sh
for s in $(seq $1 $2); do for d in ${DOMAINS:-0 1 2}; do for w in SAME DRIFT SWITCH FLAT; do f=$3/${d}_${w}_$s.tsv
 [ -s $f.gz ] && continue
 $RUNNER ./engine $d $w $s $s $GENS $TASKS $LIMIT $MULT > $f.part 2>> $3/cpu.txt && gzip -n9 < $f.part > $f.gz.part && mv $f.gz.part $f.gz && rm $f.part && echo "$(date -u +%FT%TZ) $d $w $s" >> $3/progress.log || { echo "FAILED $d $w $s" >> $3/progress.log; exit 1; }
done; done; done; echo "ALL DONE $1-$2" >> $3/progress.log
