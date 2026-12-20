# Author self-audit · Gevrey-gliding obstructions and direct forward horizons at $k=2$

19 December 2026 · [Verdict](../STATUS.md) · [Proof guide](../HANDOFF.md) · Independent review pending · **Global C-POS-HIGH and Rung 7 OPEN**

## Dependencies and claim boundaries

The [35 input fingerprints](INPUTS.sha256) pin all read-only local predecessors, including Stream B, 15A, 14B, Shot 12A, Shot 7 v2, radial embedded exclusion, smooth linear rates, rapid radial damping, and the campaign contract. The classical existence and Landau-damping references in the bibliography require no network access during replay. No earlier computer-assisted spectral certificate is rerun here. Every new proof is purely analytic conditional on the explicitly stated premises (Propositions 1, 4, 8, Lemma 9, Theorem 2, raw Theorem 6, and Theorem 10 are unconditional; Theorem 11 uses `(R)` alone; Theorem 5, the dressed remark of Theorem 6, and Theorem 13 use `(H-Per)` and `(H-BS)` at \(k=2\)).

| Potential mistake | Resolution in the draft |
|---|---|
| Claiming global BMM Gevrey closure on the decoupled interior | Ruled out rigorously by Theorem 2 (pericenter-focusing \(O(T)\) glided frequency jump and 5-line homogeneous norm no-go) and Proposition 4 (frequency-ratio, \(|\nabla r|\), \(O(l)\) shift, \(t^{-7/2}\) Volterra kernel, and fixed-well static harmonics). |
| Using \(p_0=1\) or compactly supported real-analytic data in Theorem 5 | Explicitly restricted to \(g(0)\in\mathcal{G}^s_c(\mathcal{P}_{\mathrm{int}})\) (\(s>1\)), \(\Pi g(0)=0\), and \(p_0>m\ge 1\) (excluding \(n^2 x_*, n^2\Lambda_*\)), with explicit non-degeneracy \(\alpha_m,\beta_{p_0}\) and automatic open-dense \(\beta_{p_0}\ne 0\) for large \(p_0\). |
| Missing multiple chains or \(n=0\) termination in Theorem 6 | Narrow frequency window (3.5) isolates \(m_j=K-j+1\) uniquely; \(r=4\) linear growth explicitly requires \(K\ge 5\) (\(p_0\ge 6\)) since \(r=4\) at \(K=4\) lands on the mean \(n=0\). |
| Taking \(T_*=0\) in the high-harmonic free packet | Explicitly enforces \(T_*\ge 1+2\sup_{\mathcal{P}_{\mathrm{int}}}|\partial_\ell\theta|_{r,w}|/|\partial_\ell x|_{r,w}|\) so \(\partial_\ell\widetilde{\Phi}\ge c_{\mathrm{tw}}/2>0\) uniformly across \(w=0\) for all \(t\ge 0\). |
| Losing \(\sqrt{\log K}\) or missing \(m=0\) in Terms 1–2 of \(\mathcal{J}_Q\) | Proves turning-point oscillatory Schur Lemma 9 (\(\|S_m\|\le C|m|^{-1/2}\)), keeps \(\mathcal{G}(V)=(\partial_w\theta)V'\) unexpanded (exact shift \(|m-n|=K\)), and explicitly bounds the \(m=0, n=\pm K\) pair with geometric generation decay \(\sum 2^{-g/2}<\infty\). |
| Hiding \(K\)-dependence in \(\|Q(0)\|_{W^{2,\infty}}\) or radius trade-offs | Explicitly tracks \(\|Q(0)\|_{W^{2,\infty}}\asymp\delta K\) in the Lipschitz estimate \(\mu\) (4.16), requires \(K\ge (C_*\log(1/\delta))^{\max(s,3/2)}\), and records the shrinking height \(\delta/K\) and double-exponential radius in Remark 12. |
| Overclaiming visible-probe \(\mathcal{F}\)-norm tracking at \(T=\delta^{-1}K^{4/3}\) | Caught during internal audit: \(\partial_w Q\) has size \(\delta(1+t)\) (not \((\delta/K)(1+t)\)), so \(\|b_1\|_{\mathrm{in}}\) fails at \(K^{4/3}\). Repaired cleanly in Theorem 13: \(\mathcal{F}\)-norm tracking is proved up to \(T_{\mathcal{F}}\ll\delta^{-1}K\), while \(\mathcal{H}\)-norm tracking reaches \(T_{\mathcal{H}}=c\delta^{-1}K^{4/3}\) via the fixed-time transferred estimate (4.8). |
| Inferring nonlinear instability or closing Rung 7 | Remark 7 and the Scope section state explicitly that Theorems 2, 5, and 6 obstruct gliding norms and Born expansions rather than the full autonomous flow, and that both Target C-POS-HIGH and Rung 7 remain open. |

## Finite checks

- [Exact program](exact.py) and [record](exact.log) contain **96 paired rational checks** (`fractions.Fraction` only). They verify \(s_{\mathrm{crit}}=4\) vs flat-torus \(s_{\mathrm{crit}}=3\), Blow 2A amplification and \(K_{l,l}\) compatibility, Hardy Fourier constructive addition vs causal cancellation and \(H^{5/2}\) criticality, causal peak ordering and \(t^{r-3}\) cascade exponents (including \(K\ge 5\) for \(r=4\) and narrow-window uniqueness), turning-point dyadic sum and Whitney triangle tiling, harmonic split sums, all four no-probe horizon exponents, and both visible-probe regimes (explicitly rejecting the failing \(\mathcal{F}\)-norm probe at \(K^{4/3}\)).
- [Numerical program](numerical.py) and [record](numerical.log) contain **19 paired model checks** (Python stdlib only). They integrate the \(k=2\) Lane–Emden polytrope (\(\Omega_{\max}/\Omega_0\approx 8.97 > 8\), rejecting \(k=3/2\)), test Blow 2A pericenter Fresnel focusing and stationary-phase harmonic excitation, test the Hardy one-sided Fourier transform and causal cancellation, verify the standing-wave cascade steps (\(t^{-2}, t^{-1}, t^0\)) against rapid radial-apocenter dispersion, verify Gevrey free-field decay with \(T_*\ge T_0\) against the failing \(T_*=0\) control, and verify the turning-point Schur \(|m|^{-1/2}\) operator scaling.

These scripts test finite models and rational identities. They supply zero proof inputs and neither solve the full 3D Vlasov–Poisson PDE nor verify external spectral certificates.

## Offline replay

Run `sh verify/reproduce.sh --with-inputs` from the package root (or `sh verify/reproduce.sh` to skip external predecessor reads).

1. [The checker](check.py) validates closed sorted membership in [PACKAGE.sha256](../PACKAGE.sha256), receipt bindings in [milestone.json](../milestone.json) (`unfiled: true`, `review.status: pending`), and the digest and count of [INPUTS.sha256](INPUTS.sha256). With `--with-inputs`, it verifies all 35 read-only predecessor hashes and the verbatim third line of the campaign contract in `STATUS.md`, `HANDOFF.md`, and `paper/main.tex`.
2. [The replay script](reproduce.sh) runs isolated Python (`-IB -W error`) on both diagnostic scripts and byte-compares their outputs against `verify/exact.log` and `verify/numerical.log`.
3. Two clean scratch directories each run three offline `pdfLaTeX` passes (`SOURCE_DATE_EPOCH=1797638400`, `FORCE_SOURCE_DATE=1`, `-no-shell-escape`, suppressed PDF dates/IDs). Pass 2 and Pass 3 `.aux` files must agree; final logs must have zero warnings, bad boxes, missing characters, or broken references; all labels, citations, statement indices, and section equation indices must match; every PDF page must pass `pdfinfo`, `pdftotext`, and grayscale `pdftoppm` raster checks; and both rebuilt PDFs must agree byte-for-byte with each other and `paper/main.pdf`.
4. Inventory and input checks repeat before removing the scratch directory. Local checksums establish internal consistency only; independent mathematical peer review remains pending.
