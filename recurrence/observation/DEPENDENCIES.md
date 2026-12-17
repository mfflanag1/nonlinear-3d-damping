# Proof dependencies and audit reconciliation

[Results](STATUS.md) · [Review guide](HANDOFF.md) · [Author checks](verify/AUDIT.md)

## Which statements stand alone

[Main paper](paper/main.tex) §§1–3 derive the two-measure inverse directly from the polytrope equation. Theorem 4 in §4 takes (8) as an assumption on true paths. Its implication uses only the inverse, Fourier analysis and compactness. The following paragraph explaining how to obtain (8) for prescribed small force errors on a regular chart uses the Window and Relay inputs below.

[Confinement](paper/confinement.tex) proves Theorem 1, Corollary 2 and Lemma 3 directly. Its assumption is a classical spherical solution and the measured bounds there. It needs neither a rate from initial smallness nor a presumed limiting equilibrium. The shell proof develops the signed smoothing argument of [Force relaxation and linear growth of phase variation](../winding/paper/main.tex), Lemma 8. All steps needed here, including those with a frozen spatial snapshot, are included. The last application starts at the delayed stop of Main Theorem 5. It inherits that theorem's inputs, including the support estimate and incoming comparison. The earlier winding manuscript and historical audit paths are local context outside the portable packet.

## Inputs to the nonlinear application

The four input sources and PDFs are unmodified local copies. Claims in main §5 are contingent on the named analytic estimates. The prior conclusion about the size of the delayed signal is never an input.

| Manuscript | Required content |
| --- | --- |
| [Physical echo](inputs/physical_echo.pdf) · [source](inputs/physical_echo.tex) | §2 for divided differences of the radial period and frequency derivatives on the negative energy disk. Appendices A–B for continuation, bounded speed, stability, static positivity, the orbit estimates and time integrability of the response kernel. |
| [Relay](inputs/relay.pdf) · [source](inputs/relay.tex) | §§2–3 for the energy metric, causal inverse, high-band approximation, polynomial flow derivatives, fixed-radius frequency variation, Gevrey mixing and Lemma 3. The time weights and Lemmas 4–6 prepare the background and incoming wave. This includes (14)–(22), the low angular momentum improvement after (21) and the use of (22) in the incoming comparison. The local rigid comparison (35) can also be replaced by Lemma 3 of the confinement paper here. |
| [Window](inputs/window.pdf) · [source](inputs/window.tex) | Theorem 2 and Lemma 3 for actual work, free harmonics, fixed-input derivatives and the dyadic bounds. §8 for the incoming limit, using separate waves with the incoming band sufficiently high. §9 Proposition 7 for the first support stop and the larger disk for the observation argument. We do not use its endpoint analytic continuation. |
| [Precursor](inputs/precursor.pdf) · [source](inputs/precursor.tex) | §2 Lemma 2 for converting the actual force bound into Fourier smallness for the transported winding. §3 for (12)–(21), the short levels, the change of variables giving (25), and the ordered-pair cancellation in (26). The new Lemma 6 gives the stronger quantitative estimate. Main (24) rederives the one-mode version of Precursor (28). The prior separated-turn inverse, sequence of narrowing bumps, and all-orders model are unnecessary here. |

The Fourier kernel in the new main paper is \(e^{-i\lambda t}\). Relay uses the opposite sign, so the argument of its high-band symbol changes sign. Both signs obey the same norm bound. The selected waves are real. We use \(\ell=|x\times v|^2\), \(x\) as orbital frequency on the chart, phase volume \(4\pi^2\,dx\,d\ell\,d\phi/(x|\Omega_E|)\), and the factor \(\sqrt{4\pi}\) between the radial force norm and the spatial vector norm. No apsidal-angle hypothesis, spectral exclusion or computer-assisted proof is used.

## Existing independent audit of three inputs

[Report in the project](../independent_audit_echo_relay_window_20261215/REVIEW.md), 15 December 2026, SHA-256 `73d755803a68bae7673f4b89b7ae3e859fbebe0e14f52832cfdebe014873f128`. The audited Window archive has SHA-256 `5b89fb2d05fa1d13b1e262f95f40ac31d320f01826d99e6173ee80d8187bfd15`. The audit found no false statement or major gap in its scope. It checked some underlying estimates at the level of structure only. The three sources here match the audited versions. Neither Precursor nor either new manuscript is covered by this audit.

1. **F1** concerns an optional symmetry argument in Relay, lines 1750–1766. At fixed nonzero position a half turn of velocity around the radial axis preserves a spherical law, even when the radial speed distribution is asymmetric. It reverses the angular momentum vector. Full velocity reversal can change the law. We provide a [separate patch](notes/relay-symmetry.diff), tested on a scratch copy. No theorem uses that optional paragraph.
2. **F2** is addressed in the table above. The preparation and collision estimates include (16)–(18) and (22) as well.
3. **F3** gives two correct exponents for the Window overlap calculation. At \(\xi=1/1000\), the relaxed slow error gives \(-1/60+5\xi/2=-85/6000\). Keeping \(2\xi/3\) in the slow error improves the final exponent by \(2\xi/3\) to \(-89/6000\). Both are below \(-4\xi\).
4. **F4** means the numerical band slopes and the slow divergence for integrability exponents near two have no certification role.
5. **F5** applies equally to the new delayed lower bound. Each delay requires new initial data. The separate all-time work theorem is an implication for one trajectory and does not prove the force hypothesis.

Open checks include the analytic sublevel bound and counting behind Relay (osc) and (HS), mixing, time-weight estimates, the last block sum of Lemma 6, the flow derivatives, the two-passage area estimate and velocity averaging in Window, and the compactness, continuation and kernel estimates of Physical echo. These remain proof dependencies. The audit's own nine scripts and its 259 checks do not verify the current drafts.

## Context and reproduction

[Hadžić and Schrecker](https://arxiv.org/abs/2505.14856) study quantitative linear gravitational relaxation with a central point mass. [Hadžić, Rein and Straub](https://arxiv.org/abs/2102.11672) study linear oscillations. Neither supplies the nonlinear conclusions here. No priority inference is drawn.

The local test environment uses Python 3.10.14, NumPy 2.2.6 and SciPy 1.15.3. The shell runner uses shasum, cmp, patch, pdfLaTeX, Latin Modern, AMS packages, microtype, geometry, mathtools, mathrsfs, xcolor, fancyhdr, hyperref and pdftotext. Numerical formatting and extracted text may vary across versions. The runner is sequential and keeps scratch work in a fresh adjacent directory. No remote access is needed.
