# Frontier C 17A · One orbit and countably many stellar echoes

19 December 2026 · Analytic draft · Independent proof review pending · **Rung 7 OPEN**

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Inputs](verify/INPUTS.sha256)

## Decision

The draft gives a single compact orbit with an infinite sequence of **shrinking** force differences at index two. It also gives a separate fixed forward sum whose force cannot converge to the original star. Neither result supplies a persistent gap between two late times on one orbit.

| Question | Result in the draft |
|---|---|
| Can summable unused labels directly supply a fixed gap? | [Proposition 2](paper/main.pdf#page=2) bounds their direct field by a constant times their remaining cost under the full nonlinear transport. In a strict interior patch this needs no future box. |
| How much nonlinear response must persist? | [Theorem 4](paper/main.pdf#page=4) bounds the count of separated gaps by the squared 2-variation of two interaction coordinates, with a fixed cost depending on gap size and the box. Infinitely many fixed gaps require infinite 2-variation on every tail. |
| What happens to a raw sum of zero-mean packets? | [Section 2.3](paper/main.pdf#page=5) preserves any preselected finite forward cascade with countably many smaller satellites. [Theorem 5](paper/main.pdf#page=6) rules out decay to the reference on one fixed such launch with nonzero field perturbation, even after removing its linear response under (R). A shifted static limit is possible. |
| Can one arrange infinitely many coupled pulses with one future box? | [Theorem 6](paper/main.pdf#page=7) does this by solving for a launch from its future profile. The proof uses two successive couplings in the future integral, with the larger signal **earlier** than its prescribed comparator. |

## The fixed prepared orbit

Assume the radial exclusion (R) and the analytic inputs below. Fix a small height \(a>0\). In the future free profile use one first harmonic and delayed second harmonics at \(L_n=8^n\) with \(b_n=a e^{-L_n^\sigma}\), where \(\sigma=1-\beta/2\) for a fixed small \(\beta>0\). The initial increments are differences between preparations for successive finite profiles. The series converges absolutely in phase \(C^1\), with total cost at most \(C a^{1/5}\) and launch error at most \(Ca\). One compact phase box works for every sufficiently small \(a\) and the entire future.

Write \(A=U_f-U_*\) and \(\|V\|_{\mathcal H}=\|rV'\|_2\). The spatial force norm is \(\sqrt{4\pi}\|V\|_{\mathcal H}\). On a fixed-width window about \(L_n\), the time \(L^2\mathcal H\) norm of \(A\) has order \(b_n\). With \(r_n=L_n^{\beta/4}\), \(\delta=\beta/1000\), the draft proves

\[
 \frac{\sup_{L_n/2-2r_n\le t\le L_n-2r_n}\|A(t)\|_{\mathcal H}}
      {b_n L_n^{1+\delta}}\longrightarrow\infty .
\]

The excess over the linear prediction for the **terminal** free profile has the same lower conclusion. There are time pairs in the two windows with the same divergent ratio for the spatial force distance after optimal rigid fits. The proof tests the transfers \(2\to3\to4\) in reverse temporal order. It does not resolve both intermediate peaks separately. The upper bound \(Ca e^{-4t^\sigma/5}\) forces convergence to the reference faster than every fixed power. There is no slow-decay witness here.

## The separate forward obstruction

For any raw orbit-mean-zero sum with nonzero launch displacement \(q=\|U(0)-U_*\|_{\mathcal H}\), set \(D_*=\|U_*\|_{\mathcal H}\). The virial identity gives

\[
 \limsup_{t\to\infty}\|U(t)-U_*\|_{\mathcal H}
 \ge \sqrt{D_*^2+2q^2}-D_* .
\]

This is an absolute bound on one orbit against one specified field. It uses neither confinement nor (R). The lower bound has quadratic size and could be supplied by a static change. Under confinement the mean squared field norm on every long interval tends uniformly to \(D_*^2+2q^2\). A recurrent fixed deviation from that level in norm would supply the missing two-time gap. Whether this norm repeatedly departs from the required level is unknown. An absolute echo gap from repeated response of the older matter is neither proved nor ruled out.

## Inputs and limits

(R) excludes occupied spherical generator modes at every nonzero real frequency in \(L^2(p^{-1}dz)\), \(p=-\varphi'(E)\). It is the requested part of the prior radial certificate. All uses remain conditional on that premise. The fixed-well estimates, interior orbit geometry, regularity and stellar continuation results of the pinned project papers remain provisional. The new arguments contain no computer-assisted step. No general all-future support bound for raw sums or open damping class is claimed.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1. Dynamics | Classical isolated spherical gravitational equation in three dimensions. |
| 2. Reference | One fixed pure index-two star. |
| 3. Mass and drift | Exact mass from orbit means and transport, both vector moments zero by symmetry. |
| 4. Topology | The sum of phase \(C^1\) costs can be arbitrarily small. |
| 5. Positivity | The raw interior perturbations leave the occupied set unchanged. For the prepared family a regular deformed boundary encloses the connected positive set. |
| 6. Future box | Yes under the premises for the prepared family. Only the proved finite horizon for the raw finite-cascade family. |
| 7. Decision | Open. The confined train tends to the reference. Its selection is not open. The separated raw comparison does not provide a late pair. |

Run `sh verify/reproduce.sh --with-inputs` here. The [receipt](milestone.json) is local, pending and unfiled.
