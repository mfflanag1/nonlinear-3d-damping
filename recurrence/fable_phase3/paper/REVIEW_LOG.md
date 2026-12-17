# Review log (phase 3 paper)

All referees are agents of the same model family as the author. They are no substitute for a human or cross-model check.

## Round 1: version 1 (`main_v1_sent_to_referees.tex`, shells only)

**Referee E (proof of Theorem 1, Corollary 2; own numerics): no error, no counterexample.**

| Point | Done |
|---|---|
| Corollary 2 applies Theorem 1 without eps <= eps0 | c = min{eps0, 1/(8C)} |
| a_F = 0 must be treated before "(1+T) eps <= 1" | done |
| varpi may jump: limit b' -> b_* only gives the right limit | use \|b-b'\| <= 2\|b-b_*\| |
| Lemma on the support: L0 < L1 can fail for tiny V | L1 = L0 + 2 r2 V |
| Lemma 4: choice of the interval J, clamping of r | lemma replaced by turning-point coordinates |
| Abstract states the inequality without "small eps" | abstract rewritten |

**Referee F (hypotheses, interior of the star, novelty): no error.**

| Point | Done |
|---|---|
| Title "not smoother than Lipschitz" claims too much | new title, stronger Corollary (bounded C^{1,beta} excluded for fixed T) |
| Linear threshold of Hadzic-Rein-Schrecker-Straub and the method of Lin-Zeng not credited | Section "Earlier work" |
| Abstract: qualifiers; "even smaller" claim unproved | changed / removed |
| c in Corollary 2 | as for E |
| Proposition on the interior of the star: orientation, normalisation of the energy, mass notation | repaired in version 2; the proposition is not in later versions (replaced by Theorem 2) |
| Scope: spherical symmetry, [P2] unpublished, details of the mode computation | stated |

## Round 2: version 3 (`main_v3_sent_to_referees.tex`, shells and star)

**Referee G (Sections 1.1, 2, 3; own numerics, Monte Carlo for the volume element, 27 linear shells): no error in the proofs; one hypothesis missing, two wrong numerical statements.**

| Point | Done (version 4) |
|---|---|
| Lemma on turning points: (2.3) does not imply l >= 0 (add lambda/r^2 to the potential). Assume U' >= 0 | hypothesis and formula l = 2ab W[a,b] added |
| "(d) holds with C = 0.75" is false: the quotient is 1 for m = 0, q = a, q' = b | script now takes the worst case over all pairs; text: C = 1, attained |
| Mode computation, second family: the printed quantity was not the one defined in the text; correct values 8.8 to 2.4 (not 5.5 to 2.2) | script computes the modulus with the cut-off; text corrected |

**Referee H (Sections 1.2, 4; own numerics): no gap in Section 4, but two side remarks false, one hypothesis shown to be necessary by an explicit example.**

| Point | Done (version 5) |
|---|---|
| "We do not know whether there are C1-close nonstationary periodic solutions" is false: a star with an exactly harmonic core carries a periodic pattern with vanishing density. Static force, C1-close, common support, connected | Example checked by the author (exact algebra and numerics, `verify/static_force_pattern.py`) and included with a full proof as Proposition "core". Open question now asked for solutions whose force depends on time |
| The solutions of [Per] are not spherical, their periods tend to infinity. They say nothing on the need for a common support | remark rewritten |
| "The condition at the centre cannot simply be omitted in our proof" is too weak | replaced by the example |
| Properties of modes: silent for 1 < k <= 2, where modes are expected | weighted bound added for all k if the frequency has a positive distance from the orbital frequencies; stated in the remark |
| "periods near those of the modes" | "near integer multiples of those" |
| Criteria of Moreno, Rioseco, Van Den Bosch not cited | PDF read (Theorem 1.2, Corollary 1.3), cited |
| H's Galerkin search for modes below the lowest orbital frequency | repeated with own code (`verify/gap_modes.py`), same values |

## Version 4 (written 13:48-13:55 while round 2 was running; `main_v4_sent_to_referee.tex`)

Stronger star theorem (same inequality as for shells, no C^{1,beta} assumption, long periods up to c/eps), one main estimate for both theorems.

## Round 3: version 4

**Referee I (main estimate, proof of the star theorem, static lemma, corollary, abstract; own numerics): no error in the proofs of Theorem 2 and Corollary 3. Four overstatements in abstract and remarks, four missing explanations.**

| Point | Done (version 6) |
|---|---|
| "What is not proved", item 1, and remark on existence: bounded periods not assumed | added |
| Abstract: C^{1,beta} bound claimed for all T <= c/eps, proved only for (1+T) eps <= c beta | condition added |
| Abstract: "this is necessary" refers to three properties, only the exponentially small amplitude is shown to be necessary | named |
| "periods near those of the modes" | "near integer multiples of those" |
| (A1) not fully verified for the mean potential (sign of U', second derivatives) | two sentences added |
| Solutions are constant along characteristics: not said for Lipschitz solutions | said in Section 1 |
| Convergence of the resonance points when the resonance leaves the interval | inequality with both functions added |
| First equation of the mode outside the orbits considered | sentence added |
| Condition at the centre is used only for the time mean | Theorem 2 now assumes it only for the mean (stronger theorem) |
| Remark on modes stronger than Theorem 2 | Theorem 2 now assumes only that no multiple of 2 pi/T is within d of a mode frequency |
| Symbols with two meanings | kappa, d, rho changed; E_0 and C kept |
| Numerics: static lemma quotient <= 0.603, modes below the lowest orbital frequency for k = 1.02, 1.1, 1.2 only | third independent computation with the same result |

**Referee H, second task (version 5, `main_v5_sent_to_referee.tex`: example, remarks, Proposition 10 (ii), Sections 8 and 9): the example is correct. Repairs elsewhere:**

| Point | Done (final version) |
|---|---|
| "What is not proved", item 1, needs bounded periods | was already added after I |
| [HRS] has modes of polytropic shells only under an assumption on the period that was checked numerically | checked in the PDF (Theorem 8.15, Remark 8.16), text corrected |
| "bounded in C^{1,beta}" only for beta <= min{1,k-1} | stated |
| Abstract "this is necessary" | was already changed after I |
| "k <= 1.2", "k >= 1.25" are only computed values | stated |
| Log of `static_force_pattern.py` older than the script | rerun, all logs match the scripts |
| Section 7: bound on G, monotonicity of U, letter e used twice | corrected, core radius is now delta |

The corrections after the last reports of I and H are small and were not reviewed again.
