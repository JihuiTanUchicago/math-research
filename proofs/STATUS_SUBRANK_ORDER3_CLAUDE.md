# Status: NP-hardness of order-3 subrank (Claude, updated round 700, 2026-12-02)

All results below are PENDING AUDIT. Notation: a support Z is a set of cells (a, b, c); "value degree 2" means every coordinate value lies in at most two cells; tight supports have a constant-sum labelling and are linear (two cells share at most one value). A centre is a cell with no private value. nu_ind(Z) is the largest induced matching. Q is subrank.

## 1. Goal and reduction

Order-4 subrank is NP-hard (R119). For order 3 the programme is

    R136 (nu_ind is NP-hard on tight value-degree-2 supports)
  + C642 (Q = nu_ind on these supports)
  => order-3 subrank is NP-hard.

By R145, C642 on the class containing all R136 instances (every cell-graph component has a non-centre) is equivalent to the local lemma

    L* (C665): for a centre z with a non-centre neighbour,
    Q(Z) <= max over neighbours y of Q(Z_y),
    Z_y = Z - y (y non-centre) or Z - {y, z} (y centre).

As far as the round 674 literature search shows, NP-hardness of order-3 subrank is not known; Christandl-Vrana-Zuiddam note that little is known about the complexity of subrank.

## 1b. Two routes (round 700)

Route A: L* (C665), via R145.
Route B: Lemma K (C698: if Q < d then some value of that coordinate can be deleted without lowering Q) + Lemma F (C676: Q = d implies a perfect induced matching). By induction on d these give C642 for all tight value-degree-2 supports, hence NP-hardness with R136.
Proved pieces of route B: Lemma K' (round 699: if some optimal restriction has all a-group matrices diagonal, a group can be deleted); R148, R149 and the cancellation deletion lemma for Lemma F. Lemma F alone cannot give hardness (F064), and fullness would become polynomial-time decidable (R146).

## 2. Proved

- R135: Q >= 2 iff an induced 2-matching exists (tight supports).
- R136: nu_ind NP-hard on tight value-degree-2 supports (3-SAT gadgets with claws).
- R137, R139, R140, R142: special cases of C642 (bipartite claw-free; odd cycles (1,k,k); W + W; Q(W^{(+)k}) = k).
- R143: C642 when no cell is a centre (substitution); Q = alpha(cell graph).
- R144, R145: C642 <=> L* (non-adjacent centres; general class with a non-centre per component).
- R146: perfect induced matching (all a-values used) is 2-SAT.
- R147: nu_ind >= d - k is decidable in O(d^k poly); hardness needs unbounded deficiency d - target.
- R149: minimal counterexamples to Lemma F are all-pairs and cancellation-bound.
- R148: Lemma F for clean restrictions: a full restriction (Q = d) without genuine cancellation groups yields a perfect induced matching.
- Tools: pivot lemma (claw centre covering a diagonal index), format SAT (Q >= smallest dimension iff simultaneous diagonalisation), torus degeneration (constant-sum labelling; valid over every field via polynomial identities in t).

## 3. Closed routes

- F059, F062: pure substitution certifies an invariant mu > nu_ind (claw 3 vs 2; one-clause gadget 7 vs 6); isolatable claws make this structural.
- F060: hard instances with non-adjacent centres via uniform subdivision (unnecessary after R145).
- F061: linearity cannot replace tightness (Wagner support, Q = 3 > nu_ind = 2).
- F063: claw additivity alone does not close the gadget gap (minimal excess piece: 4-cycle + pendant).
- F065: torus degeneration by constant-sum labellings cannot prove Lemma F in general.
- F066, F067: summary of Lemma F attempts; pure-cell substitution in non-full restrictions.
- F064: full-factor route (Lemma F + PIM hardness) cannot give hardness, since PIM is 2-SAT (R146).
- Meta: no polynomial-time computable upper bound can equal nu_ind on an NP-hard family unless P = NP, so a proof of L* must be a non-uniform local exchange argument.

## 4. Open problems

- C698 (Lemma K, round 698): if Q < d, some value of that coordinate can be deleted without lowering Q. Lemma K + Lemma F => C642 => NP-hardness (alternative to L*).

- C665 (L*): the single missing step for NP-hardness of order-3 subrank.
- C676 (Lemma F): Q = d implies nu_ind = d on tight value-degree-2 supports; equivalent to existence of a clean full restriction (R148); would make fullness polynomial-time decidable. Torus degeneration proves it instance by instance.
- C669 (claw lemma): Q(<r> - C) >= r - 2 for claw-patterned C; no counterexample.
- C685: nu_ind parameterised by deficiency (XP known; bundled Almost 2-SAT).

## 5. Evidence

- C642: all random tight F2 supports (thousands, up to about 14 cells); 12 genuine R136 gadgets (13 to 26 cells) via format SAT.
- L*: 61/61 tight F2 cases with adjacent centres; failures only on non-tight supports.
- Lemma F: 204351 (F2) and 42017 (F3) full tight supports; clean full restrictions in 173185/173185.
- Claw lemma: about 165000 random and 1580 certificate-free sparse F2 images.
