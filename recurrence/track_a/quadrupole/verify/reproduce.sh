#!/bin/sh
# Replay of the two new papers with the exact companion.
set -eu
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd "$(dirname "$0")/.."
root="$PWD"
py="${TRACK_PYTHON:-/Users/maxf/miniforge3/bin/python3}"
if test "$(basename "$(dirname "$root")")" = track_a; then
    place="$root/../../work/track_a"
else
    place="$root/../work"
fi
mkdir -p "$place"
scratch=$(mktemp -d "$place/slow.XXXXXXXX")
export TMPDIR="$scratch"
check_track_sources() {
    test -s CHECKS.sha256 || { echo "Missing review manifest" >&2; exit 1; }
    nice -n 10 shasum -a 256 -c CHECKS.sha256 >"$scratch/shasum.log" || { tail -8 "$scratch/shasum.log"; exit 1; }
}
check_track_sources
for testname in quadrupole means; do
    nice -n 10 "$py" -B -W error "verify/$testname.py" > "$scratch/$testname.log"
    cmp "$scratch/$testname.log" "verify/$testname.log"
    echo "PASS byte-exact $testname"
done
for path in averages/main paper/main input/gap
do
    dir="$scratch/texts/$path"
    mkdir -p "$dir"
    cp "$path.tex" "$dir/main.tex"
    (
        cd "$dir"
        for pass in 1 2 3; do
            nice -n 10 pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex > build.log || { tail -n 22 build.log; exit 1; }
        done
        if grep -iE '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|Missing character|undefined references' main.log; then exit 1; fi
        nice -n 10 pdftotext -layout main.pdf rebuilt.txt
        nice -n 10 pdftotext -layout "$root/$path.pdf" shipped.txt
        cmp rebuilt.txt shipped.txt
        pages=$(nice -n 10 pdfinfo main.pdf | awk '/^Pages:/ {print $2}')
        echo "PASS $path, $pages pages, clean log and matching PDF text"
    )
done
check_track_sources
echo "PASS full-field and quadrupole supplement"
