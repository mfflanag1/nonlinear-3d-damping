# Verification and repair index · Revision 2

This is an author record for the [manuscript](../paper/main.pdf) and its [source](../paper/main.tex). The [Gemini report](../../independent_audit_primal_gamma_d5_gemini_20261219/REVIEW_PRIMAL_GAMMA_D5.md) concerns the first primal package. The identifiers below refer to that report. Each entry names the local change or check. Independent mathematical review of v2 is pending. The earlier verdict does not assign severities to this revision.

## Replay contract

Run `sh verify/reproduce.sh --higher --with-inputs` at the package root. The target is macOS, Homebrew FLINT under /opt/homebrew, 64-bit long, Clang with signed 128-bit integers and arithmetic right shift, Python 3 and TeX Live with Latin Modern. The replay is offline. All builds and mutated copies run serially in a fresh package-local scratch directory. The shell removes that directory at exit.

* [INPUTS.sha256](INPUTS.sha256) binds 432 read-only files. The 397 original upstream inputs remain pinned at their original hashes. The 34 files of the first primal package and the specified Gemini report record provenance. [check.py](check.py) checks this union before and after the run. It compares the bytes of `cheb84.dat` and `f.dat` with 16B, all nine outward endpoint lines with the predecessor, and the campaign paragraph with line 3 of the pinned contract.
* [support.py](support.py) uses integers and rational numbers. [transfers.py](transfers.py) checks scalar inequalities from Sections 5, 6.1 and 8 by rational operations, positive Taylor tails and comparison of squares with positive headroom. It uses the classical upper bound 3.1416 for π. Operator and continuum arguments remain in the paper.
* Both C translation units set and check one FLINT thread at entry and exit, checking again before resetting the count. The build traps signed overflow and disables fast math. Arb encloses the real arithmetic. The fixed-point branches use explicit error allowances or directed integer endpoints. Midpoints select candidate polynomials or carry an explicit perturbation bound. The residual tests validate the actual candidates.
* [native.py](native.py) checks every direct undefined symbol with `nm -u` and every direct dependency with `otool -L` on each full binary. Only FLINT and libSystem are allowed as direct libraries. The zero direct libm requirement concerns the executables. It makes no claim about transitive library internals.
* The complete 128-bit and 192-bit outputs must agree byte for byte with [caps.log](caps.log) and one another. The revised summary reports the physical intervals actually tested. The nine integer endpoint lines are unchanged. Internal trial midpoints and ball radii can differ between precisions.
* Two separate three-pass PDF builds must stabilize their auxiliary files and match one another and the archived PDF byte for byte. Any warning, box diagnostic or missing character in a final log fails replay. The package inventory covers all files except itself and the active scratch tree. The local pending receipt covers all inventory entries except itself.

## Eight local repairs

| ID | Manuscript and executable evidence |
|---|---|
| LRG-1 | Section 6.1 projects the model residue at the exact level onto the first and all higher sines. The inverse on the latter has norm below 0.957. The bounds 3.872 × 10⁻⁵ and 2.36 × 10⁻⁷ sum to less than 3.896 × 10⁻⁵. The rational check retains both. |
| LRG-2 | Section 6.1 and [jets.h](../native/jets.h) use X′(0) times the absolute coefficient sum weighted by j². Both columns pass 150 and the sharper 1.873. The sums are about 1.87215122 and 1.73843371. |
| LRG-3 | Section 5 combines 0.49 from v8 Section 2 with 0.055 for the difference. Independently [residual.h](../native/residual.h) samples rH at all 1,260 roots of each box, and [thresholds.h](../native/thresholds.h) multiplies its maximum by 1.1 and tests 0.545. Section 4 proves the half-angle extension. |
| LRG-4 | Section 5 integrates the full position variation, giving 18(exp(T/6)−1) below 488, or 95 on T < 11. The bound 6.11 × 10⁻⁷ gives a numerator below 0.00033283, hence 0.000979 globally and 0.000333 in row 4. Both frozen estimates include the restored factor. |
| LRG-5 | [proj.h](../native/proj.h) guards the entire input ball in Clenshaw evaluation. A wide ball with midpoint one exercises that guard. |
| LRG-6 | [thresholds.h](../native/thresholds.h) stops only at a nonpositive bin. An excess is omitted only when the depth is provably at most 0.2339. Both square roots use positive parts. The short driver forces both ambiguous comparisons. |
| LRG-7 | Section 4 and [support.py](support.py) check indices 0 through 43,879 inclusive with the exact 10⁻¹² allowance. Seven lower box energies, 0.22, 0.25 and the intermediate 0.21 give 438,800 decisions. Retained counts in that order are 43,880, 42,331, 39,095, 32,035, 22,945, 16,622, 11,144, 28,329, 26,944 and 28,814. Every retained cell passes both strict products. The level polynomial is expanded from the actual header. |
| LRG-8 | [proj.h](../native/proj.h) checks the midpoint depth, force and density polynomials after their transforms. It tests the collar width, depth at the edge, all three second derivatives and slopes at both the edge and the polynomial endpoint. |

