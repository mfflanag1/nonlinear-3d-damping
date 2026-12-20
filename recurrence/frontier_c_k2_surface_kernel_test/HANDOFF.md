# 15D · Proof guide and reentry

19 December 2026 · [Scope and contract](STATUS.md) · [Manuscript](paper/main.pdf) · [Checks](verify/AUDIT.md)

## The two distinct uniqueness questions

At \(k=2\) the inward density power is \(7/2\). Put \(Y=2(E_c-V)\), \(u_0=2(E_c-e)\), \(\ell=J^2\), and \(v_y^2=Y-u_0-\ell/r^2\). The section \(b=R-d\) puts all crossing labels in a small fixed box. Each such label traverses a common compact interval of positive radii inside the core. First recover the crossing inputs consistent with a spatial reading. Then compare the actual self-consistent extensions through the outer layer. The comparison is needed even after a trace is known.

### 1. Nonzero temporal frequency

Read [trace.tex](paper/trace.tex), especially Lemmas 2 and 3. At the physical zero \(R\), a single circuit changes the sign of the inward \(Y^{7/2}\) equation. The positive germ on that sheet blows up. In logarithmic radius, write the scaled solution as \(u=s^{-4}\) and its squared slope as \(s^{-18}W\). The free coefficient in \(W\) has order 18. Reversing \(s\) preserves that coefficient and changes the sign of the first-order term of the logarithmic equation. The strict comparison \(C_->9/50>C_+\) ensures that the next descending branch reaches a second positive-radius simple zero. These branches continue the inward equation only. The physical exterior stays in vacuum.

At either zero two circuits in radius restore the speed. The first odd term inside the analytic factor in the square-root coordinate has degree nine. Thus the first time residue is at degree five in \(Q_j=u_0+\ell/r_j^2\). Different radii make the real fifth roots of the two periods a local coordinate system. At nonzero temporal frequency the signs distinguish the two legs. Smooth in time with compact frequency support before continuation. Approximation in the transformed variables must control two frequency derivatives, since the input may be bounded without an integrable Fourier transform.

### 2. Arbitrary static measures

Read [static.tex](paper/static.tex) after the coefficient comparison. A time shift has no effect on a static trace. Theorem 5 instead studies
\[
  \mathcal F(z_1,z_2)=\int(1-z_1 u_0-z_2\ell)^{-1/2}\,d\mu .
\]
It vanishes at \((1/Y,1/(r^2Y))\). Continue along the imaginary ray, through finitely many poles to a large positive minimum. Two loops based at the formal zero of \(\sqrt u\) give noncommuting returns near large slope \(D\). Their first commutator in \(x=D^{-5/9}\) starts at degree five. In Lemma 8 the shrinking disks control partial words, and the logarithmic derivative of the leading quotient excludes extra fixed points. Convergence to the identity alone would be insufficient.

Trim the paths at \(\sqrt u=1\). The bounds on **every intermediate path** keep \(1/Y\) and \(1/(r^2Y)\) bounded on a single small label box for every word. At a typical radius there are infinitely many distinct continued values with an interior accumulation point. The one-variable identity theorem followed by polynomial expansion recovers all mixed moments. Opposite constant legs are the residual spherical kernel. Core return requires equal legs, so the returned kernel vanishes.

### 3. Oriented data

In [oriented.tex](paper/oriented.tex) keep the actual tangential direction on both legs. Lemma 9 uses the variation of the return to show that the time increment divided by the scaled slope increment grows like the order of the commutator. This proves uniqueness for holomorphic germs in both variables. Adding a small circle at the trimmed section gives paired time and azimuth periods. Equality of all their exponential multipliers forces equality of
\[
          (u_0+\ell X)^5(\sigma\lambda-j\sqrt\ell X),\qquad j=\sigma m .
\]
At \(\lambda\ne0\) the coefficients determine the leg, index and labels in the interior. At zero frequency a scaling ambiguity in \(|j|^{2/11}(u_0,\ell)\) survives. The scaled labels have distinct outer turns. Continue up to the first turn and eliminate the unique divergent term, then repeat. The zero mode uses Theorem 5. The remaining identities pair \(+,j\) with \(-,-j\). They do not determine every function on the frame group.

### 4. Dynamics and large angular momenta

* [Proposition 4](paper/main.pdf#page=7) gives whole-line late limits, the free noncrossing mean and the actual radial flight estimate. Theorems 1 and 5 apply successively to differences of these limits. The mean cancels because the launch is fixed.
* [coupling.tex](paper/coupling.tex) subtracts the half-turn exactly in the free advance \(\Delta=\pi+\sqrt\ell\, C_0\). The Cartesian flow derivative costs \(C(1+|t|)\), including the radial and circular limits. For a tag with comparison gap \(\gamma=V(b)+\ell/(2b^2)-E_*>0\), the fraction lost at a crossing is bounded by a grazing-strip volume and the square of the integrated core force error divided by \(\eta^2\). The strip term disappears for \(\gamma\ge\eta\). The endpoint force estimate uses bounded spatial densities and the maximal inequality.
* Under (5.4) first discard the small volume of exits from regular free patches. Push the retained population into asymptotic free coordinates. Only bounded density of this pushforward is needed for the weak limit. Analyticity and the circular frequencies preclude constant integer combinations of the two fast frequencies. Preserve the oriented plane when taking the mean.
* [sphericalmean.tex](paper/sphericalmean.tex) uses a single frozen rotation average for both time directions and for the whole class of limits. Compare both virtual spatial marginals using the measured combinations. On the visiting tags the spatial density costs \(CHd^{3/2}\), and the double time integral costs \(Cd\). Subtract the constant core potential before the Poisson test. The comparison against all rotations closes when the noncrossing spatial mean is spherical on the observation interval. Without rotations the remaining term is the nonspherical part of a chosen late snapshot. Taking the best snapshot gives (6.1).
* [selection.tex](paper/selection.tex) is a separate route around the static measure argument for a single spherical launch under pinning or rapid core decay. Filter below the free radial frequency floor and differentiate once. Propagate the rapid error around any fixed finite number of loops. Even mixed differences produce moments after adding a bounded primitive correction whose derivative vanishes on late limits. This proof uses no uniform stability estimate as the moment order tends to infinity.

## What remains open

The delicate places for independent review are the two signed radial barriers, the distortion estimate and the uniform path clearance, the extraction of distributions from the period variables, and the use of both virtual flights with a common autonomous comparison. The second selection proof isolates the spherical conclusion from the long return words.

For a moving core with no integrability hypothesis, (5.1)–(5.3) remain finite-time bounds. They can accumulate over repeated visits. For an arbitrary limiting interior mean, (6.1) can have a nonzero right side. A further advance would have to control the interaction of an invisible angular trace with a permanently nonspherical field, or derive sufficient core decay from launch data. The cap cancellation of [Stream A](../frontier_c_surface_trapped_c1_witness/HANDOFF.md) cannot simply be removed while retaining the same flow. A counterexample must return on one orbit after independent rigid fits for unbounded times.

## Reproduction

Run `sh verify/reproduce.sh --with-inputs` from this directory. The package contains the two scripts and logs, the checked manuscript, the input pins and a pending local receipt. No registry update or external review accompanies this draft.
