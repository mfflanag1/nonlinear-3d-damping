#!/bin/sh
# The isolated default checks the portable review packet. Historical jobs are separate.
set -eu
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd "$(dirname "$0")/.."
root="$PWD"
py="${TRACK_PYTHON:-/Users/maxf/miniforge3/bin/python3}"
mkdir -p "$root/../work/track_a"
scratch=$(mktemp -d "$root/../work/track_a/replay.XXXXXXXX")
export TMPDIR="$scratch"
check_track_sources() {
    test -s CHECKS.sha256 || { echo "Missing review manifest" >&2; exit 1; }
    nice -n 10 shasum -a 256 -c CHECKS.sha256 >"$scratch/shasum.log" || { tail -8 "$scratch/shasum.log"; exit 1; }
}
case "${1:-}" in
    --repository)
        check_track_sources
        nice -n 10 "$py" -B -I -W error verify/evidence.py --repository
        exit 0;;
    --corpus)
        check_track_sources
        nice -n 10 "$py" -B -I -W error verify/evidence.py --repository
        nice -n 10 "$py" -B -u -I -W error verify/corpus.py
        nice -n 10 "$py" -B -I -W error verify/evidence.py --repository
        exit 0;;
    --papers|--core|'') ;;
    *) echo "Use no flag, --core, --papers, --repository or --corpus" >&2; exit 2;;
esac
check_track_sources
nice -n 10 "$py" -B -I -W error -c 'import sys,numpy,scipy
print("Python",sys.version.split()[0],"NumPy",numpy.__version__,"SciPy",scipy.__version__)'
if test "${1:-}" != --papers; then
    nice -n 10 "$py" -B -I -W error verify/evidence.py
    for name in convexity flux redistribute scaling ellipsoid overlap trigger capacity flight lie feedback gap response
    do
        nice -n 10 "$py" -B -W error "verify/$name.py" >"$scratch/$name.log"
        cmp "verify/$name.log" "$scratch/$name.log"
        echo "PASS $name"
    done
fi
if test -z "${1:-}"; then
    nice -n 10 "$py" -B -I -W error -c 'import sympy,mpmath,flint
print("SymPy",sympy.__version__,"mpmath",mpmath.__version__,"python-flint",flint.__version__)'
    nice -n 10 "$py" -B -I -u -W error verify/amendments.py >"$scratch/amendments.log" || { tail -6 "$scratch/amendments.log"; exit 1; }
    cmp verify/AMENDMENTS.log "$scratch/amendments.log"
    tail -1 "$scratch/amendments.log"
fi
set_track_papers="decision gap snapshots carriers paper"
if test "${1:-}" != --core; then
    set_track_papers="$set_track_papers repairs/chains/paper repairs/radial_range/paper repairs/fixed_angle/paper"
    for prior in clockwork/rate relay/paper stability/paper lift_revision/folds return_cost/drift square/twist/paper
    do set_track_papers="$set_track_papers repairs/context/$prior"
    done
fi
for path in $set_track_papers
do
    dir="$scratch/texts/$path"
    mkdir -p "$dir"
    cp "$path/main.tex" "$dir"
    (
        cd "$dir"
        for pass in 1 2 3; do
            nice -n 10 pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex > build.log || { tail -n 22 build.log; exit 1; }
        done
        if grep -iE '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|Missing character|undefined references' main.log; then exit 1; fi
        nice -n 10 pdftotext -layout main.pdf rebuilt.txt
        nice -n 10 pdftotext -layout "$root/$path/main.pdf" shipped.txt
        cmp rebuilt.txt shipped.txt
        pages=$(nice -n 10 pdfinfo main.pdf | awk '/^Pages:/ {print $2}')
        echo "PASS $path, $pages pages, clean log and matching PDF text"
    )
done
check_track_sources
echo "PASS review payload ${1:---full}"
