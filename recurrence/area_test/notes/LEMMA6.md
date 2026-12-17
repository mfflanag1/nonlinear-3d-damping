# The two-circle estimate used by the fixed-angle test

The [audit, §4.3, M1](../../independent_audit_reversals_chains_20261216/REVIEW.md#L426) correctly identifies an exponent error at [chains, lines 1027–1029](../../chains/paper/main.tex#L1027). The original three-dimensional argument would require

\[
 (3-\gamma)p'<3,\quad \gamma=1-2/p,
\]
which holds exactly when \(p>5\). In the [fixed-angle paper](../../fixed_angle/paper/main.tex) the existence and continuation argument for smooth bounded launches can simply take \(p=6\). On finite measure support the height bounds that norm, and the displayed inequality is then strict. The claim of the whole range in the cited lemma needs the following repair. The earlier packets are unchanged.

At \(|x|=r\), put \(\rho=|y|\), \(s=|x-y|\). On each sphere of radius \(\rho\), \(dS=2\pi\rho s\,ds/r\) after azimuthal integration. For \(0<|\rho-r|<r/2\),

\[
 \int_{|y|=\rho,\ s<r/2}s^{-3+\gamma}\,dS
 =\frac{2\pi\rho}{r}
 \frac{|\rho-r|^{\gamma-1}-(r/2)^{\gamma-1}}{1-\gamma}.
\]

The singularity on the shell \(\rho=r\) is integrated in the radial variable. For \(r/2<\rho<3r/2\), use \(\rho\asymp r\). The local potential bound is at most

\[
 C r^{2-\gamma-2/p}\|b\|_{L^p(\rho^2d\rho)}
 \left(\int_0^{r/2}s^{(\gamma-1)p'}\,ds\right)^{1/p'}
 \le C_p r^{2-3/p}\|b\|_{L^p(\rho^2d\rho)}.
\]

Here \((1-\gamma)p'=2/(p-1)<1\) exactly when \(p>3\). No endpoint claim is made. All other steps in the source are unchanged. The adjacent patch is for an eventual source revision, checked against a disposable copy.
