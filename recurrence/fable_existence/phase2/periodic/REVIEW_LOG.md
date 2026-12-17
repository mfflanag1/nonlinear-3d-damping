# Review of periodic/main.tex (version bf48db10...)

Three referee agents of the same model family as the author, each with its own part and no access to the other reviews. This is an internal check, not an independent review by another group. Their scripts are in the session scratchpad (reviewA, reviewB, reviewC) and not in this folder.

## B. Sections 3 and 4 (derivative formula, small divisors)
Verdict: no fatal error, no counterexample. Given the KAM lemma, every displayed statement is correct.

| Nr | Severity | Point | Repair | My check |
|---|---|---|---|---|
| B1 | small gap | Submersion property (2.4) for the family interpolated across gaps is asserted without reason | Q_psi has fixed signs on (0,pi), (pi,2pi), and Q_L > 0 near psi=0, < 0 near psi=pi. Convex combinations keep signs and bounds | correct, by hand |
| B2 | small gap | Compactness of B_n on L2 does not follow from Proposition 6, which needs tau/2 derivatives | For fixed n the factors m/(m Omega +- n omega) are bounded on D. So B_n maps L2 to H1 and H^{j-1} to H^{j+1} | correct, by hand |
| B3 | minor | Uniform constants and the tame step should be written out | Interpolate between (C^2, H^{j+tau/2}) and (C^{j+2}, H^1) | index count checked |
| B4 | minor | State the dependence on the frequency as it is in the literature (smooth in the sense of Whitney) | Cite it, or use the short direct argument | open, wait for A |
| B5 | simplification | P(beta Q_psi W) = 0, since W depends on psi only through Q | Second identity becomes omega d_phi(r^2 DT z) = -kappa P(beta P eta) | correct, by hand |

Numerical checks reported by B: derivative formula on three moving tori (error falls like h^2 to 3e-7), second identity to 1e-12, sharp constant in Lemma 5 (between 0.996 and 1.001 of 1/gamma), no growth for resonant profiles up to n = 240.

## A. Section 2, Section 6 and Lemma 7 (tori, Nash-Moser, static solutions)
Verdict: no fatal error. Section 6 is correct as written. One real gap in the proof of Lemma 2.

| Nr | Severity | Point | Repair | My check |
|---|---|---|---|---|
| A1 | GAP, repaired | Lemma 2 is true, but the cited theorem does not give tame estimates with L as a variable, nor Lipschitz dependence on the frequency with tame bounds. Fejoz's own erratum calls the proof of the source (Cor. 22) insufficient. Bost treats another form | Direct proof with Hamilton's implicit function theorem with quadratic error (Part III, Thm 3.3.1), in functions of (psi,phi,L) with values in Lip(D). No counterterm is needed, because K_psi ^ h is odd. Both citations are dropped | Algebra, parities, error term, loss of derivatives and uniqueness checked by hand. Statement of the theorem read in the original, pp. 211-212 |
| A2 | small gap | Static family "smooth tame" without proof | Same proof with Omega and L as parameters, no small divisors | correct |
| A3 | minor | Submersion across gaps | Same as B1 | done by B1 |
| A4 | minor | Tameness of the push forward only sketched | Derivative in Q is -d_r P(zeta dQ), plus an explicit bound | correct |
| A5 | minor | "Constant in the gaps" holds only at fixed L | Wording | done |

Numerical checks reported by A: its own solver finds periodic solutions with residual below 1e-13 and the right sign in the transversality condition. 2 pi l_1 kappa_* log(Delta/w) goes from 0.9926 to 0.9997 as w goes from 1e-2 to 1e-12.

## C. Theorem statement, construction of S, Section 5, literature
Verdict: no fatal error. Signs, factors and uniformity of constants rederived, own numerics agree. No earlier rigorous result containing the theorem was found.

| Nr | Severity | Point | Repair | Status |
|---|---|---|---|---|
| C1 | false as written | "Constant in the gaps" holds only at fixed L | Wording in three places | done (A5) |
| C2 | small gap | Compactness of B_n on L2 | same as B2 | done |
| C3 | literature | Louis and Gerhard 1988 (same gap structure, numerical), Vandervoort 2003, Kunze and Ortega Dec 2025 (weak periodic solutions near the Kurth state) and others were missing | New paragraph "Earlier work". Abstracts read before citing | done |
| C4 | understatement | In this construction a/w^2 must be small and kappa_* ~ 1/log(1/w), so the oscillation is exponentially small in 1/eps | New paragraph "Amplitude" | done |
| C5 to C8, C10, C11 | minor | HRSS setting, role of the star, kappa <= kappa_0, solution concept, scope of the numerics, notation | Text | done |
| C9 | minor | Exact numbers in Fejoz | not needed, citation dropped | closed |

Numerical checks reported by C: largest eigenvalue over prediction 0.982, 0.993, 0.997, 0.998 for w = 1e-2, 1e-4, 1e-9, 1e-13; n = 2 ratio tends to 0.27; three-frequency solution returns after 40 periods within 1.6e-7 of the shell mass.

Version 2 = version 1 with all repairs, plus Corollary 2 (relaxation is not uniform on C1 balls). New and not yet reviewed in version 2: proof of Lemma 3 (tori), Corollary 2 and its proof, "Earlier work", "Amplitude".

## D. New parts of version 2 (lemma on tori, corollary, changed passages)
Verdict: no fatal error and no gap that needs new mathematics.

| Nr | Severity | Point | Status |
|---|---|---|---|
| D1 | false as quantified | Abstract: "as small in C1 as we like ... fixed amplitude". The constant c depends on eps | reworded, also in the text |
| D2 | minor | B' was never defined in the proof | defined, support argument added |
| D3 | minor | Tameness of y(phi,Q) with values in Lip(D) needs a line | added |
| D4 | minor | Symbols used twice | renamed |
| D5 | wording | Keep the conditions "spherical, fixed compact support" | done |

## Found by the author after the reviews
* The sentence "We know of no earlier proof of periodic motion near a polytrope" was wrong. `recurrence/periodic_revision` has smooth periodic solutions near every polytrope, C1 close and with connected positivity set, but with support radius tending to infinity. The new point of this paper is the fixed compact set. Corrected, and the manuscript is cited.
* The conclusion "no uniform relaxation" was known (Forward XVI and Corollary 6 of the first package). Now said in the text.

Version 3 = main.tex (13 pages). The changes after D are the items above. They were compiled and reread by the author and not reviewed again.
