# Forward XXI · Force peaks of a returning star

13 December 2026 · Manuscript proofs with author checks · Independent review pending

[Manuscript](paper/main.pdf) · [TeX](paper/main.tex) · [Audit](verify/AUDIT.md) · [Reentry](HANDOFF.md) · [Prior packet](../review_response/STATUS.md)

**Rung 7 remains open.** This packet addresses the fast frequencies and short bursts left in the previous handoff. It also gives a separate necessary condition for a single excursion on compact regular orbits. No example with infinitely many absolute force gaps has been constructed.

## What the estimates say

Use the three-dimensional gravitational system without a point mass and \(1<k<7/2\). The initial equilibrium is \(\bar f=G(E)+\varepsilon w(E,j)L_3\) with smooth interior weight, zero spin and the original stellar field. No symmetry is imposed on the orbit. For the two force estimates take \(\varepsilon,\delta\downarrow0\) independently. The solution approaches this law uniformly in phase in the past, with the past support margin of §1. Write \(F=F_f-F_*\). On a ball enclosing the negative energy collar require
\[
 \sup_r\big(\sup_{|x|=r}|F(t,x)|+r\sup_{|x|=r}|\nabla F(t,x)|\big)
 \le B e^{-\delta|t|},\qquad 0<B\le K\delta^3.
\]
No uniform angular Hölder bound on the derivative is needed.

* **Fast frequencies, Theorem 1 and (20).** Even with no future phase assumption, the force divided by \(B\) loses all energy away from zero physical frequency in scaled time \(s=\delta t\). In each fixed even degree at least two, only a window of order \(C_l\max(\varepsilon,\sqrt\delta)\) is left. The smoothly filtered fast part vanishes uniformly in time. The entire monopole and odd part vanish in the peak norm. The argument admits embedded neutral frequencies.
* **No comparable peak, Theorem 2.** Suppose on each interior energy interval the future distribution has a strong subsequential phase \(L^1\) limit on \(0<j<J_*\), with \(J_*\to0\) and \(J_*/\max(\varepsilon,\sqrt\delta)\to\infty\). Convergence is within each member. The target can be unknown. Exact return in phase suffices. Then
\[
  \sup_{t\in\mathbb R}\|F(t)\|_{L^2_x}=o(B),\qquad
  \int_{\mathbb R}\|F(t)\|_2^2\,dt=o(B^2/\delta).
\]
This excludes even an arbitrarily short peak with fixed positive energy-norm fraction of the envelope. The low-frequency proof here is independent of XX's sphere theorem. XX still reaches the larger amplitude \(K\delta^2\) for its narrower conclusion.
* **Regular actions, Theorem 13.** For one solution take a compact band of regular occupied orbits with a larger regular neighborhood, all phases and all planes. Require strong subsequential phase \(L^1\) visits there in both directions, incoming to the stated law and outgoing to an unspecified limit. On an enclosing annulus require small \(\int\|F\|_\infty\,dt\) and finite \(\int(1+|t|)^2\|F\|_{C^1}\,dt\). Every incoming orbit of the smaller band has exactly the same stellar energy and angular momentum length at its two ends. This includes the active populations. For the exponential envelope the impulse test permits \(B\le c_a\delta/2\). The constant depends on the band. There is no assertion about its limit as the band touches the action boundary.

## What could still happen

The peak result is relative to the prescribed spatial envelope. Sharp spatial concentration, more slowly returning fields, a comparable peak without any strong future phase visit, and larger pulses remain possible. The regular-action theorem controls two invariants and leaves the direction of the angular momentum and orbital phases undetermined. It does not control the peak. The results give no late-time force gap for a fixed datum and no convergence theorem for an open set.

The independent XVI–XVII report predates all of XXI. The pinned source, review, revisions, XVIII, XIX and XX remain separate. No Git push or shared registry change was made.
