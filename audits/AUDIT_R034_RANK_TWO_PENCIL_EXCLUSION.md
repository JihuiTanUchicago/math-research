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
