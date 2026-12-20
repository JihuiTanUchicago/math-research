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

## Pass 2: 2026-12-20 (recurring audit session, run 315, checklist item 26c-20b)

Audited file: blob e7cdbb1636 (identical to the blob of pass 1). Scope: the whole file read again line by line.
Different angle from pass 1: the two solver results that pass 1 could not reproduce. NOT checked: the cited bounds
(Wang 2026 arXiv 2603.07280, Blaser 2003, Laderman: one fetch attempted, refused); the pequalnp paragraph; the
"no feasible point within 150 s" lines of round 1085 (they carry no information by the file's own words).

### Findings

- Section 1, "feasible 18 found": OK, reproduced without any LP / IP solver. A simulated-annealing search finds
  18 nonzero functionals with weight >= 3 rank(X) on all 511 nonzero X in under a second; the certificate is
  re-verified from scratch by the program. With the exact LP value 63/4 of pass 1 this gives 16 <= r_code <= 18,
  as stated. The same search found nothing at r = 17 and r = 16 in 150 s each (best total deficit 24 and 72):
  no information, the gap 16 to 18 stays open, as the file says (plan item 1 was never carried out).
- Section 4 (F135), "LP relaxation has optimum 0.0000 for r = 19, 20, 22": OK by hand for every r >= 18. The
  uniform fractional point m_a = r / 511 on all 511 nonzero functionals gives every nonzero X the weight
  256 r / 511 (each X is detected by exactly 256 functionals), which is >= 9 as soon as r >= 18 (256 * 18 / 511 =
  9.017...) and is far above 3 on rank-one X; so no rank-one X is tight and the relaxed count of tight rank-one
  supports is 0. The conclusion "counting alone forces nothing" follows.
- Section 3 lemma and its consequence, Section 5 counts (3969 = 63^2, 261121 = 511^2): OK, reread.

### Tests

    gcc -O2 -o audit_r1083_code18_pass2 audits/scripts/audit_r1083_code18_pass2.c -lm
    ./audit_r1083_code18_pass2 18 40 1
      rank distribution of the 511 nonzero X: 49 294 168
      r = 18: FEASIBLE (re-verified: yes) after 54584 moves; functionals (9-bit masks): 511 130 219 384 438 432 54
        455 2 6 18 195 7 390 146 63 216 192
      min weight by rank 1,2,3: 4 6 9; X with weight exactly 3 rank(X): 0 26 56
    ./audit_r1083_code18_pass2 23 10 1     (control: feasible, as any length-23 decomposition must give)
    ./audit_r1083_code18_pass2 17 150 2    no feasible point found (best total deficit 24): no information
    ./audit_r1083_code18_pass2 16 150 3    no feasible point found (best total deficit 72): no information
    (mask bit 3 i + j is entry (i, j); functional M acts by X -> parity(M & X).)

### Verdict

Second AI audit: no gap found (pass 2). Both items left by pass 1 are closed. The file records a closed negative
item; its only lemma is classical. A later pass should look at: the citations, if a fetch ever succeeds.
