# Independent hostile re-audit of `recurrence/general_k_analytic_stability_v2/` (Release 28 v2) against `REVIEW_GENERAL_K.md`

**Object:** `recurrence/general_k_analytic_stability_v2/`: the paper (`main.tex` with `geometry.tex`, `explicit.tex`, `limits.tex`, `thresholds.tex`; `main.pdf`, 28 pages), `verify/`, `STATUS.md`, `HANDOFF.md`, `DIFF_V1_TO_V2.md` and `milestone.json` (18 manifest entries).
**Reference:** my v1 report `REVIEW_GENERAL_K.md` (SHA-256 `050b94bf…6fc9`, the same digest that `DIFF_V1_TO_V2.md` records). Its findings were 3 LRG (LRG-1 to LRG-3) and 8 ES (ES-1 to ES-8).
**Date:** 18 December 2026, 15:43–16:02 UTC (report written 16:02–16:15 UTC).
**Auditor:** Claude Opus 5.5 (`claude-opus-5-5`), acting as an independent cross-model hostile referee. I did not write any part of v1 or v2.

**Isolation:**
- I wrote only this file and `scratch/v2_*` (plus the replay copy `scratch/snapshot_general_k_v2/`) inside `recurrence/independent_audit_general_k_and_slow_drift_20261218/`.
- Every other directory was treated as read-only, including `general_k_analytic_stability/` and `general_k_analytic_stability_v2/`.
- I ran no git, GitHub, network, registry or external-model commands.
- All my scripts ran single-threaded: `OMP/OPENBLAS/VECLIB/MKL_NUM_THREADS=1`, with no parallel pools.
- The timeline and hashes are in `scratch/v2_timeline.log`.

---

## 0. Verdict

**v2 achieves 0 F / 0 SG / 0 LRG / 0 FS.**
- All three v1 LRGs are closed by written, checkable arguments with explicit exponents and constants.
- All eight v1 ES items are resolved. ES-5 leaves a small cosmetic residue; see ES-v2-2.
- §2 (the B3 weld) is byte-identical to v1.
- The new conditional CAP-bridge text makes no overclaim.

| Class | Count | Items |
|---|---|---|
| Fatal (F) | 0 | none |
| Substantial gap (SG) | 0 | none |
| Locally repairable gap (LRG) | **0** | v1 LRG-1, LRG-2 and LRG-3 are all **closed** (§3) |
| Formula/sign slip (FS) | **0** | none in the new text, the new formulas or `verify/` |
| Exposition/scope (ES) | 3 (new, minor) | ES-v2-1 (tail interpolation states only the $H$-decay, not $\lvert z\rvert$), ES-v2-2 (residual symbol overloads $D_0$, $D_c$, local $d$), ES-v2-3 (tower-sized constants; a superfluous "$<-1$" in (6.13)) |

v1 ES-1 to ES-8 are all **resolved** (§4). None of the three new notes touches a proof; each is a one-line edit.

**Checks run.**
- **Symbolic:** 79/79 SymPy checks pass (`scratch/v2_symbolic.out`). One harness fix: a missing positivity assumption on a symbol.
- **Numeric:** 48/48 SciPy checks pass on true Lane–Emden stars ($p=2.5, 2.75, 3, 4.5$) and the Plummer star (`scratch/v2_numeric.out`). Three harness fixes were needed; §6 lists them, and none concerns the paper.
- **Replay:** `verify/reproduce.sh` on the snapshot gives 17/17 negative controls rejected, 18/18 hashes before and after, and a byte-identical 28-page PDF with zero warnings. My own rebuild confirms this.

---

## 1. Integrity pins

| Object | Start 15:43:07Z | End 16:01:50Z |
|---|---|---|
| v2 `PACKAGE.sha256` | `9614a76061037d2814cad3bc23cc9f9b85739975137e900fd0fa414b286f9e3c` | identical |
| v2 `paper/main.tex` | `ccd1a7128ddd9124a4843d59955d06937ab9c6937f8fbb962bae176be0a2cd83` | identical |
| v2 `paper/main.pdf` | `3099d3c78bdec70a413c9b055546cda9392ce224f00390ddd5621770c52e56e3` | identical |
| v2 manifest | 18/18 OK; 0 unlisted / 0 missing | 18/18 OK; 0 / 0; 0 files newer than start |
| v1 `PACKAGE.sha256` / `main.tex` / `main.pdf` | `70271aed…d80da` / `48b974f2…3f4c` / `aa68a3f0…8e8a` (= v1 audit pins) | identical; 15/15 OK; 0 files newer |

