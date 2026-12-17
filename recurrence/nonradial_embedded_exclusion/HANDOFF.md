# Research handoff

## Reentry

Start with Sections 3 and 4 of [the paper](paper/main.pdf). The remaining dipole windows are $(123/1024,24)$ for $k=3/2$ and $(177/2048,24)$ for $k=2$. The quadrupole window is $(1/256,64)$ in both stars. No conclusion about point spectrum is available inside those windows from this package.

The field norm includes the exterior harmonic energy. In degree one let $t=Ar$, $e=r/\|r\|$ and $B_\omega=t-\omega^2 r$. For a full eigenfield $\psi$ one has $\psi\perp e$. The field $v=\psi-\alpha B_\omega$ can be put in $t^\perp$ at low frequency. It keeps every resonant trace. The equation left to enforce is $(I-K_\omega)v=\alpha\omega^2r$. Energy testing by $v$ and force testing by $e$ both matter.

The static cross term is essential. Although $K_0t=t$, $K_0r$ is a different field. The dual norm of $P_{t^\perp}(K_0-0.1 I)e$ is bounded in the Arb pass by the Green integral. It enters the low scalar test through both the numerator and the denominator. Earlier trial endpoints without this term are superseded.

## Next dipole calculation

1. Keep the two signed identities from equation (11). The field-energy projection onto $t^\perp$ is a useful change of unknown. The physical first moment forces $\psi(R)=0$. Treating the two as interchangeable loses the equation that rejects the spurious crossing.
2. In the low cover the mixed functional is estimated by summing absolute values on both sides of the pole. Compute its signed Green representative on a radial partition, add the static vector, and project before taking the norm. Bound the unresolved part of that representative using the local displacement estimate (15) and the integral of the inverse square root in (19). The existing scalar rows already fail at bin 559 or 395. Further refinement of just the final arithmetic cannot fix that loss.
3. At the circular $n=0$ side, the harmonic need not vanish. The rule for a circular anchor in the negative half of (14) applies only when $n\ne0$. Above $\sqrt{A(C)}$, use a two-variable level chart or exploit the circular trace $\psi(r_\omega)=0$ with $A(r_\omega)=\omega^2$ when the circle is interior. Do not divide by $\langle B_\omega,t\rangle$ through its zero. One can switch the projection functional there.
4. The boundary of the quadrupole slow band changes the useful comparison direction. Section 5 works by decreasing $a$ at fixed $b$ inside a checked cap. Away from the cap one needs estimates for level charts that can also touch circles or the energy surface. The high-frequency argument absorbs all but one harmonic per azimuth by kinetic Parseval.

## Degree and damping implications

For every $\ell\ge3$ the new upper cutoff $54\ell$ follows from the separate $|j|=2$ variation sum. It leaves $0<\omega/\ell<54$. A degree cutoff would follow by quantifying the uniform block estimate in the local all-degree study. Specifically, for $s=2^{-1/8}$, seek a certified $C_*$ such that

$$
 C_*(\ell+1)^{-1/8}
 \left(\frac{1+\log(2(\ell+1))}{1-s}
 +\frac{s\log 2}{(1-s)^2}\right)<1
$$

for all sufficiently large $\ell$. This is the geometric sum of the bounds for $N=2^u(\ell+1)$. The bottlenecks are a lower singular value for the frequency derivative including the corners, second derivative bounds, the tangent inverse vector field on the circular side, its divergence, uniform sublevel areas for the normalized phases, the normalized flow variation, and the constants in the weighted velocity and logarithmic integrals. The high-frequency calculation avoids these near-cancellation constants by using a lower bound on $d=\nu/\Omega$. It supplies no comparison of that kind for all $n+j\kappa$.

An effective degree cutoff would still require checking the remaining finite degrees, including the middle intervals above. For the nonlinear application the relevant local statement is Corollary 4.3 of the all-time study. Absence of nonzero eigenfrequencies on its specified phase space would give the mean-square averaged field residual on long physical intervals under the other hypotheses there. The present exclusions leave this spectral hypothesis unresolved. No claim of fixed-data pointwise decay is made.

## Local files

The entire computation is reproducible inside this directory with the commands in [the audit](verify/AUDIT.md). The two prerequisite studies and the radial package remain separate. No prior log is used as a proof input. The [pending receipt](milestone.local.json) records this local result for later reconciliation.

