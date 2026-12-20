# Reentry guide

Start with [Theorem 1](paper/main.pdf) and the [analytic source](paper/main.tex). Use [the exact replay](verify/reproduce.sh) from this package. A normal pass compiles one native program at 128 bits and runs the controls and the paper checks. The higher flag adds a fresh 192-bit computation. The inputs flag hashes the predecessor files, without building or writing in those trees.

## What changes the calculation

* Release 42 gives invertibility. Its 0.12 applies on the nullspace of the trace. Its 0.10 applies to a modified operator. The new full-space lower bound needs both the weighted Jacobi tail in Section 3 and the validated response columns in Sections 4–7.
* The unknown is an outgoing field for a unit gap potential. The forcing in the odd transport representation includes the signed momentum derivative. The integrated pressure is a separate real summand. The plus imaginary residue in the response becomes a minus in the outgoing operator. The imaginary test field contributes with a plus sign in the real residual.
* Solve for ten spatial columns, two components of a rational trial and one phase column. Each radial point uses common moment matrices, analytic pole subtraction and Gauss rules on continuation panels. The mode, field and level proposals carry no accuracy assumptions. After collocation the code validates their actual coefficients. The unsigned velocity weight errors, complex field transfer and change of center must all be included.
* In native/field.dat the two integers in each row multiply Chebyshev polynomials in the fractional linear argument of Section 4 at scale 10⁻¹⁶. The 64 integers in native/seed.dat use scale 10⁻¹⁷ and the density factor. Both are trial data. The fixed center uses [native/cheb84.dat](native/cheb84.dat), scale 10⁻¹⁵, including the full constant term and its own support. The center and the bare-drive coefficients are checked byte for byte against 16B.
* The signed disk proof still uses 0.35, even though the new full-space bound is stricter. Retain the physical factors χ² and χ⁴. No new behavior at k = 1 is asserted.

## Review priorities

Check the operator signs and weights in Section 2, the uniform extension from angular samples, the normalized gap projection and pressure comparison, the first-sine cancellation and moving-deletion estimates, and the mapped Gauss remainders. The finite checks and the analytic deductions are distinct obligations. The [review guide](verify/AUDIT.md) lists the evidence and limits. Future dynamical work still needs control on growing slow-time intervals. The sign computation cannot replace that control.
