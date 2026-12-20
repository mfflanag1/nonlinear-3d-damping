# 15C · Three-dimensional stellar beats beyond seven powers

19 December 2026 · Local analytic research draft · **C-NEG and Rung 7 remain OPEN**

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Self-audit](verify/AUDIT.md) · [Build record](verify/build.log) · [Manifest](PACKAGE.sha256)

**Proposed finite-time result.** [Theorem 7](paper/main.pdf#page=15) extends the detuned construction of [13B](../frontier_c_high_order_beats_and_offplane_poisson/STATUS.md) to each fixed \(7<m<10\) for each fixed pure star \(1<k<7/2\). The proof uses the earlier local analytic estimates as provisional inputs. With dipole size \(\delta\), fix sufficiently small \(b>0\) after choosing the order and put \(\varepsilon=\delta^b\). The lifetime and absolute force gap are

\[
 T_\delta=c_0\delta^{-1}\varepsilon^{-m}\log(1/\varepsilon)
          =c_b\delta^{-1-mb}\log(1/\delta),\qquad
 d(F(t_j),F(t'_{j'}))\ge c\delta\varepsilon .
\]

Here \(d\) optimizes both rigid fits independently. The inequality holds for every peak and every trough in that interval, with slow times \(jP\) and \((j'+1/2)P\), \(P=\pi/(\nu_1-\nu_2)\). The speeds have distinct positive limits. For fixed \(m,b\) a common compact phase box contains every occupied particle for this entire interval on every sufficiently small launch. Both label rectangles are held fixed during each evolution and can vary across launches. The field response uses the entire occupied star. The free preparation is placed on two interior patches.

The exponent \(m\) measures lifetime **at the stated contrast**. It is not the exponent of \(1/\delta\) in physical time. The constants, the permitted \(b\), and the preparation order are not uniform as \(m\) tends to ten. There is no result here for an arbitrary time exponent, an infinite iteration, or an all-time train.

## What makes the extension possible

* [Theorems 1 and 5](paper/main.pdf#page=2) give a separate uniform graph estimate at \(m=701/100\). A short time average uses the change of latitude with the orbit and both radial means. A triangular time primitive leaves a residual of order at least \(7.01175\). The sign-diagonal dynamics and projected orders \(\pm2\) remain in the estimate.
* [Lemma 6 and Theorem 7](paper/main.pdf#page=14) use a sharper angular estimate for products with the graph and an integrated bound on the signed error along the solution. The two longitude thresholds, applied successively, control the mixed product in the energy. Two time primitives cover the remaining low orders. The moving metric is \(1-C^2\). The long-time result does not assert an exact solution of the full operator equation.
* [Theorem 11](paper/main.pdf#page=24) finds a sharp weight threshold \(u^{-1/4}\) in an equatorial **label** coordinate for a rank-one axial range test. The obstruction at and above this exponent survives compression at order two and arbitrary bounded compact corrections, including the linearization at a bounded graph. The bad right side is constructed separately from the stellar forcing. This rules out an unrestricted inverse on that class. It leaves a restricted Nash–Moser or KAM scheme undecided.
* [Corollary 12](paper/main.pdf#page=26) allows a phase gradient with local modulus comparable to \(1/\log(\mathrm e+1/s)\) on the active patch. The extra perturbation has nonzero density, and the actual field is used in the lift. The local modulus persists at each finite time with launch- and time-dependent constants.
* [Theorem 13 and Corollary 14](paper/main.pdf#page=27) require a phase-gradient cost near \(J=0\) when the strength of the radial orbit mean changes. The cost on these trains is at least \(c\delta\varepsilon^{-241}\) somewhere in each full beat. In particular the relative gradient divided by \(\delta\) grows without bound across launches. The absolute lower bound can tend to zero. The result restricts continuing a highly accurate beat with a uniformly \(O(\delta)\) gradient on that band. The contract allows greater late gradients.

## Contract

Line 3 of [the contract](../angle_time/notes/CONTRACT.md) is reproduced verbatim below.

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Evidence for a non-Dini launch | Verdict |
|---|---|---|
| 1. Classical three-dimensional gravity | The physical lift solves the attractive system with no external point mass. | Yes |
| 2. Fixed pure compact star | Coefficient, cutoff and kinetic index are independent of launch. | Yes |
| 3. Mass, center and momentum | The increment has zero rotation mean and simultaneous inversion symmetry. | Yes |
| 4. Arbitrarily small phase \(C^1\) launch | Regular cutoffs have vanishing cost and the logarithmic cusp costs \(O(\delta)\). | Yes |
| 5. Connected positivity | The positive set at launch is \(\mathcal B=\{E<e_0\}\), transported by the characteristic flow. | Yes |
| 6. Common box for the whole future | The common box contains \(\{E\le e_b\}\), \(e_0<e_b<0\). The work estimate ends at \(T_\delta\). | Open |
| 7. Two late sequences on each orbit | The positive fitted gap is absolute on each train. Its cycle count diverges only as the launch varies. | Open |

These are interior, genuinely three-dimensional perturbations. The exterior shell hypothesis and gradient bound in [Paper 4B](../alltime_rigidity_sub_beta3_v3/STATUS.md) do not hold. The filled-volume result in [Stream A](../frontier_c_surface_trapped_c1_witness/STATUS.md) precludes using the original filled sublevel as an all-time box for a nonconstant field. No open-set convergence theorem is obtained.

Run `sh verify/reproduce.sh --with-inputs` here for the serial offline checks. All arguments are analytic. Independent mathematical review is pending. The [receipt](milestone.json) is local and unfiled.
