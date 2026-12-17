# Proof inputs and reproducibility

[Main paper](paper/main.pdf) · [Status](STATUS.md) · [Verification notes](verify/AUDIT.md)

The input archive is the local passage balance review packet with SHA-256
`fee876e6bc59b9b2e28dcd147a9c6191487bed77a363c39c83161bc18ab0c926`.
It is separate from the present package. The two included input PDFs, the corresponding sources and the two shared numerical modules are unchanged copies.

| Result | Proof inputs |
|---|---|
| Lemmas 2–4 | The signed reading law and the properties of the individual readings, (50), (53) and (54) in [What a stellar energy record requires](inputs/balance.pdf), with their earlier inputs. See [source](inputs/balance.tex). The new argument repeats the sliding comparison for every starting offset. Appendix A proves (8) in the fixed stellar potential using the method of §§3–5 of [Repeated central passages](inputs/passages.pdf), also included as [source](inputs/passages.tex). The estimate is over the momentum band. There is no pointwise-in-momentum maximal path assertion. |
| Theorems 1, 5 and 7, Lemma 6 | The common signed input, stellar chart, averaging and absolute path estimates. The nonperiodic angular carrier is handled on the lifted real line before angular Parseval. |
| Theorem 8 | Its signed part uses the sliding observation, contact selection and invariant volume. Its grid estimates use (8). The other conclusions also use the Fourier and scalar arguments. |
| Theorem 9 | A prescribed classical mass and current with actual Newton probes, independent of any crossing assumption. The construction uses stellar geometry and area preservation. It is a counterexample to excluding both unsigned tests under the stated weaker field hypotheses. It is outside the Vlasov source class in the question. |
| Theorems 10 and 11 | For the lower bounds, the signed and grid parts of Theorem 8, clipping with restored cancellation, Plancherel, volume transport, bounded height and the positive compact operator spectral theorem. The upper estimates for the example use the calendar of Theorem 9 and free residence. |
| Lemma 12 and Theorem 13 | Lemma 12 is an independent matrix inequality proved in §9. Theorem 13 uses the fifth moment of Theorem 11, trace bounds, a scale maximum, the matrix inequality and time translation after zero extension. Neither the pulse construction nor the scalar or Fourier necessary conditions enter this path. |

Appendix A includes the fixed-frequency oscillatory kernel, its energy derivative, the short and long dyadic estimates, and the last pathwise maximum. It does not require the potential fitting, smallness conventions or delayed launch in the earlier papers. The only role of the initial datum here is through the stated guard, transport and height assumptions. No spectral exclusion, computed eigenvalue bound or apsidal-angle hypothesis is used.

The independent review of the input packet has a different hash target and scope. It cannot certify the new manuscript or Appendix A. No external-model output is used as proof. There is no priority or submission claim.

## Local check

Run `sh verify/reproduce.sh` in the package root. It verifies both internal lists before and after, runs eight diagnostics, compares exact logs and builds all three papers in isolation. The final TeX log for each must be free of warnings, overfull or underfull boxes and missing characters. Each rebuilt PDF is compared with the shipped copy by layout-preserving text extraction.

The script uses a POSIX shell, shasum, grep, cmp, pdflatex, standard AMS and Latin Modern packages, geometry, mathtools, mathrsfs, microtype, xcolor, fancyhdr, hyperref, pdftotext, NumPy and SciPy. The default interpreter is /Users/maxf/miniforge3/bin/python3. Set RETURN_CORRELATION_PYTHON to select a different installation. Last-digit differences in frequency quadrature and PDF extraction may be version-sensitive. All runs are serial, single-threaded with bytecode disabled and reduced scheduling priority. Scratch is a fresh directory under the adjacent work/return_correlation tree. No network, repository update or publication step is involved.
