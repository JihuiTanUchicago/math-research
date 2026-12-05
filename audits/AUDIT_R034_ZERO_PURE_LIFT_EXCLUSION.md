# Audit of proofs/R034_ZERO_PURE_LIFT_EXCLUSION.md (LB45)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 47

- Audited blob: 400d3ff5a2 (last commit touching the file: 447149e; HEAD 5f00bf5). No change to the proof file.
- Scope: the whole file (23 lines), read line by line. Interface with LB40 exactly as written out in the auditor
  note of proofs/R034_TWO_ROW_COMPATIBILITY_02.md (run 46): at pure dimension p, T0 = sum l_i C_i, T1 = sum b_i C_i
  with common C_i, (l_i) and (b_i) independent. Interface with LB44: "no row has an entirely coordinate cover at
  pure dimension p" (audited in run 46, and confirmed exhaustively for p = 3).
- Script: audits/scripts/audit_lb45_lb46_lb47.py (modes blockq, blockq7).

### Findings

1. Block multidegrees, first paragraph. OK. Re-basing the kernel so that l_i spans the line of A = L0 in the
   first-row block W_i changes the C_i contragrediently and keeps (b_i) a basis of L1. With W = A + U,
   U = sum U_i, the volume of W_i is l_i d_i (over F2 the nonzero element of Lambda^3 W_i is unique), and the
   component of T0 = sum l_i C_i in A (x) Lambda^2 U gives (C_i)_UU = d_i. No coordinate assumption is used.
2. T1 = 0 mod A. OK. sum (b_i mod A) d_i has components only in multidegrees (2 in block i, 1 in block k), the
   term k = i being zero because dim U_i = 2. A second-row triple has its three coordinates in three different
   first blocks (two rows share no pair), so its image has multidegree (1,1,1) or is zero. The two descriptions are
   in different graded pieces of Lambda^3(sum U_i), so both vanish.
3. Distinct supports force coordinate lines. OK. With pairwise different supports, the images of the second
   triples lie in different graded pieces, each must vanish, and a product of three vectors from three different
   summands vanishes only if one of them is zero, that is, if a coordinate of the triple lies in A. A coordinate
   vector in A is the generator of its block line; p disjoint triples need p of them, so all p block lines are
   coordinate. LB44 then applies to the first row.
4. The translate argument. OK. Second triple b of row a + delta lies in the first blocks b, b + delta,
   b + delta / lambda (labels by the y index): three different labels because delta != 0 and lambda != 1; the
   supports are the translates of {0, delta, delta/lambda}, and a 3-set of Z/p invariant under a nonzero
   translation is a union of orbits of size p, so p = 3. Symmetric in the two rows.
5. p = 3. OK, reproduced independently for every ordered pair of rows that I tried: exactly 6 of the 343 covers
   give T1 = 0 mod A, all six are coordinate common transversals. LB44 excludes them (also by the exhaustive grid
   run of run 46, type 'bijection').
6. Last paragraph (rho >= p, remaining pure ranks 2 rho - 2p >= 2). OK, given the two-row isotropy of the kernel
   (auditor note of run 46).

### Tests

    $ python3 audits/scripts/audit_lb45_lb46_lb47.py blockq
    blockq p=3 lam=2 rows (0,1): covers 343; T1 = 0 mod A: 6; of these coordinate common transversals: 6; coordinate common transversals in all: 6
    (same line for rows (0,2), (1,2), (1,0))
    blockq p=5 lam=2 rows (0,1): covers 16807; T1 = 0 mod A: 13; of these coordinate common transversals: 13; coordinate common transversals in all: 13
    (same counts for lam = 3, 4 and for lam = 3 with rows (0,2), (1,0))

The test computes T1 in Lambda^3(W/A) literally (basis of W/A, expansion of every triple) for ALL sums of block
lines; it does not use the multidegree argument. Result: T1 = 0 mod A exactly for the coordinate common
transversals, as findings 2 and 3 say. The archived block_quotient.js was re-run with node: output identical to
block_quotient_results.json (zero counts 6, 13, 31, 24 for (3,2), (5,3), (7,2), (7,3)). My own p = 7, lambda = 3
run:

    $ python3 audits/scripts/audit_lb45_lb46_lb47.py blockq7
    blockq p=7 lam=3 rows (0,1): covers 823543; T1 = 0 mod A: 24; of these coordinate common transversals: 24; coordinate common transversals in all: 24

### Verdict

Second AI audit: no gap found. LB45 for p = 3 is confirmed by machine in both of its steps (quotient test here,
LB44 on the grid in run 46). For p >= 5 the step "T1 = 0 mod A only for coordinate common transversals" is
confirmed for p = 5 (all lambda) and p = 7 (lambda = 3), and the final step is LB44. A later pass could solve the full system
(T0 = sum a_i C_i, T1 = sum b_i C_i) over all 343 x 343 x 168 choices at p = 3, which would not use LB44 at all.
