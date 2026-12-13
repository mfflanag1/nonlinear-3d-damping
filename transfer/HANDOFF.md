# Forward VII · Independent review guide

[Source](paper/main.tex) · [Author checks](verify/AUDIT.md)

The central question for review is whether Proposition 7 gains enough time decay on the true characteristics and whether Lemma 8 upgrades the integral estimate to pointwise convergence after removing the steady orbital motion.

1. Audit the two-angle chart at both turning points and the analytic determinant near the center. The negative-energy condition of the isotropic law is not imposed on each limiting label. All confined interior tori must be included.
2. Check Lemma 3 by duality. The zeroth coefficient vanishes for gradient forcing only. Require the slice estimate at fixed temporal frequency before summing the harmonics. The normal to the frequency line changes with the harmonic.
3. In Lemma 4, verify kernel differentiability after the short-time change of velocities to positions and the collar at the chart edge. Lemma 5 uses rough transported signs, so it must not cost a derivative of a label function.
4. In Lemma 6, move derivatives onto the stationary backward test. A hypothesis of bounded derivatives of the late-time true flow would invalidate the intended application. Check the three distinct frequency ranges and the fresh partition for the middle range.
5. Verify the order of limiting arguments for eventual confinement to regular patches. The spatial marginal follows by bounded time shifts, positivity and the dyadic field bound. It is not assumed that all transient orbits are interior. The fixed compact phase bound does matter.
6. An integrable frequency error alone does not imply that time times that error tends to zero. Test the vector-valued extension in Lemma 8, the interval-dependent weights and the estimate for fractions of one time unit. Analyze the two trajectory limits separately.
7. Check the measure argument for the limiting map without assuming it is invertible. The last corollary uses absolute continuity on positive labels. It says nothing about positive-volume vacuum subsets of a support closure.

For continuation, [Forward VI, Theorem 7](../core/paper/main.pdf) supplies a converse direction at a qualitative level. Weak convergence of phase indicators alone forces strong convergence of the field without identifying a target or obtaining the rates needed here. The gap remains production of decay or of a persistent force from one fixed small, confined Cauchy datum.
