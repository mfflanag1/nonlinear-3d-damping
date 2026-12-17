# A connected periodic star near an isotropic polytrope

14 December 2026 · [Standalone paper](paper/main.pdf) · [Source](paper/main.tex) · [Author checks](verify/AUDIT.md) · [Referee guide](HANDOFF.md)

**The earlier proof passed an independent reading. The expanded central lemma awaits a separate check.** For every compact isotropic Lane–Emden star without a point mass, 1 < k < 7/2, and each sufficiently small tolerance there are smooth, nonnegative, periodic solutions whose forces never settle to one shape even after optimizing translation and rotation at every time. A single solution serves for all visits at a fixed tolerance. The distance is the global spatial L² distance. The positive phase set is connected and so is every nonempty velocity fiber. Position support is one fixed closed ball, and phase support has a compact bound for the entire motion. Mass, energy, center, linear momentum and spin agree with the reference.

The first family stays uniformly close in time in phase C¹, H¹ and L¹ and force C² and L². The second starts equally close, and the primary repeatedly travels arbitrarily far from the fixed center of mass as the tolerance decreases. A translated frame with a velocity shift follows it.

**The ball is fixed along an orbit. Its radius diverges across the sequence.** The effect depends on a thin distant layer of nearly circular matter. A local measurement following the primary could miss the change of force shape detected globally. The result leaves open a spatial cutoff common to the data together with small phase C¹ distance. It does not address how typical recurrent data are.

Theorem 1 gives the force distance as a function of any two observation phases. The leading coefficient after dimensional rescaling is 2√π, the L² norm of a translation derivative of the field of a unit homogeneous ball. The perturbations and the occupied phase region are smooth in the interior. No differentiability of the boundary of the positive set is required. Corollary 2 gives lower bounds in powers of the input tolerance. These powers are sufficient for the examples and are not claimed optimal.

All arguments are given here. The earlier qualitative annular construction is preserved separately. There is no input from the long sequence of instability or scattering manuscripts, no numerical hypothesis and no claim of priority, submission or independent certification. Use `sh verify/reproduce.sh` for eight controlled numerical diagnostics and a clean manuscript rebuild.

See [the audit response and pin history](RECONCILIATION.md) for the scope of the review and an exact source diff.
