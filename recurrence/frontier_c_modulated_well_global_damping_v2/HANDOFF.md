# 15A v2 · Reentry for spherical damping at index two

[Decision](STATUS.md) · [Manuscript](paper/main.pdf) · [Main TeX](paper/main.tex) · [Packet proof](paper/packet.tex) · [Verification](verify/AUDIT.md)

**Work from the residual force in (7.1).** The open problem is a time-integrable decay estimate on every prefix through the first possible contact for a fixed neighborhood. Rung 7 remains open.

## Reading the revised proof

- **Weighted prefix, p. 8.** In (4.1), the factor \(\omega\) already belongs to \(X_\omega\). Use \(\int_0^S\omega\|B\|_{\mathcal H}\le\sqrt S\,X_\omega\) and \(X_\omega\le X\). This costs \(\delta^{5/2-a}\sqrt n\) after multiplication by \(\delta\), which is \(o(\delta^2)\).
- **Local derivative, p. 11.** For (5.2), use (4.11) in time \(L^1\) and (3.12) in time \(L^2\). Sum the squared unit estimates (3.10) for \(U_q'\) before taking the square root. Both \(p\dot B_0\) and \(\chi\dot B_0 C\) have the required bounds. A second check follows by interpolating time norms of \(\dot B_0\) itself, as detailed in the [audit](verify/AUDIT.md).
- **Notation and scaling, pp. 6, 14 and 18.** Section 3 distinguishes the two budgets from the well in Section 2. Section 6 defines its own packet variables. The unnumbered homology section applies to both launches. The frozen-well identity keeps its number (7.1).

## Main argument

1. The earlier instantaneous mean was taken in \(U_*\). In [Lemma 2 and Proposition 3](paper/main.pdf#page=3) the mean is taken in the unknown \(P\). The change of a normalized radial orbit mean can be tested against one spatial derivative. The derivative of the period can grow near a circle, but it is multiplied by the vanishing radial speed. With indicator tests this bounds force differences all the way to the center. Apply the static gap only in field energy norm.
2. Differentiate the map at fixed comparison well, then compare its fixed points. The two equilibrium derivatives vanish under the orbit mean. With \(\eta=\|f-\varphi(E_P)\|_\infty\), (2.6) bounds the variation in potential and both force norms by \(C\int\eta\|U_f-P\|_{\mathcal F}\). No time derivative of a singular action chart is required. [Corollary 4](paper/main.pdf#page=5) gives the conditional action pushforward and the weak stationary limit of the projected laws.
3. For (1.1), \(\Pi H=0\) already removes the first-order static mode. Use \(B_0=(1-\mathcal M_0)^{-1}U_{\Pi q}\) as a coordinate of the moving well. Its cubic error in field energy is a conclusion of the bootstrap. The field estimate itself uses the unperturbed causal inverse. There is no assumed inverse uniform on a time-dependent family. The [homology argument](paper/main.pdf#page=18) treats a first-order static change with an unwrapped clock error of order \(\delta t\).
4. In (4.2) use the weight \(e^{-\lambda t}\) with \(\lambda=M\delta\). The free delayed estimate on \(B'\partial_w g\) costs \(C\delta/\lambda\). Estimate \(A'\partial_w q\) after transfer. Separate the \(B'\) piece by residence and the weighted current. For \(B_0'\), discard fine spatial scales using Lemma 6. At coarse scales differentiate \(B_0 q+B_0^2(p+\chi C)/2\) along the true flow, as in (4.9). Omitting the second term restores the static derivative. Recovering the time weight costs \(\delta^{-Mc}\), which is why \(c\) must be chosen after \(M\).
5. For (5.3) restart the phase correction on intervals of length \(\delta^{-1+3/2000}\) and keep the old profile derivative with its **local field norm** \(T X_I\). The largest exponent loss in (5.6) is \(17/20000<1/1000\). A second residence argument gives height control and hence both force bounds. The cutoff law is differentiated once weakly through vacuum, with no interface measure. No repeated smooth expansion at the stellar surface is used.

## The separate power result

[Theorem 10](paper/main.pdf#page=14) has an elementary initial-data test. Take \(M=\delta^{-1/4}\), \(d=M^{-5}\) and a smooth compact interior amplitude on a regular \((\Omega,\ell)\) patch, \(\ell=|x\times v|^2\). The free phase is \(\theta+M\ell-t\Omega\). Integration at fixed \(r,w\) makes the free force rapidly small. The nonlinear issue is the time integral containing \(\partial_w Q\).

Use the time rectangles in [Lemma 11](paper/main.pdf#page=15). On separated rectangles transform both fields in time and integrate in \(\ell\) at fixed frequency. The neighboring harmonics \(n=m\pm1\) absorb the derivative of the moving turn in the orbital coefficients. At \(\alpha=7/8\), the bound in (6.5) is \(O(M^{-1/2})\), even though \(dT=M^{1/3}\). Keep the full derivative on the last short triangles. A probe of size \(\rho=\delta^{20}\) is resolved by the weighted current estimate. Its normalized remainder \(M^{-1/6}\) equals \(T^{-1/32}\).

The constants are uniform over the stated tolerances. The choice of \(M\) changes the leading direction. A large observable of the same size as the phase perturbation has not been tracked on this power interval.

## Sharp remaining term

Freeze \(P=P(t)\) only at the observation time, write \(h_s=f(s)-\varphi(E_P)\) and \(J_s=U_f(s)-P\). In the last term of (7.1), transfer to a potential test \(Z\). On regular labels the lag contribution is
\[
 \int_0^t\!\int(t-s)\frac{\partial_E\Omega_P}{\Omega_P}
    w J_s'h_s\,S_P(s-t)D_PZ\,dz\,ds .
\]
The decomposition \(J_s=U_f(s)-P(s)+P(s)-P(t)\) leaves a dynamic part even if the static variation is summable. In [Proposition 12](paper/main.pdf#page=19) an admissible mean-zero free direction and two independent pulses near \(L,2L\) produce a nonzero limit after division by \(dL\). Only the frequency pairs \((2,1)\) and \((-2,-1)\) survive. This rules out a uniform sublinear bound for this raw operator. It gives no lower bound for the dressed solution.

**Next analytic test.** Combine the signed action correction of 14B with (7.1) before taking norms. A useful cancellation must involve the actual incoming field, the other time orders, or the evolution of the distribution. It must survive the localized pulse calculation when the field tests are independent. Control the variation of the frozen responses as well as the source. A proof of (2.7) with \(\beta>1\) would already close the box and limit argument. A rate above two to the limit by that argument alone would require \(\beta>3\) or a sharper bound on the tail of the well.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

## Local provenance

The [input manifest](verify/INPUTS.sha256) keeps all 30 original predecessor pins, including the spherical cutoff manuscript used for the proofs, 14B and the angle-time contract. Two additional pins identify the 15A v1 package manifest and audit report. Run `sh verify/reproduce.sh --with-inputs` from this directory. The [local receipt](milestone.json) is unfiled. The earlier review concerns v1 only. Independent proof review of v2 and validation of the inherited premises remain pending.
