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
into the clique DNF, OR over K-sets of AND of C(K,2) edge literals, and into its dual CNF) [Auditor, 2026-12-06, run 60:
the CNF half is false, the dual CNF has one clause per maximal K-clique-free graph; only the DNF half holds and only it
is used below; see 'Auditor revision, run 60' at the end]. Andreev's function restricted
to x = e_b has every minterm of full width in the a-variables, so any DNF of it has >= 2^(k(L-1)) terms; hence a projection
of A into Clique needs N >= kL - k = n/2 - k. So Lemma 1 is optimal up to a factor 3 + o(1), and the Kane-Williams
transfer cannot give more than N^(3/2) gates for Clique [Auditor, 2026-12-06: true only for the balanced function
with 2^k = kL; see Auditor revision, note 1]. Likewise parity_m or IP_m need N >= m - 1, so the pequalnp
constructions (N = 4m + 1, 32m + 1) are within a constant factor of optimal, and the top-weight bounds of L299-type are
tight up to the constant in the exponent: K-Clique itself has an OR o AND (hence MAJ o LTF with top weights 1) circuit of
top weight C(N, K) <= 2^N.

Bearing on P vs NP: direct but weak: an explicit NP-complete problem with superlinear wire lower bounds against LTF o LTF;
the projection route is now saturated at N^(3/2) gates [Auditor, 2026-12-06: false as a general statement, refuted by
Sections 8, 9; see Auditor revision, note 1]. Novelty: the transfer is a short corollary of Kane-Williams; a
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

## 6. Round 1097: sign-rank transfer (R243)

Lemma 3 (edge-partitioned IP projection). IP_m(x, y) = sum_i x_i y_i mod 2 is a projection of K-Clique on N = 6m vertices,
K = 2m + 1, with every x-literal on an edge between a walk vertex v(i,s) and a middle vertex mid(i,s,c), every y-literal on
an edge between mid(i,s,c) and v(i+1,t), all other pairs constant. Classes: V_i = {v(i,s)} (V_0 = {v(0,0)},
V_m = {v(m,1)}), M_i = {mid(i,s,c) : s, c in {0,1}}. Edges: v(i,s) - mid(i,s',c) is [s' = s] AND [x_i = c] (a literal or
0); mid(i,s,c) - v(i+1,t) is [t = s] if c = 0 and [t = s xor y_i] if c = 1; other cross-class pairs 1; within classes 0.
A K-clique picks one vertex per class, i.e. a walk s_0 = 0, c_i = x_i, s_{i+1} = s_i xor c_i y_i ending at s_m = 1, i.e.
IP = 1. Each x_i and y_i labels at most 4 edges. Exhaustive check m = 1..4 (4, 16, 64, 256 inputs, 0 mismatches);
regularised with the R242 padding (N = 4 * 6m + 1 + O(1)): m = 2, 3 give omega = K + 1 for IP = 0 and K + 2 for IP = 1,
0 degree violations (experiments/s31/r1097_ip_clique.py, r1097_out.txt). The padding keeps the edge partition (lifted
edges carry the same variable; added edges are constants), each variable then labels at most 16 edges.

Lemma 4 (sign-rank of LTF o L^TF, standard). Let C be a circuit with top gate an arbitrary linear threshold gate over s
bottom threshold gates with integer weights of absolute value <= W on the variables x in {0,1}^m (Alice) and y in {0,1}^m
(Bob). Then the matrix [C(x, y)] has sign-rank <= s (2 m W + 1) + 1.
Proof. A bottom gate g = [a.x + b.y >= theta] equals sum over the at most 2mW + 1 values v of a.x of
[a.x = v][b.y >= theta - v], a sum of that many rank-one matrices; the top gate is the sign of sum_j c_j g_j - t J. QED.
Forster: the sign-rank of the IP_m matrix is at least 2^(m/2) (Hadamard matrix, operator norm 2^(m/2)).

Theorem (R243). Every circuit consisting of an arbitrary linear threshold gate on top of s linear threshold gates whose
weights are integers of absolute value <= W, deciding K-Clique on N-vertex graphs (K = (N + 3)/3), has
s >= (2^(N/12) - 1) / (8 N W + 1); under the regular half-density promise of R242 (N = 24m + O(1)) the same holds with
2^(N/48 - O(1)) / (O(N W)). Proof: substitute Lemma 3 (merged weights <= 4W, resp. 16W per variable), apply Lemma 4 and
Forster. So Clique needs exponential size in LTF o L^TF (FKLMSS model) as long as W = 2^(o(N)).
Limit of the method: Chattopadhyay-Mande (Weights at the bottom matter when the top is heavy, ECCC TR17-083) give a
function of sign-rank 2^(Omega(n^(1/4))) in LTF o LTF, so sign-rank cannot separate LTF o LTF; R243 does not touch C1094 (c).
Bearing on P vs NP: direct but in a model where IP already has exponential lower bounds; novelty corollary-level.

## 7. Plan for C1094 (c) (beyond the projection ceiling)

Lemma 2 of R241 shows any projection-based bound is at most the bound for a function g with DNF and CNF size 2^N, so
gate bounds beyond N^(3/2) need an argument on Clique itself [Auditor, 2026-12-06: does not follow; R245 is a
projection bound with N^(5/2) gates; see Auditor revision, note 1]. Candidate: the Kane-Williams method (random restriction
under which each LTF becomes, with good probability, a junta or a constant; then a counting/"fooling" step on the
restricted function). For Clique on N vertices with M = C(N,2) edge variables, the analogue would restrict all but a
random set of edges inside a planted structure so that the restricted function is an Andreev-like address function of
size M^(1 - o(1)) rather than N. Round 1098: write the restriction (which planted family keeps Clique hard on M^(1-o(1))
live edges?) and test the degree of the restricted function by computation on small N.

## 8. Round 1098: beating the projection ceiling with an unbalanced Andreev function (conditional, R244)

Why Lemma 2 of R241 does not block this. Lemma 2 bounds DNF/CNF size by 2^N; for Andreev-type functions the DNF size is
governed by the parity part (2^(k(L-1)) full-width terms per address), not by the truth-table size T. So the truth table
can be quadratically larger than N if it is stored on EDGES.

Lemma 5 (unbalanced Andreev projection). Let A_{k1,k2,L}(x, a) = x[b1][b2], b1 = (par(a_1), ..., par(a_k1)),
b2 = (par(a_{k1+1}), ..., par(a_k)), k = k1 + k2, truth table x of size T = 2^k. It is a projection of K-Clique,
K = 2 + k(L + 1), on N = 2^k1 + 2^k2 + k(2L + 1) - k vertices [Auditor, 2026-12-06: misprint, the construction has
N = 2^k1 + 2^k2 + k(2L + 1) vertices, as in the list N = 10, ..., 34 below; note 2]: two address classes U1 = {u1_b1}, U2 = {u2_b2}, the walk
classes of Lemma 1; u1_b1 - u2_b2 is the literal x[b1][b2]; u1_b1 - v(i,L,s) is [s = b1_i] for blocks i <= k1 and 1 otherwise
(symmetrically for U2); walk edges as in Lemma 1. With 2^k1 = 2^k2 = sqrt T and kL ~ sqrt T: T = Theta(N^2), parity part
kL = Theta(N), input length n' = T + kL = Theta(N^2). Checks (experiments/s31/r1098_unbalanced.py, r1098_out.txt):
exhaustive (k1,k2,L) = (1,1,1), (1,1,2), (2,1,1) (64, 256, 2048 inputs); random samples (2,2,1) 3000, (2,2,2) 2000,
(3,3,1) 600; 0 mismatches. N = 10, 14, 15, 20, 28, 34.