The snapshot `scratch/snapshot_general_k_v2/` (`cp -Rp`) verified 18/18 before and after the replay. No `.replay.*` residue remained.

---

## 2. §2 weld identity and the conditional CAP bridge

**Byte identity.** `cmp` of v1 `main.tex` lines 178–343 against v2 lines 192–357 is silent. Both slices have SHA-256 `41fb90a21bcf3e0044f77a7d048770e5994600f45bf007a09de39029dccfaf4c`. The package records the same digest (8,371 bytes), and its `--change-phase` control rejects a modified slice. The preamble change `\numberwithin{equation}{section}` only renumbers: the mode test is now (2.3).

**Overclaim audit of the new text** (main.tex 358–390, bibliography 400–408, thresholds.tex 80–88, STATUS B3 bullets):

| Claim in v2 | Checked against | Verdict |
|---|---|---|
| Releases #23, #25 v2, #26 and #27 address exactly the $(\ell,m)$ block of (2.3) for $\ell=0,1,2,\ge3$, with $(D-i\omega)g=-\mathfrak wD\Phi$, occupied $L^2(1/\mathfrak w)$, finite-energy field, thresholds | my v1 Stage 2 (`stage2_seam_notes_gk.md`) | **Accurate** |
| "conditional on those computer-assisted exclusions, $S(t)$ on $\mathcal Y$ has no nonzero eigenfrequency for $k=3/2,2$" | §2 equivalence (every magnetic order, both signs) | **Accurate, explicitly conditional, two indices only** |
| Paper 5A launch class: nonnegative compact $C^1$, stellar mass, zero momentum and first moment, common box, uniform approach, $\mathcal D(f_{0,n})=O(\delta_n^2)$ | [B] §1 lines 78–83 | **Identical** |
| strong $L^2_\tau\dot H^1$ convergence of the normalized field to the static response of the slow invariant projection, bounded $\tau$-intervals, along subsequences, arbitrary origins | [B] Thm 1.1 ("If there are none, convergence is strong in $L^2_\tau\mathcal H$ along every such subsequence") | **Accurate** |
| $\lvert I_n\rvert^{-1}\int_{I_n}\|U_{F_n}-U_*-\mathcal T(F_n-f_*)\|^2=o(\delta_n^2)$ for the recentered $F_n$ | [B] Cor. 4.3, second display, multiplied by $\delta_n^2$ (where $\mathcal T$ is linear) | **Accurate** |
| "implies neither decay to a fixed equilibrium nor an all-index exclusion"; "its input can evolve" | — | **Correct disclaimers** (v1 ES-1 resolved) |
| Paper 5A Thm 1.2(2) near-one modes give $\lambda_1(B_{5/2,0}(1))\ge1$, "strict inequality at the limit does not follow" | thresholds.tex 44–78: the open-gap test $\lambda_1(B_{p,0}(1))>1$ holds for each compact index, and eigenvalues converge uniformly | **Correct, and correctly non-strict** (v1 ES-2 resolved) |

**No overclaim found.** The title line "RELEASE 28 … V2" and STATUS make no unconditional-relaxation claim. STATUS states that "the requested zero-finding verdict remains for an independent reviewer to assess".

---

## 3. Re-derivation of the three repaired gaps

### LRG-1 (§6.3, limits.tex 540–813): explicit powers of $B_0$ and $K$ — **CLOSED**

Every bound below was re-derived by hand. The arithmetic chain is checked exactly in `v2_symbolic.py`.

