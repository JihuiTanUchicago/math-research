# Negation-limited circuits for Clique via the halving reduction (queue item 50, from round 1117)

Route link. Fischer (1975): every function on n inputs computed by circuits of size s has circuits of size poly(s) with
ceil(log2(n + 1)) NOT gates, so a superpolynomial lower bound for CLIQUE against circuits with log2(n + 1) NOT gates
would give NP not in P/poly. Known (web search, round 1117): Amano-Maruoka (2005): superpolynomial for CLIQUE with at
most (1/6) log log m NOT gates (m vertices); arXiv 2612.00464 (Dec 2026, abstract only): Theta(sqrt(log m)) NOT gates at
the Amano-Maruoka clique size, and more for a monotone NP-complete family via a monotone projection.

## 1. The halving reduction (pequalnp L115544 / L115547, formalised there; restated and re-proved here)

Let C be a circuit of fan-in-two AND, OR gates and NOT gates computing CLIQUE(v, k), with T + 1 NOT gates. Let the first
NOT gate (topological order) read the wire B; B is computed by NOT-free gates, hence monotone. Let f_1 (resp. f_0) be C
with that NOT gate replaced by the constant 0 (resp. 1); both have T NOT gates, and C = f_1 when B = 1, C = f_0 when B = 0.
Hence CLIQUE AND B = f_1 AND B and CLIQUE OR B = f_0 OR B, each a circuit of size <= |C| + 1 with T NOT gates.
Let S be a set of floor(v/2) vertices.
Case A: some k-clique-free graph h with all edges inside S has B(h) = 1. Fix every pair meeting S to its value in h.
Every remaining input x satisfies x >= h, so B(x) = 1, and CLIQUE(x) = [k-clique inside V \ S] (vertices of S have no
edges leaving S and h is k-free inside S). So f_1 AND B, restricted, computes CLIQUE(v - |S|, k) with T NOT gates.
Case B: every k-clique-free graph inside S has B = 0. Fix every pair not inside S to 0. On the remaining inputs (graphs
inside S): if k-free, B = 0 and f_0 OR B = f_0 = C = 0; if not k-free, C = 1 and f_0 OR B >= f_0 = 1 when B = 0 and = 1
when B = 1. So f_0 OR B, restricted, computes CLIQUE(|S|, k) with T NOT gates.
Iterating: a circuit of size s with T NOT gates for CLIQUE(m, k) yields a monotone circuit of size <= s + T for
CLIQUE(floor(m / 2^T), k) (restrictions by constants keep circuits monotone and do not add gates).
Check: brute force of the case analysis for v = 6, k = 3, |S| = 3 with 300 random monotone B and arbitrary f_0, f_1
consistent with CLIQUE: case A in 43 trials, case B in 257, 0 failures (experiments/s33/r1117_halving.py).

## 2. Theorem (R255)

