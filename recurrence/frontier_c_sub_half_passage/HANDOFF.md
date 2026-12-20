# Reentry · Action transport and common harmonic intervals

[Decision](STATUS.md) · [PDF](paper/main.pdf) · [Source](paper/main.tex) · [Author checks](verify/AUDIT.md) · [Contract](../angle_time/notes/CONTRACT.md)

**Rung 7 remains OPEN.** Keep the fixed trajectory, common future support and no point mass. The two rows in Theorem 1 are different hypotheses. A force singleton by itself does not identify the mean law in a harmonic interval.

## 1. What the half power costs

Start with the [unit calculation](paper/main.pdf#page=13). Each unit uses its own frozen chart for the observation and translation. The completed units are shifted by the integral of the moving frequency between their left ends. The unit bounds use continuous speed estimates and separated temporal samples at each fixed label. Only the sum of units needs twist.

In [Proposition 9](paper/main.pdf#page=15), follow the **same family of paths** on all subintervals. Paths leaving a larger patch after visiting a smaller patch cost \(O(Re^2)\) in volume. On the remaining paths let \(A\) majorize the integrated absolute action change divided by the root cost of any subinterval. Split the angular work at each time midpoint. One half supplies a free primitive, the other an action displacement. Both evaluation maps preserve volume.

At a node of length \(r\) divide the angular distance by \(r\). The integrated displacement in this distance is \(O(Ae_L)\). Smoothing the other half in action and angle at scales \(u,ru\) costs \(ur\sqrt D\) times its root cost up to a log. On the complementary set use \(D^{-1/2}\sqrt{Ae_L/u}\). With \(u^3=Ae_L/(r^2D^2)\) this gives (5.3). There is no permanent discarded cell and no test differentiated three times. The number of disjoint nodes exactly cancels \(r^{1/3}\) by Hölder. The band sum gains \(D^{-1/6}\). The two remaining logarithms come from the packet bound and the number of levels. At the root,
\[
 A\lesssim\ell+Re+\ell^2(ReA)^{1/3}.
\]
This works with \(e\le R^{-1}\ell^{-4}\) and \(A=O(\ell)\). The first row of (7.1) has different logarithms on its root and square costs.

**The next step needs the Poisson source.** Read [Theorem 18](paper/main.pdf#page=30) before seeking a better uniform estimate for bounded transported weights. Smooth radial pulses at distance \(K\), strength \(1/K\), translate a small elliptic neighborhood by one frequency cell per kick. A finite-order rotation argument suffices for \(\lfloor\sqrt K\rfloor\) kicks. The construction permits an arbitrarily small algebraic loss of volume and defeats every fixed \(q<1\) in (10.1). There is no self-consistent source in that calculation. A possible next test is to quantify cancellation of the accelerating cells in the actual radial current that determines the prescribed pulse itself. Distinguish the ordinary Poisson current from the action-weighted one. A uniform bound for arbitrary transported signs would also apply to the constructed signs.

## 2. Removing exceptional angular momenta

[Equation (6.2)](paper/main.pdf#page=17) differentiates the period with respect to both squared turns, at fixed interior squared radius before taking finite parts. At a critical label the affine moments of \(Q^{-3/2}\) vanish in that finite part. A supporting line for \(x^{5/3}\) with slope proportional to the chord of \(1/Q\) gives strictly negative mixed derivative unless the whole sweep is harmonic. The identity works on one slice. It bypasses differentiation of a mass law, a countability assumption on the fields and continuation from neighboring flat slices.

Strict mixed sign gives area \(O(\sigma)\) where the full gradient is of order \(\sigma\) or less. A chart with a small instantaneous error from an orbital mean has gradient modulus (6.4). In the frequency windows in [(6.6)](paper/main.pdf#page=18), use a count of the individual sample curves if \(D\sigma\le1\), and the continuous speed estimate on disjoint short intervals otherwise. On each piece of length of order \(R/D\) pick a fresh chart from its own mean square. At cost \(R^{-3/2}\) the gradient error is \(O(R^{-1/2})\). This is exactly the scale the absolute discard can afford. The window method uses no phase translation modulus from [the all-time shell work](../alltime_rigidity_sub_beta3/HANDOFF.md).

To move this restriction toward the first row one must improve the error in freezing the frequency or control a changing small-gradient region. A time-dependent indicator would add a source. A direct substitution of the first-row threshold into the anchor proof gives only \(R^{-1/3}\), larger than the discarded width. The distinction matters even for continua of genuine stationary fields by [Proposition 16](paper/main.pdf#page=28).

## 3. The residual field question

Use [the finite difference formula](paper/main.pdf#page=24). Freeze one endpoint law along the segment of potentials. The normalized fixed-law response converges uniformly along small-launch sequences. On common harmonic intervals \(r^3(P_2'-P_1')\) is affine in \(r^4\). The stellar gap forces a direct contribution of size comparable to the distance somewhere outside those intervals. The exact test (8.6) subtracts a circular step separately for each conserved \(j\).

In [Corollary 14](paper/main.pdf#page=25) a witnessing field can differ from the observing field. First compare the turns at fixed actions. The inner error gains the ratio of the turns. A short straddling sweep costs the cube of its radial length cutoff. In the remaining strip a grazing orbit pays a square-root residence fraction as well as the strip width. No lower bound on the sweep size and no finite component count enters. The outer edge can move slightly and small new intervals can appear.

The open case is a sequence of first exits with positive diameters tending to zero, for which the signed direct contribution remains comparable to the diameter at disputed radii. The theorem imposes a scale on such motion. It does not prove the edges obey that scale. A useful target is a signed improvement at grazing radii using the common marginals on all subpassages, where absolute values currently lose cancellation. Keep [Proposition 17](paper/main.pdf#page=29) in mind if a proposed argument identifies the law from the field and marginals alone.

## Local record

The [receipt](milestone.json) uses the historical provisional lane at revision zero. It was not enqueued or synced. The next review must cover this exact draft, particularly (5.2)–(5.4), the finite parts and sparse sampling in §6, (8.6)–(8.9), and the finite-order invariant in §10.
