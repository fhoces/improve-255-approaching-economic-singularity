#!/bin/sh
# The checks must fail on spoiled inputs. Works on a copy in a temporary folder. Use: sh test/test_checks.sh <package folder>
set -e
PKG=$(cd "$1" && pwd); HERE=$(cd "$(dirname "$0")/.." && pwd); T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
cp -R "$HERE/code" "$T/code"; mkdir "$T/out" "$T/np"; cp "$HERE"/out/*.csv "$T/out/"; cp "$HERE"/not-public/*.csv "$T/np/"
say() { if [ "$1" = "$2" ]; then echo "  as it should: $3"; else echo "  WRONG: $3"; exit 1; fi; }
# 1. a pasted coefficient changed in the sixth digit
sed 's/0.0045183363/0.0045183463/' "$T/np/table3_pasted.csv" > "$T/np/spoiled.csv"
Rscript "$T/code/table3.R" "$T/np" "$T/out" "$T/np/spoiled.csv" | grep -q 'CHECK FAILED' && r=1 || r=0; say $r 1 "a changed pasted coefficient fails"
# 2. a sample that ends one year earlier does not equal the pasted results
sed 's/1948, 2018, e/1948, 2017, e/g' "$T/code/table3.R" > "$T/code/early.R"
Rscript "$T/code/early.R" "$T/np" "$T/out" "$T/np/table3_pasted.csv" | grep -q 'CHECK FAILED' && r=1 || r=0; say $r 1 "a sample ending in 2017 fails"
cp "$HERE"/out/*.csv "$T/out/"
# 3. a time under 100 years falls outside the bound
sed 's/,139.52,/,99.52,/' "$HERE/out/time_test5.csv" > "$T/out/time_test5.csv"
python3 -I "$T/code/compare.py" "$PKG" "$T/out" | grep -q 'OUTSIDE THE BOUND' && r=1 || r=0; say $r 1 "99.5 years falls outside the bound"
# 4. the true results pass
cp "$HERE/out/time_test5.csv" "$T/out/"
python3 -I "$T/code/compare.py" "$PKG" "$T/out" | grep -q 'OUTSIDE\|NOT ALL' && r=1 || r=0; say $r 0 "the true results pass"
# 5 and 6. the whole run must end with an error when a script stops, and when the regressions differ
mkdir "$T/full"; cp -R "$HERE/code" "$HERE/run_all.sh" "$T/full/"
sh "$T/full/run_all.sh" "$PKG" > /dev/null 2>&1 && r=0 || r=1; say $r 0 "the whole run ends well on the true code"
sed 's/^path <- /stop("spoiled"); path <- /' "$HERE/code/time_test3.R" > "$T/full/code/time_test3.R"
sh "$T/full/run_all.sh" "$PKG" > /dev/null 2>&1 && r=0 || r=1; say $r 1 "a script that stops ends the whole run with an error"
[ -e "$T/full/out/match.txt" ] && r=1 || r=0; say $r 0 "no verdict of an earlier run is left behind"
cp "$HERE/code/time_test3.R" "$T/full/code/"; sed 's/1948, 2018, e/1948, 2017, e/g' "$HERE/code/table3.R" > "$T/full/code/table3.R"
sh "$T/full/run_all.sh" "$PKG" > /dev/null 2>&1 && r=0 || r=1; say $r 1 "a sample ending in 2017 ends the whole run with an error"
echo "TEST OF THE CHECKS PASSED"
