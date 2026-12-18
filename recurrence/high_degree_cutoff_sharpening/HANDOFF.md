# Reentering the high-degree calculation

**Question answered here**  
Does a nonzero finite-energy field at real frequency \(\omega>0\) solve the occupied, attractive linearized Vlasov–Poisson problem at either normalized polytrope in any degree \(\ell\ge3\)? Theorem 1.1 of the [manuscript](paper/main.pdf) gives a negative answer by a computer-assisted comparison. The result awaits independent audit.

## How to read the proof

1. Start at the two formulas for the apsidal angle in Section 2. Track the phase measure and the opposite-index convention through the response identity. There is one representative with positive signed frequency. A level of positive frequency is regular along one of two directions. The weighted phase norm gives a trace on interior resonances.
2. Read Lemma 3.1 before the numerical inequalities. The key variable is the excess \(D=\omega^2/(\nu^2-\omega^2)\). It obeys \(D'=2\eta D(1+D)\) with \(\eta=-(\log\nu)'\). Completing the square with \(J(D-K)_+\) leaves the cost \(\min(D,K)\) and a derivative only on \(D>K\). This avoids counting nearby radial harmonics one by one.
3. For class O, increase the apocentre at fixed pericentre. For N, decrease the pericentre at fixed binding energy. The different end conditions handle equality at limiting boundary frequencies without postulating a boundary trace. A 512-bin envelope retains the angular twist, period derivative, normalized turning gap and apsidal denominator on the same local boxes. Only the threshold needs the running envelope. The active derivative uses the local reciprocal rate.
4. In Section 4, pair opposite indices before extending over all Fourier orders. Take one maximum of the two undifferentiated prices, add the two derivative costs and apply Parseval. The exact angular second moment gives the common argument for all degrees at least 11. Coarea at fixed radius cancels the time normalization \(T\) and the turning gap in the N price. The remaining \(1/a\) and surface contributions have separate analytic integrals.
5. For finite degrees verify the scalar square on each radial cell including both endpoints. Degree 3 would fail a direct coefficient test in both stars. The exterior term is retained. The linear radial multiplier supplies the needed comparison.

## Useful entry points for a skeptical reader

- Check the sign of the boundary term and the jump terms in Lemma 3.1. In class O the lower drift runs from the circle and the two upper envelopes run from the surface. In class N the running maximum is over smaller pericentres with one consistent energy bin for each actual ray.
- Check the distinction between the lower bound on a threshold used to skip a derivative and the upper bound used to price the field. See `offers` in [bands.cpp](verify/bands.cpp). Unrestricted tails retain the ordinary cost. Negative-index tails for finite degrees are checked against the joining frequency.
- Verify the factors of two in the phase measure, the log-radius derivatives of \(\kappa\), the angular average and the coarea formula. The angular derivative is at fixed time angle. For small pericentres the log-\(a\) estimate uses the regular formula for the azimuth. For log-\(b\) it uses polar coordinates. Those estimates have different proofs.
- Check [curve.h](verify/curve.h) against Appendix A. Both sides of the circular centre have half the weight after subtraction at the centre. The stronger bounds are taken only after bracketing the centre, allowing the full centre tile on both sides.
- Check [local.h](verify/local.h) and [mesh.h](verify/mesh.h) against Appendix B. The angular sectors are equal in \(\sin^2 x\). The full interval of sectors intersecting a radial cell is required. The near-axis and surface estimates must remain valid on partly occupied boxes.

## Closest tests

The smallest exact value of \(e(Q-(rz)')-z^2\) occurs in degree 3 in each star. Cell and band indices start at zero. The threshold for this expression is zero. These are margins for the recorded witnesses, with no interpretation as spectral distances.

| \(k\) | Frequency band | Radial cell | Endpoint | Lower bound |
|---|---|---|---|---:|
| \(3/2\) | \([190,191]/256\) | \([369,370]/128\) | Left | 0.00005746 |
| 2 | \([177,178]/256\) | \([292,293]/128\) | Left | 0.00005304 |

The smallest **multipliers** occur in different bands, 109 and 112. Page 2 plots these latter bands. The exact [integer log](verify/logs/integers.log) contains every degree's minimum polynomial gap as a rational.

## What remains

The finite-degree checklist from 3 through 10 is empty after this calculation. The single high-degree estimate begins at 11. A further uniform optimization might shorten the ledger but is unnecessary for the result stated here. An independent reader should first check the analytic comparison and the correspondence between its local bounds and the binary64 code, then run the full [verification](verify/AUDIT.md). Exact reassembly shares the coefficient enclosures. Direct Arb spot checks share the profile solver. Neither substitutes for proof review.

This directory neither modifies nor validates any lower-degree study. No new claim about the zero-frequency subspace or damping follows here. The local receipt remains pending. No registry update or external review was requested for this successor.
