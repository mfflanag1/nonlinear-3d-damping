# Surface flights and force rigidity in a compact star

19 December 2026 · Stream A · Analytic research draft · **C-NEG and Rung 7 remain OPEN**

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Self-audit](verify/AUDIT.md) · [Build record](verify/build.log) · [Manifest](PACKAGE.sha256)

**Outcome.** Theorem 11 gives two exact families with six clauses for every admissible fixed pure star. Their forces are constant. Theorems 1, 5 and 8 exclude positive late separation in three specified classes, including a three-dimensional thin-layer test with no imposed symmetry. The hypotheses restricting the entire future are essential to these arguments. There is no general exclusion of surface-driven waves.

## Contract

Line 3 of [CONTRACT.md](../angle_time/notes/CONTRACT.md), verbatim

> Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

## One-orbit checks

The two solutions in [Theorem 11](paper/main.pdf#page=19) use the same mass-restored comparison star from [Proposition 9](paper/main.pdf#page=18). Its law is allowed to change. The pure star in the initial norm is fixed. The formula is (7.1).

| Requirement | Evidence | Verdict |
|---|---|---|
| Classical attractive three-dimensional evolution with no point mass | Smooth flight charts on the patch, a continuous first derivative at the cusp and exact transport. Tangential velocity reversal cancels the density perturbation pointwise in space. | Yes |
| Fixed compact isotropic pure reference | One \(a_0,E_0,k\), \(1<k<7/2\), independent of the tolerance. | Yes |
| Matched mass, centered, zero momentum | Spatial rescaling with multiplier \(\lambda^2\), radial density and simultaneous inversion of position and velocity. | Yes |
| Arbitrarily small initial phase \(C^1\) norm | First choose the trim \(\sigma\), then the patch width \(d\). The derivative price of flattening is of order \(d^{k-1}\) at fixed trim. | Yes |
| Connected positivity | The density in phase space is between one half and three halves of the comparison law. | Yes |
| Common compact phase box | \(K=\overline{\{E<E_0\}}\) for both families, all tolerances and the entire future. For each tolerance the support lies in \(E\le E_0-\sigma/2\). | Yes |
| Two late sequences on that orbit with a positive fitted spatial \(L^2\) force gap | Identity rotation and zero translation already give zero for every pair of times. | **Fails** |

**Gradient and localization.** A patch reaching the comparison surface layer also traverses the core. A genuine plateau in binding on one angular cap is paid for by the opposite cap. A nonvanishing edge slope would cost order one there. The examples never acquire a detached exterior component. At every finite time the transverse derivative has modulus bounded below by \(c_{\sigma,d}/\log(e+1/h)\) locally in the positive set. Its Dini integral diverges and the ratio to the Paper 4B modulus tends to infinity. This also applies to the stationary case regarded as periodic. Local inversion of the positive power law rules out a \(C^{1,1}\) energy deformation. One family is stationary and uniformly \(C^1\) bounded. The second has gradient norm comparable to \(1+t\) for each fixed launch. Section 7 also gives a stationary spherical version. See [Section 8](paper/main.pdf#page=22) for the scope of [Paper 4B](../alltime_rigidity_sub_beta3_v3/STATUS.md) and [Release 31 v2](../alltime_rigidity_sharp_endpoint_v2/STATUS.md).

## Obstruction results

* [Theorem 1](paper/main.pdf#page=1) treats arbitrary three-dimensional solutions remaining in the original sublevel. Zero missing phase volume fixes the force exactly. Positive missing volume \(m\) gives an upper bound \(Cm^{2/13}\log^{11/13}(e/m)\) for small \(m\). This bound permits a small permanent gap.
* [Theorem 2](paper/main.pdf#page=3) assumes spherical symmetry, the same core force through \(R-d\), and confinement to the comparison energy sublevel. An integer inward density power or a positive margin on the crossing labels gives late force diameter at most \(CHd^{5/2}D\) in the uniform norm and a further factor \(C\sqrt d\) in \(L^2\). Here \(H\) is a launch height and \(D\) the late displacement from the comparison force. The order \(5/2\) is sharp for the individual flight estimate. It does not establish a sharp diameter among solutions. The theorem specifies two additional selection results.
* [Theorem 5](paper/main.pdf#page=10) selects one stationary limiting force for a pure \(k=3/2\) or any irrational \(k\) with pinned core and confinement, even with no margin on the crossing labels and no angular restriction. Spherical force suffices. Continuation to imaginary radius and a resonant logarithm for the cubic density law distinguish the two traces.
* [Theorem 7](paper/main.pdf#page=13) gives a filtered estimate for all powers. Under the further angular restriction (2.4), a nonzero late amplitude forces order-one relative variations within \(O(\sqrt d/\log(1/d))\) on arbitrarily late intervals.
* [Theorem 8](paper/main.pdf#page=15) drops symmetry when the entire difference remains in the small binding and squared angular momentum layer (5.1). For inward integer density power the force converges to the comparison force. This applies to pure \(k=3/2,5/2\) and to appropriately trimmed comparisons at any reference index. The hypotheses do not follow from localization at launch.

All arguments here are analytic. The [diagnostics](verify/AUDIT.md) supply no proof input. Independent mathematical review is pending. Run `sh verify/reproduce.sh --with-inputs` from this directory for the serial offline replay. The [milestone](milestone.json) is local and unfiled.
