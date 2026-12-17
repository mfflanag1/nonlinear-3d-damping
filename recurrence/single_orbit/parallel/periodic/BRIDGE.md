# Polynomial launch neighborhoods and a connected stellar envelope

This strengthens the connected extension in HALO.md. It allows arbitrary spherical phase errors throughout a fixed compact negative-energy box, of polynomial rather than exponentially small size. Only the launch is tested. All conclusions are still through a finite horizon.

## Theorem

Take as primary the mass-one compact isotropic polytrope \(f_*=G(E_*)\) of the question, \(1<k<7/2\), surface radius \(R_*\), cutoff \(e_0\), and the fixed regular exterior patch of HALO.md. Fix
\[
                 T=A\epsilon^{-1}\log^2(1/\epsilon),
 \qquad A>0,
\]
positive integers \(p,q\), and a fixed negative energy ceiling \(e_b\) strictly above \(e_0\) and all the launch energies of the halo. For some finite integers \(K,M\), consider any nonnegative spherical \(C^1\) launch supported on \(E_*\le e_b\) such that
\[
               \|f(0)-f_*-\epsilon h\|_\infty<\epsilon^M, \tag{1}
\]
where \(h\ge0\) ranges over a bounded \(C^K\) set of smooth spherical profiles on the regular patch. For small enough \(\epsilon\), all such solutions have a common compact phase bound through \(T\). The exact equilibrium comparison and the phase scattering approximation of HALO.md hold for the full solution, with phase errors enlarged by \(O(\epsilon^q)\) and with the stellar part included. In particular for an exact stationary comparison \(F^\sharp\),
\[
 \|F(t)-F^\sharp\|_{L^2_x\cap L^\infty_x}\le
          C\epsilon(1+t)^{-p}+C\epsilon^q,\qquad 0\le t\le T.
\]
The comparison can have exactly the launch mass, by adjusting just the primary via a steady dilation of size \(O(\epsilon^M)\). For this adjustment the exterior Kepler mass seen by the equilibrium halo must also be adjusted in its static contraction, as described below.

These are relative open sets in either the sup or \(C^1\) topology on nonnegative spherical \(C^1\) laws with that fixed energy support. Intersecting with \(\|f(0)-f_*-\epsilon h\|_{C^1}<\epsilon^M\) gives convergence of the launches in the desired norm. To require connected positivity, one can take a smooth bump positive on \(E_*<e_b\), zero on its complement, with \(C^1\) norm less than \(\epsilon^M/2\), and add it to the exact two-component launch. Alternatively the hypotheses allow a union of relative open balls in the class with this positive set. A fixed positive bump \(h\) supported on the outward leg with nonzero radial current gives a change in a fixed force test of order \(\epsilon\) on a bounded interval, by the first iterate of HALO.md. Choosing \(q>p+2\) then detects decay of that signal toward the comparison over the asserted interval. The theorem does not require flow derivative control as an extra hypothesis after launch.

## Strict control for a rearranged primary

We include the radial energy argument, related to the strict sorting lemma of Forward XI, rigidity/paper/main.tex. Suppose \(P\) is any spherical transport rearrangement of the star preserving the areas of all positive superlevels at each angular momentum, in a fixed phase box. Put
\[
 I(P)=\int E_*(P-f_*)\,dx\,dv,\qquad
 \mathcal H(P)=\int |v|^2 P/2-\|F_P\|_2^2/(8\pi).
\]
There are fixed \(\gamma,I_0>0\) such that
\[
 0\le I(P)\le I_0
 \quad\Longrightarrow\quad
 \mathcal H(P)-\mathcal H(f_*)=I(P)-\frac{\|F_P-F_*\|_2^2}{8\pi}
             \ge\gamma I(P). \tag{2}
\]
For \(0<y<\max f_*\) write \(e_y\) for the inverse energy threshold of the stellar law. Subtracting \(e_y\) at each level gives the representation
\[
 I(P)=\int i(z)dz,\qquad
 i(z)=\int_0^{\max f_*}|E_*-e_y|\,
       |\mathbf1_{P>y}-\mathbf1_{f_*>y}|\,dy .
\]
This is nonnegative and controls \(\|P-f_*\|_2^2\) by the bounded slope of \(G\).

