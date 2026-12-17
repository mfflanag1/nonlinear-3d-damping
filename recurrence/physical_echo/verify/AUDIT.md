# Author audit · 15 December 2026

[Statement](../STATUS.md) · [Proof](../paper/main.tex) · [Independent review guide](../HANDOFF.md) · [Run checks](reproduce.sh)

These are internal checks. No independent proof review, interval certificate or simulation of the full nonlinear stellar problem is claimed. There is no external spectral assumption.

## Analytical checkpoints

* The signs use acceleration \(F=-\partial_r U\) and \(V_b'=b\). With the phase weight \(P\), \(C h=F_{P h}\), \(\mathcal J b=w b\), and \(-C\mathcal D=\mathcal J^*\). The filtered field is a real scalar functional with zero integral. The desired vector force gap follows by subtracting the value at the center of a finite window and then using translation parity.
* The scattering calculation only needs the retarded kernel on an isolated high band. Its \(L^1\) approximation by a smoothed kernel is proved in Appendix B. The incoming and outgoing waves have equal norm including feedback by conservation and compactness. Applying the same argument to a cross term does not require weak-limit solutions to have decaying fields.
* The bulk field can be replaced only after the energy calculation in Lemma 8. Two projections, weak control of the orbit mean and the strict factor \(3/4\) suffice. In particular the proof does not take a large-time limit in the square of a weakly convergent state. First approximate the single outgoing vector, then apply the bounded train operator. Derivative costs involving the length or spacing disappear in the inner limit.
* In Lemma 9, use a height truncation only on the compact test region, where \(P\) is bounded below. Estimates on the discarded tail use the energy comparison to the two packets. Taking absolute values of all train coefficients before this comparison would introduce a factor \(\sqrt N\). The time integrals are justified by bounds independent of the scaled time and reverse Fatou on a fixed finite interval.
* For the matched center, the initial cross term contains \((g_N,c_N)=0\). Off center this term is generally nonzero. It cancels part of the pre-focus contribution, giving a difference of outgoing and incoming profiles. The echo is read at twice the displacement of each injected wave. The finite factor is \((t-T)/T\).
* The integrated physical current obeys \(\int_0^{3T}\|J\|_X\le C\delta\) even on the long trains. The large norms in Theorem 13 are normalized differences or the true variational solutions. The mean value theorem uses a finite cutoff of the current measurement. Taking the derivative of an uncontrolled infinite-time integral would invalidate the argument.
* The level-area proof recomputes the initial height integral with the rapid phase held at each label. A crude bound for the perturbation of the launch by \(O(\varepsilon\delta)\) would have the size of the echo. The proof for the modified launch retains the single-trajectory bounds only.

## Numerical diagnostics

| Script and output | What is tested | Control and limits |
|---|---|---|
| [product](product.py) · [log](product.log) | Direct Fourier extraction from four Lane–Emden orbits, followed by angle quadrature of the full square of the sum of the two inputs. Maximum relative jump defect below \(3\times10^{-10}\). | Halving the output spacing changes the jump by at least 0.61 in relative units. The outgoing rotation is manufactured. |
| [offset](offset.py) · [log](offset.log) | Seven time offsets on each of four stellar ovals, integrating the leading height budget on each side. Maximum relative discrepancy below \(5\times10^{-11}\). | Omitting the initial term, using a single spacing or dropping the duration factor fails. The imposed phase is an algebra check. |
| [kinetic](kinetic.py) · [log](kinetic.log) | Nonlinear contour evolution in the scalar model below. Four comparisons use the joint and each single-wave run, with the zero solution exact in the chosen coordinates. | An earlier time and a prediction with feedback disabled fail. A scalar model with its own frequency distribution cannot certify the gravitational PDE. |
| [scatter](scatter.py) · [log](scatter.log) | Direct causal solve of the scalar response, then independent projection onto both outgoing harmonics. Relative energy defect below \(5\times10^{-16}\). | Flipping the impulse spoils energy equality. Reversing the offset spoils the time correlation. |
| [observe](observe.py) · [log](observe.log) | A nonsymmetric two-component convolution on a cyclic time grid. Compare the direct response and adjoint, then three compactly cut measurements. | A forward convolution in place of the adjoint and dropping the derivative of the cutoff both fail. |
| [levels](levels.py) · [log](levels.log) | Area graph inversion on three stellar sections against independent quadrature of the intervening heights. Maximum scaled error below \(2\times10^{-15}\). | Freezing at the physical energy produces a spurious term above \(6\times10^{-4}\). The section profiles are manufactured. |
| [height](height.py) · [log](height.log) | Finite differences of the moving height integral including the lower endpoint. | Assigning the instantaneous orbital frequency inside the integral produces a secular error. |
| [visible](visible.py) · [log](visible.log) | Field pairing and current pairing on regular stellar action rectangles for four indices. | Using the undoubled harmonic changes the answer by about 40 percent. No global cutoff or operator norm is certified. |
| [signs](signs.py) · [log](signs.log) | Unequal complementary trains against circular and translated time data, with coefficient counts through 2,000 stages. | A changed sign or unsigned sum spoils the estimates. Equal amplitudes do not give the weak sequence gain. |

## Nonlinear scalar diagnostic

In the auxiliary model, angular speed is \(2-I\) and the torque is \(B(t)V'(\theta)\) with \(V=\cos\theta+0.85\cos 2\theta\). The single field \(B\) is the \(V\)-moment of the phase perturbation. Represent the decreasing background by contours of action \(y\) with weight proportional to \((1-4y^2)_+^8\). A contour at \(I=y+z\), parametrized by its initial angle, contributes the integral of \(Vz\,d\theta\) by an oriented area identity. The code evaluates this integral from the moving contours and applies the resulting kick to all contours. The diagnostic uses a Gaussian time filter and a finite angular grid. There is no imposed switch of the scattering phase in this test.

An independent linear calculation uses the convolution symbol of the causal model and predicts 0.048262 for the limiting coefficient, versus 0.066021 without linear feedback. After accounting for the finite observation length, the contour values range from 0.048398 to 0.048552. This comparison tests the approximate scale and sign only. The time and angle truncations are not interval bounded.

## Findings during development

1. The first scalar check compared directly to the infinite-delay coefficient while keeping the initial age \(L=42\) at delays 40, 80 and 120. Raw mixed outputs 0.099531, 0.073911 and 0.065337 failed that comparison, including a 35 percent discrepancy at the longest delay. Equation (36) gives the factor \(1+L/T\) at the center. The final test retains the raw values and checks both the corrected prediction and failure of the infinite-delay comparison. The original earlier-time control at offset \(-24\) still saw substantial signal (about \(-0.026\) at \(T=120\)). The new control uses \(-53\) to sample farther from the correlation peak. The shorter simulated delays need not meet the interval conditions of the theorem.
2. The convolution diagnostic first required a wrong transpose to change the scalar result by more than one absolute unit. Its actual change was 0.901 units, about 32 percent. The dimensionless control now requires a difference above 10 percent. The agreement tolerance for the correct calculation was unchanged.
3. Initial compilation needed the script font package and a split display alignment. The checked PDF has 17 pages. All pages were rendered for visual inspection. No full-system numerical evolution, external review, priority certification, submission or release is represented here.
