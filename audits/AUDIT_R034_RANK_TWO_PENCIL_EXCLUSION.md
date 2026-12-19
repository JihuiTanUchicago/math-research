# Audit of proofs/R034_RANK_TWO_PENCIL_EXCLUSION.md (LB47)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 47

- Audited blob: a12929ed38 before the auditor revision (last commit touching the file: 447149e; HEAD 5f00bf5).
- Scope: the whole file (21 lines). Uses LB46 (this run) and the cross-row intersection bound.
- Script: audits/scripts/audit_lb45_lb46_lb47.py (modes pencil, system).

### Findings

1. Delete the common coordinate. OK. A_r = <u> + (coordinate space with basis l_ri mod u); A = A_0 minus u and
   B = A_1 minus u are disjoint because A_0 cap A_1 = <u>. Both covers are transversals of both rows, so the triple
   of each row through u disappears and each of the other p - 1 triples of either row has exactly one coordinate
   in A, one in B and one among the remaining p + 1 coordinates V.
2. Normalization. OK. A change of basis of the index set acts on (l_0i), (l_1i) by g and on (F_i) by the inverse
   transpose; both sums are preserved. After it, T0' = sum a_i F_i and T1' = sum_ij M_ji b_j F_i.
3. Matching. OK, each step checked in the trigrading by (A, B, V): ABV of row 0 gives (F_i)_BV = h_i d_i; ABV of
   row 1 gives sum_i M_ji (F_i)_AV = g_j e_j; AAV of row 0 at e_j gives (sum_i N_ij a_i) g_j = 0, so column j of N
   is the indicator of the i with a_i = g_j, and N is a permutation matrix because the g_j are the p - 1 distinct
   coordinates of A; BBV of row 1 at d_i gives sum_j M_ji b_j = h_i, and M = N^{-1} is the transposed permutation,
   so the triples a_i h_i d_i and g_j b_j e_j share two coordinates. Needs p - 1 >= 1 only.
4. Pencil normal form: MINOR (missing sentence). The section starts from "C D = 0" without saying why. Reason: in
   the adapted basis of LB46 the kernel elements k_i have no pure part, so the pure part of sum k_i f_i + e f is
   C D, and the target x0 T0 + x1 T1 has no pure part. Added as an auditor note in the proof file.
5. r >= 3, r = 2. OK. For a monomial m of D that is not a pair of C and misses the pair k, the coefficient of
   m p_k q_k in C D is the coefficient of m in D (another pair l would need p_l q_l = m). For r >= 3 every non-pair
   monomial misses a pair; then D = sum c_k p_k q_k with all c_k equal. For r = 2 a monomial through an unused
   coordinate misses a pair. Confirmed by machine: dim {D : C D = 0} = 1 for rank 6 (n = 6, 7, 8) and rank 8
   (n = 8, 9), and = 5 for rank 4 (n = 4, 5, 6), which is the hyperplane of Lambda^2 of the support.
6. All ranks two: C = ab, D = cd, C D = 0 iff a, b, c, d dependent iff the planes meet, and then every member is
   divisible by the common vector. OK (machine: n = 6, all 651 decomposable D against x0 x1). This is exactly the
   hypothesis of LB46, excluded by the first half.
7. Rank four present. OK. On the four-dimensional support q = Pfaffian is a quadratic form with polarization
   (C, D) -> coefficient of C D; on a pencil with C D = 0 it is additive, nonzero at the rank-four member, so
   exactly one nonzero member has q = 0, that is, rank two. D = k ab + a c' + b d' from ab D = 0, c', d'
   independent because the divided square is a c' b d'. Machine: in Lambda^2 F2^4 the pencils with zero product
   are 105 with ranks (2,2,2), all with a common divisor, and 210 with ranks (2,4,4), which form one GL4 orbit,
   the orbit of <ab, ac + bd>.
8. Finite check. node punctured_cover_matching.js gives the archived output (survivors 0 for (5,3), (7,2),
   (7,3)).

