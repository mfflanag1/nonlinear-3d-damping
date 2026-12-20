# A complete cover for nonradial modes

**Result.** The ten nonradial configurations cover the full occupied orbit domain and every required positive frequency in both Lane-Emden models. The test includes the closure of the orbit domain, checks every spectral junction, and finds zero gaps. It repeats the checks on the 160-bit and 224-bit CAP exports using a new, serial, native C verifier at 128-bit Arb precision.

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

This is a proof of set coverage for the pinned source algorithms and ledgers. Some archives retain strip counts, others only totals. For the latter, reconstructing the original stopping predicate is essential. An aggregate archive cannot authenticate a historical per-box execution trace. The test does not reevaluate every interior bound, reprove the response estimates or certify any nonlinear conclusion.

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

The native reader uses the local TeX definitions and parses rational joins in the theorem tables. Fixed text guards enforce the stated orbit and degree conventions. The manifest pins the entire sources. These are explicit checks against a particular edition. The mathematical interpretation and the reduction from the source loops below are part of the proof.

Each solver starts strip i at a = i times its step and b = a. Consecutive b panels have no skipped index. The sole early stop is h.h < 0 or reaching the surface limit. The archived R and C endpoints enclose the independent cuts strictly within the same 1/128 cells. Every W and W' knot used at a lower corner encloses the independent value. For distinct endpoints the lower slope is the maximum of the left derivative lower bound and the widened lower secant. The derivative is negative. The sign of the latter is the sign of

    W_lower(B) - W_upper(X).

The computed difference has magnitude above 2^-45 in every trial, as does the diagonal derivative. The positive dyadic denominator lies in [2^-14,100]. Even allowing a factor two loss at each of the few padded operations, the positive lower secant and its final halving stay far above the absolute padding 2^-280. The relative padding 2^-51 and binary64 rounding preserve the sign. Thus the comparison reconstructs the actual stopping decision without evaluating the angular integrals.

For every retained b interval the upper a endpoint reaches the smaller of the strip end and the upper b endpoint. The verifier scans the full closed b chain and proves that the first omitted lower corner lies strictly beyond R or has h < 0. Monotonicity excludes its entire suffix. The last retained corner must have h > 0. At each precision 6,396 strips stop by sign and 166 by radius. The two narrow diagonal panels in B and F are both included where present, giving 468 and 625 diagonal panels. The turn and polar subdivisions join exactly, including the axes. The 256 and 512 energy bins in I and J span [0,1].

**Archive evidence.** D, E, I and J store per-strip populations, all matched directly. A, B, C, F, G and H supply totals checked against the reconstructed rows. B repeats its total at every mixed band. F also supplies diagonal counts. The strip certificate uses one row per strip with the exact sides, stop reason and extreme corner flag.

## Combining the domains

The same strip list is used throughout each solver block. Scalar or analytic estimates may replace a box contribution where their hypotheses apply. Trace programs select additional constraints at individual pericentres. Their static test covers whole frequency cells and uses 882 or 1,220 interior shell indices with analytic treatment of the two ends. They impose no further tiling condition on the action variables.

The domain check relies on the papers' justifications for dropping inactive terms, summing the remaining harmonics, handling the vacuum and extending tail estimates. A defect in those inequalities would require a separate mathematical or arithmetic review.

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

In the dipole first static block the mixed estimate takes precedence over two overlapping cells in each star. In the quadrupole the slow and trace cells each fit inside a full ordinary cell. The cone at omega/ell >= 54 for ell >= 3 joins the separate ell >= 524,288 estimates at 54, with their internal split at 6/5.

Degree 3 uses 192 equal intervals to 3/4 and a tail. Each degree 4 to 10 uses 32 equal intervals to 2 and a tail. The uniform row starts at degree 11. The C verifier reads all fourteen order blocks and 424 finite-degree slope rows per star. Groups of four radial cells of width 1/512 cover the radius through 883 or 1,221 groups, including the partial final group. Exact FLINT integers check both sides of every join, the exterior test and the uniform comparison. The 892,096 finite radial intervals give 1,784,192 endpoint inequalities per input precision.

## Adversarial checks

| IDs | Mutation in extracted coverage data | Result |
| --- | --- | --- |
| 1, 2, 3 | Delete an interior, axis or circular-maximum box | 3 rejected |
| 4, 5 | Shrink one b edge by 10^-12 or omit the first far slab | 2 rejected |
| 6, 7 | Shift a slab by 10^-15 with overlap or drop the radial maximum | 2 rejected |
| 8, 9 | Lose only frequency 24 or duplicate a box in place of another | 2 rejected |
| 10, 11 | Drop the degree 3 tail or move the cone start by 10^-15 | 2 rejected |

Run **sh verify/reproduce.sh --with-inputs** from this package. The replay requires clean acceptance and eleven specific rejections, compares the strip and test logs, runs the four archived exact integer checks and rebuilds this report. See LEMMA_TO_CODE_MAP.md for the proof map and verify/AUDIT.md for reproduction details.
