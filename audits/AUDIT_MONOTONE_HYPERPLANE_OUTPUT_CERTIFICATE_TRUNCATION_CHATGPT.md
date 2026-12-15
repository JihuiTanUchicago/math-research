# Audit of proofs/MONOTONE_HYPERPLANE_OUTPUT_CERTIFICATE_TRUNCATION_CHATGPT.md

## Pass 1 (2026-12-15, run 249, second AI audit)

Audited file: blob 44def2f9c4, repository HEAD 3a40200 (last commit of the file: f6566bd). Scope: the whole
file (115 lines, ChatGPT round 28), read line by line. Audited step by step: Section 1 (setup, the choice of
L(T) and the term count), Section 2 (g_lo, g_hi, gatewise recursion, inequality (1), bound (2)), Section 3
(certified pivots, the theorem and bound (3)), Section 4 (threshold obstruction and the density estimate),
Section 5 (exact-query obstruction). NOT audited: Bazzi's theorem (paper not opened; the statement
"T-wise independence fools an m-clause DNF/CNF with error O(m^2.2 2^(-sqrt(T)/10))" agrees with the
auditor's recollection of the abstract, nothing more); the existence and the properties of the round-22/23
matrices (every t = Theta(r) columns independent, row weights in [3r/8, 5r/8], delta = exp(-Omega(r)));
the round-27 file (MONOTONE_HYPERPLANE_CONDITIONAL_PIVOTAL_INFORMATION_CHATGPT.md, no audit yet), from
which the identities d0 = 2A/r, B <= 4 and the "edit cost" criterion are quoted: the two identities were
rederived and tested here (below), the criterion of round 27 that Section 5 argues against was not reread;
the phrase "polyloglog(r) suffices for milestone-B" (depends on definitions outside the file); Section 6
(research plan, literature, priority).

Verdict: second AI audit: no gap found. Bounds (2), (3) are conditional on Bazzi's theorem and on the
matrix properties. No GAP, no ERROR, four MINOR.

Findings.

- Section 1, imported identities: OK. Q0 has (u, p, X)-density 2|O_u|/r with respect to R as soon as every
  column is nonzero (then Pr[U_e = 1] = 1/2), and e is uniform on O_u given u; hence d0 = 2A/r exactly.
  E[sum_i (1-U_i) D_i | u, p] = (1-p) F_u'(p) by Russo's formula on the |H_u| thinned coordinates, and
  int 4 (1-p) F_u' dp <= 4. Test T2: both exactly, on 24 random pairs.
- Section 1, thinning reduction and L(T): OK. X_i = theta_i (1 - U_i); with theta fixed a literal x_i is 0
  or NOT U_i and a literal NOT x_i is 1 or U_i, so a DNF/CNF in X is a DNF/CNF in the masks with no more
  clauses. 2.2 log2 m <= 2.2 (L+1) log2(2r+1) <= 0.022 sqrt(T) + O(log r), so the error is
  O(2^(-0.078 sqrt(T) + O(log r))) <= r^-3 for large r when T = Theta(r).
- Section 2, sandwich and exactness: OK (constants included: for g = 0 the empty set is a negative
  certificate, for g = 1 the empty set is a positive certificate).
- Section 2, gatewise recursion: OK. Soundness: unions at AND (positive) and at OR (negative) are
  certificates. Completeness: a certificate W of size <= L of an AND gate is a certificate of both children,
  contains a retained set of each, and their union is inside W, so it has size <= L and is retained or
  dominated by a retained subset; OR and the negative case are the same argument. Test T1: the retained
  families define exactly the semantic g_lo, g_hi on 400 random DAGs with fan-out and constants,
  L = 0..4, with and without removal of supersets.
- Section 2, (1) and (2): OK. Explicitly d(g) <= (16/r + 4 epsilon)/(1 - delta) + Pr_Q[remainder]; under
  Q0 the coordinate e has U_e = 1, X_e = 0, the other masks are (t-1)-wise independent, h(X) and h(Y) are
  two DNF (or CNF) in them, and after the replacement by independent bits the average over e is
  (1/r) H'(p/2), whose integral against 4 dp is (8/r)(H(1/4) - H(1/8)). Test T1: (1) on 384,000 edges.
  The AND-depth remark (c_1 <= 2^h) is confirmed in T1.
- Section 3, C_i <= D_i and the term count: OK (sum_(l <= L) C(r,l) 2^l <= (2r+1)^L).
- Section 3, theorem: OK. (i) The probability of a transcript is the probability of a fixed list of at most
  q answers, a function of the masks and thinning bits of at most q columns, independent of U_i because
  q + 1 <= t. (ii) Given U_i, the transcript and the queried masks, any T = t-q-1 residual masks are
  uniform. (iii) Pr[U_i = 1, X_i = 0] = 1/2 and Pr[U_i = 0, X_i = 0] = (1-p)/2, so
  E[U_i C_i] <= E[(1-U_i) C_i]/(1-p) + epsilon <= 2 E[(1-U_i) D_i] + epsilon; summing, A <= 2B + r epsilon +
  A_miss <= 8 + r epsilon + A_miss. Tests: T3a (fully independent masks, where epsilon = 0: the two
  conditional probabilities of the certified event are EQUAL, exactly, for random adaptive trees, 1200
  cases; this tests (i), (iii) and the definition of C_i), T3b (a matrix with t = 5 < r = 6: (i) and (ii)
  exactly; uniformity on T+1 coordinates fails, so the budget T = t-q-1 is the right one). The step from
  T-wise independence to "error <= epsilon" is Bazzi's theorem and is not tested.
