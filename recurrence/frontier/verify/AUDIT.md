# Author checks on the inward-shift note

13 December 2026. This packet is an unverified research proposal. The existing independent review of the preceding vacuum note does not certify the inward argument or its field dependencies.

## Proof checkpoints

* The twist, curvature and pointwise radial estimates in [XXVI](../../square/twist/paper/main.tex) are needed in §2. The extension to the thin negative collar uses bounded derivatives through four for the potential, persistence of the twist on the closure and interior coalescing turns. The phase source estimate uses [XXV Proposition 3](../../square/levels/paper/main.tex). In the differentiated matrix do not take a derivative of a single eigenprojection at j = 0. Remove the velocity factors first, and only then use orthogonality.
* The contact contraction requires actual energy equality on the occupied side with the specified margin. The transverse interval is inside the detuned contact. Only the parallel characters have a common frequency coordinate. An angular cutoff by itself would give no quantitative smallness of all the omitted terms. The time anchor is averaged, so a fixed sharp endpoint leakage example does not contradict the estimate.
* Where the parallel full impulse is divided by its norm, the argument also needs the zero case. The vanishing step uses a fixed finite list of characters, with closure in the space of finite sums. The trapping parameter is bounded, and the smallness needed for absorption comes from the vanishing primitive.
* In the contact pairing the phase density of the cells contributes the square root of the physical bandwidth times ε to the power λ/2. In the worst case λ = 3/2 the short evolution forcing has exactly the exponent 1/2 + τ. Shrinking the measurement window before invoking this comparison matters. The final dissipative matrix estimate uses triangular coordinates and the signed form on the actual row.
* New source and log hashes are in SHA256SUMS. Earlier local source hashes in inputs.sha256 document the inputs, including the [vacuum paper](../../vacuum/paper/main.tex). Those inputs include unaudited claims. A reproducible build does not establish them.

## Diagnostics and controls

| Test | Outcome | Control |
| --- | --- | --- |
| [Dark trace](dark.py) | At k = 2, order (6, −1), the minimum occurs at j/jc about 0.6344253. A radial linear combination with zero limiting orbit coefficient has nonzero displaced weighted RMS with fitted exponent 0.49971. | Freezing the trace would give zero. Using uncorrected azimuth misses the cancellation by about 0.00056. The untuned test has fitted exponent 0.00041. |
| [Time anchor](anchor.py) | A packet in [3D, 4D] gives averaged leakage with order 1/2 in the inverse width. | Its sharp time-zero endpoint has leakage 0.0676712 even as D grows. The input is normalized in time L². It is not a counterexample to estimates with an additional uniform time bound. |
| [Matrix](matrix.py) | Directional finite differences in Cartesian variables agree with the full angular matrix derivative to better than 10⁻⁷. | Freezing the axis fails on transverse changes. Orthogonality applied after multiplication by an oscillating velocity gives 1.29285 instead of 1.77285. |
| [Margins](margins.py) | Exact fractions check the scale inequalities for even orders up to 512 including the limiting λ. | Changing the bandwidth exponent from 10τ to 8τ in the correction loses the strict source margin. The same occurs below the limiting density exponent in the tested example. |

The matrix diagnostic uses model coefficients smooth in energy and squared angular momentum. A first variation almost parallel to the original angular momentum gave a 1.1 percent frozen-axis error at degree two, below the deliberately large control separation. The recorded variation is transverse. The dark trace uses the project stellar integrator and independent turn quadrature. It does not test membership in the interacting kernel.

The [reproduction script](reproduce.sh) compares all four logs byte for byte, rejects TeX warnings and box diagnostics, and compares the extracted text of the shipped and rebuilt PDFs.
