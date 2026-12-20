# 23A · Local research handoff

20 December 2026 · **Unfiled, review pending** · Rung 7 open

Read [the decision](STATUS.md), [the draft](paper/main.pdf) and [the internal audit](verify/AUDIT.md) together. The whole tree is a standalone proposal. The inputs are pinned copies. No accepted research status changes with this draft.

## What changed

The conditional finite-regularity time power is now one through \(\beta=2\) on the regular \(q\ge13\) balls, including selection of a single static equilibrium. At \(5/2\) the lower power rises to \(4/5\). The Gevrey ball inherits the positive estimates. Its autonomous upper horizon and any positive superlinear extension are unresolved.

The cleanest route to the new result at rate two is [Proposition 6](paper/main.pdf#page=8) together with the old one-moment bound of 22A. The stronger pointwise estimate on the quadratic wave is needed for the endpoint \(5/2\). The new change-of-mean argument is needed for the claimed \(\rho=2\) time norm. Neither additional argument is necessary for the rate-two time power.

## Proof map and high-priority checks

1. In `paper/material.tex` use the transported defining energy \(E-\mathcal E=u+b\). Measure the gradient of \(b+(1+\chi C)B_0\) with a positive matrix averaged over one normalized period. Recover its streaming derivative from the physical time derivative. The half-current argument uses zero extension on each interval only after treating the endpoint strips. Check the cutoff sign, the derivative of \(C_1^u\) and the distinction between \(p(E-a)\) and \(p(E)\).
2. In `paper/rough.tex` the factor with the lag and a static force uses the exact product \(B_0 q+B_0^2F_g/2\). The material gradient estimate permits the full test. The bounded transferred term uses orthogonality of pullbacks of covectors at the sampled frequency. The nonlinear error is \(O(\delta^3 n^{16})\) in both the pointwise and full time norms. Recheck the mean projection and both time derivatives of static factors.
3. In `paper/quadratic.tex` and `paper/tail.tex` separate source ages at \(\sqrt t\). The early estimate keeps the trace on the occupied energy shell. The late estimate integrates the shear twice in birth time with the earlier coefficient held fixed. Critical checks are the two codimension-two sets on the shell, differentiation of the frequency symbol at a turn, the diagonal harmonic sum and the time localization of the inverse.
4. In `paper/projection.tex` test against a spatial potential first. The nonlinear change of the frozen flight costs \(O(\delta^4)\) after extracting the first change. The remaining term gains \(1/\langle t\rangle\) by weighted velocity integration. The reduction of the lag modulo a radial period is made locally on smooth pieces before taking the velocity Jacobian.
5. In `paper/gevrey.tex` distinguish the actual trace in Theorem 10 from the response series in Theorem 11. The former loses only \(O(d^2)\) under the moving pullback through \(c_0/d\) after signed work. The latter uses transposition of an entire causal history. Check the bilinear upper boundary value, the wrong branch at \(t=s\), and the early time Taylor error.
6. In `paper/real.tex` equation (8.1) includes every history with the specified coefficient. The complex disk bound permits degree \(O(\sqrt{\delta T})\). Recover an interior coefficient from real values with a degree loss to the power \(r\). Using an endpoint estimate with twice that exponent erases the conclusion. This step requires no uniformity in the number of interactions.

## Remaining mathematical problems

**Beyond inverse size.** The full autonomous residual already satisfies the stopped criterion of 22A, Theorem 13 with \(\rho=2\) on \(m\le T_0\). Later ages still require estimates, even for the weaker condition \(\rho>1\). The auxiliary coefficient omits the self-consistent evolution of the oscillatory wave, the variation of its orbit mean and the displacement of the vacuum corner. Controlling those contributions, or proving a cancellation that needs them, is the missing link. Complexifying the physical data is also problematic because the material positive part lacks analytic dependence in fixed coordinates. The auxiliary holomorphic argument alone cannot address it.

**Rates above two.** Equation (5.4) removes the instantaneous projection as a source of a uniform cubic error near inverse size. The current obstacle is \(B-B_2\), including the response to \(J_g B_2\) and the rough terms of Section 3. An improvement in the total time norm alone does not exclude an isolated late peak. To reach power one at \(5/2\) using separate estimates it would suffice to obtain \(O(\delta^3\langle t\rangle^{-1/2})\) on the cubic error and \(O(\delta^2\langle t\rangle^{-3/2})\) on the quadratic wave, allowing fixed logarithms through \(T_0\). There is no evidence here that a uniform cubic floor is attained.

**Quantifiers.** The Gevrey test patches can depend on the requested echo depth. The real parameter maximizing the response may vary with \(\delta\). The radius objection at very late times uses smaller actual launches. Neither a varying launch nor an auxiliary equation supplies an autonomous recurrent orbit.

## Contract line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

1. Isolated gravitational VP in three space dimensions is used for the spherical solution claims.
2. The reference has the required pure isotropic form at \(k=2\).
3. The launch has the stellar mass and both vector moments vanish.
4. The small high-regularity norms imply phase \(C^1\) smallness.
5. The initially connected positive region is carried by the full solution.
6. Confinement is uniform only through the proved finite horizons. All-future support control is open.
7. Both decisions are open. The results give neither absolute gaps along two infinite sequences of a single orbit modulo independent translations and rotations nor convergence to an identified equilibrium for an open class.

## Reentry

Run `sh verify/reproduce.sh --with-inputs` in this directory. Review claims against the exact [input list](verify/INPUTS.sha256). The [local receipt](milestone.json) binds just this draft and has no filing or submission effect.
