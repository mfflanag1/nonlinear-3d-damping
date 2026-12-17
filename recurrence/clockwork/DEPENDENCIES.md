# Analytic dependencies

The two new arguments can be reviewed independently. Both use spherical gravitational Vlasov–Poisson about a fixed compact isotropic star with \(1<k<7/2\). They do not require a computer certificate, an apsidal monotonicity conjecture or the absence of point modes. The new estimates are author claims, pending verification.

## Earlier manuscripts included verbatim

* [Material levels and repeated force pulses in a compact star](inputs/levels/main.pdf) · [LaTeX](inputs/levels/main.tex) · 22 pages. Source SHA-256 08321b164966d43f8e8241ed3c5c8de47e7707e9e1eb3141d11299c388747e4c.
* [Rapid damping with prescribed observations in a compact star](inputs/traces/main.pdf) · [LaTeX](inputs/traces/main.tex) · 26 pages. Source SHA-256 a12e0769298a5263e704a204d4a2491aa9ad63bb6511b6100d199a235647e31f.

These are the only local mathematical inputs. The complete source and PDF hashes are in the [input manifest](verify/inputs.sha256). The present work does not modify the earlier packets.

## Delayed relaxation

1. Material levels §2, Lemmas 5–6, supplies strictness on zero orbit means, the group formulation, compactness, classical evolution and stability. Its §3 through Lemma 7 gives monotone turn derivatives and high frequency smallness. The incoming estimate uses a compact spectral band above that threshold. The countable exceptional set argument of Lemma 8 and completeness of the wave maps are unnecessary here.
2. Rapid damping §2 gives the apsidal subtraction identity. Lemma 7 of §5 supplies the stellar Cartesian flow bounds. Lemma 8 of §7 gives the two-radius operator estimate in unit time blocks. The proof of Proposition 9 there supplies the terminal construction method. Only the fixed stellar potential and a single smooth packet with zero orbit mean are used. The equilibrium selection argument and trace interpolation theorem are unnecessary. The specialization, sign of the inverse and quadratic error are written out in the new Lemma 4.
3. The new proof of the derivative bound on the frequency rows, the integrated density bound, the comparison at the smaller error scale and the two-period derivative argument are in [Delayed relaxation](rate/main.tex). The high frequency support refers to the linear input. The actual nonlinear evolution includes all generated components.

## Orbital clocks

1. [Orbital clocks](paper/main.tex) §§2–4 use Material levels §§2–4 including Lemma 8, the two isometric wave maps and weak matching on subcritical delays. Its §5 uses Material levels Lemma 10 on the dilation moment and the energy adjoint identity in §8. Its §6 also uses the material test of Lemma 9. The visibility argument and the gradient penalty are new.
2. The particle estimate uses the turn formulas, bounded exceptional set and response in Material levels §3, period selection in §7.2 and the Cartesian orbit derivative estimate recalled there from Rapid damping. The new adjoint derivative bound includes the endpoints of the orbit integral. It does not rely on the older final exponent.
3. The earlier winding, recurrence and mode results motivate the problem. No other project directory, audit report or numerical data file is required for the proofs here.

## Computational inputs

The scripts use only local formulas, Python, NumPy and SciPy. The helpers stars.py and actions.py and diagnostics periods.py, fold.py, work.py, hist.py and slope.py are copies from Material levels. The remaining fifteen diagnostics were made for the present packet. All are pinned, including the helpers. The runner also requires shasum, cmp, pdfLaTeX and Poppler pdftotext.
