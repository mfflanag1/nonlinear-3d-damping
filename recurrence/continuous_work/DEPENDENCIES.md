# Proof inputs and reproducibility

The primary file is [paper/main.tex](paper/main.tex). Its statements assume classical solutions and the indicated force information. No global existence theorem for a separately specified class of initial data is used to construct solutions. The stationary example is explicit. All numerical checks are diagnostics.

## Prior work used

The estimates in §§3–5 develop the method of [Can one star keep producing the same central pulse?](inputs/pulses.pdf), included with its [source](inputs/pulses.tex). The paper supplies the derivations needed here, including the operator on a radial turn, the bisection, and the signed exterior integration. The predecessor's displacement estimate alone has momentum and speed cutoff losses that would affect the present series. The new proof rescales the energy, integrates to zero squared angular momentum, counts first and repeated visits separately and changes the summation order. The pulse examples using jumps in that paper are outside the solution class of this one.

The source of these two files is the local signed_cycles packet. Its review archive has SHA-256 `e69bf07ca23c5a34dfd3537211d5fe1da7094c1415eb5398a98aaf7ccd8135a4`. The two input file hashes are

- `71c810eefcc515f1c31193fc1dcce6d2e266a57f95e8c8d0377b732178516a0a` for pulses.tex
- `7c83fa90c5332f7be93629ffc5dbf5ab1249d9606d4e15ecb3231f1cf5b15c81` for pulses.pdf

The included predecessor contains its own references to earlier companions. Its nested references supply no additional premise in the present proofs. The reference solution is the usual compact Lane–Emden polytrope. We use classical phase volume preservation, spherical Poisson and elementary real and Fourier analysis. No spectral exclusion, computer-assisted premise, external model verdict or regularity assumption for an unspecified moving free boundary is used. There is no statement about priority.

## Verification inputs

The low-priority Python tools use NumPy and SciPy. The module [star.py](verify/star.py) comes unchanged from the same predecessor, SHA-256 `84786fe0c10e66cc4023b9cde2cec2836bc3827df6aec2917c4040704ddf5ea4`. It integrates the Lane–Emden initial value problem in central enthalpy units. The diagnostics share that solver. They do not constitute an independent mathematical audit.

Run `sh verify/reproduce.sh` in the packet directory. The default interpreter is `/Users/maxf/miniforge3/bin/python3`. The environment variable `CONTINUOUS_WORK_PYTHON` selects a different interpreter on another machine. The build uses pdfLaTeX, pdftotext, shasum, cmp and standard shell utilities. Floating point logs and PDF layout text can depend on the software versions. Each run uses a newly created scratch directory. Only the input files listed above, the main source, and the shipped checks and logs are needed.
