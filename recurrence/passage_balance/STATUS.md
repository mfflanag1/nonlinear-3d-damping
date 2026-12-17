# What a stellar energy record requires

15 December 2026 · Proposed proofs · Independent mathematical review pending

[24-page manuscript](paper/main.pdf) · [TeX](paper/main.tex) · [Proof guide](HANDOFF.md) · [Dependencies](DEPENDENCIES.md) · [Author checks](verify/AUDIT.md) · [Original question](notes/CONTRACT.md)

**The critical single-interval work exponent is attained by actual self-gravitating solutions. Permanent confinement from the critical squared force budget alone remains open.** The construction and the upper bound are in §§7–8. They explain why estimating each interval of orbital coherence separately loses exactly the power needed for the global argument. Section 9 gives a test using the actual particle map across much longer intervals.

## The estimate and its limit

Use spherical classical gravitational Vlasov–Poisson in three space dimensions. Compare to a fixed isotropic Lane–Emden equilibrium of index \(1<k<7/2\), without a point mass. Assume bounded phase height and a negative energy ceiling through the time being tested. Write \(E=|v|^2/2+U_*(r)\) and \(U(t)=\|F(t)-F_*\|_{L^2(r^2dr)}\). Let \(u_p\) be the time \(L^p\) mean of \(U\) with divisor equal to the full window length. The upper estimate also applies when the final window is stopped early.

**Theorem 10, pp. 18–19.** For \(1\le p<6\), write \(\nu_p=5/2+1/p\). Every occupied particle on a window of length \(T\ge1\) has

\[
        |E(t_2)-E(t_1)|\le C_p T u_p^{2/\nu_p}
\]

on every subinterval. In particular the rms exponent is \(2/3\). The proof uses the signed work, continuity, the Poisson law and transport of the bounded source population. It includes orbits through the center, low speed and zero angular momentum. There is also a two-term version with different exponents.

**Theorem 8 and Corollary 11, pp. 11–19.** Fix a small positive amplitude and let \(d\) tend to zero. For a diameter of fixed stellar period \(P\), take any growing number of periods with \(T=nP\le d^{-1/2}(1+|\log d|)^{-6}\). There are nonnegative classical solutions of the star's mass with

\[
        u_p\asymp d^{5/2+1/p}\quad(2\le p\le\infty),\qquad
        E(T)-E(0)\asymp T d^2
\]

on an occupied diameter. An individual gain of order \(d^2\) occurs on all but a vanishing fraction of periods. The maximum over the support also increases by at least a constant times \(T d^2\). This matches the upper bound for \(2\le p<6\). Choosing \(d=N^{-1/2}\) gives the critical rms force size \(N^{-3/2}\) over blocks approaching \(N^{1/4}\) up to logarithms. The duration is much less than \(N\).

The data can be made arbitrarily close to the star in phase supremum norm. Each is \(C^1_c\) and has connected support, with no uniform derivative bound. The proof follows the field produced by the same matter throughout the interval. It uses a signed perturbation inside the star, a small positive population extending through the probe energy, a compensating mass correction and a coercivity estimate on the transported stellar population. The total gain tends to zero. The datum changes with \(d\). This supplies neither a fixed positive late force gap nor a passage through a fixed energy barrier.

## What suffices for permanent confinement

Assume a fixed initial margin \(E\le e_1\) through sufficiently large \(A\). Use windows \(N=2^i A\) through a possible first exit at \(e_3>e_1\), with \(e_3<0\). All norms may be clipped there. Put \(L=\log N\).

* The size bound \(u_p\le C N^{-5/4-1/(2p)} L^{-a}\), \(a>5/4+1/(2p)\), suffices for any one \(1\le p<6\).
* Alternatively assume the critical rms bound \(u_2\le C N^{-3/2} L^q\). In (48) it suffices that the **part above** \(U>N^{-5/4}L^{-B}\) has \(N\|U\|_{L^2_t(\text{above})}\le C L^{-a}\) with \(B>2+q/2\) and \(a>3/2\). That set occupies at most \(C N^{-1/2} L^{2q+2B}\) of the window. Its small length alone gives no saving on its energy.
* Either condition also gives convergence of stellar energies uniformly on the support labels. This does not prove phase convergence.
* Under the critical rms hypothesis, (25) is an alternative test using only temporal spectra. It allows full critical-band energy spread across the band and rules out the ordered concentrations in Theorem 5. Theorem 7 permits a small power loss in force size given a power saving in this extra test.

## The open global step

A first exit above an earlier energy record has to be driven largely by slower sources. The signed two-leg work reduces almost to a single logarithmic radial moment for very small impact parameters (Theorem 4). Strong harmonics with the same phase convention must occur in many blocks with decreasing spacings (Theorem 5). Theorem 8 shows this sign agreement is possible on an individual block.

Theorem 12, pp. 20–22, requires a positive signed correlation of inward and outward passages across separations at least \(N^{5/6}\) up to logarithms. With Lemma 5 of [Repeated central passages](inputs/passages.pdf), the separation becomes \(N\) up to logarithms. Equation (51) uses the true measured force over the gap between block starts and short stellar rotations at both ends. It integrates against unweighted phase volume. For the entirely stellar map the required sum tends to zero by a power. Corollary 13, p. 23, tests the obstruction using the derivatives of the return map, even where the projected angular derivative vanishes.

The missing estimate is cancellation on the true map in (52), or another consequence of the critical force hypothesis sufficient to preclude the first crossing. The alternative nonlinear remainder of [Crossing a stellar energy barrier, (54)](inputs/flux.pdf) also remains uncontrolled at full width. No statement derives force decay for an open class of small initial data. The full three-dimensional relaxation or recurrence problem stays open.
