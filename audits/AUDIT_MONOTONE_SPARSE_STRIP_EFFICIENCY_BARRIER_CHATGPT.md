# Audit of proofs/MONOTONE_SPARSE_STRIP_EFFICIENCY_BARRIER_CHATGPT.md

## Pass 1 (2026-12-15, run 249, second AI audit)

Audited file: blob 2dda6a74d3, repository HEAD 3a40200 (last commit of the file: f6566bd). Scope: the whole
file (115 lines, ChatGPT round 16), read line by line. Audited step by step: Section 1 (1a family, 1b
recursion, 1c correction, size count), Section 2 (fractional bound (2), choice of w, (3)), Section 3
(transfer (4) -> (5)), Section 4 (NOT count), Section 5 (the author's finite check, rerun). NOT audited:
the application paragraph of Section 3 to "criterion (5) of round 14" (the round-14 file was not reread;
only the definition of g_(x,I,D) and of Lambda_s, the latter from
proofs/CLIQUE_FRACTIONAL_MONOTONE_DUAL_CHATGPT.md Section 1); Fischer's simultaneous inverter and the
"nested-cut reconstruction from round 1" (quoted; the count ceil(log2 K) NOT gates for K-1 nested bits is
the classical one); Section 6 and the literature (no paper opened; the arXiv identifiers were not checked).

Verdict: second AI audit: no gap found. No GAP, no ERROR, three MINOR.

Findings.

- 1a: OK. q = D^2 < n gives collision probability <= D(D-1)/(2 D^2) < 1/2 for a fixed set of size <= D;
  floor(D log2(n+1)) + 1 independent maps leave an expected number < 1 of uncovered sets (test T6b).
- 1b, base a = b: OK, and no promise is needed there (on the slice |x_J| = a the threshold on the other
  coordinates is the exact complement).
- 1b, step: OK. f_J(x) = 1: a zero coordinate whose colour is occupied has P_i = 1; if its colour is empty,
  x is unchanged by deleting the colour, is still collision-free, and the shorter strip is 1 (weight b, or
  f = 1). f_J(x) = 0: an active coordinate has P_i = 0, deleting its colour removes exactly that bit, the
  new input is below x and has weight in [a-1, b-1], so the shorter strip is 0. In both cases the rail
  vector is comparable with the true one in the right direction and the dual-rail circuit is monotone in
  the rails. The induction is on b - a and the subcall is only used on collision-free inputs.
- 1c: OK. In the strip with f = 0 the support has size <= b <= D, so one map is injective on it.
- Size: OK. At most (q+1)^(w-1) nodes per map, q <= D^2, (D^2+1)^w <= (D+1)^(2w), family size
  O((D+1) log(n+1)).
- Executed construction (tests T1, T2): the recursion with its guards and with two different AND/OR
  dual-rail formulas (minterm and maxterm form), evaluated on every input including colliding ones, then
  the AND over an injective family: equal to F_(a,b) on the whole cube for all 168 monotone functions on 4
  variables, all 0 <= a <= b <= D <= 4, and for random functions on 5 variables (where q = 4 < n is real
  hashing). The promise statement of 1b holds on 826,560 (function, map, active set, interval,
  collision-free input) cases. The two warnings at the end of Section 1 are correct (T3: OR across
  colourings and the recursion without P_i both give wrong functions).
- Section 2: OK. With starts 0 = s_1 < ... < s_K, an input of weight m in the k-th interval gets k-1 ones
  from the earlier strips, f(x) from its own, and k-1 thresholds are subtracted; weight > D gives K - (K-1).
  Residue classes give intervals of length <= w and each j in [1, D] is a boundary for exactly one residue
  (T5). The LP is convex, so the average of the w representations is feasible, with negative mass D/w.
  (D+1)^(2w) <= (n+1)^2 for w = w(n, D) and 1/w <= 2 log(D+2)/log(n+1) (T6a, all n < 1500).
- Section 3, (4) -> (5): OK, using that Lambda_s is nonincreasing in s (M_s grows with s).
- Section 4: OK (T5 for the OR identity; T6c for the NOT count: ceil(log2 K) minus
  (p-1) loglog n + logloglog n stays in [1.0, 3.7] for p = 2, 3, 5 and log2 n up to 2^59).
- Section 5: reproduced with the note's own procedure: 383,040 cases (= 168 x 15 intervals x 152, where 152
  is the number of (partition, collision-free input) pairs), zero counterexamples (T4).

MINOR.

1. Section 2: M_s contains only nonzero functions; a strip F_I can be identically zero (b_I = n and f = 0
   on the strip), in which case its term is omitted. Not said, harmless.
2. Section 3: the step from (4) to (5) uses the monotonicity of Lambda_s in s, which is not stated.
3. Section 1, statement: (1) needs b <= D (written) and the family depends on D only, not on (a, b); for
   D^2 >= n the identity colouring is used and the bound (D+1)^(2w) still covers the branching n. The
   phrase "(D+1)^(2w+O(1))" hides the factor O((D+1) log(n+1)) of the family and one factor q + 1.

Tests. `python3 audits/scripts/audit_sparse_strip_efficiency_barrier_pass1.py` (5 s). Output:

    T1 n = 4: construction 1b + 1c = F_{a,b} on the whole cube, 168 functions x 2 rail forms x all 0 <= a <= b <= D <= 4 (family sizes {1: 1, 2: 1, 3: 1, 4: 1}): 11424 cases OK
    T2 n = 4: H_{a,b,J} = strip of f_J on every collision-free assignment, all active colour sets: 826560 checks OK
    T1 n = 5: 40 random (f, rail form, D, family): 350 (a, b) cases OK on the whole cube
    T3 controls (n = 5, D = 2, q = 4, family of 2 maps, 480 (f, a, b) cases): OR across colourings wrong in 222, P_i dropped wrong in 94, one non-injective map wrong in 201
    T4 Section 5 of the note reproduced: 383040 cases, zero counterexamples
    T5 Sections 2 and 4 (n = 6): signed identity and OR identity for every residue, lengths <= w, average negative mass = D/w: 4980 (f, D, w, residue) cases OK
    T6a w(n, D): (D+1)^(2w) <= (n+1)^2 for all 1 <= D <= n < 1500; max of (1/w) / (log(D+2)/log(n+1)) = 1.9998 (<= 2)
    T6b 1a: collision probability < 1/2 when q = D^2 < n; floor(D log2(n+1)) + 1 maps suffice (n < 60)
    T6c D = (log n)^2, n = 2^m, m = 2^3 .. 2^59: ceil(log2 K) - ((p-1) loglog n + logloglog n) in [1.046, 3.000]
    T6c D = (log n)^3, n = 2^m, m = 2^3 .. 2^59: ceil(log2 K) - ((p-1) loglog n + logloglog n) in [1.608, 3.000]
    T6c D = (log n)^5, n = 2^m, m = 2^3 .. 2^59: ceil(log2 K) - ((p-1) loglog n + logloglog n) in [2.328, 3.678]
    ALL TESTS PASSED

Limits of the tests: n <= 6; the dual-rail circuits are two canonical formulas, not arbitrary circuits (the
proof uses only monotonicity in the rails); gate counts are not measured, the size bound is checked by
reading only.

A later pass should look at: the round-14 file (criterion (5) there and how Section 3 here is applied to
it); a gate-list implementation that measures the size against (1).
