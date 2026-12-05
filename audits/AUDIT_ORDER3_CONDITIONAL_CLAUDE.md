# Audit of proofs/ORDER3_CONDITIONAL_CLAUDE.md (R201, conditional)

## Pass 1: 2026-12-05, run 35

Audited: blob 2e1386d9d8 (last author commit d613722, HEAD 353533a), before the auditor revision. Scope: the whole
file (60 lines) read line by line; the proof of Theorem R201 checked step by step; the numerical data of the file
recomputed. The theorem is CONDITIONAL on (H_F), which is open; nothing here supports (H_F) itself. NOT checked in
this pass: R198, R199 (COVER_RIGIDITY_CLAUDE.md), R200 and the value GR = 7 (CLAUSE_GADGET_CLAUDE.md), F102 to
F104 as recorded, the "1090 supports" data, C642. These files are later in the queue. R136 was audited in run 33
(audits/AUDIT_NU_IND_NP_HARD_CLAUDE.md).

### Findings

- "The reduction (R136)". Agrees with proofs/NU_IND_NP_HARD_CLAUDE.md: cycles of 4 k_x cells, one clause cell per
  clause adjacent to three attachment cells (which are cycle cells), t = sum_x 2 k_x, support tight with every
  value in at most two cells. MINOR (pointer): the proof of R136 that was audited is in NU_IND_NP_HARD_CLAUDE.md; the
  file cites SLICE_STRENGTH_FQ_CLAUDE.md, round 644 (not audited). Annotated.
- (H_F) and its relation to C642: if Q_F = nu_ind on the family, then for unsatisfiable phi Q_F = nu_ind <= t - 1 by
  R136. OK.
- Theorem R201. (a) phi satisfiable: an induced matching S, |S| = t. The three coordinate projections onto the
  values of S (S has distinct values in each coordinate) map T_phi to the sum of the cells of the box of S, which is
  S itself, a unit tensor <t> after renaming; this holds over every field since T_phi has coefficients 1. So
  Q_F >= t. (b) phi unsatisfiable: Q_F <= t - 1 by (H_F). So phi is satisfiable iff Q_F(T_phi) >= t(phi), and the
  map phi -> (T_phi, t(phi)) is polynomial (the tensor has O(m) cells and side O(m)). 3-SAT restricted to clauses
  with three distinct variables is NP-complete (standard). For a fixed finite field the three matrices of a
  restriction are a certificate of polynomial size, so the problem is in NP. OK, no gap; the theorem is exactly as
  conditional as stated.
- "Upper bound by the slice cover": the 4 k_x cells of a cycle are covered by the 2 k_x values shared by the pairs
  (v_0, v_1), (v_2, v_3), ..., in total t values, and one more value per clause cell: a cover by t + m slices, so
  Q <= sr <= t + m. Only this trivial direction of Sawin and Tao is used. OK (exhibited by the script).
- "Slice-deletion inequality" Q(T) <= Q(T - S) + 1: proof supplied (the file only cites F102). If (A, B, C) T = <q>
  and S lies in the slice x_1 = v, then (A, B, C)(T - S) = <q> - a (x) M with a = A e_v. If a = 0 we are done. If
  a_j != 0, let L(w) = w - (w_j / a_j) a (so L a = 0 and L e_i = e_i for i != j), and let pi kill e_j in legs 2
  and 3. Then
  (L, pi, pi)(<q> - a (x) M) = sum_{i != j} e_i (x) e_i (x) e_i = <q - 1> (the term a (x) M is killed by L). OK, every field.
- "Smallest open instance": a clause on three distinct variables excludes exactly 1/8 of the assignments of any
  variable set containing them, so 7 clauses exclude at most 7/8: an unsatisfiable formula needs 8 clauses, and
  the 8 sign patterns on 3 variables are unsatisfiable. Cells 3 * 4 * 8 + 8 = 104, t = 2 * 24 = 48. nu_ind = 47:
  nu_ind <= 47 was verified in run 33; in this run an induced matching of size 47 was found by the independent
  exact search and re-checked against the definition. OK.
- One-clause gadget: 13 cells, t = 6 = nu_ind (enumeration). OK. (Q = 6 over every field and GR = 7 are R200, F103:
  not audited here.)

### Tests

    python3 audits/scripts/audit_border_order3.py      (73 s; uses the builder of audits/scripts/audit_nu_ind.py)
    E  8-clause unsatisfiable formula: 104 cells, t = 48, induced matching of size 47 found (definition re-checked), slice cover of size t + m = 56
    E  one-clause gadget: 13 cells, t = 6 = nu_ind; slice cover of size t + m on 100 random formulas: pass
    F  slice deletion step: (L,pi,pi)(<q> - a (x) M) = <q-1> for all nonzero a, q <= 4, F_2, F_3: pass

### Verdict

Second AI audit: no gap found in the conditional theorem R201 (status stays conditional on (H_F), which is open
over every field, already for the 104-cell instance). A later pass should audit R198 to R200 before any use of the
section "What is proved towards (H_F)".
