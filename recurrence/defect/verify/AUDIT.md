# Checks on the quantitative transfer proof

13 December 2026. This is an author audit of a proposed argument, with independent review outstanding. The tests do not check existence of a self-consistent two-sided pulse.

## Analytical checks

* The convex energy inequality on the support enlargement gives the true L² energy increment after division by d on fixed interior bands only. Dividing D by d² gives the exponent 7 + κ, and taking the square root gives 7/2 + κ/2. The argument never needs a positive lower bound for −G′ at the stellar surface.
* Truncating the map at scaled times ±20(1+|log δ|) preserves exact symplecticity. The two tails are bounded in the increments themselves divided by d. The small factor in front of the singularity in Lemma 2 is chosen after the moment order. Taking an infinite-time derivative or first taking a supremum over impact parameters would require a different bound.
* The bracket uses a normalized shell measure of order one. Moving its test into frequency variables includes the smooth Jacobian. A cutoff at the resonant divisor costs δ/h times the norm being estimated. This term is retained when solving the quadratic bound. The small-shell estimate uses Morrey on five variables for most energies and a Hölder integral for curves. On the bounded small-speed region the two operations avoid evaluating an Lᵖ derivative on an exceptional loop.
* The defect substitution uses [Transmission Theorem 1](../../transmission/paper/main.tex) with strip width one. In its §8 the separate outward estimates precede gluing the primitives. Their gluing is replaced by an explicit jump calculation. The final time multiplier proof is [XXII §4](../../square/paper/main.tex) with the two boundary terms in §5 of this note. In [Work §7](../../balance/paper/main.tex) the width √ε is replaced by δ^(3/10), which tends to zero more slowly than ε.
* The relative error in [Work Proposition 6](../../balance/paper/main.tex) is absorbed only with a strict exponent margin. The theorem is silent about the bound with κ exactly zero. All uses of small losses are for a fixed positive κ.

## Numerical checks

| Check | Positive observation | Failing comparison |
| --- | --- | --- |
| [Crossings](crossings.py) | Direct radius integrals on four actual stars recover the predicted log slope 1.74077656 for 1/r on a central pass. | Replacing 1/r by its square increases the integral by a factor about ten for a tenfold reduction of the impact parameter. |
| [Cycles](cycle.py) | A Cartesian orbit ensemble in a prescribed nonspherical tide at k = 2 preserves each tested action integral within 2 × 10⁻⁹. The pulled-back energy and three angular momentum components commute within finite-difference error. | An added nonsymmetric shear breaks both tests. At the smallest angular momentum the mean outgoing length is 0.03161 while the action is 0.01715. A nonexact translation on a cylinder illustrates the missing mean. |
| [Jump](jump.py) | Two outgoing Gaussian primitives give direct complex quadrature and the full twice-integrated formula agreeing to about 3 × 10⁻¹⁶. | Omitting the linear or quadratic boundary terms gives errors 1.77 or 0.58. Reversing the quadratic sign gives 1.16. |
| [Powers](powers.py) | Rational arithmetic checks representative margins. A narrow packet translated out of the divisor strip obeys the derivative estimate. | Ignoring the central strip misses nearly the entire packet. At b = 7/2 the work margin is zero. |

The stellar scripts reuse [stellar.py](../../square/twist/verify/stellar.py), so their checks of derived identities are not independent validation of the integrator. The scripts and logs are hashed. The reproduction script also checks the named input files, a warning-free three-pass LaTeX build and equality of PDF text.
