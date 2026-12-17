# Independent review request

Audit the attached Track A packet as an adversarial specialist in nonlinear Vlasov–Poisson and operator theory. Start with the seven-page paper in `gap/main.pdf` and its source. Work only on a disposable extraction. Preserve the supplied files and record the archive SHA-256 at start and end. Check `CHECKS.sha256`. Do your derivations before reading the authors' conclusions or numerical scripts. Report every unchecked dependency. Do not contact other reviewers, publish, write a registry or change any original.

## First priority

Try to falsify equation (3) of Low temporal frequencies of the nonlinear gravitational field for a fixed centered star. Return a verdict on the exact time-local and integrated results, including the filter condition at frequency zero. Pay particular attention to the following points.

1. Reconstruct the conventions for LMR (3.2), (3.29), (4.4) in arXiv:1007.4095. Check quantitative phase proximity from the energy and Casimir, the bound on translations, and coercivity on the first-moment slice.
2. Recompute the squared-radius integral, the two coalescing root limits, and the near-exterior apsidal gap under the strict ceiling. Check the rank and quotient of the conserved quantities at a turning point. In the return matrix distinguish a fixed flight time from a variable return-time map.
3. Test the two-position Jacobian, the near- and far-time balance giving the sixth root, the weighted kernel summation, and the exact domain at the energy cutoff. Verify the response sign by independent backward and forward calculations. Inspect zero-frequency cancellation, the order of Fourier inversion, the time cutoff and the absence of a hidden dependence on the observation duration. Try a static translation and a near-radial quadrupole as controls.
4. Check the first-loss argument in Corollary 2 and whether the quiet-window conclusion really excludes pure centered dipoles. Distinguish the temporal band restriction on the test from any restriction on the actual solution.

## Next priorities

* In `decision/main.tex` check the two convex tests, signs of the decreasing rearrangement including negative values, invariance for a bounded Poisson density, the endpoint velocity estimate for finite averaging, and exactness of the orientation-string alternative. For Theorem 6 test moving rotations and a small exceptional mass at high velocity. In Proposition 8 verify the signed outer mean and force, the power of the transition penalty, connected positivity and first moment.
* In `carriers/main.tex` start with the frequency estimate in §5 and its finite inverse in §3. Check the uniform order in which neighborhoods and thickness are chosen, the variable upper limit in the velocity derivative, the support and norm of the radial tests, and whether truncating a slowly modulated wave can change the conclusion. Audit the mechanical normal form separately, including loss of regularity and higher-order mean terms. The first chain test is separate too.
* In `snapshots/main.tex` try to break the two-sided overlap at a first loss, including visits just outside the core and the last incomplete block. In `paper/main.tex` inspect the rough second variation, endpoint of rank zero, signed terminal weight, bilinear Fourier cancellations, time interpolation, the two kernel bounds for redistribution, and the quantifiers of the last two results.
* Treat the historical amendments as a separate review if time is limited. Check only the named versions and report excerpt-level coverage. The edited source can be reversed and reapplied in scratch. See `repairs/README.md` after your own evaluation.

## Return

Give a verdict per result with a line reference, proof, counterexample or proposed repair. State the strongest claim you think survives. Identify what a numerical test actually checks and include a control that fails. Run `sh verify/reproduce.sh` from the extracted `track_a` folder if the dependencies are available. Record any environment deviations. Distinguish a reproduction mismatch, a mathematical gap and a stronger unproved interpretation. One complete independent review of the short paper is more useful than a superficial verdict on everything.
