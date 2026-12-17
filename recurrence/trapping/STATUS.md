# Forward XIX · Can a weak rotating pulse return the same star?

13 December 2026 · Research manuscript with author checks. Independent review pending.

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Audit](verify/AUDIT.md) · [Next attack](HANDOFF.md) · [Manifest](verify/SHA256SUMS) · [Previous packet](../STATUS.md)

**A proposed obstruction to the first crossing. Global recurrence remains open.** This packet concerns the opposite direction to the local construction in XVIII. It tests whether a solution coming out of a star can pass through an excursion and line up with a returning solution. It leaves the pinned XVIII packet unchanged.

## Result

Fix a compact isotropic Lane–Emden star with kinetic index \(1<k<7/2\), no point mass, and the steady interior counterrotation \(\bar f=G(E)+\varepsilon w(E,j)L_3\). Streaming tends to zero, with the weight fixed and supported strictly off the radial and circular edges. The density is unchanged and total spin is zero.

For the quadrupole test take the finite branch in (2)–(3), with pattern frequency of order \(\varepsilon\) and growth rate \(\delta\) of order \(\varepsilon^3\). The new argument takes those spectral properties as hypotheses. The proposed construction of examples is [XVIII, Proposition 12](../paper/main.tex). It has not passed independent review here.

Take an ancient solution and a returning one approaching that law uniformly in phase at their respective infinite ends, with compact support in a negative energy collar there. Allow separate data and orientations at zero. Suppose their force errors obey \(B e^{-\delta |t|}\) on the respective halves with \(0<B\le K\delta^2\), in (4). This norm controls the force itself, one angular derivative with a Hölder modulus, and the spatial derivative multiplied by radius. No temporal waveform or symmetry is prescribed.

* **Theorem 1.** If the phase \(L^2_{x,v}\) jump at zero is \(\mathcal J=o(B)\), then the normalized growing-mode coefficient on the entire history, after division by the exponential time factor, is at most \(C\mathcal J+o(B^2/\delta^2)\). For an exact return \(\mathcal J=0\).
* **Corollary 2.** If the past mode is visible on that scale, its endpoint is separated in phase \(L^2\) by at least \(cB\) from every returning history in the same class. In particular, along a pure branch with past coefficient \(b\), a proposed reflection at time \(t_*\) is impossible while \(0<|b|e^{\delta t_*}\le K'\delta^2\) and the force stays below \(C |b|e^{\delta t}\) throughout its past. This holds uniformly over axial choices of the reverser. The mismatch occurs on an open set of occupied labels.
* **Proposition 5 and Theorem 10.** Without the unstable spectral input, the co-rotating even nonradial potential must disappear in a weak time test at carrier frequencies comparable to \(\varepsilon\). For an exact return this extends to every physical frequency tending to zero with magnitude much larger than \(\delta\). On a fixed invariant plane, all frequencies tending to zero, including zero, are covered for the nonconstant even trace. These statements retain the prescribed pulse envelope and tail conditions.

## Why the layer matters

Near \(j\sim\varepsilon\), particles in a momentum interval of width \(\delta\) precess at almost the pattern speed. The phase volume of the layer is of order \(\varepsilon\delta\) on fixed interior energy bands. The slow phase can move by order one during the pulse. Restarting at actual orbit points on short intervals separates the rapidly oscillating work from the averaged torque. A phase jump smaller than \(B\) then forces the limiting dynamics on a circle to preserve **every** incident momentum. A Hopf argument shows this is possible only for zero angular force. Testing the original Vlasov equation against the adjoint quadrupole transfers the obstruction to the actual modal projection.

The five numerical checks include real stellar trajectories in an imposed tilted quadrupole, a forced-circle example that transmits every resting input while failing at nonzero speed, and separate tests of shear, frequency concentration and action inversion. These are diagnostics. No self-consistent return has been simulated or certified.

## Scope

The square of the growth rate is a scale tested here. Its optimality and the amplitude at which a true branch changes behavior are unknown. This proof does not control the nonlinear branch up to that scale uniformly in streaming. Larger excursions, a loss of the spatial bound, a long stay with a weak projected mode, or return only in field are left open. The phase mismatch is not a lower bound on instantaneous gravitational force after arbitrary rotations and translations. There is no construction of a fixed all-future confined datum with infinitely many absolute force gaps and no proof of universal convergence. No priority or submission-readiness claim is made.
