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

## Pass 2: 2026-12-06 (run 60), Sections 2 and 3 (rounds 1109, 1110; F140)

Audited version: blob 45c7d47283 (commit 90782af), before the run 60 auditor revision. Sections 2 and 3 (36 lines) read
completely; FAILED_APPROACHES F140 and R241 Lemma 2 (proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md, Section 3) compared.
Verdict: second AI audit: one ERROR (the CNF constraint, inherited from R241 Lemma 2), the composition ceiling repaired
by a DNF-only argument (gap repaired); the closing argument of item 47 (F140) is weaker than stated (OPEN: see below).

### Findings

- ERROR. "A projection of g into K-Clique on N vertices needs log CNF(g) <= N" (Section 2 through R241 Lemma 2;
  Section 3 first line; F140). False. For a monotone function every clause of a CNF is falsified by at most one maximal
  zero (two maximal zeros x, y in one falsifying subcube would put x or y, a one, in it), so the minimum CNF size of
  K-Clique_N is the number of maximal K-clique-free graphs. Counts (mode cnf): K = 3: 7, 27, 211, 1743 for N = 4..7;
  K = 4: 25, 162 for N = 5, 6. Already 7 > C(4,3) = 4, and 211 > 2^6. Lower bound 2^(N^2/8) for 4 | N by the matching
  construction (proof in the proof file; injectivity checked for N = 8: 256 distinct maximal extensions).
  The auditor's own run 58 pass marked Lemma 2 "OK": that was wrong for the CNF half and is corrected in
  audits/AUDIT_CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md.
- Section 2, composition ceiling. As written it uses C_0(g) through the CNF count (not justified), and the chain
  "thrdeg(F) <= L thrdeg(g) <= L C_0(g) C_1(g)..." is left unfinished. Repaired: Lemma C in the proof file
  (thrdeg(g o parity_L) <= L C_1(g); DNF(g o parity_L) >= 2^((L-1) C_1(g)); hence thrdeg <= 2N for L >= 2 whenever
  g o parity_L or its negation is a projection of Clique_N). Each step checked by hand; (b) is a covering count.
  The Minsky-Papert sentence (N >= 4 m^2 L, "worse than parity alone") is not established.
- Section 2, LP data. Reproduced independently (mode lp, LP over invariant polynomials; rows = isomorphism classes of
  graphs, columns = numbers of copies of each graph with at most d edges). thrdeg = 3 for (4,3), (5,3), (5,4), (6,3):
  OK. New: (6,4) and (6,5) also 3. Exactness: degree 2 excluded by a rational Farkas certificate verified in exact
  arithmetic; degree 3 representation rationalised and verified exactly on all classes. Symmetrisation is legitimate
  because the function is S_N-invariant (averaging a sign representation over S_N keeps the sign).
- Section 3. Bullets parity, Minsky-Papert, XOR compositions: DNF half and variable count only: OK. '#variables <=
  C(N,2) + N': Clique has C(N,2) variables; the weaker bound is harmless. Last bullet (Sherstov; Sherstov-Wu): rests
  on DNF sizes "read from snippets"; NOT verified and not proved here. Conclusion sentence and F140: wrong as phrased
  (the CNF size is not constrained; Minsky-Papert has threshold degree m with an m-clause CNF). Correct open
  requirement: threshold degree N^(1+delta) for a function on <= C(N,2) variables with min(DNF, CNF) size <= 2^N.

### Tests

    python3 audits/scripts/audit_r1109_r1113_thrdeg_sat.py cnf     (1 s)
    N=4 K=3: maximal K-clique-free graphs (= min CNF size of K-Clique) = 7; C(N,K) = 4; 2^N = 16
    N=5 K=3: ... = 27; C(N,K) = 10; 2^N = 32
    N=6 K=3: ... = 211; C(N,K) = 20; 2^N = 64
    N=5 K=4: ... = 25; C(N,K) = 5; 2^N = 32
    N=6 K=4: ... = 162; C(N,K) = 15; 2^N = 64
    N=7 K=3: ... = 1743; C(N,K) = 35; 2^N = 128
    N=8 matching construction: 256 distinct maximal triangle-free extensions of 256 graphs (2^(N^2/8) = 256)

    python3 audits/scripts/audit_r1109_r1113_thrdeg_sat.py lp      (2 s; needs numpy and scipy, present in this container)
    N=4 K=3: thrdeg = 3   N=5 K=3: thrdeg = 3   N=5 K=4: thrdeg = 3
    N=6 K=3: thrdeg = 3   N=6 K=4: thrdeg = 3   N=6 K=5: thrdeg = 3
    (each: degree 1 and 2 infeasible with "exact Farkas certificate ... verified"; degree 3 "verified exactly: True")

### NOT checked

The quoted theorems (Klivans-Servedio, Minsky-Papert, O'Donnell-Servedio, Sherstov, Sherstov-Wu) and the DNF sizes of
the Sherstov families. experiments/s31/r1109_thrdeg_lp.py was not read (the values were recomputed independently).

### For a later pass

Whether a DNF with 2^(sqrt n) terms can have threshold degree n^(1/2+delta) (this decides whether the projection route
can beat N for Clique). The N = 7 values of thrdeg (1044 classes; the same script should do it).
