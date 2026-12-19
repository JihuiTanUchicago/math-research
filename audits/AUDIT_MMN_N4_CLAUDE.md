# Audit of proofs/MMN_N4_CLAUDE.md

## Pass 1, 2026-12-05 (run 36, checklist item 26c-5a)

Audited blob: 67e8de0732 (last commit touching the file: 4d00cbb; repository HEAD ca23ee4). Scope: the whole file
(130 lines), read line by line; the setup of R211 was taken from papers/subrank_complexity.tex (Theorem thm:mmn).
The author-family review proofs/REVIEW_R215_AGENT.md was not read; its conclusion is quoted in round 892 of the file.

### Findings

- Setup (R211): for a restriction beta(M(x_i, z_j)) = delta_ij e_i, V = row space of beta has dimension r and
  R(Phi) = X^T diag(Phi, ..., Phi) Z = diag(t_k) with t_k the coordinates of Phi in the basis beta_k. OK.
- Round 881, failure of Step 1 at r = n^2 - n (a minor with n - 1 rows and columns per block avoids every full
  block) and of Step 2 (singular spaces of dimension n^2 - n exist). OK.
- Round 882. Reproduced (T1): det R(Phi) != 0 at singular Phi in 20/20 trials for (n, r) = (4, 12) and (3, 6),
  0/20 for (4, 13) and (3, 7). Counts (T5): [16,4]_2 = 914807651274739, |GL_4(F_2)|^2 = 406425600, quotient 2250862. OK.
