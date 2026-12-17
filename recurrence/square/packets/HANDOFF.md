# Reentry after Forward XXIV

Read [the decision problem](../../../handoff/CODEX.md), [status](STATUS.md), [the proof](paper/main.tex) and [the audit](verify/AUDIT.md). From this directory run `sh verify/reproduce.sh`. The script checks the earlier manifests, runs sequentially with reduced priority, uses one BLAS thread and the project Miniforge Python without bytecode, and builds in [scratch](../../work/square/packets/). Preserve the pinned trees, including this package, in any successor. No automatic external review, pushes or registry writes.

## First unfinished estimate

For \(B=O(\delta^2)\) the phase bound in Proposition 4 supplies \(O(\delta^{3/2+\beta})\) with any \(\beta<5/24\), improved to \(5/18\) as an upper endpoint when \(\alpha\ge1/2\). To apply the whole regular packet argument directly one would need \(o(\varepsilon)\) for the residual in (9), and the corresponding improvement on rows (10), (18). A power beyond \(\beta=1/3\) suffices. The shortfall in the two exponents is \(1/8\) and \(1/18\), respectively. At equality the logarithmic losses still matter.

Start with one compact regular interval, the exact source (8), the signed estimate (7) and the local chart (11). Split phase by resonant channel and by distance to the shifted level. Seek a bound for the product of the force with the resonant part of the transported population after testing against the adjoint. The global phase norm discards this localization. The dissipative second shifts and the real second shifts need different estimates. At a real second shift the row correction (20)–(22) is available. At a dissipative shift there is generally no such cancellation. Do not infer the full square-scale result by taking a sequence of exponents down to zero.

## Independent obstacles

1. The full peak proof under (V) uses a stronger \(o(\delta^2)\) phase input. The power result allows time bursts with duration \(o(1/\delta)\). To bound their peak at the square scale, retain the pairing in [XXIII](../extension/paper/main.tex) (6). The instantaneous polarization may have size \(B\) in the phase norm.
2. For the lower-index monopole, study the weighted one-sided sublevel measure (23) of the actual surface frequency. Interior contacts of order \(m\) give a local exponent \(1/m\), endpoint contacts of order \(m\) give \(2/m\) because the measure vanishes there. Proving these orders uniformly is a separate question. For higher degrees a surface estimate alone misses interior two-frequency critical points.
3. The even nonspherical part can still have zero-frequency power without (V). A weak force return does not supply strong visits in phase.
4. The original objective is one fixed, arbitrarily small, uniformly confined classical star with connected positivity and an absolute force separation along two late sequences after optimizing translations and rotations, or qualitative relaxation on a specified open initial class with selection of a limit. No small-excursion exclusion by itself decides this. A proposed construction must keep early gaps and confinement while extending a single history to later visits.

The author checks and local research receipt record a manuscript milestone. Independent review of XXIV and its inputs remains outstanding.
