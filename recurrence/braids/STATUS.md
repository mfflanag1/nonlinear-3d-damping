# Force relaxation requires linear growth of velocity folds

14 December 2026 · Research proof awaiting independent review

[18-page paper](paper/main.pdf) · [Source](paper/main.tex) · [What to check](HANDOFF.md) · [Diagnostics](verify/AUDIT.md) · [Dependencies](DEPENDENCIES.md)

## The proposed result on one orbit

Theorem 10 on page 12 removes the need for an integrable decay rate in the uniformly confined spherical-force setting. A settling field forces linear growth of velocity variation **at every sufficiently late time**. The predicted crossings occur on sets of uniformly positive measure in radius, angular momentum modulus and height. These sets may change with time.

For the rotation average \(g\), let \(N(t,j,y,r)\) count distinct radial velocities \(w\) with \(g(t,r,w,j)=y>0\). Suppose the best mean square spatial \(L^2\) fit on \([0,T]\) to one field tends to zero, allowing a new template for each \(T\) and new translations and rotations at every observation. Then for some \(\eta>0\) and all large \(T\),

\[
 \int_{\{N(T,j,y,r)\ge\eta T\}}j\,dj\,dr\,dy\ge\eta,
 \qquad
 \liminf_{T\to\infty}\frac{\|\partial_w g(T)\|_{L^1_{x,v}}}{T}>0.
\]

The second conclusion holds even for the integrated least variation of a linear projection of each material contour, with the axis optimized independently for each level. The lower bounds and onset may depend on the solution.

**An arbitrarily sparse sequence suffices for the opposite implication.** If \(\|\nabla_v f(t_n)\|_1=o(t_n)\) along any sequence tending to infinity, there are two sequences of times on the same orbit tending to infinity with a fixed positive spatial \(L^2\) force gap after independent rigid alignments. The argument even gives a positive lower bound for the mean square fitting error along the first sequence. Theorem 1 treats arbitrary intervals with a second crossing test at both endpoints.

## Exact scope

* Use a nonnegative classical 3D gravitational Vlasov–Poisson solution without a point mass and a fixed compact isotropic Lane–Emden reference of kinetic index \(1<k<7/2\). The force is spherical about zero. Confinement in a fixed compact phase box throughout is a hypothesis. The required initial supremum smallness can depend on this box.
* The rotation average must initially differ from the reference. On each positive angular momentum slice require stellar superlevel areas, and at almost every nonempty positive height a regular Jordan curve enclosing the superlevel. The shear \(f_*(x,v-\epsilon x)\) meets these initial conditions.
* Theorem 9 allows a different histogram subject to (20)–(21), stellar positive-set area per slice and total mass. In particular the initial conditions allow a relative open family of directions with a small angular mean in a prescribed interior patch. Future confinement and convergence on this family are unproved.
* The necessity proof uses no numerical premise, assumption on individual action drift, spectral exclusion, or conjecture about apsidal precession. Sections 1–10 and Appendix A contain the argument. Section 11 uses earlier outgoing constructions to attain linear order in the integrated ordinary crossings and give a lower bound on a fixed positive-measure box. The examples relax.

## Rung 7 remains open

The theorem leaves two possibilities for the actual shear, even conditional on permanent confinement. It could exhibit sustained fine structure with a settling force, or the force could keep changing shape. No admissible single orbit with the required sublinear sequence has been constructed. The result does not imply that folds suffice for relaxation. There is no forward convergence theorem on an open neighborhood, or result for a general evolving nonspherical force.

The eleven diagnostics and the reproducible build are local author checks. Independent mathematical review remains outstanding. No priority, submission or release claim is made.
