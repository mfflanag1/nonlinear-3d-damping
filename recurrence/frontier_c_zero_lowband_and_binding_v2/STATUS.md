# Frontier C · Shot 11A v2

20 December 2026 · [Paper](paper/main.pdf) · [TeX](paper/main.tex) · [Proof handoff](HANDOFF.md) · [Author audit](verify/AUDIT.md) · [Contract](../angle_time/notes/CONTRACT.md)

**Rung 7 remains OPEN.** This is an analytic draft pending independent proof review. No numerical bound or CAP is an input. The setting is classical spherical gravitational Vlasov–Poisson without a point mass near a fixed pure compact isotropic star with \(1<k<7/2\). The signed force convention uses \(U'=m/r^2\) for the inward magnitude. The observation is the squared energy norm \(\mathcal E_n=\|(1-K_0*)^n U\|_{\mathcal H}^2\).

The [v1-to-v2 ledger](verify/AUDIT.md#v1-to-v2-repair-ledger) covers all 16 findings. Theorem 3 places the two packets at \(R_*-s/4\) with opposite radial speeds near \(v_0/4\) in magnitude. The boundary label passes between them on the work interval, giving a packet contribution \(+\lambda\) to the enclosed mass deficit.

## What changes

| Question | Result | What remains |
|---|---|---|
| Can a separated Schwartz train with a fixed gap around zero be its own exact field? | For sufficiently large \(K\) and one confinement ball across all windows, [Theorem 1](paper/main.pdf#page=2) gives a root error of at least \(c/K^2\) per window at amplitude \(1/K\) and spacing \(K\). A nonzero linear virial projection raises it to \(c/K\). [Proposition 2](paper/main.pdf#page=4) constructs a quadratic correction that satisfies the scalar identity and retains the prescribed accelerator. | The correction supplies a density and flux only. Self-consistent transport with corrections, and a general passage exponent below \(1/2\), remain open. |
| Does the fixed cutoff survive? | [Theorem 3](paper/main.pdf#page=5) starts with exactly the stellar positivity set and initial density, energy and mass. An odd perturbation sends positive mass outside \(R_*\), above \(e_c=-M/R_*\) in both energies. | The excess shrinks with the launch. Escape to energy zero or motion across a fixed fraction of the binding margin is unresolved. |
| How small a time weight suffices for the whole support? | [Theorems 4–6](paper/main.pdf#page=8) give a smaller observation using only the stopped field, and separate stronger tests with additional hypotheses. [Proposition 7](paper/main.pdf#page=11) exhibits concentration on one visit despite conservation of every height distribution at fixed angular momentum. | The moving observation still reaches time power two on a shrinking range of radii. No all-future bound follows here from unweighted square cost alone. |
| How long is the nonlinear wave detected? | [Theorem 8](paper/main.pdf#page=13) gives \(\int_n^T\mathcal E_n\ge c\varepsilon^2T\) through \(T=c_0\varepsilon^{-1/2}\), hence \(c'\varepsilon^{3/2}\) at that time. The common support box lasts through \(T+n\) independently of a cost bound. | The equilibrium of Shot 10A is fixed first. There is no infinite-cost example at fixed amplitude or obstruction in distance to the pure star alone. |
| What replaces norm compactness at a first exit? | [Lemma 12 through Corollary 16](paper/main.pdf#page=18) bound the direct force integrated on any subinterval of an annulus by \(O(h^4)\) for changed sweeps of width at most \(h\). They give a weak equation, a bound on peak lengths, a one-core test and an arc test without norm differentiation. | Harmonic transfer on subpassages is assumed. Weakly zero directions can keep unit supremum. Arbitrary exceptionally flat sets, multiple moving components and hidden laws remain unresolved. |

## Reading the confinement tests

For \(E_*\le-2a\) initially with \(0<2a<|e_c|\), each sufficient test for small launches excludes first arrival at \(-a\). The box is \(r\le M/a\), \(|v|\le\sqrt{2(-a-U_*(0))}\) forever. Smallness can be tested up to the stop. The time powers below multiply the **squared** field norm.

* With no extra spatial regularity, [equation (4.7)](paper/main.pdf#page=8) and [equation (4.8)](paper/main.pdf#page=9) discard radii below \(s_i=\tau(1+i)^{-1/2}\log^{-q}(2+i)\) on each unit, \(q>1/2\). The power is \(5/3\) at fixed positive radius and two near \(s_i\), with the stated logarithms. This observation is dominated by any previous weight \(t^2\log^b t\), \(b>2\), after choosing its parameters. The improvement is spatially localized.
* A bound on the \(m\)-th radial derivative of the measured force gives power \(1+2/(m+1)\). With the separate small signed observation (4.9) and the spatial bounds in Theorem 6, the power becomes \(4/(2m-1)\), including \(4/5\) and \(4/9\) for \(m=3,5\). With (4.9) and (4.11) even unweighted small square cost suffices. These conditions are additional. At each positive critical time power take a logarithm to a strictly larger exponent as specified in the paper.
* The original measurement with time power one and a logarithm of power greater than one controls the mass making a fixed excursion up to stopping. It does not exclude a first exiting label.

The contract requires two late sequences on each arbitrarily small confined launch with an absolute positive spatial force gap after independent rigid fits, or convergence to an identified equilibrium on a stated open set. None of these tests supplies either outcome.

## Replay

Run `sh verify/reproduce.sh --with-inputs` here. It checks the [package](PACKAGE.sha256) and [eight read-only inputs](verify/INPUTS.sha256), replays 793 rational and 75 numerical comparisons with paired controls, then compares two fresh 23-page builds with the archived PDF byte for byte. The final TeX pass has zero warnings. See the [build record](verify/build.log) and the [unfiled local receipt](milestone.json). No shared registry entry or earlier file was updated.

