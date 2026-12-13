# Author checks for Forward V

The exact relative equilibria and their interior field asymptotic are manuscript arguments. Neither diagnostic constructs the full nonlinear coupled Vlasov–Poisson orbit.

## Analytical checks

* The starting comparison is [Campos, del Pino and Dolbeault](https://arxiv.org/pdf/1001.4866), especially their discussion of relative equilibria and componentwise supports. This proof does not infer uniformity as mass tends to zero from a theorem at fixed masses.
* Normalize the local velocity by \(b_i^2=\mu_i/a_i\). The phase prefactor \(\mu_i/(a_i^3 b_i^3)\) gives the correct density and local potential. At \(a=m^{-6/5}\) and \(D=m^{-17/10}\) the companion velocity derivative costs \(m^{1/5}\), the normalized tide costs \(m^{1/2}\) and the leading total angular momentum costs \(m^{3/20}\). The velocities stay bounded. First normalize mass, then use a mass-preserving dilation tending to one to match the negative total energy. The second scaling shifts the companion centers by a relative little-oh term.
* In the kernel proof, the affine multiplier vanishes by antisymmetry. The degree-one radial coefficient \(U_*'\) gives the comparison function and the exact kernel from translations. The proof never divides by a derivative of the mass along a family of isolated polytropes.
* At the center, each positive Newton Hessian from a source near one end of axis one gives \(3e_1e_1^t-I\) after scaling. The two half factors add. Subtracting the rotation average gives \(3M(x_1^2-x_2^2)/2\). The response map is differentiated between two nearby inputs, which removes the larger axisymmetric contribution.
* The average-velocity law gives exactly \(J_3=\Omega\int|x_\perp|^2\rho\). The zero-angular-momentum problem cannot be solved by this rigidly isotropic prescription.

## Diagnostics

[Tidal response](tide.py) uses both a regular radial ODE with exterior matching and a discretized Green integral on actual stars. Kinetic indices 1.2, 1.5, 2.5 and 3.4 include the mass-critical density exponent three and a very extended near-endpoint example. Central gain ranges from 4.20 to 5.35. The largest fine-grid relative mismatch is below \(7.4\,10^{-4}\). The dipole matching coefficient is below \(5\,10^{-14}\) in magnitude as required for translations. Reversing the sign of self-gravity gives relative error above 0.92. [Log](tide.log)

[Primary response](primary.py) independently solves a nonlinear angular truncation through degree six with two ideal spherical companions and a centrifugal term. Moving the nominal sources from three to nine stellar radii decreases the relative discrepancy of the interior degree-two response from its linear prediction by more than a factor of ten for all three indices. The fine discrepancy is below \(3.6\,10^{-4}\). Moving both sources onto the rotation axis suppresses the signal below \(4\,10^{-16}\) in the same normalization. The check does not solve for deformed companion profiles or the exact orbital speed. [Log](primary.log)
