# Twist of the stellar frequency map for isotropic Lane–Emden equilibria

**Review preprint · v0.1.0-rc.1 · 13 December 2026**

[Read the 15-page paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Referee guide](REVIEW.md) · [Check results](verify/)

For gravitational Vlasov–Poisson with a compact isotropic polytrope and no central point mass, do the radial and azimuthal orbital frequencies distinguish every occupied orbit up to orientation and phase? The proposed proof gives a single global chart on the closed energy and angular momentum domain for every fixed kinetic index $1<k<7/2$.

The radial period increases with energy at fixed angular momentum. The apsidal angle increases with angular momentum at fixed energy. The period itself can change its angular momentum monotonicity. Strict concavity along the circular boundary controls the real-frequency response in large spherical degrees.

This is a research draft for specialist scrutiny. The constants depend on the star. No effective degree cutoff, low-degree spectral classification, or nonlinear initial-value damping theorem is claimed.

## Reading paths

| Question | Where to start |
| --- | --- |
| Global geometry and the two derivative signs | Theorem 1 and Figure 1, then Sections 2–5 |
| Why the period changes monotonicity for $5/2\le k<7/2$ | Theorem 2 and Section 6 |
| Whether channel extrema can occur in the interior or accumulate at the boundary | Theorem 5, Section 7 |
| High-degree trace norm and real-axis regularity | Theorem 6, Section 8, using Theorem 1 |

The paper, embedded figure and diagnostics are self-contained within the release. No other repository files, machine-specific paths, external data or network access are needed to run the checks once the dependencies are installed.

## Reproduce

Use Python 3.10 with the versions in [requirements.txt](requirements.txt) for the reference numerical environment. For typesetting use pdfLaTeX with TikZ, Latin Modern, microtype and the usual AMS and LaTeX packages. A full TeX Live installation suffices. Exact comparison also uses Poppler's pdftotext. The runner checks SHA-256 via shasum or sha256sum, uses one numerical thread and leaves results in a fresh temporary directory.

```sh
# From the root of the extracted review package
nice -n 10 sh verify/reproduce.sh
```

Set PYTHON to choose another Python interpreter. With `--math` run only the ten diagnostics. With `--paper` run only the clean three-pass LaTeX build. With `--exact` run both and compare the logs byte for byte and the extracted PDF text to the shipped version. Small last-digit and typesetting differences are possible on other platforms. The reference environment used Python 3.10.14, TeX Live 2026 (pdfTeX 1.40.29) and Poppler 26.02.0.

The manuscript uses no numerical certificate. Script failures should be investigated independently of their implications for the proofs. The prerelease tag contains only the review tree. The SHA-256 manifest covers all its files except the manifest itself.
