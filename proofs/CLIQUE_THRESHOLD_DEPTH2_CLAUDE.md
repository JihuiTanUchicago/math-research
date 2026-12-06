# Clique against depth-two threshold circuits by projection (queue item 45, from round 1094)

Route link. Depth-two linear threshold circuits (LTF o LTF) are the smallest model where superpolynomial lower bounds for
an explicit function are open; the open-goat/pequalnp-proofs CircuitLowerBounds fronts (L297-L299, RegularParity,
RegularClique, CliqueInnerProduct; recheck of round 1094) attack k-Clique on regular graphs in restricted depth-two
threshold models by projecting parity / inner product into Clique. Their gate bound for arbitrary-top LTF o LTF (L298)
is 2^(m-1) <= b * C(m-1, (m-1)/2), i.e. b = Omega(sqrt m) gates for n = 4m + 1 vertices. This file transfers the
Kane-Williams gate and wire lower bounds for Andreev's function to Clique and shows the projection route is then
saturated.

## 1. Projection of Andreev's function into Clique (Lemma 1)

Andreev's function: n = 2^k + kL inputs, x in {0,1}^(2^k), a = (a_1, ..., a_k), a_i in {0,1}^L,
A(x, a) = x_b with b = (par(a_1), ..., par(a_k)).
Graph G(x, a): vertex classes, each an independent set: the address class {u_b : b in {0,1}^k}; for each block i and
layer j = 0..L a class {v(i,j,s)} (s in {0,1}; layer 0 only s = 0). Edges between different classes:
v(i,j,s) - v(i,j+1,t) present iff t = s xor a_{i,j+1} (the literal a_{i,j+1} or its negation);
u_b - v(i,L,s) present iff s = b_i (constant); u_b - v(0,0,0) is the literal x_b; every other pair across classes is
present (constant 1). With K = 1 + k(L + 1) classes, G has a K-clique iff A(x, a) = 1.
Proof. A K-clique has exactly one vertex in each class. The consecutive-layer edges force the chosen states of block i to
be the prefix parities of a_i, so v(i,L,s) has s = par(a_i); the address vertex u_b must match all of them, so
b = (par(a_i))_i, and the edge to v(0,0,0) requires x_b = 1. Conversely these choices form a clique. QED.
Size: N = 2^k + k(2L + 1) vertices; with 2^k = kL = n/2 this is N = 3n/2 + k. Every edge variable is a literal or a
constant (a projection). Checked exhaustively for (k, L) = (1,1), (1,2), (2,1), (2,2): 0 mismatches
(experiments/s31/r1094_andreev_clique.py, r1094_out.txt).

## 2. Transfer (Theorem, registered as R241)

Kane-Williams (STOC 2016; arXiv 1511.07860, statement read from the abstract): Andreev's function on n inputs is not
computed (even on a 1/2 + eps fraction of inputs) by LTF o LTF circuits with o(eps^3 n^(3/2) / log^3 n) gates or
o(eps^3 n^(5/2) / log^(7/2) n) wires. LTF o LTF is closed under projections: substituting a literal 1 - x or a constant
into a threshold gate gives a threshold gate; gates do not increase; wires do not increase (parallel wires to one
variable merge, constants disappear). Hence, with Lemma 1:
Every LTF o LTF circuit deciding K-Clique on N-vertex graphs, K = K(N) ~ N/3 (the K of Lemma 1), has
Omega(N^(3/2) / log^3 N) gates and Omega(N^(5/2) / log^(7/2) N) wires. In terms of the M = C(N, 2) input bits the wire
bound is Omega(M^(5/4) / polylog M), superlinear in the input length.
(Worst case only: the uniform distribution on inputs of A does not map to the uniform distribution on graphs.)

## 3. Ceiling of the projection route (Lemma 2)

If g is a projection of K-Clique on N vertices, then g has a DNF and a CNF with at most C(N, K) <= 2^N terms (substitute
into the clique DNF, OR over K-sets of AND of C(K,2) edge literals, and into its dual CNF). Andreev's function restricted
to x = e_b has every minterm of full width in the a-variables, so any DNF of it has >= 2^(k(L-1)) terms; hence a projection
of A into Clique needs N >= kL - k = n/2 - k. So Lemma 1 is optimal up to a factor 3 + o(1), and the Kane-Williams
transfer cannot give more than N^(3/2) gates for Clique. Likewise parity_m or IP_m need N >= m - 1, so the pequalnp
constructions (N = 4m + 1, 32m + 1) are within a constant factor of optimal, and the top-weight bounds of L299-type are
tight up to the constant in the exponent: K-Clique itself has an OR o AND (hence MAJ o LTF with top weights 1) circuit of
top weight C(N, K) <= 2^N.

Bearing on P vs NP: direct but weak: an explicit NP-complete problem with superlinear wire lower bounds against LTF o LTF;
the projection route is now saturated at N^(3/2) gates. Novelty: the transfer is a short corollary of Kane-Williams; a
literature statement for Clique was not found in round 1094 (web search only).

