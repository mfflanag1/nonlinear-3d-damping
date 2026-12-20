# Track B v2 · Proof checks and reproduction

18 December 2026 · Author checks · Independent mathematical review pending

[Paper](../paper/main.pdf) · [Source](../paper/main.tex) · [Result ledger](../STATUS.md)

The [response map](../DIFF_V1_TO_V2.md) records all three LRG and eight ES items. The analytic arguments in the [paper](../paper/main.pdf) carry the estimates. Exact calculations check algebra and error powers. This report is a self-audit of release #29 v2. The independent review covered the earlier v1 manuscript. Review of the changed arguments in this PDF remains pending.

## Input boundary

These are the two analytic input manuscripts identified in v1. The local source digests still match the review. The v2 replay needs no sibling files.

| Relative to the package root | SHA256 of the source read | Use |
|---|---|---|
| ../track_b_alltime/paper/main.tex | e0a16aa700852deb8069e5ad52216fcd0fe86c5a7dcbbf8f76d1e43f7e74d578 | §§1–4. Center, uniform cost, instantaneous compactness, free angles, projected coercivity, inverse-window signed equation and the conditional fast-variance theorem. The local slow input is in §4 after Theorem 1.1. Theorem 1.2 has a different statement. |
| ../track_b_positive/paper/main.tex | c164a8dd457cfb50ba0127a808e6b09044eabe4b6da9ca7d10e4bec1e969d52b | §2. Fixed-outer-turn approach to sublevels and the apsidal identities. The needed stellar estimates, including the central corner, are proved in §§8–9 of this package. |

Classical VP existence and the projected Hessian are inherited with the normalization recorded in the paper. The all-time manuscript's interval computations occur outside the imported analytic arguments. No computed spectral thresholds enter the new theorems. No claim here relies on another draft's review status.

## Attempts to break the proof

| Possible mistake | Check in the draft |
|---|---|
| Confusing \(\mathbf L\mapsto-\mathbf L\) with \((x,v)\mapsto(-x,-v)\) | §2 uses the great-circle transform on unoriented planes only for spatial lifts. Inversion preserves the oriented normal. Equation (18) deliberately combines an invisible odd dipole with a visible even quadrupole. |
| Inferring stationarity from a single fixed harmonic | §6 uses two different radial-action profiles with different angular factors. The first tangent is odd. The next derivative has a degree-four moment. A test beyond the first outer turning radius excludes cancellation after lifting to the physical field. |
| Treating weak transport as classical at \(J=0\) | §3 disintegrates after localizing in \(J\), extends across the initial trace, and uses the \(L^2\)-\(H^1\) commutator on each sphere. Norm continuity and Casimirs follow from the area-preserving representation. No boundary flux is integrated through \(J=0\). |
| Missing a logarithm in the angular estimate | For two radial observations the velocity integration gives the logarithmic diagonal bound (12). Use the minimum of the squared radii to bound the convolution by two copies of \(r k_\ell\). The resulting square root of a logarithm in (11) becomes one logarithm in the low-degree strain. |
| Differentiating the Hamiltonian through a divergent \(1/J\) | Cut the state, differentiate the quadratic form on cut labels, and use the small-\(J\) field estimate. A power of the cutoff times the square root of a logarithm tends to zero. Testing the uncut formal equation against its own rough potential would skip this step. |
| Claiming unconditional uniqueness from renormalization | The linear argument treats a prescribed velocity. The nonlinear estimates are the comparison of Proposition 4.1, the limiting comparison immediately after it, and Theorem 4.2. For the latter the lower cutoff gives an Osgood bound. Exponential depletion offsets the strain in the second class. Neither argument gives general rough uniqueness. |
| Using the ordinary gravitational norm as the Hamiltonian | The static response uses \(D_\ell=S_\ell-W+p_\ell^2U^*U\). Proposition 6.2 separates its inverse from \(D_\ell^{-1} S_\ell D_\ell^{-1}\) using the turning singularity. The bare field norm can change. The static norm and the full static energy are distinct invariants. |
| Assuming positivity of every dressed response kernel | For deformation only the positive diagonal and local continuity are used. For simplicity of the principal eigenvector §5 instead uses the positivity-improving undressed inverse and the monotone scalar transform. |
| Mistaking stability of a whole eigenspace for stability modulo rotations | Theorem 5.2 first uses a strict gap and the conserved dipole. Labelwise laws then fix the eigenvalues and the first two axial spectral moments. The two possible components under proper rotations are separated by continuity. Stability alone would not control phase. |
| Overcounting quadratic invariants | Theorem 6.3 distinguishes the codimension-one range for two degree-two inputs from the full range for unequal degrees. The high-degree limit is taken on compact label compressions. Squares of degree-two evaluations separate points by independence of different turn measures. This classifies rotation-invariant continuous quadratic forms, with no assertion about arbitrary nonlinear functionals. |
| Forgetting a finite-time fast fluctuation | §7 splits every instantaneous tangent into a static state and an orthogonal complement. The excess quadratic energy controls the complement and the strong convexity deficit. Equality holds for the cut static launches. Launching just \(A_0\) can leave fast energy. |
| Dividing an actual VP perturbation by \(w\) at the edge | §8 uses a shifted power profile and the price for a far tail. §9.5 divides by \(w\) only on a retained core. The small \(L^1\) complement is used in field estimates, and its full \(L^2\) cost is kept in (57). |
| Encountering a fourth-order resonance in the logarithmic extension | The primitive in Lemma 8.1 inverts only azimuthal orders \(0,\pm2\). Equation (40) commutes the invariant bracket after this inversion. This avoids needing a divisor for the resulting product. The logarithmic velocity integral keeps the numerator \(\lvert x\rvert\). |
| Losing cancellation to the late tail or the moving center | The physical-time source (45) is small against compact first-derivative tests. The leading translation term vanishes for invariant tests. The field lift splits into a locally \(H^2\) core and a tail \(O(\delta^{2/3})\) in normalized field norm. No late velocity or radius ceiling is assumed. |
| Applying a uniform strip estimate without covering turning limits | §9.1 uses the inner radius at fixed outer turn, the integrable \(d^{-1/2}\) factor at the center and the positive first derivative at the surface corner. The explicit axial estimate uses only compact noncritical patches. On the compact remainder the derivative in the scale of both turns is positive. Thus the uniform strip estimate also uses first derivatives only. |
| Commuting the normal derivative with arbitrary smoothing | §9.3 splits the normal operator symmetrically by a chart partition. Its scalar divisor depends only on the two actions. The action smoothing radius is much smaller than the normal radius. In (52) the commutator costs the former and the differentiated norm the reciprocal of the latter. The zero mode is retained. |
| Accumulating the projected-energy approximation error at every block | §9.4 first defines a symmetric regularized quadratic functional. The endpoint polarization identity is exact for it. Only the two outer endpoints pay the approximation error, and the final fraction of a block uses (49). |
| Inferring phase control from an energy bound | Theorem 9.2 separately controls the local angular momentum and the spherical part. The static energy gap then gives closeness to the top quadrupole space. Five regular moments recover its coefficients. The resulting linear matrix is skew, so the accumulated error costs a sum of local errors with no exponential amplification. |
| Inferring an all-time VP Casimir from axial symmetry alone | Theorem 10.1 only fixes the height law conditional on the axial angular momentum component in this case. Spherical symmetry fixes the magnitude. The constrained minimization uses the corresponding projection, with a free multiplier in energy. |

