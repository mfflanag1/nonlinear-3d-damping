# What this proof needs

[Paper](paper/main.pdf) · [Status](STATUS.md) · [Proof checks](verify/AUDIT.md) · [Reentry](HANDOFF.md)

## Bundled analytic inputs

The packet includes source and PDF for the three local manuscripts below. All six files were compared with the versions used to prepare this draft. These inputs remain subject to mathematical review. The claims in the new draft depend on the indicated parts. No previous independent verdict is assumed.

| Manuscript | Use |
|---|---|
| [Nonlinear gravitational echoes on the inverse amplitude time scale](inputs/physical_echo.pdf) · [source](inputs/physical_echo.tex) | §2 for geometry and divided differences of the radial period, including the larger negative disk in Lemma 2 here. Appendices A–B for continuation, speed, static positivity, stability and the integrable response kernel, also through the next two inputs. |
| [Unbounded linearized force along a rapidly settling star](inputs/relay.pdf) · [source](inputs/relay.tex) | §§2–3 for the negative-disk flow derivative estimate, fixed-radius frequency differentiation, high-band Volterra inverse and free mixing. Lemmas 4–6 for the winding background, terminal preparation, bounds (14)–(15), (19)–(21) and the low angular momentum improvement after (21). Equation (35) for the local comparison under rigid motions. |
| [Force amplification after an orbital echo in a compact star](inputs/window.pdf) · [source](inputs/window.tex) | Theorem 2 and Lemma 3 for restricted work, free band estimates (13)–(14) and their dyadic proof, (15) for the maximal-function bound. §7 for the analytic continuation argument on regular ovals. §8 for the normalized incoming profile, §9 Proposition 7 for the support estimate including the center. The lower bound between pulses in that paper is not a premise. |

The high-band proof uses both signs of frequency. The relay manuscript writes the Fourier transform with a positive exponent. In the new paper its symbol is evaluated with the frequency sign reversed. The uniform norm estimate and the positive real part used in (32) are invariant under this change. The volume \(4\pi^2dE\,d\ell\,d\theta/\Omega\) becomes \(J\,dx\,d\ell\,d\phi\). The factor \(\sqrt{4\pi}\) converts \(X\) to the spatial norm of the vector field.

The auxiliary terminal problem permits a fixed compact Gevrey wave for the background and a different one for the incoming signal. Its field subtraction is used in preparing the launch. Section 8 of the window manuscript treats convergence to the incoming profile before using its overlap with any outgoing test. For this application the wave has one angular harmonic \(p_*=n_*+m\), and its whole time band is high. A disjoint sum of bumps is used only in the action amplitude of the fixed background. Section 5 of the new draft verifies the Gevrey order at the accumulation point.

Proposition 3 uses the regular-chart estimates for prescribed radial fields. Lemma 2 and the use of earlier physical observations in (29) require the actual Poisson field. The stop for the final reading needs the low angular momentum bound in addition. There is no apsidal-angle monotonicity assumption, spectral exclusion or numerical certificate.

The [separate transport note](paper/transport.pdf) derives its estimates directly for smooth acceleration and for a finite list of impulses. It has no input from the stellar estimates. Its comparison of coordinates is a motivation for further work. Neither direction of mathematical dependence is assumed.

## Literature context

[Bedrossian on nonlinear echoes](https://arxiv.org/abs/1605.06841) examines echoes near homogeneous backgrounds on a torus. [Hadžić and Schrecker on quantitative gravitational relaxation](https://arxiv.org/abs/2505.14856) treat a linear problem with a central point mass. [Hadžić, Rein and Straub on oscillating galaxies](https://arxiv.org/abs/2102.11672) study linear oscillations. These works give context only. The packet makes no claim of priority.

## Reproduction requirements

Python 3.10.14, NumPy 2.2.6 and SciPy 1.15.3 were used locally. The checks share chart.py, orb.py, osc.py and star.py with the window packet. The runner also uses a POSIX shell, shasum, cmp, pdfLaTeX, Latin Modern, the AMS packages, microtype, geometry, mathtools, mathrsfs, xcolor, fancyhdr, hyperref and pdftotext. Exact numerical logs and text extraction can depend on versions. There is no network dependency. The runner uses a new adjacent scratch directory, runs sequentially at niceness 10 and limits numerical libraries to one thread.
