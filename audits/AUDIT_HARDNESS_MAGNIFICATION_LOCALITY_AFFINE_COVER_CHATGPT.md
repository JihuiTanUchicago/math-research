# Audit of proofs/HARDNESS_MAGNIFICATION_LOCALITY_AFFINE_COVER_CHATGPT.md

## Pass 1 (2026-12-15, run 244, second AI audit)

Audited file: blob 392d7abd2b, repository HEAD 5546b65 (last commit of the file: 4e21366). Scope: the whole file
(97 lines, ChatGPT round 32), read line by line. Audited as proofs and rederived by hand: Section 3 (hash
construction of a circuit for a partial function, statements (A), (B), (C), the counting bound D(s), the
query-certificate consequence, the order Theta(s1 log s1)), Section 4 (affine-cover theorem), Section 5 (trace
code negative control). Not audited: Section 1 (a decision; B-prime is row 31a), Section 2 (quotations of
Oliveira-Pich-Santhanam, Chen et al., McKay-Murray-Williams, Cheraghchi et al.: none opened in this run; no
proof in the note uses them, they only fix the target), Section 6 (plan). The only external theorem used in a
proof is the Shannon-Lupanov upper bound O(2^l/l) for total functions (standard, not re-proved). The
Andreev-Clementi-Rolim bound is quoted for comparison and is not used.

Verdict: second AI audit: no gap found (Sections 3 to 5). No GAP, no ERROR, six MINOR (remarks only; no
statement changed).

Findings by section.

- Section 3, hash construction: OK. For a uniform linear map h: F_2^m -> F_2^l and x != y, h(x) = h(y) iff
  h(x + y) = 0, probability exactly 2^-l (test T1a, all maps for m = 3, l = 2). The number of nonisolated
  addresses is at most the number of ordered colliding pairs, expectation q(q-1) 2^-l < q/4 for 2^l >= 4q, so
  some map leaves at most q/4 addresses unresolved. Validity = 1 exactly on buckets holding one current
  address; an address resolved at stage j sits in a bucket with at least two current addresses at each earlier
  stage, so earlier validity bits are 0 on it and the priority chain returns the stage-j label. Stage sizes
  q_j <= q/4^j, O(log q) stages; tables O(2^(l_j)/l_j) each; above sqrt(q) the logarithms are within a
  factor 2 and the q_j sum to at most 4q/3; below, the sum is O(sqrt q). Hash cost O(m l_j) per stage,
  O(m log^2 q) in total. Test T1b: the construction built for (m, q) = (12, 40), (16, 500), (20, 3000),
  (24, 20000) and evaluated on every address of D: correct; a good hash is found at the first or second draw.
  Test T6a: the table term is about 10 q/log2(q+2) (Lupanov constant 1).
  MINOR 1: the DOI "10.1016/S0166-218X(00)2900361-9" is malformed (it looks like a URL-encoded ")" left in the
  string; presumably S0166-218X(00)00361-9). Not used in a proof.
  MINOR 2: explicit constants: the table term is about 10 q/log2(q+2), so a < 1/10 roughly; "m large enough"
  for m log^2 q = o(s1) means m^3 << s1 = N^beta/(C m), for beta = 1/4 about m >= 160 (test T6b).
- Section 3, (A): OK. q/log(q+2) is increasing, at q_minus it is at most a s1 (when a log2(s1+2) >= 1,
  otherwise q < s1 and it is smaller still); m log^2(q+2) = O(m^3) = o(s1). The circuit is a total function on
  m inputs of size <= s1, hence a YES table.
- Section 3, D(s): OK. A circuit with t <= s gates is given by t, the output wire among m + t + 2 wires
  (inputs, two constants, gates) and for each gate one of 16 types and two earlier wires. Test T2: exact number
  of functions computable with <= s gates for m = 2 (s <= 3) and m = 3 (s <= 2): 4, 16, 16, 16 and 5, 38, 152,
  far below 2^D(s).
- Section 3, (B): OK. Non-NO tables have size <= s2 - 1, fewer than 2^D(s2) of them; a pattern on q
  coordinates has 2^(N-q) completions. Throughout (A): q_minus = O(N^beta), D(s2) = O(m N^beta) = o(N) (T6b).
