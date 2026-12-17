# Inputs and scope

[Draft](paper/main.pdf) · [Scope](STATUS.md) · [Author checks](verify/AUDIT.md)

## Companion manuscript

The packet includes the unmodified [PDF](inputs/passages.pdf) and [source](inputs/passages.tex) of *Repeated central passages and confinement of a compact star*. The preceding review archive has SHA-256 `e4c5d23eac00050e61b9bb8aaf4402a6cd4af531245b2785f6f32516ee5d5ca4`. Both included files were compared against the originals. The input is a research draft. No independent certification of its maximal estimate is assumed.

| New result | Input from the companion |
|---|---|
| Lemma 2 | The signed exterior work estimate from §2, rederived here at the end of §9. |
| Lemma 3 and Theorems 1 and 5 | The stellar specialization of Lemmas 3–5 on regular low momentum levels, especially the maximal energy bound in Lemma 5. The cutoffs are logarithmic and the reference snapshot error is zero. Proposition 7 supplies stellar twist including levels near circular motion when the whole chart is used. |
| Theorem 6 | No maximal estimate. The turn argument on the cut chart, differentiated sensor, weak identity, Fourier inequality and weighted count are in the new text. |
| Theorems 7–10 | The near prediction or its spectral consequence. The alternative exponent below \(2/3\) in Theorem 10 uses the direct argument, the shell calculation and the stellar chart. Uniform upper and lower twist on the extended chart used there follow from the elementary calculation of Proposition 7. |
| Theorems 11–14 | The maximal estimate for (40) and stellar chart bounds. The incidence, Fourier localization, planar turning estimate and passage to a scalar test are new arguments. Equations (53)–(54) alone use elementary convolution, free Fourier translation and stellar change of variables. |

The earlier delayed launch theorems, rough snapshot theorem, compactness conclusions, prescribed pulse construction, and any claims about the full three-dimensional spectrum are unnecessary for this chain. Proposition 9 of the companion explains a limit of moment arguments. Its mass trajectory is outside the Vlasov class.

The data are assumed to give a classical spherical solution on the times used. The proof invokes no apsidal precession sign, arithmetic exclusion, finite numerical certification or new existence result. There is no claim uniform in the Lane–Emden index. For background the [linear gravitational damping problem with a central point mass](https://arxiv.org/abs/2505.14856) has a different setting. No estimate from that work enters these arguments.

## Reproduction

Use a POSIX shell, shasum, cmp, pdfLaTeX, AMS and Latin Modern fonts, geometry, mathtools, mathrsfs, microtype, xcolor, fancyhdr, hyperref and pdftotext. The verification interpreter is /Users/maxf/miniforge3/bin/python3 with NumPy, SciPy and SymPy. The scripts import the two local support modules in verify. Bytewise numerical text comparisons and PDF text extraction can depend on versions. No remote service is needed.
