# Supplement XI self-audit

The proof imports the fixed-frequency and analytic work in V–IX. It does not infer an inverse estimate from a numerical rank calculation.

## Arithmetic checks

- [bounds.py](bounds.py) uses exact rational arithmetic. Machin's identity and alternating Taylor brackets enclose the tangents over the full rational interval. It checks the gamma-ratio bounds after squaring the positive quantities, both small-positive subintervals and every coefficient of the negative-branch polynomial. Its [log](bounds.log) shows the smallest shifted coefficient is 173/400. No sample of roots is used.
- [pivot.py](pivot.py) inverts the turn map by a formal power recurrence with independent higher stellar coefficients. It checks the top coefficients through order four, removes the two regular columns via a determinant and substitutes the first-pivot equation into the cubic. A deliberately wrong cubic must fail. See [log](pivot.log).
- At \(r=1\) use normalization or the original rising ratios. At \(r\ge2\) the extra comparison is needed only for \(q=r-1+2j\). When the regular column at \(r+2\) is absent the same eliminated combination is still valid. Division is only by known nonzero quantities. Previously solved terms are subtracted at each of the four levels before interpolating. There is no assumption of a common regular Taylor series across levels.

## Finite power accounting

| Step | Power in \(s=1+\sigma\) | Why it matters |
| --- | --- | --- |
| Initial small dual data | 30000 | Fixed roots and bounded analytic chains preserve the index. |
| First sector depth | 5500 | Squaring the sector costs twice the depth exponent, leaving 19000, above \(3\cdot5500\). |
| Short and long orders | 3, 210 | The amplification bound has exponent at most 60 or 4200 respectively. |
| Extraction gap | 4870 | The loss from the threshold separation is \(3\cdot210\). This leaves room to retain error index 4800. |
| Analytic continuation of the collapsing integral | 210 then 82 | Fixed-radius Taylor truncation limits precision, then depth 64 costs 128. |
| Final competition | 67 versus 66 | The short expansion gives the negative power \(3+64\). The Gronwall cost uses \(2+64\). Its prefactor uses the short run only. |

The central review risks are the sector opening, the derivative operation count and independence of the short normalization from the expensive long comparison. In particular it would be invalid to carry an amplification of index 4200 as a bound on the actual continued test into the last sector. Its actual size follows from the initial representatives and short normalization. The two arithmetic programs do not certify the functional-analytic inequalities.

The separate IX reading copy now uses the crude residual bound above half the cut, as recommended by the X referee.
