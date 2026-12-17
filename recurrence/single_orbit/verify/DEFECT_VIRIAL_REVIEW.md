# Conditional defect virial review

The argument closes under the stated prefix and size hypotheses, with a change of kernel. This review assumes the minimizing value is locally Lipschitz with the stated a.e. Hamilton–Jacobi equation and $\|s\|_\infty=o(1)$ on collars (the short-step minimizer estimate of §3). It does not establish those hypotheses or the prefix excess. All means below are angular. Use $P^\circ=P-\bar P$, compact smooth $w\ge0$, and integrate over angle, action and $\ell$. Volume substitutions require the chart image to cover the inner collar, as follows by trapping between the two transported boundary circles. The original and current action marginals agree on interior tests.

Replace $A$ by $A^*$ using the true tilted action in the path term only, with the same initial primitive and comparison constant. Then $|A^*-A|=O(\epsilon^{4/3})$. The path derivative in current variables is
$$
 w(i-q)[q(u(i)+W_i)-H(i)+H(i-q)-W(i)].
$$
Subtracting the derivative of the mean contributes $w(i)[a s^2/2+W+W_i s]$ after angular integration, up to remainders. Thus the proposed $A$ derivative holds for $A^*$. Taylor errors integrated in physical time on $[0,R/\epsilon]$ are $o_R(\epsilon)$ by §2, uniform smallness and the assumed integrated sizes. This avoids differentiating a minimum on a possibly singular projection.

Let $M$ average shifts $(b,h)$ against a smooth even nonnegative product mollifier $\rho_d(b)\eta_{d^2}(h)$, with $\rho$ decreasing on the positive half. Set $A_d=\int w M P^\circ q_i$. Differentiate distributionally, transferring derivatives off $q$. With $D=\partial_i$, the leading terms are
$$
 \int w q[D M(us)-u D Ms]
 +\int w' q[M(us)-u Ms]
 +\int q D(w M W^\circ)+\int w Ms W_i .
$$
Indeed the streaming contribution before combination is $-\int q u D(w Ms)$. The nonlinear transport term costs $C_d\epsilon^2\|s\|_2$ after moving the bracket onto $D(w MP^\circ)$ by incompressibility. The Hamilton–Jacobi remainder costs $C_d\|q\|_\infty(\|s\|_2^2+\epsilon\|s\|_1)$ by integrating the action derivative onto the mollifier. No smoothing in $\ell$ or slice-wise smallness is needed. Restoring the missing field mean costs $O_d(\epsilon^3)$ since $\int f(i,\ell)q=O(\|f_i\|_\infty\epsilon^2)$ by Taylor expansion of a primitive and equal marginals (here the primitive is $wM\bar W$). Transpose $M$ in the last term. Both field terms now match up to $O(\sqrt d\,\epsilon(\epsilon+\|s\|_2))$ by §2.

The first bracket equals $a Ns+O_{L^2}(d\|s\|_2)$, where $N$ replaces $\rho_d$ by **$-b\rho_d'(b)$**, a probability density. This follows by integrating the kernel derivative against $u(i+b)-u(i)$. The $w'$ bracket costs $O(d\epsilon\|s\|_2)$ in the integral. Completing the square shifts $w|a|$ at cost $O(d\|s\|_2^2)$. In slow time $\tau=\epsilon t$ put
$$
 Y=\sigma(A^*-A_d)/\epsilon,\qquad
 L=\epsilon^{-2}\int w\,\mathbb E_N|q(i,\theta)-s(i+b,\theta+h)|^2 .
$$
Then $Y'\ge cL-e$ with $e\ge0$, $\int_0^R e\le C_R\sqrt d+o_{R,d}(1)$, taking $\epsilon\to0$ first.

For the value estimate approximate $P^\circ$ in $A$ by the mean-free primitive of $(Nq)^\circ$. Jensen and shifting $w$ give $\int w|s-(Nq)^\circ|^2\le\epsilon^2 L+Cd(\epsilon^2+\|s\|_2^2)$ on enlarged collars. The angular supremum of the primitive error is controlled by its derivative in angular $L^2$, hence integration in the original labels needs no graph. The smooth primitive contributes $O_d(\epsilon^2)$ by replacing $J$ by $i$ in current volume, using the $L^2_\ell$ bound on its slice-wise $C^1$ norm. Also $|A_d|\le C_d\epsilon\|s\|_2$. Thus $Y^2\le C L+e_1$ with $\int_0^R e_1\le C_R d+o_{R,d}(1)$. At launch $Y=o_d(1)$ by the smooth shift and $\|s\|_\infty=o(1)$.

For diverging delays add the cumulative nonnegative error in $Y'\ge c'Y^2-E$ to $Y$. The result $Z$ satisfies $Z'\ge c'Z^2/2-c'\|E\|_1^2$. Blowup comparison bounds $Y$ on $[0,S]$ by $C/(R-S)+C\|E\|_1$ for fixed $R>S$. Integrate the $L$ inequality and take limits in order $\epsilon,d\to0$, then $R\to\infty$. Jensen directly controls $q-Ns$, sufficient for §5 by nonstationary phase at fixed $d$.

For bounded slow delays with $K=e$, §10 gives a shifted star. Undo the terminal shift in volume. The unshifted stellar angle $x$ is uniform at fixed $J,\ell$ since heights identify $J$. The circular distance to the current angle is bounded by $C|v_m(r)|$ by chart smoothness for small shifts and compactness of the circle for larger ones. Its integral is $O(\epsilon)$ by energy on the occupied patch where the height is bounded below. Replacing the angle by $x$ in $A$ therefore costs $o(\epsilon)$ by $\|s\|_\infty=o(1)$. This gives $Y(T\epsilon)=o_d(1)$ and the integrated inequality suffices directly.

## Check against the drafted §11

The draft implements the corrected kernel and both angular mean cancellations. The pathwise excess estimate supplies the integrated bound on $s$ used in the error estimates, including the last unit by backward integration. All weight shifts stay inside collars. The two endpoint estimates use the true phase measure, so no bound on the derivative of the terminal shift is needed. For bounded delays take $R$ above the slow terminal times. For diverging delays the coefficient of $1/(R-S)$ is independent of $R$, and the $R$-dependent errors disappear before $R$ is increased. In the radiation step, at fixed $d,c$ the averaged integration-by-parts error is $O_{b,d,c}(\epsilon)$ by the slow-time $L^2$ bound, so the iterated limit suffices. I found no required corrections to this part.
