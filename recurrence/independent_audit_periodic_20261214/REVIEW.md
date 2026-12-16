# Independent review — the periodic-star paper (proposed Rung 7 counterexample)

Date: 2026-12-14. Inputs, both verified at start and finish (`pin_start.log`, `pin_end.log`):

- `recurrence/stability/rung-7-complete.zip`, SHA-256 `5b5623cc8ec2bef5c6d2a55cfa57cdfa7c92c92115ecbb313f40bee7969dcccd`;
  internal `CONTENTS.sha256` verifies (192 entries, 0 failures).
- `recurrence/stability/LIMIT_SET.md`, SHA-256 `70713722202c8b2a259c32720fa5fa9ad43496fe90eaaa73200136c389e60174`.

Everything I wrote is in this directory. Single worker, no delegation, no external services, no registry change.
Line numbers refer to `extract/recurrence/periodic/paper/main.tex`.

**Scope of this pass.** The audit prompt (`stability/AUDIT_PROMPT.md`) says to audit the 13-page periodic proof
first. That is what was done, in full and blind to author notes and scripts. The second-pass papers (casimirs,
stability, LIMIT_SET, inward) were **not audited**; see §6.

## 1. Bottom line

- **I could not break Theorem 1 or Corollary 2.** Every step of the proof was re-derived by hand, and the two
  identities the construction lives on were confirmed by independent numerics with failing controls.
- The mechanism is exact, not asymptotic: a translation of everything inside a thin spherical layer in which the
  force is exactly −x, with ẍ = −x for the translation, and a signed population on near-circular orbits that
  holds the layer's density in place. No small-parameter expansion enters the equation itself.
- **What it does and does not answer.** For each tolerance ε it gives one smooth periodic solution whose force
  never settles modulo rigid motions. The matter responsible is a light layer at radius D ≥ ε^{-(6+4ν)/ν}; the
  support radius is fixed along each solution but diverges as ε→0. So this is a counterexample to force relaxation
  in the stated norm (phase C¹, H¹, L¹; force C², L²) **without** a support bound common to the data. It says
  nothing about perturbations confined near the star, which is the form of Rung 7 with a common spatial cutoff.
  The paper states this itself (l.174–183); it must stay attached to any summary of the result.
- The gap is tiny and tolerance-dependent: at least c ε^{6+10/ν} (close at all times) or c ε^{2+4/ν} (close
  initially). No lower bound uniform in the data is claimed or available from this construction.

## 2. Verdicts

| Result | Lines | Verdict |
|---|---|---|
| Lemma 1 (density inverse on near-circular harmonic orbits) | 211–284 | **holds** — re-derived (formula (harm), EPD operator, logarithmic solution, Green flux sign and normalisation, support, bound b⁻²(‖g‖+b‖g′‖)); confirmed numerically to 1.3e-5 |
| §3 stationary state with an exactly harmonic annulus | 287–518 | **holds**; the implicit-function step for the positive bridge τ (l.503–513) is read and plausible, not independently reproduced |
| §4 split into moving and stationary populations, (Bder), Lemma 2 | 520–661 | **holds** |
| §5 moving solution (move), potential (pot) | 662–696 | **holds** — both PDEs checked by hand and numerically |
| §5.1 nonnegativity, admissible displacement η ≤ c_*δ | 698–718 | **holds** |
| §5.2 connectedness of the positive set and of velocity fibres | 720–784 | **holds** (convexity argument checked; the overlap case analysis l.762–781 read once) |
| §5.3 conserved quantities; qualitative separation | 786–806 | **holds** |
| §6 smallness in physical variables, restoring mass and energy | 809–951 | **holds** — all powers of D and δ re-derived |
| Lemma 3 and §7, the coefficient 2√π | 960–1046 | **holds** — exact orthogonal splitting of the cost and the two-scale minimisation re-derived; 4π confirmed |
| Theorem 1 | 102–140 | **holds**, given the above |
| Corollary 2 | 142–172 | **holds** — exponents recomputed symbolically |

## 3. What I re-derived (the points the prompt asks for)

- **Inverse with the original velocities.** Density of P(H,l) at |x|²=s by dv = π dw dl/s, both signs of w,
  then l→λ: equals (4π²/√s)∫λ M_λ[P](s)dλ. With L=∂_λ²+λ⁻¹∂_λ−∂_t², both M_λA and
  V=∫A(t+λy)(log(λ/b)+log(1−y²))dγ solve LV=0 (the two extra terms are ±2λ⁻¹∂_λM_λA). Green's identity leaves
  only the lower flux lim λV_λ = A, with the sign as printed. Support λ∈[b/2,b], |s−H|≤λ.
- **Both continuations with the true potential.** P_ss = −M/(2r³) − 2πρ (also checked symbolically); concavity
  keeps the band and the outer law inside |s−1| ≤ C₀δ, inward down to the origin as long as M>0. The inner law
  (hin) is smooth across s=S₋ because its argument there is −w²/S₋ ≤ 0 and g₀ is flat at 0; I checked the
  awkward point w=0, l=S₋² separately.
