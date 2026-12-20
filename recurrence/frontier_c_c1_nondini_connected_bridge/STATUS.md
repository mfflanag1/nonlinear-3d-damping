# 23C · Non-Dini shells on a half-line and the cost of a positive bridge

20 December 2026 · Analytic research draft · Independent review pending · **Rung 7 remains open**

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Internal audit](verify/AUDIT.md) · [Replay](verify/reproduce.sh) · [Manifest](PACKAGE.sha256)

**The proposed counterexample concerns stationarity on a half-line. The field converges.** It gives neither a recurrent force nor a nonstationary solution uniformly small on the whole time axis. It leaves the two-sided and periodic bare-\(C^1\) questions open.

## Conclusions of the draft

| Question | Result | Boundary of the result |
|---|---|---|
| Can Paper 4B v3 retain its entire conclusion with just bare \(C^1\)? | [Theorem 1](paper/main.pdf#page=1) gives a fixed exterior box, an exactly stationary original core and genuinely nonstationary spherical shells, as small as desired on the entire future in \(C^{1,\mu}\) for **each continuous increasing concave non-Dini** \(\mu\). | The half-line version fails. This does not decide the version on \(\mathbb R\). The detached example adds mass and has disconnected positivity. |
| Can a genuinely non-Dini perturbation gravitate together with a positive bridge forever forward? | Yes, in a second construction for every fixed contract star, with the mass matched. One may take \(\mu(h)\sim1/\log\log(1/h)\), slower than every inverse-log power. The launch and all subsequent distributions can be small in the full norm with that modulus. | The isotropic equilibrium atmosphere has a plateau at the shell resonance. The actual atmosphere is a transported deformation, allowed to become anisotropic. This is a new solution, not the periodic shell plus a passive atmosphere. |
| Can gradients grow on such a launch? | [Corollary 2](paper/main.pdf#page=2) adds an exactly transported signed component on a strictly positive region, preserves nonnegativity and the full field and gives gradient growth comparable to \(1+t\). | The component has zero density exactly. It cannot be the source of recurrence. |
| Can the connected solution become the detached field of Paper 4A? | [Theorem 10](paper/main.pdf#page=15) excludes even small long-window mean fitted distance to **any** radial target family with a fixed mass gap in space for a fixed connected, trapped launch with radial density. [Corollary 11](paper/main.pdf#page=16) matches the linear dependence on intermediate band mass for stationary detached targets. | The cost can go to zero across launches. A genuine limiting bridge with positive density changes the problem. |
| What survives without symmetry? | [Propositions 12–13](paper/main.pdf#page=17) force large phase derivatives near a detached reading. Asymptotic tracking of bounded radial targets requires nonsummable torque. | The torque test assumes a common phase box, mass match, zero first moments and fixed target bounds. The derivative test alone allows filamentation. |
| Does primary resonance obstruct periodicity? | [Proposition 14 and Corollary 15](paper/main.pdf#page=18) give exponential growth at a hyperbolic return under a launch slope condition and exclude exact force returns for globally ordered launches in this class. | A depleted collar, flat slope, changed leading field or a nonordered distribution can evade these particular tests. |

## The late observable

For the connected orbit there is one lag \(P>0\) and times \(T_j\to\infty\), all on the same launch, with
\[
 d_{\rm fit}(F(T_j),F(T_j+P))\ge \exp(-\sqrt{T_j}\log^2 T_j).
\]
No stretched exponential upper bound of power strictly greater than \(1/2\) is possible on this orbit. Nevertheless the distance to \(F_Q\) decays faster than every inverse polynomial. The signal comes from the active shell and its self-consistent response. The complete force on the two sequences converges to the same limit. The fitted gap has no positive lower bound independent of \(j\).

## Contract line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Connected family of 23C |
|---|---|
| 1. Classical isolated gravity | Yes. Every force is produced by the populations in the equation. |
| 2. Reference fixed first | Yes for each pure compact reference with \(1<k<7/2\). |
| 3. Mass, center and momentum | Yes. A time-preserving scaling fixes mass. Symmetry and inversion give the zero moments. |
| 4. Arbitrarily small phase \(C^1\) launch | Yes, including at the cusp and cutoff. The tag is optional. |
| 5. Connected positivity | Yes on all time sections by the characteristic preimage of a connected sublevel. |
| 6. Single compact box | Yes for all tolerances and the entire future, using nested negative energy buffers. |
| 7. Absolute positive fitted gap on one orbit | **Fails.** Both observation sequences diverge on the same launch. The force converges and their gap tends to zero. |

There is no positive decision on an open set of data.

## Source correction and replay

[Paper 4B v3, Theorem 1](verify/inputs/alltime_rigidity_sub_beta3_v3/paper/main.tex) uses the specific exponent \(100000\) in its logarithmic modulus and gives every positive **Hölder** exponent. An inverse-log power \(0<\beta\le1\) is non-Dini. [Non-Dini v2, Theorem 4](verify/inputs/c1_nondini_exact_shell_construction_v2/paper/main.tex) gives restricted obstructions and a profile with transport error. [Paper 4A](verify/inputs/fable_existence/phase2/periodic/main.tex) has a Lipschitz distribution. The proof of 23C uses no assumed exact periodic bare-\(C^1\) input.

Run `verify/reproduce.sh --with-inputs` from this directory. The local snapshots make the package portable. In the original tree the flag also verifies the matching source files without writing to them. The [receipt](milestone.json) is pending and unfiled. No shared update, external review, submission or release is implied.
