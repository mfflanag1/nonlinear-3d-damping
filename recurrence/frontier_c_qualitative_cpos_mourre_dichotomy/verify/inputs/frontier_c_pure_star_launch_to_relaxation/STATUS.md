# Frontier C · Shot 12A · From a pure stellar launch to late force clusters

**19 December 2026 · Analytic research draft · Independent review pending · Rung 7 OPEN**

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Author checks](verify/AUDIT.md) · [Contract](../angle_time/notes/CONTRACT.md)

The uniform infinite-time quadratic estimate fails for pure stars with the gap mode of [Shot 4 v2](../frontier_c_fgr_and_crossing_v2/paper/main.tex), including \(1<k\le1+10^{-4}\). **At \(k=3/2,2\) that estimate remains open.** We give sharp powers on two growing launch windows there, bound the shrinking-core mechanism through a much longer time, construct a stationary comparison and quantify how often the actual force can be far from it. No future phase box or time-integrated cost enters the launch hypotheses.

## Which cost is sharp?

Use one fixed compact initial box, mass matching and spherical symmetry for attractive 3D Vlasov–Poisson without a point mass. Our examples have connected positivity and zero center and total momentum. Fix the pure star first. Let \(\delta=\|f(0)-f_0\|_{C^1}<\Delta\). We measure
\[
 Q_n(T)=\int_n^T \mathcal E_n(t)\,dt,\qquad
 \mathcal E_n(t)=(4\pi)^{-1}\|\nabla(1-K_0*)^n U(t)\|_2^2 .
\]
Here \(K_0\) is the fixed even probability kernel of the paper and \(n\ge1\) is fixed. Starting at \(n\) uses only forward data. The lower bounds persist on adding the first \(n\) units.

