# Independent blind cross-model adversarial audit — `recurrence/track_b_positive/`

**Target:** *Fast correlations and confinement near a Lane–Emden star* (Track B / Positive route, research draft, 17 Dec 2026, 15 pp.)
**Auditor:** Claude Opus 5.5 (Claude Code), acting as a hostile specialist referee. Independent of the author pipeline.
**Date:** 2026-12-17. **Workspace:** `independent_audit_track_b_positive_20261217/` (the only directory written). The source package was treated as read-only throughout. Git, registries and every other directory were left untouched.

---

## 0. Executive verdict

| Question | Answer |
|---|---|
| Did I break **Theorem 1** ($D_P\equiv0$ without a vanishing-variance hypothesis)? | **No.** I reconstructed Lemma 4 and Proposition 5 independently and found them correct. The frequency-zero, quantifier-order, sign and moving-frame attacks all fail (§4.3–4.5). |
| Did I break **Theorem 2** (fixed-frame hard confinement through $\lvert t\rvert\le d^{-1-\beta}$ from launch data alone)? | **No.** Lemmas 7, 8 and 9, the tag budget (23)–(24), every exponent and the stopping argument check out. There is no circularity at the first-exit time (§4.8–4.10). |
| All-time translated tails, eq. (3) and (16) [the prompt's "Proposition 6"] | **Survive** (§4.6). |
| Paper's Proposition 6 (finite signed observables) | **Survives** (§4.7). |
| Theorem 10 ($C\varepsilon^{11/18}$ at $\mu=\varepsilon^{1/9}$) | **Survives** (§4.11). |
| Corollary 11 | **Survives**, including all three $a_\varepsilon$ regimes, with the author's own flag on the $k<2$ zero trace (§4.12). |

**Issue count** (register in §4.14):
- 0 Fatal
- 0 Substantial Gap
- 4 Locally Repairable Gaps (LRG-1…4): terse steps that need write-up, none in doubt
- 0 Formula/Sign Slips, after explicit re-derivation of every displayed sign and exponent
- 7 Exposition/Scope items (ES-1…7)
- 2 further labels (P1, P2) that are misquotes in the audit prompt (and, for P1, in STATUS.md), not errors in the paper

**Sharpest remaining point (my assessment).** The proof has no logical gap. Its weakest link is *effectivity* at a single place: **Lemma 3's finite order $N$**, obtained by a non-constructive compactness argument. Theorem 2's $\beta=1/(80N)$ and its smallness threshold $\varepsilon_0$ both depend on it. My numerics on actual polytropes (§5.2) show the collar $e_0\le E\le e_b$ sits **quantitatively next to the Kepler degeneracy** $\Delta=2\pi$ for centrally concentrated stars:

| Polytrope | $2\pi-\max_{\text{collar}}\Delta$, $e_b=0.55e_0$ | $2\pi-\max_{\text{collar}}\Delta$, $e_b=0.51e_0$ |
|---|---|---|
| $k=1.1$ | $4.5\times10^{-2}$ (s2) | $1.1\times10^{-3}$ (s2b) |
| $k=1.5$ | $1.1\times10^{-2}$ (s2) | — |
| $k=2$ | $1.5\times10^{-3}$ (s2) | $9.0\times10^{-6}$ (s2c: quadrature = direct ODE) |
| $k=3$ | $3$–$4\times10^{-6}$ (s2 / s2b grid) | $3$–$5\times10^{-9}$ (s2c; the s2b grid gives $-10^{-7}$, i.e. noise) |
| $k=3.4$ | $\approx2\times10^{-8}$ (s2c, three methods $1.6$–$2.2\times10^{-8}$) | (grid noise) |

At $k=3$ the relative lower bound on $\max_{j\le3}|\partial_p^j\,\ell\cdot\Omega|$ drops to $10^{-4}$, and the minimizing direction is exactly $\ell=(1,-1)/\sqrt2$. Theorem 2 is therefore true but **ineffective**, and its $\varepsilon_0$ can be astronomically small for $k\to7/2$ or $e_b\to e_0/2$. The paper's own scope statements ("for some $\beta>0$ and small $\varepsilon$"; STATUS: "No numerical value of $N$ is certified") are accurate. The mathematically open frontier is the one the authors name: restarting the tag/impulse budget beyond $d^{-1-\beta}$ (all-time confinement), single-orbit selection, and realizability.

---

## 1. Integrity: SHA-256 at start and end

Verified with `shasum -a 256` at the start of the audit (before any reading) and again at the end (2026-12-17T15:52:31Z). **Identical at both times.**

| File | SHA-256 | Start | End |
|---|---|---|---|
| `PACKAGE.sha256` | `03aeada26db2875db03a120fa6eec7d9789b7d9b622bd355d1c6714ae1b28a36` | match (pinned) | match |
| `paper/main.tex` | `c164a8dd457cfb50ba0127a808e6b09044eabe4b6da9ca7d10e4bec1e969d52b` | match (pinned) | match |
| `paper/main.pdf` | `0333ce4130c270672c417423a65323523af5bdf71b3511c0bafb812612f76429` | match (pinned) | match |

`shasum -a 256 -c PACKAGE.sha256`, all 15 entries **OK** at start and at end:

```
HANDOFF.md            6b37bad4337fe7d148c02e31c3f2b535e1738872abe060a8960fad0d32c047f8  OK
STATUS.md             f061fbac49ff3a61a13192b6e7732c57b9b88aaecdcad20c2b71b40e86ab57db  OK
milestone.json        255b0793f00749f391d977d171a47bec64cf9987dc119ab22ed8639356a09729  OK
paper/main.pdf        0333ce4130c270672c417423a65323523af5bdf71b3511c0bafb812612f76429  OK
paper/main.tex        c164a8dd457cfb50ba0127a808e6b09044eabe4b6da9ca7d10e4bec1e969d52b  OK
verify/AUDIT.md       36a01194b1aa683d4fdd73bd166826a1204b3914667c4ba77bd069967f75798f  OK
verify/REPLAY.log     0b280924ca67438ee74dd6ec4977482c761f039c391d9903ac23c31d73da1008  OK
verify/identities.log 3ad64307171b2bbec9bd0b6cefadeb26208fdab3e4824ed32bef705746c9dfe9  OK
verify/identities.py  550ec9e1f1389fde2bbfb0c67c3841ce64ee88c0da957231159c41e25d9f71a3  OK
verify/impulse.log    35dacf905f10bd8cee784dca050e7dc311512ba05d1a484a3f9e16928c2c2a90  OK
verify/impulse.py     81df5fc0da0bed9f20b247595a364445d372dcf3b57939c7912427e56dd985a7  OK
verify/orbits.log     cff6e0b019802eeabac35e25bdf1d540fb83241153d54088bc4915e74aa4bab2  OK
verify/orbits.py      47d0798dd3fc641a0fbcd3ddcf20cf63ad864065c19585179d9794c96587e0cb  OK
verify/reproduce.sh   7be53b4301ee3918009e730e7abbd03a5d3263bf552e6eccc0806fabaf0d7c7f  OK
verify/requirements.txt 88dd47deb18dd5cd0b2ed67ee54098536033a1820d722f320c838e14216fd546 OK
```

No file in `track_b_positive/` is newer than `PACKAGE.sha256` (`find -newer` is empty).

## 2. Protocol actually followed

1. Digests were verified, the workspace created, and `track_b_positive/` copied to `scratch/snapshot/`.
2. **Blind phase.** I read `paper/main.tex` in full (lines 1–1222) and wrote the analytical reconstruction (`scratch/BLIND_NOTES.md`). I then wrote and ran my own scripts `s1`–`s7` **before** opening `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md` or `verify/*.py`/`*.log`.
3. One external input was used in the blind phase: a citation check of LMR (arXiv:1007.4095 v1, the only arXiv version), §4.6.
4. I ran `sh verify/reproduce.sh` in the snapshot. Only then did I read `reproduce.sh` (inspected for safety just before running), `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md` and the author logs.

**Numbering** (confirmed from `pdftotext` of the shipped PDF): Thm 1 `main`, Thm 2 `launch`, Lem 3 `finite`, Lem 4 `equal`, Prop 5 `packet`, Prop 6 `finiteobs`, Lem 7 `var`, Lem 8 `passive`, Lem 9 `path`, Thm 10 `filter`, Cor 11 `exact`. Equations run (1) `defect` … (28) `edge`.

**Two corrections to the audit prompt (Exposition/Scope, prompt-side):**

- **(P1)** The prompt's "Proposition 6: all-time translated tails and (16)" does not match the paper. In the paper, Proposition 6 is *Finite signed observables* (lines 622–660). The tail bounds are Theorem 2 eq. (3) with the proof in §4 (lines 430–567); eq. (16) is in §5. STATUS item 4 uses the prompt's association. I audit both.
- **(P2)** The prompt's horizon "$|t|\le\varepsilon^{-1/2-\beta}$" misquotes the paper. The paper states $|t|\le d^{-1-\beta}=\varepsilon^{-1/2-\beta/2}$ (line 157). This matches the abstract's $\varepsilon^{-1/2-\sigma}$ with $\sigma=\beta/2$ and STATUS's $\varepsilon^{-1/2-1/(160N)}$. The paper is internally consistent.

---

## 3. Result-by-result verdict table

Classification key: **F** Fatal · **SG** Substantial Gap · **LRG** Locally Repairable Gap · **FS** Formula/Sign Slip · **ES** Exposition/Scope. Issue IDs refer to §4.14.

| Result (lines; eqs.) | Verdict | Issues | Independent evidence |
|---|---|---|---|
| **Theorem 1** Slow evolution without a variance hypothesis (108–137; proof 662–758; (1), (2), (20)) | **Correct** in both settings (B), (L), at any origin $p_n$; zero-trace clause correct | LRG-3 (angular $H^2$ of $H$ terse), ES-4 | §4.3–4.5; s1 bracket identities; s4 toy (13/13) |
| **Theorem 2** Launch estimates (146–165; §4 430–567, §5 761–898, §6 901–986; (3), (4)) | **Correct**; all-time translated part and fixed-frame hard confinement | ES-1 (ineffective $\beta,\varepsilon_0$), LRG-4 | §4.6, 4.8–4.10; s1 exponents; s2/s2b/s2c; s3; s7 |
| **Lemma 3** Uniform sublevel bound + spectral statements (234–298; (5), (6)) | **Correct** (qualitative). Surface crossing at $k=1.1$ handled correctly by fixed-$b_1$ $p$-analyticity | LRG-1 (regularity across $b_1=R^2$ sketched), ES-1, ES-2 | §4.2; s2 (72/73, the one FAIL is a moderate-$h$ diagnostic), s2b, s2c |
| **Lemma 4** Equal frequencies (310–350; (7)) | **Correct**, separately for work and torque, for all real $\omega$ including $0$ | none | §4.3; s1 (div-free, commutation); s4 (relative error $4\times10^{-32}$) + 4 NCs |
| "A false shortcut" (352–370) | **Correct** as a diagnostic: pairing $=-2\lambda c_q\int(x_1^2+x_2^2)\lvert R_3\phi\rvert^2\ne0$, $\Pi h_0=0$ | none | s5 (MC $-1.7512\times10^{-3}$ vs quadrature $-1.7539\times10^{-3}$) |
| **Proposition 5** Passage to packets (372–421; (8), (9)) | **Correct.** The finite family is fixed by compactness of $[-\infty,\infty]\times$ (weak unit ball), uniformly in $\omega,n$, *before* Plancherel | none | §4.4; s4 (freq-zero and adversarial packets, Prop 5 mechanism vs NCs) |
| Eq. (10) LMR coercivity on slice $X$ (441–452) | **Correct**; citation accurate in substance | ES-5 (state Gårding form + null-space step) | §4.6; LMR v1 Prop 3.6 / (3.29) |
| Centre construction (454–476) and $\lvert y'\rvert\le C\varepsilon$ (557–564) | **Correct** | LRG-4 (gluing sketched) | §4.6 |
| Eq. (11) kinetic interpolation (478–487) | **Correct** ($7/12$, $1/4$, $5/6$) | none | s1 |
| Eq. (12) budget, eq. (13) coercivity with tag (489–554) | **Correct** in both versions | none | §4.6; s1 ($Q'(f_*)=e_0-E$, $Q''(f_*)=1/\mathfrak w$; NC wrong-sign Casimir) |
| Eq. (14) weak form, (15) work, (16) local cost (570–608) | **Correct**; no $\ddot y$ (inertial) term exists because only $x$ is translated | none | §4.1, 4.6 |
| Eq. (17) response $\mathcal R$ (610–619) | **Correct** (coercive, compact, even) | none | §4.5 |
| **Proposition 6** Finite signed observables (622–660; (18), (19)) | **Correct** | none | §4.7 |
| Zero initial trace (705–758; (20)) | **Correct** (bracket projection formula and DiPerna–Lions renormalization) | LRG-3 | §4.5; s1 ($\{L_i,H(L)\}=(\nabla_LH\times L)_i$) |
| **Lemma 7** $\lVert D\Phi^s\rVert\le C(1+\lvert s\rvert)$ (772–795) | **Correct** | none | §4.8; s3 (slopes 0.985–1.000 on 4 orbit types) |
| **Lemma 8** Averaging a passive height (797–873; (21), (22)) | **Correct**; bound is uniform in $R_0$, so no resonance loophole | LRG-2 (passive weak form with $H^1$ test, one line) | §4.9; s4 Strichartz (uniform-in-$R_0$ exponents 0.94 / 0.38 / 0.00) |
| Tag budget (23) and improved bound (24) (875–898) | **Correct**; every exponent verified | none | s1 |
| **Lemma 9** Impulse along every label (906–972; (25)) | **Correct** | none | §4.10; s7 ($\lVert K_r\rVert^2_{L^2}\in[80,111]$ for $r$ from 0.4 to 0.05; cold-stream NC $\propto r^{-2}$) |
| Final stopping argument (974–986) | **Correct**, no circularity; last partial interval included | none | §4.10 |
| Eq. (26) product bound (993–1004) | **Correct** | none | §4.11 |
| **Theorem 10** Filtered quadrupole (1010–1113; (27), (28)) | **Correct**; $\mu=d^{2/9}$ balances $d\mu=d^{5/3}\mu^{-2}=d^{11/9}=\varepsilon^{11/18}$ | ES-3 (half-line wording), ES-7 ($\mu_0$ inherits the Kepler gap) | §4.11; s1 |
| **Corollary 11** Launches inside $E\le e_0$ (1121–1167) | **Correct**; $a_\varepsilon$ in all three regimes | ES-6 ($k<2$ trace honestly flagged as open) | §4.12; s1 ($B_0$ integrals) |
| Inversion-symmetric launches (1169–1174) | **Correct** | none | §4.6 |
| §9 Scope / distant-cloud obstruction (1177–1201) | **Correct** as a static snapshot; scope statements accurate | none | s5 (field distance 0.21 / 0.39 stays O(1) as $\varepsilon\to0$; $\int J^2f\sim\varepsilon^{-1}$) |

---

## 4. Independent reconstructions, attacks and findings

### 4.1 Linearization, sign of $D$, moving frame (Attack 1 sub-item; Attack 3 "$\ddot c$" probe)

With $D=\{\cdot,E\}=v\cdot\nabla_x-\nabla U_*\cdot\nabla_v$, $\nabla_vf_*=F'(E)v=-\mathfrak w v$ and $D(\mathsf Ju)=v\cdot\nabla u$, I derive for $f^y(t,x,v)=f(t,x+y(t),v)$:
$$\partial_tg+D(g+\mathfrak w\mathsf Ju)+b\cdot\nabla_vg=y'\cdot\nabla_x(f_*+g).$$
Testing with $\zeta\psi$ ($D\zeta=0$, $\mathfrak w\zeta=\mathfrak w$, $\nabla_x\zeta=0$ on $\operatorname{supp}f_*$) gives exactly (14), with $\mathcal N_t$ as printed. **No inertial term $-\ddot y\cdot x$ appears.** The frame translates positions only and leaves velocities unchanged, so it is a re-centring, not a boost. Its only cost is the transport term $y'\cdot\nabla_x$, which is $O(d^2)$. In addition, $\int f_*\nabla_xP=\int\mathfrak wP\,\partial_iU_*=-\int\mathfrak wP\,Dv_i=0$ because $D(\mathfrak wP)=0$ (line 591). Both checks are symbolic in s1. The sign of $D$ matters nowhere in Lemma 4 (§4.3).

### 4.2 Lemma 3: stellar frequencies across the surface (Attack 2, probe #1)

**Reconstruction.**
- $B=2sU_*(\sqrt s)\Rightarrow B''=M/(2r^3)+2\pi\rho_*$ (s1).
- $B''$ is strictly decreasing for all $s$: the mean density is strictly decreasing and $\rho_*$ is non-increasing. This holds through $R$ and outside the star (s2: $\max\Delta_sB''<0$ on $[0,4R^2]$ for $k=1.1,1.5,2,3$).
- The identities $2Es-B-J^2=(s-a)(b_1-s)B[a,b_1,s]$, $J^2=ab_1C(0)$, $2E=B[a,b_1]$ and $\int dm/s=\pi/\sqrt{ab_1}$ are verified in s1. So are the epicyclic value $2\pi/\sqrt{1+rM'/M}$ and the Prüfer rate $1+r^2M'(u_1')^2/[J^2((u_1'')^2+(u_1')^2)]$, which matches line 214 exactly.

**Key structural point, verified.** On the collar $e_0\le E\le e_b<e_0/2$ every pericentre lies inside the star: $a\le r_c(e_b)^2<R^2$, with $r_c(e_b)/R\approx0.909$ at $e_b=0.55e_0$ for all four stars (s2). Hence:
- the only node varied in the proof (the inner turn $a=p^2$) always lies where $U_*$ is analytic;
- the non-analytic surface enters only through the fixed outer node and the $s$-integration, which needs only $B\in C^1$.

The derivative order $N$ is therefore finite and uniform for every $1<k<7/2$, including $k=1.1$. This is so even though for $k=1.1$ the potential is only $C^{4,0.6}$ at $R$ and $B^{(5)}\sim(R-r)^{-0.4}$ blows up (s2 NC: $|(\theta^n)'''|$ grows from $0.015$ to $0.093$ as $R-r$ goes from $10^{-2}$ to $10^{-4}$). A proof using joint analyticity in $(a,b_1)$ would fail. The paper's fixed-$b_1$ route avoids this.

**Numerical confirmation (s2).**
- $T$ is strictly increasing in $a$ at fixed $b_1\in\{0.7,1,1.3,2\}R^2$ for every star, including surface-crossing $b_1$.
- $\pi\le\Delta<2\pi$ on the collar, and $(\Delta-\pi)/J\in[0.44,0.94]$.
- The jump of $\partial_p^j\Omega$, $j\le3$, across $b_1=R^2(1\pm\delta)$ decreases linearly in $\delta$: $2.6\times10^{-3}\to8.8\times10^{-5}$ at $k=1.1$. This is consistent with continuity of $p$-derivatives through the surface.
- Over the collar and 721 directions $\ell$, some $\partial_p^j(\ell\cdot\Omega)$ with $j\le3$ is bounded away from zero (relative minimum $4\times10^{-2}$, $2\times10^{-2}$, $3\times10^{-3}$, $1.1\times10^{-4}$ for $k=1.1,1.5,2,3$).
- Order $N\ge2$ is genuinely needed, at $p=0$ and $\ell=(\pm1,0)$, where $\partial_p(2\pi/T)=0$. This matches the AUDIT remark that "the derivative order need not be one".
- **NC:** an orbit entirely outside the star (possible only if $E>e_0/2$) has $\Delta=2\pi$ to $3\times10^{-12}$. Then $\ell=(1,-1)/\sqrt2$ makes $\ell\cdot\Omega\equiv0$ on an open set, and both (6) and the spectral claim fail. **The hypothesis $e_b<e_0/2$ is sharp for this lemma.**

**Effectivity (ES-1).** See §0 and §5.2: for $k\gtrsim2$ the collar is within $10^{-3}$–$10^{-8}$ of $\Delta=2\pi$. The sublevel exponent for $m=(1,-1)$ is pre-asymptotic (0.07–0.2) at moderate $h$ and rises to 0.3–0.95 only at small $h$ (s2b). Lemma 3 is correct, but $C$ and $N$ are uncontrolled. Recommended addition: state that $C,N,\beta,\varepsilon_0$ depend on $(k,c_*,e_0,e_a,e_b,\Delta_0)$ and degenerate as $e_b\uparrow e_0/2$ and as $k\uparrow7/2$.

### 4.3 Lemma 4: equal frequencies (Attack 1, highest priority)

**Independent proof.**
1. Put $L=-iD$, so $D=iL$. Then (7) reads $(L+\omega)h=-\mathfrak wLH$, $H=\mathsf J\phi$, with $\mathsf J\phi\in\mathrm{Dom}(D)$ since $D\mathsf J\phi=v\cdot\nabla\phi\in L^2$.
2. Because $\mathfrak w=\mathfrak w(E)$ commutes with the stellar group, functional calculus gives $\mathbf1_{|L+\omega|\ge1/j}h=T_jH$ with $T_j=-\mathfrak w\,\mathbf1_{|L+\omega|\ge1/j}L/(L+\omega)$ exactly.
3. $T_jH\to h-\mathbf1_{\{L=-\omega\}}h$. The atom is zero: for $\omega\ne0$ because $L$ has no nonzero eigenvalue on all of $\mathcal D$ (Lemma 3, *including the vacuum collar where $\mathfrak w=0$*); for $\omega=0$ because $\ker L=\Pi L^2$ and $\Pi h=0$.
4. $T_j$ is bounded and **self-adjoint**: a real Borel function of $L$ times $\mathfrak w$. Let $X$ be skew and commute with the stellar group and with $\mathfrak w$. Then $\overline{\langle T_jH,XH\rangle}=-\langle T_jH,XH\rangle$, so $\operatorname{Re}\langle T_jH,XH\rangle=0$. Pass to the limit $j\to\infty$.
5. The three generators qualify:
   - $X_P=P_EX_E+\sum_iP_{L_i}X_{L_i}$;
   - $P_ED$, whose flow $z\mapsto\Phi^{sP_E(z)}z$ has Jacobian $1+s\,DP_E=1$;
   - the torque part $\sum P_{L_i}X_{L_i}$, which has divergence $\sum_{ij}P_{L_iL_j}\varepsilon_{jik}L_k=0$.

   All three preserve $E$ and commute with $X_E$ (s1: divergence-free and $\{E,L_i\}=0$ for spherical $U$).

**Attack results.**
- *Generator sign:* irrelevant. Replacing $-\mathfrak w$ by $+\mathfrak w$, or $L+\omega$ by $L-\omega$, keeps the multiplier real (s4 control: still $0$).
- *Pole at $\omega=0$ / resonances:* $T_j$ is not uniformly bounded in $j$, as the AUDIT also notes, and no uniform bound is used. Convergence comes from $h$ being given in $L^2$.
- *What breaks it (s4 NCs):*
  - (a) a **complex** multiplier, e.g. the Landau prescription $L+\omega+i\gamma$: $\operatorname{Re}\langle h,XH\rangle=-7.6\times10^{-3}\ne0$ at $\gamma=10^{-3}$. This is the quasilinear resonant flux, but $\lVert h\rVert^2\sim\gamma^{-1/2}\to\infty$, and the normalized value falls from $-0.48$ to $-0.007$;
  - (b) a **non-commuting** skew $X$: value $0.27$;
  - (c) a vacuum band on which the frequency is **flat** ($\ker L\supsetneq\Pi L^2$, the Kepler analogue): $\sup|Q_P|=3.5\times10^{-2}$ at residual $5\times10^{-15}$;
  - (d) an **isochronous** vacuum band (embedded eigenvalue): $\sup|Q_P|=1.1\times10^{-3}$ at residual $5\times10^{-14}$.

  Cases (c) and (d) show precisely what is load-bearing: **the spectral clause of Lemma 3 on the unoccupied collar.** The paper secures it with $e_b<e_0/2$.

**Verdict:** correct. The lemma holds for the total of any complex superposition at one frequency and separately for the work and torque generators. It does **not** claim that individual ordered cross terms vanish, and the AUDIT's $+1,-1$ example confirms that they need not.

### 4.4 Proposition 5: passage to packets (Attack 1, probes #1–#2)

**Quantifier order (probe #2).**
- The space $K=[-\infty,\infty]\times\{\lVert h\rVert\le1\}_{\text{weak}}$ is compact and metrizable ($L^2(\mathcal D)$ is separable).
- $R_\psi(\omega,h)$ is jointly continuous on $K$. At $\omega=\pm\infty$ it equals $\pm i\langle h,\psi\rangle$, which is why the $1/(1+|\omega|)$ normalization is needed.
- $R_a$ is weakly continuous. $Q_P(h)=\operatorname{Re}\langle h,\{P,\mathsf J\mathsf Kh\}\rangle$ is weakly continuous on bounded sets because $\mathsf K:L^2(\mathcal D)\to\mathcal H$ is compact and $\{P,\mathsf J\phi\}=-\nabla_vP\cdot\nabla\phi$ is $L^2$-bounded by $\lVert\phi\rVert_{\mathcal H}$ (s1).
- On the compact set $\{|Q_P|\ge\eta\}$ there is no common zero. At $\omega=\pm\infty$ the residuals force $h=0$; at finite $\omega$ they give (7) with $H=\mathsf J\mathsf Kh$ and $\Pi h=0$, so Lemma 4 applies.
- So **finitely many** $R_j$, chosen from $\eta$ and $P$ alone, satisfy $\sum|R_j|^2\ge c_\eta$ there. Homogeneity gives (9) for every $(\omega,h)$. The finite family depends on neither $\omega$ nor $n$, and is fixed before integrating in $\omega$.

**Plancherel step.** $K_P=\{P,\mathsf J\mathsf K\cdot\}$ acts only in phase space, so $\int\langle\hat h,K_P\hat h\rangle d\omega=\int\chi^2\langle H_n,K_PH_n\rangle d\tau$. The $d_n\partial_\tau s_\psi$ term enters only through the bounded multiplier $id_n\lambda/(1+d_n|\lambda|)\to0$ pointwise, so dominated convergence applies. No slow-time regularity is used. Polarization $\int\chi_1\chi_2Q=\tfrac14\int[(\chi_1+\chi_2)^2-(\chi_1-\chi_2)^2]Q$ gives every test $\xi=\xi\cdot\chi_{\supp}$.

**Frequency-zero concentration (probe #1).** Packets with spectral support in $(0,\delta)$ and $\Pi h=0$ (for instance nearly-radial quadrupole content at $(2\Delta-2\pi)/T\asymp J\to0$) are weakly null: $\langle h,\psi\rangle=\langle h,\mathbf1_{0<|L|<\delta}(1-\Pi)\psi\rangle\to0$. So $\mathsf Kh\to0$ strongly and $Q_P\to0$. **There is no blow-up at the pole**, because the argument never inverts $L+\omega$.
- s4, random packets: $|Q_P|=1.1\times10^{-5}\to5\times10^{-9}$ as $\delta$ goes from $0.2$ to $0.003$.
- s4, *adversarial* (top eigenvalue of $K_P$ on that spectral subspace): $\sup|Q_P|=1.6\times10^{-2}\to6.3\times10^{-6}$.
- s4, Prop 5 mechanism: $\sup\{|Q_P|:\lVert h\rVert=1\}$ under an increasing residual penalty goes $3\times10^{-2}\to1.2\times10^{-9}$ for the twist model, while staying $O(1)$ for the two NC models of §4.3.

A packet narrowing onto a single resonant torus with bounded $L^2$ norm is likewise weakly null. A singular torus measure is outside the hypothesis, as stated on lines 426–427.

**Verdict:** correct. I found no illicit exchange of limits.

### 4.5 Theorem 1: assembly and zero trace

- **Extraction.** By (15), $|\Delta_\tau\langle Q_n,P\rangle|\le C_P(\lVert u\rVert+|y'|)/d\cdot|\Delta\tau|=O(|\Delta\tau|)$. Combined with the $L^2$ bound and density of polynomials in $\Pi L^2$ this gives uniform weak convergence of $\Pi Q_n$. In (L), $G_n-Q_n$ has $L^1$ norm $O(d)$ by (3) and is therefore uniformly weakly null.
- **Window claim.** From (18): $\lVert\bar u_I/d-\mathcal R\bar q_I/d\rVert\le\eta+C_\eta(|I_n|^{-1}+d)$, and $\mathcal R$ is compact.
- **Limit identification.**
  - The weak limit satisfies $(1-\Pi)(Q'+\mathfrak w\mathsf JU')=0$ and $U'=\mathsf KQ'\in X$.
  - Then $\mathsf B(U',\phi)=-\langle A,\Pi\mathsf J\phi\rangle$, so $U'=\mathcal RA$.
  - $\mathsf B$ is coercive on $X$ because $\Pi$ is also the orthogonal projection in $L^2(\mathfrak w\,dz)$ and $\operatorname{ran}M_E\subset\operatorname{ran}\Pi$.
  - $\mathcal RA$ is even: $\Pi\mathsf J$ kills odd $\phi$, and $\mathsf B$ respects parity.
- **Proposition 5 hypotheses for $H_n=Q_n-G_\infty$.**
  - Residual (8) with $s_\psi=-\int G_\infty\psi$; the error is $O(d+d^{2/3})$, where $d^{2/3}=\lVert u_{\rm out}\rVert/d$.
  - $\int(G_\infty+\mathfrak w\mathsf JV)D\psi=0$ since $(1-\Pi)(\cdot)=0$.
  - Replacing $G_n\to Q_n$ is controlled by the compact range of $\{P,\mathsf J\mathsf KH_n\}$.
  - The $G_\infty$ term vanishes by weak convergence of $\mathsf KH_n$.
- **Slow equation.** Divide $\mathcal N(P)$ by $d^2$; (16) makes the cut-off cost $O(d^{2/3}+d)$.
- **Zero trace.** I re-derived $\Pi\{P,\mathsf JV\}=-J^{-1}\nabla_{S^2}P\cdot(n\times\nabla_{S^2}H)$:
  - $\{L_i,\mathsf JV\}=-(x\times\nabla V)_i$;
  - $\Pi$ commutes with rotations;
  - $\{L_i,H(L)\}=(\nabla_LH\times L)_i$ and $L\times\nabla_LH=n\times\nabla_{S^2}H$ (s1, symbolic).

  The $\mathfrak w\mathsf JV$ term pairs to $\int\mathfrak w\{P,(\mathsf JV)^2/2\}=0$, and the $\mathfrak wH$ term to $\int\nabla P\cdot(n\times\nabla H^2/2)=0$. What remains is $\partial_\tau A+\operatorname{div}_{S^2}(AY)=0$ with $\operatorname{div}Y=0$, $A\in L^2$ and $\nabla Y\in L^2$, so the $p=p'=2$ DiPerna–Lions commutator lemma applies. Renormalizing with $\beta(A)=\sqrt{1+A^2}-1$ and extending by zero gives $A\equiv0$.
  - The coefficient $Y$ depends on $A$, but only the linear transport identity for this particular $A$ is used. No uniqueness for the quadratic slow system is needed, and none is claimed (line 1201).
  - In (L) at $p_n=0$: $\lVert g(0)\rVert_2\le\lVert f_0-f_*\rVert_2+C|y(0)|=O(\varepsilon)=o(d)$.
- **Translated frame without a future support assumption.** Every input (box bounds $\lVert q\rVert+\lVert u\rVert\le Cd$, $\lVert u_{\rm out}\rVert\le Cd^{5/3}$, $|y'|\le Cd^2$, the cut-off and translation terms in $\mathcal N$) holds for all $t$ from §4 of the paper. I found no hidden boundary term.

### 4.6 Section 4: translation, energy budget, tails (Attack 3; the prompt's "Proposition 6")

**LMR citation (checked against arXiv:1007.4095 v1, the only arXiv version; the published Invent. Math. version was not checked).**
- Thm 1.2 assumes $\lVert f_0-Q\rVert_{L^1}\le\eta$, $H(f_0)\le H(Q)+\eta$ and $\lVert f_0\rVert_\infty\le\lVert Q\rVert_\infty+M$, and concludes $\lVert(1+|v|^2)(f(t)-Q(\cdot-z(t)))\rVert_{L^1}\le\varepsilon$ for all $t\ge0$. This matches the paper's "height, mass proximity and upper energy error".
- The equilibrium class ($F\in C^1$ on $(-\infty,e_0)$, $F'<0$, polytropes with $0<q<7/2$) contains $1<k<7/2$.
- LMR uses $\Delta\phi=\rho$, which matches "use $4\pi f$".
- **(3.29)** reads $(\mathcal Lh,h)\ge c_0\lVert\nabla h\rVert^2-c_0^{-1}\sum_i(\int h\,\Delta\partial_i\phi_Q)^2$ for all $h\in\dot H^1$, with $\ker\mathcal L=\operatorname{span}\partial_i\phi_Q$ and $\Pi$ the energy (shell) projection. Since $\int h\,\Delta\partial_i\phi_Q=-\int\nabla h\cdot\nabla\partial_i\phi_Q$, the correction terms vanish on the $\dot H^1$-orthogonal complement of the kernel. This is exactly the "gap on the orthogonal complement" used on lines 448–449.
- Transfer to the slice $X$: I verified directly that $\partial_iU_*$ is in the **null space** of the form, not merely isotropic, since $\int\mathfrak w\,dv=-\partial_U\rho_*$ gives $q(\partial_iU_*,\psi)=0$ for all $\psi$. The slice functionals evaluate to $-M(R)\delta_{ij}$ on the kernel. Hence $\phi=k+\phi_\perp\in X$ has $|k|\le C\lVert\phi_\perp\rVert$ and $q(\phi)=q(\phi_\perp)\ge c\lVert\phi\rVert^2$. ES-5 asks only that this step be written.

**Budget (12)** is verified: $E-e_0+Q'(f_*)=0$ inside and $=h(E)$ outside, the cross term $-(U_*,u)_{\mathcal H}=\int gU_*$, and translation invariance. **Coercivity (13)** follows the contradiction argument:
- $B_f\le C_f$ because $f-l\ge0$ and $h\ge0$;
- $H=0$ on $E>e_0$ since $\lVert f/\lambda\rVert^{1+1/k}_{1+1/k}\le C\lambda^{1-1/k}\to0$;
- interior Casimirs give $M_EH=0$, which needs $\varepsilon=o(\lambda)$, supplied by the $\varepsilon^2$ term;
- $Q''(f_*)=1/\mathfrak w$ gives the liminf bound;
- Cauchy–Schwarz with (10) gives $\lVert V_0\rVert^2\le\sqrt{1-c}\lVert V_0\rVert^2$.

The tagged fixed-frame version needs $u\in X$, which holds because the support is confined and the first moment is zero, and qualitative fixed-frame proximity, where overlap plus zero first moment forces the LMR translation to be $o(1)$. Both hold on the stopped interval.

**Tails.** $h(E)\ge c_e(1+|v|^2)$ on $E>e$ ⇒ $\int_{E>e}(1+|v|^2)f^y\le C_e\varepsilon$. Then (11) with $m,K\le C\varepsilon$ gives $\varepsilon^{7/12+1/4}=\varepsilon^{5/6}$ (s1).

**Centre.** Differentiating $\int\Psi f^y=0$ gives $(\int\nabla\Psi f^y)y'=\int(\nabla\Psi-I)vf^y$. The $-I$ term is free by zero momentum, and $(\nabla\Psi-I)$ vanishes on the ball containing the projection of $\mathcal D$, so only $E>e_b$ mass contributes and $|y'|\le C\varepsilon$.
- The distant-mass probe does not affect the centre: $\Psi$ is compactly supported, so a mass $\varepsilon$ at radius $1/\varepsilon$ does not move it (s5 shows such a static configuration keeps $\lVert u\rVert_{\mathcal H}=0.21$ or $0.39$ away from the centred star).
- Total drift $\int_{\mathbb R}|y'|$ is *not* controlled, and the paper says so (line 1195).
- On a confined interval from launch, $y\equiv0$ by local uniqueness of the slice root, because $\int\Psi f=\int xf=0$. The fixed-frame and translated statements are therefore consistent.

**Local cost (16).** The cut-off-derivative and $(1-\zeta)$ terms live on $\mathcal D\cap\{E>e_a\}$, where $g=f^y$ has mass $O(d^2)$:
- the near field gives $O(d^2)\cdot\lVert\nabla\mathsf Kq\rVert_\infty=O(d^{2/3})$ (kernel split at $r=d^{2/3}$, s1);
- the omitted field gives $\lVert f^y\mathbf1\rVert_{L^2}\lVert\nabla u_{\rm out}\rVert\le Cd\cdot d^{5/3}$;
- the translation terms give $|y'|\lVert g\rVert_{L^1(\mathcal D)}=O(d^3)$.

Total $O_P(d^{8/3}+d^3)$, **as stated**. No $\ddot y$ term (§4.1).

**Inversion-symmetric launches (1169–1174).** If $y$ is a root then so is $-y$, by oddness of $\Psi$. Both lie in the uniqueness ball, so $y=0$. Correct.

### 4.7 Proposition 6 (paper's): finite signed observables

The identity
$$-\mathsf B(u,\phi)=\langle q,\Pi\mathsf J\phi\rangle+\langle q+\mathfrak w\mathsf Ju,(1-\Pi)\mathsf J\phi\rangle-(u_{\rm out},\phi)_{\mathcal H}$$
is verified. Finite $\theta$-nets of $D\psi$, available because $\overline{\operatorname{ran}D}=(\Pi L^2)^\perp$, have time-mean cost $C_\theta(d/|I|+d^2)$ via (14). Young's inequality gives $d^{5/3}\le\theta d+C_\theta d^2$. Coercivity of $\mathsf B$ on $X$ yields (18). For (19), compactness of $\Pi\mathsf J$ plus a net of even polynomials converts $\langle\bar q_I-\bar q_{I'},P_j\rangle$ into averaged $W_{P_j}$. The odd-degree statement holds because $\mathcal R$ is even. The duration claim follows from $|\mathcal N|\le Cd^2$. **Correct.**

### 4.8 Lemma 7: linear growth of the stellar flow derivative

**Reconstruction.**
- Equivariance gives $D\Phi^{jT}(z_0)=Q_0^jA_0^j$ with $A_0=Q_0^{-1}D\Phi^T(z_0)$ at fixed $T=T(z_0)$.
- Reflection in the orbital plane commutes with $A_0$ and splits it into a planar $4\times4$ block and a normal $2\times2$ block.
- *Planar block:* $A_0$ fixes $X_E$ and $X_{L_n}$ and preserves $dE$ and $dL_n$, which are independent off circular orbits. So $A_0=I+N$ with $N(V)\subset K$ and $N(K)=0$, hence $N^2=0$ and $A_0^j=I+jN$.
- *Normal block:* $d\mathsf L\circ A_0=Q_0^{-1}d\mathsf L$, so both eigenvalues are unimodular. Schur triangularization gives an off-diagonal growth of at most $|j|\lVert A_0\rVert$ without inverting $d\mathsf L$.
- Continuity at fixed $t$ extends the bound to radial and circular orbits.

**Numerics (s3, $k=1.1$, 150 periods).** Log–log slopes are 0.985 (near-radial, $J=0.075$), 1.000 (near-circular), 1.000 (surface-crossing) and 1.000 (near-Kepler collar). $\max\lVert D\Phi\rVert/(1+t/T)$ ranges from 68 to 287 across orbit types, a uniform constant. Energy drift is $\le7\times10^{-7}$. **Correct.**

### 4.9 Lemma 8 and the tag budget (23)–(24) (Attack 2, probes #2–#3)

**Fourier bound.** $a=h'_\eta(E)D\mathsf J\phi$ has $a_0=0$. Two integrations by parts on each torus use $\partial_\varphi$ (rotation about $n$) and $\partial_\theta=(TD-\Delta\partial_\varphi)/2\pi$. Neither derivative touches $h'_\eta$, so $|(\mathsf J\phi)_m|\lesssim\lVert\phi\rVert_{C^2}|m|^{-2}$ and $|a_m|\lesssim\lVert\phi\rVert_{C^2}/|m|$ **uniformly in $\eta$**. With (6), $\mu_a$ is uniformly $\alpha$-Hölder with $\alpha=1/N$; $\sum_{m\in\mathbb Z^2\setminus0}|m|^{-2-\alpha}<\infty$ needs exactly $\alpha>0$.

**Strichartz bound (22).** The cross measure is $b_0\,d\mu_a$ with $\lVert b_0\rVert_{L^2(\mu_a)}\le\lVert R_0\rVert$, and a Schur test with kernel $(1+L|\nu-\nu'|)^{-3}$ gives (22). The bound is **uniform over $R_0$** in the $L^2$ ball, which closes the "adversarially correlated tag" loophole. The integrand in (21) has the absolute value *inside* the time average, which closes the "resonant forcing" loophole: $|c_j(t)X_j(t)|\le|c_j||X_j|$ whatever the phase of $c_j(t)$. Resonant (Landau/trapping) exchange appears only through the comparison error, which is $O(d\eta^{-1}L^2)$ per block and re-anchored at each block start. A physical cross-check: quasilinear energy exchange of the tag is $O(\varepsilon d^2)$ per unit time and resonance trapping gives $O(\varepsilon d)$ in total, both far below $\varepsilon d^{1+\gamma}$.

**Comparison error.** $\lVert a_t\rVert_{H^1}\le C/\eta$ needs $\lVert u\rVert_{H^2(B)}\le Cd$ (interior elliptic estimate from $\lVert\rho_g\rVert_2\le Cd$). Lemma 7 gives $\lVert\nabla(a_t\circ\Phi^{t-s})\rVert\le C(1+L)/\eta$, and $\lVert b\rVert_{L^2(\text{box})}\le Cd$. Total $Cd\eta^{-1}L^2$, with no time derivative of $\phi_t$ needed. In s4, the *uniform-in-$R_0$* Strichartz exponents are 0.94 for a monotone twist (Hölder-1), 0.38 for a fold (Hölder-1/2) and $0.00$ for the isochronous NC.

**Exponents (s1, symbolic in $\alpha$).** With $\gamma=\alpha/20$, $\beta=\gamma/4$, $L=d^{-1/4}$, $\eta=d^{1/4}$, $M_1=2L^{\alpha/5}$:
- the bracket terms are $d^{\gamma}$, $d^{\gamma}$ and $d^{1/4}\le d^\gamma$;
- the tag terms are $\varepsilon(\eta+dL+td^{1+\gamma})$ with $d^{1/4},d^{3/4}\ge d^{3\beta}$ and $t\,d^{1+\gamma}=d^{\gamma-\beta}=d^{3\beta}$ at $t=d^{-1-\beta}$;
- $\varepsilon^{1+1/k}\le\varepsilon d^{3\beta}$ since $2/k>3\beta$;
- (13) then gives $\lVert g\rVert+\lVert u\rVert\le Cd^{1+3\beta/2}$.

The tag argument uses only the *basic* $Cd$ bound on the stopped interval, so the improvement is **not** circular. The endpoint smoothing $|h-h_\eta|\le\eta$ is paid only at the two global endpoints, and the final short block costs $\varepsilon CdL$. **Correct.**

### 4.10 Lemma 9 and the stopping argument (Attack 2, probe #3 and the drift probe)

**Reconstruction.**
- Near field ($<\lambda$): $C\lambda$, using bounded density in the confined box. Far field ($>1$): $C\lVert\rho_g\rVert_2$.
- Dyadic shells use $r^{-2}\mathbf1_{|x-X_0|\le r}$.
- The true force is log-Lipschitz with cut-off: $|F(x)-F(x')|\le C\Lambda(|x-x'|+r)$, since $s(1+|\log s|)$ is increasing on $(0,1)$.
- Linear-interpolant subtraction gives $\sup|Z|\le r+Cq^2\Lambda(\sup|Z|+r)$, so $\sup|Z|\le Cr$ and $|\dot Z|\le Cr/q$ for $q\le h_0=c\Lambda^{-1/2}$.
- The two-time volume is $\le Cr^3\min(1,(r/q)^3)$, giving (25).
- Cauchy–Schwarz over $\le C\Lambda^{1/2}$ pieces gives an $L^2_z$ norm $\le C\Lambda^{1/4}$.
- Duhamel along the **true** flow, $g(t,X)=g(s,z)+\int\text{source}$ with source $-b\cdot\nabla_vf_*$ of $L^2$ norm $\le CD_1$, plus volume preservation at each source time, gives $CD_1\Lambda^{1/4}$ per scale and hence $C[\lambda+D_1(1+|\log\lambda|)^{5/4}]$.
- No derivative of $g$ or of the flow is used.

**Numerics (s7, $k=1.1$ polytrope, $|J_0|=1$).**
- $\lVert K_r\rVert^2_{L^2}=79.7, 90.1, 80.8, 110.6$ for $r=0.4,0.2,0.1,0.05$: bounded uniformly in $r$, consistent with $\Lambda^{1/2}$ growth at most.
- The two-time fraction divided by $\min(1,(r/q)^3/V^3)$ ranges over 0.45–1.12.
- **NC (velocity-concentration burst):** a cold stream co-moving with $X_0$ gives $\int K\,d\mu=6.2, 24.8, 99.3, 395.6\approx|J_0|/r^2$. Lemma 9 excludes this only through the *phase-$L^2$* bound on $g$ (Liouville and transported height), which is exactly what it uses. A dense filament or velocity burst with bounded phase $L^2$ norm is covered. The author's impulse.log filament shows the same phenomenon from the other side.

**Summation.** On $|t|\le d^{-1-\beta}$ with $\lambda=d^2$ and $D_1\le Cd^{1+3\beta/2}$, the total impulse is $C(d^{1-\beta}+d^{\beta/2}(1+|\log d|)^{5/4})=o(1)$ (s1), *including the last partial interval*. Since $\dot E=v\cdot b$, $|\Delta E|\le V_{\max}\int|b(X(t))|dt=o(1)<\Delta_0$. Every estimate is applied on $[0,\min(T^*,d^{-1-\beta})]$, where confinement holds by definition of $T^*$, and the endpoint is included by continuity. **No circular bootstrap.**

**Drift probe.** In the fixed frame no centre is used at all. In the translated frame $|y|\le C\varepsilon d^{-1-\beta}=Cd^{1-\beta}=o(1)$; under confinement in fact $y\equiv0$ (§4.6).

**Verdict:** Theorem 2's hard confinement is **correct** (ineffective constants, ES-1).

### 4.11 Theorem 10: $\varepsilon^{11/18}$ (Attack 4)

**Product bound (26).**
- $\lVert\nabla\mathsf Kq\rVert_\infty\le C(d^{2/3}+d\cdot d^{-1/3})$, using a kernel split at $d^{2/3}$, a bounded density supremum, and $\lVert\rho\rVert_2=O(d)$.
- Pairing with $\lVert g\rVert_2\le Cd$ gives $d^{5/3}$.
- The omitted field is paired in $L^2_x$ with bounded $g$ on the velocity box, again $d^{5/3}$.
- In (L) this needs only the height bound, which holds for all time.

**Multipliers (28).**
- $(D+i\omega)R_1=1-P$ is exact.
- For degree-two $\phi$ the planar orders are $0,\pm2$, so the torus frequencies are $(2\pi m_\theta+m_\varphi\Delta)/T$ with $m_\varphi\in\{0,\pm2\}$. The small nonzero ones are $\pm(2\Delta-2\pi)/T\asymp J$, which is (5) with $\Delta-\pi\asymp J$, **and** $\pm(4\pi-2\Delta)/T$. The latter is excluded from $|\nu|\le3\mu$ only through the upper gap $\Delta\le2\pi-c$ of (5) and $\mu_0<c/(3T_{\max})$ (ES-7).
- On $\{J\le C\mu\}$ the velocity cap has volume $\le C\mu^2/|x|^2$, and Hardy's inequality gives $\lVert\mathbf1_{J\le C\mu}\mathsf J\phi\rVert\le C\mu\lVert\phi\rVert_{\mathcal H}$. Hence $\lVert DP\mathsf J\phi\rVert\le C\mu^2\lVert\phi\rVert$. ✓
- Kernels: $R_1=\mu^{-1}m(\nu/\mu)$ with $m=(1-p_0(\lambda))/(i(\lambda+\sigma))$. This is smooth because $|\lambda+\sigma|\ge1$ on $\operatorname{supp}(1-p_0)$, and it lies in $S^{-1}$. Its kernel has a jump at $0$ and decays rapidly, so it is $L^1$ with bounded first moment. With Lemma 7 this gives $O(\mu^{-1})$ into $L^2$ and $O(\mu^{-2})$ into $H^1$. ✓
- Coercivity of $B_{\mu,0}$: $P\ge\Pi$ (a positive contraction fixing invariants) gives $\int\mathfrak w|{\cdot}|^2(1-P)\le\int\mathfrak w|(1-\Pi)\cdot|^2$. Then (10) applies on degree two $\subset X$. ✓

**Duality bookkeeping.** $\lVert\phi(s)\rVert\le C\mu w_s$, $\lVert H\rVert_2\le Cw_s$, $\lVert H\rVert_{H^1}\le C\mu^{-1}w_s$ and $\lVert Z\rVert_2\le C\mu^2w_s$, with $\int w_s\,ds\asymp\mu^{-1}$. The costs are:
- endpoints $Cd\,w$;
- $Z$ term $Cd\mu^2\cdot\mu^{-1}=Cd\mu$;
- source $Cd^{5/3}\mu^{-1}\mu^{-1}=Cd^{5/3}\mu^{-2}$;
- $u_{\rm out}$ term $Cd^{5/3}$.

Balancing $d\mu=d^{5/3}\mu^{-2}$ gives $\mu=d^{2/9}=\varepsilon^{1/9}$ and the bound $d^{11/9}=\varepsilon^{11/18}$. At $\mu=\varepsilon^{1/18}=d^{1/9}$: $d\mu=d^{10/9}=\varepsilon^{5/9}$, and the source term $d^{13/9}$ is smaller. Both are verified symbolically in s1. **Correct.**

**ES-3 (half-line wording).** With $I=[0,\infty)$ the endpoint term $Cd\,w(\mu t)$ is $\le Cd^{11/9}$ only for $t\ge C\mu^{-1}d^{-1/9}=C\varepsilon^{-1/6}$. Near the launch time the bound is $Cd=C\varepsilon^{1/2}$, and it cannot be better because the filter is wider than $t$. "For the future half-line this holds for the late upper limit" (line 1021) should say: "on $[0,q_1]$ the same bound holds for $t$ at distance $\gtrsim\varepsilon^{-1/6}$ from $0$, uniformly in $q_1\le\infty$". STATUS item 5 repeats the ambiguous phrase.

### 4.12 Corollary 11 (Attack 4)

- **Phase-volume density in $s=e_0-E$** is bounded.
- **Hölder part:** $\varepsilon^{1+1/k}\cdot\varepsilon^{1/k}=\varepsilon^{1+2/k}$.
- **Taylor part:** $\varepsilon^2s^{1-k}$ because $Q''(f_*)=1/\mathfrak w\asymp s^{1-k}$. Integrating from $s_0=(2\varepsilon/c_*)^{1/k}$ gives $\varepsilon^2$ ($k<2$), $\varepsilon^2|\log\varepsilon|$ ($k=2$) or $\varepsilon^{2+(2-k)/k}=\varepsilon^{1+2/k}$ ($k>2$). So $B_0\le Ca_\varepsilon^2$ in all three regimes (s1). ✓
- **Coercivity:** (13) with $l=0$ gives $\lVert g\rVert+\lVert u\rVert\le Ca_\varepsilon$.
- **Confinement:** Lemma 9 with $\lambda=a_\varepsilon$ and $D_1=Ca_\varepsilon$ gives impulse $\le t\,Ca_\varepsilon(1+|\log a_\varepsilon|)^{5/4}$. The time bound is exactly as stated. ✓
- **Filter at the old bandwidth:** $d^{5/3}\mu^{-2}\le d\mu$ iff $d^{2/3}\le\mu^3$, i.e. $a_\varepsilon\le\varepsilon^{1/4}$, which is true. This gives $Ca_\varepsilon\varepsilon^{1/18}$. ✓
- **Zero trace:** $\lVert g_0\rVert=O(\varepsilon)=o(a_\varepsilon)$ iff $k\ge2$ (at $k=2$ through the $\sqrt{\log}$ factor). For $k<2$ the initial projection $\Pi g_0/a_\varepsilon$ need not vanish. The paper flags this honestly (ES-6). For $k<2$ Theorem 1 at scale $a_\varepsilon$ therefore still gives the slow equation, but **not** $A\equiv0$.

### 4.13 Section 9 obstructions and the false shortcut

- Both are correctly scoped as diagnostics. The false shortcut is Poisson-consistent with $\Pi h_0=0$ and has a nonzero torque pairing, so it fails the fast equation (s5; the author's example $-524288\pi/11043097065$ is a different instance of the same fact).
- The distant cloud: zero first moment, a field distance from the centred star that stays $O(1)$ as $\varepsilon\to0$, and $\int J^2f\sim\varepsilon^{-1}$. This shows that weighted mass, height and kinetic bounds alone do not give confinement or a bounded angular-momentum moment. It is static and proves nothing dynamical, as stated.

### 4.14 Issue register

| ID | Class | Location | Issue | Repair |
|---|---|---|---|---|
| **ES-1** | Exposition/Scope (quantitative) | Lem 3 (234–298), Thm 2 (146–165), $\beta=1/(80N)$ | $N,C$ (hence $\beta$, $\varepsilon_0$) come from compactness and are ineffective. Numerically the collar is $10^{-3}$–$10^{-8}$ from the Kepler degeneracy for $k\ge2$ (§5.2), so the asymptotic regime may need astronomically small $\varepsilon$ | State the dependence and degeneration ($e_b\uparrow e_0/2$, $k\uparrow7/2$) explicitly. Optional: an effective lower bound on $2\pi-\Delta$ from the Prüfer rate |
| **ES-2** | Exposition/Scope | (5), line 217 "Compactness gives the gap" | Upper apsidal gap $c$ is qualitative; its size is star- and collar-dependent | Note that $c\to0$ as $e_b\to e_0/2$ (s2 NC: exterior orbits have $\Delta=2\pi$) |
| **ES-3** | Exposition | Thm 10, lines 1020–1021; STATUS item 5 | "Late upper limit" on the half-line is ambiguous; uniform $\varepsilon^{11/18}$ holds only at distance $\gtrsim\varepsilon^{-1/6}$ from the lower endpoint | Reword as in §4.11 |
| **ES-4** | Scope | Thm 1 | Subsequential, no rate; for nonzero slow data no uniqueness (stated at 1201) | None needed; already stated |
| **ES-5** | Exposition | (10), lines 441–452 | The citation is correct, but the Gårding form (3.29) and the null-space transfer to $X$ are compressed into two sentences | Display (3.29) and the two-line null-space argument (§4.6). Also record that the published version should be matched |
| **ES-6** | Scope (author-flagged) | Cor 11, lines 1142–1143, 1165–1166 | Zero initial trace at scale $a_\varepsilon$ is unproven for $1<k<2$ | Open. Would need $\Pi g_0=o(\varepsilon)$ or a separate argument |
| **ES-7** | Exposition | Thm 10 proof, lines 1044–1047 | "Only possible small nonzero frequencies are $\pm(2\Delta-2\pi)/T$" omits $\pm(4\pi-2\Delta)/T$, which is excluded only via $\Delta\le2\pi-c$ and $\mu_0\lesssim c$. So $\mu_0$, and hence the $\varepsilon$-range of Thm 10, inherits the Kepler gap of ES-2 | One sentence |
| **LRG-1** | Locally Repairable Gap | Lem 3 proof (lines 240–298) | Continuity of $\partial_p^j$ of the fixed-split representation as $b_1$ crosses $R^2$ is sketched, not written | Write the divided-difference / square-root-change formula with explicit dependence on $b_1$. Numerically confirmed (s2: the jump decays linearly in $\delta$) |
| **LRG-2** | Locally Repairable Gap | Lem 8 (lines 797–873) | Testing the passive transport equation against an $H^1$ (not $C^1$) frozen test along $\Phi^{t-s}$ is used without comment | One line: density plus Lemma 7 |
| **LRG-3** | Locally Repairable Gap | zero trace (lines 705–758) | The regularity $\nabla_{S^2}Y\in L^2$ on a.e. sphere used for DiPerna–Lions is asserted tersely | Derive it from $V=\mathcal RA$ smooth in angle on degree-limited data, or by elliptic regularity of $\mathcal R$ |
| **LRG-4** | Locally Repairable Gap | centre gluing (lines 466–468) | "Local implicit solutions glue to a $C^1$ choice by time continuity" is compressed | Standard: uniqueness in a fixed ball plus continuity of $t\mapsto f(t)$ in weighted $L^1$ |

**No item is Fatal, a Substantial Gap, or a Formula/Sign Slip.** Every displayed exponent and sign I could re-derive was re-derived: (11), (12), (13), (15), (16), (21)–(26), the Thm 2 and Thm 10 chains and the Cor 11 cases (s1, 45/45 positive checks).

Prompt-side and STATUS-side mislabels:
- **P1:** "Proposition 6" = tails. This error is in the prompt and in STATUS item 4.
- **P2:** horizon $\varepsilon^{-1/2-\beta}$. This error is in the prompt only.

---

## 5. Numerical tests and negative controls

All scripts and logs are in `scratch/`. They are independent of `verify/*.py`, and all were written and run before those files were opened. Python 3 (`-I`), NumPy, SciPy, SymPy.

### 5.1 Script summary

| Script | Target | Result | Negative controls (all behaved as expected) |
|---|---|---|---|
| `s1_symbolic.py` | Every algebraic identity, Poisson bracket and exponent chain (Lem 3 turning-point identities, Prüfer rate, Casimir derivatives, $\{L_i,L_j\}$, $\{E,L_i\}$, $D\mathsf J\phi$, $\{L_i,H(L)\}$, $\{P,\mathsf J\phi\}$, divergence-free generators, (11), (16), Thm 2 chain, Lem 9 sums, Thm 10 optimum, Cor 11 $B_0$) | **45/45 PASS** | 2 expected FAILs: a wrong-sign Casimir leaves a linear term; $\{E,x_1\}\ne0$ |
| `s2_polytrope_orbits.py` | Lane–Emden $k=1.1,1.5,2,3$ (DOP853, rtol $10^{-13}$): $B''$ monotone; $E_c$; $T$ monotone in $a$ at fixed $b_1$ (incl. surface crossing); $\pi\le\Delta<2\pi$; $(\Delta-\pi)/J$ bounded; $p$-derivative continuity across $b_1=R^2$; finite-order nondegeneracy; sublevel slopes | **72/73 PASS** | Exterior orbit $\Delta=2\pi$ (so $e_b<e_0/2$ is sharp); $B^{(5)}$ blow-up at $R$ for $k=1.1$ (joint analyticity fails). The 1 FAIL is a moderate-$h$ sublevel slope at $k=3$ for $m=(1,-1)$ (0.07), pre-asymptotic, and becomes positive at small $h$ (s2b) |
| `s2b_kepler_degeneracy.py` | Size of the Kepler gap over $k\in\{1.1,2,3,3.4\}$, $e_b\in\{0.55,0.51\}e_0$ | Diagnostic | See §5.2 |
| `s2c_delta_precision.py` | Max-$\Delta$ collar orbit: quadrature (96, 600 nodes) vs direct ODE | Gap positive in all methods | — |
| `s3_flow_derivative.py` | Lemma 7 on 4 orbit families at $k=1.1$ | **5/5 PASS** (slopes 0.985–1.000, uniform constant) | — |
| `s4_operator_toy.py` | Lem 4 / Prop 5 / Lem 8 mechanisms in an action–angle toy with a vacuum band | **13/13 PASS** (Lem 4 to $4\times10^{-32}$) | Complex Landau multiplier; non-commuting $X$; flat vacuum frequency; isochronous vacuum band; isochronous Strichartz exponent 0 |
| `s5_false_shortcut_and_cloud.py` | §3 false shortcut; §9 distant cloud | **7/7 PASS** | The shortcut itself is the NC (pairing $\ne0$) |
| `s7_two_time_volume.py` | Lemma 9 / (25) with true RK4 flow in the $k=1.1$ star, $6\times10^5$ labels | **3/3 PASS** | Cold co-moving stream: kernel average $\approx|J_0|/r^2$ |

### 5.2 Quantitative effectivity of Lemma 3 (the main quantitative finding)

| $k$ | $e_b/e_0$ | $2\pi-\max\Delta$ | rel. $\min_{\ell}\max_{j\le3}|\partial_p^j\ell\cdot\Omega|$ | phase fraction with $|\ell\cdot\Omega|<10^{-3}$ range | sublevel slope (small $h$ / moderate $h$) |
|---|---|---|---|---|---|
| 1.1 | 0.55 | $4.1$–$4.5\times10^{-2}$ | $4\times10^{-2}$ | 0.000 | 0.95 / 0.86 |
| 1.1 | 0.51 | $1.1\times10^{-3}$ | — | 0.008 | 0.80 / 0.72 |
| 1.5 | 0.55 | $1.1\times10^{-2}$ | $2\times10^{-2}$ | — | — |
| 2.0 | 0.55 | $1.2$–$1.5\times10^{-3}$ | $2.8\times10^{-3}$ | 0.037 | 0.89 / 0.41 |
| 2.0 | 0.51 | $9.0\times10^{-6}$ (quadrature = ODE) | — | 0.10 | 0.75 / 0.39 |
| 3.0 | 0.55 | $3.1$–$4.3\times10^{-6}$ | $1.1\times10^{-4}$ | 0.46 | 0.76 / 0.14 |
| 3.0 | 0.51 | $3$–$5\times10^{-9}$ (s2c) | — | 0.53 | 0.30 / 0.21 |
| 3.4 | 0.55 | $1.6$–$2.2\times10^{-8}$ (s2c) | — | 0.88 | 0.55 / 0.07 |

**Reading.**
- The paper's qualitative statements all hold numerically: positive gap, finite order, positive sublevel exponent.
- The constants degrade by many orders of magnitude for concentrated stars. A star with $k\ge3$ behaves like a point mass for most orbits in the collar.
- This is an *effectivity* issue, not a correctness issue: $\beta=1/(80N)$, $C$ in (6), $\varepsilon_0$ in Thm 2, and $\mu_0$ in Thm 10 (ES-7) are all uncontrolled and can be extremely small.
- The author orbit diagnostics (`orbits.log`, "min centered singular ratio" 0.16–0.28) do not report this gap. It is new information from this audit.

### 5.3 Replay (`sh verify/reproduce.sh` in `scratch/snapshot/`)

```
PASS manifest and local receipt
PASS byte-exact identities with negative controls
PASS byte-exact orbits with negative controls
PASS byte-exact impulse with negative controls
PASS clean final TeX pass, 15 pages, identical PDF text and page renders
PASS manifest and local receipt
PASS Track B Positive local replay
exit=0   (17.5 s wall)
```

**No discrepancies.** I read the script before running it. It reads only package files, writes only to a `TemporaryDirectory` inside the snapshot, uses `pdflatex -no-shell-escape`, and makes no network calls. The temporary directory was removed and the snapshot tree was left unchanged. Log: `scratch/logs/replay_reproduce.log`. The replay certifies mechanical integrity only: hashes, byte-exact diagnostics and the TeX build. As the author AUDIT itself says, it verifies no continuum theorem.

---

## 6. Comparison with author materials (read only after §§4–5)

**Agreements, independently reached:**
- The ordered cross terms need not vanish individually; only the real total at one frequency does (AUDIT §1 and my §4.3).
- The finite family is fixed before Plancherel (AUDIT §2 and my §4.4).
- $N\ge2$ can be needed (AUDIT §3 and my s2: $\partial_p(2\pi/T)=0$ at $p=0$).
- Analyticity through the surface would be wrong; the fixed-$b_1$ route is needed (AUDIT §3 and my s2 NC).
- The free two-time kernel is bounded, while frozen positions give $r^{-2}$ growth (`impulse.log` 34→39 vs ×4 per halving, and my s7 in the actual star with the true flow: 80–111 vs $|J_0|/r^2$).
- The false shortcut and distant cloud are diagnostics only.
- The interpolation exponents $7/12,1/4$ match.
- The $\varepsilon^{5/9}$ at old bandwidth matches.

**Items this audit adds or sharpens:**
1. The quantitative Kepler proximity of the collar (§5.2). STATUS says only "No numerical value of $N$ is certified".
2. ES-7: $\mu_0$ in Thm 10 depends on the upper apsidal gap through the omitted $(4\pi-2\Delta)/T$ frequency.
3. ES-3: the half-line wording, quantified ($t\gtrsim\varepsilon^{-1/6}$).
4. P1: STATUS item 4 attaches the all-time tails to "Proposition 6"; in the paper, Prop 6 is finite signed observables. The tails are Thm 2 eq. (3) with the §4 proof.
5. The explicit null-space verification for the transfer of LMR (3.29) to $X$ (§4.6).
6. The sharpness of $e_b<e_0/2$ for Lemma 4 through Lemma 3, shown by s4 NCs (c) and (d).

**No disagreement** with any author claim on correctness. The author's self-identified open items (all-time restart, selection, realizability, $k<2$ trace, existence of fast power, uniqueness for nonzero slow data) are accurate and complete as far as I can tell.

---

## 7. Bottom line

**Did I break Theorem 1?** **No.** The cancellation in Lemma 4 is exact. It rests on reality of the multiplier $T_j$, commutation of $\mathfrak w$ with the stellar group, divergence-free commuting generators, and absence of atoms of $L$ on all of $\mathcal D$, including the vacuum collar. Proposition 5's compactification fixes the finite family uniformly in $(\omega,n)$ before Plancherel. Frequency-zero concentration is weakly null, so it is harmless. The translated frame has no hidden inertial term. The zero-trace argument is correct. The hypothesis $e_b<e_0/2$ is genuinely load-bearing, and my negative controls show Lemma 4 fails without it.

**Did I break Theorem 2?** **No.** Across the surface at $k=1.1$, uniform $N$ holds because only the pericentre node varies and it stays strictly inside the star. Coercivity (13), with and without the tag, is correct. The moving-endpoint estimate (21) is uniform in $R_0$, with the absolute value inside the average. The two-time volume (25) is confirmed with the true flow. The last partial interval is covered, the stopping argument is non-circular, and drift is irrelevant in the fixed frame. The theorem is **true but ineffective**: $\beta$ and $\varepsilon_0$ depend on a compactness constant $N$ that is numerically near-degenerate for concentrated polytropes.

**Do the all-time tails / eq. (16), Proposition 6, Theorem 10 and Corollary 11 survive?** **Yes, all four**, with these qualifications:
- the half-line wording in Thm 10 (ES-3);
- the hidden dependence of Thm 10's $\mu_0$ on the Kepler gap (ES-7);
- for Cor 11, the author-flagged unproven zero trace at scale $a_\varepsilon$ when $1<k<2$ (ES-6). The other conclusions of Cor 11 hold for all $1<k<7/2$.

**Strongest defensible theorem set (as written, after the 4 LRG write-ups and the ES rewordings):**
1. **Theorem 1** in both settings at any origin: no fast polynomial defect, a closed even slow equation, and $A=V=0$ under zero initial projection. Subsequential, no rate.
2. **Theorem 2** in full. All-time translated bounds: $O(\sqrt\varepsilon)$ phase/field, $O_e(\varepsilon)$ weighted tail, $O_e(\varepsilon^{5/6})$ tail field, $|y'|=O(\varepsilon)$. Fixed-frame hard confinement for $|t|\le\varepsilon^{-1/2-\beta/2}$, $\beta=1/(80N)$, with $O(d^{1+3\beta/2})$ errors. **Constants ineffective.**
3. **Proposition 6** (finite signed observables, (18)–(19)).
4. **Theorem 10**: whole-line $C\varepsilon^{11/18}$ at $\mu=\varepsilon^{1/9}$; on the half-line for $t\gtrsim\varepsilon^{-1/6}$; $\varepsilon^{5/9}$ at the old width.
5. **Corollary 11** with $a_\varepsilon$ in all three regimes, and the zero-trace clause restricted to $k\ge2$.

**Sharpest remaining gap.**
- *Inside the paper*, the weakest link is effectivity: Lemma 3's order $N$ and upper apsidal gap $c$ are compactness constants. They control $\beta$, $\varepsilon_0$ and $\mu_0$, and numerically they are near-degenerate ($2\pi-\max\Delta$ down to $\sim10^{-8}$–$10^{-9}$) for $k\gtrsim3$ or $e_b\to e_0/2$. An effective lower bound on $2\pi-\Delta$ from the Prüfer rate, together with a quantitative transversality order, would make Theorem 2 quantitative.
- *Mathematically*, the frontier is the one the authors name: restarting the tag and impulse budgets beyond $d^{-1-\beta}$ to obtain all-time fixed-frame confinement for an open 3D class. The first-exit argument has a finite time budget, and nothing in the paper makes the repeated excursion cost summable.
- A secondary open item is the $k<2$ zero trace in Corollary 11.

---

*Workspace contents: `REVIEW.md` (this file); `scratch/BLIND_NOTES.md`; `scratch/s1…s7*.py`; `scratch/logs/*.log` (8 audit logs + replay log); `scratch/snapshot/` (disposable copy; replay run there). No file outside `independent_audit_track_b_positive_20261217/` was created or modified. Git and registries were not touched. The research-handoff registry was intentionally not updated, because the audit prompt forbids touching registries.*