If (2) fails along \(I\to0\) with \(I>0\), pass to a weak \(L^2\) limit \(l\) of \((P-f_*)/\sqrt I\), and a strong force limit by compact support, the Poisson derivative estimate and the radial mass identity. Thus \(\|F_l\|_2^2\ge8\pi\). For each smooth test \(\psi(E_*,j)\), subtraction of \(\psi(e_y,j)\) by equal areas shows that its pairing with \(P-f_*\) is bounded by \(\|\partial_E\psi\|_\infty I\). Hence the orbital average of \(l\) is zero. The vacuum region \(E_*>e_0\) has \(l=0\) by the layer bound on each compact subset separated from the edge. On compact interior energy subintervals one has
\[
                   \int |l|^2/(-G'(E_*))\le2 .
\]
Indeed restrict to \(|P-f_*|\le d\), where all intervening thresholds tend uniformly to \(E_*\) as \(d\downarrow0\) and
\(i\ge |P-f_*|^2/(2(-G'(E_*)+o_d(1)))\).
The omitted normalized differences tend weakly to zero for fixed \(d\), since they are bounded in \(L^2\) on a set of vanishing measure. Lower semicontinuity followed by \(d\downarrow0\) and exhaustion proves the bound. The odd primitive estimate from the zero-frequency part of FREQUENCIES.md applied to the even part of \(l\) gives
\[
                   \|F_l\|_2^2/(4\pi)<\int |l|^2/(-G'(E_*)),
\]
a contradiction. In detail solve \(\mathcal D Y=-l_{\rm even}/(-G')\) with odd primitive on the stellar radial circles. Their periods are bounded. The identity for \(\mathcal D^2(rw)\) there yields the strict inequality, since the odd part of \(l\) contributes no density. This proves (2) with no spectral input.

## One common flow

Transport the three initial labels \(f_*,\epsilon h,\sigma_0=f(0)-f_*-\epsilon h\) by the very same actual characteristics, writing \(P,H,\sigma\) for the resulting laws. The last label may be signed. Their sum stays nonnegative and the fields add exactly. The signed label has sup norm at most \(\epsilon^M\), so on a provisional enlarged common phase box
\[
             \|F_\sigma\|_{C^1_x\cap L^2_x}\le C\epsilon^M
\]
by radial integration, regardless of folding of the label.

Bootstrap that the primary labels stay inside a radius strictly between the stellar surface and the inner margin of the enlarged halo, that the halo stays on its enlarged band as in HALO.md, and that all labels stay in the provisional box. Include the small-error bootstrap there for the halo law. While these assumptions hold the halo force is zero on the primary, and the force of the primary outside its radius is **exactly** the unperturbed unit Kepler force by conservation of primary mass. Thus on the primary, differentiating its own Hamiltonian gives
\[
        |d\mathcal H(P)/dt|
        =\left|\int P v\cdot F_\sigma\,dx\,dv\right|\le C\epsilon^M .
\]
The area equalities hold since the common radial motion is Hamiltonian at each \(j\). By continuity from zero, (2) prevents \(I\) reaching \(I_0\) and gives \(I(P)\le C T\epsilon^M\). The primary density is uniformly bounded on the box, hence its spatial force has a uniform Lipschitz bound. The three-dimensional ball interpolation bound therefore yields
\[
 \|F_P-F_*\|_2\le C(T\epsilon^M)^{1/2},\qquad
 \|F_P-F_*\|_\infty\le C(T\epsilon^M)^{1/5}.
\]
Each primary label changes stellar energy by at most \(CT((T\epsilon^M)^{1/5}+\epsilon^M)\), so the primary remains strictly inside its margin and in a fixed speed ball. The phase sup error of \(P\) obeys the same bound by the bounded stellar slope. For points outside the transported primary but inside the reference star, the same estimate follows by tracing backward from the stellar support; the same energy bound prevents a backward trajectory from leaving the margin. Alternatively use the transport equation for \(P-f_*\) with source supported on the stellar phase region.

On the halo the proof of HALO.md is unchanged except that its residual \(R_N\) in the equation for \(D\) becomes \(R_N+F_\sigma\) restricted to the annulus. All estimates apply since the latter has the sup and first derivative bounds above. Take \(N\) as large as needed in that proof and \(M>N+1\). Then the halo bootstrap improves, with errors as small as any fixed power requested by first increasing \(N\). In particular its actual force differs from the static comparison halo force by a function of sup norm with integral \(O(\epsilon)\), globally by the radial mass formula and the fixed support.

Finally every signed-residue trajectory has initial energy at most \(e_b<0\). Relative to the potential of the primary star plus the static comparison halo, the acceleration error has time-integrated sup norm bounded by
\[
                 C\epsilon+CT((T\epsilon^M)^{1/5}+\epsilon^M).
\]
Thus all these labels remain inside a fixed stricter phase box by the negative energy margin and the provisional speed bound. This verifies every bootstrap condition and gives continuation through the asserted time. Increasing \(M\) ensures the primary errors are \(O(\epsilon^q)\).

For the mass correction of the comparison use a steady primary dilation close to identity with primary mass \(1+\int\sigma_0\). In the fixed-point construction of HALO.md use that new Kepler mass. The static input potential changes by \(O(\epsilon^M)\); the contraction still holds and radial-action normalization preserves the halo mass. If both launch mass and total energy must be the original stellar ones, apply the final two-parameter scaling in HALO.md to the full solution and its mass-matched comparison. This preserves the finite-time conclusions after a harmless change of \(A\).

No claim is made for an entire neighborhood of the reference star with one fixed horizon extended indefinitely. The admissible extra error shrinks with the chosen amplitude, and the horizon, while diverging, is finite for every single launch.
