# Threshold degree of Clique (queue item 47, from round 1108)

Route link. The threshold degree (sign degree) of a Boolean function is the least degree of a real polynomial whose sign
equals the function; lower bounds on it give lower bounds for LTF o AND circuits (threshold of conjunctions: a degree-d
lower bound forbids any such circuit with bottom fan-in < d), for perceptrons, and, through pattern-matrix methods, for
PP / unbounded-error communication and depth-two threshold circuits with small bottom weights. Depth-two and depth-three
threshold circuits for Clique were pursued in items 45-46 (R241-R251) and reached the limits F138, F139; threshold degree
is a different measure in the same family where the exponent for Clique is not known (web search, round 1108: no
statement found for the threshold degree of K-Clique).

## 1. Round 1108: first bounds (R252)

Lower bound. parity_L is a projection of (L+1)-Clique on 2L vertices (walk gadget: classes {v(0,0)}, {v(j,0), v(j,1)} for
1 <= j < L, {v(L,1)}; consecutive layers joined by the literal [t = s xor a_j], all other cross-class pairs constant 1).
Check: exhaustive for L = 1..10 (experiments/s31/r1108_parity_clique.py, r1108_out.txt: 0 mismatches). Substituting
literals and constants does not increase the degree of a sign-representing polynomial, and parity_L has threshold degree
L (Minsky-Papert). Padding with isolated vertices: for every N >= 2L, thrdeg((L+1)-Clique on N vertices) >= L. In
particular thrdeg(K-Clique on N vertices) >= min(K - 1, N/2).
[Auditor note, run 59: the last sentence is false for K > N/2 + 1 (K = N: N-Clique is the AND of all edges, threshold
degree 1). Correct: thrdeg(K-Clique on N vertices) >= min(K - 1, N - K + 1). See 'Auditor revision' at the end.]

Upper bounds. (i) K-Clique is an OR of C(N,K) conjunctions of width C(K,2), so sum of the term indicators minus 1/2 is a
sign representation of degree C(K,2). (ii) Klivans-Servedio: every s-term DNF on n variables has threshold degree
O(n^(1/3) log s); with n = C(N,2), s = C(N,K) <= 2^N: thrdeg(K-Clique) = O(N^(5/3)).
So for K = Theta(N):  Omega(N) <= thrdeg(K-Clique on N vertices) <= O(N^(5/3)).
[Auditor note, run 59: the lower bound needs K = Omega(N) and N - K = Omega(N).]

Open (C1108): close the gap. A lower bound beyond N needs a function with threshold degree >> N whose DNF and CNF have
<= 2^N terms (R241 Lemma 2), e.g. compositions such as OR_a o AND_b o parity-type functions stored on edges (the edge
storage of R244 lets truth tables have N^2 bits); the Klivans-Servedio bound shows the exponent cannot exceed 5/3.
Bearing on P vs NP: indirect (threshold degree is a lower-bound measure for weak threshold models); calibration of the
Clique function in that measure.

## Auditor revision (2026-12-06, second AI audit, run 59)

Scope: the whole file as of round 1108 (29 lines; R252). Details and tests: audits/AUDIT_CLIQUE_THRESHOLD_DEGREE_CLAUDE.md;
script audits/scripts/audit_r1108_thrdeg_clique.py. Two bracketed notes inserted above; no original text removed.

