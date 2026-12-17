# Author checks for the single-orbit packet

16 December 2026 · Internal research review · Independent proof audit pending

The five drafts contain proposed proofs. The checks below test selected implications and formulae. They do not certify the complete proofs. No human endorsement, independent external model verdict or validation of priority is implied. Earlier audit conclusions do not transfer to new arguments. [Claim limits](../STATUS.md) and [proof map](../DEPENDENCIES.md) are part of the packet.

## Reproduction

In the extracted package run `sh verify/reproduce.sh`. The script checks both SHA-256 lists before and after, runs the 14 scripts serially with warnings as errors, compares stdout byte for byte, builds each of the five papers three times in private scratch, rejects warnings, bad boxes, missing characters and unresolved references, then compares layout-preserving extracted text with the shipped PDF. It does not compare newly typeset PDF bytes. Scratch is a new directory under a sibling work/single_orbit. Run from the package root. A relocated interpreter can be specified with `SINGLE_ORBIT_PYTHON`. Checks use Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3, SymPy 1.14.0, mpmath 1.3.0, pdfTeX 1.40.29 and Poppler 26.02.0. Byte-level numerical logs can differ on other platforms.

The package contains five TeX files and the corresponding PDFs, 68 pages in total. Contact sheets were inspected for gross layout problems. The final period paper puts all four references together on page 14. A layout check is separate from a formula review. The local ZIP digest is outside the archive. PACKAGE.sha256 binds the documents and the verification manifest. The latter binds code, logs and the internal review notes. The ZIP omits evolving exploratory branches, scratch, and the post-build receipt.

## What was checked

| Script | Independent comparison | Deliberately defective control |
|---|---|---|
| [nested](nested.py) | Central Lane–Emden series at $n=3$, Plummer matching and Abel gradient under nested scales | A single transition fails to gain the gradient factor |
| [torus](torus.py) | Direct Laplacian versus shifted monomials and numerical velocity integration | Dropping the energy shift or an angular factor |
| [transit](transit.py) | Real stellar ODE and Cartesian return for the action splitting | Using $2Dj$ in place of $4Dj$ for the accumulated angle |
| [orbits](orbits.py) | Timed Cartesian crossings compared with the squared-turn change of variables and mixed derivative | Doubled normalization |
| [kernel](kernel.py) | Real orbit time correlation versus harmonic correlation, and period folding | Wrong sign, half size and omitted seam |
| [crossing](crossing.py) | Backward flight and direct momentum integration versus a sum over frequency roots | Omitting the phase derivative |
| [virial](virial.py) | Evolve a compressed graph numerically, difference the primitive integrals and compare with their derived derivatives | Omitting the weight derivative |
| [compression](compression.py) | Recover projected slope and inverse derivative by launching neighboring characteristics and inverting their finite-difference Jacobian | Reverse the twist term in the logarithmic equation |
| [tilt](tilt.py) | Minimize over all branches of an exactly folded kinetic graph, change the output canonical chart and compare enclosed area | Keep only the first branch |
| [shear](shear.py) | Integrate the velocity source and enclosed mass separately, then differentiate the first stellar iterate along an orbit | Omit the Poisson response from the second iterate |
| [calibration](calibration.py) | Direct minimization through multiple folds versus time integration of the discrepancy in terminal momentum | Replace the quadratic discrepancy by a difference of kinetic energies |
| [commutator](commutator.py) | Difference translated integrals at a changing action scale and compare with the derivative kernel | Reuse the original smoothing kernel |
| [winding](winding.py) | Cartesian polygon area versus solving for every crossing of a ray, up to 64 turns | Omit the winding contribution of the interior |
| [monodromy](monodromy.py) | Time the radial period by Cartesian events and integrate the physical variational equation, checking the unit multipliers and nilpotent shear | Omit the centrifugal derivative |

The stellar checks include indices close to both ends of the open interval. For example the feedback calculation compares at $k=1.02,1.5,2.35,3.47$ with second-iterate relative discrepancies below $3\times10^{-9}$. The compression check tests both twist signs. The comparison with the wrong sign has absolute error above one. The periodic-orbit monodromy errors are below $8\times10^{-9}$ for the four tested stars. This checks a finite-period input and does not establish the uniform compactness argument. The 64-turn example has corrected action about 0.327 at width 0.001875. The interior correction is about 482.55. The kinetic cylinder, smooth-kernel and spiral models test local analytic steps. They are **not** self-consistent stellar evolutions.

### Corrections made during testing

A factor of two in the central series test and tuple handling in orbital test code were corrected before retaining the logs. Near the first caustic the 108-node time quadrature for the trajectory starting at 3.14 missed the target error. Increasing to 240 nodes gives about $1.94\times10^{-10}$ under the same $3\times10^{-10}$ threshold. At width 0.0025 the curved-frequency commutator had relative error 0.0257, above 0.024. The retained test keeps that scale, adds width 0.000625 with relative error 0.00643, and requires successive reductions and the same final tolerance. The bad kernel remains far outside tolerance. No theorem depends on those decimal tolerances.

The main checks use reduced priority, one numerical thread and disabled bytecode. During exploration two small sandboxed pilot invocations used normal priority when the system denied the priority adjustment. The nine exploratory checks were subsequently run serially at reduced priority. Their results remain outside the proof archive. The earlier packages were used read-only.

## Internal review record

Built-in Codex subagents checked assigned portions at checkpoints. Reports refer to drafts in progress, so some line numbers precede edits. They are included for the objections and scope, not as certificates. The [visits review](VISITS_REVIEW.md) and [growth review](GROWTH_REVIEW.md) cover the energy comparison, two-visit split and local regularity observation. The [clock review](CLOCKS_REVIEW.md) covers the period average. The [period](PERIODS_REVIEW.md), [power](POWER_REVIEW.md) and [shape](SHAPES_REVIEW.md) reports concern the other two branches.

For the force minimum, read the [geometry](FOLD_GEOMETRY_REVIEW.md), [primitive identity](FOLD_VIRIAL_REVIEW.md) and [packet](FOLD_PACKET_REVIEW.md) reports. The launch-angle step, collars, terminal area, fixed prefix, comparison with zero potential and variable packet tests were singled out for challenge. Strict observation conditions may describe an empty set for a poorly chosen observation. Corollary 9 specifies concrete directions with usable tests.

The general velocity profile in Theorem 11 received three separate checks. The [terminal geometry](SHEAR_ENDPOINT_REVIEW.md) needs a common physical action even between disconnected parts of a circle. The [minimum comparison](CALIBRATION_REVIEW.md) allows angular atoms. The [difference identity](DEFECT_VIRIAL_REVIEW.md) uses the corrected smoothing kernel, angular mean cancellation, and the limits at bounded and unbounded slow times. The [winding check](WINDING_REVIEW.md) addressed the argument for Theorem 14 before final typesetting. An additional internal reading of Corollary 15 checked the moving-radius estimate away from zero, recurrence in the compactified base, the physical tangent direction and the exponent in the product, conditional on Theorem 14. A fresh line-by-line review of the integrated proof is still needed.

The most consequential unresolved scientific step is the passage from a signed action defect and an estimate involving possibly large phase derivatives to an all-time statement in force alone. Exact absence of a second extremum is compatible with both arbitrarily close visits and evolution to a different field. Neither the finite support estimate nor the selected trajectories resolve the all-particle question.
