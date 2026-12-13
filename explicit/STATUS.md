# A four-level comparison and explicit scattering parameters

12 December 2026 · Supplement XI · New research manuscript awaiting independent review

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Self-audit](verify/AUDIT.md) · [Review guide](HANDOFF.md)

## Result

The proposed theorem permits the specific index \(k=(1+\sqrt6)/2\) and spectral power \(p=32768\), yielding a superexponential exponent \(32768/32767\) for selected outgoing data. The rate exponent comes from the deliberately conservative bound \(\exp(C(1+|\sigma|)^{30000})\) for the high-frequency cost. The proof also applies when \(4.2247\le k+5/2\le4.2248\) and \(\operatorname{dist}(2n(k+5/2),\mathbb Z)\ge c n^{-2}\) for all positive integers.

The change to IX uses four physical period levels. An additional cubic coefficient separates the unknown in the event of a small first comparison. This bypasses the extra gamma-function root exclusion in this interval. It leaves the original single-pivot question untouched. Two finite truncations then replace the arbitrary polynomial orders in IX.

This is explicit in the stellar index and power. It gives no numerical cutoff degree, frequency threshold, smallness factor or onset time. It still imports the geometry, local analytic estimates, functional lift and compact-frequency construction of the previous manuscripts. X transfers the prescribed signal to a nonlinear solution. The [forward paper](../forward/paper/main.pdf) is logically separate.

## Review status

The [independent Codex review of X](audit/REVIEW.md) found no blocking issue given the prescribed signal. A minor finite-cutoff overstatement in the IX reading copy was corrected in the separate [clarified IX](clarified/main.pdf). See [diff](clarified/clarifications.diff) against the original. Neither XI nor the forward paper was part of that review.

Use `sh verify/reproduce.sh` here to check the manifest, exact arithmetic programs and both LaTeX builds.
