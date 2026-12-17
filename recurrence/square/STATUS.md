# Forward XXII · Excursions at the trapping scale

13 December 2026 · Manuscript proofs · Independent review pending

[Paper](paper/main.pdf) · [TeX](paper/main.tex) · [Author checks](verify/AUDIT.md) · [Reentry](HANDOFF.md) · [Predecessor](../fast/STATUS.md)

**Rung 7 is open.** The new reduction concerns one excursion from a compact counterrotating star, observed in a fixed frame. The central conclusion is that, if a definite fraction of averaged force energy survives, it has to concentrate at individual stellar frequencies. We have not proved that this fraction vanishes.

## What changed

For attractive 3D Vlasov–Poisson without a point mass take a compact Lane–Emden star with \(1<k<7/2\). Use the incoming law \(\bar f=G(E)+\varepsilon w(E,j)L_3\) with a fixed smooth interior weight and zero spin, uniform past phase convergence and the past support margin of §1. The perturbing force and its spatial derivatives obey (1), including the angular Hölder bound, with envelope \(B e^{-\delta|t|}\), \(\delta\asymp\varepsilon^3\), \(0<B\le K\delta^2\). This allows order-one accumulated angle changes. There is no symmetry restriction on the solution.

Use \(s=\delta t\) and \(V(s)=(U_f-U_*)(s/\delta)/B\). The total power measure has mass
\[
 \mu(\mathbb R)=\frac{\delta}{4\pi B^2}
                   \int_{\mathbb R}\|F_f(t)-F_*\|_2^2\,dt.
\]
Its frequency variable is physical frequency. A zero limit would rule out averaged excursions comparable to the envelope.

* **Theorems 2 and 3 need no future phase visit.** Every weak limit of the power measures is purely atomic. At each fixed degree the possible nonzero atoms lie in a compact countable set separated from zero. They are orbital critical or boundary values or isolated real singularities of the isotropic field response on regular intervals. Compact free spectral gaps are excluded even at possible collective poles. The power is tight. A window of order \(\varepsilon\) about zero can still carry power in even degrees starting at two.
* **With local strong future visits near radial orbits**, the atom at zero is excluded as well. Theorem 1 gives the stronger peak estimate \(\sup_s\|Q_\lambda\Pi V(s)\|_{\dot H^1}=o(1)\) for every smooth filter of fixed shape in any shrinking physical band about zero. This is for the even nonspherical part only. The visit condition (V) in §1 allows an unknown limit and different visiting sequences on compact regular subbands. Exact phase return suffices.
* **Proposition 11** forces a common nonzero potential shape at any nonzero atom of a degree limit. Its angle coefficients vanish on all regular interior branches at that frequency, including regular branches at a value critical elsewhere. Away from the geometric exception set the shape also belongs to the kernel of the real boundary response. **Corollary 12** gives a fixed-lag autocorrelation test. The lags are chosen before the small-parameter limit.
* **Theorem 4 is for one solution.** Take the stated incoming law, small total impulse on the collar ball, finite first time moment of the force there and finite second time moment in spatial \(C^1\) on each interior annulus. Assume strong future phase visits on every compact regular occupied band. One threshold then transmits energy and angular momentum length on every regular incoming orbit. The phase distribution converges uniformly to a stationary law with the original field. On each action fiber this law can rearrange the sphere of orbital normals by an area-preserving diffeomorphism. Force integrability is a hypothesis here.

Forward XXI already treats all peaks at \(B=O(\delta^3)\) under its own weaker assumptions. XXII treats a larger amplitude for narrower conclusions. It uses the revised XVI geometry, XIX and XX for the low-frequency proof and XXI for several local arguments. It assumes neither a global sign for the angular momentum derivative of the apsidal angle nor a nondegenerate two-frequency Jacobian on the streaming support. There is no imposed exclusion of embedded eigenvalues.

## What it would take to finish

A normalized spectrum could still accumulate at a single exceptional physical frequency while its individual temporal Fourier coefficients go to zero. No absence theorem for such packets has been proved. Even averaged vanishing alone would leave short peaks. Fields outside the envelope, strong visits from force information alone and general confined dynamics remain unresolved. A negative solution of the original problem requires two late sequences for the **same** uniformly confined small datum and a positive unscaled force gap after minimizing over translations and rotations. The paper supplies neither that witness nor convergence for an open set.

The prior independent audit applies to the XVI–XVII baseline. It does not certify the revised manuscripts or these proofs. The receipt is local and pending.
