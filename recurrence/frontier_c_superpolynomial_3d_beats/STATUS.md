# 16C · Arbitrary finite powers in a compact stellar beat train

19 December 2026 · Local analytic research draft · **Rung 7 and C-NEG remain OPEN**

[Manuscript](paper/main.pdf) · [TeX](paper/main.tex) · [Proof guide](HANDOFF.md) · [Checks](verify/AUDIT.md) · [Build](verify/build.log) · [Inventory](PACKAGE.sha256)

## Proposed result

For a fixed pure isotropic star, \(1<k<7/2\), [Theorem 1](paper/main.pdf#page=1) gives a separate construction for **every fixed real \(m>0\)**. Fix the order before taking \(0<b<b_0(m)\) and \(\delta\downarrow0\). With dipole coefficient \(\delta\) and contrast \(\varepsilon=\delta^b\), the interval ends at

\[
T_\delta=\delta^{-1}\varepsilon^{-m}\log(1/\varepsilon)
        = b\,\delta^{-1-mb}\log(1/\delta).
\]

For every peak and every trough in the interval the absolute spatial \(L^2\) force distance is at least \(c_m\delta\varepsilon\) after independent translations and rotations. The underlying potential has two leading sectoral components rotating at distinct positive limiting speeds. One fixed energy ceiling \(e_0<e_b<0\) and its compact phase box work for all orders and launches through their own horizons. Each launch is classical, centered, of the original mass and arbitrarily small in phase \(C^1\). There is no point mass.

The visible degree changes with the requested order. With \(M=1+\lceil m\rceil\), take \(r=100M\) and \(d=10^4(r+1)^2\). These even degree-\(d\) modes replace the two visible quadrupoles of [15C](../frontier_c_whole_star_c1_beating_and_kam/STATUS.md). A steady quadrupole of smaller order enforces monotone latitude speed. The complete occupied star enters the polarization. The earlier analytic estimates of 10B, 11A, 13B and 15C are provisional inputs. Independent mathematical review is pending.

## How the estimates change

* [Section 7.3](paper/main.pdf#page=20) computes the last mixed term for any finite chain retaining the original 15C endpoint estimates. Its charged exponent is strictly less than \((10-m)/2\). Additional low-order time primitives do not change it. This is a ceiling on that accounting.
* [Lemma 4 and Proposition 5](paper/main.pdf#page=7) integrate the high spherical degrees on every nonzero allowed longitude by a positive commutator. The extra difference of the degree weight controls the factors that vanish at the poles. [Lemma 6 and Proposition 7](paper/main.pdf#page=11) combine finite graph inversion with this estimate. The exact moving metric identity (5.7) and one phase derivative control the remaining signed term.
* [Section 6](paper/main.pdf#page=15) returns to the true force and all particles. Only after bounding work using the entire prepared profile does the proof extract the two visible harmonics. Rotation invariance of the extracted norm and the moment estimate for translations give the fitted gap.

## Infinite-order tests

**No super-polynomial physical lifetime or all-time witness follows.** The explicit allocation \(N=100M,\ b_0=p_0/[100(N+2)]\), \(p_0\le1/16\), keeps \(mb<1/160000\). The contrast order is unbounded but the power of \(1/\delta\) here stays bounded. The constants of the preparation and chart estimates have no established uniform Gevrey bound. In the successive limits, the leading contrast divided by \(\delta\varepsilon\) is at most \(C d^{-7/4}\), and the slow period increases at least as \(c d^3(1+B_*)\) with \(B_*=(2^M-1)5(2+16M)\).

| Test | Exact scope |
|---|---|
| [Proposition 8](paper/main.pdf#page=19) | The sharp asymptotic coefficient for the Jacobi commutator at fixed longitude \(u\) in the power region is \(u^2-(r-1)^2/4\). Strict coercivity is lost at \(r=2|u|+1\), with negative tests above. |
| [Proposition 9](paper/main.pdf#page=21) | For the discontinuous target the normalized phase error \(e\) satisfies \(e/\sqrt\delta\to\infty\) at fixed order. Even allowing varying constants, the stated dipole jump and measure assumptions with \(S e=o(1)\), \(S=\delta T_\delta\), force \(\limsup \log T_\delta/\log(1/\delta)\le 2\) along increasing orders. |
| [Proposition 10](paper/main.pdf#page=22) | Monotonicity removes the previous latitude maximum. Bounded rank-one inputs admit an uncompressed axial solution. At every \(0<\gamma<1/2\) some inputs with joint speed singularity \(|t|^{-\gamma}\) fail even with tangent projection and compact corrections. These data are outside the demonstrated stellar range. |
| [Corollary 11](paper/main.pdf#page=23) | For the actual degree-\(d\) signals the gradient somewhere on a near-radial band in each full period is at least \(c_m\delta\varepsilon^{-(24M+1)}\), using 15C Theorem 13. The relative cost diverges. The absolute bound may tend to zero. |

The results leave arbitrary powers for a fixed quadrupole pair and KAM iteration on the actual regular range undecided.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Status |
|---|---|
| 1. Classical isolated three-dimensional gravity | Yes, on the stated analytic inputs. |
| 2. One fixed pure star | Yes, throughout the kinetic index range. |
| 3. Mass, center and momentum | Exact by rotation means and simultaneous inversion. |
| 4. Phase \(C^1\) launch | Error tends to zero. |
| 5. Connected positivity | The initial stellar sublevel is carried by the characteristic flow. |
| 6. One future box | Open beyond the finite horizon. |
| 7. Late sequences on one orbit | Open. Each launch gives finitely many fitted separations. |

There is no open-set convergence theorem. Run `sh verify/reproduce.sh --with-inputs` here. Diagnostics supply zero proof inputs. The [milestone](milestone.json) is unfiled.
