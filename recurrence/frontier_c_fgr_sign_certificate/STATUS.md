# Second-harmonic sign test for the pure Lane–Emden star

18 December 2026 · Local research draft · Review pending

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Reentry](HANDOFF.md) · [Checks](verify/AUDIT.md) · [Inventory](PACKAGE.sha256)

**The invisible kernel is excluded. Strict positivity of the prescribed forcing coefficient remains open.**

## Results

The draft treats spherical gravitational Vlasov–Poisson without a point mass, in central Lane–Emden units, for \(1<k\le 1+10^{-4}\).

* The sharper frequency interval is \(.064<\omega^2<.08775\). Every occupied orbit satisfies \(\Omega^2\ge .0987+.695u+.5u^2\), where \(u=E_0-E\).
* The real response \(P\) satisfies \((PV,V)\ge .12\|V\|^2\) on \(\ker T\) throughout \(.505\le\lambda\le.5925\). This includes \(2\omega\). Consequently \(Z=\ker P\cap\ker T=0\), and the outgoing linear response exists uniquely for every source in the stated spaces.
* A real bounded trace correction gives \(S=P+FT\) with \(\operatorname{Re}(SV,V)\ge .10\|V\|^2\) on the full radial field space. The prescribed source can now be tested by the single trace \(T S^{-1}(c-Fb_*)+b_*\).
* For the unsplit version of Shot 6, Theorem 10, any space containing the interior linear hats in \(r(V-V(11/2))\) at width \(h\le1/64\) has \(D_N\le60h<1\). Equations (8.2)–(8.3) give explicit bounds on \(A_N,B_N\) and a sufficient remaining singular-value threshold. The choice \(h=1/64\) requires 351 hats.

## Proof boundary

The computer-assisted part uses exact rational polynomials, single-threaded native FLINT/Arb at 128-bit working precision and integer interval endpoints. The [interval log](verify/cap.log) encloses the trial, the orbital strip, a bordered tridiagonal inertia calculation and a continuum first-harmonic upper sum. [Exact assembly](verify/assembly.log) checks the final margins. The tridiagonal matrix majorizes the baseline response and has no column representing the quadratic source. The [arithmetic cross-check](verify/crosscheck.log) is diagnostic only.

The actual \(s_N\) for the augmented forcing system has no certified lower bound here. The inequality \(s_N(1-D_N)>A_N B_N\) is unproved. So are \(\Gamma>0\), exact cancellation, and universal exclusion of small phase-\(C^1\) cancellation tunings. With the continuity theorem of Shot 6, a sequence of such tunings must converge to the unique pure cancelling field if one exists.

These results concern forcing by a prescribed mode. They do not establish a nonlinear amplitude equation, convergence, all-time confinement or a fixed-launch late force gap. The campaign decision remains open.

## Offline replay

Run `sh verify/reproduce.sh` from the package root. Append `--with-inputs` for the four read-only contextual hashes and `--higher` to repeat the native calculation at 192 bits. See [AUDIT.md](verify/AUDIT.md) for the toolchain and validation limits.

The [receipt](milestone.json) is unfiled and pending review. No shared registry action is part of replay.
