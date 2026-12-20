# Door 4 · independent Codex audit of the Gemini manuscript

**Major revision required.** The universal half-band bound and infinite-codimension argument survive. **Proposition 11(i) fails for the unrestricted class it names.** Theorem 10(b) lacks a proof of the singular-case floor for a displaced star, and Corollary 13(a) lacks the shifted first-order argument. The packet reproduces exactly. **Rung 7 remains open.**

Reviewed on 20 December 2026 UTC. The target is recurrence/frontier_c_gemini_alltime_cneg_mechanisms. Source lines below refer to its [pinned manuscript](replay/recurrence/frontier_c_gemini_alltime_cneg_mechanisms/paper/main.tex). The review used Codex and three built-in Codex reviewers. No Gemini, Claude, Fable, other external model, Git command, shared handoff or registry action was used. All work products, caches and temporary build files were directed inside this audit directory. The target and original siblings were read-only throughout.

## Scores and change after unblinding

| Stage | F | SG | LRG | FS | ES |
|---|---:|---:|---:|---:|---:|
| [Blind freeze](blind/BLIND_VERDICTS.md) | 0 | 4 | 6 | 4 | 3 |
| **Final** | **1** | **2** | **7** | **7** | **5** |

F denotes a counterexample defeating a numbered stellar conclusion in its stated scope. SG denotes a serious proof gap. LRG denotes a gap with a specific local repair. FS denotes a false subsidiary statement or formula. ES denotes an exposition or scope issue. Each group is counted once at its primary severity. The same defect recurring in several summaries or affecting several downstream results does not add to the score. The final score includes package reporting, with the five new documentation groups identified below.

| Change | Reason |
|---|---|
| Blind SG3 → **F1** | Shot 7 permits a different auxiliary profile in each neighborhood. The unqualified uniform bound in 11(i) has a counterexample. A fixed-profile selection remains a narrower open question. |
| Blind SG1 → **LRG7** | Shot 4 supplies the pure clock and trace-ideal estimates. The appended [boundary comparison](BOUNDARY_REPAIR.md) gives a route to the rate for the shielding family, conditional on the repaired Lemmas 5 and 8. The target omits those steps. |
| **SG2 and SG4 retained** | The supporting papers do not transfer the frozen singular witness or establish the requisite shifted adjoint regularity. |
| **LRG1–6 retained** | The cited return proof explicitly handles \(J=0\) for the pure star. LRG6 narrows to uniformity for varying equilibria and the fixed-background limit. |
| **FS1–4 and ES1–3 retained** | No collateral repairs these manuscript issues. |
| **FS5–7 and ES4–5 added** | The diagnostic code, first-pass TeX log, handoff wording and dependency inventory contradict or limit the package descriptions. |

The internal [verification note](replay/recurrence/frontier_c_gemini_alltime_cneg_mechanisms/verify/AUDIT.md) reports no gaps after three passes. Its checks are useful evidence of reproducibility. They do not resolve the mathematical findings below.

## All 13 results

I read lines 1–2096 before opening the collateral. The [equation ledger](blind/EQUATIONS.md) covers all 53 equation labels, with names, source lines and individual checks. The [mechanical coverage check](blind/coverage.txt) matches the labels and all 13 environments in order. The [page index](EQUATION_INDEX.md) matches each equation to the retained PDF. The compiled 74 labels also include 13 results, seven sections and one table.

