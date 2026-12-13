# Handoff after the crossing argument

The task remains universal necessity for the rapid-return correspondence of [the main paper](../paper/main.pdf). Read [supplement V](../range/paper/main.pdf) for the analytic identities and assembly theorem and [supplement VI](paper/main.pdf) for the crossing result. Review [the audit](verify/AUDIT.md) before promoting either argument.

## Remaining alternatives

For one fixed star, generic central annulus and sufficiently large even degree, the dimension of the analytic test germs vanishes on an open interval by Theorem 1. Theorem 10 in supplement V would therefore give a counterexample if that dimension were zero everywhere. An isolated extra bounded annihilator does not suffice to prevent assembly. A genuine change of dimension is necessary for universal necessity and is insufficient by itself to establish it.

Two regions remain particularly important.

1. **Low positive frequencies.** Below the first accessible radial period level there is no positive integer \(p\) for the crossing argument. The term \(m=0,n=0\) is excluded. Adding this label artificially would alter the invariant projection. A promising distinct route is to consider the increasing collection of all allowed even longitudes at a fixed compact frequency interval. On a fixed annulus, once a finite collection of paths exists its analytic test space is finite dimensional. Further tests cut down that space. Both the base cover and the annulus have to be fixed before an argument about stabilization. At zero frequency \(1/s\) is an actual annihilator at a point. It would have to persist analytically to obstruct the assembly.
2. **The tail at fixed degree.** The bound \(\operatorname{ord}_0 v\le C|\sigma|\) by itself loses to arbitrarily large frequency. Additional simultaneous identities are needed. A concrete target is the order of a period test that also satisfies all radial crossing equations through longitude \(\ell\). The full angular conditions survive after the central divisibility step. Using only the residue throws away all Taylor coefficients of the regular part of the time integral.

## Where to focus at high frequency

Write \(p=n+m/2\). For \(\sigma>C_I(1+\ell)\) the levels on the physical triangle are monotone. The entry of longitude \(-2h\) at \((B,B)\) and the exit of longitude \(+2h\) at \((A,A)\) remain candidates. The reverse two events are ruled out by Theorem 8. Zero-longitude events at both ends remain. For the positive half-line, as frequency increases from a band with zero dimension, an increase can only occur at a loss of a constraint. This follows by the local analytic containment in supplement V. Thus the first appearance of a nonzero test space in the monotone tail, if the dimension has remained zero up to there, needs an exit at \((A,A)\). The window and the monotone regime need not overlap.

For a period index \(p\) at such an exit, the signed tests extend to a common germ in angular momentum using \(v=s^{\ell/2}w\). The integrands are polynomials in the two complex position coordinates times \(w\) and the time exponential. Investigate the regular Taylor coefficients at fixed \(p\) after implicit solution for the outer turn. Establishing independence across many different \(p\) is more useful than counting repeated copies of the same central zero. The one-sided residue calculation alone cannot force any new central jet once \(v\) is divisible by \(s^{\ell/2}\).

## Reproduction

Run within this supplement.

```sh
sh verify/reproduce.sh
nice -n 10 shasum -a 256 -c verify/SHA256SUMS
for directory in .. ../threshold ../chords ../apsis ../junction ../range
do
    (cd "$directory" && nice -n 10 shasum -a 256 -c verify/SHA256SUMS)
done
```

No modification of the six prior releases or the radial tree is required. The new directory is self-contained apart from its conceptual dependence on the previous proof and the existing local toolchain.

