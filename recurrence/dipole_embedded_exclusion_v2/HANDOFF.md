# Research handoff

**Degree one is covered for both stars at every positive real frequency in the stated phase space.** This is the computer-assisted argument for Release #25, revision 2. Start with [the paper](paper/main.pdf), in particular Sections 3, 5 and 6. The [audit guide](verify/AUDIT.md) maps the estimates to the computations and describes the independent arithmetic.

## Release #25 repair record

The [v1 audit by Claude Opus 5.5](../independent_audit_dipole_embedded_20261217/REVIEW.md) found one locally repairable gap. Its audited manifest hash was `fe7338b3c19e13818795b5e5a4a17279add8f038d827a72dfa5582e8b500ba15`. This copy implements all five requests in Section 8.

* **LRG-1** applies when the Jacobian absorbs the displacement singularity. Use Geom::ratio_up through Cell in the first alternative of far.cpp. With $v=\sin^2x$, $Bv/[X(1-v)+Bv]$ increases with $B$. Retain Geom::ratio only with the lower $b^2$ divisor on positive boxes. At zero the trivial unit bound suffices.
* **ES-6** requires alignment of every fixed trace pericentre with the static mesh. The circle step is enclosed separately.
* **ES-1 and ES-3** use $d\Omega>\omega\ge24>16$ on the tail and steps $384/4096$ on low, $512/4096$ on centre in each model.
* **ES-8** enforces both strict count inequalities even in the second summation. Both invalid endpoints have regression tests.
* **ES-9 and Section 7** add a production build without trace subtraction and an independent Arb sample. The latter computes $\kappa$ by polar angle and tests the panel majorant itself. See [the detailed protocol](verify/AUDIT.md).

## The constraint that must survive

In field energy let $t=Ar$, $e=r/\|r\|$, $B_\omega=t-\omega^2r$ and $Q_\omega=I-K_\omega$. The interior function $r$ has its decaying harmonic continuation. Pairing the full equation with $B_\omega$ gives $\psi\perp e$ at every positive frequency, equivalently $\psi(R)=0$. On the other hand $Q_\omega B_\omega=-\omega^2r$. At $\omega_c=\sqrt{A(R)}$ the field $B_\omega$ **already satisfies** $\psi(R)=0$. It is the equation in the missing direction $e$ that rejects the compressed solution. Using only the centered Rayleigh quotient would fail on an interval immediately to its right.

For $0<\omega\le\omega_s$, subtract $\alpha B_\omega$ to put $v=\psi-\alpha B_\omega$ in $t^\perp$ while preserving every resonant trace. Then

$$
 Q_\omega v=\alpha\omega^2 r,\qquad
 \langle e,v\rangle=\alpha(\omega^2-A_R)\|r\|,\qquad
 K_\omega[e,v]=-\alpha A_R\|r\|.
$$

The shift by $I/10$ produces a denominator $0.9A_R+0.1\omega^2$. The static part of the resulting functional is $(K_0-I/10)e$. In the coordinate $H_\psi=\psi-r\psi'$ the Green representative of an orbit is a running signed integral divided by $u^2$, together with one endpoint coordinate. The static and clipped dynamic vectors are summed on radial shells of width $1/128$ before subtracting a multiple of $t$. The unresolved dynamic factor uses the displacement and inverse-square-root integral from Section 5. The numerator, denominator and static vector must all use the same shift.

| Exceptional frequency | $k=3/2$ | $k=2$ |
|---|---:|---:|
| $\omega_c$ | 0.078435005 | 0.046693759 |
| $\omega_s$ | 250/2048 | 180/2048 |
| $\sqrt{A(C)}$ | 0.195561818 | 0.125638095 |
| Zero of $\langle B_\omega,t\rangle$ | 0.307072545 | 0.291512914 |

The projection switches to $e$ with $\alpha=0$ once $\omega\ge\omega_s>\omega_c$. This precedes the circular threshold and avoids dividing by the translation pairing near its zero. The frequency of the interior zero-radial-harmonic circle is $\sqrt{A(r)}$. Nearby interior resonances force $\psi(r_\omega)=0$. The code takes this trace only with strict brackets for the whole frequency cell. Contact at the energy surface alone gives no trace.

## What made the middle intervals close

* On $e^\perp$ the static kernel is $J(\min(u,v))/(u^2v^2)$. A rank-16 approximation with a Hilbert–Schmidt remainder controls arbitrary fields. A discrete eigenvalue of the sampled kernel alone would leave the complement uncontrolled.
* Subtract verified traces from the static factors. A weighted row-sum estimate of their interval Gram matrix bounds the static response on the constrained subspace. Plane rotations, regularized fits and trial weights are proposals. The checked bound also covers imperfect rotations, within-shell variation and the innermost shell.
* In each cell minimize the sum of a multiple of that static bound and the positive excess over the same multiple. Keep the common multiplier across all strips. Near a resonance take the minimum of the direct, displacement and paired Green estimates when available.
* From $9/16$ use kinetic Parseval. From 2 to 24 integrate in $\nu^2/\omega^2-1$, bounding a short interval at zero analytically. Above 24 use one first positive harmonic per azimuth and a periodic integral with positive variation. All three joins are included.

The tight finite cells are the low static cells 126 and 121 on the $1/1024$ grid. Both select $\beta=1/8$. The static and dynamic numerators are $(46689462492,24457055727)$ and $(48773183203,22564788940)$, respectively. The assembly is $(9S+4D)/8$ in ledger units, rounded strictly upwards. At $k=2$ the bound at 24 for the separate infinite tail is slightly larger than the largest finite bound.

## Circular-anchor audit note

The frozen predecessor's low-frequency loop uses the special extension above the circular maximum only for panel index zero. Its pericentre grid step is 32 radial knots and its apocentre step is 16. For a pericentre in the upper half of the strip, the diagonal $b=a$ can be in panel **one**. I did not find justification for always using the first panel's orbit data for that case. This is a potential gap in that enumeration. It does not imply the earlier exclusion statement is false.

This directory recalculates the low range from $0^+$, including the previous two endpoints. The new mixed loop uses every apocentre panel whose lower endpoint is below the strip's upper pericentre and whose frequency lower bound permits the circular case. It requires $n\ne0$ on that branch. With steps 64 and 32 both panels are included. The upper tests beyond the switch need only the positive contribution. The earlier files were left untouched.

## Reentry

The next independent check should verify the split between the divided and undivided estimates, including the path maxima in the far integral. The sampled Arb comparison shares the profile solver. The Gram, path and harmonic routines still require review beyond those samples. The prior circular-anchor note refers to the earlier low-frequency study, whose two-panel problem was already addressed in v1.

No higher-degree package enters this proof. The [evidence receipt](milestone.local.json) records a local successor pending independent review. No submission is implied.
