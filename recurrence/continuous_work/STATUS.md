# How much work can one transported stellar population do?

16 December 2026 · Proposed proofs · Independent mathematical review pending

[Paper, 20 pages](paper/main.pdf) · [Source](paper/main.tex) · [Review guide](HANDOFF.md) · [Checks](verify/AUDIT.md) · [Dependencies](DEPENDENCIES.md) · [Starting question](notes/CONTRACT.md)

**Rung 7 is open.** For a spherical gravitational field the proposed proofs control signed work through infinity on every positive angular momentum orbit under a critical force assumption. They also give a criterion controlling every orbit at once, including diameters. No prior spatial ceiling, smallness of the launch or bound on future phase derivatives enters that global criterion.

## Which assumption does the work?

Fix one compact isotropic Lane–Emden star with \(1<k<7/2\), no point mass. Take a global nonnegative classical Vlasov–Poisson solution of equal mass with a compact launch box, bounded height and spherical force. Throughout this summary \(g\) is the simultaneous rotation average of the phase density. It is carried exactly by the true flow. The conclusions for particle positions, velocities and work hold also for the unaveraged support. The comparison star and frame are fixed.

Assume on every future dyadic interval \(I_N=[N,2N]\) from 1 that

\[
 \|F-F_*\|_{L^2(I_N\times\mathbb R_+,\,dt\,r^2dr)}\le C_0/N .
\]

This assumes root mean square decay \(O(N^{-3/2})\). The bound has not been derived from small initial data. In fact it forces equality of the total Hamiltonian with that of the chosen star. Changing the final equilibrium in the original decision problem remains an important freedom.

## Under this force bound alone

* **Theorem 12, pp. 13–14.** Every speed is uniformly bounded. Every support label of positive squared angular momentum \(\ell=|Y\times V|^2\) has
  \[
  \sum_{i\ge0}\operatorname{osc}_{[2^it,2^{i+1}t]} E
       \le C(t\ell)^{-1/8},\qquad
   E_\infty\le e_0+\ell/(2R_*^2)\le e_0/2<0.
  \]
  The stellar energy is \(E=|V|^2/2+U_*(r)\). Its increments are the signed work of the field difference. Any possible excursion with \(E(t)>e_0/4\) must have \(\ell<C/t\). The estimate degenerates exactly where uniformity is needed. All spatial moments of order below \(9/4\) converge. This allows a vanishing mass fraction at large radii.
* **Theorems 15–16, pp. 17–19.** On each slice, even zero, almost every occupied radial label in area has finite absolute work. The joint law of energy and squared angular momentum converges with \(O(t^{-1/2})\) error on Lipschitz tests. It selects one bounded stationary law \(H_\ell(E)\) generating the stellar force. For the rotation average \(g\), a fixed smooth phase reading has mean square error relative to this law \(O(N^{-3/4})\) on \(I_N\). Sparse exceptional times remain possible. The field itself converges in spatial \(L^2\) at least at \(O(t^{-2/3})\).
* **Theorem 17, pp. 19–20.** Write \(\mathcal P(\ell)\) for the work summed with its sign on each true trajectory and integrated against launch height on the slice. Exact transport and Poisson give
  \[
      4\pi^2\int_0^\infty \mathcal P(\ell)\,d\ell
                      =-\tfrac12\|F(0)-F_*\|_{L^2(r^2dr)}^2.
  \]
  The formula leaves the concentration of the work near zero angular momentum undetermined.

## When all particles stay in one compact box

**Theorem 13, pp. 15–16.** A single observation of the population controls the sum over time of the largest signed energy oscillation on any occupied particle, allowing a different particle on each interval. Write \(a_j^*(\infty)\) for the limiting radial phase area error in fitting the distribution on \(2^{-j-1}<\ell\le 2^{-j}\) by functions of energy with Lipschitz bound \(2^{j/8}\), integrated in \(\ell\) with factor \(2^j\). Each comparison is fitted separately on its slice. The limit is of the error, with no assumption that the phase density converges. Take the cutoff energy in \((e_0/2,0)\). Then

\[
 \sum_{N=2^i A,\ i\ge0}\ \sup_{\rm occupied}
   \operatorname{osc}_{I_N}E
 \le C A^{-c}+C\sum_{j\ge\lfloor(\log_2 A)/2\rfloor}a_j^*(\infty)^{1/15}.
\]

Finite series gives uniform convergence of particle energies and one compact box for the whole solution. The estimates compare the same labels across windows. They require no resets. There are three ways of using the result.

1. **Regular limiting law, Theorems 10, 13 and 15.** If the selected law has the Hölder regularity of §7 in energy and at the radial slice, finiteness of this series is equivalent to one equality of radial square integrals
   \[
     \int g(0,r,w,0)^2\,dr\,dw
       =\int H_0(w^2/2+U_*(r))^2\,dr\,dw .
   \]
   Equality gives a power rate for the uniform energy tail. Neither the regularity nor the equality has been deduced in general. A strict gap means failure of this criterion only.
2. **Weighted work, Theorem 17.** Add the launch convex energy defect on each slice to \(\mathcal P(\ell)\) before applying the weight. The sum is nonnegative. Its integrability against \((1+|\log\ell|)^q\,d\ell/\ell\) at zero for some \(q>29\) suffices. This test uses the fixed stellar profile and can be stronger than necessary. Proposition 11 gives an exactly stationary arbitrarily small phase \(C^1\) example failing the fixed test while meeting the optimized test.
3. **A potential first hit, Theorems 1 and 8.** Under just a force budget clipped at the first hit of a negative ceiling, the corresponding sum is bounded by a measurement at that one time. Only finitely many angular momentum annuli matter at a finite hit. Here the ceiling holds until the observation by construction.

## Decision still required

Exact transport gives an area estimate down to zero and a uniform estimate away from zero. The issue is a possible family of exceptional labels in the shrinking range \(\ell\lesssim 1/t\). The optimized series condition resolves this issue conditionally. The signed identity has Lebesgue weight in \(\ell\) and supplies no such singular estimate on its own.

A positive resolution of the larger problem would also have to obtain force relaxation from an open initial class, including selection of the nearby equilibrium and treatment of nonspherical fields. A negative resolution still requires one fixed, uniformly localized, arbitrarily small classical launch with two sequences of late force fields separated after independent rigid motions. This packet produces neither. The stated powers are sufficient estimates. No claim of sharpness for them, independent certification, submission or publication is made.
