# Forward VII · From force decay to phase mixing

12 December 2026 · Proposed proof after author checks · Independent review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Checks](verify/AUDIT.md) · [Review guide](HANDOFF.md)

## The implication

Assume a nonnegative classical three-dimensional gravitational Vlasov–Poisson solution is uniformly confined in phase space. Suppose the force tends to the force of a fixed spherical Lane–Emden star, \(1<k<7/2\), with spatial \(L^2\) error at most \(O(T^{-p})\) in root mean square over \([T,2T]\), \(p>11/6\). The evolving force need not be spherical. The proposed Theorem 1 yields both of the following almost everywhere with respect to the initial mass.

* A limiting point exists in phase coordinates pulled back by the limiting stellar flow.
* The evolving trajectory approaches the limiting trajectory at the same physical time, including both phases.

The distribution converges weakly in \(L^2\) to a stationary distribution generating the given potential. The proof does not identify that distribution with the given isotropic law. Corollary 9 gives weak convergence of all bounded transported populations supported on occupied labels, including the unweighted occupied region and all positive superlevels.

The target may more generally be a spherical star with the specified regularity and rank two almost everywhere of the orbital frequency map. Interior analyticity with a nonzero quartic coefficient at the center is sufficient. The rank proof needs neither a global lower bound on the determinant nor a sign condition on apsidal precession. The [localized periodic example](../core/STATUS.md) has a different target with a harmonic region, where rank two fails on a set of positive phase measure.

## What changed

The plain absolute first time moment of the force error would require more than inverse-square decay. Here the work and the torque changing the magnitude of angular momentum pair only with spatial gradients. Their angle means vanish, so there is a gain in the time integral along evolving trajectories. On compact regular patches, at \(p=2\) the integrated action error bound in the initial mass norm is \(O(T^{-13/11})\). A separate maximal argument controls excursions between dyadic endpoints.

The result includes the proposed rates \(t^{-2}\) and \(t^{-5/2}\). It **assumes** decay, does not prove it from small initial data, and does not assert that \(11/6\) is optimal. No strong convergence of phase distributions or invertibility of the limiting map is claimed. No numerical or spectral hypothesis enters the implication.
