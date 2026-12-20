# Frontier C 16B v2 · Signed radiation and folded levels

19 December 2026 · Research draft · Independent review of v2 pending · **Rung 7 OPEN**

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Native result](results/sign.log) · [Checks](verify/AUDIT.md) · [Input versions](verify/INPUTS.sha256)

## Changes in v2

The [independent review of 16B v1](../independent_audit_frontier_c_16b_d5_sign_gemini_20261219/REVIEW_FRONTIER_C_16B_D5_SIGN.md) identified a false radial interpolation and three gaps in the proof of Proposition 2. This version uses Repair B throughout. In [equation (4.8) and Lemma 4](paper/main.pdf#page=16), the weight \(17/20\) pairs with \(A^{13/20}D^{7/20}\) for \(D=\|KR\|_X+\varepsilon A\). The window coefficient \(H_*^{73/40}A\) tends to zero for every stated \(\delta\). Proposition 2 now treats the slice operators before contraction, continues the actual norm-continuous trace by cutoff and Bernstein approximation, and justifies the full work calculation under (W). The results retain their numbering and hypotheses. The [check record](verify/AUDIT.md) distinguishes the prior review from the checks on this version.

## Conditional sign

**The enclosure selects initial enhancement if the field estimate below holds. Its verification for the physical solution remains open.**

[Theorem 1](paper/main.pdf#page=3) uses the pinned stellar, mode and bare-drive bounds for \(1<k\le 1+10^{-14}\). The analytic interval of 15B extends to \(1+10^{-4}\). The numerical implication covers only the smaller interval.

Normalize the gap potential by \(\|h_{\rm u}\|_X=1\), \(\|V\|_X=\|rV'\|_{L^2(dr)}\). Require a solution \(W_{\rm u}\) of the outgoing equation (1.1) with that quadratic source and

\[
  \|r(W_{\rm u}-W_{\rm app})'\|_{L^2(0,3.2)}\le0.35 .
\]

Equation (2.1) specifies the trial derivative by [84 complex integer coefficient pairs](native/cheb84.dat). A full \(X\) error at most \(0.35\) suffices. The trial is a fixed center. No accuracy of the method used to find it enters the implication. A dual field residual or a scalar lower bound on radiation does not imply this complex field estimate.

| Quantity | Computed outer enclosure under the field estimate |
|---|---|
| \(D_{5,\rm u}\) for the unit source | \([-0.10717839,-0.00120950]\) |
| Factor \(\chi\) taking the unit-source trace to the physical trace | \([0.30124179,0.30141928]\) |
| Physical \(G\), with \(N=2\lambda^2\) | \([0.1085302,0.3378723]\) |
| **Physical \(D_5\)** | **\([-0.0008846904,-0.0000099602]\)** |
| Physical \(\lvert D_9\rvert\), including the first overtone | \(<4.6\,10^{-10}\), sign unresolved |

The 128-bit and 192-bit executables serialize identical outward-rounded results. Both use FLINT/Arb in native C with single-thread checks. The direct imports and dependencies are audited. At a tolerance of \(0.40\) the enclosure spans zero. This says only that the present estimate loses the sign there.

The physical trace enters as \(\nu^2[(\operatorname{Re}r_*)^4-(\operatorname{Im}r_*)^4]\) inside the integral. With \(s=\varepsilon t\), the normalized difference of \(|z|^2\) from the reciprocal prediction tends to \(\lambda D_5/(120N)\) after division by \(\varepsilon^3s^5\), first \(\varepsilon\downarrow0\), then \(s\downarrow0\). Under the hypotheses this coefficient lies in \((-6.4\,10^{-6},-6.8\,10^{-8})\). The negative difference means more initial loss of mode energy. The sign statement uses the short-time theorem of 15B and is independent of the longer continuation hypotheses below.

## What continues through folding

Use the canonical pure-star launch of 15B at \(1<k\le1+10^{-4}\) with its stellar inputs and outgoing compatibility.

- [Proposition 2](paper/main.pdf#page=8) proves global existence for every finite temporal truncation of the matched equations. It retains continuous slice labels and the full angular and detuning transport in every active cylinder. A characteristic integral gives \(0\le\mathcal H(s)\le C(s+s^3)\) independently of the temporal cutoff. Scalar compactness does not prove continuation of the full wave system.
- [Theorem 3](paper/main.pdf#page=12) is a conditional comparison to the autonomous solution on any fixed \(0\le s\le S\), allowing folded levels. **(W)** requires continuation of the full matched waves with \(\sum_p e^{\sigma|p|}\|H_p\|_{C_s^1 C_{x,v}^1}<\infty\) on the enlarged band for some \(\sigma>0\). **(G)** requires every point frequency on the zero-mean energy space to lie outside all occupied harmonic bands including the edges. The carrier gap alone is insufficient. These hypotheses are unverified for the requested multi-period comparison.
- Under those conditions, for \(0<\delta<1/10\), the phase \(L^2\) comparison error is \(O_{S,\delta}(\varepsilon^{2-\delta})\), and \(|z(t)|^2=\varepsilon^2-\varepsilon^3\mathcal H(s)/N+O_{S,\delta}(\varepsilon^{7/2-\delta})\). Each fixed sliding-window field after compression has error \(O_{S,p,\delta}(\varepsilon^{1/5-\delta})\) in the second-order scaling.
- [Proposition 5](paper/main.pdf#page=19) proves overshoot of the limiting work for the imposed principal wave when \(G>0\). A sufficient inequality to pass a reversal to the coupled star has not been verified.
- [The three comparison grids](diagnostics/principal.log) retain feedback only at \(p=2\) and use \(k=1\). On the finest grid the scaled work falls from 7.932 at scaled time 9 to 4.921 at 12 and rises to 9.186 at 18. This exploratory calculation omits generated temporal lines and has no continuum error bound.

The coupled physical turnover and saturation questions remain open. A fixed \(S\) comparison does not justify taking \(S=c/\varepsilon\), as would be required for a fractional verdict on \(t=c\varepsilon^{-2}\).

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1. Equation | Classical isolated three-dimensional gravitational evolution with spherical symmetry. |
| 2. Reference | One fixed pure star in the analytic range. The comparison grids at \(k=1\) have no role in this clause. |
| 3. Mass and drift | Canonical transport preserves mass. Spherical symmetry fixes both vector moments. |
| 4. Smallness | Initial phase \(C^1\) distance tends to zero at fixed \(k>1\). |
| 5. Positivity | A canonical image of the connected occupied set. |
| 6. Support | Uniform through the proved finite horizons only. |
| 7. Decision | No infinite same-orbit witness and no convergence on an open set. |

Run `sh verify/reproduce.sh --with-inputs --higher` here for both precisions. The [receipt](milestone.json) is local and unfiled.
