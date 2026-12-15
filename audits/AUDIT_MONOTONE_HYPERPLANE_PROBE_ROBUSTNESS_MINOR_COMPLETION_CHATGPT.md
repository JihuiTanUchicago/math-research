# Audit of proofs/MONOTONE_HYPERPLANE_PROBE_ROBUSTNESS_MINOR_COMPLETION_CHATGPT.md

## Pass 1 (2026-12-15, run 253, second AI audit)

Audited file: blob 27d0584ebb, repository HEAD a4366ca (last commit of the file: 151380e). Scope: the whole
file (130 lines, ChatGPT round 23), read line by line. Audited step by step: Section 1 (sampling law, size
bias, Russo bound), Section 2 (theorem (1): large probes, small probes with e in B, ordered completions,
shallow completions, assembly), Section 3 (theorem (2), the three consequences including the expander
control), Section 4 (theorem (a) to (d), the spanning-failure bound after the proof), Section 5 (length
accounting, restriction to h_A, identification of h_A with the round-18 function). Interfaces reread:
round 21 Sections 1 to 2c (prefix-deficit lemma and scan matching, audited in run 241, row 31y), round 18
Sections 2 to 4 (definition of h_M and of the hard family, audited in run 242, row 31ab). This file is the
source of the "round-22/23 matrix hypotheses" on which rows 31ao, 31aq, 31ar, 31av and 26c-34a are
conditional: Section 4 supplies them for the block-Toeplitz matrix.
NOT audited: the limited-independence theorem for AC0 used in alternative (ii) of Section 2 (imported, as in
round 20; paper not opened); the round-18 lower bound and its premises (Theorem 4.3 of arXiv 2512.19515,
R258), quoted in Section 5 with n replaced by m; Section 6 (status, literature; no link opened).

Verdict: second AI audit: no gap found. Section 1, Section 2 with alternative (i), Section 3 and Section 4
are self-contained given the round-21 lemma; Section 2 alternative (ii) is conditional on the imported AC0
theorem; Section 5 is conditional on round 18. No GAP, no ERROR, seven MINOR.

Findings.

- Section 1: OK. Pr[u] = |O_u| / (r 2^(k-1)), ratio to uniform |O_u|/(r/2) <= 2. Russo:
  E[sum_{i in A_u(X)} D_i g | u, p] = (1-p) F_u'(p); 4 int (1-p) F_u' dp <= 3 (the note says 4). Test T1.
  MINOR 1: "every t >= rho r columns independent" means: every set of at most t columns is independent,
  with t >= rho r (same remark as in the audit of round 24).
- Section 2, large probes (m > t/2): OK. Chebyshev: variance of the sample fraction <= 1/(4 q0), deviation
  1/8, so failure <= 16/q0 <= 1/2 for q0 >= 32. Hoeffding: exp(-2 q0 /64) = exp(-q0/32). An increment needs
  g(X) = 0, g(Y) = 1, hence a - 1 <= |X_B| <= b: w + 1 values, each of probability <= 4/(h+1) (beta
  integral; test T2). Explicit bound 16 (w+1)/m + 4 exp(-q0/32) before the factor 1/(1-delta).
- Section 2, small probes, e in B: OK. B has m <= t independent columns, so given e in B the other mask bits
  on B are fair and independent; |X_B| is Bin(m-1, p/2) exactly (test T2, all B with m <= 3 on the toy
  matrix); 8 (w+1)/m times Pr[e in B] = m/r.
- Section 2, ordered completions: OK. Given the mask and thinning on B, any t - m other mask bits are fair
  and independent (m + (t-m) columns independent), z is fixed, the chains of h_z are fixed lists; the
  round-21 lemma applies with t - m >= t/2. Pointwise inequality: for e outside B, D_e g(X) = D_e h_z; scan
  matching of round 21 inside each chain. Assembly (3/r)(4 * 3 + 2 E_uniform deficit). Test T2 (120 monotone
  strip tests with thresholds whose weights depend on z, all u, all X, no violation; reversed orders violate
  in 67 tests).
- Section 2, shallow completions: OK given the imported theorem. With e, the mask and thinning on B and the
  other thinning bits fixed, h_z(e = 0 or 1) is a function of the remaining mask bits (entering negated,
  X_i = thin_i AND NOT mask_i: MINOR 3), of the same size and depth, and these bits are (t-m-1)-wise
  independent. Product comparison: Ber(p/2) on all coordinates other than e; the sum over e of the product
  increments is G'(p/2), and (1/r) int 4 G'(p/2) dp = (8/r)(G(1/4) - G(1/8)) <= 8/r. Test T2b.
- Section 3, theorem (2): OK. Given z, absent coordinates of the block are independent with
  Pr[O] = 1/(2-p) <= 2/3, Pr[A] = (1-p)/(2-p) >= 1/3; (2/3)(5/4) + (1/3)(4/5)^4 = 0.9699 < 1. The family of
  possible pivotal sets depends on (g, z) only; E exp(lambda D_j) <= 1 + K_j(z); Jensen. The actual pivotal
  set is in the family, whatever the dependence of the outside assignment on u. Test T3: pointwise
  inequality for all u, X on 30 functions; E[D_j | z] <= ln(1 + K_j(z))/lambda; exact chain for the
  unconditioned increment at p = 1/4, 1/2; the family of the complementary z violates the inequality (2996
  cases); lambda = ln 2 or weight -2 break the moment bound.
