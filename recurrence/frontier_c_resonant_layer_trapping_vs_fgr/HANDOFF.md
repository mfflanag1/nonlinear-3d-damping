# Reentry for 13A

Start with [STATUS.md](STATUS.md) and Theorem 1 of [the manuscript](paper/main.pdf). The unresolved question is the signed work of the autonomous field on the damping scale. The input hashes in [verify/INPUTS.sha256](verify/INPUTS.sha256) identify the read-only drafts used here. In particular the outgoing sign retains the compatibility requirement of 11B. No sign certification was attempted. Rung 7 is open.

## Two estimates on a single preparation

1. In [main.tex](paper/main.tex), use \(\lambda=2\omega\), \(N=2\lambda^2\) and \(\Gamma=\lambda G(h)/N\). Pairings are linear in the first argument. The trace norm \(G(h)\) alone has different units from the coefficient in the amplitude equation. The coordinate is the small solution of the projected quadratic equation of 11B. The measured launch has \(z(0)=\varepsilon+O(\varepsilon^3)\).
2. [frame.tex](paper/frame.tex) uses the exact canonical pullback \(T_t\) of the prescribed linear mode. Take \(Z=T_t^{-1} f-f_0\) on a fixed enlarged box. The radial current gives the cubic field remainder across the moving cutoff. With \(L b=b+U_{wb}\), the relative energy subtracts \(\langle Z,Lb\rangle\). Its field term is essential to cancel the free force. The dual inequality for the Casimir avoids dividing a displaced density by the edge weight. The joint law of \(f,J\) kills the orbit averages of the weak limit, where stellar coercivity applies.
3. In [wave.tex](paper/wave.tex) freeze the field at \(W+U_C\) in the free equation. Write \(y'=\Omega-\lambda\). The pole numerator uses \(P_1(B+W)\), including the quadratic bracket. The principal value slice is Hölder of exponent greater than one half in field norm. Summing dyadic potentials after a fixed-position velocity slice bound gives a continuous gradient. The mixed phase gradient estimate needs the same slices after a pullback, valid for \(\varepsilon L\le1\).
4. The finite pole \((1-e^{-iy't})/y'\) produces the \(2\lambda G(h)\) energy coefficient. In [horizon.tex](paper/horizon.tex) the work error relative to \(\varepsilon^4(1+T)\) contains \(\varepsilon^2(1+T)^{5/2}\). This sets the leading-loss horizon. Cubic endpoint terms cancel by a periodic primitive. Replacing the pole by \((y'-i/H_0)^{-1}\), \(H_0=\varepsilon^{-2/3}\), bounds the moving density by \(C\varepsilon^{4/3}e^{C\varepsilon t}\). Choose the logarithmic time constant small **after** fixing that exponent constant. Radial integration and the bound on the integral of speed divided by the square root of radius control every characteristic. A cut-off moment test pays for translating either fitted force.
5. [returns.tex](paper/returns.tex) uses a sequence argument to pass from the strict little-oh interval to two-sided inequalities for large times up to a small fixed multiple of its endpoint power. Any shorter positive period has a multiple there. At each positive \(J\), the fine-grained law has one critical point inside the positive region. This obstructs two nondegenerate fixed points of a periodic distribution in that section. It allows weak mixing and recurrent forces.

## The inner problem and its limits

In [pendulum.tex](paper/pendulum.tex) keep the order of limits explicit.

* At fixed slow time and bounded scaled action \(\xi=(\mathcal I-\mathcal I_*)/\varepsilon\), a **specified** field with small integrated remainder gives \(u=\xi-\xi_0\). The detuning is \(y=\nu\xi\) in the limit. The compensation below threshold \(r\) is \(-D(s,r)\) in the scaled units of Proposition 10. First pass to the strip limit with a finite lower cutoff, then send that cutoff to minus infinity. Integrating \(D\) over thresholds gives half the squared displacement. Dropping the mean breaks this identity.
* Theorem 11 concerns large \(s\) in the resolved equation. Weak mixing at fixed nonzero twist leaves the time average of the incoming slope. The bounded-variation estimate over the whole arc uses dominated convergence after division by \(s\), without assuming integrability of the inverse square root of the twist.
* Lemma 12 integrates the **difference** from linear transport. The linear jump already occurs in the outgoing boundary equation. The first contributing paths have increments \((-,+,+)\) and \((-,+,+,+)\). At the fundamental the initial field gives a negative work correction. Solving the local matched fundamental changes the fourth-power integrand from \(|r_*|^4\) to \(\operatorname{Re}(|r_*|^2r_*^2)\). Its sign needs phase information.
* Proposition 14 uses injectivity of \(T_n^*\) on this arc to see a nonzero \(2\lambda\) Poisson field in the proposed matching rule. A self-consistent evolution can also have responses at other orbital harmonics on other arcs. This calculation precludes closing that rule with just one carrier. It gives no lower bound on an omitted term of the exact dynamics before a matching theorem.

## Two possible next steps

For a persistence proof, test the actual moving Hamiltonian in [confinement.tex](paper/confinement.tex). Theorem 16 permits a bounded modulated first mode, finitely many fixed frequencies at order \(\varepsilon^2\), total variation \(o(\varepsilon^{-2/(m+2)})\) of their coefficients in \(C^1\), and remainder \(o(\varepsilon)\) in time-integrated \(C^1\). Here \(m\) is a finite detuning order from Lemma 15. Corollary 17 gives a version with infinitely many overtones and explicit margins. The key estimate integrates the volume of exceptional particle excursions. The hypotheses about the spectrum and time variation of the actual field have yet to be derived. Under them, the normalized reciprocal error at \(c\varepsilon^{-2}\) has a positive limit, excluding the proposed law even on that interval.

For a damping proof, characterize the part of the field outside this class. Control its correlations with the evolving density and all resonant harmonics, including those generated by nonlinear transport. With \(\mathcal E=I'+2\Gamma I^2\), the required uniform bound is

\[
 \sup_{0\le t\le T}
 \frac{\big|\int_0^t\mathcal E(s)I(s)^{-2}\,ds\big|}
      {I(0)^{-1}+2\Gamma t}=o(1),
 \qquad I(0)T\longrightarrow\infty .
\]

Maintain the small projection, positive \(I\) and a support estimate along that limit. The current autonomous estimates give the displayed small ratio only while \(I(0)T_*\to0\). Extrapolating the imposed pendulum to the star or repeating the early loss estimate with a fresh launch would discard the accumulated phase distribution.

See [verify/AUDIT.md](verify/AUDIT.md) for the checks. The [local receipt](milestone.json) has pending review and provisional base zero. It is unfiled. No submission or independent proof review has occurred.
