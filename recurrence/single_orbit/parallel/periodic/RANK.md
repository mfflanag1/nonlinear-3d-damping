# Choosing the number of readings and a fixed sampling cadence

This supplements SENSORS.md using the transformed mode space in FREQUENCIES.md. The setup is the same uniform smooth defining-function neighborhood on a controlled interval; no temporal periodicity is assumed.

## The number of spatial measurements

For \(\nu\in\mathcal S\) let \(E_\nu\) be the complex linear space of density profiles in (1) of FREQUENCIES.md with normalization removed. Put
\[
 r_* =\sup_{\nu\in\mathcal S}\dim_\mathbb C E_\nu
\]
and use zero for an empty spectrum. Then \(r_*<\infty\). Any \(r_*\) smooth real radial readings whose joint restriction is injective on every \(E_\nu\) suffice in (1) of SENSORS.md, with constants and neighborhood depending on the readings. Such tuples exist supported outside a sufficiently small central ball, and form an open dense set of tuples in the smooth radial test space on a fixed annulus containing the visible radii. This is minimal for linear detection on the stated mode spaces. It need not be minimal for exact nonlinear trajectories.

Indeed the union of all unit density profiles is compact by the single-mode proof in FREQUENCIES.md. Thus no orthonormal family of arbitrarily large cardinality can fit inside it. The mass of each unit profile outside a sufficiently small fixed radius is bounded below uniformly by compactness, and every profile is supported in the spatial star. Fix an annulus with inner radius sufficiently small and outer radius strictly outside the star. Work in the Fréchet space of smooth real radial functions supported in the closed annulus. For each frequency, injectivity is open and dense by finite-dimensional linear algebra. The real test functionals have complex span equal to the full dual since they separate points. Choose a full-rank tuple and perturb any tuple along that direction; a nonzero polynomial minor has only finitely many zeros along the line. Countability and Baire yield simultaneous injectivity, and compactness of the normalized profile union gives openness for this simultaneous property.

To prove sufficiency, argue by contradiction as in SENSORS.md with the chosen fixed tuple. After normalization one has \(L/N\to0\), \(\|Q\|_2\le C\), \(\|\eta\|_2=1\) for
\[
 Q=\chi(H_1-(H_1)_\chi)/N,
 \quad \eta=\chi(\rho-\rho_\chi)/N,
 \quad B=\chi D/N .
\]
The force and density errors now satisfy
\[
 (\partial_t+v\cdot\nabla_x+F_\chi\cdot\nabla_v)Q=p_1 v\cdot B+o_{L^2}(1),
 \qquad \eta=\int m_*Q\,dv+o_{L^2}(1).
\]
The extra terms compared with the periodic case are bounded by \(C L/N\) via the time cutoff calculation in SENSORS.md. The mean of the leading source is zero for the \(\chi^2\)-weighted measure, and convergence of the gradient of the auxiliary law is uniform. The centered test errors for all fixed smooth functions of the stellar orbital labels vanish in time \(L^2\), by the same primitive conservation argument as in FREQUENCIES.md with the weighted time mean.

Fourier transform in time. Sample a frequency proportionally to \(\|\widehat\eta(\nu)\|_x^2\), restricting to the nonnegative half-axis by conjugacy. As in FREQUENCIES.md one can choose a sequence of frequencies where, after division by the spatial density norm, the transformed phase norms stay bounded and all errors, the chosen readings and a growing finite list of invariant test errors tend to zero. Use the single-frequency velocity averaging estimate there. After extraction the limit solves the transformed mode problem with unit density norm and zero orbital average. The zero frequency is impossible by the strict radial estimate. At positive frequency all the readings vanish, contradicting injectivity. This also proves the no-reading case when the transformed mode set is empty.

## Time derivatives

The Hardy estimate before summation gives more than a variance bound. In the notation of SENSORS.md,
\[
 \|\chi\partial_t H_1\|_{t,x,v}
 +\|\chi\partial_t\rho\|_{t,x}
 \le C(N+L). \tag{1}
\]
In the proof of (2) there multiply each nonzero orbital harmonic by \(|l|\). The factor cancels the Hardy denominator exactly. Full Parseval on the differentiated sources gives \(\|\chi\mathcal D_\chi H_1\|_2\le C(N+L)\) since static angular frequencies are bounded. Equation (H4) controls \(\chi\partial_t H_1\). Finally the derivative converting \(H_1\) to \(g\) in the positive region has uniformly bounded squared velocity integral by the same cutoff shell estimate as before; at zero both time derivatives vanish. This proves (1).

In particular a periodic trajectory in this neighborhood with nonstationary density has a positive lower bound on its period by temporal Poincaré after taking long dilates in (1). More generally exterior readings can be sampled on a single sufficiently fine, fixed time grid. Suppose the uniform test holds over the whole forward half-line. Write \(z\) for the chosen vector of readings. For a cutoff \(\chi\) supported inside the half-line and any constant vector \(z_0\), apply the elementary interval bound on each mesh cell \([j\tau,(j+1)\tau]\)
\[
 \|Y\|_2\le \left(\tau\sum_j|Y(j\tau)|^2\right)^{1/2}+\tau\|Y'\|_2
\]
in the summed time norm, with \(Y=\chi(z-z_0)\). Choose \(z_0\) uniformly bounded, e.g. a grid mean or a limiting reading. Equation (1) and bounded readings give \(\|Y'\|_2\le C(N+L)\). By time-mean minimality and (1) of SENSORS.md, absorption for fixed sufficiently small \(\tau\) yields
\[
 B_{\rm phase}+N\le C\left[L+\left(\tau\sum_j\chi(j\tau)^2|z(j\tau)-z_0|^2\right)^{1/2}\right],
 \quad B_{\rm phase}=\|\chi(H_1-(H_1)_\chi)\|_2.
\]
The conditional recurrence estimate of RETURN.md therefore holds for the sampled readings as well, using a bump in any sufficiently long interval and the ordinary grid mean. In particular convergence of these sampled numbers forces stationary \(g\) under the uniform hypothesis and the strict sorting input of RETURN.md.
