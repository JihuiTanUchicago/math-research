# Second AI audit of proofs/MATMUL_333_F2_CLAUDE.md (queue item 42; F135, F136)

## Pass 1: 2026-12-06 (recurring audit session, run 56, checklist item 26c-20b)

Audited file: blob e7cdbb1636 (last commit touching it: f36d42d, round 1086; HEAD 3cb5652). No auditor revision needed.
Scope: the whole file (60 lines), read line by line. The file contains one lemma (tight support), computed bounds
and a closed negative item. NOT checked: the cited bounds 20 <= R(<3,3,3>) <= 23 over F_2 (Wang 2026, Blaser, Laderman:
no network); the integer programs of rounds 1083 and 1085 (scipy is absent: feasible point 18, dual bound 16, "no
feasible point within 150 s", LP optimum 0 of round 1085); the pequalnp paragraph.

### Findings

- Section 1. Slice rank 3 rank(X): OK (kernel of Y -> XY has dimension 3 (3 - rank X); verified). Rank distribution
  49 / 294 / 168: OK. Weight >= 3 rank(X): OK. LP relaxation 15.75: reproduced EXACTLY as 63/4 by an independent
  route (the LP is GL_3 x GL_3 invariant, so it reduces to three orbit weights; optimum 9/28 on each of the 49
  rank-one functionals, 0 elsewhere). Hence r_code >= 16: OK. The upper value 18 is not reproduced.
- Section 3, lemma (slice-rank-weighted tight support): OK (k vectors spanning a space that contains the
  k-dimensional B-support). Consequence for X = u v^T: tr(XYZ) = v^T Y Z u = sum_j (v^T Y e_j)(e_j^T Z u): OK, B-support
  = functionals v (x) w, dimension 3; verified by enumeration for one (u, v).
- Section 4 (F135): a negative computational record; the LP statement is plausible in view of the LP solution above
  (mass on rank-one functionals only), not reproduced.
- Section 5 (F136). Criterion "R(S) <= r iff S lies in an r-dimensional space spanned by rank-one matrices": OK.
  Validation R(<2,2,2>) = 7 over F_2 reproduced with the author's script (False 0.2 s, True 2.1 s). Counts 3969 and
  261121 of rank-one matrices, 6 and 11 additions: OK. The conclusion is a statement about feasibility of the
  method, not a theorem.

### Tests

    python3 audits/scripts/audit_r1083_r1086_matmul.py
      rank distribution: [49, 294, 168]; slice ranks 3, 6, 9
      N[k][j] = [[16, 144, 96], [24, 152, 80], [28, 140, 88]]
      LP optimum (orbit-uniform, exact): 63/4 = 15.75, weights [9/28, 0, 0]
      B-support of the slice at u v^T: size 8, all of the form v (x) w: True
    python3 experiments/s29/r1086_span.py
      <2,2,2>: rank <= 6? False ; rank <= 7? True

### Verdict

Second AI audit: no gap found (one lemma, classical; the rest is computed data, of which the integer programs are
not reproduced). A later pass should look at: nothing specific; the item is closed.
