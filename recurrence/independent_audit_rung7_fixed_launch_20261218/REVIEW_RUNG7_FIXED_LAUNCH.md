# Independent review: Rung 7 fixed-launch decision

**Audited package**: `recurrence/rung7_fixed_launch_decision/`, written by GPT-6.3-Astra max. The paper is *"Fixed launch and temporal filters"*, `paper/main.tex`, 1434 lines, 19 pages.
**Reviewer**: Claude Opus 5.5 (cross-model). This was a strict, blind, hostile two-phase audit run on 18 Dec 2026.
**Isolation**: every output is in `recurrence/independent_audit_rung7_fixed_launch_20261218/`. I ran no git commands and made no registry updates. All scripts ran single-threaded under `nice -n 19`.

---

## 0. Verdict

# **PASS**

There are no Fatal (F), Substantial Gap (SG), Local/Repairable Gap (LRG) or Formula Slip (FS) findings left after Phase B. Eight Editorial/Scope Slips (ES) remain. None of them blocks a result.

- **The 13 numbered results hold as stated.** Theorems 1–3, Lemmas 4–9, Propositions 10–12 and Corollary 13 hold with the quantifiers and hypotheses written in `main.tex`. Sections 7–8 rely on cited analytic inputs, and I checked those against the pinned sibling sources.
- **The paper does not overclaim.** It does **not** decide the common-box fixed-launch problem and says so explicitly: §1 l.104–119, §10, and STATUS "remains open".
- **The positive results are conditional.** They are single-trajectory relaxation criteria (Theorem 1, Corollary 13) and confinement criteria (Theorem 2). Their hypotheses are measured along the solution and are not derived from launch data. The paper, STATUS, HANDOFF, AUDIT and milestone.json all say this consistently.
- **The replay is clean.** PACKAGE.sha256 checks 14/14, the INPUTS pins 9/9, and the falsify/identities logs match byte for byte. The 3-pass PDF rebuild has 0 final-pass warnings and is **byte-identical** (`ab5d5b02…9837790`). I obtained it twice: through the author's replay run in a copy, and through my own build outside the author's scripts.
- **Zero mutation.** All 15 package files are byte-identical at end, with sizes and mtimes unchanged (§8).

What this PASS does **not** certify:
- the internal correctness of the cited drafts [outer] (`periodic_revision`), [drift]/[train] (Track B) and [unstable] (Paper 3). I checked only that the statements imported from them exist in the pinned sources and are transcribed correctly;
- anything about the open common-box problem itself.

---

## 1. Rubric and protocol

| Code | Meaning |
|---|---|
| **F** | Fatal: a numbered result is false, or its proof cannot be repaired within the paper's framework |
| **SG** | Substantial Gap: an essential step is missing or needs a new idea or argument |
| **LRG** | Local/Repairable Gap: a step is missing or unjustified but can be repaired locally with standard tools |
| **FS** | Formula Slip: a wrong constant, sign, exponent or formula that does not affect the conclusions |
| **ES** | Editorial/Scope Slip: wording, cross-references, implicit hypotheses or scope phrasing |

| Phase | UTC | Evidence |
|---|---|---|
| Start-hash pinning (15 files on disk; 14 in the manifest plus PACKAGE.sha256) | 2026-12-18T18:59:38Z | `hashes/START.sha256`, `hashes/START.stat`, `hashes/START_TIME.txt` |
| **Phase A (blind)**: only `paper/main.tex` read, lines 1→1434 | 18:59–19:28 | `PHASE_A_BLIND_NOTES.md`, `checks/c00–c09`, `logs/c00–c09.log` |
| Phase A seal, before opening any other package file | 2026-12-18T19:28:46Z | `hashes/PHASE_A_SEAL.sha256` (notes, 10 scripts, runner) |
| **Phase B (unblind and replay)** | 19:29–19:40 | `replay/`, `build_independent/`, `logs/replay_reproduce.log`, `checks/c10`, `hashes/PHASE_B_RUNNER_DELTA.txt` |
| End-hash verification | 2026-12-18T19:38:17Z, repeated at finish (§8) | `hashes/END.sha256`, `hashes/END.stat`, `verify_zero_mutation.sh` |

The Phase A seal still verifies for the notes and all ten Phase A scripts. The runner `run_all_checks.sh` was edited in Phase B for one reason only: to add C10. I reverse-applied that edit and the result reproduces the sealed hash `09e256e7…` exactly; see `hashes/PHASE_B_RUNNER_DELTA.txt` and `hashes/run_all_checks.phaseA_reconstructed.sh`.

---

## 2. Findings, final after Phase B

### 2.1 Phase A findings and how Phase B resolved them