- Round 883, R215. Checked step by step: V = {Phi u = 0} by dimension; R(Phi) = X^T diag(Phi') Z' with Z' square;
  Cauchy-Binet: only row sets with n - 1 rows per block contribute, giving products of maximal minors; hence
  t_1...t_r = det Z' * P(m_1..m_n) is multiplied by det(g)^n under Phi' -> Phi' g (confirmed numerically, T2,
  n = 3, 4); unique factorisation; trivial action on the lines; no invariant linear form for n - 1 >= 2. OK.
  MINOR (remarks 1, 2 of the Auditor revision): Dieudonne must be applied before the scalar extension; the
  "connected group" sentence is terse (the author's own review says the same). Dieudonne's equality case over F_2
  for n = 3 confirmed exhaustively (T3: 14 singular 6-dimensional spaces among 788035, 7 + 7).
- Corollary Q(<n,n,n-1>) <= n(n-1) - 1 and the direct proof quoted in round 892 (slices Y^T (x) I_{n-1} of rank
  (n-1) rank Y, never 1): OK; slice ranks {0, 2, 4, 6} for <3,3,2> over F_2 confirmed exhaustively (T4).
- Round 884 (1): OK, but the dimension estimate is garbled; correct bound written out (MINOR, remark 3).
- Round 884 (2): OK (D = PQ, det R = det(X^T P) det(QZ); uses rank Z = rank X = r, remark 4). Confirmed
  numerically for n = 3, 4, generic and forced-degenerate cases (T6b).
- Round 885 (a): det [[a,0,f],[b,d,0],[0,c,e]] = ade + bcf (T6a); the six positions agree with the third
  coordinates of the induced matching of R212. OK.
- Rounds 885 (c) to 888: search logs, no claims of proof. NOT checked (scripts need pysat). The observation of
  round 887 (rank 7 of the off-diagonal span for the fixed matching) was not reproduced.

### Tests

    python3 audits/scripts/audit_mmn_n4.py
    T1 nonzero det R at singular Phi (of 20): n=4,r=12: 20  n=4,r=13: 0  n=3,r=7: 0  n=3,r=6: 20
    T2 det R(Phi' g) = det(g)^n det R(Phi'): n=3 True n=4 True
    T3 number of 6-dim subspaces of M_3(F_2): 788035  all-singular ones: 14
       types: {'kernel': 7, 'cokernel': 7}
    T4 slice ranks of <3,3,2> over F_2: [0, 2, 4, 6]  violations of rank = 2 rank(Y): 0
    T5 [16,4]_2 = 914807651274739  |GL_4(F_2)|^2 = 406425600  quotient (ceil) = 2250862  [9,3]_2 = 788035
    T6a det of the n=3 pattern = ade + bcf: True
    T6b round 884 (2) criterion: n=3 True n=4 True

### Verdict

Second AI audit: no gap found (R215 and the hand statements of rounds 881 to 885 (a)). Three remarks appended to
the proof file. R211 itself (the paper's proof of Q(<n,n,n>) <= n^2 - n) was read for the setup but is audited
under item 29 (papers/subrank_complexity.tex), not here. Citations (Dieudonne, de Seguins Pazzis, KMZ Theorem 6.1)
not read by the auditor.

## Pass 2, 2026-12-19 (run 297, checklist item 26c-5a)

Audited blob: e6f25acdf6 (file with the pass 1 revision; last research commit touching it: 4d00cbb; repository
HEAD 1ea8f96). Scope: the whole file (152 lines) reread line by line. Angle: rederive R215 without reading its
proof; check the items left open by pass 1 (round 887 observation, the values quoted in round 892).

### Findings

- Rounds 881, 882, 884, 885 (a): reread, OK as in pass 1 (nothing new).
- Round 883, R215: OK. Rederived by a different and shorter route (note 1 of the "Auditor note (run 297)" in the
  proof file): rank R(Phi) <= n rank(Phi'), so on rank-one Phi' = a b^T at most n < r of the t_k are nonzero; the
  product of the bilinear forms t_k(a b^T) vanishes identically over an infinite field, so some t_k = 0. Needs
  only r = n(n-1) > n (n >= 3), Dieudonne over F first, then scalar extension. Tested (T4).
- Corollary and the direct proof of round 892 (B, C bijective for r = n(n-1), slices in the n^2-dimensional
  factor are Y^T (x) I_{n-1} of rank (n-1) rank Y != 1): rederived, OK.
- Round 887, first sentence: OK, reproduced (T1): for the matching IM4 the off-diagonal products are exactly the
  7 unit matrices not used by the 9 diagonal products. (Statement about this specific matching only, as written.)
- Round 892, quoted bound Q(<n-1,n,n>) <= n(n-1) - floor((n-1)^2/4): the number equals the geometric rank
  computed directly as codim {XY = 0} (T2), symmetric in the three formats; Q <= GR is the cited KMZ theorem
  (NOT read). "4 <= Q(<3,3,2>)": nu_ind(supp <3,3,2>) = 4 exactly (T3), so the support method gives 4.
- NOT checked: logs of rounds 885 (c), 886, 887 (SAT runs), 888; the reviewer's F_2 SAT statement of round 892;
  citations (Dieudonne, KMZ).

### Tests

    python3 audits/scripts/audit_mmn_n4_pass2.py      (1 s)
    T1 IM4: cells of supp<4,4,4>: True  distinct values: True  induced: True
       diagonal products: 9 distinct unit matrices; off-diagonal products span the unit matrices of 7 entries; disjoint: True  union is all 16 entries: True
    T2 codim{XY = 0} for <n-1,n,n>, n = 3, 4, 5: [5, 10, 16]  formula: [5, 10, 16]  all orders of the three formats agree: True  <n,n,n>: [3, 7, 12, 19]
       |{(X,Y): XY = 0}| over F_2 for <2,3,3>: 2192  formula: 2192  (q^10 = 1024: dimension 10, codimension 5)
    T3 nu_ind(supp<3,3,2>) = 4
    T4 n = 3, r = 6: rank R at rank-one Phi' (max of 10) = 3 (<= n = 3 < r); at generic Phi': 6
    T4 n = 4, r = 12: rank R at rank-one Phi' (max of 10) = 4 (<= n = 4 < r); at generic Phi': 12

### Verdict

Second AI audit: no gap found (pass 2). One addition (third proof of R215) and two confirmations appended to the
proof file as "Auditor note (run 297)". No GAP, no ERROR.
