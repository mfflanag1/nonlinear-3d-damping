# Forward IV — review guide

Audit [the source](paper/main.tex) from first principles. The highest-value target is the uniform backward construction in Theorem 1. Theorem 2 follows from that theorem and a scaling argument. No earlier external review covers this work.

1. Reconstruct the fixed-time derivative of the radial return as the sum of an orthogonal map and an error through variations of energy and angular momentum. Check the exact radial set, the central double root and the stellar boundary separately. A variable step differentiated as though its length were fixed could invalidate the shear estimate.
2. Test the response equation (5) on the whole degree-two sector. Examine the extension of the plane average through the enlarged action domain, the singular derivative near \(j=0\) and the measure used to remove a cutoff. Verify that the primitive in Lemma 5 uses no inverse of a zero azimuthal mean.
3. Check both endpoint data and coercivity in the moving physical center. The positivity cutoff changes support. The Casimir order \(N^{-6}\) uses an integrated Taylor estimate and the zero plane average. The centered first moment does not by itself give field orthogonality. Check the finite-dimensional correction in Lemma 6.
4. Re-derive (17) and (18), including the inertial linear potential and the time derivative of the remainder from other components. Losing the cancellation of \(g_t r\), or keeping \(h\) in the endpoint correction instead of \(y\), loses the stated power. The smallest integrated exponent margin is \(1/8\).
5. Test the closure of all five bootstrap bounds. Take the distribution limit in the phase derivatives by the uniform integrable tail of the energy derivative. Compactness of distributions with bounded derivatives alone would not suffice here.
6. Verify the point-motion comparison, mass and energy normalizations and the position of the infimum in (19). Challenge the smallness claim only in its stated norms. The example deliberately lacks uniform spatial tightness of the evolving force for one fixed datum.

Run `sh verify/reproduce.sh` from a disposable copy of this directory. The manifest covers the manuscript, PDF, reports, tests, logs and reproduction script. Generated working files and LaTeX auxiliary files are excluded.

## Next boundary

The central research question is whether there is a counterexample supported in a fixed near-star region with genuinely persistent internal motion. The separated-family construction makes no such claim. The most discriminating positive problem would prescribe tightness in the moving frame and still permit general velocity anisotropy and a moving vacuum surface.
