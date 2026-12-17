# Angular lifts in the single-orbit argument

16 December 2026 · Author revision for independent review

Use this [revised manuscript](folds/main.pdf) and [source](folds/main.tex) for the proof of Theorems 11 and 14. The [patch](folds/from-audit.diff) applies directly to the 24-page version in the audited ZIP. The revision has 25 pages, with the references on page 25. The companion [Visits](visits/main.pdf) is unchanged.

**The audited proof contains a false exactness assertion.** In the direction of increasing angle, the closed one-form $w\,dr-(i-J)\,d\theta$ has period $2\pi J$. A real cost comparison made across disconnected sets of starts can miss a full period. The original proof of Theorem 1 is independent of that assertion.

## Read the changes in this order

| Audit item | Revised location | Argument |
|---|---|---|
| §4.3, common lift | §11, p. 18, lines 1762–1845 | Lift the difference of the two endpoint angles around the launch circle when the terminal degree is one. This comparison exists even if a particle crossed the circular point during the interval. On staying starts the actual cost minus the terminal primitive takes values in a translate of $2\pi J\mathbb Z$. |
| §4.3, Theorem 11 | pp. 18–19, lines 1847–1876 | The shifted oval has degree one. The short vertical segment integral uses only closedness. The $O(\varepsilon^{4/3})$ bound for equal terminal angles puts all minimizers at one lattice value. The strict margin closes the set of starts having that value. |
| §4.3 and m2, Theorem 14 | §13, pp. 22–23, lines 2249–2320 | A boundary crossing gives a direct discrepancy. Inside the tube, degree $d\ne1$ gives the full-circle integral $2\pi J(1-d)$. For $d=1$ a hypothetical small bound on every relevant subarc gives a shared minimizing lattice value, then contradicts the excluded prefix. |
| m1, winding | p. 23, lines 2331–2387 | Only the cycle after subtracting the winding multiple of the launch oval is null-homologous. The final estimate uses the selected arc integral, including the full-circle case. |

The proof uses the auditor's lattice and open-and-closed argument. The endpoint lift avoids defining an angle along any trajectory that exits. An earlier revision used a moving inner particle. This proof needs no auxiliary trapped particle or lower action label. The two versions are independent ways of treating the same issue.

## Scope

All 15 numbered theorem, lemma and corollary statements retain their original text and numbering. Theorem 11 concerns the streaming maximum. Theorem 14 includes the product of the excess squared field distance and the squared interior gradient norm. Corollary 15 continues to use that product, with a smallness threshold depending on the chosen exponential rate. Theorem 1 still uses Visits Theorem 1 and the present Theorem 2. The open-class loss of ordering is in Theorems 2 and 7.

The revision addresses the specified gap. A new independent check of the repair is pending. Approximate returns, unbounded growth of phase derivatives and failure of uniform confinement remain possible. Rung 7 stays open.

See [review instructions](HANDOFF.md) and [verification scope](verify/AUDIT.md).
