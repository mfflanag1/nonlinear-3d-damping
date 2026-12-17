# Slow drift and orbital focusing in a compact star

15 December 2026 · [25-page manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Review map](HANDOFF.md) · [Proof inputs](DEPENDENCIES.md) · [Checks](verify/AUDIT.md)

**Rung 7 remains open.** This is a manuscript for independent verification. It treats spherical classical gravitational Vlasov–Poisson in three dimensions, without a point mass, near a fixed compact isotropic Lane–Emden star of index \(1<k<7/2\). Results concern a fixed star. There is no claim of a first result, external validation of this paper or submission readiness.

## Can one star remain bound while phase derivatives grow?

Theorems 1 and 6 give sufficient conditions on that same solution. Start near the reference in phase supremum with support in a fixed slightly enlarged negative energy sublevel. For a smooth even probability density supported in one time unit, write \(QF=F-\rho*F\). These measurements subtract a local time average. They do not require a chosen limiting force, a fixed equilibrium template, a uniform phase derivative bound or future confinement. Each of the following small quantities suffices in addition to launch smallness.

* The time integral of the spatial supremum of \(QF\).
* A sum over unit intervals of time \(L^{2,1}\) norms of the spatial \(L^2\) size of \(QJ\), with \(J=\partial_t F\) the radial current in field units.
* The sum of \([m_j\log(e/m_j)]^{2/3}\) for small \(m_j\), the space-time force \(L^2\) norms of \(QF\) on unit intervals.

Each test gives a common compact phase box for the entire future, uniform phase supremum control, convergence of the force in spatial \(L^2\) and supremum, and convergence of the energy on every occupied trajectory. The limiting energy and angular momentum distribution selects a stationary weak law by uniform orbital time. Strong phase convergence is not claimed. A slowly drifting abstract signal such as a small multiple of \(\sin\log(2+t)\) can pass these measurements indefinitely without converging. The proof uses the radial equation to control the drift.

## Where uniform decay fails

* **Theorem 8 and Corollary 11.** Smooth interior perturbations of zero orbital mean, identically zero near the central phase point, can have divergent absolute half time moment of the linearized force and gradient in radial \(W^{1,1}\), even after optimizing the steady radial profile and even in the proposed orbital test. The obstruction uses an interior radial turning point. It includes self-gravity and requires no spectral exclusion. The nonlinear consequence concerns uniform amplitude-linear bounds on finite observation horizons.
* **Corollary 7 and Theorem 16.** A dyadic root mean square bound \(C N^{-p}\) for \(QF\) in spatial \(L^2\), with \(p>3/2\), would close the continuation argument for small data. On the full small phase \(C^1\) class, for every large \(T\) and every sufficiently small \(\delta>0\), a launch of size at most \(C\delta\) gives a fixed-width window centered at \(T\) with discrepancy at least \(c\delta/T\) in space-time \(L^2\). This rules out the sufficient uniform power and its stated logarithmic endpoint. The data retain stellar level areas and simply connected superlevel sets on positive angular momentum slices, have stellar mass, connected positivity and zero center and momenta. They are confined through \(3T\). Each delay uses a different launch.

## What survives

Theorem 12 gives a weighted free-current estimate for \(C^1\) launches and a time-integrable Hilbert–Schmidt kernel. Under **(S)**, invertibility of identity minus the radial response throughout the closed upper half-plane with the indicated boundary values, the self-consistent linear current is summable in the required time norm. Neither a bound strictly below one on every response norm nor an apsidal derivative hypothesis is imposed. This paper does not certify (S) at any index.

Proposition 13 under (S) reduces the nonlinear step to two estimates on test particles traveling in the actual force. Theorem 14 produces an order-one echo in the response to a test input for prescribed potentials with vanishingly small late changes. Theorem 15 under (S) gives a smaller echo in that response on actual solutions and rules out uniform weighted bounds (34) for \(s>97/100\). It measures the response kernel of the true characteristics. The observed lower bound is not a force gap between two times of one solution.

The open target is to control the two observations (31)–(32) or a sufficient history cost from an open class of initial data, or to give a fixed positive absolute separation on two escaping time sequences on a single permanently confined orbit per tolerance. The constructions above decide neither alternative. They do not treat evolving nonspherical forces.
