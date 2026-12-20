# Author checks and review scope

Independent review of this package remains pending. Release 42, the earlier gap and arc results, and the specified sections of v8 are explicit inputs. Their proofs and historical reviews are separate. No external model was used. The local milestone is unfiled.

## Replay contract

Use `sh verify/reproduce.sh --higher --with-inputs` in the package directory. The target is macOS with the Homebrew FLINT headers and library under /opt/homebrew, 64-bit long, Clang with signed 128-bit integers and arithmetic right shift, Python 3 and TeX Live with Latin Modern. The scripts create temporary files only in their package-local replay directory. No network is used. Python orchestrates compilation, byte checks and source mutations. All scientific kernels are in the native executable.

* [Input inventory](INPUTS.sha256) contains 397 unique files. It combines the package and upstream digest lists for Release 42, 16B, v1, v3 and v8 and pins those lists as well. Matching hashes establish identity only. The exact analytic uses are enumerated in Section 1 of the paper. The listed predecessors are read only.
* Each precision sets and checks one FLINT thread before the computation and checks it again at the end. The arc translation unit repeats the check. The compiler uses signed overflow traps and disables fast math. The allowlist in [native.py](native.py) inspects all direct undefined symbols with nm -u and direct dynamic libraries with otool -L. It allows FLINT and libSystem. Zero direct libm imports is a property of the executable. This check makes no claim about transitive library internals.
* The [archived stdout](caps.log) includes the integer outward endpoints, with thresholds checked on the actual balls. All bytes must agree at the two precisions. Internal rounded collocation polynomials and interval radii need not be identical.
* Two independent three-pass builds must stabilize the auxiliary file, emit no final warnings, missing characters or box diagnostics, and match the archived PDF byte for byte. The package digest covers non-hidden files other than the digest itself. Each evidence hash in the receipt is also checked.

## Falsification tests

Each test driver must succeed before mutation. A copy in scratch is recompiled for each change. A designated assertion and exit 2 are required. A compile failure or unrelated crash cannot count as success.

| Kernel | Mutation | Expected rejection |
|---|---|---|
| Tail | Double the velocity multiplier | local mass ceiling |
| Transfer | Use 0.12 in the division | final distance ceiling |
| Phase | Reverse the trial forcing | independently reconstructed pole residual |
| Phase | Replace 3 by 2 on the mixed derivative | independently reconstructed pole residual |
| Arc | Subtract the bare drive | signed interval |
| Arc | Enlarge the disk from 0.35 to 0.40 | signed interval |

The shortened transport control tests the actual pole solve and residual on nine spatial nodes. It only serves to refute wrong implementations. The positive proof uses the complete rules. The arc also checks signed twist, transform orientation and the effects of dropping field components.

## What needs mathematical review

The native checks validate finite inequalities. The analytic passage to the full continuum is in [the manuscript](../paper/main.pdf). In particular, the source replacement in Section 5, the divided-frequency comparison in Section 6, and the degree, fixed-point and continuation estimates in Section 7 require mathematical review. An approximate linear solve is never used as an enclosure. Rounding is allowed in selecting the trials and removed by independent residual tests. The final coercivity check combines real compression and complement estimates. There is no numerical extrapolation from the conditional signs of 16B. The replay neither proves radiation decay nor addresses Rung 7.
