# Frontier C 11A · Long beat trains, angular transport and the dipole gap

Research draft of 19 December 2026. Independent mathematical review is pending. **Rung 7 remains OPEN.**

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Reentry](HANDOFF.md) · [Checks](verify/AUDIT.md)

## Results and limits

* **A classical three-dimensional train at fixed dipole scale.** Theorem 1 uses one pure Lane–Emden star with \(1<k<7/2\). At dipole scale \(\delta\), for each sufficiently small fixed \(b>0\), every particle stays in one common box through \(c_b\delta^{-1-5b}\log(1/\delta)\). There are order \(\delta^{-5b}\log(1/\delta)\) contrasted cycles with an absolute spatial force distance at least \(c\delta^{1+b}\) after independent rigid fits. The launch tends to the star in phase \(C^1\). This covers exponents \(m=1,\ldots,5\).
* **Formal and dynamical orders.** Proposition 2 gives profiles to any fixed finite order, with the patches allowed to depend on the order. Theorem 5 gives the stability estimate used in the physical proof. Proposition 4 gives a sharp cubic operator remainder and an unbounded fourth Taylor coefficient. Proposition 6 gives an explicit failure of bounded inversion at phase frequencies of order \(\delta^{-b}\). These results rule out a particular uniform analytic or Gevrey argument. They leave open higher fixed-scale clocks, any exponential horizon and the lifetime of the orbit. Section 7 separately computes the requested arbitrary numerical exponents if the dipole and beat speed may increase by a factor \(\delta^{-(m-5)b/4}\).
* **The radial layer away from the reflection plane.** Theorem 8 constructs a smooth plateau solving both angular limit equations on the full four-dimensional angular space. For \(R=|y|\), \(n=q\times y/R\), it has \(P/w_0=-\alpha n\cdot A n/4+O(R^{-2})\). If the quadrupole strength varies, even a vanishing mean absolute match on high shells is impossible under the stated invariant tests. Corollary 10 realizes the profile by transport on fixed slow intervals in a prescribed field. Self-consistent return and nonlinear Poisson matching remain open.
* **The principal dipole.** Theorem 11 excludes a degree-one eigenmode for \(0<|\omega|\le(\sqrt{1+H(r_0)}-1)\sqrt{M(r_0)/r_0^3}\), for the entire index range, in the occupied linearization. The zero-mean static freedom is translation. Together with the band coverage of Shot 10B this excludes open positive gaps containing eigenmodes for every nonradial degree. Embedded spectrum above the edge is outside this conclusion.

The proof uses analytic arguments with provisional local inputs. Neither numerical quadrature nor computer-assisted bounds enter. The narrowest displayed comparison in the low-index dipole argument is \(1.549<1.55\). See Lemmas 13–16 for the inputs and the treatment of the two frequency signs.

## Campaign contract

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Check | Outcome for Theorem 1 |
| --- | --- |
| 1. Classical three-dimensional attractive dynamics, no point mass | Yes |
| 2. Fixed pure compact star | Yes |
| 3. Stellar mass, center and momentum | Matched |
| 4. Phase \(C^1\) smallness | Yes at launch |
| 5. Connected positivity | Preserved |
| 6. Common compact support for the entire future | Proved only through the displayed finite horizon |
| 7. Two late sequences on one orbit with absolute fitted gap | Finite train only |

Shrinking the launch changes the trajectory. The other decision route, convergence on an open set to an identified equilibrium, is also open.

## Reproduction

From this directory run

    sh verify/reproduce.sh --with-inputs

This serial offline replay checks the eight pinned inputs, diagnostic logs, manuscript bytes and evidence. The local [receipt](milestone.json) is unfiled. No shared registry, review or submission status is changed.
