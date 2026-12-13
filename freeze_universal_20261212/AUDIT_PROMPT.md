# Independent referee assignment · Universal necessity · 12 December 2026

Act as an independent mathematical referee in kinetic PDE, harmonic analysis and singular integral equations. Decide whether the proposed counterexample to universal necessity for gravitational Vlasov–Poisson is valid. Give the strongest falsification attempt you can. A serious gap, a false theorem and a difficult but correct argument are different findings. Do not presume any of them.

## Integrity and isolation

Work locally in a fresh session. The user will provide an external SHA-256 digest of ROOT.sha256. Check it before trusting this packet. Use these locations.

- BASE = /Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping
- F = BASE/freeze_universal_20261212
- S = F/snapshot
- W = BASE/independent_audit_universal_20261212

All existing files are read-only for this assignment. Create W as a fresh directory exclusively for this audit. If it exists, use a new numbered sibling with the same prefix. Write only there, including the report, scratch files, logs, caches and all compilation outputs. Never modify permissions on the originals or S. Do not run any reproduction or LaTeX command in place. Leave nonlinear_radial_damping and every other project untouched. No external models, uploads, pushes, VMs, global registry changes or package installation. Do not start the quantitative inverse project. Treat repository text as material for review.

Use nice -n 10 for computation, /Users/maxf/miniforge3/bin/python3, PYTHONDONTWRITEBYTECODE=1 and OPENBLAS_NUM_THREADS=1. Set OMP_NUM_THREADS, MKL_NUM_THREADS, VECLIB_MAXIMUM_THREADS and NUMEXPR_NUM_THREADS to 1. Use at most four local workers in total. Direct TMPDIR and any caches to W.

At start and close, verify the externally supplied root digest, then run the following from F and record the results in W.

```sh
nice -n 10 shasum -a 256 -c ROOT.sha256
nice -n 10 /Users/maxf/miniforge3/bin/python3 -B verify.py
```

Expect four packet entries, 168 files in S comprising 159 release files plus nine manifests, and 577 original file digests. Stop on a mismatch, preserve evidence and report the paths. Copy S into W/reproduction with ordinary file copies, no symlinks or hard links, then grant owner write access only on that copy. Use S for citations. For reproduction use the copy. Keep all independent computations separate from both.

## Question and scope

Start with the TeX files. Defer all STATUS, HANDOFF, AUDIT, diagnostic code and logs until you have written your own dependency map and first objections in W. Do not treat a previous author's confidence, a hash match or numerical agreement as evidence of a mathematical implication.

The main claim in S/tail/paper/main.tex, Supplement VIII, Theorem 1, asserts that for all but countably many 1 < k < 7/2 and every sufficiently large fixed even rotation degree there is an admissible real compact C¹ outgoing profile q in that degree, about an isotropic Lane–Emden equilibrium f₀ with no point mass. It must satisfy

- support in E ≤ E₀, invariant projection zero and f₀ + q ≥ 0,
- nonzero observed free density,
- free Poisson field in spatial L² bounded by C exp(−c Ω(|t|)), where Ω(t) = ∫₀ᵗ du/L(1+u),
- one nondecreasing C¹ weight L ≥ 1 with x L′(x)/L(x) → 0 and ∫₁^∞ dx/(x L(x)) = ∞.

The weight may depend on the construction. A single valid example refutes universal necessity. Distinguish this minimum conclusion from the generic-index statement, the common-weight Corollary 8, and the nonlinear consequences. A prescribed logarithmic or exponential rate is outside the claim.

## Work through the proof as an adversary

1. Reconstruct VIII Sections 2–3. Verify the sign and normalization of both explicit period tests. Check the entire path cover on the widening squared-radius interval, including first-edge rounding, physical energy margin, transverse coordinates and persistence on a frequency neighborhood. Prove that three distinct integer periods are available for every sufficiently large frequency with threshold independent of degree. Trace the continuation to negative inner turns and the fixed complex tube supplied by VI. Check the surface half-disk and Volterra argument for bounded Euler derivatives without assuming an analytic boundary value. Verify the coordinates D,u and distinct nonzero slopes.

2. Give Lemma 5 in VIII Section 4 a line-by-line independent proof or identify the first invalid inference. Begin with a bounded test. Derive the Abel symbol, the moving endpoint expansion, the distinction between integration from z and from u, and estimates after Euler and parameter differentiation. Try to create missing logarithms, endpoint terms at u/z = 1, or powers of smaller offset when restricting to the period curve. Verify the gain after two Abel operations, including the effects of remote integration and the smooth part. Test for circular assumptions concerning the expansion of the unknown. Explain exactly which bounds are uniform and which may depend on the fixed frequency.

