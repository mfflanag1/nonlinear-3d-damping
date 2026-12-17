#!/bin/sh
# Run from package root. Pass an existing temporary directory inside the package.
set -eu
: "${PYTHON:?set PYTHON to an interpreter with python-flint}"
out=$1
${CXX:-c++} -std=c++17 -Wall -Wextra -O3 -ftrapv verify/gap.cpp -o "$out/gap"
for name in edge interior
do
    echo "CASE $name"
    "$PYTHON" -B verify/tables.py "$out/$name.in" "$name"
    testperiod=2000
    if [ "$name" = interior ]; then testperiod=2008; fi
    "$out/gap" "$testperiod" < "$out/$name.in"
done
echo 'CONTROL A. Reject test period 19'
rc=0
"$out/gap" 1900 < "$out/edge.in" || rc=$?
test "$rc" = 2
echo 'CONTROL B. Reject insufficient response at test period 22'
rc=0
"$out/gap" 2200 < "$out/edge.in" || rc=$?
test "$rc" = 3
echo 'PASS both wrong comparisons rejected with required status'
