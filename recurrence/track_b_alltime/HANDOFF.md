# Independent Track B handoff

17 December 2026 · Local draft · Independent review pending

Read the [contract and result ledger](STATUS.md), then [the paper](paper/main.pdf) and [self-audit](verify/AUDIT.md). The source is [main.tex](paper/main.tex). No result from the parallel positive track is assumed. This package contains a separate derivation for the original isotropic star. It uses the classical gravitational VP theory and LMR (2012). The work on perturbed equilibria and periodic shells is outside its scope.

## What changed

1. **The RAGE uniformity objection is resolved.** Proposition 3.2 proves the compact-observation operator limit. The nonlinear proof samples phase states in a weak ball and fields in the strong topology. Its stationary second moment sees only point spectrum. The projected static state matters even after translations have been removed.
2. **Signed drift and squared variance have different answers.** Section 4 cancels the signed fast product by a joint spectral truncation. The phase of an actual eigenmode can still carry positive variance. Section 5 gives uniform little-oh at the square-root launch scale by tracking the exterior population.
3. **The unperturbed radial problem has an interval witness.** Start at pp. 11–13. Check the first harmonic, the Jacobian and both period envelopes before reading the code. The exact strict inequalities cover two narrow \(k\) ranges, one containing \(1.01\). They do not verify a scalar transition at the proposed numerical index.
4. **The gap mode has a nonlinear consequence.** Section 8 proves the lower bound for the integral from launch on every fixed slow horizon. It constructs an interior perturbation with a mode component and an exactly tangent canonical displacement. Full uniform waveform tracking needs the extra no-atom hypothesis at \(2\omega_0\).
5. **The all-time translation issue has a real obstruction.** Section 9 constructs a smooth initially unbound cloud, including a connected bridge and exact moment compensation. A large set of outgoing labels has limiting velocities in a strict cone. The local center drifts permanently. Section 10 gives a near-inverse-amplitude first-loss bound under a strictly negative launch ceiling. That case remains dynamically different.

## Reentry priorities

- For the two certified ranges, apply the first integrability condition of (17) at \(2\omega_0\) in the radial sector. A trace condition at every resonant action is needed. The overlap of frequency ranges alone decides neither this exclusion nor radiation.
- To use Theorem 1.1 at \(k=3/2,2,5/2\), exclude field-carrying nonzero point spectrum in **every** degree. Test both the response equation and resonance integrability. A finite-dimensional eigenvalue search will not settle the continuum question.
- For a strictly bound launch, look for a signed energy-work estimate beyond Proposition 10.1 or construct a transfer through zero. The current argument admits an arbitrarily light exceptional set. An escaping component already present at launch cannot resolve this question.
- For a fixed confined orbit, seek a summable estimate across restarts and a selection argument for the limiting equilibrium. None of the small-amplitude statements interchanges the two limits. Even equality of the long-window means would not imply eventual stationarity of the instantaneous field.

## Local replay

~~~sh
shasum -a 256 -c PACKAGE.sha256
sh verify/reproduce.sh
~~~

The [replay record](verify/replay.log) lists the exact toolchain and artifact comparisons. The [audit](verify/AUDIT.md) describes dependencies, the expected failed tests and trust assumptions. The default replay uses no network, earlier package, system registry or repository metadata. It creates a temporary folder under this directory. The default leaves the packaged artifacts intact.

## Scope and provenance

The brief prohibited touching Git, releases and registries. The initial command that read the brief also ran a read-only Git status before that restriction was known. There were no subsequent Git operations and no repository changes through Git. All authored files and scratch builds were kept in this new directory. No earlier research directory was modified. No external reviewer or model was used.

[Local milestone](milestone.json) is evidence for a pending proposal only. Its lane ID and baseline revision follow the local Track A milestone. No live revision was queried and the historical baseline must be rechecked before any future filing. The research-handoff skill ordinarily calls for enqueue and sync. Both were omitted to honor the explicit registry isolation. No submission, release or independent endorsement is implied.

