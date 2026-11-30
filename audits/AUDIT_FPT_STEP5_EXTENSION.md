# Audit of proofs/FPT_STEP5_EXTENSION.md (R008, step 5 and the theorem)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: last modified in commit fdeed41; repository HEAD 40c68c8.
- Scope: whole file, lines 1 to 146, read line by line. Interfaces checked
  against FPT_STEP1_CLUSTERING.md (residual problem), FPT_STEP3_GAUGE.md
  (G4) and FPT_STEP4_ALTERNATIVE.md (good projection, dimension budget).
  NOT checked here: Theorem P3 and Corollary P4 of FPT_STEP4_PROJECTION.md,
  which section 5 quotes for the size and target dimension of the two-stage
  family (checklist item 8). So the running time
  2^{O(t^4 log t)} poly(n) stated in this file is audited only conditionally
  on P3/P4; the running time 2^{O(t^4)} poly(n) with the alternative family
  is audited unconditionally (within items 3 to 6).
- Auditor: a Claude session of the same model family as the author.

### Findings by statement

| Statement | Check | Finding |
|---|---|---|
| Section 1, coordinates | X is replaced by the image of pi and identified with a complement of O = ker pi; the bigrading depends on the complement, but every statement holds for any fixed complement, and goodness of pi is invariant under the identification. | OK |
| X1 | S_j meets O trivially, so it is a graph over T_j; (id + L_j) pi is the identity on S_j. | OK |
| Formula (1) | Expansion of (u + L u)(w + L w); the (1,1) part is the sum of o_k iota_{l^k}(uw). | OK |
| X2 | The (3,1) part of F_i F_j is F_i^X F_j^{(1,1)} + F_i^{(1,1)} F_j^X; the O-degree-2 parts do not contribute; symmetric M turns the sum over i<j into the sum over ordered pairs. Needs only that pi is injective on each S_j. | OK |
| X3 | pi(iota_{l pi} C) = iota_l(Lambda^2 pi C); Lambda^3 pi J(lambda) = J_X(l); injectivity from G4 and goodness. The extension of l_j from T_j to X is irrelevant because e_j lies in Lambda^2 T_j. | OK |
| Algorithm | X, O, the complement, G_i^X, g_i^k, Q_k, b_k are computable from pi, G, Q; the unknown E enters only through the enumerated e_j. Number of systems n - dim X, each of size O(t^2) by dim Lambda^3 X. | OK |
| Soundness | Final test is the full equation; the lift has rank <= m <= 2t. Legality (rank <= rho) of the rebuilt E_j is not needed for soundness. | OK |
| Completeness | Minimal legal solution exists (steps 1, 3); budget sum rank E_j <= 24 t^2 for both spaces; for the true e_j the systems have the true l^k as the unique solution. | OK |
| Running time, counting forms | rho spanning vectors and a form on them. | OK |
| Running time, projection family | Text still names the two-stage family and writes D for the target dimension; with the family of FPT_STEP4_ALTERNATIVE.md the target dimension is d <= 256(48 t^2 + 1) and the count of tuples is 2^{2t(12t d + 144 t^2)} = 2^{O(t^4)}; family size 2^{O(t^2)} n^{O(1)} with an exponent of n independent of t. | MINOR, remark added |
| Inequality (log2 n)^k <= n + k^{2k} + 16^k | Both cases checked by hand; sqrt(L) log2(L) <= L from L = 16 on. | OK |

No GAP, no ERROR.

### Repair made

proofs/FPT_STEP5_EXTENSION.md: section "Auditor revision (2026-11-30)"
appended (one remark on which projection family and which letter D; no
statement changed).

### Tests

`python3 audits/scripts/audit_fpt_step5.py` (seeded, under 1 s):

```
n=9 dimX=6 m=3 err rank<=2, 150 instances: hypotheses (pi inj on S_j, J inj, Lambda^3 pi inj on im J) hold in 67, all of them: unique solution = planted (67). Without hypotheses 83: no solution 9, not unique 71, unique and right 0, unique and wrong 3
n=10 dimX=7 m=4 err rank<=2, 150 instances: hypotheses (pi inj on S_j, J inj, Lambda^3 pi inj on im J) hold in 85, all of them: unique solution = planted (85). Without hypotheses 65: no solution 15, not unique 49, unique and right 0, unique and wrong 1
n=10 dimX=8 m=3 err rank<=4, 80 instances: hypotheses (pi inj on S_j, J inj, Lambda^3 pi inj on im J) hold in 23, all of them: unique solution = planted (23). Without hypotheses 57: no solution 5, not unique 50, unique and right 0, unique and wrong 2
n=11 dimX=8 m=2 err rank<=4, 80 instances: hypotheses (pi inj on S_j, J inj, Lambda^3 pi inj on im J) hold in 75, all of them: unique solution = planted (75). Without hypotheses 5: no solution 5, not unique 0, unique and right 0, unique and wrong 0
inequality (log2 n)^k <= n + k^(2k) + 16^k: OK for k <= 8, log2 n in 1..399, 1000, 5000
```

The test plants a solution, tests the three hypotheses of section 1
directly (it does not need a minimal solution: X1 to X3 use only
injectivity of J, not minimality), then runs the extension loop of the
algorithm from (pi, G, M, Q, e_j) alone and compares the rebuilt errors
with the planted ones. In all 250 instances where the hypotheses hold the
systems are uniquely solvable and return the planted errors. The six
"unique and wrong" cases all have pi not injective on some S_j; the
algorithm's final equation test is what rejects them. Limitation: coordinate
projections in small dimension, not the projection family of step 4; no
end-to-end run of the algorithm.

### Verdict

second AI audit: no gap found (one remark added). Conditional part: the
running time with the two-stage family depends on item 8.

### For a later pass

1. Item 7 (papers/fpt_theorem.tex): check that the manuscript uses the
   alternative family consistently and one meaning of D.
2. Item 8: P3/P4 of FPT_STEP4_PROJECTION.md.
3. An end-to-end toy implementation (t = 1, tiny n) would be the first real
   test of steps 1 to 5 together; none exists.
