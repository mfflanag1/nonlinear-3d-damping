# Dependencies and scope

[Manuscript](paper/main.pdf) · [Claim limits](STATUS.md) · [Checks](verify/AUDIT.md)

The immediate predecessor is the local review archive with SHA-256 `42b2204ca3e23f7a8e7dd624049910c5cefa7a5608968ace9a63b17d959af864`. Its new [manuscript](inputs/work.pdf) and [source](inputs/work.tex), together with the two earlier manuscripts [Crossing](inputs/flux.pdf) and [Repeated central passages](inputs/passages.pdf) and their [first](inputs/flux.tex) and [second](inputs/passages.tex) sources, are included unchanged. The two auxiliary Python modules are also unchanged copies.

| New result | What it uses |
|---|---|
| Lemmas 1–3, Theorem 4 | The shell smoothing and orbit geometry in §§2–3 of *Repeated central passages* motivate the argument. The estimates used are given in the new draft, including a shorter elementary bisection which avoids the maximal path estimate. The experiment concerns a possible first exit for the same solution. |
| Theorem 5, Corollary 6 and Theorem 7 | The spectral conclusion follows from §§1–2, the fixed clock approximation and elementary Fourier estimates. The pulse clause of Theorem 5 also uses Theorem 4. The power version omits that clause and relaxes the frequency separation. |
| Theorem 8 and Lemma 9 | Uses the classical Cauchy theory and §§1–2 for bounded paths. The energy coercivity, angular coefficient estimates, comparison with the free packets and response bound are proved in §7. No result on the missing term of (54) enters the construction. The example is spherical and time dependent. The data are small in height, with fixed mass and connected support. |
| Theorem 10, Corollary 11 | Uses the shell calculation of Lemma 2, with the two low-speed estimates supplied in §8. Matching sharpness also uses Theorem 8. The upper bound itself needs no initial closeness and no force bound, just the indicated height and compact energy guard. |
| Theorem 12, Corollary 13 | The shorter comparison uses §§1–4, (54)–(56) of the **new draft** and elementary volume estimates. Its only motion across the long gap is the actual one. The longer comparison (57) uses **Lemma 5 of Repeated central passages**, specifically the first maximal estimate in its §5 with the fixed stellar potential. This brings in the companion's §§3–5, including the two-band work calculation. This extra input has not been independently recertified here. The free cancellation and the variational criterion are proved directly. |

References to the outstanding **old (54)** point to *Crossing a stellar energy barrier*. Its nonlinear term and the band-limited bound of Theorem 8 of *Nonlinear work in a stellar core* explain the starting question. They are not proof dependencies of the new conclusions.

For the existence input see Pfaffelmoser, *J. Differential Equations* 95 (1992), 281–303, also stated in [Bohun, Bouchut and Crippa, Theorem 1.1](https://cvgmt.sns.it/media/doc/paper/2591/vlasov-poisson.pdf#page=2). For context on the energy argument see [Lemou, Méhats and Raphaël on the variational approach](https://arxiv.org/abs/0904.2443) and [orbital stability](https://arxiv.org/abs/1007.4095). No claim uses a numerical positivity certification, a spectral exclusion or an apsidal-angle assumption.

## Reproduction environment

Run `sh verify/reproduce.sh` from this directory, or the root of an extracted review archive. It needs a POSIX shell, shasum, grep, cmp, pdfLaTeX, standard AMS and Latin Modern packages, geometry, mathtools, mathrsfs, microtype, xcolor, fancyhdr, hyperref, pdftotext, NumPy and SciPy. The interpreter defaults to /Users/maxf/miniforge3/bin/python3 and may be set with PASSAGE_BALANCE_PYTHON. Builds and diagnostics run serially at reduced priority with bytecode disabled and one numerical thread. Scratch lives in the sibling work/passage_balance/ directory. Byte comparisons may be version sensitive. The scripts require no network access.
