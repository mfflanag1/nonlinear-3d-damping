# What has been checked

14 December 2026. Author verification only. Mathematical proofs and finite numerical tests have separate roles. The manuscript includes the earlier diameter argument from the twistmap manuscript. No earlier audit establishes the results here.

## Checkpoints in the argument

* The action comparison in §11 uses a graph of zero **two-step angle** increment. It need not be invariant. The two delays differ from the reference delay by a vanishing multiple of the sum of their absolute values, since the changes in energy and complex amplitude on that graph are themselves controlled by that sum. Thus even exact zeros cause no additive error. One free angle, five widths and two powers of the value difference give the seventh power.
* The time-6π phase difference is measured on a full-dimensional region by a bounded-time Lipschitz comparison. No uniform bound on late derivatives is needed. The comparison with the true solution differentiates the model solution, whose first derivatives are bounded on this fixed interval. Transport by the actual solution preserves volume.
* The kinetic energy difference has the same sign as the difference of positive squared field norms. The primitive of a decreasing function is concave. At vacuum the excess test energy makes a nonnegative contribution when the vacuum is filled. A signed surplus would have the wrong implication. For angular momentum dependence the torque bound controls the primitive without differentiating the phase profile at its edge.
* The exterior transverse sign comes from subtracting the oscillator with the same speed and turning radius. The two rotations in the moving passage have the same sign. At the axial saddle the transverse trace is below two. Both elliptic blocks have the same orientation so that the invariant quadratic form stays definite under small symplectic changes.
* In the six-dimensional argument, an exponentially close pair by itself only gives a supremum bound. Solving with the terminal five coordinates fixed gives the volume used in Lemma 6. The directions have radius exp(−2ξN), so taking the p-th root loses 10ξ/p in the exponent. The start of the local comparison is chosen before the long-time limit and may depend on ξ.
* The finite normal form leaves every balanced term in place, including cross terms between the two center planes. The angles can be kept comparably close by first fixing the order. No limit of arbitrarily high order at one fixed n is used. The reference orbit with a tail comes from a finite-dimensional fixed point, followed by a diagonal limit. Uniqueness is unnecessary.

## Numerical checks

| Script and log | Test | Control |
|---|---|---|
| [cert](cert.py) · [log](cert.log) | Symbolic period estimate and six stellar indices | Lower index outside the comparison and a weaker integral test |
| [passage](passage.py) · [log](passage.log) | Direct forced trajectories in a modified k=3/2 star | Use a centered rotation |
| [branches](branches.py) · [log](branches.log) | Two-point solution for the incoming branches on a model twist map | Remove the offset |
| [transverse](transverse.py) · [log](transverse.log) | Integrate the transverse Jacobi equation in lab time and compare the entire matrix with the two shears and two turns | Reverse the second turn, and test the other axial fixed point |
| [mixed](mixed.py) · [log](mixed.log) | Nonlinear six-dimensional symplectic map with resonant inverse-square forcing, mixed initial and terminal data, forward replay | Fix all five transverse coordinates initially and miss the final fiber |
| [normal](normal.py) · [log](normal.log) | Split unit multipliers, check divisors through degree eight, and measure the order of a conjugated Hamiltonian kick | Oppositely oriented planes and a generator of the wrong sign |
| [clockgap](clockgap.py) · [log](clockgap.log) | Direct three-dimensional flights over 6π on and near the angle graph | Freeze the displacement |
| [cancellation](cancellation.py) · [log](cancellation.log) | Tune a sign-changing potential to a delay zero and integrate independent moving-frame flights on either side | Replace the potential by its absolute value |
| [matched](matched.py) · [log](matched.log) | Lane–Emden mass, first moment, two energy formulas, velocity quadrature and vacuum contribution | Skip the energy dilation or reverse the vacuum sign |

The first three tests are inherited unchanged. The direct transverse matrix error was below 2 × 10⁻¹⁰. The trace splitting itself was only of order 10⁻⁷ to 10⁻⁶. An initial attempt missed the required relative tolerance on the weaker perturbation. The retained calculation solves the two reflected-angle equations directly and reduces the maximum integration step. It tests the exact matrix at finite displacement. The asymptotic coefficient is a scale comparison at those parameters. The entry-angle test found a maximum lab endpoint discrepancy below 3 × 10⁻⁹. Its off-axis probes sample two nearby points and cannot certify the full volume. The cancellation script uses a different signed profile and probes both sides of one zero.

The mixed problem and the conjugacy test are finite-dimensional examples. They do not certify a stable manifold, the normal form at every order, or a uniform radius for the true stellar map. The matched density check uses polynomial joins of finite differentiability in place of smooth cutoffs. It is an initial-data calculation. No script simulates nonlinear Vlasov–Poisson or verifies an infinite-time claim. No constant in the theorems depends on passing the tests.

## Reproduction

Run `sh verify/reproduce.sh` at the packet root with the reference interpreter. The portable version is in the ZIP readme. It checks SHA-256 manifests twice, runs the nine diagnostics in succession and compares their logs byte for byte, compiles with shell escape disabled and checks extracted text against the delivered PDF. Byte matching is environment specific.
