# 19B · Audit of the terminal construction and tail estimates

19 December 2026 · [Paper](../paper/main.pdf) · [Claims](../STATUS.md) · [Proof guide](../HANDOFF.md)

**Rung 7 remains open.** All new conclusions require independent mathematical review. The rational and numerical checks provide zero proof inputs.

## Mathematical review points

* **Order of choices.** The reference, distant annulus and negative buffer are fixed first. Take the nearby equilibrium, then all separated frequency and angular momentum windows, then one small \(\eta\). Every finite terminal problem uses the complete train. Taking the terminal time to infinity does not change the prescribed scattering data.
* **Boundary kernel.** The derivative \(\partial_w R_d\) at fixed mean motion varies \(J\). The forcing derivative before the change of coordinates is at fixed \(J\). They must be kept distinct. The vector field used on the boundary annihilates the source radius. Near degeneracy, time integration precedes the remaining bounded volume integration. The estimate of the reciprocal square uses the small-sublevel measure once.
* **Endpoint.** The powers balance at \(\gamma=6/7\). The dyadic delay blocks have summable exponential weights. Smallness of \(\eta\) absorbs the equal-power response. The loss in the background estimate is \((1+t)^a\), \(a=1-\gamma\).
* **Nonlinear limit.** Energy coercivity is used for the transported nonnegative background. The signed oscillatory packet is controlled by its own field. The comparison of trajectories controls the derivative of the packet difference in the quadratic term. Check the integrable \(C^1\) tail of the composed flows, the image of the negative energy sublevel and the disjoint \(J\) windows when assigning nonnegative tags.
* **Signal recovery.** For a distant radial observation the time kernel is integrable even for labels crossing the interior. The Kepler comparison at \(J=0\) is a limit of passage integrals. The true orbit crosses the regular stellar center. The velocity factor cancels the stationary point in the first integration by parts. For (1.3) subtract the two delayed response integrals before taking their norms. The maximizing times for the two tests may differ.
* **Obstruction.** The critical distinction is between the field of transported tags in the full solution and the solution of a different launch with tags removed. The estimate controls the former. The bridge monopole is a time-zero obstruction to iterating a decreasing force bound against the pure field. It is not a universal lower bound on bridge mass or on future feedback.

## Independent finite checks

[Exact arithmetic](exact.py) and [log](exact.log) parameterize Kepler eccentric-anomaly increments by rational half-angle tangents. They test the weighted radial Jacobian and lag derivative for both radial turns and interior points. The controls freeze the anomaly or omit its time derivative. Additional checks cover the endpoint balance, Gevrey powers, dilation of the kinetic and common-speed bounds, width exponents, separated angular momenta and radial field energy. Changing the exponent below the tested range, dropping a factor, overlapping intervals and omitting the exterior energy each fail their corresponding test.

[Numerical probes](numerical.py) and [log](numerical.log) solve Kepler's equation and vary velocities at fixed frequency by finite differences. They compare the lag derivative, small-sublevel fractions, the truncated reciprocal-square integral, the eccentric first moment computed two ways, paired focusing and half-beat cancellation, Fourier angular fitting, and the power of a quadratic stationary phase integral with a Gaussian weight. Controls reverse the lag, freeze a velocity column, remove eccentricity, reverse the shift, omit the half beat, ignore translations or remove the velocity factors. These are local computations in explicit test models. They do not check convergence of the infinite family by simulation or assert an optimal exponent for all data.

## Offline reproduction

Run `sh verify/reproduce.sh --with-inputs` from this package. Python 3.10 or newer with the standard library, a pdfLaTeX installation with the packages named in the source, and Poppler's `pdfinfo`, `pdftotext` and `pdftoppm` are required. The run uses no network, shell escape or package installation. Offline means all source dependencies are installed locally. Byte identity is tested against the bundled PDF on the current toolchain. Different fonts or TeX versions may change bytes.

1. Check the exact file set, reject symlinks, verify [the inventory](../PACKAGE.sha256), and check that the unfiled [receipt](../milestone.json) binds the same evidence. The manifest covers every payload except itself. The receipt covers the other payloads except that manifest to avoid a circular digest.
2. With `--with-inputs`, verify the hashes in [INPUTS.sha256](INPUTS.sha256) and compare the third line of the contract verbatim to the manuscript source, status and handoff. Without the flag the pin list is checked locally and the neighboring files are not needed.
3. Run both independent Python programs with isolated imports, bytecode disabled and warnings treated as errors. Compare their complete standard output with the reference logs and reject output on standard error.
4. Build in two fresh local directories in succession. Each build runs three passes with fixed dates, a suppressed PDF trailer ID and a local cache. Reject unstable auxiliary files, final warnings, underfull or overfull boxes, missing characters and unresolved references. Extract and rasterize every page, test text and ink coverage, check result numbering and compare the PDF and [build report](build.log) to the stored bytes.
5. Clean only the temporary replay tree and recheck the inventory.

The dated local record is a pending proposal. There is no filing, submission or release authorization. These checks do not constitute peer review, a proof certificate, a simulation of the full dynamics or a check of an infinite-time limit.
