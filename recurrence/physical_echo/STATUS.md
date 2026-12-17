# Physical gravitational echoes on the inverse amplitude time scale

15 December 2026 · [Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Review guide](HANDOFF.md) · [Author checks](verify/AUDIT.md) · [Dependencies](DEPENDENCIES.md)

**Rung 7 remains open.** This is a proposed proof awaiting independent verification. It concerns the spherical classical gravitational Vlasov–Poisson equation in three dimensions around each fixed compact isotropic Lane–Emden star with \(1<k<7/2\), without a central point mass. It makes no priority or submission claim.

## The change from the previous calculation

The previous packet measured a passive test field carried by the actual stellar flow. Here both waves belong to the initial data. After launch the only field is the one determined by the evolving density. The new observation is a fixed linear measurement of that physical force. Its nonzero coefficient gives differences of the unfiltered fields, even after independent rigid motions.

Set \(\varepsilon=\delta/T\) with \(\delta>0\) sufficiently small. One fixed smooth interior perturbation has phase amplitude \(\varepsilon\). A second perturbation of comparable amplitude is prepared to focus at time \(T\). The total phase \(C^1\) distance is \(O(\delta)\). The launches have stellar mass, zero center, momentum and spin, and the stellar positivity set. Both waves and each of the comparison launches evolve classically in a common compact phase box through \(3T\).

| Result | Statement and qualification |
|---|---|
| Theorem 1, Proposition 6 and Corollary 11 | For one pair there is a force change of at least \(c\delta/T\) around the first focus and one of at least \(c\delta^2/T\) near \(2T+L\). Each compares two times of the same solution. The second coefficient vanishes when either wave is omitted in the specified limits. \(L\) is a sufficiently large fixed offset. |
| Theorem 10 | The filtered late signal has an explicit time profile. It is a correlation of the incoming free field with its self-consistent response, dilated in time by two. The factor \((t-T)/T\) records the duration since the first focus. The center value in the limiting coefficient is strictly positive. |
| Theorem 1 and §9 | A single finite launch can give arbitrarily many disjoint changes. For \(N\) a power of two, at least \(c\delta^2 N\) windows have force separation at least \(c\delta^2/(T\sqrt N)\). For fixed \(N\) one can retune the parameters to resolve all \(N\). The train is prepared at launch. |
| Corollaries 2 and 12 | On every sufficiently small fixed ball, no decaying factor can bound late force differences proportionally to the initial \(C^1\) **difference**. The two launches share the delayed wave and differ by a multiple of one fixed smooth function. A time-independent field subtracted from their difference does not repair the centered estimate. |
| Theorem 13 | The genuine variational equation along small solutions has an unbounded response to one fixed smooth direction in time \(L^p\) for \(1\le p<2\), in \(L^{2,q}\) for \(1\le q<2\), and after any prescribed divergent time weight in \(L^2\). These norms measure the current, its local time fluctuation or the analogous force fluctuation, with spatial \(L^2\). Different base solutions are used. No divergence in unweighted \(L^2_t\) is claimed. |
| Proposition 14 | A separate launch with exactly stellar slice level areas retains the individual force conclusions. The comparison along a fixed direction uses additive launches. |

The limit in the main estimate takes \(T\to\infty\) with the train, offset and \(\delta\) fixed. Its error then tends to zero with \(L\to\infty,\delta\to0\), uniformly in train length and spacing. There is no uniform onset time. No spectral exclusion, orbital twist conjecture or numerical premise is used. The proof is included in this packet.

## What would close the problem

The physical current in the examples has absolute integrated size at most \(C\delta\) through \(3T\). The sensitivity result divides by a much smaller difference of data. It cannot be read as divergence of the physical integral or failure of convergence to equilibrium.

The requested larger echo would retain a fixed background amplitude \(\alpha\) as \(T\to\infty\). Here both amplitudes scale as \(1/T\). At fixed \(\alpha\) the bound (23) loses \(\alpha T\), the energy comparison in Lemma 8 is no longer accurate, and the truncation in (30) does not justify the quadratic approximation. Neither one delayed pulse across varying data nor a finite train settles the [original decision](notes/CONTRACT.md). One still needs an all-time support argument and infinitely many absolute returns on one orbit per tolerance, or convergence to an identified equilibrium on an open class.
