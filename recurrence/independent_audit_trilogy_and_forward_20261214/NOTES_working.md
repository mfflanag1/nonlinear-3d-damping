# Auditor working notes (blind read complete for all 5 main.tex before any STATUS/HANDOFF/AUDIT/verify/*.py)

Order actually followed: integrity_start -> casimirs/main.tex -> stability/main.tex -> diff + periodic_revision/main.tex
-> current_rigidity/main.tex -> feedback/main.tex -> (only then) DEPENDENCIES.md x2 + reproduce.sh x5 -> own tests.
Not opened at time of writing: any STATUS.md, HANDOFF.md, verify/AUDIT.md, verify/*.py, prior REVIEW.md.

## casimirs (line refs = casimirs/paper/main.tex)
- Thm 1 l.111-129. (1) rigid: l.165-196 re-derived. Fubini/layer-cake OK; scaling f->a^2 b f(ax,bv): mass /(a b^2),
  J_p x b^{-3(p-1)} at fixed mass, energy x b^{-2}: all re-derived OK. Needs SS (min of H at fixed M and L^{1+1/k} norm,
  uniqueness up to translation, compactness of minimizing sequences). External.
- Lemma inv l.223-331: vol_V constant, d_u vol, kernel computation h=-p(Z-PiZ), test identity re-derived OK.
  Needs LMR radial Antonov strictness. IFT in C^1 law topology OK.
- Lemma controls l.340-374: weights (1, U*(0)+t, Phi_i'(G*)) re-derived; energy weight = e* - A^{-1/k} G*^{1/k} OK.
- (deg) l.598-600, Brouwer l.613-623 OK. (excess) l.155-159,625-635: lambda* p* G*^{1/k} = e*-E; J-J* = |e*| m0/lambda* OK sign.
- Units l.429-435 re-derived (mass x m, equations preserved). Interface to P: no dilation, mass matched by theta.
- Thm 4 l.727-740: universal bound l.759-865 re-derived fully: (dual) identity, capped bathtub, scaling by omega a z^2,
  int y(1-y)^k = 1/((k+1)(k+2)) = ||H0||^2/2, tail bound, limit. OK. B_empty and p=2 closed forms OK by hand.
  Realization l.919-1059: (costdiff) primitive trick re-derived OK; normalized rows OK; rows independent iff k(p-1) not in {0,1}.
- Conditional on: SS [external], LMR [external], P = periodic (Sections 2-7) [companion; audited here only via revision diff + one full read].

## stability (stability/paper/main.tex)
- kappa l.108-116; Thm 1 l.118-139. Exact identity l.249-252 OK. alpha=1/kappa optimal, numerator kappa^{-1}-1 OK (l.253-261).
- Lemma exp l.161-201 re-derived (first variation cancels, second = -<h,Kh>/4pi + ||h||^2/4pi ... /2) OK.
- (resp) l.271-281 sign OK: dU = +lambda K h. Energy l.322-325: <h,Kh>-||Kh||^2 OK. ratio -> kappa/(1-kappa) matches bound. Sharp.
- needs LMR Prop 3.6 in NON-RADIAL form (kernel of I-K exactly span d_i U*) -- stronger use than casimirs.
- nit: l.375 cites BBC for global classical existence (should be Pfaffelmoser / Lions-Perthame; feedback bib l.2397-2402 says so).

## periodic_revision
- diff vs frozen periodic: only l.16 (new env), l.48 (subtitle), l.485-589 (bridge lemma). Saved: periodic_vs_revision.diff.
- Bridge lemma l.495-587: scaling W=C+DV(mu D r), M(r_m)=1/mu, Jacobian [[1, 1/(mu0^2 r_m)],[0,-mu0^-2]] re-derived OK.
  Twice-integrated eqn kernel (z-z^2), 1/6 constants, d_s W formula OK. g0 argument rewrite OK. Closes old l.503-513.
- F_ball derivative norm 4pi OK by hand.

## current_rigidity (numbering: T1 main, L2 charts, L3 time, L4 source, L5 obound, L6 action, T7 nodrift, T8 escape,
   L9 stronglimit, T10 band, L11 bandlemma, C12 orlicz, C13 mean, C14 periodic)
- C13 l.1961-2034: exponent chain re-derived: ||.||_inf <= C d2^{2/5}; Holder H^{4/5}; c_K <= C H^{9/5}( )^{1/5};
  good visits >= (N-L0)/2; int e^2 >= c (N-L0) H^-10; H=2TL0/(N-L0) => 11. OK. triangle ineq in quotient OK.
- L11 l.1584-1758 re-derived: bandbound, rho_eta <= C A^2, Delta0 <= C A^2, scaled return: |H_a-H*_a| <= C Delta0/D^2,
  relative C Delta0 lambda / I^{3/2} = O(sqrt A). OK.
- L9 l.1216-1413 re-derived (energy-Casimir, sorting by nestedness, Hessian (hessian), bathtub). OK modulo LMR.
- T10 'moreover' l.1564-1568,1768-1795 OK. C12 l.1812-1960 a.e. version OK at the level read (terse l.1930-1954).
- HYPOTHESIS CAVEAT: T8/T10/C12/C13 assume an all-time common phase box + spherical force (l.1170-1172).
  For the shear (l.1522-1549) only time-zero hypotheses are verified; paper says so l.1547-1549. Dilation l.1534-1543 re-derived OK;
  dilated datum does NOT have stellar areas -> handled by undoing scaling (l.1553-1556).
- T1 l.117-146: Lemma 3 fully re-derived; exponent constraints l.474-480 verified; closing (Z),(close),(advanced) OK;
  (motion) re-derived. Lemma 4 (l.531-652) and Lemma 5 (l.677-718): only scaling sanity, not full.
- T7 l.988-1167: (pair) identity re-derived; needs LMR.
- Section 2 twist l.191-289: to test numerically.

## feedback (T1 main, T2 sig, C3 cycles, T4 inside, L5 geom, L6 imp, L7 split, L8 drift, L9 pair, L10 shell, L11 twov,
   L12 transfer, P13 staticprop, C14 rate, T15 direct)
- exponents: alpha=1+3gamma+nu verified both regimes; (balance) all verified; k=2: 34/5, 38/5, 42/5, beta*=42/25, beta0=23/15.
- (energyid) l.1184-1191 re-derived OK. P13 l.1800-1947: limit eqn, Pi_orb u_c=0 (C T lambda), form identity s_l>0 re-derived OK.
- C14 l.2037-2108: two-center argument (needs rho>=0, mass M) re-derived OK. Rotation factor P_l(e.n), min P4>-1 OK.
- T15 l.2126-2346: scaling OK; bumps radial => zero l=4 projection; work closing linear-in-A vs A^2 OK;
  short frequency display arithmetic OK with T eta^3=1.
- Not re-derived in full: Lemma 7 (split) weighted estimates, Lemma 8 (drift), Lemma 9 (pair) flux bookkeeping, Lemma 10 layer errors.
- DEPENDENCIES.md (read after main.tex): external = BBC/Pfaffelmoser + LMR; companions detuning, precession are provenance only.
