# Audit of proofs/HARDNESS_MAGNIFICATION_HIGH_GIRTH_SPARSE_DECODING_CHATGPT.md

## Pass 1 (2026-12-15, run 238, second AI audit)

Audited file: blob 1f36fdbbc0, repository HEAD 2a5a52d (last commit of the file: 0f71e5e). Scope: the whole file
(86 lines, ChatGPT round 41), read line by line. Audited as proofs and rederived by hand: Section 2 (inverse
distribution of the permutation, 2n gate count, collision bound (2)), Section 3 (Proposition (3): uniqueness,
compaction tree and its cost, path decomposition, path enumeration, subset DP, correctness on arbitrary
syndromes), Section 4 (guard inequality, the two weight ranges, union bound, one-sidedness, total size),
Section 5 (translated balls, graph-edge corollary, the language [|x| = 1 or |x| = n], comparison of error scales,
E/NE implication). Not audited: the three imported statements of Section 1 (Chen, Li, Yang CCC 2022 Theorem 2.12
with Appendix A, Theorem 2.8 = Kaplan, Naor, Reingold, Lemma 3.3): the paper was NOT opened; the 2n - 2 lower
bound quoted in Section 5; Section 6 (decision paragraph). The collision argument is not taken from the source:
the note gives its own derivation, which was checked and tested.

