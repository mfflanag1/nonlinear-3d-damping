# Track B Positive · 17 December 2026

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Self-audit](verify/AUDIT.md) · [Handoff](HANDOFF.md)

**Research status.** The statements below have author proofs in this packet. Independent mathematical review is pending. The full Rung 7 question remains open. The star is the original isotropic Lane–Emden equilibrium with \(1<k<7/2\), no point mass. The solutions are nonnegative and classical with the stellar mass, zero first moment and zero momentum. No angular symmetry is imposed.

## Proved in the draft

1. **All polynomial defects vanish.** Theorem 1, Lemma 4 and Proposition 5 treat Track A equation (11) at any origin. Under a common stellar box and a uniform phase \(L^2\) bound \(Cd\), take \(d\to0\) on intervals of length \(S/d\). There is no variance hypothesis. The real **sum** of equal-frequency cross terms vanishes, separately for work and torque. Localized temporal Fourier transforms and compactness of the Poisson force pass this to packets with only scalar weak residual estimates. This includes the normalized nonlinear sequence. A signed source from the fluctuations is impossible in this class. The proof makes no assertion that the fast variance is positive, zero or decaying.
2. **Closed slow equation.** The subsequential projected phase error \(A\) determines the even potential \(V=\mathcal R A\) and obeys divergence-free transport on almost every sphere of orbital normals. Zero initial projection gives \(A=V=0\). Theorem 1 also applies in the translated launch setting below, at \(d=\sqrt\varepsilon\), without a future support restriction. The same statement in the original frame holds on the initial time range with a launch margin.
3. **Actual hard confinement from launch data.** Theorem 2 takes a fixed compact launch, \(\|f_0-f_*\|_\infty\le\varepsilon\), and support in \(E\le e_a-\Delta_0\), with \(e_0<e_a<e_b<e_0/2\) and a fixed positive gap. Throughout \(|t|\le d^{-1-\beta}\) in the original frame the support stays below \(e_a\) and the instantaneous phase and force errors are \(O(d^{1+3\beta/2})\). Here \(d=\sqrt\varepsilon,\ \beta=1/(80N)\), where \(N\) is a finite order for the fixed star and collar in Lemma 3. No numerical value of \(N\) is certified. This includes every fixed \(S/\sqrt\varepsilon\) for sufficiently small launch error. A Cartesian \(C^1\) launch bound suffices with the same support restrictions.
4. **Weighted tails at arbitrary times.** For fixed compact launches with the same height bound, a local center has speed \(O(\varepsilon)\). In those coordinates the all-time phase and force errors are \(O(\sqrt\varepsilon)\). Above any fixed \(e>e_0\) the mass plus velocity second moment is \(O_e(\varepsilon)\) and the tail field in \(\dot H^1\) is \(O_e(\varepsilon^{5/6})\). Proposition 6 uses exact localized work, including the derivative of the cutoff and center motion. Equation (16) bounds the instantaneous difference from the raw work on the finite box by \(O_P(d^{8/3}+d^3)\). The all-time claim concerns the object's translated frame. Inversion-symmetric launches keep that center fixed.
5. **Filtered degree two.** Theorem 10 gives the whole-line bound \(C\varepsilon^{11/18}\) at bandwidth \(\varepsilon^{1/9}\) with zero response at zero, and the same late upper bound on the half-line. For general launches the old bandwidth \(\varepsilon^{1/18}\) still gives \(\varepsilon^{5/9}\). The narrow-band result is in the translated frame or on a common box with the corresponding height and phase bounds.
6. **Launch inside \(E\le e_0\).** Corollary 11 gives a stronger all-time translated amplitude \(a_\varepsilon\), equal to \(\varepsilon\) for \(k<2\), \(\varepsilon\sqrt{1+|\log\varepsilon|}\) for \(k=2\), and \(\varepsilon^{1/2+1/k}\) for \(k>2\). Hard confinement lasts through \(c/[a_\varepsilon(1+|\log a_\varepsilon|)^{5/4}]\). The filtered estimate improves to \(C a_\varepsilon\varepsilon^{1/18}\) at the old bandwidth. At the smaller amplitude scale zero initial projection needs checking when \(k<2\).

## Counterexamples and obstructions

- The odd-inversion pair on page 5 satisfies Poisson and \(\Pi h=0\) but has nonzero mean torque against \(L_3^2\). It violates the fast equation. It cannot witness a defect for nonlinear VP.
- A distant cloud of mass \(\varepsilon\) at distance of order \(1/\varepsilon\) can balance a displaced star exactly. Weighted mass and velocity bounds alone permit this and permit an unbounded second angular-momentum moment. Section 10 gives a static example. It does not establish dynamical escape.
- An energy-only Casimir controls tests of \(E\). For a mixed polynomial its partial derivative in energy can depend on angular momentum. Separate cancellation in Lemma 4 covers that gap.

## Floating-point diagnostics

[Orbit log](verify/orbits.log) covers 688 fixed-turn samples on four Lane–Emden profiles and direct Cartesian returns. The forced torus tests suppress signed work and torque and reject a spurious phase shift. [Impulse log](verify/impulse.log) checks a free two-time kernel and high-velocity concentration. [Exact algebra](verify/identities.log) includes nonzero ordered terms and a Poisson-consistent false positive. None of the probes is a computed nonlinear trajectory or an existence test for a stellar eigenmode.

## Rung 7 Track B contract

| Requirement | Disposition | Boundary |
|---|---|---|
| Same unperturbed 3D star, no point mass | Met | Compact classical launches, conserved mass and centered data |
| Future box from a launch collar | Met on a growing interval | Fixed-frame support through \(\varepsilon^{-1/2-1/(160N)}\) |
| All-time quantitative stability and small escaping mass | Met up to translation | Weighted mass, force norm and localized tests only |
| Signed finite tests, odd means, inverse-amplitude compactness | Met | Proposition 6 and Theorem 1, arbitrary origins in the indicated frames |
| Resolve equation (11) for all fixed polynomials | Met in the stated limit | No fast defect, no convergence rate for the compactness argument |
| All-time common compact support for an open 3D class | **Open** | The first-exit estimates have a finite time budget |
| One selected shape for a fixed launch as \(t\to\infty\) | **Open** | Subsequence limits as launch size goes to zero do not settle this |
| Equilibrium realizing such a limit, including required regularity | **Open** | No claim of existence from the new estimates |
| Full positive Rung 7 theorem | **Open** | No conclusion about the separate instability route |

## Still open

The sharpest pending issues are all-time restart of the work and impulse estimates, selection for a single orbit and realizability by a stationary solution. The existence of fast power, quantitative cancellation of the defect, uniqueness for nonzero slow data and arbitrary uncut high moments are also undecided. No independent verification or release is implied.
