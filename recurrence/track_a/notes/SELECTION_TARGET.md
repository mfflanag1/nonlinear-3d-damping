> Historical starting questions. This note predates the proofs. Use the [map](../MAP.md) for actual hypotheses and conclusions.

# 3D criterion to attack

Follow Drift §8 in spirit, but use the phase volume below instantaneous energy $A_W(e)=c\int(e-W)_+^{3/2}$. No angular momentum conservation. Let $e_W$ invert the volume. All occupied orbits of a fixed near-star solution confined in one box have a common strictly negative instantaneous energy bound, by stability, comparison with the star and finite-time escape of every stellar nonnegative-energy point in the box. The rank law μ is mass pushed by $A_W(E_W)$, with density a bounded by the transported height. Its reference value is $a_*=G(e_{U_*})$.

For the potential J functional
\[
J_a(W)=\int e_W a+\tfrac12\|\nabla W\|_2^2/(4\pi)
\]
the exact Hamiltonian fixes $J_{a_t}(U_t)$. Its second variation is the squared field norm minus the integral over energy of $a(A_W(e))$ times the energy derivative of the weighted shell variance. This derivative is the integral of $(e-W)^{-1/2}(h-\langle h\rangle)^2$ times a constant. Use Jensen in the weighted shell measure and a bound on the singular weight divided by the shell density of states. Need a uniform smallness estimate for this projected term around rough wells, including flat bottoms. Test finite label cutoffs, spatial concentration and positivity. Use LMR Prop 3.6 only at the limit star. Remove translations by choosing a common slice, rotations by a fresh infimum.

First target a two-sided identity for any pair of times. With shell residual $D_s=\rho_s-\rho_{a_s,U_s}$, the excess of a single probe $\int D_s(U_t-U_s)$ plus the rank error $\int e_{U_t}(a_s-a_t)$ is between fixed positive multiples of the squared field distance after centering. Try an upper bound by a ONE-SIDED CDF norm with coordinate $s^{1/3}$, using the lower phase volume near the minimum by Poisson and spherical averaging. If rank converges, recover an iff scalar test of shape convergence. A compact class of potentials with translation fixed by center of mass is needed for the physical statement.

Second target an anchor independent of knowing an equilibrium. If instantaneous ranked mass is asymptotically no more concentrated than a subsequence and that subsequence is shell-balanced, force convergence follows. One dynamical sufficient condition for an anchor is a long quiet window with vanishing energy-resolved traceless stress divergence in mean. In the frozen limit integrate the stationary Jeans identity at fixed energy to deduce $\rho_e(x)/\sqrt{e-U}$ constant on sublevel components. Prove Lipschitz bounds by comparing along a segment and discarding the thin set of energies below its maximum. Then C² closeness at the center removes multiple wells. Seek non-tautological conditions on signed rank work, including flux bounds from current and energy-resolved anisotropy. Establish stronger results where possible and keep limitations of every implication.

External inputs to check precisely are LMR arXiv:1007.4095 Theorem 1.2 and Proposition 3.6. The existing spherical parent uses only the latter with a radial action law. No claim to an open class or to a negative witness from the conditional map alone.
