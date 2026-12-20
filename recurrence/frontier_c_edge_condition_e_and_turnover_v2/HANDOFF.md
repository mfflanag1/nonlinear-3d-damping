# Reentry guide · Frontier C 18A v2

**Rung 7 remains open.** The finite slow-time comparison gives no common support box for the full future, late force gap on a single orbit or open set of convergent data.

Start with [the decision](STATUS.md), [the paper](paper/main.pdf) and [the native log](native/edge.log). The paper separates a direct spectral enclosure, the consequence for autonomous comparison and the unresolved sign at the candidate pair. The [input manifest](verify/INPUTS.sha256) pins 17B v2, 16B v2 and the separate primal certificate v2. The [repair ledger](verify/AUDIT.md#v1-to-v2-repair-ledger) distinguishes the internal check from the review of v1. Independent review of this revision is pending.

## Recheck the first edge

1. [Section 2](paper/homology.tex) uses the odd trial \((x\cdot v)(1+r^2/20)\) at \(\zeta^2=.0999\). Completing squares bounds the top eigenvalue from below. Evaluate the velocity square both directly and by orbital integration by parts. The native excess divided by the field square is in \([883158,1012338]2^{-24}\). The uncorrected dilation does not give this test.
2. [Section 3](paper/edge.tex) and [profile.h](native/profile.h) check the centrally normalized profile on \(0\le r^2\le29\) with exact integer polynomials. [clock.h](native/clock.h) encloses \(\Omega^2-\Sigma^2\ge.55(E_0-E)+.002J^2\). At the cutoff diameter the difference vanishes. There the two derivative inequalities control the approach to the corner. Away from it interval values suffice. The angular momentum term is essential for integrability at \(k=1\).
3. [velocity.h](native/velocity.h) majorizes the velocity measure on whole radial cells before integrating a square. Subtract the same invariant polynomial \(P(h)\) of degree two everywhere. Both omitted radial regions pay the polynomial penalty in (3.7). Four negative pivots minus three polynomial directions leave at most one exceptional field direction. Radial interpolation error and both tails fit inside the remaining margin. No truncation of orbital Fourier modes is used.
4. [Section 4](paper/transfer.tex) compares the two moving cutoffs. Freeze \(J_1^*J_1\) at the limiting corner and integrate the scalar singular part in fixed inner turn and height. Estimate the remainder in common turns. Its extra \(1/8\) power makes the derivative of the divisor integrable. The coarse Lipschitz constant is separate from the native uniform proof.

## From the threshold to the physical question

Use the launch, normalization and corrected coordinate on pages 1–2. The outgoing field equation (1.1) has to be available. The primal estimate under its own assumptions covers \(1<k\le1+10^{-14}\). With outgoing solvability and the remaining 17B v2 inputs, the threshold certificate discharges (E) on the full interval. At each fixed \(1<k\le1.0001\),

\[
 |z_{\rm mode}(s/\varepsilon)|^2
 =\varepsilon^2-\varepsilon^3\mathcal H(s)/N
    +O_{S,\delta}(\varepsilon^{7/2-\delta}) .
\]

Check 17B v2 Theorem 5 against 16B v2 Theorem 3. In 17B v2 (3.9) the radial weight \(17/20\) comes from interpolation weights \(3/10,7/10\). The field power is \(7/20\), and the proof of (3.13) gains \(\varepsilon^{7/40-\delta}\). This is positive in exponent for every \(0<\delta<1/10\).

The sign test needs a decrease of work for ordered fixed endpoints. A physical recovery of order \(\varepsilon^3\) would follow from a positive lower margin. In all scalar products the first entry is linear. The signed integrand contains \(M_2r_*\), without conjugation of the second factor in this product.

- The first harmonic of the free displacement has a Fourier edge at \(\eta=-s\), of size \(2\pi\sqrt G\) in the slice norm. The continuation bounds of 17B v2 (2.22)–(2.23) cover the full waves and all exact cutoffs \(D_0\ge2\) on each fixed interval. The nonlinear correction decays as \(O_S(|y|^{-2})\). Its transform cannot remove this jump. Formula (6.4) quantifies the available strip width. It yields strict loss from the initial value for every fixed positive slow time, including after any potential partial recovery.
- [Sections 6 and 7](paper/work.tex) restart the principal incoming trace forward and backward at each center. Reversal exchanges the incoming and outgoing traces, including the jump. Plancherel then counts two disjoint half-lines. A signed triangular test gives a positive uniform lower mean. The exponent from 17B v2 (4.4) retains its unused future part at earlier times. That fact and an early lower work integral give a necessary residual tolerance. Only the particular sufficient test faces this tolerance.
- [Section 8](paper/defect.tex) gives a second test in which the interior transport and boundary matching errors enter separately. It uses unitarity in the original slice measure and one weighted Fourier derivative. Supply rigorous bounds for the response sequence, the jump, the transport defect, and the scalar supersolution. In particular check \(\|\Lambda\tilde f(s)\|<\infty\) and the time square integrability of \(I(\tilde M)\) up to the endpoints. Account for every omitted input and every outgoing slice. Mesh interfaces with a noncharacteristic jump incur a distributional defect.
- [Section 9](paper/trial.tex) specifies a finite Taylor germ for every integer \(m\ge3\). Its coefficients are computed by exact simplex operations in time and true spatial operators. The proof bounds the infinite incoming tail. Use its small-time conditions as a launch test. It proves the opposite sign to a rebound at early times.

## Where the sampled turnover test stops

[Section 10](paper/computation.tex) describes the grids. [reference.log](wave/reference.log) includes the sampled scaled work, escape budgets, applied rows, omitted feedback probes and refinement comparisons. The full run regenerates 240 midpoint tables with 103 occupied branch entries and 24 labels per entry. The dyadic values are trial prescriptions. The code rebuilds the bulk arrays transiently and retains [the first two principal tables](wave/start.dat). [reconstruct.py](wave/reconstruct.py) evaluates the two interpolation rules. The trial's half-step scale has been rounded to a dyadic rational.

The candidate window has scaled endpoints \(7.5,12\). Its computed work decrease is about \(1.80306\). The cumulative exits increase by about \(0.34885\), so the stored norm drops by about \(1.80306+0.34885=2.15191\). These figures include neither a bound on reflected numerical error nor an enclosure of the stellar trace. They do not give a lower bound on the true decrease.

[The exact start test](wave/obstruction.tex) uses an unknown but time-independent \(r_*\) and the true unbounded transport. For the first rule the circular coefficient cannot be supplied by a stellar first harmonic. For the repaired rule the nonzero initial slope cannot be canceled by the quadratic onset bound on the moment. Thus the 17B v2 exponent rejects each reconstruction before any long-time calculation is needed.

The next useful trial would splice an analytic start with correct endpoint behavior to a reconstruction with a rigorously small bulk and matching defect. Check Section 8 against the actual stellar operator errors as well as transport and quadrature errors. A smaller time step alone would not establish the continuum sign. A positive result still needs \(G>0\) and outgoing solvability at an admissible index.

## Reproduction and scope

Run `sh verify/reproduce.sh --higher --with-inputs` from this package alone. See [the author checks](verify/AUDIT.md) for the precision comparison and the separation of the rigorous and binary64 calculations. The evidence receipt is local and unfiled. The lane and provisional revision are inherited from v1. No shared filing or submission is authorized.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.
