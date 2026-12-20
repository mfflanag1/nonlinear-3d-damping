# A complete cover for nonradial modes

**Result.** All 40 native C++ geometry scans cover the closed occupied orbit domain in the two Lane-Emden stars. Every required positive frequency is covered. A separate C verifier checks both 160-bit and 224-bit exports against an independent 128-bit Arb profile. No strip, extreme corner or spectral endpoint is missing.

## What was counted

The table counts retained boxes once per configuration and star at one input precision. Side lengths are in units of 1/4096. Panel counts refer to the turning and polar angles, respectively.

| ID | CAP calculation | Sides | Panels | k = 3/2 | k = 2 |
| --- | --- | --- | --- | --- | --- |
| A | Dipole first static, kinetic | 32 x 32 | 512, 32 | 221,827 | 401,878 |
| B | Dipole signed moment | 64 x 32 | 512, 32 | 111,135 | 201,242 |
| C | Dipole second static, far | 64 x 64 | 512, 32 | 55,634 | 100,695 |
| D | Dipole tail | 64 x 64 | 128, 32 | 55,634 | 100,695 |
| E | Quadrupole tail, cone | 64 x 64 | 128, 32 | 55,634 | 100,695 |
| F | Quadrupole ordinary | 64 x 32 | 256, 32 | 111,135 | 201,242 |
| G | Quadrupole far | 64 x 64 | 256, 32 | 55,634 | 100,695 |
| H | Quadrupole slow | 64 x 64 | 256, 128 | 55,634 | 100,695 |
| I | Large-degree constants | 64 x 64 | 128, 64 | 55,634 | 100,695 |
| J | All degrees from three | 32 x 32 | 256, 256 | 221,827 | 401,878 |
| Sum | Ten configurations | | | 999,728 | 1,810,410 |

**Counting correction.** Release 35, VERIFICATION_REPORT.md lines 241 and 337, gives 1,259,728 for the first star and 3,070,138 overall. Adding the twenty scan headers and checking scan_run.log gives 999,728 and 2,810,138. The printed total exceeds the retained population by 260,000. Every individual scan agrees with the independent cut. The correction concerns scan counts only. Separate witness tests are unchanged.

Across both precisions this gives **13,124 strips and 5,620,276 configured boxes**. A configuration used by two programs contributes once to this count. Each program export is checked separately. The three distinct geometric layouts contain 388,596 and 703,815 boxes per star.

## Scope of the certificate

**All rows are observed.** Forty timestamped, SHA-256-pinned runs of the Release 35 scan used the original geometry headers. They record every retained strip, including A, B, C, F, G and H. These are new runs. The proof concerns set coverage. It does not authenticate past executions, recheck the response estimates or establish nonlinear damping. Rung 7 remains open.

The per-run logs and their manifest are in results/native. The verifier compares all 13,124 final upper energy bounds and 12,792 first negative bounds with the pinned binary64 arithmetic. The independent Arb test proves the cut on each side of the boundary.

<!-- page -->

# From the phase domain to a finite test

## The curved boundary and the action extrema

The three papers take h = -E, lambda = L squared, X = a squared, B = b squared and W(s) = -2s y(sqrt(s)). They prescribe p = k + 3/2 with k = 3/2 or 2. The profile solves y'' + 2y'/r = -y_+^p with y(0) = 1 and y'(0) = 0. R is its first zero and W'(C squared) = 0. Every orbit lies in the closed set

    0 <= a <= C,    a <= b <= R,    W[X,B] <= 0,    h = -W[X,B]/2.

The bracket is the secant, with derivative on the diagonal. Integrating the profile equation gives A = -y'/r > 0 and W'' = (A + y_+^p)/2 > 0. The secant is strictly increasing in either node by its integral representation. At fixed h the largest lambda is the maximum of -W(s) - 2hs. Its maximizer is a double root, hence on the covered diagonal. The global angular-momentum maximum occurs at h = 0, a = b = C and lambda = -W(C squared). This is the J_max corner in angular-momentum coordinates. If J denotes radial action, its integral of the positive square root of 2(y-h)-lambda/r squared instead attains its maximum at (a,b) = (0,R). Both corners and the origin are checked.

## Independent 128-bit profile

For complex radius of modulus at most 1/2, the map y to 1 minus the integral of r squared times (t - t squared) y(rt)^p from t = 0 to 1 preserves the ball of radius 1/4 around one in the analytic sup norm. The displacement is at most (5/4)^4 / 24 and the Lipschitz constant at most 4(5/4)^3 / 24. Use the branch positive on the real axis. The solution is even by uniqueness. At real r <= 1/8 the Cauchy remainder in y and (ry)' after degree 32 in r squared is at most

    (5/4) sum over j >= 33 of (2j+1) / 16^j  <  2^-123.

Beyond 1/8 put z = ry and v = z'. On a step d starting at r, before a first zero, v is between v0 - d(r+d)y0^p and v0. The corresponding tube z0 + [0,d] times this velocity range is required positive, preventing first exit. Coefficients follow from z'' = -r y^p, ry = z and y (y^p)' = p y^p y'. Degree 24 for z and degree 23 for v use the degree-25 z coefficient on the entire tube for both Lagrange remainders. A failed enclosure causes dyadic subdivision.

Bisection of W' = -y - v brackets C. When the tangent to z crosses zero within the next step, its zero bounds R above. After two validated interior steps, set d = -z/v. Up to the zero, v - d(r+d)y^p bounds the velocity below. The two lines enclose R.

