# Radial periodic branch

Local research drafts. The full common-box phase-\(C^1\) decision is open. All results here use spherical force. When the phase law itself is nonspherical, its simultaneous rotation average \(g\) is transported by that same force and gives the same density. A period of \(g\) is a stronger hypothesis than a period of the field. No assertion here produces a nonstationary confined witness.

## Strongest estimates

1. [Exterior force readings](SENSORS.md) gives a time-window variance estimate for every \(1<k<7/2\), without any condition on the stellar point spectrum, periods, or location of the changing field. Finitely many smooth force tests outside a small fixed ball suffice. This assumes the cutoff function defining \(g\) remains close in \(C^2\) throughout the window.
2. [Two distinct regular states](RETURN.md) converts that estimate into an absolute lower bound on every sufficiently long regular interval, even with intervening uncontrolled motion. This uses the local energy and sorting lemmas of Forward XI. It requires finding genuinely nonstationary trajectories with unbounded lengths of regular intervals.
3. [Limiting frequencies](FREQUENCIES.md) gives a compact countable set of candidate frequencies. It is finite for \(k>2\); exceptional edge contacts are distinguished from ordinary odd radial eigenvalues. For bounded periods of \(g\), only initial cutoff-function smallness is needed. [Rank and cadence](RANK.md) gives a generic test count based on maximal spectral multiplicity, plus a fixed sampling mesh.
4. [Two graph parameters](GRAPH.md) returns to initial phase \(C^1\) smallness and bounded phase periods. It bounds fluctuations on all compact regular interior actions by the total changing density. It gives the frequency obstruction if a vanishing share of this density comes from outside an exhaustion of those actions. This last condition does not follow from the phase bound.

For the methods behind these results see [Hardy division](HARDY.md), [arbitrary windows](WINDOW.md), and [the one-parameter twist estimate](TWIST.md). The global estimates extend and use methods of [Forward XI](../../../../rigidity/paper/main.tex), particularly the phase power, orbital chart, sorting, surface norm analysis and strict local energy estimate. No prior numerical spectral certificate enters. The arbitrary-window version in SENSORS.md supersedes WINDOW.md for the strongest statement, using the simpler sorting proof of Forward XI.

## More localized tests

* [One-turn resonance](RESONANCE.md) assumes only initial phase \(C^1\) smallness and a period of the rotation average admitting one full fast radial turn. A compact pulse must have increasingly rapid time dependence toward its edge. Finite Fourier degree and even Gaussian Fourier tails are excluded.
* [Several turns](MULTITURN.md) uses no temporal regularity hypothesis. Weak limits of the rescaled changing force lose every harmonic meeting an interior resonance. The force is normalized by its own time-dependent part.
* [Rough cutoff](ROUGH.md) retains only first derivatives at the velocity cutoff in the compact-pulse exclusion, with extra central regularity and a period-mean curvature hypothesis.
* [Analytic crossing traces](TRANSIT.md) recovers the core by continuing in inverse speed at fixed pericentre. This tests a different subclass and includes a nonperiodic alternative.

## Controls

The algebra tests in [check.py](check.py) concern the squared-turn Jacobian, a harmonic control, Hardy division with a nonvanishing control, velocity-shell exponents and short-arc summation. They do not evolve the nonlinear equation. The observed maximum relative determinant error was \(5.64\times10^{-9}\), the harmonic period derivative was zero, the nonvanishing control grew by a factor \(16.016\) on 16-fold refinement, and the short-arc ratios were 0.00328 with harmonic division and 0.99799 without it. The attempted nice invocation reported that the host denied the priority adjustment. No parallel workers were used for these checks.

## Final scope checks

* [FREQUENCIES.md](FREQUENCIES.md) includes the stronger bounded-period conclusion of normalized density convergence with one time derivative along a subsequence. Its limiting profile extraction uses the **changing density** for normalization. A constant stationary bias, however large relative to that change, is incorporated into the mean potential.
* [GRAPH.md](GRAPH.md) also gives a second sufficient condition for the same candidate period set: a bounded ratio of phase rms to density rms. This permits a vacuum region of fixed volume. It does not give a uniform bound on this ratio.
* [RANK.md](RANK.md) counts readings by the maximal dimension of a single frequency's density space. This is a linear detection statement. Some modes in the transformed space might lack a nonlinear realization.
* [ROUGH.md](ROUGH.md) uses a central curvature test that is automatic for the smoother hypotheses of HARDY.md. An arbitrarily small phase \(C^1\) perturbation alone gives no corresponding uniform curvature bound here.
* For qualitative recurrence the remaining missing step is still the construction of nonstationary regular windows of unbounded length on a single orbit, or some different mechanism that replaces these conditional estimates. None of the lemmas ensures that the phase derivatives stay under control on such windows.

## Forward launch estimates for a dilute exterior component

These later drafts instead study actual launches and include the field of a live exterior gas. The central attraction is generated by a regular star. Every guaranteed time interval here is finite for each datum.

* [HALO.md](HALO.md) gives damping toward an exact comparison equilibrium and a phase scattering approximation through \(A\epsilon^{-1}\log^2(1/\epsilon)\) for each fixed \(A\), on regular eccentric exterior patches. It includes a weighted causal response estimate.
* [BRIDGE.md](BRIDGE.md) admits additional arbitrary spherical launch errors of sufficiently high polynomial order throughout a fixed energy box, including connected positive launches.
* [POWER.md](POWER.md) extends the horizon to \(\epsilon^{-1-\alpha}\) for some \(\alpha>0\) under a fixed Gevrey-2 bound on the halo, allowing stretched exponentially small launch errors in the box.
* [ECHO.md](ECHO.md) constructs an arbitrary fixed number of successive amplified force pulses for the full dynamics in the logarithmic window. For each \(k\ge3\) and fixed logarithmic loss this rules out uniform damping at power \(k\) from \(C^k\) control, even for a residual set of fixed normalized profiles in a suitable relative neighborhood. The pulses shrink with the launch size.

The ancillary checks in [halo_check.py](halo_check.py) are local algebra and quadrature tests. They were run here with

    nice -n 10 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /Users/maxf/miniforge3/bin/python3 -B halo_check.py

The script aborts at priority below niceness 10. The unit tangent error was \(4.63\times10^{-10}\) with intermediate maximum 1.000000000 and wrong-metric maximum 1.39944. The fast-time equation error was \(8.84\times10^{-10}\) with 0.0455 if the denominator correction was removed. The mixed angular derivative relative error was \(7.45\times10^{-8}\). The angular transform norms for indices 16, 32, 64, 128 were 0.26931, 0.20549, 0.15265, 0.11128 compared with 0.52052, 0.51979, 0.52036, 0.51890 for repeated columns. The sampled echo sum maximum was 1.000000 and the control without angular smoothing grew by a factor 63.81. These checks provide no numerical test of long nonlinear trajectories.
