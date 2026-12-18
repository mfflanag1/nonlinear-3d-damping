# Review log, Phase 4

Both referees are agents of the same model family as the author. They read `main_v1_refereed.tex` (sha256 97c92936...), the version before the changes below.

## Referee B: claims against evidence (report received 22:39)
Checked: every number in Section 5 against the logs (all match), re-run of both scripts (reproduced byte for byte), overstatements, description of Lin and Zeng. Not checked by B: the Phase 3 paper.

| # | Kind | Finding | Action |
|---|---|---|---|
| 1 | mismatch | Section 5 says "the family of Proposition 3", the script uses a Gaussian (no compact support, integral 0.376) and no cut-off after the focus | text now says "a variant" and names the differences |
| 2 | mismatch | "run before the proofs were written": f02 is dated 22:06, the notes said 20:50 | sentence restricted to f01; the times in NOTES.md were guesses and are corrected from the file system |
| 3 | overstatement | frozen control "stays between 2.67 and 2.69": on windows 1600, 3200, 6400 the norm is 2.86, 3.00, 3.14 | confirmed with the new `verify/f03_frozen_control.py` (to 12800: 3.20, symbol 3.24); text rewritten, weakness of the slope criterion stated |
| 4 | overstatement | f02 "does not grow with a small difference": 1e-6 is unresolved, the bound is a triangle inequality | text now says f02 is a check of the code and cannot fail |
| 5 | overstatement | Section 1: "N[S] has the form (1)" although the reduction is not derived | "is expected to resemble (1), with the drifting phase of step 2"; "(1) is a model" |
| 6 | overstatement | "the price of the time dependence, not of roughness": the extremal function of Proposition 1 is frozen | replaced by the precise picture for bounded Hoelder families; the H^sigma scale shows no such difference |
| 7 | overstatement | Section 4, item 6: "a bound for the operator cannot follow", "a proof would have to use"; beta = 1/2 not covered | "the model operator", "a proof along these lines"; Proposition 3 extended to beta = 1/2 |
| 8 | overstatement | "Proposition 5 suggests that for solutions no Diophantine condition is needed" | "in the model none is needed; for solutions nothing is proved here" |
| 9 | error of fact | "the corresponding question for spaces other than H^s is open": false, waves exist for s < 1 + 1/p | corrected: open at most for p not 2, s > 1 + 1/p; quoted as described in the Phase 3 paper |
| 10 | overstatement | title | "A model of the response operator ..." |
| 11 | minor | the theorem of Lin and Zeng is never stated; "this is the estimate behind" | setting stated; "we expect that an estimate of this type underlies"; proofs not compared |
| 12 | minor | "grows like", "an answer has to control" | "grows at least like", "one approach to the question must control" |

The changes after B's report were not reviewed again.

## Referee A: proofs
Report received at about 22:43, on the version first read (the same text as `main_v1_refereed.tex`). Result: **no error** in the statements and proofs of Proposition 1, Lemma 2, Propositions 3, 4, 5; every display re-derived and tested numerically by the referee. Hardest attacks according to the referee: the Cauchy-Schwarz and duality chain and the extremal function in Proposition 1; the identity (N_T z)(t) = chi^(t) |z|^2, the Hoelder constant and the factor 2^(-1/4) in Proposition 3; Fubini and the split at x = 1 in Proposition 4.
Not checked by A: the scripts in `verify/`, `NOTES.md`, the numbers of f02, Section 4, the citations.

| # | Kind | Finding | Action |
|---|---|---|---|
| 1 | gap | the extremal function in Proposition 1 is not a family (not in L1) and is complex-valued; for real-valued G the constant is (pi I)^(1/2) | "complex-valued" added; smooth cut-offs give Schwartz families with the same limit; real-valued case stated with its exact constant |
| 2 | gap | "the family of Proposition 3 has no representation with finite A" was not proved: Proposition 3 bounds N_T, Proposition 5 bounds N^eta | proof added: eta = 1/T gives the lower bound e^(-1) c_chi I_beta(T-1)^(1/2) for N^eta |
| 3 | gap | "grows like T^(1/2-beta)": only the lower bound was proved | upper bound |chi^|_{L2} I_beta(T)^(1/2) added to Proposition 3 with proof |
| 4 | gap | beta = 1/2 used in Section 4 but not covered by Proposition 3 | Proposition 3 now for 0 < beta <= 1/2 |
| 5 | minor | factor -i dropped in the proof of Proposition 4; "T >= 2" should be "2 <= T < infinity"; Lemma 2 needs the Hoelder bound for all b, b' | all three corrected |
| 6 | minor | "price of the time dependence, not of roughness" overstated (a frozen unbounded function gives growth too); and for the echo family the equation z = eps N z has only the zero solution, so Proposition 3 obstructs only the norm bound | sentence replaced (see B6); new Remark after Proposition 3 with a proof for every eps (Volterra argument, written by the author) |

The referee could not reproduce the fitted slopes 0.34 and 0.20 of f01 with other discretisations (0.31 to 0.33 and 0.18 to 0.21, depending on chi and the window). Referee B re-ran the script itself and reproduced the log. Section 5 now says that the slopes depend on these choices and are not asymptotic exponents.

## Not reviewed again
Everything changed after the two reports, in particular: the upper bound in Proposition 3, the Remark after Proposition 3, the real-valued constant and the smooth cut-off in Proposition 1, the lower bound for N^(1/T) after Proposition 5, the extension of Proposition 3 to beta = 1/2, and `verify/f03_frozen_control.py`. One round only; the stop rule allowed three.
