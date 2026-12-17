# Smooth launches and the force criterion

The open-data decision remains unresolved. All proofs are local to this directory except the conditional use of the forward criterion in [Slow band](../../../slow_band/paper/main.tex). The calculations are proposed results for review.

* [Spherical obstruction](spherical.md) rules out uniform propagation of smooth cutoff norms with 22 derivatives in a full neighborhood near the star. The launches are spherical, small in every fixed root order on the collar and can have varying force immediately. The obstruction tolerates arbitrary changes of depth and velocity-affine frames at each time under the stated uniform nondegeneracy. Its fifth harmonic measures a velocity polynomial, not a spatial multipole.
* [Pointwise obstruction](edge.md) first develops the needed radial expansion in the section on travel time. For nonspherical phase data with spherical force it also proves loss of regularity on whole intervals arbitrarily far into the future. These examples have exactly stellar forces. Both obstructions concern nonintegral $k+5/2$.
* [Direct estimate](trim.md) applies at every index. Over each unit interval on a provisional bounded-density solution the direct integrated force from launch labels of cutoff depth below $d$ and angular momentum magnitude below $b$ costs $O(d^{k+1}b)$. It uses the true flow and removes shrinking layers in a sufficient forward test. There is no uniform small bound on the retained sum proved here.

Run the following from this directory for the numerical and algebraic checks. The requested priority adjustment was attempted but the host denied setpriority. The script ran with one worker and both thread limits. It checks the degree-five moment, the Abel leading integral, finite difference signs and integral-power negative controls. It does not simulate the dynamics.

    nice -n 10 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /Users/maxf/miniforge3/bin/python3 -B check.py

## Dynamic tests

* [Exact quadratic integrals](QUADRATIC.md) proves a rigidity theorem on the whole forward ray, including arbitrary spin and anisotropy. The first proof treats common periodicity. The last two sections remove it, including periodicity of the density, and give an alternative surface-volume criterion for the vacuum matching. The polynomial transport identity must hold on an open velocity fiber at every occupied spatial point. The script quadratic_check.py checks the angular projections and biharmonic contraction exactly.
* [Moving arcs](ARC.md) gives a finite-time bound for third derivatives integrated over a moving arc and rules out narrow vertically harmonic Kepler tori. A single path is not covered.
* [Screened torus](MARKER.md) gives stationary signed inversion, positive realization with a transiting reserve and two exterior obstructions.
* spin.py is a separate exploratory calculation based on envelope/verify/cartesian.py. It found a nine-dimensional residual kernel for a weaker exterior jet test. No theorem here depends on the calculation or on normalization of those residual directions.

## Full velocity ellipsoids

The proposed extension of Envelope uses **three notes together**:

1. [QUADRATIC.md](QUADRATIC.md), equations (1)–(4) as applicable, the vacuum continuation, angular compatibility test and final surface-volume argument. These steps use only the local equations. The periodic and full-ray averaging proofs are not needed in this application.
2. [EVEN.md](EVEN.md), radial gauge, uniform finite-type bounds, exterior biharmonic rule, even angular modes of the spatial and temporal comparisons, and the last section on local rigidity and uniform restarts.
3. [GENERAL.md](GENERAL.md), extra angular modes, hidden dipole estimate (6), the linear tensor in the local argument, and regularity audit. Replace the inversion assumption in the second note by this extension.

The result under review is that the assumptions of [Envelope, Theorem 1](../../../envelope/paper/main.tex) suffice without either of its two spin/initial ball restrictions to force uniform rotation of the **field**. The fixed ellipsoid coefficient conclusions of that theorem are not claimed. Phase $C^1$ smallness alone does not control ellipsoid geometry, and this does not settle arbitrary confined dynamics. The exact tests quadratic_check.py and envelope_check.py passed with the requested serial, low-priority setup. These algebra checks are not an independent proof review.

The auxiliary exploratory spin.py is excluded from the proof. Its residual directions indicated the need to change variables from centered velocity to the uncentered defining polynomial.
