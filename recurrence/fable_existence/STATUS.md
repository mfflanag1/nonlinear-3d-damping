# Status ledger

**Rung 7 is open.** No launch with a force that fails to converge for all time in one common box was constructed. No relaxation theorem was proved.
Everything below is a manuscript proof with author checks and a review by agents of the same model family. No human and no other model has checked it.

Labels: **Proof in manuscript** = complete argument written in `paper/main.tex`. **FP** = floating point evidence only. **Heuristic** = argued, not proved. **Known** = already in this project or in the literature.

## What the paper claims

| # | Claim | State | Scope limits |
|---|---|---|---|
| 1 | Every compact spherical C1 equilibrium, plus a suitable smooth exterior shell of size kappa in mass and in every C^m norm, has a growing dipole mode with a real rate at least Lambda kappa (Theorem 1) | Proof in manuscript, FP end to end check | Linear statement. Lambda depends on the equilibrium through its mass and on the radii |
| 2 | Equilibria with a growing mode are open and dense, also with a growing radial mode (Theorem 2) | Proof in manuscript | Metric is C1 plus uniform distance of densities. The radial construction works in C1. Density of radial instability in smoother norms is not decided |
| 3 | Near every polytrope 1<k<7/2, in one fixed ball with bounded speeds: smooth, connected, C1-close equilibria with (a) a radial mode of rate between exp(-C/eps) and exp(-1/(C eps)), (b) a dipole mode of rate at least eps/C (Theorem 3) | Proof in manuscript | Equilibria, not launches with persistent motion |
| 4 | The logarithm behind 3(a) is sharp, and absent for exterior matter small in C^{1,alpha} on fixed noncircular orbits (Theorem 4) | Proof in manuscript | Radial modes only. False for dipole modes |
| 5 | Every smooth compact spherical equilibrium with a growing mode is the limit, as t -> -infinity and in every C^m, of one smooth solution whose force at time 0 differs from it modulo rigid motions (Theorem 5) | Proof in manuscript | No information for t -> +infinity |
| 6 | No smooth compact spherical equilibrium has a C^m neighborhood with a uniform rate of relaxation of the force (Corollary 6) | Proof in manuscript | Launches are tested only up to the time they stay in the phase set. For polytropes the same conclusion is **known** from Forward XVI |
| 7 | Near every compact spherical equilibrium in C1 there are equilibria whose **linearized** equation has an undamped oscillation, a force periodic in time that never decays. Near a polytrope they can be smooth and connected, in one fixed box, with no orbit resonant at the frequency (Theorem 7) | Proof in manuscript, FP checks of the eigenvalue and in the time domain | Linear statement. It is the linearized analog of persistent motion and says nothing about nonlinear solutions |

## Contract of Rung 7, point by point

| Requirement | Status here |
|---|---|
| One fixed launch per eps | **Not met as a recurrence statement.** There is one solution h per equilibrium, but its launches h(-T) change with T, and nothing is known about h as t -> +infinity |
| One common compact box for all t >= 0 | **Not met.** Supports are controlled only for t <= 0 |
| Force gap at infinitely many times | **Not met.** One gap, at time 0 |
| Or relaxation of all small launches | **Not proved.** Shown: no uniform rate on classes defined at the initial time, up to the time a solution leaves the box. A uniform rate on the class of solutions that stay in the box for all time is not excluded |

## Other results

| Claim | State |
|---|---|
| Radial gap mode exists exactly for k < 1.24253548 among 17 sampled indices. The value 0.999966 at k = 3/2 in the brief is not reproduced (0.79990) | FP |
| Second harmonic of the gap mode is inside the continuum for all sampled k < k_c | FP. Coupling not computed |
| No interior gap for degree two, sampled k in [1.05, 3.4] | FP |
| The oscillation of two unstable radial shells saturates and persists, up to t = 3000 (about 480 periods) and t = 6000 (about 960 periods) | FP, two parameter sets. Time step halved once for the first shell. The second was run at one time step, and its mean field drifts to 2.5 times the oscillation |
| Walls W1 to W4 against periodic motion in a fixed box | Heuristic, see `DECISION.md` |

## Errors made and corrected on the way

Listed in `verify/AUDIT.md`.
