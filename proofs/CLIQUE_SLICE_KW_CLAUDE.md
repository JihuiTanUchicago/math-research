# The equal-weight KW game of CLIQUE slices (queue item 53)

## 1. Setting (round 1131)
For m, k, e let X = graphs on [m] with e edges containing a k-clique, Y = k-free graphs with e edges, and
KWS(m, k, e): Alice gets x in X, Bob y in Y, they output an edge in x \ y. By Lemma LW1 (proofs/SLICE_FUNCTIONS_CLAUDE.md
Section 5) the formula depth (and monotone formula depth) of the e-slice of CLIQUE_k equals CC(KWS(m, k, e)) up to
O(log^2 n), n = C(m,2); by Lemma CS the interesting range is C(k,2) + omega(k) <= e < t(m, k-1).

## 2. Computation: fooling sets (round 1131)
experiments/s35/r1131_kwfool.py, output r1131_out.txt (greedy search; a pair set is accepted when the crossed pairs
have no common valid answer, a sufficient fooling condition):
| m | k | e | n | |X| | |Y| | fooling set found | depth bound |
| 5 | 3 | 4 | 10 | 70 | 140 | 7 | >= 3 |
| 5 | 3 | 5 | 10 | 180 | 72 | 8 | >= 3 |
| 6 | 3 | 6 | 15 | 3445 | 1560 (sampled 600 x 600) | 7 | >= 3 |
| 6 | 3 | 7 | 15 | 5775 | 660 (sampled 600 x 600) | 7 | >= 3 |
The fooling sets stay at about n^(0.8) or below and give only about log2 n, the trivial bound for a function of n
variables. Calibration: fooling sets for KW relations are known to be weak (they cannot exceed the number of answers
squared in this form); stronger measures are needed (rank / Karchmer-Kushilevitz-Nisan LP, information complexity).
Bearing: calibration only.

## 3. Round 1132: swap-Khrapchenko bound for slices (Lemma SK) and its cap

Lemma SK. Let f be any function, w a weight, A subset of f^(-1)(1), B subset of f^(-1)(0), both on weight w, and S the
set of pairs (x, y) in A x B with y = x - e_i + e_j (one 1 moved). Then the De Morgan formula size of f satisfies
  L(f) >= |S|^2 / (|A| |B| w (n - w)).
Proof. Khrapchenko's measure mu(A', B') = |S n (A' x B')|^2 / (|A'| |B'|) is subadditive under splitting A' or B'
(Cauchy-Schwarz), so the number of leaves of a KW protocol is >= mu(A, B) / max over leaves of mu(leaf). A leaf is
labelled by a literal, i.e. a coordinate i and a direction; every S-pair in it differs from its partner exactly in two
coordinates, so the leaf coordinate is one of them and, given x and i, the partner y is determined by the second
coordinate j: at most n - w choices (x_j = 0); given y and i, at most w choices. Hence |S_leaf| <= |A'|(n - w) and
|S_leaf| <= |B'| w, so mu(leaf) <= w (n - w). []
Cap. Since |S| <= |A| w (n - w) and |S| <= |B| w (n - w), the bound never exceeds w (n - w) <= n^2/4: it gives at most
formula size n^2/4 and depth 2 log2 n, below Hastad's (3 - o(1)) log2 n. Khrapchenko-type measures cannot reach the
target of item 53 (they are quadratically bounded in general; this is the slice instance of that limit).
Computation (experiments/s35/r1132_khrap.py, output r1132_out.txt), full A, B and the one-clique restriction A1:
m = 5, k = 3, e = 4, 5: bounds 4.42, 4.01 (n = 10); m = 6, k = 3, e = 5..8: 6.55, 6.22, 3.35, 0.72 (A1: 6.65, 6.60, 4.05,
0.77); m = 6, k = 4, e = 8..11: 2.62, 5.42, 7.14, 4.58 (n = 15). All below n, far below the cap e(n - e).
Literature (web search): KRW-type composition theorems with lifted inner functions cover s-t connectivity, clique and
generation as inner functions (de Rezende-Meir-Nordstrom-Pitassi-Robere line, "KRW composition theorems via lifting");
formula-depth frontier (3 - o(1)) log n (Hastad, Tal); Chukhin-Kulikov-Mihajlin (STACS 2025) reach 3 log n via
Khrapchenko for strong compositions. Bearing: calibration (the measure is capped).

