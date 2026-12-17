# Working notes (auditor) — catch-up audit 2026-12-13

Integrity start: 10 pins OK, 228 entries OK (integrity_start.log). First attempt used wrong cwd (logs/integrity_start_v1_wrong_cwd.log).

## XXVI twist (recurrence/square/twist/paper/main.tex) — read in full, blind
- Thm 1 (l.82-97), Lemma 3 barrier (l.140-195), T_E formula (l.236-263), Lemma 4 comparison (l.299-391), Abel (l.397-420), edge (l.422-453), completion (l.456-544).
  Hand-checked every step; tw1_symbolic.py reproduces every displayed identity (jet, four, V', Kprime, v01, expanded, lowerq, finalpoly, kappa_c, C, lower bound, Thm 2 polynomial, series, X''').
  tw2_numeric.py 207 PASS over k=1.001..3.499: Lemma 3, T_E>0, Delta_j>0, det<0, Lemma 4 (direct + well-conditioned), P>0 where v0<=0, circular slope/concavity, Thm 2.
  Margins degenerate as k->7/2 at vacuum edge: min Delta_j 4e-2 (k=3), 2.7e-3 (k=3.3), 1e-4 (k=3.45); 1-kappa_c=3.6e-5 (k=3.45), 1e-8 (k=3.499); 1-f_c'(outer)=3.4e-5, 1e-8. Theorem is per fixed star: fine, but "positive margins" are not uniform in k.
  Regularity paragraphs (l.436-453, 468-489) are sketches: C^{1,sigma} extension at corners; read, plausible, not expanded line by line.
- Thm 2 (l.99-104, proof 547-589): verified by hand + symbolic + FD. Numerical first index of outer-circle reversal k*=2.34332 (paper claims only k>=5/2 sufficient; consistent).
- Thm 5 (l.592-737): hand-checked; (odeb), (frac) coefficient confirmed numerically n=2.6..4.7 (tw4, after 3 misdesigned versions of my own test); integer-n jets, orders 1-2 relations, both integer vectors and coprimality reproduced exactly (tw1). Global extremum claim tested on 5 channels.
  Vacuum-edge T_L sign changes: 0 for n<=3.5, 1 for n=4,4.2,4.7 (info).
- Thm 6 (l.769-992): hand-checked norms, (timeangle), (mode), slicing, summation. tw5: exact dual norms, ratio to (mode) bound 0.43->0.23 from l=2..128 (bounded), control without min factor grows 1.3->13. Holder paragraph (l.905-965) is a sketch with unnamed exponents A_1,A_2,beta: plausible, not verified line by line.
- Sec 9 Cor 7/Thm 8 (l.994-1306): depends on XXII Sec 1,6,9,10, Thm 3 and XXV Sec 1, Thm 1. TO DO after reading those.

## Supp XI (explicit/paper/main.tex) — read in full
- Thm 1 l.70-94; Lemma 1 cubic l.188-220; Lemma 2 alt l.224-335; Sec 4 l.342-576; Sec 5 l.578-655.
- Hand-derived J1, J3 from elimination: match. A,B,C, P_i from residue formula: match. R identity: match. All branch inequalities re-derived by hand.
- xi1_pivot.py: all PASS (exact interval, Diophantine n*dist>=0.202, enclosures, Lemma 1 symbolic for r=2,3,5,8, Lemma 2 on 14,399 (r,j) pairs min 0.94, 9 near-failures of J1 where |J3|/gamma^3>=88, sign-definite scan min|R|=0.52, control alpha=4.1 not sign definite).
- Exponent ledger arithmetic consistent: 30000-2*5500=19000>16500=3*5500; 20*210=4200<4870=5500-630; 210-128=82>60; 67>66>60; p=32768>30000. No circularity found in the ledger itself. BUT every cost claim (E_2 for Lemmas 4-5 of IX, exp(CL^20) budget items 1-5) is an assertion about IX's proof that I did not re-derive from IX: "holds conditional on named unrefereed input (IX, VIII, VII, X)".
- clarifications.diff applies exactly to frozen quantitative/paper/main.tex and yields explicit/clarified/main.tex (cmp identical). Finite-cutoff repair (clarified l.839-849) is a trivial inequality 1<=(u_cut/2)^-L x^L on x>=u_cut/2 with nonnegative powers: sound, no new assumption. One hypothesis change: "2m at least two" -> "at least four" (l.1394) — abstract says claims unchanged; harmless strengthening of a choice, not of a theorem.

## Review response (recurrence/review_response)
- Revised XVI diff (logs/diff_xvi_revised.diff): F1 closed by l.1160-1253 (return data C^{1,1} as phase functions; periodic factor P_sigma; Phi_t=exp(t[W]x)P_{t nu}); improved D^2 bound C(1+|t|)^2. F2 closed by composition estimate l.1279-1297 and l.1347-1359, Lyapunov-Perron l.1526-1546, 1560-1577, 1611-1628, 1663-1681, 1704-1725. I re-derived every displayed integral bound: OK. Theorem statements unchanged except strengthened (asym) in C^alpha, force C^{1,alpha/2} (l.235-237), and caveats l.121-124, 874-878.
- Revised XVII diff: composition citations (l.475-520), l.1474-1494, and NEW Theorem "first" (Two visits at infinity) l.1910-2131: hypotheses L^1 visits both ends + int (1+t)||F-F_pm||_{C^1} < inf. Verified line by line: block inequality, DZ linear bound, A_infty, labels, injectivity, covering, f(a)=f_+∘Y, C^1 convergence. Last four paragraphs (restriction to M, auxiliary orbits, periods, completion) checked for structure only.
- XX sphere: Thm 1 l.101-110, Thm 2 rig l.138-141, Thm 3 band l.557. Thm 2: verified identity LV=-n.R-|ΔP|^2/2p, (linear), (interp), absorption; (deflect) read only.

## Tier 2 / Sec 9 / close (added at end)
- XXVI Sec 9 checked against XXII Sec 5-6 (work, test, small) and XXV Thm 1; (V) part passes through XXII l.463-479 (unverified transfer of XIX/XX) = main seam risk.
- t2_scale.py (XXI Lemma 7, XVIII quotient) and t2_hessian.py (XXV Lemma vary jets): ALL PASS after fixing my own slips (v1/v2 logs kept).
- Tier 3: all three reproduce.sh EXIT 0 on copies. Integrity end = start (10 pins, 228 entries).
