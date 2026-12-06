# Audit of proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md

## Pass 1: 2026-12-06 (run 58), whole file, Sections 1 to 11 (rounds 1094 to 1101; R241 to R247)

Audited version: blob b4d89e2d73 (commit 47570f7, round 1100), before the auditor revision. Sections 1 to 9 were read
at blob e2f6426791 (commit 217ac99); Section 10 was pushed during the run and read afterwards. 250 lines, read
completely. Registry rows R241 to R246 compared with the file.

### Findings by section

- Section 1, Lemma 1 (Andreev -> K-Clique, K = 1 + k(L+1), N = 2^k + k(2L+1)). Restated and re-proved: classes are
  independent sets, K classes, so a K-clique is a transversal; consecutive layers force prefix parities; the address
  vertex is forced; the x-edge decides. Converse: all remaining cross pairs are constant 1. OK. MINOR: blocks are
  indexed 1..k but the x-edge is attached to "v(0,0,0)".
- Section 2 (R241). Closure of LTF o LTF under projections (gates and wires do not increase): OK. The bound is a
  transfer of the Kane-Williams theorem, NOT checked (the author quotes the abstract; the auditor has no access to
  the paper). N and K as functions of n: OK. Holds for the N of the construction; other N by isolated vertices.
- Section 3, Lemma 2. DNF/CNF of a projection of Clique has <= C(N,K) terms: OK. A restricted to x = e_b is
  [par(a_i) = b_i for all i], every implicant has full width, 2^(k(L-1)) ones: OK; N >= kL - k: OK. Parity_m, IP_m
  need N >= m - 1: OK. ERROR in the remark drawn from it: "the projection route is saturated at N^(3/2) gates"
  (also Section 7: "gate bounds beyond N^(3/2) need an argument on Clique itself"; R241 row: "the projection route
  cannot exceed N^(3/2) gates"). Lemma 2 bounds kL, not T, and bounds no circuit size; R245 is a projection bound of
  order N^(5/2). Counterexample to the remark: R245 itself. Annotated (note 1 of the revision); registry note appended.
- Section 4 (round 1095, negative computation): record; not re-run. The mechanism described (pairs C0, C1) is the one
  used in Section 5. OK.
- Section 5 (R242). Degrees: p_a: (N0 - 1) + 1 + t, w: 2 N0, z: N0 + 1 + (t - 1), all 2 N0 = (N - 1)/2: OK. Cliques
  meeting Z, cliques meeting Z', cliques avoiding both (C0, C1 with no G-edge between): OK. A walk vertex has
  non-neighbours in at most 3 classes (the file says 4, which is safe). Bound max(9, omega(G) + 2), threshold K + 2
  for K >= 8: OK. The promise "of the pequalnp fronts" was not checked against that source.
- Section 6 (R243). Lemma 3: 6m vertices, 2m + 1 classes, edge labels, walk s_(i+1) = s_i xor x_i y_i: OK. Lemma 4:
  rank count OK (an input-independent perturbation of the top threshold makes all entries non-zero). Forster's
  bound quoted, not re-proved. Arithmetic s >= (2^(N/12) - 1)/(8NW + 1): OK (slack). GAP: the regular version is
  claimed for all m but the clique analysis of Section 5 is written for the Lemma 1 graph only; for the Lemma 3
  graph only m = 2, 3 were computed. Repaired (note 3 of the revision): every vertex of the Lemma 3 graph has
  non-neighbours in at most 3 classes, so omega(H) <= max(7, omega(G) + 2) and the threshold K + 2 works for
  m >= 3; m = 2 by exhaustive check.
- Section 7: plan, no proof; its first sentence is the false remark above.
- Section 8 (R244). Lemma 5: OK (same proof as Lemma 1 with two address classes). MINOR: N = 2^k1 + 2^k2 + k(2L+1),
  not "... - k" (the list of N and the script are right). The conditional part is superseded by Section 9.
- Section 9 (R245). Lemma A: re-derived from scratch before reading the proof. g|R is non-constant iff theta - S
  lies in (min, max] of the live part, an interval of length D <= kM determined by the live set; on the piece where
  block i attains M, block i has >= rank - 1 fixed variables of weight >= M; all other fixed variables (other
  blocks, x) are conditioned on; Erdos-Littlewood-Offord for +-1 sums with |a_j| >= M/2 and an interval of length
  < M: <= C(m, m/2)/2^m <= 1/sqrt(m); k + 1 pieces; rank dominates the uniform law on {1..L} (ties only increase
  it) and the integrand is non-increasing; (1 + 2(k+1) sqrt L)/L <= 3(k+1)/sqrt L. OK.
  Lemma B: OK for k >= 2; MINOR: 2^(k^2) fails for k = 1 (4 functions), irrelevant since the Theorem is vacuous for
  k <= 3. Theorem: Markov; {s' <= S} is contained in {f_R in F_S} and f_R is uniform (marginally), so no
  independence between s' and x is needed; arithmetic OK. Corollary: parameters OK (N has an extra + k). The
  statement is worst-case and asymptotic; see remark (b) of note 5 for the size at which it says something.
- Section 10 (R246). Lemma A': on the piece of block i the live variable lies in the support (probability f/L),
  position among the support uniform; (1 + 2(k+1) sqrt f)/L <= 3(k+1) sqrt(f)/L for f >= 1: OK. Theorem: two
  Cauchy-Schwarz steps and S >= (T - 2(k+1)^2)/(k(k+1)): OK. "W >= s": take s_1 = number of gates with an a-wire
  (MINOR). Corollary arithmetic N^3/log^(9/2) N: OK.

- Section 11 (R247, round 1101, blob of commit 12a5fc4; pushed during the run, read after the first commit of this
  pass). Degrees (triangles in Z, Z', (t-2)-regular circulant): 2 N0, OK. Cliques meeting Z or Z': <= max(6,
  omega(G) + 3). Cliques avoiding both: a walk vertex of the Lemma 5 graph has non-neighbours in its own class and at
  most 2 other classes (the file says 3, safe), a side without walk vertices has <= 2 vertices (one in U1, one in U2,
  or a single dummy): <= max(9, omega(G) + 3). Threshold K + 3 for K >= 7: OK. Transfer of R245, R246 under the
  promise: projection closure, OK. No gap found.

### Tests

    python3 -u audits/scripts/audit_r1094_r1099_clique_ltf.py proj        (0.4 s; own max-clique, no networkx)
      Lemma 1 (k,L) = (1,1), (1,2), (1,3), (2,1), (2,2): 8, 16, 32, 64, 256 inputs, mismatches 0
      Lemma 5 (k1,k2,L) = (1,1,1), (1,1,2), (2,1,1), (1,2,1): N = 10, 14, 15, 15; 64, 256, 2048, 2048 inputs, mismatches 0
      Lemma 3 m = 1, 2, 3, 4: N = 6, 12, 18, 24; 4, 16, 64, 256 inputs, mismatches 0
      ("mismatch" also counts omega > K)
    python3 -u audits/scripts/audit_r1094_r1099_clique_ltf.py regular     (0.2 s)
      R242 padding of Lemma 1, (k,L) = (1,3), (2,1): N = 41, degree violations 0, omega - K = 1 (value 0), 2 (value 1)
      R243 padding of Lemma 3, m = 2, 3: N = 49, 73, degree violations 0, omega - K = 1 (value 0), 2 (value 1)
      R247 padding (triangles) of Lemma 5, (k1,k2,L) = (1,1,1), (1,1,2): N = 49, 61, all 64 / 256 inputs, degree
      violations 0, omega - K = 2 (value 0), 3 (value 1)
    python3 -u audits/scripts/audit_r1094_r1099_clique_ltf.py lemmaA      (61 s)
      exact Pr_R[g|R non-constant] (rational arithmetic, maximum over all integer thresholds) for k = 1 (L = 4, 16, 64,
      144), k = 2 (L = 4, 16, 36), k = 3 (L = 4, 8) and 9 weight families (equal, random, two-level, staircase, one
      heavy block, capped geometric, two sparse ones): 81 cases, all "ok = True" (Pr <= intermediate bound of the proof
      <= 3k(k+1)/sqrt L); largest Pr / (3k(k+1)/sqrt L) = 0.1328; largest Pr / intermediate bound = 1.0000;
      largest Pr / (Lemma A' bound) = 0.1667
    python3 -u audits/scripts/audit_r1094_r1099_clique_ltf.py lemmaB      (under 1 s)
      LTFs on 1, 2, 3 bits: 4, 14, 104 (2^(k^2) = 2, 16, 512); cover count <= 2^(kd+1): 0 violations (k <= 8, d < 40);
      final arithmetic of the Theorem: 0 violations (k < 30); Corollary table: K/N -> 0.25, bound 0.59 gates at k = 16
      (N = 1040), 7.1 at k = 20, 1.1e7 at k = 40 (N = 4.2e6, M = 8.8e12)
  Not tested: the Theorem R245 / R246 themselves (no exhaustive circuit search is feasible where the bound is
  non-trivial); round 1095; r1099_lo.py was read, not re-run.

### Verdict

- R241 (transfer), R242: second AI audit: no gap found, conditional on the Kane-Williams theorem as quoted (not
  checked). The "ceiling at N^(3/2) for the projection route" remark of R241 is FALSE as stated (annotated).
- R243: second AI audit: gap repaired (regular part, all m >= 3); conditional on Forster's theorem as quoted.
- R244 (i), R245, R246, R247: second AI audit: no gap found. These are the results of the file that most deserve an
  independent human check (a complexity theorist who knows Kane-Williams): the proofs are short and self-contained,
  and the claim of novelty was not checked.
- A later pass should: compare R241 with the full text of Kane-Williams (definition of Andreev's function, exact
  exponents of the logarithms); re-derive R245 with the restriction of Kane-Williams to see whether the loss of
  log^(3/2) is an artifact of the union over blocks (the exact data suggest Pr = O(k/sqrt L), not k^2/sqrt L);
  audit any round after 1101.