Verdict: second AI audit: no gap found, conditional on the two imported objects (a simple graph with n' labelled
edges, Theta(n'/k) vertices, maximum degree O(k), girth >= c log n / log k and polylog-time incidence algorithms;
an r-wise eta-dependent family of permutations with forward evaluation in polylog time). No GAP, no ERROR, eight
MINOR (remarks; no statement changed).

Findings by statement:

- Section 2, inverse distribution: OK. For distinct inputs i_1..i_w and distinct edges j_1..j_w,
  Pr[sigma(i) = j] = Pr[rho(j) = i]; the law of rho(j) is eta-close to uniform (extend j to r distinct edges and
  marginalise, which needs n' >= r), so each point probability differs from 1/(n')_w by at most eta and the L1
  distance of the law of sigma(i) from uniform is at most (n')^w eta. MINOR 1: with eta in total variation the
  pointwise bound is eta and the total variation of sigma(i) is at most (n')^w eta / 2; with eta in L1 or
  max-norm the bound is no worse. (n')^r eta = 2^(-r log n' - 2 log^2 n) up to rounding, negligible against (2).
- Section 2, gate count: OK. The graph is simple (no loops), each real edge enters two vertex parities, a parity
  of d inputs costs d - 1 gates: at most 2n minus the number of vertices that meet a real edge.
- Inequality (2): OK. Under the exactly uniform injection the image of supp(z) is a uniform w-subset. For
  w < g the boundary is non-zero for every injection. For w >= g0 expose w - a edges, a = floor(g0/3) (MINOR 2:
  this needs g0 >= 3 so that a >= 1, true for large n; and a <= w). Two completions with zero boundary differ by
  a non-empty set of at most 2a < g0 edges with zero boundary: impossible. The remaining a-set is uniform among
  the a-subsets of the n' - w + a unexposed edges, so the conditional probability is at most
  1 / binom(n' - w + a, a) <= (a / (n' - w + a))^a = exp(-Omega(log^2 n / log k)) because a = Theta(log n / log k)
  and w <= polylog n. Tests S1, S2 (exhaustive through the cycle spaces of the Heawood and Tutte-Coxeter graphs;
  'at most one completion' on 600 random exposures).
- Proposition (3), (a): OK (2t < g0). The uniqueness holds among ALL edge sets of size <= t, padded edges
  included; this is what makes the restriction to real edges in (c), (d) safe: if the syndrome is the boundary of
  a light set containing a padded edge, no light real set has that boundary and the DP must reject (test S3,
  arbitrary 30-bit vectors).
- (b): OK. Level j has m / 2^j nodes with lists of L = min(2t, 2^j) entries of O(j + 1) bits; barrel shifter
  O(L log(L + 1)(j + 1)). Below level log2(2t) the level cost is O(m (j + 1)^2), sum O(m log^3(t + 2)); above it
  the sum of (m / 2^j) 2t log(t + 2)(j + 1) is O(m log^2(t + 2)) because sum_{j >= J} (j + 1)/2^j = O(J / 2^J).
  Functional test and numerical evaluation of the recurrence: S4 (ratio to m log^3(t + 2) between 0.7 and 4.3
  for m = 2^30, t from 1 to 4096). With k = (log log n)^8 and log(t + 2) = O(log log n) the term is
  O(n / (log log n)^5).
- (c): OK. Pairing the edges at each vertex gives trails; a closed trail or a trail that repeats a vertex
  contains a cycle, impossible in a forest; every odd vertex is the end of exactly one trail. MINOR 3: two
  different paths of length <= t between the same two vertices would give a cycle of length <= 2t < g0, so the
  real path of length <= t between two listed vertices is unique when it exists; 'keep one shortest' and the
  optional 'no repeated vertex' test are harmless but not needed (a shortest walk is a path). The enumeration
  can be done once per listed vertex instead of once per pair.
- (d): OK. If the DP returns a set, it is a set of real edges of size <= t (total length before cancellation
  <= t) whose boundary is the listed odd set, hence feasible; if a feasible set exists, its path decomposition
  bounds the DP minimum by t, the DP does not reject, and by (a) the returned set is that set. Hence the output
  is valid if and only if a feasible set exists, for every syndrome. Size 2^(2t) poly(t, log n) for the DP and
  (2t)(Delta + 2)^(t+1) polylog for the paths: n^o(1) because t log Delta = o(log n). Test S3 (36306 light
  supports, 27000 heavier inputs, 9000 arbitrary vectors, with 13 padded edges).
- Section 4, guard: OK. The event 'b - t specified positions of the ordered sample are zeros' has probability
  binom(n - w, b - t) / binom(n, b - t) <= (1 - w/n)^(b - t). Exact check: S5. The exponent w (b - t)/n is
  Omega(log^4 n / (log log n)^8) for w > r - t and dominates t ln b and log^2 n / log log log n. Cost
  O(b log(t + 2)) = O(n / (log log n)^7).
- Section 4, light inputs: OK. For |x| <= r - t an accepted negative x gives a light positive y != x with
  L(y) = L(x), |x + y| <= r; at most (n + 1)^t supports of size <= t; (2) for each. Positives: the decoder
  returns their own support for every seed and the guard passes: one-sided. MINOR 4: the two random choices
  (permutation, guard set) need not be independent: each weight range uses one of them.
- Total: 2n + O(n/(log log n)^5) + O(n/(log log n)^7) + n^o(1) + C(H_n): OK.
- Section 5, translated balls: OK. H_j(S) = f(1_S + a_j); a negative x accepted in branch j gives the positive
  1_S + a_j != x with the same syndrome, and the argument of Section 4 applies to x + a_j. MINOR 5: the
  complements cost at most m gates per centre (or none, folded into the next gate); for the centre 1^n the guard
  counts the zeros of x in J. For poly(log log n) centres the per-centre terms O(m log^3 t), O(b log t), m are
  multiplied by the number of centres, hence the larger exponent in k; the error is multiplied by the number of
  centres.
- Graph-edge corollary, EXACT-2, [|x| = 1 or |x| = n]: OK (t = 2, t = 1 with two centres; test S6).
- Error scale: OK (log^2 n / log log log n over log^2 n / log log n tends to infinity).
- E/NE implication: OK. H is decided in time poly(n) = 2^(O(d)) with d = (t + 1) m_0; H_n is a restriction of H at
  length d; a lower bound 2n + c n / log log n at an error delta' >= delta(n) applies to the constructed circuits.
  MINOR 6: the hypothesis must be read 'at an error at least the delta of (1)', which every fixed CLY-scale error
  is for large n. MINOR 7: the conclusion is for the lengths d = (t + 1) ceil(log2(n + 1)) with n in the
  infinite set of the hypothesis.
- MINOR 8: 'Relevant source pages inspected' is a statement of the author session; this audit did not open the
  source, so the theorem remains conditional on Theorem 2.12 / Appendix A and Theorem 2.8 as quoted.

Tests: python3 audits/scripts/audit_high_girth_sparse_decoding_pass1.py (2 s). Output:

```
S1 Heawood: 14 vertices, 21 edges, girth 6; S2 zero-boundary counts by weight checked for w = 6..21 against 1/binom(E-w+a,a), a = 2 (max ratio 0.070); at most one completion on 300 random exposures
S1 Tutte-Coxeter: 30 vertices, 45 edges, girth 8; S2 zero-boundary counts by weight checked for w = 8..45 against 1/binom(E-w+a,a), a = 2 (max ratio 0.000); at most one completion on 300 random exposures
S3 decoder on Tutte-Coxeter (45 edges, 32 real, 13 padded), t = 1, 2, 3, 6 permutations each: 36306 supports of size <= t recovered; 27000 heavier inputs: 4 collide with a light set (decoder returns that set), 26996 rejected; 9000 arbitrary 30-bit vectors agree with the table
S4 compaction tree agrees with the direct list on 3000 random inputs (overweight included); cost / (m log^3(t+2)) for m = 2^30 and t = 1:4.29, 2:4.22, 4:3.44, 16:2.01, 64:1.33, 256:1.00, 4096:0.73
S5 guard: exact hypergeometric tail <= binom(b,t)(1-w/n)^(b-t) on 11460 parameter sets (n = 20, 37, 64)
S6 two centers 0 and 1^n, t = 1, without the weight guard: positives always accepted, weights 0 and n-1 always rejected; 0 of 15000 random negatives accepted, each a syndrome collision with a positive (these are what (2) and the guard bound)
ALL TESTS PASSED
```

Not tested: the asymptotic parameter choices (k, r, eta) other than by hand; the gate-level cost of the path
enumeration and of the DP; the imported graph and permutation families. The test graphs are cages, not the CLY
graphs; in S6 no random negative was accepted (0 of 15000), so the false-accept branch of that test was not
exercised; S3 exercised it (4 collisions).

A later pass should look at: Theorem 2.12 / Appendix A and Theorem 2.8 on the source (is the graph simple with
exactly n' edges for a power of two n'; the definition of eta-dependence); a gate-level build of the compaction
tree to confirm the constant of S4.