| Step | v2 claim | My derivation | Status |
|---|---|---|---|
| Turn quantities | $s\le CB_0^2$, $J_c\le CB_0^{1/2}$, $cB_0^{-3}\le B'',Q\le C$; $\|Q\|_{C^4}\le C$; $\|\Gamma\|_{C^i}\le CB_0^{3i+3/2}$ | $B''=(M/r^3+y^p)/2\ge M/(2r^3)$; each derivative of $Q^{-1/2}$ costs one $Q^{-1}\lesssim B_0^3$; $y^{p-4}$ is not singular for $p\ge9/2$ | ✔ (numeric: $\min QB_0^3=0.33$ on Plummer) |
| Turns $[1/2]$ | $B_0^3$ | concavity: $\tfrac12\min B''\,\lvert\delta u\rvert^2\le CB_0^2d$, giving $B_0^{5/2}\sqrt d$; crossing $c_E=2/B''(c)\le B_0^3$ | ✔ |
| $v/J_c$; $T$; time density; cumulative inverse; $s(\theta)$; weighted azimuth | $B_0^{3/2}$; 8; 10 (min $\ge cB_0^{-3/2}$); 12; 14; 15 | midpoint plus $uv+(v-u)^2/4=(u+v)^2/4$; $9/2+3$; $\max(3/2+8,\,15/2+3/2)$; $10+3/2$; $\max(3,2+12)$; (4.1) with $j_*^4\le B_0^2$ | ✔ all (exact, `v2_symbolic`) |
| **Symmetric turn Jacobian** | $\det G_c=-2Q(u)Q(v)$ | $\partial_u B[u,v]=Q(u)$, $\partial_v B[u,v]=Q(v)$, $\partial_uJ^2=vQ(u)$, $\partial_vJ^2=uQ(v)$ give $\det=-(v-u)Q(u)Q(v)$; $(u,v)\to(z_c,w_c)$ has Jacobian $1/h_c$ | ✔ **exact for a generic degree-7 $B$ with $B(0)=0$** |
| $G_c$ norms | sup 4, $[1/2]$ 7, inverse sup 10, inverse $[1/2]$ 27 | $\lvert\det\rvert\ge cB_0^{-6}$; $[G^{-1}]\le\|G^{-1}\|_\infty^2[G]$ | ✔ |
| $D(T,A_\Delta)$, $D\Delta$, $\Delta$, $D\Psi$ | 45, 46, 18, 72 | product rule with every factor bounded by its larger norm: $17+27+1$; $+1/2$; $17+1/2$; $18+8+45=71$ | ✔ (valid upper bounds; the true powers are smaller) |
| Reciprocal determinant | $\lvert\det D\Psi\rvert\gtrsim B_0^{-2}K^{-5}$; sup $\le B_0^5$; $[1/2]\le B_0^{154}$ | $\det D(\Omega_r,\Omega_\phi)=-(2\pi/T^3)(T_E\Delta_J+T_J^2)$ with $T\asymp B_0^{3/2}$, $T_E\gtrsim B_0^{5/2}$, $\Delta_J\gtrsim K^{-5}$; $2\cdot72+2\cdot5$ | ✔ (numeric: $\min\lvert\det\rvert B_0^2K^5=18.8$ for $B_0\le1000$, $J\le0.5J_c$) |
| Global inverse | $\lvert\delta E\rvert\lesssim B_0^{50}\lvert\delta\Psi\rvert$, $\lvert\delta J\rvert\lesssim B_0^{99}$, $\|\Psi^{-1}\|_{[1]}\lesssim B_0^{100}$ | $\lvert\delta T\rvert\le T^2\lvert\delta\Psi\rvert$; $t_-^{-1}\lesssim1$, $j_-^{-1}\lesssim B_0^{5/2}$, $P_T\lesssim B_0^{45}$, $P_\Delta\lesssim B_0^{46}$; $\max(3,45+3+2)$; $3+46+50$ | ✔ |
| Inverse curvature | $\lesssim B_0^2$ | $m=r^3y^p/M\gtrsim B_0^{3-5}$ on large circles, $C_0\ge4a_*^3/9$ | ✔ |
| Cauchy radius | $\Lambda_b=CB_0^{160}$; partition Lipschitz $B_0^{101}\le\Lambda_b^2$; $\Lambda_b^{18}H$; scaled seminorm $CB_0^{5000}H$ ($30\cdot160+3/2<5000$); $\lvert\det S_b\rvert=B_0^3K^4$, $\|S_b^{-1}\|\lesssim B_0^{-3/2}$ | ✔ ($S_b=B_0^{3/2}\begin{psmallmatrix}1&0\\K^4&-K^4\end{psmallmatrix}$) | ✔ |
| **$C_1$** | $C_1=256\cdot5010=1282560$, $\rho=P_*^{-C_1}$, cost $CB_0^{5000}H\rho^{1/256}\le CP_*^{-9}$ | $5000+1-5010=-9$ | ✔ exact |
| Budget | $U_n\ge cP_*^{-4}$ | $B_0^{-3}K^2/H\ge P_*^{-4}$ and $B_0^{-2}KH/n^2\ge P_*^{-4}$ | ✔ |
| Piece sum | $CB_0^{-5/2}K^{3/2}\log\le CB_0^{-7/4}\log$ | exchange at $n_*=H\sqrt{B_0/K}$; both halves equal $B_0^{-5/2}K^{3/2}$; $K\le C\sqrt{B_0}$ | ✔ exact |
| **$C_2$, $\theta$** | $C_2=10000\ge60\cdot160$; $\theta=1/20000$; $-\tfrac74(1-\theta)+C_2\theta=-\tfrac54+\tfrac7{80000}=-99993/80000<-1$ | ✔ exact | ✔ |
| Summation over $K$, $B_0$ | after $\log\le C_\theta B_0^{1/2}H^{\theta/4}$: $CB_0^{-1/2}H^{-\theta/4}$ per piece, $O(1+\log B_0)$ $K$-choices | $\sum_b(1+b)2^{-b/2}<\infty$; the $H$-exponent is $-\theta/4<0$ | ✔ (see ES-v2-1 for $\lvert z\rvert$, ES-v2-3 for "$<-1$") |

