# Independent reading guide

Start from [the paper](paper/main.pdf). The notation is local. No proof in another project manuscript has to be assumed. External theorem inputs and their normalizations are listed in [DEPENDENCIES.md](DEPENDENCIES.md). For a blind review, defer the author audit and programs until after an initial proof pass.

## Highest-value attacks

1. In Lemma 4 work at fixed observed radius and speed. Check the uniform speed derivative of the double Fourier coefficient as the normal to the orbit plane becomes singular. Try a perturbation depending on b and concentrated at a radial resonance. Verify that the time window vanishes near zero, including its role in canceling the interior resonant term. Inspect the quadratic endpoint separately.
2. In Lemma 5 derive the speed bootstrap from the measured L² field. Try trajectories just below escape. Identify the precise fixed shell every high-energy visit must reach, check the enlarged observation windows, and test the positivity argument. Check that the low-energy comparison is on true characteristics and covers initially unoccupied labels. Try concentrating the impulse on a small exceptional set.
3. In (12)–(14) integrate first in observation time and retain the angular restriction at the earlier source time. Test the factors of b using a source outside the central ball. Check the division by m after Poisson and the passage from smooth windows to full RMS. In the frame estimate try a rare large translation and arbitrary angular motion of the optimizing rotation.
4. For the upper bound independently invert the velocity-direction average. Test a quadrupole with nonzero radial second moment. Check the outer radial turning region before treating the potential error or the corrections of mass and energy. Verify that positivity and constraints survive the diagonal limit.
5. Re-derive (25)–(27) using the convention of the external stability theorem. In particular separate the transported signed addition from the equimeasurable bulk, check all work signs and make sure the two time integrations in the bootstrap still leave a vanishing factor. Report any dependence on derivatives of the later distribution.

## Reentry after review

The core objective is a force gap for one fixed orbit along infinitely many pairs of late times, or a convergence theorem. This result obstructs a specific family of periodic histories. The next unresolved scale allows a much larger static component than the moving signal. A promising test is to subtract the actual stationary radial background in the two-time estimate and use the thickness of the slow velocity region to bound what can be supported inside its harmonic plateau. The stellar twist used in Lemma 4 is lost on that plateau. Reusing its lower derivative bound there would be incorrect.

A separate issue is the slow angular drift at time 1/b. It drops out against nonzero fixed temporal harmonics but can survive in a window with frequency of order b. Test whether a nonstationary scaled radial or quadrupole profile on that clock is compatible with the exterior force budget. Even a positive outcome would be a finite-window construction until a uniform continuation argument is available.

Keep prior archives and this set of pinned inputs unchanged. Use a fresh copy for reproduction.
