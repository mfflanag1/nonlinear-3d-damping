# Radial embedded-eigenvalue exclusion

17 December 2026 · Research draft · Local verification complete · Independent mathematical review pending

**Result claimed in Theorem 1.1** — Neither compact isotropic star, \(k=3/2\) or \(k=2\), has a field-carrying radial eigenmode of nonzero real frequency. The argument covers the principal gap, the first edge, the overlapping bands and their internal endpoints. No point mass or change of equilibrium is used. This is a computer-assisted proof claim, with its numerical dependencies below.

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Self-audit](verify/AUDIT.md) · [Reentry](HANDOFF.md) · [Manifest](PACKAGE.sha256)

## Proved analytic in the draft

- In the attractive convention, angular Fourier reduction gives equation (5) and the necessary interior traces. The relevant operator on the closed trace space is a **compression**. A root of the compressed equation alone need not solve the full Poisson equation.
- For fixed pericentre, increasing apocentre orders the angle distributions. Lemma 3.1 bounds the squared norm of a difference of two sine functionals by a factor vanishing linearly at the pole. Equation (8) gives the complementary estimate when the slice reaches the surface first. This argument uses the single response denominator. Phase integrability remains a separate condition.
- Proposition 3.2 gives a trace-class self-adjoint compression at fixed frequency. Equation (9) gives qualitative large-frequency decay and a computable upper bound. Equation (10) bounds the omitted harmonics by the velocity moment of the field energy.
- The virial field has all zero resonant traces and a regular quotient. Its spatial residual is \(3\omega^2-\rho\). The odd-orbit positive form gives a purely analytic static bound \(3/4\) and an exclusion below the surface force scale. The virial pairing alone does not decide the embedded range.
- Sections 4 and 5 derive the period comparison, the static rank-one subtraction, the gap and edge tests and the interval cover. Their application to these two profiles needs the checks below.

## Proved CAP in the draft

Units are \(y(0)=1,\ 4\pi\int f_*\,dv=y^{k+3/2}\). The following are outward upper bounds on the **top quadratic response** at field norm one, with interior trace constraints in the continuum. They do not assert a bound on the magnitude of every negative eigenvalue.

| \(k\) | \(w_0\) | Gap through \(w_0\) | \(w_0<\omega\le10\) | \(\omega\ge10\) |
|---|---|---:|---:|---:|
| \(3/2\) | (0.2126, 0.2128) | 0.95 | 0.966 | 0.755 |
| \(2\) | (0.1286, 0.1289) | 0.80 | 0.972 | 0.809 |

**Arb at 160 and 224 bits.** The profile, curvature transition, inverse comparison, radial period, edge majorant, shooting signs, inertia, radial trace overlap and exported function tables passed. The static bound is 0.605. For \(k=3/2\) the limiting radial trace reduces it to 0.50525 on \((w_0,0.8]\). The edge itself has a separate proof. [160-bit log](verify/logs/160/arb.log) · [224-bit log](verify/logs/224/arb.log)

**Mixed arithmetic.** The orbit cover uses the Arb exports, strict IEEE interval bounds with analytic outward error allowances, and integer ceilings. It uses 221,827 and 401,878 action boxes respectively. Below 10 it handles harmonics 1 through 192, with the full remaining tail charged by (10). It covers 5,012 and 5,055 closed frequency cells intersected with the requested range. The two runs produced identical dyadic response rows. The worst finite ceilings were \(4145494023/2^{32}\) and \(4171172567/2^{32}\). The high range uses (9) at 10 and monotonicity. [160-bit sweep](verify/logs/160/total.log) · [224-bit sweep](verify/logs/224/total.log) · [Second integer calculation](verify/logs/second-sum.log)

**Reversed conclusions.** The physical \(k=1.01\) control and \(k=3/2,\alpha=1.35\) have a gap crossing. An exact two-field toy detects a genuine embedded eigenvector at frequency \(5/4\) and coupling \(192/37\). Altering the second row preserves the projected root and breaks the mode. [Controls](verify/logs/controls.log) · [Complete replay](verify/logs/full-run.log)

## FP diagnostic

At 160-bit working precision with midpoint replacements, the signed Galerkin scan includes every estimated lower and upper band endpoint up to 10. At most four interpolated trace rows are imposed explicitly, with local pole subtraction at adjacent quadrature nodes. The sample maxima at the two resolutions are given below. Their difference is not an error enclosure.

| \(k\) | Frequencies | 10 fields | 12 fields |
|---|---:|---:|---:|
| \(3/2\) | 219 | [0.80032843](verify/logs/scan-150-10.log) | [0.80015727](verify/logs/scan-150-14.log) |
| \(2\) | 250 | [0.64430922](verify/logs/scan-200-10.log) | [0.64419294](verify/logs/scan-200-14.log) |

## Nonlinear consequence and remaining scope

Under the launch and extraction hypotheses of the separate Track B all-time Theorem 1.1, the nonzero radial variance blocks vanish. For each fixed \(S>0\) and arbitrary origins \(p_n\), the normalized field potentials at \(p_n+\tau/\delta_n\) converge strongly to the extracted slow profile in \(L^2([0,S]_\tau;\dot H^1_x)\) along each such subsequence. No extra radial spectral assumption remains for these indices. Section 7 states the cost, scale and quantifiers. This application uses the existing nonlinear theorem. The spectral proof stands on its own.

**Still open or unverified.** Independent verification of this new proof, especially the orbit cover and mixed rounding, is pending. There is no unresolved frequency interval in the claimed radial result. The zero-frequency space, other degrees, classification in \(k\), decay rates, unique slow-profile selection and convergence as \(t\to\infty\) for one fixed launch are outside this conclusion. No submission or external review is implied.
