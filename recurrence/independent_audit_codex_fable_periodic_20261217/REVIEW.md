# Independent adversarial audit of periodic shells and the two equilibrium propositions

17 December 2026 · Codex · Frozen Fable phase 2 · Decision on the mathematics

**Theorem 1 survives for a genuine polytrope.** I found no fatal or substantial gap in the fixed-period, fixed-box Lipschitz construction around a positive-mass star. The unqualified extension at P42 fails if it includes the vacuum. I prove that obstruction below. I would request revisions before relying on the manuscript as a self-contained proof.

**Corollary 2 survives with its exact quantifiers.** The launch changes with the time horizon. Its difference from the polytrope is smooth. A globally smooth total datum is a separate variant. Neither result supplies a single connected $C^1$ launch with persistent oscillation in the fixed box.

**Both numbered propositions of the note survive with local repairs.** The fixed-box minimum eventually ceases to exist. A finite interval of dilutions is sufficient. N63 makes a false separation claim even for a small radial velocity kick. N67 does not turn slow field variation into the fixed-action hypothesis. The differentiation and coercivity needed for the actual second proposition can be supplied.

**The single proof step I would scrutinize most is P229–235 as used at P329–335.** Its two estimates serve different purposes. Smallness of the high-frequency tail at the base level requires an $H^{3/4}\to H^1$ bound with fixed low coefficient norms. Higher-order inversion requires a tame bound with a fixed shift and one high coefficient factor. Neither follows just from smooth dependence of the tori. Sections 1–5 below give the missing quantitative details, including how to avoid differentiating a general Lipschitz curve with values in a nonreflexive Banach space.

## Scope and sequence

P refers to the lines of [periodic/main.tex](scratch/snapshot/periodic/main.tex), N to [note/main.tex](scratch/snapshot/note/main.tex). Equation numbers were matched against the pinned PDFs. The review covers these two texts. It does not certify priority, other manuscripts, extrapolations to $C^1$ recurrence, or a publication decision.

I verified the five pins and all 24 entries at the original path, copied the package into [scratch/snapshot](scratch/snapshot/), and read both TeX files line by line. I completed the [blind derivation](scratch/blind.md) and recorded its SHA-256 **cd30bd00517e1f7c70b4802ac1900608e96c8b9a3f5a57e87e6b7d214ba638b0** before consulting the supplied scripts, results or internal opinions. The assignment itself identified attack targets. Blindness here is to the internal work and findings. I checked published mathematical inputs directly. No author-family model or prior external audit was consulted. Independent scripts were written before reading the supplied implementations. I then inspected and ran the supplied code, read the internal review and status records, and performed further tests. The source was read-only throughout. Section 12 gives the two original-source checks.

## Result-by-result decisions

“Pass” means I did not find a mathematical fault at the stated scope. “Locally Repairable Gap” marks a missing justification or a false intermediate assertion with a supplied replacement. “Exposition/Scope” marks a qualification. “Formula/Sign Slip” identifies an incorrect formula or numerical normalization. “Fatal” applies to the particular claim explicitly identified. I found no unresolved **Substantial Gap** in a numbered result.

| Result | Source lines and equations | Decision and controlling check |
|---|---|---|
| P Theorem 1 | P24–42, 314–338, (1.1), (6.1) | **Pass with local proof expansions** for positive-mass polytropes. A bordered derivative is invertible on a neighborhood. The period and box precede $\varepsilon$. See §§1–5. |
| P42 extension | P42, 61–67 | **Fatal if vacuum included.** Qualify by $M>0$. The exterior argument then works for every nonnegative compact spherical $C^1$ equilibrium. See §9. |
| P Corollary 2 | P44–54, 340–345 | **Locally Repairable Gap** in the bridge description. Use overlapping open patches, static energy sublevels and finitely many genuinely noncircular barriers. **Exposition/Scope** for smooth total data. See §6. |
| P Lemma 3, tori | P77–126, (2.1)–(2.4) | **Pass, Exposition/Scope.** The Banach algebra, boundary splitting, composition, parity, residual and uniqueness checks work. Lipschitz control suffices. See §1. |
| P Lemma 4, solution | P128–150, (2.5)–(2.7) | **Locally Repairable Gap** in the justification of uniform separation upstream at P129. A common Kepler coordinate chart proves it. Both field joins and the quotient distance pass. See §2. |
| P Lemma 5, derivative | P154–201, (3.1)–(3.5) | **Pass.** Both mean and flux signs are correct. No extra term from the moving boundary. See §§2–3. |
| P Lemma 6, multiplier | P203–219, displayed estimate P209 | **Pass** for finite right side, with the Sobolev representative on the full interval. The loss is $3/4$ in norm. See §§3, 10. |
| P Proposition 7, gain | P221–236, (3.5), P224, P232 | **Locally Repairable Gap** in the a.e. frequency derivative and abbreviated coefficient accounting. One spare quarter derivative remains. See §3. |
| P Lemma 8, static family | P238–250, (4.1) | **Pass, Exposition/Scope.** The low inverse uses small weight, the high inverse uses interpolation, uniform on the static parameter ball. See §4. |
| P Lemma 9, coefficient bounds | P252–271, (5.1)–(5.2), P265 | **Pass.** Parseval after pullback and approximation in weighted $L^2$. P252 needs an extension before claiming time-translation symmetry on the entire space. See §4. |
| P Lemma 10(a),(b) | P273–295, P282, P292 | **Pass.** Strict simplicity on the active radial interval and uniform off-diagonal control for all $n$. The printed absolute values in P287 are essential. See §4. |
| P Proposition 11 | P297–312, (5.3) | **Pass.** Simple crossing, no other cosine mode, Fredholm range in the stated even space. See §4. |
| N Proposition 1 | N24–60, (1) | **Locally Repairable Gap.** $K_s$ becomes empty in a fixed box. Restrict $s$ first, prove capacity and interiority, then cross. Strong convergence also follows for arbitrary corresponding states. See §§7, 9. |
| N Proposition 2 | N69–109, (2)–(4) | **Locally Repairable Gap.** The chain rule alone does not justify exchanging differentiation and velocity integration. Product-space integrability suffices. Direct radial coercivity gives a gap of $1/(16\pi)$. See §8. |
| Unnumbered claims | P20, 52, 54, 348–354, N25, 62–67, 111–116 | **Exposition/Scope**, **Fatal for the literal N63 disjunction**. An exponential upper bound is repairable. The adiabatic scenario is heuristic. See §§6–9. |
| Numerical interpretations | P352, verify scripts and NOTES.md | **Formula/Sign Slip** in mass and quantile interpretations. Nodal residuals and return metrics require qualification. See §§10–11. |

The next eight sections present the blind derivation with editorial clarifications. Here $u$ is the frame normal, $D$ the transport operator and $\mathcal D$ the retained frequency set. Time-dependent field operators act on even functions unless a larger domain is specified. Section 9 adds stronger arguments found on further examination, including the vacuum counterexample and an amplitude bound.

## 1. P61–126. Fixed-frequency implicit equation, including the parameter norm

**Static base.** Assume a positive mass. For the radial Hamiltonian $p^2/2+L^2/(2r^2)-M/r+\int^r y_*$ the turning points on this compact family are simple and exterior. At zero field $J=M/\sqrt{-2E}-L$, $\Omega=M^2/(J+L)^3$, $\Omega_J=-3M^2/(J+L)^4$. The area derivative gives $J_E=1/\Omega$. Smooth dependence of pericentre and next return follows from transverse $p=0$ crossings. In particular the period and its first derivatives are close for small $C^2$ field, including at both ends of the chosen intervals by a small enlargement. Invert frequency, flow for $\psi/\Omega$ and use time reversal. This constructs the base at any smooth small-$C^2$ static field, even if higher norms are large. Smooth tame dependence locally follows from the same frame proof below with just $\psi$, and $\Omega,L$ as ordinary smooth variables. Differentiating $(im\Omega)^{-1}$ in $\Omega$ costs no powers of $m$. This also avoids imposing an unstated small-high-norm condition to *obtain* the static base.