| Phase A code | Phase B disposition | Reason |
|---|---|---|
| **LRG-1** (Prop. 12 proof, l.1272–1313) | **Downgraded → ES-5** | The statement (l.1263–1264) does cite *[unstable, Theorems 3(a) and 5]*. The pinned Paper 3 (`fable_existence/paper/main.tex`) supplies exactly what the proof uses. Thm 3(a) (l.97–103) gives `f_ε ∈ E_R ∩ C_c^∞`, ‖f_ε−f₀‖_{C¹}≤ε, supp ⊂{\|v\|≤C} with C independent of ε, connected positivity and a growing radial mode. Thm 5 (l.127–136) gives a spherical ancient h(t) with ‖h(t)−f‖_{C¹}≤δ, support in the δ-neighbourhood for t≤0, ‖F_h−F_f‖_{L²}≤Ce^{γt}, and d(F_h(0),F_f)≥c. The margin then follows from the paper's own §2.1 forward virial argument (l.430–439) applied with uniform field closeness. Nothing is missing mathematically. Only the proof text is imprecise: it writes "take the radial unstable equilibrium f_e" without restating these properties. |
| **FS-1** (§1 l.125, ρ(0,r)=3m(0,r)/(4πr³)) | **Withdrawn (false positive)** | "Exact harmonic annulus" is a term from [outer] (`periodic_revision` §2, l.288–303): the relative potential is exactly r²/2 (s/2) on the annulus. Gauss's law then gives m(r)=ω²r³ there, so the pointwise density is exactly 3m/(4πr³). The equality is correct. My blind reading did not have the definition. A definitional clause would help (folded into ES-4). |
| **FS-2** (§6 l.912, "For q₀≤1 …") | **Downgraded → ES-6** | Section 6 works "under (3.1)" (l.906), and (3.1) explicitly imports "small d₀ from Lemma 5" (l.497). The §4.3 absorption threshold for d₀ is also in force wherever (4.8) is used. Since d₀≤q₀², the theorem-level hypothesis q₀≤c covers every threshold. This is only bookkeeping. |
| ES-1 … ES-4 | Kept; ES-4 partly resolved | See below. |

### 2.2 Final findings table

| Code | Location | Finding | Recommended repair |
|---|---|---|---|
| **F** | — | none | — |
| **SG** | — | none | — |
| **LRG** | — | none (LRG-1 downgraded) | — |
| **FS** | — | none (FS-1 withdrawn, FS-2 downgraded) | — |
| **ES-1** | main.tex l.235–236; echoed in STATUS ("Spherical force eliminates the nonspherical term. In that case the result is linear …") | "For a spherical force this gives the **sharper** right side C(√d_in+M_n(T))." With N≡0, d₀=d_in and q₀=√d_in+M_n(T), so this *is* Cq₀ from (1.6). "Sharper" is vacuous. The bound is linear in the time-difference part M_n in **both** cases; only the nonspherical term enters through √(∫‖N‖_H). | Write "specialises to", or point out that only the √(∫‖N‖_H) term disappears. |
| **ES-2** | §2.1 l.438 | "Take e_c<−4κ": e_c is fixed by f*. The intended constraint is on κ: 0<4κ<−e_c, matching "0<4b<−e_c" at l.197. | Rephrase. |
| **ES-3** | Lemma 4, uniform clause (l.307–311) | The hypotheses of the uniform 7/8 clause (single centrifugal well, two-sided period bounds) are used only implicitly. They are what make Π_P the L²(p_P)-orthogonal projection onto functions of (E_P,j), i.e. a conditional expectation, which the compactness argument needs. | Add one sentence. |
| **ES-4** | §1 l.111–119 | The constants of [outer] are imported. **Phase B**: I checked the transcription against pinned `periodic_revision/paper/main.tex` Thm 1 (l.103–141) and Cor. (l.143–173), and it is correct: ν=min(1,k−1), D=δ^{−6−4ν}, η=δ/D (needed for uniform-in-time proximity in the *original* frame, l.129–130), proximity C*δ^ν in 𝒩=C¹_b+H¹ phase norm, ball radius D(1+O(δ)) fixed in time, gap (2√π+o(1))D^{−1/2}η·\|\|sin φ(t)\|−\|sin φ(t′)\|\| → (2√π+o(1))δD^{−3/2} between iT and (i+1/4)T. The correctness of [outer] itself is outside this audit. "Exact harmonic annulus" (l.122) is defined only in [outer]. | Add a one-clause definition (force exactly ∝ r on the annulus). |
| **ES-5** (ex-LRG-1) | Prop. 12 proof l.1273–1276 | The proof uses "f_e" from the cited results without restating the properties it relies on: C¹-closeness to f*, a common box from E_R and \|v\|≤C, connected positivity, and the spherical ancient solution with C¹ and support control. These matter because f* itself is Antonov-stable. | Name the family f_ε of [unstable, Thm 3(a)] and its box explicitly. |
| **ES-6** (ex-FS-2) | §6 l.912 | "For q₀≤1" reads as the only smallness condition behind (6.1). The d₀-thresholds of Lemma 5 and §4.3 are also used. They are imported by (3.1) and implied by q₀≤c, but the sentence does not say so. | "For q₀≤1 under (3.1) (so d₀ below the thresholds of Lemma 5 and §4.3) …". |
| **ES-7** (Phase B, STATUS only) | STATUS "Three routes", Route I | "Absolute gap within one beat period whenever the second amplitude is sufficiently large." Prop. 10 (l.1124–1126) gives a distance ≥cηa₂ when \|z₂\|=a₂≥C₀η. That is a gap of order ≥cC₀η² at threshold, uniform in slow time for one slow solution, but neither η-independent nor in physical time. The "Remaining issue" column partly covers this (lifting, confinement). | Write "a gap ≥cηa₂ for the slow equation". |
| **ES-8** (Phase B, replay hygiene) | `verify/reproduce.sh`, `verify/guard.py` | The in-place replay creates `.replay.XXXXXXXX` in the **package root** and points TMPDIR/HOME at it, so running it transiently mutates the audited folder. `guard.py package` inventories only `paper/` and `verify/`, so a leftover `.replay.*` from a killed run (SIGKILL bypasses the trap) would go unnoticed. Separately, most `falsify.py` controls are arithmetic tautologies (e.g. `n**5 > n**4`, `2**2-2*1/2>0`) with negligible evidential weight. The author disclaims this accurately ("No diagnostic certifies a theorem"). | Use out-of-tree scratch and add a root-level inventory check to `guard.py`. |