- **Moving formula against both PDEs.** Vlasov: each σ-slice is a function of harmonic invariants of a shifted
  oscillator trajectory times a conserved phase-space inner product, in a region where the force is exactly −x.
  The moving population sees −x−∇u(x−C), which is stationary in the frame with C̈=−C. Poisson: the velocity
  integral of the correction is B(|x|²)−B(|x−C|²) by parity and the fundamental theorem, so the density is the
  stationary one plus D_u(x−C)−D_u(x), i.e. (pot).
- **Momentum balance.** The primary carries momentum ≈ Ċ; the signed layer carries the opposite dipole. This is
  consistent with Newton's theorem: the displaced-edge density is that of two offset homogeneous balls, whose
  field in the overlap is the uniform restoring force −C.
- **Positive reserve.** On the correction's support the unsplit band is ≥ cδ⁻²; the two changes cost Cηδ⁻³.
  Hence η ≤ c_*δ with c_* independent of D and δ.
- **Optimisation over rigid motions.** With h=y+QC₂−C₁ the squared cost is exactly diff_out(y)²+diff_in(h)²
  once |h| ≲ D^{-3/2}, because the outer difference is a constant vector on the support of the inner fields and
  the inner difference integrates to zero. The inner term forces |h| ≤ CaD^{-3/2}; the outer term gives
  (2√π+o(1))a. Arbitrarily close phases are covered because both bounds are relative to a.
- **Fixed-datum gap versus coefficient.** The qualitative gap (l.796–806) needs only that D_u is a nonzero
  compact radial density; the coefficient 2√π is asymptotic as δ→0, uniform in the phases.
- **Where the support depends on the tolerance.** Only through D ≥ δ^{-6-4ν}, forced by the H¹ cost
  D^{-1/4}δ^{-3/2} ≤ δ^ν of the layer (l.854–855), with δ=(ε/C_*)^{1/ν}. Relaxing H¹ would lower the power but
  not remove the divergence: the layer must sit where the primary's potential is negligible.

## 4. Remarks (none is an error)

1. l.97–100 and 803–806: the positivity of the infimum over the non-compact group is argued in two sentences.
   It is correct; §7 supersedes it quantitatively.
2. l.503–513: the positive-bridge match is an implicit-function argument with three parameters and a singular
   centre. A displayed lemma would make the dependence on (D, δ) of the admissible τ explicit. Nothing later needs
   a rate in τ.
3. The construction is not a perturbation of the star's own dynamics: in the frame of the primary the star is
   exactly stationary. The persistent signal is carried entirely by the distant layer. A reader should not take
   it as evidence about damping or recurrence of perturbations inside the star.
4. Two families are easy to conflate. "All times" keeps the primary within ε^{1/ν} of the barycentre; "initially"
   lets it travel ε^{-4-5/ν}. Both are single solutions per tolerance.

## 5. My diagnostics (`tests/p1_diag.py` → `logs/p1_diag.log`, ALL PASS)

| Id | Target | Result | Failing control |
|---|---|---|---|
| P1 | Lemma 1 by direct velocity integration (the paper's formula (harm) not used) | max error 1.3e-5 against g up to 0.37 | without log(1−y²): error 0.12; opposite flux sign: 0.74 |
| P2 | correction term constant along characteristics of the force −x | spread 1e-11 on value 1.30 | translation at frequency 1.3: spread 3.0 |
| P2 | density of the correction = B(\|x\|²)−B(\|x−C\|²) at three points | agree to 4–5 digits (e.g. 2.53647e-3 vs 2.53649e-3) | values are nonzero, so the identity is not vacuous |
| P3 | ‖∂_e F_ball‖² = 4π | 12.56637 | hollow shell: 8π/3 |
| P4 | H¹ exponent, P_ss, Corollary 2 powers (symbolic) | exact | D=δ⁻⁶ leaves the H¹ cost of order one |

My own error, kept in `logs/p1_diag_v1_my_velocity_grid_too_coarse.log`: the first density test used a velocity
grid coarser than the orbit tube and failed for that reason alone.

## 6. Not done in this pass

- `casimirs/paper/main.tex` (Theorems `dich`, `far`), `stability/paper/main.tex` (Theorem `main`),
  `LIMIT_SET.md`, `inward/paper/main.tex`: abstracts and statements read only. No verdict.
- The seven older companion manuscripts in the archive: not opened.
- External results cited there (Sánchez–Soler, LMR): not compared with sources.
- No simulation of the full self-consistent periodic solution exists, mine or the authors'.

## 7. Reproduction

`sh review.sh` on a second fresh extraction (`repro/`), with `/Users/maxf/miniforge3/bin/python3` first on PATH
(Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3, pdfTeX 1.40.29): **EXIT 0**, 51 PASS lines across all eleven
packages (`logs/review_sh.log`). For the periodic paper: seven diagnostics byte-identical to the shipped logs,
warning-free build, matching PDF text, pins before and after. The script writes only under `recurrence/work/`
inside the copy. This shows the archive reproduces itself; my verdicts rest on the TeX and on §5.
