# 19C · Proof map and reentry

Local analytic draft, 19 December 2026. [Results and limits](STATUS.md) · [PDF](paper/main.pdf) · [Audit](verify/AUDIT.md). Read [the main source](paper/main.tex) with its three inputs. No change to any predecessor is needed to work from this packet.

## Fixed contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

The same line is in the manuscript and the status file. Rung 7 remains open. The sequence of prescribed pulses and the iterated fields below are intermediate operators. They cannot serve as the required sequences on a fixed orbit.

## What changes relative to the index-two tests

The starting points are the [Gevrey obstruction](../frontier_c_gemini_gevrey_echo_barrier_k2/paper/interior.tex), [vacuum calculation](../frontier_c_gemini_gevrey_echo_barrier_k2/paper/edge.tex) and [16A finite chains](../frontier_c_echo_cancellation_vs_cascade/STATUS.md). The first new question is whether the estimate for a single interaction can still be iterated. The second is how to see the vacuum signal of the full linear field when a different singularity dominates its norm. Both questions can be phrased using exact test operators. The answer for one operator does not by itself extend to the sum over all histories.

Use \(\ell=J^2\), \(x=\Omega\), \(X=x^2\), \(W=L^2(dr)\), \(G=rU'\). The letter \(p\) in the paper denotes \(-\varphi'\). The density exponent is \(k+3/2\). The Abel transform in time uses a positive exponential. Fourier transforms in the threshold variable use a negative exponential. The pairing of two complex amplitudes is bilinear. Switching to a Hermitian adjoint at the entrance changes its coefficient.

## 1. Interior geometry and iteration

Read [Proposition 1](paper/interior.tex) first. On a regular compact patch the nonvanishing velocity gradient of \(x\) at fixed radius lets the high frequency estimate differentiate in \(r\) at fixed \(x\). There is no derivative of the factor \(\exp(i\eta x)\) in this operation. A subadditive cost capped at \(\langle t\rangle^{1/s}\) plus a second cost using \(\eta/(1+t)\) permits a same-time estimate, including the nonlinear term with a smaller radius. At a source turn the mass kernel vanishes like a square root, giving \(N^{-3/2}\). At a receiving crossing and time \(N\), the output has action frequency of order \(N^2\). This gives the sharp uniform order \(2s\). Reuse from \(t\) to \(mt\) already costs a factor \(m^{-1/s}\) of the radius on free profiles.

For Theorem 2, keep \(m\) odd, large and **fixed**. Normalize the mixed Duhamel integral over a short interval by its length times its initial time. Reuse a fixed harmonic \(m-1\) at each window. Both resonances \((l,n)=\pm(m,1)\) contribute with the same sign. The coupling \((V_m,V_1)\) is of order \(m^{-3}\) by the two endpoint second derivatives. Sine Parseval controls the operator tail before taking a large-time limit. Concentrate the bump, shorten the window, then increase \(t_0\). The field on the whole window stays close in direction to one fixed vector through all steps. Growth of the differentiated profiles in the reversed order is dominated by decay of the fixed bump's field at geometrically increasing times.

Corollary 3 needs only observation and reuse bounds, even for norms depending on the point in phase space. A proposed resonant-time multiplier must address the inequality \(H_j\prod_{i<j} M_i\ge c d^j/\|h_0\|\) if it supplies those bounds. This leaves open a change of unknown, cancellations among windows, or estimates requiring correlated inputs. Compact packets require \(s>1\). The analytic rectangle variant addresses only the forward order of the restricted operator.

## 2. Resolved entrance

See [Section 3](paper/threshold.tex), especially Lemma 5 and Theorem 6. Separate the actual force into spectral observations by testing, without removing other harmonics from the inverse.

