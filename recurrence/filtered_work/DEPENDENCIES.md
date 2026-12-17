# Inputs to Nonlinear work in a stellar core

[Paper](paper/main.pdf) · [Author checks](verify/AUDIT.md) · [Scope](STATUS.md)

## Preserved manuscripts

The immediate input is the earlier review archive with SHA-256 `66d7c3540c1ec40558c604b88c63e7ccc0041bc46e533f693af72047f537611d`. It contains *Crossing a stellar energy barrier* and *Repeated central passages and confinement of a compact star*. Both are research manuscripts. Their [first source](inputs/flux.tex), [first PDF](inputs/flux.pdf), [second source](inputs/passages.tex) and [second PDF](inputs/passages.pdf) are included unchanged. Equations in this note without a manuscript name refer to the new paper.

| Claim | Inputs |
|---|---|
| Lemma 2, Theorem 3 | Stellar twist including the regular extension to the center from Proposition 7 of *Repeated central passages*. The estimates using orbital harmonics and successive bisection build on its Lemmas 4–5. The two-parameter versions, the short-length improvement, and the comparison of Poisson forces are argued in §§3–5. |
| Theorem 1 | Lemma 2, Theorem 3 and Lemma 4 here. The radial split for the linear stellar contribution is repeated from the proof of (54) in *Crossing*. No inference from actual crossing events is needed for the representation. |
| Theorem 5 | Theorem 1 and the estimates of §§3 and 5. The passage from (6) to (28) uses the free force budget provided by Theorem 3. |
| Theorem 6 | The estimates of §§3, 5 and 8 for signed or independently chosen observations. The incompatibility with a single solution uses the true motion bound of Lemma 2. |
| Theorem 7 | The block estimates of §§3–8. Only the assertion about the consequence for crossing uses the earlier Theorem 14 and (54) of *Crossing*, including that manuscript's dependencies on the passage counts, common spatial cells and scalar argument. The product bound (48) is a finite-window estimate. |
| Theorem 8 | Stellar chart and transport estimates in §§3–4, extended in §11 to \(AB\lesssim M\). The last step uses Duhamel's formula as in §7. The bound on the missing partial group uses the endpoint argument of §7. No independent-observation example or delayed estimate enters this result. |

No claim in the packet invokes a numerical sign certification, an apsidal angle hypothesis, an exclusion of embedded spectrum or a general global existence theorem. Classical existence on the intervals being used is assumed. Constants may depend on the fixed star and the fixed hypotheses.

## Reproduction requirements

Use a POSIX shell, shasum, cmp, grep, pdfLaTeX with standard AMS, geometry, mathtools, mathrsfs, Latin Modern, microtype, xcolor, fancyhdr and hyperref packages, and pdftotext. The verification interpreter defaults to /Users/maxf/miniforge3/bin/python3 with NumPy and SciPy. The numerical log and layout text comparisons can be version sensitive. The two helper modules for Lane–Emden stars and radial orbits are copies from the preceding verification packet. No remote service is used.
