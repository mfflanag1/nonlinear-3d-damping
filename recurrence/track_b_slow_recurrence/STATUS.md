# Track B · Finite trains of shape oscillations

18 December 2026 · Analytic research draft · Mathematical review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Self-audit](verify/AUDIT.md) · [Reentry](HANDOFF.md) · [Checksums](PACKAGE.sha256)

**Every prescribed finite number of shape alternations occurs on an exact slow trajectory.** The proof also gives families of classical stellar launches that track a growing number of alternations. Persistent recurrence or exact periodicity for one fixed shape-changing trajectory remains open.

## Slow equation

For the original attractive stellar problem \(1<k<7/2\), take a compact rectangle \(D\) of regular labels \(s=(E,J)\). The state is supported on \(D\), and the gravitational response uses the full star. Two positive distinct eigenvalues \(\lambda_1,\lambda_2\) of the restricted static quadrupole response supply two rotation frequencies. Prepare a dipole \(Jn_3\) on \(D\) and add both quadrupoles with relative size \(\varepsilon\).

- Theorem 1.1 gives a Lipschitz rotation-invariant field observable within \(O(\varepsilon^{3/2})\) of \(\varepsilon|\cos(\pi\tau/P)|\) for \(|\tau|\le c\varepsilon^{-1}\log(1/\varepsilon)\), where \(P=\pi/|\lambda_1-\lambda_2|\). All high and low samples are separated by at least \(c_0\varepsilon\) in the homogeneous field norm after any new rotation. Every subinterval of length at least \(P\) has a positive mean-square gap from every fixed shape modulo rotations.
- The leading two-frequency path is only an approximation. Its cross torque forces an odd cubic with a bounded primitive. Proposition 3.2 rules out nonrigid motion confined exactly to these two quadrupole profiles and degree one.
- The construction uses a different initial state as the requested number of alternations increases. It gives neither universal eventual locking nor an example of one orbit with a positive gap recurring arbitrarily late.

## Rigidity and a conditional periodic construction

Proposition A.1 allows any smooth odd angular part. If the even state consists only of a quadrupole and its sphere mean, the odd part is fixed and each quadrupole has fixed eigenvalues. Two radial profiles with at least four distinct projective directions then give a single rigid field orbit. This applies to the two eigenprofiles used in the trains. The restriction is on the even phase state. Observing only a quadrupole field would not suffice.

Appendix A also gives a conditional, exactly periodic orbit with three axes 120 degrees apart. A joint cubic trace separates two shapes even after a fresh rotation. The required equalities between full radial responses on three disjoint sets are **unsolved**. A three-label matrix illustrates the angular identity only.

## Physical tracking

Theorem 1.2 uses compact \(C^1\)-small launches with the same connected positive set and mass as the star. Simultaneous inversion fixes the center. The phase perturbation has leading size \(\delta\) and \(\tau=\delta t\). The pointwise field and unweighted phase estimates require no spectral exclusion or common later support bound.

| Family | Physical horizon | Certified physical field separation |
|---|---|---|
| Fixed regular compact-label profile with zero sphere means | \(c\delta^{-1}\log(1/\delta)\) | For a fixed beating example, order \(\varepsilon\delta\) over the slow train of Theorem 1.1 |
| Beating family with \(\varepsilon=\delta^b\), small fixed \(b>0\) | \(c_b\delta^{-1-b}\log(1/\delta)\) | Order \(\delta^{1+b}\) between all high and low samples throughout this window |

The second row gains a power in the phase amplitude. In units of the visible field size \(a=\delta^{1+b}\) its duration is order \(a^{-1}\log(1/a)\). The exponent range is existential. A power extension for a fixed nonrigid slow profile remains open.

The proofs depend on analytic estimates of the preceding Track B drafts, particularly the signed block formula and the adiabatic energy bound. Their audit is a live dependency. All diagnostics are separate from the proof. No approval for submission or release is implied.

The [local milestone](milestone.json) is an unfiled proposal with a historical base. No registry operation was performed.
