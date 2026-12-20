#!/bin/sh
# Run from anywhere. Only this package's unique temporary sibling of paper/ is writable.
set -eu
umask 077
case "$#:$*" in
    0:|1:--with-inputs) ;;
    *) echo 'Usage: sh verify/reproduce.sh [--with-inputs]' >&2; exit 2 ;;
esac
cd "$(dirname "$0")/.."
base=$(pwd -P)
export LC_ALL=C TZ=UTC OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1
export SOURCE_DATE_EPOCH=1735689600 FORCE_SOURCE_DATE=1
scratch=$(mktemp -d "$base/.replay.XXXXXXXX")
cleanup() {
    python3 -I -B -c '
import shutil, sys
from pathlib import Path
d = Path(sys.argv[1])
if d.parent != Path.cwd() or d.is_symlink() or not d.name.startswith(".replay."):
    raise ValueError("bad scratch path")
shutil.rmtree(d)
' "$scratch"
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM
export TMPDIR="$scratch" TEMP="$scratch" TMP="$scratch" HOME="$scratch" XDG_CACHE_HOME="$scratch/cache"
export TEXMFVAR="$scratch/var" TEXMFCONFIG="$scratch/config" TEXMFCACHE="$scratch/cache"
run_check() {
    python3 -I -B -W error "verify/$1.py"
}
python3 -I -B -W error verify/integrity.py "$@"
python3 --version
for task in motion levels area cascade powers orbits modulus transfer; do
    run_check "$task"
done
count=0
reject() {
    if python3 -I -B -W error "verify/$1.py" "$2" >"$scratch/control" 2>&1; then
        echo "Unexpected acceptance of $1 $2" >&2
        exit 1
    fi
    last=$(tail -1 "$scratch/control")
    if [ "$last" != "ValueError: $3" ]; then
        cat "$scratch/control" >&2
        exit 1
    fi
    count=$((count+1))
    printf 'PASS rejected %s %s (%s)\n' "$1" "$2" "$3"
}
reject motion stretch 'radial area'
reject motion convect 'radial commutator'
reject motion pole 'centrifugal commutator'
reject motion flux 'continuity mismatch'
reject levels skew 'skew average'
reject levels chain 'two measure identity'
reject levels curvature 'two measure identity'
reject levels double 'two measure identity'
reject levels edge 'two measure identity'
reject area angle 'canonical speed'
reject area jacobian 'strip measure'
reject area slope 'graph derivative'
reject area time 'Hamiltonian shift'
reject cascade detune 'positive cascade'
reject cascade half 'positive cascade'
reject cascade index 'off diagonal test'
reject cascade sign 'positive cascade'
reject cascade uncoupled 'coupled field'
reject powers core 'deleted core'
reject powers division 'divided error'
reject powers enlarge 'first fraction'
reject powers narrow 'first fraction'
reject powers shift 'divided error'
reject powers trace 'trace gain'
reject powers weight 'deleted core'
reject powers wrong-degree 'quadratic selection'
reject orbits anomaly 'crossing normalization'
reject orbits measure 'crossing normalization'
reject orbits frequency 'two turn logarithm'
reject orbits radius 'two turn logarithm'
reject orbits turn 'two turn logarithm'
reject modulus plain 'slope integral'
reject modulus uncap 'concave cap'
reject modulus odd 'symmetric deletion'
reject modulus one-sided 'symmetric deletion'
reject transfer slot 'angular derivative transfer'
reject transfer product 'angular derivative transfer'
reject transfer sign 'angular derivative transfer'
reject transfer endpoint 'angular derivative transfer'
test "$count" -eq 39
(
    cd paper
    for pass in 1 2 3; do
        pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode \
            -output-directory="$scratch" main.tex >"$scratch/pass$pass.log" 2>&1 || {
                tail -50 "$scratch/pass$pass.log" >&2
                exit 1
            }
    done
    test -s "$scratch/main.log"
    grep -q 'Output written on' "$scratch/main.log"
    if grep -Ei '(^!|(^|[[:space:]])warning|overfull|underfull|missing character|undefined reference|rerun to get|multiply defined)' "$scratch/main.log" "$scratch/pass2.log" "$scratch/pass3.log"; then
        echo 'Final typesetting diagnostics detected' >&2
        exit 1
    fi
    cmp main.pdf "$scratch/main.pdf"
)
python3 -I -B -W error verify/integrity.py --built "$@"
printf 'PASS byte-identical PDF, clean final log, eight diagnostics and %s rejected controls\n' "$count"
