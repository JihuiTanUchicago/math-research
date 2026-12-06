# Audit of proofs/CLIQUE_THRESHOLD_DEGREE_CLAUDE.md

## Pass 1: 2026-12-06 (run 59), whole file (round 1108; R252)

Audited version: blob 16ff9a9bd4 (commit a9dd8d0), before the auditor revision. 29 lines, read completely; registry row R252
compared. Verdict: second AI audit: one ERROR in a corollary sentence, corrected with proof; rest: no gap found.

### Findings

- Lower bound, gadget. Classes {v(0,0)}, {v(j,0), v(j,1)} (1 <= j < L), {v(L,1)}: 2L vertices, L + 1 classes, each
  independent. A clique with L + 1 vertices is a transversal; edge v(j,s) - v(j+1,t) iff t = s xor a_(j+1) forces the
  prefix parities; the last class has only state 1. Converse: non-consecutive classes are completely joined. OK.
  Own implementation, L = 1..9, all inputs: 0 mismatches.
- Projections and threshold degree: OK. Parity has threshold degree L: quoted (Minsky-Papert), standard, not re-proved.
- "For every N >= 2L, thrdeg((L+1)-Clique on N vertices) >= L": OK (isolated vertices).
- "In particular thrdeg(K-Clique on N vertices) >= min(K - 1, N/2)": ERROR. Counterexample K = N (AND of all edges,
  degree 1; N = 3..6 checked by enumeration of all graphs). The gadget needs 2(K - 1) <= N. Corrected to
  min(K - 1, N - K + 1) by adding m = 2K - N - 2 universal vertices when K - 1 > N/2 (proof in the revision; exhaustive
  check for all 2 <= K <= N <= 9, 178 instances, 0 mismatches).
- Upper bounds: (i) OK. (ii) arithmetic OK; the Klivans-Servedio bound O(n^(1/3) log s) is quoted, not checked.
- Summary "for K = Theta(N): Omega(N) <= thrdeg <= O(N^(5/3))": the lower bound needs N - K = Omega(N) as well.
- Open problem paragraph: plan, no claim.

### Tests

    cd audits/scripts && python3 audit_r1108_thrdeg_clique.py      (under 5 s)
    1. walk gadget, L = 1..9, all inputs: mismatches = 0
    2. N = 3..6: N-Clique is sign-represented by the degree-1 polynomial sum(e) - C(N,2) + 1/2: True
    3. parity_L from K-Clique on N vertices with L = min(K-1, N-K+1), all 2 <= K <= N <= 9: 178 instances, mismatches = 0

### For a later pass

Later rounds of item 47 in this file. The true threshold degree for K close to N (for example K = N - 1) is not
determined by these bounds.