### Tests

    $ python3 audits/scripts/audit_lb45_lb46_lb47.py pencil
    pencil: rank 4, n=4: dim of {D: C D = 0} = 5 (expected 5)   [also n = 5, 6]
    pencil: rank 6, n=6: dim of {D: C D = 0} = 1 (expected 1)   [also n = 7, 8; rank 8, n = 8, 9]
    pencil: pencils in Lambda^2 F2^4 with zero product, by type: {('ranks', (2, 4, 4)): 210, ('ranks 2,2,2', 'common divisor'): 105}
    pencil: pencils of ranks (2,4,4): 210; GL4-orbit of <ab, ac+bd>: 210; equal: True
    pencil: n=6, C = x0 x1, decomposable D: 651; with C D = 0 but no common vector: 0

First half: mode system, see audits/AUDIT_R034_RANK_TWO_COMMON_DIVISOR.md (all 50 configurations left by LB46 at
p = 5, lambda = 2, 3, with all 24 permutation matchings: no system solvable).

### Verdict

Second AI audit: no gap found; one MINOR (the origin of C D = 0), written into the proof file as an auditor note,
no statement changed. A later pass: nothing specific; the residual pencil <ab, ac + bd> is open by the file's own
statement.

## Pass 2: 2026-12-19, run 305

- Audited blob: 7b23b43ef3 (the file with the auditor revision of pass 1; no research commit since).
- Scope: the whole file, read again line by line; both halves rederived on paper before reading pass 1.
  Interfaces: LB46 (hypotheses of the first half, audited in run 304) and the cross-row intersection bound.
- Angle of this pass: (i) the matching lemma tested as an abstract statement with an ARBITRARY invertible M
  (pass 1 and run 304 only used permutation matchings at the punctured level, on the real code rows);
  (ii) the pencil classification outside dimension 4.
- Script: audits/scripts/audit_lb47_pass2.py (modes punct, punct4, pencil).

### Findings

1. Interface with LB46. OK. With k_i = x0 l_0i + x1 l_1i (no pure part), f_i = F_i + ..., and the final pair
   e = C + x0 al_0 + x1 al_1, f = D + x0 be_0 + x1 be_1, C = u c, D = u d, the coefficient of x_r alone is
   T_r = sum_i l_ri F_i + u (al_r d + be_r c), which is the displayed form of LB46. Setting u = 0 removes the
   correction terms and exactly one triple of each row (the one through u). The remaining p - 1 triples of each
   row have one coordinate in A = A_0 minus u, one in B = A_1 minus u, one in V, because both A_0 and A_1 are
   transversals of both rows and A_0 cap A_1 = <u>. |V| = 3p - 1 - 2(p - 1) = p + 1.
