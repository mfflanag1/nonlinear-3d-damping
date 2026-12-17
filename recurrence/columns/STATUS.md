# Accumulation of gravitational echoes in a compact star

15 December 2026 · [20-page paper](paper/main.pdf) · [Source](paper/main.tex) · [Review guide](HANDOFF.md) · [Checks](verify/AUDIT.md) · [Proof inputs](DEPENDENCIES.md)

**Rung 7 remains open.** This manuscript resolves a proposed intermediate estimate in the negative and gives a matching positive estimate in a different time norm. It awaits independent mathematical review. The results concern the spherical classical gravitational Vlasov–Poisson equation in three dimensions without a point mass, near each fixed isotropic Lane–Emden star with \(1<k<7/2\).

## What fails

In the exact equation for the current, a test field can be inserted at a time \(s\) and transported along the actual solution. Call its response \(K_f(t,s)b\). Equation (32) of [Slow drift and orbital focusing in a compact star](inputs/slow_band/main.pdf) asks that the integrated late response vanish uniformly on the small-data stopping intervals. The new manuscript calls that statement (U).

**Theorem 1 and Corollaries 7 and 9 give a counterexample to (U).** One fixed smooth unit input \(b\) and the same scalar reading against \(b\) suffice. The launch errors tend to zero in phase \(C^1\), and both the launch signal (31) and the integrated physical current tend to zero on the tested horizons. The unshifted data retain the stellar positive set, mass, and superlevel areas at each positive angular momentum. The injection can alternatively be moved to time zero by restarting the solution, allowing the positive set to move.

On the same delayed windows the scalar response has all the following properties.

| Measurement | Outcome |
|---|---|
| Peak | Tends to zero |
| Time \(L^p\), every \(1\le p<2\) | Tends to infinity |
| Time Lorentz \(L^{2,q}\), every \(1\le q<2\) | Tends to infinity |
| Unweighted time \(L^2\) | Tends to zero |
| Time \(L^2\) with any prescribed weight tending to infinity | Can be made divergent by choosing the horizons for that weight |

The time \(L^2\) assertion uses Theorem 10 as well as the construction. An input distributed over time with bounded sum of local Lorentz norms can also produce divergent integrated output. The linear spectral condition (S) and computer estimates are unnecessary. The conditional implication in the earlier Proposition 13 survives. The first hypothesis (31) on the general class has not been decided.

## What survives

Write \(\varepsilon^2\) for an upper bound, up to a fixed factor, for the initial relative convex integral in Section 2. The upper estimates need only a common initial box and height bound, with small convex integral. They impose no subsequent phase derivative or confinement bound.

* **Proposition 8** bounds the signed history evaluated on the true current over every input subinterval by \(C\varepsilon\) in the full spatial field norm at every output time. This works at all times, even for a bounded-variation scalar weight with the corresponding cost. Absolute integration in output time can still cost \(C\varepsilon H\).
* **Theorem 10 and Corollary 12** control the unfiltered response difference from the stellar kernel against a fixed smooth observation supported on a sufficiently small positive annulus. For \(k\ge2\) any such smooth annular observation works. For every time of injection, the time \(L^2\) bound over the next \(H\) units is \(C_b(\varepsilon H+\varepsilon^{2k/(2k+1)}\sqrt H)\). The supremum over the unit ball of the input field space may be taken inside the time norm. Hence the error vanishes for \(\varepsilon H\to0\).
* **Arbitrarily late intervals** of length \(H\) have response root mean square at most \(C_b(H^{-1/2}+\sqrt\varepsilon)\) for inputs with primitive bounded by one, or \(C_b(H^{-1}+\varepsilon)^{5/12}\) for energy-unit inputs. The constants need not be uniform in the observation or stellar index. Neither bound forces decay at fixed positive \(\varepsilon\).
* **Lemma 11** proves \(\partial_\ell p(E,0)<0\) for the radial period, at fixed \(U_*(0)<E\le e_0\), where \(\ell\) is squared angular momentum. The proof includes the vacuum corner and does not establish monotonicity throughout the two-dimensional action domain.

## Consequence for the program

The large output uses an arbitrary input to a passive response. The actual signed history is small on the same windows. There is no example here of two infinite sequences of times with a fixed positive physical force separation on one permanently confined solution. There is also no proof that an open class selects a limiting equilibrium. The next target is a summable estimate on the **signed** history or its discrepancy from a local time average, with full spatial control. Uniform absolute tail bounds on arbitrary inputs cannot supply it on this class.

Run `sh verify/reproduce.sh` from this directory. The separate earlier manuscripts and audit records are unchanged.
