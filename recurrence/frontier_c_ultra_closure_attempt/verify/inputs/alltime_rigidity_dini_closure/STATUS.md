# Rung 7 · All-time rigidity of exterior shells

18 December 2026 · Analytic proof draft · Independent mathematical review pending

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Handoff](HANDOFF.md) · [Author audit](verify/AUDIT.md) · [Local replay](verify/reproduce.sh) · [Manifest](PACKAGE.sha256)

**The unrestricted shell theorem goes strictly below the previous exponent. Full Dini closure remains open.** This directory contains an analytic argument. No numerical estimate, computer-assisted spectral exclusion or simulation enters any proof.

## Exterior shells

Let \(f=f_*+S\) be a classical spherical solution, with a static star of mass \(M>0\) inside \(R_0\) and shell supported in a fixed box \(R_0<r_1\le |x|\le r_2,\ |v|\le V\) throughout the time interval. The small norm is in physical phase space including the zero extension. All results apply on either half-line and the full line.

| Result | Assumptions and conclusion |
|---|---|
| Theorem 1 | For \(\beta>\beta_0=\sqrt{3/2}-1\simeq0.224745\), sufficiently small uniform \(C^{1,\beta}\) implies stationarity. Thus \(J=\partial_t\mu=0\). There is no period, recurrence or frequency assumption. This includes \(\beta=1/4\) and the old exponent \((\sqrt3-1)/2\). |
| Theorem 1 at equality | In addition to small \(C^{1,\beta_0}\), a uniform velocity-gradient modulus \(C_0h^{\beta_0}\log(e/h)^{-1000}\) suffices. The constant in the smallness threshold may depend on \(C_0\). The log power is conservative. |
| Corollary 9 | For \(\beta_0<\gamma<\beta\le1\), nonstationary forward-confined shells satisfy \(\limsup_{t\to\infty}\|S(t)\|_{C^{1,\beta}}\gtrsim\|S(0)\|_\infty^{-(\beta-\gamma)/(1+\gamma)}\) for amplitude at most one. This is a quantitative lower bound on every tail. |
| Proposition 10 | For each \(0<\beta\le\beta_0\) a hypothetical nonstationary small solution must display temporal frequency spread of its own enclosed mass on a selected finite interval. The number of Fourier indices needed to capture half the time-varying energy tends to infinity with decreasing witness amplitude. |
| Corollary 11 | At every \(\beta>0\) a shell is stationary if its enclosed mass is a sum of at most \(N\) real-frequency exponentials and the shell is sufficiently small depending on \(N\). Frequencies may coalesce. A general periodic or quasiperiodic force can have infinitely many lines. |

The advance uses a derivative of the product \(B g/\sqrt{2q}\), the signed radial velocity variable \(u=x\cdot v\), and a weighted harmonic amplitude. The velocity derivative is tested against the mass kernel and the endpoint averages. The source transform itself may exceed the witness amplitude. A spatial \(L^2\) estimate for nested orbits offsets the cost of widening the resolvent near large resonant harmonics. The velocity secants sample two specified energy levels on each speed range. All nonlinear terms use the transported distribution and its own Poisson field.

## Connected stars

Proposition 12 treats nonnegative spherical solutions near an isotropic polytrope in the fixed difference norm, with \(0<\beta<1\) and \(k-1\le\beta\). The singularity pins the cutoff, so the original interior force is unchanged and the interior distribution is stationary. The entire solution is stationary if the positive set in phase space or space is connected at one time, if the mass is unchanged, or if \(\beta>\beta_0\). The proof permits contact at the empty boundary sphere and needs no extra center estimate or spectral assumption.

This covers the fixed difference at \(k=3/2,\ \beta\ge1/2\) within the stated range. The argument does not cover \(k=2,\ \beta<1\), nor a general moving cutoff. The prior harmonic-core example with static force does not answer whether an unpinned cusp can carry time-dependent force.

## Unresolved

* General shells at the ordinary exponent \(\beta_0\), lower exponents, general Dini gradients and bare \(C^1\).
* A sharp transport-consistent echo obstruction, or a nonstationary solution in the remaining classes. The power incompatibility in (7.3) concerns the estimates used here. The spectral spread condition is necessary only.
* Force-only rigidity for the unpinned connected-star problem without central density control.

The [milestone](milestone.json) is local and unfiled. No external review, submission or registry update was performed.
