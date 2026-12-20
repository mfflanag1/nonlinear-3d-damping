# Author audit · Pure-star crossing, forced sign and signed work · v2

18 December 2026 · [Status](../STATUS.md) · [Reentry](../HANDOFF.md) · [Manuscript](../paper/main.pdf) · [Inventory](../PACKAGE.sha256)

**Scope.** This is a local self-audit. Independent mathematical review is pending. Reproduction checks the package, the identities transcribed into the diagnostics and the typeset output. It cannot establish the infinite-dimensional arguments. No external model was called.

## Dependency boundary

[INPUTS.sha256](INPUTS.sha256) pins the 17 original context files plus the v1 source, v1 manifest and Shot 4 review. The optional input check compares the text of [the original contract](../../angle_time/notes/CONTRACT.md#L3) starting with “The forward decision” against the manuscript with TeX en dashes. Earlier manuscripts have provisional status. A historical review of Shot 1 is pinned as context only.

| Result | Evidence and scope |
|---|---|
| Theorem 1, Lemmas 2–4 | Direct comparison with a rational function, Dirichlet multipliers, weighted moment identities, an upper primitive and the compact field reduction. All coefficients and the arithmetic rule are printed. No previous numerical spectrum, interval solve or computed profile is assumed |
| Propositions 5, 7–9 and Theorem 6 | Use the actual frequency, the trace weight in (6.1), and the specified \(B,C_{\rm q}\) of the prescribed forcing. The real trace lift, exact source identity and exterior coercivity are proved in the draft. The sign of the full coupled coefficient is unresolved |
| Consequences on p. 17 | Invoke [Shot 3, Theorem 11 and Corollary 12](../../frontier_c_outgoing_and_fgr/paper/main.tex) for forced time evolution. The entire resonant curve is separated from the surface. This step is conditional on those earlier results |
| Theorem 10 and Lemmas 11–12 | Local-in-energy work estimate for a smooth fixed reference under (9.1). The [levels draft](../../levels/paper/main.tex) motivates the period averaging. The present argument gives the bounds used here |
| Corollary 13 and Proposition 14 | Use the provisional [Shot 1 construction](../../frontier_c_connected_oscillation/paper/main.tex) and the stated bounds from Shot 3 in the application. The thin-contact paths start at a modified equilibrium and are prescribed Hamiltonian deformations |
| Proposition 15 | A conditional observable test on a trapped trajectory using the exact energy of the past asymptote. The scalar example on p. 25 is a falsifier of an implication between scalar tests |

## Scope of the v2 checks

The [review of v1](../../independent_audit_frontier_c_shot4_20261218/REVIEW_FRONTIER_C_SHOT4.md) flagged four proof passages and three editorial items. The [patch table](../HANDOFF.md) identifies the changes. A clean build from a local copy of v1 reproduced its PDF. Comparing the auxiliary files gave the same 54 ordered triples of label, printed number and counter. The replay pins that list by hash. After undoing the two subscript changes for the tolerance and trial moment, the source table matches v1 byte for byte. The rational checks, analytic fixtures, finite response diagnostic and their three transcripts retain their v1 hashes.

* **L-1.** In derivative coordinates the mixed pairing with exterior derivatives vanishes because their potentials are constant along occupied trajectories. On the interior the mixed pairing of any two nonzero nonnegative inputs is strictly positive. The scalar Schur derivative is negative for the pencil \(1-K_z\). Reconstruction gives a nonzero rank-one pole on the original phase space.
* **L-2.** The velocity change to the unit ball is used only on compact subsets with \(y>0\). The first Schauder step uses the extended Hölder weight across the surface. The second gives four derivatives inside. At fixed \(a\), the discarded angular strip costs \(O(\eta^{1/16})\) and the remaining evaluation difference costs \(O(\eta^{1/8})\). The zero extension uses the diagonal factor \(b-a\). With the upper boundary sign the constant slice contributes \(+i\pi F(\lambda)=+iT^*T\).
* **L-3.** After integration of a cosine of order \(n\), the factor is \(-U_{n-1}/n\) times the square root. The recurrence gives \(u_{n+1}\le 2u_n+u_{n-1}\) for the sum of absolute coefficients. Parity eliminates negative and odd powers of the half-width after factoring. The remaining majorant is summable on \(3t<\rho\).
* **L-4.** The Hölder constant grows at most linearly in \(1+\lvert m\rvert\). The subtraction radius raised to \(1/8\) contributes three inverse powers, leaving two. In the trajectory estimate the integer number of periods stays fixed during differentiation. The remainder flow is differentiated at fixed elapsed time. The limit at zero momentum is taken for each finite time with a uniform bound on the full derivative.
* **ES-2 and ES-3.** The unnormalized shifted Legendre tests have squared norms \(1,1/3,1/5\) for Lebesgue measure. The complex borders require orthonormalization in the actual trace measure. The [incoming comparison](../../frontier_c_outgoing_and_fgr/paper/main.tex#L93) comes from Shot 3, lines 93–94.

### Notation in the revised manuscript (ES-1)

| v1 notation | v2 meaning and notation |
|---|---|
| \(d\) | Residual \(d_{\rm p}\), frequency ratio \(\zeta\), circular coefficient \(d_c\), determinant \(\mathfrak d\), complex source \(c_+\), radial threshold \(\rho_L\), trim \(d\), late increment \(\Delta_I\) |
| \(A,\mathcal A\) | Turn profile \(A\), odd form \(\mathcal A\), multiplier \(A_G\), causal operator \(P_+\), displacement \(\Delta p\), late squared-norm difference \(\Delta_U\) |
| \(B,\mathcal B\) | Multiplier \(B_G\), trial moment \(B_{\rm t}\), Bernstein coefficients \(\mathfrak b_i\), phase bracket \(B\), sublevels \(\mathcal B_*,\mathcal B_0\). The split tags A and B name subdivisions only |
| \(C,\mathcal C\) | Constants \(C\), lower comparison \(\mathcal C\), polynomial coefficients \(C_i\), quadratic pullback \(C_{\rm q}\) |
| \(L\) | Turn function \(L_u\), measure density \(L_\mu\), derivative numerators \(N_{(1)},N_{(2)}\), rational endpoints \(i_l,i_r\), corner series \(\Psi\), time scale \(L\) |
| \(P,\mathcal P,Q\) | Field operator \(P\), rational-profile operator \(\mathcal P\), polynomial \(\mathfrak p\), comparison profile \(Q\), orbit divided difference \(Q_1\), nonlinear flux \(N_g\) |
| \(R,\mathcal R,T,Y\) | Stellar edge \(R\), field range \(\mathcal R\), resolvents \(R_z^{\rm f},R_z\), free radius \(r_{\rm f}\), period \(\mathcal T\), trace \(T\), rational profile \(Y\), weighted space \(Y_\lambda\) |

## Analytic checks

* The positive part in the profile equation matters after the first zero. The polynomial residual controls the sign of \(H+d_{\rm p}/4\) even there. The energy argument for \(r(y-Y)\) uses the monotone secant. Bound \(ty\) before using the mean value theorem on the density.
* The first integral in (4.5) has weight \(t^{3/2}\). The primitive uses \(5/2\), and both endpoint terms vanish. In (4.4) the partial derivative precedes the substitution \(u=x_1 y\). The trial, orbital lower bound and strict upper bound on cutoff frequencies use different multipliers.
* The signed virial pairing keeps both Fourier signs of the phase bracket. Its nonzero value can be matched while the trace cancels. In (8.5), the paired first harmonic is nonpositive on the exterior block. Higher harmonics are charged to \(Dv\) with the binding-dependent denominator. Using the minimum denominator alone loses the displayed coercivity margin.
* The derivative of the free resolvent is taken at fixed elapsed time. A differentiated period sum yields a second power of the inverse modulus. The unweighted period density for the squared radial derivative is controlled by the radial \(X\) norm. The moving path comparison integrates inner-turn errors against radial distance where a radial speed factor is present.
* The signed estimate still has a term proportional to duration. The increasing confinement time is at fixed trim. An invariant-preserving path can have thin first contact despite deep starting data. A moving particle in the actual self-consistent field must satisfy additional equations. No conclusion about all-time support follows from this example.
* The optimized force distance uses the full vector field and independent rigid fits. Nonnegative radial densities maximize the force cross term at zero offset. The virial tests are sufficient conditions for a recurring gap. Neither a positive limsup nor a return theorem without additional hypotheses has been obtained.

## Offline diagnostics and negative controls

[polynomial.py](polynomial.py) · [log](polynomial.log). Exploratory floating-point searches helped choose rational comparison functions and primitives. Their acceptance in the argument is by the displayed finite polynomial identities, which can be checked by integer operations with (5.2). The independent transcription uses rational homogeneous expansion of \((1+x)^nP((l+rx)/(1+x))\). It checks the printed degrees, scaled minima, indices and endpoint terms without sampling an orbit. The replay expands the two grouped coefficient lines into five rows and checks all 17 degrees, scaled minima and indices against both source and PDF. It also changes one printed minimizing index and requires rejection. A strengthened moment charge, interchanged orbital multiplier and attempted unsplit coefficient proof fail their respective checks. A failed coefficient proof alone does not refute a polynomial sign.

[identities.py](identities.py) · [log](identities.log). Rational fixtures check the Abel half-width, circular derivative, a model partition of unity, the flat frequency filter, differentiated return sum, powers in the work estimate, triangular moment integrals and dyadic telescoping. Controls drop the width or period derivative, reverse signs, substitute a single taper, replace radial integration by a pointwise loss, or use a first difference.

[response.py](response.py) · [log](response.log). A finite diagnostic adapted from Shot 3 uses standard-library scalar RK4, Hermite interpolation, a finite radial basis, truncated angles, finite differences at fixed physical \(J\) for action derivatives, and pole subtraction at sampled fixed \(J^2/J_c^2\). The radial cutoff is a search scale. No global claim that it is the band minimum is required. The screen assumes a simple slice root and nonsingular finite real solves. The singular cases have separate manufactured tests.

The following are floating-point observations only. Each row uses nine spatial fields, nine angular harmonics of each sign and a \(22\times10\times60\) grid. “Constant” is the real determinant for the unit-valued test, “three” is the squared projection from the first three orthonormalized complex borders, and “full” is the squared trace norm of the finite causal solve. The split basis uses six interior and three exterior fields at a fixed diagnostic radius 3.25, slightly outside the sampled resonant end. These two choices approximate the first field differently.

| \(k\) | Basis | Constant | Three | Full | Virial row for unit \(h\) |
|---|---|---:|---:|---:|---:|
| 1.00005 | Global | −5.06943 | 2.258083 | 2.259332 | −0.503827 |
| 1.00005 | Split | −6.66904 | 3.621277 | 3.623182 | −0.421828 |
| 1.00010 | Global | −5.07060 | 2.259272 | 2.260522 | −0.503828 |
| 1.00010 | Split | −6.67122 | 3.623897 | 3.625804 | −0.421833 |

The spread is substantial. The exact virial value is \(-1/2\) at unit norm. This row checks a normalization and does not enclose the other rows. Reversed trace and dual signs, a reversed border row, removal of the virial derivative or pullback, and an omitted Schur source correction all trigger discrepancies. Manufactured systems include nonzero bare trace with zero dressed trace, a visible kernel, an invisible kernel and incompatible forcing. There is no rigorous error bound on the stellar input, angular or spatial truncation, principal value or determinants. No reported floating-point value enters a theorem.

## Replay protocol

Run `sh verify/reproduce.sh` from the package root. Add `--with-inputs` for the neighboring-file check. The standalone mode only needs this package and the local toolchain. Recorded versions are Python 3.15.0, pdfTeX 1.40.29 in TeX Live 2026 and Poppler 26.02.0. Toolchain or math-library changes can affect bytes.

1. Check exact inventory and hashes excluding the manifest itself. Verify the unfiled local receipt and its evidence hashes. In contextual mode verify all 20 neighboring hashes, the Shot 3 reference and the operative contract text before and after replay.
2. Replay the three diagnostics serially in isolated Python with bytecode disabled. Compare each log byte for byte and test a one-byte mutation. The scripts use no network, third-party Python packages, parallel workers or random inputs.
3. Build with shell escape disabled in a fresh child of this package. Caches, temporary paths and TeX outputs stay inside that child. Set the epoch, omit variable PDF dates and suppress variable trailer identifiers. The first pass initializes cross-references. The second and third transcripts and the final log must have zero warnings, missing characters, hard errors and overfull or underfull boxes. Synthetic examples test all five classes.
4. Check 26 populated pages, nine text anchors, no unresolved markers, 15 numbered results and 39 labeled equations. Compare PDF bytes and reject a one-byte change. Representative pages were visually inspected for the title, polynomial table, displayed equations, exterior reduction, virial test and contract table. Recheck the inventory after removal of the fresh build child.

The [local evidence receipt](../milestone.json) remains pending. The isolation requirement precludes enqueueing or synchronizing it outside this package.
