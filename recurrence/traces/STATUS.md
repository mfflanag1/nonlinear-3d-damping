# Rapid damping with prescribed observations in a compact star

14 December 2026 · Proposed mathematical proofs · Author checks only · Independent review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Review guide](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Inputs](DEPENDENCIES.md) · [Starting questions](ROUTES.md)

**Rung 7 remains open for a single small confined star.** This work studies spherical force in three dimensions, with no point mass, at each fixed isotropic Lane–Emden star of kinetic index \(1<k<7/2\). It treats two different sets of initial data. Convergence is proved in the manuscript for selected data only. For the proposed shear itself there is a new forward estimate on growing intervals.

## What happens to the actual shear?

Start the star with mean velocity \(\epsilon b(r)x/r\). The standard example is \(b=r\). Let \(e>0\) be the excess energy over the reference star and let \(K(t)\) be the kinetic energy in the local mean radial velocity. This subtracts the velocity dispersion at each radius.

* **Theorem 12.** For nearby spherical rearrangements on a common box with the same superlevel areas on every positive angular momentum slice, \(K\le e\). Equality occurs precisely for radial velocity shifts of the star. Measuring the expansion moment \(\int x\cdot v f\) and the moment of inertia distinguishes the uniform shear within this equality class.
* **Theorem 16 and Corollary 17.** Take any fixed smooth nonzero shift profile and sufficiently small \(|\epsilon|>0\). The actual nonlinear evolution stays in a common compact phase box through \(c_0/|\epsilon|\). For the exact shift,
  \[
  (e-K(t))/e\ \asymp\ \min(t^2,1),\qquad 0\le t\le c_1/\sqrt{|\epsilon|}.
  \]
  In particular it never returns to a pure velocity shift on that interval after launch. Formula (50) gives the exact initial curvature including pressure and gravity. On any interval starting at fixed \(\tau>0\) and ending at \(c_1/\sqrt{|\epsilon|}\) the deficit is stable in a relative neighborhood with the stated slice, energy and support constraints. Theorem 16 gives a further weighted-force criterion within the confinement interval. Constants may depend on the profile and star.
* **Lemma 13, Theorem 14 and Lemma 15.** Every nonzero radial velocity shift excites arbitrarily high temporal frequencies in the zero-orbit-mean radial linearization. Above a finite star-dependent threshold the spectrum is absolutely continuous and solutions scatter strongly to free motion in the weighted phase norm. The threshold is qualitative. Low frequency eigenmodes remain possible. A moving test detects a nonzero part of the escaping linear signal on the nonlinear orbit. No spectral exclusion or computer-assisted premise enters.

## What can other initial data imitate?

* **Theorem 1 and Corollary 2.** Choose finitely many distinct space-time events with \(0<r_i<r_c^*\) and finite \(t_i\ge0\), where the stellar circular energy at \(r_c^*\) equals the cutoff. At fixed sufficiently small positive excess \(e\), one can prescribe the mass changes within \(c\sqrt e\) and fluxes within any fixed multiple of \(\sqrt e\). The smallness threshold depends on that multiple and on the list. In particular, other initial data can match the exact shear's energy, all its positive angular momentum slice areas, and its initial enclosed masses and fluxes at every sampled radius. For a fixed finite family in the construction their expansion moments still differ from the shear by at least \(c|\epsilon|\).
* The selected classical solutions have common all-future support bounds, zero center, momentum and spin, and connected positive sets with connected velocity fibers. Their initial phase \(C^1\) error tends to zero. At each time, positive superlevel disks have exactly the stellar areas on each positive angular momentum slice. The fields converge to nearby stationary fields at a prescribed stretched exponential rate \(e^{-c t^\gamma}\), \(0<\gamma<1\). They still differ arbitrarily late and obey no exponential bound. The integrated minimum projected variation of material contours divided by time tends to a positive number of order \(\sqrt e\). The phase limit is weak and loses squared norm.
* **Theorem 3.** At finitely many such radii, the scaled mass histories can approximate arbitrary \(C^1\) histories to fixed accuracy on a fixed time interval. This gives no bounds uniform in horizon, accuracy or number of sensors.

At the end of §13 a conserved angular momentum multiplier gives distributions without an axis of symmetry having exactly the same spherical forces. Those slice statements refer to the simultaneous rotation average.

## The gap that remains

Losing mean kinetic energy need not produce a force gap from a stationary field. The clocks in Theorem 16 end at finite times for each datum. The all-future examples come from a terminal problem and occupy no established open neighborhood in phase space. There is still no proof of asymptotic force relaxation on an open initial class, of permanent confinement of the actual shear, or of two sequences with fixed positive force separation modulo rigid motions on a single admissible orbit. General changing nonspherical forces remain outside the argument.

The previous independent audits did not cover this work. No publication or registry change is included.
