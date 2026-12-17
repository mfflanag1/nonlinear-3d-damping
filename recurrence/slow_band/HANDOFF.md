# Review order and next experiment

[Status](STATUS.md) · [LaTeX](paper/main.tex) · [PDF](paper/main.pdf) · [Author audit](verify/AUDIT.md) · [Inputs](DEPENDENCIES.md) · [Target](notes/CONTRACT.md)

## Read three proofs first

1. **The slow part, pp. 2–8 and Appendix A.** Try to break Lemma 4 by ending observation at an arbitrary time. The prescribed exterior force is constant while the exterior phase law continues to move. Check the mismatch and the two tail integrations before absorbing the error. The derivative in Lemma 2 controls only the radial endpoint. Test whether any estimate actually uses a higher derivative of the potential frozen at the observation. Check the first and last visits near the central phase point and the limiting energy argument separately. The energy criterion in Theorem 6 loses a logarithm at center crossing.
2. **Theorem 16, pp. 22–23.** This is the shortest test of a broad uniform decay strategy. One needs just the free current estimate (25), the small-current implication, stability and the moving height integral. Check the order of the two small parameters, the nonzero current at the center of the delayed packet and why a bounded signal equal to its local average on the whole real line must be constant. Try replacing the exact rearrangement by a law with nonzero orbital mean. The proof does not control later support beyond the indicated interval.
3. **Theorem 15, pp. 17–22.** This is the most technically exposed new claim. Check (40)–(41), the localization of the velocity averaging estimate, the split at \(y=T^{-3/50}\), the coefficient and sign of (52), and approximation by a launch whose temporal frequencies lie in the plateau of the multiplier. In particular a nonzero response to an arbitrary forcing pulse is insufficient. The dressed field must come from a launch. Check whether both approximation errors are \(o(\varepsilon T)\) with the limits in the order used. This theorem assumes (S).

## Further checks

* For Theorem 8, the potentially dangerous cancellation is another harmonic meeting the vacuum. Verify Lemma 10 at exact endpoint coincidence and the angular sublevel bound. A high-frequency resolvent estimate is used only after fixing the harmonic, before narrowing the angular momentum support. The pointwise radius in the density reading determines the frequency, so a simultaneous representative is necessary.
* For Theorem 12, check (27)–(29) in the thin circular strip, especially the distinction between changing the outer turn at a fixed angle and at a fixed observed radius. The harmonic sum uses \(\sum_{m\sim\lambda}1/|m|\), not a count of order \(\lambda\). Check the time-directed inverse and its action on the sum of local Lorentz norms.
* For Theorem 14, narrow the annulus only after selecting a frequency band. Test that the other harmonics cannot cancel the first one. The prescribed spatial density need not be a transported law. Keep this separate from Theorem 15.

## Research direction

Try to prove (31) and (32) on self-consistent stopping intervals under (S). They concern the integrated initial signal and a uniformly vanishing delayed response to test inputs. The second is weaker than any particular power above a half in (34). A weighted estimate with \(1/2<s<\min(97/100,k-1/2)\) would still be sufficient if paired with (33). Alternatively estimate the integral in (30) against the actual current without taking a supremum over arbitrary test columns. A long-delay signal from a prescribed kick is not evidence for a self-consistent fixed positive force gap. Uniform bounds near the star with no weight on late inputs cannot be justified by closeness of the potential alone.

If studying smoother initial classes instead, the energy test (16) remains available. Identify the actual topology first. A phase \(C^1\) tolerance does not bound higher derivatives of the delayed launches. Never use the open-class conclusion as an assumption for a long stopping interval.

## Reproduction

From this directory run the following in the reference environment.

    sh verify/reproduce.sh

The strict runner checks the three manifests, reruns six diagnostics, compares logs byte for byte, compiles three times in a scratch subdirectory, checks for warnings, and compares extracted PDF text. The included earlier manuscript supplies context. Only the new paper is rebuilt. Do not edit a pinned original when reviewing.
