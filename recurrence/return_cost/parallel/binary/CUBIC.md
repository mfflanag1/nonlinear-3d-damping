# A cubic mass bound with no primary confinement assumption

This uses the two-constraint energy estimate [PRIMARY, (3)–(5)](PRIMARY.md) and the direct [Kepler dispersion estimate](SECTORS.md). It gives a further unconditional test of the localized companion proposal. No separation of the live primary from the companion after launch need be assumed.

Take the statement of PRIMARY with the following changes.

* The launch has $R<a$ with fixed margin, but there is **no later restriction** on the primary positions beyond the common phase box. The placement of the bridge is unrestricted.
* The companion retains its annular localization and holes through $T$. Either the angular holes or the phase holes suffice.
* One may also perturb the initial primary within its fixed initial radius. In its center and momentum frame require the same mass and $Q$ integral as the comparison star, $\mathcal H(P(0))-\mathcal H(f_*)\le C_b m^2$, initial field distance small enough for (3), and all initial comparison energies at most $-\mu/r_0$ for some fixed $R\le r_0<a$. Keep a common height bound. These hypotheses hold for the unperturbed primary with $r_0=R$.

Then for $T\ge1$,
$$
 m\le C\delta(T^{-2}+m^{2/3}).
$$
In particular if $T\ge m^{-1/3}$ then
$$
 m\le C'\delta^3.                                                \tag{1}
$$
For the comparison with a single stellar launch, $\delta$ can be the phase-$C^1$ error when $g$ is a positive excess over a constant bridge height selected in the exterior, as in SECTORS. The connectedness requirement is compatible with a bridge of height at most $C_b m$. The test does not require connectedness.

## Proof

In the rest frame of $P$ put $Y^2=\mathcal H(P)-\mathcal H(f_*)$. For small $m$ the energy comparison and continuity argument in PRIMARY give $Y^2\ge0$ and $\|U_P-U_*\|_D\le CY$ throughout. In fact
$$
 \|P-f_*\|_{L^2_{q,p}}\le C Y .                                   \tag{2}
