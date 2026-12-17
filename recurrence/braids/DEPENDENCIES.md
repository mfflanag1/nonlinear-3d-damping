# Proof inputs

The necessity results in [the source](paper/main.tex) include the arguments used for the stellar period derivative and radial variance in Appendix A. The first part of §9 through the stability estimate uses only these elementary inputs and conservation. Sections 1–10 do not invoke the nonlinear terminal constructions, a numerical certificate or a spectral hypothesis.

## Sources and examples

* The appendix reproduces the period calculation in §4 of [Force relaxation and linear growth of phase variation](inputs/main.pdf) ([source](inputs/main.tex)). That paper's single-orbit necessity assumes an integrable error and allows unbounded spatial extent. The current single-orbit result works with mean square fitting on growing intervals and assumes a fixed phase box instead. The earlier manuscript is included for comparison.
* The variance proof uses the orbital projection argument of Lemma 4 of [Rapid damping with prescribed observations in a compact star](inputs/traces/main.pdf) ([source](inputs/traces/main.tex)). It needs the angular momentum slices. The related [Lemou–Méhats–Raphaël article](https://arxiv.org/abs/1007.4095) and [Drivas–Elgindi–Jeong article](https://arxiv.org/abs/2305.09582) are context for stability and winding.
* Proposition 12 takes the finite terminal approximation and its limit from Lemma 4 of [Delayed relaxation of a compact star](inputs/rate/main.pdf) ([source](inputs/rate/main.tex)). It uses the forward half of the construction with a small change of histogram. The long backward delay bound in that manuscript is unnecessary here. Its proof uses the high-frequency radial response of [Material levels and repeated force pulses in a compact star](inputs/levels/main.pdf) ([source](inputs/levels/main.tex)) §§2–3 and the flow and two-observation estimates in Rapid damping, Lemmas 7–8.
* Corollary 13 uses the exact-area graph construction of Rapid damping, §§3–7, in particular Proposition 5, Lemmas 6–8 and Proposition 9 and its boundary paragraph. It needs no finite prescription theorem or global assertion for the initial shear.

All four earlier sources and PDFs are included at their original hashes in [the input manifest](verify/inputs.sha256). The optional applications remain subject to those proofs. The reproducer checks text and diagnostics, without checking theorem dependencies mathematically.
