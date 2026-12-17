# A dilute exterior companion cannot maintain its own angular gaps

Local draft for the return-cost campaign. The decision concerns classical nonnegative gravitational Vlasov–Poisson without point masses about a compact isotropic Lane–Emden star, $1<k<7/2$. Seek for each arbitrarily small initial Cartesian phase-$C^1$ tolerance one connected launch with the stellar mass, centered with zero momentum, a compact phase box common to every future time and tolerance, and two sequences of late times with a fixed positive global spatial $L^2$ force gap modulo independent translations and proper rotations. Zero spin would be desirable too. The alternative requires an open class with convergence to an identified equilibrium field modulo those motions.

This note gives an obstruction only. It permits angularly localized exterior matter in a sufficiently strong field from **other** matter. It does not prove relaxation. The comparison Kepler law below is used only at positive distance from the origin.

## Statement

Take a transported nonnegative continuous subdensity $0\le g\le f$ in the full classical flow. In a translating nonrotating frame $x=X(t)+q$, $v=X'(t)+p$, assume throughout $0\le t\le T$ that its positive particles obey

$$
 a\le |q|\le b,\qquad |p|\le B,\qquad 0<a<b.
$$

Require that, at each time, for **every** great circle there is a point on it at Euclidean distance at least $\sigma>0$ from every occupied direction $q/|q|$ of $g$. The points may change independently with time and circle. This holds for a union of a bounded number of sufficiently small caps with arbitrary centers. Let $\delta$ bound the initial Lipschitz seminorm of $g$ in velocity uniformly in position. No later derivative bound, velocity symmetry, eccentricity restriction or phase period is imposed. Take $\mu$ in a fixed compact subinterval of $(0,\infty)$ and write

$$
 d(t)=\sup_{g>0}|F_f(t,X+q)-X''+\mu q/|q|^3|,\qquad
 e(t)=\sup_{g>0}|F_{f-g}(t,X+q)-X''+\mu q/|q|^3|.
$$

Use zero suprema for the empty population. Let $F_g=-\int (x-y)|x-y|^{-3}\rho_g(y)\,dy$, $\rho_g=\int g\,dv$, $m_g=\int\rho_g$. For $T\ge1$ and $\delta$ sufficiently small,

$$
 m_g+\sup_{[0,T]}(\|\rho_g\|_\infty+\|F_g\|_\infty)
       \le C\delta\big(T^{-2}+\sup_{[0,T]}e\big).                 \tag{1}
$$

Constants depend only on the boxes, $\sigma$ and the bounds on $\mu$. In particular no nonzero population of this kind can persist forever if $e$ is at most a fixed multiple of its own maximum field. A rigid translation of the primary accelerated by the companion has $|X''|\le\|F_g\|_\infty$ if it is the barycenter of all other matter. Deformation of that matter still counts. A nonzero $g$ requires an averaged external influence too, as shown below.

## Kepler estimate

On any subinterval $I$ of length $S\ge1$ define

$$
 h=S^{-1}+\int_I d(t)\,dt.
$$

For **each** time in $I$, the set of osculating energies $E=|p|^2/2-\mu/|q|$ of the whole cloud is covered by at most $C$ intervals of length $Ch$, provided $h$ is sufficiently small.

First, when $h$ is small all osculating labels are in a common compact elliptic range with $E\le-c<0$ and $|L|=|q\times p|\ge c>0$. Otherwise pass to a subsequence with $S\to\infty$ and integrated errors tending to zero, centering at the bad particle and time and passing along the longer time direction. Compactness on each finite interval follows from the integral equations and the vanishing total error. The limit solves Kepler in the closed annulus for an infinite half-ray. A zero angular momentum ray cannot do this since $r''=-\mu/r^2$ there. If $E\ge0$, $(r^2)''=4E+2\mu/r$ contradicts boundedness. This argument applies uniformly at both endpoints.

