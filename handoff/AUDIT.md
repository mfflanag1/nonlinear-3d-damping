# Independent audit request · Forward XVI and XVII

Please act as a hostile independent mathematical referee. Audit the specific manuscripts below from first principles. Your job is to find the strongest false assertion or missing proof, then identify exactly what survives. No editing the authors’ work, no continuation of the recurrence research, no external delegation. I will bring your report to a separate Codex CLI session.

## Isolation and integrity

Work on this Mac at `/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping`. The private Git repository is `mfflanag1/nonlinear-3d-damping`. The baseline is tag `forward-xvii-audit-20261213`, commit `8a08350edbb137d532c1f3ef08351d71f1d4c939`. All project files are read-only except your new `independent_audit_forward_xvi_xvii_20261213/`. If that name exists, choose a fresh suffixed directory and report its path. Do not inspect concurrent `recurrence/` work. Do not touch sibling projects, including the radial tree. No pushes, commits, PDF writes to originals, registry updates, model routing or Colab. Use at most four workers, preferably serial, with single-threaded BLAS, `nice -n 10` and `/Users/maxf/miniforge3/bin/python3 -B`.

Use this setup from the project root in one shell. Replace only the output directory name if already occupied. The block stops if the baseline differs. Run diagnostics after deriving the critical formulas independently.

```sh
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
base=8a08350edbb137d532c1f3ef08351d71f1d4c939
test "$(git rev-parse 'forward-xvii-audit-20261213^{commit}')" = "$base"
out="$PWD/independent_audit_forward_xvi_xvii_20261213"
mkdir "$out"
mkdir "$out/copy" "$out/tmp" "$out/tests"
export TMPDIR="$out/tmp" MPLCONFIGDIR="$out/tmp" XDG_CACHE_HOME="$out/tmp"
nice -n 10 git archive -o "$out/tmp/pair.tar" "$base" tumbling passage
nice -n 10 tar -xf "$out/tmp/pair.tar" -C "$out/copy"
check_pair() (
  cd "$1"
  printf '%s\n' \
    'e71ef789f0f1054ff69315c0d87653b70a2d0afeb0798230ab9946f59d829de5  tumbling/verify/SHA256SUMS' \
    'a1ede4870f728d9ade602a227761e79a78b2b1885666ec5a5d40c5cde4f3e617  passage/verify/SHA256SUMS' \
    '323d794a20097df7ab8785c1aef277d88e23dc3f6a4560f92a708c4c946fae34  tumbling/paper/main.tex' \
    '373ae9b5871b3d9768f657212dabecac90390bf0cfc96ce8bc1c155a35a61198  passage/paper/main.tex' |
    nice -n 10 shasum -a 256 -c -
  for p in tumbling passage; do
    (cd "$p" && nice -n 10 shasum -a 256 -c verify/SHA256SUMS)
  done
)
check_pair "$PWD" > "$out/original-start.log"
check_pair "$out/copy" > "$out/copy-start.log"
```

Read `copy/tumbling/paper/main.tex` (XVI) and `copy/passage/paper/main.tex` (XVII) before the author audits, status pages and handoffs. Build a dependency graph. Verify cited inputs at the exact regularity and in the functional spaces required. Record any inaccessible input as unverified. Use the LaTeX line numbers and equation labels. No novelty judgment is needed.

## Priority questions

1. **XVII Theorem 5, especially (33).** Try to break symplectic endpoint rigidity first. Separate the auxiliary Hamiltonian with Hamiltonian function $f$ from physical transport. Test dense tori with merely smooth action weights, exactness on the occupied set, preservation of primitive cycles, changes of integer matrices across zeros and inactive sets, circular and radial degeneracies, poles and changes of axis. Check the identification of scale and index, shear at $k=2$ and the removal of the small-stream assumption. Independently verify scattering maps on nested collars, derivative losses and surjectivity on the occupied region under the precise two-sided hypotheses. Which individual-particle constraints survive if a step fails?
2. **XVI Theorems 1, 3 and 4.** Recompute the linear response including signs, angular projection, the slow frequency weight, boundary logarithm, positivity of the compressed slope and spectral roots. Seek failure at coalescing turns and the moving energy boundary. Check that one growing mode gives an actual classical ancient branch with the specified asymptotic, even with faster modes, and verify reversal. Give a separate verdict on this finite-branch result.
3. **XVI Theorem 9 and Lemma 10.** Try to violate the invisible-mode bound by concentrating unit-energy potentials near the center. Reconstruct the Abel half-derivative argument on its actual observation region. Check operator-norm boundary regularity, trace summability, real-axis exclusion, contour boundaries and deformation down to zero. Audit the quantifier order for infinitely many distinct frequencies at one fixed streaming amplitude. Do not infer that conclusion from individual branch asymptotics.
4. **XVII Theorem 1, Lemma 2 and Proposition 3.** First take the incoming and outgoing tails as inputs. Check joint reachability of the two projections by interior Hamiltonians, all moment constraints, the field energy sign, the quadratic energy and spin corrections, and the Lipschitz section through zero. Recompute both integral orientations, the central datum, and estimates uniform in visit length. Check the moving cutoff for $1<k<2$, endpoint continuation, phase derivative loss, reversibility and the exact scope of local exit.
5. **XVI Theorems 2, 6, 12 and Corollary 5.** Examine compactness of the time-one perturbation, left eigenvectors, invisible seed with all constraints, derivative bootstrap, change of spectral cuts, common confinement and the topology of the infinite limit. Challenge the exponential converse and its strong phase limit assumption. Separate bounds through an observation time from all-future confinement.
6. **XVII Theorem 4.** Check (24) for a relative error proportional to the newly inserted coefficient, the order of mode and amplitude selection, and the full rigid-motion optimization, including reflections and the translation modulus. Distinguish normalized diameter from an absolute force gap.
7. **XVII Lemma 6 and Theorem 7.** Audit the finite-dimensional linking with mean angles, uniform inverse, passage to a $C^1$ Hamiltonian, compactness and Sard argument, endpoint correction, isolation of the action and level, and parameter-uniform visit constants. Check for any implicit strengthening from phase separation to field separation.

Seek counterexamples and identify the weakest usable corrected hypotheses. Include independent non-tautological computations with a failing control for each numerical claim you test. Prioritize the two most fragile steps you identify. A cutoff transform or a model matrix is evidence only for that calculation. Report inconclusive tests. Reproduce the shipped checks separately on the copies and recheck the pins at close.

```sh
for p in tumbling passage; do
  (cd "$out/copy/$p" && sh verify/reproduce.sh) > "$out/$p-rebuild.log" 2>&1
done
check_pair "$out/copy" > "$out/copy-end.log"
check_pair "$PWD" > "$out/original-end.log"
cmp "$out/original-start.log" "$out/original-end.log"
cmp "$out/copy-start.log" "$out/copy-end.log"
```

## Return to me

Save `REVIEW.md`, independent scripts, logs and a file list with SHA-256 digests in your audit directory. Include a verdict per named result (holds, repairable gap, major gap, false, unchecked), exact source location, severity, minimal repair or counterexample and downstream impact. Give separate strongest surviving statements for a single outgoing branch, the infinite spectrum, local matching and global rigidity. Specify what Codex can safely use for recurrence, and everything you did not check. End with the full report path, report SHA-256, start and end integrity verdicts and a short pasteable summary. Leave the source unchanged.
