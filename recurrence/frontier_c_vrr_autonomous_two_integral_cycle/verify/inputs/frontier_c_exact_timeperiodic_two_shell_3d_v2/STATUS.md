# 21A v2 · A rotating quadrupole and a stationary shell

20 December 2026 · Analytic draft · **Rung 7 remains open**

[Paper](paper/main.pdf) · [Main source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Build record](verify/build.log) · [Manifest](PACKAGE.sha256)

## Decision

The obstruction applies to a regular lift with a dilute isotropic atmosphere. An exact periodic or two-frequency Vlasov–Poisson solution and a general exclusion in \(C^1\), \(W^{1,\infty}\), smooth or Gevrey classes remain open.

The [v1 review](../independent_audit_frontier_c_21a_periodic_3d_gemini_20261219/REVIEW_FRONTIER_C_21A_PERIODIC_3D.md) identified four formal and eight editorial items. The [repair ledger](verify/AUDIT.md#v1-to-v2-repair-ledger) records each change. A focused internal check of v2 found **0 F / 0 SG / 0 LRG / 0 FS**. Independent review of v2 is pending.

[Theorem 1](paper/main.pdf#page=2) constructs nonnegative, connected, exactly periodic distributions with **their own exact Poisson fields**. They carry the two screened components of 19A to first order, with a fitted force gap of order \(\delta\). Their transport residual has supremum comparable to \(\delta^3\). They fail the Vlasov equation. This is a statement about profiles, with no time of validity asserted for the true orbit launched from any one of them.

| Test | Finding | Scope |
|---|---|---|
| [Free resonances](paper/main.pdf#page=2) | The occupied frequency ratio has range \([1/2,\Lambda_*]\) on the closure, with an integral formula for the maximum and \(\Lambda_*<1\). The first fundamental row is \((-1,2)\) at \(J=\delta/\gamma(E,0)+O(\delta^3)\). | High spatial orders intersect every open interior patch. High time indices can even hit radial rows. Zero divisors alone do not settle the nonlinear numerators. |
| [Work and cancellation](paper/main.pdf#page=4) | For a real imposed rotor, the retarded linear work on the isotropic star is \(C_v\delta^5+o(\delta^5)\), with explicit \(C_v>0\). The axial torque is the work divided by \(\delta\). | The Jacobi law solves imposed core transport exactly with a phase-gradient change of order \(\delta\) on a compact resonant band. The Cartesian velocity-gradient lower bound has that order there. The potential still needs its density. No autonomous damping rate follows. |
| [Crossing orbits](paper/main.pdf#page=7) | In a population of scale \(s_\delta\) with nonzero energy slope, an exact lift under Theorem 5 needs an even transverse second difference of at least \(c s_\delta\delta\) over width \(O(\sqrt\delta)\). The gradient cost somewhere is at least \(c s_\delta\sqrt\delta\). | The mixed variance varies as \((4/15)\alpha\beta_2\cos(2\tau)\) plus a constant. It vanishes as a test for the pure rotor alone. A crossing band with nonzero slope is additional information. |
| [A single launch](paper/main.pdf#page=10) | Corollary 7 propagates a relative value error \(o(\sqrt\delta)\) over one period for the prescribed slow field and forces the later gradient cost. | Launch smallness alone need not bound gradients at later phases. The criterion also requires a relative estimate on a populated radial band. |
| [Matching construction](paper/main.pdf#page=11) | A mass-constrained elliptic implicit function theorem and one fast transport correction give the upper bound \(O(\delta^3)\). The lower bound holds in the whole regular class (1.4) with \(s_\delta=\delta\). | A correction on the \(\sqrt\delta\) scale, an atmosphere with a different law or a different connection between populations can escape this class. |
| [Exact exclusions](paper/main.pdf#page=15) | For the literal separated fields, a common stationary energy trace at the specified section and axis, in particular an exterior law \(G(H,L_1)\), is impossible. Interior symmetry under radial velocity reversal is also impossible. | The trace condition is on the distribution. The exterior density alone does not give it. |
| [Radial streaming](paper/main.pdf#page=17) | For profiles locally Lipschitz in phase and slow time with local \(C^1_{\tau,x}\) field convergence and a first-order interior \(L^p\) bound for some \(p>1\), an exact lift with the leading field needs a radial-odd component of at least \(c\delta^2\) in integrated \(L^1\). The profiles attain this scale. | Compatible with a small phase norm and with the order-three transport defect. |
| [Fixed cutoff](paper/main.pdf#page=19) | For \(m=\lceil k\rceil-1\), a uniformly small \(C^{m,k-m}\) difference on a nondegenerate time interval pins the pure cutoff and the entire interior force in three dimensions. | This includes \(C^{1,1}\) differences for \(1<k\le2\). Smooth approximation in a weaker norm and moving cutoffs can evade it. |

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment for 21A v2 |
|---|---|
| 1. Isolated classical gravity | **Fails for the periodic profiles.** They have exact self-gravity and a nonzero transport residual. |
| 2. Pure reference fixed first | Yes for each profile family at any fixed \(1<k<7/2\). |
| 3. Mass, center and momentum | Yes for the profiles by the mass equation and inversion. |
| 4. Phase \(C^1\) launch smallness | Yes. The bound is \(C\delta^{\min(1,k-1)}\) including the moving edge. |
| 5. Connected positivity | Yes for the profiles. The positive set is an energy sublevel with connected velocity fibers. |
| 6. Common compact box for the entire future | A single box covers the profiles. **Open for their true evolutions.** |
| 7. Absolute positive fitted gap on one orbit | The profiles repeat separated windows with gap \(c\delta\). **Open on a single exact orbit.** |

There is no open-set convergence result. Neither a general positive nor a general negative decision follows.

## Sources and verification

The specified path for Paper 4A, `../periodic_nonstationary_w1inf_v2/STATUS.md`, was absent. I used the [Phase 2 status](../fable_existence/phase2/STATUS.md) and [periodic theorem](../fable_existence/phase2/periodic/main.tex) matching the Lipschitz shell description. They use Nash–Moser and invariant tori. I cannot identify them with a particular unavailable revision. [Paper 4B](../alltime_rigidity_sub_beta3_v3/STATUS.md) and the [whole-star theorem](../alltime_rigidity_sharp_endpoint_v2/STATUS.md) have spherical hypotheses. See [page 20](paper/main.pdf#page=20) for the limits of each comparison.

Run `sh verify/reproduce.sh --with-inputs` from this directory. The four diagnostics have 35 paired failing controls and supply zero proof inputs. The [local milestone](milestone.json) is unfiled. No release or submission decision has been made.
