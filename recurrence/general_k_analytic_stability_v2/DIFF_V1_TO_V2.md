# Release 28 · Audit response from v1 to v2

This index follows [REVIEW_GENERAL_K.md](../independent_audit_general_k_and_slow_drift_20261218/REVIEW_GENERAL_K.md#L147-L207) lines 147–207. Locations below use inclusive source lines in this directory unless marked v1. They identify the author's proposed resolutions. The independent verdict covers v1 only.

## Preserved argument

The body of §2 in [v1 lines 178–343](../general_k_analytic_stability/paper/main.tex#L178-L343) equals [v2 lines 192–357](paper/main.tex#L192-L357), including the last blank line. Its 8,371 bytes have SHA-256 `41fb90a21bcf3e0044f77a7d048770e5994600f45bf007a09de39029dccfaf4c`. [The digest check](verify/repairs.py#L18-L28) uses that pin without reading v1. [Section-based equation numbering](paper/main.tex#L18) gives the mode test number (2.3). The conditional application follows the preserved text.

## Three local proof gaps

### LRG-1 · Uniform powers at the Plummer limit

The review's lines 149–170 concern [v1 limits.tex 377–453](../general_k_analytic_stability/paper/limits.tex#L377-L453). In §6.3, \(K\) replaces the angular momentum scale formerly called \(L\).

| Required step | V2 source | Result |
|---|---|---|
| Coordinates and density | [limits.tex 540–584](paper/limits.tex#L540-L584) | The scaled Jacobian is bounded below by \(cB_0/K\). The trace density has envelope (6.9). |
| Turns and normalized time | [limits.tex 586–629](paper/limits.tex#L586-L629) | Powers of \(B_0\) are 3 for the turns, 10 for the time density, 12 for its cumulative inverse, 14 for squared radius and 15 for weighted azimuth. |
| Half-Hölder frequency derivative | [limits.tex 631–688](paper/limits.tex#L631-L688) | In midpoint and squared half-width coordinates the determinant is \(-2Q(u)Q(v)\). The inverse matrix costs power 27, the two derivatives in the first line after it cost 45 and 46, and \(D\Psi\) costs 72. |
| Reciprocal determinant | [limits.tex 690–701](paper/limits.tex#L690-L701) | The supremum costs \(CB_0^2 K^5\) per piece and \(CB_0^5\) on the truncation. The half-Hölder power is 154. |
| Global inverse | [limits.tex 702–712](paper/limits.tex#L702-L712) | Powers 50 and 99 for the two action differences give a common power 100. |
| Circular curvature and table | [geometry.tex 213–233](paper/geometry.tex#L213-L233), [limits.tex 714–736](paper/limits.tex#L714-L736) | \(C_0\ge4a_*^3/9\) gives power 2 for inverse curvature. |
| Cauchy subtraction | [limits.tex 738–777](paper/limits.tex#L738-L777), [826–848](paper/limits.tex#L826-L848) | Use \(\Lambda_b=CB_0^{160}\) and scaled seminorm \(CB_0^{5000}H\) including the mixed column. \(C_1=256\cdot5010\) leaves \(CP_*^{-9}\). |
| Interpolation and summation | [limits.tex 779–813](paper/limits.tex#L779-L813) | \(C_2=10000\) and \(\theta=1/20000\) give \(-99993/80000<-1\) before the logarithmic cost. The resulting bound sums over all \(K,B_0\). |

[repairs.py 59–74](verify/repairs.py#L59-L74) and [169–207](verify/repairs.py#L169-L207) check the determinant and the exponent arithmetic. [finite_radius.py 56–139](verify/finite_radius.py#L56-L139) probes [the fixed-energy variation](paper/limits.tex#L408-L448) at positive \(J^2/R\).

### LRG-2 · A quantitative cover of the vacuum arc

The review's lines 171–183 concern [v1 limits.tex 60–90](../general_k_analytic_stability/paper/limits.tex#L60-L90).

| Required step | V2 source | Result |
|---|---|---|
| Common parameter range | [limits.tex 12–52](paper/limits.tex#L12-L52) | Explicit \(A_*,N_*,D_*,j_*\) and \(0\le p-5/2\le1/(4N_*)\). |
| Inverse surface estimates | [limits.tex 54–140](paper/limits.tex#L54-L140) | Bounds through eight differentiations of the Abel integral, with coefficient \(8!/4!=1680\) and extra \(J\) in the angle. |
| Radial overlap | [limits.tex 142–152](paper/limits.tex#L142-L152) | Orders 0, 1 or 8 on \(0<J\le2j_*\), with overlap \([j_*,2j_*]\). |
| Positive angular momentum | [limits.tex 154–201](paper/limits.tex#L154-L201) | Holomorphic disks of radius \(D_*^{-200}\), including at coalescing turns. |
| Order, patch radius and length | [limits.tex 203–254](paper/limits.tex#L203-L254) | Three-circles propagation and the Taylor remainder give radius \(\sigma_*r_*\) and common power \(\alpha_{\rm v}=1/N_{\rm v}\) in (5.3). Only the radial part uses \(1/8\) directly. |
| Uniform in degree | [limits.tex 256–298](paper/limits.tex#L256-L298) | With \(\beta_{\rm v}=\min(1/256,\alpha_{\rm v}/2)\), the slice seminorm is at most \(CH\) independently of \(n\). Subtraction and summation give uniform decay. |

[repairs.py 136–166](verify/repairs.py#L136-L166) checks exponent budgets and a reduced disk-chain model. The tower-sized constants in the proof are symbolic.

### LRG-3 · Finiteness at the center, circles and radial edge

The review's lines 184–195 concern Lemma 3.1 and [v1 explicit.tex 11–35](../general_k_analytic_stability/paper/explicit.tex#L11-L35).

| Required step | V2 source | Result |
|---|---|---|
| Harmonic core | [geometry.tex 235–293](paper/geometry.tex#L235-L293) | Vary the potential at fixed actions. The integer Hessian factor has determinant \(-48\), and \(\det D\Psi=-6\alpha^2/\omega_c^5<0\). |
| Global comparison | [geometry.tex 199–213](paper/geometry.tex#L199-L213), [295–316](paper/geometry.tex#L295-L316) | The ordered-energy paths give a global inverse bound without convexity of the image. |
| Complete list | [explicit.tex 3–55](paper/explicit.tex#L3-L55) | The midpoint and product control \(v/J_c\). Regularized turns and inversion control normalized time and radius. |
| Weighted azimuth | [explicit.tex 57–91](paper/explicit.tex#L57-L91) | Equation (4.1) is global. Away from coalescence in the radial sector, the weighted quotient is at most \(Cj_*^3\sqrt d\) with \(j_*=\min(J,J')\). |

[repairs.py 31–56](verify/repairs.py#L31-L56) checks the center calculation. [Lines 77–133](verify/repairs.py#L77-L133) probe the radial estimate at matched normalized times.

## Eight exposition and scope items

| Review item and line | V2 source | Change |
|---|---|---|
| ES-1 · 200 | [main.tex 359–389](paper/main.tex#L359-L389), [STATUS 34–38](STATUS.md#L34-L38) | States the conditional two-index spectral conclusion, launch class, subsequential normalized limit and growing-window mean squared error. The static response can evolve. |
| ES-2 · 201 | [thresholds.tex 45–88](paper/thresholds.tex#L45-L88), [STATUS 39](STATUS.md#L39) | Cites Paper 5A Theorem 1.2(2). Its near-one modes imply the non-strict lower bound at \(5/2\) conditional on that computation. |
| ES-3 · 202 | [main.tex 105–120](paper/main.tex#L105-L120) | Replaces [v1's two-argument cutoff](../general_k_analytic_stability/paper/main.tex#L110-L114) with \(\omega_*(k)\). |
| ES-4 · 203 | [main.tex 121–127](paper/main.tex#L121-L127), [129–140](paper/main.tex#L129-L140) | Separates divergence of \(L\) at both ends from qualitative uniform decay. |
| ES-5 · 204 | [main.tex 88–100](paper/main.tex#L88-L100), [geometry.tex 61–77](paper/geometry.tex#L61-L77), [105–106](paper/geometry.tex#L105-L106), [156–169](paper/geometry.tex#L156-L169), [explicit.tex 133–143](paper/explicit.tex#L133-L143), [limits.tex 54–60](paper/limits.tex#L54-L60), [324–328](paper/limits.tex#L324-L328), [408–423](paper/limits.tex#L408-L423), [540–548](paper/limits.tex#L540-L548), [thresholds.tex 138–148](paper/thresholds.tex#L138-L148), [282–287](paper/thresholds.tex#L282-L287) | Reserves \(L\) for the cutoff. Uses \(K,\zeta,\mathfrak a\) for dyadic momentum, squared momentum and binding, \(d_m,d_t,P_{\rm tr}\) for geometric quantities, \(\mathsf P_{nj}\) for slice densities, \(\mathcal V,\mathfrak m_J\) for Binet functions, \(\sigma,\widehat K\) for the onset power and composed Abel kernel. Distinguishes mass from response. |
| ES-6 · 205 | [main.tex 170–176](paper/main.tex#L170-L176), [thresholds.tex 28–43](paper/thresholds.tex#L28-L43) | Gives the \(R^{5-p}\) factor and its excess, with no claim of a finite-index error estimate for the full minimum. |
| ES-7 · 206 | [main.tex 155–168](paper/main.tex#L155-L168), [thresholds.tex 90–119](paper/thresholds.tex#L90-L119), [STATUS 25–32](STATUS.md#L25-L32) | States the first row for every fixed \(5/2\le p<5\), locally uniformly down to \(5/2\). |
| ES-8 · 207 | [main.tex 266–288](paper/main.tex#L266-L288), [359–367](paper/main.tex#L359-L367), [400–408](paper/main.tex#L400-L408) | Identifies exactly the four degree ranges for the \((\ell,m)\) block of (2.3), the sign, occupied phase space and field condition. |

## Provenance

| Read-only input | SHA-256 |
|---|---|
| v1 `PACKAGE.sha256` | `70271aedafc6a1052e37762e4fae2a85b2edff6339b213f197b3dcb3d48d80da` |
| v1 `paper/main.tex` | `48b974f2fce21c158716d861200c679bb1af5eae508b64ac094e749a3e973f4c` |
| v1 `paper/main.pdf` | `aa68a3f063d29e8cd4cb10a897f7cbfebb40384617dd31706bb202c5e5c98e8a` |
| `REVIEW_GENERAL_K.md` | `050b94bf46db86291aebae89d61e727ca646a3d4be47f61054005c8a3dbe6fc9` |

The [replay](verify/reproduce.sh#L26-L79) uses the v2 files alone. The read-only links above are for source comparison.
