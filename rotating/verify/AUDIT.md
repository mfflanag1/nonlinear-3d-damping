# Author checks for Forward III

Independent mathematical review is pending. Neither program integrates the nonlinear Cauchy equation. The proof uses no numerical bounds.

## Analytical checks

* The degree-two potential has zero energy-shell mean. This allows use of the [generalized Antonov inequality](https://arxiv.org/pdf/1007.4095#page=20) on the unprojected degree-two form. In the nonlinear estimate, tangency to energy-shell means comes instead from the Casimirs after normalization by \(\lambda=\epsilon X\). Inversion removes the translations. The case of smaller \(X\) is absorbed by the allowance \(C\epsilon^\nu\).
* The top eigenvalue is Lipschitz and bounded away from zero by an annular test. The angular integral of \(J L_i\) supplies \(j^2\delta_{i3}/3\). The linear density of the odd term vanishes. Thus both signs of the action weight enter the angular momentum, while the same weight generates the eigenfield. The nonlinear mass and angular corrections are smaller by \(\epsilon^\nu\) and supported on fixed compact interior sets.
* The compact primitive inverts only \(0,\pm 2\) in orbital azimuth. Its zero component uses vanishing period mean. Derivatives of \(p\) at vacuum are avoided by the interior patches and by using energy-preserving generators in the global integrations.
* Changing to the rotating frame subtracts \(\omega J\) from the scaled perturbing Hamiltonian. Applying the rotation generator to the Poisson equation gives the negative sign in \(U_{p(F-\{a,V\})}=-\omega\{V,J\}\). The energy derivative then uses the correction \(+2\epsilon\int h S\). Far from the stellar sublevel the unscaled mass and kinetic energy are \(O(\epsilon^2 X^2)\). This pays for the energy cutoff error.
* The bootstrap proves \(X^2\le C\epsilon^\nu e^{C\tau}\) until \(X=1\). Choosing \(Cc<\nu/2\) excludes such an exit before \(\tau=c\log(1/\epsilon)\). This coefficient depends on the construction. The mean-square statement uses the best constant on a complete period. It is valid arbitrarily late in the interval as amplitude decreases.

## Numerical checks

The scripts use stars with \(k=1.2,(1+\sqrt6)/2,2.5\), central relative potential one and density normalized so the Lane–Emden equation has coefficient one. Values are diagnostics in these units.

[Signed balance](balance.py) uses two disjoint radial windows, compact binding-energy cuts and eccentric orbits, integrating over both actions and radial anomaly. The field form includes the exterior multipole. A generalized eigenvalue and scalar root give the response and cancellation. Angular quadrature independently tests the response normalization. The smallest sampled modulus of the nonzero denominator exceeded 0.05. The relative change in the top eigenvalue was below 0.25% and the change in the balancing parameter below 0.32% between the final two resolutions. The reversed sign leaves a normalized momentum error above 2.4. See [log](balance.log).

An exploratory 10-function radial basis failed refinement at \(k=2.5\), with a 40% change in the eigenvalue. Keeping the basis fixed while changing action resolution moved the result by less than 0.3% there. The final program uses 26 and 34 Jacobi functions, with 44 and 68 nodes per action and explicit compact cuts in binding energy. The numerical eigenvalues are not certified and are never substituted into the proof.

[Primitive](primitive.py) tests a local trial quadrupole \(x_1^2-x_2^2\) with weight ratio one, using direct Cartesian trajectories, independently integrated radial averages and eight rotations per sample. Centered time differentiation of the reconstructed primitive gives relative errors at most \(1.1\,10^{-9}\) to displayed accuracy. Reversing apsidal advance makes the error greater than one. Reversing spin breaks the zero mean by at least 0.96. See [log](primitive.log). The local test exercises the cohomological identity independently of the global eigenvalue solve.
