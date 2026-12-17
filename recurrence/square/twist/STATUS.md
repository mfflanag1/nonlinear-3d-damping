# Forward XXVI · Twist of the stellar frequency map

13 December 2026 · [Paper](paper/main.pdf) · [Source](paper/main.tex) · [Author checks](verify/AUDIT.md) · [Reentry](HANDOFF.md)

**The proposed interior critical point in the XXV handoff cannot occur.** The manuscript gives an analytic proof for each compact isotropic Lane–Emden star with \(1<k<7/2\), without a point mass. It then reduces the possible nonzero limiting force power at the trapping scale to **a finite set across all angular degrees**. Independent scrutiny is pending. Rung 7 remains open.

## Results independent of the previous nonlinear manuscripts

| Reference | Statement for each fixed star |
| --- | --- |
| Theorem 1 | \(T_E>0\) at fixed \(j\) and \(\Delta_j>0\) at fixed \(E\) throughout the closed occupied domain. The two-frequency map is a global \(C^{1,\min(1,k-1/2)}\) diffeomorphism onto its image, with strictly negative Jacobian and bounded inverse derivative. The circular frequency graph is strictly concave with curvature bounded away from zero. |
| Theorem 2 | For \(5/2\le k<7/2\), \(T_{j^2}\) at fixed energy is negative near the center and positive near the outer occupied circle. This is a sufficient range. The transition index is undetermined. |
| Theorem 5 | Every nontrivial channel has no interior critical point, at most one simple circular stationary point which is a unique global extremum of its type and finitely many stationary points on the open vacuum edge. The radial restriction is monotone or zero. |
| Theorem 6 | The isotropic response has continuous trace-norm boundary values at all real frequencies. Its norm per axial order is at most \(C\log^3(2+l)/(1+l)\), uniformly on the closed upper half-plane. |

Theorem 1 supplies the geometric hypothesis (ND) and the concave contact order two case of the sibling high-harmonic manuscript. Section 8 derives the response bound used here directly. The proof does not certify other portions of the sibling paper or provide an effective degree cutoff. No interval certification, spectral exclusion or smallness hypothesis enters these stellar estimates.

## Nonlinear application

[XXII](../STATUS.md) and [XXV](../levels/STATUS.md) are unrefereed inputs. Take their prescribed incoming counterrotating law, zero spin, support margin, global classical nonnegative solutions and the two-sided exponential force envelope of Section 9, including its angular and spatial derivative bounds. The inverse time scale is \(\delta\asymp\varepsilon^3\) and \(0<B\le K\delta^2\). No spatial symmetry of the evolving solution is required.

* Corollary 7 restricts possible nonzero limiting power in each compact annulus to the central and corner frequencies, circular tangencies and stationary vacuum values.
* Theorem 8 retains only pairs of degree and frequency with nontrivial upper boundary response kernel. Altogether there are finitely many possible pairs. Away from zero the normalized potential approaches their fixed finite-dimensional sum in squared time-integrated force norm. Each kernel profile has zero orbital trace on every resonant interior branch in every visible channel. Section 9 also gives local \(C^1\) regularity away from the origin and a square-integrable quotient at a circular tangency.
* With strong future phase visits near radial orbits as in (V) of XXII, the projection conclusion holds on the full frequency line. Without (V), slow power can survive this argument.

Power integrates squared spatial force over time with normalization \(\delta/(4\pi B^2)\). The finite list is a necessary condition. Its membership has not been computed. The argument neither produces nor excludes a nonzero atom in the remaining low degrees. It gives no exclusion of short peaks, recurrence theorem for a single confined orbit, or relaxation result for an open class of forward data.

Run `sh verify/reproduce.sh` from this directory. The runner reads predecessor packages, compares 65 inherited and eight new logs, and rebuilds the paper in isolated scratch. The local milestone remains pending under the no-registry-write instruction.