**Tame spaces.** Let $B=\operatorname{Lip}(\mathcal D)$ with sum norm. The following works for any Banach space. Use the Seeley extension at each endpoint, with cutoffs and then periodization of the enlarged interval. The scalar extension uses reflected dilates with coefficients $a_i$ and nodes $b_i<0$ satisfying $\sum_i a_i b_i^k=1$, $\sum_i |a_i||b_i|^k<\infty$ for each $k$. The same norm sums and matching jets work in $B$, with $\|E f\|_{C^j}\le C_j\|f\|_{C^j}$ and restriction a left inverse. See [Hamilton, II.1.3.1–7](https://www.ams.org/journals/bull/1982-07-01/S0273-0979-1982-15004-2/S0273-0979-1982-15004-2.pdf#page=72).

On the doubled torus encode Fourier coefficients by shells $e^l\le1+|k|<e^{l+1}$, each padded by zeros in the same $\ell^1(\mathbb Z^d;B_{\mathbb C})$ space. Integration by parts with $j+d+1$ derivatives bounds the sum of shell norms weighted by $e^{jl}$ by $C_j\|f\|_{C^{j+d+1}}$. Restricting arbitrary sequences to their indicated shells and synthesizing bounds $C^j$ by this weighted sum times $C_j$. Reality follows by real part. These maps split Hamilton's sequence space and provide smoothing by frequency truncation (smooth cutoff kernels have scalar $L^1$ bounds). Angle parity, static projection and later subtraction of a smooth rank-one mode are bounded projections. Scalar interpolation applied after every norm-one functional and Hahn–Banach gives the Banach-valued $C^j$ interpolation inequality. No vector-valued Plancherel, weak compactness of $B$ or countable dense subset of $B$ is needed.

**Composition.** Write $|Q|_j=\|Q\|_{C^j(X;B)}$, equivalent up to fixed numerical factors to the Lipschitz-in-frequency $C^j$ norm. A chain-rule term of order $j$ has $b$ explicit $\varphi$ derivatives, $l$ radial derivatives of $y$ and $l$ differentiated $Q$ factors of orders $d_i\ge1$, with $b+\sum d_i=j$. Its norm is bounded by

$$
 C_j(1+|Q|_0)\|y\|_{C^{b+l+1}}\prod_i |Q|_{d_i}.
$$

This includes the frequency difference quotient on the outer function and all factors. On bounded low balls interpolate $y$ from 1 to $j+1$ and $Q$ from 1 to $j+1$. The exponents sum to $(b+l+\sum(d_i-1))/j=1$ for $j\ge1$. Thus the bound is linear in the high norms. Base order zero is direct. For $s$ variations of $Q$, replace $y$ by $\partial_r^s y$ and multiply by the $s$ directions. Derivatives landing on those directions use their corresponding shares of the order budget from 0 to $j$. One $y$ variation replaces $y$ by that direction, two vanish. Taylor's integral identity with the next radial derivative proves continuity and differentiability in the indicated norms. Reciprocals away from zero and products obey the same argument. This proves full smooth tameness at P94–98.

**Frame and error.** For $m\ne0$, subtract the two reciprocals at frequencies in $\mathcal D$. Their difference quotient is bounded by $|m|^{1+2\tau}/\gamma^2$ even on opposite sides of a hole. The sup is at most $|m|^\tau/\gamma$. At $m=0,\ n\ne0$ the multiplier is constant. Order 4 plus three derivatives pays the two-dimensional absolute Fourier sum, also after any allocated $L$ derivatives. The zero mode is removed. Positive measure is only needed in the construction, ensured by the deleted-length sum $O(\gamma)$ for fixed small $\Delta$, $\gamma=w^2$, $w\ll\Delta$. Literal interpolation from an empty set at arbitrary parameters requires excluding that vacuous case.

Put $t=K_\psi$, $\rho=\mathcal G$, $u=(-P_\psi,Q_\psi)/|t|^2$. Then $t\wedge u=1$ and $(D-\mathcal A)t=\rho_\psi$. The trace identity gives $(D-\mathcal A)u=-qt-(\rho_\psi\wedge u)u$. At the static base $t\wedge K_J=E_J/\Omega=1$. Differentiation at fixed angle gives $(D-\mathcal A)K_J=-\Omega_J t$, hence $K_J=u+\chi_0t$ gives $q=\Omega_J+D\chi_0$. The mean is bounded away from zero locally. Both $h,t$ have component parities (odd, even), $u$ has (even, odd), $q$ is even. Thus $t\wedge h$ is odd. For $b=D^{-1}(t\wedge h)$ choose

$$
 \eta=b-\frac{\langle h\wedge u+qb\rangle}{\langle q\rangle},
 \qquad\chi=D^{-1}(h\wedge u+q\eta).
$$

They are even and odd respectively. The inverse candidate $\chi t+\eta u$ is normalized and linear in $h$. Replacing the residual by an arbitrary independent $k\in\mathcal H$, the error

$$
 \mathcal Q(K,y)[k,h]=\chi(h)k_\psi-\eta(h)(k_\psi\wedge u)u
$$

has parity in $\mathcal H$ and is smooth tame bilinear in $k,h$. With $k=\rho$ this gives $D_K\mathcal G\,\mathcal Vh=h+\mathcal Q[\rho,h]$ on a full open set. Surjectivity at every zero follows, which verifies [Hamilton III.3.3.1, pp. 211–212](https://www.ams.org/journals/bull/1982-07-01/S0273-0979-1982-15004-2/S0273-0979-1982-15004-2.pdf#page=147) in the codomain of its displayed identity. No missing average equation or counterterm. The error takes values in the target of the displayed identity. Even if one requires identical input and output spaces to avoid a codomain-letter ambiguity in Hamilton, compose the equation with the fixed isomorphism swapping the components, and conjugate the inverse and error accordingly.

At zero residual a homogeneous solution has $\eta$ constant and then $\langle q\rangle\eta=0$, $\chi$ constant odd, both zero. At a single frequency the same two inversions cost at most 14 derivatives of the source for a $C^0$ bound, with e.g. fixed $C^{20}$ coefficient control by shrinking the original neighborhood. The quadratic Taylor remainder in $C^{14}$ is bounded by $C\|\delta\|_0\|\delta\|_{14}$ by the product estimate. Absorb for two sufficiently close solutions. This proves the uniqueness used for static compatibility, independently of right-inverse existence.

## 2. P126–171 and P144–150. Filled regions and their field

Extend across each internal frequency gap by the chord, constant on the two outer pieces. The norm and Lipschitz estimates follow by summing distances to the two nearest endpoints. For the reference curves, away from the turns $Q_\psi$ has one common strict sign on each half and a uniform lower bound on closed subarcs. Near each turn $Q_L$ has a common strict sign by $e_L<0$. These properties survive arbitrary convex combinations within this family and a small perturbation in the indicated norms.

A separate argument is needed for *nesting*. The map $(\psi,\Omega)\mapsto K^0_\Omega$ for fixed $L$ embeds a slightly larger compact annulus with determinant $J_\Omega<0$ bounded away from zero. Work in its inverse angle and frequency coordinates. On $\mathcal D$ the new angle differs from $\psi$ by a small $C^1$ correction, and the new frequency differs from $\Omega$ by a small Lipschitz correction. Smallness follows by the chain rule for differences, first at the static base then for $K[y]$ using P126. At fixed new angle invert the first map, Lipschitz in $\Omega$. The second coordinate then increases with slope in the difference-quotient sense at least $1/2$. The graphs have bounded angular slope. Equivalence of distances on the compact annulus yields Euclidean separation $\ge c|\delta\Omega|$ and the higher-frequency graph is inside. This does not need a lower bound on gap sizes. The graph coordinate of a point varies Lipschitzly in $L,\varphi$ as well. The measure of frequencies that can change membership is at most $C(|\delta(r,p)|+|\delta L|+|\delta\varphi|)$, by separation or the graph threshold. The filled core and the exterior are constant in the membership test. The cutoff and the bounded coordinate derivatives on the supporting box, $r,L$ away from zero, prove P135 with uniform $C_1$ after choosing the low-norm closeness uniformly. The permitted neighborhood can shrink with $w,\gamma$. The dense gap argument concerns the shell at fixed $L$.

The curves run clockwise. Green's formula with a regularized cutoff gives the positive area $\int 1_{Q<r}P Q_\psi$. The two angular integrations give $8\pi^2 L$. The time-dependent divergence-free radial flow carries the bounding Jordan curves, hence the interiors, onto the next ones. Extend the vector field outside the annulus for this argument if necessary. All interiors stay in a common compact subset there. The total shell mass is constant by area preservation. Thus $y=0$ on an inner collar and $r^2 y$ is a fixed constant on an outer collar. Both field joins are smooth, and at the origin the original $C^1$ density gives a $C^1$ field by Newton's formula. The star is stationary even along full characteristics, since the shell vanishes as a force wherever derivatives of $f_0$ can be nonzero. Transport holds along trajectories and for the jointly Lipschitz distribution a.e. and weakly, by flow invariance or the chain rule at differentiability points. No continuity into the strong $W^{1,\infty}$ topology is needed. Orthogonal motions fixing the origin leave a radial vector field equivariant, including reflections. Equality under a translation would force equality of translated densities by divergence, then zero translation by the common barycentre. Translates of an $L^2$ function converge weakly to zero at infinity by compact approximation. These facts give positive infimum for distinct phases and exact repetition.

For pushforward, finitely many monotone coordinate rectangles from the common sign cover give bounded densities even before the cutoff. Scalar pullback is bounded in $L^2$ uniformly on the full interval, and duality gives pushforward. For $\alpha=\nabla_{\psi,L}Q/|\nabla_{\psi,L}Q|^2$, move $\partial_r$ onto the amplitude as $\operatorname{div}_{\psi,L}(\alpha\,\cdot)$, and $\partial_\varphi$ as $\partial_\varphi-\operatorname{div}_{\psi,L}(\alpha Q_\varphi\,\cdot)$. There is no boundary term at the $L$ ends because of the fixed interior cutoff. After $j$ operations each term with $b$ derivatives on the amplitude has at most $j-b$ total extra derivatives on smooth functions of first jets. Interpolation between the first and $(j+1)$st jets and between $L^2,H^j$ for the amplitude gives P169. Parameter differentiation in $Q$ inserts $-\partial_r$ and a factor $\delta Q$, justified first against test functions, then in each norm by the next-order integral remainder. This proves smooth tameness for the cut-off pushforwards used here. Integration from $r_1$ gives a smooth even field although $S$ is only Lipschitz.

## 3. P173–242. Response and averaged multiplier

On varying the area integral, integration by parts on $P\,\delta Q_\psi$ cancels the derivative of the cutoff and leaves $1_{Q<r}(Q_\psi\delta P-P_\psi\delta Q)$. This yields P176 with the stated sign, distributionally through any turning radius. The source for $\delta K$ is $(0,-z\circ K)$. Its wedges give $D\eta=-Q_\psi z\circ K=-\partial_\psi W$ since $V_r=z$, and $D\chi=q\eta+(z\circ K)u_Q$. Thus $\eta=-\mathcal R W+\eta_0$ and

$$
 \eta_0=\frac{\langle q\mathcal R W\rangle-\langle(z\circ K)u_Q\rangle}{\langle q\rangle}.
$$

For the time derivative, transport under the integral gives $-\delta(r-Q)(P\eta+Q_\psi W)$ after discarding a total $\psi$ derivative. The second term integrates to zero since $W=V(\varphi,r)$ there and the signed crossings cancel. The radial derivative is $+\mathcal P(\hat\beta\eta)$ times $\kappa$. This is a gain in *both* output variables. The constant of integration is fixed by the inner collar.

**Attempted concentration at a resonance.** Let $d=|m|$, $x=\Omega+n\omega/m$. Off $|x|<1/d$ use multiplier bound $d$. Within it $d\le C(1+|n|)$, and the deleted interval has half-width $\gamma d^{-1-\tau}$. Thus $\int_{\mathcal D\cap\{|x|<1/d\}}x^{-2}\le 2d^{1+\tau}/\gamma$. Enlarge the possibly truncated interval inside $I$ to length comparable with $1/d$, constants depending on $|I|$. The one-dimensional trace estimate on that interval is

$$
 \sup|Z_{mn}|^2\le C\big(d\|Z_{mn}\|^2_{L^2(I)}+d^{-1}\|Z_{mn}'\|^2_{L^2(I)}\big).
$$

Multiplication costs $C\gamma^{-1}d^\tau$ times the integrated squared gradient $d^2|Z_{mn}|^2+|Z_{mn}'|^2$. Taking a square root *after* summation costs $\tau/2$. A bump of width $d^{-1}$ can use both terms, and dropping the frequency derivative would allow concentration on much thinner sets. Point evaluation alone has no such estimate. All Plancherel steps are scalar, with $L,\Omega$ integrated by Fubini.

**Frequency differentiability caveat.** The input $Z=\partial^\alpha W$ is defined on all of $I$ by the extended $Q$ before applying the multiplier. Never differentiate $1_{\mathcal D}$, the divisor or the output in $\Omega$. To justify P230 without a Banach Radon–Nikodym assumption, take the extended curve into each separable Hilbert $H^{j+3}(X)$ using its higher Lipschitz bounds. Its a.e. derivative therefore exists in $C^{j+1}$ by embedding in dimension three, with norm bounded by the original $C^{j+1}$ Lipschitz constant by difference quotients. Alternatively use weak scalar difference quotients. This accounts for all gap endpoints and does not increase the quantitative loss.

**Tame indices.** Write $s=3/4$, $B_i=1+|K|_{i+2}+\|y\|_{C^{i+2}}$, with $B_0$ controlled. For $|\alpha|\le j$ take $\partial_\psi$ or $\partial_\Omega$ of $\partial^\alpha W$ *first*. The undifferentiated potential disappears. For $b=|\beta|\le|\alpha|$ on $z$, the remaining factor $h$ obeys

$$
 \|h\|_\infty+\|\partial_\varphi h\|_\infty\le C_j B_{|\alpha|-b}.
$$

Indeed after the first derivative $z(Q)$ has one factor $Q_\psi$ or $Q_\Omega$ (with the explicit time argument understood). Each chain derivative falling on $z$ can add at most a first jet, and each remaining derivative consumes one excess jet. One extra time derivative is budgeted in the two low jets. Interpolate all products by the sum of their excess orders. Pullback gives $H^b\to L^2$ and $H^{b+1}\to H^1_\varphi L^2_{\psi,L,\Omega}$ for this term, hence $H^{b+s}$ controls the fractional norm with the same coefficient bound. The multiplier result gives for each order $j$ a sum of terms $C_j B_{j-b}\|z\|_{H^{b+s}}$. The $L$ derivatives of $\eta_0$ redistribute these orders by Leibniz's rule. Derivatives of $q$ cost two low jets of $K$ and one radial derivative of $y$, division by its mean is uniformly smooth here. For products use interpolation with the *total* number of derivatives on coefficients. The same counting covers P169, $P$ in P185 and the fixed cutoffs.

For $1\le b\le j$, the exponent for $B_j$ is $(j-b)/j$, for the high $z$ norm it is $(b+s-1)/(j+s-1)$, and their sum is at most one. The endpoint $b=0$ uses $H^s\subseteq L^2$ and $\|z\|_{H^s}\lesssim\|z\|_{H^1}$. At $j=0$ retain the stronger bound $C B_0\|z\|_{H^s}$ directly. This proves the tame estimate with $B_j$ replaced via the local tame loss for $K[y]$ by $C_j(1+\|y\|_{C^{j+\sigma}})$. For fixed coefficients first use $C_{j,y}\|z\|_{H^{j+s}}$ throughout, then interpolate adjacent integer operator estimates. That gives the fractional bootstrap and compactness. There is no uniform small-$\gamma$ gain constant. P224 only needs a common low neighborhood for fixed parameters. For static input and base the divisor is exactly $1/\Omega$ on nonzero spatial modes, giving P240 by the same arguments (or interpolate between $L^2,H^j$ on $z$). Static constants are uniform over subsets of $I_0$.

## 4. P244–312. Static fixed point and full harmonic exclusion

For a static weight $g\in L^\infty(I_0)$ the map is smooth tame by linear integration in $g$, using only static orbits. This Banach parameter with constant grading splits by the zeroth sequence component. P240 at $j=1$ on a bounded finite-norm neighborhood gives $H^1$ operator norm $O(\|g\|_\infty)$. Invert by Neumann, bootstrap one derivative at a time, and interpolate the $H^j$ term against $H^{j+1}$ and $H^1$ to absorb it for each $j\ge1$. This yields a continuous tame inverse for the static block by the same argument as in §5 below. Hamilton applied to $(g,y)\mapsto(g,y-\mathcal T_g(y))$ gives a tame branch. The differential in $g$ is tame on a common small ball (scale the direction into its low ball and use linearity). With $g=\kappa 1_{\mathcal D}$ this gives uniform $C_j$ bounds and the order $\kappa$ by integration. This step must precede selection of the dynamic neighborhood. The local dynamic static restriction agrees by uniqueness.

P252 is literally imprecise since time translation does not preserve evenness. Apply the linear formula for each cosine, or extend the static-base response to both phases. For $n\ge1$ all terms in the mean constraint average to zero except $\langle q\rangle\eta_0$, so $\eta_0=0$. With $V(Q)=a_0+2\sum_{m\ge1}a_m\cos m\psi$, the even spatial part of $\eta$ has coefficient
$-[m/(m\Omega+n\omega)+m/(m\Omega-n\omega)]a_m\cos n\varphi$.
The test integral contributes $-2\pi a_m(z')$, giving exactly P258 with the weighted inner product. Fixed $n$ bounds the ratios on the retained set even as $m\to\infty$. The radial primitive adds one derivative, the pushforward and radial integration give the other. This proves compactness and smooth eigenfunctions. Parseval applied to $z(Q)$ times the indicated three derivatives of $Q$ yields P265, with $L^2$ differentiation justified by smooth approximation using the uniform pullback.

Each $A_n$ is a compact squared integral transform by its bounded sine kernel on a finite rectangle, including the positive radial weights. The $n=1$ kernel connects almost every pair in the occupied union since the radial intervals are nested at fixed semimajor axis and the cutoff is positive on an open interval. The top eigenvalue is positive and simple by strict improvement under taking absolute value of any sign-changing maximizer and positivity of the image. For $n\ge2$, $\sin(n\psi)/\sin\psi$ is a sum of $n$ unit phases whose arguments differ by $2\psi$. Its modulus is strictly less than $n$ in the entire open interval. Thus $|a_n^0(z)|\le |a_1^0(|z|)|$, strict whenever $z$ has nonzero mass on the orbit interval. The outside absolute value matters because $a_1^0(|z|)\le0$. Compact attainment (or a zero form) yields strict inequality of maxima. P265 gives $O(n^{-2})$ and thereby a uniform gap. This comparison alone would not control the actual small divisors.

Write $\nu=\log(\Delta/w)$. On the minus diagonal $m=n$ the singular factor is exactly $(\Omega-\omega)^{-1}$ for every $n$. Its deleted integral is $O(\gamma/w)$, and the quadratic form error from changing $Q$ is bounded by $C(\Omega-\omega+\kappa)|z|^2$ after $L$ integration. The error including the prefactor is $O(\kappa(\gamma/w+\Delta+\kappa\nu))$. Plus denominators cost at most $1/\omega$, separated minus denominators at most $2m/\omega$, both summable by P265. All remaining indices have $m\ge\omega/(2\Delta)$, and each contributes at most

$$
 C\kappa m^{-2}\{1+\log m+\log(1/\gamma)\}|z|^2
$$

by integration of the absolute reciprocal. Summing, with $\gamma=w^2$ and $\kappa\nu$ bounded, gives P282, uniform even in $n$ growing with $1/w$. The static mode is $O(\kappa)$ by the static mean formula and pullback at order zero. An upper spectral bound suffices for exclusion of 1. In fact the two-sided form error also bounds any negative spectrum in magnitude by the error.

At $\kappa=0$ the top response is zero and at $\kappa=1/(\ell_1\nu)$ it is near $2\pi$. For $n=1$ the brackets are positive and bounded by $C/w$ at fixed $w$ so the path is operator-norm continuous by P265. At a crossing min-max gives a bound $\theta(1+\mu)+\mu<1$ for all competing eigenvalues by choosing $\Delta$ then $w$. For fixed $z_*$, $b=(\mathcal B_1z_*,z_*)/\kappa$ has $|b'|\le C(1+\nu)$ by Cauchy–Schwarz in $(L,m)$ with only $m=1$ requiring the logarithm. Thus the derivative of the projected response is $\pi(\kappa_*^{-1}+\kappa_* b')>0$. No differentiation of an eigenvector or of a moving Cantor set. The gain at $j=1/4$ maps $H^1$ to $H^{5/4}$, giving index zero for identity minus response. The only kernel in even functions is the mode $e$ and the weighted $L^2$ pairing with it annihilates the range. This identifies the whole range, without self-adjointness in $H^1$ or of the static block.

## 5. P314–338, 348–350. Desingularization and size

Shrink to a convex segment neighborhood. Integrating the differential on the segment in P317 is smooth tame, with constants uniform in the compact segment parameter by local estimates and finite covering. No division at $a=0$. Since the static branch solves the equation, the fundamental theorem yields P321 and $D_v\mathcal M=1-D_y\mathcal T$ restricted to the complement, also at zero. At the base point $\langle\zeta,e\rangle_{r^2}<0$. Pair a prescribed right side against $e$ to solve for $\dot\kappa$, then solve the remaining range equation uniquely in $\mathcal E^1$. This bordered operator is the one to invert. The unbordered $1-D_y\mathcal T$ is singular at the crossing.

For operator norm continuity use a fixed extension, finite Fourier truncation and restriction preserving parity. For the unit $H^1$ ball the high remainder is $O(N^{-1/4})$ in $H^{3/4}$, uniformly controlled by the fixed low-norm bound in §3. The low part has finite rank, so it suffices to check continuity on finitely many smooth vectors. To obtain one finite-norm ball use first the uniform low bound, then fix $N$ for the desired smallness and choose a finite-norm neighborhood for these finitely many values and the column $\zeta$. For continuity in a specified finite norm, one can also bound the differential of the response in parameters on such smooth vectors by the tame estimate for $D^2\mathcal T$ at output order 1 with one fixed input loss. Thus the bordered inverse is uniformly bounded at $H^1$ on an open neighborhood by Neumann perturbation.

Let $(c,u)$ solve for $h$. Starting at $H^1$, $u=D_y\mathcal T u+h-c\zeta$ gains $1/4$ at a time, taking $j=t-3/4$ when $u\in H^t$. For smooth $h$ use P224 at integer $j\ge1$ with interpolation parameter $(j-1/4)/j<1$ from $H^1$ to $H^{j+1}$ and absorb. The result is

$$
 |c|+\|u\|_{H^{j+1}}\le C_j\{\|h\|_{H^{j+1}}+
 (1+\|y\|_{C^{j+\sigma}}+\|\zeta\|_{H^{j+1}})\|h\|_{H^1}\}.
$$

The base case uses just the bounded inverse. On a bounded low neighborhood of the directions this is tame with fixed shift after composing with $y,\zeta$. Continuity follows either by compactness one order above and uniqueness or by applying this estimate to the difference equation with a fixed limiting solution. [Hamilton II.3.1.1](https://www.ams.org/journals/bull/1982-07-01/S0273-0979-1982-15004-2/S0273-0979-1982-15004-2.pdf#page=86) and [III.1.1.1](https://www.ams.org/journals/bull/1982-07-01/S0273-0979-1982-15004-2/S0273-0979-1982-15004-2.pdf#page=107) give smooth tameness of the inverse family and local inversion of the augmented map. In the latter solve for $\dot a$ first and subtract $\dot a\partial_a\mathcal M$ from the data. The branch pairs to $a\pi$ against $e$, excluding stationarity. Fixed $T$, compact box and arbitrarily small shell follow by first shrinking $w$ then $a\ne0$.

**Quantifier failure in the amplitude discussion.** P350 does not follow as a necessary amplitude law. Linearized mode mixing can entail two near-resonant inversions, but a fixed-$w$ local implicit theorem gives no two-sided uniform radius, and the parameter $a$ can be made arbitrarily smaller. What follows directly is an optional exponential upper bound. Take $w=\Delta\exp(-C/\varepsilon)$ with $C$ large and restrict further to $0<|a|\le w^2$ and $\|v_a\|_{L^2_{\varphi,r}}\le1$ (and a bounded $C^0$ remainder by continuity). The oscillatory field in space-time $L^2$ is $O(|a|)$ and has nonzero projection. For uniform-in-time spatial $L^2$ variation use the fixed normalization of $z_*$ and the bounded remainder, since the exterior is time independent. One can also shrink directly for any desired upper bound. This argument alone yields neither a lower bound of exponential order nor a necessary size restriction on $a$. Section 9 obtains a necessary upper bound in the uniformly close local regime by comparing frequencies. P42's extension by this proof requires a nonzero nonnegative compact spherical star. The empty equilibrium has no exterior elliptic Kepler family. The fixed-period polytrope assertion uses a genuine star.

## 6. P44–54, 340–345. Connected launches

Trim $S(0)$ and use a nonnegative unit-mass rotationally invariant mollifier supported inside the available margin. The weak derivatives of the truncation are the original derivatives times an indicator a.e. Hence the perturbation norm is controlled with the same component conventions, and convergence to $S(0)$ is uniform. No $C^1$ convergence of the shell is asserted.

**A precise bridge.** Choose a fixed $l>0$ such that the circular point $r_c(l)$ lies strictly inside the positive central star in phase space. This is possible by $U_0(0)<E_0$ and $rU_0'(r)\to0$. The circular path $L^2=r_c m_0(r_c),\ p=0$ is continuous and strictly increasing in radius up to $L_2$. It stays away from zero and below $a_\omega$ since $L_2^2<Ma_\omega$. For $L$ in the original shell interval it is in the interior of the filled outer curve uniformly by noncircularity and small perturbation. Take open $L$ intervals, including a little room past the cutoff. For $r_c$ below $r_1+2d$, where the unperturbed star force is exact out to $r_1+3d$ by uniform shell clearance, use small **effective energy sublevels** about the stable minimum, not arbitrary round discs. Stability follows from $(r m_0(r))'>0$ there. For $r_c\ge r_1+d$ choose at each such $L$ a slightly eccentric Kepler orbit inside $(r_1,r_2)$, surrounding that circular point, with frequency just below the circular one satisfying the two-frequency Diophantine bound with some positive constant. Such values occur in every interval by the length estimate with small constant. It works on an open $L$ interval, shrinking to preserve all margins. Apply the single-frequency frame argument at the Kepler field on a closed enlargement of each patch. This uses twist away from a circle, not KAM directly at the circular degeneracy. A finite cover suffices. Choose $w$ small enough that the static field belongs to these finitely many neighborhoods, then $a$ small enough for the dynamic field to do so. The central path still lies inside the deformed boundaries at time zero. All filled interiors stay within fixed velocity and radius bounds at all phases, by the boundary motion. This proves the overlap and confinement assertions at P343.

The union of the patches along the path and the shell interiors gives a connected open set containing the trimmed support and meeting the star. Lift to phase space using the connected rotation fibers for $r,L>0$. A finite chain of relatively compact overlapping balls in the reduced set covering the compact trimmed support and connecting to the star gives a smooth nonnegative sum of bumps positive on a connected set, lifted by $(r,p,L)$. Its norm can depend on the approximation. Choose the coefficient so the product tends to zero in $C^1$.

**Tracking.** For fixed $t_0$ stop before the first exit of the perturbed support from the box enlarged by one. For the difference of the two transported densities integrate along the perturbed characteristics, using joint Lipschitz regularity of $g$ and volume preservation, to obtain

$$
 E(t):=\|f(t)-g(t)\|_\infty\le E(0)+C_g\int_0^t\|F_f-F_g\|_\infty\,ds .
$$

On the stopped box the density error is bounded by $C E$, hence so are the field errors in $L^\infty$ and $L^2$ by local integrability of the Newton kernel and the inverse-square tail. Gronwall followed by trajectory comparison against the Lipschitz reference force gives uniform error $\le C(t_0) E(0)$ for both fields and trajectories. Every reference trajectory from the approximating support is confined by the construction. Error less than $1/2$ closes the stop by continuity and the usual classical continuation criterion. Error small compared with the fixed phase separation proves the stated conclusion by the triangle inequality for the rigid-motion distance. A translate by an integer number of periods fits in any sufficiently long final half interval. Initial accuracy can depend on $t_0$. The bound on the box cannot.

P45 asserts smooth *difference*. The actual total launch in P345 generally fails to be smooth at the vacuum boundary (including $1<k\le2$). Adding a smooth function cannot remove this. To obtain the abstract's smooth total datum separately, trim the star by $f_0\,\chi(f_0/\delta)$ with a smooth monotone cutoff zero below 1 and one above 2. It converges in $C^1$ since $\sup_{f_0\le 2\delta}|\nabla f_0|\to0$. Mollify within the positivity margin if needed. The positive superlevel core is connected by the polytrope formula, a positive ball kernel preserves connectedness, and the bridge meets a fixed interior point. Its support follows confined reference trajectories. This variant does not have smooth difference in general. The corollary as printed survives.

## 7. N19–64. Energy matching, confinement and a false inference

**Counterexample to the all-$s$ setup.** A fixed finite box cannot carry positive mass $M$ at density cap $\|f\|_\infty/(1+s)$ for all $s$. In fact $M\le(4\pi/3)^2\varrho^6\|f\|_\infty/(1+s)$ is necessary. Thus N39–46 do not define a finite minimum on the whole half-line. There is no fixed-box $e(s)\to0$ theorem here. The following finite-interval argument suffices.

By velocity splitting $\|\rho\|_{5/3}\le C\|g\|_\infty^{2/5}T^{3/5}$, then Sobolev duality and interpolation give $D(g)=\|\nabla U_g\|_2^2/(8\pi)\le C\|g\|_\infty^{1/3}M^{7/6}T^{1/2}$. Complete the square. Pick $\bar s$ so the resulting lower bound exceeds $-h/2$ for $s\ge\bar s$. Work only through $\bar s+1$. The trial $(1+s)^{-1}f(r,w/(1+s),L)$ has precisely the required rearrangements and fits a sufficiently large common box (only the radial velocity expands). Equivalently the available area in each relevant fiber exceeds the diluted support length. Include the clearance below in the initial choice of box.

Layer-cake characterization by integrated decreasing rearrangements shows nesting. Support, nonnegativity, spherical symmetry and the cap are weak-* closed. Test the fiber masses and positive-part inequalities by bounded nonnegative functions of $L$ with weight $L\,dL$. The positive-part integral is weak-* lower semicontinuous by dualizing against measurable multipliers between zero and one. Rational thresholds and continuity recover simultaneous a.e. fiber constraints. The box gives compactness and subsequences. Kinetic energy is weak-* continuous and the quadratic kernel on bounded spatial support can be approximated in $L^1$ by finite sums of product functions against uniformly bounded densities. Hence the minimum exists.

$H(g)-H(g_s)=\int E_s(g-g_s)-D(g-g_s)$ implies linear minimization at the minimizer even though minimization is of a concave functional. Form the candidate $f_s^*(a_s,L)$ by rank in the box. It is jointly measurable by the sublevel formula and generalized inverse, and ranks are uniform in area since energy levels have measure zero by slicing in $w$. It simultaneously saturates the maximum mass allowed below each energy level by majorization. Integration over levels proves linear optimality. Any other minimizer has equality at almost all levels, hence all by continuity, separately for a.e. $L$. Its conditional mean given energy equals the ranked function. Its squared norm is bounded above by that of the ranked function by majorization, forcing equality and zero conditional variance. This avoids a measurable-selection loophole.

For negative minimum $\le-h/2$, the kinetic bound and $L^{5/3}$ estimate imply bounded potential and central integral over $r<\delta$ bounded by $C\delta^{1/5}$. Newton gives $-U(0)\ge2D/M\ge h/M$. Outside $2M^2/h$ the central integral is at most $h/(2M)$, leaving a common positive interior mass $m_*$. For all relevant $L\le L_{\max}$ choose $R$ above that radius and $2L_{\max}^2/m_*$. On

$$
 R<r<m_*/(4\delta'),\qquad |w|<\sqrt{m_*/(2r)}
$$

we have $E_s<-\delta'$ and the area grows as $(\delta')^{-1/2}$. Choose $\delta'>0$ so this exceeds the uniform fiber support lengths. Any point with $E_s\le-\delta'$ has $r\le M/\delta'$ and bounded speed by $-U\le C$. Choose the box with strict slack for all of this, using only input constants. The rank calculation then puts all occupied points inside this energy cutoff. No excluded low energy points outside the box exist, so the sorted formula extends by zero and is stationary under the global field.

Increasing $s$ gives a nondecreasing minimum. Left continuity follows from nested compactness and convergence of the caps on integrated rearrangements (equivalently positive-part integrals). For right continuity at negative levels use radial velocity stretch by $\lambda=(1+s')/(1+s)$, which preserves density, multiplies $T$ by $\lambda^2$, and fits by clearance. This proves the crossing at $-h$ even if it occurs at zero. For an *unboxed* infimum over compact competitors without fixed radius, an upper bound approaching zero comes from $g_\lambda(r,w,L)=f(r/\lambda,w,L)/\lambda$ followed if desired by the canonical dilation $(r,w)\mapsto(b r,w/b)$ as $b\to\infty$ with $\lambda=1+s$. The dilation preserves each rearrangement and sends energy to zero. The lower bound tends to zero too.

Uniform bounds for the constructed $g_n$ follow since $H(f_n)\to H(f_0)<0$ and the input constants are common. The sharp interpolation optimizer characterization in [Lemou–Méhats–Raphaël, Prop. 1.1, (1.14)–(1.17)](https://mehats.pages.math.cnrs.fr/pdf/vplin.pdf#page=4) applies with $N=3,\alpha=2,q=1+1/k>9/7$. At fixed mass and $L^q$ cap it yields $D\le C_0\sqrt T$, saturated by $f_0$ with $D_0=2T_0$ by virial. Thus $H\ge T-2\sqrt{T_0 T}\ge -T_0$ with equality fixing $T$, the cap and the optimizer. Mass, $L^q$ norm and $T$ fix the three positive scaling parameters (amplitude by the first two, velocity scale by $T$, then length), leaving only translation. The spherical weak-* limit is $f_0$, then norm convergence and uniform convexity give strong $L^q$ and $L^1$ convergence. This applies to the specified construction. A weak limit as in N25 needs tightness or common compact confinement and a topology retaining the masses.

**N63 is false literally.** A nonzero continuous linear test separates unequal $f,g$. For example take a small bounded odd radial-velocity bias multiplied by a compact isotropic star, $f=(1+\delta w)f_0$ on its support. Mass density and kinetic energy are unchanged, $H<0$, but the $w$ moment (cut off on a common box) distinguishes it from every $G(E,L)$. The positive-part integrals can also change under strict dilution. Weak continuity alone does not imply invariance, and a discontinuous function of the exact invariants need not pass to a weak limit.

A stronger correct substitute is available without invoking fiberwise Ryff selection. For the sorted output $g$ at $\lambda=1+s_*$ use the normalized phase angle on each bound radial orbit (time from pericentre, two velocity signs). Away from null sets conditional phase area at fixed $E,L$ is uniform in angle by $dw=dE/|w|$ on each branch. Define $u_j=\lambda g\,1_{\{\{j\theta/(2\pi)\}<1/\lambda\}}$. The fiber superlevel measures are exactly those of $f$, and $u_j\rightharpoonup^*g$ by angular averaging. The integral of $E_g(u_j-g)$ is zero, hence $H(u_j)=H(g)-D(u_j-g)\le H(g)$ and tends to it. Apply $(x,v)\mapsto(b_j x,v/b_j)$, preserving the rearrangements at each $L$, to obtain exact energy $H(g)$ with $b_j\to1$. Indeed the energy as a function of $b$ is $T_j/b^2-D_j/b$, converging to a function with strict minimum at 1 by virial for $g$. Choose a root on the right tending to 1. This supplies common compact weak-* approximants with the exact invariants. A weakly continuous functional **constant on this invariant class** agrees at $f,g$. There is no reachability claim for one solution or assurance of containment in an arbitrarily prescribed smaller box.

## 8. N66–116. Fixed action distribution

Interpret the ansatz on bound phase points, with zero outside occupied support. Use a fixed slightly larger ball containing both the star and $B$. The potentials and derivatives are close from compact $C^1$ control and Newton's formula. On this ball $U_A'\gtrsim r$ near zero, bounded below away from zero on remaining compact radial intervals. The effective potential has one minimum since $r m_A(r)$ is strictly increasing for $r>0$ (also true under sufficiently small signed errors on the fixed box). Exterior mass is positive. A bound occupied orbit at $L>0$ is confined to the box since its value is constant on the entire energy curve, and apocentres on nonzero orbits cannot escape. In particular orbits near escape at bounded $L$ give zero: evaluate at a large fixed radius beyond the box with negative effective potential uniformly for these $L$. Thus extension by zero across $E=0$ contributes no moving jump. For $w\ne0,L>0$ the turning points of a bound orbit are simple. Differentiating the action integral gives its energy derivative (period divided by $2\pi$) and the potential variation (minus this derivative times the time average). This proves the displayed chain rule. It is not enough to cite pointwise differentiation alone for the Poisson equation.

**Repair of the differentiation step.** $\psi=\partial_AU_A$ has finite continuous-in-$A$ gradient norm by the fixed exterior Coulomb tail. The radial Cauchy estimate and orbit speed bound give N95. At fixed $L$, derivatives in $r$ include the tangential velocity derivative times $-L/r^2$, bounded by $C/r$ on the box. Subtract the two radial identities, using bounded $f_0'$ and close forces, and also the $w$ identities, to get N100. A convenient uniformly integrable-in-the-integral estimate, with $b=|w|>0$, $a=U_A'(r)$, is

$$
 \int_0^\infty \frac{dL}{r(b+|a-L^2/r^3|)}
 =\frac{\sqrt r}{2}\int_0^\infty\frac{y^{-1/2}\,dy}{b+|a-y|}
 \le C\sqrt{r/b}.
$$

Scale $y$ by $b$. For $a/b>2$ split below half, within a factor two and above twice the center. The middle costs at most $C\log(2+a/b)/\sqrt{a/b}$ and the tails are bounded. For small center the bound is direct. The logarithmic estimate in N104 also follows by retaining the middle estimate and using $a\gtrsim r$ on the bounded interval. Thus $\partial_E f_A$ has a uniform $L^1(dr\,dw\,dL)$ bound on the relevant box. The parameter derivative of $f_A$ is integrable in the product with $dA\,dx\,dv$ by the chain rule and bounded $\psi$. For almost every fixed point it is the derivative of a $C^1$ curve by the ansatz away from null circular/radial sets and the escape collar. Integrate in $A$ against a test function and apply Fubini. This justifies differentiated Poisson for **a.e.** $A$, sufficient by continuity of $U_A$ and its derivative. Pair with $\psi$ by cutoff at infinity, disintegrate in orbit time, and subtract the mean since $\partial_E f_A$ is constant on each orbit. This gives N85 with the printed sign.

**Independent radial Antonov proof.** Let $B_0=-f_0'(E)$ and $X$ be static radial transport. On each regular occupied orbit solve $Xh=\psi-\bar\psi$ by integrating from pericentre. The primitive is odd in $w$ and vanishes at both turns by time reversal. Put $u=rw$. Then $X^2u=-(4\pi\rho_0+U_0'/r)u$. Expanding $h=u(h/u)$ and integrating by parts on each half orbit gives

$$
 I=\iint B_0|Xh|^2\ge\iint B_0(4\pi\rho_0+U_0'/r)h^2
 \ge (16\pi/3)\iint B_0\rho_0 h^2 .
$$

The discarded square is $u^2|X(h/u)|^2$. Both numerator and denominator vanish to at least first and exactly first order respectively at simple turns. The final inequality uses decreasing density. Orbitwise integration first avoids degenerate-orbit boundary terms. Also $I=-\iint B_0 h w\psi'$ and $\int B_0 w^2\,dv=\rho_0$ by velocity integration by parts. Cauchy gives $I^2\le (\iint B_0\rho_0 h^2)N^2$, hence $I\le 3N^2/(16\pi)$, proving N89 with $c_0=1/(16\pi)$ in this normalization. An alternate input, [LMR, Prop. 3.6 and (3.29)](https://arxiv.org/pdf/1007.4095#page=20), uses energy-only projection. Conditioning also on $L$ only decreases squared error. The radial proof avoids any need to assert an exact nonradial kernel for the orbit-average variant.

The coefficient difference contributes $O(\varepsilon_0)N^2$ by N95 and the integral bound. In the $f_0'$ term all orbits are uniformly separated from escape. Normalize a contradicting sequence by $N=1$ and zero at infinity. Radial Cauchy gives local compactness off zero. For a.e. fixed point the two simple turning radii and periods converge by transverse flow crossings or factoring the square-root endpoints. Pericentres are bounded below at fixed positive $L$. Thus the averages have the same limit and $C|f_0'|/L$ is integrable. The resulting $o(1)N^2$ error is absorbed in the explicit gap. Hence $\partial_A U_A=0$ a.e., then everywhere, and the common $G$ fixes $f_A$ by continuity. N67 is a heuristic only. Slow field change by itself has not proved adiabatic invariance over unlimited times or the existence of this differentiable path.

## 9. Additional adversarial checks and precise replacements

### Vacuum defeats the literal extension at P42

A proof failure at $M=0$ would by itself say little. There is a direct obstruction. Suppose a nonzero nonnegative solution transported by its field is supported for all time in $|x|\le R,\ |v|\le V_B$. Write $F=\sup_t\|f(t)\|_\infty$, and let $V>0$ be the actual supremum of speeds on its positive set. Along any occupied trajectory the acceleration is bounded by

$$
 A\le \tfrac{4\pi}3 V^3 F\int_{|z|\le 2R}|z|^{-2}\,dz
   =\tfrac{32\pi^2}{3} R V^3 F .
$$

Project the displacement over a time $h$ onto the initial velocity direction. It is at least $h|v|-Ah^2/2$ and at most $2R$. At $h=|v|/A$ this gives $|v|^2\le4RA$ (if $A=0$ confinement already forces zero speed). Take the supremum and cancel $V^2$. Then

$$
 F\ge \frac{3}{128\pi^2 R^2 V}\ge\frac{3}{128\pi^2 R^2 V_B}>0 .
$$

The zero function is a compact spherical $C^1$ equilibrium in the broad sense. Smallness about it in one fixed box is impossible even without periodicity for any nonzero globally confined solution of this kind. The repair is to state P42 for **nontrivial** equilibria. For those equilibria the shell sees only $M>0$ and the exterior radius. The “two components” description at P54 presumes a connected star and is not part of the generalization.

### What can actually be proved about P350

The two inversions in the linearized angle equation suggest a size. An implicit function theorem at fixed $w$ cannot by itself supply a uniform nonlinear radius. The following argument establishes a useful uniform **upper bound** in the local regime of P126 and P337–338, even without imposing $|a|\le w^2$ by hand.

Use the action-angle chart $(\theta,J)$ of the *static* force at $\kappa_a$, with radial position $R_\kappa(\theta,J,L)$ and frequency $\Omega_\kappa(J,L)$. Its coefficients in the occupied annulus are uniformly smooth to each fixed order by Lemma 8 and the return construction. Let $Z=e+v_a$, and write $J_i,\Theta_i$ for the coordinates of the perturbed embedding at frequency $\Omega_i$. The perturbing Hamiltonian is $a\int^r Z(\varphi,s)\,ds$. Therefore

$$
 D_i J_i=-a Z(\varphi,Q_i)\partial_\theta R_{\kappa_a}(\Theta_i,J_i,L),
 \qquad
 \mathrm i\delta_i\widehat J_i(1,-1)=-a H_i,\qquad \delta_i=\Omega_i-\omega ,
$$

where $\mathrm i$ denotes the imaginary unit and $H_i$ is the $(1,-1)$ coefficient of the product after $-a$. Pick retained frequencies with $\delta_1\in[w,5w/4]$ and $\delta_2\in[7w/4,2w]$. P74 permits both since the deleted length is $O(w^2)$.

Work with the $L^2(\hat\beta\,dL)$ norm. Both $H_i$ are close to the **same** $b(L)=\mathrm i\,a_1^0(z_*;L)/2$. At the reference embedding this is precisely the coefficient of $\cos\varphi\,\partial_\psi V(Q^0)$. To see uniformity, P282 and the crossing imply

$$
 A_1(z_*)\ge\ell_1(1-\mu)/(1+\mu).
$$

The simple gap makes $z_*$ close in weighted $L^2$, up to sign, to the fixed leading unit eigenvector of $A_1$ as the error $\mu$ is made small. Approximate that vector once by a smooth function. The two approximation errors in the coefficients are bounded by the uniform pullback (3.1) and bounded first derivatives of the chart. For the smooth approximation use ordinary uniform closeness of the embeddings and charts, then take $\|v_a\|_{C^0}$ small. Thus no uniform bound on high derivatives of $z_*$ has been smuggled in. We may arrange $\|H_i-b\|\le\|b\|/20$ with $\|b\|\ge c>0$ by choosing the spectral error, chart tolerance and branch neighborhood sufficiently small in that order.

Since $1/\delta_1-1/\delta_2\ge(4/5-4/7)/w$, it follows that $\|H_1/\delta_1-H_2/\delta_2\|\ge c'/w$. The uniform frequency Lipschitz estimate on $K$ bounds $\|\widehat J_1-\widehat J_2\|\le Cw$ in the same chart. Hence **$|a|\le Cw^2$** on this restricted local branch. With arbitrarily small Lipschitz departure from the static embedding, the constant for the nonzero Fourier coefficient can be made small too. At the linear level $D(\Theta-\psi)=\Omega_\kappa(J,L)-\Omega+aZ R_J$ gives the second inverse. At $a=0$ the resonant angle derivative has a leading term of norm comparable to $\delta^{-2}$ from $\Omega_J\partial_a J$ and an $O(\delta^{-1})$ term from the direct force. This is an averaged-in-$L$ infinitesimal statement. A pointwise two-sided nonlinear statement for all $L$ is unnecessary.

For fixed small $\Delta$, the common filled interior at a maximizer of $\beta$ gives $\|S\|_\infty=\kappa_a\max\beta\,|\mathcal D|\gtrsim\kappa_a$. Restrict to $\kappa_a\in[\kappa_*/2,2\kappa_*]$ by continuity. Then $\|S\|_{W^{1,\infty}}\le\varepsilon$ implies $\log(\Delta/w)\gtrsim1/\varepsilon$. As the outer field is time independent, the force variation in spatial $L^2$ is bounded by $C|a|$ using the normalization of $z_*$ and the small remainder. The quotient distance is no larger. Consequently the local regime gives an exponential upper bound. The existence proof never supplies a matching lower bound or an optimal rate. For every fixed $w$, arbitrarily small nonzero $a$ are permitted.

### Additional details for P54, P345 and the numerical labels

On the occupied annulus at fixed $L$ and phase, the invariant boundaries are ordered graphs over the common angle. Their frequency-to-height map is bi-Lipschitz on $\mathcal D$. Its image on any radial transversal has empty interior since $\mathcal D$ has no interval and the map extends by strictly monotone chords. Thus the locally constant regions are dense there. A continuous phase gradient at fixed $L$ would vanish everywhere, contradicting the two different plateaux for $\beta(L)>0$. In contrast the fixed star itself need not be locally constant. The period-map observation concerns the reduced $(r,p)$ gradient by differentiation of $f=f\circ\Theta^j$.

For global existence in the corollary, [Batt, Theorem 3 and (A1)′](https://www.sciencedirect.com/science/article/pii/0022039677900493/pdf) applies. In particular for compactly supported $C^1$ data the integral of the difference after two measure-preserving maps is bounded by twice the measure of the support times the Lipschitz constant times their sup distance. This checks the extra integrability condition. The crossing in (5.3) concerns a field eigenvector with prescribed radial norm. The numerical amplitudes in the supplied solvers normalize a *torus displacement*. They cannot calibrate the parameter $a$ of (6.1).

### N34 without a uniform output box

Even if “corresponding” permits arbitrary states satisfying (a)–(c), output tightness need not be assumed. The uniform cap, masses and bounded energies give bounded kinetic energies by (1), hence the densities are uniformly bounded in $L^{5/3}$. For any weak-* subsequence limit on the whole space, use velocity truncation with mass tail $\le 2T/V^2$ to get convergence of enclosed masses at each fixed radius. For radial data,

$$
 D(g_n)=\tfrac12\int_0^\infty m_n(r)^2 r^{-2}\,dr .
$$

The common bounds $m_n(r)\le C\min(r^{6/5},1)$ yield convergence of $D$. Lower semicontinuity gives $H(\hat g)\le H(f_0)<0$, and mass and $L^q$ norm are at most the original limits. In the sharp inequality of §7 the mass exponent $3/2-q/[3(q-1)]$ and the $L^q$ norm exponent $q/[3(q-1)]$ are both strictly positive for $q>9/7$. Thus equality is forced throughout, including no lost mass. The same uniqueness and uniform convexity prove strong $L^q$ convergence. Local $L^1$ convergence and recovery of total mass imply global $L^1$ convergence.

### One counterexample to both parts of N63

Take $f(r,w,L)=f_0(r,w-d r,L)$ for a small nonzero $d$. This is the Cartesian change $v\mapsto v-dx$, which preserves fiber rearrangements and spatial density. The energy is $H(f_0)+(d^2/2)\int |x|^2 f_0$, still negative. The first moment $\int x\cdot v\,f$ is nonzero, while every $G(E,L)$ has zero such moment. Use a compact cutoff equal to one on the inputs and output for weak continuity. Further, $e(0)\le H(f_0)<H(f)$ and right continuity imply $s_*>0$. The constructed sorted $g$ has $\int g^2=\int f^2/(1+s_*)$. This invariant of exact rearrangements also separates the two states. The conjunction of weak continuity **and** constancy on the class, or the direct weak-closure formulation of §7, is the correct inference. Neither an a priori smaller support box nor dynamical accessibility follows.

### Boundaries of the second proposition

The orbit weight in (3) is constant on each energy surface for the reference polytrope. Conditional expectation onto $(E,L)$ therefore reduces the error compared with conditioning on energy only. The gap needed here is purely radial. There is no need to identify the full nullspace for a differently projected nonradial operator. At N108 restrict the period convergence statement to almost every point on the support of $f'_0$. Unbound particles elsewhere have no radial period. At N67 even a perturbation of the form $t^{-1}\cos(\Omega t)$ has vanishing time derivative while its product with $\cos(\Omega t)$ has a logarithmically divergent time integral. This elementary resonant forcing test is not a Vlasov–Poisson counterexample. It shows why small time derivatives alone supply no adiabatic theorem.

## 10. Independent tests and falsification controls

All programs, full outputs, and the frozen copy are under [scratch](scratch/). The independent tests use Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3 and SymPy 1.14.0. The floating-point calculations are diagnostic. They carry no part of the infinite-dimensional existence proof.

### A genuine infinite Diophantine set

[divisors.py](scratch/divisors.py) · [record](scratch/divisors.log)

Set $\omega=1$, $I=[1.05,1.4]$, $\gamma=1/400$. Use a single continued fraction with initial partial quotients $[1;4,2,\ldots]$ and then append $\lfloor\sqrt{q_j}\rfloor$ at each denominator $q_j$. Consecutive convergent denominators satisfy $q_j+q_{j+1}\le5q_j^{3/2}$. Best approximation of the second kind and the convergent lower bound give $|x_*-p/q|\ge(1/5)q^{-5/2}$ for every rational. Thus the fixed control frequency $x_*\simeq1.2256128007$ is in the infinite set. Along the convergents $m=q_j$, $|mx_*-p_j|^{-1}\asymp m^{3/2}$.

Take one mode $(m,-p_j)$, $Z=(1-m|x-p_j/m|)_+$. Its integrated squared gradient $m^2\|Z\|^2+\|Z'\|^2$ is $8m/3$. Write $d=\gamma m^{-5/2}$. The upper enclosure integrates the multiplier squared times $Z^2$ from $d$ to $1/m$ on each side. For the lower one retain only the band $d\le |x-p_j/m|\le Kd$, $K=12$. The fixed-frequency bound and $|x_*-p_j/m|\le2m^{-5/2}$ exclude other holes with $q<m/4$. For $m/4\le q<Q=\lfloor1/(2mKd)\rfloor$, rational separation $1/(mq)$ excludes distinct centers, and repeated centers have no larger holes. In each remaining dyadic block $[R,2R)$ distinct centers are separated by $1/(4R^2)$. Removed length in that band is at most

$$
 2\gamma R^{-5/2}\{1+8R^2(Kd+\gamma R^{-5/2})\}.
$$

Sum the geometric series and charge this length at worst weight $d^{-2}$. This bounds the full infinite complement. No finite rational sieve is being passed off as membership. The program evaluates these inequalities in ordinary arithmetic, without outward rounding.

| Denominator | Averaged norm ratio, lower to upper | Fixed-frequency norm ratio |
|---:|---:|---:|
| 9 | 84.23 to 89.92 | 32.77 |
| 164 | 758.1 to 793.8 | 2,003 |
| 88,120 | 84,813 to 88,586 | $2.61\,10^7$ |
| 133,218,833,653 | $3.66\,10^9$ to $3.82\,10^9$ | $4.86\,10^{16}$ |

Last-four-scale log slopes of the two enclosure endpoints were **0.750016, 0.750000**. The fixed-point control gave **1.500658** relative to the spatial derivative. A plateau supported on the scale of $d$ recovers a lower bound of order $m^{3/2}$ if the frequency derivative is omitted. These are tests of Lemma 6 on general input, with sharp power behavior. They do not prove sharpness on the more restrictive range $W=V\circ K$.

### An exact moving test orbit and its derivative

[response.py](scratch/response.py) · [record](scratch/response.log)

Use a Kepler ellipse at fixed $\Omega,L$ with central mass $M(x)=1+0.21(x-0.037)$, translate its radius by $x\cos\varphi$ and its momentum by $-x\sin\varphi$ at $\omega=1$. For $F_M(r)=L^2/r^3-M/r^2$, the required external field is $F_1(r)-F_{M(x)}(r-x\cos\varphi)+x\cos\varphi$. This manufactures an exact one-$L$ motion with nonzero action derivative. Test the area against a Gaussian-smoothed radial step, evaluating (3.5) with its matching smooth delta. The symbolic test checks trace, determinant decomposition and both residual terms independently of the numerics.

* The $257^2$ Fourier computation gave orbit residual $1.42\,10^{-13}$, mean twist $-3.41215$, and mean normal displacement $0.13556614$, matching $dJ/dx$. The rms transport residual was $2.38\,10^{-14}$.
* With centered differences of steps $10^{-3},10^{-4},10^{-5}$, max area derivative errors were $5.99\,10^{-7},5.98\,10^{-9},1.11\,10^{-10}$. Dropping the mean term gave **0.343**.
* The continuity residual was $1.25\,10^{-13}$. Reversing the flux sign gave **1.99**.

### Higher harmonics

[spectrum.py](scratch/spectrum.py) · [record](scratch/spectrum.log)

Use unit Kepler parameters, 40 angular momentum nodes in $(0.73,0.95)$ with a smooth normalized weight, invert $r=1-e\cos E$ on the upper half orbit and use $\psi=E-e\sin E$. The columns of the weighted transform contain the conversion $1/r$ to the radial norm. At 2,400 radial nodes $\ell_1=0.05432565$, the next ratio was $0.02430$, and the largest ratio among $2\le n\le100$ was $0.338776$ at $n=2$. No pointwise violation was seen. Removing the $1/n$ in (5.1) produced a ratio **1.3551** and a pointwise violation. The 400 and 1,000 node runs give the same ordering. In a separate 17-mode frozen-coefficient calculation on the full interval, at the predicted leading critical value the first response went from 1.00335 to 1.00043 for $\nu=4$ to 32. This checks the logarithmic normalization only. The analytic tail estimate in §4 is what excludes every higher harmonic in the actual problem.

### A direct breathing calculation with a separate gravity implementation

[coarse code](scratch/contour.py) · [coarse output](scratch/contour.log) · [refined code](scratch/contour_refined.py) · [refined output](scratch/contour_refined.log)

I prescribed $L=0.93$, $\Omega/\omega=1+\sqrt{2}/52$, $M=\omega=1$. I solved for the even radius samples and a shell weight by a dense nonlinear root solve with a prescribed cosine moment $0.021$. The gravitational term clips each polygon edge at the requested radius and integrates linear momentum along the clipped segment. The normalization area is the fixed unperturbed Kepler area. After solving I evolved material markers in physical time by DOP853, comparing both $r,p$ with the predicted return including the advance of the material angle. This is a single boundary and a single angular momentum, with no claim about Lipschitz regularity.

| Angular and time nodes | Polygon refinement in the solve | Weight | Max nodal error | Relative-to-reference area spread | Three-period material error |
|---|---:|---:|---:|---:|---:|
| 43 by 17 | 1 | 0.027905 | $7.43\,10^{-13}$ | 0.00215 | 0.00915 at 96 markers |
| 43 by 17 | 5 | 0.034265 | $1.32\,10^{-13}$ | 0.0000955 | 0.000815 at 144 markers |
| 51 by 19 | 7 | 0.034508 | $1.74\,10^{-13}$ | 0.0000347 | 0.000437 at 216 markers |

The final mean-radius swing was 0.00415. The one-period error was 0.000162. With 70% and zero shell gravity the three-period errors were **0.616 and 0.868**. This metric follows labels and can show phase drift even when the sets are close. It differs from the packaged directed distance. The substantial change in weight under refinement illustrates why a tiny discrete residual is insufficient.

### An independent dilution sweep

[dilution.py](scratch/dilution.py) · [record](scratch/dilution.log)

I used constant-height rectangular waterbags at four sampled angular momenta, with continuous radial-velocity integration. At each iteration solve for each energy cutoff by its prescribed area, then update the common Newton potential. For 1,280 radial cells the launch energy was $-0.211450$. At $\lambda=1+s=1,1.5,2,3,4$ the sorted energies were $-0.25754,-0.20020,-0.16117,-0.11209,-0.08311$. The crossing was at $\lambda=1.384406$ versus $1.384350$ at 640 cells, mass one, largest sampled radius 2.094, largest speed 0.836 and highest occupied cutoff $-0.438$. At $\lambda=100$ even the full rectangular area at $r\le16,\ |w|\le3$ supplies only **0.7895** of required capacity. The sorting iteration is a stationarity diagnostic. Descent of a concave function does not certify a global minimum.

## 11. Post-blind replay, external checks on the discretization and comparison

I inspected all six Python files before execution. The [replay wrapper](scratch/replay.sh) runs the unmodified programs with working directory `scratch/snapshot/verify`, bytecode disabled, temporary paths local and numerical libraries limited to one thread per run. Commands from `scratch` were

```sh
sh replay.sh breathing_first.py 6 33 13 .002 .005 .01 .02 .03
sh replay.sh breathing_stack.py 3 25 9
sh replay.sh breathing_time.py
sh replay.sh breathing_first.py 4 25 9 .002 .005 .01 .02 .03
sh replay.sh derivative_formula.py
sh replay.sh same_energy_state.py
sh replay.sh breathing_shell.py
```

[Replay outputs and exit codes](scratch/replay/) · [line comparison](scratch/comparison.log) · [comparison code](scratch/compare_replay.py). All seven invocations exited zero. Ignoring trailing elapsed times, the only differences over six archived logs were two residuals in the first derivative-test line, $4\,10^{-13}$ here versus $3\,10^{-13}$ archived. The library `breathing_shell.py` defines the solver and is also exercised by the three breathing drivers.

| Supplied test | Reproduction and adversarial reading |
|---|---|
| [First grid](scratch/replay/b1.log) | $\kappa_*=0.03313579$. At amplitude 0.020 the last reported residual was $4\,10^{-14}$ and at 0.030 it was $5\,10^{-14}$. See below for the continuous residual. |
| [Second grid](scratch/replay/b2.log) | $\kappa_*=0.03269625$, about 1.3% different from the first grid. The 0.020 endpoint reported $7\,10^{-13}$. At 0.030 the last recorded residual was $10^{-10}$, above the nominal tolerance. The solver records the residual before each update, so at an iteration cap it need not be the returned array’s residual. The sign of the finite-amplitude shift at 0.030 changes between the two archived grids. This does not test (5.3), which differentiates the linear response along the static branch. |
| [Three-frequency stack](scratch/replay/breathing_stack.log) | $\kappa_*=0.0404716$. At 0.004 the final residual was $6\,10^{-14}$, reported displacement 0.0167 and outer gap 0.0172. The code compares sampled maxima of $r$, insufficient to prove nested curves in $(r,p)$. |
| [Time integration](scratch/replay/breathing_time.log) | Period 40 gave $4.3\,10^{-4}$ versus $4.0\,10^{-2}$ and $1.2\,10^{-1}$ in the controls. This is a directed marker-to-reference-polygon estimate at five sampled return times. The routine checks the two segments adjacent to the closest vertex and enforces monotone radial branches in the field calculation. It does not bound the symmetric Hausdorff error at all times. The quoted 0.050 is a labelwise displacement from equilibrium. |
| [Derivative](scratch/replay/derivative_formula.log) | Area and continuity relative errors $2.3\,10^{-4}$ and $1.3\,10^{-3}$, missing mean 1.1, reversed mean 2.2, wrong divisor 0.31. The frame parallelism defect is 0.005 even with tiny nodal torus residuals. Random comparison maximum 0.636. Read the denominator as the magnitude of the first coefficient. |
| [Energy matching](scratch/replay/same_energy_state.log) | Positive-part comparison passed on sampled fibers, $s_*=0.0046,0.0012,0.0003$. The largest printed energy mismatch was $1.5\,10^{-7}$. The wrong order makes energy positive. The printed radius test is defective. |

### What the breathing logs do and do not measure

[Polygon re-evaluation](scratch/check_offgrid.py) · [output](scratch/check_offgrid.log) · [independent primitive](scratch/check_area.py) · [output](scratch/check_area.log)

For grid 4 by 25 by 9 at amplitude 0.020 I recovered the radii through the driver. I kept the same Fourier interpolant and obtained $P=DQ$, acceleration $D^2Q$ directly. I then evaluated the gravitational integral in two ways. The first clips every edge of a polygon at each query radius, increasing to 1,920 markers. The other solves both crossings on the monotone arcs, forms the **full doubled-bandwidth** Fourier convolution of $P$ and $Q_\psi$, and integrates that trigonometric polynomial between the crossings. It evaluates the full area outside the radial range on the right and zero on the left. Both calculations retain the printed weights and use no parity projection in the residual.

| Test of the same interpolant | Max acceleration residual |
|---|---:|
| Supplied force routine at original nodes, unprojected | $6.94\,10^{-14}$ |
| Full Fourier primitive at original nodes | $8.88\,10^{-6}$ |
| Polygon at 50 by 18 shifted angle points per angular momentum | $6.978\,10^{-3}$ |
| Full primitive on the same shifted grid | $6.978\,10^{-3}$ |

The last rms error is $1.20\,10^{-3}$. The polygon and full primitive differ by at most $5.35\,10^{-6}$ in the sampled unscaled cumulative integral. In `breathing_shell.py:25–50` the pointwise product is transformed on the original grid and areas are interpolated again. The tiny number printed by the solver measures the finite collocation equations. P352's wording about exact gravity should distinguish the intended Newton law from evaluation accuracy. There is no contradiction with a proof that uses no numerical premise.

The normalization at `breathing_first.py:7–8` and the mass language in NOTES.md require correction. The weights at `breathing_shell.py:12` divide by the original Kepler areas. For a perturbed curve, write $U(r)=\sum_j c_j A_j(r)$. The physical shell mass is $\kappa U(\infty)$, and its fraction enclosed at one is $U(1)/U(\infty)$. The script reports $U(1)$ alone. On the original phases $U(\infty)\simeq1.70103$ and the mass is about **0.05558** for $\kappa=0.03267472$. The true fraction is roughly **0.522–0.530**, while the driver reports 0.88745–0.90067. This affects the interpretation of the diagnostic only.

### The box and velocity resolution in the dilution code

[Instrumented rerun](scratch/check_radius.py) · [output](scratch/check_radius.log)

`same_energy_state.py:38` compares the cumulative mass against $1-10^{-9}$ and takes the last cell below that value. The three actual masses are about 0.99991136, 0.99997795, 0.99999450. Thus every radial cell passes that test, giving the outer grid radius 1.896. Search instead for the **first** cell reaching $(1-10^{-9})\sum m_i$. All three give 0.98886 on this grid. The endpoint velocity samples still have positive density (maxima near 0.31). Hence this grid cannot verify absence of artificial velocity truncation. The analytic sublevel construction in §7 provides that guarantee.

### Internal review comparison

The [internal record](scratch/snapshot/periodic/REVIEW_LOG.md) distinguishes earlier versions. A1 concerned a cited theorem replaced in this version by the direct Hamilton argument. That earlier citation gap is not a defect in the pinned proof. I independently agree with the repairs concerning common signs across gaps, fixed-harmonic compactness, the signed-crossing cancellation, and dependence on $\varepsilon$ in the corollary. D3's composition estimate benefits from the explicit derivative budget in §1. I would qualify C4 with §9. None of the internal numerical summaries establishes a two-sided amplitude law. The exact role of the bridge, fixed-box capacity, N63 counterexample, differentiation under the velocity integral, and off-grid diagnostics deserve explicit treatment.

[STATUS.md](scratch/snapshot/STATUS.md) correctly keeps the single-launch $C^1$ question open. The infinite-dilution assertion in [NOTES.md](scratch/snapshot/NOTES.md) needs the distinction in §7, and its unsigned first-mode shorthand needs a magnitude. The statement that a slow field must have integrable errors is unsupported. The supplied corrections concerning the earlier package refer to a separate manuscript and did not enter this review. I did not rely on or reproduce unpublished internal-agent experiments.

## 12. Frozen-package integrity

Original source directory  
`/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/fable_existence/phase2/`

At entry and after all analytical and numerical work I ran the following in that **original** directory. The independently pinned hashes agreed on both occasions. The manifest check returned 24 of 24 on both occasions. [Start transcript](scratch/start.sha256.log) · [End transcript](scratch/end.sha256.log) · [Pinned manifest in the snapshot](scratch/snapshot/PACKAGE.sha256).

```sh
shasum -a 256 PACKAGE.sha256 periodic/main.tex periodic/main.pdf note/main.tex note/main.pdf
shasum -a 256 -c PACKAGE.sha256
```

| External pin | SHA-256 at both checks | Start | End |
|---|---|---|---|
| `PACKAGE.sha256` | `a093b960fa04116dfad063ebbfb567acde78b34a1df6b6c4cd3373636e55df0e` | Match | Match |
| `periodic/main.tex` | `5ffd33e6918aee108f7a287439f9a8f654c4eeac0bf1d33c11f1cbbb8583e9b5` | Match | Match |
| `periodic/main.pdf` | `1e830f4f86ae9c50dee831d86de31ae39f7263c7c7aed2cec59fa993e7b6afa2` | Match | Match |
| `note/main.tex` | `3887d24b81d93159adaa8001840fc4335ff4fc9a150da981d8342ad95552f08e` | Match | Match |
| `note/main.pdf` | `5f1ba96c648a6ec55773e27c38417d49858e61fb2c4b424982bb3d6307104905` | Match | Match |

The following separate rows record all manifest entries. The last column recomputes the digest in the disposable snapshot after replay.

| Manifest path | Source start | Source end | Snapshot end |
|---|---|---|---|
| `NOTES.md` | OK | OK | OK |
| `STATUS.md` | OK | OK | OK |
| `milestone.json` | OK | OK | OK |
| `note/main.pdf` | OK | OK | OK |
| `note/main.tex` | OK | OK | OK |
| `paper/main.pdf` | OK | OK | OK |
| `paper/main.tex` | OK | OK | OK |
| `periodic/REVIEW_LOG.md` | OK | OK | OK |
| `periodic/main.pdf` | OK | OK | OK |
| `periodic/main.tex` | OK | OK | OK |
| `periodic/main_v1_reviewed.tex` | OK | OK | OK |
| `verify/AUDIT_CORRECTIONS.md` | OK | OK | OK |
| `verify/b1.log` | OK | OK | OK |
| `verify/b2.log` | OK | OK | OK |
| `verify/breathing_first.py` | OK | OK | OK |
| `verify/breathing_shell.py` | OK | OK | OK |
| `verify/breathing_stack.log` | OK | OK | OK |
| `verify/breathing_stack.py` | OK | OK | OK |
| `verify/breathing_time.log` | OK | OK | OK |
| `verify/breathing_time.py` | OK | OK | OK |
| `verify/derivative_formula.log` | OK | OK | OK |
| `verify/derivative_formula.py` | OK | OK | OK |
| `verify/same_energy_state.log` | OK | OK | OK |
| `verify/same_energy_state.py` | OK | OK | OK |

The blind file still matches [its original digest](scratch/blind.sha256). All audit artifacts remain under the isolated directory.

## Referee conclusion

**I did not break the positive-mass Theorem 1.** The strongest version I would defend is the following. Fix a nonnegative, nonzero, compact spherical $C^1$ Vlasov–Poisson equilibrium. There are a period and a compact phase box, both fixed before choosing the tolerance. At each tolerance there exists a nonnegative spherical solution obtained by adding an exterior shell, uniformly small in $W^{1,\infty}$, transported by its $C^1$ force, exactly periodic with nonconstant force and with positive repeated distance between two phases modulo Euclidean motions. The star and shell remain separated. The extension to the zero equilibrium is false.

**Corollary 2 survives for the stated polytropes.** For each tolerance the positive lower force gap can be kept fixed as the final time increases, by changing the initial launch. The total datum is $C^1$ and the perturbation smooth. One may alternatively obtain a smooth total datum by the further approximation in §6. No simultaneous claim of these two smoothness properties is possible for a nonsmooth star.

**Both propositions survive as statements about equilibria.** The first yields a stationary, majorized state with the specified energy, with the stated convergence to a polytrope. The second gives rigidity of a differentiable curve with a common action law under the printed smallness and support assumptions. The first does not license arbitrary separation claims, and the second is conditional on the common action law. There is no proof here of relaxation or of a single globally confined recurrent connected $C^1$ launch.

**I recommend revision and a specialist check of the expanded proof.** I would insist first on the parameter estimates through Proposition 7 and their two distinct uses in the inverse. Next I would include the finite bridge cover, repair the note's admissible-set argument and weak-limit claim, and relabel the numerical observations. No computer-assisted existence assertion, priority finding, submission approval or external endorsement is implied.
