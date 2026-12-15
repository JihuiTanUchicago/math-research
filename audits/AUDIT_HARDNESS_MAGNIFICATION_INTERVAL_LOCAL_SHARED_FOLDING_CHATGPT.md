# Audit of proofs/HARDNESS_MAGNIFICATION_INTERVAL_LOCAL_SHARED_FOLDING_CHATGPT.md

## Pass 1 (2026-12-15, run 239, second AI audit)

Audited file: blob 82cca33c82, repository HEAD 7d26202 (last commit of the file: acb5973). Scope: the whole file
(87 lines, ChatGPT round 39), read line by line. Audited as proofs and rederived by hand: Section 1
(definitions), Section 2 (folding lemma), Section 3 (Theorem (1), (2), special case), Section 4 ((3) and the
counting contrast), Section 5 (compressed language and the E/NE implication), Section 6 (lower bound 2n - 2 for
E1_n from low-weight labels, upper bound 2n + O(sqrt n)). Interfaces read: the critical-path lemma in
proofs/HARDNESS_MAGNIFICATION_SPARSE_CRITICAL_PATH_ERROR_TRADEOFF_CHATGPT.md Section 3 (round 38, audited in run
237); the depth-first circuit code in proofs/HARDNESS_MAGNIFICATION_EXACT_MCSP_STREAMING_STATE_THRESHOLD_CHATGPT.md
Section 2 (round 35, audited earlier). Not audited: Section 7 and the literature paragraph; the statement about
the CLY threshold in Section 1 (CLY not read). Used and not rederived: the Shannon-Lupanov upper bound O(2^d/d)
(classical).

Verdict: second AI audit: no gap found. The upper bound (1), (2) is elementary and complete; (3) and Section 5
follow from it and from Lupanov's bound. No GAP, no ERROR, six MINOR (remarks only; no statement changed).

Findings by section.

- Section 2: OK. Multiplicity = OR of the children's multiplicities OR (both present); exactly one = present
  and not multiple. Index: high bit = presence of the right child, low bits = OR of the children's indices,
  exact when at most one leaf is selected (the empty child returns zeros). Test S1 (all occupancy vectors,
  b <= 10): flag exact with at most 4(b-1)+1 binary gates, index tree about 2b gates.
  MINOR 1: "(i) v - b_nonempty" means v minus the number of rows of positive length; the padded size is < 2b.
- Section 3: OK. The strip of the cut c is [c-k+1, c+k-2] (2(k-1) positions); a row contains at most the
  right half of one strip and the left half of the next, 2(k-1) <= K - 2, so strips are disjoint and each row
  splits into at most three contiguous segments whose ORs cost < the row length. A nonzero x with span <= k
  that meets two rows meets exactly two adjacent rows and lies in [c-k+1, c+k-2]. If exactly one strip is active
  and no core bit is set, x lies in that strip. So MAIN valid or BOUNDARY valid <=> x nonzero of span <= k, and
  each valid candidate is (leftmost one, next k bits). Cost: first scan < n + O(b), fold <= n, strip fold <= v_B
  <= 2(k-1)(b-1), the rest O(b + poly(K + log n)). Test S2: the decoder equals f on the whole cube in 11
  configurations (346624 inputs), including n not a multiple of K, n < 2K, truncated strips.
  MINOR 2: the occupancy bit of a strip is the OR of two segment ORs of the first scan, so the boundary scan
  costs only its fold plus O(b); the absolute start of a BOUNDARY candidate is c - (k-1) + l'.
  MINOR 3: (2) needs log^(A+3) n <= n (large n); the hypothesis k <= log^A n is used only for (2), (1) holds
  for every k with 2k <= K <= n.
- Section 4: OK. Inputs of H_n: ceil(log n) + k, Lupanov gives O(2n 2^k/(log n + k)); the two examples give
  2^k = o(log n/log log n). Counting: 2^(k-1) >= 4 log n, M >= 4 (n-k+1) log n; functions of size <= 3n are at
  most 2^(3n log(4n) + O(n)) by the round-35 code (or by (16 (g+n)^2)^g/g!).
  MINOR 4: "sufficiently large n": with the round-35 code and 6 overhead bits per gate the comparison holds
  for n = 2^e, every e from 17 to 399 (test S3); the margin is smallest when e is a power of two (4.00 against
  3.84 n log n at e = 32). The count needs the saving of g log g (references to gates in discovery order or
  division by g!); the naive count (6 + o(1)) n log n would not suffice.
- Section 5: OK. m = bit length of n gives n in [2^(m-1), 2^m - 1], ceil(log n) <= m and k <= C log(n+1) <= Cm
  (test S4), so H_n is H at length d = (C+2)m with the bits of n fixed and p padded; C(H|d) >= C(H_n) >=
  (c - o(1)) n/log log n >= 2^(m-1) c/O(log m).
  MINOR 5: the exponent is d/(C+2) - O(log d).
