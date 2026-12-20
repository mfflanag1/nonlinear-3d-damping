# Release #31 · Changes from v1 to v2

All six findings have been addressed locally. Line ranges below are inclusive and one-based. **Report** refers to `recurrence/independent_audit_sharp_endpoint_20261218/REVIEW_SHARP_ENDPOINT.md`. The manuscript columns refer to `paper/main.tex` in `recurrence/alltime_rigidity_sharp_endpoint/` and [this v2 package](paper/main.tex). Independent v2 review is pending.

## Finding map

| ID | Report | v1 | v2 | Disposition |
|---|---:|---:|---|---|
| LRG-1 | 54–71 | 111–116 | [111–147](paper/main.tex#L111-L147), pp. 2–3 | The inverse is jointly \(C^{2,\beta}\). Differentiating it once in the period integral leaves \(C^{1,\beta}\) regularity, including the circular limit. |
| ES-1 | 73–74 | 480–485 | [544–551](paper/main.tex#L544-L551), p. 13 | Strict decrease of \(A\), the circle relation and the normalized mass yield \(1/u_c>319/315\), so \(u_c<315/319<1\). |
| ES-2 | 76–79 | 442–447, 497 | [496–506](paper/main.tex#L496-L506), [563–568](paper/main.tex#L563-L568), pp. 12–13 | Display (7.3) retains \(w(a,b_e(a)-x)\) on \(0<x<b_e(a)-a\). Its width factor cancels the possible quadratic contact. |
| ES-3 | 81–85 | 534–535, 564, 568, 579, 619, 747 | [630–637](paper/main.tex#L630-L637), [666–685](paper/main.tex#L666-L685), [716–721](paper/main.tex#L716-L721), [864–870](paper/main.tex#L864-L870), pp. 16–18, 23 | Cite the original Release #30, its independent cross-model review and the exact estimates. Keep the existing source and exponent conventions. |
| ES-4 | 87–91 | 504–506 and STATUS line 31 | [575–587](paper/main.tex#L575-L587), p. 14 and [STATUS line 29](STATUS.md#L29) | State the converse for \(2<k<7/2\) in the same words in both files. The integral is at most \(C^{k-2}/(k-2)\). Theorem 10 retains its original statement. |
| ES-5 | 93–99 | 116, 395, 526, 530, 629 | [149–160](paper/main.tex#L149-L160), [439–449](paper/main.tex#L439-L449), [604–614](paper/main.tex#L604-L614), [618–626](paper/main.tex#L618-L626), [727–746](paper/main.tex#L727-L746) | Expand all five arguments as detailed below. |

### LRG-1 · Derivative count

- [116–128](paper/main.tex#L116-L128) gives the Taylor remainder, both integrations by parts and the parameter boundary term \(-F(z)\).
- [129–137](paper/main.tex#L129-L137) shows that both first derivatives of \(xM\) and \(x\sqrt M\) are \(C^{1,\beta}\) in \((x,z)\). The first-coordinate derivative of the latter is bounded away from zero. The parameterized inverse theorem gives joint \(C^{2,\beta}\) regularity.
- [138–147](paper/main.tex#L138-L147) derives the period from the two branches, proves evenness in signed \(R\) by reflection and estimates the radial substitution at the origin. The parameter \(z\) need not have any reflection symmetry.

### ES-5 · Five expansions

| Passage | v1 | v2 | New argument |
|---|---:|---|---|
| Lemma 2, p. 3 | 116 | [149–160](paper/main.tex#L149-L160) | The Hölder ball is compact in \(C^2\). Uniform convergence of the period averages identifies every \(C^2\) cluster point of the mass map before Schauder is applied. |
| Proposition 9, p. 10 | 395 | [439–449](paper/main.tex#L439-L449) | The smallest common dyadic parent identifies each ordered pair. Disjoint outputs, square summation of inputs and the terminal estimate give the full cost and its geometric tail. |
| Equation (8.1), p. 15 | 526 | [604–614](paper/main.tex#L604-L614) | Energy mollification and the bounded density of the velocity pushforward justify the weak Hessian formula, including the singular edge strip. |
| Section 8.1, p. 15 | 530 | [618–626](paper/main.tex#L618-L626) | Both flow directions preserve null sets. Freezing the derivative in the Hessian congruence leaves a vanishing error in essential supremum. |
| Lemma 13, p. 19 | 629 | [731–746](paper/main.tex#L731-L746) | Control the phase on bounded delays first. Approximate the truncated static kernels by steps in Hilbert–Schmidt norm and pass compactness, continuity and uniform decay to the Laplace transform. |

## What was preserved

[guard.py](verify/guard.py) compares the exact TeX of the 15 result statements and all numbered math except (7.3) against v1 fingerprints. It separately checks the new (7.3) and compares the 58 compiled label-number pairs, including 33 equation numbers. The original four bibliography numbers are unchanged. The Release #30 review is reference [5].

The numerical copies of `probes`, `kepler`, `window` and `edge` were replaced in v2 by [exact checks](verify/analytic.py) and a [serial replay](verify/reproduce.sh). The originals remain in v1. See the [verification notes](verify/AUDIT.md) for the checks, imported estimates and scope.

## File identities

| File | SHA-256 |
|---|---|
| v1 `PACKAGE.sha256` | `8710973bd86059639b6d2afce3e380ea8cbc1f18969f2bc5094f1eaea1edf80b` |
| v1 `paper/main.tex` | `c701956ac6d82ca53bb935738c2047f1c5bfe91c67dfb2794fc8529697467b04` |
| v1 `paper/main.pdf` | `ecdfc7b298728405a62c0ce2b00f36046894f037aa9e7c76c98215cc2019384b` |
| `REVIEW_SHARP_ENDPOINT.md` | `fce384aa5836d3895cf9898907e340598d932e39558e006cb009e414a86f23f3` |
| v2 `paper/main.tex` | `279754d11b35d9fdd9ebf06d0ece55534c4324ae8247c02cef8a1d989f736e7a` |
| v2 `paper/main.pdf` | `c4264d0b179c1149956af3a7398fbd97a32c585ae04c1811727e7ecef46e01e0` |
