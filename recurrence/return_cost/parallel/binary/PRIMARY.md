# How fast must the primary change to keep a dilute companion localized?

This extends the [exterior companion estimate](SECTORS.md). It uses the same full decision and proves a necessary condition, not a recurrent example. For a live primary starting as a star, energy conservation controls the **size** of its exterior response. To drive a dilute localized companion, the primary must also change its potential on the observation interval. Merely having a deformed static or sufficiently slowly evolving field is insufficient.

## Statement

Take a common compact phase box and a classical gravitational Vlasov–Poisson solution without point masses. Distinguish three nonnegative transported populations $P,g,B$ with $f=P+g+B$. They need only be continuous, with the indicated initial derivative bounds. Write $X$ for the barycenter of $P$, use a translating nonrotating frame $q=x-X,p=v-X'$, and assume on $[0,T]$ that

1. $P$ starts as an isotropic compact polytrope $A(e_0-E)_+^k$ in its own rest frame, $1<k<7/2$, with mass $\mu$, radius $R$ and potential $U_*$. One may take nearby rescalings of a fixed star to keep the total mass stellar. All primary positions remain in $|q|\le a-d_0$, with $R\le a-d_0$ and $d_0>0$ fixed.
2. $g$ has mass $m>0$, initial velocity Lipschitz constant at most $\delta$, and obeys the annulus and angular hole assumptions of SECTORS for fixed $a,b,B_{\rm speed},\sigma$. It may instead satisfy the phase holes of RESERVE. The bridge $B$ has initial height at most $C_b m$. Its particles can cross both regions.
3. All constants except $\delta,m,T$ are fixed. In particular the bridge may connect the positive phase sets, and no initial full phase gradient bound is required beyond that on $g$.

Set $D(t,q)=U_P(t,X+q)+\mu/|q|$ in the annulus, meaning the potential of the primary relative to its own monopole. For sufficiently small $\delta$,
$$
 \sup_{0\le t\le T}\|D(t)\|_{C^1(a\le |q|\le b)}\le C\sqrt m.            \tag{1}
$$
If the localization persists up to $S=C_*\sqrt{\delta/m}$ for a sufficiently large fixed $C_*$, then
$$
 \sup_{z\in\{g(0)>0\}}\sup_{0\le t\le S}
 \left|\int_0^t \partial_s D(s,q_z(s))\,ds\right|
      \ge c\sqrt{m/\delta}.                                       \tag{2}
$$
Here $q_z$ denotes the actual relative trajectory, and $\partial_s$ differentiates at fixed relative position. In particular $\sup_{[0,S]}\|\partial_s D\|_\infty\ge c' m/\delta$ on the annulus. A primary exactly stationary in this frame, or with exterior potential time derivative only $O(m)$, cannot support this motion. A frame with common center and momentum can always be chosen by Galilean invariance. Neither rigid rotation nor separation alone is a witness to the original force condition.

## Energy coercivity with two scalar constraints

We prove the estimate used for (1) directly. Work in the primary rest frame at a single observation. Denote the star by $f_*$, write $E=|p|^2/2+U_*(q)$, $y=e_0-U_*$, $w=e_0-E$, $n=k+3/2<5$, $\rho=C y_+^n$ and $p_* = C y_+^{n+1}/(n+1)$ for its density and pressure. Write $\Pi=\int p_*\,dq$. Put
$$
 Q(s)=\frac{k}{k+1}A^{-1/k}s^{1+1/k},\qquad
 d\lambda=kA w_+^{k-1}\,dq\,dp .
$$
The primary $P$ has fixed mass and fixed $\int Q(P)$ under transport and translation. Denote $h=U_P-U_*$ in this frame and $\|h\|_D^2=\int |\nabla h|^2/(4\pi)$. We claim for $\|h\|_D$ sufficiently small,
$$
 \mathcal H(P)-\mathcal H(f_*)\ge c\|h\|_D^2,\qquad
 \mathcal H(P)=\iint |p|^2 P/2-\tfrac12\|U_P\|_D^2.                \tag{3}
$$
Here the spatial center of $P$ is zero and all sources are in a fixed ball. The two invariants and centering are essential in the proof.

For real $a_0,b_0$ small, expand the field energy and add the conserved integrals to obtain
$$
 \mathcal H(P)-\mathcal H(f_*)=\tfrac12\|h\|_D^2+
 \iint\big[(-w+h+a_0)(P-f_*)+(1+b_0)(Q(P)-Q(f_*))\big].
$$
Minimize the integrand pointwise in the first distribution, over all nonnegative values. Its minimizing density in phase space is $A[(w-h-a_0)_+/(1+b_0)]^k$. Integrating the minimized first pair of terms in velocity gives $-C(y-h-a_0)_+^{n+1}(1+b_0)^{-k}/(n+1)$, by integrating the density in the depth variable. The constant and linear terms cancel against the subtracted terms at $f_*$. Thus taking $a_0,b_0$ to minimize the quadratic loss gives the lower bound
$$
 \tfrac12\left(\|h\|_D^2-
       \min_{a_0,b_0}\int(h+a_0+b_0w)^2\,d\lambda\right)
       -o(\|h\|_D^2).                                             \tag{4}
