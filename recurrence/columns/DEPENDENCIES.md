# Inputs and scope

[Paper](paper/main.tex) · [Original target](notes/CONTRACT.md) · [Author audit](verify/AUDIT.md)

The paper gives the background estimates it uses. The results are analytic manuscript claims. They require no floating-point certification, apsidal conjecture, upper half-plane inverse for the original response, or exclusion of stellar eigenmodes.

| Item | Use |
|---|---|
| [Slow drift and orbital focusing in a compact star](inputs/slow_band/main.tex) and its [PDF](inputs/slow_band/main.pdf) | Pinned statement of (30)–(32) and the earlier Theorem 15. The new paper uses its definitions and adapts its arguments for the free response and stability. Appendix A supplies the stability, speed and support proofs here. Appendix B proves the needed free estimates, restricted to the tests used. The older paper's nonlinear continuation theorem, spectral assumption and nonlinear echo theorem are not steps of the new proof. |
| Material levels and repeated force pulses in a compact star | Intellectual source for using the distribution value to define a time-dependent orbital test. Reproved for this application in Lemmas 2 and 3. The earlier scattering and confinement time results are not invoked. |
| [Bedrossian](https://arxiv.org/abs/1605.06841) and [Hadžić, Rein and Straub](https://arxiv.org/abs/2102.11672) | Background on echoes and oscillatory stellar modes, respectively. The construction, sign and permanence questions here are separate. |
| Standard analytic tools | Finite-time characteristic calculus, Hilbert space compactness, Fourier inversion and Plancherel, the Riemann–Lebesgue lemma, Sobolev difference integrals for orders below one, elementary rearrangement bounds, and Stirling's estimate. |

The two earlier input files in this package match the originals byte for byte. The pinned source SHA-256 is `feadc4c0b06d7f8f04a680221ef23add5ae6fe75f69b835ecd577a0bc6c3fb8f`. The original equation number (32) belongs to that input. The new paper labels that hypothesis (U), and its own equation (32) is a lower bound.

The numerical helpers `verify/star.py` and `verify/osc.py` are unmodified copies of the stellar and orbital solvers from that package. The height diagnostic adapts the earlier material derivative check to the new polynomials. The accompanying tests are author diagnostics. None integrates the nonlinear PDE to the asymptotic delays used in the construction. No priority claim or submission decision is attached.
