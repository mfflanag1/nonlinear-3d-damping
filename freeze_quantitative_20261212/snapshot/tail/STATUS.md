# Period rigidity and rapid return

12 December 2026 · Supplement VIII · 15 pages

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Self-audit](verify/AUDIT.md) · [Review guide](HANDOFF.md) · [Checksums](verify/SHA256SUMS)

## Result and status

**The manuscript gives a counterexample to universal necessity.** This is a research proof with an internal audit. It depends on earlier local manuscripts. There has been no independent review of this result. No priority claim is made.

The implication under test says that a divergent Ingham integral forces a rapidly decaying outgoing field to vanish identically. Theorem 1 constructs a nonnegative equilibrium-plus-profile with a visible signal in one fixed angular degree. It works for every \(1<k<7/2\) outside a countable set, at all sufficiently large fixed even degrees, for each isotropic Lane–Emden star with that index and no point mass.

For some nondecreasing \(C^1\) weight \(L\ge1\) with \(xL'/L\to0\), set \(\Omega(t)=\int_0^t du/L(1+u)\). The profile is compact and \(C^1\), has zero invariant projection, is supported on occupied energies and satisfies

\[
 \int_1^\infty\frac{dx}{xL(x)}=\infty,\qquad
 \|\nabla U_{S_0(t)q}\|_2\le C e^{-c\Omega(|t|)},\qquad
 \rho_q\ne0.
\]

In normalized units its free density is proportional to

\[
 \frac{2u(r^2)}{r}\mathcal Y(x/r)
 \int_{\mathbb R}e^{-it\sigma}\sigma^2 w(\sigma)\,d\sigma ,
\]

where \(u\) is a nonzero smooth bump on an annulus, \(\mathcal Y\) is a chosen real spherical harmonic and \(w\) is an even smooth probability density of full support. The time factor is entire and positive at zero. Translates give infinitely many independent profile directions.

By [the main correspondence, Theorem 1](../paper/main.pdf), this yields a global classical gravitational Vlasov–Poisson solution with weak phase-space return, \(C^1\) force return at that rate, zero total momentum and zero spatial first moment. Its force differs from equilibrium at arbitrarily late times. The harmonic may be chosen so that no nonidentity proper rotation fixes the phase density at any time. Nonlinear evolution can mix angular degrees.

## Why the high-frequency tail matters

The [compact-band result](../surface/paper/main.pdf) handles the origin by one moment. Choosing the angular degree after increasing the band indefinitely would leave the original question unresolved. The new high-frequency theorem uses only orbital longitudes \(0,4,-4\) beyond a fixed threshold. Three periods near the stellar edge force every bounded period test to lie in the span of \(1\) and \(P'(s)+\sigma^2s/2\). The two longitude-four arcs then remove both. One can now choose the degree just once for the remaining compact interval. All physical chart inputs have positive binding energy. Continued negative turns enter only the analytic identities.

The profile construction absorbs the possibly large local lifting costs into the scalar density, including a bound relative to the equilibrium at the vacuum boundary. Corollary 8 separately gives a single weight and normalized time factor for all indices outside a set of Hausdorff dimension zero. This additional statement is unnecessary for the counterexample.

## Scope

* The weight is chosen in the construction. A prescribed borderline rate such as \(L(x)=1+\log x\) remains open here.
* Theorem 1 excludes rational \(\alpha=k+5/2\) and the roots in (17) with the stated integer constraints. The manuscript gives a nested-interval selection of an admissible index. It supplies no numerical degree cutoff, and the example star in the checks has no all-orders membership certificate.
* This is a scattering-side result. It gives no open set of forward data, no all-index classification and no claim about every low or odd degree. It uses neither the B1 precession hypothesis nor a spectral exclusion nor a computer-assisted inequality.
* The numerical and symbolic tests check finite calculations. They do not certify the analytic expansion, global inverse or nonlinear evolution.

The earlier eight releases remain pinned. Their status and open-problem statements record the results at the time of each release. Read this supplement for the current conclusion.