---

## 3. Result-by-result verdicts (13/13)

| # | Result (label, line) | Content | Verdict | Decisive verification | Findings |
|---|---|---|---|---|---|
| 1 | **Theorem 1** Summable time differences (`main`, l.143) | Fixed box, spherical force, ε≤ε₀(K). If ∫_n^∞‖L_nF‖dt<∞ for some n, then F converges in L²_x and uniformly; (i) a.e. energy limits; (ii) unique stationary law (5.5) and uniform-in-start time averages; (iii) equivalence of all orders | **Verified** | ε₀ does not depend on n (n enters only the constant of (5.2)). Chain: (5.1)–(5.2) ⇒ h∈L¹ ⇒ Thm 3 ⇒ y∈L¹ ⇒ h Lipschitz and integrable ⇒ convergence. Ė_B=Y−v·∇(H+N) ⇒ L¹(f(0)) energy convergence. Pushforward via dz=8π²jT dj dE dθ/2π. C01, C09 | ES-3 (via Lemma 4) |
| 2 | **Theorem 2** Confinement through a measured interval (`three`, l.219) | ∀b,n ∃c: q₀≤c ⇒ E*≤−3b and (1.6) on [0,T]; all-T version ⇒ fixed box forever, convergence, angular momentum convergence | **Verified** | No prior future box. Bootstrap on prefixes, each with its own extension. Radial mass test Z_r=r^{−2}1_{\|x\|≤r} (Gauss). Main source ≤δ‖∇D‖∞+δ^{−1/2}‖D‖_H. Young CA^{1/3}q^{2/3}≤A/2+C′q with C′=2√6C^{3/2}/9. Backward hole control at reference-occupied points. C03 | ES-1, ES-2, ES-6 |
| 3 | **Theorem 3** Local cost (`local`, l.253; (1.8)) | ‖Y(t)‖≤Cε^{1/14}w₄∗h+C√ε w₄; whole-line version; plateau-spectrum forces are static | **Verified** | No circularity: λ, Lemmas 4–8 and the 7/8 constant are independent of Thm 3. No future borrowing in the finite 3D case: P_t=A(t), M_n uses [n,T−n] only, and each prefix gets a new extension. The two-sided window in the spherical case is legitimate under the all-future box hypothesis. Boundary tails decay super-polynomially (C10). k^{∗l}≤Cl⁹2^{1−l}w₈ and w₈∗w₈≤Cw₈. C03, C10 | — |
| 4 | **Lemma 4** Radial coercivity (`gap`, l.302) | ∫p*\|D−Π*D\|²≤(3/4)‖D‖²_H; uniform 7/8 for nearby P | **Verified** | 2B″=4πρ+m/r³≥(4/3)4πρ for decreasing ρ; the half-period primitive vanishes at the turns; Picone; ∫p*v_r²dv=ρ. **Measured sup ratio on actual polytropes: 0.598 (k=1.25), 0.588 (k=2), 0.550 (k=3) < 0.75**, with two independent bases. The Picone form is ≥0, and the negative controls fail as they should. C02 | ES-3 |
| 5 | **Lemma 5** Control independent of length (`stable`, l.352) | sup(‖f−f*‖_{L²}+‖U−U*‖_H+‖U−U*‖∞)≤C√d₀; ‖∇(U−U*)‖∞≤CA_T^{1/3}d₀^{1/3} | **Verified** | Relative energy–Casimir identity. C₀′(f*)=(e_c−E*)₊ and C₀″(f*)=1/p*. In the contradiction argument, ε²∈d_in gives ε/a→0, and sup‖N‖²≤Cd₀ kills the **translation zero modes**, so the limit D is radial. Orthogonality comes from the torque −x×∇N. Weak convergence only, with no late derivative compactness. Force interpolation constant 3·2^{1/3}/2. C03 | — |
| 6 | **Lemma 6** Central mass on a time window (`center`, l.440) | (1/L)∫₀^L m(t+u,r)du≥cr³ | **Verified** | Small-j supply with energy surplus, pericentre ≤j/v_low, residence ≥r/V, ∫₀^{c₂r}8π²j dj ~ r². **No instantaneous central density lower bound is used.** Window-mass slope 3.002 with launch density vanishing at the centre; exactly 0 when the small-j supply is removed (negative control). C05 | — |
| 7 | **Lemma 7** Period and polynomial flow bounds (`poly`, l.515) | Two-sided T_r bounds; ‖DΦ_t‖≤C(1+\|t\|)⁵ | **Verified** | The period bound uses 2B_P″∈[λ,Λ] in s=r²; **T_E≠0 is not needed**. DΦ_{nT_r}=RⁿMⁿ with M acting on the 2-dimensional kernel and the 4-dimensional quotient. Spectrum on the unit circle plus Schur/unitary-triangular counting gives (1+n)⁵ **without inverting an orbit basis**. Measured: \|λ\|=1 to 6e-6, growth exponent 1.000, Jordan negative control 5.08. C04 | — |
| 8 | **Lemma 8** Averaged error (`err`, l.568) | Flight-time average ≤Cd₀^{1/14} | **Verified** | Bad radii \|E\|≤C(d₀/η²)^{1/3}, thin radial-velocity strip, fast crossings (\|E\|/γ)^{1/2}; η=d₀^{1/14}, γ=d₀^{1/7}, \|E\|=d₀^{2/7}. **1/14 is the exact LP max–min optimum** of this three-way split. The orientation average precedes the radial bound. C03 | — |
| 9 | **Lemma 9** Uniform radial observation (`sup`, l.923) | Uniform bound on Y via the radial mass test | **Verified** | TV(Z_r)=4π; the actual phase height A_T is kept in the endpoint errors and absorbed by Young. C03 | — |
| 10 | **Proposition 10** Loss required for a limiting shape (`transfer`, l.1117) | \|z₁\|≥c; convergence ⇒ limsup‖B₂‖≤Cη; gap ≥cηa₂ within π/(λ₁−λ₂); (7.7) leak | **Verified** (given [drift], [train]) | ‖b‖²=1+γ², W(b)=W₀, zonal control, half-beat sweep. Lane–Emden multiplier ≤6p/(p−1)≤10 ⟺ k≥1 (measured max 3.8–4.3). (p_l/p₂)²≤9/16. J[Q,X]=4n₃(1−n₃²). Stabiliser dimension 0 (sectoral) / 1 (zonal). The paper states explicitly that it makes **no claim that the transfer occurs**. C07 | ES-7 (STATUS wording) |
| 11 | **Proposition 11** Escaping control (`escape`, l.1223) | Connected, mass-matched, centered spherical C¹-converging launches with no all-time box; energy can be matched exactly | **Verified** | d/dt(ṙ²/2−M*/r)=ṙ(M*−m)/r²≥0. Scaling: mass ×1/(cd²), energy ×1/(cd⁴). Virial 2K+W=0. The honest caveat "initially unbound particles" appears in both the paper and STATUS. C08 | — |
| 12 | **Proposition 12** Confined solutions approaching unstable stars (`reverse`, l.1262) | C¹-small, common-box spherical launches, nonconstant force on every tail, converging to smooth unstable equilibria; Thm 2 cost arbitrarily small | **Verified** (given [unstable] Thms 3(a), 5, checked in the pinned source) | Time and velocity reversal of the ancient solution. Tail constancy ⇒ static transport ⇒ f≡f_e by backward uniqueness, contradicting d(F_h(0),F_f)≥c. Exponential L² decay ⇒ uniform decay via Lipschitz ⇒ M_n→0 as L→∞. Mass fixed by scaling with c=M_e/M*→1. The outgoing branch is explicitly left undetermined. sech check. C08 | ES-5 |
| 13 | **Corollary 13** Smooth ramps (`ramps`, l.1341) | Gevrey s>1 ramps with T_i/(log(2+i))^s→∞, arbitrary waiting times, L¹_tH error ⇒ the conclusions of Thm 1 | **Verified** | ‖(1−χ̂)/(iω)^m‖ in L¹ ≤ C₁C₂^m via the H¹ frequency bound and Cauchy–Schwarz. Ramp cost ≤C′T(C₂R/T)^m(m!)^s with optimal m=⌊(T/2C₂R)^{1/s}⌋ ⇒ C′Te^{−cT^{1/s}}, which is summable. "→∞" is genuinely needed: the negative control with K_i bounded and cK^{1/s}<1 diverges. Fatou for infinite concatenations. Measured Gevrey-2 cost ∝exp(−1.151√T). C09 | — |