- Section 3, (C): OK. At most 2^D(s1) patterns on T are accepted; Pr[A | NO] <= Pr[A]/Pr[NO]. Test T3: exact
  toy promise (m = 3, YES = size <= s1, NO = size >= s2 for (s1, s2) = (1, 2), (2, 3), sets from T2): every
  bound of (C) holds for every coordinate set T; below the surjectivity scale the oracle accepts all of NO.
  MINOR 3: on the toy case (2, 3) the surjectivity range for NO (q <= 3) is smaller than that for YES
  (q <= 5): "the condition of (B) holds throughout (A)" is an asymptotic statement, as the note says ("for
  sufficiently large m").
- Section 3, order and query certificates: OK. Lower scale a s1 log s1, upper scale D(s1) + O(1) =
  O(s1 log(m + s1)) = O(s1 log s1) since s1 is exponential in m (T6b: D(s1)/(s1 log2 s1) tends to 2). An
  accepting path that fixes q coordinates with N - q > D(s2) has a NO completion; a rejecting path with
  q <= q_minus has a YES completion (test T3 on the toy promise).
- Section 4, Theorem: OK. For x outside A_j, w -> <w, x - a_j> is a nonzero linear form on V_j^perp because
  (V_j^perp)^perp = V_j, so it vanishes on exactly half of V_j^perp (test T4: exact on all 1024 points for 17
  random subspaces of F_2^10); union bound K 2^-L <= delta; the acceptance of the union holds for every
  selection, the bound on Q on average, so one selection has both. Size K L parities of O(N) gates. Test T4:
  H built for six random covers and an adversarial Q (uniform on 40 points outside the union).
  MINOR 4: the exact average is 1 - (1 - 2^-L)^K, slightly below K 2^-L; for K = 1 the average over w is
  exactly 1/2 for every Q.
- Section 5: OK. Vandermonde gives uniform independent field values on k distinct addresses, the trace is a
  surjective F_2-linear form, so the trace bits are uniform independent; V is the image of an F_2-linear map,
  the image of the uniform distribution is uniform on V. Horner: k - 1 general multiplications in F_(2^m),
  O(k m^2) gates. Coset count: each non-NO table lies in one coset. b is not in V (V is inside YES), so some
  w in V^perp has <w, b> = 1. Test T5: GF(16), k <= 4 and GF(32), k <= 4: every k coordinates of V are
  independent (rank test on all k-subsets), direct count of the joint law for GF(16), k = 3 (all 4096
  coefficient vectors, 560 triples), parity w separates V from V + b.
  MINOR 5: the kernel is large: Tr(a x^(2j)) = Tr(a^(1/2) x^j), so the even powers add nothing; dim V is
  1 + m ceil((k-1)/2) in the tested cases (5, 5, 9 for GF(16), k = 2, 3, 4; 6, 6, 11 for GF(32)), about km/2,
  and for even k the code is even (k+1)-wise independent. The note only uses dim V <= km. Harmless.
  MINOR 6: "mixing polynomially many in s1 such families" is covered by Section 4 only when each component is
  an affine space disjoint from NO (cosets of such V inside the non-NO tables), as Section 4 states.

Interface. Round 33 (row 31d, HARDNESS_MAGNIFICATION_ANTICHECKER_BATCHING_SPARSE_OBSTRUCTION) extends "round
32's single-projection calibration" and cites a "round-32 partial-function synthesis" lemma: that lemma is the
hash construction of Section 3 of this file (bound O(q/log(q+2) + m log^2(q+2))). This answers the question
left open in row 31d ("which file?"). The exact form in which round 33 uses it was not re-read in this run.

Tests. `python3 audits/scripts/audit_locality_affine_cover_pass1.py` (5 s), last line `ALL TESTS PASSED`.
Selected output:

    T1a exhaustive collision probability 2^-ell (m=3, ell=2): OK
    T1b m=24 q=20000 stages=6 sizes=[20000, 2779, 455, 109, 19, 2] max tries=1  sum 2*2^ell/ell=18289 (q/log2(q+2)=1400, ratio 13.1)
    T1c mean nonisolated 40.49 <= q(q-1)2^-ell = 43.80 <= q/4 = 75.0
    T2 m=3 s=2: 152 functions computable (any wire as output), bound 2^D(s) = 2^24
    T3 m=3 s1=1 s2=2: |YES|=38 |NO|=218; all patterns on q <= 3 coordinates extend to YES; on q <= 7 to NO; (C) bounds hold for all T
    T3 m=3 s1=2 s2=3: |YES|=152 |NO|=104; all patterns on q <= 5 coordinates extend to YES; on q <= 3 to NO; (C) bounds hold for all T
    T4 trial 2: N=10 K=4 L=4, half-probability exact on all points; selection with E_Q H = 9/40 <= delta = 1/4; H = 1 on the union
    T5 GF(2^5) k=4: dim V = 11 (k m = 20, kernel dim 9); every 4 coordinates independent: OK; parity w separates V from V+b
    T6b beta=0.25 m=320: D(s1)/(s1 log2 s1) = 2.06, D(s2)/N = 2^-232.6, m^3/s1 = 8.7e-15

What a later pass should look at: the OPS theorem and the locality barrier of Chen et al. against the sources
(quantifiers over beta and epsilon, the basis); the hash construction as an explicit gate list with a real
Lupanov synthesis for the tables (here only the table sizes were counted); the use of the synthesis lemma in
round 33.