Write $N=L/|L|$, $u=q/|q|$, $A=p\times L/\mu-u$ and $n=(-2E)^{3/2}/\mu$. Then $|A|^2=1+2E|L|^2/\mu^2\le 1-c'$ and the derivatives of $N,A,n$ have absolute values bounded by $Cd(t)$, by their Kepler conservation. For the frame of the orbital plane use a unit vector $P(N)$ obtained by projecting one of the three coordinate vectors and normalizing. Select it at the chosen observation time $s\in I$ with projection length at least $\sqrt{2/3}$. For small $h$ the same chart is valid with uniform bounds throughout $I$. Define $U_N(\phi)=P\cos\phi+(N\times P)\sin\phi$ and write $u=U_N(\phi)$. The fast coordinate is

$$
 \theta=\int_0^\phi\frac{(1-|A|^2)^{3/2}}{(1+A\cdot U_N(w))^2}\,dw\pmod{2\pi}.
$$

The integral over a circle is $2\pi$, by differentiating $\int_0^{2\pi}(c+e\cos w)^{-1}dw=2\pi/\sqrt{c^2-e^2}$ in $c>|e|$. This gives a uniformly smooth circle diffeomorphism including at zero eccentricity. Since $r=|L|^2/(\mu(1+A\cdot u))$ and in Kepler motion $\phi'=|L|/r^2$, one has $|\theta'-n|\le Cd(t)$ in the actual flow. In particular on $I$ the direction differs from the direction obtained with $N(s),A(s)$ and angle $\theta(s)+n(s)(t-s)$ by at most
$$
 C(1+|t-s|)\int_I d .
$$

We use this last estimate on a subinterval of length $\ell=\gamma/h$ starting at $s$ in the longer direction, for fixed sufficiently small $0<\gamma<1/2$. Bin the particles at $s$ into finitely many sets by chart, $N$ and $A$, with sufficiently small fixed bin diameter. In each nonempty bin freeze the common direction map at one representative. By the displayed estimate and uniform smoothness, each actual direction is within $\sigma/3$ of its predicted direction using that map and its own affine angle throughout the chosen subinterval. The hole on the representative great circle therefore gives a hole of fixed angular radius $\beta>0$ among the affine angles at **every** such time.

For clarity, let $K$ be so large that $1/(K\sin^2(\beta/2))\le1/2$. If $J$ angles $\theta_j$ omit an arc of radius $\beta$, evaluate the Fejér kernel $K^{-1}|\sum_{k=0}^{K-1}e^{ikx}|^2$ at their differences from its center. Its average is at most $1/2$. Expanding and applying Cauchy–Schwarz yields
$$
 \sum_{k=1}^{K-1}\big|J^{-1}\sum_{j=1}^J e^{ik\theta_j}\big|^2
 \ge 1/(16K).
$$
For affine angles with pairwise frequency gaps at least $Hh$, the time average of that sum is at most
$$
 K/J+2K/(\gamma H)
$$
by integrating every cross term. Choose $J,H$ sufficiently large to contradict the lower bound. A greedy covering by fewer than $J$ intervals of radius $Hh$ in each bin now gives the assertion since $E\mapsto n$ has derivative bounded away from zero. In particular no minimum separation among the actual labels is assumed.

## Phase height and absorption

At any fixed position and time in $I$ the occupied velocity volume is at most $Ch$, by the energy cover and $4\pi|p|^2d|p|=4\pi|p|dE$. If $0\in I$, the initial height is at most $C\delta h$. Indeed, move radially outward in velocity to the first zero. On the occupied segment $|p|\ge c/b$ so its length is at most $Ch$ by the same cover and continuity of energy. Transport preserves height and mass. For $h$ bounded below both inequalities follow trivially from the velocity box and the initial Lipschitz bound.

Take $D=\sup_{[0,T]}d$ and use windows of length $S=\min(T,D^{-1/2})$ covering the interval, interpreting zero by continuity and using the trivial bounds for $D\ge1$. Then $h\le C(T^{-1}+\sqrt D)$ in every such window. The first one bounds the height for all times, and each bounds the velocity volumes on it. This yields
$$
 m_g+\sup_{[0,T]}(\|\rho_g\|_\infty+\|F_g\|_\infty)
 \le C\delta(T^{-2}+D),
