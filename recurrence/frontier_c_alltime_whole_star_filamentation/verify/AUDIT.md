# Offline replay and review scope

From the package root run `./verify/reproduce.sh --with-inputs`. Use a writable copy with Python available as `python`, python-flint 0.9.0 and a complete TeX Live 2026 installation. The reference environment used Python 3.10.14 and pdfTeX 1.40.29 with Latin Modern, microtype, mathrsfs, geometry and AMS packages. Different fonts or TeX revisions can change bytes. The script downloads nothing. It runs serially and creates disposable build directories inside the copy.

PACKAGE.sha256 lists every regular file except itself in sorted path order, including the nested manifest. The replay rejects extra files, missing files, symlinks, changed digests and nonregular entries. The input option independently checks the entire verify/inputs inventory and the contract quotation. The receipt binds the paper and guide by package-relative hashes. The inventory establishes internal consistency only. Keep a trusted copy of its digest for comparison.

## Evidence boundary

The read-only inputs are snapshots from the following locations relative to the original recurrence directory. No sibling directory is needed at replay time.

| File | Source |
|---|---|
| CONTRACT.md | angle_time/notes/CONTRACT.md |
| original.md | work_c3_global_filamentation_and_history/PROOF.md lines 1–328 |
| general.md | work_c3_causal_l2_and_general_filamentation/PROOF.md lines 1–312 |
| polish.md | independent_audit_c3_filamentation_scratch_gemini_20261220/REVIEW_C3_FILAMENTATION_SCRATCH.md from line 119 |
| twist.tex | square/stellar_twist/paper/main.tex |
| qualitative.tex | frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex |
| exclusion.tex | radial_embedded_exclusion/paper/main.tex |
| profile_arb.py | radial_embedded_exclusion/verify/profile_arb.py |

The first parts of the two scratch check scripts are adapted as diagnostics/index2.py and index150.py. Both run Profile.certify at 160 bits. The checks cover the radius and cutoff center, curvature switch, occupied paired endpoints, angular momentum bounds, small excess comparisons, exterior slope bins and exponential margins. The ODE and interval procedure appear in Appendix B. Near 2 persistence is qualitative. No width of that neighborhood is certified.

**(R) is a separate hypothesis.** The bundled exclusion text describes the proposed benchmark proof. This replay does not run its spectral cover or prove (R). The current package neither imports a time history theorem nor tests asymptotic growth by finite simulation.

## Checks and failure criteria

Exact rational quadrature compares the two sides of the translated-disk identity including its trace, and the rank primitive against the oriented integral. Rational arithmetic tests both index endpoints and the 3/2 power balance. Numerical quadrature separately checks the area and action moments of contours on both sides of the pole and through it.

Four child executions must fail with the expected exception after changing one expression in memory. They impose a false upper bound of one on squared cutoff momentum, omit the radial trace, require positive cost in a reversed-twist example, and lower the corner remainder exponent to two. A successful corrupted run fails replay. Two independent clean directories then receive only main.tex. Each runs three passes of pdflatex -no-shell-escape. Every pass rejects warnings, missing glyphs and bad boxes. Both PDFs must equal the shipped bytes. The package inventory is checked again after cleanup.

## Original audit suggestions

| Item | Location in the combined manuscript |
|---|---|
| ES-1 | Section 4 after (9), ordered rank, action and angular momentum limits |
| ES-2 | Section 4 radial disk excision and cancellation of inner circles |
| ES-3 | Section 6, explicit absorption (19) |
| ES-4 | Section 1 inputs, Appendix B and Section 6 middle-half argument without 17A Lemma 3 |
| ES-5 | Section 3 graph estimate and Section 5 raw force estimate using Hölder |
| ES-6 | Section 6 before (18), circular and radial cutoff corners |
| ES-7 | Section 2 fixed-action derivative and Appendix B exterior reversal |

These are locations for independent inspection. The original audit score does not transfer to this manuscript.