- Section 6: OK. With the others zero the pair (i, j) sees 0, 1, 1, 0 (XOR); with the anchor set it sees
  1, 0, 0, 0 (NOR) (test S5, n = 3..30, at most n^2 + 1 labels). Meeting critical paths would make both
  restrictions equal to one gate up to invertible unary maps (round 38), impossible. Disjoint paths have n
  distinct endpoints among the branching vertices and the output; sum over non-output vertices of (fan-out - 1)
  <= 2g - (n + g - 1), so n <= g - n + 2. Grid circuit: one occupied row and one occupied column <=> one 1.
  MINOR 6: the count assumes two-input gates and fan-out >= 1 for every non-output vertex (constants, unary
  and unused gates removed first, which does not increase the size). Exhaustive search (test S5): no B2
  circuit with at most 3 gates computes E1_3 and ((x1 xor x2) xor x3) and not (x1 and x2) has 4 gates, so
  2n - 2 is exact at n = 3.

Tests: python3 audits/scripts/audit_interval_local_shared_folding_pass1.py (a few seconds). Output:

```
S1 Section 2: b <= 10, all occupancy vectors: exactly-one flag exact with <= 4(b-1)+1 gates; index exact on one-hot inputs and 0 on the zero input; gates/b <= 3.70 (flag), 2.89 (index); index tree at larger b: 64: 1.88 b, 100: 2.47 b, 1000: 2.04 b, 4096: 2.00 b
S2 Section 3: decoder = f on the whole cube for 346624 inputs in 11 configurations; every valid candidate reproduces x with its leftmost one; inputs of span <= k have a valid candidate, others none; scans:
   n=12 K=4 k=1: first scan 18, fold 8, strip fold 0 (v_B=0); valid MAIN only 12, BOUNDARY only 0, both 0
   n=12 K=4 k=2: first scan 14, fold 8, strip fold 2 (v_B=4); valid MAIN only 17, BOUNDARY only 2, both 4
   n=13 K=4 k=2: first scan 16, fold 9, strip fold 4 (v_B=6); valid MAIN only 16, BOUNDARY only 3, both 6
   n=14 K=8 k=3: first scan 16, fold 6, strip fold 0 (v_B=4); valid MAIN only 40, BOUNDARY only 5, both 6
   n=14 K=8 k=4: first scan 16, fold 6, strip fold 0 (v_B=6); valid MAIN only 64, BOUNDARY only 17, both 14
   n=15 K=8 k=4: first scan 17, fold 7, strip fold 0 (v_B=6); valid MAIN only 72, BOUNDARY only 17, both 14
   n=16 K=8 k=2: first scan 18, fold 8, strip fold 0 (v_B=2); valid MAIN only 28, BOUNDARY only 1, both 2
   n=16 K=4 k=2: first scan 18, fold 12, strip fold 4 (v_B=6); valid MAIN only 22, BOUNDARY only 3, both 6
   n=11 K=8 k=4: first scan 14, fold 3, strip fold 0 (v_B=6); valid MAIN only 40, BOUNDARY only 17, both 14
   n=9 K=8 k=4: first scan 12, fold 1, strip fold 0 (v_B=4); valid MAIN only 40, BOUNDARY only 7, both 8
   n=17 K=8 k=4: first scan 20, fold 9, strip fold 4 (v_B=10); valid MAIN only 73, BOUNDARY only 24, both 22
S3 Section 4: counting comparison for n = 2^e (k = ceil(log e) + 3): M > code length for size 3n for every e >= 17 up to 399; n=2^16: M/(n log n)=4.00, dfs/(n log n)=4.69, classical/(n log n)=4.47; n=2^24: M/(n log n)=5.33, dfs/(n log n)=4.13, classical/(n log n)=3.98; n=2^32: M/(n log n)=4.00, dfs/(n log n)=3.84, classical/(n log n)=3.74; n=2^64: M/(n log n)=4.00, dfs/(n log n)=3.38, classical/(n log n)=3.37; n=2^128: M/(n log n)=4.00, dfs/(n log n)=3.19, classical/(n log n)=3.18; n=2^256: M/(n log n)=4.00, dfs/(n log n)=3.09, classical/(n log n)=3.09
S4 Section 5: for m = bit length of n: n in [2^(m-1), 2^m - 1], ceil(log n) <= m, C log(n+1) <= C m (so H_n is a restriction of H at length (C+2)m)
S5 Section 6: labels for n = 3..30: XOR on every pair with the rest zero, NOR with the anchor set, at most n^2 + 1 labels, all consistent with E1_n; grid circuit exact for n = 2..16 (all inputs), gates (n, max): 2:8 3:13 4:15 5:20 6:22 7:27 8:29 9:31 10:36 11:38 12:40 13:45 14:47 15:49 16:51; E1_3: no circuit with <= 3 gates among 3701856 enumerated (all 16 gate types, any fan-out), and ((x1 xor x2) xor x3) and not (x1 and x2) has 4 = 2n - 2 gates
ALL TESTS PASSED
```

Not tested: a gate-level netlist of the whole decoder (the scans and the trees are counted gate by gate, the
local procedures on K bits are simulated functionally); the polylogarithmic overhead terms; the lower bound
2n - 2 for n >= 4 (only the argument was checked).

A later pass should look at: a complete netlist for one small (n, K, k) with its total size against (1); CLY's
threshold statement on the source; whether later rounds use (2) for supports that are not intervals (the note
excludes this).
