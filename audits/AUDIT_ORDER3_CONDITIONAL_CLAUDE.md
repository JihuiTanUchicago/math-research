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

## Pass 2: 2026-12-19, run 296

Audited: blob 8898853702 (HEAD 41bb464) before the second auditor note, the whole file (73 lines, including the run 35
revision) reread line by line. Angle of this pass: exact subrank computations for the slice-deletion inequality
(pass 1 only tested the algebraic step), and the section "Smallest open instance" for other formulas. The theorem
is still CONDITIONAL on (H_F); nothing in this pass supports (H_F). NOT checked: C642 and the "1090 supports" data;
F102 to F104 as recorded; Derksen, Makam, Zuiddam (non-additivity of subrank: agrees with what I know, not opened).
R198, R199 (row 26c-7c) and R200 (row 26c-7b) were audited in run 38: no gap found there (pass 1 only).

### Findings

- Theorem R201, proof reread: (a) satisfiable gives Q_F >= t by the induced matching, over every field; (b) (H_F);
  polynomial size; NP membership for a fixed finite field. OK. Note (not a finding): for infinite F only hardness is
  claimed, correctly.
- Slice-deletion inequality. The proof of the run 35 revision reread: with a = A e_v, a_j != 0, L kills a and fixes
  e_i (i != j); (L, pi, pi) <q> = sum_{i != j} e_i^{(x)3} since the term i = j is killed by pi. OK. New test with exact
  Q over F_2 (complete search over all restrictions of 3 x 3 x 3 tensors): 200 tensors, every slice, S = the part of T
  in the slice and S = a random tensor in the slice: 3600 pairs, abs(Q(T) - Q(T - S)) <= 1 in all, equality
  Q(T) = Q(T - S) + 1 in 334. OK.
- "Smallest open instance". MINOR (wording): "The smallest unsatisfiable formula ... has 8 clauses (all sign patterns
  on three variables)" reads as if that formula were the only one. Every clause on three distinct variables excludes
  exactly 1/8 of the assignments, so 8 clauses are necessary, but other 8-clause unsatisfiable formulas exist, e.g.
  the four clauses (x1 or +-x2 or +-x3) with the four clauses (not x1 or +-x4 or +-x5). For every 8-clause formula
  sum k_x = 24, so T_phi has 104 cells and t = 48. nu_ind = 47 was computed exactly for three such formulas (two
  splits on x1, one two-level split) and again for the 8 sign patterns (part E). The statement of the file is true
  for the formula it names; annotated in the proof file.
- "What is proved towards (H_F)", first bullet: only Q <= sr <= size of a slice cover is used (trivial direction);
  the cover of size t + m was exhibited in pass 1. OK.

### Tests

    python3 audits/scripts/audit_order3_border_cond_pass2.py      (10 s)
    E  split on x1, (x2,x3) and (x4,x5): t = 48, nu_ind = 47
    E  split on x1, (x2,x3) and (x2,x4): t = 48, nu_ind = 47
    E  two-level split: t = 48, nu_ind = 47
    E  control: 8 sign patterns on 3 variables: t = 48, nu_ind = 47
    gcc -O2 -o audit_slice_deletion_pass2 audits/scripts/audit_slice_deletion_pass2.c && ./audit_slice_deletion_pass2   (75 s)
    controls: Q(<3>) = 3, Q(W) = 1, Q(e000) = 1
    tensors: 200 (Q = 0, 1, 2, 3: 1, 2, 185, 12)
    slice modifications tested: 3600, abs(Q(T) - Q(T - S)) <= 1 in all; Q(T) = Q(T - S) + 1 in 334

### Verdict

Second AI audit, pass 2: no gap found in the conditional theorem R201; one MINOR wording note (the smallest
unsatisfiable formula is not unique), annotated. (H_F) stays open over every field; this is the single missing
inequality and it needs a human expert or new mathematics, not more audit.
