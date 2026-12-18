# Hostile referee report on Phase 3

17 December 2026 · Independent Codex review of the pinned `recurrence/fable_phase3/` package

**Recommendation. Proceed with integration into Paper 4 after local corrections. Hold joint submission of the present text.** I found **no fatal defect and no substantial gap** in the analytic results. The time and orbit Fourier estimates close with the stated dependence on $T$. The moving-star proof rules out concentration at the selected frequency. The example has exactly zero oscillatory density despite nonzero transport of the distribution. One definition in the field lemma needs completion. The most consequential corrections are to the sign and normalization of the light-shell experiment, the accuracy claimed for the field test and the interpretation of the mode search. None of the proofs uses those experiments.

The defensible combined claim is the coexistence of the Phase 2 Lipschitz examples with an exponential **upper** bound and a quantitative obstruction to uniform higher regularity. The order of the amplitude, rigidity for arbitrarily small $C^1$ perturbations alone, and convergence for an individual smooth launch remain open. Theorem 2 includes connected perturbations without requiring connectedness. Its mode separation and mean-density condition are substantive hypotheses.

I used the manuscript alone for the blind derivations and falsification attempts. The [frozen notes](scratch/blind_notes.md), [timeline](scratch/blind_timeline.log) and [hash list](scratch/blind_freeze.sha256) predate access to the earlier versions, supporting notes, code, reference outputs and PDF content. All unqualified line numbers below refer to [the frozen TeX](scratch/snapshot/paper/main.tex). After unblinding I checked the cited Phase 2 manuscript for compatibility only. This is an independent audit of Phase 3, with no external reviewer calls, literature search or fresh verification of the Phase 2 construction.

## Result-by-result verdict

| Result | Verdict | Decisive point |
|---|---|---|
| Lemma 4, turning points, pp. 5–6 | Pass, ES1 | Uniform finite slopes extend to the boundary. An everywhere classical derivative would be stronger. Both Jacobians and the field constant check. |
| Lemma 5, field, p. 6 | Pass after LRG1 | The proof supplies the continuous extension at the origin. The definition should prescribe it. |
| Lemma 6 and Proposition 7, pp. 7–9 | Pass, ES1 | The resonant trace belongs to the total coefficient. The zero orbital harmonic costs only $\varepsilon N/\nu$. |
| Lemma 8 and Theorem 1, p. 10 | Pass | The support barriers, twist and cutoff are uniform in the solution and period. Equation (1.2) follows with the given lower limit. |
| Lemma 9, pp. 11–12 | Pass | Zero orbit mean removes the static freedom. The surviving positive term is $\mu_0/r^3$. |
| Theorem 2, pp. 11–14 | Pass, ES2 | The time mean suffices. The selected field converges strongly, and the shrinking resonant strips carry no residual field. |
| Corollary 3, pp. 2–3 | Pass, ES3 | Both exponents and both smallness conditions check. Dini smallness must be quantified. |
| Proposition 10, pp. 14–15 | Pass | The frequency bound covers the stated weak modes for every fixed $1<k<7/2$. The weighted conclusion has extra hypotheses. |
| Proposition 11, pp. 15–17 | Pass, ES4 | The core cancellation is exact. Positivity, connectedness, regularity and a static force are compatible with a nonstationary distribution. |
| Section 8 and accompanying programs | Correct before publication, FS1–FS3, LRG2, ES4 | All nine logs reproduce exactly. Several descriptions or inferences exceed what the code computes. |
| Phase 2 interface | Compatible, ES5 | The fixed annulus, speed bound and period match. The existence theorem remains a separate dependency. |

### Classification and repairs

**F** means fatal, **SG** substantial gap, **LRG** locally repairable gap, **FS** formula or sign slip and **ES** exposition or scope. I found zero F, zero SG, two LRG, three FS and five ES items. LRG2 concerns the numerical interpretation alone. The detailed calculations below support these findings.

| ID | Location | Finding and minimal repair |
|---|---|---|
| LRG1 | 181–190, 201–205 | The equation for $r^2z$ leaves $z(0)$ arbitrary. Take $\gamma=0$ and $z=\mathbf1_{\{0\}}$ to violate the literal norm estimate. Define $z$ by the mass quotient for $r>0$ and set $z(0)=0$. The proof then works and the applications already require this value. |
| LRG2 | 96, 562, `gap_modes.py` 1–4, 42–50 | The discrete pole at the smallest quadrature frequency and errors in that frequency prevent a continuum conclusion. A single equality of quadratic forms is insufficient. State the generalized eigenvector condition, identify the sampled edge, and report candidate crossings or non-detections at the chosen resolution. |
| FS1 | 566, `neutral_mode_dini.py` 1–5, 25–36, 54–58 | In the paper's convention the positive matrix used on the right of the resonance corresponds to a **negative** energy derivative. Write $S'_0=-\kappa_0 h$ times the angular-momentum weight with $\kappa_0>0$. Restore or explicitly absorb the factor $1/3$ from the Kepler derivative. Compare the largest positive eigenvalues with that sign fixed. |
| FS2 | 566, same script 37–49, 59–66 | The computed family is $(x/0.12)^\beta$ times the cutoff on $x>0$. The printed $x^\beta$ changes the quoted factor of 26 to about 196 in common units. Specify the dimensionless argument and define the displayed Dini size with 1 as in the code. |
| FS3 | 558, `star_coordinates.py` 43–54, 65–66 | The stated $10^{-3}$ ceiling is exceeded. Use $1.5\times10^{-3}$ for these runs. The test multiplier depends on $q,u$ only. It accepts $\ell$ as an unused argument. It compares the phase integral, without independently summing the Fourier series. |
| ES1 | 19, 122–147, 153–156, 251–254, 295 | Specify finite-difference monotonicity at nonsmooth diagonal points, the limiting circular period and $a<b$ in the indicator bound. Describe the resonant zero as a trace of a Fourier coefficient. |
| ES2 | 19, 65–68, 424, 458 | Use the actual time-mean derivative bound in the abstract. Write essential supremum for the third derivative and for a.e. source bounds. A classical $C^2$ bound on the mean density is sufficient but stronger. |
| ES3 | 74–94, 570–575 | State the precise uniform Dini consequence and retain the dependence on $\beta,T,d$. Avoid describing the exponential rate or the full $C^1$ threshold as sharp. |
| ES4 | 528–550, 564 | Give the additive constant for the normalized potential, specify smooth continuation in the moment inversion, and distinguish the finitely differentiable polynomial test and fitted density check from the smooth construction. |
| ES5 | 14, 94–100, 575, 589–591 and Phase 2 | Reconcile notation, duplicated labels, the open amplitude remark and local-file citations in the merged text. Keep the initial-value question distinct. |

## Analytic audit

### Turning points and the center

