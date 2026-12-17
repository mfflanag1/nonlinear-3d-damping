# Forward XXV · Regular levels at the trapping scale

13 December 2026 · [Paper](paper/main.pdf) · [Source](paper/main.tex) · [Proof checks](verify/AUDIT.md) · [Reentry](HANDOFF.md)

**The draft reaches the square scale for regular nonzero frequencies in every fixed spherical degree and axial order.** Independent mathematical review is pending for the proof and the inherited manuscript results. Rung 7 remains open.

## Decision and scope

Use the attractive three-dimensional Vlasov–Poisson equation without a point mass. The past equilibrium is a compact Lane–Emden star with \(1<k<7/2\) and a smooth counterrotating interior stream of strength \(\varepsilon\) and zero total spin. The solution is classical and nonnegative, with uniform phase convergence in the past, a past support margin, and a two-sided exponential bound on the force difference, its angular \(C^{1,\alpha}\) norm and a weighted spatial derivative. The parameter \(\delta\asymp\varepsilon^3\) is the inverse time scale and \(0<B\le K\delta^2\) is the envelope amplitude. Section 1 gives the exact assumptions.

Power refers to the time integral of squared spatial force in a frequency set, multiplied by \(\delta/(4\pi B^2)\), for the indicated potential projection. Frequency is physical. All conclusions hold for any fixed \(0<\alpha<1\).

| Manuscript conclusion | Range | Future phase visits |
| --- | --- | --- |
| Theorem 1. Power vanishes on compact regular nonzero sets in each fixed degree and order, including shifted embedded singularities | \(B\le K\delta^2\) | None |
| Corollary 2. Total monopole power vanishes, including the geometric values | Same amplitude, \(k>15/7\) | None |
| Corollary 2. The force peak is \(o(B)\) in spatial \(L^2\) and total power vanishes | \(B=O(\delta^{13/6})\) | (V) |

(V) requires strong subsequential phase \(L^1\) visits on every compact regular subband sufficiently close to radial orbits over each interior energy interval. Exact return suffices. The monopole has the further local test \(k+\tau>15/7\) with the one-sided surface exponent in [XXIV](../packets/paper/main.tex) (23).

## How the missing exponent is recovered

[XXIV](../packets/STATUS.md) needed a strict gain past \(1/3\) in a phase bound, leaving a gap of \(1/18\) even under the stronger angular hypothesis. The present draft reaches exactly \(1/3\) globally. It then gains a positive power on the tested source.

* A differentiated free time integral carries its own frequency gradient. Action integration by parts bounds it through critical points. A single terminal comparison controls ordered work with no short-block sum.
* The frequency pair cannot stay constant on an arc of a regular level. The proof continues the radial period to a circular orbit and computes a strictly negative determinant there. It requires no sign of the determinant on the entire action domain.
* Independent angle characters then couple on small transverse sets. Proportional ones use the weighted phase equation on a moving thin interval. The zero character of the derivative coupling vanishes. The resulting gain pays for both eliminations and the final positive-height inverse in XXIV.

The exponent in the source estimate can depend on the frequency and the degree. No uniform control near the exceptional set is asserted.

## Remaining problem

[XXII](../STATUS.md) restricts possible limiting power to point masses. The remaining nonzero possibilities for each degree lie at geometric exceptional values. These include critical values and edge or corner values excluded by the definition of regularity. Even nonspherical degrees can also have slow power without visits. A short force burst can escape any time-averaged obstruction. No existence or nonexistence conclusion for a recurrent single star, forward damping theorem for an open set, or claim of a sharp amplitude threshold follows here.
