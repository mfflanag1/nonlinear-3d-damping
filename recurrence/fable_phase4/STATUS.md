# Phase 4 status, 17 December 2026

**Rung 7 is open under its contract. Phase 4 did not prove all-time rigidity for solutions.** It proves statements about a model of the operator that such a proof has to control, and it stopped early at the user's request. The stop rule in `NOTES.md` was not met.

## Results (`paper/main.pdf`, 7 pages)
All statements concern the model operator (N z)(t) = int z(s) G^(s, t-s) ds with the frequency Omega(b) = b. G(s) stands for one derivative of the perturbation S(s) along the direction in which the orbital frequency changes. T is the time horizon.

| Statement | State |
|---|---|
| Proposition 1: norm on L2 in time <= sup_s norm of G(s) in H^sigma times (2 pi int_0^T <tau>^(-2 sigma))^(1/2); bounded for all horizons if sigma > 1/2; the constant is exact (pi instead of 2 pi for real-valued G) | proof complete |
| Lemma 2: C^beta with fixed compact support lies in H^sigma for sigma < beta, so C^beta, beta > 1/2, is covered | proof complete |
| Proposition 3: a family bounded in C^beta, 0 < beta <= 1/2, fixed compact support, whose norm is unbounded in T: between c I(T-1)^(1/2) and C I(T)^(1/2) with I(T) = int_0^T <tau>^(-2 beta), so of order T^(1/2-beta) for beta < 1/2 and (log T)^(1/2) at beta = 1/2 (an echo) | proof complete; upper bound and beta = 1/2 added after the review |
| Remark after Proposition 3: for this family the equation z = eps N z has only the zero solution, for every eps | short proof, added after the review, not reviewed |
| Proposition 4: if G does not depend on time, a Dini condition suffices, for every beta > 0 | proof complete |
| Proposition 5: the same for G(s) = sum_j exp(i lambda_j s) G_j with summable Dini norms, for arbitrary real lambda_j | proof complete |
| Conjecture 6: a shell solution that stays in a small ball of C^{1,beta}, beta > 1/2, for all t in R has a static force | NOT proved, six open steps listed in Section 4 |

## What this means for the two avenues
| Avenue | Outcome |
|---|---|
| F1a, all-time rigidity | Not proved. Expected norm: C1 with half a derivative more in L2 along b, which contains C^{1,beta} for beta > 1/2. The reduction of the Vlasov-Poisson problem to the model operator was not carried out. The hardest open step is that the orbital frequencies drift in time, so the phase is off by eps (t-s) and Plancherel's identity is not available |
| F1a for 0 < beta <= 1/2 | A proof by a small operator norm fails in the model: boundedness in C^beta alone cannot give the norm bound (Proposition 3). This is NOT an obstruction to rigidity: for the same family the model equation still has only the zero solution (Remark). Whether the statement holds for such beta is unknown |
| F1b, quasi-periodic solutions | Nothing proved for solutions. For the model operator no Diophantine condition is needed and the exponent does not enter (Proposition 5), but the summability in time is an extra assumption |
| Dini gap, centre condition of Proposition 11 (Phase 3) | Not examined |

## Files
| File | Content |
|---|---|
| `paper/main.pdf`, `paper/main.tex` | the note |
| `paper/REVIEW_LOG.md` | referee findings and what was done |
| `verify/f01_operator_threshold.py`, `.txt` | growth of the norm for the echo family and the extremal family, frozen control |
| `verify/f02_spectral_sum.py`, `.txt` | two modulated frozen states; a check of the code only, the bound is a triangle inequality and cannot fail |
| `verify/f03_frozen_control.py`, `.txt` | the frozen control on windows up to 12800 (added after the review) |
| `paper/main_v1_refereed.tex` | the version the referees read |
| `milestone.json` | proposed handoff record, NOT applied to any registry |
| `NOTES.md` | hypothesis, falsifier plan, stop rule, log, a wrong first control and a corrected reading |

## Limits
* The planned falsifiers for the true gravitational kernel (drifting phases, data in the past, a self-consistent shell run) were not written.
* Referees: two agents of the same model family, one round (the stop rule allowed three). Referee A (proofs): no error in Propositions 1, 3, 4, 5 and Lemma 2; four gaps and two minor points. Referee B (claims against evidence): all numbers match the logs and re-runs; twelve findings, among them one wrong sentence about the literature, an overstated control and several sentences that read as claims about solutions. All findings were accepted and repaired. The repairs, including new short proofs, were not reviewed again.
* The results of Lin and Zeng are quoted as described in the Phase 3 paper. Their paper was not re-read in Phase 4.
* Twice in this phase I wrote clock times into the notes without reading the clock. They are corrected from the file system and `date`.
* No human and no other model has checked Phase 4.
* Phase 3 and all other directories were not changed.

## Decision for the user
Either continue Phase 4 with the reduction for shells (step 1 and 2 of Section 4 decide whether Conjecture 6 is within reach), or send this note for a cross-model check first. It is short and self-contained.
