# Proof inputs

The [source](paper/main.tex) works at a fixed isotropic Lane–Emden star with kinetic exponent \(1<k<7/2\). It uses no point mass, no numerical premise, no assumed apsidal derivative and no absence-of-eigenvalues assumption. Angles refer to radial motion. The occupied-action estimates are per star.

For the final-state construction the main specialized external calculus is [Rainer and Schindl, Equivalence of stability properties for ultradifferentiable function classes](https://arxiv.org/pdf/1407.6673), Theorem 1 and the Banach space estimates of §3, Propositions 1–2. The convention with a factorial extracted uses \(M_j=(j!)^{\sigma-1}\), \(\sigma>1\). In particular the sequence is log convex, composition is stable and the derivative shift costs at most an exponential. The local implicit map uses bounded inverses on spaces of continuous functions. The remaining bibliography in the manuscript gives context. No external spectral or nonlinear stellar theorem is invoked as a premise.

For the forward results in §§11–13 readers can omit the Gevrey argument. The inputs are the radial orbit formulas in §2, the radial inequality of Lemma 4, the unitary group at the unperturbed star in §6 and elementary classical evolution at the start of §7. The arguments use the spectral theorem for self-adjoint operators, the compactness of the localized Newton gradient proved in §11 and basic Fourier analysis. In particular §12 supplies a proof of the high-frequency assertion. The statement is for the zero-orbit-mean spherical space.

## Historical inputs

The starting point is the projected variation problem for stellar rearrangements. The nonlinear terminal estimates adapt the radial proof strategy of the earlier delayed pulses manuscript. The estimates used here are included in full. The following SHA-256 values identify local companion sources relative to this directory. Reproduction neither reads those files nor checks the other packages.

~~~text
c1bf27e9c36eee95fa4b0fb7d5a66f2206360ca048bcafd43aee8c092ce0079a  ../winding/paper/main.tex
51ee3b7623fcbc0f8ba71a60f3d2f4248845a064327fe12b2e5d0f1bcb8fddef  ../../pulses/paper/main.tex
~~~

All eleven diagnostic programs and two helper modules are bundled here. They do not use a data download or a hidden reference orbit file.