$$
To see this, expand the energy at $f_*$ adding the two conserved quantities:
$$
 Y^2+\tfrac12\|U_P-U_*\|_D^2
 =\iint[Q(P)-Q(f_*)-Q'(f_*)(P-f_*)]+\iint(E-e_0)_+ P .
$$
The integrand of the first term bounds $c(P-f_*)^2$ by uniform convexity on a fixed bounded interval, since $Q''(s)=A^{-1/k}s^{1/k-1}/k$ for $s>0$. This proves (2), and hence
$$
 \|\rho_P-\rho_*\|_2+\|j_P\|_1\le C Y,\qquad
 j_P(q)=\int pP\,dp .
$$
All velocity and spatial integrals are in common boxes. The Newton force is therefore within $C Y^{2/3}$ in supremum of the comparison force. Split the integral at radius $Y^{2/3}$, using bounded density inside and Cauchy–Schwarz outside. The zero case follows by equality.

Take $S=\min(T,m^{-1/3})$. Stop first at any contact of a primary particle with $|q|=r_1$ for fixed $r_0<r_1<a$, or at $S$. On this provisional interval $[0,s]$, $|F_g|\le Cm$ at primary points by spatial separation and $|F_B|\le Cm$ everywhere by the bridge height and common box. Thus $|X''|\le Cm$ and
$$
 |(Y^2)'|=\left|\int j_P\cdot(F_g+F_B)\,dq\right|\le C m Y,
 \qquad Y(t)\le C m(1+t).
$$
Here the rest-frame energy derivative follows by differentiating kinetic and pair energy along the flow, with acceleration of the frame canceling by zero relative momentum. The inequality for $Y$ follows by regularizing its square root.

The comparison energy along every primary particle therefore varies on the stopped interval by at most
$$
 C\int_0^S [m+(m(1+t))^{2/3}]\,dt\le C(m^{2/3}+m^{1/9}).
$$
For small $m$ this is below $\mu/r_0-\mu/r_1$. Thus no stop occurs before $S$ and even at $S$ the separation holds, by continuity on the compact launch support. This step uses **every** primary particle. No outer mass cutoff is used for the primary.

At companion positions the separation and (2) now give
$$
 |F_P(t,X+q)+\mu q/|q|^3|\le C\|\rho_P-\rho_*\|_1\le Cm(1+t).
$$
Consequently the $e$ of SECTORS has supremum $\le Cm(1+S)$ on $[0,S]$, including the bridge force and primary acceleration. Apply (1) there, using RESERVE with $V=-\mu/r$ if testing phase holes. This gives
$$
 m\le C\delta[S^{-2}+m(1+S)]\le C'\delta(T^{-2}+m^{2/3})
$$
as claimed. Constants are uniform over the stated nearby stellar rescalings.

## Limitation

A localized population of mass much smaller than $\delta^3$ is permitted. A linear-in-time driven response $Y\sim mt$ would reach the scale $m^{2/3}$ at $t\sim m^{-1/3}$. Excluding that response on occupied exterior paths would need more information, such as nonresonance of the relevant stellar frequencies. The estimate does not exclude differential rotation of a complete shell. The same mechanism does not yield an upper bound on the force gap of all nearby solutions.

## Intermittent gaps

Fix $0<\theta\le1$ and put $H=\|g(0)\|_\infty>0$. There is a constant $K_0$ depending also on $\theta$ such that it suffices to have the holes on a measurable subset of measure at least $\theta S$ of the launch interval
$$
 S=\min(T,m^{-1/3},K_0\delta/H).
$$
Indeed the same mass bound holds, and the height term cannot be the minimum. For this assertion the annular geometry without the holes must hold throughout $[0,S]$. Since $H\le C\delta$, $K_0$ can be chosen so $S\ge1$.

Here are the details for either angular or phase holes. The energy and primary estimates up to $S$ use only the annular confinement. Let
$$
 h=S^{-1}+\int_0^S d(t)\,dt
$$
with the total Kepler error of SECTORS. The occupied speed length on any velocity ray at **any** time $s\in[0,S]$ is at most $C_\theta h$. For small $h$ use the phase argument of RESERVE at the exact Kepler potential, with rates frozen at $s$ but angle advanced by the actual integrated mean motion. Specifically for each particle put $n_i(t)=(-2E_i(t))^{3/2}/\mu$. Its true position in phase space is within $Ch$ of the Kepler action applied to its label at $s$ with parameter $\int_s^t n_i(\tau)d\tau$, since the derivative of the inverse action costs at most $Cd$ and the action has bounded derivatives for all parameters by periodicity. There is no accumulated affine rate error on this full interval.

For the finite Fourier list take particles in one small bin on this ray with speed gaps at least $Lh$. Their initial rate differences are at least $cLh$ and vary in total by at most $Ch$, so remain bounded away from zero by $cLh/2$ for large $L$. For $k\ne0$ and $b(t)=n_i(t)-n_j(t)$ the cross term has time average bounded by
$$
 \frac{1}{|k| S}\left(\frac{2}{\min|b|}+\frac{\int_0^S|b'|}{(\min|b|)^2}\right)
 \le C/L
$$
by integration by parts. Thus with sufficiently many separated speeds and sufficiently large $L$ the upper bound on the averaged sum of squared moments contradicts the lower bound $\theta c_0$ from the times with holes. This proves the length estimate. For large $h$ use the box.

In particular $\|F_g(t)\|_\infty\le C_\theta H h$ throughout. By the already proved primary estimate,
$$
 h\le S^{-1}+CmS^2+C_\theta H S h\le C'/S+C_\theta K_0\delta h .
$$
Absorb the last term for sufficiently small $\delta$. The length bound then gives $H\le C''_\theta\delta/S$ and $m\le C''_\theta\delta/S^2$. All constants before choosing the smallness of $\delta$ can be taken independent of $K_0$. Fix $K_0>C''_\theta$ to rule out that term in the minimum. This proves the stated extension. The times with holes need not be consecutive, but their location in the **launch** window matters.