---

## 4. Answers to the audit brief, items (a)–(h)

**(a) Quantifiers.**
- **Theorem 1**: ∀K ∃ε₀(K) ∀ classical f [f(t)∈K ∀t≥0, F spherical, ε≤ε₀]: (∃n: (1.3)) ⇒ conclusions. There is no smallness on the integral (l.169).
- **Theorem 2**: ∀b,n ∃c ∀ f(0) with supp⊂{E*≤−4b} ∀T: q₀(T)≤c ⇒ (1.6). The box is *produced* by the theorem, not assumed.
- **Theorem 3**: λ(star,K) is fixed first, then ε₀(λ).
- **Corollary 13** inherits the quantifiers of Theorem 1, ∀s>1.
- The common-box order is K → tolerance → one launch, with c depending on the launch (l.104–110). It matches `angle_time/notes/CONTRACT.md` and is never claimed to be decided. The tolerance-first "Yes" is attributed to [outer], and the transcription is verified (ES-4).

**(b) Lemmas 4–5.**
- 3/4 constant: verified analytically and numerically (§3 rows 4–5).
- Stability by contradiction: verified.
- Weak convergence only, with no late compactness of phase derivatives: verified. The exterior part is removed by the convex remainder (∫f^{1+1/k}=O(a²), k>1).
- 3D translation zero modes: handled through the time-integrated nonspherical force, since sup‖N‖²≤Cd₀ and N/a→0 in the contradiction sequence. This is exactly why ε² sits inside d_in.