**Inputs checked against the Plummer star.** Weak binding $B_0=10,100,1000$:
- Kepler (6.2): $T(2\mathfrak a)^{3/2}/(2\pi\sqrt3)=1.0000$ at $B_0=1000$ for every eccentricity.
- $\Delta_J(1+J)^5\ge30.8$.
- Reciprocity $\Delta_E=-T_J$ (which the global inverse uses) holds to $\le2\times10^{-3}$ relative, by direct DOP853 orbit integration.

### LRG-2 (§5, limits.tex 1–298): quantitative vacuum-arc cover at $p=5/2$ — **CLOSED**

**Constants.** $A_*=10^{10^{16}}$, $N_*=A_*^{10}$, $D_*=e^{N_*}$, $j_*=D_*^{-1}$, common range $0\le p-5/2\le1/(4N_*)$.

| Step | Re-derivation | Status |
|---|---|---|
| Real bounds | $M\le r^3/3$; $y\ge1-r^2/6$; $y\le(1+(p-1)r^2/6)^{-1/(p-1)}$; $M'\le16r^{-8/7}$; $M_\infty<1/3+112<114$; Pohozaev surface form $\int r^2y^{p+1}=(p+1)M^2/((5-p)R)$ gives $R<1.4\times10^5<10^6$ | ✔ symbolic. **Numeric at $p=5/2$, $11/4$:** $M(1)=0.263$, $0.257$; $B''\in[4.8\times10^{-3},\,0.667]$; $-B'''\ge0.159$ on $[0,1]$; $M/R=0.41$, $0.35$; $c(p)=5.5\times10^{-4}$, $3.3\times10^{-4}$; $T\in[17.8,24.0]$ and $\lvert\Psi\rvert\le0.44$ on the $E=0$ arc; $\Delta_J(0,0)=0.62$, $0.68$; $\pi<\Delta<2\pi$. All far inside the stated crude bounds. |
| Inverse branch ODE | $b''=xb'^3/(2b^2)-b'^2/(2b)+b'^3x^p/(2(2b)^p)$ from $F=2sy$ with $6y_s+4sy_{ss}=-y^p$; $F''=-B''$; $b'(0)=-R/M$; $-b^{(5)}=c(p)x^{p-3}+O(1)$ with $c(p)=-b'(0)^3p(p-1)(p-2)/(2(2b(0))^p)$ | ✔ exact |
| Eighth derivative | Faà di Bruno for $T_0(J^2)$: coefficient $8!/4!=1680$ on $T_0^{(4)}$, other terms $\zeta^iT_0^{(4+i)}$; the angle's extra $J$ absorbs $\log$; $T_0^{(4)}\ge c(p)2^{p-3}\int_\zeta^{\gamma/2}t^{p-7/2}-C$ (since $(\zeta+t)^{p-3}\ge(2t)^{p-3}$ for $t\ge\zeta$) | ✔ exact for orders 1–8 |
| **Overlap $[j_*,2j_*]$** | on $J\le2j_*$: $\zeta\le4e^{-2N_*}<e^{-N_*}$; $t^{p-5/2}\ge e^{-1/4}$ on $[e^{-N_*},\gamma/2]$, so $\int\ge N_*/4$ and $\partial_J^8T\ge A_*^{9}/4-A_*\ge A_*^7$. The alternatives: $\lvert e_2\rvert\ge1/4$ gives $\lvert f'\rvert\ge\tfrac14\cdot\tfrac12 10^{-60}-40A_*j_*\ge1/(8A_*)$; otherwise $\lvert\lambda\rvert\le A_*^{-1}$ gives $\lvert f\rvert\ge2\pi\tfrac{\sqrt{15}}4-\tfrac\pi2-10^{12}/A_*>1$, or $\lvert f^{(8)}\rvert\ge A_*^6-A_*$ | ✔ |
| **Holomorphic disks $D_*^{-200}$** | $s\ge J^2/2$ and $y\ge J^2/(2R^2)$ exceed $D_*^{-3}$; the ODE (with the regular singular point at $s=0$ kept away) extends by a short perpendicular leg, with no long Gronwall; $X'=\overline{B''}/\sqrt{2B[c,c,s]}\ge\min B''/\sqrt{\max B''}$ (identity checked exactly); Rouché inverse with $\lvert S'\rvert\le10^{22}\le D_*^2$; $x'$ chosen within $D_*^{-99.5}$ of $x$; even integrand, so holomorphic through the circle; $\lvert f\rvert\le D_*^{12}$ | ✔ |
| **Three circles** | $\log M(2r)\le\tfrac12(\log M(r)+\log M(4r))$ with $M(4r)\le1$, so $M_{\rm new}(r)\ge M_{\rm old}(r)^2$; start $\ge D_*^{-1629}\cdot(8A_*8!)^{-1}\ge D_*^{-1700}$ ($8\cdot202+12+1=1629$); $M_*=\lceil D_*^{204}\rceil$ steps of $r_*$ cover $J_c(0)\le\sqrt2R$; giving $b_*$ | ✔ |
| **Common exponent $\alpha_{\rm v}$** | Cauchy on $4r_*$: $\lvert c_m\rvert\le4^{-m}$, tail $4^{-N_{\rm v}}/3\le b_*/12$, so some $\lvert c_m\rvert\ge\tfrac{11}{12}b_*/(N_{\rm v}+1)\ge2\sigma_*$; $\lvert c_m'\rvert\le(m+1)3^{-m-1}/r_*\le1/r_*$; patch radius $\sigma_*r_*$; finitely many patches; sublevel $C_m(h/c)^{1/m}$ with $\le2m+1$ components; $\alpha_{\rm v}=1/N_{\rm v}\le1/8$ | ✔ |
| Strip to tube | $e\cdot\Psi-\lambda=f/T$, so $\lvert f\rvert\le\delta\sup T$; Lipschitz arc (§3.5); each of finitely many components is enlarged by $\delta$ | ✔ |
| **Uniform-in-degree slice seminorm $CH$** | remove $C\sqrt d$-neighbourhoods of the arc, length $O(d^{\alpha_{\rm v}/2})$; off them $\lvert\partial_hh^{k-1}\rvert\le C/\sqrt d$ and $\lvert h-h'\rvert\le Cd$, so the weight changes by $C\sqrt d$; $\beta_{\rm v}=\min(1/256,\alpha_{\rm v}/2)$; channel $\le C\beta_{\rm v}^{-1}\log^3(2+m_0)/(H^2+n^2)\min(1,Cm_0/\lvert z\rvert)$; sum gives $C\beta_{\rm v}^{-1}\min(H^{-1/2},\lvert z\rvert^{-1/2})$ independent of $n$ | ✔ |
| Coverage of $p$ | $[5/2,\,5/2+1/(4N_*)]$ by this section; the rest of the compact interval by interior continuity with $\beta=\min(1/256,k-1)$ bounded below | ✔ |

