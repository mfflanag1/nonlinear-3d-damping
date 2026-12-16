# Review of results added since the catch-up audit (13 Dec 2026, evening)

Scope: packages created under `recurrence/` after my catch-up audit closed at 18:02 EST —
`transmission`, `circular_return`, `outward`, `vacuum` (two papers), `counterrotation` (+ record),
`square/stellar_twist_record`. Read-only on all of them; my files are only in this directory.
Blind order kept for what I read: TeX first, STATUS only afterwards; authors' `verify/*.py` not opened.

## Coverage

| Package | Paper | Depth |
|---|---|---|
| vacuum | `paper/branch.tex` (418 l.) | full, line by line |
| vacuum | `paper/main.tex` (1220 l.) | full read; §§1–4 (particle test) line by line; §§5–8 (field test, shifts) for internal consistency only |
| transmission | `paper/main.tex` (1683 l.) | abstract, hypotheses, Thms 1–2 and first page of proof only |
| outward | `paper/main.tex` (1175 l.), `branch.tex` | hypotheses and Thm 1 statement only |
| circular_return | `paper/main.tex` (1044 l.) | hypotheses and theorem statement only |
| counterrotation, records | — | not opened |

## Verdicts

**`vacuum/paper/branch.tex` — Theorem 1 (l.253–278) and (turn) l.358–372: holds, conditional on XVIII Prop 12
(existence of the growing branch) and XIX §2 (ρ = j a(E,j)).** Re-derived: the projected equation (duhamel)
l.281–285 including the chart identity Φ_t Z(θ,u)=Z(θ+νt,u+ρt); the reflection rule (reflect); the reduction
𝔡(Z₀) ≤ |𝓛𝓡Z₀|; both integration-by-parts routes for the linear term and the cutoff errors; the limit (positive)
including the factor ω/(2δ) and the exact vanishing of the reflected term because ψ is supported in (1,2); the
dichotomy (turn) with m=4 (A⁻⁴=ε⁸=o(δ²)); the derivative-free bound l.374–395 and the example l.397–404.
No error found. The claim is correctly limited: it is uniform in T but holds only for t₀ ≤ t_*(ε) with no bound on
t_*, and it does not control the history up to a turn.

**`vacuum/paper/main.tex` — Lemma "circle" (l.225–296): holds.** The Riccati argument is correct: analyticity
extends P₊=P₋ to all momenta, area preservation gives ∂_u Q → 1 at both ends, J>0 by continuation from large |p|,
and ∫b² = ∫D_Q integrates to zero over the cylinder up to vanishing layers.

**Theorem 1 "Unweighted particle test" (l.166–178; proof §§3–4, l.298–586): holds conditional on its two stated
inputs** — the finite-set/tightness conclusion of XXVI Theorem 8 (itself conditional, see the catch-up review) and
local energy transmission (ET). Checked: the label regions satisfy (ET) with the stated exponents; the limiting
system and the passage from (ET) to P₊=P₋; Plancherel gains in Lemma "free" (the r^{(1−β)/2} factor from
stationarity); the absorption in Lemma "true" (d√(r/δ) ≤ K√(δr) → 0); the final Parseval step. One presentational
point: l.382–386 chooses b "for each fixed p", while Lemma circle needs an open interval of p — a countable dense
set plus continuity of the limiting ODE closes it, but this should be said.

**Theorem 2 "Exterior exclusion and surviving shapes" (l.209–222), Corollaries "axial" (840), "isolated" (884),
"shifts" (1087), Lemma "layer" (1048): internally consistent; holds conditional on unrefereed inputs I have not
audited** — outward §§2–5 and its Lemma 3 (the ε^{1+1/16}, ε^{3/2+γ}, ε^{2+1/32} estimates quoted at l.908–930),
circular_return §2, XXII Lemma 10, XXIII Lemma 4, XXIV §3, XXV Prop 3. Checked inside the paper: ω_E<0 at a
stationary point (l.181–185); λ=k−1+1/m; g_K∈L² iff λ>1; (crude) l.796–801; (lim) with δ≍ε³; the exterior gain
l.868–878; the exponent bookkeeping in "Positive shifts" (trace ≤ Cε^{1−λ/2}, hence λ<2) and in "The final
contact estimate" (h₀^λ=o(δ) iff λ>3/2; dyadic sum O(ε⁴)); the block-elimination identity (eliminate).
Not re-derived: the expansions (first)/(frozen)/(vary) and the resolvent bound for dissipative matrices l.951–961.

**transmission:** its Theorems 1–2 (l.124–165) are exactly the repair I asked for in objection O2 of the catch-up
review: Forward XX Theorems 1 and 3 restated under a transmission (defect) hypothesis and derived from visits, with
J=1 equal to condition (V). Statement-level match confirmed; **proof unchecked**.

**outward, circular_return:** statements only. outward Theorem 1 (l.136–143) claims open circular tangency values
carry no limiting power — a strong claim that removes one class from XXVI Theorem 8's list. **Unchecked.**
Note the stack: vacuum Thm 2 → outward → circular_return §2 → XXII–XXVI. None of the three new layers has had an
independent line-by-line audit.

## Checks run

- `tests/v1_checks.py` → `logs/v1_checks.log`: ALL PASS (12 checks). Fourier identities of branch.tex with a
  failing control (ψ supported on the negative axis gives a nonzero reflected term); decay of B_{2,r}; (crude) for
  λ=1.5, 2, 3.2 over δ=1e-3…1e-7 (max ratio 6.7) with a failing control at λ=1 (ratio 358); exterior-gain
  integral; symbolic ω_E identity. My first version used `quad`, which failed near the narrow pole
  (`logs/v1_checks_v1_quad_failed_near_pole.log`); replaced by a pole-clustered grid.
- Prior pins: all 10 pinned digests and their entries still verify (`logs/integrity_prior_pins.log`, fail=0).
- The four new packages' `verify/SHA256SUMS` verify internally (0 failures each).
- **Not run:** the new `reproduce.sh` scripts. The authors' "seven checks pass / zero warnings" is unconfirmed by me.

## Against the authors' summary

The summary in `vacuum/STATUS.md` matches what the TeX proves: three necessary conditions for a surviving
concentration at covered vacuum contacts under (ET) (positive first shift, nontrivial kernel, vanishing contact
coefficients), and a reversal cost of either a nonlinear source ≥ cH₀ or sup B₁ ≥ cA₀/δ². It does not overclaim;
Rung 7 is stated as open. Two cautions on reading it: "covered" contacts means definite contacts with λ ≥ 3/2 and
no simultaneous centre, corner or circular stationary value in the degree; and (ET) needs return at both ends or
all-band visits — the small-j condition (V) alone does not give it (l.157–164).
