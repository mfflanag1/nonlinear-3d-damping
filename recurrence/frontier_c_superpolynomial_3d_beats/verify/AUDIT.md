# 16C · Verification and limits

19 December 2026 · [Result](../STATUS.md) · [Proof guide](../HANDOFF.md)

The evidence is a proposed analytic proof, seven TeX sources, a 25-page manuscript, two independent diagnostic programs and the replay records. The paper has 11 numbered results and 37 labeled equations. The local review included a second Codex reading of the angular argument and spot checks of the rendered pages. Independent mathematical review is pending. No numerical value from the programs is used as a proof input. **Rung 7 remains open.**

## Analytic dependencies and checks

The 32 paths in [INPUTS.sha256](INPUTS.sha256) cover the contract, local 10B, 11A, 13B and 15C materials and background geometry and response sources. The proof uses the whole-star inverse even when the two active patches are very small. The physical work and block estimates rely on the cited versions. The dependence on previous results and the order of limits are discussed in [the proof guide](../HANDOFF.md).

| Point checked | Failure to guard against |
|---|---|
| Spectral gap in Lemma 2, fixed symmetry in each train | Replacing the full inverse by a truncated density or omitting a great-circle factor changes the spectral comparison. |
| (4.2)–(4.5), including the first allowed longitude | A loss at the poles would prevent the derivative estimate on the bare signed response. Smooth projection terms must still be charged. |
| (5.2)–(5.7), support and order of composition | The five-derivative gain needs two factors. Treating the bare term that way would bypass the polar estimate without justification. |
| (6.4)–(6.7), complete work and fitted gap | Only the full profile attains the accuracy used in the work estimate. The final measurement must also handle translations of the original centered star. |
| Sections 7 and 8 | Distinguish sharp restrictions on specific inequalities from impossibility of a different construction. The singular test in Proposition 10 is not identified as stellar forcing. The gradient lower bound in Corollary 11 uses 15C Theorem 13. |

The result allows \(m\) to be arbitrarily large **before** choosing \(b,\delta\). The degree and constants vary, and \(mb\) remains bounded. There is no uniform Gevrey bound, no established super-polynomial physical lifetime and no all-time conclusion.

## Independent diagnostics

[Exact rational program](exact.py) · [Recorded output](exact.log)

* A diagonal change of coordinates eliminates the square roots of the Jacobi coefficients. Three finite vectors, one at \(u=404010000\), give exact agreement between direct multiplication and the factored commutator. Dropping the third difference changes all three answers.
* The two contributions to the asymptotic coefficient are combined at 174 choices of longitude and power. Borderline and negative values test strictness. Direct binomial coefficients check 101 adjacent even degrees. Dropping the circle average reverses the inequality.
* Seven fixed contrast orders exercise the power estimates, including \(10\) and \(1003/4\). Enlarging the cutoff, taking endpoint detuning or spending a fixed power uniformly violates a margin. Eight pairs of old thresholds test the mixed cost at ten. Omitting the angular momentum weight changes the edge estimate. The speed-strip tests compare singular and bounded amplitudes.

[Independent floating-point program](numerical.py) · [Recorded output](numerical.log)

* Direct tridiagonal multiplication on logarithmic annuli of width \(6.5\) tests the asymptotic quotient **with** the finite-width correction \(r(\pi/6.5)^2\). The finer values approach the prediction within 0.05. At \(r=8\) the sign changes between \(u=2\) and \(u=5\). A finite-width sample at the critical power need not be zero.
* Spherical quadrature in a rotated frame tests a degree-12 pair at three phases against a single rotor of constant norm. The reduced degree is for the diagnostic only. This checks the extracted angular observable. The fitted translation argument is analytic.
* Harmonic radial flight samples integrate the free radial Green function for two radius ratios. Tuned signs cancel a mean. Disjoint means eliminate the squared cross term. The model omits the stellar polarization, which is bounded separately in the proof.

## Offline procedure

From the package root, run

```sh
sh verify/reproduce.sh --with-inputs
```

The wrapper runs [replay.py](replay.py) with isolated standard-library Python, bytecode disabled and warnings promoted to exceptions. The build environment used here has Python 3.15.0, pdfTeX 3.141592653-2.6-1.40.29 from TeX Live 2026 and Poppler 26.02.0. Byte comparison is tied to this toolchain, including installed fonts and TeX packages.

1. Check the exact local inventory, every [package hash](../PACKAGE.sha256), the local unfiled [receipt](../milestone.json) and its evidence, the TeX includes and the [input manifest](INPUTS.sha256). With `--with-inputs` also hash the read-only external files and compare line 3 of the contract with the TeX, status and handoff. Omitting the flag skips those external reads.
2. Run the two independent scripts and require empty standard error and byte equality to the recorded outputs. Each paired control must fail its proposed identity, sign, selection rule or strict estimate as specified in the script. The scripts raise an error if a required distinction disappears.
3. In two fresh directories inside the package, run [build.sh](build.sh) with shell escape disabled and a fixed epoch. Each build takes three passes. The last two auxiliary files must agree. Reject final TeX warnings, missing glyphs, unresolved references and bad boxes. Extract every page, rasterize at a common scale and check text and ink coverage, result numbering and reference labels. Require byte equality to both [main.pdf](../paper/main.pdf) and the [build record](build.log). Remove the temporary trees and recheck the inventory.

The receipt binds the evidence files. The package manifest also covers the receipt and omits only its own digest. The provisional lane identifier and base are local metadata. The procedure does not file the receipt or run any predecessor build. Pinning a manuscript identifies an input version without validating its mathematics. The automated page tests detect empty pages and common typesetting errors. They cannot certify the visual quality of every formula.
