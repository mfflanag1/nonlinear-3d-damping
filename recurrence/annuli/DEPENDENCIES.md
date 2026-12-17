# Inputs

This manuscript gives the needed stellar orbit, frequency, transport and Poisson arguments. There is no project theorem in the dependency chain and no computer-assisted hypothesis. Standard tools include Fourier inversion and Plancherel, spherical harmonics, Sobolev inequalities, ODE comparison, the mean value property and divided differences.

* [Bohun, Bouchut and Crippa, Theorem 1.1 and (1.1)–(1.5)](https://cvgmt.sns.it/media/doc/paper/2591/vlasov-poisson.pdf) states the classical result of [Pfaffelmoser](https://doi.org/10.1016/0022-0396(92)90033-J) for compact nonnegative C¹ data. Use three dimensions, the gravitational sign, zero background and their distribution equal to 4π times ours. The paper's weak-solution results are not needed.

All field estimates require classical transport only through the observation. The global result supplies the usual setting. No priority claim is intended.

The earlier manuscript *Which force oscillations survive in a shrinking stellar core?*, Theorem 14 and Corollary 15, is cited for comparison only. The local PDF at recurrence/spectrum/paper/main.pdf has SHA-256 f2cff7d523d8ff389a2b3714f77505881e4ca8df3895b6b5c15072b0015cc8d1. The corrected orbital circle, true-path impulse weights and the use of dilated observations build on the preceding project. Four diagnostics (orbits, flights, restarts and dilation) are retained from that packet.

Numerical replay uses Python with NumPy, SciPy and mpmath. Use a SciPy with sph_harm_y and NumPy with trapezoid. TeX replay uses pdfLaTeX with Latin Modern, Poppler pdftotext, shasum and cmp. No network access is needed.
