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