## Formal slips

| ID | Resolution |
|---|---|
| FS-1 | Sections 4, 5 and 8 handle the seed and center arguments beyond one using a weighted series or derivative estimate. [assemble.h](../native/assemble.h) separately brackets the model zero below the fixed squared cutoff. |
| FS-2 | Section 2 defines the squared-turn measure density and names the slice density separately from the s derivative of m. Section 6.1 distinguishes total slice mass. |
| FS-3 | Section 4 defines mode counts including the constant. Section 5 uses degree 25 for 26 angular modes. |
| FS-4 | Section 6.1 uses the two endpoint values of F and the support tests at 0.21 and 0.22 before invoking the small level error. |
| FS-5 | Section 7 gives the Newton residual guard of 10⁻⁶ and the domain bound 5.900075 for the enlarged interval. |
| FS-6 | Section 6.2 counts the three momentum degrees in the old comparison product and uses 57²/1.85. |
| FS-7 | Both copies of balls.h guard finite upper and lower inputs. The maximum accumulator in proj.h checks finiteness too. |
| FS-8 | [speed.h](../native/speed.h) requires arithmetic right shift for both long and the actual signed wide product. |
| FS-9 | The last box, index 6, uses the central model depth as the integration endpoint while retaining the nominal interpolation map. The implementation checks the overshoot and each active depth. |
| FS-10 | The boundary derivative vector reservation is checked immediately against the arena capacity. |

## Editorial items

* ES-1 and ES-2 clarify the quantifiers, normalization and complex spatial linearity in Sections 1–2. ES-3 gives the real level monotonicity calculation and rational depth sources in Section 3.
* ES-4 through ES-7 specify 1,260 roots, the strip radius bound S = 12, the off-box detuning reference at 0.35 and the deleted nonresonant harmonics below 3 × 10⁻¹².
* ES-8 through ES-10 justify both turning bounds, the two ray derivative estimates and the slice factor π²a/2. ES-11 quantifies the argument and restored-term margins in Section 7. ES-12 gives the exact derivative of t in Section 6.1.
* ES-13 removes the redundant domain exception. ES-14 aligns the arc summary with the physical gates. ES-15 removes unused declarations from the profile, projection, pencil, arithmetic and disk headers.
* ES-16 supplies the weight ratio argument in Section 2, the gap normalization and six fixed-angle variations in Section 5. ES-17 separates the unit core estimate from the larger inherited allowance in Section 3.

## Nineteen falsification controls

The exact checkers and each shortened C driver must first pass unchanged. Each separate mutant must return 2 with the designated diagnostic. A compilation failure or crash fails the replay.

| Cases | Changes | Required failure |
|---:|---|---|
| 3 | Omit the last grid cell, remove the depth padding, reduce 2.8 to 2.7 | Coverage, padding identity, momentum at 0.22 |
| 2 | Restore 165, lower 2.36 × 10⁻⁷ to 2.35 × 10⁻⁷ | Frozen variation, higher residue |
| 2 | Double the velocity multiplier, replace 0.22 by 0.12 in transfer | Mass ceiling 73, distance ceiling 0.300 |
| 2 | Reverse the bare term, enlarge the trace disk to 0.40 | Arc sign bound |
| 3 | Reverse the phase forcing, change the mixed derivative coefficient from 3 to 2, tighten the mode derivative to 0.1 | Pole residual ceiling twice, mode derivative ceiling |
| 2 | Tighten 150 to 1.87, widen the ball about one to radius 10⁻⁴ | Field derivative, full-ball guard |
| 2 | Restore the old zero and 0.2339 branches separately | Lost contributions on straddling balls |
| 3 | Perturb the depth value, force slope and density slope separately | Collar depth and both slope gates |

The shortened fit control uses nine spatial nodes. The positive proof uses the full 1,260-root rule with 420-root spatial subsampling. The arc also retains its twist, transform and signed-field controls. The replay proves no dynamical conclusion on growing time intervals. Rung 7 remains open.

## Focused review of the revision

On 19 December 2026 (Chicago), three fresh Codex readers checked the changed analysis in Sections 1–5, the changed analysis in Sections 6–8, and the native and verification code respectively. Each reader reported **0 fatal flaws, 0 serious gaps, 0 local repairable gaps and 0 formal slips** in the assigned scope. These were read-only internal checks with independent arithmetic. No new external audit was commissioned. The inherited mathematical premises and any dynamical extrapolation beyond 16B remain outside that review.

