# Unbounded linearized force along a rapidly settling star

15 December 2026 · [18-page paper](paper/main.pdf) · [LaTeX](paper/main.tex) · [Referee guide](HANDOFF.md) · [Author checks](verify/AUDIT.md) · [Inputs](DEPENDENCIES.md)

**Rung 7 remains open.** This is a proposed proof awaiting independent mathematical review. It concerns forward gravitational Vlasov–Poisson without a point mass near any fixed isotropic Lane–Emden star, \(1<k<7/2\). The forces are spherical. Page 18 extends the phase laws to data with no continuous axial symmetry while keeping those same forces. No numerical observation enters a theorem.

## What is fixed

One compact classical background can start arbitrarily close to the star in phase \(C^1\). Its force settles to the star at a stretched exponential rate, while its phase profile continues to wind. Its winding amplitude \(\alpha>0\) is fixed before sending the delay \(T\) to infinity. The earlier [two-wave paper](inputs/physical_echo.pdf) took both amplitudes to zero with the delay.

**Theorem 1 and Proposition 8.** On this one background a single mass-preserving cutoff direction has
\[
 \limsup_{t\to\infty}(1+t)^{-\kappa}\|\delta F(t)\|_{L^2_x}=\infty
\]
for some \(\kappa>0\). The derivative is taken on each finite time interval. The direction varies the transported energy cutoff in \(C^1\). For \(k>2\) it also gives an ordinary phase \(C^1\) tangent to the initial density. For the full range the initial density is differentiated in supremum. The proof selects the direction by uniform boundedness. It gives no specified value of \(\kappa\) for any star.

## What varies

**Theorems 1–2 and Proposition 8.** For actual unforced nonlinear solutions from different launches near the same background, with \(\nu=\min(1,k-1)\), the strengthened experiment gives

| Measurement | Bound as \(T\to\infty\) |
|---|---|
| Launch supremum error | \(O(T^{-24/5})\) |
| Launch phase \(C^1\) error | \(O(T^{-19/5}+T^{-24\nu/5})\) |
| Maximum force distance to the background on \([T/2,4T]\) times \(T^{19/5-\kappa}\) | Tends to infinity |
| Force separation between two late times on the same perturbed solution, times the same factor | Can tend to infinity with common compact support through both times |

The distance allows independent rigid motions. A stopped version witnesses the large ratio before the support margin can fail. Thus uniform-in-time Hölder dependence of the force at this fixed background fails at order \(1-5\kappa/19\) in phase \(C^1\) for \(k\ge43/24\), and at order \((19-5\kappa)/24\) in initial supremum for every index. This includes failure of Lipschitz dependence in these regimes. The simpler proof in §§1–8 already excludes phase \(C^1\) Lipschitz continuity for \(k\ge11/6\) using \(T^{-6}\) launches. Neither cutoff on \(k\) is claimed optimal.

**Theorem 10 and Corollary 12.** In a separate experiment the incoming amplitude is \(\delta/T\), with \(\delta>0\) small and fixed before taking \(T\) large. The phase distribution after the first collision has a nonzero projection of order \(\alpha\delta\) against a bounded test that winds with \(T\). This is a free forecast from the intermediate state. The actual post-collision force has time-integrated distance at least \(c_\alpha\sqrt\delta/T\) from the settling background. Two physical force readings on this same launch differ by at least \(c_\alpha\sqrt\delta/T^2\) modulo rigid motions. Every occupied trajectory stays in a common compact box through these readings. The nonlinear runs preserve mass, center, momentum, spin and connected positivity. Their positivity sets may move.

## What would decide the question

The derivative can grow without one fixed physical orbit having a recurrent force. Even the strengthened physical estimates allow all individual gaps to shrink. A negative answer still needs a single launch for each tolerance, a common phase box for the entire future, and an absolute force separation bounded below by a positive constant on two escaping time sequences on that launch. A positive answer needs convergence to one equilibrium shape on a specified open class. The dyadic work condition in §11 is sufficient for confinement, but its smallness has not been derived from such a class. General time-dependent nonspherical forces remain outside this argument.

Run `sh verify/reproduce.sh` on a disposable copy. The packet includes the exact companion used in §2. No external review or publication is claimed.
