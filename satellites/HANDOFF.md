# Forward V — review guide

Read [the manuscript](paper/main.pdf) independently of the other forward papers. No numerical estimates are premises.

1. Verify the linearized centered map with central value prescribed. The radial solution uses the initial condition at zero. Only the nonradial part is extended as a decaying potential. The translation vectors have a nonsingular moment matrix.
2. Inspect (4) with all three length, velocity and mass scales different. Verify the force identity (3), the scalar root for the speed and equality of the affine coefficients with the actual external gradients. No continuous choice of a speed root is required.
3. Check global classical regularity at the component boundaries and vacuum gaps. A single Jacobi law imposed over the entire unbounded exterior would be invalid here.
4. Check the phase prefactor and both subsequent scalings. Mass and energy match exactly, and total angular momentum is small but strictly nonzero. The component diameters and separation both grow as the family approaches the reference star.
5. The tide is much smaller than the centrifugal contribution. An absolute first-order error for the full input would not suffice. Test the subtraction of two solutions with the same axisymmetric forcing. Check that harmonicity of the limiting incident tide yields a nontrivial homogeneous radial ODE solution in every inner ball.
6. For Theorem 2 check the velocity integration, the compactness of the normalized angular derivative of the potential and the center constraint. Isotropy in the rotating velocity is an essential hypothesis. Anisotropic velocity laws are the natural next case.

Run `sh verify/reproduce.sh` on a disposable copy. The manifest covers the paper, PDF, tests, logs, reproduction script and reports. It excludes build intermediates.