| Result | Lines | Final verdict and decisive check |
|---|---|---|
| Theorem 1 | 255–284, 354–453 | **Pass.** The odd Dirichlet ground-state identity for \(\sigma\), velocity integration by parts and \(\varrho\le3q\) give the \(3/4\) form bound. Strict comparison on nonzero weighted harmonic mass gives \(\omega_0>\Sigma/2\) for any existing gap mode. The pure-star cutoff and band-overlap argument hold. Existence for every \(k\) does not follow. |
| Lemma 2 | 293–352 | **Pass.** The lower boundary derivative is \(3(1-V)(5-p)V\). The upper defect starts at \(-p(8p-5)r^4/525\) and points strictly inward on its positive boundary. This proves all three inequalities for \(1<p<5\), including the requested range. At \(V=2\) the two secants give \((3/4)\log(15/4)\), and \((4/15)^3(5/2)^4=20/27<1\). |
| Proposition 3 | 459–572 | **Numbered parts pass with FS1 corrected.** The midpoint radial derivative loses one turn gap, canceled by the orbital measure. The tail form is \(O(\delta^{k-1}/\tau)\). Simplicity gives local continuation. FS2 defeats the last sentence of the following remark. |
| Proposition 4 | 588–654 | **Pass on the provisional imports.** The preimage identity and closedness use the compact Fredholm defect. The adjoint injection has the correct minus sign. Nested outer supports on one regular arc suffice for every overtone. Density at the fundamental also follows from the argument of 9(a). |
| Lemma 5 | 668–835 | **LRG1.** At a positive circular diagonal use velocity averaging for density differentiability. At the center estimate \(\nabla h\cdot\nabla_v S\) before projecting. The isolated radial derivative need not be Cartesian Lipschitz. The weighted \(1/2\) modulus is repairable without Dini input. |
| Theorem 6 | 837–949 | **LRG2 after 5.** Recenter the moving pole or excise a uniform \(O(\xi^{1/16})\) strip. The bounded and normalized unbounded cases then give the claimed obstruction under \(Z=0,\ G(h)>0\), the support collar, and unweighted a.e. cancellation. |
| Corollary 7 | 951–997 | **Pass conditional on 5–6.** The paired imaginary part excludes a kernel. A bounded subsequence of the forced response would give zero arc trace by the lower half-window and an ordinary Poisson pair. Positivity on a resonant neighborhood is essential. |
| Lemma 8 | 1034–1392 | **LRG3–4, FS3.** Robin inversion, turning transversality, the circular recombinations, mass and centering check. Give the trial gap estimate, compose Poisson before inversion, and handle the transformed Jacobian and mode derivative in the bare limit. Read interior \(C^{2,1}\) locally. |
| Lemma 9 | 1394–1515 | **(a) passes. (b) LRG7.** The reversed Abel kernel is twice differentiable in its free variable off the circular corner, with positive diagonal. The multiplier has the stated sign and logarithmic or double-logarithmic size. The full operator and source comparison needs the added estimates. |
| Theorem 10 | 1519–1731 | **Partial.** In (a) fix the scalar first, then shrink the perturbation. The infimum conclusion is conditional on the pure assumptions and invertible compression, with ES2's domain qualification. For (b) the zero limit and slower squared-norm lower bound survive for the invertible *perturbed* compression. **SG2** affects its singular addendum. **(c) passes** for the frozen operators with the actual adjoint representer. |
| Proposition 11 | 1743–1797 | **F1 for (i), FS4 in the proof.** Phase closeness on the unrestricted Shot 7 class does not provide uniform fourth derivatives. Part (ii) follows conditional on the mode-density continuity repair in 8. |
| Theorem 12 | 1799–1955 | **LRG5–6.** The Lie coefficient \(+\{H,G\}/2\), bracket and Poisson signs check. The joint central and circular corner needs a different estimate. The conclusion requires the stated uniform collar, frequency, support and quadratic field hypotheses. It does not need Proposition 11 if these are imposed directly. |
| Corollary 13 | 1957–2012 | **SG4 in (a).** The pure first-order proof cannot be cited unchanged. **(b) conditional** on the repaired fixed-background version of 12 and Theorem 6. A complex subsequential limit suffices. Blanket inclusion of the named Casimir families is unsupported. |

## Findings that change what can be claimed

### F1 · The Casimir class does not have the claimed uniform collar

[Full analytic counterexample](CASIMIR_COUNTEREXAMPLE.md). In [Shot 7](replay/recurrence/frontier_c_delayed_echo_closure_v2/paper/main.tex), lines 2112–35 allow any smooth compact \(\Theta\) agreeing with the identity on \(0\le x\le D=2(e_c-U_c)\). The positive transverse moment of \(\chi_1\) allows a fixed \(t>1\) and smooth \(\zeta\) supported above \(D\) with
\(B=\int\zeta(t^2|v_\perp|^2)\chi_1(U_c+|v|^2/2)\,dv>0\).
Take \(\Theta_N=\Theta_0+N\zeta\), and for each \(N\) choose its core scale \(\eta_N\) small enough for phase error below \(1/N\). The core stays harmonic. Before mass normalization,
\[
 [\rho(t\eta_N)-\rho(0)]/\eta_N^2=A+NB+O(1).
\]
At the corresponding scaled radius the quotient by radius squared acquires the factor \(\kappa_N^4/t^2\to1/t^2\). A uniform potential fourth-derivative bound \(M\) would imply \(4\pi|\rho(r)-\rho(0)|\le 5Mr^2/6\), a contradiction.

