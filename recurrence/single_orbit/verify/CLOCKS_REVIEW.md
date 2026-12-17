# Referee report on confinement by period averaging

I checked the proof in `clocks/main.tex` against the inputs in
`visits/main.tex`. I found no counterexample or missing estimate that
changes the theorem. The stated time, including the logarithmic loss,
follows under the spherical force and launch assumptions. My checks of
the main manuscript concern the inputs used here, not its independent
recurrence and derivative arguments.

## Clarifications worth making

* In the paragraph after Theorem 1, “the visits ... occur within this
  interval” can suggest existence of a later visit. The visits theorem
  gives a restriction on pairs of readings. Say that the exclusion
  window from launch and the guaranteed derivative observation lie
  within the confinement time. Indeed the comparison scale in visits
  satisfies \(\lambda\lesssim b_{\rm visits}\), and under the small
  ratio assumption \(\varepsilon\asymp\lambda>0\). Both specified
  delays are then \(O(\lambda^{-1})\). No upper bound on a return
  time follows.
* In §4 the analytic continuation discussion is dispensable. For
  fixed \(\ell\), sufficiently near zero from below the outer turn
  diverges and the turns are distinct. On compact subintervals the
  squared-turn formula gives \(C^1\) dependence, including at
  \(\ell=0\) by one-sided extension. Exterior travel alone makes
  the period unbounded, so the mean value theorem gives a point
  with nonzero energy derivative. Restricting to a neighborhood
  gives an open period range where §2 supplies a nondegenerate
  compact interval. This argument also covers a surface turn
  without splitting cases.
* To make the order of uniform choices explicit, first select the
  finite stellar cover and the compact energy ranges with collars.
  Then use a common inverse bound over the finitely many associated
  stellar period intervals and choose \(\delta\) and \(\varepsilon_0\).
  The compact sublevel used for the field estimates need only cover
  the cutoff. The comparison dynamics in §4 may use a larger fixed
  radial box, since the selected energies can be closer to zero.

## Inputs and regularity

The global speed bound in visits §2 uses a uniform integrable radial
force majorant and a bound at the beginning of each inward leg.
The fixed launch box and height give uniform mass and kinetic energy
bounds, and speeds control the density by transport. This reasoning
applies to the rotation average. For continuous nonnegative data
each occupied point contributes positive average on its rotation
orbit, so the bound extends to all particles and then to the closure.

