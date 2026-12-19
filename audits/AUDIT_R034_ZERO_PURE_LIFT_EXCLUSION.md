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

## Pass 2: 2026-12-19, run 304

- Audited blob: 400d3ff5a2 (unchanged since pass 1; last commit touching the file: 447149e). No change to the
  proof file.
- Angle of this pass: (1) the proof rederived from the statement, each step written out again below; (2) the item
  left by pass 1: the full linear system of pure dimension p solved directly, exhaustively at p = 3 and on samples
  at p = 5, 7. This test uses neither the multidegree argument of LB45 nor LB44.
- Script: audits/scripts/audit_lb45_lb46_pass2.c (new, modes A and C).

### Rederivation (all OK)

1. Interface. At pure dimension p the kernel K of "delete x0 and x1" on the support is Lagrangian (auditor note in
   R034_TWO_ROW_COMPATIBILITY_02.md), so T0 = sum l_i C_i, T1 = sum b_i C_i with common C_i and (l_i), (b_i)
   independent. A length-p decomposition is minimal because the slice x1 = 0 already has strength p (Theorem M).
   L0 = span(l_i) has dimension p and T0 lies in L0 Lambda^2 W, so the equality lemma of LB40 applies:
   L0 = A is a sum of one line per first-row block. A change of basis of K makes l_i the generator of the line in
   block i; (b_i) stays a basis of L1.
2. C_i = d_i mod A. sum_i l_i (C_i + d_i) = 0; with W = A + U the component in A (x) Lambda^2 U is
   sum_i l_i (x) ((C_i)_UU + d_i), and the l_i are independent. No coordinate assumption.
3. T1 = sum (b_i mod A) d_i mod A has only multidegrees (2 in block i, 1 in block k != i); the k = i term is in
   Lambda^3 U_i = 0. A second-row triple has its coordinates in three different first blocks: a shared pair
   (y, z) or (y, w) would force equal rows, a shared pair (z, w) would force (a - a')(1 - lambda) = 0. So its
   image has multidegree (1, 1, 1) or is zero, and T1 = 0 mod A.
4. Second triple b of row a + delta lies in the first blocks b, b + delta, b + delta / lambda (recomputed: the
   first block containing w_{a + delta + lambda b} is b' with lambda b' = delta + lambda b). The supports are the
   translates of a 3-set, pairwise different for p > 3. Hence every second triple has a coordinate in A; a
   coordinate vector of A lies in A cap W_i, which is the line of block i; p disjoint triples need p different
   coordinates, so all p lines are coordinate. LB44 (pass 2 in run 303) ends the argument.
5. Last paragraph: dim K <= p by isotropy, so rho >= p, and the pure rank is 2 rho - 2p. OK.

### Test (new): the system T0 = sum l_i C_i, T1 = sum b_i C_i solved directly

Unknowns C_i in Lambda^2 W, equations in two copies of Lambda^3 W, Gaussian elimination over F2. The covers L0, L1
are sums of one line per block of their row (forced by the equality lemma, which is NOT retested here); the basis
of L0 is fixed and (b_i) runs over the bases of L1.

    $ gcc -O2 -DN=9 -o lb45_full audits/scripts/audit_lb45_lb46_pass2.c
    $ ./lb45_full 2 1
    control: one row twice, coordinate cover y: solvable (expected)
    control: rows 0, 1 with the y cover for both: not solvable (expected)
    control: 200 planted right-hand sides: all solvable (expected)
    mode A p=3 lam=2 rows (0,1): covers 343 x 343, bases 168: systems 19765032, solvable 0 (rank of the system between 64 and 98 of 108 unknowns)
    $ ./lb45_full 2 2
    control: one row twice, coordinate cover y: solvable (expected)
    control: rows 0, 2 with the y cover for both: not solvable (expected)
    control: 200 planted right-hand sides: all solvable (expected)
    mode A p=3 lam=2 rows (0,2): covers 343 x 343, bases 168: systems 19765032, solvable 0 (rank of the system between 64 and 98 of 108 unknowns)
    (67 s each on one core)

So at p = 3 the statement "no decomposition of pure dimension p" is confirmed for EVERY pair of line covers and
every matching of bases, without LB44 and without the 343-case quotient script. This closes the item of pass 1.

Samples at p = 5 and p = 7 (random line covers of both rows; in every third instance both covers are random
coordinate common transversals, the only covers that survive the quotient test; random basis of L1):

    $ gcc -O2 -DN=15 -o lb46_int audits/scripts/audit_lb45_lb46_pass2.c ; gcc -O2 -DN=21 -o lb45_p7 audits/scripts/audit_lb45_lb46_pass2.c
    $ for l in 2 3 4; do ./lb46_int C $l 300000 304; done
    mode C control: one row twice, 20 random covers: all solvable (expected)
    mode C p=5 lam=2: random (L0, L1, basis): systems 300000, solvable 0 (both covers coordinate common transversals: 100000, solvable 0)
    mode C p=5 lam=3: (the same line)        mode C p=5 lam=4: (the same line)
    $ ./lb45_p7 C 3 60000 304
    mode C p=7 lam=3: random (L0, L1, basis): systems 60000, solvable 0 (both covers coordinate common transversals: 20000, solvable 0)
    $ ./lb45_p7 C 2 30000 304
    mode C p=7 lam=2: random (L0, L1, basis): systems 30000, solvable 0 (both covers coordinate common transversals: 10000, solvable 0)

Scope: p = 5, 7 are samples, not enumerations (p = 5 would need 16807^2 x 9999360 systems). The harmonic
parameters (lambda = 2 at p = 5, 7; lambda = 3 = 1/2 at p = 5) are included: LB45 holds there too, the length-p
decompositions of LB39 have pure dimension > p.

### Verdict

Second AI audit: no gap found (pass 2). No new finding. Not retested in this pass: the equality lemma of LB40
(the covers are assumed to be sums of block lines) and the archived node scripts (reproduced in pass 1).
For a later pass: at p = 3, enumerate all 788035 three-dimensional subspaces L of F2^9 with T0 in L Lambda^2 W to
confirm the equality lemma itself by machine (expected: exactly the 343 sums of block lines).
