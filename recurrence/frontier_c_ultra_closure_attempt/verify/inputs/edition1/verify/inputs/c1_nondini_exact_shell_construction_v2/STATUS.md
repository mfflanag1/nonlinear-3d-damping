# Exact obstructions for periodic exterior shells · v2

18 December 2026 · Analytic research draft · Independent v2 proof review pending

[Manuscript](paper/main.pdf) · [LaTeX](paper/main.tex) · [Handoff](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Replay](verify/reproduce.sh) · [Manifest](PACKAGE.sha256)

**The unrestricted bare \(C^1\) question and Rung 7 remain open.** This package gives two restricted exact nonexistence theorems and a necessary condition at a hyperbolic point. It does not construct an exact nonstationary shell, prove universal rigidity, or determine the exact threshold between Lipschitz, \(C^1\) and small Dini norms. All statements concern an exterior shell separated from a positive stationary star. The periodic results use a fixed period and a fixed compact box.

## Changes from v1

The [independent report](../independent_audit_c1_nondini_exact_20261218/REVIEW_C1_NONDINI_EXACT.md#2-findings) on [v1](../c1_nondini_exact_shell_construction/paper/main.pdf) recorded 0 F, 0 SG, 1 LRG, 0 FS and 5 ES. This revision addresses all six findings. The independent review applies to v1 alone. The v2 replay checks all 13 result labels and 42 equation labels against their original numbers.

| v1 finding | Resolution in v2 |
|---|---|
| LRG-1 · Lemma 3 | [Pages 5–6](paper/main.pdf#page=5) prove the \(C^2\) base case, give the transfer recurrence for the \(q\)-th radial derivative of the integrated density, count the required derivatives through order \(j-1\), and pass from smooth weights to the cusp at fixed \(w\). |
| ES-1 · Notation | [Page 2](paper/main.pdf#page=2) lists the local meanings by argument. |
| ES-2 · Periodicity | Proposition 2 states the periodicity needed to preserve the level. Theorem 4 explicitly uses the \(2\pi\)-periodic class throughout. Theorem 1 still needs no period. |
| ES-3 · Birkhoff source | [§3.3](paper/main.pdf#page=8) cites [Herman, Chapter I](https://www.numdam.org/item/AST_1983__103-104__1_0/) and specifies the inverse twist map to which the graph theorem applies. |
| ES-4 · Compressed proofs | [Pages 8–9](paper/main.pdf#page=8) develop the cylinder extension, boundary invariance and Lemma 5. [Pages 12–14](paper/main.pdf#page=12) detail the density transfer and Taylor estimates. [Pages 16–18](paper/main.pdf#page=16) give the norm and trace bounds and separate the two limits in Proposition 10. |
| ES-5 · Receipt scope | Both the summary and work record in [milestone.json](milestone.json) specify (3.6), (3.7), (7.8), fixed \(K\), the period, the amplitude ceiling and sufficiently small \(w\). |

## What the construction actually tests

| Mechanism | Result | Remaining freedom |
|---|---|---|
| Local integrable changes of radial coordinates | Theorem 1 forces stationarity if each regular patch has an area-preserving velocity common to an open interval of angular momenta. The velocity may depend on \(t,r,p\) and the patch. Finitely many separately transported populations may overlap. | A conjugacy that depends essentially on \(L\) is outside the hypothesis. |
| Exact tuning of one connected transition | Theorem 4 finds a coupled obstruction at any prescribed first extra temporal order \(K\ge 2\). The normalized Poisson response violates transport on \((m,n)=(K-1,K)\). Proposition 10 controls the other time modes of an exact candidate. | The upper edge is selected for each fixed \(K\). A uniform high-order estimate for the original shrinking edge is missing. |
| Multiple weights | For a fixed order the test persists under changes preserving the two moments (3.3), with the stated smoothness in \(L\), taper and strict increase of the primitive. The separable test is relatively open and dense for the selected momentum interval. | Changing the moments can change (7.8). Cancellation of this one limit would still leave other conditions. |
| Flat levels and islands | Dense open flat gaps force zero continuous radial gradient on their closure. Proposition 2 excludes hyperbolic points even at critical points on levels with bounded strip area per unit value. Lemma 8 permits singular continuous dependence on area. | Rational numbers alone do not produce dense open gaps. At a plateau there can be an atom, and a jump in the area label interrupts the proof. |

## Exact theorem versus approximation

Normalize the central mass to one and the period to \(2\pi\). Let \(s=c_Y(L)-E_Y\) be tuned to the fundamental in the actual equilibrium field. The slope on \(w<s<\Delta_K\) has a strictly increasing primitive. One can choose the same box, period and momentum bump for every fixed \(K\). The proof uses a countable intersection for the common bump. It does not specify one explicit bump numerically.

For each fixed \(K\), all sufficiently small \(w\), weights passing (7.8) and the tuning (3.7), **Theorem 4(b)** gives stationarity of every classical \(2\pi\)-periodic exact candidate with \(a_F\le w^{12}\) and the prescribed superlevel areas and topology (3.6). At time zero, for each interior momentum, all intermediate superlevel sets must be Jordan discs with essential boundary in a buffered noncircular annulus and the same areas as the equilibrium discs. This includes momentum-dependent deformations of those discs. The proof derives the level graphs, uses no derivative in a branch parameter and has no lower bound on \(a_F\). It excludes exact solutions arbitrarily far below the approximate amplitude inside this class.

Theorem 4(c) produces a periodic profile with its own Poisson field and **nonzero transport defect**, bounded above by \(C_K\kappa a^K w^{-2(K-1)}\) at \(a=w^{20}\). The choice of \(\kappa\) can differ from the linear crossing. For the basic cusp law \(\varepsilon\asymp\kappa\asymp1/\log(1/w)\), where \(\varepsilon\) denotes physical shell size, and \(a_F\asymp a\). The distribution has a genuinely non-Dini velocity derivative with a common inverse logarithmic modulus.

Corollary 13 gives the alternative modulus \(C_{K,\mu}\varepsilon\mu\) along \(w\downarrow0\) with \(\mu(w)\ge w^{1/4}\), for any continuous increasing concave non-Dini modulus. The tuning integral then becomes \(J_\mu(w)\). For an inverse logarithm near zero the condition holds eventually, and the approximate law has \(\log\log(1/a_F)\asymp_{K,\mu}1/\varepsilon\).

## Key gap

The earlier main sequence has \(\Delta=\sqrt w\). Its first new index grows like \(w^{-1/2}\). Here \(\Delta_K\) stays fixed as \(w\) decreases. Neither the constants nor the tested overlap are controlled along that moving index. General active sets may also have holes, several components, and value distributions outside (3.6).

## Package state

Run `sh verify/reproduce.sh --with-inputs` from this directory to check both manifests, all eight diagnostics, 39 deliberately altered cases and a byte-identical 24-page PDF with clean final TeX logs. Omit the switch for standalone replay. No numerical value enters a proof. The pending [milestone](milestone.json) is local and unfiled. The v2 work used no external model and made no registry update or submission.
