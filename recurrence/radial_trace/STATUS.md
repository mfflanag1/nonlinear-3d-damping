# Rare stellar excursions and signed work

16 December 2026 · Local research draft · Independent mathematical review pending

**Rung 7 remains open.** The new results concern the effect of a measured force on the trajectories producing it. The main new reduction for confinement is [Theorem 18, page 23](paper/main.pdf#page=23). A single filtered radial current, sampled at arithmetic times, can be used even for particles with nonzero angular momentum. A separate bound is needed during the transition when their closest approach is comparable to the central length scale. [Theorem 14, page 17](paper/main.pdf#page=17) gives a field-only test for uniform convergence of all particle energies. The [proof source](paper/main.tex) and [author checks](verify/AUDIT.md) are included.

## Setting

A classical nonnegative solution of three-dimensional gravitational Vlasov–Poisson has a spherical force about a fixed center, a fixed compact initial phase box, a phase height bound and the same mass as a fixed compact isotropic Lane–Emden star with $1<k<7/2$. No central point mass is present. The phase law can depend on orientation. All global results assume

$$
D_N^2=\int_N^{2N}\int_0^\infty |F(t,r)+U_*'(r)|^2r^2\,dr\,dt\le C_0^2 N^{-2}
$$

for dyadic $N$. There is no assumed uniform bound on later phase derivatives, the radius of the future support or smallness of the launch. Constants depend on the star and stated bounds. The reference star and frame are fixed. The force assumption itself implies field convergence and an energy constraint by the included predecessor. It is a substantial restriction on the forward problem.

## Results at the level of a manuscript proof

* **Rare excursions, Theorems 1–2.** For fixed $e_0/2<b_1<0$, the set of labels ever above $b_1$ at any time after $A$ has radial phase area $O(A^{-5/4})$ on each positive squared-angular-momentum slice and six-dimensional volume $O(A^{-9/4})$. The area claim covers the occupied diameter trace and traces approximable in area as specified in Theorem 1. It need not cover an arbitrary closed diameter trace. The signed oscillation estimate covers that entire trace. The small-momentum version allows any fixed $e_0<b_1<0$ for a suitable angular cutoff.
* These are phase volumes, so the estimate counts even particles at arbitrarily low height. It gives convergence of spatial moments for $0\le p<27/8$ and a bound on the distribution of the all-time maximum radius. The estimates concern the union of all later excursions. They do not exclude a thin support tip. Propositions 7–8 quantify the necessary stretching under their geometric or level-set hypotheses.
* **An explicit obstruction to a shortcut, Theorem 9 and Proposition 13.** A nonnegative prescribed population with the stellar positive set, mass and Hamiltonian satisfies the full local velocity moment equations through order two. One transported component crosses a fixed interior energy band with area and volume attaining those two powers in a single window. For the rest of the source the transport error has integrated absolute size of order $\varepsilon N^{-1/2}$. Every bounded-height, bounded-speed realization of the same field must pay at least that order. The example is outside exact Vlasov transport. It proves neither sharpness there nor escape.
* **Annular measurements, Theorems 10 and 14 and Corollary 15.** Write $d=N^{-1/2}$. Measure only $M_0d\le r\le d(1+\log N)^6$ with $M_0$ fixed. The first test charges the largest share of the annular force norm in time sets of length at most $Nd$. The stronger test averages the signed field over predicted passage times before taking the norm. It uses no particle labels. There is also a temporal Fourier projection test. Any one of the indicated summability hypotheses yields a single compact phase box and uniform convergence of all stellar energies. For example, the annular force norm can have time $L^p$ mean at most $C N^{-3/2}$ for any fixed $p>2$. Elsewhere the original budget suffices.
* **A formula for actual work, Theorem 16.** On any fixed compact band of negative stellar energies away from the central minimum, the actual work on any traversal is given up to $O(N^{-1/200})$ by explicit readings of the velocity-odd source at arithmetic times. Each block uses the stellar orbit from its own true starting state. No source is restarted. Above the surface energy the measurement simplifies to a two-root formula. On diameters it becomes a scalar filtered radial current.
* **Across windows, Theorem 17.** On a high band $e_0/2<a<b_2<0$, let $c_N$ be the sum of the block suprema of absolute signed arithmetic sums of that scalar current. Let $\delta_A$ be the capped tail supremum of the smaller of $(N D_N)^{2/3}$ and the signed annular bound of Theorem 14. The maximal sum of oscillations of clipped energy after $A$ is bounded by

$$
C\left(A^{-1/200}+\sum_{N\ge A}c_N+\delta_A\log(2/\delta_A)\right).
$$

If the current series converges and the last term is sufficiently small at late times, every particle is confined. For example it suffices for the second condition that $N D_N\to0$ at any rate. This test alone concerns high energies. It does not establish uniform convergence on lower bands.

* **A single signed sum, Theorem 18.** For confinement, the blockwise series can be replaced by the supremum $p_A$ of one signed sum of the scalar current along a continuously drifting phase over a whole future interval. The phase has secant slopes in a fixed range and a frequency satisfying (51)–(52). It uses no actual particle coordinates. The consequence is control of net oscillation across all future windows. Small $p_A$ and a small transition term suffice.

## Outstanding

The original force assumption only gives bounded normalized annular readings directly. The extra decay, the small cumulative current bound and the small transition cost have not been obtained from that assumption in general. The proof does not give an open small-data class with relaxation in full 3D, or one arbitrarily small connected launch with a common all-time box and recurrent positive force gap after rigid motions. The paper makes no priority claim. No third party has checked these new arguments.

Use [HANDOFF.md](HANDOFF.md) for the proof order, [DEPENDENCIES.md](DEPENDENCIES.md) for inputs and the [audit](verify/AUDIT.md) for the controlled diagnostics. The review archive and its SHA-256 sidecar are local. No release or registry change is implied.
