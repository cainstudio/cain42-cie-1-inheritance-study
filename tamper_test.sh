#!/bin/bash
# Shows that verify.sh notices changes. Works on copies; the published files are not touched. usage: ./tamper_test.sh [RAWDIR]
cd "$(dirname "$0")"; R=${1:-results/raw}; e=0; n=0
try(){ T=$(mktemp -d); cp *.sh *.py engine.cpp "$T/"; mkdir -p "$T/results/raw"; cp $(ls $R/*.tsv.gz | head -8) "$T/results/raw/"; ( cd "$T"; f=$(ls results/raw/*.gz | head -1); gzip -d $f; f=${f%.gz}; eval "$2"; gzip -n9 $f; ./verify.sh > out 2>&1 ) && { echo "MISSED  $1"; e=1; } || echo "caught  $1"; rm -rf "$T"; }
ok(){ T=$(mktemp -d); cp *.sh *.py engine.cpp "$T/"; mkdir -p "$T/results/raw"; cp $(ls $R/*.tsv.gz | head -8) "$T/results/raw/"; ( cd "$T"; ./verify.sh > out 2>&1 ) && echo "passes  unchanged copy" || { echo "FALSE ALARM on unchanged copy"; tail -3 "$T/out"; e=1; }; rm -rf "$T"; }
ok
try "a wrong answer relabelled as right" "sed -i '0,/ -1:/s// 1:/' \$f"
try "an unsolved task given a made-up program" "sed -i '0,/ 0:12000: /s// 1:500:ab /' \$f"
try "one step changed in a right answer" "sed -i -E '0,/ 1:([0-9]+):([a-t])/s// 1:\\1:\\2\\2/' \$f"
try "recorded work pushed over the limit" "sed -i '0,/ 0:12000: /s// 0:99000: /' \$f"
[ $e = 0 ] && echo "ALL CAUGHT" || echo "PROBLEM"; exit $e
