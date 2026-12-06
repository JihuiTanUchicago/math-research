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
N >= 4 m^2 L and thrdeg(F) <= mL <= N/(4m): worse than parity alone.
[Auditor note, run 60: the CNF half of R241 Lemma 2 is false (the minimum CNF of K-Clique has one clause per maximal
K-clique-free graph: 7 > C(4,3) for N = 4, K = 3, and more than 2^N from N = 6 on). So 'N >= (L - 1) C_0(g)' and
'N >= 4 m^2 L' are not justified. The conclusion of the paragraph survives by the DNF half alone: thrdeg(g o parity_L)
<= L C_1(g) and N >= (L - 1) C_1(g), hence thrdeg <= 2N. See 'Auditor revision, run 60' at the end.] In general, edge storage (R244) helps truth tables but
not parity parts, and the parity parts carry the threshold degree in these compositions; an N^(1+delta) lower bound would
need a function whose threshold degree is not produced by a parity part, with DNF and CNF of size 2^N on N^2 variables.

## 3. Round 1110: known high-threshold-degree families do not project into Clique beyond N; item 47 closed

Constraint (R241 Lemma 2 plus input count): a projection of g into K-Clique on N vertices needs log(DNF(g)) <= N,
log(CNF(g)) <= N and #variables(g) <= C(N,2) + N.
[Auditor note, run 60: 'log(CNF(g)) <= N' is false; the correct constraint is min(DNF(g), DNF(not g)) <= C(N,K) and
#variables(g) <= C(N,2). See 'Auditor revision, run 60' at the end.]
 Known families (search snippets: Minsky-Papert; Sherstov 2014,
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

## Auditor revision, run 60 (2026-12-06, second AI audit)

Scope: Sections 2 and 3 (rounds 1109, 1110). Details and tests: audits/AUDIT_CLIQUE_THRESHOLD_DEGREE_CLAUDE.md, Pass 2;
script audits/scripts/audit_r1109_r1113_thrdeg_sat.py (modes cnf, lp). Two bracketed notes inserted above; no original
text removed.

1. ERROR in the constraint used by Sections 2 and 3 (inherited from R241 Lemma 2, which the auditor wrongly accepted in
   run 58): "a projection of g into K-Clique on N vertices needs log CNF(g) <= N". K-Clique is monotone, and a clause
   of any CNF of a monotone function is falsified by at most one maximal zero (if x and y are distinct maximal zeros in
   the falsifying subcube of a clause, so is x or y, which is a one). So the minimum CNF size of K-Clique_N is the
   number of maximal K-clique-free graphs on N labelled vertices: 7, 27, 211, 1743 for K = 3 and N = 4, 5, 6, 7
   (C(N,3) = 4, 10, 20, 35; 2^N = 16, 32, 64, 128), and 25, 162 for K = 4 and N = 5, 6. Counterexample to the lemma:
   g = 3-Clique on 4 vertices (identity projection) has no CNF with fewer than 7 clauses. For large N the number is at
   least 2^(N^2/8) (N divisible by 4: a perfect matching on N/2 vertices X, an independent set Y of N/2 vertices, each y
   joined to exactly one endpoint of every matching edge; these 2^(N^2/8) graphs are triangle-free and have pairwise
   different maximal triangle-free extensions, because an extension can never join y to the other endpoint; checked for
   N = 8). So no bound of the form 2^(O(N)) on the CNF size of a projection of Clique holds.
   Correct constraint: if g is a projection of K-Clique_N then DNF(g) <= C(N,K) and g has at most C(N,2) variables;
   since thrdeg(g) = thrdeg(not g), a lower bound for Clique can equally use a projection of not g, so the constraint on
   a candidate family is min(DNF(g), DNF(not g)) <= C(N,K) <= 2^N, with at most C(N,2) variables.
2. Section 2, composition ceiling: the conclusion is true, with this proof replacing the CNF count.
   Lemma C (auditor). Let C_1(g) be the 1-certificate complexity of g and F = g o parity_L. Then
   (a) thrdeg(F) <= L thrdeg(g) <= L C_1(g), and (b) every DNF of F has at least 2^((L-1) C_1(g)) terms.
   Hence if F is a projection of K-Clique_N then (L - 1) C_1(g) <= N and thrdeg(F) <= L N/(L - 1) <= 2N for L >= 2.
   (If not F is the projection, the same holds with C_0(g).)
   Proof. (a) g is an OR of conjunctions of width <= C_1(g), so (sum of the term indicators) - 1/2 sign-represents g in
   degree C_1(g); substituting block parities (monomials of degree L in +-1 variables) multiplies the degree by at most L.
   (b) Take a 1-input z of g all of whose certificates have size >= C_1(g); it has 2^((L-1)n) preimages. Let t be a term
   of a DNF of F covering one of them, and B the set of blocks all of whose L variables t fixes. On the subcube of t the
   parities of the blocks outside B take all values, so B is a certificate for z and |B| >= C_1(g). Then t covers at most
   2^((L-1)(n - C_1(g))) preimages of z. QED
   The sentence about the Minsky-Papert function (N >= 4 m^2 L, thrdeg <= N/(4m), "worse than parity alone") rests on
   the CNF count and is not established; what is established is thrdeg <= 2N for this composition.
3. Section 3 and F140: the bullets on parity, Minsky-Papert (DNF and number of variables) and XOR compositions use only
   the DNF half and the variable count: no gap found. The last bullet (Sherstov; Sherstov-Wu) rests on DNF sizes "read
   from snippets": NOT verified, and nothing in this file proves it. The conclusion "a better bound would need a family
   with threshold degree larger than the logarithm of its DNF and CNF sizes, an open-looking question" is wrong as
   phrased: the CNF size is not constrained, and functions with threshold degree far above log min(DNF, CNF) are
   classical (Minsky-Papert: CNF with m clauses, threshold degree m). The correct requirement is: a function on
   n <= C(N,2) variables with a DNF (or CNF) of at most 2^N terms and threshold degree N^(1+delta), that is, threshold
   degree n^(1/2+delta') at DNF size 2^(sqrt n). Klivans-Servedio allows up to n^(5/6) there. Whether such functions
   exist is not settled by this file; item 47 is closed on a weaker basis than F140 states.
4. Section 2, LP data: reproduced by an independent LP over S_N-invariant polynomials (2 s in total): thrdeg = 3 for
   (N, K) = (4,3), (5,3), (5,4), (6,3), with exact certificates (degree 2 excluded by an exact rational Farkas
   certificate, degree 3 sign representation verified in exact arithmetic). Auditor data for the two unfinished cases:
   thrdeg(4-Clique on 6 vertices) = 3 and thrdeg(5-Clique on 6 vertices) = 3 (same certificates). Hand proof of
   thrdeg(3-Clique_N) >= 3 for N >= 4: an invariant polynomial of degree <= 2 is a combination of 1, #edges, #paths of
   length 2, #pairs of disjoint edges; the star K_{1,3} and the triangle (plus isolated vertices) agree on all four.
