# Which way can a circular resonance move?

13 December 2026 · [Paper](paper/main.pdf) · [Source](paper/main.tex) · [Author checks](verify/AUDIT.md) · [Reentry](HANDOFF.md)

**The draft excludes inward and zero first-order shifts at a positive isolated circular maximum, including in the presence of other regular resonances.** The result is conditional on the earlier manuscript estimates specified in §§2–3. Pending independent review.

Fix a positive frequency in one degree. Allow several open circular tangencies there, but no simultaneous central, corner or stationary vacuum value. Use the incoming counterrotating law, compact collar, δ comparable with ε³, and two-sided force bound (1), B ≤ Kδ². Power is squared force integrated over rescaled time after division by B². The question concerns possible concentration in a shrinking frequency interval. Future visits and the companion transmission paper are unnecessary.

| Case | Consequence of Theorem 1 |
| --- | --- |
| Any multiplicity | Remaining mass must lie within o(ε) in the sense of concentration about a positive displacement ελ from the finite first-shift spectrum. The negative level has the reflected rule. |
| Axisymmetric projection or no positive shift | No atom. |
| No regular meeting at that level | No atom, even for first harmonics. |
| Both contact coefficients vanish throughout the kernel | No atom. This includes every contact of radial order at least three in absolute value. |
| A positive first shift with vanishing linear coefficient on its eigenspace | That shift is excluded if the second matrix has all real or all nonreal spectrum. This covers simple shifts, including a pure second harmonic. |

This does not establish which isotropic kernels exist. It leaves outward first harmonics with regular overlaps, certain multiple shifts with mixed second spectrum, and the other exceptional geometries of XXVI. It does not bound a short force peak by time-integrated power. Global recurrence and open-class relaxation remain unresolved.

Run `sh verify/reproduce.sh` from this directory. The [companion draft](../transmission/STATUS.md) handles the XXII transfer and the past-only crossing tests. The milestone is local and pending.
