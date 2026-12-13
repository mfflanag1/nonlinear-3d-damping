# Codex CLI handoff · Forward XVIII · Global recurrence

Proceed now with original mathematical research on Rung 7. Work persistently, audit the reasoning at checkpoints, and record the strongest sound conclusion with its precise hypotheses. A separate human-directed Claude/Fable session is responsible for the independent audit of XVI and XVII. Do not start or contact it. Continue independently while its verdict is pending.

## Workspace and baseline

The project root on this Mac is `/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping`. This is also the root of the private repository `mfflanag1/nonlinear-3d-damping`. Confirm the working directory, run `nice -n 10 sh handoff/check.sh`, and verify that the tag `forward-xvii-audit-20261213` peels to `8a08350edbb137d532c1f3ef08351d71f1d4c939`. If a mismatch appears, identify the affected dependency before using it. Leave the baseline intact.

Write only within a new `recurrence/` under this project root. If that directory has existing work, inspect and continue it without overwriting another session. Keep scratch and builds in `recurrence/work/`. All other paths are read-only, including the parallel audit directory, historical snapshots and all siblings. Do not touch the radial tree. No Git pushes, registry writes, Colab, automatic external-model review or routing. Use `nice -n 10`, `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`, `PYTHONDONTWRITEBYTECODE=1`, at most four workers and `/Users/maxf/miniforge3/bin/python3 -B`. Use the actual manuscripts on disk for definitions and citations.

## Decision problem

Consider classical nonnegative 3D gravitational Vlasov–Poisson without a point mass near an isotropic compact Lane–Emden star, $1<k<7/2$. Fix the mass and remove center and momentum drift. Seek arbitrarily small data, with the exact topology specified, in a connected single star with a common compact phase support bound for every future time on that orbit. Is there convergence of the force to some equilibrium shape after allowing translations and rotations anew at each time?

A decisive negative witness would be **one fixed datum** for each required smallness tolerance and two sequences $s_n,t_n$ tending to infinity with

$$
\inf_{y\in\mathbb R^3,\ Q\in SO(3)}
\|F(t_n)-QF(s_n)(Q^{-1}(\cdot-y))\|_{L^2_x}\ge c>0.
$$

The constant may depend on the datum. Verify the support, positivity, regularity, conservation laws and absolute force gap. A positive resolution needs a precise open class, a compactness or convergence argument, selection of one limit shape and identification with an equilibrium. Treat sharp rates as a separate question. State exactly which smaller classes a partial theorem covers.

## Read in this order

1. [XVII status](../passage/STATUS.md), [handoff](../passage/HANDOFF.md), [source](../passage/paper/main.tex) §§6, 8, 10, then §§1–5, 7, 9 as needed. Proposition 3, Theorem 5 and (33) are the first tests of a global excursion.
2. [XVI status](../tumbling/STATUS.md), [source](../tumbling/paper/main.tex) Theorems 1–4, 9 and 12, §§6–9. Keep the single growing branch construction logically separate from the infinite spectrum assertion.
3. [XVI author checks](../tumbling/verify/AUDIT.md) and [XVII author checks](../passage/verify/AUDIT.md). Treat all new input claims as provisional, rederive critical steps and state conditional dependencies explicitly. For alternative approaches read [slow evolution](../beyond/STATUS.md), [pulses](../pulses/STATUS.md) and [rigidity](../rigidity/STATUS.md).

## First attack

Use the two separated, oppositely signed smooth interior action populations of XVI, with $\bar f=G(E)+\varepsilon w(E,j)L_3$, $j=|x\times v|$, zero total spin and fixed sufficiently small nonzero streaming. The equilibrium field is exactly stellar. Start with **one** nonconstant outgoing ancient branch. Derive the reversibility test directly. For $Q=\mathrm{diag}(1,-1,-1)$, $R(x,v)=(Qx,-Qv)$, an exact finite-time equality $f(t_*)=f(t_*)\circ R$ would give a symmetric homoclinic by uniqueness. Check how the tail transforms, what the local exit lemma actually excludes and how support is controlled on the middle interval. A coincidence of force shapes cannot replace that phase identity.

For a candidate fast two-sided return, independently check the scattering-map hypotheses in XVII Theorem 5. They include confinement, phase $L^1$ limits and integrability of the $C^1$ field errors with weight $(1+|t|)^5$. Use the **actual characteristics** and $D=F_f-F_*$ to enforce for each occupied orbit

$$
\int_{\mathbb R}v\cdot D(t,x)\,dt=0,\qquad
\int_{\mathbb R} L\cdot[x\times D(t,x)]\,dt=0.
$$

Check the signed projection constraint on active actions too. A promising reduction is to pull both integrals back to the symmetry time, pairing each initial particle with its reversed partner. Derive the parity of both half-line functionals and identify which conditions are automatic. Look for one rigorous obstruction on an open set of labels or a constructive crossing. If using a linearized orbital transform, characterize its kernel over all relevant temporal frequencies, bound the error from replacing actual trajectories, and quantify both tails. Distinguish an obstruction for fast loops from a theorem about arbitrary confined orbits. Finite sampling is a diagnostic.

## What must still be bridged

* XVI gives delayed departures with a different seed for each delay. Confinement is through observation. No instability of the isotropic equilibrium itself follows.
* XVII Theorem 1 matches an incoming tail to an outgoing tail through a long **local** visit. The reverse transition through a global excursion remains open. Theorem 4 gives repeated changes for a single confined datum whose unscaled force gap vanishes. Theorem 7 separates some phase visits to targets with identical fields.
* Even a genuine homoclinic tends to the star. For recurrence, build a repeatable global return or another invariant mechanism. Control the same particles, the conserved phase histogram, the neutral and slow subspaces, and the uniform gap for infinitely many excursions. Explain how midpoint constraints survive iteration. Avoid summable insertions which enforce convergence by construction.
* A no-loop theorem for one family still leaves other routes to recurrent fields. Pivot if the proposed symmetry is too restrictive. Keep the full problem visible.

Maintain `recurrence/STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md` and reproducible tests with falsifying controls. Put a substantive proof in `paper/main.tex` with a warning-free PDF and a SHA-256 manifest. Separate proof, conditional theorem, numerical evidence and open steps. Once the independent report arrives, follow [the intake procedure](INTAKE.md).
