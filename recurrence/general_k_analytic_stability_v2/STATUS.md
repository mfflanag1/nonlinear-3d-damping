# Release 28 v2 · Real frequency response through the polytropic interval

18 December 2026 · Analytic research draft · Independent review of v2 pending

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Audit findings and repairs](DIFF_V1_TO_V2.md) · [Handoff](HANDOFF.md) · [Author checks](verify/AUDIT.md) · [Replay](verify/reproduce.sh) · [Manifest](PACKAGE.sha256)

The v1 review identified three local proof gaps and eight exposition or scope issues. This revision supplies arguments and edits for all eleven. The original centered-group argument in §2 is unchanged. The requested zero-finding verdict remains for an independent reviewer to assess.

Theorems 1.1–1.3 use only analytic arguments. The two comparisons to other papers' computer-assisted results are conditional and separate from these proofs. The diagnostics supply no proof inputs.

## Scope and results

We study attractive isotropic Lane–Emden stars without a point mass. Write \(p=k+3/2\), normalize \(y(0)=1\) and \(4\pi\int G\,dv=y_+^p\), and use occupied weighted phase space with a finite-energy field. Frequencies in the paper are normalized unless marked physical.

### B1 · Cutoffs for a single compact star

For \(1<k<7/2\), put \(\beta=\min(1/256,k-1)\) and \(L=\lceil(4\Lambda^{60}/\beta)^2\rceil\) using the geometric list in §4. There is no nonzero real eigenfrequency in degree \(\ell\ge L\) or at physical frequency \(|\omega_{\rm ph}|\ge\omega_*(k)=(a/b)L\) in any degree, including embedded frequencies and edges. The cutoff is not uniform in \(k\). It diverges at both ends. Section 3.5 derives the center Jacobian and the global inverse estimate. Section 4 proves finiteness of every entry of \(\Lambda\), including the weighted azimuth quotient. No numerical evaluation of \(L\) is claimed.

### B2 · Uniform response limits and thresholds

The trace norm per magnetic order is continuous in \(p\) on \([5/2,5]\), uniformly over degree and the closed upper frequency half-plane. The limiting responses in (2.2) use the one-sided constant weight at \(5/2\) and the infinite-radius Plummer star at five. Large-degree and large-frequency decay is uniform qualitatively. There is a common positive lower exclusion in normalized frequency for all compact indices and all degrees.

Section 5 obtains the vacuum-strip power \(1/8\) near the radial end and the smaller explicit common power \(1/N_{\rm v}\) in (5.3). The continuation constants are intentionally very large. Section 6.3 gives polynomial bounds for the weak-binding pieces, with \(C_1=1282560\), \(C_2=10000\) and \(\theta=1/20000\). These choices establish summability without optimizing rates.

Theorem 1.3 gives the following two-sided operator norm orders for \(\mathcal M_{p,\ell}(0)-\mathcal M_{p,\ell}(i\xi)\) as \(\xi\downarrow0\).

| Index | Radial | Dipole | Quadrupole |
|---|---|---|---|
| Every fixed \(5/2\le p<5\) | \(\xi^2\) | \(\xi^2\) | \(\xi^2\log(1/\xi)\) |
| \(p=5\) | \(\xi^{4/3}\) | \(\xi^{4/7}\) | \(\xi^{4/7}\) |

The first row is locally uniform down to \(5/2\). The radial and dipole positive onsets have positive limits there. The quadrupole onset is zero. As \(p\uparrow5\), the limits of \((5-p)R,\ R^{3/2}w_0,\ R^{7/2}w_1\) are \(32\sqrt3/\pi,\ 2^{3/2}3^{1/4},\ 3^{9/4}/2^{5/2}\), respectively. The factor \(R^{5-p}\) in the circular identity can approach one slowly. For indices sufficiently close to five the radial and dipole principal gaps, including their positive edges, have no positive mode. The size of this neighborhood remains qualitative.

### B3 · Centered group and conditional applications

For compact stars, \(S(t)\) on \(\mathcal Y\) has a nonzero point eigenfrequency exactly when some degree satisfies (2.3). One must check the full field equation and the square-integrable phase quotient. Section 2 covers every magnetic order, both signs and physical units. Projection removes invariant data and the center constraint removes translation. The unprojected static response can be nonzero.

* **Paper 5A at \(k=3/2,2\).** Conditional on the computer-assisted block exclusions of Releases 23, 25 v2, 26 and 27, this equivalence gives no nonzero eigenfrequency on \(\mathcal Y\) at those two indices. Under Paper 5A's launch hypotheses, including \(\mathcal D(f_{0,n})=O(\delta_n^2)\), its growing-window result gives mean squared \(\dot H^1\) error \(o(\delta_n^2)\) between the field perturbation and \(\mathcal T(F_n(t)-f_*)\). The slow input may evolve. Decay to a fixed equilibrium does not follow.
* **Paper 5A near \(k=1\).** Its Theorem 1.2(2) reports an open radial gap mode for \(1<k\le1+10^{-10}\) and \(1.01\le k\le1.01+10^{-10}\). Accepting that computer-assisted statement precludes all-index absence and implies \(\lambda_1(B_{5/2,0}(1))\ge1\) by continuity. The strict radial inequality and the second dipole crossing test at the limit are undecided here.

## What remains open

The bounded positive-frequency window can contain embedded roots or internal thresholds. A sequence of modes persisting toward five would give a nonzero limiting boundary field with all the parabolic cancellations in (7.3). Section 7.3 rules out compact support and analyticity in inverse radius at infinity for that limit. The energy norm alone permits more general tails. No general exclusion in this window, nonlinear damping theorem or submission decision is claimed.

The [local milestone](milestone.json) records this draft with a historical base and remains unfiled.