1. ERROR in the sentence "In particular thrdeg(K-Clique on N vertices) >= min(K - 1, N/2)". Counterexample: K = N. Then
   K-Clique is the AND of the C(N,2) edge variables, sign-represented by sum_e y_e - C(N,2) + 1/2, so its threshold degree
   is 1, while min(N - 1, N/2) = N/2 (checked for N = 3..6). The statement proved just before it ("for every N >= 2L,
   thrdeg((L+1)-Clique on N vertices) >= L") is correct, but it only covers K - 1 <= N/2.
   Corrected statement, with proof: thrdeg(K-Clique on N vertices) >= min(K - 1, N - K + 1) for 2 <= K <= N.
   Proof. Put L = min(K - 1, N - K + 1) and m = K - 1 - L >= 0. Take the walk gadget on 2L vertices, m further vertices
   adjacent to everything (constant 1), and N - m - 2L isolated vertices (constant 0); N - m - 2L >= 0 in both cases
   (L = K - 1: N >= 2K - 2; L = N - K + 1: m = 2K - N - 2 and N - m - 2L = 0). The graph has a K-clique iff the gadget has
   an (L+1)-clique iff parity_L = 1. So parity_L is a projection of K-Clique on N vertices. QED (verified exhaustively
   for all 2 <= K <= N <= 9).
   Consequence for the summary line: Omega(N) <= thrdeg holds when both K and N - K are Omega(N), not for all
   K = Theta(N). The registry row R252 states the correct form ("(L+1)-Clique on N vertices, N >= 2L") but its
   "Hence ... for K = Theta(N)" needs the same proviso.
2. Rest of the file: no gap found. Walk gadget: 2L vertices, L + 1 independent classes, a clique of size L + 1 is a
   transversal and follows the prefix parities to the single end vertex of state 1; reproduced independently for
   L = 1..9. Substitution of literals and constants does not raise the degree of a sign-representing polynomial and keeps
   it non-zero on the cube. Upper bound (i): sum of the C(N,K) term indicators minus 1/2, degree C(K,2). Upper bound (ii):
   arithmetic n^(1/3) log s = O(N^(2/3) * N) correct. NOT checked: the Klivans-Servedio theorem and Minsky-Papert as quoted
   (standard statements), and the literature search.

## 2. Round 1109: exact values for small N (LP) and composition ceiling

Exact threshold degrees by LP feasibility over multilinear polynomials of degree <= d in +-1 variables
(experiments/s31/r1109_thrdeg_lp.py, r1109_out.txt): 3-Clique on N = 4, 5, 6 vertices: 3 (= C(3,2)); 4-Clique on 5
vertices: 3 (< C(4,2) = 6). N = 6, K = 4, 5 did not finish in 530 s (32768 constraints).
So the trivial upper bound C(K,2) is attained for triangles but not for K = 4, N = 5; the lower bound min(K-1, N-K+1) (as corrected by audit run 59) = 2
is not attained in any computed case.

Composition ceiling (why the easy compositions do not beat N). For F = g o parity_L with g of threshold degree d, the
projection constraint of R241 Lemma 2 needs both DNF and CNF of F of size <= 2^N; a DNF (resp. CNF) of g with clauses of
width w produces terms of width wL with 2^((L-1)w) copies per term, so N >= (L - 1) * (minimal width of a DNF and a CNF of
g) >= (L - 1) * max(C_1(g), C_0(g)) (certificate complexities), while thrdeg(F) <= L * thrdeg(g) <= L * C_0(g) C_1(g)...
For the Minsky-Papert function (AND_m of OR_{4m^2}, thrdeg m) the CNF of g o parity has 2^(4 m^2 (L-1)) clauses, so
N >= 4 m^2 L and thrdeg(F) <= mL <= N/(4m): worse than parity alone. In general, edge storage (R244) helps truth tables but
not parity parts, and the parity parts carry the threshold degree in these compositions; an N^(1+delta) lower bound would
need a function whose threshold degree is not produced by a parity part, with DNF and CNF of size 2^N on N^2 variables.

## 3. Round 1110: known high-threshold-degree families do not project into Clique beyond N; item 47 closed

Constraint (R241 Lemma 2 plus input count): a projection of g into K-Clique on N vertices needs log(DNF(g)) <= N,
log(CNF(g)) <= N and #variables(g) <= C(N,2) + N. Known families (search snippets: Minsky-Papert; Sherstov 2014,
ECCC TR14-009; Sherstov-Wu 2019, ECCC TR19-003; O'Donnell-Servedio):
- parity_n: thrdeg n, DNF = CNF = 2^(n-1): projection needs N >= n, gives thrdeg >= N (R252, the current bound).
- Minsky-Papert AND_{n^(1/3)} OR_{n^(2/3)}: thrdeg Omega(n^(1/3)); CNF has n^(1/3) clauses, DNF has (n^(2/3))^(n^(1/3))
  terms, log DNF ~ (2/3) n^(1/3) log n; with n <= N^2 the projection gives at most thrdeg ~ N^(2/3) (and needs
  N >= n^(1/3) log n): below parity.
- XOR lemma compositions (O'Donnell-Servedio): thrdeg of f xor parity grows with the parity part, whose DNF/CNF cost is
  2^(length): the parity part is again limited by N (round 1109).
- Depth-k AND-OR formulas with thrdeg n^((k-1)/(2k-1)) (Sherstov) and AC0 circuits with thrdeg n^(1 - epsilon)
  (Sherstov-Wu): polynomial-size formulas or circuits whose DNF and CNF sizes are 2^(n^Omega(1)) with exponents that, as
  far as can be read from the snippets, are at least the threshold-degree exponent, so log DNF <= N forces
  thrdeg <= N^(1 + o(1)) or worse.
Conclusion: none of the known lower-bound families gives thrdeg(Clique) >= N^(1+delta) through a projection; a better
bound would need a new family with threshold degree larger than the logarithm of its DNF and CNF sizes, which is itself
an open-looking question (FAILED_APPROACHES F140). Item 47 closed with R252 (Omega(N) <= thrdeg <= O(N^(5/3))) and the LP
data of round 1109.