## Focused v2 review

**LRG-1.** The determinant of the raw chord map is \(-(d-a)C_a C_d\). Changing from the turns to \((m_0,l^2)\) cancels the gap and yields \(-2C_a C_d\). The separate six-dimensional angle map has determinant comparable to \(J\) in absolute value. The \(C^4\) surface gives precisely the needed two derivatives of the divided difference by its simplex representation. At a simple root the slope and two differentiated equations give first and second losses 1 and 3. The reciprocal divisor uses the worse of \(2+10\) and \(3+2\cdot5\). Multiplying by the numerator retains 13, and one more bracket gives 14 before \(\xi=\eta^6\).

One factor \(\Lambda_\rho=\rho^{-100}\) covers each coefficient norm, localized lift norm or density used in §9. The costliest pairing in (52) uses three factors for the multiplier on the input, three for the source and one for volume. The allowance of ten also covers (51) and the zero mode. Division by a cutoff frequency in (49) is a separate estimate. Its cost in powers of the smoothing radius is \(3\cdot100+3\cdot101+2\cdot404=1411\). For (50) the endpoint and forcing costs are 19 and 87. Using a test from (53) consumes an additional factor of \(\Lambda_\rho\). With the stated \(b_*\), \(a_1-1100b_*>a_1/2\).

**LRG-2.** In the central wedge the unscaled derivative has no fixed positive lower bound. The correct uniform lower bound is on \(\Delta_p/\sqrt d\). The surface corner is included in this same neighborhood by writing the quotient as an integral of a first derivative of \(C_0^{-1/2}\). On the rest, the radial differential identity has positive coefficient \((5-\gamma_s)/(2(\gamma_s+1))\). Hence \(v_s\) increases and the enclosed mass slope decreases. For \(z<t\) the mass slope at \(\lambda/z\) is smaller than at \(\lambda/t\). This gives the strict sign in the derivative of the normalized integral. At fixed ratio the derivative of \(K_\lambda\) vanishes at both endpoints, leaving at most an inverse square-root singularity in the differentiated integral. The circular value has the same derivative sign by the explicit circular formula. Compactness provides the uniform lower bound on finitely many rectangles. The stellar restriction rules out another surface endpoint. These arguments give \(q_*=1\) without supposing that every fixed-outer-turn derivative is positive.

