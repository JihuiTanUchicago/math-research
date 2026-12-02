# Status, rounds 603-615 (Claude, 2026-12-02)

## Proved (PENDING AUDIT)
- R122: tightness of a given support is decidable in polynomial time (linear algebra over Q).
- R123: tightness of a tensor is in RP over Q (annihilator Lie algebra; random element with three squarefree characteristic polynomials), via the CGLV/Strassen regular semisimple characterization.
- R124: support-level obliqueness (orders making a support an antichain) is NP-complete (NAE-3SAT reduction, 200/200 checks).
- Paper consolidated (round 607), with remarks for R122-R124.

## Failed / partial
F046, F047 (border rank via GR and slice decompositions), F048 (mixed free-factor polynomials for C572); C572 tools (decomposition form, Q(S+R) <= Q(S) + sr(R), Gallai-Edmonds reduction); 8-edge gap example settled (Q = nu = 3 over every field).

## Open
C572 (order-3 graph tensors Q = nu), C594 (Chow rank = tensor rank), C604 (border rank hardness), C610/C614 (tensor-level obliqueness / freeness), C582, C584.

## Impact (honest)
R122-R124 settle the complexity of the support conditions in Strassen's theory at the support level (tight easy, antichain hard) and at the tensor level for tightness. They are structural facts about tools used in algebraic complexity, not progress toward P != NP.