Shot 7 permits the leaf to change between neighborhoods (2181–82). The null bump preserves this field (2185–2215), and the branch passes through that member. Even non-base members can preserve the divergent quotient by \(C^2\) continuity (2339–41, 2370, 2390). This refutes uniformity across the unrestricted named class. For a narrower existential or fixed-profile reading, prove the action and cutoff estimates for that selection. The example constructs no periodic orbit and does not disprove Theorem 12 with its own hypotheses.

### SG2 · A pure trace floor does not transfer to a displaced singular system

Lines 1551–54 claim a trace bounded away from zero and \(c/\mu\) energy divergence under part (c). The identity at 1723–30 requires the same operators and the same test. Even singularity of both compressions is insufficient. Let \(X=\mathbb C^2\oplus\mathbb C^2\), \(T(u,r)=r,\ c=(e_1,0),\ b_*=0\) and
\[
 P_d(u,r)=(r+\operatorname{diag}(d,0)u,u).
\]
At \(d=0\) the floor is one. For any \(d>0\) the compression remains singular and the joint kernel is trivial, but the shielded trace is \(e_1/(1-d(\gamma-i))\to0\). The [blind record](blind/BLIND_VERDICTS.md) also gives a compact dense-range example with an unchanged one-dimensional kernel. These refute the operator implication. They do not assert that a particular perturbed star realizes those matrices.

Keep Corollary 7's qualitative divergence in the general case. For the stronger result require a displaced witness and control its finite-height error as shown in [the comparison note](BOUNDARY_REPAIR.md). The fixed-system inequality (c) itself is valid.

### SG4 · The first-order force exclusion needs the shifted outgoing test

