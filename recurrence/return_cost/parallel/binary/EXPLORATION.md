# Dilute exterior companions

Exploratory proofs, 16 December 2026. Rung 7 is open. The [decision and geometry](SECTORS.md) require a single solution at each initial tolerance with indefinitely recurring force differences modulo translations and rotations. Neither the growth of an exterior pattern for a finite time nor its rigid rotation suffices.

**Strongest test for a live star.** Suppose an isotropic compact primary launches with an exterior companion and a possible connecting population of height at most a fixed multiple of the companion mass $m$. Assume a common phase box, initial velocity Lipschitz constant $\delta$ of the companion, and angular localization throughout $[0,T]$ in a fixed annulus beyond the initial star. Every great circle must have some missing direction with a fixed margin at each time. For $T\ge m^{-1/3}$ one must have $m\le C\delta^3$. There is no requirement on the companion's velocity anisotropy, rotation rate or later phase gradients. The primary is free to deform. One can alternatively test missing portions of every Kepler ellipse in full phase space. This test permits a sufficiently light companion and does not apply to arbitrary full shells. A bridge that fills all gaps is allowed when the holes are tested on the transported excess alone.

## Reading order

1. [SECTORS](SECTORS.md) proves the annular dispersion estimate. Angular localization forces few fast frequencies, by averaging squared angular Fourier moments over the dispersion time. The result absorbs the self-field in a phase-$C^1$ launch. It also measures the minimum integrated force required from all other matter.
2. [PRIMARY](PRIMARY.md), the section on energy coercivity, gives a direct centered estimate with mass and a single nonlinear Casimir. The radial calculation uses a two-by-two determinant for every $1<k<7/2$. The remainder of PRIMARY is a separate sampled work test if a spatial margin from primary matter persists.
3. [CUBIC](CUBIC.md) combines these two arguments and proves the live-primary bound. On the required time scale the spatial margin follows from the primary energy estimate. It is not imposed.
4. [RESERVE](RESERVE.md) replaces angular localization by phase holes and allows a radial reference force close to Kepler in $C^2$, including the derivative through circular orbits. No change in the primary response calculation is claimed for a general reserve. For the phase-hole version of CUBIC only the exact Kepler case of RESERVE is used.

## Verification

From the project root the following passed with one worker.

    nice -n 10 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /Users/maxf/miniforge3/bin/python3 -B recurrence/return_cost/parallel/binary/check.py

    frequency discrepancy 4.44e-16, omitted slow angle 4.1755 rad
    speed derivative discrepancy 6.67e-10, zero-fast-mode control passed
    diagonal torus graph invisible to fast-only moments, mixed moment 1
    49 exact Gram determinants passed including mass-only sign control

These test a precessing integrable comparison potential, the speed derivative and zero fast mode, the need for mixed harmonics, and scalar identities including the determinant sign. They provide no evidence of long-time nonlinear confinement. The precessing potential is evaluated only at annular radii. No actual point mass is used in the conclusions.

## What would change the obstruction

A resonance can produce linear growth in time of the primary response to forcing of order $m$. The present proof allows that growth. A uniform $O(m)$ bound on the primary's exterior force error and acceleration would exclude such angular localization forever by SECTORS. For the fixed-scale, phase-small problem it would be useful to show that growth of the specific signed work in PRIMARY is impossible even when the instantaneous force is larger. A live bridge or a deformation at a resonant stellar frequency may matter. A companion of mass $o(\delta^3)$ can still have positive force norm at a fixed tolerance. None of the bounds proves convergence on an open class.
