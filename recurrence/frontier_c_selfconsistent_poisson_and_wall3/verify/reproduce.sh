#!/bin/sh
# All temporary output belongs to this packet. No install, network or filing.
set -eu
case "$#" in
    0) inputs=no ;;
    1) if [ "$1" = --with-inputs ]; then inputs=yes
       else echo "usage: sh verify/reproduce.sh [--with-inputs]" >&2; exit 2; fi ;;
    *) echo "usage: sh verify/reproduce.sh [--with-inputs]" >&2; exit 2 ;;
esac
CDPATH=
cd "$(dirname "$0")/.."
export TZ=UTC LC_ALL=C SOURCE_DATE_EPOCH=1797638400 FORCE_SOURCE_DATE=1
export PYTHONDONTWRITEBYTECODE=1
job=$(mktemp -d "$PWD/.replay.XXXXXXXX")
cleanup_packet_build() {
    case "$job" in "$PWD"/.replay.????????) ;; *) return 1 ;; esac
    for replica in one two; do
        for file in main.aux main.log main.out main.pdf pass1 pass2 pass3 report; do
            output="$job/$replica/$file"
            if [ -f "$output" ]; then rm "$output"; fi
        done
        if [ -d "$job/$replica" ]; then rmdir "$job/$replica"; fi
    done
    for file in exact.log numerical.log; do
        if [ -f "$job/$file" ]; then rm "$job/$file"; fi
    done
    rmdir "$job"
}
trap cleanup_packet_build EXIT
trap 'exit 1' HUP INT TERM
export TMPDIR="$job" TEXMFVAR="$job/tex-var" TEXMFCONFIG="$job/tex-config"
export VARTEXFONTS="$job/tex-fonts"
shasum -a 256 -c PACKAGE.sha256
if [ "$inputs" = yes ]; then shasum -a 256 -c verify/INPUTS.sha256; fi
python3 -B verify/check.py --package
for diag in exact numerical; do
    python3 -B "verify/$diag.py" > "$job/$diag.log"
    cmp "$job/$diag.log" "verify/$diag.log"
    tail -1 "$job/$diag.log"
done
for replica in one two; do
    sub="$job/$replica"
    mkdir "$sub"
    for pass in 1 2 3; do
        pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error \
            -file-line-error -output-directory="$sub" paper/main.tex > "$sub/pass$pass" \
            || { tail -60 "$sub/pass$pass"; exit 1; }
    done
    python3 -B verify/check.py "$sub" > "$sub/report"
    cmp "$sub/report" verify/build.log
    cmp "$sub/main.pdf" paper/main.pdf
done
cmp "$job/one/main.pdf" "$job/two/main.pdf"
cat "$job/one/report"
echo "PASS  Two fresh builds match paper/main.pdf byte for byte."
