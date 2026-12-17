# Exact constraints on a periodic star

14 December 2026 · [Paper](paper/main.pdf) · [TeX](paper/main.tex) · [Author audit](verify/AUDIT.md) · [Referee guide](HANDOFF.md)

**Manuscript results pending independent verification.** Impose the mass and total energy of a compact isotropic Lane–Emden star of index 1 < k < 7/2. Require the phase volumes |{f > y}| to agree for every y above an arbitrary positive threshold a below the maximum, including a. Add any finite list of C¹ Casimirs ∫Φᵢ(f), with Φᵢ(0) = 0. Theorem 1 gives a dichotomy.

* If y^(1/k) belongs to the span of 1 and the derivatives Φᵢ′ on (0,a), only spatial translates of the star remain. This uses the established [Sánchez–Soler minimization and uniqueness result](https://ems.press/content/serial-article-files/16592?nt=1#page=5).
* Otherwise the proposed construction gives smooth nonnegative periodic stars satisfying all those constraints exactly. Their global force takes two shapes at positive L² distance modulo rigid motions on every cycle. This uses the companion [periodic construction](../periodic/paper/main.tex) and [Lemou–Méhats–Raphaël, Proposition 3.6](https://arxiv.org/pdf/1007.4095#page=20).

Hence arbitrarily many fixed integer powers can be matched. For a finite list of distinct powers p > 1, exactly the presence of p = 1 + 1/k changes the answer. Exact matching above a includes the phase supremum. The examples do change the distribution of low values and cannot be rearrangements of the reference star.

**Theorem 4 treats shrinking thresholds and power constraints.** Outside a ball of radius tending to infinity, optimized over the center, the sharp maximum mass has order a^(1+2/k) for a fixed finite list without the exceptional exponent. The display defining B in §7 gives the coefficient by a one-dimensional minimization. The upper bound uses no periodic construction or prior closeness assumption. A sequence of periodic stars approaches the coefficient, uniformly in observation time. This is a statement about exterior mass under the given constraints.

Each constructed solution is close uniformly in time in phase C¹, H¹ and L¹ and force C² and L². Its positive set and nonempty velocity fibers are connected. It has a compact bound for the entire orbit. The spatial radius diverges as the tolerance decreases. Uniform C¹ proximity with one common cutoff across the family remains open. Nothing here determines the behavior of generic data.

Run `sh verify/reproduce.sh` here with the periodic directory beside this one. Five checks and the two external inputs are discussed in the author audit. No external review, release or submission of these claims has taken place.
