# Audit of proofs/HARDNESS_MAGNIFICATION_OBDD_DETERMINISTIC_BALANCED_MERGE_CHATGPT.md

## Pass 1 (2026-12-15, run 257, second AI audit)

Audited file: blob d282c12719, repository HEAD da881e9 (last commit of the file: 5620f55). Scope: the whole
file (136 lines, ChatGPT round 53), read line by line. Audited step by step with tests: Section 2 (model),
Section 3 (Lemma A), Section 4 (Lemma B), Section 5 (Theorem C), Section 6 (Theorems D, E), Section 8 (both
counterexamples). Audited by reasoning, with one identity tested: Section 7 (randomized jet sketch;
conditional on round 52, row 31ba). NOT audited: Section 1 (literature; the fetch of the GKST paper was
refused, PROVENANCE_REQUIRED, so Theorem 3.2 of GKST was not read), Section 9 beyond its table.

Verdict: second AI audit: no gap found. No GAP, no ERROR, seven MINOR. The deterministic theorem is
CONDITIONAL on a whitebox identity test for a sum of constantly many bounded-width ROABPs with different
given orders over F_2: either GKST Theorem 3.2 as quoted (not read by the auditor), or Lemma A of round 61
(proofs/HARDNESS_MAGNIFICATION_CORE_AUDIT_EXACT_BOOLEAN_SYNTHESIS_CHATGPT.md, Section 2), whose proof was
checked in this pass and whose literal implementation agrees with brute force (below). With the latter the
chain Lemma A, Lemma B, Theorem C, Theorem D, Theorem E has no external dependency.

Findings by statement.

- Section 2. OK. Restriction keeps the width (constant matrices absorbed into a neighbour); Boolean
  flattening rank = coefficient flattening rank; prefix ranks <= w iff width w in that order.
- Lemma A. OK. Rederived: E_r(a_i, .) = 0 and E_r(., b_j) = 0 because L(a_i) P^-1 = e_i; Schur complement
  gives det = det(P) E_r(a,b); E_r identically zero gives rank = r. The summand count c + r^2 c^2 and width
  <= w of every summand were confirmed with explicit concatenated programs (58 residuals, up to 186
  summands), evaluation equal to the residual. MINOR 1: "poly(k)" has an exponent depending on w through
  the number of summands; in Theorem D c = 2 w^2, so the identity test is called on up to
  2 w^2 + 4 w^6 summands (264 for w = 2). Fixed w: polynomial, but far beyond any implementation.
  MINOR 2: the identity test itself. GKST not read. The self-contained replacement (round 61, Lemma A) was
  checked: vector dependencies of reachable rows of A imply the same dependencies of residual functions;
  if B satisfies the recorded one-step relations and agrees with A on the terminal basis assignment, then
  by induction on the prefix length every residual of A and of B has the same expansion, hence A = B on the
  cube. One point not written there: the programs must first be padded to a common variable set (identity
  layers of size 1), otherwise the terminal check is not an evaluation. Implemented literally and compared
  with brute force: zero sums with c = 2 and c = 3 (same function in different orders), one-entry mutations,
  300 random sums; all agree.
- Lemma B. OK. Completeness by the middle cut of a good path, soundness by concatenation. Node count:
  N(d) = 1 + binom(d, floor(d/2)) (N(floor(d/2)) + N(ceil(d/2))) satisfies N(d) <= 0.32 * 4^d for d <= 80.
  Reconstruction (transition coefficients from pivot columns) implemented; exact on every call (asserted).
- Theorem C. OK. Any balanced cut of rank <= w gives (1); each L_j, R_i is a restriction of f, so it has
  width <= w in the induced order; at most r^2 <= w^2 products. Tested also with the cut FORCED to be
  S = {4,5,6,8} of Section 8, which lies on no good path: output exact, 7 terms.
- Theorem D. OK. End-to-end toy implementation (one pass over the table, stack of at most n + 1
  representatives, parent = selector layer on 2 w^2 terms, compression by Theorem C). The only replacement:
  the identity test is done by evaluating the STORED representation on the cube (never the input).
  Invariants asserted at every node: at most w^2 terms, every term of width <= w, exact equality with the
  subtable. 66 random hidden-order OBDDs (n <= 8, w = 2, 3, 4) and 72 non-degenerate ones (true width exactly
  w by a subset dynamic programme over all orders, dependence on all variables). The bound w^2 is not
  attained at the root in these runs (at most 3 of 4, 7 of 9, 12 of 16).
  MINOR 3: total time is n M poly(n) before absorbing n; fine.
  MINOR 4: off the promise the procedure is sound (every non-failure output is exact) but does not decide
  the promise: random functions on 6 variables gave the failure flag in 24 of 24 runs, while functions of
  true width exactly 3 run with w = 2 gave an exact sum of at most 4 width-2 programs in 5 of 8 runs. The
  note claims nothing else; round 61 point 6 says the same.
