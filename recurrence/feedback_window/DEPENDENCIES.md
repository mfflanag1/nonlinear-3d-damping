# What the proof uses

[Main argument](paper/main.pdf) · [Status](STATUS.md) · [Review guide](HANDOFF.md) · [Checks](verify/AUDIT.md)

Both earlier manuscripts and their sources are included as byte-identical copies of their local versions at packaging. Their arguments are substantive inputs. Neither a previous audit of other work nor the supplied numerics certify them.

## Internal dependencies

| Input | Uses in this paper |
|---|---|
| [Nonlinear gravitational echoes](inputs/physical_echo.pdf), [source](inputs/physical_echo.tex), §2 | Radial period by divided differences, monotone dependence on squared turns, regular action chart with strict twist. The proof of Proposition 7 specifies the further estimates at low angular momentum, including the negative energy collar. |
| Same manuscript, Appendices A and B | Spherical continuation and speed bounds, relative energy stability, the strict static inequality and integrability of the causal kernel. These enter also through the next paper. |
| [Unbounded linearized force](inputs/relay.pdf), [source](inputs/relay.tex), §§2–3 | Causal inversion with bounded correction, high-frequency inverse and agreement, growth of the first two full flow derivatives on the negative disk, rapidly decreasing free packet fields, fixed-radius detuning. |
| Same manuscript, Lemmas 4–6 | The winding background and its gradient, the auxiliary terminal construction, estimates (14)–(15) and (19)–(21), the pre-collision weight and the small-angular-momentum estimate after (21). These supply the physical launch, the earlier support bound and (30)–(33) of this paper. |
| Same manuscript, Lemma 7, (34), (35), and the first part of Theorem 10 through (41) | Selection and nonzero sign of the moving test, leading harmonic for (35) here, lower bound for the phase reading, and the local comparison under arbitrary rigid motions. |

The proof does not use the previous two-transfer growth conclusion, its Hölder bound, or the time-integrated field estimate after the phase reading. In particular the estimate for the product of field and phase error in that earlier argument is replaced. Sections 2–5 and 11 concern prescribed radial accelerations. Proposition 7 uses transport and Poisson but no scattering construction. Theorem 1 needs the launch and response inputs. All constants concern a fixed star and a fixed regular patch. There is no assumption on exclusion of embedded modes, apsidal monotonicity, or a computer-assisted parameter certificate.

## Context

[Hadžić and Schrecker on quantitative gravitational relaxation](https://arxiv.org/abs/2505.14856) treats a linear problem with a central point mass. [Hadžić, Rein and Straub on oscillating galaxies](https://arxiv.org/abs/2102.11672) concerns linear oscillations. Neither provides a nonlinear recurrence statement used here. This packet makes no claim of priority.

## Local reproduction

The shell runner uses pdfLaTeX, the standard AMS packages, Latin Modern, microtype, fancyhdr, geometry, mathtools, mathrsfs, hyperref, xcolor, shasum and pdftotext. Its diagnostics use Python, NumPy and SciPy. The local numerical environment is Python 3.10.14, NumPy 2.2.6 and SciPy 1.15.3. Exact logs and extracted PDF text can be version-sensitive. The runner is sequential, with numerical library thread counts pinned to one, bytecode disabled and all computations at niceness 10. It checks the packet at both ends and creates output in the adjacent work directory.

The numerical orbit helpers star.py, orb.py and osc.py are shared with the preceding packet. The pulse chart and the seven diagnostics are included in the verification manifest. No remote data, model call or repository access is required.