## 4. Round 1133: CLIQUE slices are complete for NP/poly under weight-preserving literal projections (R261)

Lemma EMB. Let F: {0,1}^N -> {0,1} and let Psi(z, w) be a CNF with s clauses of width <= 3 such that F(z) = 1 iff
Psi(z, .) is satisfiable. Then there are m <= 3s + 2N + 1 vertices... precisely m = 1 + (number of literal occurrences
after balancing) <= 1 + 3s + 4N, k = s' + 1 (s' = s + N balancing clauses), an edge count e, and a map sending every edge
of K_m to a constant or to a literal of z, such that for every z the image graph G(z) has exactly e edges and
CLIQUE_k(G(z)) = F(z). Consequently the e-slice of CLIQUE_k on m vertices contains F as a literal projection:
  depth(F) <= depth(CLIQUE_k^[e]), L(F) <= L(CLIQUE_k^[e]), C(F) <= C(CLIQUE_k^[e]) (De Morgan formulas / circuits),
and the KW game of F is a sub-game of KWS(m, k, e) (via G(.)).
Construction. Balance: for each i add the tautological clause (z_i OR NOT z_i) as often as needed so that z_i and NOT z_i
have the same number o_i of occurrences (at most N extra clauses after merging into one clause per variable with
repeated literals counted; simplest: add, for each i, |occ(z_i) - occ(NOT z_i)| copies of the 2-literal clause, which
keeps width <= 3 and satisfiability unchanged since such a clause is always satisfied). Vertices: a special vertex u,
and one vertex (c, l) per clause c and literal occurrence l in c. Edges: (c, l) -- (c', l') for c != c' gets the
constant 1 unless l, l' are complementary (constant 0); vertices of the same clause: constant 0; u -- (c, l): the literal
l if l is a z-literal, constant 1 if l is a w-literal. Weight: the variable edges are exactly the u-edges of z-literal
vertices, o_i of them labelled z_i and o_i labelled NOT z_i, so |G(z)| = const + sum_i o_i = e for every z. Correctness:
G(z) is (s' + 1)-partite (parts: u and the clauses), so a k-clique (k = s' + 1) contains u and one vertex per clause;
its z-literal vertices must have their u-edge present, i.e. be true literals; its literals are pairwise
non-complementary; so a k-clique exists iff one can choose a true-or-w literal in every clause without complementary
pairs, i.e. iff Psi(z, .) is satisfiable (assign the chosen w-literals true, the rest arbitrarily). []
Range. G(z) is k-partite; when F(z) = 0 it is k-free, so e <= t(m, k - 1) (Turan); e >= C(k,2) + omega(k) holds since every
vertex has degree Omega(m) in the clause-compatibility graph; so the e-slice used is in the middle range of Lemma CS
whenever F is not constant.
Consequences. (i) Every F in NP/poly with verifier CNFs of size s is a weight-preserving literal projection of a middle
CLIQUE slice on O(s + N) vertices; so a formula-depth lower bound for any NP function (e.g. a KRW-type composition
f o g with f, g in NP) transfers to CLIQUE slices, and an omega(log n) bound for CLIQUE slices is equivalent to NP not in
NC1 (the converse being trivial). (ii) By LW1, the monotone formula depth of these slices is the general depth up to
O(log^2 n). (iii) Item 53 therefore carries no slice-specific leverage: its target is exactly the general NP-vs-NC1
problem, with CLIQUE slices as complete instances (a weight-preserving form of the Skyum-Valiant projection
completeness of CLIQUE). Bearing: direct (reduction); closes the route as a separate approach (to be closed in round 1134).
