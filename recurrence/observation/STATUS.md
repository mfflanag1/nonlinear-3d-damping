# Recovering orbital harmonics from gravity

15 December 2026 · Local research drafts awaiting independent verification

[Main paper, 15 pages](paper/main.pdf) · [Source](paper/main.tex) · [Confinement, 5 pages](paper/confinement.pdf) · [Source](paper/confinement.tex) · [Review guide](HANDOFF.md) · [Inputs](DEPENDENCIES.md) · [Checks](verify/AUDIT.md)

**The qualitative question on Rung 7 is open.** The two drafts address separate difficulties. The first asks whether the gravitational signal loses the information needed to detect an orbital echo. The second asks how much force variation is necessary for even one particle to leave a fixed bound region. Both concern spherical fields of the three-dimensional gravitational Vlasov–Poisson equation, with no point mass.

## What one radial interval detects

* **Theorem 1** gives a proof of injectivity for every irrational kinetic index \(1<k<7/2\). On a compact family of regular stellar orbits that all traverse one open radial interval, prescribe two finite complex measures in energy and squared angular momentum. At a nonzero temporal frequency, the density on that interval determines both the inward and the outward measure with their respective travel-time phases. At zero frequency it determines the sum. Turning radii of different harmonics may coincide. This is a stand-alone result. Its proof uses the irrational surface law. It gives no stable numerical inversion.
* **Theorem 4** treats actual trajectories with the two bounds (8). If on each fixed frequency band away from zero every smooth radial measurement tends to zero in Fourier \(L^1\), each fixed smooth nonzero orbital harmonic tends to zero in time \(L^2\). This uses the full moving signal before any perturbation expansion. It needs no derivatives of the transported density. The work bounds specify a finite observation interval of order \(T\). Strong convergence simultaneous over arbitrarily many harmonics is not proved.
* **Theorem 5 and Lemma 6** use the earlier [launch and work estimates](DEPENDENCIES.md). Fix an irrational star and \(1<d\le2\). For one rapidly settling background \(\bar f\) and one pair of fixed action bumps, the proposed result gives some \(0<\alpha_0<1/2\) such that

\[
 T\|F_{f_T}-F_{\bar f}\|_{L^2([T+T^{1/100000},dT];\,L^2(r^2\,dr))}
 \ \ge\ \delta^{\alpha_0}.
\]

First fix a sufficiently small \(\delta\), then take \(T\) sufficiently large. The launches differ from the background by \(O(\delta/T)\) in height and \(O(\delta)\) in phase \(C^1\) in that order of choices. The earlier [precursor](inputs/precursor.pdf) gives divergence after division by \(\sqrt\delta\) for all stellar indices. The new power estimate is stronger as \(\delta\downarrow0\) in its stated class. It gives no explicit exponent or rate for the required delay. At two times comparable with \(T\), the spatial force gap modulo independent rigid motions is at least \(c\delta^{\alpha_0}T^{-3/2}\) before the support stop.

* **Corollaries 7–8** exclude a uniform \(t^{-3/2}\) estimate weighted by phase \(C^1\) distance to the background at launch raised to any \(\gamma>\alpha_0\), even with an additional uniform little-oh remainder and a different fixed template for each solution. Such a background and perturbations can be found in every \(C^1\) neighborhood of every index, imposing the original mass and Hamiltonian, zero center and momenta, and connected positivity. For rational indices this uses a nearby irrational limiting star. The measurement interval is finite.

## A test on one solution for its entire future

[The companion theorem](paper/confinement.pdf) is independent of the inverse and the echo construction. Start from a fixed negative energy margin through a time \(A\), a close field at \(A\) and a fixed height bound. On consecutive dyadic scales \(N=2^i A\), fit one force template on \([\max(A,N/2),2N]\) up to first exit, allowing fresh rigid alignments at all times. Call the best spatial \(L^2\) discrepancy in normalized time \(L^q\) on this interval \(B_{N,q}\). The template can change between intervals.

| Evidence on this solution | Consequence |
| --- | --- |
| \(B_{N,q}\le C N^{-b}\), with \(b>\max(4/3,5/4+1/(2q))\), \(2\le q\le\infty\) | Every particle stays in a fixed box forever for sufficiently large \(A\) with uniform coefficient. No phase derivative estimate is required. Theorem 1 gives the more general small sum test. |
| \(B_{N,2}\le C N^{-3/2}\) plus the central current condition of Corollary 2 | Same conclusion. For example, on the scale \(a=N^{-1/2}(\log N)^5\) the normalized absolute current on the worst time sets of length \(O(Na)\) may be as large as \(C(\log N)^{-12}\). |
| A launch of Theorem 5 leaves the larger energy disk after its delayed stop \(A\in[T+T^{1/100000},dT]\) | For every fixed \(\varepsilon>0\), on some window \(N=2^i A\) beginning no earlier than the delayed stop and truncated at first exit one must have \(B_{N,4}\ge c_\varepsilon N^{-11/8}(1+i)^{-11(1+\varepsilon)/8}\). The cost already measured through the delayed stop is excluded. |

The proof uses signed work. The error of a frozen snapshot is an endpoint difference. The time-dependent source gains cancellation by transport in a thin tube. At critical root mean square size a separate estimate reduces the central work to an integral of the actual radial current. The force comparison under rigid motions is global for radial vector fields.

## What would close the problem

Neither sufficient measurement bound is derived here from phase \(C^1\) smallness. The new inverse detects fixed harmonics, with no quantitative control at increasing resolution. The echo experiment changes the initial datum with the delay and allows a gap tending to zero. A negative resolution still needs one datum per tolerance, all particles in a box common to all tolerances for the whole future, and infinitely many late pairs with a fixed positive force gap on each such solution. A positive resolution needs an open class and convergence to an identified equilibrium. These drafts establish neither alternative. No claim of priority, publication readiness or independent certification is made.
