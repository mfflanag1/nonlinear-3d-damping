# Any two distinct regular states charge every later regular window

## Conditional recurrence conclusion

Use the setup of SENSORS.md, and let the regularity test at one time mean that \(g=c_*[b_t]_+^k\) with \(\|b_t-b_*\|_{C^2}\le\delta\) on the fixed collar. Write \(z\) for the vector of the finitely many exterior readings there. Take two regular times \(t_1,t_2\) with
\[
 d=\|g(t_1)-g(t_2)\|_{L^2_{x,v}}>0.
\]
There are constants \(c,C>0\), independent of the solution and of the times, such that every time interval \(J\) of length \(T\) on which the regularity test holds throughout satisfies
\[
 \left(\frac1T\int_J|z-\bar z_J|^2dt\right)^{1/2}
 \ge c\,d^2/\delta-C/T. \tag{1}
\]
No smallness between these times and the window is required. A nonspherical phase law is allowed provided the force is spherical. There is no assumption of equimeasurability with the star. The only conservation of phase volume here is between times of the same solution at fixed angular momentum.

In particular unbounded lengths of such future windows imply the required single-datum absolute force gap modulo independent rigid motions. A uniformly regular forward solution either has stationary rotation average or exhibits such gaps on every sufficiently long interval. The uniform defining-function test is strong. We do not establish the existence of a nonstationary solution with these windows.

## Energy step

We use the two sorting and strict-energy lemmas in the section “From integrated variance to the full diameter” of Forward XI, rigidity/paper/main.tex. Their proofs in case I at fixed exponent require neither the spectral nor the period-edge hypotheses; those hypotheses were used to prove a different variance estimate. For clarity the inputs and the adjustment to disconnected time sets follow.

Take \(\chi\) a fixed nonzero smooth bump rescaled to \(J\), and let \(\langle\cdot\rangle\) denote averaging against \(\chi^2/\int\chi^2\). Put \(U\) equal to the potential of \(\langle\rho\rangle\), \(E=U+|v|^2/2\) and \(g^\natural\) equal to the common rearrangement of \(g\) decreasing in \(E\) at each \(j\). The test at the two times and throughout the window supplies the close-to-stellar sublevels needed for the sorting lemmas. The phase-area function at fixed \(j\) is the same even across uncontrolled gaps by radial Hamiltonian transport. The choice of a nonnegative weighted average preserves the spatial closeness estimates on the sorting potential. Thus at all selected times, with \(I_t=\int E(g(t)-g^\natural)\),
\[
 c\|g(t)-g^\natural\|_2^2\le I_t
 \le C\delta\|H_1(t)-H_1^\natural\|_2,
 \qquad
 \frac{\|F(t)-F^\natural\|_2^2}{8\pi}\le (1-\gamma) I_t \tag{2}
\]
for a fixed \(\gamma>0\).

Here are details of applicability. The area increment lower bound of the sorting lemma uses a single time and the \(C^2\) defining-function error. The radial energy has a unique minimum at fixed \(j\), the radius of the perturbed minimum has \(j/r_m^2\) bounded, and on its right a segment of length comparable to the square root of the level excess lies below that level. The velocity derivative at the upper branch is at most a constant times that square root. Thus the rearranged law is uniformly Lipschitz in energy, with slopes converging on regular interior action sets by the implicit-level formula. The level thresholds for mismatches are within \(C\delta\) of \(E\), giving the first two bounds on \(I_t\) by the layer formula and the squared lower bound by the uniform Lipschitz constant. The upper bound uses the velocity power conversion of HARDY.md, valid also for the sorted power. For that conversion one may use an integrated phase bound for the inverse weight, since the upper estimate requires only phase \(L^1\) of the law difference and rearrangement preserves the full histogram. This works for every allowed \(\ell\).

The strict fraction follows by the compactness argument of the cited strict-energy lemma. If it failed as \(\delta\to0\), normalize the difference by \(\sqrt{I_t}\), take a weak phase \(L^2\) limit \(l\) and a strong field limit by compact support and Poisson. Subtracting the threshold value of a smooth action test at each level bounds its integral against the unnormalized difference by its energy Lipschitz constant times \(I_t\); hence the limit has zero stellar angular average. The sharp interior limit of the layer bound gives \(\int|l|^2/p\le2\) by exhaustion over regular actions, with \(p=-G'(E_*)\), and the shrinking support collar removes the exterior. Yet \(\|F_l\|_2^2\ge8\pi\). This contradicts the strict radial inequality \(\|F_l\|_2^2/(4\pi)<\int|l|^2/p\), obtained by writing the velocity-even part as \(-p\mathcal D Y\) and using the odd primitive estimate in FREQUENCIES.md. This explanation also shows why smallness is needed only on the selected states and for the sorting potential.

Now energy conservation makes \(I_t-\|F(t)-\langle F\rangle\|_2^2/(8\pi)\) constant. That constant is at most \(\langle I\rangle\) and \(\|\langle F\rangle-F^\natural\|_2^2/(8\pi)\le\langle I\rangle\) by Jensen. The triangle inequality squared with a multiplier \(1+\alpha\) on the first term in (2), chosen with \((1+\alpha)(1-\gamma)<1\), yields \(I_{t_i}\le C\langle I\rangle\). Thus \(d^2\le C\langle I\rangle\).

The proof of SENSORS.md gives \(\|\chi(H_1-H_1^\natural)\|_2\le C(\|\chi h\|_2+\|\chi'\|_2)\) by sorting before time centering. Equations (1) there and (2) here then yield
\[
 d^2\le C\delta\left(\langle |z-\langle z\rangle|^2\rangle^{1/2}+T^{-1}\right).
\]
The weighted variance is at most a fixed multiple of ordinary variance on \(J\), by testing its minimum at \(\bar z_J\). This proves (1).

## Rigid motions

The finite readings are bounded linear force tests. On each long regular interval (1) supplies a pair of times separated by a fixed positive unaligned force norm. In fact for radial vector forces \(F_1,F_2\) the optimized distance is at least a universal positive multiple of their ordinary distance. Rotations fix each such field. By Plancherel the cross term for translation by \(y\) replaces the real radial product of the signed Fourier amplitudes by that product times \(\sin(|\xi||y|)/(|\xi||y|)\). The multiplier is at most one and at least \(-1/\pi\). On positive products the squared gap can only increase. On negative products it remains at least \((1-1/\pi)/2\) times the original squared gap by \(2|uv|\le |u|^2+|v|^2\). This argument uses radial vector equivariance and reality, with the common imaginary radial Fourier direction. Taking windows arbitrarily far in the future proves the conditional recurrence claim.