Structure of the Kane-Williams proof (from the arXiv abstract page, Section 5 overview, and Williams' 2016 talk slides;
full text not read): a random restriction R fixes the truth table x uniformly and all but one variable in each address
block; (KW-1) a size-s LTF o LTF circuit becomes one of expected size s * O(log n) / n^(1/2); (KW-2) the restricted
function is a uniformly random k-bit function, which needs Omega(2^k / k^2) gates. The factor n^(1/2) comes from
anti-concentration (Littlewood-Offord) over the ~ L fixed variables of a block, L = Theta(n / log n).

Hypothesis H_KW(T, L): (KW-1) holds for the unbalanced restriction with n^(1/2) replaced by L^(1/2) and log n by log T,
i.e. expected restricted size <= s * O(log T) / L^(1/2).

Conditional theorem (R244). Under H_KW, LTF o LTF circuits for A_{k1,k2,L} need Omega(T * L^(1/2) / polylog T) gates; with
Lemma 5 (T = Theta(N^2), L = Theta(N / log N)), every LTF o LTF circuit deciding K-Clique on N vertices (K = Theta(N))
needs Omega(N^(5/2) / polylog N) gates, i.e. Omega(M^(5/4) / polylog M) in the M = C(N,2) edge variables: a super-linear
GATE bound for Clique, beyond the N^(3/2) ceiling of all balanced projections (R241 Lemma 2).
Proof. Combine (KW-1) under H_KW and (KW-2): s * O(log T)/L^(1/2) >= Omega(T / log^2 T). Projection closure as in R241. QED.
Status of H_KW: plausible (the anti-concentration in KW-1 is per block and does not use the balance T ~ kL), but the
restriction also fixes T truth-table bits, and gates reading many x-bits and few a-bits are handled in KW by a
case analysis that must be rechecked when the full text can be read. If H_KW holds, R244 becomes unconditional.
Bearing on P vs NP: direct; first route in this repository to a super-linear gate bound (in input length) for an
NP-complete problem in LTF o LTF.

## 9. Round 1099: H_KW proved (in the form needed); unconditional N^(5/2) gate bound for Clique (R245)

Setting. f = A_{k1,k2,L} (or any address function x[b(par(a_1), ..., par(a_k))] with truth table x of T = 2^k bits and k
blocks of length L). Restriction R: x uniform; in each block a uniformly random live position j_i; all other a-variables
uniform. The restricted function f_R(z) = x[b(z xor c)] (c = parities of the fixed parts) is a bijective relabelling of x,
so conditional on the a-part of R it is a uniformly random function {0,1}^k -> {0,1}.

Lemma A (one LTF). For every LTF g(x, a) = [w.x + v.a >= theta], Pr_R[g|R is not constant] <= 3 k (k + 1) / sqrt(L).
Proof. Let S be the contribution of the fixed variables and D = sum_i |v_{j_i}|, M = max_i |v_{j_i}|. g|R is non-constant
iff S lies in a fixed interval of length D <= kM (depending only on the live weights). If M = 0, g|R is constant. Else
write the event as a union over the block i attaining the maximum. On that piece, M = |v_{j_i}|, and block i contains at
least rank_i(j_i) - 1 fixed variables of weight >= M, where rank_i(j) = #{j' in block i : |v_{j'}| >= |v_j|}. Conditional
on the live set, the fixed variables are independent uniform bits; by the Erdos-Littlewood-Offord inequality (writing
bits as (1 + eps)/2), S hits a given interval of length < M with probability <= 1/sqrt(m) for m such variables, and an
interval of length kM is covered by k + 1 of them. Since j_i is uniform in its block, rank_i(j_i) dominates a uniform
variable on {1, ..., L}, and E[min(1, (k+1)/sqrt(rank - 1))] <= (k+1)(1/L)(1 + sum_{r<L} r^(-1/2)) <= 3(k+1)/sqrt(L).
Summing over the k blocks gives the bound. QED. (Gates with no a-weights, or whose weight lies on x only, are constant
after R; x-variables only add independent randomness, so no case analysis is needed.)

Lemma B (counting, KW-2). The number of functions {0,1}^k -> {0,1} computed by an LTF o LTF circuit whose top gate reads
S bottom gates (and possibly the k inputs) is at most 2^(S k^2) * 2^(k (S + k + 1) + 1) (at most 2^(k^2) LTFs on k
bits; a halfspace in R^(S+k) cuts the 2^k image points in at most 2 sum_{i <= S+k} C(2^k - 1, i) ways).

Theorem (R245). Every LTF o LTF circuit computing f = A_{k1,k2,L} has
  s >= sqrt(L) (T - 2(k+1)^2) / (6 k^2 (k+1)^2)
bottom gates. Proof. Let s' be the number of bottom gates of C|R that are not constant; E[s'] <= s * 3k(k+1)/sqrt(L) by
Lemma A. With probability >= 1/2, s' <= 2E[s'] =: S; C|R computes f_R exactly, and f_R is uniform given the a-part, so
1/2 <= 2^(S k^2 + k(S + k + 1) + 1 - T), i.e. S >= (T - 2(k+1)^2)/(k(k+1)). QED.
For balanced Andreev (T = n/2, kL = n/2) this reproduces a Kane-Williams-type bound n^(3/2)/log^(4.5) n (theirs has
log^3 n); for the unbalanced function it is new as far as we know.
Corollary (Clique). Take k1 = k2 = k/2, L = floor(sqrt(T)/k). Lemma 5 gives a projection into K-Clique on
N = 2 sqrt(T) + 2kL <= 4 sqrt(T) vertices, K = 2 + k(L + 1) ~ N/4, and LTF o LTF is closed under projections, so
  every LTF o LTF circuit deciding K-Clique on N-vertex graphs has Omega(N^(5/2) / log^(9/2) N) gates,
i.e. Omega(M^(5/4) / polylog M) in the M = C(N,2) input bits. R244 (ii) is thereby unconditional (H_KW holds in this
form). Numerical check of Lemma A (experiments/s31/r1099_lo.py, r1099_out.txt): Monte Carlo for gaussian, Cauchy,
geometric and x-heavy weights, k = 1, 2, 4, L = 16..1024: p * sqrt(L) / k^2 stays below 0.7 in all 48 cells.
Context: Chen-Tal-Wang (ECCC TR26-039, 2026) prove super-quadratic gate lower bounds for THR o THR for a function in a
much larger class (the abstract notes earlier bounds were sub-quadratic, for a hard function in E^NP); R245 is for the
NP-complete Clique, weaker exponent (M^(5/4)), elementary proof.
Bearing on P vs NP: direct: a super-linear (in input length) gate lower bound for an NP-complete problem against
depth-two threshold circuits with arbitrary weights.

## 10. Round 1100: re-derivation of R245 and a wire bound (R246)

