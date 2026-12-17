# One-sided rigidity for a compact stellar system

**Manuscript for independent verification. Rung 7 remains open.** Spherical, three-dimensional gravitational Vlasov–Poisson near a fixed isotropic Lane–Emden star, kinetic index \(1<k<7/2\), without a point mass. All constants are per star. Read [the 24-page draft](paper/main.pdf), [LaTeX](paper/main.tex), [the decision guide](notes/DECISION.md), [proof inputs](DEPENDENCIES.md) and [author checks](verify/AUDIT.md).

## The closest test of the forward question

Theorem 15 applies even in the presence of oscillatory linear modes. It uses the earlier invertibility result at zero. Take a solution preserving the stellar areas of superlevels in the radial phase plane on each angular momentum slice, with simply connected nonempty superlevels. Write \(\varepsilon^2>0\) for its excess Hamiltonian and \(\gamma=(2k+1)/(2k+2)\). Assume a common compact phase box and phase \(L^2\) error at most \(C_0\varepsilon\) on the interval. The second bound comes from the earlier stability theorem for the two explicit launches.

For every \(\varepsilon^{4\gamma/5}\le\delta\le K\) and every such interval of length \(T\ge C_K\delta\varepsilon^{-2\gamma}\), at least one of the following occurs.

* Phase \(C^1\) distance from the star exceeds \(\delta\) at some time.
* The force has root mean square spatial \(L^2\) distance at least \(c_K\varepsilon^{6\gamma}/\delta^4\) from any fixed template. The observer may choose a separate rotation and translation at each instant.

At \(k=3/2\) the smallest tolerance here gives powers \(16/25\) for phase distance, \(-24/25\) for time and \(56/25\) for force. Many disjoint intervals of this length fit inside the confinement estimate in the [companion paper](inputs/angle_time/main.pdf). A fixed tolerance would instead require time of order \(\varepsilon^{-8/5}\), beyond that theorem. Uniform confinement and a fixed future phase bound in the required smallness range would give two infinite time sequences with an absolute gap on the same solution. Neither hypothesis has been proved for all future times for the example.

## Other statements

Write **S** for bounded invertibility of the reference radial response after subtraction from identity throughout the upper half-plane including real boundary values. Write **G** for the quantitative lower bound on the slope of the stellar frequency along the vacuum edge in Section 9.

| Where | Conclusion and main hypotheses |
|---|---|
| Theorem 1, Corollary 2 | Under S and \(k>3/2\), confinement for all future times, phase \(L^2\) closeness, a uniform mixed \(L^\infty_x L^2_v\) bound on the full phase Hessian and \(-\rho_r\ge\kappa r\) near zero imply stationarity. Initial supremum smallness can supply the \(L^2\) hypothesis by stability. There is no condition in negative time. |
| Theorem 11 | At \(29/20<k<31/20\), including \(3/2\), use S and G and replace the Hessian assumption by bounds on the depth and its first two derivatives on the positive side and a uniform linear velocity-volume bound for thin depth layers. Keep confinement, central slope and closeness. |
| Theorem 12 | With the stated spectral and edge inputs, matched slice areas and excess \(\varepsilon^2\), a signed energy depth close to the stellar depth in \(W^{2,\infty}\) can persist at most \(C\varepsilon^{-\max(3/5,k/(k+1))}\) on any interval. This applies at arbitrarily late times to a true velocity shift. The tolerance is fixed. |
| Theorem 13, Corollary 14 | Under S alone and the slice and disk hypotheses, each confined interval of length \(C\varepsilon^{-(2\gamma-\alpha)}\) contains a time with phase \(C^1\) error at least \(c\varepsilon^\alpha\), for \(4\gamma/5\le\alpha\le\gamma\). Interior canonical perturbations start at \(O(\varepsilon)\) in phase \(C^1\). They have the stellar positive set and mass, and zero center and momenta. The companion confinement estimate applies to these launches. |
| Corollary 16 | The application near \(3/2\) uses the earlier no-mode and closed period certificate inputs. The width is unknown. No computer-assisted certificate was rerun. |

The shift \(f_*(x,v-\lambda x)\) has a moving boundary and its initial phase error is only guaranteed to be \(O(|\lambda|^{\min(1,k-1)})\). The interior construction in Corollary 14 avoids this loss. The phase lower bounds are consistent with increasingly thin folds in the distribution while the field settles. No theorem gives unrestricted forward damping. No result here requires a central point mass or an apsidal monotonicity assumption.
