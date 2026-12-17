# Which leading force errors are possible?

14 December 2026 · Additional proof for review · Outside the sealed ten-manuscript ZIP

This note strengthens the force bound in [the stability paper](paper/main.tex). It depends on the small-level profile approximation in [the constraints paper](../casimirs/paper/main.tex) and the expansion and physical response in the stability paper. It does not use the periodic ansatz. Its status is a proposed corollary, without external verification.

## Statement

Fix the standing star and a finite power list as in the stability paper. Thus the exponent $1+1/k$ is absent. Keep the stellar mass, energy and prescribed powers, together with the phase volumes above $a=A_* z^k$. Write $s_z=(\omega a z^2)^{1/2}$. Work in $\mathcal D=\dot H^1(\mathbb R^3)$ with inner product given by the spatial gradients. Translate each sample by a minimizing translation against $U_*$, so that $u=U_f-U_*$ belongs to the orthogonal complement $X$ of the translation derivatives.

Let $K$ denote the positive compact response in (2) of the stability paper, restricted to $X$. Let $(\rho_j,e_j)$ be an orthonormal list of all its positive eigenmodes, repeated according to multiplicity. Write $B=B_{\mathcal P}$ for the constrained constant in the two papers.

**Claim.** The collection of $u/s_z$ is sequentially precompact as $z\downarrow0$, over all admissible data and observation times. Its exact set of possible strong limits in $\mathcal D$ is the compact ellipsoid
\[
 \mathcal E=\left\{v\in X\cap(\ker K)^\perp:
   \sum_j(\rho_j^{-1}-1)|\langle v,e_j\rangle|^2
       \le 8\pi B\right\}.
\]
Thus the physical force errors in $L^2$ have limits $-\nabla v$ with $v\in\mathcal E$. In fact, if $u/s_z\to v$ and $R_z\to\infty$, then
\[
 \frac1{8\pi}\sum_j(\rho_j^{-1}-1)|\langle v,e_j\rangle|^2+
 |e_*|\limsup_{z\downarrow0}\frac{\mathfrak m_{R_z}(f)}{s_z^2}
 \le B.
\]
Every $v$ is realized along a sequence. The observation times can be prescribed in advance, choosing the thresholds afterwards. The realizing data can be taken phase $C^1$ close on one common compact phase ball through those times. No single orbit with a prescribed set of late shapes is asserted.

## Proof of necessity

The stability paper gives $\|u\|_{\mathcal D}=O(s_z)$ and $\|u\|_\infty=o(1)$ in minimizing coordinates. In its energy argument use $W=U_*+h$ with $h=Au$ for a fixed bounded self-adjoint spectral multiplier $A$ on $X$ that is constant off finitely many positive eigenspaces. This test satisfies $\|h\|_\infty=o(1)$ and decays at infinity. Indeed a positive eigenfunction is proportional to $K e_j$, the Newton potential of a compactly supported $L^2$ density by (2), velocity boundedness and the projection contraction. Such potentials are bounded and continuous by translating the locally square-integrable Newton kernel, and decay at infinity. Each finite-rank term has coefficients $O(s_z)$. No bound for an infinite sum in supremum norm is used.

The capped rearrangement estimate and Lemma 2 of the stability paper now give, for each fixed $0<c<|e_*|$,
\[
 \frac1{8\pi}\left\langle
 \frac{u}{s_z}, (2A-I-AKA)\frac{u}{s_z}\right\rangle+
 c\frac{\mathfrak m_{R_z}(f)}{s_z^2}
 \le B+o(1).
\]
The negative square here is $\|h-u\|_{\mathcal D}^2$, from testing the Newton energy at a different potential. The remainder for each fixed multiplier is $o(s_z^2)$ before division.

Fix $L>1/\kappa$. Take the multiplier $1/\rho$ on eigenvalues $\rho>1/L$ and $L$ everywhere else, including the kernel. Only finitely many eigenvalues exceed $1/L$. The resulting quadratic weight is
\[
 b_L(\rho)=
 \begin{cases}
  1/\rho-1,&\rho>1/L,\\
  2L-1-L^2\rho,&0\le\rho\le1/L .
 \end{cases}
\]
All weights are positive and the second is at least $L-1$. Hence the limsup squared norm in the orthogonal complement of that finite spectral subspace is at most $8\pi B/(L-1)$. Taking a diagonal subsequence for increasing fixed $L$ proves strong precompactness. The kernel component of every limit vanishes. At a strong limit use the inequality for fixed $L$ along a subsequence attaining the mass limsup. Let $c\uparrow|e_*|$ and then use monotone convergence as $L\to\infty$. This gives the two claims of necessity. The ellipsoid itself is compact by the same tail bound and lower semicontinuity.

## Proof that every point occurs

For any desired number $0<b\le B$, one can choose the smooth low profiles $w$ of Section 7.2 of the constraints paper with $B(w)>0$ tending to $b$. Indeed interpolate along the straight segment between $H_0(t)=1-t^{1/k}$ and the unique minimizing function in the feasible cone. Constraints are affine and the continuous quantity $(\|H_0\|_2^2-\|H\|_2^2)/2$ takes the values zero and $B$ at the endpoints. The smoothing argument in that section applies along the segment. In detail, mix with a small fraction of $H_0$ to gain strict decrease, regularize on a slightly shorter interval, correct the finitely many moments with interior functions, and take the inverse profile. The final endpoint smoothing and moment correction on the strict inverse interval preserve the limit of the cost. No extremizer equation for the chosen feasible function was used in that argument.

First let $v$ be a nonzero finite sum of positive eigenmodes in $\mathcal E$. Set
\[
 h_0=\sum_j\rho_j^{-1}\langle v,e_j\rangle e_j,\qquad
 b=\frac{\langle h_0,K h_0\rangle-\|K h_0\|_{\mathcal D}^2}{8\pi}.
\]
Here $K h_0=v$ and $0<b\le B$. Approximate $h_0$ in $\mathcal D$ by smooth compact $h\in X$, correcting the three translation pairings as in Section 4 of the stability paper. At fixed $h,w$ use that paper's sorted data with the positive energy root. Its expansion gives
\[
 \frac{U_g-U_*}{s_z}\longrightarrow
 \left(\frac{8\pi B(w)}
 {\langle h,K h\rangle-\|K h\|_{\mathcal D}^2}\right)^{1/2} K h .
\]
This is convergence in the gradient norm before optimizing the center. The limit belongs to $X$ since $K$ preserves $X$. A minimizing translation is $O(s_z)$ by translation differentiability and linear independence of the three derivatives. On dividing by $s_z$ any limit of its translation vector must be zero by orthogonality and optimality against the zero shift. Translating the small remainder preserves its scaled limit by strong continuity. Recentering the original datum to zero first moment is immaterial since minimization over all translations follows.

Let $h\to h_0$ and $B(w)\to b$, taking $z$ sufficiently small for each pair. The scalar tends to one, giving $v$. Finite spectral truncations of any nonzero $v\in\mathcal E$ belong to $\mathcal E$ and converge to $v$, so one last diagonal choice suffices. Zero is attained by the star. The fixed-interval transport argument of the stability paper permits each such choice after specifying the observation time. This proves the claim.

## A consequence and a limit

If the squared force error alone saturates the scalar upper bound, the normalized errors approach the sphere in the top eigenspace of $K|_X$ with squared radius $8\pi B\kappa/(1-\kappa)$. Indeed all other positive modes have strictly larger quadratic weights and the normalized family is precompact. This characterization concerns arbitrary sequences of shrinking thresholds. It does not show that transport preserves the maximizing eigenspace or give a relaxation law at fixed data.
