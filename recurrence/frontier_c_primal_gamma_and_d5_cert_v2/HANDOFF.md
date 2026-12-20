# Reentry guide · Primal field certificate v2

Start with [Theorem 1](paper/main.pdf), the [repair index](verify/AUDIT.md) and the [replay](verify/reproduce.sh). The first primal certificate and its [external audit](../independent_audit_primal_gamma_d5_gemini_20261219/REVIEW_PRIMAL_GAMMA_D5.md) are pinned for provenance. In the manuscript, v1, v3 and v8 refer to the separate `frontier_c_fgr_gamma_positive` series. The earlier primal audit does not review this revision.

## Proof dependencies

1. Release 42 supplies the response convention and bijectivity. Its 0.12 applies on the trace nullspace and its 0.10 applies to a modified operator. The 0.22 lower bound on the whole complex space comes from the weighted Jacobi tail in Section 3 and the ten validated response columns in Sections 4–7.
2. For a unit gap potential the odd transport representation includes the signed momentum derivative. The pressure term is a separate real summand. The positive imaginary residue in the response has a negative sign in the outgoing operator. The imaginary trial column contributes with a plus sign in the real residual.
3. The seven boxes use ten compression columns, two components of a rational trial and one phase column. Approximate solves only choose trials. Residual estimates use their actual rounded coefficients. Include the weight change, complex field transfer and distance to the fixed center.
4. The two columns of [field.dat](native/field.dat) multiply the first-kind Chebyshev modes of Section 4 at scale 10⁻¹⁶. The 64 integers in [seed.dat](native/seed.dat) use scale 10⁻¹⁷ and the density factor. The 16B center uses [cheb84.dat](native/cheb84.dat), scale 10⁻¹⁵, full constant term and its own cutoff. Compare both that file and [f.dat](native/f.dat) byte for byte with 16B.
5. The result \(0.060/0.22+0.020<0.300\) leaves more than 0.050 inside the 0.350 disk. The integration in Section 8 retains the original disk and the physical scale factors \(\chi^2\) and \(\chi^4\).

## Where to check the revision

* [Exact support](verify/support.py) tests all 43,880 cells, the seven table rows and three auxiliary levels. The extra 0.21 level proves the intermediate bound used before applying the 0.22 test. The same script checks the polynomial on the real interval and the complex disk.
* [Profile checks](native/proj.h) apply to the three actual midpoint polynomials. [Field derivatives](native/jets.h) use coefficient weights \(j^2\). [Thresholds](native/thresholds.h) retain straddling tail contributions and bound the model derivative on 1,260 roots in each box.
* For Section 5 retain the factor three in the position variation. The 488 bound needs \(\|DS_{V_0}\|_w<6.11\times10^{-7}\). Section 6.1 compares the full model residue to the exact first sine, including the higher sines. [Transfer arithmetic](verify/transfers.py) checks the numerical budgets. The manuscript supplies the operator arguments.
* [The replay](verify/reproduce.sh) defaults to 128 bits. Use `sh verify/reproduce.sh --higher --with-inputs` for the entire serial calculation. No build in an input tree is needed.

Independent review should check the continuum extensions, polarization with a common deletion, resonant cancellation and continuation estimates against this exact PDF. Rung 7 remains open. Growing-time estimates and the ninth-order sign are separate questions. The [receipt](milestone.json) stays local and pending.