### LRG-3 (§3.5 and §4; geometry.tex 235–316, explicit.tex 23–91): centre, global inverse, finiteness of $\Lambda$ — **CLOSED**

| Step | Re-derivation | Status |
|---|---|---|
| Lane–Emden jets | $y=1-s/6+ps^2/120+O(s^3)$; $B''(0)=2/3$, $B'''(0)=-p/10$, $(sB)^{(4)}(0)=-2p/5$; $\omega_c=1/\sqrt3$, $\alpha=-p/120$; $Q(0)=1/3$, $Q'=2\alpha$, $(sQ)''=4\alpha$ | ✔ exact (series solve) |
| Harmonic average | $\langle s^2\rangle=\tfrac38(u+v)^2-\tfrac12uv=(3e^2-\omega_c^2J^2)/(2\omega_c^4)$ | ✔ exact |
| **Hessian** | $E=-1+\omega_c(2I+J)+\tfrac{\alpha}{2\omega_c^2}(3(2I+J)^2-J^2)$; Hessian $=\tfrac{\alpha}{2\omega_c^2}\begin{psmallmatrix}24&12\\12&4\end{psmallmatrix}$, **det $-48$** | ✔ exact |
| **Corner derivatives** | $T_E=-3\pi\alpha/\omega_c^5$, $T_J=0$, $\Delta_J=-\pi\alpha/\omega_c^3$, $\Delta_E=0=-T_J$, $I_E=1/(2\omega_c)$, **$\det D\Psi=-6\alpha^2/\omega_c^5<0$** (equivalently $-(2\pi/T^3)\det D(T,\Delta)$) | ✔ exact. **Numeric (orbit quadrature, $p=2.5$, 3, 4.5):** fitted $T_E=3.06079$, $3.67294$, $5.50941$ against predicted $3.06079$, $3.67294$, $5.50942$; fitted $\Delta_J=0.34011$, $0.40813$, $0.61219$ against $0.34009$, $0.40810$, $0.61216$; $\lvert T_J\rvert\le1.3\times10^{-5}$ |
| **Global ordered-energy inverse** | leg 1 at constant $\Delta$ (exists since $\Delta_c$ increases), leg 2 at constant $E$; $\partial_ET\rvert_\Delta=(T_E\Delta_J-T_J\Delta_E)/\Delta_J=T_E+T_J^2/\Delta_J\ge t_-$ **because $\Delta_E=-T_J$** (mixed partials of the action, $I_E=T/2\pi$, $I_J=-\Delta/2\pi$); $\lvert\partial_\Delta T\rvert_E\rvert\le P_T/j_-$; second leg in the other order | ✔. The paper leaves the reciprocity used in $\partial_ET\rvert_\Delta\ge t_-$ implicit, but it follows from the stated $I_E$, $I_J$, and the reciprocity holds numerically (§3, LRG-1). |
| Finiteness list | $J_c^2\ge J^2+\inf Q(v-u)^2/4$ with $uv+(v-u)^2/4=(u+v)^2/4$ bounds $v/J_c$; $1/2$-Hölder turns by concavity (a value gap $\ge\tfrac12\min B''\,\mathrm{dist}^2$ on one side of the maximum; crossing case via $c_E$); determinant $1/2$-Hölder with positive minimum (now including the centre) | ✔ |
| **Weighted azimuth (4.1)** | $\lvert z-z'\rvert\le(z+z')\lvert\log z-\log z'\rvert$ (exact) applied to $\partial_\theta\chi=TJ/s$ with $\int\le2\pi$ and $s\ge J^2/2$ | ✔. **Numeric ($p=3$, 12 near-radial pairs):** LHS/RHS $\le1.5\times10^{-4}$ |
| **Near-radial $Cj_*^3\sqrt d$** | $J_c^2-J^2\le\sup Q(v-u)^2/4$ gives $v-u\gtrsim J_c$; $\lvert\nabla s_i\rvert\le C(s_i+J)/(v-u)$; $\lvert\nabla\log u\rvert,\lvert\nabla\log v\rvert\le C/J$ via $uvQ(0)=J^2$; integrating gives $\lvert\chi-\chi'\rvert\le Cd/j_*$ | ✔. **Numeric:** $\max\lvert\delta\chi\rvert j_*/d=0.34$ ($p=3$); the package reports $0.46$–$0.50$ on Plummer pairs |

---

## 4. v1 ES items

| v1 item | v2 change | Verdict |
|---|---|---|
| ES-1 (scope of weld) | main.tex 358–390 + STATUS B3: conditional, $k\in\{3/2,2\}$ only, launch class, subsequential $L^2_\tau$ slaving, growing-window $o(\delta_n^2)$; "neither decay … nor all-index exclusion" | **Resolved** (§2) |
| ES-2 (cite Paper 5A Thm 1.2(2)) | thresholds.tex 80–88 + STATUS + HANDOFF; non-strict $\lambda_1(B_{5/2,0}(1))\ge1$ | **Resolved**, correctly non-strict |
| ES-3 ($\omega_*(k,\ell)$) | $\omega_*(k)=(a/b)L$ | **Resolved** |
| ES-4 ($L$ not uniform in $k$) | "not uniform in $k$ … diverges at both ends … uniform decay qualitative" | **Resolved** |
| ES-5 (symbol overloading) | $L$ reserved for the cutoff; $K$, $\zeta$, $\mathfrak a$, $d_m$, $d_t$, $P_{\rm tr}$, $\mathsf P_{nj}$, $\mathcal V$, $\mathfrak m_J$, $\sigma$, $\widehat K$; $M$ vs $\mathcal M$ stated | **Resolved**; small residue, see ES-v2-2 |
| ES-6 (slow $R^{5-p}$ convergence) | Remark 1.4; exact circular identity $R^2m(r_c)=R^{5-p}(r_c/R)^{3-p}M(r_c)^{p-1}/2^p$ (checked exactly, using $y=M/(2r_c)$ on the $E=0$ circle) | **Resolved** |
| ES-7 (STATUS "lower endpoint") | STATUS row "Every fixed $5/2\le p<5$ … locally uniform down to $5/2$" | **Resolved** |
| ES-8 (CAP block identity) | the conditional application names the four ranges, the sign, the space and the field condition | **Resolved** |

---

## 5. New findings (all ES, minor)

| ID | Note | Fix |
|---|---|---|
| **ES-v2-1** | limits.tex 785–800: the "uniformity in degree" interpolation uses the original-plane bound as $CB_0^{9600}H^{-1/2}$. Theorem 1.2 asserts decay uniformly as $\ell+\lvert z\rvert\to\infty$. (4.5) supplies $\min(H^{-1/2},\lvert z\rvert^{-1/2})$, and the interpolation is pointwise in $(H,z)$. So the argument gives $CB_0^{-1/2}\min(H,\lvert z\rvert)^{-\theta/4}$, but the text writes only the $H$ case. | Replace $H^{-1/2}$ by $\min(H^{-1/2},\lvert z\rvert^{-1/2})$ and $H^{-\theta/4}$ by $\min(H,\lvert z\rvert)^{-\theta/4}$. |
| **ES-v2-2** | Residual overloads after the ES-5 renaming: $D_0=Uf'-U'f$ (geometry.tex 136) and $D_c$ (limits.tex 717) beside the generator $D$; a local exponent $d=\alpha+j-1$ (thresholds.tex 348) beside the action distance $d$. | Rename, e.g. $W_0$, $\mathcal D_c$, $\varsigma$. |
| **ES-v2-3** | §5's constants are tower-sized: $b_*=D_*^{-1700\cdot2^{M_*}}$, so $\alpha_{\rm v}=1/N_{\rm v}$ is triple-exponentially small and the explicit range $p-5/2\le1/(4N_*)$ is about $10^{-10^{17}}$. The paper says this ("very conservative") and only qualitative uniformity is needed, so this is not a gap. Separately, (6.13)'s "$<-1$" is not used: the next line absorbs the log with $B_0^{1/2}$ and sums $B_0^{-1/2}$. | Optional: note that $<-1$ is not needed, or absorb the log with $B_0^{\epsilon}$. |

---

## 6. Independent checks (`scratch/v2_*`)

**`v2_symbolic.py` → `.out`: 79/79 PASS.** It covers:
- the LE series;
- the jets and collapsed-node $Q$;
- the harmonic $\langle s^2\rangle$;
- the Hessian, the $-48$ determinant and all corner derivatives, including $\det D\Psi=-6\alpha^2/\omega_c^5$ and the reciprocity;
- $\det G_c=-2Q(u)Q(v)$ for a generic polynomial $B$;
- the full LRG-1 exponent chain, $C_1$, $C_2$, $\theta$ and $-99993/80000$;
- dyadic summability;
- Faà di Bruno and the coefficient $1680$;
- the inverse-branch ODE;
- the real-bound arithmetic;
- the three-circles and Taylor-tail inequalities;
- the $X'$ identity;
- the $R^2m(r_c)$ identity.

One harness fix: the symbol $b$ needed `positive=True` before the power-base expansion in the $b''$ identity.

**`v2_numeric.py` → `.out`: 48/48 PASS.** Lane–Emden by DOP853; orbit integrals by Hermite–Genocchi plus a sine substitution. Three harness fixes, none concerning the paper:
1. An empty-array guard and a `brentq` tolerance.
2. Graded quadrature. A fixed 24-point Hermite–Genocchi rule could not resolve the $O(1)$ core when turns reach $B_0^2\sim10^6$. The first run's Plummer failures came from this, and $\Delta_E$ disagreeing with $-T_J$ exposed it.
3. Plummer derivatives taken from direct orbit ODE integration. `v2_plummer_debug.out` confirms the reciprocity to $4\times10^{-5}$ at $B_0=1000$, $J=1,3$.

The reciprocity tolerance is $2\times10^{-3}$ relative plus $10^{-7}$ absolute (finite-difference noise on $\Delta_E\sim10^{-5}$ at large $J$).

---

## 7. Replay

`sh verify/reproduce.sh` on `scratch/snapshot_general_k_v2/` (standard-library Python, pdfTeX 1.40.29) **passed in 5.1 s**:
- integrity 18/18 before and after;
- `profile`, `plummer`, `checks`, `repairs` and `finite_radius` all PASS. This includes "unchanged centered-group argument, 8371 bytes", "harmonic-core Hessian (24,12,4), determinant −48", "symmetric turn Jacobian through the circle", and "B0 powers, C1=1282560, C2=10000, theta=1/20000, exponent=−99993/80000";
- **17/17 negative controls rejected**, each with its exact expected `ValueError`;
- three pdfLaTeX passes: the warning grep is empty and `cmp` is silent.

Log: `scratch/v2_replay.log`.

**Independent PDF check** (`scratch/v2_pdf_rebuild/`, `SOURCE_DATE_EPOCH=1735689600`): byte-identical to the pinned PDF (`3099d3c7…56e3`), **28 pages**, 0 warning/overfull/underfull/undefined/missing-character lines on a broad case-insensitive grep, and no `??`.

---

## 8. End-of-audit hash pin (16:01:50Z)

| Object | SHA-256 |
|---|---|
| v2 `PACKAGE.sha256` | `9614a76061037d2814cad3bc23cc9f9b85739975137e900fd0fa414b286f9e3c` (= start) |
| v2 `paper/main.tex` | `ccd1a7128ddd9124a4843d59955d06937ab9c6937f8fbb962bae176be0a2cd83` (= start) |
| v2 `paper/main.pdf` | `3099d3c78bdec70a413c9b055546cda9392ce224f00390ddd5621770c52e56e3` (= start) |
| v2 manifest | 18/18 OK; listing identical; 0 files newer than the start |
| v1 | `70271aed…d80da` / `48b974f2…3f4c` / `aa68a3f0…8e8a` unchanged; 15/15 OK; 0 files newer |

Artefacts are in `scratch/`:
- `v2_timeline.log`;
- `v2_symbolic.{py,out}`, `v2_numeric.{py,out}`, `v2_plummer_debug.{py,out}`;
- `v2_replay.log`, `v2_pdf_rebuild/` and `snapshot_general_k_v2/`.