## 4. Round 1095: the signed 2-lift does not regularise the gadget (negative computation)

Construction tested (experiments/s31/r1095_regular.py, output r1095_out.txt): H on V x {0,1} plus a vertex z; a pair {p,q}
with label l becomes p0q0 = p1q1 = l, p0q1 = p1q0 = not l (each endpoint gains exactly one edge whatever l is); a perfect
matching of constant-0 pairs gets the pattern {p1q1, p0q1, p1q0}; twins non-adjacent; z adjacent to all p0. Then H is
regular of degree (|H| - 1)/2 with exactly half of all pairs as edges for every input (0 degree violations), and the cliques
through z are the cliques of G plus z. But cliques avoiding z are pairs (C0, C1) of cliques of G with no G-edge between
them (signs 0 and 1), and these reach omega(G) + 1 without a K-clique: for (k, L) = (1, 1), A = 0 gives omega(H) = 4 = K + 1
(4 of 8 inputs wrong); for (1, 2) omega(H) = 5 = K + 1 for every input (8 of 16 wrong); for (2, 1), (2, 2) the constant-0
pairs have no perfect matching. The non-edges inside the vertex classes and the literal non-edges of the parity walks are
exactly what lets C0 and C1 coexist.
Consequence for the plan: a regular version needs either a gadget in which non-adjacent pairs never extend to two disjoint
large cliques (e.g. classes replaced by co-cliques of size 2 whose two vertices are twins with identical neighbourhoods,
so C1 is forced into the classes of C0), or a weighted z side (a clique Z of size t adjacent to all p0, with the p1 side
compensated by a second matching), so that cliques through Z beat (C0, C1) cliques by t - 1. Next round tests the second.

## 5. Round 1096: regular version (R242)

Construction (experiments/s31/r1096_weightedZ.py, output r1096_out.txt). Let G = G(x, a) be the Lemma 1 graph on V,
|V| = N0 (pad with isolated dummy vertices so that N0 is even), t = N0, s = 2. H has vertex set
V x {0,1}  u  Z  u  Z'  u  {w},   |Z| = |Z'| = t,   N = 4 N0 + 1:
- signed lift: for p != q, p0q0 and p1q1 are edges iff pq is an edge of G; p0q1 and p1q0 iff pq is not; twins non-adjacent;
- w adjacent to every p0 and p1; Z adjacent to all p0; Z' adjacent to all p1;
- Z and Z' are each a perfect matching of edges (disjoint K_2's); between Z and Z' a (t - 1)-regular bipartite circulant.
Degrees: p_a: (N0 - 1) + 1 (w) + t = 2 N0; w: 2 N0; z: N0 + 1 + (t - 1) = 2 N0. So H is (N - 1)/2-regular and has exactly
half of all pairs as edges, for every input; every edge is a literal or a constant (projection).
Claim: omega(H) >= K + 2 iff A(x, a) = 1, provided K >= 8 (K = 1 + k(L + 1)).
Proof. Cliques meeting Z: they avoid Z' and w and all p1 (z is adjacent to none of them... z is adjacent to some of Z';
a clique with z and z' contains no vertex of V x {0,1}, and has size <= 4 since Z, Z' have clique number 2), so they are
(a clique of Z, size <= 2) u {p0 : p in S} with S a clique of G: size <= omega(G) + 2, and = K + 2 when A = 1. Same for Z'
(all signs 1). Cliques avoiding Z u Z': {w} plus signed vertices p_{a_p}; adjacency p_a ~ q_b iff [pq in G] = [a = b], so the
set is C0 u C1 with C0, C1 cliques of G and no G-edge between them. In G (Lemma 1), a vertex v(i,j,s) is non-adjacent
across classes only to layers (i, j +- 1) and, for j = L or (i,j) = (0,0), to address vertices; so if C1 contains a
v-vertex then C0 lies in at most 4 classes, |C0| <= 4, and symmetrically; if one side contains only address vertices it is
a single vertex (the address class is independent); isolated dummies only pair with a single vertex. Hence
|C0| + |C1| <= max(8, omega(G) + 1) and these cliques have size <= max(9, omega(G) + 2). When A = 0, omega(G) <= K - 1, so
every clique has size <= max(K + 1, 9, 4) < K + 2 for K >= 8. QED.
Check: exhaustive for (k, L) = (1, 3), (2, 1), (2, 2) (here also K < 8): omega(H) = K + 1 when A = 0 and K + 2 when A = 1
for every input, 0 degree violations (s = 2 rows of r1096_out.txt; the script prints the threshold K + s + 1, the
separating value is K + s).
Consequence (R242): the bounds of R241 (Omega(N^(3/2)/log^3 N) gates, Omega(N^(5/2)/log^(7/2) N) wires for LTF o LTF)
hold already for K-Clique on N-vertex (N - 1)/2-regular graphs with exactly half the edges (the input promise of the
pequalnp CircuitLowerBounds fronts L297-L299), with N = 4 N0 + 1 = 6n + O(log n), K ~ N/12.