- Theorem E. OK (trivial from D).
- Section 7. By reasoning: the orders of derivatives add up (2w+1 for a factor plus w for the functional =
  3w+1); the skeleton identity with derivative functionals follows from P = A B^T with A, B invertible; the
  specialization argument (surviving minor forces equality of truncated ranks) is correct. Tested: identity
  f = L P^-1 R with L_J = d_J f(x_S, z_B), R_I = d_I f(z_S, x_B) exact over Q on 6 instances, and jet rank =
  cut rank there. MINOR 5: not tested and only sketched in the note: the union bound count, the bit
  lengths, the advice variant; the result is conditional on round 52 (row 31ba).
- Section 8. OK. Ranks (1, 2, 2, 4) and (3, 4, 4, 4, 4) reproduced; the complement {1,2,3,7} has rank 3
  and every one-element extension has rank 4; prefix ranks of the displayed order are at most 3.
  MINOR 6: f = [x1=x2][x3=x4] has an OBDD of width three but ROABP width two (prefix ranks 1,2,1,2,1), so
  rank is not submodular already at rank width two.
- MINOR 7: Section 9 says "proved using GKST"; the accurate status is "conditional on GKST 3.2 (not
  reproved) or on round 61 Lemma A".

A later pass should look at: GKST Theorem 3.2 with web access (field hypothesis, exact running time);
the union bound and bit lengths of Section 7; a run of the pipeline with the round-61 identity test in
place of evaluation is out of reach (264 summands, width w -> w(w+1) per level).

Tests. Commands: python3 audits/scripts/audit_obdd_deterministic_balanced_merge_pass1.py (11 s) and
python3 audits/scripts/audit_obdd_deterministic_balanced_merge_pit.py (1 s). Outputs:

```
T1 ranks empty,{1},{3},{1,3}: [1, 2, 2, 4] width (min over orders): 2
T2 ranks S, S-i: [3, 4, 4, 4, 4]  complement: 3  complement+i: [4, 4, 4, 4]  prefix ranks: [1, 2, 3, 2, 3, 3, 3, 2, 1]
T3 max over d <= 80 of N(d)/4^d = 0.3125 ; N(d)/(4^d d) at 80: 2.276e-05
T6 Theorem C with the forced cut S={4,5,6,8} (on no good path): exact, 7 terms, orders of the terms: [(4, 5, 6, 8, 1, 2, 3, 7)]
T6 Theorem D on the same table: exact, 5 terms
T4 n=6 w=2: 25 random hidden-order OBDDs reconstructed exactly, max terms at the root 3 (bound 4), 0.3 s
T4 n=7 w=2: 10 random hidden-order OBDDs reconstructed exactly, max terms at the root 2 (bound 4), 0.2 s
T4 n=8 w=2: 4 random hidden-order OBDDs reconstructed exactly, max terms at the root 1 (bound 4), 0.1 s
T4 n=6 w=3: 12 random hidden-order OBDDs reconstructed exactly, max terms at the root 5 (bound 9), 0.2 s
T4 n=7 w=3: 6 random hidden-order OBDDs reconstructed exactly, max terms at the root 5 (bound 9), 0.2 s
T4 n=8 w=3: 3 random hidden-order OBDDs reconstructed exactly, max terms at the root 1 (bound 9), 0.1 s
T4 n=5 w=4: 6 random hidden-order OBDDs reconstructed exactly, max terms at the root 7 (bound 16), 0.0 s
T4 explicit E_r checks: 58, max summands of E_r seen: 186; Lemma A calls: 18207
T4b n=6 w=2: 20 instances of true width exactly w depending on all variables: exact; root term counts [(2, 5), (3, 15)] (bound 4), 0.4 s
T4b n=7 w=2: 10 instances of true width exactly w depending on all variables: exact; root term counts [(2, 1), (3, 9)] (bound 4), 0.7 s
T4b n=8 w=2: 4 instances of true width exactly w depending on all variables: exact; root term counts [(3, 4)] (bound 4), 0.9 s
T4b n=6 w=3: 20 instances of true width exactly w depending on all variables: exact; root term counts [(2, 1), (3, 1), (4, 1), (5, 12), (6, 1), (7, 4)] (bound 9), 1.5 s
T4b n=7 w=3: 10 instances of true width exactly w depending on all variables: exact; root term counts [(3, 1), (5, 2), (6, 3), (7, 4)] (bound 9), 1.1 s
T4b n=8 w=3: 4 instances of true width exactly w depending on all variables: exact; root term counts [(5, 3), (7, 1)] (bound 9), 2.4 s
T4b n=7 w=4: 4 instances of true width exactly w depending on all variables: exact; root term counts [(5, 1), (7, 1), (9, 1), (12, 1)] (bound 16), 0.8 s
T5 random functions n=6 (true width > w): failure flag in 24 of 24 runs; every non-failure output exact
T5 width exactly 3 (subset DP), run with w=2: failure in 3 of 8; with w=3: success in 8 of 8
T7 jet skeleton identity f = L P^{-1} R exact over Q on 6 instances (n=6, w=2, random integer z)
all assertions passed, 11.1 s
PIT (a): zero sums recognised: c=2: 40 (both roles of A), c=3: 25 (three roles of A); one-entry mutations: pit = brute force in 40 of 40, of which nonzero: 40
PIT (b): random sums of c <= 3 programs of width <= 2 with random orders: pit = brute force in 300 of 300 (126 zero)
largest width met inside the recursion: 12
```
