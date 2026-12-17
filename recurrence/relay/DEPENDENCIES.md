# Inputs to the argument

[Main paper](paper/main.pdf) · [Scope](STATUS.md) · [Checks](verify/AUDIT.md)

## Mathematical inputs

The [companion paper](inputs/physical_echo.pdf) and [source](inputs/physical_echo.tex) are byte-identical copies of the local physical_echo manuscript at packaging. Only the following parts are used.

| Passage | Required conclusion |
|---|---|
| §2 | Spherical coordinates, period formula, strict decrease of frequency in the squared turns, and a regular patch with nonzero energy twist |
| Appendix A | Strict static inequality with constant \(3/4\), spherical classical continuation and speed control, and uniform small-data stability in relative convex energy |
| Appendix B | The causal stellar kernel is integrable in operator norm. Proposition 8 also uses the weighted time-square estimate in Hilbert–Schmidt norm with exponent \(s>1/2\) established in the proof. |

The bounds use the fixed star. The two-transfer argument is separate from the companion's nonlinear echo and energy-saturation results. In particular it does not require a uniform upper half-plane inverse, an apsidal monotonicity conjecture, a quantitative high-frequency cutoff, or an external computer-assisted bound. A flaw in one of the listed mathematical inputs could affect this packet. Their inclusion is for inspection.

The only external literature reference in the main paper, [Bedrossian on nonlinear echoes](https://arxiv.org/abs/1605.06841), gives context for the homogeneous echo mechanism. Its damping or instability conclusions are not invoked. Standard compactness, characteristic equations, Fourier analysis, interpolation, ordinary differential equations and the uniform boundedness principle are used. No priority claim is made.

## Reproduction inputs

The verification programs star.py, osc.py and orb.py are unmodified orbit helpers from the companion directory. The seven diagnostics are local to this packet. They require NumPy and SciPy. The numerical examples use selected values of the parameters and test specific mechanisms. No code proves a uniform constant or resolves the dynamics of a single permanently confined star.

The shell runner uses one thread, niceness 10, Python with bytecode disabled, pdfLaTeX with the AMS packages, Latin Modern, mathrsfs, xcolor, fancyhdr, hyperref and microtype, and pdftotext. Versions of the numerical libraries and TeX distribution may affect exact log or PDF text comparisons. The shipped runner only reads the packet. Its temporary directories are created under the adjacent work tree.
