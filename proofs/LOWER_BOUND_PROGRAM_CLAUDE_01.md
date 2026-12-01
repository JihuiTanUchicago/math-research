# Direction change (round 463): from upper-bound gadgets to the lower-bound side

The single-product programme (R054 to R076) bounds what orbit products can achieve, i.e. it studies
upper bounds on \(\sigma(Q_p)\). That cannot help any hardness statement. From round 463 the session
works on the two items with real outside value:

1. **R007/R008 positioning.** The closest recent work (Brand–Kaski–Wang 2026, LITERATURE.md) proves
   NP-hardness for \(S_{d-1,1}\), \(S_{d-2,1,1}\) in characteristic zero, not for \(S_{2,2}\) and not for the exterior
   algebra over \(\mathbb F_2\); it has no FPT result. So R007 + R008 would be a complete complexity picture of
   a strength notion not covered there. Next: write the comparison precisely (which reductions
   transfer, whether R007's technique gives \(S_{2,2}\)-hardness for ordinary quartic polynomials in
   characteristic 2 or 0).
2. **Explicit lower bounds beyond the linear caps.** All rank-type methods are capped
   (LOWER_BOUND_METHODS_NOTES.md: \(n/4\), \(n/6\), \(n/8\), \((n-1)/3\)). The uncapped formulation is the
   rigidity-type statement \(\min_{K\in\ker\mu}\operatorname{rank}(T_0+K)=\omega(n)\). Via LB01 a superlinear explicit bound
   would give a superlinear multiplicative-complexity bound for an explicit quartic, which
   Brand–Kaski–Wang also leave open. Plan: test one candidate invariant at a time on exact small
   cases (\(Q_3\), \(Q_5\), random quartics with known \(\sigma\)); drop any invariant that is a slice-type rank
   (capped) or fails calibration.

Estimated value (session's judgement): item 1 has the higher expected value (a publishable
classification if the audit holds); item 2 has small probability (below 5 percent) but is the only
route here that touches circuit lower bounds.

## Round 464: does R007 transfer to ordinary polynomial strength \(S_{2,2}\)?

Target statement: for quartic forms \(f\in k[x_1..x_n]_4\), deciding \(\operatorname{str}(f)\le t\) (\(f=\sum_{i\le t}g_ih_i\), \(\deg g_i=\deg h_i=2\))
is NP-hard. Brand–Kaski–Wang 2026 prove NP-hardness only for \(S_{3,1}\) and \(S_{2,1,1}\). Step-by-step check of
proofs/R007_LINEAR_HARDNESS.md, replacing the exterior algebra over \(\mathbb F_2\) by the polynomial ring and
contractions \(\iota_x\) by partial derivatives \(\partial_x\):

| step of R007 | exterior ingredient | commutative analogue | verdict |
|---|---|---|---|
| R001 (double contraction) | Leibniz rule for \(\iota_x\) | Leibniz rule for \(\partial_x\); \(\partial_y\partial_x(gh)\) has the same four terms, products of linear forms have rank \(\le2\) | transfers in every characteristic \(\ne2\) (in characteristic 2, \(\partial_x^2\) and the rank of quadratic forms behave differently) |
| Lemma 2 (linear syzygy) | annihilator of \(s_k\) in \(\Lambda(V)/(s_m)\) is \(s_k\Lambda\) | \(k[V]/(s_m:m\ne k)\) is a domain, so \(H'_ks_k=0\) forces \(H'_k\in(s_m)\) | transfers (stronger) |
| Theorem 1 (anchor rigidity), alternative proof via R001 | minimum rank of \(\operatorname{span}(P_i,R_i)\) above \(8s\) | the same field-multiplication forms \(P_a\) as bilinear (hence quadratic) forms; ranks double | transfers in characteristic \(\ne2\), but a decomposition may use squares \(g^2\) (one product, lift rank 1); the bound "lift rank \(\le2r\)" still holds, so the argument survives |
| §2–3 (rank-one modules, guards, monomial criterion) | squares vanish, so monomials are sets | monomials are multisets; the criterion must also list monomials with a repeated variable | needs re-checking; no obstruction found, but the table of §3 step 4 must be redone |
| §4 forcing (R006 / R029) | symplectic geometry of the lift \(\Omega\in\Lambda^2H\); Quinlan's theorem on invertible-matrix spaces | the lift of \(\sum g_ih_i\) is a symmetric tensor; the reverse argument needs orthogonal (Witt) completion of isotropic families and a symmetric analogue of the low-rank dual representative lemma | **main obstacle**: plausible over algebraically closed fields of characteristic \(\ne2\) (Witt's theorem), unclear over \(\mathbb F_q\), and false-in-form over characteristic 2 |

**Conclusion (no theorem claimed).** The local gadgets of R007 transfer to ordinary quartics in characteristic
\(\ne2\); the global forcing step is the only place where the exterior structure over \(\mathbb F_2\) is essential. A
transfer would require a "symmetric R006": for symmetric lifts, high-rank probes force the residual
decomposition. If proved over an algebraically closed field of characteristic 0, it would give NP-hardness
of quartic strength \(S_{2,2}\), the case Brand–Kaski–Wang do not cover. Next: write the symmetric versions of the
two R006 lemmas (low-rank dual representative; kernel bound) and test them by computation on small fields
of odd characteristic.
