# Phase 3 status, 17 December 2026

**Rung 7 is open under its contract.** Phase 3 proves a limit for one route to the negative alternative: exactly periodic solutions. It gives neither a launch with a force that never converges nor a relaxation theorem.

Direction chosen: option 2 of the handoff (is the Lipschitz norm of the periodic shells from Phase 2 the true limit?), later extended to perturbations that move the star.

## Results (`paper/main.pdf`)
T = period, eps = Lipschitz constant of the perturbation S, all solutions spherical, periodic, in one fixed compact box.

| Statement | Assumptions | State |
|---|---|---|
| Theorem 1, shells outside a static star: not stationary implies 1 <= C (1+T) (eps + Dini integral of the modulus of grad_v S down to the force amplitude a_F) | light shell, eps small | proof complete, referees E, F, G: no error |
| Theorem 2, the same inequality for perturbations that move an isotropic polytrope, also connected ones | no multiple of 2 pi/T is close to the frequency of an undamped linear mode; mean density of S small in C2 at the centre | proof complete, referee I: no error |
| Corollary 3: a_F <= exp(-c/((1+T) eps)); C^{1,beta} seminorm of S >= eps exp(c beta/((1+T) eps)) | (1+T) eps <= c beta | follows |
| Consequence: bounded period, bounded C^{1,beta} norm and small eps imply stationary | as above | follows |
| Proposition 10: frequencies of undamped modes are bounded, so short periods need no mode assumption | none | proof complete |
| Proposition 11: example with a harmonic core, periodic, not stationary, C1-close, connected, **static force** | none | found by referee H, proof written and checked by the author (exact algebra), then checked by H |

## What this means for the contract
| Route to the negative alternative | Status after Phase 3 |
|---|---|
| Periodic, spherical, bounded in C^{1,beta}, period bounded | excluded near polytropes without undamped modes (if the density is C2-small at the centre) |
| Periodic, small in C1, but C^{1,beta} norm exponentially large in 1/eps | not excluded. The force amplitude would be at most exponentially small |
| Period of order 1/eps or longer, quasi-periodic, or not periodic | not covered |
| Polytropes with undamped modes | not covered if a multiple of 2 pi/T is close to a mode frequency. Numerically such modes exist for k = 1.02, 1.1, 1.2 and were not found for k = 1.25 to 3 below the lowest orbital frequency. Higher frequencies were not computed |
| f itself (not the force) never converges | possible: Proposition 11. Does not count for the contract, the force is static |

## Files
| File | Content |
|---|---|
| `paper/main.pdf`, `paper/main.tex` | manuscript |
| `paper/REVIEW_LOG.md` | all referee points and what was done |
| `paper/main_v*` | frozen earlier versions that the referees read |
| `verify/` | numerical checks (the proofs do not use them) |
| `NOTES.md` | chronological notes, stop rule, dead ends |

## Limits
* All referees are agents of the same model family as the author. No human and no other model has checked Phase 3.
* Theorem 1 is sharp only if the unpublished Phase 2 theorem is right.
* The last small corrections (after the final reports of referees H and I) were not reviewed again.
* Phase 2 and the first package were not changed.

## Decision for the user
Next step: an outside or cross-model review of `paper/main.pdf`, together with Phase 2. After that the open question for the C1 contract is the long-time behaviour of solutions that are not periodic, where slow drifts of the orbit averages must be controlled.
