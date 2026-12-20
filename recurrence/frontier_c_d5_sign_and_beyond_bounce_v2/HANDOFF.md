# 16B v2 · Reentry for the gap-mode problem

[Decision](STATUS.md) · [Manuscript](paper/main.pdf) · [Sign derivation](paper/sign.tex) · [Material integral](paper/material.tex) · [Physical comparison](paper/bounce.tex) · [Audit](verify/AUDIT.md)

## Repair shared with 17B v2

For the two bounds \(A(r')^{-1/2}\) and \(A^{1/2}D^{1/2}(r')^{-1}\), the radial weight is \(1/2\) **plus the power of \(D\)**. With \(D=\|KR\|_X+\varepsilon A\), use weights \(3/10,7/10\) to get \((r')^{17/20}|F_R|\lesssim A^{13/20}D^{7/20}\). In Lemma 4 this gives
\[
 H_*^2 m_I A^{13/20}(H_*^{-1/2}d_I)^{7/20}
 \le c^{73/40}\varepsilon^{7/40-\delta} A^{13/20}d_I^{7/20}.
\]
The power gain is positive for \(0<\delta<1/10\). The [radial controls](diagnostics/bounce.py) check the exponent balance independently using the density of a small ball. The native sign calculation uses the original trial and arithmetic.

For Proposition 2 the continuation uses continuity in the slice supremum norm before the candidate terminal time. The cutoff paths admit uniform Bernstein approximation even with the nonseparable target. The full work argument bounds the energy before absorption and tests absolute summability before exchanging the Gaussian limit with the series. The earlier work formula is 14A Proposition 6.

## First open estimate for the sign

Equation (2.2) is the interface to a field calculation. Work with the gap potential normalized to unit \(X\) norm. Require a solution of
\[
 (P_2-iT^*T)W_{\rm u}=c_{\rm u}+iT^*b_{\rm u},
 \qquad \|r(W_{\rm u}-W_{\rm app})'\|_{L^2(0,3.2)}\le.35 .
\]
The center has derivative \(r F_*(r^2)\) for \(r^2<28.678975241883077\), zero above, and value zero at infinity. In \(F_*(v)\) use all [integer pairs](native/cheb84.dat), each divided by \(10^{15}\), times \(T_j(2v/28.678975241883077-1)\) in increasing order starting at zero. This convention includes the full constant coefficient. A different center needs a rigorous triangle inequality or a new enclosure. A representative modulo the invisible kernel with the stated error is sufficient.

1. [The native code](native/sign.c) integrates the full arc. Interior turns in Section 2 are radii. The differentiated period uses squared turns and fixed angular momentum. Keep the motion of the middle divided-difference node. At the last circle cancel the numerator before dividing by the turn gap. The signed twist check integrates to an endpoint angular momentum. Squaring the twist too early would conceal a convention error.
2. The field perturbation is a complex disk of radius \(.35\,\|T_{a,1}\|\) at each arc label. The derivative representation of \(T\) sees only \(r<3.2\) there. Use the joint disk when bounding \(x^4-y^4\). Replacing the trace by its modulus destroys the test. See [the report](results/sign.log) for the actual sign change of the enclosure upon loosening the tolerance.
3. To return to \(N=2\lambda^2\), use the odd eigenmode projection of v1 and its field. Both the bare term and the field source are quadratic. The trace multiplier is \(\chi=4\|H\|_X^2/\|g\|_w^2\). Multiply \(G_{\rm u},D_{5,\rm u},D_{9,\rm u}\) by \(\chi^2,\chi^4,\chi^6\) respectively. The final native line on the ninth coefficient encloses a positive majorant. It gives no positive lower bound on \(|D_9|\).
4. The real dual residual studied in v5 and v7 can give information about the total radiation. To use a future bound here, check its source, normalization, outgoing convention, norm, and range in \(k\). A residual of the primal equation would still need a verified estimate for inversion off the kernel. No identification with a future package is assumed.

## Continuation past a fold

Use a terminal point on the whole \((\psi,y)\) plane and solve the two characteristic equations backwards. The full tangent determinant is one even when its first diagonal entry vanishes. The incoming detuning \(Y=y-\nu u\) is constant along this flow.

- In (3.3) integrate a linear Fourier test in the intermediate detuning from \(Y\) to \(y\). The upper endpoint cancels the linear Gaussian moment, including the half-line jump \(-i\pi q_m\). The surviving integral costs \(m|\nu|E_u/2\). At a restart the free transform of the old phase law must be kept. Equation (3.4) bounds its contribution by Plancherel after time integration.
- In (3.5) self-adjointness eliminates every row other than the principal one from the work derivative. The phase of the principal pairing is fixed by \((1+2iQ_2)\overline{r_*}=r_*\). A partition of size \(c/(1+s)\) gives a uniform cubic bound. Each fixed row has a bound independent of the larger cutoff but with a constant depending on the row. The missing step for (W) is summable control of the high rows and their derivatives on the longer interval. Compactness of just the scalar costs is insufficient.
- [Section 4](paper/bounce.tex) no longer uses the scalar implicit graph. In (4.2) subtract \(\beta_r\) times every other strip displacement and the regular displacement. Omitting these terms leaves a leading defect. Products of distinct strips are small by rational separation. A second canonical change removes the discrete moments of the error before the local field estimate. Hypothesis (G) is used for the separated generators and for reconstructing the kernel components of the windowed Fourier estimates.
- The comparison closes one slow subinterval at a time. The mean estimate uses the height primitive with fixed \(J^2\), a Lipschitz approximation of the orbit mean, and the integrated zero angular mean of the nonlinear layer. Lemma 4 uses different spatial weights for differentiating the free projections and the frequency denominators. The constants allow iteration through fixed \(S\) only.
- In [Section 5](paper/bounce.tex) the imposed constant trace permits pendulum action-angle coordinates away from the separatrix. The full-arc overshoot follows from a finite first inverse frequency moment. All inverse moments used for arbitrarily late changes of sign require restriction away from zero trace. For a physical reversal compare the imposed drop in square root of work with both feedback errors \(\Delta\). This sufficient condition is open.
- The finite calculation in [Section 6](paper/main.tex) keeps all sampled principal labels and drops the other temporal rows. The numerical time \(\tau=\alpha s\) uses \(\alpha=\sqrt{2\max|\nu r|}\). Inspect late-time variation across grids before interpreting the fall and regrowth. A constant trace, a feedback truncation, a full matched solution and the autonomous star have distinct claims here.

A physical fractional loss at \(c\varepsilon^{-2}\) would require a growing slow interval, a comparison with controlled dependence on its length and a support bound through that time. Neither the sign of the short germ nor reversal on one fixed interval would decide the issue.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

Run `sh verify/reproduce.sh --with-inputs --higher` from this directory. The [input list](verify/INPUTS.sha256) is read-only. The [receipt](milestone.json) is unfiled. Rung 7 and independent review remain open.