- Section 3, consequences: OK. Pivotal-set count <= cofactor count (test T3). Encoders: K_j <= 2^(2^b_j).
  Expander control: the greedy removes crossing edges with an endpoint in N[i] or N[j]; what is needed is
  only: no edge between two selected outside endpoints, no edge between a matched inside endpoint and
  another selected outside endpoint; both hold. Test T4 (40 graphs, exhaustive over subsets of the
  matching: 2^|matching| distinct pivotal sets at z = 0).
- Section 4, theorem: OK. Toeplitz images are uniform on both sides (test T5a, exhaustive up to 5 x 5).
  (a): 7L/16 >= 3R/8 and 9L/16 + 2m <= 5R/8 with L = 4094 m; union 2^(2m) 2 exp(-L/128). (b): three cases
  (test T5b, exhaustive over seeds on three toy shapes: probability exactly 2^-K if z != 0, at most 2^-m if
  z = 0 and v != 0, zero otherwise); count <= 2^(R H_2(2^-20)), R 2^-20 (20 + log_2 e) = 0.0838 m.
  (c): rank(M[S + basis columns]) = m + rank(A_S) (test T5c). (d): 2m - 1 + K + L - 1 <= R + 2m - 2.
  MINOR 5: floor(R/2^20) = floor(m/256) is zero for m < 256; (b), and the nonzero-column hypothesis of
  Section 1, have content only for m >= 256. rho is 2^-20 up to the floor.
- Section 4, after the proof: OK. |H_u cap O_v| = (|O_v| + |O_(u+v)| - |O_u|)/2 >= R/16 (test T5c).
  Failure of spanning <= 2^K (3/4)^(R/16) and (3/4)^(1/16) = exp(-0.01798) <= exp(-1/64) (MINOR 6: this
  step is not written).
- Section 5: OK given round 18. 3R + 6m = 12294 m <= 16384 m <= n. With basis columns selected and filler
  columns deleted, the rank predicate is [rank(A_S) = q] = h_A; for a block-diagonal repetition of the
  round-18 core M0 this is the AND over blocks of h_M0, the function of round 18, Section 3 (MINOR 7: this
  identification is not written; N = floor(m/r0) blocks, zero columns are ignored). The budget formula is
  round 18's with n replaced by m; not rederived.

MINOR list (also in the auditor revision of the proof file):
1. Wording of the column-independence hypothesis (Section 1).
2. The constant 4 of Section 1 can be 3; the letter q denotes the number of chains in (1), q0 the sample
   size, and from Section 4 on the number of rows of A.
3. Shallow case: the mask bits enter negated; the imported theorem is for general AC0, so this is covered.
4. Large probes: Chebyshev needs q0 >= 32; explicit bound 16 (w+1)/m + 4 exp(-q0/32).
5. (b) is empty for m < 256.
6. (3/4)^(R/16) <= exp(-R/64) not written.
7. h_A = AND of h_M0 over blocks not written.

Tests. Command: python3 audits/scripts/audit_probe_robustness_minor_completion_pass1.py (about 150 s,
standard library). Output:

    T1 ok: t = 3 on the toy matrix, size bias <= 2, Russo identity exact, integrated inside count <= 3
    T2 ok: beta integrals; Bin(m-1, p/2) for e in B; strip matching inequality on 120 monotone strip tests (all u, X); reversed-order control violated in 67 tests
    T2b ok: product Russo identity and the 8/r integral
    T3 ok: Section 3 pointwise inequality, E[D_j | z] bound and increment chain on 30 functions; wrong-family control violated 2996 times
    T4 ok: expander example, 40 graphs on 16 vertices; matching sizes [2, 3, 4] from 9 to 17 crossing edges
    T5a ok: Toeplitz images uniform on both sides, all sizes up to 5 x 5, all seeds
    T5b ok: dependency probabilities of the block matrix, exhaustive over seeds, three toy shapes
    T5c ok: rank(M[S + basis]) = m + rank(A_S) and the three-weight identity on 300 random block matrices
    T5d ok: constants of Sections 4 and 5
    ALL TESTS PASSED

Limits of the tests: the toy matrix has r = 8, t = 3, so the concentration statements (h >= m/4, expected
deficit O(1), the union bounds of Section 4 at R = 4096 m) are checked by hand only; the tests cover the
exact identities, the pointwise inequalities and the case analysis.

A later pass should look at: a simulation of the prefix-deficit bound under a genuinely (t-m)-wise
independent mask after conditioning on B; the exact statement of the AC0 limited-independence theorem
(parameters at depth o(log r / log log r) and error r^-2); a block-Toeplitz instance at m = 256 or larger.
