# Radial crossings and synthesis

12 December 2026 · Supplement VI · 11 pages

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Self-audit](verify/AUDIT.md) · [Next problem](HANDOFF.md) · [Previous supplement](../range/paper/main.pdf)

**Universal necessity remains open.** The new result removes every fixed-frequency obstruction on a growing window. It does not give a visible nonlinear example at a divergent Ingham weight.

## Result

For each isotropic Lane–Emden star with \(1<k<7/2\) one can fix an interior annulus of squared radii \([A,B]\) and constants \(S,c>0\) so that for every even degree \(\ell\), all frequencies in

\[
                   S\le |\sigma|\le c\ell
\]

have zero bounded annihilator space for the summed orbit observation. The constants are independent of degree. They are existential. The window is nonempty for all sufficiently large even degrees. A prescribed smooth spectrum compactly supported inside this window and the annulus with conjugate symmetry can be realized by a compact classical free profile. All physical inputs stay away from the center, the radial edge, circular orbits and the vacuum boundary.

## Proof ingredients

* Proposition 3 bounds the order at zero of a nonzero period test by \(C|\sigma|\). Lemma 4 uses a matched hyperbolic cosine and a contour deformation inside the double Abel integral. This gives exponential growth on a uniform complex tube with exponent linear in frequency.
* Lemma 6 shows that the two signed branches at a radial crossing force divisibility by \(s^h\) for longitude \(2h\). It also allows analytic transfer between branches once divisibility is known.
* Theorem 1 chooses \(h> C|\sigma|\). Only period levels and two additional arcs are required. The test is continued to the center even though the physical charts are bounded away from it.
* Corollary 7 gives a central jet restriction beyond the window. Theorem 8 rules out a change of the dimension of analytic identities at the later entrance and earlier exit of each nonzero pair in the high-frequency monotone regime.

No B1 assumption or spectral exclusion is used. Only even degrees are treated here. The result leaves low frequencies, the unbounded tail at fixed degree and the unresolved low-degree cases. It concerns the free test entering the nonlinear wave operator.

## Verification

Four checks and a shared stellar model are in [verify](verify/). Reproduction passed with warnings treated as errors in Python, a clean three-pass LaTeX build and identical extracted PDF text. The proof has undergone internal audit only. No external review was run.

