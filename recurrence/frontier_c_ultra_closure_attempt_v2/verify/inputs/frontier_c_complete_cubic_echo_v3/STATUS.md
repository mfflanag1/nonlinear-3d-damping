# Frontier C · Shot 8 v3

19 December 2026 · [Paper](paper/main.pdf) · [TeX](paper/main.tex) · [Handoff](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Contract](../angle_time/notes/CONTRACT.md)

**Rung 7 remains open.** This analytic draft contains three clarifications. Independent review of v3 is pending. The paper gives a nonzero fully dressed mixed response at \(3T\), field rigidity on differentiable arcs with several transfer regions, and a conditional passage exponent strictly below \(7/13\). The value of the complete coefficient for Shot 7's specific two oscillatory inputs remains unresolved.

## Shot 8 changes from v2 to v3

The [independent v2 report](../independent_audit_frontier_c_shot8_v2_20261218/REVIEW_FRONTIER_C_SHOT8_V2.md) passed all 41 results and found no false labeled equation among 132. The following changes address its three findings. The exponents, hypotheses and numbering are unchanged.

| Finding | v2 | v3 |
|---|---|---|
| LRG-1 · [Proposition 12](paper/main.tex#L1910) | The product count was implicit. | The two applications of (5.28) occur in separate terms. Costs for the square, a mixed product and the mask are \(\ell^6,\ell^{2+2+7/2},\ell^{4+7/2}\). All fit \(\ell^{15/2}\le\ell^8\) before summation and \(\ell^{10}\le\ell^{12}\) after. |
| ES-1 · [Theorem 1](paper/main.tex#L141), [Lemma 10](paper/main.tex#L1146), [Theorem 14](paper/main.tex#L1996) | The proof used the launch density at negative times. | All three statements now allow dependence on the trajectory, including its launch \(C^1\) norm. No late derivative bound enters. |
| ES-2 · [Theorem 35](paper/main.tex#L4038) | The source of the denominator estimates was implicit. | Both simplicity at an interior root and the [cutoff estimate](paper/main.tex#L4050) now cite the uniform outer-turn twist [(5.37)](paper/main.tex#L2086). |

The replay compares the TeX source byte for byte with [v2](../frontier_c_complete_cubic_echo_v2/paper/main.tex) outside the six clarification sites and the version line. It also checks the compiled number maps and the exact v3 PDF bytes.

## Finding A from v1 to v2

The [Shot 7 review](../independent_audit_frontier_c_shot7_20261218/REVIEW_FRONTIER_C_SHOT7.md) concerns v1. Shot 8 v1 inherited all four defects. The line numbers below refer to Shot 8 v1. The common repairs match [Shot 7 v2](../frontier_c_delayed_echo_closure_v2/STATUS.md). In the table \(X=|\xi|\) and \(\nu\) denotes the dyadic speed called \(d_1\) in v1.

| Finding | v1 defect | v2 repair | Consequence |
|---|---|---|---|
| A1 · LRG · [Lemma 9, (5.4)](paper/main.tex#L789) | Lines 818–842 used a cubic width and the Schur exponent \(p+5/2\). | Rescale the energy support of length \(O(\nu^2)\). The width is \(\nu/X\) and the continuous norm is \(O(\nu^{p+3/2}/\sqrt X)\). Treat \(v\le 2/X\) by length. | The sampled sum for \(p=0,1\) costs \(O(X^{-1/2})\) in norm. |
| A2 · SG · [Lemma 9, (5.2)–(5.3)](paper/main.tex#L894) | Lines 856–882 summed the sampled inverse speed from \(1/X\) with the wrong power. | Split the observation at \(X/N\), use the primitive above it and start the sampled inverse speed at \(\max(X/N,1/X)\). The two leg endpoints cancel. The cutoff has variation at most two. | \(d_N=N^{-1/2}\) pays for the square root of the number of blocks. |
| A3 · SG · [Lemma 11, (5.13)](paper/main.tex#L1286) | Lines 1244–1255 used the same invalid sum after label differentiation. | On each time unit use disjoint frequency intervals and one frequency derivative. Apply the continuous bound to \(b,\tau b\), including the inverse speed singularity. | \(\lVert\nabla_\lambda q_i\rVert_2\lesssim D^{1/2}e_i\) with no extra logarithm. |
| FS-1 · [exact](verify/identities.py#L355) and [numerical](verify/falsify.py#L569) checks | Line 355 accepted \(5/2\) at \(p=0\) and rejected \(3/2\). The passage claim depended on the gaps. | Exact turn moments test both exponents and reject the cubic width. Eight new adversarial pairs include singular values, an uncancelled smoothing and a missing cutoff derivative. | The repaired analytic estimates support the conditional passage result below. The diagnostics are finite checks. |

**Downstream changes.** The [transport audit](verify/AUDIT.md#downstream-check-of-the-three-transports) follows every use through (5.36). V2 restores a missing \(\sqrt L\) in the intermediate frequency sum after (5.21), the chart estimate for (5.28) and the chart terms in (5.29)–(5.30). It specifies the retained-cell cutoff and writes out both logarithm balances. All corrected terms fit the same bounds. The power \(139/259\), summability threshold \(4915/259\) and crossing logarithm \(4776/259\) are unchanged.

## Results by question

| Question | Result | Boundary |
|---|---|---|
| Can the complete mixed cubic response vanish identically? | [Theorem 37](paper/main.tex#L4567) gives a \(cT\) window lower bound for an incoming third harmonic and two independent equilibrium changes. One fixed wave seed gives infinite time-square norm for the mixed derivative at every fixed finite delay. | The experiment differentiates an exact equilibrium family in two slots. There is no claim of an infinite nonlinear signal. |
| Does the cutoff prevent a test in the requested launch norm? | [Theorem 39](paper/main.tex#L5489) rules out a uniform bound on the mixed finite differences of the seed response by the product of the three phase \(C^1\) norms, for \(3/2\le k<7/2\). | This rules out a compatible \(C^3\) extension into time \(L^2\). At \(k\le2\) the shell tangents themselves generally lack phase \(C^1\) regularity. |
| What about the original oscillatory pair? | [Proposition 40](paper/main.tex#L5681) makes all nine comparison terms \(o(T)\) near \(3T\) on smooth spatial tests under (9.5). | Twelve dressed phase terms remain before identifying repeated slots. The comparison statement concerns variational coefficients. |
| Can multiple disjoint transfers sustain field motion on a smooth arc? | [Theorem 26](paper/main.tex#L3202) proves field constancy under (1.3), for sufficiently small launches, on an embedded differentiable arc of limiting pairs. The same conclusion holds locally on isolated open subarcs. | Identifying the limiting pair also requires that fields separate the pairs, or another uniqueness argument. No classification of general weak continua follows. |
| Is \(7/13\) a floor? | [Proposition 12](paper/main.tex#L1394) and [Theorem 14](paper/main.tex#L1984) improve the power to \(139/259<7/13\) up to logarithms. | The power exceeds \(1/2\). Neither sharpness nor unweighted selection has been proved. |

## Launch and limit quantifiers

The positive estimates concern one classical gravitational Vlasov–Poisson solution near a fixed compact isotropic Lane–Emden star of kinetic index \(1<k<7/2\). They assume one sufficiently large compact phase box fixed before the launch tolerance and containing the support for the entire future. The phase error entering the estimates is a supremum error with the additional defect in §1. The original campaign asks for phase \(C^1\) smallness, matched mass, removal of center and momentum drift, connected positivity and actual relaxation on a stated open set. Future confinement is an assumption here.

For a fixed admissible filter and integer \(n\ge1\), put \(\mathcal E_n=(4\pi)^{-1}\|(1-K_0*)^n F\|_2^2\). The weighted hypothesis is

\[
 \int_n^\infty (1+t)^{139/259}\log^b(2+t)\mathcal E_n(t)\,dt<\infty,
 \qquad b>4915/259 .
\]

Any strictly larger pure power suffices. Under this hypothesis, the upper cumulative difference of two limiting mass laws vanishes off the critical union (5.39), restricted further to \(I(I+j)^2\le C\delta^2\). The late diameter is at most \(C\delta^{11/6}\) in the potential energy norm and \(C'\delta^{11/15}\) in uniform force. If the critical union contains no nontrivial action interval for almost every \(j\), there is selection. This means force convergence in spatial \(L^2\) and uniformly, with weak convergence of the long time averages to the stationary law (3.4) uniformly in starting time. An arc as in Theorem 26 with fields separating pairs gives another sufficient condition.

With only \(\mathcal E_n\to0\) and the no-interval condition, a fixed late field separation in the potential energy norm costs at least

\[
 c(1+t-s)^{-139/259}\log^{-4776/259}(2+t-s)
\]

in \(\int_s^t\mathcal E_n\). The same bound holds without that geometric condition for separations larger than \(C\delta^{11/6}\). With no geometric condition the basic cost for every fixed gap is \(c/(1+t-s)\). All these lower bounds charge the actual crossing. The constants and the start of the late regime can depend on the trajectory and gap.

## What the cubic experiment decides

* The two shells change the exact equilibrium independently and leave its exterior field unchanged. Their launch mixed derivative is zero. At each background the inner seed derivative uses the exact linearized Poisson dynamics. Differentiating the full resolvent gives both orders and all polarizations. Equation (12.6) retains the moving comparison. There is no spectral invertibility assumption for Theorems 37 or 39.
* The window family has bounded phase \(C^1\) wave norms. A separate argument gives a single real \(C^1\) wave for all fixed \(R\ge1,n,K_0\) at the chosen harmonic and fixed delay averaging profile. The mixed parameter derivative has infinite time \(L^2(\mathcal H)\) norm. For \(k>2\) it tests a third differential on genuine \(C^1\) directions. At \(k=3/2,2\) the independent launch-norm test uses four equilibria and takes \(T\to\infty\) before increasing the radial frequency of a shell.
* At fixed background changes the exact first seed response of the focused inputs stays \(O_R(T^{-1})\) in field norm. A growing mixed coefficient therefore fails to approximate the finite changes uniformly on long times. This is a resummation in two stationary parameters. The fully nonlinear echo and its possible time integrability are unresolved.
* These tests use finite observations of mass-matched, centered, connected, arbitrarily \(C^1\)-small launches. No common future support for the varied nonstationary launches has been proved. They do not realize separated late fields on a single nonlinear orbit.

The conditional radial inverse in (9.5) is not certified here for either target index. Even under that inverse, a bound on the **actual** delayed observation (10.1) uniform in the final time remains missing. Such a bound would first give unweighted square cost. This is weaker than (1.3). Uniform-window mean-square decay by itself supplies neither cost.

## Package

Run `sh verify/reproduce.sh --with-inputs` from this directory, or omit `--with-inputs` for a standalone replay. The [build](verify/build.log) has zero final TeX warnings, 78 pages, 41 numbered results and 132 labeled equations with unchanged numbering. The [215 exact](verify/identities.log) and [100 adversarial](verify/falsify.log) pairs are finite diagnostics. The [manifest](PACKAGE.sha256) includes the unfiled local [milestone](milestone.json). The paper contains no numerical proof inputs. The shared inventory and all predecessor directories were left untouched.