- Section 4: OK. c_1(Y) = a and c_0(X) = r-a+1 on every critical edge; after q queries the residual
  certificates of a pivotal input satisfy |A| + |C| = r-1-q (test T4a), so C_i = 0 as soon as L < r-1-q.
  The beta identity is exact (T4b). d0 = Pr_Q0[|X| = a-1] and u is nonzero under Q0, so the uniform
  estimate gives d0 = Theta(1/r).
- Section 5: OK. With fewer than a selected bits seen, the completions of the transcript take every weight
  between the number of seen ones (<= a-1) and the actual weight (>= a), in particular a-1, where the absent
  bit of V is pivotal (test T5). The probability estimate is correct: p in [0.49, 0.5] has probability 0.04,
  0.49 * 3/8 = 0.18375 > 1/6, and X_V is a product law because |V| <= t.

MINOR.

1. Section 2: the constant in (2) is not written; it is (16/r + 4 epsilon)/(1 - delta) (two approximants,
   each (8/r + 2 epsilon)/(1 - delta)).
2. Section 3 and Section 4: the hypothesis is q <= t-1 (so that i and the queries fit in t columns) and
   T = t-q-1 = Theta(r); Section 4 writes "q <= t", which has to be read with the next clause ("below a
   fixed small fraction of r"). Harmless.
3. Section 4, "Chebyshev suffices": true for large r only. The lower margin is 4/15 - 1/4 = 1/60, and
   Chebyshev with variance 1/(4(h+3)) is nontrivial only for h > 897 (r > 1435 at h = 5r/8); for r < 144
   the mean a/(h+2) at h = 5r/8 is below 1/4. The conclusion does not need large r: measured
   r * Pr[|X| = a-1 | u] at the two extreme h is between 2.37 and 10.67 for all tested r from 24 to 16384
   (T4c), tending to 32/3 and 32/5.
4. Section 3, alternative family "even if their individual widths exceed L": correct (only the number of
   terms enters Bazzi's bound), but then each certificate must still be a conjunction of literals of residual
   coordinates implying D_i = 1, and the family must be a function of (tau, p, seed) only; the text says the
   second, not the first.

Tests. `python3 audits/scripts/audit_output_certificate_truncation_pass1.py` (2 s). Output:

    T1 gatewise families = semantic g_lo, g_hi (with and without pruning), sandwich, (1) on 384000 edges (12600 charged to the remainder), c_1 <= 2^h: 4000 (circuit, L, pruning) cases OK
    T2 d0 = 2A/r exactly and B <= 4 on 24 random (matrix with nonzero columns, monotone g) pairs: OK
    T3a identity matrix (epsilon = 0): Pr[C_i | U_i=1, X_i=0] = Pr[C_i | U_i=0, X_i=0] exactly in 1200 (g, tree, L, i, p) cases; sum E U_i C_i <= 2 sum E (1-U_i) C_i <= 2 B(p) (nonzero in 240)
    T3b t-wise matrix (r = 6, t = 5, q <= 2): transcript law identical under U_i = 0, 1; residual masks uniform on every T = t-q-1 coordinates given (U_i, transcript, queried masks) in 560 checks; (T+1)-wise uniformity fails in 144 (control, when the tree makes 2 queries)
    T4a thresholds (r = 8, a = 3): c_1(Y) = a, c_0(X) = r-a+1 on every critical edge; residual certificates after q <= 2 queries have |A| + |C| = r-1-q exactly: 4872 cases OK
    T4b Pr[|X| = j | u] = 4/(h+1) * Pr[Beta(j+1, h-j+1) in [1/4, 1/2]] exactly for h <= 12: OK
    T4c r * Pr[|X| = a-1 | u] with a = floor(r/6), at h = ceil(3r/8) and h = floor(5r/8):
         r=24 a=4: h=9: beta mass 0.6040, r*Pr = 5.7984; h=15: beta mass 0.3944, r*Pr = 2.3661
         r=48 a=8: h=18: beta mass 0.7429, r*Pr = 7.5072; h=30: beta mass 0.4711, r*Pr = 2.9176
         r=96 a=16: h=36: beta mass 0.8263, r*Pr = 8.5760; h=60: beta mass 0.5392, r*Pr = 3.3943
         r=144 a=24: h=54: beta mass 0.8577, r*Pr = 8.9828; h=90: beta mass 0.5796, r*Pr = 3.6689
         r=512 a=85: h=192: beta mass 0.9581, r*Pr = 10.1668; h=320: beta mass 0.7106, r*Pr = 4.5339
         r=1024 a=170: h=384: beta mass 0.9905, r*Pr = 10.5382; h=640: beta mass 0.8012, r*Pr = 5.1197
         r=4096 a=682: h=1536: beta mass 1.0000, r*Pr = 10.6597; h=2560: beta mass 0.9695, r*Pr = 6.2022
         r=16384 a=2730: h=6144: beta mass 1.0000, r*Pr = 10.6649; h=10240: beta mass 0.9999, r*Pr = 6.3990
    T5 exact-query obstruction (r = 8, a = 3, |V| = 2): every transcript with fewer than a selected bits has a completion of weight a-1 with a pivotal absent bit in V: 5472 (input, revealed set) cases OK
    ALL TESTS PASSED

Limits of the tests: all matrices are tiny and are not round-22 matrices; T3a tests the theorem only in the
fully independent case; no test involves Bazzi's theorem; T4c is floating point.

A later pass should look at: the round-27 file (its Sections 2 to 5 are used by the surrounding rounds and
have no audit); Bazzi's paper (exact statement and constant); whether the round-22/23 matrices really give
"every t columns independent" with t = floor(r/2^20) (interface checked in
audits/AUDIT_MONOTONE_HYPERPLANE_PROBE_REFUTATION_TOEPLITZ_CHATGPT.md, not reread here).
