# Analytic self-audit and replay

18 December 2026 · Independent mathematical review pending

[Paper](../paper/main.pdf) · [Source](../paper/main.tex) · [Result boundaries](../STATUS.md)

## Imported arguments

The exact nonlinear trajectory and the physical estimates are analytic. No computation, enclosed eigenvalue, numerical resonance count or spectral exclusion is an input.

| Source relative to package root | SHA256 as read | Use |
|---|---|---|
| ../track_b_slow_drift/paper/main.tex | 7853ffc311b63291a47b37cda60e716081f138cbacacada5eb0ce0dd5541a000 | §§2–4 for the static response, angular estimates, conservation and existence. §§7–9 for preparation bounds, charts, the block estimate (50), projected adiabatic estimate and clipped tangent bound. |
| ../track_b_alltime/paper/main.tex | e0a16aa700852deb8069e5ad52216fcd0fe86c5a7dcbbf8f76d1e43f7e74d578 | Underlying all-time phase and field estimates, orbital coordinates, tail control and coercive slice as stated in the preceding draft. |

The online status of those projects is immaterial to replay. The new estimates require the indicated analytic arguments to be valid. This audit does not independently certify those dependencies.

## Attempts to falsify the argument

| Possible failure | Check |
|---|---|
| Limiting the response itself to two shells | The input density is supported on a positive-area rectangle. The inverse \(D_2^{-1}\) is the full dressed stellar inverse. Two independent orbit averages suffice for rank by a positive Gram determinant. |
| Assuming global kernel positivity | Only continuity and strict positivity on the diagonal are used to choose a small rectangle. |
| Dropping the odd cubic | The two-profile torque in §3 is nonzero when the profiles are out of phase. Its odd time primitive is bounded because the nonzero difference frequency occurs in the numerator too. A pure dipole-plus-two-quadrupole truncation loses that term. |
| Missing a non-rigid local rotation | With zero cubic harmonic, evaluate the remaining linear bracket on a principal basis of the first tensor. It vanishes and the two quadratics are proportional. The eigenvalue gap, conservation and overlap then force rigidity in Proposition 3.2. |
| Using a single global orientation convention | The operator \(F\) is the norm of the sum of two equivariant field extractions. Its Lipschitz bound applies separately to each fresh rotation and to every field template. |
| Exponential loss at the dipole frequency | In Lemma 3.3 the dipole is \(Jn_3\) throughout the active rectangle. Skewness holds for the self-adjoint restricted response there. The source in the squared error starts at order \(\varepsilon\) times squared error. No late physical angular-momentum conservation is invoked. |
| Boundary singularities in the physical launch | Both the positive-set edge and the sides of the active label set are cut in the initial tangent. The cutoff scale is a sufficiently small power of \(\delta\). This makes the perturbation small in Cartesian \(C^1\) while preserving rotational mean and inversion. |
| Exterior matter or a division by vanishing \(w\) | The clipped variable is defined only on the retained stellar core. The full strong convexity cost controls the remainder. The original bounds keep the exterior price and use a separate tail field estimate. |
| Using a nonuniform time-dependent block test | On each full block the initial test is frozen, the ending test expanded to second order in slow time and the linear term replaced by the initial pairing via the short-interval bound. The label-boundary approximation is paid at the outer endpoints only. |
| A label derivative in the exponential | The angular flow keeps labels fixed. In differentiating a test, tangential derivatives at highest label order see only angular strain. Label derivatives of the field multiply terms with fewer label derivatives. The resulting growth is polynomial in smoothing losses and exponential in integrated angular strain. |
| An unjustified strain bootstrap | The unweighted angular bound first controls one whole block by a logarithm. The improved bound controls preceding blocks by a constant or \(C\varepsilon\). The crude one-block cost fits the strict margin in either direction of time. |
| Inferring a periodic exact solution | The leading field is periodic modulo rotations. The approximation estimate loses control at long time for every fixed \(\varepsilon\). The distinction applies to the slow trajectory and to the true stellar trajectory. |

## Appendix A

On a triaxial sphere compare the two signs of the first coordinate while keeping the third positive. Smoothness across the regular separatrix then forces zero jets of the odd commuting remainder. Only its **time derivative** needs to be polynomial. At a uniaxial value the derivative of a moving order-one term can create order two. The proof retains this term. The argument works on intervals of constant spectral type, followed by continuity at transitions.

Four distinct projective directions determine a homogeneous binary cubic. The determinant identity in the proof leaves a cubic with nonzero leading coefficient after two linear constraints. This gives finitely many simultaneous rotation orbits. The restriction to a continuous path matters.

The three-axis calculation checks the sign of the dipole rotation, vanishing sum of the matrices and a mixed cubic trace. The negative control changes one mutual response and yields nonzero residual. Neither test solves the almost-everywhere radial equations in §A.1. They remain an explicit hypothesis.

## Diagnostics and controls

The first [falsifier](falsify.py) was run before manuscript construction. It gives cross torque \(-32/9\) at a rational normal and checks that setting the mutual coupling to zero removes the two-shell toy obstruction. Equal and opposite angular speeds have different trace signatures. See [output](falsify.log).

The [beat checks](beats.py) compare angular gradients with the torque and primitive over 51 samples, reject the wrong sign and evaluate the cubic moment exactly. The extracted-sum observable alternates while the norm of either extraction alone stays constant. See [output](beats.log).

The [control script](controls.py) breaks reciprocity and the uniform dipole slope, tests why a pairing alone cannot imply norm saturation, and rejects accumulated endpoint errors and the uncorrected residual in illustrative symbolic exponent balances. It supplies no values of the exponents used in the proof. See [output](controls.log).

## Rebuilding

~~~sh
shasum -a 256 -c PACKAGE.sha256
sh verify/reproduce.sh
~~~

The [shell entry point](reproduce.sh) uses isolated Python 3 with the standard library and forces common thread pools to one. The [driver](replay.py) runs in disposable scratch storage beneath this package. The replay checks the manifest, compares all diagnostic logs, runs three local pdfLaTeX passes with shell escape disabled, rejects final-log warnings, missing characters and box problems, checks extracted text, renders every page to grayscale and compares the frozen PDF and [build log](build.log) byte for byte. The --pdf option skips the diagnostic runs. Maintainer options --record and --seal regenerate the outputs and checksum manifest, respectively.

The recorded toolchain is Python 3.15.0, TeX Live 2026 and Poppler 26.02.0. A different toolchain can change recorded bytes. Replay operates only in the local package and requires no sibling file. These checks test package integrity and illustrative failures. They cannot verify mathematical proofs.