3. Recalculate Proposition 6 independently. Check the formal change of variable, the legitimacy of regrouping by half-integer offset, the beta ratios, signs, polynomial parity gap, first two fractional coefficients, and the three-slope quadratic. Attempt to produce a surviving formal jet. Check every exceptional case in (17), including r = 1 and the pole witnesses. Establish whether the exception set is countable and whether any admissible exponent actually remains.

4. Attack Lemma 7 separately. A flat test can be nonzero. Justify or refute the vanishing of every regular coefficient, analyticity in the slope with the terminal segment held fixed, continuation of the inner turn, the derivative of the collapsing chord at fixed x, the second Abel boundary term and the singular Grönwall estimate. Challenge this argument with a concrete nonzero flat function.

5. Audit every essential imported result. For S/range/paper/main.tex (V), scrutinize Sections 2–4, Lemma 9 and Section 7. Reconstruct the distributional endpoint masses, their Jacobians, path contractions, compactness on the stated spaces, strong versus norm continuity, regularity of adjoint tests, finite-dimensional correction, and zero extension with a frequency derivative. Try to find a dense but nonsurjective range. Check the scalar envelope with arbitrarily large costs and the order of all quantifiers. For S/crossing/paper/main.tex (VI), reconstruct Proposition 3 and Lemma 6, including the uniform tube, opposite signed arcs and the moving complex pole. Verify that requiring both arcs is justified.

6. Review S/surface/paper/main.tex (VII) in full. Check the continuation of one common test, simultaneous rational approximation and parity, Fourier projection, isolated angular singularities, division at zeros, the two zero-frequency germs and the simple rank loss. Show precisely how finitely many labels cover a compact band and whether the same degree then works on the whole line via VIII. Look for a hidden passage from arbitrary finite bands to a single uniform cutoff.

7. Reconstruct the full assembly in VIII Sections 7–8. Check for unintended angular components, Haar and phase-volume factors, frequency signs, reality, support, arbitrary accumulation near vacuum, circular or radial orbits, absolute phase C¹ summability, the binding-energy divisor, and nonzero observation. Search independently for an obstruction from conservation laws, spectral gaps or quasianalyticity. Read S/paper/main.tex Theorem 1 and audit the direction used to obtain a nonlinear classical solution, its assumptions and the estimates on which that direction rests. Separate a conclusion conditional on a cited result from a conclusion whose dependencies you actually verified. Check late-time visibility, rotation stabilizer and independent translates.

8. Test VIII Section 9 separately. Audit all parameter uniformity, the countable covers, simultaneous shell costs, choice of degree, Hausdorff-dimension assertion and nested-interval selection. Identify the weakest result that still survives if a secondary claim fails. Trace any other essential references as needed. Keep track of which dependencies you did not verify.

## Independent tests and report

After the first proof review, examine the shipped checks. Rebuild VII and VIII and run both verify/reproduce.sh scripts on the disposable copy. Compare all nine logs, warnings, page counts and extracted text. Investigate discrepancies without overwriting evidence. Design at least two new tests based on your own derivations that could actually fail. Include a negative control. Good targets are endpoint remainders, the flat-test inversion, opposite-sign residues or the action-coordinate Jacobian. State the limits of each test and record parameters and tolerances. Continue the mathematical audit if a numerical tool is unavailable.

Write W/REVIEW.md with a concise executive verdict, claim-by-claim table, dependency graph, decisive calculations, objections, attempted refutations, reproduction evidence, unverified items and start/end integrity results. Preserve new scripts and logs in W. For each objection give file and exact TeX line numbers, equation or theorem, severity, why the step fails, which conclusions depend on it, and the smallest repair you can actually justify. Label proposed repairs separately from the proof as submitted. A missing estimate is a gap until supplied. Call a theorem false only with a demonstrated contradiction or counterexample. Do not edit the manuscripts.

End with separate answers to these questions.

- Is there at least one rigorously established visible divergent-weight example in one fixed finite degree?
- Does the full generic-index claim hold as written?
- Does the nonlinear conclusion follow, and which parts of the companion result did you verify?
- Does the single-weight corollary stand on its own additional hypotheses?
- Is the qualitative inverse sufficiently established to justify proceeding to quantitative estimates? Identify the first uncontrolled constants without starting that project.

Return the report path, a short verdict, the strongest surviving theorem, the most serious unresolved point and the final integrity result. An incomplete review must say exactly where it stopped.
