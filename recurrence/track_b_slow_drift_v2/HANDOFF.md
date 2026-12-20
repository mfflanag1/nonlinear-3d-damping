# Reentry for release #29 · Track B v2

18 December 2026 · Local analytic draft · Independent review of v2 pending

Start with the [audit response](DIFF_V1_TO_V2.md) and the [manuscript](paper/main.pdf). The field estimates are on p. 31 and the exponent choices on p. 32. [STATUS.md](STATUS.md) lists the assumptions, theorems and remaining open problems.

## What changed

The original result numbers and the small-amplitude scope remain in place. The three proof repairs address the dependence of the estimates on the chart cutoffs, the uniform frequency strip at both corners, and angular regularity for exponential depletion. The exact PDF has SHA-256
`64e0cdfff1ad52b0711ff2c706c4a991be2885f512657f460c42674f31afff6b`.

## Where to check the argument

1. **Uniform strips, pp. 21–22.** In Lemma B the derivative at fixed outer turn is divided by \(\sqrt d\). At the central vertex the unscaled derivative vanishes. The new first-order argument on the rest of the domain uses \(k+3/2<5\) to show that \(rM'/M\) decreases. When both turns scale at fixed ratio, the normalized cumulative mass in the Binet integral decreases. This gives a positive scale derivative of the advance. Check the sign, integrability at each simple turn, and the separate circular limit. The claim concerns \(E\le e_0\), with no exterior collar.
2. **Orders and losses, pp. 15–17 and 19–20.** In Lemma A the determinant from midpoint and squared half-gap to twice the energy and squared angular momentum has order zero. The determinant from the two raw turns loses one gap. The full phase volume has density proportional to \(JT\). The angle integral uses a fixed cosine interval for second derivatives, avoiding a fifth derivative at the surface. Lemma 8.1 only inverts orders \(0,\pm2\). The bracket in (40) comes afterwards.
3. **Blocks and phase, pp. 23–28.** Equation (49) uses a separate smoothing scale from (50). Check the derivative of the inverse matrix in the Poisson bracket, the partition in the normals, and the commutator in (52). A smoothed energy test adds 100 powers to the loss of 1000. The choice \(b_*=a_1/2400\) leaves room for this and for the logarithm. The upper norm budget controls squared distances. Orthogonal iteration of five moments costs the horizon factor \(\delta^{-\beta_*}\).
4. **Angular Hessian, pp. 7–8.** For (17) keep the observation direction in the subtracted radial function fixed during differentiation. The near contribution is controlled by an integral of \(a^{-1/2}\). The far contribution is uniform down to zero radius. This supplies the strain bound in Theorem 4.2(2).

## Reproduce locally

~~~sh
shasum -a 256 -c PACKAGE.sha256
sh verify/reproduce.sh
~~~

The [verification guide](verify/AUDIT.md) describes the ten sequential checks, negative controls and toolchain. The optional `--pdf` mode checks integrity, reconstructs the PDF and renders every page. All temporary work stays under this directory. The v1 numerical runs remain historical evidence only. The replay performs no numerical orbit integration, finite element solve or spectral search.

## Scope and provenance

The (MS) assumption concerns fast mean-square control for general launches in the relevant preserved sector. Prepared tracking and saturation use no mode exclusion. General uniqueness at small \(J\), general spectral exclusion and the fate of one fixed-amplitude orbit remain open.

The [local receipt](milestone.json) is an **unfiled local proposal** in the existing lane. Its base revision is historical, inherited from v1. Any later filing needs a fresh base and an independent review of these changed arguments before it can describe them as verified. Neither the registry nor any other package was changed. No release, submission or publication authorization is recorded.