Re-derivation of R245 (by this session, step by step; not an independent check: no subagent was launched because the
user has not asked for subagents; the independent check is left to an audit run).
- Lemma A. Given the live set J, the fixed bits are independent uniform; the non-constancy interval for S depends only
  on J, theta and the live weights; its length is D = sum_i |v_{j_i}| <= kM. Writing a 0/1 variable as (1 + eps)/2, the
  heavy weights become >= M/2 and Erdos gives Pr[S in an interval of length < M] <= C(m, floor(m/2)) 2^(-m) <= 1/sqrt(m)
  (m >= 1); k + 1 pieces of length kM/(k+1) < M cover the interval; lighter fixed variables are conditioned on (shift).
  The events {block i attains the maximum} depend on J only, so the union bound over i is legitimate; the sorted
  position p of j_i in block i is uniform on {1..L} and m >= p - 1; E[min(1, (k+1)/sqrt(p-1))] <= (1 + 2(k+1) sqrt L)/L
  <= 3(k+1)/sqrt L. OK.
- Lemma B. At most 2^(k^2) threshold functions on k bits; a top gate on S gate outputs and k inputs dichotomises the 2^k
  image points in at most 2 sum_{i <= S+k} C(2^k - 1, i) <= 2^(k(S+k)+1) ways. OK (the bound used was slightly weaker).
