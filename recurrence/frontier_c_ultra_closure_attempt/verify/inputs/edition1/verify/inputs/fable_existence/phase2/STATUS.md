# Phase 2 status, 17 December 2026

**Rung 7 is open under its contract.** No fixed C1 launch in a fixed compact box with a force that never converges was constructed, and no relaxation theorem was proved.

| Requirement of the contract | New theorem (`periodic/main.pdf`, Theorem 1) |
|---|---|
| One fixed launch per eps | met |
| One compact box for all eps and all times | met |
| Force gap c(eps) > 0 at infinitely many times, modulo rigid motions | met (exactly periodic). c is exponentially small in 1/eps |
| Nonnegative | met |
| Small in C1 | **not met.** Small in the Lipschitz norm only, the launch is not C1 |
| Connected positivity set | **not met.** Star and shell are separate |

| File | Content | State |
|---|---|---|
| `periodic/main.pdf` | Periodic shells around a star. Corollary: smooth connected launches that oscillate with fixed amplitude up to any given time (launch depends on the time) | Proof in manuscript. Four internal referee agents of the same model family, no fatal error, all points repaired. Last edits not reviewed again. No human or other model has checked it |
| `periodic/REVIEW_LOG.md` | All referee points and what was done | |
| `note/main.pdf` | Two mechanisms that cannot decide the question (invariants, slow drift) | Author check only |
| `paper/main.pdf` | First manuscript with the repairs from the Codex and Opus reviews | Edits not reviewed again |
| `verify/` | Numerical checks, `AUDIT_CORRECTIONS.md` for the first package | |
| `NOTES.md` | Chronological notes, dead ends, reasons why C1 stops here | |

## Relation to earlier results of the project
* `recurrence/periodic_revision`: smooth, connected, C1 close, periodic, but the support radius diverges. New here: fixed compact set, at the price of C1 and connectedness. Nobody has both.
* No uniform relaxation near polytropes: known (Forward XVI, first package). Not new here.

## What blocks the C1 contract
At fixed angular momentum a C1 launch must vary across every thin resonance layer, where the motion is expected to be chaotic. The law of the periodic solution is constant there. To follow a C1 launch for all times one needs rates of mixing in these layers. No method is known to the author.

## Decision for the user
Keep the C1 contract, then the next step is mixing in resonance layers. Or accept Theorem 1 as a separate, weaker target and send it to an outside review.
