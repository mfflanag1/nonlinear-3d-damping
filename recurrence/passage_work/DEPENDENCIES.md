# Scope and dependencies

[Results](STATUS.md) · [Paper](paper/main.pdf) · [Review guide](HANDOFF.md)

## New claims

The mathematical arguments in §§1–9 use the classical spherical Vlasov–Poisson equations, the radial Poisson formula, properties of the specified polytrope derived in the paper, and elementary analysis including Fourier Plancherel, Schur's test, the maximal inequality, weak compactness and Lipschitz flows. Classical existence on the time intervals in question is an assumption. The prescribed sources of §9 are explicitly outside the solution class. No spectral exclusion, apsidal precession premise, irrationality condition, numerical bound or computer-assisted proof enters §§1–9. Constants are per star.

The proof of Proposition 2 builds on the signed smoothing calculation in [Confinement](inputs/confinement.tex), the divided differences in [Physical echo](inputs/physical_echo.tex) and the angular decomposition and bisection comparison in [Window](inputs/window.tex). All estimates needed from these methods are derived in the new paper. Applying a regular-orbit estimate with its constant fixed as the inner turning radius vanishes would leave a gap. Lemmas 3–5 track that radius and the normalized slice measure. Theorem 8 uses only the exterior work argument, snapshot selection, a direct temporal smoothing estimate and the compactness argument there. It does not use the action-angle estimates. Proposition 7 is a free transport comparison.

## Earlier family used only in §10

The packet carries six unmodified pairs of PDF and TeX files from the prior Observation packet, archive SHA-256 `58134a6cce05df5154b3464dc7e01b823ad80601ac2c6dff13869d41f2a0d795`. Only §10 uses prior nonlinear conclusions.

| Earlier source | Role |
| --- | --- |
| [Observation](inputs/observation.pdf) · [TeX](inputs/observation.tex) | Theorem 5, (15) and the first delayed stop in its proof. Keep the irrational index, amplitude and delay order, and dependence of data on the delay. |
| [Confinement](inputs/confinement.pdf) · [TeX](inputs/confinement.tex) | Template, signed exterior work and the prior sufficient current condition. |
| [Window](inputs/window.pdf) · [TeX](inputs/window.tex) | Proposition 7 and the low-slice preparation in its application. Supplies the negative energy bound through the first delayed stop as used in Observation. |
| [Relay](inputs/relay.pdf) · [TeX](inputs/relay.tex) | Preparation and low angular momentum bound, including the estimates cited by Window after (21) of Relay. |
| [Precursor](inputs/precursor.pdf) · [TeX](inputs/precursor.tex) | Observation's moving transport and incoming comparison inputs, including the short block sums. |
| [Physical echo](inputs/physical_echo.pdf) · [TeX](inputs/physical_echo.tex) | Stellar geometry, continuation and stability inputs to the older preparations. |

The existing [input audit](../independent_audit_echo_relay_window_20261215/REVIEW.md), SHA-256 `73d755803a68bae7673f4b89b7ae3e859fbebe0e14f52832cfdebe014873f128`, concerns Physical echo, Relay and Window with the restrictions in that report. It gives no verdict on Precursor, Observation, the earlier Confinement paper or this paper. The [prior dependency note](../observation/DEPENDENCIES.md) and that report are local context outside this archive. The earlier optional [correction](notes/relay-symmetry.diff) changes a velocity-reversal argument to a rotation about the radial direction in a separate paragraph of Relay. It is tested only on a disposable copy. No result here uses that paragraph.

For context, the [linear damping problem with a central point mass](https://arxiv.org/abs/2505.14856) has different hypotheses. No external linear damping result supplies the nonlinear step in this packet. No priority claim is made.

## Reproduction

The reference environment has Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3 and mpmath 1.3.0. Rebuilding uses shasum, cmp, patch, pdfLaTeX, Latin Modern, AMS packages, geometry, mathtools, mathrsfs, microtype, xcolor, fancyhdr, hyperref and pdftotext. Numerical formatting and PDF extraction can depend on versions. The script uses no remote service.
