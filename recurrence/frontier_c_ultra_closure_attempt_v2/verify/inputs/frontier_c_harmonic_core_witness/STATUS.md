# Frontier C · Shot 6 · A harmonic core and the crossing mantle

18 December 2026 · Research draft · Independent mathematical review pending

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Reentry](HANDOFF.md) · [Author audit](verify/AUDIT.md) · [Inventory](PACKAGE.sha256)

**Rung 7 remains open.** There is a strict mantle coupling for prescribed localized fields, a nonlinear obstruction under explicit periodicity and localization conditions, and a family of genuine solutions with a growing number of visible cycles. Neither an all-future spatial box nor a positive late diameter is established for those solutions. Neither strict positivity nor exact cancellation of the pure-star forced coefficient has been certified.

## Harmonic core

* [Lemma 1, pp. 2–3](paper/main.pdf#page=2) supplies an occupied family of mantle orbits for every fixed contract index. Near the radial core frequency \(2\omega_c\) use the **second** radial orbital harmonic at \(\Omega=\nu/2\). Near \(\omega_c\) use the first at \(\Omega=\nu\). Here \(\nu\) is the temporal frequency. The second route to the same test uses all integer multiples of those harmonics. The pericenters span the small ball. The energy slope stays strictly negative there under the [Shot 5 construction](../frontier_c_poisson_feedback/paper/main.tex#L1524).
* [Theorem 2, pp. 3–5](paper/main.pdf#page=4) gives the exact growth coefficient (3.2) in a crossing strip for linear transport driven by a prescribed total field. It is strictly positive for every nonzero compact radial profile by Abel inversion. For a fixed shape of unit potential amplitude, the coefficient is asymptotic to a positive constant times \(d^4\) as the ball radius \(d\) shrinks. Dividing by the squared field norm gives order \(d^3\). These are ordered limits. They do not give a damping rate of the evolving coupled solution.
* [Corollary 3](paper/main.pdf#page=5) uses orbital-plane averages to exclude a localized degree-two linear field. For a fixed temporal order it also excludes a sufficiently localized degree-two density with its possible exterior quadrupole. The nonlinear results below are spherical.
* [Theorem 4, pp. 5–9](paper/main.pdf#page=5) rules out a nonzero periodic spherical field variation confined to a sufficiently small central ball, for a phase-periodic solution in a common box close to the pure star with a fixed exponential bound on the temporal Fourier coefficients. Its period may vary in the stated neighborhoods. Both the period of the **phase** and confinement of the **whole varying potential** matter.
* [Theorem 5, pp. 9–10](paper/main.pdf#page=9) drops the exponential bound. If \(W\) is the varying potential and \(M_3=\|\nabla_x^3 W\|_\infty\), the sum of its Fourier amplitudes through order \(c\log(1/M_3)\) is at most \(C M_3^{1/2}\|W\|_\infty\). Thus a sequence of nonzero fields approaching the reference cannot have normalized time profiles equicontinuous in period-scaled time. Absolute smoothness of individual members alone does not supply this condition.

## Actual launches and the seven clauses

[Theorem 6 and Proposition 7, pp. 10–13](paper/main.pdf#page=10) use a core-confined phase increment in the positive part of the equilibrium. The linear comparison corrects the freely rotating pattern by the inverse of its static energy operator. At each fixed radius \(d\), take the amplitude \(\alpha\) sufficiently small. One solution then has order \(1/d\) cycles on \([0,c/d]\) with a spatial force separation at opposite extrema at least \(c_1\alpha d^{11/2}\). No lower bound on the admissible amplitude as a function of \(d\) is claimed. The estimate gives no lifetime upper bound.

The operative text of [line 3 of the original contract](../angle_time/notes/CONTRACT.md#L3) appears on [p. 1](paper/main.pdf#page=1). The table refers to **one actual launch** of the smooth variant on [p. 12](paper/main.pdf#page=12).

| Requirement | Finding |
|---|---|
| Classical attractive 3D Vlasov–Poisson with no external point mass | Yes, with classical continuation for every positive time |
| One fixed pure compact isotropic Lane–Emden reference with \(1<k<7/2\) | Yes for each fixed contract index |
| Matched mass, no center or momentum drift | Exact by scaling, the zero-mass increment and spherical symmetry |
| Phase \(C^1\) initial error below any tolerance | Yes, choose trim \(\ell\), harmonic radius, then amplitude |
| Connected positivity and compact support at each finite time | Yes by transport. The smooth variant launches in \(E\le E_0-\ell/2\) of the original star |
| One common compact phase box for the sequence and the whole future | **Open.** One common box through \(c/d\). Uniform speed forever leaves the all-time position bound open |
| Two sequences going to infinity on that launch with an absolute positive spatial \(L^2\) force gap after independent translations and rotations | **Open.** The optimum is exactly centered. The proved gap holds on a bounded time interval for each fixed launch |

An equilibrium or the exact invisible pattern in Shot 5 has a common future box with zero force gap. Replacing one member of the finite-cycle family by another later in time is inadmissible. No open set of convergence has been shown.

## Pure-star second harmonic

[Sections 6–8](paper/main.pdf#page=13) use the [Shot 4 gap and exterior coercivity](../frontier_c_fgr_and_crossing/paper/main.tex) provisionally for \(1<k\le1+10^{-4}\). This forcing includes a phase bracket in addition to a global stellar potential. The mantle injectivity theorem for a spatially localized input does not resolve its sign.

[Proposition 8 and Theorem 9](paper/main.pdf#page=14) remove the singularity from the joint cancellation equations. Under the support and trace hypotheses of Section 7, exact zeros approaching the pure star in phase \(C^1\) require a pure-star zero or a nonzero hidden kernel \(Z=\ker P\cap\ker T\). Thus a strict certificate with \(Z=0\) would also preclude arbitrarily small tunings in this class. No uniform modulus of the energy slope is used.

[Theorem 10 and Proposition 11](paper/main.pdf#page=18) give a finite Schur inequality with continuum remainder bounds and a way to turn a certified lower bound into a quantitative radiation bound. The [diagnostic](verify/response.log) tests the pure star and both signs of an anisotropic deformation. The finite margins were positive. **Inequality (8.3) remains unverified** for the full operator. There is no rigorous nonlinear Fermi golden rule or periodic breather here.

Run `sh verify/reproduce.sh` for offline standalone replay. Add `--with-inputs` for a read-only comparison to the pinned context. The [local receipt](milestone.json) is pending and unfiled. No shared registry or earlier project directory was edited.
