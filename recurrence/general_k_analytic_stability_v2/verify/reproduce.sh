#!/bin/sh
# Run from any directory with sh path/to/verify/reproduce.sh.
set -eu
umask 077
cd "$(dirname "$0")/.."
base=$(pwd -P)
export LC_ALL=C TZ=UTC PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export NUMEXPR_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1
export SOURCE_DATE_EPOCH=1735689600 FORCE_SOURCE_DATE=1
export TMPDIR="$base"
work=$(mktemp -d "$base/.replay.XXXXXXXX")
cleanup() {
    python3 -I -B - "$work" <<'PY'
import pathlib, shutil, sys
path = pathlib.Path(sys.argv[1])
if path.parent.resolve() != pathlib.Path.cwd() or not path.name.startswith(".replay."):
    raise ValueError("unexpected scratch path")
shutil.rmtree(path)
PY
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM
export TMPDIR="$work" TEXMFVAR="$work/var" TEXMFCONFIG="$work/config"

python3 -I -B verify/integrity.py
python3 -I -B verify/profile.py
python3 -I -B verify/plummer.py
python3 -I -B verify/checks.py
python3 -I -B verify/repairs.py
python3 -I -B verify/finite_radius.py

reject() {
    if python3 -I -B "verify/$1.py" "$2" > "$work/control.log" 2>&1; then
        echo "Negative control unexpectedly passed $2" >&2
        exit 1
    fi
    grep -Fx "ValueError: $3" "$work/control.log" > /dev/null || {
        cat "$work/control.log" >&2
        exit 1
    }
    printf 'PASS rejected %s (%s)\n' "$2" "$3"
}
reject profile --wrong-power 'dipole constant'
reject plummer --reverse-twist 'fixed energy derivative'
reject checks --omit-order 'equatorial sum'
reject checks --reverse-translation 'translation identity'
reject checks --unprojected 'zero projection'
reject checks --invert-time 'transport scaling'
reject checks --bad-crossing 'crossing polynomial'
reject checks --reverse-phase 'resonance phase'
reject checks --wrong-saddle 'parabolic contour'
reject repairs --change-phase 'section two hash'
reject repairs --bad-center 'center Hessian'
reject repairs --drop-factor 'symmetric turn Jacobian'
reject repairs --omit-radial-scale 'radial azimuth scale'
reject repairs --lose-overlap 'overlap propagation'
reject repairs --short-radius 'Cauchy radius'
reject repairs --bad-interpolation 'tail interpolation'
reject finite_radius --fixed-lambda 'finite-star fixed-energy derivative'

(
    cd paper
    for pass in 1 2 3; do
        pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode \
            -output-directory="$work" main.tex > "$work/latex-$pass.log" || {
            tail -n 35 "$work/latex-$pass.log" >&2
            exit 1
        }
    done
    if grep -E '(^!|Warning|pdfTeX warning|Overfull|Underfull|Missing character|undefined reference)' "$work/main.log"; then
        echo "Unclean final typesetting pass" >&2
        exit 1
    fi
    cmp main.pdf "$work/main.pdf"
    grep 'Output written' "$work/main.log"
)
python3 -I -B verify/integrity.py
printf 'PASS zero final warnings and boxes, rebuilt PDF byte-identical, 17 controls rejected.\n'
