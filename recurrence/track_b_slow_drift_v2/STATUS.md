# Track B / Paper 5A · Slow orbit averages · v2

18 December 2026 · Release #29 candidate · Analytic research draft

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Audit response](DIFF_V1_TO_V2.md) · [Self-audit](verify/AUDIT.md) · [Reentry](HANDOFF.md) · [Checksums](PACKAGE.sha256)

**The projected field can both precess and change shape.** For a common symmetry axis it is locked. In three dimensions there are exact rotating slow bars. Other data made of two even quadrupoles produce a degree-four field at second order in slow time. The second example survives minimization over a new rotation at each observation.

## Review status

**Local assessment of the reported items — 0 F / 0 SG / 0 LRG / 0 FS.** All eight ES items are addressed. The independent report on v1 found three local gaps. Its 72 symbolic and 50 polytrope checks belong to v1. Independent review of this exact v2 manuscript remains pending. The [receipt](milestone.json) is an unfiled local proposal. No release or submission decision has been made.

| Repair | What the proof now supplies |
|---|---|
| LRG-1, pp. 15–17, 19–20 and 24–26 | Lemma A separates the regularized action determinant from the vanishing torus density. The chain rule gives \(m_0'=13\), \(m_{\rm pr}=84\) and \(m=1000\) in (50). |
| LRG-2, pp. 21–22 | Lemma B gives \(\kappa=1/q_*=1\) in (44) for the original stellar domain. One neighborhood covers the central and surface corners. On its compact complement the derivative under joint dilation of the turns is positive. |
| LRG-3, pp. 7–8 | The angular subtraction in (17) yields an absolutely integrable kernel, uniformly in observation radius. The constant depends on \(R\). |

The [build record](verify/build.log) covers a 32-page paper, zero final TeX warnings or box issues, 62 numbered equations and 16 numbered results. The ten offline checks use exact algebra and source comparisons. No numerical data enter the proofs.

## Equation and scope

The input is the original attractive three-dimensional Vlasov–Poisson star \(c_*(e_0-E)_+^k\), \(1<k<7/2\), without a central mass. In the local all-time manuscript the inverse-window result is Theorem 1.1 and the signed drift equation is in §4. Its Theorem 1.2 concerns launch sizes. Equation (9) retains that normalization and sign.

Set \(J=|\mathbf L|\), \(n=\mathbf L/J\), \(s=(E,J)\), \(C=\Pi\mathcal J\), \(V=\mathcal R A\), \(H=CV=-\mathcal G A\). For each label \(s\) the normal moves by the divergence-free field \(-n\times\nabla_n H/J\). The potential sees only the part even in \(n\). The invisible odd part can change the evolution of the visible part. Inversion of \((x,v)\) preserves \(\mathbf L\), so inversion symmetry of the physical launch allows this mechanism.

| Result in the draft | Reach | Paper |
|---|---|---|
| Global existence and exact integrals | Every weakly continuous finite-energy solution is strongly continuous, preserves the entire distribution on almost every sphere, total angular momentum and \(\mathcal W=B(V,V)\). The static energy is \((\lVert A\rVert^2-\mathcal W)/2\). Even a nonzero state with zero initial field stays fixed. | §§2–3 |
| Rigidity and well-posedness | Spherical data are rigid and stable. Common-axis solutions are fixed. Comparison gives unrestricted uniqueness for regular stationary data and the rotating examples. Global well-posedness holds for arbitrary \(L^2\) anisotropy supported away from \(J=0\), and for bounded anisotropy with an exponential tail in \(1/J\). | §4 |
| Precession | An eigenfunction of a compact static response and a matched odd dipole give a prescribed rotation speed. The top eigenvalue gives orbital stability modulo rotations, with the symmetry axis fixed when the momentum is nonzero. | §5 |
| Deformation | The first tangent from two differently oriented quadrupole profiles is odd. The field acceleration contains degree four. An odd cubic can give degree-four velocity immediately. A single quadrupole with a common angular factor is stationary. | §6, Proposition 6.1 |
| Conservation tests | The ordinary field norm and \(\lVert A\rVert^2-\lVert V\rVert_{\mathcal H}^2\) can vary. Theorem 6.3 classifies all continuous linear invariants and all continuous quadratic forms invariant under simultaneous rotations and conserved for every solution. | Propositions 6.1–6.2 and Theorem 6.3 |
| True nonlinear launches | Uniform phase and field tracking for prepared compact \(C^1\) data with the original positive set. The launch tangent is \(wq[A_0]\), including the static correction. A strictly positive constant-subtraction variance remains. | §7 |
| Longer tracking | The general rotating family tracks through \(c\sqrt{\log(1/\delta)}/\delta\). For the principal bar, Theorem 9.2 gives a positive power rate through \(\delta^{-1-\beta_*}\) for some \(\beta_*>0\), including the phase. | §§8, 9.5 |
| Arbitrary launches | The response energy of the instantaneous projection changes by at most \(C\delta^\alpha(1+\delta \lvert t-p\rvert)\) for some \(\alpha>0\). For exact axial symmetry the projected field is locked to \(o(\delta)\) in physical units through \(\delta^{-1-\beta}\) for every \(0<\beta<1/32\), uniformly in the origin. The same holds for the spherical component without symmetry. | Theorem 9.1 |
| All-time conclusions | Spherical VP launches have a uniformly identified projected field. Exact additional Casimirs give time-uniform full-field tracking for launches saturating the corresponding constrained minimum, including certain nonspherical axial examples. | Theorem 10.1 |

## Quantifiers and assumptions

- The launch class has the stellar mass, zero first moment and momentum, uniform approach in a common initial box, and convex cost \(O(\delta^2)\) including the exterior price. Observations use the all-time local center. All rotating and deforming examples have that center fixed by inversion. A common late support bound is unnecessary.
- The prepared examples track in the instantaneous field norm and unweighted phase \(L^2\) after division by \(\delta\). They use no point-spectrum assumption. The nonrigid example is proved on each fixed inverse-amplitude horizon. The power-law phase estimate is for the principal bar. The table on p. 32 gives sufficient powers. In particular \(\alpha=b_*/4\) with \(b_*=a_1/2400\) and \(0<\beta_*<\min(b_0,r_P,1/2)\). These choices are conservative. The outer apsidal gap \(c_1\) can be tiny for centrally concentrated stars, so the estimates give no calibrated finite-amplitude times.
- For general launches the signed mean of the residual from the moving response vanishes on diverging intervals. Turning this into a mean-square assertion uses **(MS)** of §7, absence of nonzero eigenfrequencies of the centered linearized generator on the zero-invariant, zero-moment space in the applicable sector. No spectral exclusion is asserted here. For \(A_0=0\) or just \(\mathcal R A_0=0\), Theorem 9.1 plus (MS) controls the full centered field in mean square on diverging subintervals up to \(\delta^{-1-\alpha'}\), \(0<\alpha'<\alpha\).
- Uniform locking over physical time in spherical symmetry concerns a small-amplitude family. The all-time mean-square corollary under (MS) retains the order of limits. No rate of decay for a fixed launch follows.

## Open

1. General uniqueness for rough \(L^2\) anisotropy accumulating at \(J=0\) remains open. Exact common-axis VP symmetry suffices for locking even without such uniqueness. For rough axially symmetric initial traces alone, unrestricted uniqueness is a separate issue.
2. No claim is made that all smooth Cartesian initial traces retain a uniform angular derivative bound as \(J\) decreases. The classification of quadratic laws assumes rotation invariance of the form.
3. Phase tracking for arbitrarily many turns at shrinking amplitudes leaves open the fate of any one fixed-amplitude orbit. All-time confinement, relaxation to a selected equilibrium, and a confined nonrelaxing orbit modulo rigid motions remain undecided. In particular this package does not settle Rung 7.
4. The spectral question is left to the independent spectral work. No audit or certificate from another lane is used as a proof of any new claim here.