2. Matching argument. OK, rederived. The trigraded pieces used are free: sum_i a_i X_i = sum_i a_i Y_i with
   X_i, Y_i in B (x) V forces X_i = Y_i since the a_i are a basis of A; likewise for b_j. AAV of row 0:
   sum_j (sum_i N_ij a_i) g_j e_j = 0 with distinct coordinates e_j gives (sum_i N_ij a_i) g_j = 0 in
   Lambda^2 A, so column j of N is the coordinate vector of g_j. BBV of row 1: sum_j M_ji b_j = h_i. Then with
   i = pi(j): a_i = g_j and h_i = b_j, so triple i of row 0 and triple j of row 1 share two coordinates. The
   cross-row bound holds for the code rows y_b z_{r+b} w_{r+lam b}: a common y gives b = b' and then distinct
   z, w; common z and w give (lam - 1)(b - b') = 0. Needs lam != 1 and p - 1 >= 1 only.
3. New test of 2 (mode punct). Abstract model: coordinates A, B (m each), V (v); row 0 = sum a_i b_i v_i
   (general up to relabelling B and V); row 1 = sum g_j b_j e_j over all permutations g of A and all injections
   e into V; ALL invertible M. The proof predicts: solvable iff M = I and g = identity (then F_i = b_i v_i +
   a_i e_i solves it). Result: exactly that, for m = 1, 2, 3 exhaustively, and for m = 4, v = 6 (the size of
   p = 5) on the 24 permutation matrices and 300 random invertible M with all 8640 row-1 configurations.
4. Pencil normal form. OK, rederived (r >= 3: every non-pair monomial of D misses a pair of C and has zero
   coefficient, the pair coefficients are equal; r = 2: D lives on the support of C; Pfaffian additive on a
   pencil with C D = 0). New test (mode pencil): in Lambda^2 F2^5 and Lambda^2 F2^6, for EVERY nonzero C and
   every D outside <C> with C D = 0, the pencil is of one of the two types of the file (ranks (2,2,2) with a
   common divisor, or ranks (2,4,4) on a four-dimensional support); same for n = 7, 8 with C a Darboux
   representative of each rank. Annihilator dimension 1 for rank >= 6, 5 for rank 4. No violation.
5. Statement. The title result is conditional on the chain LB40, LB45, LB46 and says nothing about the
   residual pencil <ab, ac + bd>, as the file itself states. No change.

### Tests

    $ python3 audits/scripts/audit_lb47_pass2.py punct
    punct m=1 v=2: 1 matrices M (all invertible) x 2 row-1 configurations; solvable: 2; of these with M = I and g = id: 2; predicted number: 2; other solvable: 0
    punct m=2 v=3: 6 matrices M (all invertible) x 12 row-1 configurations; solvable: 6; of these with M = I and g = id: 6; predicted number: 6; other solvable: 0
    punct m=2 v=4: 6 matrices M (all invertible) x 24 row-1 configurations; solvable: 12; of these with M = I and g = id: 12; predicted number: 12; other solvable: 0
    punct m=3 v=4: 168 matrices M (all invertible) x 144 row-1 configurations; solvable: 24; of these with M = I and g = id: 24; predicted number: 24; other solvable: 0
    punct m=3 v=5: 168 matrices M (all invertible) x 360 row-1 configurations; solvable: 60; of these with M = I and g = id: 60; predicted number: 60; other solvable: 0
    $ python3 audits/scripts/audit_lb47_pass2.py punct4 300        (100 s)
    punct m=4 v=6: 324 matrices M (all permutations + 300 random invertible) x 8640 row-1 configurations; solvable: 360; of these with M = I and g = id: 360; predicted number: 360; other solvable: 0
    $ python3 audits/scripts/audit_lb47_pass2.py pencil            (7 s)
    pencil n=5 (all nonzero C): annihilator dimensions by rank of C: {2: [7], 4: [5]}
       ordered pairs (C, D), D outside <C>, C D = 0, by type: {('2,2,2', 'common divisor'): 6510, ('2,4,4', 'support dim 4'): 39060} ; violations of the claim: 0
    pencil n=6 (all nonzero C): annihilator dimensions by rank of C: {2: [9], 4: [5], 6: [1]}
       ordered pairs (C, D), D outside <C>, C D = 0, by type: {('2,2,2', 'common divisor'): 58590, ('2,4,4', 'support dim 4'): 820260} ; violations of the claim: 0
    pencil n=7 (Darboux representatives of each rank): annihilator dimensions by rank of C: {2: [11], 4: [5], 6: [1]}
       ordered pairs (C, D), D outside <C>, C D = 0, by type: {('2,2,2', 'common divisor'): 186, ('2,4,4', 'support dim 4'): 1890} ; violations of the claim: 0
    pencil n=8 (Darboux representatives of each rank): annihilator dimensions by rank of C: {2: [13], 4: [5], 6: [1], 8: [1]}
       ordered pairs (C, D), D outside <C>, C D = 0, by type: {('2,2,2', 'common divisor'): 378, ('2,4,4', 'support dim 4'): 7842} ; violations of the claim: 0

(Consistency: 39060 / 6 = 6510 = 31 x 210, the count of pass 1 in each of the 31 four-dimensional subspaces.)

### Verdict

Second AI audit: no gap found, no new finding. Proof file not changed. Not tested: the m = 4 model over all
20160 matrices (324 used). A later pass: nothing specific.
