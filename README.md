# Instability and long passages near counterrotating stars

**Review preprint · v0.1.0-rc.1 · 13 December 2026**

[Read the 30-page paper](paper/main.pdf) · [Expanded edition, 43 pages](paper/expanded.pdf) · [Referee guide](REVIEW.md) · [LaTeX](paper/main.tex) · [Checks](verify/)

Can two stellar systems have the same density, gravitational field and zero net spin, yet respond differently to a tiny perturbation? Consider a compact isotropic Lane–Emden star with kinetic exponent $1<k<7/2$ in gravitational Vlasov–Poisson, without a point mass. Add a small distribution of the form $\varepsilon w(E,j)L_3$, supported on regular interior orbits. Its velocity integral vanishes. A single linear constraint on the weight cancels the net spin.

The paper proposes that every nonzero weight of this kind produces a growing quadrupole. On a fixed branch its oscillation frequency is of order $\varepsilon$ and its growth rate is of order $\varepsilon^3$. The nonlinear construction realizes that exponent. A different construction gives departures after arbitrarily long delays, even from perturbations initially invisible in the density.

## Start with the main edition

| Question | Read |
| --- | --- |
| Where does cubic growth come from? | Theorem 1 on p. 1 and Sections 2–3 on pp. 3–8 |
| Can one excite a specified mode? How does this differ from delayed departure? | Theorems 2–4 on pp. 2–3 and Sections 4–7 on pp. 8–15 |
| Can one prescribe the incoming and outgoing parts of a long passage? | Theorem 9 and equation (31) on p. 16, then Sections 9–13 |
| What must a genuine return preserve? | Theorems 12–13 on pp. 23 and 27, and the work identities (51) on p. 26 |

**The order of the two ends matters.** An incoming orbit approaches an equilibrium, then an outgoing orbit leaves. The paper constructs solutions following that order on long intervals. Reversing the order asks for a global excursion. The endpoint theorems constrain such an excursion under specific assumptions on the two tails. The existence of one uniformly confined trajectory with repeated force changes of fixed size remains open.

The expanded edition contains the main argument plus the fixed-amplitude infinite spectrum, a classification of exponential returns with a prescribed phase limit, observations on one orbit at decreasing amplitudes, and an exclusion for pairs of phase-space visits. The [guide](REVIEW.md) maps the numbering between editions. Both compile from the same source and neither requires another project manuscript.

## Reproduce locally

From the root of an unpacked copy, with the dependencies installed, run

```sh
nice -n 10 sh verify/reproduce.sh
```

The runner verifies the internal SHA-256 manifest, runs 18 diagnostics with assertions enabled and a single numerical thread, and builds both PDFs in a new temporary directory. It prints that directory and leaves the originals unchanged. No network access or external data are needed.

| Option | Scope after checking the manifest |
| --- | --- |
| `--paper` | Three pdfLaTeX passes per edition, shell escape disabled. Reject warnings, missing glyphs and bad boxes on the final pass. |
| `--math` | Run the numerical checks only. Set `PYTHON` to select the interpreter. |
| `--exact` | Run both, require byte-identical diagnostic logs and compare the extracted text of each rebuilt PDF with its release copy. |

The reference environment used Python 3.10.14 with [NumPy and SciPy](requirements.txt), TeX Live 2026 with pdfTeX 1.40.29, and Poppler 26.02.0 for `pdftotext -layout`. A full TeX Live installation includes the required Latin Modern, AMS and microtype packages. Use the ordinary run when platform-dependent last digits or line breaks differ. PDF metadata can vary across builds. The tag manifest covers every tracked file except itself.

This is an AI-assisted research draft for specialist review. The diagnostics provide checks on individual steps. No argument depends on a numerical certificate. No formal verification, journal review or resolution of the general forward relaxation problem is claimed.
