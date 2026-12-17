# Corrections to verify/AUDIT.md of the reviewed package

The package in the parent folder is kept as it was reviewed. These points replace the statements there. They come from the Codex review (C) and the Opus review (F) of 17 December 2026. None of them concerns a proof.

| Place | Correction |
|---|---|
| `dipole_finite.py`, all harmonics | The sum runs over harmonics up to 14. At Lambda = 3.74e-4 the direct value is 1.07e-6 and the identity gives 2.2e-7. The difference 8.5e-7 comes from this cut. In the Codex review it falls to 3.8e-10 with cut 48 and quadrature order 64. So the direct value with the default cut does not confirm the sign by itself. (C, F2) |
| `gap_mode.py`, "No mode" for the misaligned law | The test point lies inside the continuous spectrum, because the edge was taken from sampled orbits. The correct statement is: no crossing was found by this endpoint test. At a safe point (distance 2w from the true edge) the Codex review finds 0.124, also below one. This is not a proof that no mode exists. (C) |
| `c1_shell_misaligned.py`, "decreasing" | The maxima first rise from 0.20 to 0.32 and then fall. The script tests one affine shift. It does not support a general statement about misaligned minima, and the remark after Theorem 4 was wrong without a condition on the shift. It is corrected in `phase2/paper`. (C) |
| `frequency_bound.log` | 2.66 is the minimum over the sample, not a bound. The proof uses only the analytic comparison. (C) |
| `c1_shell_nonlinear.py`, hump control | The control uses a fixed Kepler background, so it differs from the main run in two respects. (C) |
| `action_balance.py` | Undecided, as stated. (C agrees) |
| `reproduce.sh`, header | It reruns 16 of the 20 logs. Not rerun: `c1_shell_nonlinear_long.log`, `c1_shell_nonlinear_second.log`, `gap_mode_time.log`, `action_balance.log`. (C) |
