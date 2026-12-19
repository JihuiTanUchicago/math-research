# The one-clause R136 gadget has subrank 6 over every field (R200)

Status: PENDING AUDIT. Round 817 (queue item 3 of RESEARCH_PROTOCOL.md). Uses R199 (proofs/COVER_RIGIDITY_CLAUDE.md) and
the slice-deletion inequality (F102); no computer step and no use of Lemma F.

## The gadget

experiments/s22/r644_sat.py, build(3, [(1, 2, 3)]) and support(): 13 cells, three 4-cycles and one clause cell. Value
names as printed there (leg 1, leg 2, leg 3):

    cycle 0:  c0 = (p0, e0, e3),   c1 = (e12, e0, e1),  c2 = (e2, p2, e1),   c3 = (e2, p3, e3)
    cycle 1:  c4 = (e4, e7, p4),   c5 = (e4, e13, e5),  c6 = (e6, p6, e5),   c7 = (e6, e7, p7)
    cycle 2:  c8 = (e8, e11, p8),  c9 = (e8, e9, e14),  c10 = (e10, e9, p10), c11 = (e10, e11, p11)
    clause:   z  = (e12, e13, e14)

(p* are private values.) T is the 0/1 tensor with this support. nu_ind = 6 (two cells per cycle; z can never be
used together with six others), so Q(T) >= 6 over every field.

**Theorem (R200).** Q(T) = 6 over every field.

## Step 1: a 7-part slice decomposition

T = T_1 + ... + T_7 with each part inside one slice:
- cycle 0: the cells {c2, c3} (slice e2 of leg 1) and {c0, c1} (slice e0 of leg 2);
- cycle 1: {c4, c5} (slice e4 of leg 1) and {c6, c7} (slice e6 of leg 1);
- cycle 2: {c8, c9} (slice e8 of leg 1) and {c10, c11} (slice e10 of leg 1);
- {z} (slice e12 of leg 1; the other cell c1 of that slice is in the cycle-0 part).
So Q(T) <= 7 (slice rank). Suppose Q(T) = 7. By R199 the leg-1 part

    T^(1) = {c2, c3} + {c4, c5} + {c6, c7} + {c8, c9} + {c10, c11} + {z}

(six leg-1 slices: e2, e4, e6, e8, e10, e12) is full in leg 1: Q(T^(1)) = 6.

## Step 2: heredity

Removing the cells of one leg-1 slice lowers subrank by at most one (slice-deletion inequality: from a restriction
to <q>, the same maps send the smaller tensor to <q> - u (x) M, and a map on the first leg killing u, deleting one
index, gives <q - 1>). Removing the slices e2, e8, e10 from T^(1) therefore leaves the 5-cell tensor

    X = z + c4 + c5 + c6 + c7,  z = (e12, e13, e14), c4 = (e4, e7, p4), c5 = (e4, e13, e5), c6 = (e6, p6, e5), c7 = (e6, e7, p7)

with Q(X) >= 3. X has three leg-1 values, so this says Q(X) = 3.

## Step 3: Q(X) <= 2 over every field

Write a, b, c for e12, e4, e6 (leg 1), y, w, u for e13, e7, p6 (leg 2) and s, r, t, v for e14, p4, e5, p7 (leg 3):

    X = a (x) y (x) s + b (x) w (x) r + b (x) y (x) t + c (x) u (x) t + c (x) w (x) v.

Suppose (A, B, C) restricts X to <3>. Leg 1 and leg 2 have dimension 3, so A and B are invertible (the flattenings of
<3> have rank 3). The leg-1 slices of <3> are E_11, E_22, E_33 and those of X are y s^T, w r^T + y t^T, u t^T + w v^T;
since A is invertible, each E_ii is B X_i C^T for some X_i in S = span{y s^T, w r^T + y t^T, u t^T + w v^T}. So the
3 x 3 matrices X_i C^T = B^{-1} E_ii are of rank one with linearly independent left factors l_i = B^{-1} e_i and
linearly independent right factors e_i.

Put s' = C s, t' = C t, r' = C r, v' = C v (vectors in F^3; they span F^3 since C is onto). In the basis y, w, u of
leg 2, the element alpha y s^T + beta (w r^T + y t^T) + gamma (u t^T + w v^T) of S gives, after multiplying by C^T on
the right, the matrix with rows

    y: alpha s' + beta t',   w: beta r' + gamma v',   u: gamma t'.

A rank-one matrix l rho^T has rows l_y rho, l_w rho, l_u rho. Consider the three elements X_i C^T = l_i rho_i^T.
- Since the l_i are independent, some l_i has l_u != 0; then gamma != 0, t' != 0 and rho_i is a multiple of t'. Two such
  elements would have proportional rho's, so exactly one element, say i = 3, has l_u != 0.
