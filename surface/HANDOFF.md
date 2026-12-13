# From the compact interval to the unbounded tail

The all-longitude argument settles every prescribed compact band for the stars in [the paper](paper/main.pdf). The cutoff can depend on the band. The first-order compatibility at zero costs just a single moment and can be met by a zero of the target. The unresolved task in this release is to solve for all sufficiently large frequencies with **one fixed degree**.

## A route using period levels near the stellar edge

For high positive frequency, look at the period levels \(T=2\pi p/\sigma\) near the radial level with outer turn close to \(S=R^2\). Real observations can use physical turns in a larger annulus depending on the frequency patch, provided the target stays in a common smaller annulus and growth of the lift costs is absorbed by [supplement V](../range/paper/main.pdf). The period test from [supplement VI](../crossing/paper/main.pdf) continues through zero into a uniform disk. This permits mathematical period levels with a slightly negative inner turn and an outer turn going all the way to the surface.

Two period tests are always present. The constants are annihilated, and integration of the squared-radius acceleration shows that \(P'(s)+\sigma^2s/2\) is annihilated too. Determine whether these exhaust the period space. If they do, the two signed longitude-four levels force divisibility by \(s^2\) and remove both directions for large frequency.

The proposed comparison uses irrational \(N\), the first fractional term of \(P\), and the higher coefficients of its inverse near the outer turn. It must also handle a remainder flat at the surface. Merely matching the leading fractional term gives too few equations.

## Reproduction

Run in this directory.

```sh
sh verify/reproduce.sh
nice -n 10 shasum -a 256 -c verify/SHA256SUMS
for directory in .. ../threshold ../chords ../apsis ../junction ../range ../crossing
do
    (cd "$directory" && nice -n 10 shasum -a 256 -c verify/SHA256SUMS)
done
```