The open-data argument in visits §9 gives the needed \(O(\varepsilon^2)\)
bound on the integrated convex error. In a sequence violating it,
the launch error in the orbit tests divided by the square root of
the later error tends to zero. The weak limit in §2 therefore still
has zero orbit mean. The strict inequality there has a uniform gap
because the stellar \(U_*'/r\) has positive minimum on the occupied
box and the density is bounded. Compactness of the normalized field
uses the exterior penalty, so it does not presuppose confinement.
When \(\lambda=0\) the collars imply \(V=0\) everywhere and the same
contradiction works with the potential pairing absent.

The mean value bound in visits §5 costs \(O(\lambda)\) in phase
\(L^2\) on the reference supports. Subtracting the two field laws
eliminates the stationary reference. Density and radial current of
the normalized difference are controlled in spatial \(L^2\) by the
speed bound. The radial derivative estimate follows from the Newton
Hessian bound and the time derivative from continuity. Enclosed mass
gives both pointwise bounds. The discarded density has mass
\(O(\varepsilon^2)\) and bounded height in space, hence field norm
\(O(\varepsilon^{5/3})\) before normalization. The cutoff does not
alter \(p^0\), and \(\chi\partial_w(bq)\) retains the cutoff outside
the derivative, as required in the subsequent pairing.

## Frequency estimates

In visits §3 the signs and strict margins for \(W''\) and \(-W'''\)
hold on fixed boxes, including the center by the central expansion.
The stellar fourth derivative is bounded at the surface because
\(k+3/2>2\). For the stellar memory estimate the moving-turn bound
at exponent \(3/4\) leaves an integrable arcsine power at both ends.
Its tensor increment after the action weight has majorant proportional
to \(s^{3/4}d^{1/4}(1-d)^{-1/2}\) times the scaled shift to power
\(3/4\). The cutoff slope increment permits every exponent below
\(\min(1,k-1/2)\), including the borderline logarithmic case by
taking a strict inequality. Thus some \(\sigma>1/2\) works. Summing
the weighted \(L^2_t\) costs \(\sum |l|^{-3/2}\), and the weighted
estimate gives \(L^1_t\) even in Hilbert–Schmidt norm.

For the changed comparison only three derivatives of the potential
are used in this step. Differentiating the launch density once on
the annulus costs \(O(\delta)\) by compact support and the \(C^1\)
bound. Poisson gives the requisite third derivative there, with
unchanged central force and an explicit exterior tail. The simplex
formula then controls \(u_s\) and the action Jacobian. At fixed
harmonic the tensor majorant \(Cs^{3/2}d(1-d)^{-1/2}\) is integrable
in \(d\), uniformly on a bounded frequency range. Turn convergence
at regular actions gives convergence of the sine vectors in \(X\)
by dominated convergence away from zero inner turn, followed by
the weighted integral in \(d\). No convergence of derivatives of
\(h_E\) enters. Plancherel gives the same summable unweighted
harmonic costs and the transform derivative costs \(Cy^{-3/2}\).

The finite projection argument uses compactness of the entire image
including its limit at infinity. A small complementary output block
suffices for the Schur complement. The bounded analytic determinant
has a nonzero interior value near infinity, so the disk mean and
Fatou argument excludes positive boundary zero measure. On a
compact positive period interval only finitely many stellar
harmonics can be exceptional. For the comparison transform, at any
fixed real frequency the contributing indices have magnitudes in
a fixed ratio range, making the sum of reciprocal magnitudes bounded.
The averaged discrepancy is uniform in \(T\). Moving the period by
\(c_2T^{-2}\) costs at most \(C c_2 T^{3/2}\sqrt T\,T^{-2}\) for
the harmonics inverted. Higher harmonics never require inversion.

## Folded forcing and point evaluation

At fixed \(u\) all active \(s\) are comparable to \(u_{\max}-u\).
The condition \(s(1-d)\le r^2\) therefore bounds the weighted fiber
measure by \(C\min(s_*^2,s_*r^2)\), where \(s_*=u_{\max}-u\).
Combining with the ball coefficient and \(r^{-2}\) gives the
claimed \(C/(r|l|)\). The zero harmonic follows by orthogonal
projection of the ball indicator and vanishes for \(J_0B\) in the
sense that this source has zero mean. The comparable harmonics
give integrals \(CT/|l|\) for the squared denominator and
\(C\log(2+|n|T)/|l|\) for the absolute denominator. Small harmonics
off this range cost at worst \(C\log(2+|n|)/|n|\) in the latter sum.
The exterior \(r^{-2}\) tail of the mean is essential for the global
\(X\) bound in the first estimate.

For the nonlinear term, the square of the force majorant is bounded
by \(C D_\varepsilon\), giving the folded product bound by Jensen.
At fixed \(r,\ell\), root differentiation gives turn derivatives
bounded by a constant times the respective turn times
\(|w|/(c-a)\). Near coalescence the factorization of \(H\) supplies
the compensating small radial speed. Removing an integer number of
periods works for the radius even when the Cartesian orbit precesses.
Only bounded-time Cartesian derivatives and a bounded period
derivative are needed.

After changing to the terminal phase point the truncated inverse
radius integrates over a period against the arcsine weight. Splitting
at \(y=\varepsilon^{4/3}/c\) when this lies below one gives the
logarithm. When it exceeds one the constant truncation is already
bounded by \(1/\sqrt c\). The terminal velocity integral of
\(e^{-1/2}\) is finite in three dimensions. Cauchy–Schwarz thus costs
\(\varepsilon T^{3/2}(TL)^{1/2}=T^{-1}L^{-5/2}\).
The derivative on the cutoff is accounted for. For each finite fold
the input has bounded phase derivatives on the compact sublevel,
so the convolution and Fourier identity can first be taken at fixed
parameters. The estimate itself uses no such derivative bound.

The resolvent equation has the correct endpoint sign and positive
\(1/T\) correction. The low-mode endpoint errors have square sum
\(O(T^{-1})\). Closing the seam costs \(O(N^{-1})\) in \(X\) and
the derivative controls the tail above \(\sqrt T\). For evaluation,
spatial averaging multiplies \(X\) errors by \(O(\sqrt T/r)\).
The seam and Fejér errors are small enough even after this loss.
Summing the endpoint estimate through \(T^2\) costs one logarithm,
and the response term costs the same by Cauchy–Schwarz using the
full folded \(L^2\) bound. This explains why the upper Fourier
cutoff in evaluation can exceed the inversion range.

## Traversal

The energy bands give a uniform positive speed floor near the
center whenever a trajectory enters it. Strict convexity of \(r^2\)
there and bounded speed give the stated duration and separation
of visits to smaller balls. Dyadic summation bounds the work even
for a diameter, where \(w\) need only be defined almost everywhere.
The comparison system in \(r^2,rw,E^0\) has the displayed equations
and conserved \(\ell\). Its derivative grows at most linearly by
period removal on the noncircular band. Varying the initial point
along the actual path then costs \(C\varepsilon T^2\). The identity
with \(\sqrt{Y^2+\ell}\) recovers a linear radius error uniformly
down to zero without dividing by small angular momentum.

With \(\Delta=O(T^{-1}L^{-3})\) the omitted central work per unit
time after normalization is \(O(T^{-1/2})\). The other errors
\(\Delta\sqrt T+\sqrt\Delta\log(2+T)\) are also \(O(T^{-1/2})\).
The mean force integrates to zero over the comparison period.
Integrating the oscillatory point bound against \(|W|/R\) costs
the second logarithm, yielding the stated block gain.

The primitive of the good energy indicator avoids any component
count or monotonicity assumption. Its total change across the
traversal equals the measure of the good set. A block meeting that
set starts within \(C\varepsilon T\) in period, which is admissible
since \(\varepsilon T^3=L^{-3}\). A block missing it has zero net
primitive change by continuity. The unfinished block costs
\(O(\varepsilon T)=o(1)\). Consequently the crossing time is at least
\(c\varepsilon^{-1}\sqrt T/\log^2(2+T)\), which gives precisely
\(c'\varepsilon^{-7/6}L^{-5/2}\). The finite cover leaves a fixed
negative energy margin after the potential shift. Reversal preserves
the launch penalty because the comparison is even in velocity.
