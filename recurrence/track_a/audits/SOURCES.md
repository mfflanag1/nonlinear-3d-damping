# Primary source checks

Checked at the level of the stated theorems and their application here. No numerical surrogate or outside code is an input to the new selection proof.

## Stability and projected coercivity

[Lemou, Méhats and Raphaël, arXiv:1007.4095](https://arxiv.org/pdf/1007.4095), Theorem 1.2 on pp. 3–4 and Proposition 3.6 on pp. 20–21. The first accepts small phase \(L^1\) distance, an upper energy tolerance and a fixed excess height bound. The compact energy law is continuous, strictly decreasing and \(C^1\) below its negative cutoff. Multiply the population by \(4\pi\) and divide the Hamiltonian and Hessian by \(4\pi\) to pass to the normalization of this project. The potential stays fixed. The theorem permits translations. The center constraint removes them after support is bounded relative to the translated star. In the stopping-time application, negative energy and a uniform velocity bound supply that relative support before this step.

Formula (3.8) averages against the spatial weight \(\sqrt{(e-U)_+}\). Theorem 1.2 is used only for proximity. Formula (3.29) gives a positive gradient-norm bound up to the three functionals pairing with \(\Delta\partial_i U_*\). Decompose orthogonally in \(\dot H^1\), use that the span of translations is the Hessian kernel, and then use the three independent cutoff first-moment functionals as in §2 of the [new paper](../paper/main.pdf). This supplies the needed gap on a common linear slice. There is no input about a fluid stability index, a nonzero frequency or an absence of embedded modes.

## Two fixed constraints

[Sánchez and Soler, Annales IHP 23 (2006), 781–802](https://www.numdam.org/item/10.1016/j.anihpc.2006.02.001.pdf). This resolves the inaccessible-source point in the trilogy report, §§3 and 6. In the [Casimirs paper](../../casimirs/paper/main.tex), use \(\mu=k\). Equation (1.6) has kinetic prefactor \(1/2\) and gradient prefactor \(-1/(8\pi)\). Their \(J\) is the norm, so fixing the power integral fixes \(J\) after taking the \(1/(1+1/k)\) power. Theorem 2.1 gives attainment by the spherical polytrope and strong \(L^1\) precompactness of minimizing sequences after spatial translations throughout the range used. Theorem 3.1 reduces to density minimization, and Theorem 4.1 specifies uniqueness up to translations of the minimizing density. The phase uniqueness step still uses the velocity argument of Casimirs §2. For the prescribed-density power profile, the tangent inequality for the strictly convex power is strict unless the profiles agree a.e. Off its support the kinetic energy exceeds the cutoff in the same comparison. This identifies the minimum after matching both scales. This input is separate from the new 3D proof.

## Classical existence

[Bohun, Bouchut and Crippa, Theorem 1.1, p. 2](https://cvgmt.sns.it/media/doc/paper/2591/vlasov-poisson.pdf#page=2) explicitly records Pfaffelmoser's classical theorem. The sign convention and zero background are given in (1.1)–(1.6). The paper's own subsequent theory of Lagrangian solutions does not invalidate that attribution. For nonnegative compact \(C^1\) data the quoted result includes classical uniqueness and compact support at each finite time. Reverse velocities to apply it backwards. The [edited stability manuscript](../repairs/context/stability/paper/main.tex) makes the attribution explicit. Global classical existence by itself gives no uniform-in-time box.

## Variation in the scattering companion

[Oberlin, Seeger, Tao, Thiele and Wright, arXiv:0910.1555](https://arxiv.org/pdf/0910.1555), Theorem 1.2 on the line. The strong range \(r>2,\ r'<p<\infty\) contains \(p=2\) for each \(r>2\). The [scattering proof](../../return_cost/scattering/main.tex) at lines 1520–1531 applies the result to the inverse transform of the time data extended by zero, first at each radial parameter and then by Minkowski and Plancherel. The later spatial \(10/9\) is not the exponent in this invocation. No part of the new selection paper uses a variational Carleson theorem.

## Quantitative input in the low-frequency paper

[Lemou, Méhats and Raphaël, pp. 14 and 27](https://arxiv.org/pdf/1007.4095#page=27), (3.2) and (4.4). Their estimate requires proximity of the potential in both sup and field norms to the orbit of the star. In [§2](../gap/main.pdf#page=2) the qualitative Theorem 1.2 is used first, together with the common negative stellar energy ceiling. Uniform boundedness of density gives sup convergence, and Poisson pairing gives field convergence. The decreasing rearrangement error in (4.4) is bounded by the launch L¹ distance since rearrangement contracts it and the true transport preserves volume. This gives the squared field estimate up to translation. Compact support and testing the barycenter then fix the frame with the same power. The next power-Casimir argument is given in the new paper. It does not require a constrained minimization theorem for polytropes.
