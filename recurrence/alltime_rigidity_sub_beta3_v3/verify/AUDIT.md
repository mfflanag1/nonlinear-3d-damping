# Author checks · Paper 4B v3

19 December 2026 · Local analytic draft · Independent review pending · Rung 7 OPEN

The [v2 report](../../independent_audit_sub_beta3_v2_20261219/REVIEW_SUB_BETA3_V2.md) evaluated the manuscript with source SHA-256 starting `37bb344c`. The [responses](../STATUS.md) address its five local requests and two editorial comments. These checks do not give a new independent verdict. The [theorem](../paper/main.pdf#page=1) assumes uniform confinement and smallness in the specified gradient modulus in a separated exterior shell. General Dini gradients, bare \(C^1\), rigidity in a connected stellar interior and Rung 7 remain open.

## Focused checks

| Passage | Author check |
|---|---|
| Lemma 2 | Each fixed-pair difference quotient of the second derivative is continuous in \(C^2\). Its supremum is lower semicontinuous. This preserves the full ball under a \(C^2\) limit, as needed for Schauder. |
| Lemma 4 | For \(\eta=h/d\), the three increments use the same bound \(M_m=\varepsilon d\lVert B\rVert_\infty/\lvert m\rvert\). Only the phase term spends \(\lvert m\rvert^{1/4}\). The modulus comparison absorbs \(d\varpi(\eta)\). Neumann inversion gives norm at most two for either sign of the real part. |
| (4.13) | Integrate the derivative of the squared modulus from a point costing at most the band mean. Sum on the whole line before Cauchy–Schwarz. The derivative term costs \(O(T)\) in the squared bound by support in \([0,T]\). |
| Lemma 7 | Fix each history and every threshold in the cube. The suffix recursion retains a single interval per position. Uniformity in the preceding frequency permits the pointwise matrix majorant before the weighted square sum. For \(s=j\) this is the identity, and at \(s=0\) every edge is included. The cube measure has mass one even without a time multiplier. |
| (9.7) and projection | For \(y=\omega+R\exp(\mp\mathrm i\theta)\), the signed real part has magnitude \(\rho+R\sin\theta\). The Cauchy denominator is at least \(R-\rho\). Lemma 4 bounds the arc integrands uniformly at fixed width and sends them to zero away from the single angle \(\pi/2\). Only the lower semicircle encloses the pole. |

The diameter inequalities \(2-2\nu\le\kappa\le1+2\nu\) force the unique corner \(\kappa=3/2\) at \(\nu=1/4\). The two floor margins are \(1/5-9/50=1/50\) and \(9/50-1/6=1/75\). The uniform power \(220\) covers \(27+1+170+1=199\) per continued step. With \(AT=L^{-20000}\), retaining \(L^{-19000}\) leaves \(780\) powers. Constants in the embedding and modulus estimates can be very large. The proof is qualitative.

## Serial diagnostics

All five scripts use only the Python standard library. Replay compares each output with its stored log byte for byte.

| Script | Calculation | Rejected controls |
|---|---|---:|
| [ledger.py](ledger.py) | 65 rational checks, exact cutoff elimination, old quadratic identity and embedding tests. The 54 source anchors have separate deletion checks. | 27 budget changes and 2 invalid embeddings |
| [windows.py](windows.py) | 312 squared window comparisons, 15,552 marked products, chain rule by cubic differences, cancellation of both fold speeds and an even smoothing test. | 9 |
| [chain.py](chain.py) | At depth seven, 1,430 collected paths agree with independent Taylor coefficients of affine denominators. Also checks 64 resonant steps, 1,022 signed phase indices, the width residual and the jump. | 6 |
| [matrix.py](matrix.py) | 32 integer enclosures of operator norms of finite sections of (5.4). | 2 |
| [intervals.py](intervals.py) | 124 patterns of terminal restrictions on a four-point time grid. Checks the two possible initial bump orders and maximal pole counts through depth 256. | 3 |

The total of **49 mathematical controls** excludes the anchor and TeX warning tests. These are consistency checks on the displayed calculations. They do not establish the analytic estimates for solutions.

### Norm brackets

Section 5.2 proves the full bounds \(2R_N,3R_N\) by Schur and Hilbert–Schmidt estimates with \(R_N=1+2\sum_{j=1}^{2N}(1+j)^{-1}\). The [finite test](matrix.log) independently brackets the norms on indices \(-N,\ldots,N\) for \(N=8,16,32,64,128,256\) and the distinct choices of \(J\) among \(1,\lfloor\sqrt N\rfloor,N/4\).

For either positive matrix \(K\), integer square roots bound each entry of \(2^{36}K\) to less than two integer units. Simultaneous reflection of the indices permits applying both \(K\) and its transpose to even vectors by summing the paired columns. A positive even trial vector \(x\) therefore gives lower and upper bounds on the full component ratios \((K^\top Kx)_n/x_n\). Their minimum and maximum enclose \(\lVert K\rVert^2\), by positivity or by pairing with a nonnegative leading eigenvector. Iteration only chooses the trial vector. The brackets remain valid without assuming convergence. The two mutations square the conjugating weight ratio or drop the width from the second term. Each lower bound exceeds its corresponding target at \(N=256,\ J=1\).

### Interval check

For a restriction after \(s\) coefficients, summing directly over threshold choices must agree with counting the thresholds below every subsequent time. On the grid this count is the minimum of the remaining time indices. The [test](intervals.log) covers the initial multiplier and every restriction pattern through depth five. It rejects changing earlier intervals, restricting only one factor of the final pair and discarding a preceding restriction.

## Reproduction and scope of the checks

Run `sh verify/reproduce.sh --with-inputs` at the package root. The serial replay checks the [manifest](../PACKAGE.sha256) and [pending receipt](../milestone.json) before and after using a temporary directory below this package. The [85 inputs](INPUTS.sha256) comprise 62 files from the v2 inventory, all 22 files of the v2 package and its independent report. The input option checks each file twice. Plain replay skips the sibling files. Neither mode needs a network connection.

The [build record](build.log) binds both manuscript files, the toolchain, fixed epoch, three passes, 29 pages and all 73 numbered labels. Replay parses the new auxiliary file and compares it to that record. With inputs it also checks the exact same ordered label-number pairs in v2, source order in v1 and v2, and byte-for-byte equality of the two main statement environments with v2. It verifies 12 results, 61 equations, the references and 26 page anchors. Shell escape is disabled. Both converged passes and the final log must be free of warnings, bad boxes, errors and missing characters. Five synthetic warning patterns test detection. The rebuilt PDF must match the shipped bytes. Pages 1, 4, 7, 11, 18, 19, 27 and 29 were rendered and inspected in v3.

The PDF SHA-256 is `41305077bd1566b55263f5f42c466a514b0dadd07d5be34653bb82bc36bd899e`. The manifest covers all files except itself. The local, unfiled receipt covers the 20 files other than the manifest and receipt. No filing, submission or independent certification of v3 is implied.
