#!/bin/sh
# Use: sh run_all.sh <folder with the unpacked package openICPSR 111881>
# Stops at the first script that fails, and ends with an error when a check or the match rule fails.
[ $# -eq 1 ] || { echo "use: sh run_all.sh <package folder>"; exit 1; }
PKG=$(cd "$1" && pwd) || exit 1
cd "$(dirname "$0")" || exit 1
mkdir -p out not-public
rm -f out/match.txt          # a verdict of an earlier run must not survive a run that stops
{
python3 -I code/read_wf1.py "$PKG/shares.wf1" not-public out &&
python3 -I code/pasted_tables.py "$PKG" not-public &&
Rscript code/table3.R not-public out not-public/table3_pasted.csv &&
Rscript code/time_test3.R not-public out &&
python3 -I code/time_test5.py "$PKG" out &&
Rscript code/earlier_run.R not-public out &&
python3 -I code/compare.py "$PKG" out
} > out/run.txt || { cat out/run.txt; echo "stopped: a script failed"; exit 1; }
cat out/run.txt
if grep -q 'CHECK FAILED\|RESULT: NOT' out/run.txt; then echo "a check failed"; exit 1; fi