1. The energy estimate on zero-mean radial data gives a bounded field for all times. At high frequencies the full response matrix has norm \(O(\log(2+\omega)/\omega)\). This is enough for a local Abel calculation even if other frequencies carry modes.
2. With \(u=X-\Sigma\), \(\Sigma=\Omega_0^2\), the local density of the \(P\)-th harmonic has leading tensor \(C_*u_+^k v_*\otimes v_*\). The central layer in \(dr\) only gives a quarter power of extra trace regularity by the argument here. Polynomial division in the Cauchy kernel retains this gain up to an arbitrarily small loss and truncation at the next integer.
3. For the other slices, the paired Hölder orders are just below \(2,5/2,7/2\) for two \(W\), locally bounded, or locally \(C^1\) slots, respectively. One integration in the moving turn coordinate gains a derivative on the larger Fourier scale. The zero lower turn and coalescing turns have separate estimates. Audit these endpoints before trying to strengthen the topology.
4. Expand the regular resolvent through three insertions. A first derivative in operator norm and the better paired estimates suffice up to \(k<7/2\). With \(z=(\omega^2-P^2\Sigma)/P^2\), retain the coefficient \(B_*=(C_*/P^2)(v_*,K_*Q)K_*v_*\). At index three the singular term is \(B_*(-z^3\log|z|+i\pi z_+^3)\) after pairing. Its positive-frequency transform has factor \(12\pi i\,\xi^{-4}\).
5. Smooth time windows kill the Taylor polynomial. Bands localized in the glided action frequency prove failure of the endpoint \(H^{k+1/2}\) and the stated Gevrey lower bound. This uses a local distributional limit. Ordinary scattering needs a separate argument.
6. To get nonzero coefficients choose high primes \(P\), \(M=P-1\), \(\ell_0=P^{-4}\). Near the center both rescaled vectors have the same sine limit. Put the launch just off the selected resonance and the observation on it. The patch is fixed before the time limit.

The actual-input results use (P) or the finite transverse-intersection test on p. 15, avoidance of the central and circular thresholds, and a local inverse. The prime selection under the local variant has the extra critical-value condition stated there. No numerical check here discharges those geometric assumptions. The separate comparison with the [smooth-rates theorem](../../../paper_smooth_rates/main.tex) needs its global hypotheses (P) and (B). It predicts a sharp full force exponent \(5/2\) at index three. The moving zero-velocity endpoint survives the smoother density edge.

## 3. Delayed transfer

[Section 4](paper/cascade.tex) keeps both signs of the old wave, the mean potential coefficient, the full harmonic sum and the lower-order terms. In forward time change variables to \(u=nt-ms\). In the transpose change the other time variable and retain \(2\pi/n\) in place of \(2\pi/m\). The narrow support forces \(n=m-1\) at each leading transfer. With \(b=n/m\) the leading adjoint cutoff is \(v b^{-1}\chi(v/b)\). Moving the derivative off the input and averaging the remaining turn in \(\ell\) gives smooth spatial tests again. This explains why a smooth seed gives a pointwise formula whereas the actual linear field gives a window asymptotic.

For \(q=-k-1\) the envelope after \(r\) steps is \(\delta^{r+1}T^{q+r}\), \(1\le r<M\). Growth starts at \(\lfloor k+1\rfloor+1\). Index three needs \(M\ge6\) to see it at five. The real signal oscillates. The raw operator carries no extra causal inverse between vertices. It uses a prescribed low wave.

## Reentry priorities

* For a proposed global interior argument identify the exact estimates for the mixed pulses. If they cannot be separated, derive a cancellation for the correlated time integrals and both bracket orders on the same support.
* For the true linear input, check transversality at a single high harmonic for a chosen star. Extend the spatial regularity of the transposed test through a causal inverse and prove nonzero linkages after each such insertion. Invertibility on \(W\) alone does not imply either fact.
* At \(\delta T\) of order one the amplitude factors no longer separate successive orders. Any conclusion on a nonlinear orbit needs the simultaneous evolution of the old wave, the mean and the remainder. There is no proof here of global damping, an autonomous growing cascade, a future box or recurrence.

The [audit](verify/AUDIT.md) describes the offline checks. The [local milestone](milestone.json) is unfiled. Independent mathematical review is pending.