**(c) Lemma 6 and the period bound.**
- Order r³ for the *time-averaged* enclosed mass: obtained without an instantaneous central density lower bound, by small-j supply × residence ≥r/V × ∫j dj ~ r².
- Period bound: concave comparison of g(y)=2Ey−B_P(y)−j² in y=r², using only 2B_P″∈[λ,Λ]. The lower curvature bound comes from m_P/r³≥c₁. **T_E≠0 is not used.**

**(d) Lemmas 7–8.**
- One-period return up to rotation: R⁻¹Φ_{T_r} fixes z (numerical error ~1e-13).
- Unitary triangular bound: words with ≥6 nilpotent factors vanish, so ‖Mⁿ‖≤Σ_{k≤5}C(n,k)(‖M‖+1)^k, which depends only on ‖M‖. There is **no inverse of an orbit basis**.
- Bad radii, thin strip, fast crossing: correct.
- The orientation average (Cauchy–Schwarz at fixed (r,v_r,\|v_⊥\|)) precedes the radial bound.
- Exponent 1/14 is optimal for the scheme.

**(e) Section 4.**
- Two-sided K₀ filter: L_n kills t^d for d<2n and not t^{2n} (C01).
- The comparison potential is frozen per output time.
- Duhamel sign verified, and the residual is integrated by parts in v.
- Free term: it vanishes because Z(X_s) is T_r-periodic with frequencies \|mΩ\|≥Ω₀>2λ while χ̂′ is supported in \|ω\|≤λ and vanishes at 0. The pairing is nonzero when Ω<λ/2 (C06 necessity control).
- Poisson sign flip: Y=−∫χ′(s)U(t+s)ds.
- ±m pairing: 2m²Ω²/(m²Ω²−ω²), S(ω)−S(0)=2ω²/(m²Ω²−ω²) (SymPy, C03).
- Multiplier kernel ‖K_P‖_{L¹}∝λ^{2.01}; dropping the ω² factor gives slope 0.008 (negative control).
- Absorption: kernel mass Cλ²+C_λd₀^{1/14}‖w₈‖₁≤1/2, with λ fixed first, then d₀. The constant does not depend on P.
- **Boundary tails** (Phase B check C10): for a C^∞ cutoff χ̂, the endpoint weight ∫_{\|s\|≥δ}\|χ′\|(1+\|s\|) decays super-polynomially. The local log-slope steepens from −0.4 to −13.0, so it is ≤C₈(1+δ)^{−8}. The out-of-interval Y contribution after the kernel is O(b_I(t)). Negative control: a Lipschitz-only χ̂ gives only a polynomial tail (slope −1.2), so the smooth cutoff is genuinely used.
- **No hidden future borrowing** in the 3D first-exit argument (prefix extensions; M_n uses only [n,T−n]).
- **No circularity in (1.8).**

**(f) Sections 5–6.**
- Section 5: finite filtered L¹ cost → (5.1) m_n=(1−χ̂)/(1−K̂₀)ⁿ=1+Schwartz, with factorisation error 3e-15 (C09) → h∈L¹ → y∈L¹ → uniform and L²_x convergence of F → a.e. and L¹(f(0)) energy convergence → stationary pushforward (5.5), unique by single-well monotonicity → time averages of the rotation-averaged phase, uniform in the start time by subsequence uniqueness. Verified.
- Theorem 2 has no prior future box. It uses the radial mass test, keeps the actual height A_T, applies Young absorption and controls holes backward. Verified.

**(g) Sections 7–8.**
- Route I (Prop. 10): the slow beat gap and the transfer (7.7) are verified.
- Route II (Props. 11–12): escaping control and time-reversed incoming convergence to Paper 3 unstable stars are verified.
- Route III ((1.9) passage estimate): integrating (1.8) gives ∫_s^t w₄(τ−u)dτ≤C(1+dist(u,[s,t]))^{−3} and ∫_s^t w₄≤(1+s)^{−3}/3. The o(1) tail claim holds once h→0.
- Every route states its boundary honestly (l.282–283, l.1314–1326, §7 "no conclusion that the transfer occurs"). **No overclaiming found.**

**(h) Corollary 13.** Gevrey s>1, T_i/(log(2+i))^s→∞, arbitrary waits, per-ramp optimal m, the H¹-frequency inverse multiplier with Cauchy–Schwarz, and Fatou: all verified. The example T_i=(log(2+i))^{s+1} has Σ_iT_i^{1−2n}=∞ for every n, so the corollary goes beyond any fixed-order Taylor bound, as claimed.

