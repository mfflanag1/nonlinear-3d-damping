# Frontier C · 23A · Force decay at a moving stellar boundary

20 December 2026 · Conditional draft · **Review pending** · Local, unfiled · **Rung 7 open**

[Manuscript](paper/main.pdf) · [Proof and verification audit](verify/AUDIT.md) · [Local handoff](HANDOFF.md)

## Decision

For the **autonomous** spherical problem at \(k=2\), the draft closes the time **power** gap at \(\beta=2\) conditional on the project inputs. At \(5/2\) the lower power improves from \(2/3\) to \(4/5\). On the Gevrey ball the stopped spatial energy estimate holds with \(\rho=2\) up to the inverse size divided by logarithms. **No uniform superlinear Gevrey time, autonomous Gevrey upper time or critical Gevrey order is established.** The obstruction after summing every depth applies to a separate linear equation with a prescribed coefficient.

The claims below are proposed proofs, with provisional project hypotheses and no independent review of the new arguments. The replay checks the calculations and the package. It cannot establish the analytic claims.

## Autonomous estimates

Take the regular spherical mean-free interior ball of 20A v2 and 22A. Use \(H^q\) for real \(q\ge13\), \(W^{q,\infty}\) for integral \(q\ge13\), or the fixed Fourier weight of radius \(\lambda>0\) and order \(1<\sigma<\infty\). The initial difference stays away from the interface. All gravitational sources in the solution estimates include the transported vacuum surface. Write \(D=\delta^{-1}\), \(n=\log(2/\delta)\), \(T_0=Dn^{-60}\), \(\mathcal H=\{Z:r Z'\in L^2(dr), Z(\infty)=0\}\).

[Theorem 1](paper/main.pdf#page=2) applies both to \(Z=U_f-P(t)\), with \(P=U_{\Pi_P f}\), and to \(Z=U_f-U_{Q_h}\) with **one** equilibrium of exact mass and energy per launch. The choice can use a finite solution operator. On \(0\le t\le T_0\),
\[
 \|Z(t)\|_{\mathcal H}\lesssim
 \delta\langle t\rangle^{-5/2}
 +n^{20}\big(\delta^2\langle t\rangle^{-5/4}+\delta^3\big),
 \qquad
 \|Z\|_{L^2([m,2m]\cap[0,T_0];\mathcal H)}
 \lesssim\delta m^{-2}\quad(1\le m\le T_0).
\]
Restriction gives the same time norm on every shorter prefix. The first unit costs \(O(\delta)\). The dyadic claim uses the decaying mean error in [equation (5.4)](paper/main.pdf#page=16). A pointwise cubic estimate alone would lose half a time power in that argument.

## Uniform times for the pointwise target

The new lower power for \(C\delta\langle t\rangle^{-\beta}\) is \(b=\min(1,2/\beta)\), with explicit time \(D^b n^{-60}\). Keep the longer 22A result below \(3/2\). A minus sign in the table permits a fixed inverse logarithmic power. The final column uses the **additional** autonomous obstruction of 22A, Theorem 9, on the same high finite-order balls and with its patch hypotheses.

| Rate | 22A lower | Lower available now | Remaining finite-order power gap |
|---|---|---|---|
| \(1\le\beta<3/2\) | \(c_\beta Dn^2\) | \(c_\beta Dn^2\) | 0 |
| \(3/2\) | \(D^{1-}\) | \(D^{1-}\) | 0 |
| \(2\) | \(D^{6/7-}\) | \(D^{1-}\) | 0 |
| \(9/4\) | \(D^{4/5-}\) | \(D^{8/9-}\) | \(1/9\) |
| \(5/2\) | \(D^{2/3-}\) | \(D^{4/5-}\) | \(1/5\) |

The powers agree throughout \(1\le\beta\le2\). This leaves logarithmic uncertainty. Above two the remaining difference \(1-2/\beta\) is a bound on the gap. There is no proved cubic obstruction. The conditional endpoint improvement is \(2/15\).

## What the Gevrey tests establish

- [Theorem 10](paper/main.pdf#page=18) tests an actual nonlinear residual transported back along the instantaneous comparison well. On suitable fixed patches an angular coefficient integrated against an interior momentum test has Fourier \(L^2\) mass at least \(cdB^{-5/2}\) on \([B,2B]\) for \(B_*\le B\le\min(Mt/4,c_*d^{-2/5})\) through \(c_0/d\) for launch size \(d\). This is a norm lower bound on a scalar phase trace. A uniform polynomial bound on these traces with a time-only radius forces \(\lambda(t)\lesssim t^{-1/\sigma}\log t\) by testing smaller actual launches. The same launch at \(t=c_0/d\) gives the weaker radius cap \(O(t^{-2/(5\sigma)}\log t)\).
- [Theorem 11](paper/main.pdf#page=20) uses a vacuum-generated linear signal. A fixed sequence of \(r\) prescribed interactions including causal inversion at every step has a nonzero window of order \(\delta^{r+1}T^{r-3}\). The depth is chosen before taking the time limit. There is no uniform-in-depth asymptotic.
- [Theorem 13](paper/main.pdf#page=23) sums all depths of equation (8.1). For every \(0<\theta<1\) and \(H>0\), some fixed Gevrey directions and patch give a dyadic root mean square response at least \(\delta T^H\) at \(T=\delta^{-1-\theta}\) for some real coupling in the unit interval of absolute values. The coupling can depend on \(\delta\). The coefficient is prescribed and freely transported. This result does not compare the full nonlinear force to the calculated response.
- At \(\sigma=1\) the stipulated compactly supported difference with global strip norm vanishes identically. Patchwise analytic data with a separate cutoff would pose a different problem.

The delayed packet of 22A pays an exponential launch cost at fixed Gevrey radius. The Hardy singularity of 19C generates a signal through the response itself. These two facts explain why directly reusing the delayed packet and bounding every echo in absolute value both leave the autonomous question unresolved.

## Contract line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1. Equation | Classical isolated 3D gravitational VP in the autonomous statements, with spherical restriction. Equation (8.1) is auxiliary. |
| 2. Reference | One compact isotropic pure star at \(k=2\). |
| 3. Mass and drift | Exact mass, zero center and momentum by symmetry. |
| 4. Smallness | The high-order norm controls phase \(C^1\), tending to zero. |
| 5. Positivity | Interior smallness preserves positivity there. The positivity set remains connected under transport. |
| 6. Compact box | A common box on the indicated finite horizons. The all-future requirement remains open. |
| 7. Decision | Neither recurrent absolute separation on one orbit after independent rigid fits nor actual convergence to an identified equilibrium on an open set has been proved. |

## Replay

From this package run `sh verify/reproduce.sh --with-inputs`. The [audit](verify/AUDIT.md) describes the frozen assumptions, negative controls and reproducibility limits. The local `milestone.json` remains unfiled with review pending. No shared inventory action or submission is implied.
