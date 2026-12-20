---
unfiled: true
review:
  status: "pending"
---

# Reentry for 24C

This local draft concerns the isolated gravitational system in full 3D at kinetic index two. The project scope stays fixed. The receipt is local and unfiled, with provisional lane metadata. No shared record or publication request accompanies it.

Start with the [decision table](STATUS.md), [paper](paper/main.pdf) and [audit](verify/AUDIT.md). Run `./verify/reproduce.sh --with-inputs` in this directory. Keep generated review files in a separate working copy because the replay rejects extra files. The inventory in [PACKAGE.sha256](PACKAGE.sha256) binds every file except itself. The 63 [pinned inputs](verify/INPUTS.sha256) are part of the package.

## Mathematical reentry

### Growing echoes

Read [angular.tex](paper/angular.tex) and [chain.tex](paper/chain.tex) together. The incoming order \(N\), descent length and number of positive-frequency bands all grow like \(\log L\). The fixed-channel inverse Abel argument alone does not control their dependence on \(N\). The radial comparison (2.3) uses a low angular compression before taking the large radial frequency limit. In the nonzonal construction \(K=\mathscr F M_Q\mathscr F\) alternates between two sectors. Both leading lines are separated from every zonal subspace, so the final observation admits an arbitrary varying axis. The separate zonal construction uses a loop in the Legendre graph and weak escape of the normalized radial traces from finite-dimensional tangent spaces.

The first review target is Lemma 3, in particular the tail after band overlap starts and the weighted inverse across an interval endpoint. The second is the prefix estimate (3.5). The weight paid at the right end of an intermediate prefix cannot be replaced by the final weight in the nonlinear argument. The estimate needs \(b/w(T)\le L^{-2+u/10}\), with \(u<\min(1/200,\lambda_0/20)\). Here \(\lambda_0\) is from 17C Proposition 5. The proof takes \(\zeta=u/40\). Extending to arbitrarily small positive \(\beta\) requires a better propagation estimate for the self-interaction of the returning wave. The statement of [22A Theorem 9](verify/inputs/frontier_c_k2_modulated_equilibrium_sharpness/paper/amplification.tex) assumes \(1\le\beta\le q\). At zero rate bounded orbital stability on the confined ball already precludes divergence relative to every constant times \(\delta\).

For a prescribed odd degree, a dominant phase component and a pure spatial multipole at launch are possible. The added right inverse of spatial density uses the angular Hessian on each great circle. Removing the residual even **phase** packet needs a new amplification mechanism. The zero-azimuth gain is zero for an odd normal multiplier. A proportional descent along a ray of nonzero azimuth needs unbounded initial fast azimuth. A fixed phase degree bounds that index. Neither observation proves a general impossibility theorem.

### Positive horizons and the choice of an equilibrium

Keep three maps separate.

1. The finite list of 17C moments determines an even axisymmetric frozen potential. Its coefficients are fixed by the data. Theorem 4 of [range.tex](paper/range.tex) excludes a uniform extension past the virial power already on zero-torque spherical data. Inspect (4.2) first. Its first functional is controlled on fixed smooth tests. Compactness is invoked only after assuming finite rank.
2. The infinite radial selection on the rotational average retains a distribution in radial action and angular momentum magnitude. Apply it to the actual full solution in Theorem 5. The static choice uses the radial initial component and the finite-time spherical selection. The error estimate also permits energy matching by mass-preserving scaling.
3. A moving VRR mean describes dynamics in the space of plane normals. The polarized field is a linear response to that mean. A stationary realization at each time, or a comparison stable on longer intervals, has not been obtained.

Review Lemma 6 and (5.6)–(5.8) in [stability.tex](paper/stability.tex). They quantify the small transverse radius in Theorem 5. Simply setting \(b=\delta\) there violates the rough field and phase estimates. On the other hand test (5.9) uses one free evolution at launch and allows any angular fraction. The power-one upper and lower tests refer to exactly that same restricted class. A useful next objective is a direct estimate of the second-order plane-dependent mean on the full ball with its polarization retained, coupled with a decision on which tangent fields admit stationary realization. The finite-dimensional obstruction alone says nothing about the optimal unrestricted static fit.

### Slow changes of shape

Read [planes.tex](paper/planes.tex) from (6.1) through the choice of the two windows. There must be two patterns with different label dependence. The first derivative is invisible in the field, and the degree-four part of the second derivative survives. A nonzero quadrupole alone is insufficient. In (6.4) the cutoff first moment \(Z_c\) controls the translation kernel. Its slow derivative is paid from the scaled exterior energy, with no assumption on the distance traveled by the tail. This allows a fixed quadrupole with trivial orthogonal stabilizer and a relative neighborhood of nonsymmetric directions.

For that uniform-window proof fix the energy bound \(K\) first. Take physical amplitude to zero at fixed preparation accuracy and fixed diameter cutoff. Only then set cutoff equal to accuracy and send both to zero. Choose a single Gevrey approximation with slack and normalize once. A family of approximants becoming rougher as physical amplitude decreases would leave a gap in the fixed-radius statement.

The distinct route using [17C Theorem 14](verify/inputs/frontier_c_nonradial_3d_echo_and_modulation/paper/moving.tex) yields slow-time mean-square convergence on every fixed slow interval under the dynamical premises. Its exceptional sets cannot be thrown away to assert pointwise convergence. The mean-free limiting field vanishes in that theorem. The Gevrey static ceiling in 24C is for the ball allowing nonzero means. Establishing different **optimal** Gevrey powers in spherical and general symmetry would also require an autonomous superlinear lower bound in spherical symmetry.

### Continuation

[criterion.tex](paper/criterion.tex) gives sufficient tests on every stopped prefix. Plain unweighted block estimates with \(\rho>2\) suffice. At \(\rho>1\) the path-net test concerns only squared spatial force integrated over small balls and time. It is an additional concentration condition. To remove it one needs a phase-dynamical input, for example a bound on signed work through a fixed energy strip. Proposition 9 shows why bounding the absolute work from bounded density and the weaker unweighted energy alone does not work. The prescribed smooth sources there are not solutions.

## Contract line 3, verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

## Contract assessment for the next reader

1. The actual orbit results are for the classical isolated three-dimensional attractive system. The work control example has no dynamical status.
2. The star is pure, isotropic, compact and fixed with \(k=2\).
3. Mass, initial barycenter and momentum are exact in the chosen frame. Angular momentum is separately addressed in Section 7.
4. The launch constructions permit arbitrarily small phase \(C^1\) norms.
5. Interior support and positive slack preserve connected positivity, which is carried by the flow.
6. A compact phase box common to all future times has not been proved for these launches. The stopped estimates would suffice, and the slow argument tolerates an exterior tail.
7. The fitted lower bounds concern finite observations on amplitude-dependent orbits. They do not provide the required two infinite sequences with absolute positive gap on each orbit. The conditional convergence test has not been verified on an open set of launches.

**Rung 7 remains open.** All new arguments and imported project premises remain subject to independent review.