---

## 5. Independent checks

`./run_all_checks.sh` runs everything single-threaded at `nice -n 19` with `python3 -I`. Result: **167 PASS / 0 FAIL**. C00–C09 were written blind (163); C10 was added in Phase B (4).

| Check | Target | PASS | Key numbers | Negative controls (designed to break the claim) |
|---|---|---|---|---|
| C00 census | 13 results / 42 equations / references | CENSUS | 13 results and 42 equations (1.1)–(7.7); 0 dangling refs | — |
| C01 time tests | L_n, (1.3), scalar sin log, excursions, passage weight | 32 | ∫\|L₁b\|≈0.042 finite while ∫ of the averaged first difference grows; excursion cost slopes −0.98 (n=1), −2.83 (n=2); weight ≤2/3 exactly | Kinked excursion; t^{2n} survives |
| C02 Lemma 4 / periods | Antonov 3/4 on real Lane–Emden k=1.25, 2, 3 | 24 | sup ratio 0.550–0.598 (cos and FEM bases); Picone min ≈+5e-8 | Increasing density breaks 2B″≥(4/3)4πρ; l≡1 makes Picone negative |
| C03 multiplier / exponents | Duhamel, pairing, ‖K‖_{L¹}, 1/14, Young, absorption | 32 | slope 2.014; \|K̂₀\|<1 off 0; LP optimum exactly 1/14; C′=2√6C^{3/2}/9; w₈∗w₈≤0.763w₈ | Dropping ω² gives slope 0.008; lattice K₀; alternative exponent splits are worse |
| C04 monodromy | Lemma 7 on a k=2 polytrope, 3 orbit types | 18 | \|λ\|=1 ± 6e-6; DΦ_{nT}=RⁿMⁿ to 3e-8; growth exponent 1.000 | 6×6 Jordan block gives slope 5.08; eigenvalue 1.01 grows exponentially |
| C05 central mass | Lemma 6 | 4 | r_min·\|v\|=j; residence ratio ≥1.88; slope 3.002 | No small-j supply gives mass exactly 0 |
| C06 necessity | flat core, frequency gap, monotone ρ | 8 | cusp period ∝amp^{−1} vs harmonic constant π | Ω<λ/2 gives a nonzero free term; non-monotone ρ breaks m/r³≥(4π/3)ρ |
| C07 slow section | Prop. 10 algebra | 18 | multiplier max 3.77–4.32 ≤10; threshold p=5/2 ⟺ k=1; (p₄/p₂)²=0.5625; ring average to 4e-16 | Zonal stabiliser has dimension 1 |
| C08 escape / scaling | Props. 11–12 | 13 | c³ transport; mass 1/(cd²), energy 1/(cd⁴); shell Q 0.051→0.183; 2K+W=−5e-14 | Bound shell turns around |
| C09 Gevrey ramps | Cor. 13, (5.1)–(5.2) | 14 | factorisation 3e-15; inverse-multiplier L¹ ratios ≤1.44; cost ∝exp(−1.151√T); partial sums 576.56 | Kinked ramp slope −0.855; K(log)^s with cK^{1/s}<1 diverges |
| C10 boundary tails (Phase B) | §4.1/4.3 endpoint and out-of-I terms | 4 | χ′ tail log-slope −0.4 → −13.0; kernel term sup·(1+D)^8 = 1.48 | Lipschitz χ̂ gives a polynomial tail (slope −1.2) |

