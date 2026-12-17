# Proof inputs and reproduction

## Mathematical dependencies

The new manuscript assumes an existing classical solution with the hypotheses of §1. It does not need a separate global existence theorem in order to construct a solution from an arbitrary perturbation. The comparison in §7 solves a system with a residual. No result here uses a spectral exclusion, a computer-assisted premise or an assertion uniform in the stellar index.

The [work predecessor](inputs/work.pdf) and [its source](inputs/work.tex) are copied unchanged from the continuous_work packet. Theorem 12 there is the input to (6), including the global speed bound, the radius growth estimate and the limiting assertion on positive squared angular momenta. The uniform speed bound in turn controls density, radial current and force derivatives. The present paper proves its local versions of the stellar chart and signed work estimates. The summability conditions on population statistics in the predecessor are not assumed.

The [pulse predecessor](inputs/pulses.pdf) and [its source](inputs/pulses.tex) are copied from signed_cycles. They explain the earlier comparison mechanisms. Section 7 of the present paper gives its own construction. No exact solution is inferred from joining solutions with changed phase laws. Numerical examples and velocity moments alone supply no premise for the exact-transport results.

| File or archive | SHA-256 |
| --- | --- |
| continuous-work-review.zip in the predecessor | `4730edb74c208b0890f89c501ea6877120074faefa99f854690143eb437c43f4` |
| signed-cycles-review.zip in the predecessor | `e69bf07ca23c5a34dfd3537211d5fe1da7094c1415eb5398a98aaf7ccd8135a4` |
| inputs/work.tex | `d66fd152bf3395920ebdbac0d807ae2a53956bad6f1d098f0252d94b9ca7621e` |
| inputs/work.pdf | `e12fbce05d72a03edfb71349f4a00a6432da8d7930db11e857aff4411edd9325` |
| inputs/pulses.tex | `71c810eefcc515f1c31193fc1dcce6d2e266a57f95e8c8d0377b732178516a0a` |
| inputs/pulses.pdf | `7c83fa90c5332f7be93629ffc5dbf5ab1249d9606d4e15ecb3231f1cf5b15c81` |
| verify/star.py | `84786fe0c10e66cc4023b9cde2cec2836bc3827df6aec2917c4040704ddf5ea4` |

## Software

The 12 new diagnostics use Python 3.10.14 with NumPy 2.2.6, SciPy 1.15.3, SymPy 1.14.0 and mpmath 1.3.0. The shared [stellar solver](verify/star.py) is unchanged in both predecessors. The numerical checks are not independent checks of that solver. The identifiers in the paper correspond to mathematical statements, not tests certified by software.

Run `sh verify/reproduce.sh` from the packet directory. Set `RADIAL_TRACE_PYTHON` to select an interpreter other than `/Users/maxf/miniforge3/bin/python3`. Other requirements are a POSIX shell, nice, shasum, cmp, mktemp, pdfLaTeX with the packages in the three sources and pdftotext. Each invocation creates a fresh directory below `../work/radial_trace/`. The script checks the package and test manifests before and after running. It compares logs byte for byte and compares extracted PDF text with layout retained. PDF metadata and timestamps need not agree. Other versions of the numerical libraries or TeX system can change the printed output.

The packet manifest pins the papers, local contract, explanations, audit notes and the test manifest. The test manifest pins all scripts, the stellar solver and diagnostic logs. The ZIP sidecar covers the complete review archive. The separate local receipt and its sidecar refer to the archive and are kept outside it.
