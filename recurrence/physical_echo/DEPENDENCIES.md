# Proof inputs and provenance

[Manuscript](paper/main.tex) · [Scope](STATUS.md) · [Author audit](verify/AUDIT.md)

The manuscript proves the estimates needed for its proposed results. The appendices adapt earlier arguments. A proof error inherited from an earlier draft is possible. No independent verification of this packet is represented by a check of an older one.

| Source | Role |
|---|---|
| Accumulation of gravitational echoes in a compact star, earlier local packet in recurrence/columns | The design of the high band, the sine product, complementary polynomials and the basic estimates in Appendices A and B. Both appendices are included here. The passive-response lower bound is not used as an implication about the actual force. |
| Material levels and repeated force pulses in a compact star, earlier local packet in recurrence/levels | Origin of the level integral and the energy coordinate. Only one high-frequency scattering experiment is needed here. No assertion of scattering completeness for the full spectrum is invoked. |
| Slow drift and orbital focusing in a compact star, earlier local packet in recurrence/slow_band | Context for the current norm and delayed focusing. The paper's spectral invertibility condition and nonlinear continuation criterion are not premises. |
| [Bedrossian](https://arxiv.org/abs/1605.06841) and [Hadžić, Rein and Straub](https://arxiv.org/abs/2102.11672) | Literature context on echoes and stellar modes respectively. The proof does not apply their theorems. |
| Standard tools | Finite-time characteristic theory, compactness in Hilbert space, dominated convergence, Fourier inversion, Plancherel, difference norms for fractional Sobolev spaces and Stirling's bound. |

No external archive or code is needed to read the mathematical argument. For reproduction, the paper needs pdfLaTeX with standard AMS packages, Latin Modern, mathrsfs, microtype and hyperref. Text comparison uses pdftotext. Tests use NumPy and SciPy. The verification runner defaults to the project's Python installation and uses one thread. The local scripts star.py, osc.py, orb.py, signs.py, visible.py and height.py are unchanged from the previous columns packet. Their checks have deliberately narrower scope than the new nonlinear conclusion. The remaining scripts were developed for this packet. The nonlinear contour diagnostic is a scalar Hamiltonian experiment, not an approximation theorem for the stellar flow.

Literature context was checked against the two cited arXiv records during preparation. This is not a systematic priority search.
