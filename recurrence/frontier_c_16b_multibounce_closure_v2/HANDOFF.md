# 17B v2 · Proof guide and reentry

[Decision](STATUS.md) · [Paper](paper/main.pdf) · [Waves](paper/waves.tex) · [Spectrum](paper/spectrum.tex) · [Feedback](paper/feedback.tex) · [Author checks](verify/AUDIT.md)

## Radial force correction

For the comparison use [16B v2](../frontier_c_d5_sign_and_beyond_bounce_v2/paper/main.pdf#page=16), especially its Lemma 4. See [the original 17B review](../independent_audit_frontier_c_17b_multibounce_gemini_20261219/REVIEW_FRONTIER_C_17B_MULTIBOUNCE.md) for the issue with the old interpolation. Neither that report nor its verdict applies to this revised manuscript.

1. At [equation (3.9)](paper/main.pdf#page=18), combine \(A(r')^{-1/2}\) and \(A^{1/2}D_F^{1/2}(r')^{-1}\) with weights \(3/10\) and \(7/10\). The product has radius exponent \(-17/20\) and field exponent \(7/20\). The shift costs \(O(\varepsilon^{131/60-2\delta/3})\). The internal \(\varepsilon A\) term costs \(O(\varepsilon^{7/20}A)\).
2. In [the window estimate](paper/main.pdf#page=20), normalized time integration turns \(D_F^{7/20}\) into \((H^{-1/2}d_I)^{7/20}\) up to that internal term. The factor \(H^2\) therefore leaves \(H^{73/40}\). Since \(m\le A\), Young's inequality bounds the mixed term by \(H^{73/40}A(m+d_I)\). The power of \(\varepsilon\) in the coefficient exceeds \(3/40\) on the stated open range.
3. Check the [signed shell](paper/main.pdf#page=25) and [exact controls](diagnostics/exact.log) before changing either exponent. They test the spatial interpolation independently of whether the dynamics can realize a particular shell. The old \(D_F^{2/5}\) would require a radius weight at least \(9/10\) in this argument.

## Dependency order

Start on [page 2](paper/main.pdf#page=2) with the upper boundary sign and the physical coordinate. Keep the solution of the outgoing equation in the complement of the invisible kernel. Its trace \(r_*\) is independent of that choice. Keep separate the three issues of solvability, positivity of \(G\) and condition (E). The continuation argument needs solvability. Strict early loss and the obstruction to the imposed comparison use positivity. The bridge to the autonomous observable uses (E).

The prior analytic inputs are pinned in [INPUTS.sha256](verify/INPUTS.sha256). These include the canonical coordinate of 13A, the 14A slice geometry, response, short germ and radial cancellation, the 15B field and physical estimates and the finite temporal construction of 16B v2 Proposition 2. There is no evaluation of the outgoing star or of a fifth-order sign here.

## Checking the continuation

1. [Lemma 2](paper/main.pdf#page=3) uses **two** operator bounds. With reduced numerator \(P\), squared inner turn \(a\), weight \(L=P^{5/4}(1+a^{-1/4})\) and \(D(p)=\sum_{P\mid p}P^{-1/4}\), the first maps unweighted to weighted row norms with gain \(p^{-3/8}\). The second maps weighted rows to the slice supremum with gain \(p^{-2}\sqrt{D(p)}\). The second needs total variation of the representing field. Check the discarded inner interval and subtraction at the pole before summing harmonics.
2. [Incoming traces](paper/main.pdf#page=4) use \(\xi=\psi/P,\ v_0=y/P,\ h=P u\). Transform \(v_0\) with the negative sign. For a positive temporal index the two traces from right and left are \(M_p\) and \(M_p-2\pi i q_p\). At a temporal cutoff \(D_0\) set \(q_p=0\) above it. Retain those incoming \(M_p\), and the full transport generating them.
3. [The energy estimate](paper/main.pdf#page=5) inserts a multiplier jumping at zero. The work controls the unweighted energy. Equations (2.10)–(2.14) give bounds \(C_S\vartheta^2\) for the weighted energy and \(C_S\vartheta^3\) for the integrated squared weighted trace. Use \(\vartheta=K\log(2R)\) with auxiliary level \(R\) independent of \(D_0\). The high energy estimate (2.16) on a sufficiently short mesh only costs \((2R)^{1/3}\). One can reselect \(R\) after each step.
4. [Exponential weights](paper/main.pdf#page=7) are capped in the full angular and detuning frequency. Lower the radius by a fixed factor at each restart using the uniform polynomial bound. Remove the cap after obtaining a common positive radius for fixed \(S\). The difference inequality (2.21) controls transports as well as traces.
5. [Slow derivatives](paper/main.pdf#page=9) use the dilation \(b=e^\tau,\ f_n^\tau(s,\eta)=b^2 f_n(bs,b\eta)\). Centered second differences in log time avoid differentiating a moving discontinuity. The germ handles zero. Repeat at a fixed label with prescribed coefficients to obtain the uniform incoming supremum and the full spatial gradient. [Corollary 3](paper/main.pdf#page=11) then gives the temporal approximation, including the work in \(C^2\).

## Checking the physical comparison

1. [Page 11](paper/main.pdf#page=11) gives the remaining test at \(\Sigma=\min\Omega\). A nonzero numerator there produces a quotient of size \(1/(E_0-E+J^2)\). The occupied weight permits that singularity for \(k>1\). Its unweighted square diverges. The higher radial thresholds already have cancellation from an interior lower harmonic. At the first one there is no such harmonic.
2. Proposition 4 compares the threshold operators in trace norm on common squared turns. For \(t=k-1\) the cost is \(O(t\log(2/t))\). The diameter trace changes by \(O(\sqrt t)\). Excluding eigenvalue one for the limiting response would suffice locally. A small trace bound alone does not imply (E). A separate sufficient test is the strict bound below one on the complement of the top eigenvector.
3. [Theorem 5](paper/main.pdf#page=14) uses point tests cut at \(\eta=\sqrt\varepsilon\), with defect \(O(\eta^2)\) in phase \(L^2\). The comparison displacement is \(b_c=b+(1-\beta)U_a\). Integrate the signed detuning derivative in (3.6) before taking norms. Taking absolute values costs a logarithm in the field error.
4. [Pages 17–20](paper/main.pdf#page=17) push only the signed residual measure by the clock shift \(\Omega\circ\Phi=\Omega-\chi\Omega_E U_a\). No symplectic assertion about this map is needed. The central cutoff has radius \(\varepsilon^{1/4}\). Subtract the point component in the free resolvent and use the corrected moments to recover it. Return to the original residual for coercivity and the endpoint energy.

## How to use the turnover test

The pairing is linear in its first variable. In (4.1) the integrated product is \(M_2r_*\). For positive radiation, [Theorem 7](paper/main.pdf#page=22) finds a generated overtone acting on a positive portion \(D\) of the driven arc. Plancherel forces
\[
 \liminf_{s\to\infty}\Delta(s)^2/s
      \ge 2\lambda\int_D|r_*|^2\,d\sigma_\lambda>0.
\]
This is a statement about the 16B error allowance. It neither rules out a finite intermediate pair there nor determines the sign of the coupled work.

For [Theorem 8](paper/main.pdf#page=24), fix a finite endpoint \(S\) and compute the full incoming moments of a trial wave, including omitted rows. Form \(g_p=\tilde q_p-{\bf1}_{p=2}r_*+\pi^{-1}Q_p\tilde M_p\) and \(\mathcal D(S)\) from (4.4). With \(\mathcal D(S)<1\) use
\[
 \tilde D_{ab}=\pi^{-1}\Im\int_a^b(\tilde M_2,\bar r_*)\,ds-G(b-a),
 \qquad R_{ab}=\pi^{-1}\sqrt{2G(b-a)\mathcal D(S)} .
\]
A positive margin \(\tilde D_{ab}-R_{ab}\) gives a work drop. Under (E) the modal square increases by at least \(\lambda(\tilde D_{ab}-R_{ab})\varepsilon^3/N\) for sufficiently small launch size. A negative upper endpoint gives loss. A straddling interval is inconclusive. The radius only covers the matching error of the stated trial. Any discretization of the label, time, field response or detuning variables introduces separate errors. The artificial flux diagnostic is unrelated to the value of this test on the star.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

Rung 7 remains open. The [receipt](milestone.json) is unfiled. Independent mathematical review remains pending.