**LRG-3.** After angular subtraction the change \(a=\lvert n-n'\rvert\), \(b=\lvert r'-r\rvert/r\) gives volume at most \(Cr^3a\,da\,db\) in the near region. Enlarging the \(b\) range to infinity gives \(1/(2a^2)\) for the inner kernel integral. The resulting angular integral is \(\sqrt2\). Without subtraction the integrand after radial integration has leading term \(1/(2a)\). The far contribution is bounded by \(C(r^2\log(4R/r)+rR)\), which tends to zero at the center. No Hölder assumption in the radial variable enters this test.

## Exact checks

| Script and output | What is tested |
|---|---|
| [continuity](continuity.py) · [log](continuity.log) | The order of every label and a digest of the 66 top-level numbered statement groups in the audited source. Nested displays count inside their enclosing theorem. Fifteen local groups have explicit name or exponent substitutions. The digest rejects reversing the sign of \(-24B_3\). This comparison excludes proof prose and unnumbered displays. |
| [algebra](algebra.py) · [log](algebra.log) | Sphere averages, static energy, torque and odd tangent. Wrong rotation sign, broken reciprocity and the wrong metric fail. |
| [controls](controls.py) · [log](controls.log) | Convex and dual curvatures, a rational static form, period and phase-corrected primitives, the logarithmic velocity integral and top-space deficit. The radial and dipole controls are both necessary. |
| [invariants](invariants.py) · [log](invariants.log) | Associated Legendre recurrence and finite-label tests of the range and operator identities in Theorem 6.3. |
| [windows](windows.py) · [log](windows.log) | Fourier signs, zero mode, axial powers \(1/32,1/32,1/16,1/32\) and endpoint \(27/32\), skew block and distinct smoothing radii. |
| [response](response.py) · [log](response.log) | Exact Funk moments, radial Green jump, rational Woodbury example, oriented torque, all traceless quadratics, stability moments, the fourth-degree source and (20). The five-dimensional rotation generator has the expected characteristic polynomial. The example matrices make no stellar spectral prediction. |
| [geometry](geometry.py) · [log](geometry.log) | Chord factorization, polar factor, Jacobians, surface power, Binet and circular formulas. Leibniz, reciprocal and composition bounds for Lemma A, the primitive and the coefficient row in (50). |
| [strips](strips.py) · [log](strips.log) | Both scaled corner derivatives, central integrability, the radial differential identity and the normalized mass derivative for the first-order cover in Lemma B. |
| [kernel](kernel.py) · [log](kernel.log) | Near majorant, unsubtracted divergence, far shells, rotation modulus and Osgood integral for Theorem 4.2. |
| [exponents](exponents.py) · [log](exponents.log) | Chart factors, both block balances, interpolation, cutoff margins and phase accumulation. Detects loss of the gain if \(b_*=a_1/1000\) is substituted or the endpoint \(\beta_*=r_P\) is taken. |

The original algebra, invariant and window scripts and logs are byte-identical to v1. The numerical controls and stellar response script were replaced by exact calculations. The v1 report records 72 symbolic and 50 numerical checks on that version. Those runs were neither repeated nor counted as v2 verification. The proofs, including compactness, signs on open intervals and uniform bounds, require mathematical review beyond these checks.

## Reproduction

~~~sh
shasum -a 256 -c PACKAGE.sha256
sh verify/reproduce.sh
~~~

The [shell wrapper](reproduce.sh) uses an existing Python 3 with SymPy or the interpreter selected by the PYTHON environment variable. The recorded versions are Python 3.10.14, SymPy 1.14.0, pdfTeX 1.40.29 from TeX Live 2026 and Poppler 26.02.0. The wrapper and [driver](replay.py) set thread limits to one and run each job to completion before starting the next. Python runs in isolated mode with bytecode disabled. There is no installer, numerical simulation or sibling dependency.

The default run checks the exact file inventory, SHA-256 values and nine receipt entries before and after the replay. In a disposable subdirectory it compares ten logs, performs three pdfLaTeX passes with shell escape disabled and a fixed epoch, rejects warnings on the final pass, verifies equation and result destinations, checks extracted text and renders every page. It compares the PDF and [build record](build.log) byte for byte. The warning filter is tested with the pdfTeX destination and duplicate-identifier formats and the informational infwarerr banner. The optional --pdf mode skips the ten job comparisons. Byte comparisons can fail with a different toolchain.

The checksum manifest covers every delivered file except itself. The local receipt remains unfiled and review is pending.
