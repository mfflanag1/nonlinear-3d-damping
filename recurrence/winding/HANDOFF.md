# Reentry for the forward problem

Start with [the manuscript](paper/main.pdf), §1 and §6, then [the audit questions](verify/AUDIT.md). The package is a proposed proof with no independent verdict. The earlier companion and the historical Forward sequence can remain closed. Proof provenance is in [DEPENDENCIES.md](DEPENDENCIES.md).

## Logical order

* Lemma 4 controls the spherical force and gives a strict excess. Fix the smallness budget before fixing a floor for that excess. For a single nonstationary rearrangement its own excess supplies the floor.
* In §§3–5 a hypothetical sequence violating (7) has a frozen limit. The endpoint law and stationary time average have the same density. Invariance belongs to the average. The moment bound is used for tightness and for the overlap of two long-period trajectories at their outer turns.
* In §§6–7 choose two points in a material disk and integrate their relative winding about lower-action exterior points. An endpoint path with controlled projected variation keeps the argument sensitive to thin connections. This rules out overflow to strictly twisting action bands. The remaining possible low-action exception shrinks through a quadratic response bound and a return-time comparison near the center and circles.
* Lemmas 8–9 estimate signed work. Section 9 is independent of the winding argument. The confinement part of §10 needs only Lemma 8 from §§8–9.
* For individual time-integrable force error, §10 uses no work lemma. A hypothetical sequence with sublinear variation forces each angular momentum slice to have asymptotically all its mass on one side of a fixed energy band. Two groups of exterior tracers are essential because the rotation rate of escaping particles is uncontrolled. The limiting fraction below the band is continuous in angular momentum and must be one. Apply the contradiction in §5 with the resulting compact limiting density.

## Decision still needed

The concrete datum is (1), with one fixed small nonzero shear for each tolerance. Retain one all-future support bound across the small family and an absolute positive spatial force gap on each single orbit, even with fresh translations and rotations. No known estimate here forces both.

One useful target is to prove that \(V\) returns below a fixed budget on a positive fraction of some intervals of increasing lengths while retaining the box. Corollary 3 would then give the gap directly. A recurring sequence of isolated low values, together with bounded moment, already rules out integrable convergence by Theorem 2. It alone need not give a gap against arbitrarily slow convergence.

The competing scenario is persistent phase mixing. If testing it, allow level curves to wind linearly. For the shear the excess over the reference energy is of order \(\varepsilon^2\). A weakly mixed stationary limit can lose the fine phase histogram. A contradiction based on equimeasurability of that weak limit would be circular. Seek either a quantitative obstruction to this loss or a limit-selection argument valid with it. Confinement of mass in measure does not control the outermost particle.

## Reproduce

Use a fresh extraction. Run from the directory containing this file with the Python path in [the runner](verify/reproduce.sh) or the portable command in the archive README. Reproduction checks logs, pins and PDF text in scratch. Preserve original files and their pins. No external service, publication or registry change is required.