- Markov/uniformity. {s' <= S} implies f_R in F_S because C|R computes f_R; given the a-part of R, x -> f_R is a
  bijection onto all functions, so Pr[f_R in F_S] = |F_S| 2^(-T); hence |F_S| >= 2^(T-1). OK. The top gate reading
  fixed inputs only shifts its threshold. OK.
- Clique corollary. T = 2^k, k even, L = floor(sqrt(T)/k) >= 1: N = 2 sqrt T + 2kL <= 4 sqrt T, K = 2 + k(L+1);
  arbitrary N by padding with isolated vertices (constant-0 edges). OK.
No gap found in this pass.

Lemma A' (gate survival in terms of a-fan-in). With f_{g,i} the number of block-i a-variables with non-zero weight in g,
  Pr_R[g|R non-constant] <= sum_i 3(k+1) sqrt(f_{g,i}) / L.
Proof. As in Lemma A, but on the piece where block i attains the maximal live weight, the live variable j_i must lie in
the support of g in block i (otherwise all live weights vanish and g|R is constant); its position p among the f_{g,i}
support variables sorted by weight gives m >= p - 1 heavier fixed variables, and
(1/L) sum_{p <= f} min(1, (k+1)/sqrt(p-1)) <= (1 + 2(k+1) sqrt f)/L <= 3(k+1) sqrt(f)/L. QED.

Theorem (R246). Every LTF o LTF circuit with s bottom gates and W wires computing A_{k1,k2,L} satisfies
  sqrt(s W) >= L (T - 2(k+1)^2) / (6 k^(3/2) (k+1)^2),  in particular  W >= L (T - 2(k+1)^2) / (6 k^(3/2) (k+1)^2).
Proof. E[s'] <= (3(k+1)/L) sum_g sum_i sqrt(f_{g,i}) <= (3(k+1) sqrt(k)/L) sum_g sqrt(f_g) <= (3(k+1) sqrt(k)/L) sqrt(s W)
(Cauchy-Schwarz twice, f_g <= fan-in of g), and 2 E[s'] >= (T - 2(k+1)^2)/(k(k+1)) as in R245. W >= s gives the second form.
Corollary (Clique). With the parameters of the R245 corollary (T ~ N^2/16, L ~ N/(4k), k ~ 2 log N): every LTF o LTF
circuit deciding K-Clique on N vertices has Omega(N^3 / log^(9/2) N) wires, i.e. Omega(M^(3/2)/polylog M) in the
M = C(N,2) inputs; and gates s and wires W satisfy s W = Omega(N^6/polylog N).
Sanity: for balanced Andreev the same argument gives only n^2/polylog wires, below Kane-Williams' n^(5/2): their wire
argument is sharper; R246 is a weaker method applied to a better-shaped function.
Bearing on P vs NP: direct; super-quadratic-in-N, super-linear-in-input wire bound for Clique in LTF o LTF.

## 11. Round 1101: R245/R246 under the regular half-density promise (R247)

Construction: G = the Lemma 5 graph (address classes U1, U2, truth table on U1-U2 edges), padded with isolated dummy
vertices to N0 = 0 mod 3; H = the R242 padding with s = 3: signed lift of G, w adjacent to all lifted vertices, Z adjacent
to all p0 and Z' to all p1, Z and Z' each a disjoint union of triangles, a (t - 2)-regular bipartite circulant between
Z and Z' (t = N0). Every vertex has degree 2 N0 = (N - 1)/2, N = 4 N0 + 1, half of all pairs are edges, every edge is a
literal or a constant, and the edge supports of the variables are as in Lemma 5 (each truth-table bit on 4 lifted edges).
Claim: omega(H) >= K + 3 iff A = 1, for K >= 7.
Proof. Cliques meeting Z: a clique of Z (<= 3 vertices) plus p0 for p in a clique of G: <= omega(G) + 3, equal to K + 3
when A = 1; cliques meeting both Z and Z' contain no lifted vertex and have <= 6 < K + 3 vertices; same for Z'. Cliques
avoiding Z u Z': w plus C0 u C1 with C0, C1 cliques of G and no G-edge between them. Non-adjacent pairs across classes in
G are: consecutive walk layers, U1 (resp. U2) with mismatching end vertices of group-1 (resp. group-2) blocks, and U1-U2
pairs with x = 0. A walk vertex has non-neighbours in at most 3 other classes, so if C1 contains a walk vertex then C0 lies
in at most 4 classes, |C0| <= 4, and symmetrically. If C1 has no walk vertex, C1 lies in U1 u U2 (and dummies), so
|C1| <= 2 (one vertex per class; a dummy is isolated and only pairs with C0 = a clique plus nothing else on its side).
Hence |C0| + |C1| <= max(8, omega(G) + 2), and these cliques have size <= max(9, omega(G) + 3). When A = 0,
omega(G) <= K - 1, so every clique has <= max(K + 2, 9, 6) < K + 3 vertices for K >= 7. QED.
Check (experiments/s31/r1101_regular_unbalanced.py, r1101_out.txt): s = 3: (k1,k2,L) = (1,1,1) all 64 inputs,
(1,1,2) all 256, (2,1,1) 400 random, (2,2,1) 300 random: omega = K + 2 for A = 0 and K + 3 for A = 1 in every case,
0 degree violations (N = 49, 61, 61, 85); s = 2 on (1,1,2) also separates (not covered by the proof).
Consequence (R247): R245 and R246 hold for K'-Clique (K' = K + 3 ~ N/16) on N-vertex graphs that are (N-1)/2-regular
with exactly half the edges (the pequalnp promise): Omega(N^(5/2)/log^(9/2) N) gates and Omega(N^3/log^(9/2) N) wires in
LTF o LTF (N = 4 N0 + 1 = O(sqrt T)). Compare pequalnp L298 (same promise, arbitrary top over LTF): Omega(sqrt N) gates.

## Auditor revision (2026-12-06, second AI audit, run 58)

Scope: the whole file as of round 1100 (Sections 1 to 10; R241 to R246). Details, tests and outputs:
audits/AUDIT_CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md; script audits/scripts/audit_r1094_r1099_clique_ltf.py. No statement of
R241 (transfer), R242, R243, R244 (i), R245, R246 is changed. Four bracketed annotations were inserted above (Sections 3,
7, 8); the original text is kept.

1. ERROR in a remark (Sections 3 and 7, and the R241 registry row: "the projection route cannot exceed N^(3/2) gates").
   Lemma 2 itself is correct: a projection of g into K-Clique_N gives g a DNF and a CNF with at most C(N, K) terms, hence
   N >= kL - k for every Andreev-type function with k parity blocks of length L. This bounds the PARITY part kL by O(N);
   it does not bound the truth-table size T, and it gives no upper bound on any circuit size. So the correct conclusion is
   only: for the balanced function (2^k = kL) the transferred Kane-Williams bound cannot exceed order N^(3/2) gates. The
   sentences "the projection route is saturated at N^(3/2) gates" and "gate bounds beyond N^(3/2) need an argument on
   Clique itself" are false: R245 is obtained by a projection (Lemma 5) and gives N^(5/2)/polylog gates. Section 8 already
   says why Lemma 2 does not block the unbalanced function; the earlier sentences were not corrected at the time.
2. MINOR (Lemma 5, Sections 8 to 10). The vertex count is N = 2^k1 + 2^k2 + k(2L + 1) (each block has 2L + 1 walk
   vertices, as in Lemma 1), not "... - k"; correspondingly N = 2 sqrt(T) + 2kL + k <= 4 sqrt(T) + k in the Corollaries of
   Sections 9 and 10. The listed values N = 10, 14, 15, 20, 28, 34 and the script use the correct count. No effect on the
   asymptotic statements. In Lemma 1 the blocks are called a_1, ..., a_k but the edge carrying x_b goes to "v(0,0,0)":
   read "layer 0 of the first block".
3. GAP, repaired (R243, regular half-density part). Section 5 proves omega(H) >= K + 2 iff A = 1 only for the Lemma 1
   graph; for the Lemma 3 graph the file relies on the cases m = 2, 3 computed in round 1097. Complete argument, for
   every m >= 3: let G be the Lemma 3 graph (N0 = 6m, even, no dummies; K = 2m + 1) and H its Section 5 padding. As in
   Section 5, a clique meeting Z (or Z') has size <= max(4, omega(G) + 2), and a clique avoiding Z u Z' is contained in
   {w} u C0 u C1 with C0, C1 cliques of G on disjoint vertex sets and no G-edge between them. In G a vertex v(i,s) has
   non-neighbours only in V_i, M_(i-1), M_i and a vertex mid(i,s,c) only in M_i, V_i, V_(i+1): at most 3 classes. So if
   C1 is non-empty, C0 lies in at most 3 classes and |C0| <= 3 (classes are independent sets); symmetrically |C1| <= 3.
   Hence these cliques have size <= max(7, omega(G) + 1), and omega(H) <= max(7, omega(G) + 2). If IP = 0 then
   omega(G) <= K - 1 and omega(H) <= max(7, K + 1) < K + 2 as soon as K >= 6, i.e. m >= 3; if IP = 1, a K-clique of G at
   sign 0 with an edge of Z gives K + 2. For m = 2 (K = 5) the claim holds by the exhaustive check (reproduced by the
   auditor: omega(H) - K = 1 for IP = 0 and 2 for IP = 1 on all 16 inputs). (The same count shows that "at most 4
   classes" in Section 5 can be replaced by 3, so K >= 6 suffices there too.)
4. MINOR (Lemma B). "At most 2^(k^2) LTFs on k bits" is false for k = 1 (there are 4) and true for k >= 2
   (2 sum_{i <= k} C(2^k - 1, i) <= 2^(k^2)). The Theorem is vacuous for k <= 3 (T < 2(k+1)^2), so nothing changes.
5. Remarks on R245, R246 (no gap found). (a) Lemma A, Lemma A', Lemma B, the Markov step and the arithmetic were
   re-derived and hold; exact computation (integer weights, all thresholds, k <= 3, L <= 144, sparse supports included)
   gives Pr[g|R non-constant] <= the intermediate bound of the proof in all 81 cases, with equality in some one-block
   cases, and at most 0.14 times 3k(k+1)/sqrt(L). (b) The bounds are asymptotic: with the parameters of the Corollary the
   R245 bound is below 1 gate for N < about 1000 (k <= 16), is 1.1 * 10^7 gates at N = 4.2 * 10^6 (M = 8.8 * 10^12
   inputs), and exceeds the number M of inputs only from k = 154, N about 2^79. "Super-linear in the input length" is
   to be read with this in mind. (c) In R246, "W >= s" assumes every bottom gate has a wire; use s_1 = number of gates
   with an a-wire (sum_g sqrt(f_g) <= sqrt(s_1 W), s_1 <= W). (d) Not checked by the auditor: the Kane-Williams statement
   used in R241, R242 (quoted from the abstract by the author; the auditor had no access to the paper), Forster's
   theorem as quoted in R243, the description of the pequalnp fronts, and the literature claims (Chattopadhyay-Mande,
   Chen-Tal-Wang, novelty). R245 and R246 do not depend on Kane-Williams; they use only the Erdos-Littlewood-Offord
   inequality and the cover count of halfspace dichotomies.
6. Section 11 (R247, round 1101; pushed during the audit run and read afterwards): no gap found. Degrees with triangles
   in Z, Z' and the (t - 2)-regular circulant: 2 N0; cliques meeting Z or Z': <= max(6, omega(G) + 3); cliques avoiding
   both: <= max(9, omega(G) + 3) (a walk vertex of the Lemma 5 graph has non-neighbours in its own class and at most 2
   others; a side without walk vertices has at most 2 vertices); threshold K + 3 for K >= 7. Reproduced independently
   for (k1,k2,L) = (1,1,1) and (1,1,2), all inputs: omega(H) - K = 2 for A = 0 and 3 for A = 1, no degree violation.

## 12. Round 1102: explicit constants; write-up

Explicit constants (experiments/s31/r1102_constants.py, r1102_out.txt; log2 arithmetic, exact integers for N, L): for
k1 = k2 = k/2, L = floor(2^(k/2)/k), N = 2^(k/2+1) + k(2L+1), even k in [20, 1000]:
gates >= 2^(-12.07) N^(5/2) / log2(N)^(9/2) and wires >= 2^(-13.07) N^3 / log2(N)^(9/2) (minima over the range
2^(-12.062), 2^(-13.062), the normalised values decrease to these limits). The gate bound exceeds N from k = 38
(log2 N = 21.0) and exceeds M = C(N,2) only from k = 154 (log2 N = 79.0); the wire bound exceeds M from k = 66
(log2 N = 35.0). So the statements are asymptotic in a strong sense.
Write-up: papers/clique_threshold_depth2.tex (compiled, 0 errors), using the audit's tighter count for the regular
padding (a walk vertex of the Lemma 5 graph has non-neighbours in at most 2 classes besides its own, giving
max(7, omega(G) + 3)) and the corrected vertex count N = 2^k1 + 2^k2 + k(2L+1).

## 13. Round 1103: wires N^(7/2) via two-live-variable survival (R248); limits of the method; item 45 closed

Observation. A restricted bottom gate that depends on exactly one live variable z_i is z_i or its negation; there are at
most 2k such functions, and the top gate merges duplicates (weights add). So only gates depending on >= 2 live variables
count beyond 2k.

Lemma A'' . Pr_R[g|R depends on >= 2 live variables] <= sum_{i*} sum_{i' != i*} (f_{i'}/L) * 3(k+1) sqrt(f_{i*})/L
<= 3(k+1) sqrt(k) f_g^(3/2) / L^2  (f_i = support of g in block i, f_g = sum_i f_i).
Proof. Dependence on two live variables j_{i*}, j_{i'} requires both in the support and g|R non-constant. Split by the
block i* attaining the maximal live weight; on that piece the Lemma A' bound min(1, (k+1)/sqrt(p-1)) depends only on
j_{i*} given the live set, and the indicator [j_{i'} in support] has probability f_{i'}/L independently of j_{i*}.
Sum, then sum_{i*} sqrt(f_{i*}) <= sqrt(k f_g). QED. Monte Carlo (experiments/s31/r1103_two_live.py, r1103_out.txt):
k = 2, 3, L = 16..256, f_i from 1 to L: observed probability / bound <= 0.019 in all 24 cells; at f_i = L the observed
probability decays like 1/sqrt(L) (0.161, 0.068, 0.031 for k = 2).

Theorem (R248). Every LTF o LTF circuit with W wires computing A_{k1,k2,L} has
  W >= L^(3/2) (T - 2(k+1)^2 - 2k^2(k+1)) / (6 k^2 (k+1)^2).
Proof. Let S2 be the number of bottom gates of C|R depending on >= 2 live variables; f_R is computed by a top gate over
<= S2 + 2k distinct non-constant bottom functions, so as in R245, 2E[S2] + 2k >= (T - 2(k+1)^2)/(k(k+1)). By Lemma A''
and f_g <= kL, E[S2] <= 3(k+1) sqrt(k) sum_g f_g^(3/2)/L^2 <= 3(k+1) k sqrt(L) W / L^2. Rearrange. QED.
For balanced Andreev (T = kL = n/2) this gives n^(5/2)/polylog wires, the Kane-Williams wire exponent.
Corollary (Clique). With T ~ N^2/16, L ~ N/(4k): every LTF o LTF circuit deciding K-Clique on N vertices has
Omega(N^(7/2)/log^(11/2) N) wires = Omega(M^(7/4)/polylog M). This supersedes the wire part of R246 (N^3); also under the
regular promise (R247 padding).

Limits of the method (FAILED_APPROACHES F138). Any argument of the form "block restriction + counting a random k-bit
function" applied to an address function g that is a projection of K-Clique on N vertices gives at most
T sqrt(L) polylog gates and T L^(3/2) polylog wires, because (a) Lemma A is tight up to polylog (a majority gate on one
block survives with probability Theta(1/sqrt L)), so the shrinkage cannot beat 1/sqrt(L); (b) the restricted function
has at most T = 2^k truth-table bits, all of which must be edge or vertex variables, so T <= C(N,2) + N; (c) Lemma 2
(DNF ceiling) forces kL <= N + k. Hence this route is capped at N^(5/2) polylog gates and N^(7/2) polylog wires for
Clique; R245 and R248 reach these caps up to polylog factors. Going beyond needs either depth >= 3 or a different
restricted object (not a random function on k = O(log N) live bits).
Item 45 closed (10 rounds; R241-R248).

## 14. Round 1104 (queue item 46, round 1): average-case version and a depth-three trade-off (R249)

Average-case theorem. Let C be an LTF o LTF circuit with s bottom gates and W wires that agrees with A_{k1,k2,L} on a
(1 + eps)/2 fraction of uniformly random inputs (x, a), k >= 2. Then
  s >= eps^3 sqrt(L) (T/(8 ln 2) - 4 eps^(-2)((k+1)^2 + log2(8/eps))) / (12 k^2 (k+1)^2),
  W >= eps^3 L^(3/2) (T/(8 ln 2) - 4 eps^(-2)((k+1)^2 + 2k^2(k+1) + log2(8/eps))) / (12 k^2 (k+1)^2).
Proof. The block restriction R followed by a uniform assignment of the live bits gives a uniform input, so
eps = E_R[corr_R], corr_R = correlation of C|R with f_R (values in [-1, 1]); hence Pr_R[corr_R >= eps/2] >= eps/2. By
Markov, Pr[s' > 4E[s']/eps] <= eps/4. So with probability >= eps/4 both corr_R >= eps/2 and s' <= S := 4E[s']/eps.
Given the a-part, f_R is a uniformly random function on 2^k = T points; for a fixed g, Hoeffding gives
Pr[corr(g, f_R) >= eps/2] <= exp(-eps^2 T / 8). Union over the <= 2^(S k^2 + k(S+k) + 1) functions of Lemma B:
eps/4 <= 2^(S(k^2+k) + k^2 + 1) exp(-eps^2 T/8), which gives S(k^2+k) >= eps^2 T/(8 ln 2) - (k+1)^2 - log2(4/eps).
With E[s'] <= 3 s k(k+1)/sqrt(L) (Lemma A) this is the gate bound. For wires use S2 + 2k bottom functions and Lemma A''
(E[S2] <= 3(k+1) k sqrt(L) W / L^2), as in R248. QED.
For Clique: the projection of Lemma 5 maps the uniform distribution on (x, a) to an explicit samplable distribution D_N
on N-vertex graphs; every LTF o LTF circuit that decides K-Clique correctly with probability >= 1/2 + eps/2 under D_N has
Omega(eps^3 N^(5/2)/log^(9/2) N) gates and Omega(eps^3 N^(7/2)/log^(11/2) N) wires (for eps >= N^(-1+o(1)), so that the
eps^(-2) correction is lower order: eps^2 T >> k^2).

Depth-three trade-off. Let C = MAJ(C_1, ..., C_t) where each C_j is a middle LTF over a common layer of s bottom LTFs (a
MAJ o LTF o LTF circuit with t middle gates; a weighted top gate with integer weights of total |weight| t is the same).
By the discriminator lemma (Hajnal-Maass-Pudlak-Szegedy-Turan), under any distribution some C_j has correlation >= 1/t
with the computed function; each C_j is an LTF o LTF circuit with <= s bottom gates. With eps = 1/t:
  s * t^3 >= T sqrt(L) / polylog,  i.e. for Clique  s * t^3 = Omega(N^(5/2)/polylog N).
So depth-three MAJ o LTF o LTF circuits for Clique with t <= N^(1/2 - delta) middle gates need s >= N^(1 + 3 delta)/polylog
bottom gates; the total size bound min_t (s + t) is only N^(5/8)/polylog. This is weak, and recorded as the starting point
of item 46: the loss t^3 comes from eps^3 in the average-case bound and from the discriminator; Kane-Williams obtain
n^(3/2) gates for depth three with a modified (small-bias) Andreev function, which presumably avoids it.
Bearing on P vs NP: direct (depth-three threshold circuits for an NP-complete problem), but quantitatively weak.

## 15. Round 1105: depth three by direct counting (R250); eps range of R249

Reading of Kane-Williams' depth-three result (abstract and talk slides only): a new function in P "based on small-biased
sets" cannot be computed by a majority vote of depth-two threshold circuits with o(n^(3/2)/log^3 n) gates. The structure
of that proof could not be reconstructed from snippets; instead, the observation below avoids the discriminator loss of
R249 altogether for any top gate.

Observation. The counting step (Lemma B) does not care about depth: after the block restriction, a depth-three circuit
LTF o LTF o LTF with s bottom gates and t middle gates becomes a depth-three circuit on k live bits with s' non-constant
bottom gates (E[s'] <= 3sk(k+1)/sqrt(L), Lemma A) and at most t middle gates (constant middle gates are absorbed).
Counting depth-three threshold circuits on k bits with S bottom and t middle gates: at most
  2^(S k^2) * (2^(k(S+k)+1))^t * 2^(k(t+S+k)+1)
functions (each middle or top gate dichotomises the 2^k image points by a halfspace of dimension <= S + t + k).

Theorem (R250). Every LTF o LTF o LTF circuit (arbitrary real weights in all layers; the top gate may read anything) with
s bottom gates and t middle gates computing A_{k1,k2,L} satisfies
  6 s k(k+1) (k^2 + k(t+1)) / sqrt(L) + (k+1)(t + k + 2) + 2 >= T,
so s * max(k, t) >= T sqrt(L) / (c k^4) for an absolute c (c = 24 suffices once T >= 4(k+1)(t+k+2)). For Clique
(Lemma 5): s (t + log N) = Omega(N^(5/2)/polylog N), hence every depth-three threshold circuit deciding K-Clique on N
vertices has Omega(N^(5/4)/polylog N) gates, and Omega(N^(5/2)/polylog) bottom gates if it has polylog N middle gates.
[Auditor note, run 59: the displayed inequality is what the proof gives when the middle gates read bottom gates only;
the count of the Observation and of the proof (middle gates also read the k inputs) gives the constant term
t(k^2 + k + 1) + k^2 + 2 instead of (k+1)(t+k+2) + 2, and then the product statement s (t + log N) fails for s = 0.
The total-size bound N^(5/4)/polylog holds in both models. See 'Auditor revision (run 59)', item 2, at the end.]
Proof. With probability >= 1/2, s' <= S = 2E[s']; then f_R (uniform given the a-part) is one of the counted functions,
so the logarithm of the count is >= T - 1: S k^2 + t(k(S+k)+1) + k(t+S+k) + 1 >= T - 1. Insert S <= 6sk(k+1)/sqrt(L). QED.
Assessment. This removes the t^3 loss of R249 and allows arbitrary weights in all layers, but the total gate bound
N^(5/4) = M^(5/8) is sublinear in the input length M = C(N,2), so it is weak; the bottom-layer bound is strong only when
the middle layer is small. Bearing on P vs NP: direct but weak.

eps range of R249 (experiments/s31/r1105_eps.txt): the gate bound of R249 is positive exactly for eps above about
4.8 k / sqrt(T) (k = 20, 40, 80, 160: eps >= 9.7e-2, 1.85e-4, 3.5e-10, 6.3e-22, i.e. 99.6, 194, 383, 759 times 1/sqrt(T));
with sqrt(T) ~ N/4 this is eps >= N^(-1) polylog N, as stated.

## 16. Round 1106: middle layer (R251) and why a fan-in-free middle lemma is not to be expected

Lemma M (middle survival). Under the block restriction, a middle LTF is non-constant only if one of its bottom inputs is
non-constant (or it reads a live input directly). Hence, with W_mid = number of bottom-to-middle wires and W_in = number of
input-to-middle wires, E[t'] <= (W_mid + W_in) * 3k(k+1)/sqrt(L) (Lemma A for each bottom gate; an input wire to a middle
gate is live with probability <= 1/L <= 3k(k+1)/sqrt(L)).

Theorem (R251). For an LTF o LTF o LTF circuit with s bottom gates and W' = W_mid + W_in middle wires computing
A_{k1,k2,L}: with probability >= 1/2, s' <= S := 12 s k(k+1)/sqrt(L) and t' <= 12 W' k(k+1)/sqrt(L) (Markov twice), so
  S k^2 + t'(k(S + k) + 1) + k(t' + S + k) + 1 >= T - 1,
i.e. either s >= T sqrt(L)/(c k^4) (the depth-two regime of R245) or s W' >= T L/(c k^5) (c absolute). For K-Clique on N
vertices: s W' = Omega(N^3/polylog N) unless s = Omega(N^(5/2)/polylog N).
[Auditor note, run 59: a third branch is missing: W' >= T sqrt(L)/(c k^4). With input-to-middle wires allowed (W_in),
the dichotomy as stated is false for s = 0 (a depth-two circuit read as middle + top). It is true when W_in = 0
(k >= 10), by a supplementary argument. See 'Auditor revision (run 59)', item 3, at the end.]
Numerical check (experiments/s31/r1106_middle.py, r1106_out.txt): random depth-three circuits, k = 2, 3, L = 16..256:
surviving middle gates 0.82 to 8.30 per restriction, always far below the bound; but in the case fan_m = 30 the middle
survivors (8.30) exceed the bottom survivors (2.78): a middle gate with many bottom inputs survives more often than any
single bottom gate.
Why not more. A middle LTF over m dead bottom gates whose constant values are random bits behaves like an LTF over m
random inputs plus a few live ones; its survival probability is about (number of surviving inputs)/sqrt(m) in the
anti-concentration regime, which can be of order 1 when m ~ 1/p^2 ~ L/k^4. So no bound on Pr[middle gate non-constant]
independent of its fan-in can be expected, and the restriction does not shrink the middle layer beyond Lemma M; a
depth-three bound of order N^(5/2) in total size would need a different argument (for example a second restriction that
also fixes the middle layer, as in switching-lemma style arguments for AC0, which threshold gates do not satisfy).
Assessment: R251 adds a wire-type trade-off (W' replaces t of R250 at the price of a sqrt(L) factor); total-size bounds
for depth three remain weak (N^(5/4) gates from R250). Bearing on P vs NP: direct but weak.

## 17. Round 1107: Lemma M is tight (staircase family); the Section 16 heuristic corrected

Exact identity (k = 1). For any Boolean f of one block, Pr_R[f|R non-constant] = I_block(f)/L, the normalised total
influence on the block (the live variable is uniform and the rest is uniform).
Staircase family. Bottom gates b_r = [sum of block >= c_r] for m consecutive levels c_r around L/2, middle gate
[sum_r (-1)^r b_r >= 1/2] (with all L + 1 levels this is the parity of the block). The middle gate is non-constant iff
the dead sum S has S + 1 in {c_r}, so Pr = sum_r Pr[S = c_r - 1] ~ min(1, m sqrt(2/(pi L))), while each bottom gate
survives with probability <= sqrt(2/(pi L)). Exact values (experiments/s31/r1107_staircase.py, r1107_staircase.txt):
L = 64..4096: m = 4: ratio middle / (m * best bottom) = 0.94..0.999; m = sqrt(L): 0.845..0.855 (middle ~ 0.68);
m = 4 sqrt(L): middle 0.9999; m = L + 1 (parity): middle 1.0000 while a single bottom gate survives with probability
0.0993, 0.0498, 0.0249, 0.0125. So Lemma M (middle survival <= fan-in times bottom survival) is tight up to a constant for
m <= sqrt(L), and a middle gate with m >= ~sqrt(L) bottom inputs can survive with probability ~1: no fan-in-free middle
lemma exists. (This replaces the anti-concentration heuristic of Section 16. A second family, majority of m = L majorities
of random half-blocks, r1107_middle_family.py / r1107_out.txt, has middle survival ~0.7-0.9 / sqrt(L): heavy overlap makes
the dead constants strongly correlated, so not every large-fan-in middle gate survives.)
Consequence: under the block restriction, the depth-three counting arguments of R250/R251 are the best this method
gives up to polylog factors: surviving middle gates can number min(t, W' / sqrt(L)), and the counting needs only
t' S k ~ T. FAILED_APPROACHES F139.

## Auditor revision (2026-12-06, second AI audit, run 59)

Scope: Sections 12 to 17 (rounds 1102 to 1107; R248, R249, R250, R251, F138, F139), read completely, and the new parts of
papers/clique_threshold_depth2.tex (Lemma lem:Atwo, Theorem thm:wires2; compiles, 0 errors). Details, commands and
outputs: audits/AUDIT_CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md; script audits/scripts/audit_r1102_r1107_clique_depth3.py.
Two bracketed notes were inserted above (Sections 15, 16); no original text was removed.

1. R248 (Section 13): second AI audit: no gap found. Lemma A'' and the theorem were re-derived line by line (the
   indicator [j_{i'} in supp] and the Littlewood-Offord factor depend on different, independent live positions; the
   indicator "block i* attains the maximum" is bounded by 1; literals are affine in the live inputs, so the 2k one-variable
   gates could even be absorbed into the top gate's direct inputs). Exact computation (k = 2, L = 16 to 1024, seven weight
   families, all thresholds; k = 3, L = 3, 4, complete enumeration): probability <= intermediate bound <= final bound in
   all 56 cases, ratio to the intermediate bound at most 0.375. For two majorities the exact value is 1.128/sqrt(L).
   Remark: the final bound of Lemma A'' is above 1 for full supports until L > 1296 (k = 2); this is harmless.
   F138 ("limits of the method") is a heuristic statement about one proof scheme, not a theorem; (a), (b), (c) are correct.
2. R250 (Section 15): GAP in the statement, repaired by making the model explicit. Write c_0 for the part of the exponent
   of the count that is not multiplied by S.
   (a) Layered model (middle gates read bottom gates only; the top gate reads middle gates, bottom gates and inputs):
       a middle gate is a halfspace on <= 2^k points in dimension S, so the exponent is
       S k^2 + t(kS + 1) + k(t + S + k) + 1 and c_0 = (k+1)t + k^2 + 1 <= (k+1)(t+k+2). The displayed inequality
       6 s k(k+1)(k^2 + k(t+1))/sqrt(L) + (k+1)(t+k+2) + 2 >= T is correct in this model, and c = 24 is correct for k >= 3
       under T >= 4(k+1)(t+k+2) (checked for 3 <= k <= 60).
   (b) General model (middle gates may also read inputs: this is the count k(S+k)+1 written in the Observation and in
       the proof): c_0 = t(k^2 + k + 1) + k^2 + 1, so the inequality reads
       6 s k(k+1)(k^2 + k(t+1))/sqrt(L) + t(k^2 + k + 1) + k^2 + 2 >= T,
       and s max(k, t) >= T sqrt(L)/(c k^4) needs T >= 4(t(k^2+k+1) + k^2 + 2). The displayed inequality is NOT proved
       in this model (the term t k^2 was dropped).
   (c) The Clique statement "s (t + log N) = Omega(N^(5/2)/polylog N)" is given without a condition on t. In model (b) it
       is false for s = 0 (any depth-two circuit, its gates called middle gates). In model (a) it is true for all t, by
       the following supplement to the proof. Lemma S: in model (a), for k >= 10, every circuit computing A_{k1,k2,L} has
       s >= sqrt(L)/(12(k+1)). Proof: after R, every middle gate and every bottom gate is a function of the vector
       g(z) = (g_1(z), ..., g_S(z)) of the non-constant bottom gates, so f_R(z) = [H(g(z)) + u.z >= theta] for some
       H : {0,1}^S -> R: a halfspace dichotomy of the <= 2^k points (e_{g(z)}, z) in dimension 2^S + k. Hence at most
       2^(S k^2 + k(2^S + k) + 1) functions arise, and with probability >= 1/2 (S = 2E[s'] <= 6sk(k+1)/sqrt(L)) one needs
       S k^2 + k 2^S + k^2 + 2 >= T. For k >= 10 this forces S >= k/2 (checked for 10 <= k < 300; for larger k,
       k^3/2 + k 2^(k/2) + k^2 + 2 < 2^k), so s >= sqrt(L)/(12(k+1)). QED. Now if T < 4(k+1)(t+k+2), then
       t >= T/(8(k+1)) (for T >= 8(k+1)(k+2)) and s t >= T sqrt(L)/(96(k+1)^2); otherwise use (a).
   (d) Unchanged in both models: the total number of gates is Omega(N^(5/4)/polylog N) (if the condition on t fails, t
       alone is >= T/(c k^2) = N^2/polylog), and s = Omega(N^(5/2)/polylog) when t = polylog N.
3. R251 (Section 16): Lemma M is correct. The theorem's dichotomy is incomplete. With a = 12k(k+1)/sqrt(L), the
   inequality of the proof is
       a s (k^2 + k) + a^2 k s W' + a W' (k^2 + k + 1) + k^2 + 2 >= T,
   so (for k >= 9, where k^2 + 2 <= T/4) one of THREE things holds: s >= T sqrt(L)/(c k^4), or s W' >= T L/(c k^5), or
   W' >= T sqrt(L)/(c k^4). The third branch is not in the statement. ERROR as stated when W_in > 0 is allowed (as the
   theorem does): a depth-two circuit for A read as "middle gates on inputs + top gate" has s = 0, so both stated
   alternatives fail. Corrected statement: the trichotomy above; for K-Clique: s W' = Omega(N^3/polylog) unless
   s = Omega(N^(5/2)/polylog) or W' = Omega(N^(5/2)/polylog). If W_in = 0 (model (a) of item 2) the original dichotomy is
   true for k >= 10: in the third branch Lemma S gives s >= sqrt(L)/(12(k+1)), hence s W' >= T L/(c k^5).
4. R249 (Section 14): second AI audit: no gap found. The stated bounds are weaker than what the proof gives (derived:
   12 s k^2 (k+1)^2/(eps sqrt L) >= eps^2 T/(8 ln 2) - k^2 - 1 - log2(4/eps)); the union bound is over a fixed class, so
   the dependence of C|R on x does not matter. MINOR: the discriminator step needs the top sum never to vanish (odd t, or
   one constant gate added); for t above sqrt(T)/(5k) the average-case bound is empty and "s t^3 = Omega(N^(5/2)/polylog)"
   holds only because t^3 alone exceeds it (and needs s >= 1). The eps thresholds of Section 15 were reproduced
   (99.6, 194.0, 382.5, 759.3 times 1/sqrt(T)). Not checked: the discriminator lemma as quoted, the description of the
   Kane-Williams depth-three result.
5. Section 12: all numbers reproduced (minima 2^(-12.062), 2^(-13.062); thresholds k = 38, 154, 66). MINOR: the normalised
   gate constant keeps decreasing beyond k = 1000, to the limit 2^(-4.5)/192 = 2^(-12.085), so 2^(-12.07) is a bound for
   the stated range only (k = 4000: 2^(-12.079)). Auditor datum: the R248 wire bound exceeds M from k = 50 (log2 N = 27).
6. Section 17 (F139): no gap found. Read the alternating sum with r starting at 0 (with r from 1 the gate
   [sum_r (-1)^r b_r >= 1/2] is constant 0). Identity Pr = I(f)/L and the criterion "S + 1 is a level" confirmed by
   brute force; the table values reproduced. The heuristic of Section 16 ("Why not more") is superseded, as the file says.
7. Paper: Section 8 of papers/clique_threshold_depth2.tex says "Registry entries: R241--R247"; Theorem thm:wires2 is
   R248. R249 to R251 are not in the paper; if they are added, items 2 and 3 apply.
8. Addendum (same run): round 1108, pushed during the audit, added a section 'Depth three' to the paper with the
   statements of R250 and R251 in their original form; a comment with items 2 and 3 was added to the tex after that section.

## Auditor revision, run 60 (2026-12-06, second AI audit): Lemma 2, CNF half

ERROR in Lemma 2 (Section 3), missed by the auditor in run 58 (whose note 1 says "Lemma 2 itself is correct": that is
true of the DNF half only). Statement: "a projection g of K-Clique on N vertices has a CNF with at most C(N,K) <= 2^N
terms". Counterexample: g = 3-Clique on 4 vertices; its minimum CNF has 7 clauses (the 3 four-cycles and the 4 stars
K_{1,3} are the maximal triangle-free graphs), C(4,3) = 4. In general the minimum CNF size of K-Clique_N equals the
number of maximal K-clique-free graphs (211 > 2^6 for K = 3, N = 6; at least 2^(N^2/8) for K = 3 and 4 | N). Proof,
counts and script: proofs/CLIQUE_THRESHOLD_DEGREE_CLAUDE.md, 'Auditor revision, run 60', item 1, and
audits/AUDIT_CLIQUE_THRESHOLD_DEGREE_CLAUDE.md, Pass 2.
What is affected. Nothing among R241 to R251: every use of Lemma 2 in this file is of the DNF half (Andreev restricted to
x = e_b, parity_m, IP_m, the top-weight cap C(N,K) of the OR o AND circuit). The phrases "DNF and CNF size 2^N"
(Sections 7 and 8) should be read "DNF size at most 2^N". Affected outside this file: Lemma 'DNF/CNF ceiling' of
papers/clique_threshold_depth2.tex (same false half, unused there), and Sections 2, 3 of
proofs/CLIQUE_THRESHOLD_DEGREE_CLAUDE.md with F140, which do use it.

## Auditor revision, run 335 (2026-12-21, second AI audit, pass 2 of Sections 1 to 7)

Scope: Sections 1 to 7 (Lemma 1, R241, Lemma 2 DNF half, round 1095, R242, Lemma 3, Lemma 4, R243), reread cold at blob
d163d67be0; new program audits/scripts/audit_r1094_r1097_pass2.py; details in
audits/AUDIT_CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md, 'Pass 3'. No statement is changed and no annotation is inserted above.
Verdict: no gap found (R241, R242 conditional on Kane-Williams as quoted, R243 on Forster as quoted; the earlier ERROR
notes on the 'ceiling' remark and on the CNF half of Lemma 2 stand). Remarks, all MINOR:

1. Section 5, hypothesis 'K >= 8'. Some lower bound on K is necessary: for (k, L) = (1, 1) (K = 3) the claim is false
   (all 8 inputs: omega(H) = K + 2 on the 4 inputs with A = 0, and K + 2 or K + 3 when A = 1). It holds on all inputs
   for (1,2), (1,3), (1,4), (2,1), (2,2) (K = 4 to 7), and on random inputs for (2,3), (3,2), (2,4), (3,3) (K = 9 to 13,
   N = 73 to 121; the regime of the written proof, not computed before). Proved range: K >= 6 (run 58, note 3).
2. Section 4 (round 1095). Confirmed: v(i,0,0) has no constant-0 pair at all (its pairs are literals or constant 1), so
   the constant-0 pairs have no perfect matching for k >= 2. The same holds for k = 1 (and N0 = 5, 7 is odd), so the
   figures given for (1,1), (1,2) depend on a convention of the script that the text does not state (presumably a dummy
   vertex); they were not reproduced. Nothing depends on them.
3. Lemma 4. The values of a.x lie in an interval of length sum |a_i| <= mW, so there are at most mW + 1 of them and the
   sign-rank is at most s (mW + 1) + 1; the stated bound is weaker and true. The lemma is for a top gate reading only
   the s bottom gates; direct wires from inputs to the top gate add at most 2 to the rank. In R243 the value
   K = (N + 3)/3 refers to N = 6m; other N by isolated vertices with the same K.
4. Section 2. '2^k = kL' needs k to divide 2^k; for other k take L = ceil(2^k / k), which changes N by a factor 1 + o(1).
   The exact definition of Andreev's function in Kane-Williams (n or 2n inputs, block lengths) is still unread by any
   auditor run (fetch of arXiv 1511.07860 refused again in run 335); it can only change constants.

## Auditor revision, run 335, second part (2026-12-21, second AI audit, pass 2 of Sections 8 to 11)

Scope: Sections 8 to 11 (Lemma 5, R244, Lemma A, Lemma B, R245, Lemma A', R246, R247), reread cold; new program
audits/scripts/audit_r1099_lemmaA_adversarial_pass2.py; details in audits/AUDIT_CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md,
'Pass 4'. No statement is changed and no annotation is inserted above. Verdict: no gap found (R244 (i), R245, R246, R247;
the notes 2, 4, 5 (c) of run 58 stand). R245 and R246 are self-contained (Erdos-Littlewood-Offord, Cover's count of
dichotomies, Markov); the description of the Kane-Williams proof in Section 8 is not used and was not checked.
Remarks, MINOR:

1. Lemma A, adversarial data. Exact maximisation over integer weight multisets (k = 1: L = 49, 100, 225; k = 2:
   L = 36, 100, 400; random restarts and hill climbing, about 54 000 exact evaluations) never found a gate better than
   all weights equal, where Pr[g|R non-constant] is about 0.80 sqrt(k) / sqrt(L); the bound 3k(k+1)/sqrt(L) was at
   least 7.5 times larger in every case, and the Lemma A' bound at least 6 times. So the factor k(k+1) is probably not
   tight (this only concerns the power of log N in R245, R246).
2. Section 11. Padding to N0 = 0 mod 3 may add two dummies d, e; then C0 = {d}, C1 = {e} is one more configuration
   (size 2), covered by the bound max(8, omega(G) + 2). N0 need not be even here (triangles instead of a matching).
3. Lemma B is used with the count 2^(k(S+k)+1) of Section 10 or with the weaker 2^(k(S+k+1)+1) of Section 9; both
   give S >= (T - 2(k+1)^2)/(k(k+1)) (checked for k < 40, S < 60).