Every circuit over {AND2, OR2, NOT} with T NOT gates computing CLIQUE(m, k) has size >= L_mon(CLIQUE(floor(m/2^T), k)) - T.
With Alon-Boppana (monotone circuits for CLIQUE(n', k) need 2^(Omega(sqrt k)) gates for k <= (n'/log n')^(2/3)/4):
if k <= ((m/2^T)/log(m/2^T))^(2/3)/4, the size is 2^(Omega(sqrt k)) - T. Taking k = (log m)^3:
  circuits computing CLIQUE(m, (log m)^3) with at most log2 m - 4.5 log2 log2 m - O(1) NOT gates need size
  2^(Omega((log m)^(3/2))), superpolynomial;
  [Auditor, run 61: MINOR. The O(1) is not constant: the Alon-Boppana range needs m'/log2 m' >= 8 (log m)^(4.5), i.e.
  T <= log2 m - 4.5 log2 log2 m - log2 log2 log2 m - O(1). The summary (1/2) log2 n - O(log log n) is unaffected.]
in terms of the n = C(m, 2) inputs this is (1/2) log2 n - O(log log n) NOT gates, half of Fischer's log2(n + 1). With
k = m^(2 eps/3): T <= (1 - eps) log2 m - O(log log m) NOT gates force size 2^(Omega(m^(eps/3))).
Caveat (important): this exceeds by far the negation bounds reported in the literature found (Amano-Maruoka (1/6) log log m;
arXiv 2612.00464 sqrt(log m) at their clique size), which is surprising for an argument this short. The reduction is
formalised in Lean by the pequalnp project (L115547, "no floor claimed") and re-checked above; the combination with
Alon-Boppana is ours. Either the combination is new, or the stronger bound is known and not visible in the snippets, or
there is an error not yet seen; an independent audit is the priority.
Bearing on P vs NP: direct; the factor 2 gap to Fischer's bound is exactly what separates this from NP not in P/poly.

## 3. Round 1118: known, wrong, or new? (outcome) and the source of the factor 2

Re-derivation from scratch (looking for hidden assumptions): the first NOT gate in topological order reads a wire computed
by AND/OR gates only, so B is monotone in the inputs; replacing that NOT gate by a constant gives circuits with one NOT
gate fewer, of the same size, and C = f_1 on {B = 1}, C = f_0 on {B = 0} pointwise; NOT gates may have any fan-out (only
the gate count matters); restrictions are substitutions of constants and keep the remaining circuit's later NOT gates
reading functions of the free inputs, so the induction applies to the restricted circuit. Fischer's theorem is stated for
the same model (AND, OR, NOT gates, size = gates, log(n+1) NOT gates suffice with polynomial overhead). No gap found.
Literature (web search, round 1118): Amano-Maruoka (MFCS 1998 / SIAM 2005): CLIQUE with <= (1/6) log log m NOT gates;
Jukna (note "Superpolynomial lower bounds for circuits with almost maximal number of negations"): some explicit monotone
functions in P need superpolynomial size with log n - O(log log n) NOT gates; Koroth-Sarma (ECCC TR14-072) quote a bound
with log n - 16 log log n negations (for such functions); Rossman (2015): NC^1 with about (1/2) log n negations;
arXiv 2612.00464 (abstract): Theta(sqrt(log m)) NOT gates for CLIQUE at the Amano-Maruoka clique size and "more NOT
gates" for CLIQUE via a monotone projection from an NP-complete family (number not visible). So: negation bounds of order
log n are known for functions in P (Jukna), and R255 transfers this order to CLIQUE with constant 1/2; whether
2612.00464 already reaches c log n for CLIQUE could not be determined from the abstract. Status: no error found; novelty
for CLIQUE uncertain (possibly overlapping 2612.00464 or folklore around Jukna's note).
Source of the factor 2. Each NOT gate halves the vertex set, i.e. keeps one quarter of the n = C(m,2) inputs. For any split
by a vertex set S of size s, case A keeps the pairs inside V \ S, case B the pairs inside S, so the worst case keeps
min((m - s)^2, s^2)/2 pairs, maximised at s = m/2; vertex-based splits (also for k-partite clique instances) therefore cost a
factor 4 of inputs per NOT gate, giving (1/2) log n. Reaching log n - O(log log n) for CLIQUE needs a split that keeps half
of the inputs per NOT gate, i.e. an edge-based family of monotone sub-instances of CLIQUE on which both cases of the
dichotomy leave a clique instance of half the input size; this is the open part of item 50 (C1118).

## 4. Round 1119: the general dichotomy lemma and why edge splits do not obviously beat the factor 4

General dichotomy lemma. Let F be monotone on inputs X = P1 u P2, C a circuit for F whose first NOT gate reads the
monotone B, and H a family of assignments h to P1 with F(h, 0) = 0. Either (A) some h in H has B(h, 0) = 1; then with P1
fixed to h, f_1 AND B computes F(h, .) on P2 with one NOT gate fewer; or (B) B(h, 0) = 0 for every h in H; then on the
domain D = H u {h : F(h, 0) = 1} of assignments to P1 (with P2 = 0), f_0 OR B computes F(., 0). (Proof: as Section 1.)
For a negation-limited lower bound, both outcomes must contain a hard instance: every F(h, .) with h in H (the adversary,
i.e. the circuit, chooses h) and F(., 0) on D.
Vertex splits (Section 1): P1 = pairs meeting S, H = k-free graphs inside S, D = graphs inside S; outcome A is CLIQUE on
V \ S, outcome B is CLIQUE on S; balancing gives a quarter of the inputs in both outcomes, and no choice of |S| does better.
Edge splits. To keep half of the inputs in outcome B, D must contain all assignments of a set P1 of about n/2 pairs that
carries a clique instance (e.g. all pairs among vertex sets U_i of size t/sqrt(2) in a k-partite instance with classes of
size t). Then H must contain the k-free graphs of D, and outcome A must be hard for every such h. But P2 then consists of
pairs with an endpoint outside the U_i, and an adversarial k-free h on the U-part can contain (k-1)-cliques; with them,
F(h, y) becomes true as soon as y adds one suitable vertex adjacent to such a (k-1)-clique, i.e. F(h, .) is an OR of small
monotone terms, which has polynomial monotone size. So the hardness of outcome A is destroyed unless H forbids large
cliques in h, and forbidding them shrinks D (outcome B) back towards the vertex-split situation. This is the obstruction;
it is not a proof that every split loses a factor 4 (FAILED_APPROACHES F143 records the attempt).
Comparison with Jukna's log n - O(log log n): his functions (in P) presumably admit splits keeping half of the inputs in
both outcomes; CLIQUE's vertex structure does not, which is why the method gives (1/2) log n for CLIQUE.

## 5. Round 1120: within the restriction method the constant 1/2 is optimal for CLIQUE

Setting. Consider the family of splits used so far: the free inputs form a host graph G (initially K_m; one may also use
complete k-partite hosts), the first-NOT dichotomy is applied to edge-disjoint sub-hosts G1, G2 of G, outcome B is
CLIQUE_k on host G1 (with H = k-free subgraphs of G1, the rest fixed to 0) and outcome A is obtained from F(h, .) by the
restriction "pairs outside G2 are 0", required to equal CLIQUE_k on host G2 for every k-free h <= G1.

Lemma S (separation). For edge-disjoint G1, G2 the requirement of outcome A holds iff every k-clique of the host G1 u G2
lies entirely in G1 or entirely in G2.
Proof. If every k-clique is one-sided, a k-clique of h u y (h <= G1 k-free, y <= G2) is one-sided, and it cannot lie in h,
so it lies in y. Conversely, if K is a k-clique of G1 u G2 using edges of both, put h = E(K) n G1; h misses an edge of
K, and any k-clique of h would be a k-clique of the host inside E(K) with all edges in G1, impossible since the only
k-clique on V(K) is K; so h is k-free, and with y = E(K) n G2 (which is not a k-clique) CLIQUE_k(h u y) = 1 while
CLIQUE_k(y) = 0. []
(Brute-force check, experiments/s33/r1120_separation.py, output r1120_out.txt: 180 random edge-disjoint pairs on
(m, k) in {(5,3), (6,3), (6,4)}; the two conditions agreed in all 180 trials, 63 of them separated.)

Lemma T (halving is forced). (a) Host K_m: if G1 contains a complete sub-host K_{U1} and G2 contains K_{U2} with
|U1|, |U2| >= 2, edge-disjointness gives |U1 n U2| <= 1, hence |U1| + |U2| <= m + 1 and min(|U1|, |U2|) <= (m+1)/2.
(b) Host complete k-partite with parts V_1..V_k of size t: if G1 contains the complete k-partite sub-host on A_1..A_k and
G2 the one on B_1..B_k (all nonempty), edge-disjointness forbids A_i n B_i and A_j n B_j both nonempty for i != j, so for
at least k - 1 indices |A_i| + |B_i| <= t, and min over the two sides of the smallest part is <= t/2.
Proof. (a) Two common vertices give a common edge. (b) Common vertices in parts i and j give a common edge. []
Consequence. If the hard instances along the induction are CLIQUE on complete (or complete multipartite) sub-hosts, which
is what Alon-Boppana needs, each NOT gate can at best halve the vertex count (part size), up to +1; after t NOT gates at
most (m + 1)/2^t + 1 vertices remain, so t <= log2 m - log2 r_final + O(1) = (1/2) log2 n - O(log log n) when r_final is
polylogarithmic. Graded families H (allowing (j)-cliques in h, cross pairs to a j-clique set to 1) only replace k by k - j
on the same vertex set and do not change the count. Hence R255 is optimal within this method; reaching Fischer's
log2 n needs outcomes that are not CLIQUE on complete sub-hosts (e.g. clique on sparse hosts with a monotone lower bound,
or a non-restriction argument for outcome A). Recorded as F144. Bearing: direct (it fixes the ceiling of this route at
half the negations that would separate P from NP).
Correction to Section 4 / F143: with the cross pairs fixed to 0, outcome A is always CLIQUE on the complementary vertex
set; the triviality in F143 concerns keeping cross pairs free. Lemma S is the exact form of that obstruction.

## 6. Round 1121: sparse block hosts beat the factor 1/2 (R256)

Definition. A block family on [m] is a family of N subsets ("blocks") of size R such that (L) two blocks share at most
one point and (T) every triangle of the union graph H = union of the complete graphs K_Q (Q a block) has all three edges in
one block. By (L) every edge of H lies in a unique block; by (T) every clique of H with >= 3 vertices lies in one block
(take an edge uv in block Q; for every other vertex w of the clique, the triangle uvw lies in a block containing u, v,
which is Q). The same holds for the union graph of any subfamily.

Lemma D (first-NOT dichotomy for block hosts). Let 3 <= k <= R, let a circuit C with T >= 1 NOT gates compute CLIQUE_k
on the host H_F = union of K_Q over a subfamily F (pairs outside H_F fixed to 0), and split F = F1 u F2. Let B be the
input of a topologically first NOT gate (a monotone circuit) and C_c the circuit with that NOT gate replaced by the
constant c. (A) If B(h) = 1 for some k-free h <= H_{F1}, then with the pairs of H_{F1} fixed to h, C_0 computes CLIQUE_k on
the host H_{F2}. (B) Otherwise C_1 OR B computes CLIQUE_k on the host H_{F1}. In both cases the new circuit has T - 1 NOT
gates and at most size(C) + 1 gates.
Proof. Always C(x) = C_{not B(x)}(x). (A) By monotonicity B(h, y) >= B(h, 0) = 1, so C(h, y) = C_0(h, y) for y <= H_{F2};
a k-clique of h u y lies in one block Q (the union graph of F); if Q is in F1 all its edges are in h, impossible since h
is k-free; so Q is in F2 and the clique lies in y; hence C_0(h, y) = CLIQUE_k(y). (B) For x <= H_{F1}: if x is k-free,
B(x) = 0 by assumption, so C_1(x) = C(x) = 0; if x has a k-clique, either B(x) = 1 or C_1(x) = C(x) = 1. []

Theorem (R256). If a block family with N blocks of size R exists on [m], then every circuit over {AND2, OR2, NOT} computing
CLIQUE(m, k), 3 <= k <= R, with T <= floor(log2 N) NOT gates has size >= L_mon(CLIQUE(R, k)) - T.
Proof. Fix the pairs outside H to 0 (the circuit then computes CLIQUE_k on H). Apply Lemma D T times, each time splitting
the current subfamily into halves of sizes floor and ceil; whichever case occurs, the surviving subfamily has at least
floor(N/2^T) >= 1 blocks. The final circuit is monotone of size <= size(C) + T and computes CLIQUE_k on the union of the
surviving blocks; fixing all but one block to 0 gives CLIQUE_k on K_R. []

Lemma E (existence, random deletion). For R >= 2 and m >= 16 R^2, there is a block family on [m] with
N >= m^(3/2) / (4 R^3) blocks.
Proof. Choose N0 = floor(m^(3/2)/(2R^3)) independent uniform R-subsets. A pair of blocks violates (L) with probability
<= C(R,2)^2 / C(m,2) <= R^4/m^2 (expected number of common pairs of points); three blocks Q1, Q2, Q3 violate (T) only if
there are distinct u in Q1 n Q3, v in Q1 n Q2, w in Q2 n Q3, with probability <= m^3 (R/m)^6 = R^6/m^3. Expected bad
configurations: <= N0^2 R^4/m^2 + N0^3 R^6/m^3 <= N0 (R/(2 sqrt m) + 1/4) <= N0/2 for m >= 16 R^2 (note R/(2 sqrt m) <= 1/8).
Deleting one block per bad configuration leaves >= N0/2 blocks in some outcome, and the remaining family satisfies (L)
and (T). []
(Check: experiments/s33/r1121_blocks.py, output r1121_out.txt: (m, R) = (2000, 4), (4000, 5), (6000, 6) gave N = 690,
990, 1048 against the bound 349.4, 506.0, 537.9, each family verified directly for (L) and (T); a tiny family (19 blocks on
60 points) has 95 cliques of sizes 3 and 4 in its union graph, none spanning two blocks.)

Corollary. Take k = (log2 m)^3 and R = c (log2 m)^5 log2 log2 m so that k <= (R/log R)^(2/3)/4 (Alon-Boppana range).
Then circuits for CLIQUE(m, (log m)^3) with at most (3/2) log2 m - 15 log2 log2 m - O(log log log m) NOT gates, i.e.
(3/4) log2 n - O(log log n) with n = C(m,2) inputs, need size 2^(Omega((log m)^(3/2))). This improves R255's
(1/2) log2 n; the gap to Fischer's log2(n+1) shrinks from a factor 2 to a factor 4/3.
Limit of the block method. Blocks are edge-disjoint, so N C(R,2) <= C(m,2) and T <= log2 n - 2 log2 R + 1. Within the
method the question is the maximal N of a block family with R = polylog(m) (Levi graph of girth >= 8 on m points and N
blocks): N = m^(2 - o(1)) would give log2 n - o(log n) NOT gates (C1121). Generalized quadrangles GQ(q, q^2) give
N ~ m^(5/4) with R ~ m^(1/4) (blocks then halved by vertex splits), again (3/4) log2 n; random deletion is limited to
N ~ m^(3/2)/R^3 by the triangle count.
Relation to F144: F144 assumed that every intermediate host is (contains as hard part) a complete or complete multipartite
sub-host; block hosts are unions of many edge-disjoint complete sub-hosts with no cross cliques, which Lemma T does not
constrain. F144 stays correct for its stated family; its "optimal within the restriction method" applies only to it.
Bearing: direct; the number of NOT gates handled for an NP-complete function is now (3/4) log2 n - O(log log n), and any
block family with N = m^(2 - o(1)), R = polylog m would reach log2 n - o(log n), the regime where a further o(log n)
improvement (to log2(n+1)) would give NP not in P/poly. Caveat: R255 and R256 share the dichotomy, which has not been
audited; until audit neither is a premise.
## Auditor revision (2026-12-06, second AI audit, run 61)

Scope: Sections 1 to 5 (rounds 1117 to 1120). Section 6 (round 1121, R256) was pushed during the run and is NOT covered
by this revision. R255 (halving reduction and theorem), the general dichotomy lemma, Lemma S and
Lemma T: second AI audit: no gap found. Conditional on the cited Alon-Boppana bound (quoted form: size
>= (1/8) (n/(4 k^(3/2) log n))^((sqrt(k)+1)/2) for 3 <= k <= (n/log n)^(2/3)/4, from memory) and Fischer's theorem.
One MINOR (bracketed note in Section 2): the number of NOT gates for k = (log m)^3 is
log2 m - 4.5 log2 log2 m - log2 log2 log2 m - O(1), not "- O(1)".
Points checked that the text leaves implicit: k >= 2 is needed in Case A (for k = 1 a vertex of S is a clique);
Case A leaves ceil(v/2) vertices and is cut down to floor(v/2) by isolating vertices; T-fold floor halving equals
floor(m/2^T); each step adds one gate (the AND or OR with B), so the final monotone circuit has at most s + T gates;
a NOT gate whose input becomes constant only lowers the count. Not audited: novelty (the comparison with Amano-Maruoka,
Jukna's note and arXiv 2612.00464 was not redone; the auditor could not read these texts), the Lean formalisation of
pequalnp, and the sentence of Section 5 on "graded families H", which is stated without proof and is not used by R255.
F144 (Section 5 'Consequence') is exact only under its stated hypothesis (both outcomes are CLIQUE on complete or
complete k-partite sub-hosts of edge-disjoint G1, G2); it is not a barrier for other arguments.
Details and tests: audits/AUDIT_CLIQUE_NEGATION_LIMITED_CLAUDE.md.

## 7. Round 1122: dropping the triangle condition gives log2 n - O(log log n) NOT gates (R257)

Definition. A k-block family on [m] is a family of N blocks of size R such that (L) two blocks share at most one point
and (K) every k-clique of the union graph H lies inside one block (its vertex set is contained in a block). (T) of
Section 6 implies (K) for every k >= 3; (K) is much weaker for large k.

Lemma D'. Lemma D holds verbatim for k-block families. Proof. Only case A used (T): a k-clique of h u y (h <= H_{F1}
k-free, y <= H_{F2}) is a k-clique of H, so by (K) its vertex set lies in a block Q; its edges belong to Q and, by (L),
to no other block; since they are edges of H_F, Q is in F; Q in F1 would put the clique in h; so Q is in F2 and the
clique lies in y. Case B and the rest are unchanged. Theorem R256 then holds with "block family" replaced by "k-block
family". []

Lemma E' (dense k-block families). Let R >= 4, m large, k >= 3, and put a0 = ceil(4 log m / log R). Suppose there is an
integer j with j + C(j,2) a0 <= k and (j - 1) log R >= 2 log m. Then [m] carries a k-block family with
N >= m^2 / (4 R^4) blocks.
Proof. Choose N0 = floor(m^2/(2R^4)) independent uniform R-subsets Q_1..Q_N0. For two fixed points and a fixed block,
P(both in the block) <= (R/m)^2.
(i) Pairs violating (L): expected number <= C(N0,2) C(R,2)^2/C(m,2) <= N0^2 R^4/(2 m^2) <= N0/4; by Markov, with
probability >= 1/2 at most N0/2 blocks are deleted when one block of each violating pair is removed.
(ii) Configuration of type 1 (a0): distinct indices Q, Q_1..Q_a0 and distinct points v, u_1..u_a0 with all u_i in Q and
{v, u_i} in Q_i. Expected number <= N0^(a0+1) m^(a0+1) (R/m)^a0 (R/m)^(2 a0) = N0 m (N0 R^3/m^2)^a0 <= m^3 (2R)^(-a0)
<= 1/m.
(iii) Configuration of type 2 (j): j distinct points and C(j,2) distinct indices, one for each pair, the block containing
that pair. Expected number <= m^j (N0 (R/m)^2)^C(j,2) <= m^j R^(-j(j-1)) <= m^(-j) <= 1/m.
Take an outcome where (i) deletes <= N0/2 blocks and no configuration of type 1 or 2 exists (probability >= 1/2 - 2/m),
delete, and let F be the remaining linear family (N >= N0/2). Claim: F satisfies (K). Let K be a k-clique of the union
graph of F not inside one block, and Q a block of F with a = |K n Q| maximal (a >= 2). If a >= a0: pick v in K \ Q
(exists) and a0 points u_i of K n Q; the edge v u_i lies in a block Q_i of F with Q_i != Q (v not in Q), and the Q_i are
distinct (two u's in one Q_i would give |Q_i n Q| >= 2); this is a type-1 configuration among the original blocks,
excluded. If a < a0: choose points x_1, x_2, ... of K greedily, each new point outside every block that contains two
earlier points; each such block meets K in < a0 points, so after j points at most j + C(j,2)(a0 - 2) points are
excluded, and the greedy reaches j points because j + C(j,2) a0 <= k. The C(j,2) blocks through the pairs are distinct
(a block through two pairs would contain three chosen points), a type-2 configuration, excluded. []
(Note: (ii), (iii) are first-moment counts over the original independent blocks, so deletion in (i) does not affect them.)

Corollary (R257). Take k = (log2 m)^3 and R = c (log2 m)^(9/2) log2 log2 m with c chosen so that k <= (R/log R)^(2/3)/4
(Alon-Boppana range). Then a0 = O(log m / log log m), j can be taken about sqrt(k/a0) = Theta(log m sqrt(log log m)),
which satisfies (j - 1) log R >= 2 log m for large m. Hence circuits over {AND2, OR2, NOT} computing CLIQUE(m, (log m)^3)
with at most floor(log2 N) >= 2 log2 m - 4 log2 R - 2 = log2 n - 18 log2 log2 m - O(log log log m) NOT gates
(n = C(m,2)) have size >= 2^(Omega((log m)^(3/2))). Fischer: log2(n+1) NOT gates suffice for polynomial size; the gap is
now O(log log n) NOT gates instead of a factor (R255: 2; R256: 4/3). With R = m^eps and k = m^(eps') one gets
(1 - 4 eps') log2 n... (any (1 - delta) log2 n) with size 2^(m^Omega(1)).
  [Auditor, run 62: MINOR. The count is floor(log2 N) >= (2 - 4 eps) log2 m - 3 = (1 - 2 eps) log2 n - O(1), governed by
  R = m^eps, not by eps'; k = m^(eps') needs eps' < 2 eps / 3 (Alon-Boppana range) and gives size 2^(Omega(m^(eps'/2))).
  Lemma E' applies: a0 = ceil(4/eps), j = ceil(2/eps) + 1 are constants. "Any (1 - delta) log2 n" is correct.]
Structure behind it: on a k-block host, CLIQUE_k is the OR of N copies of CLIQUE(R, k) on disjoint variables; Lemma D'
says that each NOT gate can at best halve the number of copies that still have to be computed monotonically. Fischer's
inverter needs log2(N R^2) = log2 N + 2 log2 R NOT gates for this OR; R257 shows the first log2 N cannot be saved. The
remaining 2 log2 R = O(log log n) NOT gates are exactly the ones a lower bound for P != NP would have to handle inside a
single block, where the input size is polylogarithmic; so R257 does not approach a separation by itself.
Computation (experiments/s33/r1122_dense.py, output r1122_out.txt): random linear families with N0 = m^2/(2R^4) for
(m, R) = (400,3), (800,3), (1500,4), (3000,4), (3000,5) kept N = 947, 3738, 4112, 16403, 6664 blocks after pair deletion
(log2 N above 2 log2 m - 4 log2 R - 2 in all five), and the largest clique of the union graph not inside one block had
size 4, 4, 5, 5, 5 (so (K) holds there for every k >= 6).
Bearing: direct. This answers C1121 in the weaker form (K): N = m^2/polylog(m) with R = polylog(m). C1121 in its
original form (T) is no longer needed for the bound.

## 8. Round 1123: OR-compositions, the residual exponent, and the log log n barrier (R258, F145)

Lemma D0 (OR of disjoint copies). Let g be monotone on r variables and f = OR_N o g on n = N r variables (N disjoint
copies). A circuit over {AND2, OR2, NOT} with T <= floor(log2 N) NOT gates computing f has size >= L_mon(g) - T.
Proof. Lemma D with the copies in place of blocks: split the current set of copies into F1, F2 of sizes floor/ceil of
half. Case A: B(h) = 1 for some h on the F1-variables with g = 0 on every F1-copy (other variables 0); fixing the F1
variables to h makes B identically 1 (monotone), so C_0 computes OR over F2 (the F1 part contributes 0). Case B:
otherwise, on inputs supported on F1, C_1 OR B computes OR over F1 (if every F1-copy is 0 then B = 0 and C_1 = C = 0;
if some copy is 1 then B = 1 or C_1 = C = 1). After T steps one copy survives (others fixed to 0): a monotone circuit of
size <= size + T computes g. [] (No geometry is needed: disjoint variables make every split one-sided. R257 is the
special case where a restriction of CLIQUE to a k-block host realises OR_N o CLIQUE(R, k).)
  [Auditor, run 62: the proof uses g(0) = 0 (case B and the last step fix the other copies to 0). If g(0) = 1 then g is
  the constant 1, L_mon(g) = 0 and the statement is empty, so the lemma holds as stated.]

Theorem (R258). (a) If an explicit family g_r has L_mon(g_r) >= exp(r^(alpha - o(1))), then f = OR_N o g_r with
r = (log n)^(1/alpha + o(1)) needs superpolynomial size with log2 n - (1/alpha + o(1)) log2 log2 n NOT gates. With the
Cavalar-Kumar-Rossman explicit function (monotone circuit size exp(n^(1/2 - o(1))), improving Andreev and Harnik-Raz)
this is log2 n - (2 + o(1)) log2 log2 n. (b) For CLIQUE itself: with the CKR bound n^(Omega(k)) for CLIQUE_k for all
k <= n^(1/3 - o(1)) inside a block (R vertices, k = R^(1/3 - o(1))), superpolynomiality in m needs k log R >> log m,
i.e. R = (log m)^(3 + o(1)); with the k-block families of R257 (N >= m^2/(4R^4)) the number of NOT gates becomes
log2 n - (12 + o(1)) log2 log2 n (R257 had 18 with Alon-Boppana and k = (log m)^3).
  [Auditor, run 62: part (b) is WITHDRAWN by the author's own correction inside the proof below ("Only (a) is claimed");
  the statement is kept here for the record and must not be quoted. The registry row R258 states (a) only.]
Proof. (a) Lemma D0; L_mon(g_r) >= exp(r^(alpha-o(1))) = n^(omega(1)) for r = (log n)^(1/alpha + o(1)) with a suitable
o(1); T = log2 N = log2 n - log2 r. (b) Theorem R257 with L_mon(CLIQUE(R, k)) >= R^(Omega(k)) (CKR) replacing
Alon-Boppana; T >= 2 log2 m - 4 log2 R - 2 and log2 n = 2 log2 m - 1 + o(1); the conditions of Lemma E' hold for
k = R^(1/3 - o(1)) >= (log m)^(1 + o(1)) j-wise as in Section 7 (k grows faster than log^2 m / log R ... note: Lemma E'
needs j with j + C(j,2) a0 <= k and (j - 1) log R >= 2 log m, i.e. k >~ (log m)^3 / (log R)^3 * ... ; with
a0 = 4 log m / log R and j = 2 log m / log R + 1 this needs k >= C (log m / log R)^3, which holds for
k = R^(1/3 - o(1)) when R >= (log m)^(3 + o(1)) since then k >= (log m)^(1+o(1)) and (log m / log R)^3 =
(log m)^3 / (log log m)^3 ... this fails: (log m)^(1+o(1)) < (log m)^3 / (3 log log m)^3). Correction: for (b) take
R = (log m)^(9 + o(1)) so that k = R^(1/3 - o(1)) = (log m)^(3 + o(1)) satisfies Lemma E'; then T >= log2 n -
(36 + o(1)) log2 log2 n, worse than R257. So (b) with CKR does not improve R257 through Lemma E'; the improvement would
need a version of Lemma E' for small k (sharper treatment of type-2 configurations). Only (a) is claimed. []

Lemma F (barrier for restriction-and-halving arguments). Any argument that, after eliminating T NOT gates, leaves a
monotone circuit of size <= poly(size) computing a restriction of f with at most n/2^T free variables cannot give a
superpolynomial lower bound for T >= log2 n - log2 log2 n - O(1): every monotone function on r variables has a monotone
circuit of size <= r 2^r (DNF over minterms), so the residual function needs r >= omega(log n), i.e.
T <= log2 n - log2 log2 n - omega(1).
Consequence. For OR-compositions the residual is (1/alpha) log2 log2 n where alpha is the exponent of the best explicit
monotone circuit lower bound; closing the residual to (1 + o(1)) log2 log2 n is equivalent within this method to a
strongly exponential explicit monotone circuit lower bound exp(Omega(r^(1 - o(1)))) (open; CKR discuss limits of robust
sunflowers), and the last (1 + o(1)) log2 log2 n NOT gates up to Fischer's log2(n + 1) are out of reach of every
halving-type argument (Lemma F; F145).
Bearing: direct. The method now gives the frontier log2 n - (2 + o(1)) log2 log2 n for an explicit function in NP
(assuming the CKR function is in NP, as Harnik-Raz type functions are defined by polynomial-time checkable families;
full text not fetched) and log2 n - (18 + o(1)) log2 log2 n for CLIQUE (R257); P vs NP via negation-limited circuits needs
a genuinely non-halving argument for the last log log n NOT gates.

## 9. Round 1124: depth and formula versions (item 51, R259)

Lemma D0 (depth/formula form). In Lemma D0, case A is a restriction (depth and formula size do not increase) and case B
replaces C by C_1 OR B, where B is the sub-circuit feeding the eliminated NOT gate: depth(C_1 OR B) <= depth(C) + 1; if C
is a formula (fan-out 1), B is a sub-formula disjoint from the rest and C_1 no longer contains it, so
size(C_1 OR B) <= size(C) + 1. Hence, with L^d_t, L^F_t denoting depth and formula size with t NOT gates (fan-in 2):
  depth_T(OR_N o g) >= mdepth(g) - T   and   formula_T(OR_N o g) >= mformula(g) - T   for T <= floor(log2 N).
Theorem (R259). Let PM_r be perfect matching on r-vertex graphs (r^2/2 variables) and f = OR_N o PM_r with
r = (log2 n)^(1 + delta), n = N C(r,2). By Raz-Wigderson, mdepth(PM_r) = Omega(r). Then every fan-in-2 circuit for f
with at most log2 n - (2 + 2 delta) log2 log2 n - 1 NOT gates has depth Omega((log n)^(1 + delta)); f is monotone and in P,
so f is not computed in NC1 with log2 n - (2 + o(1)) log2 log2 n NOT gates (worst case). Formulas: with a monotone formula
lower bound exp(Omega(r^beta)) for an explicit monotone g in P on r variables (e.g. the Pitassi-Robere strongly
exponential monotone formula bounds, beta = 1, if their hard function is in P; not checked in full text), formulas with
log2 n - (1 + o(1)) log2 log2 n NOT gates need superpolynomial size.
Proof. Lemma D0 (depth form) with T <= log2 N = log2 n - log2 C(r,2) >= log2 n - 2 log2 r; depth >= c r - T >=
c (log n)^(1+delta) - log2 n. []
Comparison: Rossman's bound is average-case (correlation) for a function in mSAC^1 with (1/2 - eps) log n NOT gates;
R259 is worst-case for a function in P (monotone, but not in monotone P: perfect matching has superpolynomial monotone
size) with log2 n - O(log log n) NOT gates. For a function in mP use GEN (Raz-McKenzie monotone depth n^(Omega(1)) on
n-variable instances): residual (1/eps') log2 log2 n NOT gates (exponent from Raz-McKenzie, not checked here).
Bearing: direct for NC1 vs P with negations; the residual log log n is again forced by Lemma F (depth analogue: a
monotone function on r variables has monotone depth <= r + log r, so mdepth >> log n needs r >> log n).

## 10. Round 1125: the halving frontier is tight for depth and formulas (R260)

Inputs (abstracts via web search, full texts not fetched):
- Goos-Pitassi (Communication lower bounds via critical block sensitivity, arXiv 1311.2355): a monotone function in NP
  on N bits with monotone depth Omega(N / log N) (lifted Tseitin, a monotone CSP-satisfiability variant); also a
  monotone-P function with monotone depth N^(Omega(1)) via Raz-McKenzie's pebbling transformation.
- Pitassi-Robere (STOC 2017): an explicit monotone function in NP on N variables needing size 2^(alpha N) for monotone
  formulas (and switching networks, real monotone span programs, comparator circuits).
- CCC 2025 (lifting, LIPIcs.CCC.2025.36): monotone formula lower bound exp(Omega(n^(1/3 - eps))) for a function in P.
Theorem (R260). Write T* = log2 n - (1 + o(1)) log2 log2 n.
(a) Depth. f = OR_N o GP_r (GP_r the Goos-Pitassi function, r = (log n)^(1 + o(1)) chosen with r / log r = omega(log n)),
  an explicit monotone function in NP, needs depth omega(log n) (not in NC1) with T* NOT gates.
(b) Formulas. f = OR_N o PR_r (Pitassi-Robere), r = omega(log n) with r = (log n)^(1 + o(1)), needs superpolynomial
  formula size with T* NOT gates; for a function in P (CCC 2025 function) the same holds with
  log2 n - (3 + o(1)) log2 log2 n NOT gates.
(c) Tightness within the method. A monotone function on r variables has monotone depth <= r + ceil(log2 r) + 1 and
  monotone formula size <= r 2^r (DNF over minterms), so any restriction-and-halving argument (Lemma D0 type) leaves
  r >= omega(log n) variables and cannot handle more than log2 n - log2 log2 n - omega(1) NOT gates (Lemma F, depth and
  formula versions). Hence (a) and (b) are optimal for this method up to the o(1) in the coefficient of log log n.
Proof. Lemma D0 (depth/formula form, Section 9) with T = log2 N = log2 n - log2 r: (a) depth >= mdepth(GP_r) - T >=
c r / log r - log2 n = omega(log n) for r = (log n)(log log n) w(n) with w -> infinity slowly; log2 r =
(1 + o(1)) log2 log2 n. (b) formula size >= 2^(alpha r) - T = n^(omega(1)) for r = omega(log n), same r; for the P
function exp(r^(1/3 - eps)) needs r = (log n)^(3 + O(eps)). (c) counting. []
Summary of the negation frontier reached by halving (worst case): circuits size: log2 n - (2 + o(1)) log2 log2 n (CKR,
NP function) and log2 n - O(log log n) for CLIQUE (R257); depth and formulas: log2 n - (1 + o(1)) log2 log2 n for
explicit NP functions (tight for the method), (2 + o(1)) for depth with a P function (R259), (3 + o(1)) for formulas with a
P function, (1/eps) for depth with an mP function (Raz-McKenzie / pebbling exponent eps). Fischer: log2(n + 1) NOT
gates suffice (circuits; also for NC1 per Rossman's remark).
Bearing: direct; it pins down exactly how far the halving method can go (one log log n short of Fischer, coefficient 1
attained for depth and formulas); the last (1 + o(1)) log2 log2 n NOT gates are the whole remaining difficulty.

## 11. Round 1126: halving is a self-reduction (F146); item 51 closed

Notation: L_t(h) = minimum size of a circuit over {AND2, OR2, NOT} with at most t NOT gates computing h; L(h) = L_infinity.
Lemma G (transfer). For monotone g with g(0) = 0, every t >= 0 and N >= 1:
  L_{t + floor(log2 N)}(OR_N o g) >= L_t(g) - floor(log2 N)   and   L(g) <= L(OR_N o g) <= N L(g) + N.
Proof. Apply the step of Lemma D0 only to the first floor(log2 N) NOT gates (each step removes the topologically first
NOT gate; the remaining t NOT gates are untouched, and case A, case B do not create NOT gates); one copy survives with a
circuit of size <= size + floor(log2 N) and <= t NOT gates. The second line: restriction (other copies 0) and direct
construction. []
Lemma H (self-reduction). Let n = N r. By Fischer, L_{ceil(log2(n+1))}(h) <= poly(L(h)) for every h on n variables. Hence
"OR_N o g needs size n^(omega(1)) with log2(n + 1) - c NOT gates" implies, by Lemma G and Lemma F-type counting, only
"g needs size n^(omega(1)) with log2(n + 1) - c - floor(log2 N) ~ log2(r + 1) - c NOT gates", which is the same kind of
statement for g at input size r, with the size bound measured in n = N r. Conversely such a bound for g gives one for
OR_N o g (Lemma G). So the halving method transforms the target at size n into the identical target at size r:
- with r = polylog(n) the transformed target asks for size 2^(omega(r^(1/c))) against about log2 r NOT gates, which by
  Fischer is a general (negation-free) circuit lower bound of exponential type 2^(r^Omega(1)) for an explicit function,
  a stronger statement than NP not in P/poly;
- with r = n^eps it is NP not in P/poly for g at size r.
  [Auditor, run 62: GAP in the wording, repaired in restricted form; see the Auditor revision of run 62 at the end.
  Lemma G is one-directional (a bound for g gives a bound for OR_N o g). The converse used in "implies ... only" and in
  "equivalent" (a small circuit for g with t NOT gates gives a small circuit for OR_N o g with t + log2 N + O(1) NOT gates)
  is not proved in this file. What is proved is Lemma H' of the revision: at Fischer's exact count the halving step
  cannot give more than poly(L(g)), and there the two targets are equivalent.]
In no parameter range does the method reduce NP not in P/poly to something weaker. Recorded as F146; item 51 closed early
(rounds 1124-1126) with R259, R260 (tight halving frontier for depth and formulas) and this self-reduction.
Bearing: direct (negative): the negation-limited route through halving is complete; it cannot give NP not in P/poly by
itself, and the residual log log n NOT gates are equivalent to general lower bounds.

## Auditor revision (2026-12-06, second AI audit, run 62)

Scope: Sections 6 to 11 (rounds 1121 to 1126), blob 149c3421e1 (commit 171f530), read line by
line. Lemma D, Theorem R256, Lemma E, Lemma D', Lemma E' and the Claim (K), Corollary R257, Lemma D0, Theorem R258 (a),
Lemma F, Lemma D0 in depth and formula form, R259, R260, Lemma G: second AI audit: no gap found. All of these are
conditional on the cited theorems, which the auditor could not read (Alon-Boppana; Fischer; Cavalar-Kumar-Rossman;
Raz-Wigderson; Goos-Pitassi; Pitassi-Robere; the CCC 2025 paper) and on the claimed membership of the cited functions in
NP or P. Novelty is not audited.

Findings.
1. MINOR (Section 6, Lemma E; Section 7, Lemma E'): N0 is a floor, so "N >= N0/2" is not literally
   "N >= m^(3/2)/(4R^3)". The slack in the proofs covers it. Lemma E: the expected number of bad configurations is at
   most (3/8) N0, so at least (5/8) N0 >= (5/8)(x - 1) >= x/2 blocks remain, where x = m^(3/2)/(2R^3) >= 32. Lemma E':
   the expected number of violating pairs is at most N0^2 R^4/(4 m^2) <= N0/8, so by Markov with probability >= 1/2 at
   most N0/4 blocks are deleted and N >= (3/4) N0 >= x/2 for x = m^2/(2R^4) >= 3. In Corollary R257,
   floor(log2 N) >= 2 log2 m - 4 log2 R - 3 (one less than written; absorbed by the O(log log log m)).
2. MINOR (Section 6, Corollary): R = c (log2 m)^(9/2) log2 log2 m already satisfies the Alon-Boppana range (as used in
   Section 7); with it R256 gives (3/2) log2 m - 13.5 log2 log2 m - O(log log log m). The stated 15 is correct but not
   the best the argument gives.
3. MINOR (Section 7, last line of the Corollary): bracketed note in place ((1 - 2 eps) log2 n with R = m^eps).
4. MINOR (Section 8, Theorem R258 (b)): withdrawn by its own proof; bracketed note in place.
5. MINOR (Section 8, Lemma D0): g(0) = 0 is used; bracketed note in place.
6. GAP, repaired in restricted form (Section 11, Lemma H and the bearing sentences "identical target", "equivalent to
   general lower bounds"). Lemma G only transfers lower bounds from g to OR_N o g. The reverse implication for fewer
   NOT gates than Fischer's count would need: "L_{t + log2 N + O(1)}(OR_N o g) <= poly(N, L_t(g))", which is not proved
   here (N copies of a circuit with t NOT gates have N t NOT gates, and no polynomial-size construction with t + log2 N + O(1)
   NOT gates is given). The following is what the text supports.

   Lemma H' (auditor). Let g be monotone on r variables with g(0) = 0, N >= 1, n = N r, s = floor(log2 N),
   t_n = ceil(log2(n + 1)), t_r = ceil(log2(r + 1)). Then t_n - s >= t_r. Consequently the bound that Lemma G gives for
   f = OR_N o g against t_n NOT gates, namely L_{t_n - s}(g) - s, is at most L_{t_r}(g) <= poly(L(g), r) (Fischer), and
   for T = t_n the two statements "L_T(f) = n^(omega(1))" and "L(g) = n^(omega(1))" are equivalent.
   Proof. (n + 1)/2^s >= (N r + 1)/N > r, and t_n - s = ceil(log2((n + 1)/2^s)) =: b with 2^b > r, so 2^b >= r + 1 and
   b >= t_r. L_t is non-increasing in t, which gives the second claim with Fischer's theorem. Equivalence: if
   L_{t_n}(f) is superpolynomial then so is L(f) (Fischer: L_{t_n}(f) <= poly(L(f), n)), and L(f) <= N L(g) + N with
   N <= n, hence L(g) is superpolynomial in n; conversely L(g) <= L(f) <=
   L_{t_n}(f) by restriction (g(0) = 0). []
   So, at Fischer's count, halving returns exactly the general circuit lower bound for g measured in n, which is the
   content of F146. For T = t_n - c with c >= 1, Lemma G needs L_t(g) with t >= t_r - c: a negation-limited target of
   the same shape for g; that it is "equivalent to general lower bounds" is not shown (and is not needed for the negative
   conclusion that the method does not make the target easier).

Tests (audits/scripts/audit_r1121_r1126_blocks_orcomp.py, standard library, 4 s in total): function-level dichotomy of
Lemma D on three small block hosts (0 failures) with a negative control violating (T) (fails, as it must);
circuit-level run of the step of Lemma D0 and Lemma G on 1200 explicit circuits with 1 to 5 NOT gates (every
intermediate circuit computes the OR over the surviving copies; NOT count drops by one per step; at most one gate added
per step); Lemma E by direct construction and verification of (L), (T); the deterministic claim inside Lemma E' on 48
small linear families; the arithmetic of Lemmas E, E' and of the range of R257 up to log2 m = 65536.
Details: audits/AUDIT_CLIQUE_NEGATION_LIMITED_CLAUDE.md, Pass 2.
