# Reentry for the transmission and crossing paper

The governing instructions are [here](../../handoff/CODEX.md). Preserve all existing pins. The parent STATUS and HANDOFF are SHA-256 inputs, so this package carries its own notes. Use isolated scratch under ../work/. From this directory run `sh verify/reproduce.sh`.

## Check the transfer first

1. Compare (V) in XXII §1 against Theorem 2 with J = 1. Late membership must be simultaneous for all subbands of each fixed energy interval. A single sequence common to different subbands is unnecessary.
2. Trace the three uses of the weighted defect through §§5–7. Keep the energy margins fixed until after the scaled limit. The supremum in the fast estimate is outside the norm. For a moving window only its bounded length permits passing to a maximal estimate by a finite mesh.
3. Read (25) before using XXII §4. The defect alone does not license the two equal representations of D. Section 9 can be reviewed separately. It uses the actual incoming solution and the XXV estimates.
4. The circular calculation in [the second paper](../circular_return/STATUS.md) uses neither (V) nor the strict estimate here.

## First crossing

The phase equality at one time is the target. At a candidate time and on a common small-j action band, get the two complex coefficients from backward trajectories as in §10. Use (30) with explicit enclosures for the tail, trajectory, action and angular integration errors. The first useful rejection is one violation. A small determinant alone says little. The supplied imposed-field calculation has no self-consistent branch and no validated error bounds.

If the coefficient in (32) remains visible during a compact pulse, Corollary 7 forces a residual later impulse with positive first moment about the end of the pulse. Try the variational equation on the long intervening tail before an iteration argument. The most dangerous case has very small force but a nonvanishing first moment. On a two-sided trajectory restart inside the main pulse as in Proposition 8. This handles small distant tails without paying for the elapsed time. Two substantial separated pulses fall outside this argument.

Keep the distinction between one crossing and infinitely many absolute gaps on one datum. The latter still requires continuation, common support and a lower bound modulo all rigid motions.
