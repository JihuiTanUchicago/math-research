# Second AI audit of proofs/TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md (queue item 40; F132, F133, R236, F134)

## Pass 1: 2026-12-05 (recurring audit session, run 55, checklist item 26c-19a)

Audited file: blob baece93bc4 before the auditor revision (last commit touching it: c24a090; HEAD 4a8f5f3).
Scope: the whole file (190 lines, Sections 1 to 9), read line by line. Not in scope: the literature statements of
Section 1 and the two citations of Section 5 (not checked against sources); the scripts experiments/s27/r107*.py
were not read, their outputs were recomputed with independent programs.

### Findings

- Section 2, lemma (slice code). OK. Table Plotkin / Elias-Bassalygo / MRRW for q = 2, 3, 4: recomputed, all
  twelve digits agree. "For q >= 7 GV gives about 2.9 n": g_7 = 2.8755, g_8 = 2.8170. OK.
- Section 4, proposition (GV ceiling). OK. phi(delta) = delta / (1 - H_q(delta)) is increasing; for t <= 1,
  N / k = 1 / (1 - H_q(delta(t))) is increasing in t. g_2 = 4.4035, g_3 = 3.5530 recomputed. MINOR: the finite
  check depends on the form of GV (81, 168, 256 in the file; 78, 165, 253 with Varshamov's form). MINOR: for
  D / k unbounded the entropy form needs a remark (simplex codes cover it). Consequence g_q^{d-2} n: OK as a
  ceiling of the iterated method (induction on the order, N_q monotone in D, base case rank <= n).
- Section 5. Conclusion OK, argument sharpened: over K containing F_{2^n} the rank is exactly n. Citations not
  checked.
- Section 6, table. Griesmer column recomputed by hand. N_2(n, n) = 3, 6, 8, 13 (n = 2..5): confirmed by exhaustive
  search. N_2(6, 6) = 15, left open in the file ("dual bound 14 after 400 s"): now proved, no [14, 6, >= 6] code.
  mu_2 column: literature values, not checked. MINOR: generic rank versus maximal rank in the calibration remark.
- Section 7. Ceiling proposition: OK (one line). Counting for random tensors: OK (q^{2tn} pairs, uniform
  restriction, q^{R(n + 2t)} tensors of rank <= R; inequality checked, R about 4n - 20 sqrt n for t = 2 sqrt n).
  GAP (small), repaired: "(3 + eps) n follows from Q2'" uses (*), which needs conciseness at each substitution
  step; conciseness of (id (x) beta) T in direction C is not given. Complete argument without conciseness added
  as Auditor revision item 1 (if the spans are too small, a restriction is zero, contradicting Q2').
- Section 8, tight-support lemma (R236). OK: n rank-one terms of total rank n have independent b_l and c_l.
  Application: nonsingularity in the three directions OK (trace form); no zero coordinate OK; uniqueness of the
  [8, 4, 4] code is a cited classical fact; "information set iff not a plane" checked on all 70 four-sets;
  pairwise disjointness of P_A, P_B, P_C follows from the lemma in directions A and B. Exhaustive check
  recomputed: 10752 permutations, 8 families, 0 disjoint pairs (10752 = 8 * 1344, 1344 = |AGL(3,2)|). OK.
- Section 9. N_2(5, 6) = 14 and N_2(6, 7) = 17 confirmed (see tests). The scaling discussion is marked "analysis,
  not yet a theorem" by the author and makes no claim to audit.

### Tests (standard library and gcc)

    gcc -O2 -o cm audits/scripts/audit_code_minlen.c
    ./cm 12 5 5 -> NONE (155147 nodes)   ./cm 13 5 5 -> EXISTS   ./cm 13 5 6 -> NONE   ./cm 14 5 6 -> EXISTS
    ./cm 7 4 4 -> NONE   ./cm 8 4 4 -> EXISTS (columns 7 11 13 14)   ./cm 8 4 5 -> NONE   ./cm 5 3 3 -> NONE
    ./cm 14 6 6 -> NONE (2614795 nodes, 3 s)   ./cm 15 6 6 -> EXISTS   ./cm 9 5 4 -> NONE (155 nodes)
    (./cm 16 6 7 and ./cm 17 6 7 do not finish in 100 s: do not run them; use the residual argument and)
    python3 audits/scripts/audit_code_climb.py 17 6 7 -> [17,6,>=7] found, min weight 7
    python3 audits/scripts/audit_r1074_r1079_tensor_rank.py lp
      q=2 Plotkin 3.0000 EB 3.2857 MRRW1 3.5276  GV g_q 4.4035
      q=3 Plotkin 2.5000 EB 2.6774 MRRW1 2.8273  GV g_q 3.5530
      q=4 Plotkin 2.3333 EB 2.4549 MRRW1 2.5711  GV g_q 3.2357
      q=7 ... GV g_q 2.8755      GV length k=D=20: 78, 40: 165, 60: 253
    python3 audits/scripts/audit_r1074_r1079_tensor_rank.py planes
      permutations with P disjoint from pi(P): 10752 distinct families: 8 disjoint pairs among them: 0
      4-set is an information set of RM(1,3) iff not a plane: checked on all 70
    python3 audits/scripts/audit_r1074_r1079_tensor_rank.py union   (R_max / n = 2.57, 3.17, 3.81, 3.98 for n = 1e2, 4e2, 1e4, 1e6)

### Verdict

second AI audit: gap repaired (one small gap in Section 7, the reduction of (3 + eps) n to Q2'; everything else:
no gap found). R236 (mu_2(4) >= 9 by joint supports): no gap found, exhaustive check reproduced.
A later pass should: check the citations of Sections 1 and 5 against the sources (Ballet et al. Theorem 21,
Brown-Dobkin 3.52 n, the mu_2 values), and the uniqueness of the [8, 4, 4] code by a direct enumeration.
