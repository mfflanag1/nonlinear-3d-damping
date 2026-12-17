# Blind reading notes — paper/main.tex only (written before opening any other package file)

Written 2026-12-16 after reading extract/paper/main.tex lines 1–2422 in full.
At this point NO other package file had been opened (STATUS/HANDOFF/DEPENDENCIES/CONTRACT/AUDIT/verify/*.py/inputs/*).

Numbering (from \newtheorem with shared counter): Thm1 tail, Thm2 main, Lem3 cell, Lem4 rational,
Lem5 pairs, Cor6 Lp, Prop7 derivative, Prop8 density, Thm9 model, Thm10 cone, Lem11 smooth,
Lem12 observe, Prop13 necessary, Thm14 trains, Cor15 fourier, Thm16 instantaneous, Thm17 scalar,
Thm18 clocktest. NOTE: the "L^p (p>2) annular sufficiency" the audit prompt attributes to "Corollary 15"
is actually the remark (timep) directly after Theorem 10; Corollary 15 is the temporal-Fourier test.

Standing assumptions: spherical field, same total mass as polytrope G=c(e0-E)_+^k, 1<k<7/2,
classical solution, compact launch box, height bound; budget D_[N,2N] <= C0/N (assumed, not derived).
Imported input (old) = [work, Thm 12]: l<=M R*, E_inf <= e0 + l/(2R*^2), sum osc E <~ (A l)^{-1/8},
speeds bounded, r(t) <~ (1+t)^{2/3}, field converges in X.

## Hand checks done during reading (all passed on first pass)
- Lem3: m_h = -r^2 b; smoothed mass <= C R Delta^{-1/2}||b||; CS gives sqrt(K) D/(R sqrt(lambda));
  small-u layer K R^2 lambda sigma; IBP terms K Delta^2/sigma (endpoints, W variation, (eta/u)'udot);
  Dh/Dt term K Delta^2 R^2/sigma <= C K Delta^2/sigma. sigma=sqrt(lambda), lambda=(D/(sqrt K R^3))^{1/2}
  => K^{5/8} D^{3/4} R^{-1/4}. Crude bound K R^2 consistent at lambda=1/8. Dividing radius (D/sqrt P)^{1/3}
  => (P D)^{2/3}. W variation: int l/r^3 <= C + C P via w-dot = l/r^3 + F (l/r^3 >= 0). OK.
- Lem4: pigeonhole gap <= C3/lambda; q|delta|<=2 eta; residue count C(1+q eta+qP|delta|); per residue
  C(1+P|delta|)(1+eta/(q|delta|)); case P|delta|>=1 gives K<=C P eta (contradiction); else
  |delta| <= C eta/(q lambda P), dist(beta,Z/q) <= C eta/(q lambda); sum_q q^2 (eta/(q lambda P))(eta/(q lambda))
  over q<=C/lambda = C eta^2/(P lambda^3). OK.
- Lem5: "same integer" argument valid in the eta<=small regime (prediction error < 1/4), single-label bound
  otherwise; Jacobian (theta2,x2)->(beta,alpha) det = 1/x1; int min(m, A/l^3) dl <= m A^{1/3}. OK.
- Sec5 ledger: Hoelder 8/3,8/5 + interpolation => P m g^{3/4} Q^{3/8}; max g power 3/4+(2/3)(3/8)=1;
  sum_J P g^s <= C N for s<=2; terms d^{3/8}L^{1/8}, d^{3/16}L^{-7/16}, X^{1/8}L^{beta/4-1/16};
  cap min(L^2,L^{-1/4}); crossovers d^{1/13}->d^{2/13}; X^{2/33}->X^{4/33}; X^{-2/7}->X^{1/14};
  X=d^{5/2+2beta}/m => (N^{-5/4}/m)^{4/33}, (N^{-9/4}/m)^{1/14}. Edge cases X^{2/33}<d and X^{-2/7}>1/d OK.
- Thm1 proof: E_inf <= e0/2 < a from (old) at l<=M R*; Fatou transfer at l=0 uses strict excursion at a
  finite time, Cartesian continuous dependence (field Lipschitz), subtracting |S \ S_lj|. OK.
- Moments: r>3R* => E>=e0/3; outer moment t^{-9/4+2p/3} -> p<27/8; maximal radius L^{-27/8}, L^{-15/8}. OK.
- Cor6 via decreasing rearrangement: p<33/4 gives A^{-5/33}; p<14 gives A^{-9/56}. OK.
- Prop7: clipped E Lipschitz along curves; neighbor area c delta^2 vs C t^{-5/4} => K >~ t^{5/8};
  l <= C4/t from (old) third clause; det d(E,theta)/du = x. OK. Prop8 OK.
- Thm9 clock: dE = -2 eps u^2 d^2 q (chi even, int chi=1) so kappa=2 eps u^2; p'=p-h(kappa q+a0),
  q'=q+h T_E p'+h^2 T_l z; recentering P=p+h z T_l/lambda; symplectic Euler P'=P-h kappa Q, Q'=Q+h lambda P'
  preserves L = kappa Q^2 + lambda P^2 - h lambda kappa Q P EXACTLY (expanded by hand). Area (q,p)->(t,E)
  Jacobian d * d^{3/2}=d^{5/2}; volume x d^2. Gain a0*delta = c*eps with delta independent of eps.
  Minor: "shift in P changes by O(eps h^5)" is really O(h^5); harmless since h<=eps.
- Thm9 virial/moments: I_b=6 int r^2 U_b; W_b formula; W_in = O(eps d^7)+O(eps^2 d^5) <= eps d^5;
  I''=-2W from H conservation; Gamma kernel even => zero integral & first moment => I_out compact;
  alpha_i = (4,11/3,10/3,7/3,4/3) re-derived as max over three normalized targets (W/D^5, I/D^3, I/D^5).
  T_ijk divergence: tangential C'+4C/r, trace (A+5C)'+2(A+5C)/r; H-tensor (A=H, B=H+rH'/2) div-free,
  zero integrated trace; int r^4 p_t picks -3/2 int r^4 H. Compactness: int F j dY = -W', int tr Pi = -2W.
- Prop13: scaled residual d*E, Jacobian d^4 => C d^{-3} weighted L1; nonvanishing pairing by analyticity.
  This is what actually proves the "every realization" lower bound (the Sec 7.3 argument is for f_d only).
- Thm10/Lem11/Lem12: (rearrange) true (integrate exact piece count: int(1+|{W>l}|/(Nd))dl = C + int W/(Nd));
  free-transport symbol |w+v.k| >= delta/2 from 4a(1+V0)<1; Lagrange sum <= p(3Kp/(a delta))^{p-1}
  = exp(C3 K log K) (C3 independent of B1); B1 > C3+2 then K large then c small: no circularity.
  Annular split at L=alpha^{-2} => alpha^{1/2}. Freezing sum: C d^2 sum_i e_i <= C alpha via CS + (readavg).
- (timep): Hoelder => alpha_N <~ d^{1/2-1/p}; sigma>2/3 threshold for sum q_N. OK.
- Thm14: beta <~ alpha (disjoint 2d intervals, total O(Nd)); angle error K^C d^{26/15}; dropped blocks
  K^12 d^{1/5}; replacement K^C d^{11/15}; first-term K^7 Z_J^{2/3} by Hoelder. Signed averaging of the
  transport identity BEFORE the cutoff is what makes Z_J (not mean e_j) appear. OK.
- Cor15: off-projection geometric sum <= C P^{1/3}, /P => P^{-2/3}; beta <~ gamma + P^{-1/6}, P^{-1/6}=N^{-1/120}.
- Thm16: |theta_D * b| <= C D^{-3/2}||b|| (r<=2D), C D^{-1/2} R1^{-1}||b|| (r~R1) => d/D; outside S:
  (d/S)^{1/4}=d^{1/100}; S^2(P+N d^{1/5}); N S d^{26/15}; N S^2/P = d^{1/50}; N S^4; N m0^{2/3};
  N S^2 (D/S)^8 = d^{2/25}; N D^8 S^{-6} = d^{2/25}. Root formula with B=0: 2 X.v/(u|X|^2) by Vieta.
  K^S - K = G_S(R(s-)) - G_S(R(s+)); vanishes for |X|<4 lambda S. OK.
- Thm17: x^{1/5} from R0 = min(S, d x^{-4/5}); sum min(delta, x^{1/5}) + min(delta, x^{-1/4}) over
  ratio-sqrt2 sequence = O(delta log(2/delta)). C_N = d/dt int (H_D log|X|) rho_f by continuity.
- Thm18: linear-phase drift C_Lambda P^{5/3} N^{-2/3} = d^{7/6}; matching cost N D d^{7/6} + (N/P+P) D^2;
  Taylor freezing sum (P D_J)^{4/3} = P d^2; multiplier G1'(E_J)*2/u = sqrt((E-Uc)/(E-U*(B))) = 1+O(d^2);
  clock (xi,phi)=(1/T(E,0),theta) admissible when N l <= 1 (drift2 needs (t-s)/N <= ((t-s)/N)^{2/3}).

## Candidate issues to probe (none fatal so far)
1. (old) is imported from the companion; Thms 1,2,10,14,16(root rule),17,18 all lean on it. Third clause
   is re-derivable from Lem3 manycell; first two are sketched only here.
2. Theorem 9 "every bounded-height realization" lower bound is proved only in Prop13 (Sec 8), not in Sec 7.
3. Sec 7 "O(eps h^5)" for the P-shift: actually O(h^5). Cosmetic.
4. Thm18/17 need delta_A small: under the critical budget alone delta_A = O(1) (N D_N <= C0 only bounded,
   beta_N = O(1)). So these are conditional reductions, not unconditional confinement. Paper says so in Sec 12.
5. Thm9 only shows sharpness for an INTERIOR band crossing in a non-Vlasov comparison; paper disclaims
   exterior/exact sharpness.
6. Audit-prompt mislabel: "Corollary 15 L^p" = remark (timep) after Thm 10.