* The first reader obtained an extension factor below 1.081, a frozen numerator below 0.00033283, and phase derivative bounds below 0.0001341, 7.867 × 10⁻⁸ and 1.264 × 10⁻⁸.
* The second reader checked the two residue contributions, both field derivative sums, the support argument, the degree-57 product, the ray and quadrature allowances and the conversion to physical units.
* The third reader independently reproduced the support counts using rational arithmetic and checked the C guards, coefficient tests, shortened controls and outward endpoints against the source.

## Author replay record

The full offline command exited successfully. The PDF has 18 pages, all visually inspected. Its SHA-256 is `67a148f7431c6cfab0b06be8182342cc9d523216b8943acb25a2f8eac86c2dfd`. Both production runs matched the archived rational caps. The native outputs, scripts, input inventory, manuscript and PDF are the exact files used in this run. The SHA-256 values, sizes and nanosecond modification times of all 432 pinned inputs agreed across the replay. Only the author record, status and local receipt were updated afterward. The final manifest and evidence checks were repeated after recording the results.

<details>
<summary>Serial replay output with UTC start and end times</summary>

```text
Sun Dec 20 05:14:44 UTC 2026
PASS verify/INPUTS.sha256 432
PASS input closure, 16B file bytes, v1 outward endpoints and campaign contract
PASS exact F, F', F'' and divided differences on [0,3.7] and the disk of radius 6
PASS 43880 exact cells with +1e-12, 7 boxes + .22, .25 and bootstrap .21 (438800 comparisons)
Retained cells in that order 43880 42331 39095 32035 22945 16622 11144 28329 26944 28814
PASS frozen-period factors 488 and 95, DS < 6.11e-7, global < .000979, row 4 < .000333
PASS first and higher residues, total < 3.896e-5, primal subtotal .05024 < .060
Rejected support, range(43880) -> range(43879) (exit 2)
Rejected support, (150000000*a + b)*d -> (150000000*a)*d (exit 2)
Rejected support, (".22", "12", "2.8") -> (".22", "12", "2.7") (exit 2)
Rejected transfers, factor = 488 -> factor = 165 (exit 2)
Rejected transfers, Q("2.36e-7") -> Q("2.35e-7") (exit 2)
Rejected tail, d("3.751") -> d("7.502") (exit 2)
Rejected tail, c=d(".22") -> c=d(".12") (exit 2)
Rejected arc, plus(v.re,v.bare) -> minus(v.re,v.bare) (exit 2)
Rejected arc, eps=dec(".35") -> eps=dec(".40") (exit 2)
Rejected fit, g[i][NCOL-1]=q; -> g[i][NCOL-1]=neg(q); (exit 2)
Rejected fit, scale(3,times(h,terms[3])) -> scale(2,times(h,terms[3])) (exit 2)
Rejected fit, d(".545") -> d(".1") (exit 2)
Rejected guards, d("150") -> d("1.87") (exit 2)
Rejected guards, add_error(one,d("1e-20")) -> add_error(one,d("1e-4")) (exit 2)
Rejected guards, arb_is_nonpositive(x) -> !arb_is_positive(x) (exit 2)
Rejected guards, !arb_le(y,d(".2339")) -> arb_gt(y,d(".2339")) (exit 2)
Rejected guards, collar_check(); -> addto(Yc[0],d("1e-8"));collar_check(); (exit 2)
Rejected guards, collar_check(); -> addto(Qc[1],d("1e-5"));addto(Qc[0],d("-1e-5"));collar_check(); (exit 2)
Rejected guards, collar_check(); -> addto(Dc[1],d("1e-4"));collar_check(); (exit 2)
128 bits. Checked 83 direct imports with nm -u, ['libflint.24.0.dylib', 'libSystem.B.dylib'] with otool -L. Zero direct libm.
FLINT one thread. 70 radial panels, Gauss 212/128/88.
Local majorant < 73. Tail compression < .58.
Energy box 1 of 7. Transport residuals and growth tests passed.
Energy box 2 of 7. Transport residuals and growth tests passed.
Energy box 3 of 7. Transport residuals and growth tests passed.
Energy box 4 of 7. Transport residuals and growth tests passed.
Energy box 5 of 7. Transport residuals and growth tests passed.
Energy box 6 of 7. Transport residuals and growth tests passed.
Energy box 7 of 7. Transport residuals and growth tests passed.
Squared model mode mismatch < 1e-21. Squared model field defect < .00036.
Model compression < .70, off-block sum of squares < .00385.
With the analytic transfers: column errors < .006, Re A2 >= .22 I.
Unit-source primal residual at rational field < .060. Center distance < .020.
Full X error to cheb84 < .300. Margin to .350 exceeds .050.
FLINT threads = 1. Outward Arb bounds and signed 2^-40 geometry.
Mass (34.09,35.47), norm(bare) (1.23,1.32), max trace norm < .261.
Signed twist (18.60,20.92) overlaps endpoint (19.73,19.75).
Direct cosine transform overlaps the derivative form at a=0 and a=1 panels.
Trial norm (2.85669,2.85670). Trial G (2.08,2.47), D5 (-.042,-.029).
The established full field estimate implies the local .35 disk bound.
Unit G (1.19,3.72), D5 (-.108,-.0012), |D9| < 6.1e-7.
Upper moments F < .174, H < .00917, J < .000520.
Drive factor (.3012,.3015). Physical G (.1085302,.3378723), D5 (-.0008846904,-.0000099602), |D9| < 4.6e-10.
Rejected defects: reverse or double twist, reverse or double transform.
Rejected sign controls: flip bare, drop imaginary, drop field, modulus, error .40.
Computed integrated signed twist with minus sign in [18605510,20911096] / 1000000
Computed norm of trial in [285669672,285669673] / 100000000
Computed trial D5 in unit source in [-4170696,-2955773] / 100000000
Computed D5 in unit source at .35 in [-10717839,-120950] / 100000000
Computed D5 in unit source at .40 in [-12041913,287997] / 100000000
Computed drive factor in [30124179,30141928] / 100000000
Computed physical G at .35 in [1085302,3378723] / 10000000
Computed physical D5 at .35 in [-8846904,-99602] / 10000000000
Computed physical majorant for abs(D9) in [45293,45454] / 100000000000000
Passed 128 bits in 609.1 s
192 bits. Checked 83 direct imports with nm -u, ['libflint.24.0.dylib', 'libSystem.B.dylib'] with otool -L. Zero direct libm.
Passed 192 bits in 939.0 s
Identical cap bytes at both precisions.
PASS fresh build first, zero final warnings, PDF byte comparison
PASS fresh build second, zero final warnings, PDF byte comparison
PASS verify/INPUTS.sha256 432
PASS input closure, 16B file bytes, v1 outward endpoints and campaign contract
PASS PACKAGE.sha256 35
PASS unfiled local receipt, pending review, 34 evidence hashes
PASS serial offline replay
Sun Dec 20 05:42:00 UTC 2026
```

