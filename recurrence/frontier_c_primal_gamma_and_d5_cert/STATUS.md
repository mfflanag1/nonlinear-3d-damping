# Frontier C · The outgoing field and two signs

[Manuscript](paper/main.pdf) · [Reentry](HANDOFF.md) · [Checks](verify/AUDIT.md) · [Native output](verify/caps.log)

**Research draft, 19 December 2026. Independent proof review pending.** This is a new computer-assisted proof on the explicitly inherited [input set](verify/INPUTS.sha256). The author calculation removes the local field hypothesis of 16B. The proof includes analytic estimates in the manuscript. Replaying the numerical checks alone does not verify those deductions.

For the pure compact star in the central units of Release 42, throughout \(1<k\le1+10^{-14}\), the outgoing solution for a unit gap potential satisfies the following bounds.

| Quantity | Bound |
|---|---:|
| Real part of the full outgoing form on the unit sphere | at least 0.22 |
| Primal residual at the auxiliary rational field | below 0.060 |
| Full energy distance from the auxiliary field to the 16B center | below 0.020 |
| Full energy distance from the true outgoing field to the 16B center | below 0.300 |
| Margin to the local 0.350 hypothesis | greater than 0.050 |
| Physical \(G\) | [0.1085302, 0.3378723] |
| Physical \(D_5\) | [−0.0008846904, −0.0000099602] |

With \(N=2\lambda^2\), \(\Gamma(h)=\lambda G/N>0\). These signs are unconditional relative to the stated stellar, mode, spectral and arc inputs. They require neither an assumed field accuracy nor the unfinished dual tests in v8. The rounded decimal −0.000010 would round the upper endpoint inward. Use the ten-place bound above.

The negative fifth-order correction means enhanced **initial** loss in the ordered limit of 16B, under its dynamical premises. Nonlinear radiation decay, the sign of the ninth-order term, late-time turnover and Rung 7 remain open. No earlier audit applies to the new proof. No speedup ratio is claimed.

From this directory run

```sh
sh verify/reproduce.sh --higher --with-inputs
```

The two serial passes check the same rational caps, the 16B signed arc, direct imports, mutations, PDF bytes, package files and the pinned input inventory. The local [milestone](milestone.json) remains unfiled. There is no shared-registry action or submission authorization.
