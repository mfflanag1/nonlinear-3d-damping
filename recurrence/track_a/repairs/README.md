# Successors to reviewed texts

These files are versioned by content. The earlier archives and referee reports are unchanged. Use the [successor replay](../verify/reproduce.sh), which reverses the amendments in scratch, checks source identity, and applies them again before comparing the revised files. The proof edits are for review. A successful rebuild certifies the recorded computations only to the extent of the verifier.

## Current chain and fitted-table package

[Chains](chains/paper/main.pdf) · [Radial range](radial_range/paper/main.pdf) · [Fixed angle](fixed_angle/paper/main.pdf) · [patch](amendments.patch) · [67 original inputs](ORIGINALS.sha256) · [replay log](../verify/AMENDMENTS.log)

* Report 17 M1 affects a load-bearing estimate in chains Lemma 6. Integrate over the sphere of radius ρ first. The resulting singularity in ρ has exponent γ−1. One-dimensional Hölder at ρ near r is valid for γ>1/p. This works in the claimed p>3 range. Direct three-dimensional Hölder would require γ>3/p. The two inherited copies of the lemma have the same bytes as the corrected source.
* Report 18 m1 adds the missing positive velocity allowance in the analytic estimate and in both propagation computations. The small propagation budget is now 2.84×10⁻¹². Both [172 bits](fixed_angle/verify/check-172.log) and [244 bits](fixed_angle/verify/check-244.log) give 2.82854×10⁻¹² at displayed precision. The [affine interval lower margin](fixed_angle/verify/bridge-244.log) remains 2.81487×10⁻⁵, strictly above 2×10⁻⁵.
* m2 tests each Arb radius separately. m3 was withdrawn after the reviewer confirmed the existing main guard. The other two entry points also reject optimized Python here. m4 records the zero coefficient at degree five, order zero. m5 is addressed in both inherited copies.
* The two-population calculation concerns a fitted table. A third population is needed for the zero-spin realization. Neither the finite-radius test nor the negative controls exclude the formal detuning construction at all amplitudes. The physical finite-list theorem still uses its stated earlier inputs and order of quantifiers.

The historical status texts beneath the new headers are archival. Their relative reproduction links apply to the original repository. The review copy includes the original coefficient tables and the six historical certificate logs in [base_logs](base_logs/) for the reverse check. The new replay also tests all 21 successor logs. The generation scripts are provenance only. They expect the original repository. Run the replay in place of rerunning the generators in this signed copy.

## Earlier documentation and proof repairs

[Patch](context/notes.patch) · [seven source pins and four identical inherited inputs](context/SOURCES.sha256). Use the following texts in place of those versions wherever the starting source digest agrees.

| Successor | What changed |
|---|---|
| [Delayed response](context/clockwork/rate/main.pdf) | Expands the use of traces Lemma 8 for a fixed two-mode packet. Spells out the pulled-back flow derivative and the two terms of the modulated-energy estimate. Tangential reversal preserves radial velocity. Applies also to the pinned copy in braids. |
| [Relay](context/relay/paper/main.pdf) | Makes the analytic finite cover joint in label and delay. The non-axisymmetric multiplier preserves density by rotating the transverse velocities through π. The correction applies to all three recorded inherited sources. |
| [Window dependencies](context/feedback_window/DEPENDENCIES.md) | Includes every relay formula from (14) through (22). Paths in this historical dependency file refer to the original feedback_window directory. |
| [Stability](context/stability/paper/main.pdf) | Identifies Pfaffelmoser as the source of the classical existence result recorded by Bohun, Bouchut and Crippa. |
| [Lift](context/lift_revision/folds/main.pdf) | Starts with the corrected lattice argument of lift_revision. Makes the unshifted angle bound and uniform margin explicit. The degree argument already works whenever d differs from one. |
| [Drift](context/return_cost/drift/main.pdf) | Explains the smallness allowing absorption at Corollary 9. |
| [XXVI](context/square/twist/paper/main.pdf) | Expands O1 of the catch-up report. A permissible exponent in the trace-class line bound is min(1/192, σ, k−1). On a compact half-disk at fixed degree the response has half this exponent. The compact streaming terms are treated separately. |

The separate feedback, center and virial reviews did not verify every dependency of the long chain. Use the [coverage register](../audits/COVERAGE.md) for the earlier responses and the precise stopping points. No paper in this directory is needed to prove the new work and confinement criteria.
