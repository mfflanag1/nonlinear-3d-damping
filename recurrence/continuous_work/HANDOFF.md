# Review and reentry

16 December 2026 · Proposed analysis · [Current claims](STATUS.md) · [Paper](paper/main.pdf)

## Where to begin

Read §9 first. Theorem 12 assumes equal mass and the global dyadic force error relative to a fixed isotropic star. The proof uses no previous support ceiling, no phase preparation and no regularity of a limiting phase law. Continue with §11 for the selected stationary phase law and §12 for the signed work. Then check the argument for uniformity at zero angular momentum in §§1–6 and §10.

All statements concern classical solutions with spherical force. The initial distribution can break rotational symmetry if the force stays spherical. The phase assertions concern its simultaneous rotation average. All comparison fields are fixed in the specified frame. The initial problem allowing a different equilibrium and an evolving nonspherical gravitational field remains open.

## Highest-risk steps for an independent reading

1. **Lemma 4, pp. 4–6.** Track three scales separately. The physical radius is \(R\), speed parameter \(v\) and normalized radius \(s=R/v\). The endpoint norm costs \(v^{-3}R^{-1/2}D_K\). The stretch is \(1+uv^2\) on a block of length \(u\). Check the untruncated small angular momentum integral in (15), the radial shell operator at a moving turn, and the two small powers in the absorption. The price of the low-energy cutoff is fixed before choosing the window.
2. **Lemma 5 and Proposition 7, pp. 6–9.** Verify the \(\lambda\) factor in the repeated-hit estimate at fixed scaled radius and radial velocity. Angular separation is differentiated with the transverse kinetic energy varying. The first finitely many hits use only the phase area error. At the bisection the two true and predicted maps preserve the same volume. At fixed physical radius, the same measurement bounds every window. Check all four powers in (26) before summing angular momentum annuli.
3. **Theorems 8 and 10.** In (27) the infimum is inside each slice. The cutoff below \(\ell=R^4\) is crucial for restarting the height estimate. In (31) the square is expanded after taking the limit of mixed moments. The initial square integral is held fixed by exact transport, without assuming strong convergence. The continuous extension of the selected limiting law to zero in §7 is extra information, even though §11 selects the law almost everywhere.
4. **Theorem 12.** At an outgoing positive Kepler energy a strictly open set of occupied states would escape. Check why this controls the support boundary. The resulting velocity bound uses the total kinetic energy and an integrable radial majorant on each monotone leg. For a positive angular momentum label the limit is continuous on a whole neighborhood away from zero. The exterior contradiction uses positive mass of that neighborhood, with no lower bound on its size. No conclusion extends uniformly to \(\ell=0\) at this stage.
5. **Lemma 14, pp. 15–16.** The hot population is counted using the mass beyond a fixed radius. Even one hit selects a population staying hot on its entire short block. The estimate uses its mean mass, the true upper bound on positive energies at the sample, and a separate nearly Kepler chart. The exponent in the discarded-label term is \(3-5/1000-2/8-(5/2)(1+\epsilon)>0\). Pay the factor \(L^2\) when returning to work. Only after (37) and a finite series can one pass to the diameters by uniform convergence.
6. **Theorems 15–17, pp. 17–20.** Check the period's regularity at the double root. In the time Plancherel argument both squared turning radii move together. The resulting measure bound is used separately on each Fourier coefficient. The transported source costs \(P^{3/2}D_J\) in time square norm, before squaring. In the work identity the measure is \(4\pi^2\,dr\,dw\,d\ell\) and \(\partial_t b=4\pi j_r\). Changing this sign or using absolute increments changes the conclusion.

## Next attack

The new unconditional statement **under the global force hypothesis** isolates \(\ell\lesssim t^{-1}\). The exact unweighted law (47) and the sufficient singular integral (48) are different estimates. A literal bound on (48) for all stars is false by Proposition 11, even for data with unchanged force. Use the optimized measurement or a comparison built from the selected action law. First try to estimate the change of the energy and launch-height joint law on these shrinking slices. The existing transfer costs are summable for each fixed slice. Their energy resolution is too coarse to control a general loss of phase information as \(\ell\) tends to zero.

Two useful failure tests are available. A proposed uniform result must survive a dilute family with arbitrarily small but positive mass at a hypothetical excursion. Conversely it must permit the stationary non-Lipschitz trace of Proposition 11. Simply continuing the fixed-time comparison with a bound on the inverse flow exponential in time yields Proposition 9, which is insufficient for the infinite sum. A result using late Hölder regularity or the radial equality in (29) should state it explicitly.

The second effort should address when a decay budget about a **selected** equilibrium holds from launch. Even an exact stellar velocity shear raises the Hamiltonian, so the fixed-star global budget of this manuscript fails for that uncorrected example. Do not assume this budget in the full decision problem.

## Review commands

Extract the archive into a fresh directory and run `sh verify/reproduce.sh` there. See [author checks](verify/AUDIT.md). The command verifies file digests, runs the eight diagnostics serially, compiles the main and input manuscripts and compares PDF text. Scratch is adjacent under `../work/continuous_work/`. No network or external reviewer is required. Use the active project restrictions for writes and model routing. The local receipt remains pending.
