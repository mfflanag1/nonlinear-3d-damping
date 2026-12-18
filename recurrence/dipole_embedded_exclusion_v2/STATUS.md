# Positive dipole frequencies in two compact stars

**17 December 2026 · Release #25 v2 · Computer-assisted result · Independent review of v2 pending**

The calculation excludes nonzero solutions of the degree-one field and phase equations at every real frequency $\omega>0$ for $k=3/2$ and $k=2$. The sign is attractive. There is no point mass. The normalization is $y(0)=1$, $4\pi\int G\,dv=y_+^{k+3/2}$ and the phase space is $L^2(1/(-G'))$ on $E<0$. This includes all three magnetic components, band edges, the two former open intervals and the high-frequency half-line. Translation remains at zero.

Read [Theorem 1.1 and its proof](paper/main.pdf), [research handoff](HANDOFF.md) and [verification audit](verify/AUDIT.md). All proof inputs are generated within this directory. The prior studies remain frozen.

## What changed in v2

[Section 8 of the v1 review](../independent_audit_dipole_embedded_20261217/REVIEW.md) identified one interval gap. The undivided absorb factor now takes the upper apocentre on each angular panel. Only the divided estimate retains the lower apocentre. Exactly 22 of the 260 far-zone bounds rise in each star. No maximum in the table below changes.

The manuscript now specifies trace mesh alignment, the low and centre steps for both stars, and the tail hypothesis $d\Omega\ge16$. Both assemblies require $1<\text{count}<256$. A separately compiled variant without trace subtraction loses the strict inequality for $k=2$. An Arb calculation using chords and a polar integral encloses selected orbit values independently of the binary64 table and angular correction. It also distinguishes the two apocentre conventions. See [the test record](verify/AUDIT.md) for coverage and limitations.

## Bounds

These are upper bounds for sufficient tests with target one. Different rows use different tests. At an interface either adjacent estimate applies. The first interval excludes its left endpoint.

| Frequency range | $k=3/2$ | $k=2$ |
|---|---:|---:|
| $(0,\omega_s]$ | 0.86717 | 0.85064 |
| $[\omega_s,b_0]$ | 0.94230 | 0.96265 |
| $[b_0,9/16]$ | 0.79604 | 0.91157 |
| $[9/16,2]$ | 0.90094 | 0.91462 |
| $[2,24]$ | 0.88438 | 0.91667 |
| $[24,\infty)$ | 0.86896 | 0.96289 |

| Parameter | $k=3/2$ | $k=2$ |
|---|---:|---:|
| Former left endpoint | 123/1024 | 177/2048 |
| Projection switch $\omega_s$ | 250/2048 | 180/2048 |
| Static grid change $b_0$ | 288/1024 | 168/1024 |
| Finite cells | 947 | 921 |
| Largest finite numerator | 64754173168 | 66152225574 |
| Maximizing cell in units of $1/2048$ | [252,254] | [242,244] |
| Half-line numerator | 59714079227 | 66169196038 |

The common denominator is $2^{36}=68719476736$. The final finite ledgers have no gap between 0 and 24. The two Arb runs give identical final ledgers. [Independent integer arithmetic](verify/logs/integers.log) verifies every cell and the tail from the rounded component data.

## What the diagnostic found

The initial signed Green and full-system Galerkin runs preceded the interval computation. The expanded 160-bit orbit runs have 960 and 1106 probes including the static control. In the requested scans from 0.12 and 0.086 through 24 the smallest full singular residuals were about 0.61914 and 0.54216. No sampled full eigenmode appeared. The unshifted scalar sufficient test did fail, reaching **11.84577 and 30.44629** near 0.37408 and 0.37740. The largest full singular residuals were 1.00000055 and 1.00000012 rounded up, where the response is small. A true mode requires zero residual.

The higher-resolution [224-bit orbit scans](verify/logs/diagnostics.log) give minimum full residuals of **0.62800 and 0.54702** on those ranges and unshifted scalar maxima of 11.04319 and 30.27631. Matrix computations in both scans use binary64. The scans are diagnostic.

There is a real obstruction to strict centered compression at $\omega_c=\sqrt{A(R)}$ and immediately above it. The vector $B_\omega=(A-\omega^2)r$ at the crossing is centered and annihilates all resonant traces. The full field equation has a nonzero residual against the unit first-moment test, about $-0.19300$ and $-0.11120$. The calculation retains that equation. It changes projection before the zero of $\langle B_\omega,t\rangle$ and uses the interior circular trace for the zero radial harmonic.

## Verification and limits

The calculation combines 160- and 224-bit Arb inputs and totals with outward IEEE binary64 orbit intervals. The exact check recomputes the sums, choices and joins from exported upper bounds. It shares the orbit enclosures. Optimized execution retains runtime checks. Controls include zero translation, changed coupling and sign, the false compressed eigenfield, two exact synthetic embedded dipole examples, and deliberately damaged certificates.

A possible gap in the earlier low-frequency circular-anchor enumeration is documented in [the handoff](HANDOFF.md). The new verifier covers both intersecting panels and recomputes the whole low interval. The argument has no numerical dependency on the earlier low-frequency result.

This package treats positive dipole frequencies only. The review by Claude Opus 5.5 covered v1 and demonstrated the local interval repair. It did not review this exact successor. The [receipt](milestone.local.json) remains local. The result alone establishes neither all-degree stability nor damping.
