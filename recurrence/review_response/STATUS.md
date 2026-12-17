# Forward XX and the response to the XVI–XVII audit

13 December 2026 · Research drafts · Independent review pending for every change here

[New result](sphere/paper/main.pdf) · [Audit response](RECONCILIATION.md) · [Revised XVI](tumbling/paper/main.pdf) · [Revised XVII](passage/paper/main.pdf) · [Checks](verify/AUDIT.md) · [Next steps](HANDOFF.md) · [Manifest](verify/SHA256SUMS)

**Global recurrence remains open.** The new restriction concerns one exact excursion with specified tails. It excludes a slowly changing, even nonspherical return carrying a positive amount of normalized force energy under those hypotheses, even if its energy is spread over many frequencies. It supplies neither an orbit making that excursion nor an exclusion outside that regime.

## The result to test first

Take a compact Lane–Emden star with no point mass, \(1<k<7/2\), and the fixed smooth interior streaming weight of XIX, amplitude \(\varepsilon\downarrow0\). Return to the same streaming state uniformly in phase in both directions, with support in the specified negative collar sufficiently far back. Assume the force error in XIX's spatial norm, controlling an angular derivative with positive Hölder exponent and a radius-weighted full gradient, is bounded by \(B e^{-\delta|t|}\), with \(\delta\asymp\varepsilon^3\) and \(0<B\le K\delta^2\). Exact phase matching matters.

Use scaled time \(s=\delta t\) and divide the perturbing potential by \(B\), removing its value at the center. Let \(P\) denote this scaled potential and \(\Pi\) keep the even spherical degrees starting at two. Forward XX, Theorem 3, gives the proposed estimate for **every** \(c_\varepsilon\downarrow0\) on the stellar ball
\[
 \int_{|\delta\eta|\le c_\varepsilon}
       \|\widehat{\Pi P}(\eta)\|_{H^1_x}^2\,d\eta\longrightarrow0 .
\]
It holds also with any fixed bounded scaled-time multiplier. A pulse retaining positive scaled force energy here must change on a fixed physical clock in the averaged sense of Corollary 4. That test is in the fixed frame. Rotation alone could contribute.

Theorem 1 extends the individual coefficient exclusion to zero and all frequencies tending to zero in three dimensions without an invariant plane. The main new ingredient, Theorem 2, proves local rigidity of a time-dependent potential on the sphere when all particle speeds are exactly transmitted. The force may redirect the momentum. Continuity from the center applies the local result to the full stellar family. Section 5 then estimates the entire band directly. Small Fourier coefficients alone could miss a chirp.

## What changed upstream

* The report matches the specified baseline. The independent verdict covered XVI and XVII at the tag. No named statement was refuted. The two requests for proof are addressed in revised copies and isolated patches. The original tag, audit and all four prior manuscripts are intact.
* Revised XVI §§6 and 8 give the uniform Cartesian return proof, a quadratic bound for the second flow derivative, the explicit cutoff composition and spectral gap estimates, and a Hölder force remainder for an actual unstable branch. The tail enters the comparison in XIX Corollary 2. Its guaranteed size may shrink arbitrarily fast with streaming.
* Revised XVII keeps the canonical-map theorem and (30). For the full differentiable labels a second time moment is sufficient. New Theorem 8 gives the same action and work identities assuming a first time moment of the spatial \(C^1\) error on each half-line and subsequential phase \(L^1\) visits at both ends. Uniform confinement follows there. No differentiability of the limiting ambient map or conclusion for a bare \(t^{-2}\) tail is claimed.
* XX uses XIX's exact momentum transmission on interior diameter bands. It needs no differential control at the spatial center uniform in the small parameter. Its main conclusion is independent of the new XVII theorem, the infinite spectrum and the nonlinear branch construction.

## Remaining possibilities

The estimate leaves the spherical and odd parts, frequencies separated from zero, larger or longer excursions, loss of the force envelope, and convergence in field alone untreated. A return to the same equilibrium or a rotation of it is still possible in the general decision problem. A negative answer to that problem needs one fixed arbitrarily small, connected, all-future confined datum with a nonvanishing late field gap modulo rigid motions. A positive answer would need an open class and an identified limiting equilibrium.

The status and handoff here are successors to the frozen [XVIII](../STATUS.md) and [XIX](../trapping/STATUS.md) records. Those records belong to the earlier SHA-256 manifests. No shared registry was changed.
