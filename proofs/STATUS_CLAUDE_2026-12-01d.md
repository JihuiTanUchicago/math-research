# Status, rounds 535-555 (Claude, 2026-12-01)

## New registered results (all PENDING AUDIT)
- R094: prk(C_k(T)) = sr(T) for the copy tensor C_k(T) = sum T_abc x_a y_b z_c w^1_c...w^k_c, any field. Proof: lift slice terms; lower bound by contracting a copy with a vector supported on an information set of the kernel of the singleton-block factors. Consequence: partition rank NP-hard for d >= 4 over every field (with Blaeser et al. SODA 2021).
- R095: gap lemma 9n + minUnsat/3 <= VC(G_phi) <= 9n + minUnsat for the Blaeser et al. gadget; own constant-sum antichain labelling (round 542). Inapproximability 1 + eps/(81B).
- R096: one-split covering formula (slices + {12|34} terms) under a lex antichain hypothesis; sharp by the F035 tensor.
- R097: prk = slice covering number when some 3-coordinate projection of the support is injective and an antichain (any d, any field). Positive answer to a case of Karam's Question 5.2 (arXiv:2311.03344); both hypotheses necessary.
- R098: sr_K <= strength for trilinear forms (torus degeneration). The equality is stated in Adiprasito-Kazhdan-Ziegler (Remark 1.2); new is only the written proof and the hardness transfer.
- R099: slice strength S_{d-1,1} >= sr_K for set-multilinear d-forms; upgrades R092 to inapproximability.
- R100: constants 100/99 (NP) and 4/3 - eps (UGC) for slice rank, partition rank (d >= 4), cubic strength, slice strength, via vertex cover on 3-coloured graphs with one private vertex per edge. Supersedes R095's constant.

## Failed approaches
- F035: antichain support does not control partition rank ((2,2) terms).
- F036: rectangle-free projections and the mixed bound U1 do not suffice.

## Conjectures
- C537: proved (R094). C543 (pair-injective antichain supports): open; R097 settles the subclass with an antichain 3-projection. C546 (two splits): open, 130 SAT instances. C540/C549 (quartic strength = slice cover on copy / R097 supports): special cases of Question 6.1 of arXiv:2607.21015 (str(f_T) = prk(T)?); proved only up to factor 2 (round 553); F2 search (823 tensors incl. structured) found no counterexample.

## Literature vs new
Known: slice rank NP-hard (BILPS 2021), Sawin-Tao covering lemma, slice/two-slice strength NP-hard in char 0 (BKW 2607.02241), Schmidt rank = slice rank for trilinear forms (AKZ). New in this archive: partition rank hardness for d >= 4 (R094/R097), all inapproximability statements (R095, R099, R100), the covering formulas R096/R097, the characteristic-free versions.

## Impact on P vs NP (honest)
These are hardness and inapproximability results for algebraic rank measures (partition rank, slice rank, strength) that appear in algebraic circuit lower-bound programs (BKW connect partition ranks to multiplicative complexity). They show that computing or approximating these measures is NP-hard, which is relevant to natural-proof-type barriers (measures used in lower bounds cannot be efficiently computed exactly), but they do not make progress toward separating P from NP.

## Next
Full quartic strength (Question 6.1 case), better constants (NP-hardness beyond 100/99 would need VC hardness on 3-colourable graphs), Chow rank (F034).
