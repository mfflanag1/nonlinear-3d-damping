# Reducing cutoff regularity in the compact-pulse obstruction

This proof combines the graph identity of GRAPH.md with the slow chart of HARDY.md. The law near the cutoff need only have a \(C^1\) defining function. A central curvature and a local phase regularity bound remain.

## Statement

Assume the hypotheses of HARDY.md with bounded period, replacing initial \(C^2\) defining-function smallness by the following three conditions.

* Initial defining-function smallness in \(C^1\) on the same collar.
* The initial defining function has bounded second derivatives on a fixed phase neighborhood of \((0,0)\).
* On a fixed central spatial ball the period-mean density satisfies \(c\le -\bar\rho'(r)/r\le C\) at positive radii.

The constants are fixed across the family. Then for small enough initial error and small enough fixed core outside which the force is stationary, the force is stationary everywhere. The third condition is genuine; phase \(C^1\) closeness alone need not control the quadratic decline of density.

## Proof

Use the notation of HARDY.md. As there the transported defining function is uniformly close in \(C^1\) on bounded times, hence on the positive set over the entire motion by periodicity. Its second derivatives are uniformly bounded in a possibly smaller fixed central phase neighborhood by the second flow variation and bounded periods. Rotational invariance implies \(|\nabla H_1|\le C(|x|+|v|)\) there. The squared-turn estimates for the slow chart use only the two uniform signs of \(W''\) and \(W'''\) at positive squared radii, including bounds on their sizes. These follow from
\[
 W''(r^2)=(4\pi\bar\rho(r)+\bar M(r)/r^3)/4
\]
and the third hypothesis by writing the mean-density term as a weighted integral of \(\bar\rho(ru)\). The H7 estimate of HARDY.md consequently holds unchanged with constants depending on the fixed bounds. The conversion H3 likewise uses only \(C^1\) control in the outer velocity shell at small radii.

Fix the small energy parameter \(\epsilon\) in H7. For the remaining orbits in the core, \(j\le V_0a\), and the compact fast chart including a collar beyond the cutoff has \(T_E\ge c_\epsilon>0\) by the diameter calculation. For each \(j\) use \(u=b_t>0\) as label in GRAPH.md, hence \(K_u\to-1\) uniformly in that graph notation. There is no need for a derivative in \(j\). The angular and energy coordinate derivatives of the Cartesian representative are uniformly bounded including as \(j\to0\). The graph label is preserved over the period exactly on the positive region, being a function of \(g\). Localizing in \(u\) away from the slow band, take graph parameter \(z=u\). Then \(R_u\) has fixed positive sign bounded away from zero because \(\Omega_E<0\).

In (3) of GRAPH.md take the weight \(w=\psi(u)^2\), with \(\psi=u^{\ell-1}\) on the required range of positive labels, cut off smoothly at the large-label end while still in the fast chart. First cut off also below \(u=\sigma\), becoming unchanged above \(2\sigma\). Uniformly in \(\sigma\) the derivative is bounded by \(C_\epsilon(1+u^{\ell-2})\). Cauchy–Schwarz in that identity gives
\[
 \|\psi s\|_2^2\le C_\epsilon\int\left(c_\theta^2+c_u^2+(1+u^{2\ell-4})c^2\right)d\theta\,du .
\]
Here \(s=K_\theta\) and \(c\) is the strobe change of mean energy restricted to the graph. All quantities on the right are on a fixed enlarged fast chart, \(u>0\). The measure is uniformly comparable to radial area, and we integrate also in \(8\pi^2j\,dj\) and starting time with probability period measure.

As in TWIST.md, the squared derivatives cost at most \(C_\epsilon a\|h\|_2^2\) by the short transit estimate. For the singular term, Cauchy–Schwarz along the orbit similarly supplies a factor \(a\). The weight is invariant along the actual flow when evaluated as \(1+(g/c_*)^{(2\ell-4)/k}\) where \(g>0\). Thus after change to the intermediate point its velocity integral at each position in the core is bounded, since the positive defining function is a regular speed coordinate near its zero and \(2\ell-4>-1\). The weighted term costs at most \(C_\epsilon a\|D\|_2^2\). Passing \(\sigma\downarrow0\) controls the angular derivative of \(H_1\), which is \(-\ell u^{\ell-1}s/K_u\) on the graph and zero outside the positive set.

The transport equation and bounded period give the H8 estimate on the remaining part of the core. In using the energy chart for this step choose the large-label cutoff with a fixed margin: any time point at the remaining fast energies with positive law has its label in the controlled range by the uniform \(C^1\) closeness. Thus the time derivative is controlled on a fixed set of positions and velocities, allowing temporal Poincaré. The absorption in HARDY.md finishes the proof.