$$
using the common spatial box and local integrability of $|x|^{-2}$. Since $D\le\sup e+\sup\|F_g\|_\infty$, absorption gives (1).

## Cost on the launch interval and a connected bridge

A stronger estimate in time follows by continuity, with $H_g=\|g(0)\|_\infty>0$. For $1\le S\le T$,
$$
 S\int_0^S e\le1\quad\Longrightarrow\quad
 H_g\le C_0\delta/S,\qquad
 m_g+\sup_{[0,S]}(\|\rho_g\|_\infty+\|F_g\|_\infty)\le C_0\delta/S^2.
$$
Indeed, on $[0,s]$ put $y(s)=1+s\int_0^s d$, $y(0)=1$. The phase estimates with $h=y(s)/s$ give $\sup_{[0,s]}\|F_g\|_\infty\le C\delta h^2$ even for $s<1$ by the trivial estimate. Consequently $y(s)\le2+C\delta y(s)^2$ up to $S$. Taking $9C\delta<1$ prevents a first crossing of three. In particular if the localization persists up to $S=2C_0\delta/H_g$ (increase $C_0$ so $S\ge1$), the remaining matter and the frame must supply
$$
 \int_0^S e> H_g/(2C_0\delta).
$$
This is an initial cost. There is no assertion of such a cost on every later window without initial smoothness there.

For a connected phase law one may take $g$ at launch equal to $(f-\lambda)_+$ on a selected union of connected components of $\{f>\lambda\}$, zero elsewhere, and transport it. At every component boundary the excess vanishes. If these selected components lie beyond the initial stellar radius then $\delta$ can be the Cartesian phase-$C^1$ error, by restricting to velocity segments at fixed exterior position. They can be joined to the primary through matter of height at most $\lambda$. It is only the excess whose geometry must persist. The remaining matter, including all bridge particles, contributes to $e$. For example, write $f-g=P+B_1$ with $B_1$ transported, $0\le B_1(0)\le\lambda$, common velocity and space boxes. Then
$$
 \sup e\le C\lambda+\sup_{t,g>0}|F_P(t,X+q)-X''+\mu q/|q|^3|.
$$
The bridge term follows by integrating its conserved height in velocity and applying the Newton kernel bound. In particular if the last supremum is at most $C_1(\lambda+\sup\|F_g\|_\infty)$, (1) gives $m_g+\sup\|F_g\|_\infty\le C\delta(\lambda+T^{-2})$ for sufficiently small $\delta$ depending on $C_1$. This conditional example does not assert the primary response bound. A deforming primary or a different high population can supply precisely the forcing this argument requires.

## Limits and falsifiers

* Full spherical rings need not have any angular hole. A complete thin circular ring in a prescribed Kepler field has arbitrarily many occupied longitudes, including after any time of differential rotation. The proof must use a missing arc.
* A cold singular distribution occupying one mean motion can stay confined to a moving arc in a Kepler field. The energy cover allows one exact frequency. The initial height estimate cannot apply to a velocity measure.
* The observation horizon appears squared. A smooth Kepler tracer cloud restricted in mean motion to an interval of width $c/T$, with a small fixed initial angular spread and sufficiently small fixed bins of eccentricity and plane normals, can remain in a moving cap through $T$. Smooth fixed cutoffs on a compact regular orbital chart times $\delta T^{-1}\chi(T(n-n_0))$ have phase derivative $O(\delta)$ and mass comparable to $\delta T^{-2}$ when nonnegative and nontrivial, by the nonzero velocity derivative of $n$. This tests the exponent for prescribed flow only.
* The proof says nothing against a full thin distant layer whose radius tends to infinity. Uniformity depends on the compact annulus. Nor does a rigid rotation of a localized pattern resolve the required force metric. The self-field estimate is only a necessary test for a candidate mechanism such as a pair of independently moving clouds.
