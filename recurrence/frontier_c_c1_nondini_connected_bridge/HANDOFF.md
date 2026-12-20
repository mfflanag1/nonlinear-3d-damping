# 23C · Proof guide and reentry

**Rung 7 remains open.** [Paper](paper/main.pdf) · [Scope](STATUS.md) · [Audit](verify/AUDIT.md) · [Numbering and rebuild](verify/build.log)

The main change is a negative answer to the bare-\(C^1\) **half-line stationarity** question in the draft. It is compatible with force convergence. The same argument does not settle the entire-line question. Independent mathematical review is pending.

## Read the construction in this order

1. [Equilibria](paper/equilibria.tex), Lemma 3. The active term is a minimum in the radial frequency of the final potential. Its transverse slope is \(\operatorname{sgn}(s)\mu(|s|)\). The endpoint at \(s=0\) is left unsmoothed. A separate isotropic plateau fills the star-to-shell gap and tapers where every radial frequency lies between \(0.65\omega\) and \(0.85\omega\). Choose the orbit scale first. The plateau may be arbitrarily dilute and gravitates. At zero plateau amplitude the detached core stays exactly fixed.
2. [Linear response](paper/poles.tex), Propositions 4–5. At \(z=\omega+iy\) the singular scalar is \(L(y)=\int_0^l 2s\mu(s)/(s^2+y^2)\,ds\). Its divergence and the infinite rank of the first-harmonic projection give infinitely many exponents of one equilibrium. The real regular part is removed by a positive congruence. Equations (3.5)–(3.6) permit clusters even for concave moduli with widely varying slopes. The Dini conclusion is restricted to the linear patch calculation.
3. [Quantitative inverse](paper/inverse.tex), Lemma 6. Sample the linearized phase group after one unit of time. Its difference from free transport has partial singular-value sums bounded by \(C\log(2+n)\). Split at rank \(g^{-2}\), take the mean log determinant, remove the disk zeros and choose one radius. The inverse uses both signs of the Fourier index. It solves a past half-line equation and selects a homogeneous correction. There is no assumption that the chosen growing mode is fastest or simple.
4. [Nonlinear construction](paper/motion.tex), Lemmas 7–8 and Proposition 9. The exact force map is evaluated on characteristic pullbacks. A velocity integral of the worst gradient increment is small by a power even for this non-Dini cusp. Thus the remainder has a contracting difference estimate without taking a second phase derivative of the distribution. Each step adds one slower mode far in the past and then propagates the modified data to the fixed end time. Constants may change at each step. Old comparisons are protected by summable errors. Only after that limit is taken do we reverse time. Mass normalization leaves both time and the lag unchanged.
5. [Bridge tests](paper/bridge.tex) and [three-dimensional extension](paper/geometry.tex), Theorem 10 through Corollary 15. Long-window approximation to a truly detached radial field would leave an intermediate angular momentum band with nowhere to remain. If the band is empty, connectedness forces one side to be empty in the angular momentum projection, also inconsistent with persistent approximation. Without symmetry, the transported high-level connected subset must cross each intermediate spherical slice. The derivative cost is five-dimensional. Convergence to a detached radial field also requires nonsummable torque. The period-map result uses an actual nonzero first harmonic and an action slope at an occupied momentum.

## Contract line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | What was obtained on the connected launch |
|---|---|
| 1. Dynamics | Exact classical gravitational Vlasov–Poisson in three dimensions. There is no external point mass. |
| 2. Pure reference | The same star for the whole tolerance sequence, for each allowed index. |
| 3. Conserved quantities | Mass fixed by (2.6), zero center and momentum, including in the optional filamenting variant. |
| 4. Launch norm | Arbitrarily small phase \(C^1\) error. The double-log choice gives a non-Dini gradient slower than every inverse-log power. |
| 5. Positivity | Connected energy sublevel pulled back by a volume-preserving diffeomorphism. The optional tag preserves that set. |
| 6. Future confinement | Common compact box with a strict energy margin, independent of the observation index and tolerance. |
| 7. Late separation | **Fails.** A positive comparison on each late window is compatible with decay. Formula (1.2) forces zero limiting diameter of the force. |

The detached half-line branch also fails the mass and connectedness conditions. Neither construction establishes convergence on any open set of launches.

## Next decisive question

A new route must keep nonzero contrast on a fixed orbit outside the small integrable histories in Section 5. One possible test is to track a positive bridge that is flat at the primary resonance and has its own nonstatic density. It must change the limiting field from the literal detached model. The hyperbolic estimate needs a populated slope. The angular momentum estimate requires a vacuum gap in the target. Neither assumption follows from connected positivity. In a nonspherical approach check torque and fitted center before interpreting an apparent approach to a detached field. A sequence of slower exponents without control of the unnormalized signal does not address clause 7.

The [23 pinned inputs](verify/INPUTS.sha256) are bundled for context. The [local receipt](milestone.json) deliberately remains pending and unfiled. The [offline replay](verify/reproduce.sh) can be run in an isolated copy.