| Launch | Time | Result |
|---|---|---|
| Fixed interior direction, any stated \(k\) | A suitable fixed \(T_0\) | [Proposition 7](paper/main.pdf#page=9) gives at least \(c\delta^2\) with unchanged positive set. |
| Radial gap mode below the orbital band | \(T_0\le T\le c/\delta\) | [Theorem 8](paper/main.pdf#page=10) gives \(Q_n(T)\asymp\delta^2 T\) on one family per star, hence order \(\delta\) at the endpoint. |
| \(k=3/2,2\), stellar cutoff \(E_*\le e_c\) initially | \(T_0\le T\le C_0\Delta^{-2/3}\) | [Corollary 15](paper/main.pdf#page=18) gives \(\sup_{\delta<\Delta}Q_n(T)\asymp\Delta^2\). |
| \(k=3/2,2\), fixed negative margin \(E_*\le-a\), \(e_c<-a<0\) initially | \(T_0\le T\le c_a\Delta^{-1/2}\) | [Theorem 12](paper/main.pdf#page=14) and Corollary 15 give the same sharp quadratic order even with mass above the stellar cutoff. |

### Joint radius and amplitude

[Theorem 2 and Proposition 3](paper/main.pdf#page=2) use a positive oscillating population in a harmonic core, correcting the density of the crossing particles at fixed energy. With \(q=\min(1,4(k-1))\), the plateau and the stellar surface force \(\eta\lesssim\Delta^{1/q}\). The odd part forces \(\varepsilon\lesssim\Delta\eta\). Set \(\eta=c_H\Delta^{1/q}\) and \(\varepsilon=H\eta^{1+q}\) with \(H\) large and \(c_H\) sufficiently small. This gives \(\delta\asymp\Delta\) strictly inside the ball. The total launch has mass \(M\).

* Through \(T=c_0/(\varepsilon\eta^3)\asymp\delta^{-1-4/q}\), the optimized free signal pays order \(\varepsilon\eta^8\asymp\delta^{1+9/q}\). This is sharp for the fixed rescaled shape on that horizon. The transported population alone has the corresponding upper bound.
* The **full nonlinear field** satisfies \(c\delta^{1+9/q}\le Q_n(T)\le C\delta^{5/q}\). At \(3/2,2\) this is \(c\delta^{10}\le Q_n(T)\le C\delta^5\) through \(T\asymp\delta^{-5}\). The exact total power is unresolved. Confinement is proved through \(T+n\).
* At any \(S\ge n\), all admissible tunings of this construction obey \(Q_n(S)\lesssim S\delta^{1+9/q}\). At \(q=1\), divergence of \(Q_n(S)/\delta^2\) would require \(S\delta^8\to\infty\). For the added population alone it would require \(S\delta^{13}\to\infty\). Neither duration of coherence is established.

## What follows on the entire future?

The results at \(3/2,2\) invoke the existing radial exclusion (1.4). [That manuscript](../radial_embedded_exclusion/paper/main.tex) is computer-assisted. All new proofs are analytic. A reading independent of any earlier computer assistance keeps (1.4) explicit for the fluctuation and scattering statements. The cost construction, gap implication, stationary comparison and final equivalences are independent of (1.4). All project manuscripts are provisional.

[Lemma 1 on launch size](paper/main.pdf#page=2) uses \(d^2=\delta^2+\mathcal D(f(0))\), including the exterior energy price in (1.3). Always \(\delta\le d\lesssim\sqrt\delta\) in the fixed box. The upper order occurs even with connected positivity and a negative margin. On the stellar cutoff class \(d\asymp\delta\). A general launch has \(Q_n(T)\lesssim\Delta(1+T\Delta^{1/3})\).

[Theorems 10–11](paper/main.pdf#page=12) construct a compact stationary comparison of the right mass, with potential \(P_{\rm s}\). At every diverging time with \(dt\to0\) the field error \(e=\|U-P_{\rm s}\|_{\mathcal H}\) is \(o(d)\) as \(d\to0\). With an initial negative margin, \(e=o(\delta)\) whenever \(t\to\infty\) and \(\delta t^2\to0\). The comparison need not be the eventual equilibrium.

[Theorem 13 and Proposition 14](paper/main.pdf#page=17) give, for every origin \(p\ge0\) and length \(S\ge1\),
\[
 \int_p^{p+S}e^2\,dt\le Cd^2(1+Sd^{2/3}).
\]
At fixed \(\lambda>0\), starts of length-\(L\) intervals hitting \(e>\lambda d\) have upper Banach density \(O_\lambda(d(1+L))\). Every block of length \(1/d\) contains a quiet interval of length \(c_\lambda/d\). The density-one conclusion is a joint smallness and long-time limit. At fixed small \(d\) the force cluster set is compact and connected in both uniform and spatial \(L^2\) norms and has a member within \(Cd^{4/3}\) of the comparison in energy norm.

## Exact remaining target

[Corollary 17, (8.9)](paper/main.pdf#page=22) gives a single stopped test for convergence of the force. Its bounded-lag term follows material changes of action. Its second term compares both action laws through orbit averages in the starting potential. The test is infinite upon first contact of **any** support label with a common ceiling. Proving its vanishing tail on a specified open launch class would supply confinement and force convergence, with an equilibrium obtained from each limiting action law. [Theorem 16, (8.4)](paper/main.pdf#page=20) strengthens the test for selection of one stationary law by all long phase averages. The available bound (8.10) proves neither tail. Isolated returns on a fixed orbit remain possible under our bounds.

**Rung 7 stays OPEN.** There is no proved open set with the full conclusion and no same-orbit pair of late sequences with a positive absolute force gap after independent rigid fits. A family that disproves a uniform square bound need not include a single orbit of infinite cost.

## Offline replay

Run from this directory.

    sh verify/reproduce.sh --with-inputs

The [script](verify/reproduce.sh) checks [14 package entries](PACKAGE.sha256), [17 read-only inputs](verify/INPUTS.sha256), 771 exact and 137 numerical comparisons with paired failing controls, and two independent serial three-pass builds against the [archived 24-page PDF](paper/main.pdf). The [build record](verify/build.log) lists 17 results and 49 equation numbers. No diagnostic is a proof input. The [local receipt](milestone.json) is unfiled.