[Shot 14A's proof](replay/recurrence/frontier_c_gap_mode_multiharmonic_closure/paper/breather.tex), lines 364–408, 509–25, 578–94, 613–28 and 651–68, uses a pure background, Lipschitz control of a differentiated weight expression, differentiable slice numerators, and an outgoing solution with a \(C^{1,\beta}\) imaginary part. Its final regularity step invokes another pure-star result. Door 4 lines 1994–2001 do not establish these facts for all the stated shifted equilibria. For example \(w=-\partial_{p_r}f/p_r\) near circular turns requires a cancellation to control further derivatives even for \(C^{2,1}\) phase data. Theorem 6 alone does not provide such an adjoint test. Supply the shifted Fredholm and dyadic regularity argument and the differentiated-weight bounds, or restrict the result to backgrounds for which these have been proved.

## Other proof repairs and scope

The full local arguments are in [lift.md](blind/lift.md), [shielding.md](blind/shielding.md), [periodic.md](blind/periodic.md) and [BOUNDARY_REPAIR.md](BOUNDARY_REPAIR.md).

* **LRG1–2** address the collapsed simplex, the direction \(\hat x\) at zero, and the displaced singularities at lines 696–706, 773–829 and 918–40. At a common slice the radial energy inequality even yields \(C\sqrt{\xi}\sin^{-1/2}(\alpha/2)\) before angle integration. The needed modulus is integrable.
* **LRG3–4** concern lines 1213–1308 and 1335–91. Use \(E_b=Q_1(b)/2>0\) to bound the translated cutoff weight in \(L^1(db)\) for the trial map. In the non-Dini limit restore the Jacobian and amplitude variation. Strong \(L^1\) approximation of the profile derivatives and the uniform transversality estimate provide a way to pass to the limit. The \(O(1/(b-a))\) mode derivative is integrable in the two-dimensional circular velocity cap.
* **LRG5–6** concern lines 1823–58 and 1884–1937. A smooth localized perturbation of \(C^4\) size \(O(\rho)\) can give a third circular-period derivative of order \(\rho^{-3}\) at radius \(\rho\). The printed \(O(|z|^{-1})\) estimate does not follow. Rescale at \(\rho=\sqrt b\) and prove \(O(\rho/(b-a))\) before multiplying by the \(O(b-a)\) excursion. For the return test, Shot 14A lines 231–44 provide the correct positive-radius crossing charts through \(J=0\). Check their uniform bounds for the moving backgrounds, and use the bounded physical bracket in the third-harmonic estimate at lines 330–41 of that input.
* **LRG7** concerns 1403–11, 1480–1515 and 1694. At zero trace the leading singular part cancels. Control the regular part in centered frequency coordinates, use the rank-one trace norm bound, and compare the bracket separately. The proof in the target estimates the profile remainder alone.
* **FS1–4** are the derivative at 493, the continuum inference at 570–72, the two-derivative gain asserted for the inverse at 1279–80, and interior support of the phase difference at 1761–65. The correct derivative is \(m+r^3\varrho\). A tail in \([.4,.48]\) and core above 1 leave .78 outside every band even though .39 exceeds half the new edge. The inverse preserves regularity already gained by Poisson. Changing the potential or mass scale moves the phase cutoff.
* **ES1–3** require the pure assumptions and \(Pv\in\operatorname{ran}T^*\) in the advertised floor, a defined outgoing problem with positive a.e. weight and collar support for nonattainment, and local interior regularity plus the actual field and frequency restrictions in the breather summary. In particular the upper-half-plane trace limit is distinct from an ordinary zero pair in \(X\).

## Reproducibility and reporting

The unmodified command **sh verify/reproduce.sh --with-inputs** ran in the staged copy. The default Python lacked SciPy, so I put the installed Miniforge Python 3.10.14 first on PATH for replay, with NumPy 2.2.6 and SciPy 1.15.3. No package was installed. The six blind mathematical scripts used only the standard library, with python3 -B and thread limits of one for OMP, OpenBLAS, Accelerate/VECLIB, MKL and NumExpr. The [independent barrier run](blind/barriers.txt) covered 35 indices and 242,193 fine-grid samples, including \(p=4.99999\). The analytic proof supplies the all-index conclusion.

| Check | Evidence and observed outcome |
|---|---|
| Closed declared inventory | [Staging](logs/stage.txt) and [official replay](logs/replay.txt) agree on 15 files including the manifest, 14 package entries, 13 receipt hashes and 11/11 sibling inputs. Both inventory passes succeeded. The local receipt remains unfiled and pending. |
| Exact and numerical checks | [Independent call trace](logs/trace_controls.txt) counted **172 + 12 controls** and **78 + 4 controls**. All predicates passed. Both logs matched by cmp. Per-call tables are [exact](logs/exact_assertions.tsv) and [numerical](logs/numerical_assertions.tsv). |
| TeX and PDF | Two fresh serial three-pass builds matched the archive. A [third retained build](logs/retained.txt) passed explicit cmp against both the staged and original PDFs. **29** pages, **74** unique labels, **0** final warnings, no box issues, missing characters, undefined references or unresolved question-mark pairs. The packaged replay rendered all pages and checked for blank output. |
| Contract | Line 3 matches STATUS and HANDOFF exactly, and the TeX after normalizing its two en dashes. The abstract, contract table, open-doors section, status, handoff and local receipt all leave **Rung 7 open**. No C-NEG witness or C-POS basin is claimed. No numerical diagnostic serves as a proof premise. The imported drafts remain provisional. |

**Retained PDF SHA-256**  
a8e101f88bb9e5ffaccb5ce542bcb51bb1a9ae333c297799d5ee24a445a0a3bf

**FS5 · Diagnostic descriptions.** The [internal audit](replay/recurrence/frontier_c_gemini_alltime_cneg_mechanisms/verify/AUDIT.md) lines 49 and 52 describe a Taylor test through \(r^{10}\), a \(k=.5\) band failure and a negative-\(\gamma\) numerical control. [exact.py](replay/recurrence/frontier_c_gemini_alltime_cneg_mechanisms/diagnostics/exact.py) lines 155–83 run to \(r^6\). [numerical.py](replay/recurrence/frontier_c_gemini_alltime_cneg_mechanisms/diagnostics/numerical.py) lines 168–215 and 389–94 use \(p=5.2\) and a trace outside the discrete range. At \(k=.5\) even twice the radial cutoff is about 0.88221, below 1.15470. The gap scan ends at \(k=2.5\), and the separate barrier scan ends at \(p=4.8\), or \(k=3.3\). Neither tests \(k=3.4\). The listed transversality tests at the circular radius use fractions 0.7 and 1.3, off the circle. The negative-sign control is in the exact script.

**FS6–7 · Handoff.** Line 11 reports “0 TeX warnings across 3 passes” even though the first pass has unresolved references. The clean retained run counted 234, 0 and 0 warning lines. An initial overly broad search also matched the package description “info/warning/error”. I corrected the search and reran from a fresh directory. Line 34 calls \(\mathcal K_\eta\) compact. Its outer \(C^2\) ball need not be compact in \(C^2\), as scaled oscillations on an outer annulus show. The manuscript correctly needs precompactness of the image.

**ES4 · Numerical scope.** The quoted minimum 0.31848308 belongs to a ten-dimensional matrix. The trace has numerical rank ten and the “kernels” use truncation ranks 3, 4 and 5. Lines 368–87 use a linearly spaced lift and constant source, so the factor 3,426 suppression is a synthetic forcing experiment on discretized stellar operators. It does not measure the physical FGR or certify \(P>0\). The endpoints 1.23 and 1.25 retained opposite signs in my [higher resolution probes](logs/trace_controls.txt). This is evidence for a transition, with no continuum localization. The indefinite example in exact.py lines 411–26 tests a single nonzero tilt. This alone cannot show loss of openness at a fixed operator. The general warning is valid. Take \(P=\operatorname{diag}(-1,I)\) on \(\mathbb C\oplus\ell^2\), \(T(u,x)_j=x_j/j\) and \(T_n(u,x)=T(u,x)+u e_n/n\). The trace perturbation tends to zero in Hilbert–Schmidt norm. The original compression equals \(-1\) and every new compression vanishes on the line spanned by \((1,-e_n)\).

**ES5 · Dependency coverage.** All declared hashes close. The [Shot 14A wrapper](replay/recurrence/frontier_c_gap_mode_multiharmonic_closure/paper/main.tex) at 149–57 includes files outside INPUTS.sha256. I separately copied and [hashed](hashes/SUPPLEMENT_SHA256.txt) [twist.tex](replay/supplement/shot14a/paper/twist.tex) lines 7–14 and 152–55, and [match.tex](replay/supplement/shot14a/paper/match.tex) lines 10–109. They supply the quoted twist and overtone compactness. Pin these proof inputs if mathematical dependency closure is intended. [Shot 4](replay/recurrence/frontier_c_fgr_and_crossing_v2/paper/main.tex) lines 111–30, 401–540, 795–863, 919–25 and 1154–84 supply the pure crossing, boundary values, lift and range identity. Its lift theorem is phrased for phase functions. The direct Volterra proof in 9(a) independently gives the density needed in 4.

## UTC timeline and invariance

All times below are 20 December 2026 UTC.

| UTC | Event |
|---|---|
| 06:09:55 | Pinned every target file, with raw SHA-256, byte size, nanosecond mtime and octal mode. Began TeX-only review. |
| 06:17:47–06:17:52 | Rechecked the six independent mathematical scripts and the label ledger. |
| 06:17:52.458677 | [Blind freeze](hashes/BLIND_FREEZE_SHA256.txt) completed for 19 files. Manifest SHA-256 edf786e3df7bed74a6f02096fa1268f58fbb942388400c9b3f87b8510aa4b2a5. |
| 06:17:58 | First unblinded collateral read. |
| 06:18:40 | Copied target and all 11 pinned sibling files into replay/recurrence. Made the copied sibling inputs read-only. |
| 06:18:45–06:18:57 | Packaged replay completed with exit 0. |
| 06:19:34–06:19:41 | Clean retained build, separate diagnostic log comparisons and explicit PDF cmp completed. |
| 06:20:07–06:20:15 | Recorded every diagnostic check and control, plus sensitivity probes. |
| 06:20–06:25 | Checked the cited proofs, derived the Casimir counterexample and wrote the boundary estimates. |
| 06:25:18 | Pinned END and compared both manifests. Rechecked staged files, sibling inputs and blind freeze. |

**100% identical.** All 15 target paths, contents, sizes, mtimes and modes match. Both pairs of manifests compare byte for byte. The 11 original declared sibling inputs also match their staging snapshots in hash and stat. All 19 blind files remain unchanged. See [invariance log](logs/invariance.txt), [START hashes](hashes/START_SHA256.txt), [END hashes](hashes/END_SHA256.txt), [START stat](hashes/START_STAT.txt) and [END stat](hashes/END_STAT.txt).
