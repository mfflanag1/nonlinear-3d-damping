#!/bin/sh
# Run from the fable_existence directory: sh verify/reproduce.sh   (about 7 minutes, one process at a time)
# Checks the package pins, reruns every script against its stored log byte for byte, rebuilds the paper without warnings, compares the PDF text.
set -eu
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
base=$PWD; py=/Users/maxf/miniforge3/bin/python3
scratch=$(mktemp -d "${TMPDIR:-/tmp}/fable_existence.XXXXXXXX"); trap 'rm -rf "$scratch"' EXIT
pins() { nice -n 10 shasum -a 256 -c PACKAGE.sha256 >/dev/null; }
run() { name=$1; shift; (cd verify && nice -n 10 "$py" -B "$name.py" "$@") > "$scratch/tool.log"; cmp "$scratch/tool.log" "verify/$name.log"; echo "same log: $name"; }
pins
run d1_radial_spectrum 1.0000 1.0500 1.1000 1.2000 1.2300 1.2400 1.2500 1.3000 1.5000 1.7500 2.0000 2.5000 3.0000 3.2000 3.3500 3.4500 3.4900 
for s in static_flow_growth d1_harmonic_check d1_threshold d1_quadrupole_bands dipole_identity dipole_slow dipole_finite gap_mode frequency_bound c1_size c1_shell_kepler c1_shell_misaligned c1_shell_selfconsistent c1_shell_controls; do run $s; done
( cd verify
  nice -n 10 "$py" -B c1_shell_nonlinear.py 0.30 1e-3 700 1e-4 12000 0.05 1 "$scratch/valley_short.npz"
  nice -n 10 "$py" -B c1_shell_nonlinear.py 0.30 1e-3 700 1e-4 12000 0.05 -1 "$scratch/hump_short.npz"
  nice -n 10 "$py" -B c1_shell_nonlinear_analysis.py "$scratch/valley_short.npz" "$scratch/hump_short.npz" ) > "$scratch/tool.log"
cmp "$scratch/tool.log" verify/c1_shell_nonlinear_short.log; echo "same log: c1_shell_nonlinear_short"
cp paper/main.tex "$scratch/"
( cd "$scratch"
  for pass in 1 2 3; do nice -n 10 pdflatex -halt-on-error -interaction=nonstopmode main.tex > build.log; done
  if grep -iE '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|Missing character|undefined' main.log; then exit 1; fi
  grep 'Output written' main.log
  nice -n 10 pdftotext -layout main.pdf rebuilt.txt; nice -n 10 pdftotext -layout "$base/paper/main.pdf" shipped.txt; cmp rebuilt.txt shipped.txt )
pins
echo 'PASS fable_existence: package pins, byte-exact logs, warning-free build, matching PDF text'