- l_1, l_2 lie in span(y, w) and are independent, so one of them, say l_2, has l_w != 0. For it gamma = 0 (its u-row gamma t' is 0 and t' != 0 by the previous item),
  so the w-row beta r' is nonzero: beta != 0, r' != 0, rho_2 is a multiple of r', and the y-row alpha s' + beta t' is a
  multiple of r'. With beta != 0 this is a nontrivial linear relation among s', t', r', so dim span(s', t', r') <= 2.
- l_1 has gamma = 0, so rho_1 is a nonzero multiple of a row alpha s' + beta t' or beta r', and lies in span(s', t', r').
So rho_1, rho_2, rho_3 lie in span(s', t', r'), of dimension <= 2, contradicting their independence. Hence Q(X) <= 2.

## Conclusion

Steps 1 to 3 contradict Q(T) = 7, so Q(T) <= 6 = nu_ind. QED

Checks (not used in the proof): Q_F2(X) >= 2 and not >= 3 by the SAT-based subrank test of
experiments/s22/r572_subrank.py; exact test of Step 3 over F_2, F_3, F_5 (experiments/s22/r818_x5.py: all B up to row
scaling and order, C from the linear off-diagonal conditions, solution space enumerated): no restriction of X to <3>
(28, 234, 3875 B-triples); positive control r818_x5_control.py (<3> plus one cell) finds one over F_3.

## Why it works, and what generalises

The contradiction is local: the clause cell z, placed alone in a leg-1 slice, together with one cycle (cycle 1) whose
two leg-1 edges cover it and whose attachment cell c5 meets z in leg 2, already cannot be full in leg 1. Only one
cycle is used. For an instance with m clauses the slice cover number is (sum of cycle halves) + m, while the target is
[Auditor, run 299: the preceding sentence is false in general, see item 2 of the Auditor note (run 299) below; the
cover number is between (sum of cycle halves) + ceil(m/2) and (sum of cycle halves) + m.]
(sum of cycle halves); R199 only rules out Q = cover. The next step is a deficiency version of R199 (Q = cover - k),
or an inductive use: delete clause cells one at a time (each deletion costs at most one) and show at each step that
the local obstruction forbids the +1.

## Auditor revision (2026-12-05, audit run 38)

Second AI audit (audits/AUDIT_CLAUSE_GADGET_CLAUDE.md): no gap found; R198 and R199 were audited in the same run
with no gap. Nothing above was changed. Remarks:
1. Step 2, slice deletion: "deleting one index" means the index j (with u_j != 0) in all three legs, after the map
   L(w) = w - (w_j / u_j) u on leg 1; L e_j need not vanish.
2. Step 3 confirmed by an independent exact search over F_2, F_3, F_5, F_7, F_11
   (audits/scripts/audit_clause_gadget_x.c): no restriction of X to <3>; with c5 removed, or with one cell added,
   restrictions exist (positive controls).
3. The listing of the 13 cells agrees with r644_sat.py; nu_ind = 6 and minimum slice cover 7 by brute force.

## Auditor note (2026-12-19, audit run 299, pass 2)

Second AI audit, pass 2 (audits/AUDIT_CLAUSE_GADGET_CLAUDE.md): no gap found in the proof of R200; one false sentence
in the closing section (not used by R200), annotated in place. Nothing else above was changed.
1. A second proof of Step 3 (auditor, independent of the row argument). As in Step 3, A and B are invertible and
   B (Y C^T) is diagonal for every Y in S, with the three diagonal matrices E_11, E_22, E_33 attained; so
   Y -> Y C^T is a linear bijection from S onto B^{-1} D (D = diagonal matrices), and the diagonal entries
   d_1, d_2, d_3 are three linearly independent linear forms in the coordinates (alpha, beta, gamma) of Y. The rank
   of B^{-1} diag(d) is the number of nonzero d_i, and as polynomials

       det(B^{-1}) d_1 d_2 d_3 = det M(alpha, beta, gamma) = alpha gamma (beta p + gamma q),
       p = det[s'; r'; t'],  q = det[s'; v'; t'],

   where M has the rows alpha s' + beta t', beta r' + gamma v', gamma t' (expand: the third row removes beta t' from
   the first and gamma is a factor). By unique factorisation the d_i are, up to scalars and order, alpha, gamma and
   beta p + gamma q; their independence forces p != 0. At (alpha, beta, gamma) = (0, 1, 0) exactly one d_i is
   nonzero, so M(0, 1, 0) has rank one. But M(0, 1, 0) has the rows t', r', 0, and p != 0 makes r', t' linearly
   independent: rank two. Contradiction; hence Q(X) <= 2 over every field.
   Test (audits/scripts/audit_clause_gadget_pass2.py): the determinant identity on random inputs, and an exact
   decision of "X restricts to <3>" over F_q for q = 2, 3, 4, 5, 7, 8, 9, 11, 13, 16 (all classes of C under GL_3,
   all points of P(S)): none; the controls of pass 1 (X without c5; X plus one cell) admit restrictions for every q.
   This closes the item "GF(4) not tested" of pass 1.
2. Closing section, "For an instance with m clauses the slice cover number is (sum of cycle halves) + m": false in
   general. The minimum slice cover of a degree-two support is n - mu (n cells, mu the matching number of the cell
   graph), and when one variable occurs positively in one clause and negatively in another, the two attachments are
   at odd distance on its cycle, both clause cells can be matched to them and the rest of the cycle still has a
   perfect matching. Counterexample: phi = (x1 or x2 or x3) and (not x1 or x4 or x5): 26 cells, sum of cycle halves
   12, m = 2, minimum slice cover 13, not 14 (audits/scripts/audit_clause_gadget_pass2_cover.py; 118 of 200 random
   small formulas differ). Always (sum of cycle halves) + ceil(m/2) <= cover <= (sum of cycle halves) + m, since
   mu <= n/2 and n = 2 (sum of cycle halves) + m. The one-clause gadget (cover 7) and the conclusion of the section
   (R199 only rules out Q = cover; a deficiency version is needed) are not affected, but the deficiency to be handled
   is cover - t, which can be smaller than m.
3. Still not tested by computer: Q(T) <= 6 for the 13-cell tensor itself (7 x 8 x 9, out of reach of a complete search).
