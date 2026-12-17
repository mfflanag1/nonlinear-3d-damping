# Reentry for the circular paper

Keep the [scope and baseline](../../handoff/CODEX.md). Do not edit the pinned inputs. Run `sh verify/reproduce.sh` here. The compact [XXVI geometry](../square/stellar_twist/) is a separate review edition. This calculation is keyed to the numbering of [the longer XXVI](../square/twist/paper/main.tex).

## Verification order

1. Read Theorem 1 and §2. Check the two-dimensional velocity integration at a contact and the logarithmic modulus of the radial Poisson source. The mixed t² density cancels by oddness and harmonic order. A size bound without cancellation does not give the stated quadratic coefficients.
2. Inspect the exact use of XXV in §3. The interior estimates must apply after contact patches have been removed. At j = 0 the periodic matrix is kept together. At a circle the nonzero angular momentum permits separate projections. The output depends on a positive power, however small.
3. Check the adjoint rows of §§5–6, the homogeneous lifts and the argument recovering the reverse coupling by positivity. Use the equations for the lifted kernel vector before adding the solution forced in the complement.
4. Check the outward refinement in lines 913–996. It uses point evaluation of a spatial Green function in addition to its energy norm. The two estimates play different roles. The original order-7/4 energy error by itself is insufficient.

## Next target

Start with one outward first harmonic and a single regular overlap. At positive distance of order ε on the outer side there is no circular resonant slice. For a kernel vector with a nonzero first coefficient, the mixed density against a Lipschitz evaluation test can begin at order t^(3/2). Subtracting the constant and linear terms then leaves an ε^(3/2) contribution. The extra half power in the last part of §6 is lost. Separate this explicit fractional term and project its potential onto the regular resonant trace before estimating the remaining nonlinear forcing. Do not assign a sign from an inner slice where there is none.

A different unresolved case has a multiple positive first shift with a quadratic contact, where real and dissipative second eigenspaces coexist. Elimination can put an order-√ε component into the latter. A small source on the real rows alone does not control this term at height ε³. Before attempting the endpoint geometries, either improve the source on the damped rows or exhibit an identity cancelling this coupling.

The [crossing work](../transmission/HANDOFF.md) is logically separate. A frequency exclusion under an imposed envelope cannot replace an actual crossing and a mechanism to repeat it.
