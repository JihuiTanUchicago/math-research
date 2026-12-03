# Status: NP-hardness of order-3 subrank (Claude, updated round 740, 2026-12-03)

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


## 6. Progress rounds 701-719 (route B)

Lemma K (C698):
- R150: with (B, C) fixed, a zero A-column is reachable iff the group matrices M_p are linearly dependent (the (B, C)-image is not 1-concise) iff the off-diagonal patterns do not span ker A. Corollaries: Lemma K for d > r^2; Lemma K' is the diagonal case.
- R151: codimension-one normal form of the hard case: image = <r> + e_0 (x) L, L off-diagonal; basis changes of B, C cannot help.
- F068, F069: one-sided and bounded local row moves do not suffice (about 99% local, not always).

Lemma F (C676):
- R152 (Groebner over Q), R153 (d = 4 census: 312 obstructions, none full over F2), R154 (two-cell group lemma and case-split Groebner: d <= 4 in characteristic 0), R155 (field-free zero/nonzero propagation kills every case: Lemma F for d <= 4 over EVERY field).
- C707: a propagation-consistent case exists iff a perfect induced matching exists (22,359 random supports, d = 3..6); its hard direction implies Lemma F.
- R156: conflict lemma for all-rank-1 consistent cases.
- R157, R158: Lemma F for every full restriction whose group matrices all have rank one (any size, any field): choose non-vanishing, non-bad cells; orientation of the b-value graph (type-c groups) and c-value graph (type-b groups), nonzero coordinates propagate along paths through vanishing off-diagonal entries.
- R159: Laplace deletion keeps fullness (Z - G_q full for a suitable q, at every output index).
- Rank-2 groups (open): read-off rules R0-R9 (F070, F071, F073-F077) and Laplace reduction with vector-tied re-insertion (F078) all fail on rare cases (best: about 1 in 400 at d = 4); C708, C710 record the targets.

Remaining for route B: Lemma K in general (C698) and the rank-2 case of Lemma F (C676 / C707 / C710).
Literature check: pequalnp.com (open-goat/pequalnp-proofs, rounds 704-717): no work on subrank, slice rank or partition rank hardness; no overlap.


## 7. Progress rounds 720-739

Lemma F (C676):
- R160: Lemma F for d <= 5 over every field. Certificate: a SAT encoding of necessary zero/nonzero conditions of a full restriction (case zeroing per R154, diagonal carrier, SDR of the supports, off-diagonal pairing; r722_sat.py, faster r724_sat.py); UNSAT on every connected linear two-cell-group 10-cell support without PIM except 6 non-tight ones (symmetry-reduced census: 16 b-orbits x 6345 c-matchings).
- R161: pattern-level rank-one Lemma F (the R157/R158 proof uses only the four rules).
- R162: pattern-level Laplace deletion. R163: the pairing-free subsystem; its all-rank-1 part is a 2-SAT type problem, strictly weaker than PIM.
- Open combinatorial core: C712 (the four-rule system is satisfiable iff a PIM exists, for tight supports); C713 (local exchange removing rank-2 groups, radius <= 1 in all data), C714 (one rank-2 group, always radius 0), C715 (the contradiction is local to a shortest 2-SAT contradiction cycle and its neighbours).
- Explicit moves and read-offs cover 96-99% but not all cases: F079-F082, F084, F086; minimal cores are large (F085).
- d = 6 census in progress (r723_chunk.py, r737_drive.py, r723_out/): 181 of 696 chunks at round 739, no tight support without PIM admits a pattern.

Lemma K (C698):
- Equivalent to block-fullness (round 729 notes). F083: zero-pattern relaxations are useless for non-full restrictions, so Lemma K needs the algebraic route (R150, R151).

Literature: pequalnp.com rechecked in rounds 721, 725, 729, 732, 736, 740: Lean formalisation mainly of meta-complexity, proof complexity, GCT and circuit lower bounds; no overlap with order-3 subrank hardness.