These are the harness problems I found and fixed in my own scripts. None of them reflects on the paper.
- C1.5 quadrature: switched to the exact antiderivative.
- C2 basis conditioning: switched to FEM.
- C2.4 crude primitive: switched to a fine trapezoid.
- C4 control tolerance at finite n.
- C5.1 speed-bound direction.
- C7 Lane–Emden range.
- C8.2 trivial shell.
- C9.3 FFT wrap-around.
- C9.4 condensation.
- C10 first run: the window δ≤30 was pre-asymptotic for λ=1 (C₈≈6e14 is legitimately λ-dependent, matching the paper's C_λ), so I extended it to δ≤1000.

The scripts show every fix.

---

## 6. Phase B replay (in a copy, never in place)

I byte-copied the package to `replay/rung7_fixed_launch_decision/` with `cp -p` and checked it against START.sha256. Temporary symlinks to the 9 sibling inputs, used read-only for `--with-inputs`, were removed afterwards. Then I ran `nice -n 19 sh verify/reproduce.sh --with-inputs` in the copy; the log is `logs/replay_reproduce.log`, exit 0, 3.55 s CPU.

| Item | Result |
|---|---|
| `shasum -a 256 -c PACKAGE.sha256` (original folder, read-only, and copy) | **14/14 OK** |
| `verify/INPUTS.sha256` neighbour pins | **9/9 OK** (contract and 8 sibling manuscripts) |
| `guard.py package` | 14 sealed files, 44 local links, 13 milestone evidence hashes verified |
| `falsify.py` → `cmp` with the shipped log | 13/13 paired controls; **log byte-identical** |
| `identities.py` → `cmp` with the shipped log | 43 identities matched, 43 alterations rejected; **log byte-identical** |
| `build.sh` (3 pdfTeX passes, `-no-shell-escape`, SOURCE_DATE_EPOCH=1797595200) | **0 final-pass warnings**, no over/underfull boxes and no missing characters. Pass 1 has only the expected undefined citations |
| `guard.py build` | **PDF bytes matched**: 19 pages, 64 labels, results numbered 1–13, 42 equations, required scope phrases present, no `??` |
| Independent rebuild outside the author's scripts (`build_independent/`) | `main.pdf` SHA-256 **`ab5d5b02e618eb1415f51f6c94d2b12526a4e8ed29649dcc2b1b8df7a9837790`**, `cmp`-identical to the shipped PDF |
| Toolchain | Python 3.10.14, SymPy 1.14.0, pdfTeX 1.40.29 (TeX Live 2026), Poppler pdfinfo 26.02.0, the same toolchain the author reports |

The replay copy is left in place and is byte-identical to the original. The author's trap removed its `.replay.*` scratch directory.

---

## 7. Scope alignment: paper ↔ STATUS ↔ HANDOFF ↔ AUDIT ↔ milestone.json

| Claim (source) | Paper | Status |
|---|---|---|
| "The common-box fixed-launch problem remains open" (STATUS, milestone summary, HANDOFF) | l.104–110, §10 "common-box problem for unrestricted launches remains open" | ✔ consistent |
| Tolerance-first, box-fixed-over-future → "Yes" via the earlier periodic paper, radius growing (STATUS table) | l.110–119, citing [outer, Thm 1] | ✔ transcription verified against pinned source (ES-4) |
| Box-first → "Undecided" (STATUS) | l.104–110 | ✔ |
| Thm 1/3 summary: fixed box, small uniform error, any single n, uniform and L² convergence, a.e. energy, (5.5), uniform-in-start time averages, no pointwise phase convergence (STATUS) | l.143–167 | ✔ |
| sin(log(1+t)): b′→0, b″∈L¹, nonconvergent, excluded for spherical stellar forces (STATUS, HANDOFF) | l.177–181 | ✔ (C01) |
| Cor 13: Gevrey s>1, T_i/(log(2+i))^s→∞, arbitrary waits, integrable error (STATUS) | l.1341ff | ✔ |
| Thm 2: no prior future confinement; the cost is measured, not bounded from data; all-time version gives a box and convergence (STATUS, milestone scope_limits) | l.219–243 | ✔; "linear …" phrasing is ES-1 |
| Routes I–III and their remaining issues (STATUS) | Prop. 10, Props. 11–12, (1.9) | ✔; Route I wording ES-7 |
| "The paper uses no numerical or computer-assisted proof input" (STATUS, AUDIT) | Confirmed by full reading: no mode tables, scans or interval arithmetic in any proof | ✔ |
| "19 pages, 13 numbered results, 42 numbered equations" (STATUS) | Rebuilt: 19 pages; census 13 and 42 | ✔ |
| "13 paired route controls", "43 exact algebra comparisons" (STATUS, AUDIT) | Replayed: 13 and 43 | ✔ (weak evidential weight, honestly disclaimed; ES-8) |
| "64 labels" (AUDIT) | 64 `\label` | ✔ |
| HANDOFF: outer phases and obstruction on pp. 1–2 | p.1 "Which box is fixed?", p.2 "Why shrinking that displacement fails" | ✔ |
| HANDOFF/STATUS anchors (#L105, 133, 143, 219, 267, 302, 440, 515, 625, 791, 905, 1021, 1117, 1222, 1223, 1327, 1341) | Each lands on the named object | ✔ semantically, not just in range |
| milestone.json: `unfiled: true`, review `pending`, historical base, no release authorisation | — | ✔ honest; the 13 evidence hashes match |
| AUDIT: scratch paths inside the package | `reproduce.sh` | ✔ accurate, but see ES-8 |

**Comparison with the author's `verify/AUDIT.md`.** Its 13-row risk table matches my blind reading row for row: translation zero modes, no late derivative compactness, empty/flat core, orbit-basis degeneracy, radial turning, Poisson sign, moving chart, first-exit future borrowing, a.e. versus uniform force control, stationary average versus phase limit, slow transfer, ancient versus future, Gevrey summation. I found **no row where the paper does something different from what AUDIT says**. AUDIT does not mention ES-1 to ES-7. These are wording-level items, and none contradicts an AUDIT claim.

---

## 8. Zero-mutation proof: start and end hashes

Start: 2026-12-18T18:59:38Z. End verification: 2026-12-18T19:38:17Z, repeated at the finish of this review (see the final line). `verify_zero_mutation.sh` compares SHA-256 values and also `stat` size and mtime for **every file on disk** in the package (15 = 14 manifest entries plus PACKAGE.sha256).

| File | Bytes | START SHA-256 | END SHA-256 | Match |
|---|---:|---|---|:---:|
| HANDOFF.md | 5143 | `1e6c2cab59504156891886feabac7b5103e02175e2840a93336368113bb2364a` | identical | ✔ |
| milestone.json | 5387 | `e734d1ef451cddd8ef431124025449134535afa4cfb125f101fa679072109453` | identical | ✔ |
| PACKAGE.sha256 | 1159 | `d7bd6de17db1bd1226f069a6f5fdf3955490b34f7c4a82b4b9da80eb482e2ae5` | identical | ✔ |
| paper/main.pdf | 436585 | `ab5d5b02e618eb1415f51f6c94d2b12526a4e8ed29649dcc2b1b8df7a9837790` | identical | ✔ |
| paper/main.tex | 70413 | `0880b57f61e9b9e1efd92f6c5b169add5f28a19bc8b707b48ddcfe0ad608fd94` | identical | ✔ |
| STATUS.md | 5742 | `c79c8ad88c23579fbe46602d7a1923aa53ad4f00182ce8dedfdaf1213ffc568f` | identical | ✔ |
| verify/AUDIT.md | 7124 | `e593f3713d4c4fcb00e3b5e1c1cda038e1a96fab9d134839ff652cf2e7886399` | identical | ✔ |
| verify/build.sh | 1097 | `dc62b9d7b0a10d58e1725501167124d374ed22c76e0859c00f280baa09d7eb7b` | identical | ✔ |
| verify/falsify.log | 1033 | `08bef3f895af8a862e10cedd601ac466ebb4d0b6d1485bb8a344a9ab293c367b` | identical | ✔ |
| verify/falsify.py | 2945 | `71d940497c897986a3357abad839397c774d4a9f1d39457e0735fb1ea092e106` | identical | ✔ |
| verify/guard.py | 4500 | `b94c5c3c01656c9881ceb46c8cba67bb83a2181fdbfe65cf1ca440176a68e132` | identical | ✔ |
| verify/identities.log | 2551 | `005f8b2e51472a26ff00d4e07b98d8ad4467fb20b28079a2a4f97a872cc6a17d` | identical | ✔ |
| verify/identities.py | 4284 | `2f195ceda66f2758edca5b782836aa52026d5d66cb8ed85c8ead084043f9eeeb` | identical | ✔ |
| verify/INPUTS.sha256 | 937 | `1a5de5d2f94c542033f94ec0d50d83401728192232be18e800e6a1c7aa272d6b` | identical | ✔ |
| verify/reproduce.sh | 1658 | `9b1a8c868ac5231a227ac21154120948c14fbf85296e803be5fc4b154a1ae2ca` | identical | ✔ |

The 9 read-only sibling inputs also match `verify/INPUTS.sha256` at the end: CONTRACT.md `f31d7249…`, periodic_revision `e94248d4…`, inward `7e3d182c…`, track_b_slow_drift_v2 `dde346e9…`, track_b_slow_recurrence `9486ddd7…`, fable_existence `034685b0…`, alltime_rigidity_sharp_endpoint_v2 `279754d1…`, current_rigidity `b35bf929…`, periodic_shell_c1_dichotomy `4701d606…`.

**Hygiene disclosure.**
- No git command was run, and the research-handoff registry was not touched.
- I created, edited or deleted nothing outside `independent_audit_rung7_fixed_launch_20261218/`, with one exception. I briefly wrote one helper file, the reverse-applied Phase A runner, to the session scratchpad and then **moved** it into `hashes/run_all_checks.phaseA_reconstructed.sh`. The scratchpad is empty again.
- The temporary sibling symlinks used for `--with-inputs` were created inside `replay/` and deleted after use.
- Every computation was serial (`OMP/OPENBLAS/MKL/VECLIB=1`, `nice -n 19`). Total CPU was about 30 s plus about 4 s of TeX.

---

## 9. Recommended (non-blocking) edits for the author

1. l.235: replace "sharper" with "specialises to" (ES-1), and adjust the matching STATUS sentence.
2. l.438: "choose κ with 4κ<−e_c" (ES-2).
3. Lemma 4: state that the single-well and period hypotheses identify Π_P as a conditional expectation (ES-3).
4. l.122: define "exact harmonic annulus" in one clause, and flag the [outer] constants as cited (ES-4).
5. Prop. 12 proof: name the family f_ε from [unstable, Thm 3(a)] with ‖f_ε−f*‖_{C¹}≤ε and the box E_R×{\|v\|≤C} (ES-5).
6. l.912: "for q₀≤1 under (3.1)" (ES-6).
7. STATUS Route I: "gap ≥cηa₂ for the slow equation" (ES-7).
8. Replay: put scratch outside the package and add a root inventory check to `guard.py` (ES-8).

**Final verdict: PASS.** No F, SG, LRG or FS findings; 8 ES. The 13/13 results are verified as stated, with honest scope throughout.

---
Final re-verification, run after this review was written (2026-12-18T19:40:49Z):
- `verify_zero_mutation.sh` → **ZERO MUTATION**: 15 files byte-identical, sizes and mtimes unchanged; PACKAGE.sha256 14/14 OK; INPUTS.sha256 9/9 OK.
- `ls -A` of the package shows no stray or hidden files.
- The Phase A seal verifies 11/11 for the notes and scripts.