$$
Indeed those coefficients are bounded by $C\|h\|_D$ by the fixed positive Gram matrix and the local Sobolev bound. The Taylor remainder is uniform on a fixed ball by $n>5/2$ and $\|h\|_\infty\to0$. The latter follows from the uniform density and support bounds, hence uniform Lipschitz bounds on potentials, and homogeneous Sobolev embedding into $L^6$. Outside a sufficiently large ball both depth cutoffs vanish.

We verify strict coercivity of the quadratic form in (4). On the homogeneous Dirichlet space in three dimensions put
$$
 W=n C y_+^{n-1},\quad L=-\Delta/(4\pi)-W,\quad
 u=(W,k\rho),\quad
 B_0=\begin{pmatrix}\int W&k\mu\\ k\mu& k(k+1)\Pi\end{pmatrix}.
$$
Velocity integration of $1,w,w^2$ against $d\lambda$ gives the two entries of $u$ and the last Gram entry upon spatial integration, since $\int f_* w\,dp=(k+1)p_*$. Thus the quadratic form is $L+u B_0^{-1}u^*$, where $u$ denotes the pair of columns and $u^*$ spatial integration against each.

On each first spherical harmonic $L$ is nonnegative with kernel spanned in the radial variable by $U_*'(r)>0$ for $r>0$. This follows by differentiating the stellar equation and factoring the quadratic form by that positive solution: for $v$ in a harmonic of degree one, the radial form times $4\pi$ becomes $\int r^2 (U_*')^2 |(v/U_*')'|^2 dr$ for compactly supported smooth radial coefficients away from zero. Closure gives nonnegativity and bounds the integral on each compact subinterval, proving kernel uniqueness. Higher degrees add strictly positive angular terms.

In degree zero let
$$
 Z=y+\tfrac{n-1}{2}r y'.
$$
Then $LZ=0$ by scaling the Lane–Emden equation, also across the stellar boundary. It tends to $e_0=-\mu/R\ne0$ at infinity. Inside the star $-ry'/y$ increases from zero to infinity. Indeed if $z=-ry'/y$ then $rz'=z^2-z+4\pi r^2\rho/y$. The quantity
$$
 r^3(y'^2/2+4\pi p_*)+r^2yy'/2
$$
vanishes at zero and has derivative $2\pi(5-n)r^2p_*>0$. Dividing by $r y^2/2$ gives $z^2-z+8\pi r^2\rho/((n+1)y)>0$, which suffices. Thus $Z$ has exactly one zero in the star and stays negative outside, since there it is affine in $1/r$ with negative endpoint values. Factoring by $Z$ on the two intervals shows $L$ has at most one negative direction on radial functions, by imposing zero trace at that node. For smooth functions vanishing there the boundary term $r^2 v^2 Z'/Z$ vanishes at the simple node and at zero and infinity for compact support. Such functions are dense under this trace constraint by local one-dimensional trace continuity and subtraction of one fixed bump. There is no radial kernel since any regular radial zero solution is a multiple of $Z$, by the radial equation at the origin, and $Z$ is not in $L^6$. Weak kernel elements are regular by the equation with bounded continuous coefficient. All assertions on invertibility away from kernel follow by compactness of the potential term via local Rellich compactness.

On the radial subspace,
$$
 L^{-1}W=-1+Z/e_0,\qquad L^{-1}(k\rho)=\tfrac{k}{2}r y'.
$$
These follow from $L1=-W$, $Ly=(1-n)\rho$ and the definition of $Z$, with decay at infinity. Direct integration gives
$$
 B_0+u^*L^{-1}u=
 \begin{pmatrix}
 (3-n)\mu/(2e_0)&-k\mu/2\\
 -k\mu/2&k(1-k/2)\Pi
 \end{pmatrix}.                                                  \tag{5}
$$
For the first entry use $\int W y=n\mu$ and $\int W r y'=-3\mu$. For the last use $\int\rho r y'=-3\Pi$. The same positive radial identity above at $R$ yields $(5-n)\Pi=-e_0\mu$. Hence the determinant in (5) is $-3k\mu^2/[4(5-n)]<0$.

Finally factor the block form with diagonal blocks $L,-B_0$ and off-diagonal $u,u^*$ in both orders by completing squares. Eliminating the first block gives $L$ plus the negative of (5), so there are at most two negative directions and no kernel. Eliminating the second gives $-B_0$ plus the desired radial form. The latter is therefore strictly positive without kernel. The full form has only the translation kernel already found. Centering removes it with a gap on the fixed box: for a cutoff $\chi=1$ on the common support, the continuous linear functionals $\int h\Delta(q_i\chi)\,dq$ vanish by centering, and on $\partial_j U_*$ they are $-4\pi\mu\delta_{ij}$. A compact perturbation of the identity with this kernel has a uniform positive lower bound on this closed subspace by the spectral gap off kernel and finite-dimensionality of the kernel. This proves (3). Constants can be chosen uniformly for the nearby rescalings, by continuity or rescaling to a fixed star.

## Actual response and orbital work

Because all phase boxes are bounded, $m\le C\delta$, by the initial velocity Lipschitz bound, and the bridge has mass and maximum force $O(m)$. The rest-frame energy of $P$ changes by at most $C m$ throughout the interval. Indeed in the total center-of-momentum frame the momentum of $P$ is $O(m)$, and all kinetic terms of the other matter and all potential terms involving it are $O(m)$ by uniform bounds on all potentials. Subtract these terms from the conserved total energy, including the $O(m^2)$ bulk kinetic energy of $P$. The rest-frame field norm difference starts at zero and is continuous. By (3) and a first crossing at its fixed smallness threshold it stays $O(\sqrt m)$. In $|q|\ge a$ the potential difference is harmonic with a fixed surrounding margin, so Sobolev and interior harmonic estimates give (1). Moreover $|X''|\le C m$ by cancellation of self-force and the bounded force of $P$ integrated against the other matter.

We give details of the improvement over using the size (1) as an arbitrary force error. For $1\le s\le T$ let
$$
 A_s=\sup_{g(0,z)>0}\sup_{0\le t\le s}
 \left|\int_0^t\partial_\tau D(\tau,q_z(\tau))\,d\tau\right|,
 \qquad
 L_s=s^{-1}+\sqrt m + A_s+sm+\int_0^s\|F_g(t)\|_\infty\,dt.
$$
The work identity for $E_K=|p|^2/2-\mu/r$ is
$$
 \frac d{dt}(E_K+D(t,q))=\partial_t D(t,q)+p\cdot(F_g+F_B-X'').
$$
Thus $E_K$ varies by at most $C L_s$. The osculating plane and eccentricity, however, can drift at rate $C(\sqrt m+\|F_g\|_\infty)$. To keep that drift small we use only intervals $s\le S=C_*\sqrt{\delta/m}$, with $C_*$ fixed **before** shrinking $\delta$. The integrated total Kepler force defect is at most $C(C_*\sqrt\delta+L_s)$.

We claim
$$
 \|g\|_\infty\le C\delta L_s,\qquad
 m+\sup_{0\le t\le s}(\|\rho_g(t)\|_\infty+\|F_g(t)\|_\infty)
       \le C\delta L_s^2 .                                       \tag{6}
$$
The constant is independent of $C_*$ provided $C_*\sqrt\delta$ is sufficiently small. If $L_s$ is bounded below at a fixed threshold both estimates are trivial. Otherwise use the compact elliptic range as in SECTORS, taking the threshold and $C_*\sqrt\delta$ small enough for that range. From any observation time choose a subinterval of length $\gamma/L_s$ on the longer side, $0<\gamma<1/2$. The fast rate $n=(-2E_K)^{3/2}/\mu$ changes by at most $C L_s$ by the work identity. The fast angle differs from the affine one by at most
$$
 C(C_*\sqrt\delta+L_s+\gamma).
$$
This follows from the angle derivative in SECTORS and the bound on the rate variation. Plane and eccentricity errors are at most $C(C_*\sqrt\delta+L_s)$, so the bin and missing-arc argument there applies with scale $L_s$. For phase holes one can equivalently use the frozen Kepler actions in RESERVE. The derivative of $A^{\rm Kep}_{-\int n}z(t)$ costs only the force defect by exact Kepler cancellation, and the rate variation above controls the affine replacement. Thus the phase error obeys the same bound. Choose $\gamma$ and the thresholds sufficiently small depending only on the geometry. In both cases the occupied velocities have volume $O(L_s)$ at each position and time and initial height is $O(\delta L_s)$. This proves (6).

To close the estimate suppose $A_S\le 1/S$. For $y(s)=s L_s$, extended by $y(0)=1$, the same trivial bounds give (6) for $s<1$. Hence
$$
 y(s)\le 2+C_*\sqrt\delta+C_*^2\delta+C\delta y(s)^2\qquad(0\le s\le S).
$$
Here $A_s$ is continuous by uniform bounds on the potential time derivative on the compact interval with spatial margin, also obtained by differentiating the particle potential under its mass integral. The first crossing of four is impossible for sufficiently small $\delta$. We conclude $m\le16C\delta/S^2$, a contradiction on first fixing $C_*^2>16C$ (and $C_*$ large enough for $S\ge1$), then shrinking $\delta$. This yields (2).

## Limits

The bound (2) is on a signed integral sampled along an actual orbit, not an integral at fixed position. Slow deformation can still suffice if the amplitude is large enough or if a different population supplies the force. The energy proof needs a controlled initial primary energy and the two invariants. The harmonic estimate needs a gap separating all primary matter from the cloud, though not a vacuum gap in the total distribution. The primary is never assumed spherical after launch. No bound in (1) alone implies that its sampled work is below (2).