Differentiation with $d/dq=r^{-1}d/dr$ gives $P'=2U+rU'$, $P''=3U'/r+U''=\mu/r^3+4\pi\rho$ and

$$
 P'''=-4\pi(\rho_{\rm av}-\rho)/r^2+4\pi\rho'/r .
$$

Here $U$ denotes the frozen potential. Direct differentiation gives $\dot q=u$, $\dot u=2E-P'$, and $u^2/2=2Eq-P-\ell$. Both endpoints lie on the line $2Eq-\ell$. Thus $E=P[a,b]/2$ and $\ell=aP[a,b]-P(a)=2abW[a,b]$ for $W(q)=U(\sqrt{2q})$. The sign uses $U'\ge0$, independently of the curvature bounds. The chord excess is $(q-a)(b-q)D$, where $D=P[a,b,q]$. It is positive between distinct endpoints. The autonomous ODE and the simple turning zeros of the chord excess give uniqueness up to time shift. With $t_\theta=\sin^2(\theta/2)$ one obtains

$$
 q=(1-t_\theta)a+t_\theta b,\qquad
 \dot\theta=\sqrt{2D},\qquad
 \mathcal T=\sqrt2\int_0^\pi D^{-1/2}\,d\theta .
$$

The two coordinate weights in the simplex integral are $\sigma_0+(1-t_\theta)\sigma_2$ and $\sigma_1+t_\theta\sigma_2$. Each has integral at least $1/6$. Condition (2.3) bounds the decrease in $D$ above and below by positive constants times the coordinate increment. Its range is $[1/(2\kappa),\kappa/2]$. Consequently both period slopes and both slopes of $-\Omega$ are uniformly positive in the finite-difference sense, including admissible comparisons to a boundary. For $a<b$ the simplex argument is nonconstant affine, so the null exceptional set of $P'''$ has null preimage and dominated differentiation also gives positive partial derivatives, one-sided at an edge. The angle map has bounded positive speed, which supplies the inverse Lipschitz estimate for the phase and then for $Q,u$.

At a smooth diagonal point $\mathcal T(a,a)=2\pi/\sqrt{P''(a)}$ and each endpoint derivative is $-\pi P'''(a)/(2P''(a)^{3/2})$. This is a limiting radial period. At $a=0$, $E=W(b)$ and $v_{\rm peri}^2=bP[0,a,b]$ by continuity. A center crossing is regular in Cartesian phase space. For the unperturbed polytrope $\rho_{\rm av}-\rho=-\rho_0''(0)r^2/5+o(r^2)$, hence $P_0'''(0)=24\pi\rho_0''(0)/5<0$. The fixed-positive-$L$ energy derivative does not follow because the two endpoints move in opposite directions.

**Countertest for ES1.** On $[0,1]$ set $P(0)=0$ and $P''=4-q(1+\sin(\log q)/4)$, continuously extended at zero. The slopes of $P''$ obey (2.3), and $W'>0$ by convexity. For $a=0$, $q=tb$, the oscillatory part of $D$ equals

$$
 -\frac b4\operatorname{Im}\!\left[b^i
 \frac{1-t^{2+i}}{(2+i)(3+i)(1-t)}\right].
$$

The imaginary part of the fraction is strictly negative for $0<t<1$ because $e^{-2s}(\cos s+\sin s)<1$ for $s=-\log t>0$. The first-order expansion of the period therefore has distinct slopes along $b=e^{-2\pi j}$ and $b=e^{\pi-2\pi j}$. I get $0.17385446$ and $0.21884462$. This falsifies an everywhere classical version at the center while preserving the lemma as used.

### Volume and field

With $p=x\cdot v/r$ and $L=|x\times v|$, the two angular integrations give $4\pi r^2\,dr$ and $2\pi L\,dL\,dp/r^2$. Now $L\,dL=d\ell$, and the radial Hamiltonian at fixed $\ell$ has $dr\,dp=dt\,dE=d\psi\,dE/\Omega$ in absolute measure. One full phase already covers both signs of $p$. Since $2E-P'(a)=(b-a)P[a,a,b]$ and $2E_b=P[a,b,b]$, the signed determinant for $(E,\ell)$ is $-w$ with

$$
 w=\tfrac12(b-a)P[a,a,b]P[a,b,b].
$$

This gives $8\pi^2w/\Omega$ and the phase normalization contributes $2\pi$ in (2.8), yielding **$16\pi^3$**. Radial and circular families have zero phase volume. The spherical representatives at fixed phase need no azimuthal closing of the Cartesian orbit.

