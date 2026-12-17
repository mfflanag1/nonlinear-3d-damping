# Force amplification after an orbital echo in a compact star

15 December 2026 · [Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Review guide](HANDOFF.md) · [Inputs](DEPENDENCIES.md) · [Author checks](verify/AUDIT.md)

**Rung 7 remains open.** This is a proposed proof for a family of classical spherical stars in three dimensions. It gives a lower bound for the actual gravitational field after the first collision. Independent mathematical review is pending. No part of the analytical proof uses numerical evidence.

## What changes

Fix any one Lane–Emden law \(f_*=(e_0-E)_+^k\), \(1<k<7/2\), without a point mass. Fix the small winding amplitude \(\alpha>0\) and a single nearby background \(\bar f\) whose field settles rapidly. Prepare one unforced solution \(f_T\) for each delay \(T\). The data are compact, nonnegative and connected on their positive set, with stellar mass and zero center, momentum and spin. For fixed sufficiently small \(\delta>0\) their distances from the background at launch obey

\[
 \|f_T(0)-\bar f(0)\|_\infty\le C\delta/T,\qquad
 \|f_T(0)-\bar f(0)\|_{C^1}\le C(\delta+(\delta/T)^{\min(1,k-1)}).
\]

Write \(B=F_{f_T}-F_{\bar f}\), \(X=L^2(r^2dr)\) for the radial component of the gravitational field. Multiply the \(X\) norm by \(\sqrt{4\pi}\) to obtain the spatial vector \(L^2\) norm. For a sufficiently small fixed \(\kappa>0\), put

\[
 U=T^{1/100000}, \qquad J_T=[T+U,\,2T-\kappa\log\log T].
\]

| Reading in Theorem 1 | Conclusion |
|---|---|
| First collision on \(-U\le u=t-T\le U\) | \((T/\delta)B(T+u)\) approaches one profile \(Z\in L^1\cap L^2\) with error \(O_\delta(T^{-1/10000})\) in \(L^2_uX\) over that growing window. |
| Between the nominal echo times | \(\displaystyle\liminf_{T\to\infty}T\|B\|_{L^2(J_T;X)}\ge c\sqrt{\delta}\). |
| Comparison with any one spatial template | The same lower bound up to constants holds for the time norm of the best rigid distances over the later interval together with \([T/2,3T/4]\). The template can depend on \(T\), and alignment may change at every instant. |
| Before any loss of the common support bound | The two integrated lower bounds survive stopping the late interval at some \(t_*\le 2T-\kappa\log\log T\). Two readings of this one launch, one on the quiet interval and one between \(T+U\) and \(t_*\), have rigid distance at least \(c'\sqrt\delta\, T^{-3/2}\). |

The constants can depend on the star and the fixed background. The lower-bound constants are independent of \(\delta\). First fix \(\delta\), then take \(T\) large. The later norm exceeds the incoming scale by a factor of at least order \(\delta^{-1/2}\) as \(\delta\) decreases in this order of limits. The additional signal is forced outside growing neighborhoods of both \(T\) and \(2T\). The very small power in \(U\) is an asymptotic guarantee. It gives no practical delay threshold.

For these same preparations [the preceding argument](inputs/relay.pdf) controlled a time integral of the force and allowed a reading of order \(T^{-2}\). The new argument saves the factor \(\sqrt T\) lost when that information is spread over an interval of length \(T\). The scale \(T^{-3/2}\) concerns a pair of observations. There is no upper decay rate, universal asymptotic profile after the collision or conclusion about a peak precisely at \(2T\).

## Proof components with separate uses

* **Theorem 2 and Corollary 4** use regular interior stellar actions. For signed angular measurements with finite angular degree, the error in the linear prediction of the work-induced displacement is at most \(C S^2+o_T(1)\), with \(S=T\|F-F_*\|_{L^2_t X}\le1\). This estimate permits growing action derivatives of the phase weight. It uses no bound on the derivative of the perturbed flow.
* **Section 7** uses the analytic free motion of the regular packet to move the last observation earlier by \(\kappa\log\log T\). The physical solution is used through this earlier endpoint. A free continuation serves only as a test.
* **Lemma 6 and §8** quantify smoothing by the force response, interpolate a velocity average and use a causal integral equation. These estimates pin down the incoming profile on the full interval of radius \(U\).
* **Proposition 7** controls each particle on an interval of length at most \(2T\) under a small \(S\), a fixed negative initial energy margin, speed and height bounds, and initial radial phase area error \(O(T^{-1/5})\) uniformly on small squared angular momenta. It uses the transported source of Poisson's equation near the center. The preparation supplies the hypotheses up to the indicated stop.
* **Proposition 8** attains the quadratic error for a prescribed acceleration with two pulses. Self-consistency of those pulses is unproved. This example limits the general trajectory estimate only.

## Remaining question

Each delay uses fresh initial data. The guaranteed separation may shrink to zero and the stopping theorem leaves the remaining future uncontrolled. To disprove relaxation one needs a single arbitrarily small connected launch that stays in a common compact phase box forever and has a positive absolute force separation along two sequences going to infinity, modulo independent rigid motions. Proving relaxation requires an open class and identification of the limiting equilibrium. Neither follows here. The [next step](HANDOFF.md) isolates a possible use of self-consistency.