</details>

<details>
<summary>Direct imports and libraries for both production binaries</summary>

The two independent symbol and library listings agreed after removal of each temporary executable name. The first 83 lines below are the undefined symbols. The final two are the direct library dependencies.

```text
___chkstk_darwin
___divti3
___stack_chk_fail
___stack_chk_guard
___stderrp
___stdoutp
___udivti3
__arb_vec_clear
__arb_vec_init
__arb_vec_set
__arb_vec_zero
__fmpz_clear_mpz
_arb_abs
_arb_add
_arb_add_error
_arb_add_error_2exp_si
_arb_addmul
_arb_atan
_arb_const_pi
_arb_contains_zero
_arb_cos_pi
_arb_div
_arb_dot
_arb_ge
_arb_get_lbound_arf
_arb_get_ubound_arf
_arb_gt
_arb_hypgeom_legendre_p_ui_root
_arb_intersection
_arb_is_finite
_arb_is_negative
_arb_is_nonnegative
_arb_is_nonpositive
_arb_is_positive
_arb_le
_arb_log
_arb_lt
_arb_mat_approx_solve
_arb_mat_clear
_arb_mat_init
_arb_max
_arb_min
_arb_mul
_arb_mul_2exp_si
_arb_mul_si
_arb_neg
_arb_nonnegative_part
_arb_overlaps
_arb_pow_ui
_arb_printn
_arb_set
_arb_set_si
_arb_set_str
_arb_sin_pi
_arb_sqrt
_arb_sqrtpos
_arb_sub
_arb_submul
_arb_union
_arb_zero
_arf_clear
_arf_cmpabs_2exp_si
_arf_equal
_arf_get_si
_arf_set
_bzero
_exit
_fclose
_fflush
_flint_calloc
_flint_cleanup
_flint_free
_flint_get_num_threads
_flint_set_num_threads
_fmpz_equal
_fopen
_fprintf
_fscanf
_memcpy
_printf
_putchar
_puts
_setbuf
	/opt/homebrew/opt/flint/lib/libflint.24.0.dylib (compatibility version 24.0.0, current version 24.0.0)
	/usr/lib/libSystem.B.dylib (compatibility version 1.0.0, current version 1356.0.0)
```

</details>
