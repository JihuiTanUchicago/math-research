# Order-3 subrank: NP-hardness from one missing inequality (R201, conditional)

Status: PENDING AUDIT. Round 820 (queue item 3 of RESEARCH_PROTOCOL.md, round 8 of its 10-round budget). This note
states exactly what is proved and what is missing.

## The reduction (R136)

For a 3-CNF formula phi whose clauses use three distinct variables, R136 (proofs/SLICE_STRENGTH_FQ_CLAUDE.md, round 644;
experiments/s22/r644_sat.py) builds a {0,1} 3-tensor T_phi in polynomial time: a cycle of 4k_x cells for each variable
x with k_x occurrences, and one clause cell per clause, joined to three attachment cells. The support is tight and
every coordinate value lies in at most two cells. Put t(phi) = sum_x 2 k_x. R136 proves

    nu_ind(T_phi) <= t(phi) always,  and  nu_ind(T_phi) = t(phi)  iff  phi is satisfiable.

## The missing inequality

(H_F) For every unsatisfiable phi as above: Q_F(T_phi) <= t(phi) - 1.

(H_F) follows from C642 on the R136 family (Q_F = nu_ind there), but is weaker: nothing is required for satisfiable
formulas, and only the value t(phi) - 1 matters.

## Theorem R201 (conditional)

Let F be a field for which (H_F) holds. Then deciding, for a {0,1} 3-tensor T and an integer t, whether Q_F(T) >= t is
NP-hard; for finite F it is NP-complete (a restriction to <t> is a polynomial certificate).

*Proof.* Map phi to (T_phi, t(phi)). If phi is satisfiable, an induced matching S of size t(phi) exists (R136), and the
coordinate projections onto the values used by S restrict T_phi to <|S|> over every field (an induced matching of the
support gives a restriction to the unit tensor: the box spanned by S contains no other cell). So Q_F(T_phi) >= t(phi).
If phi is unsatisfiable, Q_F(T_phi) <= t(phi) - 1 by (H_F). 3-SAT with three distinct variables per clause is
NP-complete. QED

## What is proved towards (H_F) (all PENDING AUDIT)

- Upper bound by the slice cover: Q(T_phi) <= sr(T_phi) <= t(phi) + m (m clauses); the support is tight, so slice rank
  equals the slice covering number (Sawin-Tao, used in R137).
- Slice-deletion inequality: Q(T) <= Q(T - S) + 1 when S lies in one slice (F102).
- R198 (rigidity of q-term slice decompositions of <q>, any field) and R199 (restrictions meeting a q-part slice
  decomposition split into full leg parts), proofs/COVER_RIGIDITY_CLAUDE.md.
- R200: the one-clause gadget has Q = nu_ind = 6 over every field, below its geometric rank 7 (characteristic 2, F103),
  proofs/CLAUSE_GADGET_CLAUDE.md. This is the first R136 instance with Q = nu_ind proved over all fields.
- Data: Q_F2 = nu_ind on 1090 random degree-2 tight supports (C642 tests); the one-clause gadget over F_2, F_3, F_5
  (exact, round 818 for the 5-cell core).

## What fails (recorded)

- Essential deletions and slice-level deletions (F102, F103a): no chain on 1- and 2-clause instances.
- Geometric rank (F103b): GR = 7 > Q = 6 on the one-clause gadget; GR cannot certify (H_F).
- Leg-split subadditivity (F104): false in general (Derksen-Makam-Zuiddam non-additivity of subrank).
- Any argument counting slices loses one per clause; (H_F) needs a mechanism that charges each clause, as R200 does
  for one clause through fullness (R199). The natural next statement is a deficiency version of R199: if
  T = T_1 + ... + T_q (each part in one slice) restricts to <q - k>, then after removing at most k parts the
  remaining leg parts are full. With it, placing every clause cell alone in a leg slice next to a cycle covered by two
  edges of the same leg would produce the R200 obstruction at every clause not removed.

## Smallest open instance

The smallest unsatisfiable formula with three distinct variables per clause has 8 clauses (all sign patterns on three
variables); T_phi has 104 cells, t = 48 and nu_ind = 47 (r819_split.py). (H_F) for it, Q_F <= 47, is open over every
field.

## Auditor revision (2026-12-05, audit run 35)

Second AI audit (audits/AUDIT_ORDER3_CONDITIONAL_CLAUDE.md): no gap found in the conditional theorem R201; it remains
conditional on (H_F). Nothing above was changed. Remarks:
1. The proof of R136 that was audited (run 33) is proofs/NU_IND_NP_HARD_CLAUDE.md.
2. Slice-deletion inequality, proof for the record (every field). If (A, B, C) T = <q> and S lies in the slice
   x_1 = v, then (A, B, C)(T - S) = <q> - a (x) M with a = A e_v. If a = 0 there is nothing to do. If a_j != 0, apply
   L(w) = w - (w_j / a_j) a in leg 1 and the projection killing e_j in legs 2 and 3: the result is
   sum_{i != j} L e_i (x) e_i (x) e_i with the L e_i (i != j) independent, that is <q - 1>.
3. nu_ind = 47 for the 104-cell instance: confirmed in both directions (no induced matching of size 48: run 33; one of
   size 47: audits/scripts/audit_border_order3.py, part E). The cover by t + m slices is exhibited by the same script.
4. R198, R199, R200 and F102 to F104 were not audited in this pass.

## Auditor revision (2026-12-19, audit run 296, pass 2)

Second AI audit, pass 2 (audits/AUDIT_ORDER3_CONDITIONAL_CLAUDE.md): no gap found. Nothing above was changed.
MINOR (wording), section "Smallest open instance": read "A smallest unsatisfiable formula". Eight clauses are
necessary (each clause excludes 1/8 of the assignments), but the 8 sign patterns on three variables are not the only
such formula: for example (x1 or +-x2 or +-x3) together with (not x1 or +-x4 or +-x5). Every 8-clause formula gives
104 cells and t = 48; nu_ind = 47 was computed exactly for three other such formulas
(audits/scripts/audit_order3_border_cond_pass2.py, part E). The slice-deletion inequality was also tested with exact
subrank over F_2 (audits/scripts/audit_slice_deletion_pass2.c).