| k | Certified C interval | Certified R interval | floor(128 C), floor(128 R) |
| --- | --- | --- | --- |
| 3/2 | (3.64958693635, 3.64958693636) | (6.89684861937, 6.89684861938) | 467, 882 |
| 2 | (4.87846046991, 4.87846046992) | (9.53580534424, 9.53580534425) | 624, 1220 |

<!-- page -->

# Binding the cover to the exports

## Source and ledger correspondence

The C reader parses the manuscript joins and checks the source conventions. The instrumented Release 35 driver calls each original Geom constructor and verifies the clipped bounds. After the scan it checks every retained cell index in order, recording each row's edges, population, final upper energy bound and first rejection or radius stop.

Each solver starts strip i at a = i times its step and b = a. Consecutive b panels have no skipped index. The sole early stop is h.h < 0 or reaching the surface limit. The archived R and C endpoints enclose the independent cuts strictly within the same 1/128 cells. Every W and W' knot used at a lower corner encloses the independent value. For distinct endpoints the lower slope is the maximum of the left derivative lower bound and the widened lower secant. The derivative is negative. The sign of the latter is the sign of

    W_lower(B) - W_upper(X).

Its magnitude and that of the diagonal derivative exceed 2^-45 in all trials. The exact positive denominator is in [2^-14,100]. The relative padding 2^-51 and binary64 rounding preserve the sign. Even allowing a factor two at each step, the positive lower secant after halving dominates the absolute padding 2^-280. This independently checks the logged decisions.

The verifier reads the observed rows and checks the closed b chain with each upper a edge clipped to b. Arb certifies that the final retained lower corner is occupied and the first omitted one is beyond R or has h < 0. Monotonicity excludes its entire suffix. Per precision, 6,396 strips stop by sign and 166 by radius. B and F include the narrow diagonal panels, 468 and 625 per star.

**Two cross-checks.** Original ledgers give row counts for D, E, I and J and totals for the other six. Since the stop depends only on the lower corner, J matches A, B and F take even rows of A, and the others halve those counts, rounding up. Both the archives and these identities agree with every applicable native record.

**Panels.** The source pins both axes to 0 and 1. The scans check knot order and the reader checks the underlying sine table. Consecutive turn and polar panels share knots. I uses 256 closed energy bins. J uses 512 floor-indexed bins with the final upper index clamped to 511. Both span [0,1].

## Combining the domains

Each solver block uses the same strips. Static trace tests select individual pericentres on whole frequency cells, with 882 or 1,220 interior shell indices and analytic treatment at the ends. They impose no additional action tiling.

The papers supply the estimates for inactive terms, harmonic sums, vacuum and tails. Coverage alone cannot validate those inequalities.

<!-- page -->

# Frequency seams and rejection tests

## Closed slabs and tails

Frequencies use ledger units. The exact comparison lattice has unit 10^-15 and represents every finite endpoint without rounding. It also resolves a single missing point by tracking inclusion at the current right edge. The only open origin permitted by the theorems is zero.

| Range or calculation | k = 3/2 | k = 2 |
| --- | --- | --- |
| Dipole joins before 9/16 | 250/2048, 288/1024 | 180/2048, 168/1024 |
| Mixed, static I, static II | 12 + 163 + 144 | 11 + 78 + 204 |
| Kinetic [9/16,2], far [2,24] | 368 + 260 | 368 + 260 |
| Finite dipole total, then [24,infinity) | 947 | 921 |
| Quadrupole joins | 3/16, 9/8, 2, 64 | 3/16, 9/8, 2, 64 |
| Quadrupole total, then [64,infinity) | 1,536 + 480 + 224 + 356 | 1,536 + 480 + 224 + 356 |

Two overlapping static cells yield to the dipole mixed estimate. The quadrupole slow and trace cells lie within ordinary cells. The auxiliary cone at omega/ell >= 54 joins the estimates for ell >= 524,288 with split 6/5. The high-degree theorem already covers every ell >= 3. Cone and high-degree seams use the pinned formulas and source loops.

Degree 3 uses 192 equal intervals to 3/4 and a tail. Each degree 4 to 10 uses 32 equal intervals to 2 and a tail. The uniform row starts at degree 11. The C verifier reads all fourteen order blocks and 424 finite-degree slope rows per star. Groups of four radial cells of width 1/512 cover the radius through 883 or 1,221 groups, including the partial final group. Exact FLINT integers check both sides of every join, the exterior test and the uniform comparison. The 892,096 finite radial intervals give 1,784,192 endpoint inequalities per input precision.

## Adversarial checks

| IDs | Mutation in extracted coverage data | Result |
| --- | --- | --- |
| 1, 2, 3 | Delete an interior, axis or circular-maximum box | 3 rejected |
| 4, 5 | Shrink one b edge by 10^-12 or omit the first far slab | 2 rejected |
| 6, 7 | Shift a slab by 10^-15 with overlap or drop the radial maximum | 2 rejected |
| 8, 9 | Lose only frequency 24 or duplicate a box in place of another | 2 rejected |
| 10, 11 | Drop the degree 3 tail or move the cone start by 10^-15 | 2 rejected |
| 12 to 14 | Remove a terminal strip, an interior box or a row end | 3 rejected |

Run **sh verify/reproduce.sh --with-inputs** to check all records, rejections, four integer assemblies and this report. Nine additional audit probes and five source mutations are rejected. Input errors and conservative rejections are distinguished from proven holes in verify/AUDIT.md.