For the indicator, $e_0=\psi_q/\pi$ and $e_m=\sin(m\psi_q)/(\pi m)$ otherwise. Clamping at either endpoint and the inverse-cosine square-root bound give the minimum of $C/(1+|m|)$ and $C(|q-q'|/(b-a))^{1/2}$. Interpolation gives Lemma 4(d). The interval Fourier partial sums are uniformly bounded by the sine-sum bound. Alternatively Fejér means suffice for $L^1$ data. The endpoints have zero phase measure for $a<b$. In the difference of masses only $a<\min(q,q_1)$ contributes, and $w$ absorbs the factor $(b-a)^{-\alpha}$. Division by $r^2$ yields $O(r^{2\alpha})$ at zero. The remaining term is bounded by $2((r-r')/r)^\alpha |z(r')|$ for $r'<r$. This proves the claimed field norm with LRG1 repaired.

The [blind orbit test](scratch/blind_orbits.txt) recovered the signed determinant symbolically and compared the period with full Cartesian integrations including radial and near-circular motion. The largest relative error was $7.8\times10^{-14}$. For the separate normalization check $U=q$ on $E\le1$, $w/\Omega=b-a$. The full volume is $16\pi^3/12$. For $\gamma=1+q+u^2+iu$ on that ball the velocity-ball mean of $u^2$ is $4q(1-q)/5$. Incomplete beta integrals and the nonconstant Fourier harmonics gave six mass comparisons within $7.1\times10^{-14}$. The harmonic potential here checks normalization only.

### The common estimate and the shell theorem

**Uniform support.** A Lipschitz solution of the transport equation is constant on characteristics. One can integrate along the flow for almost every starting point using measure preservation and then pass by continuity to every starting point. For the shell the star remains static under the total force, so the same argument applies to $S$. The fixed velocity cutoff bounds $\|S\|_\infty$, the mass perturbation and the density Lipschitz constant by $C\varepsilon$. The shell current bounds the time derivative of enclosed mass. With $L^2\le Mr_1^3/(2r_2^2)$ a trapped orbit has $\ddot r\le-M/(4r_2^2)$, impossible. If $E_K=|v|^2/2-M/r$ ever reaches $-M/(4r_2)$, its $O(\varepsilon)$ rate of change permits $\dot u\ge M/(3r_2)$ for $8r_2^2V/M$. This gives an increase of at least $8r_2V/3>2r_2V$.

The exterior mean energy is therefore strictly negative with a uniform margin. The centrifugal barrier and decay of the mean potential bound both turning radii away from zero and infinity. For instance the turning equation implies $L_0^2/(2r^2)\le M/r+C\varepsilon$ and $M/r\ge M/(5r_2)-C\varepsilon$. Choose the finite interval before imposing the last smallness bound on $\varepsilon$. On it the Kepler curvatures are $M/r^3$ and $-3M/r^5$, perturbed in $L^\infty$ by $O(\varepsilon)$. The central replacement affects only the equation where the shell is zero. No reciprocal separation $1/(r_1-R_0)$, period or individual orbit parameter enters the constants. Total shell mass is conserved, so the fluctuating force vanishes beyond $r_2$ and inside $r_1$.

**Transport and trace.** In the sign convention of (3.1), $F_f=\bar F-z e_r$, so $z e_r\cdot\nabla_v f$ has the positive sign on the right. Bounded speeds, Lipschitz force and $\Omega\ge c$ give the uniform Cartesian flow estimates (3.3). In particular $v_{\rm peri}^2$ is Lipschitz in $b$, hence the square-root dependence for the velocity. For the exterior case the Hessian bound controls $U'/r$. The representative $\Phi$ can rotate after one radial cycle. Spherical invariance gives periodicity of the scalar integrand and invariance of its differentiability set. The area formula, Fubini and integration by parts thus give

$$
 i(m\Omega+n\omega)s_{mn}=g_{mn},\qquad
 |s_{mn}|\le C\varepsilon/(1+|m|)\quad(n\ne0).
$$

For $a_F=0$ all these coefficients vanish a.e. since a nonzero orbital harmonic has at most one resonant $b$ for each $a$, and $m=0$ has no zero denominator. Countability and continuity imply stationarity, even at exceptional orbits.

The total coefficient on the right has the continuous representative on the left. This explains the resonant zero without evaluating a weak derivative on a null torus. For the finite-difference estimate one may approach $b_*$ through good $b'$ for each good $(a,b)$ with $|b'-b_*|\le |b-b_*|$. The factor two in $|b-b'|\le2|b-b_*|$ accommodates jumps of $\varpi$. At the outer face (A2) gives zero in a neighborhood. At the circular face subtract the phase average for $m\ne0$ and rotate the comparison point to align the limiting circle. The phase-space discrepancy is $O(\sqrt{b-a})$. This treats a projected minimum even when the resonance lies outside the interval. No division by radial momentum or by $a$ is required.

**Linear and nonlinear sources.** Write $\partial_p=e_r\cdot\nabla_v$ at fixed $x$ and tangential velocity. On a mean orbit $E_0=E+U_0(r)-\bar U(r)$, so the orbital mean of $\varphi'(E_0)z_n(r)\dot r$ vanishes as an integral of a radial primitive. This uses neither stationarity of $f_0$ in the mean potential nor conservation of $E_0$ along that orbit. The extension $z_n(r)e_r$ is $C^\alpha$ with norm at most $CN_n$ because $z_n(0)=0$. The linear part thus has phase decay $O((1+|m|)^{-\alpha}N_n^0)$ and $b$ modulus $O(|\Delta b|^{\alpha/2}N_n^0)$.

Parseval in time at each fixed spatial point bounds the rms value of $z e_r$ by $N$ and that of its difference by $C|\Delta x|^\alpha N$. Cauchy–Schwarz against the bounded derivative of $S$ yields (3.7). Only the **sum** of the source terms must vanish on a resonance. With $h=|b-b_*|$ this gives the right side of (3.9),

$$
 C h^{\alpha/2}(N_n^0+\varepsilon N)+C\varpi(C\sqrt h)N .
$$

**Division and summation.** For $m\ne0$ the transverse denominator is at least $c|m|h$. Inside $h\le s$ integrate the undivided $s_{mn}$, at cost $C\varepsilon s/|m|$. Outside, $h^{\alpha/2-1}$ is integrable, and the substitution $\sigma=C\sqrt h$ costs only an additional $O(\varepsilon)$ outside the stated limits. With $\nu=|n|\omega$ and $\mathcal B$ as at line 300 this gives $J_{mn}\le C(N_n^0+\mathcal B(s))/|m|$. For $2|m|\Omega_+<\nu$ one uses $2/\nu$ directly. In the field lemma with exponent $1/8$, the two sums scale as $\nu^{-1}\sum_{1\le m\lesssim\nu}m^{-3/4}$ and $\sum_{m\gtrsim\nu}m^{-7/4}$ at large $\nu$. Both are $O(\nu^{-3/4})$. At small $\nu$ the second sum begins at one. The zero harmonic contributes $C\varepsilon N/\nu$. This proves (3.10) with no logarithm in the linear data.

The squared frequency weights sum to $O(1+T)$ and $O(T^2)$ respectively, giving (3.12). Interpolating the spatial Lipschitz bound with temporal integration by parts yields $N\le C\varepsilon\sqrt{1+T}$. At a maximizing radius, Parseval and the time derivative bound give

$$
 N^2\ge c a_F^2\min\{1,a_F/(T\varepsilon)\}.
$$

For $T\varepsilon\le1$ and sufficiently small $\varepsilon$ this gives $a_F^2\le N$. If $(1+T)\varepsilon>1$ the asserted inequality is automatic once $0<a_F<1$ is established. In the remaining shell case $0<N<1$ and $N_n^0=0$. Taking $s=N$ and dividing by $N$ gives $1\le C(1+T)(2\varepsilon+\int_{\sqrt N}^1\varpi(\sigma)\,d\sigma/\sigma)$. Enlarge $C$ by at most two and use $a_F\le\sqrt N$. The result is exactly

$$
 \boxed{1\le C(1+T)\left(\varepsilon+
             \int_{a_F}^1\varpi(s)\frac{ds}{s}\right)} .
$$

The [scalar stress tests](scratch/blind_estimates.txt) cover all three minimizer locations, the moving minimizer, large and small frequencies and the cutoff change. These tests model individual estimates, without claiming to construct VP solutions.

### Whole-star contradiction and the post-I hypotheses

**Mean orbits.** At fixed $B,d$ one may negate the assertion with $C=j$ and $\varepsilon_0=1/j$ for $j\ge2$. A common compact box controls the density, field and current perturbations by $C\varepsilon_j$. In the support ball, $-2U_0-rU'_0=\mu_0/r+8\pi\int_r^\infty\rho_0(s)s\,ds$ has a strictly positive minimum including its center limit. The same fixed-time virial argument as above bounds $E_0$ away from zero on occupied points, giving a uniform outer barrier for the mean potential. The lower mass bound $c\min(r^3,1)$ survives the signed mean perturbation. Both Hessian eigenvalues $U'/r$ and $4\pi\rho-2U'/r$ stay bounded.

Write $\sigma=\bar\rho_j$ for the time-mean perturbation. From (1.6) and the exterior Lipschitz bound, $|\sigma'|\le C(\varepsilon_j+j^{-1})r$ a.e. Therefore

$$
 |\sigma_{\rm av}-\sigma(r)|
 \le\frac{3}{r^3}\int_0^r C(\varepsilon_j+j^{-1})(r^2-s^2)s^2\,ds
 \le C(\varepsilon_j+j^{-1})r^2 .
$$

This is sufficient for convergence of $P_j''$ uniformly and of $P_j'''$ in $L^\infty$ on the fixed interval. Integrating the essentially bounded derivative up to zero supplies Lipschitz curvature. The instantaneous estimates on $z$ require only density, current and mass conservation. I found no use of a time-slice version of (1.6). This validates the weakening after I. Conversely, the a.e. derivative bound alone supplies no classical third derivative at every point.

**Selection and compactness.** In a violating sequence (5.4) gives $a_j^2\le N_j<1$ and $\|\{M_{j,n}\}\|_{\ell^2}\le C N_j/j$. By the symmetry for real solutions a positive $n_j$ exists with $H_j=N_{j,n_j}\ge\sqrt j M_{j,n_j}>0$. Equation (3.10) then implies

$$
 1\le C\big[(1+\nu_j)^{-3/4}+j^{-1/2}\big],\qquad
 \frac{\mathcal B_j(N_j)+\varepsilon_j N_j+\nu_j^{-1}\varepsilon_j N_j}{H_j}
       \le C j^{-1/2}
$$

in that order, since the first bound makes $\nu_j=2\pi n_j/T_j$ bounded above. There is no hidden lower bound on $\nu_j$. Common compact support and the strict gain from $\alpha\le1/16$ to $1/8$ give strong $C^\alpha$ convergence to $\zeta$ with norm one. In particular the limit field is nonzero. The harmonic numbers can vary. For each fixed $\lambda'\in\Lambda$, passage to the limit gives $|\lambda-\lambda'|\ge d$ with $\lambda=\lim\nu_j$. Neither closedness of $\Lambda$ nor convergence of $n_j$ is needed. The strengthened theorem uses the same $d$ for the entire sequence.

**No hidden concentrated source.** At fixed $(x,v)$ the chosen time coefficient of $z_j\partial_p S_j$ divided by $H_j$ is bounded a.e. by $\varepsilon_j N_j/H_j$ by Cauchy–Schwarz. This gives even essential-supremum convergence to zero before division by the detuning. The linear part converges along the varying orbits. Bounded speed and $|\hat z_j(r)\dot r|\le Cr^\alpha$ remove the apparent singularity at $r=0$.

Uniform convergence of the source alone would be inadequate. For example a scalar height $1/L$ divided by distance $x$ has integral one on $[e^{-L},1]$. For fixed $m\ne0$, the growth of the absolute detuning above its minimum is at least $c|m||b-b_*|$, even after projection to an endpoint. Comparing the two minimizers bounds their shift by $C\|h_j-h\|_\infty/|m|$ with the signed detunings of line 460. Hence for fixed $\tau>0$ and large $j$ the limiting strip lies within distance $2\tau$ of the moving minimum. The inner undivided estimate at $s=N_j$ costs $C_m\varepsilon_jN_j/H_j$. On the rest, (3.11) stopped at $2\tau$ gives

$$
 \int_{|b-b_*|\le\tau}|\hat s_{j,m}|\,db
 \le C_m\left(\tau^{\alpha/2}+\mathcal B_j(N_j)/H_j\right)
 \le C_m(\tau^{\alpha/2}+j^{-1/2}).
$$

This estimate is uniform for a.e. $a$. Off the strip the quotient converges in essential supremum. The zero harmonic tends to zero even for $\nu_j\to0$ by the term with $\nu_j^{-1}$ above. For $a<b$, convergence of the indicator coefficients follows from convergence of $Q_j$ except at a null set of phases. The bounds $\int|\hat s_{j,m}|\,db\le C/|m|$ and $|e_m^j|\le C/|m|$ control the integrated tail by $\sum C/m^2$. Thus (2.8) passes to the limit without any distribution supported on a resonant curve. The proof does not require a uniform $L^p$ bound on the full normalized sequence.

**Mode class.** In the limit the nonlinear error disappears from (3.9). Take the geometric mean of the two bounds in (5.7), divide by the detuning and define the quotient arbitrarily on its null zero set. This gives

$$
 |\hat s_m|\le C|m|^{-1-\alpha/2}|b-b_*|^{-1+\alpha/4}.
$$

The choice $p=1+\alpha/8$ satisfies $p(1-\alpha/4)<1$. The $L^p(D)$ norms sum absolutely, and $w_0/\Omega_0$ is bounded. No inverse power of $|\varphi'|$ is used here. This works down to every fixed $k>1$, with no uniform claim as $k\downarrow1$. Integration by parts in phase on each invariant orbit gives the weak transport equation. Averaging tests over simultaneous rotations is sufficient. The cutoff region and the chosen orbit region are invariant, the source vanishes off the star and there is an outer collar where the coefficients vanish. Extension by zero has no transverse flux. This constructs exactly (1.4) with compact support and zero orbit mean. For $\lambda>0$ it contradicts the retained separation from $\Lambda$.

### Zero frequency and the linear spectrum

**Antonov argument.** For $\lambda=0$ split into real and imaginary parts. With $Y'=\zeta$, transport and zero orbit mean force $\gamma=\varphi'(E_0)(Y-\langle Y\rangle)$. The total mass is zero, so $Y'$ vanishes outside the star. Poisson integration by parts gives

$$
 \frac1{4\pi}\int|\nabla Y|^2\,dx
 =-\iint\gamma Y\,dx\,dv
 =\iint|\varphi'|(Y-\langle Y\rangle)^2\,dx\,dv .
$$

The primitive $h$ of the centered radial function vanishes at both turning points by time reversal. For a nondegenerate orbit $u=\dot q$ has simple zeros there and $\ddot u=-P_0''u$. On each open half orbit one has

$$
 \dot h^2 = u^2\left((h/u)^{\cdot}\right)^2+P_0''h^2+
             (h^2\dot u/u)^{\cdot}.
$$

The boundary expression is $O(|t-t_{\rm turn}|)$. Integrating first on each orbit avoids any need for a uniform estimate on $h/u$ near a circle. The uniform bound on $h$ itself follows from the bounded period on the occupied triangle. Since $\gamma$ is the flow derivative of $\varphi'h$, the radial flux identity has the **plus** sign $Y'=4\pi\int\varphi'h\dot r\,dv$. Velocity integration by parts gives $\int|\varphi'|\dot r^2\,dv=\rho_0$. Cauchy–Schwarz therefore bounds the field energy above by $\iint|\varphi'|4\pi\rho_0 h^2$. The orbit identity bounds it below by the same expression with $4\pi\rho_0$ replaced by $4\pi\rho_0+\mu_0/r^3$. The positive difference forces $h=0$ on the occupied set and $\zeta=0$, a contradiction. This excludes the zero-mean static limit. Arbitrary changes of equilibrium need not have zero orbit mean.

**Proposition 10(i).** On unbounded exterior trajectories the homogeneous equation propagates $\gamma$ by a unit-modulus factor. For a weak solution this follows by pulling back tests along the smooth volume-preserving flow and integrating the resulting scalar distributional ODE. Compact support then kills it a.e. On bounded exterior trajectories every resonant level is null by monotonicity on a countable exhaustion by triangles. For $0<a<b_*$ in the interior the weight $w/\Omega$ is locally positive. Fubini gives integrability of $s_m(a,\cdot)$ near the resonant point for a.e. $a$. A nonzero continuous $g_m(a,b_*)$ would force a nonintegrable simple pole. The circular zero follows from rotational invariance and the outer zero from support.

For this linear application integrate the Hölder difference bound **all the way to zero**, without invoking the nonlinear Lipschitz bound (3.5) for a weak mode. The integral of $h^{-1+\alpha/2}$ is finite. Starting with any available positive exponent below the regularities of $\zeta$ and $\nabla_v f_0$ gives $C^{1/8}$ for $\zeta$. Reapply with the fixed $\alpha=\min(1/16,k-1)$ to get

$$
 \|\zeta\|_{C^{1/8}}\le C(f_0)(1+\lambda)^{-3/4}\|\zeta\|_{C^{1/8}} .
$$

This second pass makes the upper frequency bound independent of the unknown mode and its initial exponent. The same field sum gives any exponent below $1/2$. With an upper bound $L_*$, $2\pi/T>L_*+d$ suffices for (1.5). For such periods the mode assumption becomes automatic. The other hypotheses of Theorem 2 still apply, and the exclusion for bounded higher regularity still uses Corollary 3. There is no general short-period ban on all Lipschitz periodic solutions in these arguments.

**Proposition 10(ii).** Integration by parts gives $g_m=im\Omega\varphi'(E)y_m$, hence $(m\Omega+\lambda)s_m=m\Omega\varphi'(E)y_m$. A positive gap from all occupied positive multiples gives a lower bound $c(1+|m|)$ for the absolute denominator, using the compact orbital frequency range for large $|m|$. Parseval then costs only $\varphi'^2$. In the general case at most one harmonic has absolute denominator below $\Omega/2$. For this one there are two possibilities.

* If $b_*=a$ or $E(a,b_*)<E_c$, the nonzero harmonic of $Y$ vanishes there. Since $\zeta\in C^{1/4}$ vanishes at the origin, $|dY/dQ|=|\zeta(r)|/r\le C a^{-3/8}$. The Lipschitz dependence of $Q$ cancels the denominator, costing $a^{-3/4}$ after squaring. Its $a$ integral is finite.
* If $E(a,b_*)\ge E_c$, then $\Delta=E_c-E(a,b)\le C(b_*-b)$ by bounded $E_b$ and monotonicity. Thus $|s_m|\le C|\varphi'|/\Delta$. The unweighted square is bounded by $C\Delta^{2k-4}$ and the weighted square by $C\Delta^{k-3}$. Since $E_b=P[a,b,b]/2\ge c$, the latter bound integrates for $k>2$. At $k=2$ the majorant is logarithmically divergent. This does not show divergence of a particular mode.

The other harmonics cost $C\varphi'^2$ in squared sum. This proves interior $L^2$ and precisely the asserted weighted conclusions. The $L^p$ construction in Theorem 2 remains valid when these weighted estimates are unavailable.

### Corollary 3 and Dini scope

Put $x=C(1+T)\varepsilon$. For $c=\min(\varepsilon_0,1/(8C))$ we have $x\le1/8$ and the integral in (1.2), multiplied by $C(1+T)$, is at least $7/8$. The cap $2\varepsilon$ gives $\log(1/a_F)\ge7/(16x)$, which implies the claimed ceiling. With $x\le\beta/8$, the case $\delta<2\varepsilon$ would instead give at most $2x/\beta\le1/4$. Otherwise splitting at $(2\varepsilon/\delta)^{1/\beta}$ gives

$$
 \int_0^1\min(2\varepsilon,\delta s^\beta)\frac{ds}{s}
   =\frac{2\varepsilon}{\beta}
       \big(1+\log(\delta/(2\varepsilon))\big).
$$

It follows that $\delta\ge2\varepsilon\exp(7\beta/(16x)-1)\ge\varepsilon\exp(c\beta/((1+T)\varepsilon))$. Here $\delta$ controls the velocity gradient in all phase-space variables, uniformly in time. A bound on the full $C^{1,\beta}$ seminorm controls this quantity.

For bounded periods, a single Dini majorant for the moduli of a family suffices by dominated convergence using $\varpi\le2\varepsilon$. More directly, $C(1+T)(\varepsilon+\int_0^1\varpi(s)\,ds/s)<1$ forces stationarity. Merely having a finite Dini integral for each member, even a bounded sequence of such integrals, does not imply this smallness. The scalar modulus $2\varepsilon\min(1,e^{1/\varepsilon}s)$ has integral $2+2\varepsilon$. This is a countertest of an inference, not an example of a VP solution.

### Proposition 11 and the post-H core construction

**Moment and potential.** Choose a smooth compactly supported extension $H$ of $h$ from the indicated interval, vanishing above $U_c+2\delta_0$. The removable value is $h(U_c)=\omega_0^2 g'(E_c-U_c)/2$. A fully normalized inverse is

$$
 \chi(E)=\frac{(-\partial_E)^3}{4\sqrt 2\,\pi^2}
               \int_E^\infty H(t)(t-E)^{-1/2}\,dt .
$$

Changing variables to $t-E$ justifies smooth differentiation and the upper cutoff. The velocity moment operator has kernel $(8\pi/3)2^{3/2}(E-U)^{3/2}$. Composition with the half integral gives the denominator above by $\Gamma(5/2)\Gamma(1/2)$ and three right derivatives. No positivity of $\chi$ is needed.

The correction to the density is uniformly $O(\delta^2)$ for $U\ge U_c$ since $\theta$ is bounded and the $\chi$ velocities are bounded there. In its energy range the background density has a fixed positive lower bound. The regular radial solution starts increasing, and the nonnegative source preserves this by $(r^2U')'\ge0$. This continuation argument needs the bound on $G$ only for $U\ge U_c$. For $r\le\delta$ the cutoff is linear at all relevant velocities. Taking the third axis along $x$ gives $\delta^2 G=r^2h(U)$ exactly. With $U_h=U_c+\omega_0^2r^2/2$,

$$
 g(E_c-U_h)+r^2h(U_h)=g(E_c-U_c),\qquad
 \Delta U_h=3\omega_0^2=4\pi\rho_0(0).
$$

Regular radial uniqueness yields the harmonic core. For clarity, subtract the two radial integral equations using $U'(r)=4\pi r^{-2}\int_0^r s^2\rho(s)\,ds$. On a fixed interval the supremum error in $U$ up to $r$ is bounded by $C_R\delta^2+C_R\int_0^r s\sup_{t\le s}|U^\delta(t)-U_0(t)|\,ds$. Grönwall and the same derivative formula bound the first derivative error by $C_R r\delta^2$ and the Hessian error by $C_R\delta^2$. The transverse crossing of $E_c$ gives a common outer radius. The potential of (1.1) is $U^\delta-U^\delta(\infty)$, retaining the unshifted auxiliary energy for the construction. This clarifies line 550 consistently with line 542.

**Exact transport, symmetry and density.** In the scaled variables $X=x/\delta$, $W=v/(\omega_0\delta)$ the generator is $\omega_0 D$ with $D=W\cdot\nabla_X-X\cdot\nabla_W$. It annihilates $|X|^2+|W|^2$ and sends $(X+iW)\cdot(X+iW)$ to $-2i$ times itself. The time factor cancels this sign exactly. The mixing of $X,W$ has determinant one, preserving the cross product of derivative vectors. Simultaneous spatial rotations act covariantly on that product and preserve its squared norm. Thus the fourth-order scalar operator commutes with transport and rotations. Every term is a velocity derivative of a compactly supported function. In particular the added physical density is $\omega_0^3\delta^5\int\Gamma\,dW=0$ at every point and time, so the field is exactly static. Its support remains in the invariant harmonic ball.

The symbol $|\xi\times\xi'|^2$ is nonzero a.e., giving injectivity on compact smooth inputs. At fixed nonzero radius of the six-dimensional ball where the bump is nonzero, varying the oscillator phase gives both quadratures. Thus the solution genuinely changes in time and has the asserted period. The [independent exact test](scratch/blind_core.txt) uses invariants $|X|^2,|W|^2,X\cdot W$ and verifies residual and integrated density zero for $m=1,2,3,5$, with nonzero real and imaginary parts. A separate Cartesian calculation checks the operator and all three infinitesimal rotations. The polynomial check uses $(1-s)^6_+$, which has enough vanishing traces but is only $C^5$ across the boundary. The proof uses a smooth compact bump. The supplied numerical $\chi$ is a fit at finitely many points. The identity above establishes the exact cancellation.

**Support and smallness.** The signed static correction lives a fixed energy distance below $E_c$. The evolving term is confined to a shrinking ball where the background is bounded below. Both are $O(\delta^2)$, so for small $\delta$ positivity is precisely $E^\delta<E_c$. Shrinking $v$ to zero and then $x$ to zero stays in this sublevel, giving path connectedness. On the angular cutoff support $|x\times v|=O(\delta)$, so the first and second derivatives of the correction are $O(\delta)$ and $O(1)$ on the common box. The scaled pattern obeys the same bounds for fixed $m$. Composition with $\varphi$ on the attained energy interval gives uniform $C^1$ convergence and bounded $C^{1,\min(1,k-1)}$ norms even at the surface.

Inside the core $\bar\rho_S(r)=\rho_0(0)-\rho_0(r)$, so $\bar\rho_S'(r)/r\to-\rho_0''(0)>0$ independently of $\delta$. Choose $m$ large enough for $2m\omega_0>L_*+d$ before shrinking $\delta$. This defeats the stationarity alternative without the center condition despite separation and bounded higher regularity. It supplies no force oscillation.

## Numerical audit after unblinding

### Light-shell experiment, FS1 and FS2

For $Y'=z$, the nonzero orbital harmonics satisfy $y_m=-\int z(r)e_m(r)\,dr$. The paired response from (6.3) is

$$
 s_m+s_{-m}=S'_0(E,L)\,
          \frac{2(m\Omega)^2}{(m\Omega)^2-\omega^2}\,y_m
 \quad(m>0),
$$

using evenness in phase of the radial primitive. Inserting it into the enclosed-mass formula supplies a minus sign in front of the integral matrix for a **positive** derivative. For unit Kepler mass, $E=-\Omega^{2/3}/2$ and $|dE/d\Omega|=\Omega^{-1/3}/3$. Thus if $S'_0=+\kappa_0 h$ times the specified angular bump, the script's matrix $K$ gives $z=-(16\pi^3/3)\kappa_0 Kz$ in the quadrature model. For $\Omega>\omega$, $K$ is similar to a positive semidefinite Gram matrix by positive radial weights. A positive reciprocal of its largest eigenvalue measures the magnitude of the negative derivative needed on this side. The missing constant cancels in ratios. The sign cannot be dropped when comparing sides.

At the narrowest ramp the raw maximum and minimum eigenvalues on the opposite side are about $9.58\times10^{-5}$ and $-0.03194$. The right-side maximum is $0.03208$. The factor about $335$ concerns the **largest positive** eigenvalue for a fixed sign. The spectral radii are comparable. On the widest ramp the analogous ratio is $35.15$. These data do not exclude a mode with a different sign. The factor near ten in the right-side ramp thresholds reproduces.

Let $D=0.12$ and $c_D(x)=\max(0,\min(1,2-2x/D))$ on $x\ge0$, with the right-side profile zero for $x<0$. Family B uses $h_{\rm code}=(x/D)^\beta c_D(x)$. With the literal printed law $x^\beta c_D(x)$ the reciprocal eigenvalue scales by $D^{-\beta}$. Using the same first-ramp unit gives the following values from [the independent comparison after unblinding](scratch/post_numbers.txt).

| Quantity | $\beta=1$ | $\beta=1/20$ | Endpoint factor |
|---|---:|---:|---:|
| Script magnitude | 2.77345 | 0.105924 | 26.18 |
| Magnitude for printed law | 23.11208 | 0.117771 | 196.25 |
| Script magnitude times $1+\int\varpi_h(s)\,ds/s$ | 8.755 | 2.440 | |
| Same expression for printed law | 29.094 | 2.452 | |

Here the integrals run from zero to one. The program's line 49 uses 1 as in line 566 of the paper. Its docstring instead says $\sup h$, which equals $2^{-\beta}$ for this family. Keeping the dimensionless law, correcting the docstring and specifying the sign recovers the intended experiment. The angular integration, radial discretization and Fourier truncation make it a model calculation. It cannot establish a threshold for the nonlinear VP problem.

### Gap search, LRG2

The weak field condition for a genuine mode requires equality of the polarized forms against **every** test potential, or stationarity of $A_\lambda-B$ in every direction. Equality at a single vector is insufficient. For example $A=\operatorname{diag}(2,0)$, $B=I$ have equal values on $(1,1)$ and no generalized eigenvalue 1. The routine actually forms a generalized eigenvalue problem and follows its largest eigenvalue. Its header should describe a search for the first crossing, without implying a full mode count.

The [blind independent computation](scratch/blind_star.txt) solves the dimensionless Lane–Emden problem with $4\pi\rho=\Psi^{k+3/2}$ and $\Psi(0)=1$. It uses chord differences, a cosine trial space and a separate sampling of the cutoff-energy boundary. It tests the orbitwise Antonov identity from $k=1.0001$ to $3.49$ with relative residual below $5\times10^{-12}$. The candidate ratios to the sampled edge are $0.9384453$, $0.9632132$, $0.9910754$ for $k=1.02,1.1,1.2$. At $k=1.25$ the refined trial quotient at $0.999995$ of the estimated edge was $0.9920162$. No crossing appeared for the other five higher tested values. This supports the pattern at the reported precision.

Two falsification attempts limit the interpretation.

1. **The last sampled node creates a pole.** Lines 47–49 take the minimum over interior nodes and stop at $(1-10^{-9})$ times that value. At fixed quadrature a nonzero positive weight and first harmonic give a rank-one term proportional to $(\Omega_{\rm node}^2-\lambda^2)^{-1}$. At $k=1.25$ on the coarse grid the maximum is $0.992474$ at relative spacing $10^{-9}$ and $1.035442$ at $10^{-11}$. The new crossing at spacing $5.37\times10^{-11}$ from $1.866434754$ is above the independently integrated radial cutoff limit $1.866434681$ to numerical precision. That radial limit already bounds the continuum infimum from above. This crossing is a grid artifact. On the fine grid changing the spacing from $10^{-9}$ to $10^{-13}$ moves the quotient from $0.992050$ to $1.058594$. These extra crossings do not supply physical modes.
2. **The internal quadrature order stays fixed as the outer grid changes.** On the nearly radial first node of the fine $k=3$ grid, the $10\times10$ simplex rule gives $\Omega=0.09410656$. On precisely the same orbit the $80\times80$ rule gives $0.0984143664$ and the direct chord computation gives $0.0984143676$. The first is about $4.38\%$ low. The corresponding $k=2.5$ values are $0.33520259$ and $0.33815496$. See [the fixed-node comparison](scratch/post_edge.txt). The $k=3$ mass errors in the two original runs are about $4.37\%$ and $0.219\%$. Similar displayed minima across two grids provide little assurance if both share the biased inner rule.

A sufficient editorial repair is to report numerical candidate ratios and that no crossing was detected in the other six scans at the specified resolutions and stopping distance. Use “largest computed trial quotient at zero” for the $0.61$ statement. If retaining quantitative edge estimates, refine the simplex rule independently, locate the boundary infimum separately, and test convergence at fixed physical distances from that edge. No theorem in this package relies on a computed $\Lambda$.

### Field check, FS3, and remaining replays

Printing extra digits without changing the formulas exposes the following relative errors. The original formatter `+.0e` masks the distinction between order $10^{-3}$ and at most $10^{-3}$.

| $k$ | Mass | Field at $0.2R$ | Field at $0.5R$ | Field at $0.8R$ |
|---:|---:|---:|---:|---:|
| 1.1 | $+1.20245\,10^{-6}$ | $-1.33817\,10^{-3}$ | $+9.50683\,10^{-6}$ | $-5.88382\,10^{-6}$ |
| 3.2 | $-1.07694\,10^{-3}$ | $-5.83476\,10^{-4}$ | $-1.38074\,10^{-3}$ | $-1.42455\,10^{-3}$ |

The sample maximum in the indicator test is indeed 1 at the displayed precision. The exact pair $m=0,q=a,q'=b$ attains 1. Sampling cannot establish the optimal constant for all orbits. The independent harmonic-ball check above exercises nonzero Fourier terms in the field formula.

All programs below ran unchanged from `scratch/snapshot/verify/`. Each exited 0 with empty stderr and byte-identical stdout to its packaged `.txt`. See [the run log](scratch/replay.log), [stdout hashes and build checks](scratch/evidence.txt) and [the nine output, error and diff sets](scratch/replay/).

| Program | Check or limitation |
|---|---|
| `gap_modes.py` | LRG2. The three candidate frequencies reproduce. |
| `neutral_mode_dini.py` | FS1 and FS2. The archived numbers reproduce under the program's convention. |
| `period_formula.py` | Maximum displayed relative errors $8.9\times10^{-9}$ for the period and $4.4\times10^{-9}$ for the Jacobian. Increasing-density control reverses the sign. |
| `polytrope_twist.py` | Prior coordinate search. Finite differences at fixed $h$ or $L$ give no theorem in those coordinates. |
| `polytrope_twist_eta.py` | Prior search at fixed $\eta$. Kepler control error about $7.9\times10^{-15}$. |
| `star_coordinates.py` | FS3. The two largest absolute field errors exceed $1.38\times10^{-3}$. |
| `static_force_pattern.py` | Exact zeros for the two polynomial samples and nonzero time derivative. Largest reported fitted core density deviation $9.0\times10^{-11}$. |
| `static_modes.py` | Largest displayed trial quotient $0.571$, all displayed primitive inequalities consistent, velocity identity error at most about $3\times10^{-6}$. |
| `twist_rough_potential.py` | Earlier-coordinate stress test. It neither assumes nor checks a classical derivative at every point of the new diagonal. |

## Last revisions and joint submission

I read [STATUS](scratch/snapshot/STATUS.md), [NOTES](scratch/snapshot/NOTES.md), [the review log](scratch/snapshot/paper/REVIEW_LOG.md) and all `verify/` sources and logs after the freeze. I compared the final source directly with [I's version 4](scratch/v4-final.diff) and [H's version 5](scratch/v5-final.diff). The diffs show changes from each reviewed base. There is no separately pinned intermediate version 6 here from which to attribute individual edits more finely.

| Final lines | Check of the revision |
|---|---|
| 19, 27, 74–98, 570–575 | The two smallness regimes, period qualification, explicit tested $k$ values and characteristic argument are in place. The abstract still compresses (1.6) into $C^2$ language. The revised HRS qualification is present. Its external source was outside this offline check. |
| 58–72, 412, 424, 451, 476 | The old $T_1$ range is gone. A fixed $d$ suffices for all positive harmonics. Only the time mean enters the curvature estimate. The added mass and Hessian arguments close (A1). |
| 179, 460, 468, 474 | The radial monotonicity statement follows from $E=W(b)$. The projected-minimum inequality works when the root exits the interval. The support extension is invariant. The inner strip argument above supplies the detail behind the reference to (3.11). |
| 483, 509–515 | The added positive-gap alternative gives weighted integrability for all the stated $k$. There is no unjustified conclusion at an embedded resonance for $k\le2$. |
| 520–550, 564 | The substitutions of $\delta$ for the shrinking radius and $\delta_0$ for the fixed energy margin are consistent, including the arguments $x/\delta,v/(\omega_0\delta)$ and the condition $\omega_0^2\delta^2\le2\delta_0$. The bounded range for $G$, monotonicity and the endpoint $\beta=\min(1,k-1)$ check. The potential gauge is ES4. |
| 558–566 | The ramp width was renamed $x_0$. The numerical problems FS1–FS3 and LRG2 survive the edits. The archived logs themselves are reproducible. |

**Joint-paper decision.** The Phase 3 analytic material is suitable for a merge with Phase 2 after the local repairs above. I would **withhold submission of the current package**. Correct the numerical prose or omit the optional experiments, complete the field convention, and reconcile the following interfaces in the combined manuscript. No new proof strategy is needed for the pinned Phase 3 theorems.

* In [Phase 2](../fable_existence/phase2/periodic/main.tex) lines 34–42 and 67 the period and box are fixed independently of smallness, and the shell lies in a fixed exterior annulus. Its spatial and velocity Lipschitz control follows from the $W^{1,\infty}$ bound, with a harmless norm-equivalence constant. This places the periodic examples under Theorem 1 of Phase 3. Phase 2 lines 44–52 describe finite-time smooth launches. The new estimate does not apply merely because such a launch approximates periodic data.
* Replace the unresolved necessity statement at Phase 2 line 350 with the upper-bound consequence. Distinguish the oscillatory sup norm $a_F$ from the rigid-motion $L^2$ distance in Phase 2. At two times the latter is at most $2|\mathbb B_{r_2}|^{1/2}a_F$ by choosing the identity motion and using constancy of the exterior total mass. This is an upper bound only. The Phase 2 existence result is needed for the assertion that the Dini term cannot simply be deleted. The Phase 3 estimates and static-force example stand independently.
* The two drafts collide on labels `VP`, `main`, `cor`, `est`, `gain` and `shell`, and share seven bibliography keys listed in [the audit output](scratch/evidence.txt). Use one equation convention and bibliography. Phase 2 uses $E_0$ for an energy cutoff, $\Lambda$ for an angular momentum interval and $Q$ for a radius. Here the corresponding symbols denote the background particle energy, mode frequencies and half the squared radius. Phase 2 also uses $a$ for an amplitude, distinct from a turning coordinate. Removing these collisions matters for the sign and amplitude comparison. Replace the draft bylines and internal file-path references before circulation.

My compatibility check is tied to the [recorded Phase 2 source hash](scratch/phase2_interface.sha256). I make no independent favorable referee finding on the Nash–Moser existence proof in Phase 2, authorial priority, or external citations. The present verdict concerns the suitability of this Phase 3 material for that joint manuscript.

## Evidence and integrity

* The original package passed the three required hash comparisons and `shasum -a 256 -c PACKAGE.sha256` at entry. The [saved entry check](scratch/start_pin.txt) and [copy check](scratch/copy_pin.txt) include the paths, UTC time, all 29 results and the inventory test. The manifest itself accounts for the thirtieth file.
* The four independent scripts are [orbits](scratch/blind_orbits.py), [estimates](scratch/blind_estimates.py), [star](scratch/blind_star.py) and [core](scratch/blind_core.py). Each final blind test passed twice with byte-identical output. The SHA-256 freeze occurred at **22:42:16 UTC**. The [unblind record](scratch/unblind_timeline.log) starts at **22:42:20 UTC**. The timeline is a local timestamped record. Its SHA-256 is `a283096ac6b7efc40df2690ff559bb3366cc7531da64896bd19074027f798d1c`. The blind hash list has SHA-256 `7ba6aa795a4df601659b075e21950eeb1da710b1ad9f98195f320752c43c153c`.
* The [environment](scratch/versions.txt) used Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3 and SymPy 1.14.0. The [replay driver](scratch/replay.sh) used the copied verification directory as the working directory. The added [precision and cutoff tests](scratch/post_numbers.py) and [simplex-order test](scratch/post_edge.py) are separate from the untouched package programs.
* [Three pdfLaTeX passes](scratch/rebuild.sh) ran from the snapshot paper directory with shell escape disabled and separate build output. The build directory was moved to [scratch/rebuild](scratch/rebuild/) after comparison. The [final log](scratch/rebuild/main.log) has zero warnings, errors, overfull boxes, underfull boxes or unresolved references. Auxiliary and outline files were stable on passes two and three. A broad search for the word “warning” in the [build transcript](scratch/rebuild.log) counts the package description of `infwarerr`. The [diagnostic check](scratch/evidence.txt) distinguishes this from an actual warning. No original TeX build log was packaged.
* The rebuilt PDF has 19 pages and 476,848 bytes. Its raw SHA-256 is `a21dfe6bfa66b2a5eb2dab0b465a523d0edd2a51d25880129a2cce9f10ff4c21`. The 72 differing bytes are confined to the two timestamps and PDF trailer ID. Excluding those three fields the PDFs compare byte for byte. The layout-preserving extracted text and all 19 RGB renders at 144 dpi are independently identical.

### End-of-audit verification

The following comparison uses the original read-only package. The snapshot was also checked again after the replays. [Entry](scratch/start_pin.txt) · [Closing source check](scratch/end_pin.txt) · [Closing snapshot check](scratch/end_copy_pin.txt) · [Blind-file recheck](scratch/end_blind.txt)

| File | Required SHA-256 | Entry | Close |
|---|---|---|---|
| `PACKAGE.sha256` | `248260e4d7b0860bd86612ccfaa3de07b7ea6df92665adc4286a70ed135aacd4` | Match | Match |
| `paper/main.tex` | `e466a83aac900f226da0661b32bc1b920be2d119824203cf167499b01423db2a` | Match | Match |
| `paper/main.pdf` | `870a961046e089b8a93ed1ad07d1b84c3d55b55d2b4f08319dd6c0723d9781c0` | Match | Match |

At **2026-12-17T22:52:31Z** the closing source check returned **29/29 OK, zero missing, zero unlisted**. Both source inventories and the before/after snapshot inventories contained 30 regular files including the manifest, with no symlinks. The final snapshot passed the same three pins and 29 checks. All 16 blind evidence entries, the freeze list and the timeline reverified. The original package was left unchanged.
