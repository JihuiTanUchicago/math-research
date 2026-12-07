# Milestone B: statistic filters and dense candidate families (Claude side of the joint plan)

Target (ChatGPT, CLIQUE_FRACTIONAL_MONOTONE_DUAL_CHATGPT.md Section 2): for HALF-CLIQUE (or CLIQUE(m, k)), find
probability measures P, N on graphs with Delta = E_P f - E_N f >= const and alpha + beta = d_s(P,N) + d_s(N,P) =
O((log log n)^C / n) against all monotone circuits of size s = n^c; then Lambda_s(f) >= Omega(n / (log log n)^C) and
milestone B follows. Note: TWO-sided monotone indistinguishability, and P, N need not lie on opposite f-levels.

## 1. Round 1145: the battery (Lemma BAT)
Lemma BAT (necessary conditions). If alpha + beta <= eps (eps = O((log log n)^C / n)) then for every monotone statistic g
of size <= s, |E_P g - E_N g| <= eps. In particular, with exact poly-size monotone circuits for each:
(a) coordinates: |P[x_e = 1] - N[x_e = 1]| <= eps for every pair e;
(b) edge count: sup_tau |P[|x| >= tau] - N[|x| >= tau]| <= eps (Kolmogorov distance of edge counts <= eps);
(c) degrees: for every vertex v and tau, |P[deg v >= tau] - N[deg v >= tau]| <= eps; also for counts of vertices of
    degree >= tau (threshold of thresholds) and more generally every monotone symmetric function of the degree vector;
(d) codegree tails: for every tau, |P[some edge has codegree >= tau] - N[...]| <= eps;
(e) subgraph counts: for every graph H on O(1) vertices and tau, |P[#H >= tau] - N[#H >= tau]| <= eps (monotone
    circuits of size m^(O(|V(H)|)) count copies and threshold them);
(f) closed-walk / reachability statistics: for every ell <= poly(m) and tau, thresholds of the number of closed walks
    of length ell (monotone Boolean matrix powers) and reachability-type properties (e.g. "some vertex reaches its
    copy in the bipartite double cover", i.e. non-bipartiteness of the graph or, by duality, of its complement).
Proof. Each statistic is a monotone Boolean function of the edge variables computable by AND/OR circuits of size
poly(m) (sorting networks for thresholds; matrix products for walks; Warshall for reachability; for (f) applied to the
complement use the dual circuit, swapping AND and OR, which computes the dual monotone function with the same size). []
So P and N must agree, to within eps in Kolmogorov distance, on the laws of every poly-size monotone statistic; random
constructions typically differ by Theta(1/sqrt(n)) in (b) and Theta(1/m) in (c) unless matched exactly (Lemma MC1/MC2,
proofs/STATE_REGIONS_CLAUDE.md), so exact symmetric matching of edge-count and degree laws is a design requirement.

## 2. Round 1145: complement-sparse families and the bipartite obstruction (Lemma CS2)
For HALF-CLIQUE on m vertices write G = complement of H; then f(G) = [alpha(H) >= m/2]. Families with sparse H make
(a)-(c) easy to match (choose H-distributions with the same degree law) and make (e) about small subgraphs of H.
Lemma CS2. If P and N are supported on complements of d-regular graphs H, then f(G) = 1 iff H is bipartite (for regular
H, alpha(H) <= m/2 with equality iff H is bipartite), and the monotone (in G) statistic in (f), the dual of
"H has an odd closed walk" (reachability in the bipartite double cover), has poly(m) size and computes f exactly on
the support. Hence regular complement-sparse families give alpha + beta = Theta(Delta): useless for milestone B, even
though they pass (a)-(e) exactly when P = random bipartite d-regular H and N = random d-regular H of girth >= g
(locally tree-like up to radius g/2 in both).
Proof. Regular-graph independence bound (Hoffman / counting edges out of an independent set) and the double-cover
criterion for bipartiteness; monotone duality preserves circuit size. []
## 3. Candidate family for the next rounds
Irregular complement-sparse quiet planting: H drawn from a sparse random graph model (e.g. random graphs with a
prescribed bounded-degree sequence) and P obtained by quietly planting an independent set of size >= m/2 (or of size k
for CLIQUE(m, k) with k near the typical independence number), so that P and N are contiguous and every statistic
in (a)-(f) has the same law up to small error. Quiet planting yields contiguity (advantage o(1)); milestone B needs
advantage O((log log n)^C / n), so the quantitative question is the rate in contiguity for poly-size monotone
statistics. This must avoid the global obstruction of Lemma CS2 (alpha must not be determined by a reachability-type
property). Relation to the ChatGPT requirement (CLIQUE_GRAPHIC_RANK_DUAL_CHATGPT.md Section 6): in G = complement of a
sparse H, the k-cliques of G are the independent sets of H, which overlap massively and whose blocker sets (vertex
covers of H) grow with m: the family is dense and entangled in their sense.
Bearing: direct (filters any witness pair for milestone B; first obstruction for a natural dense family).

## 4. Round 1146: sparse planting fails quantitatively; the precision scale (computation, Lemmas OBS, SCALE)
Lemma OBS (generalising CS2). If on supp(P) u supp(N) the target f coincides with a monotone function F having monotone
circuits of size s, then alpha + beta >= Delta (take g = F). Hence the support must be a class on which the clique (or
independence) threshold is not computable by poly-size monotone circuits; complements of regular graphs (CS2:
bipartiteness), graphs whose clique threshold reduces to reachability, matching or other monotone-P properties are
excluded. []
Computation (experiments/s39/r1146_planting.py, output r1146_out.txt): H = G(m, 3/m) versus the same model with a
planted independent set of size k = 1.05 * (null greedy size) and density raised on allowed pairs to keep the expected
edge count (standardised mean differences d over T samples): m = 200, 400, 800, 1600: edges d = -0.12, +0.01, -0.02, -0.11
(matched); isolated vertices d = +2.01, +2.77, +4.31, +5.25; degree-1 vertices d = +1.29, +1.57, +2.17, +3.64; max degree
d = +1.37, +1.58, +1.56, +1.71; triangles d = +0.40, +0.35, +0.53, +0.18; greedy independent set d = +5.42, +6.36, +8.91,
+14.49. Naive planting changes the degree law (isolated-vertex d grows like sqrt m) and the cycle law (triangle d stays
of constant order), so it is detected with constant advantage.
Lemma SCALE (precision). The dual target requires alpha + beta = O((log log n)^C / n) = O((log log m)^C / m^2). For
S_m-invariant P, N the degree threshold of a fixed vertex (statistic (c)) forces the per-vertex degree laws to agree
within that precision, and every count of a fixed small subgraph H (statistic (e)) forces its law to agree within it.
In sparse random models the laws of cycle counts are Poisson with means that change by a constant factor under linear-
size planting, and even under quiet planting the finite-size corrections of local laws are of order 1/m, so natural
random planting gives alpha + beta >= Omega(1/m) at best, i.e. Lambda_s = O(m) = O(sqrt n): (1/2) log2 n NOT gates,
worse than halving. Milestone B needs P, N whose small-statistic laws agree EXACTLY (or to second order).
## 5. Round 1146: next candidate, exactly matched pairs (WL-equivalent graphs)
Graphs that are indistinguishable by all counts of small patterns exist with different clique numbers: strongly
regular graphs with equal parameters (Shrikhande versus the 4 x 4 rook's graph, srg(16,6,2,2), clique numbers 3 and 4)
have identical edge counts, degrees, codegrees (lambda, mu) and triangle counts, and families satisfying the t-vertex
condition or being k-WL-equivalent (Cai-Furer-Immerman type) agree on all counts of patterns of treewidth < k. Taking
P, N = random relabellings of two such graphs (or of two families) gives exact matching of statistics (a)-(e). The
remaining question is sharp: can poly-size monotone circuits distinguish k-WL-equivalent graphs with different clique
numbers, for k growing with m? (Reachability-type statistics (f) are WL-captured, so they also fail on such pairs.)
This is the next target; it must avoid Lemma OBS (the family must not have a monotone-P characterisation of the clique
threshold). Bearing: direct.

## 6. Round 1147: Tseitin-Karp pairs (CFI type) match all small statistics exactly (Lemma TS, C1147)
Construction. Base: a 3-regular graph B on N vertices; edge variables; at vertex v the constraint "parity of the three
incident edge variables = c(v)". Karp graph K(B, c): one vertex per (v, local satisfying assignment) (4 per v, m = 4N),
two vertices of different constraints adjacent iff their local assignments agree on shared edge variables. A clique
of size N exists iff the Tseitin system is satisfiable iff sum_v c(v) is even; otherwise the clique number is N - 1
(one constraint dropped). So P = random relabelling of K(B, even), N = random relabelling of K(B, odd) has Delta = 1 for
CLIQUE(m, N) (HALF-CLIQUE after padding with a universal clique, which preserves all statements below).
Computation (experiments/s40/r1147_tseitin_clique.py, output r1147_out.txt), even versus odd:
| base B | m | edges | degrees | triangles | 4-cycles | K4 | clique number | 1-WL | 2-WL | isomorphic |
| K4 | 16 | 48 / 48 | 6 / 6 | 32 / 32 | 60 / 60 | 8 / 0 | 4 / 3 | equal | equal | no |
| K3,3 | 24 | 168 / 168 | 14 / 14 | 416 / 416 | 3834 / 3834 | 336 / 336 | 6 / 5 | equal | equal | no |
| Petersen | 40 | 600 / 600 | 30 / 30 | 4320 / 4320 | 93270 / 93270 | 16000 / 16000 | 10 / 9 | equal | equal | (skipped) |
(For K4 the K4-count differs because K4 = the clique size itself; from K3,3 on, the pattern sizes tested are below the
clique size and all agree.)
Lemma TS (structure; WL part by the CFI argument, stated for use, to be written in full). The pair (K(B, even),
K(B, odd)) is a CFI-type pair: the two graphs differ by a twist along a cycle of B and are locally isomorphic; by the
Cai-Furer-Immerman argument they are indistinguishable by k-WL (hence have equal homomorphism counts from all patterns
of treewidth <= k, hence equal subgraph counts of all patterns whose quotients have treewidth <= k) for k below a
constant times the treewidth of B; for expanders B this is k = Omega(N) = Omega(m). The computation confirms 1-WL and
2-WL equivalence and equal small counts on three bases. [Auditor, run 65: the next sentence is FALSE; Lemma OBS is violated by a poly-size monotone slice separator, d_s(P, N) = 1, and C1147 has a negative answer: see 'Auditor revision (run 65)', Lemma SL and note 5.] Lemma OBS is not violated: on this support the clique threshold
is the Tseitin parity, and lifted Tseitin functions need exponential monotone circuits (Garg-Goos-Kamath-Sokolov 2018:
monotone size n^(Omega(w(F))) for cert of F o IND, w = resolution width, Omega(N) for Tseitin on expanders).
C1147 (the sharpened milestone-B question). For 3-regular expanders B on N vertices (m = 4N), is the advantage of every
monotone circuit of size m^c in distinguishing a random relabelling of K(B, even) from one of K(B, odd) at most
O((log log m)^C / m^2)? A positive answer gives, through the ChatGPT dual (Lambda_s >= (Delta - alpha)/(alpha + beta)),
milestone B: superpolynomial size for CLIQUE / HALF-CLIQUE with log2 n - o(log log n) NOT gates. Known facts point both
ways: all statistics of Lemma BAT agree exactly (WL-captured), worst-case monotone hardness of lifted Tseitin is
exponential, but average-case indistinguishability at precision 1/m^2 against all poly-size monotone circuits is a
much stronger statement (it would follow from a symmetric-circuit-type limitation of monotone circuits on random
relabellings). Bearing: direct (first candidate pair passing the whole battery exactly).

## 7. Round 1148: CFI structure of the Tseitin-Karp pairs (Lemmas TW, DEL, HYB)
Notation: K(B, c) as in Section 6; class(v) = the 4 vertices of constraint v (an independent set); an edge variable
x_{uv} of B is shared by the constraints u and v.
Lemma TW (twist moving). For an edge uv of B, the map that flips the value of x_{uv} in the local assignments of u and
of v is a graph isomorphism K(B, c) -> K(B, c + e_u + e_v). Hence K(B, c) depends up to isomorphism only on the parity
of sum_v c(v) (B connected), and the odd charge can be moved to any vertex.
Proof. Flipping a shared variable consistently in both endpoints preserves agreement on that variable and changes the
parity of both constraints; other agreements are untouched. []
Lemma DEL (deletion isomorphism). For every constraint v, K(B, even) - class(v) is isomorphic to K(B, odd) - class(v).
Proof. By TW move the odd charge to v; deleting class(v) removes the only constraint whose charge differs. []
Computation (experiments/s40/r1148_cfi_checks.py, output r1148_out.txt): deletion isomorphism verified for all 6
constraints (K3,3 base) and all 10 constraints (Petersen base); on the K3,3 base the census of induced 5-vertex subgraphs
(29 isomorphism classes) is identical for even and odd, while the 6-vertex census differs in 26 classes (6 = N, the
clique size: K6 occurs only in the even graph, and induced counts of 6-sets differ by inclusion-exclusion). This matches
the CFI picture: the twist is visible only to patterns of size about the treewidth of B (tw(K3,3) = 3, N = 6); for
expanders B patterns must have size Omega(N) = Omega(m).
Lemma HYB (reduction of the advantage to class-deletion effects). Let P, N be random relabellings of K(B, even),
K(B, odd), C a uniformly random constraint, and X^(-C) the graph X with all edges at class(C) removed. Then
X^(-C) has the same law for X = P and X = N, so for every function g (monotone or not)
  E_P g - E_N g = E[g(P) - g(P^(-C))] - E[g(N) - g(N^(-C))],
and for monotone g both brackets are non-negative "class sensitivities". Iterating over sets S of classes:
E_P g - E_N g = E[g(P) - g(P^(-S))] - E[g(N) - g(N^(-S))] for every non-empty random S. So C1147 is equivalent to: for
every poly-size monotone g, the expected drop of g when a random constraint class is cut out is the same, up to
(log log m)^C/m^2, on the even and on the odd graph. For g = CLIQUE_N the drops are 1 and 0.
Relation to the ChatGPT obstructions (CLIQUE_NOISE_SIGNED_EXCHANGEABILITY_CHATGPT.md): fully edge-exchangeable signed
measures are useless, a vertex-relabelling-invariant law is not excluded; the Tseitin-Karp pair is vertex-invariant
with genuine incidence structure (constraint classes, consistency edges), as required there.
Bearing: direct (C1147 reduced to a class-sensitivity comparison).

## Auditor revision (2026-12-06, second AI audit, run 65)

Scope: Sections 1 to 6 (rounds 1145 to 1147; blob 5510231d19 of commit 3cd4f5a for these sections). Section 7
(round 1148, pushed during the run) is NOT audited. No original text was deleted; one bracketed annotation was inserted
in Lemma TS. Test: audits/scripts/audit_r1142_r1147_chains_filters.py (mode ts).

Lemma SL (slice filter; auditor; the "equal-weight negative control" of CLIQUE_NESTED_CUT_RANK_BUDGET_CHATGPT.md
Section 3, i.e. Berkowitz's slice argument, turned into a member of the battery). Let h be any Boolean function of the
n edge variables with a GENERAL circuit of size s0, and 0 <= w <= n. Then the function
  g_w(x) = 1 if |x| > w,   h(x) if |x| = w,   0 if |x| < w
has a monotone circuit of size <= 2 s0 + O(n^2 log n). Consequently, if d_s(P, N) + d_s(N, P) <= eps at this size:
(g1) for every w and every such h: |P[|x| = w, h = 1] - N[|x| = w, h = 1]| <= 2 eps;
(g2) if the edge counts of P and N lie in a set of W weights: |E_P h - E_N h| <= 2 W eps.
Proof. Push the negations of the circuit to the inputs (both polarities of every gate, size <= 2 s0) and replace each
negated input NOT x_j by the monotone threshold [sum_{i != j} x_i >= w] (n thresholds, O(n log n) gates each). On
|x| = w this threshold equals NOT x_j (x_j = 1: the others sum to w - 1; x_j = 0: to w), so the resulting monotone
circuit C' agrees with h on the slice; g_w = T_{w+1} OR (T_w AND C') is monotone and equals [|x| > w] + [|x| = w] h.
E_P g_w - E_N g_w = (P[|x| > w] - N[|x| > w]) + (P[|x| = w, h = 1] - N[|x| = w, h = 1]); both g_w and T_{w+1} are
monotone of size <= s, which gives (g1); summing (g1) over the W weights gives (g2). []
Consequences. (i) A pair P, N on ONE weight (in particular random relabellings of two fixed graphs with equal edge
numbers, Sections 5 and 6) is eps-indistinguishable by monotone circuits only if it is 2 eps-indistinguishable by
general circuits of polynomial size; if the two isomorphism classes can be told apart in P/poly then d_s(P, N) = 1.
(ii) For f = CLIQUE or HALF-CLIQUE and a witness with Delta >= const: Delta <= 2 W eps unless f has no general
circuits of size s0. So a milestone-B witness (eps = (log log n)^C / n) whose proof does not itself prove
NP not in P/poly must spread the edge counts of P and N over W >= Delta n / (2 (log log n)^C) different weights:
"exact matching of the edge-count law" (end of Section 1) is necessary, but the common law must be almost as broad as
the whole range [0, n]. (Consistent with Fischer's construction, which works slice by slice.)

Notes.
1. Lemma BAT: second AI audit: no gap found (each statistic is monotone of polynomial size; the dual circuit computes
   [complement is bipartite]). Incomplete as a battery: add (g1), (g2).
2. Lemma CS2: second AI audit: no gap found (d >= 1 and m even are needed; counting the d|I| edges leaving an
   independent set I). MINOR: the pair "random bipartite d-regular versus random d-regular of girth >= g" passes
   (a) to (e) exactly only if BOTH are conditioned on girth >= g and the patterns have fewer than g vertices.
3. Lemma OBS: second AI audit: no gap found (one line). By Lemma SL (i) it applies far more often than the text
   assumes: on a single slice "monotone-P characterisation" can be replaced by "characterisation in P/poly".
4. Lemma SCALE: not a proof (the 1/m rate of local laws under quiet planting is asserted). MINOR: "Lambda_s = O(m)"
   should read "such witnesses certify only Lambda_s >= c m". The planting simulation of Section 4 was not re-run.
5. Section 6, Lemma TS and C1147: ERROR. Construction, m = 4N, degree 4N - 10, edge numbers 2N(4N - 10), clique
   numbers N and N - 1 (B connected): confirmed by an independent implementation (K3,3: 6/5, Petersen: 10/9). The WL
   part of Lemma TS is declared unwritten by the file and was not audited. The sentence "Lemma OBS is not violated"
   is false. K(B, even) and K(B, odd) have the same number of edges, and their isomorphism classes are separated by a
   polynomial-time algorithm: the complement has degree 9, so isomorphism to the fixed graph K(B, even) is decidable
   in polynomial time (Luks, bounded degree); for triangle-free B there is an elementary decoder: two vertices of one
   constraint class have 4 common neighbours in the complement, two adjacent vertices of different classes have 2;
   the classes give back B, the complement edges between two adjacent classes split each class into two pairs (the
   two values of the shared variable, up to a common flip), and the sum over the classes of the parity of the
   3-bit label of any of its vertices equals sum_v c(v) mod 2, independently of the flips. Mode ts runs this decoder
   on uniformly random relabellings without access to the labelling: correct on 60/60 copies (K3,3, Petersen, random
   connected triangle-free cubic B with N = 12, 20, 30; even and odd). By Lemma SL (i) there is a MONOTONE circuit
   of polynomial size (exponent not computed; O(n^2 log n) plus twice the decoder) with E_P g - E_N g = 1. So
   d_s(P, N) = 1 for s = m^c with c a fixed constant, the witness gives Lambda_s >= (Delta - alpha)/(alpha + beta) = 0,
   and the answer to C1147 as posed ("every monotone circuit of size m^c") is NO for all c above that constant. GGKS
   lower bounds concern the lifted function on all inputs, not its restriction to two isomorphism classes on one
   slice. The same applies to every pair of Section 5 type (two fixed graphs with equal edge numbers, randomly
   relabelled): it can only work if the two classes are hard to tell apart for general circuits.
6. Section 7 (round 1148; Lemmas TW, DEL, HYB): not audited. Whatever their correctness, they analyse a pair for
   which note 5 gives advantage 1 (in HYB: the class sensitivities of the slice separator differ by 1).
Second AI audit: Lemmas BAT, CS2, OBS no gap found; Lemma TS / C1147: ERROR (candidate refuted by Lemma SL; not
repairable inside one slice).

## 8. Round 1149: consequences of audit run 65 (Lemma SL); Tseitin-Karp candidate withdrawn (F152)
Audit run 65 (other surface) proved Lemma SL (Berkowitz's slice argument as a filter): on one edge-count slice, monotone
circuits of size 2 s0 + O(n^2 log n) simulate general circuits of size s0, so a pair supported on one weight is monotone
eps-indistinguishable only if it is general-circuit 2eps-indistinguishable. The Tseitin-Karp pair has equal edge numbers
2N(4N - 10) and is decidable in polynomial time (Gaussian elimination over F2), so d_s = 1 and C1147 has a NEGATIVE
answer (auditor's decoder: 60/60 random relabellings). Withdrawn: Lemma TS's claim that OBS is not violated, C1147,
and the WL-equivalent-pair candidate of Section 5 (all single-slice). Lemmas TW, DEL, HYB (Section 7) remain true as
statements about the pair but no longer serve milestone B.
Structural consequence (SL (g2)): a milestone-B witness with Delta >= const and alpha + beta <= eps = (log log n)^C / n,
whose proof does not already prove NP not in P/poly, must spread the edge counts of P and N over W >= Delta/(2 eps) =
Omega(n / (log log n)^C) weights, each carrying general-circuit f-mass difference <= 2 eps. Per slice the conditional laws
may be distinguishable (even with constant advantage) because each slice carries mass about 1/W. So witnesses must be
long cross-weight chains (the distributional-chain shape of ChatGPT's criterion), with total f-difference accumulated
across about n / polylog slices, not concentrated in a hard core.
Calibration computation (experiments/s40/r1149_pattern_mc.py, output r1149_out.txt; Petersen base, 400000 placements):
single labelled pattern terms have tiny advantages (e.g. random pattern h = 10, 13 edges: Pr = 0.02605 vs 0.02640;
h = 15: 0.01602 vs 0.01601; K8: 0.00009 vs 0.00005), consistent with Lemma DEL (patterns touching fewer than N classes
have equal counts); irrelevant after SL, since non-pattern monotone circuits simulate the decoder on the slice.

## 9. Round 1150: dense random moving-clique chains in the forced shape (Lemma DC, F153)
Chain (cross-weight, as required by Lemma SL). Fix a planted k-set Q and a background G_i ~ G(m, p_i). P_i = G_i + K_Q;
N_i = P_i with one edge ab of Q removed and a degree-preserving switch (remove cd, add ac, bd; edge count of N_i equals
that of P_i); P_{i+1} = N_i + ab (comparable coupling, eta_i = 0). Each cycle raises the edge count by one, so the chain
crosses about n (p_end - p_start) weights. f(P_i) = 1; f(N_i) = 0 requires that the background has no k-clique, i.e.
clique number of G(m, p) ~ 2 ln m / ln(1/p) < k, i.e. 1 - p > (2 + o(1)) ln m / k.
Per-step triangle advantage. The triangle shift between P_i and N_i is (k - 2)(1 - p)^2 (audit run 65), and the triangle
count of G(m, p) has sd = (1 + o(1)) m^2 sqrt(p^5 (1 - p) / 2) (computation experiments/s41/r1150_triangle_sd.py, output
r1150_out.txt: empirical/approximate sd ratios 0.92-1.05 for m = 100, 200 and p = 0.5, 0.8, 0.9, 0.95). Hence the
monotone triangle-threshold statistic has advantage eps_i >= c k (1 - p_i)^(3/2) / n.
Lemma DC (budget). With densities in [1 - delta, 1 - delta_0] (delta_0 ~ 2 ln m / k), M ~ n delta and
sum_i eps_i >= c k delta^(5/2); the ChatGPT criterion forces only when K sum eps < M - K, hence
K <~ min(n delta, n / (k delta^(3/2))), optimised at delta = k^(-2/5): K <~ n k^(-2/5), subject to delta >= delta_0, i.e.
k >= (2 ln m)^(5/3). The NOT-gate count is then at most log2 n - (2/5) log2 k <= log2 n - (2/3 + o(1)) log2 log2 n.
So, even if NO statistic other than triangle counts helped the distinguisher, dense random moving-clique chains stay at
deficit Theta(log log n) (coefficient >= 2/3). Together with Lemma MC1 (sparse, k = O(log m)) and MC2 (partite), all
random-background moving-clique chains are capped at Theta(log log n): the MC1 gap is closed for the dense regime (F153).
Conditional remark. If, for these parameters, every poly-size general circuit distinguished P_i from N_i (same slice)
with advantage at most the triangle level c k (1 - p)^(3/2) / n (a strong planted-clique-type hypothesis at precision
1/n; SL makes general circuits the relevant per-slice class), the chain would give log2 n - (2/3 + o(1)) log2 log2 n NOT
gates: a better coefficient than the unconditional (4 + eps) of the ChatGPT line, but conditional and still not
milestone B. Bearing: direct (closes the moving-clique family; identifies a conditional constant improvement).

## 10. Round 1151: count-neutral local moves, and the per-step slice barrier (Lemmas PN, SLS; F154)
Lemma PN (no universally count-neutral moves). Let S be a vertex set of a host graph G, and let H, H' be two graphs on S
(the move replaces G[S] = H by H', all other pairs unchanged). If the triangle count of G is the same before and after
the move for EVERY choice of the host edges (as a polynomial identity in the host variables x_uw, u in S, w not in S),
then H = H'.
Proof. For a, b in S and w not in S, the monomial x_aw x_bw occurs in the triangle count exactly with coefficient
[ab in H] before and [ab in H'] after (triangles abw); equality of coefficients for all a, b gives E(H) = E(H'). []
So exact neutrality is only possible in expectation over a random host, not universally (degree-preserving switches
are neutral for all r <= 2 statistics in every host; triangles are the first obstruction).
Neutrality in expectation. Over a host G(m, p) (or a slice of it), the expected shift of the count of any fixed pattern
on r vertices under the move H -> H' is a combination of the differences of the induced j-vertex censuses of H, H'
(j <= r) weighted by host factors; the j = 1, 2, 3 terms vanish when H, H' have the same vertex-by-vertex degree
vector and the same triangle count (these fix all four induced 3-vertex types). The remaining first-order shift of an
r-pattern count is at most the 4-census difference times m^(r-4), against a slice standard deviation of order
m^(r-3/2) (edge-count fluctuation removed), i.e. relative size O(diff4 / m^(5/2)) = o(1/n) for gadgets of size polylog;
the mean-zero fluctuation terms (copies through the |H Delta H'| changed pairs) contribute at second order,
O(|H Delta H'| / n) for threshold tests. Heuristic, not a proof (no uniformity over all monotone statistics).
Computation (experiments/s41/r1151_neutral_gadgets.py, output r1151_out.txt). H = K_k plus random extra edges on s
vertices with omega(H) = k; H' = H after ONE switch (remove ab inside the clique and cd elsewhere, add ac, bd),
|H Delta H'| = 4. Pairs with equal degree vectors, equal edge and triangle counts, equal induced 3-vertex censuses and
omega(H') = k - 1 were found for (k, s) = (4, 9), (5, 11), (6, 13), (7, 15) (3 each, e.g. k = 7, s = 15: 38 -> 38
triangles, census3 [152, 215, 50, 38] equal, census4 L1 difference 72). So count-neutral (to order 3) clique-killing
moves with |Delta| = 4 exist; in the dense moving-clique chain they remove the (k - 2)(1 - p)^2 triangle drift of
Lemma DC.
Lemma SLS (per-step form of Lemma SL). Assume f has general circuits of size s0 (the hypothesis that any proof of a
negation-limited lower bound by the dual method works under, unless it proves NP not in P/poly). For every chain step
(P_i, N_i) and s >= 2 s0 + O(n^2 log n):
  eps_i := d_s(P_i, N_i) >= max_w [ (P_i[|x| > w] - N_i[|x| > w]) + (P_i[|x| = w, f = 1] - N_i[|x| = w, f = 1]) ].
Proof. Apply (g1) of Lemma SL to the pair (P_i, N_i) itself. []
Corollary (F154). In a chain with f(P_i) = 1, f(N_i) = 0 almost surely and equal edge-count laws in each step, if the
common law of step i has maximal slice mass mu_i then eps_i >= mu_i. (a) A step supported on one slice has eps_i = 1
(Lemma SL (i) per step). (b) A step at fixed density (background G(m, p_i), or its slice mixtures of width O(m)) has
mu_i >= c / m, so eps_i >= c / m and the criterion M <= K - 1 + K sum eps_i gives K = O(m) = O(sqrt n): no information.
Hence, in the dual frame, ALL chains built so far (moving cliques on sparse, partite and dense random backgrounds:
MC1, MC2, Lemma DC, and the count-neutral gadget chains above) are useless, and any per-step hardness hypothesis that
would make them work implies CLIQUE not in P/poly, from which milestone B follows directly (every circuit is a
negation-limited circuit). In particular the conditional remark after Lemma DC (round 1150) is VACUOUS and is
withdrawn: its hypothesis already implies the conclusion. (c) A useful chain needs eps_i <= (log log n)^C / n, hence
each single step must spread its edge-count law over at least n / (log log n)^C slices: every step is a mixture over
background densities in a window of width >= (log log n)^(-C) (not just the whole chain, as in Lemma SL (g2)).
Bearing: direct (shape constraint for milestone B witnesses, stronger than SL (g2); removes a vacuous conditional).
Literature: Lemma SL is Berkowitz's slice argument (audit run 65); the per-step application and the vacuity remark were
not found in the search done this round (search: monotone complexity of functions on bands of slices; only slice
results: Berkowitz, Valiant, Wegener; Chen-Guo-Li-Lin-Sun on Fourier concentration of middle slices of
negation-limited circuits).
Open question for the next rounds (C1151). For density-mixture steps of width w = (log log n)^(-C), with count-neutral
gadgets, is d_s(P_i, N_i) = O((log log n)^C / n) against poly-size monotone circuits? The slice trick gives only
mu_i ~ (log log n)^C / n, so SLS does not refute it; a refutation must combine many slices monotonically.

## 11. Round 1152: band simulation (Lemmas SAND, BB2, ASM, SLS-b)
Setting. h is a general circuit (negations pushed to the inputs, size <= 2 s0) computing a MONOTONE f on all inputs;
D_v is Berkowitz's monotone circuit obtained by replacing each literal NOT x_j by Th_v(x - e_j) := [sum_{i != j} x_i >= v].
A band is a set of consecutive slices [w, w + b).
Lemma SAND (sandwich). D_v = f on slice v, D_v <= f on slices below v and D_v >= f on slices above v.
Proof. On |x| = u < v, Th_v(x - e_j) = 0 for every j (the others sum to <= u < v), so each replaced literal is <= the
true NOT x_j; on |x| = u > v, Th_v(x - e_j) = 1 >= NOT x_j. The circuit is monotone in its literals and computes f with
the true literals. []
Lemma BB2 (black-box obstruction, exact). Let D_w, D_{w+1} be any monotone functions with the sandwich properties for
f at w and w + 1, and let G be any set of monotone symmetric functions (functions of |x|). A monotone combination
phi(D_w, D_{w+1}, G) agreeing with f on slices w and w + 1 exists iff NOT both of: (i) some x with |x| = w, f(x) = 1,
D_{w+1}(x) = 0; (ii) some y with |y| = w + 1, f(y) = 0, D_w(y) = 1.
Proof. On slice w the pair (D_w, D_{w+1}) equals (f, <= f), on slice w + 1 it equals (>= f, f); the only type that can
need different values is (1, 0), which needs 1 on slice w (case (i)) and 0 on slice w + 1 (case (ii)); since every
g in G is monotone in |x|, the symmetric part on slice w + 1 dominates that on slice w, so phi(1, 0, G(w)) = 1 forces
phi(1, 0, G(w + 1)) = 1: no phi if (i) and (ii). If (ii) fails, phi = D_w works; if (i) fails, phi = D_{w+1} works. []
Computation (experiments/s41/r1152_band_blackbox.py, output r1152_out.txt): n = 8, w = 3, 300 random monotone f with
random sandwich functions; exhaustive search over all 7581 monotone phi of 5 variables (D_w, D_{w+1}, T_3, T_4, T_5):
obstruction present in 138 trials, phi exists in 162, the two never coincide and never both fail (mismatch counter
300/300 consistent with Lemma BB2). So two neighbouring slice simulators cannot be glued monotonically as black boxes
in general; a monotone two-slice simulation must open the circuit (consistent with Fischer's construction, which spends
one NOT gate per halving of the weight range).
Lemma ASM (assembly). If for every j there is a monotone circuit G_j of size <= S agreeing with f on the band
[j b, (j + 1) b), then f has a circuit of size O((n/b) S + n log n) with ceil(log2(n/b + 1)) NOT gates.
Proof. f = OR_j (G_j AND Th_{j b} AND NOT Th_{(j+1) b}). The L = n/b thresholds Th_{jb} are a sorted chain; Fischer's
inverter (Fischer 1975; Beals-Nishino-Tanaka size O(L log L)) produces all their negations with ceil(log2(L + 1)) NOT
gates. []
Corollary (band hardness thresholds). (a) With R255 (CLIQUE(m, (log m)^3) needs size 2^(Omega((log m)^(3/2))) with
at most log2 m - 4.5 log2 log2 m - O(1) NOT gates), ASM gives: some band of width b >= C m (log m)^(4.5) (C an absolute
constant) on which every monotone circuit agreeing with CLIQUE(m, (log m)^3) has size 2^(Omega((log m)^(3/2))) (the
assembly overhead is polynomial). (b) Contrapositively, milestone B (superpolynomial size with log2 n - g(n) NOT gates,
g = o(log log n)) implies that for every such g some band of width 2^(g(n) - O(1)) [Auditor, run 66: read 2^(g(n) + 1); ASM needs ceil(log2(n/b + 1)) <= log2 n - g, i.e. b >= 2^(g+1) up to rounding; see 'Auditor revision (run 66)'] = (log n)^(o(1)) has superpolynomial
monotone band complexity for CLIQUE; Berkowitz gives polynomial complexity for b = 1. So the band-hardness threshold b*
of CLIQUE lies in [2, C sqrt(n) polylog n], and milestone B needs b* <= (log n)^(o(1)).
Lemma SLS-b (SLS with cheap bands). If f agrees on a band B = [w, w + b) with a monotone circuit of polynomial size,
then for every chain step eps_i >= (P_i[|x| >= w + b] - N_i[|x| >= w + b]) + (P_i[B, f = 1] - N_i[B, f = 1]).
Proof. g = Th_{w+b} OR (Th_w AND G_B) is monotone, equals 1 above B, f on B, 0 below. []
Consequence for C1151. A step whose f-difference is spread over n/(log log n)^C slices gains nothing from cheap bands of
width b only if b <= (log log n)^(C') or the bands carrying the f-difference are band-hard: the ChatGPT witness must
live on slices where CLIQUE has band complexity superpolynomial already at width (log log n)^(O(1)). Hence C1152 below
is a necessary condition for both milestone B (Corollary (b)) and the C1151 programme.
Bearing: direct (identifies the band-hardness threshold b* as the quantity milestone B is about; black-box gluing
excluded by BB2). Literature: Lemma SAND and ASM are implicit in Berkowitz and Fischer (slice argument, inverter);
BB2 and the corollary as stated were not found in this round's search (slice functions, negation-limited, Fischer,
Beals-Nishino-Tanaka, Jukna); novelty uncertain, likely folklore for (a).

## 12. Round 1153: strip simulation by downward extension (Theorem BAND) and the size-deficit barrier
Restricted gluing (computation experiments/s41/r1153_restricted_glue.py, outputs r1153_out.txt, r1153_out2.txt). With
the criterion "a monotone phi of generators g agrees with F on a set iff no pair u, v with F(u) = 1, F(v) = 0,
g(u) <= g(v)", random two-sided sandwich functions (n = 7, w = 3, 200 trials): generators {D_w, D_{w+1}, thresholds}
glue in 116/200 trials (two-sided slack; 115/200 with one-sided slack), but adding the restricted copies
D_v(x|_{i <- 0}), D_v(x|_{i <- 1}) glues in 200/200 (also with two-variable restrictions). The obstruction of Lemma BB2
is an artefact of forbidding restrictions; the separating generator is D_{w+1}(x|_{j <- 1}) with j in v \ u. This leads
to an explicit small construction.
Theorem BAND. Let f be monotone with a general circuit of size s0 (negations at the inputs). For every band [w, t] of
consecutive slices there is a monotone circuit G_{[w,t]} of size (n + 1)^(t - w) (2 s0 + O(n^2 log n)) agreeing with f
on all slices w, ..., t. Consequently f has circuits with ceil(log2(n/b + 1)) NOT gates and size n^(O(b)) s0 for
every b (Lemma ASM).
Construction (downward extension). G_{[t,t]} = D_t; for w < t:
  G_{[w,t]} = (Th_{w+1} AND G_{[w+1,t]}) OR (D_w AND Th_{n-w}(G_{[w+1,t]}(x|_{1 <- 1}), ..., G_{[w+1,t]}(x|_{n <- 1}))).
Proof. Monotone: restrictions to constant 1 and thresholds of monotone functions are monotone. Slices w+1..t: Th_{w+1} = 1
and G_{[w+1,t]} = f there, so G >= f; if f(v) = 0 with |v| = w + c (1 <= c <= t - w), then for the w + c indices
j in v, v|_{j <- 1} = v and G_{[w+1,t]}(v) = 0, so at most n - w - c < n - w of the arguments of the threshold are 1 and
the second term is 0: G = f. Slice w: Th_{w+1} = 0 and D_w = f; if f(u) = 1, then for the n - w indices j not in u,
u + e_j lies on slice w + 1 where G_{[w+1,t]} = f(u + e_j) = 1 (monotonicity of f), so the threshold is 1 and G = 1;
if f(u) = 0 then D_w(u) = 0. Size: each step uses n restricted copies of the previous circuit, one D_w and one
threshold. []
Computation (experiments/s41/r1153_band_construction.py, output r1153_out3.txt): n = 8, 200 random monotone f with
random two-sided sandwich functions D_v for all v, every band [w, t] (0 <= w < t <= 7) built by downward extension:
5400 bands checked, 0 failures (agreement on the band and monotonicity).
Corollary (size-deficit barrier). Let f = CLIQUE or HALF-CLIQUE and suppose a lower bound L(n) holds for circuits with
log2 n - g(n) NOT gates. If f has general circuits of size s0 = poly(n), Theorem BAND with b = 2^(g - O(1)) [Auditor, run 66: read b = 2^(g + 1); with b = 2^(g - c) the circuit has about log2 n - g + c NOT gates, too many; the size bound n^(O(2^g)) is unchanged] gives
circuits with that many NOT gates and size n^(O(2^g)) poly(n). Hence any proof of L(n) > n^(C 2^(g(n))) (C large)
proves NP not in P/poly. In particular: (a) g = O(1) (log2 n - O(1) NOT gates) can only give polynomial bounds unless
NP not in P/poly (this case is Kardes's Thm 5.2: monotone functions in P/poly have polynomial circuits with
ceil(log n) - c NOT gates); (b) a lower bound 2^((log n)^(1 + delta)) needs deficit g >= delta log2 log2 n - O(1); (c) at
milestone-B deficits g = o(log log n) the provable lower bounds are at most 2^((log n)^(1 + o(1))) (quasi-polynomial
of exponent 1 + o(1)) unless the proof proves NP not in P/poly. So milestone B, if true without proving
NP not in P/poly, is a statement about lower bounds of size between n^(omega(1)) and n^((log n)^(o(1))).
Consequences for C1152 and C1151. b* (band-hardness threshold) tends to infinity: every band of constant width is cheap
(and width b costs at most n^(O(b)) s0). By Lemma SLS-b, in the dual frame a witness step's f-difference must be spread
so that every band of width b has mass difference <= eps_i whenever the test size covers n^(O(b)) s0; for a fixed
polynomial test size this is a constant b, so the shape constraint of SLS improves only by constant factors.
Converse of ASM: not proved (band hardness at width b does not obviously give a bound for circuits with
log2(n/b) - O(1) NOT gates, because NOT-gate inputs of a general circuit are not weight-determined).
Bearing: direct (quantitative barrier on milestone-B lower bounds: sizes above n^(O(2^g)) at deficit g need
NP not in P/poly). Priority: the constant-width case is Kardes's Thm 5.2 (and his Section 5 strip simulations, cited
in proofs/MONOTONE_SPARSE_HAMMING_BALL_SIMULATION_CHATGPT.md, not readable here); the downward-extension construction
and the n^(O(b)) trade-off as a barrier for milestone B were not found in this round's search (slice functions,
multislices in secret sharing, Berkowitz, Wegener) but may be in Kardes Section 5; no priority claimed.

## Auditor revision (2026-12-06, second AI audit, run 66)

Scope: Section 7 (round 1148) and Sections 8 to 12 (rounds 1149 to 1153), blob d817482e71 of commit 0773978. No
original text was deleted; two bracketed annotations were inserted (Section 11 Corollary (b), Section 12 Corollary).
Test: audits/scripts/audit_r1148_r1153_bands.py (modes tw, band, nots, mass). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md.

1. Lemmas TW, DEL, HYB (Section 7): second AI audit: no gap found (B simple and connected; in HYB "edges at class(C)
   removed" leaves 4 isolated vertices, which does not affect the equality of laws). They concern the withdrawn pair.
2. Section 9, Lemma DC: not a proof but a budget computation resting on two unproved inputs: (i) "advantage of the
   triangle threshold >= c k (1 - p)^(3/2) / n" is mean shift divided by standard deviation and needs a local limit
   statement for the triangle count under the coupling; (ii) the chain "P_{i+1} = N_i + ab" does not have a G(m, p_{i+1})
   background (it is G_i with cd removed and ac, bd added), so the chain as defined is not the family whose statistics
   are used. The arithmetic (sum eps >= (2/5) c k delta^(5/2), delta = k^(-2/5), k >= (2 ln m)^(5/3), coefficient 2/3)
   was rechecked: no error. Since the conclusion is an upper bound on what the chain can give and Corollary F154 (b)
   supersedes it under CLIQUE in P/poly, nothing depends on it. Read "Lemma DC" as "heuristic DC".
3. Lemma PN: no gap found (needs at least one vertex outside S). Lemma SLS: no gap found; it follows from the
   function g_w of Lemma SL directly, not from (g1) (which has a factor 2). Corollary F154 (a), (b), (c): no gap
   found; (b) checked numerically: m * max_w Pr[Bin(n, p) = w] = 1.13, 1.88, 5.68 for p = 0.5, 0.9, 0.99 (mode mass);
   "f(N_i) = 0 almost surely" holds for the moving-clique chains only with probability 1 - o(1), which changes eps_i
   by that o(1) term and must be made explicit if the bound is ever used at precision 1/m.
4. Lemmas SAND, BB2, ASM, SLS-b (Section 11): no gap found. Tested with GENUINE Berkowitz circuits (n = 7, 120 monotone
   functions, three kinds of circuits with negations at the inputs, 53 of them with two-sided slack): SAND and
   monotonicity 960/960; the criterion of BB2 agrees with the exact gluing criterion in 840/840 neighbouring pairs,
   and the obstruction (i) and (ii) does occur for genuine circuits (134 pairs), not only for the random sandwich
   functions of the author's script. MINOR: Corollary (b), width 2^(g + 1) instead of 2^(g - O(1)) (annotated).
5. Theorem BAND (R262): second AI audit: no gap found. The proof was checked step by step and the construction was
   run on genuine Berkowitz circuits: 3360 bands (all 0 <= w < t <= 7, n = 7), 0 failures of agreement or monotonicity.
   Remarks. (a) The proof uses only D_w = f on slice w, monotonicity of D_w and of f; the sandwich inequalities are not
   needed. (b) Size: S(w) = (n + 1) S(w + 1) + (2 s0 + O(n^2 log n)) gives the stated bound times (1 + 1/n), harmless.
   (c) The author's script covers t = 2, ..., 7 only (27 bands per function, 5400 = 200 * 27), not "all 0 <= w < t <= 7".
   (d) Corollary: b = 2^(g + 1) (annotated); "C large" depends on the exponent of s0, so for bounded g the statement
   is "superpolynomial", as in (a) of the corollary. (e) The attribution to Kardes (Thm 5.2 and Section 5) was NOT
   checked: the source is not in the repository.
Second AI audit: Sections 7, 10, 11, 12 no gap found (two constants corrected); Section 9 is heuristic (see 2).


## 13. Round 1154: cost of one downward-extension step (Lemma RL); comparison with sparse strips
Lemma RL (restriction lower bound for one extension step). Fix w and a band [w+1, t]. Consider monotone combinations
phi of: symmetric monotone functions, D_w (any monotone function equal to f on slice w), and G(x|_{j <- 1}) for j in a
set J of coordinates, where G is any monotone function equal to f on [w+1, t] (arbitrary monotone values elsewhere,
subject only to the sandwich inequalities). If |[n] \ J| >= 2 (and n - 2 >= w + 1), there are f and admissible
off-band values for which no phi agrees with f on slices w and w + 1.
Proof. Pick k, l not in J, a w-set u avoiding k, l with some i in u, and put v = u - i + k + l (|v| = w + 1); let
f = up(u) (single minterm u), so f(u) = 1, f(v) = 0. Off-band values: D_w = 1 above slice w (maximal overestimate),
G = 0 on slice w (minimal underestimate) and 1 above slice w + 1. Then the symmetric part at v dominates that at u
(|v| > |u|); D_w(v) = 1 >= D_w(u); for j in J with j in v: v|_{j <- 1} = v, G(v) = 0, and j in u (since k, l not in J),
so u|_{j <- 1} = u and G(u) = 0 (slice w); for j in J not in v: G(v + e_j) = 1 (slice w + 2). So every generator is at
least as large at v as at u, and phi(v) >= phi(u) for every monotone phi. [] [Auditor, run 67: GAP for t >= w + 2, repaired. "G = 1 above slice w + 1" is admissible only for t = w + 1; for t >= w + 2, G(v + e_j) = f(v + e_j) = 0 for f = up(u), and a gluing then exists (n = 6, 7 checked). Take instead f = [x contains u] OR [x strictly contains v] (the function of Lemma CNT); also w >= 1 is needed. See 'Auditor revision (run 67)', item 1.]
Computation (experiments/s41/r1154_extension_J.py, output r1154_out.txt; n = 7, w = 3): adversarial instance
f = up({0, 1, 2}): the gluing exists exactly for the sets J whose missing coordinates contain at most one coordinate
outside u (all 7 sets missing one coordinate, all 15 pairs meeting u, and so on), as Lemma RL predicts; random
instances usually need few copies (minimal |J| histogram over 150 trials: 0: 90, 1: 37, 2: 21, 3: 1, 4: 1), so the
n - 1 bound is a worst-case phenomenon. Consequence: in schemes that only restrict single coordinates to 1 and
combine monotonically, each slice of a middle strip costs a factor about n, matching Theorem BAND; a 2^(O(b)) poly
middle-strip simulator must use other substitutions (whole colour classes, as in ChatGPT round 16, or non-restriction
gadgets).
Comparison with ChatGPT round 16 (proofs/MONOTONE_SPARSE_STRIP_EFFICIENCY_BARRIER_CHATGPT.md): strips of inputs of
support <= D cost (D+1)^(2w + O(1)) poly(n, u) by colour-coding the support into D^2 colours and deleting colour classes;
for middle strips (D = Theta(n)) this is n^(O(w)) poly, the same order as Theorem BAND. CLIQUE / HALF-CLIQUE hard
instances sit on middle slices, so the barrier of R262 is not improved there. Open (item 58): is there a
2^(O(b)) poly(n, s0) monotone simulator for middle strips? A YES would move the size-deficit barrier to 2^(O(2^g)) poly
and confine milestone B (without proving NP not in P/poly) to deficits g >= log2 log2 log2 n - O(1) [Auditor, run 67: ERROR, read g >= log2 log2 n + omega(1): 2^(O(2^g)) poly(n) is superpolynomial only if 2^g / log n is unbounded; so a YES would leave NO superpolynomial bound at any milestone-B deficit g = o(log log n) without proving NP not in P/poly; item 2 of 'Auditor revision (run 67)'] for any
superpolynomial bound of the form n^(omega(1)) with explicit rate.
Bearing: calibration of R262 (explains the n per slice in the restriction scheme); direct for item 58 target (i).

## 14. Round 1155: unconditional lower bounds for strip simulation (Lemma SLB)
Question (item 58 (i)): what is the worst-case monotone cost S(b) of agreeing with a monotone f of polynomial general
size on a strip of b consecutive slices? Theorem BAND: S(b) <= n^(O(b)) s0. Lemma RL: single-restriction schemes need a
factor ~n per slice. Here: a lower bound valid for EVERY monotone circuit, from R258 and Lemma ASM.
Lemma SLB. Let g be monotone on r variables, f = OR_N o g (N disjoint copies, n = N r), t = floor(log2 N), and
b = ceil(n / (2^t - 1)) (so r < b <= 2r + 1 for N >= 2) [Auditor, run 67: MINOR, b <= 2r + 1 holds iff r <= 2^t - 1 or so; in general only r < b <= 3r (N = 3, r = 2: b = 6); harmless]. For the aligned partition of [0, n] into strips of width b,
some strip I satisfies
  L_mon(f restricted to agree on I) >= (L_mon(g) - t - O(n log n)) / (n/b + 1).
Proof. If every aligned strip had a monotone agreeing circuit of size < S, Lemma ASM (ceil(log2(n/b + 1)) <= t NOT
gates, since n/b + 1 <= 2^t) gives a circuit for f with at most t NOT gates and size < (n/b + 1) S + O(n log n); R258
says every such circuit has size >= L_mon(g) - t. []
Instance (explicit, in P). Tardos's function on v-vertex graphs (r = C(v, 2) inputs; computable in polynomial time via
the Lovasz theta function; monotone complexity exp(Omega((v / log v)^(1/3)))) gives, for f = OR_N o Tardos_v and
b ~ 2r ~ v^2: some strip of width b needs monotone size >= exp(b^(1/6 - o(1))) / n. Hence:
(a) for an explicit monotone f in P, strip hardness (superpolynomial monotone strip complexity) holds unconditionally
    at width b = (log n)^(6 + o(1)); the band-hardness threshold of C1152 for this f is <= (log n)^(6 + o(1));
(b) no general strip simulation theorem of the form S(b) <= poly(n, s0) b^(O(1)) (or 2^(o(b^(1/6 - o(1)))) poly) exists;
    the true worst-case cost lies between exp(b^(1/6 - o(1))) / n and n^(O(b)) s0. A 2^(O(b)) poly simulator is not
    excluded; a better exponent alpha for an explicit monotone function in P with monotone size exp(r^alpha) moves the
    lower bound to exp(b^(alpha - o(1))) / n.
(c) Strip hardness at polylogarithmic width is therefore NOT a P vs NP-strength statement by itself (it holds for
    functions in P); for CLIQUE, milestone B needs strip hardness at width (log n)^(o(1)) (Corollary of Section 11 with
    the audit correction b = 2^(g + 1)), which is below every width reached by this transfer (the transfer only reaches
    widths >= r where L_mon(g) is superpolynomial, i.e. r >= (log n)^(1/alpha)).
Bearing: calibration of the strip-cost question (item 58 (i)): it bounds the exponent from below by a power of b and
shows that the window relevant to milestone B (widths (log n)^(o(1))) is exactly where no unconditional transfer from
monotone lower bounds reaches. Literature: Jukna (IPL 2004, ECCC TR01-058) proves superpolynomial bounds for explicit
monotone functions in P with log n - O(log log n) negations; Lemma SLB is its strip form via Lemma ASM; not found
stated as a strip-simulation lower bound in this round's search.

## 15. Round 1156: middle strips inherit R263 (Lemma PAD); threshold-count steps need Omega(n) raise sets (Lemma CNT, F155)
Lemma PAD (padding). Let f be monotone on n variables and f'(x, y) = f(x) on 2n variables (y ignored). If some strip
[a, a + b) of f (a <= n) needs monotone agreeing circuits of size S, then the CENTRAL strip [n, n + b) of f' needs
size >= S.
Proof. Let G agree with f' on |x| + |y| in [n, n + b). Fix y0 with |y0| = n - a (0 <= n - a <= n). Then G(., y0) is
monotone in x and agrees with f on |x| in [a, a + b). []
So R263 holds for central (middle) strips: for an explicit monotone function in P (OR-composition of Tardos's function,
padded), the central strip of width b needs monotone size exp(b^(1/6 - o(1))) / n. The "sparse versus middle"
distinction (ChatGPT round 16: sparse strips cost (D+1)^(O(w)) poly) is therefore not intrinsic: middle strips of a
padded function contain arbitrary strips of the original.
Lemma CNT (threshold-count extension steps). Consider one downward-extension step
  Z(x) = Th_theta( G(x OR B) : B in F )
for a family F of raise sets (multi-coordinate substitutions x_B := 1; F = singletons is Theorem BAND), where G agrees
with f on [w + 1, t] and is otherwise arbitrary monotone (in particular 0 at points of slice w). If Z equals 1 on all
positives of slice w and 0 on all negatives of slice w + 1 for every monotone f, then, with c(x) = #{B in F : B
subset of x},
  min_{|v| = w+1} c(v) > max_{|u| = w} c(u),   hence   |F| >= 1 / max_s Delta_s,  Delta_s = s (w)_{s-1} / (n)_s.
Proof. Given u (slice w) and v (slice w + 1) with u not contained in v, take f = [x contains u] OR [x strictly
contains v]: monotone, f(u) = 1, f(v) = 0, and every proper superset of v is positive. Adversarial off-band values:
G(u) = 0 (u lies below the band of G) and G = 1 above t. Then the count at u is at most |F| - c(u) (sets B inside u
give G(u) = 0) and the count at v equals |F| - c(v) (B inside v gives G(v) = f(v) = 0; any other B gives a proper
superset, value 1 inside the band and 1 above it). So |F| - c(u) >= theta > |F| - c(v) for all such pairs; every v
has some u not contained in it, so max c on slice w < min c on slice w + 1 [Auditor, run 67: this step does not follow from pairs with u not contained in v (families satisfying only those pairs can have max = min); correct argument: theta and F do not depend on f, so use f_1 = up(u) for the first inequality and f_2 = [x strictly contains v] for the second, for arbitrary u and v; item 3 of 'Auditor revision (run 67)']. Averaging over uniform u, v:
E c(v) - E c(u) = sum_B Delta_{|B|} >= 1. []
At middle density w = n/2: max_s Delta_s = (1 + o(1))/n (attained at s = 1, 2), so |F| >= (1 - o(1)) n: raising whole
colour classes does NOT reduce the branching below n. Near the top (w = rho n, rho -> 1): max_s s rho^(s-1) is about
1/(e rho ln(1/rho)), so |F| can drop to about e (n - w): the complement-sparse regime, mirroring ChatGPT round 16.
Computation (experiments/s41/r1156_count_families.py, output r1156_out.txt): averaging bound n = 100, w = 50: 99.0;
w = 80: 47.6; w = 95: 11.9; n = 1000, w = 500: 999.0; w = 900: 256.8; w = 990: 25.7. Exhaustive minimal |F|: n = 5,
w = 2: 5 (bound 5.00); n = 6, w = 3: 6 (5.00); n = 6, w = 4: 4 with four 3-sets (3.33), fewer than the 6 singletons;
n = 7, w = 5 (sets of size <= 2): 7 (3.50).
F155. The complement colour recursion for middle strips (raising whole colour classes under a promise on the positions
to be raised) fails inside threshold-count extension steps: by Lemma CNT each step needs at least (1 - o(1)) n raise
sets at middle density, whatever their sizes. A 2^(O(b)) poly middle-strip simulator, if it exists, must combine the
restricted copies non-linearly (not by a single threshold of counts) or use substitutions other than raising.
Window after this round: worst-case middle-strip cost between exp(b^(1/6 - o(1)))/n (PAD + R263) and n^(O(b)) s0
(R262).
Bearing: calibration for item 58 (i) (direct for the size-deficit barrier: it stays at n^(O(2^g)) unless a non-linear
combination scheme is found).

## 16. Round 1157: restriction circuits are degenerate without size accounting (Lemma DEG, F156); R263 exponent 1/3
Definition. A restriction circuit for a strip I of a monotone f is a monotone phi(g_1, ..., g_N) whose inputs are
restricted slice simulators g = D_v(x|_rho) (rho fixes some coordinates to constants; D_v is any monotone function equal
to f on slice v, adversarial elsewhere subject to monotonicity), required to agree with f on I.
Lemma DEG. If phi is unrestricted, N <= n generators suffice for every f and I; hence no lower bound on the NUMBER of
restricted copies (in particular no n^(Omega(b))) can hold in this model, whatever the off-slice adversary.
Proof. For a relevant coordinate i (f depends on x_i) pick y with y_i = 0, f(y) = 0, f(y + e_i) = 1 and put v = |y| + 1.
The generator g_i(x) = D_v(rho_i(x)), with rho_i fixing every coordinate j != i to y_j, equals D_v(y) when x_i = 0 and
D_v(y + e_i) = f(y + e_i) = 1 when x_i = 1; D_v(y) <= ... is adversarial below slice v, but D_v(y) <= D_v(y + e_i) and,
taking the slice simulator of SAND (D_v <= f below v), D_v(y) <= f(y) = 0. So g_i = x_i, and phi = f (as a monotone
formula in the x_i) agrees with f everywhere. For an arbitrary adversarial D_v below v (only monotone), replace v by
the slice of y: g_i(x) = D_{|y|}(rho_i(x)) at x_i = 0 equals f(y) = 0, and at x_i = 1 is >= f(y + e_i)... (overestimate
above, value 1 if adversarial) so g_i = x_i again. [] [Auditor, run 67: ERROR in this last sentence and in "whatever the off-slice adversary": a merely monotone D may be 0 above its slice and 1 below. For f = Th_k every D_v that is the maximal monotone extension below slice v and the minimal one above is CONSTANT, so no restriction circuit exists at all. Lemma DEG holds for simulators with the sandwich property (first half of the proof); item 4 of 'Auditor revision (run 67)'.]
Consequence (F156). Lower bounds for strip simulation in any "copies of slice simulators" model must charge the size of
the combining circuit; with that charge the model is ordinary monotone circuit complexity of the strip, whose best
lower bounds come from monotone lower bounds through R263. Lemmas RL and CNT remain meaningful only for their
restricted combination rules (single threshold; one step), and the n^(O(b)) versus 2^(O(b)) question for middle strips
is a genuine monotone lower-bound question for functions in P/poly restricted to strips.
R263 with a better exponent. de Rezende and Vinyals (2025, cited in arXiv 2512.19515) give a monotone function in P
with monotone circuit size 2^(n^(1/3 - o(1))). Inserting it as g in Lemma SLB (and Lemma PAD for central strips):
for an explicit monotone function in P, some (central) strip of width b needs monotone size exp(b^(1/3 - o(1))) / n,
and strip hardness holds unconditionally at width b = (log n)^(3 + o(1)) (previously exponent 1/6, width
(log n)^(6 + o(1)), from Tardos). Window for worst-case middle strips: exp(b^(1/3 - o(1)))/n to n^(O(b)) s0. (Cavalar,
Kumar, Rossman 2022 reach exp(n^(1/2 - o(1))) for an explicit monotone function, not stated to be in P; if it were in
P/poly the exponent would be 1/2.)
Bearing: calibration (strip-cost window); identifies that item 58 (i) cannot be settled in a copy-counting model.

## 17. Round 1158: exact band characterisation of circuits whose NOT gates read symmetric functions (Theorem SNC)
Definition. A circuit over {AND2, OR2, NOT} is symmetric-NOT if the input of every NOT gate, as a function of x, is
symmetric (depends only on |x|). Fischer's inverter, Lemma ASM and Theorem BAND (R262) produce such circuits.
Theorem SNC. Let f be monotone.
(a) If f has a symmetric-NOT circuit of size s with t NOT gates, then [0, n] splits into at most 2^t bands (consecutive
    weights) on each of which f agrees with a monotone circuit of size <= s.
(b) If [0, n] splits into L bands on each of which f agrees with a monotone circuit of size <= S, then f has a
    symmetric-NOT circuit with ceil(log2 L) NOT gates and size O(L S + n log n).
So, up to polynomial factors, minimum symmetric-NOT size with t NOT gates = min over partitions into 2^t bands of the
maximal monotone band complexity (sum <= 2^t times max).
Proof. (a) Let q_i be the input of the i-th NOT gate (topological order) and z_i = NOT q_i; all are functions of |x|.
Let S_i be the set of weights at which (z_1, ..., z_i) changes. Between consecutive points of S_{i-1} the z_j (j < i)
are constant, and q_i is computed by a subcircuit monotone in (x, z_1, ..., z_{i-1}); as a symmetric function that is
monotone in x on that interval, q_i is nondecreasing in the weight there, so it changes at most once per interval:
|S_i| <= |S_{i-1}| + (|S_{i-1}| + 1), |S_0| = 0, hence |S_t| <= 2^t - 1. On each of the <= 2^t bands between points of
S_t all z_i are constants c_i; substituting them gives a monotone circuit of size <= s agreeing with f on the band.
(b) Lemma ASM with L - 1 internal boundaries: the sorted thresholds Th_{boundary} are inverted by Fischer's inverter with
ceil(log2 L) NOT gates whose inputs are functions of the thresholds, i.e. symmetric. []
Computation (experiments/s41/r1158_symmetric_not.py, output r1158_out.txt): random symmetric-NOT skeletons (q_i
monotone in (weight, z)), n = 20, 60, 200, t = 1..6, 300 trials each: the number of breakpoints never exceeds 2^t - 1;
it is attained for t <= 3 (1, 3, 7) and for larger t random skeletons stay far below (e.g. n = 200, t = 6: 13 versus 63);
Fischer's inverter attains the bound.
Consequences. (1) For symmetric-NOT circuits the converse of Lemma ASM HOLDS exactly: band hardness for every partition
into 2^t bands is equivalent to superpolynomial symmetric-NOT size with t NOT gates. (2) Milestone B restricted to
symmetric-NOT circuits is exactly the statement "for t = log2 n - g, g = o(log log n), every partition of [0, n] into
2^t bands (average width about 2^g = (log n)^(o(1))) contains a band of superpolynomial monotone complexity for
CLIQUE"; R262 bounds such complexity by n^(O(2^g)) s0. (3) The whole remaining difficulty of the converse of ASM for
general circuits is NOT gates reading non-symmetric functions (R255-R258 exploit exactly those, through restrictions to
subgraphs rather than weights). (4) For symmetric-NOT circuits and the explicit P function of R263, Lemma SLB gives a
hard band only in the aligned partition; a lower bound for every partition needs the hardness to hold for every band
position (open; Lemma PAD gives central positions).
Bearing: direct (item 58 (ii) solved for the symmetric-NOT class; isolates non-symmetric NOT inputs as the gap).
Literature: Markov/Fischer counting of alternations is classical; Blais et al. (structural decomposition) and the
negation-limited literature found in this round's search do not state the band characterisation; no priority claimed.

## 18. Round 1159: the converse of Lemma ASM is false for general circuits (Theorem CF); symmetric-NOT circuits are exponentially weaker
Theorem CF. Let T be monotone on n1 variables with general circuit size u and monotone circuit size L = L_mon(T). Let
n2 >= n1, n = n1 + n2 and f(x, y) = T(x) (x in {0,1}^(n1), y in {0,1}^(n2) ignored).
(1) f has a circuit with ceil(log2(n1 + 1)) NOT gates and size poly(n1) u (Fischer's construction on the x-block; its
    NOT gates read functions of x alone, not of |x| + |y|).
(2) For every a in [0, n2], every monotone circuit agreeing with f on the band of total weights [a, a + n1] has size
    >= L (fix y of weight a: the restriction is monotone and equals T on all x).
(3) Every symmetric-NOT circuit for f with t NOT gates and 2^t <= n / (n1 + 1) has size >= L.
Proof of (3). By R264 (a) [0, n] is split into at most 2^t bands with monotone band circuits of size <= s; their total
length is n + 1 > 2^t n1, so some band has >= n1 + 1 weights, ends at <= n and therefore starts at a <= n - n1 = n2;
by (2) s >= L. []
Instance. T = the de Rezende-Vinyals function in P (L = exp(n1^(1/3 - o(1)))), n1 = (log n)^(3 + eps): f is an
explicit monotone function in P with
  - polynomial-size circuits with (3 + eps) log2 log2 n + O(1) NOT gates (non-symmetric NOT inputs), but
  - superpolynomial size exp((log n)^(1 + eps/3 - o(1))) for every symmetric-NOT circuit with at most
    log2 n - (3 + eps) log2 log2 n - O(1) NOT gates;
and every band of width (log n)^(3 + eps) + 1 starting in [0, n2] is monotone-hard (superpolynomial).
Consequences. (a) The converse of Lemma ASM ("band hardness at width b implies a lower bound for circuits with
log2(n/b) - O(1) NOT gates") is FALSE in general: here b = n1 + 1 = (log n)^(3 + eps) + 1 and log2(b) NOT gates already
suffice, far below log2(n/b) - O(1). (b) R264 is tight in the sense that the restriction to symmetric NOT inputs
matters: non-symmetric NOT gates can be exponentially more efficient (O(log log n) versus log2 n - O(log log n) NOT
gates at polynomial size). (c) For milestone B the band route (item 58 (ii)) can only work through properties of
CLIQUE that rule out padding-like structure; CLIQUE is invariant under vertex permutations, and the natural replacement
of "symmetric" is "graph-invariant" NOT inputs (functions invariant under S_m acting on edges): open whether
graph-invariant NOT inputs admit a band-type characterisation (degree sequences give many non-symmetric graph
invariants, so a weight-band picture cannot be expected; the right picture is likely bands in several invariant
coordinates, e.g. edge count and degree profile). (d) Item 58 target (ii) is answered NO in general (F157).
Bearing: direct (refutes the general converse of ASM; shows band hardness alone cannot give milestone B).
Literature: the padding idea is elementary (it underlies Lemma PAD); this round's search (symmetric-function negation
gates, Tanaka-Sung 2002 found only as a title) did not show the statement; no priority claimed.

## 19. Round 1160: NOT inputs factoring through a statistic (Theorem MSC); degree-sequence slices (Lemmas DSL, SL-DEG)
Theorem MSC (convex cells). Let sigma: {0,1}^n -> Sigma be monotone into a poset (x <= y implies sigma(x) <= sigma(y)),
and let a circuit of size s with t NOT gates compute a monotone f such that every NOT input q_i is a function of
sigma(x) (and, through the circuit, of earlier NOT outputs). Then Sigma (restricted to the image) splits into at most
2^t cells, each CONVEX (of the form U intersect D with U an up-set and D a down-set of Sigma), on each of which f agrees
with a monotone circuit of size <= s. [Auditor, run 67: ERROR as stated for a general poset: sigma = identity of {0,1}^2 into the chain 00 < 01 < 10 < 11, q_1 = x_2 gives the cell {01, 11}, not convex. True for the order on the image generated by the pairs (sigma(x), sigma(y)) with x <= y (every relation of a chain of weights is of this kind, so R264 (a) is unaffected); item 6 of 'Auditor revision (run 67)'.]
Proof. The cells are the level sets of (z_1, ..., z_t). For a fixed value c, the cell is the intersection over i of
{q_i(., c_<i) = 1 - c_i}; with c_<i fixed, q_i is monotone in x and a function of sigma, hence an up-set of Sigma
(on the image); so each cell is an intersection of up-sets and complements of up-sets, i.e. U intersect D. Substituting
the constants c gives a monotone circuit of size <= s. []
For Sigma a chain (sigma = |x|) convex cells are intervals: this re-proves R264 (a) without counting breakpoints. The
statement is only useful when membership in the cells is cheap; for sigma = isomorphism type of a graph (all graph-
invariant NOT inputs) the cells may be as hard as CLIQUE itself (q_1 = CLIQUE gives two cells with constant f), so the
graph-invariant class of C1159 imposes no restriction by itself; what matters is the cost of the up-sets, which is the
ordinary monotone complexity of the NOT inputs.
Computation (experiments/s41/r1160_statistic_cells.py, output r1160_out.txt): random monotone NOT inputs on grids
[0..a]^d (d = 1, 2, 3), t = 1..5, 200 trials each; convexity of the cells tested on 1351152 random triples a <= b <= c
with a, c in one cell: 0 violations (the number of cells is trivially <= 2^t).
Lemma DSL (degree-sequence slices). Let d = (d_1, ..., d_m) be a labelled degree sequence and h a general circuit of
size s0 on the edges of K_m. There is a monotone circuit C' of size O(s0 + m^2 log m) agreeing with h on all graphs
with deg(v) = d_v for every v.
Proof. For an edge e = uv replace NOT x_e by Th_{d_u}(star(u) minus e) (the other edges at u): on the cell, it equals 1
iff deg(u) - x_e >= d_u iff x_e = 0. Thresholds on stars cost O(m log m) each, O(m^2 log m) in all if shared. [] [Auditor, run 67: MINOR, the sharing is not shown; the plain count is one threshold per edge, O(m^3 log m); polynomial in any case.]
Lemma SL-DEG (filter for chain steps, item 58 (iii)). If P and N have the same law of labelled degree sequences, then
for s >= 2 s0 + O(m^2 log m) (s0 the general size of f):
  d_s(P, N) >= max_d [ P(sigma = d, f = 1) - N(sigma = d, f = 1) ],
using the monotone g = OR_v Th_{d_v + 1}(star(v)) OR (AND_v Th_{d_v}(star(v)) AND C'): g = 1 iff some degree exceeds d_v
or (sigma = d and f = 1), so the first event cancels between P and N. Degree-preserving switch chains (moving-clique
steps) with deterministic couplings therefore need per-degree-sequence f-difference <= eps; since random backgrounds put
mass m^(-Theta(m)) on each labelled sequence this filter is weak for random hosts but kills chains built on a few fixed
degree sequences (e.g. regular hosts), complementing Lemma SLS (edge counts).
Bearing: Theorem MSC: calibration (general form of R264; shows C1159's graph-invariant class is not restrictive);
SL-DEG: direct filter for item 58 (iii). Literature: DSL is Berkowitz's pseudo-complement applied per star (folklore
style); no claim of novelty.

## Auditor revision (2026-12-06, second AI audit, run 67)

Scope: Sections 13 to 19 (rounds 1154 to 1160), blob 3ce03b9bbb of commit 60f0888. No original text was deleted; seven
bracketed annotations were inserted (Sections 13, 13, 14, 15, 16, 19, 19). Section 20 (round 1161) is NOT audited.
Test: audits/scripts/audit_r1154_r1160_strips.py (modes rl, slb, cnt, cnt2, deg, snc, msc, dsl). Details:
audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md.

1. Lemma RL (Section 13): second AI audit: gap repaired. The proof sets G = 1 above slice w + 1, which contradicts
   G = f on [w + 1, t] when t >= w + 2: there G(v + e_j) = f(v + e_j) = 0 for f = up(u) and j != i, while
   G(u + e_j) = 1, so the generators G(x|_{j <- 1}), j in J \ u, separate u from v; with f = up(u) and t = w + 2 a
   gluing exists (checked: n = 6, 7; w = 2, 3; J missing k, l). Repair: f = [x contains u] OR [x strictly contains v].
   Then f(u) = 1, f(v) = 0, f is monotone, f(v + e_j) = 1 for every j not in v, and the proof goes through for every
   t >= w + 1 with the admissible values G = 0 on slices <= w, G = f on [w + 1, t], G = 1 above t, D_w = f on slice w,
   1 above, 0 below (checked: no gluing for t = w + 1, w + 2, w + 3). The lemma needs w >= 1 (an i in u) and
   w <= n - 2; "n - 2 >= w + 1" is not needed. The author's computation has t = w + 1 only.
2. Section 13, last paragraph: ERROR (in a conditional remark; nothing depends on it). A 2^(O(b)) poly simulator
   would give the barrier 2^(C 2^g) poly(n), which is polynomial for g <= log2 log2 n + O(1). So the conclusion is
   g >= log2 log2 n + omega(1), not g >= log2 log2 log2 n - O(1): under a YES answer, every superpolynomial bound at a
   milestone-B deficit g = o(log log n) would prove NP not in P/poly.
3. Lemma SLB (R263), Lemma PAD, Lemma CNT, F155: second AI audit: no gap found in SLB and PAD (number of aligned
   strips ceil((n+1)/b) <= 2^t checked for N < 300, r < 40; MINOR: b <= 3r, not 2r + 1, when N = 2^k - 1).
   Lemma CNT: gap repaired (exposition). The single function f = up(u) OR strict-up(v) only treats pairs with u not
   contained in v, and "max c on slice w < min c on slice w + 1" does not follow from those pairs alone (n = 4,
   w = 2: 114 families satisfy all such pairs with max = min). Correct argument: F and theta are fixed before f. For
   any u take f_1 = up(u) and G(u) = 0: theta <= |F| - c(u). For any v take f_2 = [x strictly contains v], G = 1 above
   t: |F| - c(v) < theta. Hence c(u) < c(v) for ALL u, v, and the averaging gives sum_B Delta_|B| >= 1. Delta_s and
   the six averaging bounds were recomputed (99.0, 47.6, 11.9, 999.0, 256.8, 25.7). Exhaustive n = 4, w = 2, t = 3:
   no valid (F, theta) violates max < min. The Tardos exponent and the ChatGPT round 16 cost are quoted, not checked.
4. Lemma DEG (Section 16): ERROR in the scope, corrected. With the definition of the section (D_v merely monotone,
   equal to f on slice v) the lemma is false: for f = Th_k, the maximal monotone extension below slice v and the
   minimal one above give D_v = constant for every v (D_k = 1, since all of slice k is positive), so every restricted
   copy is a constant and no phi agrees with f on a strip containing k - 1 and k. The second half of the proof
   assumes D_{|y|}(y + e_i) = 1, which the sandwich gives and plain monotonicity does not. Correct statement: for
   simulators with the sandwich property (D_v <= f below slice v, >= f above; Berkowitz's D_v have it by Lemma SAND),
   n generators suffice (first half of the proof). F156 stands for sandwich simulators, which are the ones the
   constructions use; "whatever the off-slice adversary" must be dropped.
   The de Rezende-Vinyals bound (exponent 1/3) is quoted from the literature and was NOT checked.
5. Theorem SNC (R264), Theorem CF (R265): second AI audit: no gap found. In SNC (a) the step "q_i is nondecreasing
   in the weight on the interval" uses that any two weights p < p' in the interval are carried by some x < x' whose
   earlier NOT outputs are the same constants; in CF (3) some band has at least n1 + 2 weights. Breakpoint bound
   tested on 4000 random symmetric-NOT skeletons built from formulas (never exceeded).
6. Theorem MSC (Section 19): ERROR as stated, corrected. Counterexample: n = 2, sigma = identity into the chain
   00 < 01 < 10 < 11 (monotone), one NOT gate reading q_1 = x_2: the cell {q_1 = 1} = {01, 11} is not convex. The
   proof fails at "q_i is monotone in x and a function of sigma, hence an up-set of Sigma": a relation
   sigma(x) <= sigma(y) of Sigma need not come from comparable points. Correct statement: let <=* be the transitive
   closure on the image of the relation "sigma(x), sigma(y) with x <= y"; then each cell is convex for <=*.
   Proof: let s_0 <=* s_1 <=* ... <=* s_k be a chain of generating steps with s_0, s_k in the cell of c. By
   induction on i all s_j have z_<i = c_<i; on such points q_i = M_i(x, c_<i) with M_i monotone in x, and each
   generating step has representatives x <= y, so q_i is nondecreasing along the chain (q_i is a function of sigma,
   so the choice of representatives does not matter); equal at both ends, hence constant. []
   For sigma = |x| every relation is generating, so the re-proof of R264 (a) is valid. For labelled degree sequences
   with the componentwise order the two orders differ (star K_{1,3} versus the edge 23), so the corrected order must
   be used there. The author's computation takes NOT inputs monotone on a grid directly and cannot see the
   difference. Tested: block weights (|x_A|, |x_B|, x_7), 1.49 million triples, 0 violations.
7. Lemmas DSL, SL-DEG: second AI audit: no gap found (K_4 all degree sequences, K_5 sample: 723 cells, C' = h on
   the cell, C' monotone, g = [some degree exceeds d] OR [sigma = d and f = 1]). MINOR: size O(m^3 log m) by the
   plain count; "m^(-Theta(m)) mass per labelled sequence" not checked.
Second AI audit: R263, R264, R265 no gap found; Lemma RL and Lemma CNT gap repaired; Lemma DEG and Theorem MSC false
as stated and corrected (neither has a registry row). Never PROVEN.


## 20. Round 1161: CLIQUE is band-hard at polylogarithmic width at every middle position (Lemma BR, R266)
Lemma BR (band restriction). Let 3 <= k <= m1 < m, and let w <= t(m - m1, k - 1) (the Turan number on the remaining
vertices). Every monotone circuit agreeing with CLIQUE(m, k) on the band of edge counts [w, w + C(m1, 2)] has size
>= L_mon(CLIQUE(m1, k)).
Proof. Split the vertices into V1 (m1 vertices) and V2. Fix the edges inside V2 to a subgraph F of the Turan graph
T(m - m1, k - 1) with exactly w edges (K_k-free), and all V1-V2 edges to 0; leave the edges inside V1 free. The
restricted circuit is monotone in G1 = G[V1]; the total edge count w + |G1| lies in the band; and
CLIQUE_k(G1 + F) = CLIQUE_k(G1) because F is K_k-free and has no edge to V1. So it computes CLIQUE(m1, k) on all
inputs. []
Computation (experiments/s41/r1161_band_restriction.py, output r1161_out.txt): (m1, m2, k) = (4, 6, 3), (4, 8, 4),
(5, 6, 4), fillers of size 0, half and full Turan: CLIQUE(G1 + F) = CLIQUE(G1) in 192/192, 192/192, 3072/3072 cases.
Theorem (R266). For CLIQUE(m, k) with k = (log m)^(1 + delta) (delta > 0) and m1 = k^(3 + o(1)) (Cavalar-Kumar-Rossman:
L_mon(CLIQUE(m1, k)) = m1^(Omega(k)) for k <= m1^(1/3 - o(1))): every band of width b = k^(6 + o(1)) starting at any
w <= t(m - m1, k - 1) = (1 - 1/(k-1) - o(1)) n has monotone complexity 2^(Omega(k log k)), superpolynomial in n.
Consequences. (a) C1152: the band-hardness threshold of CLIQUE satisfies b* <= k^(6 + o(1)) = (log n)^(6 + o(1)) for
suitable k (previously C m (log m)^4.5 via R255 and ASM), unconditionally and at every middle position. (b) With R264:
symmetric-NOT circuits for CLIQUE(m, (log m)^(1+delta)) with at most log2 n - (6 + 6 delta + o(1)) log2 log2 m - O(1) NOT
gates need superpolynomial size (some band of any 2^t-partition below the Turan number has width >= b). This is weaker
than the general-circuit deficits already known (4 + eps, Kardes / ChatGPT notes) and is recorded only as the band
picture; by R265 no general NOT bound follows from band hardness. (c) Milestone B for symmetric-NOT circuits would need
b* <= (log n)^(o(1)), which Lemma BR cannot give: L_mon(CLIQUE(m1, k)) is superpolynomial in n only if m1 >= k and
k log m1 >= omega(log m), forcing C(m1, 2) >= (log m)^(2 - o(1)) and, with known monotone bounds, (log m)^(6+o(1)).
The best conceivable via this restriction is width (log m)^(2+o(1)) (if CLIQUE(m1, k) for k ~ m1 were exponentially
hard), i.e. symmetric-NOT deficit (2 + o(1)) log2 log2 m.
Bearing: direct for the band picture (answers C1152 up to the exponent 6; shows band hardness of CLIQUE is unconditional
at polylog width, so the band picture cannot reach milestone B below deficit 2 log log m even for symmetric-NOT
circuits). Literature: this is the vertex-restriction of R255 made weight-local; no claim of novelty beyond the
statement.

### Joint summary for the ChatGPT line: shape constraints a milestone-B proof must satisfy (rounds 1145-1161)
1. Dual witnesses (P, N) must spread their edge-count laws over Omega(n / (log log n)^C) weights (Lemma SL) and each
   chain step must itself be spread (Lemma SLS); steps at fixed density are useless (F154); steps with a common
   law of labelled degree sequences need per-sequence f-difference <= eps (SL-DEG).
2. Size window: a lower bound above n^(C 2^g) at deficit g proves NP not in P/poly (R262), so milestone B is a bound
   between n^(omega(1)) and 2^((log n)^(1+o(1))).
3. Band hardness is not enough: it lower-bounds only symmetric-NOT circuits (R264), and the converse of the band
   assembly fails in general (R265); for CLIQUE, band hardness holds unconditionally at width (log n)^(6+o(1)) (R266)
   and the band picture cannot go below deficit about 2 log2 log2 m.
4. Hence a proof must exploit NOT gates reading non-symmetric functions, as the halving / subgraph-restriction lemmas
   (R255-R258) and the fractional dual do, and must stay inside the size window of item 2.

## 21. Round 1162: building on the ChatGPT hyperplane witness (taken as correct, user instruction 2026-12-06 03:30 PT)
Premises (ChatGPT rounds 17-24, used as stated): f = spanning predicate of an explicit binary matroid on r = Theta(n)
columns, f in P; witness N = law of X (p-thinning of the hyperplane complement H_u, p uniform on [1/4, 1/2]; f(X) = 0)
and P = law of Y = X + e (one added column outside the hyperplane; f(Y) = 1); B-target: d_s(P, N) = O((log log n)^C / n)
for every polynomial s; proved for many restricted test classes (rounds 20-24), OPEN for all polynomial monotone
circuits.
Lemma WB (band tests on the witness). For any band [w, w + b], let G be a monotone circuit agreeing with f on it
(size n^(O(b)) s0 by R262) and g = T_{w+b+1} OR (T_w AND G). Then E g(Y) - E g(X) = P(|X| in [w - 1, w + b]).
Proof. |Y| = |X| + 1, f(Y) = 1, f(X) = 0: g(Y) = 1 iff |X| >= w - 1, g(X) = 1 iff |X| >= w + b + 1 or (|X| in [w, w+b]
and f(X) = 1), the latter impossible; the difference is P(w - 1 <= |X| <= w + b). []
Computation (experiments/s41/r1162_witness_band_test.py, output r1162_out.txt; |H_u| = r/2): r max_w P(|X| in
[w-1, w+b]) = 15.98, 23.98, 39.96, 71.93, 135.87 for b = 0, 1, 3, 7, 15 at r = 1023 (16.00, 23.99, 39.99, 71.98,
135.97 at r = 4095), i.e. about 8 (b + 2) / r. So size-n^(O(b)) monotone tests achieve discrepancy about 8 (b + 2)/r:
the B-target constant must absorb every constant b, and the target is consistent only because b must stay O(1) at
polynomial size (middle strips cost n^(O(b)) by R262 in the best known construction).
Lemma IMP (what the ChatGPT B-conjecture implies). If d_s(P, N) <= (log log n)^C / n for every polynomial s, then:
(i) for every polynomial s, every middle band of width b >= (log log n)^(C+1) (inside the weight range of X) has
    monotone complexity > s for f (else Lemma WB gives discrepancy >= 8 b / r); so matroid spanning, a function in P,
    would be strip-hard at width (log log n)^(O(1)), far below the unconditional (log n)^(3+o(1)) of R263;
(ii) by R264, symmetric-NOT circuits for f with log2 n - O(log log log n) NOT gates would need superpolynomial size;
(iii) by R262 (f in P, so the upper bound is unconditional), every lower bound obtained from the witness at deficit g
    is at most n^(O(2^g)); at the B-scale deficit g = O(log log log n) this caps the size at n^((log log n)^(O(1))).
So the conjecture is a polyloglog-width strip lower bound for a function in P; any proof of it must beat all middle-strip
simulators of width (log log n)^(C+1) (in particular it implies that no 2^(O(b)) poly middle-strip simulator exists, the
open item 58 (i)).
Remaining gap to milestone B as defined (CLIQUE / HALF-CLIQUE). Even granting the conjecture, the witness is for matroid
spanning (in P). Transfer to CLIQUE needs a monotone projection with n' = n (log n)^(o(1)) variables (each factor
(log n)^c in n' costs c log2 log2 n in the deficit); generic monotone NP-completeness of CLIQUE gives n' = poly(n),
useless. Two routes: (a) a CLIQUE-native analogue of the hyperplane witness (e.g. planted structures whose clique number
jumps by one edge, with a density mixture p in an interval, as SLS requires), or (b) a near-linear monotone projection
of binary matroid spanning (or of the round-23 minor-completion family) into HALF-CLIQUE. Route (a) must respect
SL-DEG and Lemma BR (R266) shows CLIQUE contains every small CLIQUE instance on every middle band, which a native
witness can exploit.
Bearing: direct (quantifies what the ChatGPT conjecture means in the band picture; identifies the transfer to CLIQUE as
the remaining gap). Calibration of Lemma WB against an independent check is not done (user instruction).

## 22. Round 1163: a CLIQUE-native analogue of the hyperplane witness (C1162 route (a))
Construction CW. Parameters m, k, an interval [p0, p1] (0 < p0 < p1 < 1). Draw a uniformly random equipartition pi of
[m] into k - 1 parts (the analogue of the row functional u), p uniform on [p0, p1], and X = the p-thinning of the
complete (k-1)-partite graph K_pi (inter-part pairs H_pi = analogue of the hyperplane complement H_u); e uniform among
the intra-part pairs O_pi (analogue of O_u); N = law of X, P = law of Y = X + e.
Lemma CW1. (a) CLIQUE_k(X) = 0 always (X is (k-1)-partite; K_pi is a maxterm of CLIQUE_k, as a hyperplane is a maxterm
of spanning). (b) Given (pi, X, p), e is uniform on O_pi and independent of X and p (as in the witness, e uniform on
O_u). (c) CLIQUE_k(Y) = 1 iff the endpoints of e have a common transversal K_{k-2} in X; the expected number of such
cliques is ((m/(k-1))^(k-2) (1 + o(1))) p^(C(k,2) - 1), which tends to infinity for k <= (2 - eps) log_{1/p} m / ... in
particular for k <= (1 - eps) log_{1/p1} m; so f(Y) = 1 with probability 1 - o(1) in that range (first moment; the
second moment step is standard for transversal cliques and is not written here). [Auditor, run 68: ERROR in the range: read log_{1/p0}, not log_{1/p1} (the count is smallest at p = p0; for
[p0, p1] = [0.1, 0.9] the stated range gives Pr[f(Y) = 1] bounded away from 1). The unwritten step is supplied, with
failure probability m^(-omega(1)), by auditor Lemma EXT in 'Auditor revision (run 68)'.]
Computation (experiments/s41/r1163_clique_witness.py, output r1163_out.txt): Pr[CLIQUE_k(X + e) = 1] = 200/200
(m = 60, k = 4, p in [0.5, 0.75]), 200/200 (m = 90, k = 5), 120/120 (m = 120, k = 6, p in [0.6, 0.85]), 80/80 (m = 150,
k = 7, p in [0.7, 0.9]); CLIQUE_k(X) = 0 by construction.
Shape constraints. Edge counts: |Y| = |X| + 1 and |X| ~ Bin(|H_pi|, p) with p mixed over an interval, so the slice masses
are about 1/((p1 - p0) |H_pi|) = O(1/n) and band tests of width b give O((b + 2)/n), exactly as Lemma WB (SL, SLS
satisfied). Degrees: e raises two degrees by one, so the laws differ and SL-DEG does not apply.
Lemma FI (what replaces column independence). The mask bits xi_{ab} = [a, b in the same part] are independent on every
acyclic set of pairs (forest) (colour a spanning tree vertex by vertex: each new vertex's colour is uniform given the
past) up to the o(1) effect of exact equipartition; on a triangle they are dependent:
Pr[all three intra] = 1/(k-1)^2 versus 1/(k-1)^3 under independence (ratio k - 1), and two intra pairs force the third.
Transfer of the ChatGPT theorems (rounds 20-25, taken as true). Their proofs use: (T1) e uniform on O given (u, X, p):
holds (Lemma CW1 (b)); (T2) f(Y) = 1 w.h.p.: holds in the range of Lemma CW1 (c); (T3) p uniform on an interval
independent of the structure: holds; (T4) t-wise (here t >= rho r) independence of the mask bits on the probe sets, used
to condition on whole probe masks (round 23 Section 2, round 24 Section 1 assumptions): FAILS for CLIQUE, where
independence holds only on forests (Lemma FI); probe sets of size beta n contain many triangles. [Auditor, run 68: MINOR: a forest has fewer than
m = O(sqrt n) pairs, so no forest probe meets |B_j| >= beta n; the 'verbatim transfer to forests' of the next sentence
is empty for the large-probe theorems and was not checked for the others.] Hence the single-probe
and sprinkling theorems transfer verbatim to probe families whose pair sets are forests (stars around vertices,
matchings), and do not transfer to general probes; (T5) the outside set has constant density (|O_u| ~ r/2) versus
|O_pi| ~ n/(k - 1): wherever their bounds scale with r/|O|, the CLIQUE analogue loses a factor k - 1 = Theta(log m),
which by itself would cost a deficit log2 log2 m and must be avoided (bounds that depend only on slice densities, such
as Lemma WB, have no such loss).
Gap statement (route (a)). A CLIQUE-native B-scale witness of hyperplane type exists structurally (CW), and the
remaining step is an analogue of the ChatGPT discrepancy theorems with forest-independence instead of t-wise
independence and without losses in |O_pi|/n. Natural next step: replace the random equipartition by a pseudorandom
(k-1)-colouring of [m] whose same-colour indicators are as independent as transitivity allows (e.g. colourings by
low-degree polynomials over F_q, giving t-wise independent vertex colours), and redo (T4) with vertex-level t-wise
independence: probes then see colour vectors of at most |V(B)| vertices.
Bearing: direct (route (a) of C1162: construction plus exact list of what transfers; the failing step is identified).

## 23. Round 1164: fixing T5 by an unbalanced maxterm; T4 cannot come from independence (Lemmas UNB, TR; F158)
Lemma UNB (constant outside density). Replace the equipartition of construction CW by a partition with one giant part of
size alpha m and k - 2 parts of size (1 - alpha) m/(k - 2), and draw e uniformly among the pairs inside the giant part.
Then (a), (b) of Lemma CW1 hold unchanged, the outside set has density alpha^2 + O(1/k) (constant), and f(Y) = 1 iff the
endpoints of e have a common transversal K_{k-2} through the small parts, with expected number
((1 - alpha) m/(k - 2))^(k-2) p^(C(k,2) - 1) (1 + o(1)), so the range of Lemma CW1 (c) changes only by the factor
(1 - alpha) inside the logarithm. This removes the loss T5 (factor k - 1).
Computation (experiments/s41/r1164_unbalanced.py, output r1164_out.txt; alpha = 1/2, giant-part pair fraction about
0.25): Pr[CLIQUE_k(X + e) = 1] = 195/200 (m = 60, k = 4, p in [0.5, 0.75]), 200/200 (m = 90, k = 5, p in [0.6, 0.85]),
120/120 (m = 120, k = 6, p in [0.7, 0.9]), 80/80 (m = 160, k = 7, p in [0.75, 0.9]).
Lemma TR (transitivity). Every maxterm of CLIQUE_k is a complete (k-1)-partite graph, so in every witness whose negatives
are thinnings of maxterms the outside set O (non-edges of the maxterm) is an equivalence relation's off-diagonal part:
the mask bits satisfy xi_ab xi_bc <= xi_ac. [Auditor, run 68: ERROR in the first sentence: not every maxterm
(edge-maximal K_k-free graph) is complete (k-1)-partite: C5 joined with K_{k-3}. Lemma TR holds for complete
multipartite hosts only; F158 survives in the weaker form of auditor Lemma TR' in 'Auditor revision (run 68)'.] Hence for any distribution of the partition with
0 < Pr[xi = 1] < 1 the mask bits are never 3-wise independent (on a triangle, Pr[xi_ab = xi_bc = 1, xi_ac = 0] = 0).
F158. Step T4 of the ChatGPT discrepancy theorems (t-wise independence of the mask on linear-size probes, t >= rho r)
cannot be transferred to CLIQUE by any choice of maxterm distribution (uniform, unbalanced, pseudorandom colourings):
transitivity forbids even 3-wise independence. A CLIQUE version must replace "condition on the whole probe mask, the
rest is t-wise independent" by an argument through the vertex labels: condition on the labels of the vertices touched
by revealed pairs (the mask is a function of m labels, not of n pair bits), which requires probes of small vertex
support or a new decoupling for dense probes. This is the precise remaining obstruction of route (a) of C1162.
Bearing: direct (route (a): T5 fixed, T4 shown impossible in its original form; the needed replacement is stated).

## 24. Round 1165: single-probe discrepancy of the giant-part CLIQUE witness (Lemma SP, Claim GR)
Setting: construction CW with the giant-part partition of Lemma UNB (giant set S of size alpha m, k - 2 small parts),
p uniform on [p0, p0 + Delta], e uniform in G_pi = pairs inside S, X = p-thinning of the inter-part pairs H_pi.
Single-probe tests: g(x) = [|x cap B| >= a] for a fixed pair set B (the ChatGPT primitive class of round 24).
Lemma SP (reduction, proved). For every B and a,
  E g(X + e) - E g(X) = P(e in B, |X cap B| = a - 1) <= (1/(Delta |G_pi|)) E_pi[ e_B(S) / (1 + |B cap H_pi|) ],
where e_B(S) = |B cap G_pi|. Proof. Given pi, |X cap B| = |X cap B cap H_pi| is a uniform-p mixture of Bin(h, p),
h = |B cap H_pi|; since int_0^1 C(h,j) p^j (1-p)^(h-j) dp = 1/(h + 1) (Beta integral), every point mass of the mixture
is <= 1/(Delta (h + 1)); e is independent of X given pi and lies in B with probability e_B(S)/|G_pi|. []
Claim GR (graph ratio). For every pair set B on [m], E_pi[ e_B(S) / (1 + |B cap H_pi|) ] <= C(alpha) |G_pi| / n... in the
normalised form n Delta x (bound of Lemma SP) <= C'(alpha) for all B. With Claim GR, every single-probe test has
discrepancy O(1/n) on CW, with NO loss in k (the k - 2 small parts only increase |B cap H_pi|).
Partial proof of GR. For an edge uv of B, |B cap H_pi| is at least the number of B-edges from u or v to vertices outside
S (other than uv); given u, v in S this dominates Bin(d_u + d_v, 1 - alpha) up to the equipartition correction, so the
contribution of uv is <= alpha^2 / ((1 - alpha)(d_u + d_v + 1)); [Auditor, run 68: false by a constant (common neighbours
are counted twice; triangle, alpha = 1/2: 1/6 > 1/10); read 2 alpha^2 / ((1 - alpha)(d_u + d_v)). Matchings and
bounded-degree graphs do NOT satisfy the condition sum 1/(d_u + d_v + 1) = O(1) of the next line (the sum is |B|/3 for
a matching). Claim GR is proved for all B, in the independent-label model, by auditor Lemma GR-ind in 'Auditor
revision (run 68)'.] summing gives GR for every B whose edges satisfy
sum_{uv in B} 1/(d_u + d_v + 1) = O(1) (stars, matchings, bounded-degree-sum graphs), but not for dense B (a clique on u
vertices gives u/4); for dense B the global cut |B cap H_pi| is concentrated around a constant fraction of |B| and GR
holds by a second-moment argument that is not written here. Status: GR proved for sparse probes, open in general.
Computation (experiments/s41/r1165_single_probe.py, output r1165_out.txt; m = 200, k = 12, alpha = 1/2, 400 partitions
per probe): n Delta x bound = 0.945 (single pair), 1.980 (triangle), 2.517 (clique on 5 vertices), 1.719 (10), 1.563
(20), 1.414 (50), 1.390 (100), 1.372 (all 200), star 1.872, complete bipartite 50 x 150: 1.384, random 30% of pairs:
1.375, matching of 100 pairs: 1.366. All bounded by a small constant: consistent with GR, no k-dependence visible.
Consequence. Single-probe tests (the base case of the ChatGPT probe theorems) do not distinguish the CLIQUE witness
beyond O(1/n), without the factor k - 1 of T5 and without using t-wise independence (only the vertex-level structure
of pi enters, through e_B(S) and the cut |B cap H_pi|). This is the first instance of the vertex-label conditioning
replacement of T4 asked for by F158; compositions of many probes (round 24 sprinkling) remain to be transferred.
Bearing: direct (C1162 route (a), base case).

## 25. Round 1166: Claim GR for dense probes; codegree statistics give no gain (Lemma GR-dense, computation)
Model: vertices enter the giant set S independently with probability alpha (the exact alpha m equipartition changes
constants only); B a pair set with b = |B| edges, degrees d(v) in B; cut >= e_B(S, S^c).
Identity used. For X ~ Bin(d, alpha): E[X / (d - X + 1)] = (alpha/(1-alpha)) (1 - alpha^d) <= alpha/(1-alpha)
(since C(d,x) x/(d-x+1) = C(d, x-1)).
Lemma GR-dense. If b >= C m log m (C = C(alpha) large), then E[e_B(S) / (1 + cut)] <= alpha/(1-alpha) + o(1).
Proof. E cut >= E e_B(S, S^c) = 2 alpha (1-alpha) b. The cut is a function of the m independent vertex bits that changes
by at most d(v) when bit v flips; McDiarmid gives P(cut < alpha(1-alpha) b) <= exp(-2 (alpha(1-alpha) b)^2 / sum_v d(v)^2)
<= exp(-alpha^2 (1-alpha)^2 b / m) since sum d(v)^2 <= 2 b max d <= 2 b m. Hence
E[e/(1+cut)] <= E[e]/(alpha(1-alpha) b) + b exp(-alpha^2(1-alpha)^2 b/m) <= alpha^2 b/(alpha(1-alpha) b) + o(1). []
With Lemma SP, every single-probe test with b >= C m log m has discrepancy <= (alpha/(1-alpha) + o(1)) / (Delta |G_pi|)
= O(1/n). Together with the sparse case of round 1165 (sum over edges of 1/(d_u + d_v + 1) = O(1)), Claim GR is proved
except for probes with m <~ b <~ m log m whose edges have small degree sums (e.g. unions of about log m perfect
matchings); for those an edge-wise bound (condition on the bits of u, v; the cut of the edges disjoint from u, v is
independent of them) gives GR as soon as that cut is concentrated, which fails only for probes dominated by a few
high-degree vertices, where the incident bound applies. A complete case analysis is not written. [Auditor, run 68: the
uncovered range was larger than stated (every probe with b < C m log m and unbounded sum of 1/(d_u + d_v), e.g. any
matching, any clique on fewer than sqrt(m log m) vertices); it is now closed by auditor Lemma GR-ind (independent
labels).]
Computation (experiments/s41/r1166_codegree_tests.py, output r1166_out.txt): giant-part witness with m = 40, k = 6,
alpha = 1/2, p in [0.6, 0.85] (n = 780), 30000 coupled samples (X, X + e). Statistic C_theta = number of edges with
codegree >= theta (monotone; designed to see the extra giant-giant edge, whose codegree is about (1-alpha) m p^2,
above the giant-small codegrees). n x advantage: weight threshold alone 6.84; best threshold on C_theta 9.26, 10.56,
10.84, 11.62 for theta = 6, 7, 8, 9 (in-sample maximum); best monotone up-set in the (weight, C_theta) plane, fitted on
half of the samples and evaluated on the other half: 7.59, 8.32, 8.32, 10.66. All are O(1)/n at this size: the p-mixture
spreads C_theta over a range of order n, and monotone up-sets cannot follow the positively sloped band of (weight, C).
Interpretation (heuristic, not a proof): a monotone up-set boundary in the (W, C) plane is a decreasing staircase while
the joint law lies in a band of positive slope, so the boundary meets the band in O(width) lattice points, each of mass
O(1/(n width)): two monotone statistics jointly give O(1/n), not O(1/sqrt n).
Bearing: direct (C1162 route (a): base case nearly complete; the identifiable giant part does not help these monotone
statistics).

## 26. Round 1167: the round-24 sprinkling composition theorem holds for the CLIQUE witness (Theorem SPR-CW)
Premise (ChatGPT round 24, proofs/MONOTONE_HYPERPLANE_MULTIPROBE_SPRINKLING_CHATGPT.md, taken as correct): primitives
g_j monotone with guards g_j = 0 if |x cap B_j| < a_j, g_j = 1 if |x cap B_j| > b_j, |B_j| >= beta r, J <= r^c,
w = max (b_j - a_j + 1), G any monotone outer function with positive certificates of size <= C; then
E_P g - E_N g <= O((w + log(C+1))/r) + O(J exp(-c r)).
Inspection of its proof (Sections 2a-2c there): the hyperplane structure enters ONLY in step 2a ("every large probe has
>= alpha r available coordinates A cap B_j, A = H_u minus X, with probability 1 - J exp(-Omega(r))", proved from
independence of the mask bits on min(|B_j|, t) coordinates). Steps 2b (sprinkling inside A, certificate saturation:
uses only that Y = X + e differs in one coordinate and monotonicity) and 2c (Z given the structure is a p'-thinning of
the same host; integrate the density shift: <= q / Delta) are generic. In particular the law of e (hence the outside
density, T5) never enters.
Theorem SPR-CW. For the CLIQUE witness CW (balanced or giant-part partition; p uniform on an interval of length Delta
inside (0, 1); n = C(m, 2) pair coordinates), with the same primitives (|B_j| >= beta n), J <= n^c and certificate
bound C:
  E g(X + e) - E g(X) <= O_{alpha, beta, Delta}((w + log(C + 1))/n) + O(J exp(-c m)) + Pr[f(X + e) = 0].
Proof. Only step 2a must be redone. Fix B = B_j. (i) E |B cap H_pi| >= c0 |B| with c0 = 1 - alpha^2 - (1-alpha)^2/(k-2)
(balanced: 1 - 1/(k-1)) >= 1/2 for alpha <= 1/2, since each pair is inter-part with probability c0 up to o(1).
(ii) |B cap H_pi| is a function of the m vertex labels; changing one label changes it by at most d_B(v) <= m, so by
McDiarmid (with the equipartition handled by the standard switching version, or vertices labelled independently)
Pr[|B cap H_pi| < c0 |B| / 2] <= exp(-c0^2 |B|^2 / (8 sum_v d_B(v)^2)) <= exp(-c0^2 beta n / (16 m)) = exp(-Omega(m)),
using sum d_B(v)^2 <= 2 |B| m. (iii) Given pi, the available set A cap B = (B cap H_pi) minus X is a (1 - p)-thinning of
B cap H_pi with 1 - p >= 1 - p1 > 0, so |A cap B| >= (1 - p1) c0 |B| / 4 with probability 1 - exp(-Omega(n)). Union bound
over J <= n^c probes: Good holds with probability 1 - J exp(-Omega(m)). Steps 2b and 2c then go through verbatim with r
replaced by n and the availability constant alpha' = (1 - p1) c0 beta / 4; finally condition on f(X + e) = 1
(Lemma CW1 (c), or Lemma UNB). []
Computation (experiments/s41/r1167_probe_availability.py, output r1167_out.txt; giant part alpha = 1/2, beta = 0.1,
worst natural probe = clique on the smallest vertex set with C(u, 2) >= beta n, 20000 partitions): fraction of
partitions with |B cap H_pi| below half its mean: 0.00300 (m = 40), 0.00025 (m = 80), 0 (m = 160), 0 (m = 320); minimum
ratio |B cap H_pi| / |B| = 0.154, 0.342, 0.439, 0.509; the mean ratio is about 0.71 to 0.73. Consistent with
exp(-Omega(m)).
Consequences. (a) F158 is circumvented for this theorem: the needed input is concentration of |B cap H_pi| over the
vertex labels, not t-wise independence of the mask. (b) T5 is irrelevant here (the law of e does not enter), so the
balanced CW works as well as the giant-part version for large probes. (c) The error term J exp(-c m) is exp(-Omega(sqrt n))
for polynomial J: negligible at the B-scale. (d) For C = polylog(n) and w = polyloglog(n) the bound is at the B-scale
O(polyloglog/n) for the CLIQUE witness, exactly as ChatGPT states for the matroid witness. [Auditor, run 68: GAP,
repaired: this needs Pr[f(X + e) = 0] = O(1/n), while Lemma CW1 (c) claims only o(1) and does not prove it; auditor
Lemma EXT gives m^(-omega(1)) for k <= (1 - eps) log_{1/p0} m.] So route (a) of C1162 now
covers the large-probe composition class; small probes are covered by Lemma SP / Claim GR.
Bearing: direct (transfers the strongest proved ChatGPT composition theorem to CLIQUE; the remaining gap for milestone B
is the same as on the matroid side: all polynomial-size monotone circuits, not only probe compositions).

## 27. Round 1168: which ChatGPT theorems (rounds 25-29) transfer to the CLIQUE witness; exact identity; medium probes
Lemma ID (exact discrepancy identity, both witnesses). Given the structure variable (pi for CW, u for the matroid
witness), X is a product law (independent Bernoulli(p) on the host H, 0 off H) and e is uniform on the outside set O
(G_pi for the giant-part CW), independent of X. Hence for every monotone g
  E g(X + e) - E g(X) = E_{pi, p} [ (1/|O|) sum_{i in O} E_{X | pi, p} ( g(X + i) - g(X) ) ],
the average, over the hidden structure, of the normalised O-directional total influence of g at the product law. The
B-target says: every polynomial-size monotone g has O-directional total influence O(polyloglog) on average, although
|O| = Theta(n). (For g = CLIQUE_k itself the O-influence is about |O|.) The identity uses only T1-T3 and holds verbatim
for CW.
Lemma NP (CW is not close to a product law, unlike the matroid witness). For a fixed triangle T of pairs,
Pr[T subset H_pi] equals the probability that its three vertices get distinct labels: for the giant-part partition with
q = k - 2 small parts, 3 alpha (1-alpha)^2 (1 - 1/q) + (1-alpha)^3 (1 - 1/q)(1 - 2/q), which tends to 0.5 for alpha = 1/2,
while the product of the three marginals tends to c0^3 = 0.75^3 = 0.42. So width-3 monotone DNF terms already separate
the CW negative law from every product law by a constant; the matroid witness has (t-1)-wise independent masks and is
fooled by bounded independence (round 28 Section 2 uses exactly this).
Classification of the ChatGPT theorems (taken as correct) by their structural input, for CW:
| round / statement | structural input | CW |
| 24 simultaneous sprinkling (large probes) | every large probe has linearly many available coordinates | transfers (R267) |
| 25 fixed-added-coordinate sprinkling | mask bits of any <= t - 1 other columns independent fair bits given the mask at i | does not transfer as proved (transitivity, F158); the statement conditioned on pi is plausible but unproved |
| 26 separator / treewidth theorem | round-23 local cofactor lemma (posterior product law on < t coordinates) | conditioned on pi the law of X is a product (Lemma ID), so the local cofactor counting can be redone given pi; transfer plausible, not written |
| 27 selected-coordinate KL, adaptive raw queries | (t-1)-wise independence survives the first t - |V| queries | fails: queries among already-touched vertices have determined masks; replacement: condition on pi (then masks are constants and only thinning bits are random) |
| 28 gatewise truncation, certified pivots | DNF/CNF tests on (t-1)-wise independent masks are fooled by fully independent bits (Bazzi) | fails by Lemma NP; must be re-proved with pi revealed |
| 29 bidirectional adaptive sprinkling | conditional independence of <= t residual masks | same as 27 |
So the transfer splits: arguments that average over the structure through large-probe counts (round 24) transfer by
concentration over vertex labels; arguments that need bounded independence of the hidden masks (rounds 25, 27-29) must
be re-proved with the structure revealed, where the law of X is a product but no longer close to a fixed product law
independent of pi. This is the precise current gap of route (a).
Lemma MED (medium probes). For a fixed pair set B with maximum degree d_max(B) and |B| >= C d_max(B) log n,
Pr[|B cap H_pi| < c0 |B| / 2] <= n^(-C'), by McDiarmid over vertex labels (Lipschitz constants d_B(v), sum d_B(v)^2 <=
2 |B| d_max(B)). With the union bound over polynomially many probes this extends step 2a of R267 from |B| >= beta n to
all probes with |B| >= C d_max(B) log n (for spread probes, |B| >= C' sqrt(n) log n suffices); star-dominated probes
(d_max comparable to |B|) are handled by conditioning on the labels of their top vertices (leaves then independent),
not written in full. [Auditor, run 69: MINOR, two points. (1) The McDiarmid bound needs independent labels; with exact part sizes the
conditioning used in run 68 costs a factor (m + 1)^(k-1), which n^(-C') does not absorb when k grows. Read Lemma MED in
the independent-label variant. (2) Only step 2a (availability) extends; the conclusion of R267 does not: the sprinkling
rate must be about (w + log C)/min_j |B_j|, so the bound becomes O((w + log(C+1))/(Delta min_j |B_j|)), which is at the
scale 1/n only for probes of linear size. See 'Auditor revision (run 69)', item 1.]
Bearing: direct (maps exactly what of the ChatGPT programme transfers to CLIQUE; identifies "re-prove rounds 25-29 with
the hidden partition revealed" as the remaining step of route (a)).
## Auditor revision (2026-12-06, second AI audit, run 68)

Scope: Sections 20 to 26 (rounds 1161 to 1167), commit 84637e0 (blob 03dc0ec) of this file, before this revision.
This revision stands after Section 27 (round 1168, pushed during the run) only because of the merge order; Section 27
and later sections are NOT audited. No original text was
deleted; six bracketed annotations were inserted (Sections 22, 22, 23, 24, 25, 26). The ChatGPT round-24 theorem was
read (its Sections 1, 2) only to check the inspection claim of Section 26; it is not audited here.
Test: audits/scripts/audit_r1161_r1167_clique_witness.py (modes tr, cw, sp, gr, gr2, ext). Details:
audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 68.

1. Lemma BR, R266, Lemma WB, Lemma IMP, Lemma CW1 (a), (b), Lemma FI, Lemma UNB, Lemma SP, Lemma GR-dense, Theorem
   SPR-CW steps (i) to (iii): second AI audit: no gap found. MINOR: R266 covers band starts w <= t(m - m1, k - 1), not
   literally "every middle position"; in SPR-CW (ii) the equipartition is handled rigorously by conditioning: exact
   part sizes have probability >= (m + 1)^(-(k-1)) under independent labels, so the failure bound exp(-c m) becomes
   (m + 1)^(k-1) exp(-c m) = exp(-Omega(m)) for k = o(m / log m).

2. Lemma CW1 (c): ERROR in the range, corrected. The expected number of extensions increases with p, so the condition
   must hold at p0: k <= (1 - eps) log_{1/p0} m. With log_{1/p1} it is false: for [p0, p1] = [0.1, 0.9] and
   k = (1 - eps) log_{1/p1} m the first moment tends to 0 for all p in an interval [p0, p*] of positive length, so
   Pr[f(Y) = 1] <= 1 - (p* - p0)/(p1 - p0) + o(1) (test: 166/300 at m = 40, k = 5; 130/300 at m = 60, k = 6).

   Auditor Lemma EXT (replaces the unwritten second moment). In construction CW (balanced, or giant part with e inside
   the giant part), let s be the size of the smallest part not containing e, p >= p0 and k <= (1 - eps) log_{1/p0} m.
   Then Pr[f(X + e) = 0] <= k^2 exp(-s p0^k / (8 k^2)) <= exp(-m^(eps/2)) for large m.
   Proof. Fix pi, e = uv and p; let V_1, ..., V_{k-2} be the parts other than the part of e. Expose first the pairs at
   u and v: C_j^0 = common neighbours of u, v in V_j, |C_j^0| ~ Bin(|V_j|, p^2). For i = 1, ..., k - 2: pick any x_i in
   C_i^(i-1) (fail if empty) and put C_j^i = C_j^(i-1) cap N(x_i) for j > i. The pairs between x_i and V_j (j > i)
   have not been exposed before step i (earlier exposures are pairs at u, v, x_1, ..., x_(i-1), and x_i lies in V_i),
   so |C_j^i| ~ Bin(|C_j^(i-1)|, p) given the past. If no step fails, u, v, x_1, ..., x_(k-2) is a K_k in X + e.
   By the Chernoff bound P(Bin(N, q) < (1 - 1/k) N q) <= exp(-N q / (2 k^2)), with probability at least
   1 - k^2 exp(-N_min p / (2 k^2)) every set keeps at least a (1 - 1/k) fraction of its mean at every step, so all
   sets have size >= s p^2 p^(k-3) (1 - 1/k)^(k-1) >= s p^(k-1) / 4 =: N_min throughout, and
   N_min p / (2 k^2) >= s p0^k / (8 k^2). Finally p0^k >= m^(-(1-eps)) and s >= c m / k, so s p0^k >= c m^eps / k
   (in particular N_min >= 1). []
   Consequently, in the stated range, T2 holds with failure probability m^(-omega(1)), far below 1/n; this is what
   Consequence (d) of Section 26 needs (item 5 below).

3. Lemma TR: ERROR in the first sentence, F158 restated. Counterexample: C5 is edge-maximal triangle-free and not
   complete bipartite; C5 joined with K_{k-3} is edge-maximal K_k-free and not complete (k-1)-partite (test mode tr,
   k = 3, 4, 5); its non-edges are not transitive. So "any choice of maxterm distribution" in F158 is not covered by
   the transitivity argument. What is true:
   Auditor Lemma TR'. Let M be a random K_k-free graph on [m] (any law; in particular any law on maxterms) and
   xi_ab = [ab is not an edge of M], with Pr[xi_ab = 1] < 1 for the pairs inside some k-set K. Then the C(k, 2) mask
   bits inside K are not independent: Pr[all are 0] = 0 < prod (1 - Pr[xi_ab = 1]). For complete multipartite hosts
   (the witnesses CW, UNB actually used) the original Lemma TR holds: not even 3-wise independence.
   So T4 fails for every host law on every probe containing the pairs of a k-set (in particular every probe of density
   above 1 - 1/(k-1), by Turan); C(k, 2) = polylog(m) is far below t >= rho r. NOT settled: whether some law on
   non-multipartite maxterms has mask bits independent on a fixed K_k-free probe of linear size (for example a
   bipartite probe), or 3-wise independent mask bits when k >= 4. The conclusions drawn from F158 for CW and UNB are
   unaffected.

4. Claim GR (Sections 24, 25): scope of the "Partial proof" corrected, and the claim proved in the independent-label
   model. (a) The incident bound alpha^2 / ((1 - alpha)(d_u + d_v + 1)) is false by a constant (a common neighbour w
   of u, v gives two cut edges with ONE label bit; triangle, alpha = 1/2: the contribution is 1/6 > 1/10); the number
   of distinct other neighbours is N >= (d_u + d_v - 2)/2 and E[1/(1 + Bin(N, 1 - alpha))] <= 1/((N + 1)(1 - alpha))
   gives 2 alpha^2 / ((1 - alpha)(d_u + d_v)). (b) The condition sum_{uv in B} 1/(d_u + d_v + 1) = O(1) holds for
   stars but not for matchings or bounded-degree graphs (the sum is of order |B|), so before this revision GR was
   unproved for every probe with b < C m log m and unbounded sum.

   Auditor Lemma GR-ind. Let B be any graph on [m], let every vertex lie in S independently with probability alpha in
   (0, 1), e(S) = number of B-edges inside S, cut(S) = number of B-edges with exactly one endpoint in S. Then
   E[e(S) / (1 + cut(S))] <= C(alpha), a constant depending only on alpha.
   Proof. Notation: N(v) = B-neighbours of v, d_v = |N(v)|; for a set S' and v not in S', c_v = |N(v) cap S'| and
   o_v = d_v - c_v; T = cut(S') = sum_{v not in S'} c_v.
   Step 1 (shift identity). e(S) = (1/2) sum_{v in S} |N(v) cap S|. Writing S = S' + v and using
   P(S) = (alpha/(1 - alpha)) P(S') and cut(S' + v) = T - c_v + o_v,
     E[e(S)/(1 + cut(S))] = (alpha / (2 (1 - alpha))) E[W(S')],   W(S') = sum_{v not in S'} c_v / (1 + T - c_v + o_v),
   with S' again an alpha-random set.
   Step 2 (pointwise). The v with c_v <= T/2 have denominators >= 1 + T/2 and numerators summing to at most T: they
   contribute < 2. At most one v has c_v > T/2 (event D_v); its term is at most c_v/(1 + o_v), which is <= K if
   o_v >= c_v/K and <= d_v otherwise. With K = ceil(2/(1 - alpha)) and E_v = {o_v < d_v/K}:
     W(S') <= 2 + K + sum_v d_v 1[D_v and E_v].
   Step 3 (expectation of the last sum). The events D_v are disjoint. Group the vertices by 2^i <= d_v < 2^(i+1),
   d = 2^i, N_i vertices in the group; the group contributes at most 2 d Pr[some v in the group has D_v and E_v].
   (i) o_v ~ Bin(d_v, 1 - alpha) and d_v/K <= (1 - alpha) d_v / 2, so Pr[E_v] <= exp(-c d), c = (1 - alpha)/8.
   (ii) D_v implies T < 2 c_v < 4 d. B has at least N_i non-isolated vertices, hence a star forest F with at least
   N_i / 2 edges (spanning star forest of the non-isolated part); given the labels of the centres, the leaf edges are
   cut independently with probability alpha or 1 - alpha >= q = min(alpha, 1 - alpha), so T stochastically dominates
   Bin(ceil(N_i/2), q), and Pr[T < 4 d] <= exp(-q N_i / 16) as soon as q N_i >= 16 d.
   Hence the group contributes at most 2 d exp(-c d / 2) if N_i <= exp(c d / 2); at most 2 d exp(-q exp(c d / 2) / 16)
   if N_i > exp(c d / 2) and q N_i >= 16 d; and at most 2 d otherwise, which happens only when exp(c d / 2) < 16 d / q,
   i.e. for d <= d0(alpha). The sum over i of these bounds is a constant C1(alpha). So
   E[e(S)/(1 + cut(S))] <= (alpha / (2 (1 - alpha))) (2 + K + C1(alpha)). []
   Consequence. For the giant-part witness with INDEPENDENT giant-membership labels (each vertex in S with probability
   alpha; e uniform among the pairs inside S; the small parts arbitrary given S), |B cap H_pi| >= cut(S), and
   |G_pi| = C(|S|, 2) >= alpha^2 n / 5 outside the event |S| < alpha m / 2 of probability exp(-Omega(m)) (on that
   event bound the increment by 1). Lemma SP then gives, for every pair set B and every a,
     E g(X + e) - E g(X) <= 5 C(alpha) / (alpha^2 Delta n) + exp(-Omega(m)).
   So single-probe tests have discrepancy O(1/n) for EVERY probe, with no restriction on b: Claim GR is proved in this
   model. NOT proved: the same statement when |S| is exactly alpha m (the shift of Step 1 changes |S|; conditioning
   on |S| = alpha m loses a factor sqrt m). Use the independent-label variant of the witness, for which Lemma CW1 (a),
   (b), Lemma UNB, Lemma EXT (small parts of size >= (1 - alpha) m / (2 (k - 2)) with probability 1 - exp(-Omega(m/k)))
   and steps (i) to (iii) of Theorem SPR-CW hold unchanged.
   Tests (mode gr): exact maximum of E[e/(1 + cut)] over ALL graphs on at most 6 vertices at alpha = 1/2: 0.25, 0.5,
   0.6375, 0.6786, 0.6786 for 2, ..., 6 vertices (K_5 extremal); Step 1 identity exact to 2e-15 and Step 2 inequality
   without violation on 300 random graphs; (mode gr2) matchings, unions of matchings, small cliques, disjoint K_5,
   K_{3,150}, disjoint stars at m = 200: all about 0.5.

5. Theorem SPR-CW, Consequence (d): GAP, repaired. The bound contains the additive term Pr[f(X + e) = 0]; the B-scale
   claim needs it to be O(polyloglog / n), and Section 22 has only "1 - o(1)", unproved (and 195/200 in the
   computation of Section 23). By Lemma EXT it is m^(-omega(1)) for k <= (1 - eps) log_{1/p0} m. (Alternative:
   condition BOTH laws on the event f(X + e) = 1, as the ChatGPT note does with its spanning event; the increment of a
   monotone test is pointwise nonnegative, so this costs only the factor 1/(1 - delta).)
   The inspection claim "the hyperplane structure enters only in step 2a" was checked against Sections 2a to 2c of the
   ChatGPT note: correct (2b uses only that Y and X differ in one coordinate, the guards and the certificate; 2c uses
   only that Z given the host and p is a p'-thinning of the host).


## 28. Round 1169: the balanced CLIQUE witness is broken by a max-codegree test; the giant-part version survives it (Lemma CD, F159)
Test. g_theta(x) = [some edge uv of x has codeg_x(u, v) >= theta] (monotone, polynomial size: OR over pairs of
x_uv AND a threshold of the 2(m-2) products x_uw x_vw ... realised monotonically by thresholds of ANDs).
Lemma CD (balanced CW). In the balanced CW (k - 1 equal parts, p fixed), an intra-part pair has expected codegree
(1 - 1/(k-1)) m p^2 and an inter-part edge (1 - 2/(k-1)) m p^2: the gap m p^2/(k-1) exceeds sigma sqrt(2 ln n), sigma^2 =
m p^2 (1 - p^2), as soon as k <= c p sqrt(m / ln m). Then for theta between the maximal inter-part codegree of X and the
typical codegree of e, g_theta(X) = 0 and g_theta(X + e) = 1 with probability 1 - o(1): discrepancy 1 - o(1). With p
mixed over an interval of length Delta, a fixed theta separates only on a sub-interval of p of relative length about
p/(2 (k-1) Delta), so the discrepancy stays Omega(1/k). In the range required by Lemma CW1 (c), k = O(log m), this is
Omega(1/log m), far above the B-scale O(polyloglog/n). Proof sketch: Gaussian approximation of codegrees (sums of
independent indicators), union bound over the n edges for the maximum, and the p-window computation; constants not
optimised.
Computation (experiments/s41/r1169_codegree_attack.py and r1169_codegree_attack_giant.py, outputs r1169_out.txt and
r1169_giant_out.txt; 300 coupled samples, theta fitted on half, advantage on the other half):
| witness | m, k | fixed p = 0.6 | p uniform [0.5, 0.7] |
| balanced | 200, 5 | 0.267 | 0.153 |
| balanced | 400, 5 | 0.567 | 0.207 |
| balanced | 400, 8 | 0.013 | 0.013 |
| giant alpha = 1/2 | 200, 5 / 400, 5 / 400, 8 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 |
(m = 400, k = 8 is below the separation condition at this size, in line with k <= c p sqrt(m / ln m).)
F159. The balanced CLIQUE witness is not a B-scale witness: max-codegree tests distinguish it with advantage Omega(1/k)
under the density mixture (and 1 - o(1) at fixed density). In the giant-part version the extra edge e joins two giant
vertices, whose codegree (1 - alpha) m p^2 is BELOW that of the small-small edges ((1 - 2(1-alpha)/(k-2)) m p^2), so the
maximum is never attained by e and the test fails (0.000 in all runs); together with round 1166 (codegree counts), the
giant-part version survives all codegree tests tried so far. Correction to Section 26 consequence (b): "the balanced CW
works as well" holds only for the probe-composition class of R267; the balanced witness itself fails (this test is not a
large-probe composition: its primitives read 2(m - 2) pairs). R267 is unaffected as a statement.
Lesson for witness design (both sides): the extra element e must not be extreme in any monotone local statistic
(codegree, degree, local subgraph counts) relative to the host's own edges; in the matroid witness this is guaranteed by
symmetry of the column structure, for CLIQUE it needs the giant-part asymmetry, which places e's local statistics in the
middle of the host's range.
Bearing: direct (kills one candidate, keeps the other; adds a design rule).

## 29. Round 1170: local-statistic battery on the giant-part witness; constraint alpha >= 1/2 (Lemma ALPHA); audit-68 alignment
Alignment with audit run 68 (audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md): Lemma CW1 (c) holds with p0 (not p1) in the
range and without the claimed 1 - o(1) (auditor's correction); Lemma TR's first sentence is false (maxterms of CLIQUE_k
need not be complete multipartite, e.g. C5 join K_{k-3}); F158 is to be read as the auditor's Lemma TR' (K_k-freeness
forbids independence on the pairs of any k-set); Claim GR is proved in the independent-label model (auditor's Lemma
GR-ind), exact-size model open; R267's gap was repaired by the auditor. Statements in Sections 22-26 are to be read with
these corrections.
Lemma ALPHA (where e sits in clique-in-common-neighbourhood statistics). Let s_r(uv) be the number of K_r inside the
common neighbourhood of an edge uv (s_1 = codegree, s_2 = K4 through uv). With q = k - 2 small parts of size
(1-alpha) m/q and inter-part density p, the expected values are, up to the common factor (m p^2)^r p^C(r,2):
  e (giant-giant):        C(q, r) ((1-alpha)/q)^r,
  giant-small edge:       C(q-1, r) ((1-alpha)/q)^r,
  small-small edge:       C(q-2, r) ((1-alpha)/q)^r + alpha C(q-2, r-1) ((1-alpha)/q)^(r-1)
(a small-small edge also sees giant vertices, an independent set, so at most one of them per clique). For r = q - 1 the
ratio e : small-small is (1-alpha)/alpha. Hence for alpha < 1/2 the edge e is extreme in s_(k-3) (the statistic is
expensive for large k but cheap for constant k), and the design must take alpha >= 1/2; for alpha >= 1/2 and every r the
maximum of E s_r over host edges is at least that of e (for r = 1 and small r the small-small term with one giant vertex
dominates by a factor of order alpha r/(1-alpha)), so e is never extreme in expectation.
Computation (experiments/s41/r1170_local_battery.py, output r1170_out.txt; m = 120, k = 6, alpha = 0.5 and 0.6, p
uniform on [0.5, 0.7], 160 coupled samples, thresholds fitted on half and evaluated on the other half): statistics
codegree, K4 through an edge, and degree-weighted codegree (sum of degrees of common neighbours); tests "max over edges
>= theta" and "number of edges with statistic >= level" (three levels): held-out advantage 0.000 in all 12 cases
(resolution 1/80). Together with rounds 1166 and 1169 the giant-part witness (alpha >= 1/2) survives every monotone local
statistic tried.
Bearing: direct (narrows the witness design to alpha >= 1/2; evidence, not proof, that local statistics cannot see e).

## 30. Round 1171: reduction of the B-target for the CLIQUE witness to a host-domination inequality (Lemma COMP)
Notation: for fixed (pi, p) let mu = mu_{pi,p} be the product law of X (Bernoulli(p) on H_pi, 0 elsewhere) and, for a
monotone g and a pair i not in X's support, Inf_i(p) = E_mu[g(X + i) - g(X)] (for i in H_pi: E over X with X_i = 0,
i.e. the usual pivotal probability times 1/(1-p)). [Auditor, run 69: MINOR: E[g(X + i) - g(X) | X_i = 0] is exactly the
pivotal probability (no factor), and without conditioning it is (1 - p) times it. In the proof below, 'd/dp E_mu g =
(1 - p) sum Inf_j' is wrong in both readings; the correct relation is sum_{j in H} Inf_j <= d/dp E_mu g, and the Lemma
holds as stated (even without the factor 1/(1 - p1)). See 'Auditor revision (run 69)', item 3.]
Lemma COMP. Suppose that for all (pi, p) in the support,
  (1/|G_pi|) sum_{i in G_pi} Inf_i(p) <= C (1/|H_pi|) sum_{j in H_pi} Inf_j(p).          (*)
Then E g(X + e) - E g(X) <= C / (Delta (1 - p1) min_pi |H_pi|) = O(C/n).
Proof. By Lemma ID the left side of the conclusion is E_{pi,p}[(1/|G_pi|) sum_{G} Inf_i(p)]. By Russo-Margulis,
d/dp E_mu g = sum_{j in H_pi} Pr_mu[j pivotal] = (1 - p) sum_{j in H_pi} Inf_j(p) (with Inf_j defined at X_j = 0).
So E_p[(1/|H|) sum_H Inf_j] <= (1/(Delta (1 - p1) |H|)) integral d/dp E_mu g dp <= 1/(Delta (1-p1) |H|). Average (*) over
p and pi. []
So the B-target for the CLIQUE witness follows from the host-domination inequality (*) with C = polyloglog(n) for every
polynomial-size monotone g; it is the CLIQUE form of the ChatGPT round-28 comparison (U_i = 1 versus U_i = 0), but
averaged over i and with the partition revealed, so no bounded-independence step is needed. For g = CLIQUE_k itself (*)
fails maximally: adding a host pair keeps X (k-1)-partite, so Inf_j = 0 for j in H_pi, while the G-influence is about 1.
Thus (*) says exactly that small monotone circuits cannot tell giant-internal directions from host directions in their
influence profile.
Computation (experiments/s41/r1171_influence_ratio.py, output r1171_out.txt; giant-part witness k = 6, p = 0.6, test
g = [number of edges with codegree >= theta is >= c], theta = median edge codegree + 2, influences averaged over the
central 20-80% range of c, 600 samples): ratio avg_G Inf / avg_H Inf = 1.71 (m = 80), 2.18 (m = 120), 1.73 (m = 120,
alpha = 0.6), 2.07 (m = 200), 1.97 (m = 300); mean count changes G 3.60 to 7.40 versus H 2.01 to 3.79. So C is about 2 and
stable in m for codegree-count tests: discrepancy O(1/n) for this class, consistent with rounds 1166-1170.
Bearing: direct (route (a) reduced to one inequality (*) for all small monotone circuits; first-order mechanism of all
local tests explained).
Other surfaces: ChatGPT round 31 (707d99d) and the owner/ChatGPT note e727c87 closing "milestone B-prime" (re-proof of
Kardes Thm 5.2 with explicit nested inverter) noted; R262's constant-width case cites Kardes Thm 5.2 and is consistent.

## 31. Round 1172: clique-creation statistics satisfy host domination with C < 3 below the threshold size (Lemma KC)
For a count test g = [number of K_(r+2) in x >= c] the influence of a direction is, to first order, the point mass of the
count at c - 1 times the expected number of K_(r+2) created by adding that pair, and the point mass does not depend on the
direction; so the host-domination constant of Lemma COMP is C_r = (expected creations by a G-pair) / (host-weighted
average over H-pairs). Creations are K_r inside the common neighbourhood; by the computation of Lemma ALPHA, with
x = (1 - alpha)/q (common factor (m p^2)^r p^C(r,2) dropped):
  G-pair: C(q, r) x^r;  giant-small: C(q-1, r) x^r;  small-small: C(q-2, r) x^r + alpha C(q-2, r-1) x^(r-1),
host weights proportional to alpha (1-alpha) (giant-small) and (1-alpha)^2 (1 - 1/q)/2 (small-small).
Lemma KC (first order). For every 1 <= r <= q - 1 = k - 3 (created cliques of size <= k - 1) and alpha in [1/2, 1),
C_r < 3; at r = q (created K_k) the host count is 0 and C_r is infinite (this is CLIQUE_k itself).
Computation (experiments/s41/r1172_clique_creation_ratio.py, output r1172_out.txt): max over r <= q - 1 of C_r:
q = 4: 2.20, 2.00, 1.75, 1.63 for alpha = 0.5, 0.6, 0.8, 0.95; q = 10: 2.64, 2.36, 2.02, 1.86; q = 30: 2.87, 2.56, 2.17,
1.98; always attained at r = q - 1 (created K_(k-1)), and C_r < 1 for most intermediate r.
Consequence. Inequality (*) of Lemma COMP holds with C < 3, to first order, for every clique-creation count test of
clique size up to k - 1, uniformly in q = k - 2; the host-domination constant jumps from below 3 to infinity exactly at
clique size k. So any polynomial-size monotone circuit violating (*) must behave like a k-clique detector in its
influence profile; tests of clique size <= k - 1 (even of cost m^(k-1)) cannot. This is the sharpest form so far of
"the giant-part witness hides e from everything except CLIQUE_k itself".
Caveat: first order only (influence = point mass x expected creations; correlations between creation counts and the
count near threshold ignored); the round-1171 Monte Carlo for r = 1 (codegree counts) gave C about 2, consistent.
Bearing: direct (route (a): (*) verified at first order for the natural hierarchy of tests below clique size k).

## 32. Round 1173: rigorous host domination for monotone combinations of clique-count tests (Theorem CC)
Theorem CC. Giant-part witness (alpha >= 1/2), q = k - 2 small parts, p uniform on [p0, p1] (length Delta, p1 < 1). Let
N_1, ..., N_L (L <= n^c) be counts of copies of cliques K_(r_l + 2) with r_l + 2 <= k - 1, and g = Phi(1[N_1 >= c_1], ...,
1[N_L >= c_L]) for any monotone Phi and thresholds c_l. Then
  E g(X + e) - E g(X) <= O((C* + log(L + 1)) / (Delta (1 - p1) n)) + L exp(-Omega(m p0^2)),
where C* = max_l C_(r_l) < 3 (Lemma KC; exact expectations given pi, p).
Proof (sprinkling domination, as in R267 but with count saturation instead of probe guards).
(i) For a pair i not in X let Delta_i^l(X) be the number of copies of K_(r_l + 2) in X + i containing i (K_(r_l) inside the
common neighbourhood). Copies created by different sprinkled pairs that contain exactly one non-X pair are distinct, so
for Z = X plus an independent q-sprinkling of the absent host pairs, N_l(Z) - N_l(X) >= sum_{j sprinkled} Delta_j^l(X).
(ii) Given (pi, p), E Delta_e^l <= C_(r_l) avg_{j in H} E Delta_j^l (Lemma KC is an identity for these expectations up to
(1 + O(1/m)) finite-size corrections), and by vertex-exposure McDiarmid (a vertex lies in at most M^(r-1) cliques of the
common neighbourhood of size M = Theta(m p^2)) both Delta_e^l and the host average are within a factor 2 of their means
with probability 1 - exp(-Omega(m p0^2)). [Auditor, run 69: GAP, repaired. McDiarmid with Lipschitz constant M^(r-1) gives
exp(-Omega(m p0^(4r + r(r-1)))): exp(-Omega_r(m)) for bounded r and nothing when r grows with k. Replaced by auditor Lemma
UE (all extension counts within [1/4, e] of their means, failure exp(-m^(eps/2)) for k <= (1 - eps) log_{1/p0} m). Also
'maximal term <= 2 avg_H' in (iii) is false (ratio 7.6 at q = 4, r = 3); the true bound is 4e/(1 - alpha) times the
average, so K depends on alpha. See 'Auditor revision (run 69)', item 4.]
(iii) Choose q = K (C* + ln(2L)) / ((1 - p1) |H|) with K absolute. Given X (typical), sum_{j sprinkled} Delta_j^l(X) is a
sum of independent bounded terms with mean q (1 - p) |H| avg_H Delta^l >= K (C* + ln 2L) avg_H Delta^l / 2 >=
4 Delta_e^l and maximal term <= 2 avg_H Delta^l (typical X); a Chernoff bound gives failure <= 1/(2L) for each l, so with
probability >= 1/2 all l satisfy N_l(Z) >= N_l(X) + Delta_e^l >= N_l(Y). Hence on the critical event g(X) = 0, g(Y) = 1
every true coordinate of Phi at Y is true at Z, and g(Z) = 1 by monotonicity of Phi (count saturation replaces
certificate saturation).
(iv) Therefore Pr[g(X) = 0, g(Y) = 1] <= 2 E[g(Z) - g(X)] + failures, and given pi, Z is a p'-thinning of H_pi with
p' = p + (1 - p) q, so the density-shift integral gives E[g(Z) - g(X)] <= q / Delta. []
Computation (experiments/s41/r1173_sprinkle_dominance.py, output r1173_out.txt; k = 6, alpha = 1/2, p = 0.6, 40 trials,
K = 8): avg_G Delta / avg_H Delta = 1.04 (triangles, r = 1) and 1.31 to 1.32 (K4, r = 2), matching Lemma KC (1.05 and
1.29 for q = 4); q n = 29.7 to 37.8 (constant in m = 60, 100); Pr[sprinkle gain >= Delta_e] = 1.000 in all cases.
Consequences. Monotone combinations of polynomially many clique-count threshold tests of clique size <= k - 1 have
discrepancy O(log L / n) on the giant-part CLIQUE witness: they cannot detect the planted extra edge at the B-scale. Only
tests involving K_k (C = infinity) escape the argument, i.e. CLIQUE_k itself. The class is incomparable with R267 (count
tests read all pairs; their primitives are not probe guards). [Auditor, run 69: with L = n^c the stated bound is
O(log n / n), which is NOT the B-scale O((log log n)^C / n). Sharpened by the auditor: the union bound is needed only
over the distinct clique sizes (at most k - 3), not over the L thresholds, so the bound is O_alpha((1 + log k)/(Delta (1 - p1) n))
for ANY number of threshold tests: this is at the B-scale. See 'Auditor revision (run 69)', item 4.]
Bearing: direct (rigorous host domination for a natural nontrivial class; route (a) of C1162).

## 33. Round 1174: pattern-count tests (Lemma PC, Corollary of R268); item 59 closing
Observation. The proof of R268 uses only (i) copies of a pattern P created by distinct sprinkled host pairs, each
containing exactly one non-X pair, are distinct; (ii) the ratio C_P = E[copies of P created by a giant-internal pair] /
(host-weighted average over host pairs) is bounded; (iii) concentration of the created counts (vertex-exposure
McDiarmid for fixed-size patterns). Hence R268 holds verbatim for monotone combinations of threshold tests on counts of
ANY fixed patterns P_1, ..., P_L with discrepancy O((max_l C_(P_l) + log L)/n), provided the ratios are bounded; patterns
containing K_k have C = infinity.
Lemma PC (computation of C_P; experiments/s41/r1174_pattern_ratios.py, output r1174_out.txt; 6 hosts x 400 pairs per
type): m = 100, k = 6, alpha = 0.5, p = 0.6: P3 (2-edge path) 0.68, triangle 1.04, C4 0.47, diamond (K4 minus an edge)
0.78, star K_(1,3) 0.44; m = 100, k = 8: 0.66, 0.95, 0.47, 0.69, 0.41; m = 150, k = 6, alpha = 0.6: 0.58, 1.02, 0.36,
0.65, 0.30. All at most about 1: degree-driven patterns are created LESS often by giant-internal pairs (giant vertices
have lower degree), and clique-like patterns follow Lemma KC (< 3 below size k).
Conjecture PC (recorded in OPEN_PROBLEMS as part of item 60): for every pattern P of bounded size with clique number
<= k - 1, C_P <= C absolute (Lemma KC is the clique case). [Auditor, run 69: ERROR: false as stated. The host is
(k-1)-partite, so what matters is the chromatic number, not the clique number: P = C5 join K_(k-3) (k + 2 vertices,
clique number k - 1, chromatic number k) has no copy in X, and copies in X + e: C_P is infinite (C5 at k = 3, the
wheel W5 at k = 4 confirmed by computation). Read 'chromatic number <= k - 1'; likewise 'patterns containing K_k have
C = infinity' above should read 'patterns that are not (k-1)-colourable'. See 'Auditor revision (run 69)', item 5.]
Item 59 summary (rounds 1165-1174; ChatGPT results taken as correct per user instruction): CLIQUE-native witness CW;
balanced version broken (F159), giant-part version (alpha >= 1/2) survives every test tried; F158 / TR' (no bounded
independence for CLIQUE maxterms) circumvented by vertex-label concentration; R267 (large-probe compositions,
ChatGPT round 24 transferred); Lemma COMP (B-target reduces to host domination (*)); Lemma KC (C < 3 below clique size
k); R268 (rigorous for clique-count circuits) and this corollary (pattern counts with bounded C_P). Milestone B open:
(*) for all polynomial-size monotone circuits is the remaining statement on the CLIQUE side, parallel to the ChatGPT
conjecture on the matroid side.
Bearing: direct.

## 34. Round 1175: one sprinkling theorem for mixed primitives; closure under AND/OR; the substitute-set criterion (R269)
Setting: giant-part CLIQUE witness (alpha >= 1/2); Z = X plus an independent q-sprinkling of the absent host pairs
(independent of e). For a monotone h and delta in (0, 1) define its saturation parameter
  s_h(delta) = inf { s : for q = s/n, Pr[h(Z) = 1 | sample] >= 1 - delta on every typical sample with h(X) = 0, h(Y) = 1 }.
Lemma SUB (substitute sets). If on every typical critical sample the substitute set Sub_h(X) = {j in H minus X :
h(X + j) = 1} has size >= n/s, then s_h(delta) <= s ln(1/delta). Proof: Z contains some j in Sub_h(X) except with
probability (1 - q)^(n/s) <= exp(-q n / s); monotonicity gives h(Z) >= h(X + j) = 1. []
Examples. Probe guards (R267): s = O(w + ln(1/delta)) (count of available coordinates in the probe). Pattern-count
thresholds (R268 and Section 33): s = O(C_P + ln(1/delta)) (count saturation). CLIQUE_k: Sub = empty, s = infinity.
Lemma CL (closure). (a) OR: s_(OR h_i)(delta) <= max_i s_(h_i)(delta) (on a critical sample some child is critical;
saturate it). (b) AND of fan-in F: s_(AND h_i)(delta) <= max_i s_(h_i)(delta/F) (children true at X stay true at Z by
monotonicity, Z >= X; the critical children, at most F, all saturate with probability >= 1 - delta by a union bound).
(c) Monotone outer function Phi with positive certificates of size <= C: s(delta) <= max_i s_(h_i)(delta/C) (round-24
certificate argument).
Theorem MS (R269). If every primitive h_i of g = Phi(h_1, ..., h_L) has s_(h_i)(delta) <= K (w + ln(1/delta)), and Phi
has positive certificates of size <= C, then
  E g(X + e) - E g(X) <= 2 K (w + ln(2C)) / (Delta n) + Pr[atypical] + Pr[f(Y) = 0].
In particular probe guards and pattern-count thresholds (bounded C_P) may be mixed freely in one monotone circuit:
discrepancy O((w + max C_P + log(C + 1))/n). Proof: on a typical critical sample, Lemma CL (c) gives g(Z) = 1 with
probability >= 1/2; hence Pr[critical] <= 2 E[g(Z) - g(X)] <= 2q/Delta (density-shift integral, given pi Z is a
p'-thinning of H_pi). []
Bounded depth. Iterating Lemma CL, a depth-d monotone circuit of fan-in <= S whose LEAVES are primitives with
s <= K (w + ln(1/delta)) has s_top(1/2) <= K (w + d ln S + ln 2), i.e. discrepancy O((w + d log S)/n): polynomial-size
constant-depth (even polylog-depth) monotone circuits over saturating primitives are at the B-scale. [Auditor, run 69: ERROR in
the last clause: the inequality O((w + d log S)/n) is correct, but with polynomial fan-in S it is O(log n / n) already at
depth 1, and polylog(n)/n at polylog depth; the B-scale is (log log n)^C / n. The clause holds only when d log S =
(log log n)^O(1) (for example fan-in polylog n and depth (log log n)^O(1)). See 'Auditor revision (run 69)', item 6.]
Where it fails (precise obstacle). Raw input literals are not saturating: x_e is critical only through e itself, which is
never sprinkled (Sub_(x_e) = empty). Every gate of an actual circuit over the inputs x_i sits above literals, so the
induction must start from gates whose substitute sets are large on critical samples. The pointwise requirement fails in
general (ChatGPT round 29: pointwise counterexample with average discrepancy O(1/r)); the averaged requirement is exactly
host domination (*) of Lemma COMP. So: (*) holds for every circuit that can be rewritten, with polylog depth and
polynomial fan-in, over saturating primitives (probe guards, pattern-count thresholds of bounded C_P, any gate with
linear substitute sets); the remaining class is circuits whose critical gates are narrow (depend on few host pairs) for a
non-negligible fraction of critical samples.
Bearing: direct (unifies R267 and R268; reduces (*) to rewriting circuits over wide primitives; identifies narrow critical
gates as the obstacle, matching the ChatGPT round-29 obstruction).

## 35. Round 1176: hybrid charging of narrow and wide gates (Lemma HYB); gate-sum charging loses the frontier size (F160); narrow k-clique detectors are useless (Lemma RC)
Frontier decomposition. Cut a monotone circuit g of size S at the narrow frontier: g = Phi(h_1, ..., h_L), L <= S, where
each h_i depends only on pairs inside a vertex set W_i with |W_i| <= w0, and every gate above the frontier depends on
more than w0 vertices (for an actual circuit the h_i are the maximal gates with support <= w0).
Lemma HYB (hybrid inequality). For the giant-part witness,
  E g(Y) - E g(X) <= sum_i E[h_i(Y) - h_i(X)] restricted to critical samples where h_i is the only flipped frontier
  gate in a certificate, + (sprinkling bound of R269 for samples whose flipped certificate gates are all wide),
and each local term satisfies E[h_i(Y) - h_i(X)] <= Pr[e subset W_i] * d_i, where d_i is the discrepancy of h_i on the
witness restricted to W_i (again a giant-part instance, on |W_i| vertices). With Lemma COMP applied locally,
d_i <= C_i / (Delta |H cap W_i|), so each term is O(C_i / (Delta n)) and the sum is O(L max C_i / (Delta n)). [Auditor, run 70: MINOR: Lemma HYB is a heuristic, not a
proved statement: the displayed inequality is not well formed (no definition of the restricted expectation), the witness
restricted to W_i is not a giant-part instance (the numbers of giant and small vertices in W_i are random and parts may
be empty), and C_i is an assumed local constant. Nothing later uses it. See 'Auditor revision (run 70)', item 1.]
F160 (gate-by-gate charging). Summing local discrepancies over frontier gates loses the factor L (up to S): each local
term is charged to its own density derivative, and these derivatives can add up to L/Delta. The loss is an artefact of
the accounting, not of the witness: for g = OR of L narrow gates with disjoint supports, the output derivative
d/dp E g is itself about the sum of the gate derivatives, so (*) holds at the output level with constant max C_i. The
correct charging must go through output-level pivotality (Lemma COMP for g itself), as in ChatGPT round 25 ("scalar
signed error alone is not compositional") and round 26 (separator context amortization). Recorded as a failed method.
Lemma RC (narrow k-clique detectors). For a fixed vertex set W with |W| = k, Pr[W spans K_k in Y but not in X] <=
(k^2 / |G_pi|) * Pr[W rainbow-compatible] * p^(C(k,2) - 1) <= k^2 p^(C(k,2) - 1) / (alpha^2 n), so an OR over S fixed k-sets
(size O(S k^2)) has discrepancy <= S k^2 p^(C(k,2)-1) / (alpha^2 n) = o(1/n) whenever S <= p^(-C(k,2)/2). Narrow detectors
of the planted structure are useless because any fixed small set rarely hosts the k-clique through e. So narrow gates can
contribute only through their aggregation, which is again an output-level question.
Consequence. The narrow/wide split does not by itself prove (*); it shows that (i) wide critical gates are handled by
R269, (ii) narrow gates individually have local discrepancy O(1/n) (Lemma RC, local COMP), and (iii) the missing step is
an output-level amortisation over many narrow gates, the same gap as on the ChatGPT side.
Bearing: direct (sharpens the obstacle; one failed method recorded).
## Auditor revision (2026-12-06, second AI audit, run 69)

Scope: Sections 27 to 34 (rounds 1168 to 1175), blob b76c8f8ab4 of this file before this revision (HEAD 0380cd9). No
original text was deleted; six bracketed annotations were inserted (Sections 27, 30, 32, 32, 33, 34). This revision stands
after Section 35 (round 1176, pushed during the run) only because of the merge order; Section 35 is NOT audited. The ChatGPT notes of
rounds 25 to 29 quoted in the table of Section 27 were NOT read: the column 'CW' of that table is not audited beyond
Lemma NP. Test: audits/scripts/audit_r1168_r1175_host_domination.py (modes kc, np, comp, pc, cd, cc). Details:
audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 69.

1. Section 27. Lemma ID, Lemma NP: second AI audit: no gap found (NP: the two numbers are limits in q; at q = 4 they are
   0.328 and 0.325, so the constant separation needs q large). Lemma MED: MINOR. (a) The proof is for independent labels
   (the cost (m + 1)^(k-1) of conditioning on exact sizes is not absorbed by n^(-C')). (b) |B| >= C m log n suffices for
   every probe (d_max <= m), so 'spread' is not needed. (c) What extends is the availability step 2a only. In steps 2b,
   2c of R267 the sprinkling rate theta must satisfy theta |A cap B_j| >= c (w + log C) for every probe, so the resulting
   bound is O((w + log(C+1))/(Delta min_j |B_j|)): for probes of size n^(1/2 + o(1)) this is n^(-1/2 - o(1)), not O(1/n).
   For non-linear probes the O(1/n) bound comes from Pr[e in B] (Lemma SP), which the sprinkling argument does not see;
   a composition theorem covering medium probes at the scale 1/n is NOT proved.

2. Sections 28, 29. Lemma CD and F159: second AI audit: no gap found at the level claimed (proof sketch; the window
   computation p/(2 (k-1) Delta) was redone). Independent run (mode cd, m = 400, k = 5, p = 0.6, 60 samples): balanced:
   e exceeds the host maximum in 75 percent of the samples, held-out advantage 0.600 (the note: 0.567); giant part:
   codegree of e 70.6 against host maximum 125.5, advantage 0.000. Lemma ALPHA: no gap found; the inequality
   'small-small >= e for alpha >= 1/2 and all r <= q - 1' was checked algebraically (it reads
   alpha q >= (1 - alpha)(2 + (r - 1)/(q - r))) and numerically (q <= 1000). It is a statement about expectations only.

3. Section 30, Lemma COMP: second AI audit: no gap found in the statement; MINOR in the normalisation. With
   Inf_j = E_mu[g(X + j) - g(X)] (so Inf_j = (1 - p) Pr[j pivotal] for j in H), Russo-Margulis gives
   sum_{j in H} Inf_j = (1 - p) d/dp E_mu g <= d/dp E_mu g, hence E_p[(1/|H|) sum_H Inf_j] <= 1/(Delta |H|) and the
   conclusion holds with C/(Delta min |H_pi|) (mode comp: derivative 1.909 = pivotal sum; unconditional sum 0.764).

4. Sections 31, 32 (Lemma KC, Theorem CC = R268): second AI audit: gap repaired, statement sharpened.
   Lemma KC. The bound C_r < 3 is now proved, not only computed: dividing by C(q, r) x^r, the giant-small term is
   (q - r)/q >= 1/q and the small-small term is >= alpha r (q - r)/((q - 1)(1 - alpha)) >= alpha/(1 - alpha), with
   equality in both at r = q - 1; hence C_r <= C_(q-1) = ((1 + alpha) q - (1 - alpha))/(alpha (q + 1)) < (1 + alpha)/alpha
   <= 3 for alpha >= 1/2. The supremum 3 is approached (q -> infinity, alpha = 1/2). Mode kc reproduces the table.
   GAP in step (ii) of Theorem CC. For clique sizes growing with k the vertex-exposure McDiarmid bound is void, and the
   stated error term L exp(-Omega(m p0^2)) is not proved (for bounded r the proof gives exp(-Omega_r(m))). In step (iii)
   'maximal term <= 2 avg_H' is false: small-small pairs create more copies than the average by a factor up to
   |H|/w_ss (measured 7.6 at q = 4, r = 3). Repair:

   Auditor Lemma UE (uniform extension counts). Fix pi with small parts of size >= s, p >= p0, and r* >= 1. For a vertex
   set T and a part V (the giant part or a small part) containing no vertex of T let C_V(T) be the set of vertices of
   V adjacent in X to all of T. Then |C_V(T)| ~ Bin(|V|, p^|T|) (all pairs between V and T are host pairs, and they
   are disjoint from the pairs inside T), so the event U = {every |C_V(T)| with |T| <= r* + 1 is within a factor
   1 +- 1/k of its mean} fails with probability at most delta_U = 2 (q + 1) m^(r* + 1) exp(-s p0^(r* + 1)/(3 k^2)).
   On U, for every pair ab (present or not, of any type) and every r <= min(r*, k): the number Delta_ab^r(X) of K_r in the
   common neighbourhood of a, b is the sum over r-sets of parts W_1, ..., W_r avoiding the parts of a and b of
   sum_{x_1 in C_{W_1}(a,b)} sum_{x_2 in C_{W_2}(a,b,x_1)} ..., a product of r factors each within 1 +- 1/k of
   |W_i| p^(i+1); so mu/4 <= Delta_ab^r(X) <= e mu with mu = E Delta_ab^r (exponent check: sum_{i<=r} (i+1) = 2r + C(r,2)).
   For k <= (1 - eps) log_{1/p0} m and r* <= k - 3: s p0^(r*+1) >= (1 - alpha) m^eps / (2k), so delta_U <= exp(-m^(eps/2)).

   Theorem CC' (replaces Theorem CC). Giant-part witness with alpha in [1/2, 1), q = k - 2 >= 2 small parts of equal size
   s, p uniform on [p0, p1], p1 < 1. Let g = Phi(1[N_1 >= c_1], ..., 1[N_L >= c_L]) with Phi monotone, L ARBITRARY, each
   N_l the number of K_(r_l + 2) with r_l <= r* <= k - 3, and let R <= k - 3 be the number of distinct clique sizes. Then
     E g(X + e) - E g(X) <= 2 K (C* + ln(2R)) / (Delta (1 - p1) |H|) + delta_U + 2 exp(-(1 - p1) w_ss / 8),
   with K = 700/(1 - alpha), C* = max_l C_(r_l) < 3, w_ss the number of small-small host pairs, |H| = (1 - alpha^2 - (1 - alpha)^2/q) n (1 + o(1)).
   In the range k <= (1 - eps) log_{1/p0} m this is O_alpha((1 + log k)/(Delta (1 - p1) n)) = O(log log n / n).
   Proof. Typical X: U holds and, for both types t (giant-small, small-small), at least (1 - p) w_t / 2 of the w_t host
   pairs of type t are absent (Chernoff: failure <= exp(-(1 - p1) w_t / 8)). Write mu_t^r for the mean creation count
   of a pair of type t, mu-bar = (w_gs mu_gs + w_ss mu_ss)/|H|, and mu_G = C_r mu-bar (the identity behind Lemma KC,
   exact for equal part sizes). On a typical X, for each size r: (a) Delta_e <= e C_r mu-bar; (b) T = sum over absent
   host pairs of Delta_j >= (1/4)((1 - p)/2) sum_t w_t mu_t = (1 - p)|H| mu-bar / 8; (c) every Delta_j <= b = e max_t mu_t
   <= 4 e mu-bar/(1 - alpha), because w_gs/|H| >= alpha and w_ss/|H| >= (1 - alpha)/4. Sprinkle the absent host pairs
   independently with rate theta = K (C* + ln 2R)/((1 - p1)|H|). The gain S_r = sum of Delta_j over sprinkled j has mean
   M >= theta T >= K (C* + ln 2R) mu-bar/8 and independent terms in [0, b], so Pr[S_r <= M/2] <= exp(-M/(8b)) <=
   exp(-K (1 - alpha)(C* + ln 2R)/(256 e)) <= 1/(2R), and M/2 >= K C* mu-bar/16 >= e C_r mu-bar >= Delta_e. By step (i)
   and a union bound over the R sizes (not over the L thresholds: the event N_l(Z) >= N_l(Y) does not depend on c_l),
   with probability >= 1/2 over the sprinkling, N_l(Z) >= N_l(X) + Delta_e^(r_l) = N_l(Y) for all l, so g(Z) >= g(Y).
   Z is independent of e given X, hence Pr[g(X) = 0, g(Y) = 1, X typical] <= 2 E[g(Z) - g(X)]. Given pi, Z is a
   p'-thinning of H_pi with p' = p + (1 - p) theta; the substitution u = p + (1 - p) theta gives
   E[g(Z) - g(X)] <= theta (1 - p0)/((1 - theta) Delta) <= theta/Delta for theta <= p0. []
   Remarks. (1) The alpha >= 1/2 hypothesis is used only for C* < 3; for any alpha in (0, 1) the theorem holds with
   C* < (1 + alpha)/alpha and K = 175 max(1/alpha, 4/(1 - alpha)). (2) With independent labels the part sizes vary by a factor 1 + O(sqrt(k log m / m)) and
   the ratio mu_G/mu-bar changes by 1 + o(1) for r <= k; not written out. (3) Test (mode cc; m = 64, 96, k = 6, sizes
   K_3, K_4, K_5 simultaneously): Delta_e / average = 1.07, 1.36, 2.46 (Lemma KC: 1.05, 1.29, 2.20); max_j Delta_j /
   average = 2.3, 4.2, 7.7; Pr[gain >= Delta_e for all three sizes] = 0.64, 0.92, 0.999, 1.000 at
   theta |H| (1 - p) = 1, 2, 4, 8 times (C* + ln 2R). The constant 700/(1 - alpha) is far from optimal.

5. Section 33. The corollary (pattern counts) is conditional on bounded C_P, on concentration, and (not stated) on
   max_j E Delta_j^P <= c avg_H; with these the proof of Theorem CC' applies, with the union over distinct patterns.
   Lemma PC is a computation (not re-run). Conjecture PC (C1174): ERROR, false as stated. Counterexample: P = C5 join
   K_(k-3). It has clique number k - 1 and chromatic number k; X is (k-1)-partite, so X + j contains no copy of P for a
   host pair j, while X + e does: colour the k - 3 apex vertices and the C5 path u, a, w, b, v with u, v, w in the giant
   part (e = uv; a, b and the apexes in distinct small parts; this needs q = k - 2 parts: a, b may share one colour).
   Mode pc: C5 at k = 3: 77.5 embeddings through a giant pair, 0 through host pairs; wheel W5 at k = 4: 12.6 and 0.
   Corrected statement: 'for every bounded-size pattern P with chromatic number <= k - 1'. For constant k this matters
   as it stands; for k -> infinity and bounded |V(P)| every P is (k-1)-colourable and the conjecture is unaffected,
   but the 'known' line should say that the obstruction to finite C_P is non-(k-1)-colourability, not containing K_k.
   Consequence for the reading of Sections 31, 32 ('only CLIQUE_k itself escapes'): within clique counts, yes; in
   general every monotone test that vanishes on (k-1)-colourable graphs escapes, for example subgraph tests for
   edge-critical k-chromatic graphs such as C5 join K_(k-3) (which have k + 2 vertices, so cost m^(k+2) by brute force).

6. Section 34 (R269). Lemma SUB, Lemma CL (a), (b), (c), Theorem MS: second AI audit: no gap found (the definition of
   s_h is monotone in the rate by coupling; in Theorem MS the term Pr[f(Y) = 0] is superfluous; the density-shift
   constant is theta (1 - p0)/((1 - theta) Delta)). The example 'pattern-count thresholds: s = O(C_P + ln(1/delta))'
   holds with the constant K = 700/(1 - alpha) of Theorem CC' and typicality = Lemma UE. ERROR in the interpretation
   'polynomial-size constant-depth (even polylog-depth) circuits over saturating primitives are at the B-scale': the
   bound O((w + d log S)/n) is O(log n / n) for fan-in S = n^c at depth 1. The target is (log log n)^C / n; a factor
   log n costs log2 log2 n in the deficit, the loss that Section 22 (T5) says must be avoided. True as stated only for
   d log S = (log log n)^O(1). Partial remedy inside the note: in Lemma CL the union bound is over distinct saturation
   EVENTS, not gates (as in Theorem CC', where all thresholds of one count saturate together); an AND of n^c thresholds
   of the same O(log n) counts costs log log n, not log n. For AND gates over genuinely different probes the log S loss
   stands, and the matching statement on the matroid side (certificate size C = polylog) has the same restriction.


## 36. Round 1177: the round-23 cofactor theorem does not transfer to the CLIQUE witness as proved (F161); sparse-block version (Lemma CF-sparse)
Alignment with audit run 69: Conjecture PC must be stated with chromatic number <= k - 1 instead of clique number
(C5 join K_(k-3) has clique number k - 1 but cannot occur in X); R268's gap repaired by the auditor (Lemma UE, Theorem
CC'). Read Sections 32-34 with these corrections.
What the ChatGPT round-23 cofactor theorem uses (taken as correct for the matroid witness). For a block B of at most t
coordinates and z = X cap B: (a) conditional on z the mask bits on the absent coordinates of B are independent (t-wise
independence: z depends only on the mask on B); (b) for every FIXED set S of absent coordinates, with Z_i = 1 on outside
coordinates and Z_i = -4 on available host coordinates, E[exp(lambda sum_S Z_i) | z] <= 1; (c) the family of possible
pivotal sets in B is fixed by z and g (K_j(z) sets), so the maximum D_j has E[D_j | z] <= lambda^(-1) ln(1 + K_j(z)).
Both separator / treewidth corollaries (round 26) are built on (c).
F161 (direct transfer fails). For the CLIQUE witness both (a) and (b) fail. (a): z on a dense block reveals vertex labels
(present pairs join different parts; on a dense block the partition is recoverable), so the conditional mask law is far
from product. (b): for S = all pairs inside a vertex set U of size u, with labels independent, Pr[U subset of the giant
part] = alpha^u and then sum_S Z_i = C(u, 2), so E exp(lambda sum_S Z_i) >= alpha^u exp(lambda C(u,2)), unbounded for
u >> (1/lambda) ln(1/alpha); a pivotal family containing the clique sets of C(m, u) vertex sets has
max_S sum Z_i of order u^2 while ln K is only u ln m, so D_j >> ln K_j once u >> ln m. The exponential-moment step must
therefore be replaced by a bound sensitive to the vertex structure of the pivotal sets.
Lemma CF-sparse (what survives). Suppose every set in the pivotal family of block B has maximum vertex degree <= d (as a
graph on [m]), and condition only on the labels of the vertices outside V(B) (vertex labels independent, the
independent-label model of audit run 68). Then sum_S Z_i is a function of the labels of V(S) with Lipschitz constants
d_S(v) <= d, its mean is <= -c |S| for weights Z = 1 on giant-internal and Z = -c' on available host pairs with c' a
constant depending on (alpha, p1), and McDiarmid gives Pr[sum_S Z_i > t] <= exp(-t^2 / (2 d |S|)); optimising over t and
taking the maximum over K sets yields E D_B <= O(d ln(1 + K_B)). Hence the cofactor theorem holds for CW with a loss
factor d (the maximal vertex degree of pivotal sets): d(h) <= O((1 + sum_B d_B ln(1 + K_B))/n), PROVIDED the conditioning
in (a) can be restricted to labels outside V(B), i.e. for blocks B whose present pairs z do not determine the labels of
V(B) (sparse blocks, e.g. forests of pairs, where given z the labels are still nearly independent). Matchings (d = 1)
recover the matroid bound. Proof sketch only for the conditioning step; the McDiarmid step is standard.
Consequence. The output-level amortisation tools of the ChatGPT line (rounds 23 and 26) transfer to CLIQUE only for
blocks that are sparse as graphs on the vertex set; dense blocks (which is what a vertex-separator decomposition of a
circuit on graph inputs naturally produces, since a gate touching u vertices may read all C(u,2) pairs) reveal the
hidden partition through z. The right graph analogue of the input-weighted separator number must therefore be measured in
VERTICES, and blocks must be vertex-disjoint induced pieces with the labels of each piece averaged out; that changes the
counting in (c) from pairs to vertices and is the next step.
Bearing: direct (identifies exactly why the strongest ChatGPT amortisation tool does not carry over, and what survives).

## 37. Round 1178: the CLIQUE witness reveals its partition through vertex stars (Lemma LR, F162); (*) as a derivative comparison on the host subcube (Lemma SC)
Lemma LR (label revelation). In the giant-part witness the label of a vertex v is determined, up to error exp(-Omega(m p)),
by the X-pairs at v alone (its star, m - 1 pairs = O(sqrt n) coordinates): giant vertices have degree about (1-alpha) m p,
small-part vertices about (1 - (1-alpha)/(k-2)) m p, a gap of order m p (Chernoff); the whole partition into giant / small
is then recovered from X. [Auditor, run 70: MINOR: 'by the X-pairs at v alone' needs p known. p is uniform on
[p0, p1] and the two degree ranges overlap when p1 (1 - alpha) > p0 (1 - x) (alpha = 1/2, q = 4: p1/p0 > 1.75), so one
star does not determine the label; the stars of O(log m) vertices, or the edge count of X, give p and then the claim
holds. F162 is unaffected when (pi, p) or many stars are conditioned on.] Computation (experiments/s41/r1178_label_recovery.py, output r1178_out.txt; 20 graphs each):
degree-threshold label error 0.0030 (m = 100), 0.0005 (m = 200), 0.0000 (m = 400, k = 8, alpha = 0.5 and 0.6); after one
refinement (vertices with < 2 neighbours inside the guessed giant set) 0.0055, 0.0000, 0.0000, 0.0000.
F162 (hidden-structure proofs). Every proof method that conditions on the input outside a block of coordinates and uses
residual randomness of the hidden structure inside the block (ChatGPT rounds 23, 25-29; the vertex-piece cofactor
theorem proposed in round 1177) fails for the CLIQUE witness as soon as the conditioned input contains whole vertex
stars: O(sqrt n) coordinates reveal a vertex label, whereas in the matroid witness hidden structure survives
conditioning on up to t = rho r = Theta(n) coordinates. For CW the only randomness that hides e is (i) the uniform
position of e in G_pi and (ii) the thinning; proofs must go through Lemma ID with the partition fully revealed, i.e.
through the comparison (*) of directional influences under the product law, exactly as in R267-R269.
Lemma SC (reformulation of (*) on the host subcube). Given (pi, p), let mu_(p, eps) be the product law with Bernoulli(p)
on host pairs H_pi and Bernoulli(eps) on giant-internal pairs G_pi (0 on small-intra pairs). Then
  sum_{i in G} Inf_i = d/d eps E_(mu_(p, eps)) g at eps = 0,   (1 - p) sum_{j in H} Inf_j = d/dp E_(mu_(p, 0)) g,
[Auditor, run 70: MINOR: the second identity has the factor on the wrong side (same slip as in Section 30): with
Inf_j = E_mu[g(X + j) - g(X)] it reads sum_{j in H} Inf_j = (1 - p) d/dp E g; with Inf_j defined at X_j = 0 it reads
sum_{j in H} Inf_j = d/dp E g. The first identity is correct. The verbal reading of (*) is unaffected up to 1 - p.]
so (*) with constant C says: per pair, the rate at which g turns on when giant-internal pairs are sprinkled in is at most C
times the rate for host pairs. On the host subcube {x subset K_pi} CLIQUE_k is identically 0, so it violates (*)
maximally; a small monotone circuit satisfying (*) must not "anticipate" leaving the (k-1)-colourable subcube K_pi, for a
random hidden pi. This is the critical-pair (one-edge) version of the classical Razborov / Alon-Boppana distinction
between planted cliques and complete (k-1)-partite graphs; the approximation method controls constant-advantage
distinguishers, while (*) needs advantage at scale polyloglog/n per critical pair. Natural next tool: a fractional
approximation-method bound in which errors are charged per critical pair (as in ChatGPT round 28's gatewise truncation),
now applied with pi revealed.
Bearing: direct (rules out a whole proof family for CW; recasts (*) as a sharp critical-pair version of the monotone
clique-versus-colouring problem).

## 38. Round 1179: Razborov's clique-indicator approximators saturate on the dense witness (F163); count approximators and the critical-pair approximation conjecture (C1179)
Razborov / Alon-Boppana approximators replace each gate by an OR of clique indicators [U] (U a vertex set of size <= l,
[U](x) = 1 iff U spans a clique of x), with sunflower plucking, and count errors on sparse positives (a planted K_k) and
complete (k-1)-partite negatives. On the CLIQUE witness both X and Y are dense and contain K_l for every l <= k - 1 in
large numbers (X contains transversal cliques of the small parts plus one giant vertex).
Computation (experiments/s41/r1179_indicator_saturation.py, output r1179_out.txt; 5 graphs each): mean numbers of K_l in X
for m = 40, k = 5, p = 0.6: 312, 588, 238 (l = 2, 3, 4; minima 305, 518, 150); m = 60, k = 6, p = 0.6: 744, 2546, 2467,
586 (minima 723, 2396, 1968, 346); m = 60, k = 6, p = 0.5: 616, 1422, 759, 78 (minima 599, 1215, 498, 32); K_k never.
F163. Any approximator that is an OR of clique indicators of size <= k - 1 is identically 1 on X and on Y [Auditor, run 70:
false as worded, and the parenthesis that follows concedes it: Razborov approximators are ORs of at most M FIXED vertex
sets, and such an OR is 1 on X with probability at most M p1^(C(l,2)) for sets of size l, not identically 1. Only
symmetric ORs saturate. F163 is therefore a heuristic remark (the classical error counts are taken on other
distributions), not a proof that the approximation method cannot be adapted. See 'Auditor revision (run 70)', item 4.] (every such OR
with at least one nontrivially satisfiable term is triggered by some copy, if the terms range over all vertex sets of
a size; for FIXED vertex sets the indicators are rare, Lemma RC, and their discrepancy is negligible), so the classical
approximation method has no handle on this witness: its error counts are per input on sparse positive / complete
negative laws, while here every gate's value on X and Y is decided by dense counts. The method must be rebuilt with
COUNT-based approximators.
Reduction (trivial but exact). For any monotone A,
  E g(Y) - E g(X) <= E A(Y) - E A(X) + Pr[(g(X), g(Y)) = (0, 1) and (A(X), A(Y)) != (0, 1)],
so if every polynomial-size monotone circuit g admits a monotone combination A of pattern-count thresholds (bounded C_P,
R268 / R269) whose critical pairs cover those of g up to probability eta, then (*) / the B-target holds with error eta.
C1179 (critical-pair count approximation, recorded in OPEN_PROBLEMS). Is every size-s monotone g on the giant-part CLIQUE
witness covered, up to probability polyloglog(n)/n, by the critical pairs of a monotone combination of poly(s) pattern-count
thresholds of chromatic number <= k - 1? This is the CLIQUE analogue of the ChatGPT round-25 "scalar sprinkling
approximation" request (approximate every size-s monotone circuit by poly(s) narrow probes preserving the increment),
which is OPEN there; R268 / R269 show that the approximator side is fine, so C1179 is exactly the remaining content of
(*).
Bearing: direct (rules out the classical approximation method in its standard form; formulates the precise remaining
statement on the CLIQUE side, parallel to the ChatGPT open lemma).

## 39. Round 1180: random small monotone circuits satisfy host domination with C < 2 (computation); first-order closure of the ratio under AND / OR of count thresholds (Lemma GATE)
Computation (experiments/s41/r1180_random_circuits.py, output r1180_out.txt). Giant-part witness k = 6, alpha = 0.5,
p = 0.6, m = 30, 40, 50. Layered monotone threshold circuits of depth 1, 2, 3 with 400 gates per layer; bottom layer of
three kinds: 'random' (12 uniform pair variables), 'star' (10 pairs at one random vertex, degree type), 'dense' (all
pairs inside a random 6-set, induced density type); upper layers threshold over 12 random gates of the layer below;
every gate threshold calibrated at the median of its input count under X; output [number of top gates true >= c],
influences averaged over c in the central 20-80% range; 4 independent circuits per configuration, 2000 coupled samples
(X, X + i, X + j), i uniform giant pair, j uniform absent host pair. Ratio Inf_G / Inf_H over all 108 circuits:
between 1.01 and 1.81; 'random' 1.01-1.15, 'dense' 1.08-1.53, 'star' 1.11-1.81; no growth with depth (depth 3 ranges
1.02-1.52) or with m (m = 50 maximum 1.81 at depth 2 star, depth 3 maximum 1.43). So (*) holds with C < 2 for every
random circuit tried; no candidate violation. The excess over 1 comes from the bottom layer (vertex-local gates see
the giant vertices' depressed degree), and upper layers do not amplify it.
Lemma GATE (first order, same regime as Lemma KC). Let f1 = [N1 >= a], f2 = [N2 >= b] be count thresholds whose counts
are jointly approximately Gaussian under X and whose increments under a single added pair are O(1) and asymptotically
independent of (N1, N2) given the direction. Then for every direction i,
  Inf_i(f1 AND f2) = phi_1(a) E[D1_i] Pr[N2 >= b | N1 = a] + phi_2(b) E[D2_i] Pr[N1 >= a | N2 = b] + lower order,
and the same with N_Q < b for OR; the conditional factors do not depend on i. Hence C(f1 AND f2), C(f1 OR f2) <=
max(C(f1), C(f2)) to first order, and by induction every monotone circuit over count thresholds (in particular every
circuit of the C1179 approximator class) has host-domination constant at most the largest pattern constant C_P (< 3 by
Lemma KC for chromatic number <= k - 1) [Auditor, run 70: ERROR in the parenthesis: Lemma KC covers cliques only, and by
Lemma BR of Section 40 C_P is unbounded over (k-1)-colourable patterns. What is true: C_P < (1 + alpha)/alpha for
cliques, and C_P <= 4 (1 + alpha)/(1 - alpha) for patterns in which every edge ab has d(a) + d(b) <= q/2 + 2 (auditor
Lemma LD, 'Auditor revision (run 70)', item 6).]. Proof sketch: write Inf_i(f1 f2) = Pr[f1 f2 (X + i) = 1 > f1 f2 (X)], split by
which threshold is crossed, and use the local limit for the count crossing a with the other count conditioned. []
This is the gate-level identity requested in round 1179: AND of two count thresholds is not a count threshold, but its
ratio is a convex combination of the two ratios, so the approximator side of C1179 is closed under composition (first
order; the error terms are the same as in R268's saturation argument and are not controlled uniformly in depth here).
Bearing: direct but calibration-level: (*) and C1179 survive an empirical search over three circuit families and
depths 1-3; the remaining gap is entirely the approximation step (circuits whose gates are not count thresholds with
Gaussian counts, e.g. narrow critical gates of Lemma HYB).

## 40. Round 1181: adversarial patterns: the host-domination constant of (k-1)-colourable patterns grows exponentially with pattern size (Lemma BR, R270; F164)
Setting: first-order constant of a count test [#copies of P >= c] (Lemma KC regime, limit m -> infinity), with part
weights w_0 = alpha (giant), w_i = x = (1 - alpha)/q (i = 1..q), h = 1 - alpha^2 - q x^2:
  C_P = [sum_{ab in E(P)} M_G(ab) / alpha^2] / [e(P) hom_w(P) / h],
M_G(ab) = weighted colourings of V(P) proper on P - ab with a, b both giant, hom_w(P) = weighted proper colourings.
Computation 1 (experiments/s41/r1181_pattern_sup.py, output r1181_out.txt): exhaustive over all connected graphs on
<= 7 vertices with chi <= k - 1. Maximum C_P by number of vertices: k = 5, alpha = 0.5: 1.000, 1.200, 2.000, 1.778,
1.917, 2.880 (2..7 vertices); k = 6, alpha = 0.5: max 2.200; k = 6, alpha = 0.75: max 1.800.
Computation 2 (r1181_pattern_climb.py, output r1181_climb_out.txt; hill climbing, lower bounds): k = 5, alpha = 0.5:
3.963 (8 vertices), 5.228 (9 vertices); k = 6: 2.327 (8 vertices). Growth with |P| suggested a structural family:
Lemma BR (bridge patterns). Let A_N be the complete (k-1)-partite graph with one part of size N (containing a) and
k - 2 singleton parts, B_N a disjoint copy (containing b), P_N = A_N + B_N + ab. Then chi(P_N) = k - 1 and
  C_{P_N} >= h (alpha/x)^(N-1) / (alpha^2 q (q + 2) e(P_N)),   e(P_N) = 2(N(k-2) + C(k-2, 2)) + 1,
so C_{P_N} grows like (alpha/x)^N / N (alpha/x = q alpha/(1 - alpha) >= q >= 2).
Proof. Proper colourings of a block: the big part gets one colour, the singletons the other k - 2 colours bijectively,
so the block weight is W_g = (k-2)! alpha^N x^(k-2) if the big part is giant and W_s = (k-2)! x^N alpha x^(k-3) for each
of the q small colours; W_g / W_s = (alpha/x)^(N-1) >= 1. In P_N, a and b must get different colours, so
hom_w(P_N) = (W_g + q W_s)^2 - W_g^2 - q W_s^2 <= 2q W_g W_s + q^2 W_s^2 <= q (q + 2) W_g W_s. The bridge term alone gives
M_G(ab) / alpha^2 >= W_g^2 / alpha^2 (both big parts giant; every other summand is >= 0). Divide. []
Computation 3 (r1181_bridge_family.py, output r1181_bridge_out.txt; exact C_{P_N}): k = 4, alpha = 0.5: 1.488, 1.545,
1.778, 2.260, 3.136 (N = 1..5, |P| = 6..14); k = 5: 1.863, 1.947 (N = 1, 2). The ratio of consecutive values approaches
alpha/x = 2 at k = 4, as the lemma predicts.
Mechanism. Each block wants its big part in the giant colour (weight ratio (alpha/x)^N); the bridge ab forbids both
at once in X, but a giant-internal pair e = ab allows exactly that. So a pattern can 'amplify' the giant direction by
the weight of a large forced colour class. This is a (k-1)-colourable analogue of CLIQUE_k's infinite ratio, damped
only by the pattern size.
Consequences. (1) F164: no uniform version of Conjecture PC: sup_P C_P over (k-1)-colourable patterns with |P| <= t is
at least (alpha/x)^(t/2 - O(k)) / t. R268 / R269 hold with max C_P over the patterns actually used, so they are at the
B-scale only for patterns of size O(log log log n / log(alpha/x)) (C_P = polyloglog), plus the R269 depth condition.
(2) First-order size calibration: [#copies of P_N >= c] has a monotone circuit of size n^(O(N)) (AND terms for copies,
then a monotone threshold over n^(O(N)) inputs via a sorting network), and its discrepancy is about C_{P_N}/n. [Auditor,
run 70: ERROR: P_N has 2N + 2k - 4 vertices, so this circuit has size m^(2N + 2k - 4) = n^(N + k - 2), not n^(O(N)).
The witness needs k -> infinity (CLIQUE_k itself has size n^(k/2) and infinite constant), so the test is NOT of
polynomial size and is larger than the trivial CLIQUE_k circuit. The sentences that follow (cap n^(O(log log log n)),
C(s) >= (alpha/x)^(Omega(log s / log n))) are valid only for bounded k, where the B-target is void anyway. For
k -> infinity Lemma BR gives no restriction on (*) at polynomial size. See 'Auditor revision (run 70)', item 6.] So for
size s = n^(t) the CLIQUE witness can at best give discrepancy (alpha/x)^(Omega(t)) / n: host domination (*) with
C = polyloglog(n) can hold at most for s <= n^(O(log log log n)), and in general (*) must be stated with
C(s) >= (alpha/x)^(Omega(log s / log n)). This does not contradict milestone B (a superpolynomial bound needs every
fixed polynomial size only), but it caps what the giant-part witness can certify at n^(Theta(log log log n)) at the
B-scale and tells the proof of (*) / C1179 which form the constant must take.
Bearing: direct (a sharp quantitative limit of route (a) and the corrected form of the target inequality; no violation
of (*) for any fixed polynomial size).
Literature: web search found no prior statement of this colouring-weight amplification for planted-edge increments
(closest: colour-critical graphs and supersaturation, Turan numbers of K_{s,t} plus an edge); recorded as new.

## 41. Round 1182: matching upper bound for pattern constants (Lemma UBP, R271) and the corrected host-domination target (*)_s
Lemma UBP. For every pattern P with chi(P) <= k - 1 and alpha in [1/2, 1), q >= 2,
  C_P <= h x^(-|P|) <= h (alpha/x)^(2|P|).
Proof. M_G(ab) is a sum over colourings with phi(a) = phi(b) = 0 of prod_v w_phi(v); dropping the properness constraint
on the other vertices, M_G(ab) <= alpha^2 (sum_c w_c)^(|P|-2) = alpha^2. Since P is (k-1)-colourable it has a proper
colouring into the k - 1 parts, of weight >= x^|P| (x = min weight), so hom_w(P) >= x^|P|. Hence
C_P = (h / (alpha^2 e(P) hom_w(P))) sum_ab M_G(ab) <= h x^(-|P|). Finally 1/x <= (alpha/x)^2 iff alpha^2 q >= 1 - alpha,
true for alpha >= 1/2, q >= 2. []
With R270 (C_{P_N} >= c (alpha/x)^(N-1)/N for |P_N| = 2N + 2k - 4), the pattern constants satisfy
  (alpha/x)^(|P|/2 - O(k)) / |P|  <=  sup_{|P| = t, chi <= k-1} C_P  <=  (alpha/x)^(2t),
so the growth is exactly exponential in pattern size, with rate log(alpha/x) up to a factor 4 in the exponent.
Corrected target. (*)_s: every monotone circuit of size s on the giant-part CLIQUE witness satisfies (*) with
C(s) = polyloglog(n) * (alpha/x)^(O(log s / log n)). For s = n^(O(1)) this is polyloglog(n) * O(1), so (*)_s for all
polynomial sizes still gives the B-target and milestone B for the witness; for pattern-count tests (*)_s holds
(Lemma KC regime) by UBP, since a size-s count circuit only uses patterns of size O(log s / log n). [Auditor, run 70: GAP:
this clause is asserted, not proved (no lower bound on the monotone size of a pattern-count threshold in terms of the
pattern size is given, and rooted counting computes the P_N count with about m^(k-2) operations for every N). Also
alpha/x = q alpha/(1 - alpha) >= k - 2 is not a constant: for polynomial s the factor (alpha/x)^(O(1)) is
polyloglog(n) only if k = (log log n)^O(1), so 'still gives the B-target' fails for k >= (log n)^c. Since the
lower bound that motivated (*)_s is void for k -> infinity (annotation in Section 40), the original target (*) with
C = polyloglog(n) at polynomial size is NOT refuted and should be kept. See 'Auditor revision (run 70)', item 7.] R270 shows the
exponent cannot be improved beyond a constant factor. C1179 is to be read with this C(s).
Modified witnesses (remark, no new claim). The amplification rate is log(alpha/x) = log(q alpha/(1 - alpha)); it tends
to 0 only at the balanced point alpha = 1/(q + 1), where F159 (max-codegree test) breaks the witness. Interpolating
alpha between 1/(q+1) and 1/2 trades the R270 rate against the F159 advantage; quantifying the F159 advantage as a
function of alpha is open (OPEN_PROBLEMS note).
Bearing: direct (two-sided control of the pattern constants; the corrected form (*)_s is consistent with milestone B for
every polynomial size).

## 42. Round 1183: DNFs on the witness: first-order formula for random-copy DNFs, sparse patterns have bounded constant (Lemma SPARSE, R272), and the regime correction of R270
(a) Random-copy DNFs (first order, Poisson regime). Let g be the OR of s terms, each term the edge set of a copy of a
pattern P placed on a uniformly random vertex tuple, with lambda = s p^(e(P)) hom_w(P) in [1/2, 2] (so Pr[g(X) = 0] is
about e^(-lambda)). Per copy, Pr[present in X] = p^(e(P)) hom_w(P) and Pr[completed by the giant pair e] =
p^(e(P)-1) sum_ab M_G(ab) / |G| (labels iid in the limit). Hence (Lemma ID) the discrepancy is
  D = E g(X + e) - E g(X) ~ lambda e^(-lambda) * C_P e(P) / (h p |G|) ~ lambda e^(-lambda) C_P e(P) / (alpha^2 h p n),
n = C(m, 2) the number of pair variables. So for such DNFs host domination holds with C = C_P, and D n = Theta(C_P e(P)).
[Auditor, run 70: MINOR. (1) Constants: sum_ab M_G(ab) = C_P alpha^2 e(P) hom_w(P)/h, so the first expression is
lambda e^(-lambda) C_P alpha^2 e(P)/(h p |G|) and, with |G| ~ alpha^2 n, D ~ lambda e^(-lambda) C_P e(P)/(h p n) (no
alpha^2). (2) This is at a FIXED p. In the witness p is uniform on [p0, p1] and lambda(p) is in [1/2, 2] only on a
window of relative width about 1/e(P), so the witness discrepancy is O(C_P/(Delta h n)), in agreement with Lemma COMP;
'D n = Theta(C_P e(P))' must not be read as a discrepancy of order log n / n.]
(b) Regime correction of R270, Section 40 consequence (2). In the witness regime k = Theta(log m) (Theorem CC':
k <= (1 - eps) log_{1/p0} m), q = k - 2 and alpha/x = q alpha/(1 - alpha) grow, and every bridge pattern contains the
K_(k-2) on the singletons, so p^(e(P)) <= p^(C(k-2, 2)) = m^(-Theta(log m)): the balanced random-copy DNF of (a) and the
full count test both have superpolynomial size. So R270's amplification is NOT reachable by polynomial-size circuits in
the witness regime; the size cap n^(Theta(log log log n)) of Section 40 applies only for constant k (where no lower bound
is possible anyway). [Auditor, run 70: agrees with item 6 of 'Auditor revision (run 70)', found independently. Precisely: no
polynomial-size circuit realising the amplification is EXHIBITED; 'not reachable' is not proved (that would be (*)).
The target (*)_s of Section 41 should be withdrawn accordingly, see item 7.] Consequence (1) of Section 40 (no uniform constant over all patterns) stands. In a balanced
polynomial-size DNF the term patterns have e(P) = O(log n / log(1/p)) edges.
(c) Lemma SPARSE (R272). Let P be any pattern with maximum degree d <= q/2, alpha in [1/2, 1). Then
  C_P <= h (alpha_d/alpha)^2 / (1 - alpha_d^2 - 1/(q - d)),   alpha_d = alpha / (alpha + (1 - alpha)(1 - d/q)),
an absolute constant (alpha = 1/2, q >= 8: alpha_d <= 2/3 and C_P <= 4.37).
[Auditor, run 70: ERROR in the statement as written, repaired. The denominator 1 - alpha_d^2 - 1/(q - d) is not positive
in general (alpha = 1/2, q = 2, d = 1: -0.44; alpha = 9/10, q = 8, d = 4: -0.15), and then the inequality is false (the
single edge has C_P = 1), so the bound is not 'an absolute constant' for alpha in [1/2, 1). The proof is correct
whenever the denominator is positive. Uniform version (auditor Lemma SPARSE'): for every alpha in (0, 1) and d <= q/2
with q - d >= 2, C_P <= h (alpha_d/alpha)^2 / ((1 - alpha_d)(1 - 1/(q - d))) <= 4/(1 - 1/(q - d)) <= 8. See 'Auditor
revision (run 70)', item 8.]
Proof. Work with the weighted colouring model on P - ab (weights alpha giant, x for each of the q small colours,
conditioned on properness). Given all other labels, vertex a sees at most d forbidden small colours, so
Pr[a giant | rest] <= alpha / (alpha + x (q - d)) = alpha_d and Pr[a gets small colour c | rest] <= x/(alpha + x(q - d)) [Auditor, run 70: the
middle expression is wrong when colour 0 is forbidden at a; the bound <= 1/(q - d) that is used is correct.]
<= 1/(q - d). The same bounds hold for b given a and the rest (ab is not an edge of P - ab). Let E1 = {P - ab proper}.
Then Pr[a, b giant | E1] <= alpha_d^2 and Pr[a, b same small colour | E1] <= 1/(q - d), so
hom_w(P) = Pr[E1] (1 - Pr[a, b same colour | E1]) >= Pr[E1] (1 - alpha_d^2 - 1/(q - d)), while M_G(ab) =
Pr[E1] Pr[a, b giant | E1] <= Pr[E1] alpha_d^2. Insert into C_P = (h / (alpha^2 e(P) hom_w)) sum_ab M_G(ab). []
(The local marginal bound is the standard one for Gibbs colouring measures; cf. the marginal bounds used by Bencs,
Berrekkal and Regts, arXiv:2408.04727, for colourings of bounded-degree graphs.)
(d) What remains for DNFs. By (a)-(c), (*) holds with an absolute constant for spread DNFs whose term patterns have
maximum degree <= q/2. Two gaps: (i) terms with O(log n / q) = O(1) vertices of degree > q/2 (affordable within
e(P) = O(log n)); amplification needs a vertex whose neighbourhood blocks all q small colours, which by (b) is
superpolynomially rare, so their constant should also be O(1), but this is not proved; (ii) non-spread term families
(sunflowers, heavily overlapping terms): the Poisson step of (a) fails and the conditioning on g(X) = 0 correlates terms,
which is exactly the HYB / F160 frontier issue; Razborov's plucking would replace petals by cores, but cores are
clique-type indicators, which saturate (F163). So the DNF case reduces to: (*) for non-spread DNFs, i.e. a sunflower
lemma whose cores are count thresholds, not indicators.
Bearing: direct (DNF class: first-order (*) with absolute constant for spread sparse DNFs; R270's cap removed in the
witness regime; the obstruction for DNFs is located precisely at non-spread families).

## Auditor revision (2026-12-06, second AI audit, run 70)

Scope: Sections 35 to 41 (rounds 1176 to 1182), blob ba99350 of this file before this revision (last modified by a6ebe84; HEAD af4bc68). No
original text was deleted; seven bracketed annotations were inserted (Sections 35, 37, 37, 38, 39, 40, 41). Not re-run:
the experiments r1178, r1179, r1180 (Monte Carlo) and r1181_pattern_sup / r1181_pattern_climb. The ChatGPT notes of
rounds 23 and 26 quoted in Section 36 were not read. Test: audits/scripts/audit_r1176_r1182_pattern_constants.py (modes
br, ld, size, rc). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 70.

1. Section 35. Lemma RC: second AI audit: no gap found (exactly: Pr = Pr[W has two giant vertices and one vertex in each
   small part] E[p^(C(k,2)-1)] / |G_pi|; the bound uses p <= p1 and the o(1/n) conclusion needs k -> infinity; mode rc).
   F160: a remark, no gap. Lemma HYB: MINOR: heuristic only (annotation in place).

2. Section 36. F161: no gap found ((b) is a two-line computation, redone). Lemma CF-sparse: the McDiarmid step was
   redone: Lipschitz constants are (1 + c') d_S(v), sum of squares <= 2 (1 + c')^2 d |S|, so the tail is
   exp(-t^2 / ((1 + c')^2 d |S|)) (the constant 2 of the note is off), and with mean <= -c |S| the bound
   (t + c|S|)^2 >= 4 t c |S| gives Pr[sum_S Z > t] <= exp(-4 c t / ((1 + c')^2 d)) uniformly in |S|, hence
   E D_B = O(d ln(1 + K_B)). The lemma is CONDITIONAL on the unproved conditioning step (as the note says): it is not a
   theorem, and Section 37 (F162) argues that the conditioning step fails for dense blocks.

3. Section 37. Lemma LR: MINOR (p must be known or estimated; annotation). Lemma SC: MINOR (factor 1 - p on the wrong
   side; annotation). F162 is an assessment of methods, not a statement that can be audited.

4. Section 38. The reduction inequality: no gap found. F163: overclaim (annotation): an OR of M fixed clique indicators
   of size l is 1 on X with probability <= M p1^(C(l,2)), and is critical with probability <= M l^2 p1^(C(l,2)-1) /
   (alpha^2 n) (the computation of Lemma RC with l in place of k). C1179 is a conjecture; its sentence 'the approximator
   side is fine' holds only for pattern families with bounded C_P and with the restriction of run 69, item 6.

5. Section 39. Lemma GATE: first order and conditional on a joint local limit theorem (stated as such). The algebra was
   checked: the ratio is the mediant (a1 D1_G + a2 D2_G)/(a1 D1_H + a2 D2_H) with a1, a2 >= 0 independent of the
   direction, hence <= max of the two ratios; the same formula holds directly for any monotone Phi of count thresholds
   (weights = pivotality of threshold l for Phi given N_l = c_l), so no induction on depth is needed. ERROR in the
   parenthesis '< 3 by Lemma KC for chromatic number <= k - 1' (annotation; contradicted by Section 40).

6. Section 40 (R270). Lemma BR: second AI audit: no gap found. Block weights, hom_w(P_N) and the bridge term were
   rederived; exact C_{P_N} by enumeration of weighted colourings reproduces the table (k = 4: 1.488, 1.545, 1.778,
   2.260 for N = 1..4; k = 5: 1.863, 1.947) and lies between the bounds of Lemma BR and Lemma UBP (mode br).
   ERROR in Consequence (2) and in the last sentence of Consequence (1) (and in the registry row R270, the note in
   OPEN_PROBLEMS, the F164 entry of FAILED_APPROACHES): the count test of P_N is not a circuit of size n^(O(N)). P_N has
   2N + 2k - 4 vertices and contains two copies of K_(k-1); the circuit described has size n^(N + k - 2). The witness is
   used with k -> infinity (for bounded k, CLIQUE_k is a polynomial-size test with infinite constant and the B-target
   is false), and then n^(N + k - 2) is superpolynomial and exceeds the size n^(k/2) of CLIQUE_k. So Lemma BR does not
   show that (*) fails with C = polyloglog(n) at any size below n^(k/2), and gives no cap n^(Theta(log log log n)).
   What Lemma BR does show: Conjecture PC cannot be uniform in pattern SIZE once |P| >= 2k - 2 and some edge has
   d(a) + d(b) >= 2k - 2. The complementary positive statement is true and elementary:

   Auditor Lemma LD (low-degree patterns). Let alpha in (0, 1), q >= 2, P a graph with at least one edge, and
   D = max over edges ab of d(a) + d(b). If D <= q + 1 then
     C_P <= h q^2 / ((1 - alpha)^2 (q - 1)(q + 2 - D)).
   In particular C_P <= 2 h q / ((1 - alpha)^2 (q - 1)) <= 4 (1 + alpha)/(1 - alpha) whenever D <= q/2 + 2, for patterns
   of ANY size.
   Proof. Fix an edge ab, R = V(P) minus {a, b}, and for colours c, c' let E(c, c') be the weight (product of w over R)
   of the colourings phi of R such that phi with a -> c, b -> c' is proper on P - ab. Then M_G(ab)/alpha^2 = E(0, 0) and
   hom_w(P) = sum_{c != c'} w_c w_c' E(c, c') >= x^2 sum over ordered pairs of distinct SMALL colours of E(c, c').
   Let phi be counted in E(0, 0): phi is proper on P[R] and no neighbour of a or b has colour 0. For small c != c', phi
   is counted in E(c, c') unless c is the colour of one of the d(a) - 1 neighbours of a in R or c' is the colour of one of
   the d(b) - 1 neighbours of b in R; this excludes at most (d(a) + d(b) - 2)(q - 1) of the q (q - 1) ordered pairs. So
   sum_{c != c' small} E(c, c') >= (q - 1)(q + 2 - D) E(0, 0), hence M_G(ab)/alpha^2 <= hom_w(P) / (x^2 (q - 1)(q + 2 - D))
   for every edge, and C_P = h (average over edges of M_G(ab)/alpha^2) / hom_w(P) gives the bound (x q = 1 - alpha).
   hom_w(P) > 0 because the maximum degree is <= q. []
   Test (mode ld): 269 random patterns on <= 6 vertices, q in {3, 4, 5, 6, 8}, alpha in {1/4, 1/2, 3/5, 3/4}, exact
   rational arithmetic: C_P <= bound in all cases, largest ratio 0.568. All graphs on <= 5 vertices at q = 8, 12, 20:
   max C_P = 1.0000 (the single edge).
   Consequence. For k -> infinity every pattern of bounded maximum degree (in particular bounded size) has
   C_P <= (1 + alpha)/(1 - alpha) + o(1): the corrected Conjecture PC (C1174, chromatic number <= k - 1) holds for all
   patterns with D <= q/2 + 2, and amplification as in Lemma BR needs an edge with d(a) + d(b) >= k, plus a structure
   that forces a large colour class. Whether a POLYNOMIAL-size monotone test has a large constant is exactly the open
   statement (*); R270 does not decide it. (For Theorem CC' to apply to such patterns one still needs concentration
   of creation counts and max_j E Delta_j <= c avg_H, see run 69, item 5; not done here.)

7. Section 41 (R271). Lemma UBP: second AI audit: no gap found (three lines, redone; 1/x <= (alpha/x)^2 is
   (1 - alpha)/q <= alpha^2). It is weak when q grows (x^(-|P|) = (q/(1 - alpha))^|P|); Lemma LD replaces it for
   low-degree patterns. The two-sided display is correct for |P| >> k only (the lower bound is vacuous for |P| < 2k).
   'Corrected target (*)_s': GAP and wrong motivation (annotation). (a) 'a size-s count circuit only uses patterns of
   size O(log s / log n)' is not proved. (b) alpha/x >= k - 2 grows with k, so (*)_s gives the B-target for polynomial s
   only when k = (log log n)^O(1). (c) By item 6 nothing forces the replacement of (*) by (*)_s when k -> infinity.
   Recommendation: keep (*) with C = polyloglog(n) for polynomial size as the target (and C1179 with error
   polyloglog(n)/n), and treat R270 / R271 as statements about pattern constants for |P| >= 2k - 2. The remark on
   modified witnesses (rate log(alpha/x) -> 0 only at the balanced point) is then not a constraint either.

8. Section 42 (round 1183, R272; blob 174064a of dfc3f93, pushed during the run, read completely). (a): MINOR
   (constants; fixed p versus the witness average; annotation). (b): agrees with item 6. (c) Lemma SPARSE: second AI
   audit: gap repaired. The proof is correct when 1 - alpha_d^2 - 1/(q - d) > 0; the statement as written fails
   otherwise (counterexample: single edge, alpha = 1/2, q = 2, d = 1: C_P = 1, right side negative; alpha = 9/10,
   q = 8, d = 4 likewise), and the constant depends on alpha (alpha = 9/10, q = 20, d = 10: bound 84).
   Auditor Lemma SPARSE'. For alpha in (0, 1), P of maximum degree d <= q/2 with q - d >= 2:
     C_P <= h (alpha_d/alpha)^2 / ((1 - alpha_d)(1 - 1/(q - d))) <= 4/(1 - 1/(q - d)) <= 8.
   Proof. With the notation of the note, Pr[a != b | E1] >= sum over small c of Pr[b = c | E1] Pr[a != c | b = c, E1]
   >= Pr[b small | E1] (1 - 1/(q - d)) >= (1 - alpha_d)(1 - 1/(q - d)), using Pr[b giant | rest] <= alpha_d and
   Pr[a = c | rest] <= 1/(q - d). The numerator is as in the note. For d <= q/2: alpha_d <= 2 alpha/(1 + alpha), so
   (alpha_d/alpha)^2 <= 4/(1 + alpha)^2, 1 - alpha_d >= (1 - alpha)/(1 + alpha), and h <= 1 - alpha^2; the product is
   <= 4. []
   Test (mode sp): Lemma SPARSE on 195 random patterns with positive denominator (max exact/bound 0.762; void in 102
   cases); SPARSE' on 274 patterns (max exact/bound 0.524). In these samples every pattern with d <= q/2 had C_P <= 1
   (maximum 1.000, the single edge): 'C_P <= 1 for d <= q/2' is a natural conjecture, not proved.
   SPARSE' supersedes auditor Lemma LD of item 6 for d <= q/2, q >= 3 (LD remains for q = 2 and for D <= q + 1).
   (d): the sentence '(*) holds with an absolute constant for spread DNFs ...' is first order (Poisson heuristic of (a)),
   not a theorem; gaps (i), (ii) are stated by the note itself.

## 43. Round 1184: sunflowers with disjoint petals (Lemma SF, R273); closing summary of item 60 and the conditional theorem
Alignment with audit run 70: Lemma SPARSE is read as the auditor's Lemma SPARSE' (C_P <= 4/(1 - 1/(q - d)) <= 8 for
d <= q/2, q - d >= 2, all alpha); the regime correction of Section 42(b) was confirmed independently.
Lemma SF (sunflower with count-threshold core; first order, iid-label limit). Let g = OR_j (K and P_j), j = 1..r, where K
(core) and the petals P_j are edge sets on fixed vertices, the P_j pairwise pair-disjoint, and every petal's vertices
outside V(K) disjoint from those of the other petals. Then for every direction i, with L the labelling of V(K),
  Inf_i(g) = E_L[ 1{i in K} Pr[K - i present | L] (1 - prod_j (1 - pi_j(L)))... ] : precisely,
  Inf_i(g) = E_L[ Pr[K - i | L] 1{i in K} (1 - prod_j (1 - pi_j(L))) + Pr[K | L] sum_j 1{i in P_j} Pr[P_j - i | L]
              prod_{l != j} (1 - pi_l(L)) ],
pi_j(L) = Pr[P_j present | L], all factors independent given L (petal events are pair-disjoint and, given L, depend on
disjoint sets of free labels). Consequently the host-domination ratio of g is at most the maximum, over L and j, of the
conditional pattern constants of K and of K + P_j (constants computed with the labels of V(K) frozen at L), and
[#petals completed >= c] behaves the same way for every c (the product becomes a Poisson-binomial point mass that does
not depend on the direction). With SPARSE' (whose marginal argument is local and survives freezing the labels of
V(K) \ {a, b}), every sunflower whose core-plus-petal patterns have maximum degree <= q/2 satisfies (*) with C <= 8.
Proof. Expand Inf_i(g) = Pr[g(X) = 0, g(X + i) = 1] according to whether i lies in K or in some P_j (the P_j are
pair-disjoint); given L the events {P_j present} are independent, which gives the display. For the ratio, compare the
G- and H-averages term by term: each term is a nonnegative weight that depends on the direction only through one
pattern (K or K + P_j) and the frozen L; apply the per-edge bound of SPARSE' to that pattern conditional on L. []
[Auditor, run 71: GAP in the 'Consequently' part (the displayed formula for Inf_i is correct). With L frozen, the
endpoints of every core direction are frozen, so the 'conditional pattern constant' at fixed L is 0 or infinite and the
maximum over L is void; SPARSE' needs the label of an endpoint to move, which changes L and with it the weights
1 - prod_j (1 - pi_j(L)) and Pr[K | L] prod_{l != j} (1 - pi_l(L)), so they are NOT direction-independent. Repaired for
core directions and for petal pairs with an endpoint outside V(K) (auditor Lemma SF', constant 2(1 + alpha)/alpha <= 6);
OPEN for petal pairs with both endpoints in V(K), where term-by-term domination is false (double star, ratio
exponential in the number of petals). See 'Auditor revision (run 71)', item 1.]
So Razborov's plucking is not needed for a single sunflower: the petals' OR is itself a count threshold with exactly
computable, direction-independent conditioning, avoiding the clique-indicator saturation of F163. What Lemma SF does
not handle: petals sharing vertices outside the core (labels then couple the petal events) and interaction between
different sunflowers of one DNF (the DNF is a union of many overlapping sunflowers; the conditioning on all of them
being false couples their cores). This is the precise residual of C1179 for DNFs.
Closing summary of item 60 (rounds 1175-1184; ChatGPT results taken as correct).
- Established classes for (*) on the giant-part witness: single probes and large probes (R267), clique / pattern-count
  thresholds with bounded C_P (R268 / Theorem CC'), mixed wide primitives at polylog depth (R269), random threshold
  circuits (computation, C < 2), AND / OR of count thresholds (Lemma GATE, first order), spread sparse DNFs (R272 /
  SPARSE'), single sunflowers with disjoint petals (R273).
- Negative / structural: the partition is revealed (LR, F162), indicator approximators saturate (F163), no uniform
  pattern constant (R270, F164) but matching upper bound (R271); in the witness regime k = Theta(log m) the amplifying
  patterns need superpolynomial size (Section 42(b)).
- Conditional theorem (Theorem CT60). Assume C1179 in the corrected form: every monotone circuit of size s on the
  giant-part witness has its critical pairs covered, up to probability C(s)/n with C(s) = polyloglog(n)
  (alpha/x)^(O(log s / log n)), by a monotone combination of poly(s) count thresholds of (k-1)-colourable patterns with
  maximum degree <= q/2 plus O(1) high-degree vertices. Then every polynomial-size monotone circuit has discrepancy
  E g(Y) - E g(X) <= polyloglog(n)/n on the witness, i.e. the B-target holds for the CLIQUE witness, and with the
  ChatGPT line's reduction (premise) milestone B follows for CLIQUE with log2 n - o(log log n) NOT gates.
  Proof. Reduction of Section 38 (critical-pair coverage) plus Lemma GATE / R268 for the approximator, whose pattern
  constants are bounded by SPARSE' (sparse part) and the O(1) high-degree vertices (assumed bounded, Section 42(d)(i)),
  then Lemma COMP. []
Bearing: direct (largest class so far; the residual is a DNF/sunflower-overlap statement, identical in type to the
ChatGPT round-25 scalar sprinkling approximation lemma).

## 44. Round 1185: general monotone DNFs: Harris upper bound for giant directions, Janson lower bound for host directions (Lemma JH, R274)
Setting. D = OR_t B_t, B_t = {T_t subset of X}, T_t edge sets on fixed vertices; the partition labelling L is random
(iid-label limit), and given L, X is the product measure mu_L on H_L. For a direction i put A_t^i = {T_t - i subset of X}
for t with i in T_t, w(L) = Pr[D(X) = 0 | L], cr_i(L) = sum_{t: i in T_t} Pr[A_t^i | L] (expected creations).
Lemma JH. (a) (giant side) For every L and every pair i outside H_L: Pr[D(X) = 0, D(X + i) = 1 | L] <= w(L) cr_i(L).
(b) (host side) For every L and every j in H_L:
  Pr[D(X) = 0, D(X + j) = 1 | L] >= w(L) e^(-Delta_j(L)) cr_j(L) - Pi_j(L),
where Delta_j(L) = max_{t: j in T_t} sum_{s: T_s meets T_t - j, s != t} Pr[B_s | A_t^j, L] (local Janson parameter) and
Pi_j(L) = sum_{t != t', both containing j} Pr[A_t^j and A_t'^j | L] (double creations).
(c) Consequently, with omega = sup_L w(L) / inf_L w(L) over the labellings of positive weight, Delta = sup_{j, L}
Delta_j(L) and pi = sup_{j, L} Pi_j(L) / (w(L) cr_j(L)),
  avg_G Inf / avg_H Inf <= omega e^Delta / (1 - e^Delta pi) * (E_L sum_G cr_i / |G|) / (E_L sum_H cr_j / |H|),
and the last factor is the creation ratio of the term patterns (first-order count-test constant: the weighted average of
the C_P over term patterns, bounded by 8 via SPARSE' when all term patterns have maximum degree <= q/2).
Proof. (a) Given L the events A_t^i are increasing and {D(X) = 0} is decreasing in X under the product measure mu_L, so
Harris gives Pr[A_t^i, D = 0 | L] <= Pr[A_t^i | L] w(L); sum over t (union bound). (b) By inclusion-exclusion over the
creating terms, Pr[D = 0, union_t A_t^j | L] >= sum_t Pr[A_t^j, D = 0 | L] - Pi_j(L). For one t, condition on A_t^j:
mu_L with the pairs of T_t - j fixed to 1 is again a product measure, and {D = 0} is the intersection of the decreasing
events {not B_s}; Harris gives Pr[D = 0 | A_t^j] >= prod_s Pr[not B_s | A_t^j] >= prod_{s far} Pr[not B_s]
* prod_{s near} (1 - Pr[B_s | A_t^j]), with 'near' = T_s meets T_t - j. The far product is >= w(L) (Harris again:
w(L) <= prod over far terms only fails in the wrong direction, so use w(L) <= Pr[no far term] directly, as removing the
near terms can only increase the probability of D = 0), and the near product is >= e^(-Delta_j(L)) when each
Pr[B_s | A_t^j] <= 1/2 (1 - y >= e^(-2y) for y <= 1/2; replace Delta by 2 Delta in general). (c) Average (a) over G and
L, (b) over H and L, and divide; w(L) is pulled out between inf and sup. []
[Auditor, run 71: ERROR in (b) as stated, repaired. The factor e^(-Delta_j) is wrong (1 - y <= e^(-y)): for
D = x_1 OR (x_1 AND x_j) the influence of j is 0 while w e^(-Delta) cr_j - Pi_j = (1 - p) p / e > 0; 1647 of 14118 random
small cases violate it. Correct forms (0 violations): replace e^(-Delta_j) by kappa_j = min_t prod_{s near t}
(1 - Pr[B_s | A_t^j]) >= max(1 - Delta_j, 0), or by e^(-2 Delta_j) when every Pr[B_s | A_t^j] <= 1/2 ('replace Delta by
2 Delta in general' is not available: a near term contained in T_t - j has conditional probability 1). In (c) read
omega / (kappa - pi) with kappa = inf kappa_j. The far-term step is correct in its second version: Harris between
{no far term} and the near events, and Pr[no far term | A_t^j] = Pr[no far term] >= w(L). (a): no gap found.]
Reading. JH reduces host domination for an arbitrary monotone DNF to three spreadness parameters: omega (does the
probability that D is off depend strongly on the hidden partition? this is the label-revealing effect of Lemma LR),
Delta (local Janson: terms overlapping a creating term become likely once it is created; this is exactly the sunflower
situation, Delta large when a core is shared by many petals) and pi (double creations along one host direction). Lemma
SF (R273) is the exact treatment of the Delta-large case for one sunflower. Combining: decompose D by cores into links
that are spread relative to their cores (the spread lemma of Alweiss, Lovett, Wu and Zhang, and its refinements by Rao,
Frankston-Kahn-Narayanan-Park), treat each core with SF and the links with JH; the residual is the interaction between
different cores, which is again of JH type one level up (cores as terms). So the overlapping-sunflower lemma reduces to
a recursive spread decomposition with a bounded number of levels per term size, each level costing omega e^Delta.
Bearing: direct (first statement covering all monotone DNFs, with explicit spreadness costs; it isolates omega, the
label-revealing weight variation, as the one parameter with no counterpart on the matroid side).

## 45. Round 1186: a degree-gated local codegree test breaks the giant-part CLIQUE witness at the B-scale (Lemma LCT, R275; F165)
Test. Fix a vertex v and thresholds theta, theta2 tuned at p* = p0 + Delta/2:
  g_v(x) = [deg_x(v) >= theta]  OR  OR_u ( x_vu AND [codeg_x(v, u) >= theta2] ),
theta between the giant degree p*(1 - alpha) m and the small degree p*(1 - (1 - alpha)/q) m, theta2 between the
giant-small codegree p*^2 (1 - alpha)(1 - 1/q) m and the giant-giant codegree p*^2 (1 - alpha) m. g_v is monotone and has
polynomial size (threshold gates over m and m^2 inputs, or sorting networks).
Lemma LCT. On the giant-part witness (alpha in [1/2, 1), q = k - 2, p uniform on [p0, p0 + Delta]), if
m >= C q^2 log m / (p0^4 (1 - alpha)^2), then
  E g_v(X + e) - E g_v(X) >= c(alpha, p0) / (q Delta m),
while the average host-direction influence of g_v is O(1/(q Delta m^2)) (only O(m) host pairs at v can flip it, plus
O(m) codegree-critical pairs inside N(v), each with probability O(1/sqrt(m)) of being critical). Hence (*) fails for
g_v by a factor of order m, and the B-target (discrepancy polyloglog(n)/n, n = C(m, 2)) fails by a factor
m / (q polyloglog(n)) = n^(1/2 - o(1)).
Proof. Condition on v giant (probability alpha) and on p in the window W = {p : p^2 (1 - alpha)(1 - 1/q) m + t < theta2 <
p^2 (1 - alpha) m - t}, t = C sqrt(m log m); W has length >= c p0 / q once the hypothesis holds. Then deg(v) is
Bin(|small|, p) with mean p (1 - alpha) m, below theta by Theta(m) (the small degree is about twice as large), and every
present neighbour u of v is small with codeg(v, u) concentrated below theta2 (Chernoff and a union bound over m
neighbours); so g_v(X) = 0 with probability 1 - o(1). Every giant u != v has codeg(v, u) concentrated above theta2, and
adding vu does not move deg(v) past theta; so g_v(X + vu) = 1. Since e is uniform among the C(alpha m, 2) giant pairs,
Pr[e meets v | v giant] = 2/(alpha m). Altogether the discrepancy is >= alpha * (c p0/(q Delta)) * (2/(alpha m))
(1 - o(1)). For host directions, g_v(X) = 0 forces v giant and p in or below W; a host pair flips g_v only if it is
at v (then u is small and stays below theta2 except with probability o(1)) or lies inside N(v) and raises a codegree
that sits exactly at theta2 - 1 (point mass O(1/sqrt(m)) per neighbour, O(m) host pairs per neighbour, |N(v)| = O(m)),
so sum_{j in H} Inf_j = O(m^(3/2)) * O(1/sqrt(m)) / ... = O(m), i.e. avg_H Inf = O(1/m) * (1/|H|) * m = O(1/m^2). []
[Auditor, run 71: MINOR, conclusion unchanged. (1) The last line is not a computation. Exact replacement (Russo, all host
densities equal p): E_p sum_{j in H} Inf_j = (E g_v at p0 + Delta minus E g_v at p0)/Delta <= 1/Delta, so avg_H Inf <=
1/(Delta |H|) = O(1/(Delta m^2)); when the top of W lies inside [p0, p0 + Delta] this is attained up to a constant, so
the bound O(1/(q Delta m^2)) of the statement is too small by a factor q and (*) fails by a factor of order m/q, not m.
(2) Pr[p in W] = min(1, c p0/(q Delta)); the lower bound is c(alpha, p0) min(1, 1/(q Delta))/m. (3) The simulated host
influences below are noisy underestimates (rare critical events, T <= 400): the exact value for m = 1000 is about
1.1e-05, not 5.2e-07; the ratio is about 0.04 m to 0.07 m in these runs, still linear in m. F165 stands.]
Computation (experiments/s41/r1186_local_codegree.py, output r1186_out.txt; k = 5, alpha = 0.5, p uniform on [0.4, 0.6];
discrepancy computed exactly given X by counting flipping giant pairs): m = 1000: discrepancy 4.228e-04 (n * disc
= 211.2, m * disc = 0.423), average host influence 5.175e-07; m = 2000: 2.813e-04 (n * disc = 562.3, m * disc = 0.563),
1.865e-06; m = 3000: 2.247e-04 (n * disc = 1010.7, m * disc = 0.674), 7.300e-07; k = 6, m = 2000: 1.816e-04 (n * disc
= 363.0), 4.121e-07. So n * discrepancy grows linearly in m, and the ratio avg_G Inf / avg_H Inf is in the hundreds.
F165 and consequences. (1) Host domination (*) and C1179 are FALSE on the giant-part CLIQUE witness, already for a
depth-2 monotone threshold circuit of polynomial size; Theorem CT60 is vacuous (its hypothesis fails) and route (a) of
C1162 with this witness is closed. (2) Why the earlier rounds missed it: every tested class was global (counts,
probes, pattern counts, random circuits) or used fixed-vertex-set indicators (Lemma RC); the failure is a LOCAL
narrow gate (exactly the HYB / narrow-critical-gate obstacle) that uses the revealed labels (Lemma LR) through a degree
gate. Lemma GATE and R268/R269 are not contradicted (g_v is not a combination of bounded-C_P count thresholds; its
codegree gate is a count of a pattern with a FIXED vertex, whose first-order constant is of order m). (3) The mechanism
is generic for planted within-part pairs in a (k-1)-partite host: a within-part pair has codegree larger than every
cross pair at the same vertex by p^2 times a part size, which is >> sqrt(m) whenever parts have size >> sqrt(m log m);
p-mixing costs only the window factor 1/q. Any repaired CLIQUE witness must equalise the codegree of the planted pair
with the codegrees of the host edges at its endpoints (or make parts of size O(sqrt m), which conflicts with
k <= log m).
Bearing: direct and negative (refutes the target inequality for the giant-part witness; identifies codegree
equalisation as a necessary property of any B-scale CLIQUE witness).

## 46. Round 1187: which planted parts are locally detectable (Lemma GRAM, R276) and the sparse-part witness SPW
Setting: X a random (k-1)-partite graph with parts of weights w_a and independent edges of density p_ab between parts
a != b (p_aa = 0); planted pair e inside a part. For v in part a, the codegree with a vertex u of part b is about
m G_ab, G = M D M with M = (p_ab), D = diag(w): G_ab = <z_a, z_b>, z_a = D^(1/2) M e_a. More generally a weighted
common-neighbour statistic with nonnegative weights lambda_d on parts gives G^lambda = M D_lambda M.
Lemma GRAM. (a) For every weighting lambda, the part a* maximising |z_a*|_lambda satisfies G^lambda_{a*a*} >
G^lambda_{a*b} for every b with z_b != z_a* (Cauchy-Schwarz), and z_b = z_a* forces p_{b a*} = p_{a* b} = 0 (b and a*
are not adjacent and have the same profile, i.e. they are one part). So a planted pair in the norm-maximal part is
detected by the gated local codegree test of R275 (gate: degree or any monotone statistic that is high outside a*).
(b) A planted pair in part a defeats all weighted codegree tests [x_vu AND G^lambda(v, u) >= theta] at v in a (for
every lambda >= 0 simultaneously, with one threshold per lambda) iff there is a probability distribution mu on the
parts b != a with sum_b mu_b p_bd >= p_ad for every part d (with p_bb = 0).
Proof. (b) By LP duality (minimax over lambda in the simplex and mu over b): the within-a value sum_d lambda_d w_d p_ad^2
is below max_b sum_d lambda_d w_d p_ad p_bd for every lambda iff min_lambda max_mu sum_d lambda_d w_d p_ad
(sum_b mu_b p_bd - p_ad) >= 0, which by the minimax theorem equals max_mu min_d of the bracket weighted by w_d p_ad. []
[Auditor, run 71: MINOR (missing restriction, false without it). Host edges at v exist only towards parts b with
p_ab > 0, so the maximum over b and the distribution mu must be restricted to those parts. Counterexample to (b) as
written: parts a, b, c with p_ac = p_bc = 1, p_ab = 0: mu = delta_b satisfies the condition, but G_aa = w_c > G_ac = 0.
Also 'defeats' is with <=, so on the boundary fluctuations decide. On SPW all dense parts are adjacent to a: unaffected.
In (a), for lambda with zeros read z_b = z_a* on the support of lambda. The remark '(eps/p)^r q/(q - r) < 1 for
eps <= p/2 and r <= q - 1' needs q >= 3 or eps < p/2 (q = 2, r = 1 gives 1).]
Consequences. Equal densities (Turan type, F159) and the giant-part witness (R275) violate (b) for the planted part.
The sparse-part witness SPW satisfies it: part a of weight w_a with density eps to all other parts, q = k - 2 dense parts
with density p among themselves; (b) holds with mu uniform on the dense parts iff eps <= p (1 - 1/q). Rooted clique
statistics also favour host edges: the number of K_r in the common neighbourhood is about C(q, r) eps^(2r) p^C(r,2) (w m)^r
for a planted pair and C(q - 1, r) eps^r p^r p^C(r,2) (w m)^r for an edge from v to a dense part, a ratio
(eps/p)^r q/(q - r) < 1 for eps <= p/2 and r <= q - 1 (this is the Lemma KC test, now suppressed exponentially in r).
And Y = X + e contains K_k with first moment (w m)^q eps^(2q) p^C(q,2), which is large in the CLIQUE range
k <= (1 - eps') log_{1/p} m up to a constant factor in k.
Computation (experiments/s41/r1187_sparse_part.py, output r1187_out.txt; means over 20 vertices v of part a):
m = 1200, q = 4, w_a = 0.3, eps = 0.25, p = 0.6: max within-a codegree 71.4 versus max codegree of edges at v 112.2;
restricted to N(w0) (w0 a dense vertex): 35.7 versus 70.5; degrees 211.4 (part a) and 468.7 (dense); K_k first moment
1.38e+03. m = 2000: 111.5 versus 180.8; 58.1 versus 123.0; first moment 1.07e+04. m = 2000, q = 6, eps = 0.3, p = 0.7:
154.2 versus 268.9; 93.9 versus 191.9; first moment 4.07e+05. So the R275 mechanism is absent on SPW.
Status of SPW: a candidate B-scale CLIQUE witness that passes the codegree and rooted-clique local tests; the degree gate
still reveals part a (low degree), which is harmless once no rooted monotone statistic separates the planted pair from
host edges at v. Not yet tested: rooted statistics whose value depends on many dense parts at once (e.g. u adjacent
to a transversal K_q of dense parts: equal value q-wise, see Section 47 plan), global classes R267-R274 (to be redone for
SPW), and the matching of the planted pair's degree profile at u (both endpoints have low degree, so a test needing
BOTH endpoints high-degree is useless, but tests at u are symmetric to tests at v).
Bearing: direct (a necessary and sufficient condition for local codegree tests; first CLIQUE witness candidate not
broken by the R275 mechanism).

## 47. Round 1188: rooted patterns cannot separate the planted pair on SPW (Lemma DOM, R277)
Setting: SPW (Section 46): planted part a (weight w_a, density eps to every dense part), q dense parts of weight
w = (1 - w_a)/q with density p between them, planted pair e inside a. A rooted pattern R has roots v, u (the pair vu is
not an edge of R), extra vertices x_1..x_r, and N_R(u) of size d_u >= 1. Its rooted density at a pair (v, u) with labels
(a, l_u) is t_R(l_u) = sum over labellings sigma of the extras of prod w_sigma(x) prod_{edges} P[labels]; the count of
R-copies rooted at (v, u) is m^r t_R(l_u) (1 + o(1)) whp.
Lemma DOM. For every rooted pattern R with d_u <= q/2,
  t_R(planted: l_u = a) <= (eps/p)^(d_u) * q/(q - d_u) * t_R(host: l_u = b)   for every dense part b,
so for eps <= p/2 the ratio is <= 2 (eps/p) <= 1, and < 1 strictly when d_u >= 2 or eps < p/2.
Proof. In the planted density every extra adjacent to u has a dense label (p_aa = 0). Fix such a labelling sigma and a
dense part b not used on N_R(u); then sigma is also admissible for the host density with l_u = b, and its weight changes
only on the d_u edges at u, from eps each to p each. So sum over b of t_R(b) >= sum_sigma #{b unused on N_R(u)}
(p/eps)^(d_u) w(sigma) >= (q - d_u) (p/eps)^(d_u) t_R(a), and all t_R(b) are equal by symmetry of the dense parts. []
[Auditor, run 71: no gap found (902 random rooted patterns with d_u <= q/2, 0 violations, bound attained). Scope of
Consequence (1): it covers rooted pattern COUNTS with d_u <= q/2 only; it is not a statement about all local monotone
tests (patterns whose N_R(u) needs all q dense colours are excluded by cost, not by the Lemma).]
Consequences. (1) Every first-order local monotone statistic at v built from rooted pattern counts (thresholds, and
AND / OR of thresholds: one host edge to any dense part has the same, coordinatewise larger, vector of rooted densities
by symmetry) is at least as large on some host edge at v as on the planted pair; so no such statistic fires on X + e
without already firing on X, up to fluctuations. The R275 mechanism and all its rooted variants are absent on SPW.
(2) The only escape is d_u > q/2 with labellings that use all dense parts on N_R(u); this forces many distinct labels,
e.g. a clique of size close to q in N_R(u), which costs p^(-Omega(q^2)) = m^(Omega(log m)) and is out of reach of
polynomial size in the CLIQUE range; sparse patterns with d_u > q/2 spread their labels and the averaged version of the
proof applies (q - |sigma(N_R(u))| is typically Omega(q)), but a uniform statement for them is not written here.
Computation (experiments/s41/r1188_rooted_patterns.py, output r1188_out.txt; exhaustive over all rooted patterns with
<= 3 extra vertices and u non-isolated, exact profile formula): max planted/host ratio 0.5556 (q = 4, eps = 0.25,
p = 0.6), 0.5143 (q = 6, eps = 0.3, p = 0.7), 0.5556 (q = 10, eps = 0.3, p = 0.6), 0.9259 (q = 10, eps = 0.5, p = 0.6),
and 2.3148 for q = 4, eps = 0.5, p = 0.6, attained by K_3 in the common neighbourhood (d_u = 3 > q/2): exactly
(eps/p)^3 * 4/1, the regime excluded by the Lemma. So eps <= p/2 and q large are the safe parameters.
Bearing: direct (SPW passes all constant-radius local monotone statistics of polynomial cost at first order; the remaining
tests are global ones, to be redone on SPW: probes R267, counts R268, sparse patterns R272, sunflowers R273, DNFs R274).

## 48. Round 1189: pattern-count tests on SPW have a uniform constant (Lemma UNI, R278): no R270 amplification
Setting: SPW with iid labels (part 0 sparse, weight w_a; q dense parts, weight w = (1 - w_a)/q), densities eps = rho p
(sparse-dense) and p (dense-dense), p uniform on an interval, so the Russo weights are beta = rho (sparse-dense pairs)
and 1 (dense-dense pairs); host average normalised by norm = sum_{x != y} w_x w_y beta_xy <= 1. First-order constant of
a count test of a pattern P: C_P = [sum_ab sum_{sigma: a, b -> 0} wt_{E - ab}(sigma) / w_a^2] / [sum_ab sum_{sigma(a) !=
sigma(b)} beta wt_{E - ab}(sigma) / norm], wt = prod of label weights times prod of densities.
Lemma UNI. If every vertex of P has degree <= q/2, then
  C_P <= (norm / (w_a w)) max_{b} rho^(d_b - 2) / (q - d_b) <= 2 max(1, 1/rho) / (w_a (1 - w_a)),
uniformly in the size of P (the maximum may be taken over the better endpoint of each edge).
Proof. Fix an edge ab and a planted labelling sigma (a, b -> part 0, P - ab proper with nonzero weight, so all of
N(b) \ {a} is dense). For every dense part c unused on N(b) (at least q - d_b of them) relabel b to c: the labelling is
proper for P with (sigma(a), sigma(b)) = (0, c), and the weight changes by w/w_a (label of b) and by (p/eps)^(d_b - 1)
(edges at b other than ab), while the Russo weight of the host pair is rho. Summing, the host numerator is at least
sum_ab (q - d_b) (w/w_a) rho^(2 - d_b) (planted numerator of ab), which gives the first inequality; then
w (q - d_b) >= (1 - w_a)/2 for d_b <= q/2 and rho^(d_b - 2) <= max(1, 1/rho). []
[Auditor, run 71: no gap found; the injection (sigma, c) -> relabelled sigma was rechecked and C_P recomputed
independently (same maxima 1.000, 0.568, 0.528, 0.550). MINOR: the second inequality uses rho <= 1 (for rho > 1 and
d_b >= 3 the step rho^(d_b - 2) <= max(1, 1/rho) fails); SPW has rho <= 1 - 1/q, so add 'rho <= 1' to the hypothesis.]
Contrast with R270: on the giant-part witness the bridge patterns amplified the planted direction by (alpha/x)^N because
the planted part was the heaviest colour class; on SPW the planted part is light and sparse, and the label transfer
moves one endpoint into a dense part at a bounded cost, so no pattern of bounded degree amplifies.
Computation (experiments/s41/r1189_spw_pattern_constants.py, output r1189_out.txt; exact first-order C_P over all
connected graphs on <= 7 vertices; 7-vertex graphs only for q = 4): q = 4, w_a = 0.3, rho = 0.5, p = 0.6: max C_P by size
1.000, 0.568, 0.528, 0.550 (2..5 vertices) and inf at 6 and 7 vertices, attained by K_6 = K_k (chromatic number k,
CLIQUE itself; degree 5 > q/2, excluded by the Lemma). q = 6, w_a = 0.3, rho = 0.5: 1.000, 0.524, 0.479, 0.440, 0.419
(2..6 vertices). q = 6, w_a = 0.2, rho = 0.4, p = 0.7: 1.000, 0.454, 0.390, 0.350, 0.326. q = 4, rho = 0.8: 1.000, 0.926,
1.043, 1.715, inf (rho close to 1 approaches the giant-part regime). So for rho <= 1/2 the constants DECREASE with pattern
size and the maximum is the single edge (C = 1).
Remaining for the global layer on SPW: patterns with vertices of degree > q/2 (a star K_(1, q/2) costs only
p^(-q/2) = n^O(1) as a DNF term, so these are reachable at polynomial size), probes (R267 transfer), and the DNF /
sunflower machinery (R273, R274) whose spreadness parameters omega, Delta, pi must be recomputed on SPW (omega: Pr[D = 0]
depending on labels; with a light planted part the label-revealing effect should be weaker).
Bearing: direct (the global pattern-count layer on SPW has a uniform constant for bounded-degree patterns: the first
witness candidate for which the R270 obstruction disappears).

## 49. Round 1190: high-degree roots on SPW (Lemma HD, R279)
Lemma HD. On SPW let R be a rooted pattern (roots v, u, vu not an edge) such that every vertex of N_R(u) has degree
<= q/2 in R. Then, for every dense part b,
  t_R(planted) <= ( eps / (p (1 - 2/q)) )^(d_u) * t_R(host, u in b),
with NO condition on d_u. For eps <= p (1 - 2/q) the ratio is <= 1 and decays geometrically in d_u.
Proof. Write the planted density as an expectation over the planted-weighted labelling measure nu of the extras. Given
the labels of all other vertices, an extra x in N_R(u) cannot take part 0 (it is adjacent to u in part 0), and every
dense part not used by its other neighbours carries the same weight w p^(#dense neighbours) eps^(#sparse neighbours);
at least q - (deg_R(x) - 1) >= q/2 dense parts are allowed, so nu(sigma(x) = c | rest) <= 2/q for every dense c.
Revealing N_R(u) one vertex at a time, nu(no vertex of N_R(u) has label c) >= (1 - 2/q)^(d_u), so the expected number of
dense parts unused on N_R(u) is >= q (1 - 2/q)^(d_u). Every such labelling is admissible for the host density with u in
an unused part, with weight multiplied by (p/eps)^(d_u) (the d_u edges at u); averaging over b as in Lemma DOM,
t_R(host) >= (1/q) E_nu[#unused] (p/eps)^(d_u) t_R(planted) >= (1 - 2/q)^(d_u) (p/eps)^(d_u) t_R(planted). []
[Auditor, run 72: no gap found (503 random rooted patterns, d_u up to 5, q = 3..6, 0 violations). The chain step is
valid because the event {x_1, ..., x_(i-1) != c} is measurable with respect to the other vertices, so
nu(x_i = c | that event) is an average of nu(x_i = c | rest) <= 1/(q/2 + 1) < 2/q. The Lemma needs q >= 3 and
t_R(planted) > 0 (else trivial); 'degree in R' counts the edges to the roots.]
Together with DOM (R277) this covers every rooted pattern except those in which some neighbour of u has degree > q/2;
the same argument applied to the endpoint b in Lemma UNI extends R278 to all patterns in which every edge has an endpoint
whose neighbours have degree <= q/2. What remains are patterns with two adjacent vertices of degree > q/2 next to the
roots, i.e. dense cores around both endpoints; reaching colour-forcing needs cliques of size about q, which cost
p^(-Omega(q^2)), but a uniform statement for intermediate dense cores is open.
Computation (experiments/s41/r1190_high_degree.py, output r1190_out.txt; exact rooted densities): star at u with t
leaves, K_(2,t) and fans, t = 1..7 at q = 4 (so t > q is included) and t = 1..5 at q = 6: all planted/host ratios lie
below the Lemma HD bound, e.g. q = 4, eps = 0.25, p = 0.6: star t = 7: 0.0045 (bound 0.2791), K_(2,7): 0.0163 (bound
0.2791), fan t = 7: 0.0192; q = 6, eps = 0.3, p = 0.7: star t = 5: 0.0162 (bound 0.1098), K_(2,5): 0.0360.
Probes on SPW (Lemma SP / Claim GR with nonuniform densities) not done this round.
Bearing: direct (the local layer on SPW now covers high-degree roots; the only uncovered local structures are dense
cores adjacent to both roots).

## Auditor revision (2026-12-06, second AI audit, run 71)
Scope: Sections 43 to 48 (rounds 1184 to 1189). Original text kept; annotations are marked '[Auditor, run 71: ...]'.
Script: audits/scripts/audit_r1184_r1189_spw.py (modes jh, uni, dom, gram, sf). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md.
1. Lemma SF (R273): GAP in the host-domination consequence, partly repaired.
   Auditor Lemma SF' (giant-part witness, iid labels: giant weight alpha, q small colours of weight x = (1 - alpha)/q,
   all cross densities p). Let g = K and (OR_j P_j) be as in Lemma SF, d = max over vertices b and petals j of
   deg_{K + P_j}(b) <= q/2, and assume that no petal contains a pair with both endpoints in V(K). Then
   avg_G Inf(g) / avg_H Inf(g) <= 2 h / (alpha (1 - alpha)) <= 2 (1 + alpha)/alpha (<= 6 for alpha >= 1/2), h = 1 - alpha^2 - q x^2.
   Proof. (i) Core direction ab in K, labelling L of V(K) with a, b giant and K - ab proper. For a small colour c not
   used by L on N_K(b) minus a (at least q + 1 - d_K(b) colours) let L_c be L with b recoloured c; K is proper under L_c
   and Pr[K - ab | L_c] = Pr[K - ab | L]. Couple the two models by the same uniform variables on pairs and the same
   labels tau of the free petal vertices. If a petal P_l is present under (L, tau), its pairs at b lead to small
   vertices, so it is present under (L_c, tau) unless c is one of the at most deg_{P_l}(b) colours on N_{P_l}(b). Let
   l* be the first petal present under L. Then sum_c 1[some petal present under L_c] >= (q + 1 - d_K(b) -
   deg_{P_l*}(b)) 1[some petal present under L] >= (q + 1 - d) 1[...]. Taking expectations, and since the weight of L_c
   is x/alpha times that of L and (L, c) -> L_c is injective for a fixed ordered pair (a, b): the host sum over core
   directions is >= (x/alpha)(q + 1 - d) times the giant sum over core directions. (ii) Petal direction ab in P_j with
   a outside V(K): recolour a (a vertex of P_j only) to a small colour unused on N_{P_j}(a) minus b; L and therefore
   Pr[K | L] prod_{l != j} (1 - pi_l(L)) are unchanged, P_j - ab stays proper, same factor (x/alpha)(q + 1 - d).
   (iii) All influences of g sit on these directions, so G-sum / H-sum <= alpha/(x (q + 1 - d)) <= 2 alpha/(1 - alpha),
   and the averages carry the factor h/alpha^2. []  (Proof by hand; not machine-checked beyond the example below.)
   Open: petal pairs with both endpoints in V(K). There the weight prod_{l != j} (1 - pi_l(L)) moves the wrong way and
   domination direction by direction is FALSE: for g = x_ab OR OR_{l <= r} x_{a y_l} OR OR_{l <= r} x_{b y'_l}
   (alpha = 1/2, q = 8, p = 1/2) the ratio for the direction ab alone is 7.5, 44.6, 1421, 1.4e6 for r = 5, 10, 20, 40,
   while the ratio over all directions stays below 3 (script mode sf). So the statement of R273 may well be true, but a
   proof must average over directions; 'C <= 8 for every sunflower with degree <= q/2' is not established.
   Theorem CT60 quotes R273 only as a class; it is void anyway after F165.
2. Lemma JH (R274): ERROR in the constant of (b), repaired: e^(-Delta_j) -> kappa_j = min_t prod_{s near t}
   (1 - Pr[B_s | A_t^j]) >= (1 - Delta_j)_+ (or e^(-2 Delta_j) if all these conditional probabilities are <= 1/2);
   (c) becomes omega/(kappa - pi) times the creation ratio, for kappa > pi. (a): no gap found.
3. Lemma LCT (R275, F165): no gap found in the lower bound c min(1, 1/(q Delta))/m. Host side: by Russo the average host
   influence is <= 1/(Delta |H|) and of that order, so the stated O(1/(q Delta m^2)) is too small by q and the failure
   factor of (*) is of order m/q. Simulated host influences are underestimates. F165 (giant-part witness broken at the
   B-scale) stands.
4. Lemma GRAM (R276): (a) no gap found. (b): mu and the maximum must be restricted to parts adjacent to a
   (counterexample in the annotation); SPW criterion eps <= p (1 - 1/q) unaffected. Numbers of Section 46 rechecked by
   hand (codegree means 52.5 and 94.5 at m = 1200; first moment 1.38e+03).
5. Lemma DOM (R277) and Lemma UNI (R278): second AI audit: no gap found (UNI needs rho <= 1 for its second inequality).
   What these two lemmas do NOT give: SPW is not shown to satisfy (*) or the B-target; they cover rooted pattern counts
   with d_u <= q/2 and pattern counts of maximum degree <= q/2 at first order. Section 49 (round 1190) arrived during
   this run and is not audited.

## 50. Round 1191: probes on SPW (Lemma SP2, R280) and gated-pair tests
Lemma SP2 (single-probe discrepancy with two density levels). On SPW with p uniform on [p0, p0 + Delta], for every pair
set B and threshold a, the test g = [|x cap B| >= a] satisfies
  E g(X + e) - E g(X) <= (2 / (rho Delta |G_a|)) E_pi[ e_B(a) / (1 + |B cap H_pi|) ],
G_a = pairs inside the planted part, e_B(a) = |B cap G_a|.
Proof. As Lemma SP: given pi, |X cap B| is the sum of Bin(h1, p) (dense-dense pairs of B) and Bin(h2, rho p)
(sparse-dense pairs), with p uniform on an interval of length Delta. The point mass of a sum of independent variables is
at most the point mass of each summand; the Beta integral gives <= 1/(Delta (h1 + 1)) for the first and, substituting
s = rho p, <= 1/(rho Delta (h2 + 1)) for the second, so the point mass is <= 2/(rho Delta (h1 + h2 + 2)). The planted
pair lies in B with probability e_B(a)/|G_a| independently of X given pi. []
[Auditor, run 72: GAP in this proof, repaired; the statement is proved with the constant 4 in place of 2 (and holds
with constant 1 on an exact grid). The step 'point mass of the sum <= point mass of each summand, then Beta integral'
does not follow: given p the bound is sup_j Pr[Bin(h1, p) = j], where the maximising j depends on p, and
int_0^1 sup_j Pr[Bin(h, p) = j] dp is of order h^(-1/2), not 1/(h + 1) (0.1505 against 0.0154 at h = 64); the two
summands are independent only given p. Correct argument: see Auditor Lemma PM in 'Auditor revision (run 72)' below.]
Computation (experiments/s41/r1191_probes_spw.py, output r1191_out.txt; iid labels, m = 200, q = 10, w_a = 0.3, 3000
labellings each): graph ratio R(B) = n E_pi[e_B(a)/(1 + |B cap H_pi|)] / |G_a| for cliques on U, |U| = 2..60: 0.974,
1.755, 1.585, 1.289, 1.253, 1.184, 1.165; stars t = 1, 5, 20, 100: 1.071, 1.337, 1.505, 1.343; K_(s,s), s = 5, 20, 50:
1.208, 1.185, 1.167; random B of size 10, 200, 2000: 1.154, 1.158, 1.162. So the analogue of Claim GR holds numerically
with constant < 2: single probes have discrepancy O(1/(rho Delta n)) on SPW, i.e. B-scale.
Gated-pair tests. The label-revealing effect (part a has low degree) cannot be used to aim a probe at part a: a monotone
gate can only certify HIGH statistics, and by R277 / R279 every monotone rooted statistic is at least as high on host
edges as on pairs inside part a. The fixed-pair test [deg v >= theta] OR [deg u >= theta] OR x_vu has discrepancy
Pr[v, u in a] / |G_a| = 2/m^2 (1 + o(1)) = O(1/n); OR over pairs is identically 1 (dense endpoints pass the gate);
AND over a set S of pairs is 0 as soon as one pair of S lies in a, and flips only if exactly one does and e is that pair,
so its discrepancy is <= |S| w_a^2 (1 - w_a^2)^(|S| - 1) / |G_a| = O(1/n). So gated-pair tests stay at the B-scale.
[Auditor, run 72: MINOR. The product formula assumes that the events 'pair inside a' are independent over S (true for
pairwise disjoint pairs only) and an ideal gate (theta separates the degrees of part a from the dense ones). The
conclusion does not need it: the AND flips only if e is in S, so the discrepancy is <= Pr[exactly one pair of S
inside a] / |G_a| <= 1/|G_a| = O(1/n) under the ideal gate.]
Bearing: direct (the probe layer transfers to SPW at the B-scale; together with R277-R279 the local and single-probe
layers on SPW are covered; remaining: dense cores at both endpoints, probe compositions (R267-type), DNF parameters).

## 51. Round 1192: the mixed-primitive sprinkling theorem transfers to SPW with a factor 1/rho (Theorem MS2, R281); alignment with audit run 71
Alignment (audit run 71). R273 is read as the auditor's Lemma SF' (petals with no pair inside V(K); ratio <= 2 h /
(alpha (1 - alpha))); the case of petal pairs inside V(K) is OPEN and direction-by-direction domination is false there
(auditor example), so a proof must average over directions. R274(b) is read with kappa_j = min_t prod_{s near t}
(1 - Pr[B_s | A_t^j]) in place of e^(-Delta_j), and (c) with omega / (kappa - pi). R275: the host influence is of order
1/(Delta |H|), so the failure factor of (*) is m/q, not m; F165 unchanged. R276(b): mu ranges over parts adjacent to a.
Sprinkling on SPW. Densities are p (dense-dense) and rho p (sparse-dense) with p uniform on [p0, p0 + Delta]. Let Z be X
plus an independent sprinkling of the absent host pairs at rate q' on dense-dense pairs and rho q' on sparse-dense pairs;
given pi, Z is distributed as X at the shifted parameter p + q'(1 - p) (up to the identical shift on both levels, since
1 - (1 - rho p)(1 - rho q') = rho (p + q' - p q') + O(rho^2 p q') and the second-order term is absorbed by taking the
sprinkling rate rho q' (1 - p)/(1 - rho p) on sparse-dense pairs, which is between rho q'(1 - p) and rho q').
Lemma SUB2. If on every typical critical sample the substitute set Sub_h(X) has size >= n/s, then
s_h(delta) <= s ln(1/delta) / (rho (1 - p1)) on SPW.
Proof. Each pair of Sub_h(X) enters Z independently with probability >= rho q' (1 - p1); so Z misses Sub_h(X) with
probability <= exp(-rho (1 - p1) q' n / s). []
Theorem MS2 (R281). On SPW, if every primitive h_i of g = Phi(h_1, ..., h_L) has a substitute-set parameter
s_(h_i)(delta) <= K (w + ln(1/delta)) in the sense of SUB2 and Phi has positive certificates of size <= C, then
  E g(X + e) - E g(X) <= 2 K (w + ln(2C)) / (rho (1 - p1) Delta n) + Pr[atypical] + Pr[f(Y) = 0].
Proof. Lemma CL (closure) is witness-independent; SUB2 replaces SUB; the density-shift integral E[g(Z) - g(X)] <=
q'/Delta holds because Z is X at a shifted p. The rest is the proof of Theorem MS (Section 34). []
Primitive inputs on SPW: probe guards (substitute = available coordinates of the probe; R280 for the single-probe base
case) and pattern-count thresholds of maximum degree <= q/2 (count saturation with C_P <= 2 max(1, 1/rho)/(w_a (1 - w_a)),
R278). So mixed probe / count circuits of polynomial size and polylog depth have discrepancy
O((w + 1/(rho w_a (1 - w_a)) + d log S) / (rho Delta n)) on SPW: the factor 1/rho is harmless at the B-scale for
constant rho.
What MS2 does not cover: primitives with no substitute set (narrow critical gates, raw literals), i.e. exactly the R275
type; on SPW the local rooted statistics are dominated (R277, R279), so the natural narrow gates of R275 are not
critical with useful probability, but a general statement (all small monotone circuits) is still C1179 for SPW.
Bearing: direct (the global composition layer transfers to SPW; SPW now carries the full B-scale machinery of the
giant-part witness except where the giant-part witness itself was incomplete, plus the local layer it failed).

## 52. Round 1193: adversarially tuned R275 tests on SPW versus the giant-part witness (computation)
Computation (experiments/s41/r1193_spw_stress.py, output r1193_out.txt). Test g = [deg v >= theta] OR OR_u (x_vu AND
[codeg(v, u) >= theta2]) at a fixed vertex v, p uniform on [0.4, 0.6], q = 4; the thresholds are OPTIMISED over a grid
(12 degree quantiles times about 60 codegree levels) to maximise the discrepancy, computed exactly given X (number of
planted pairs at v that flip g). Maximum of n * discrepancy over the grid:
  giant-part witness (w_a = 0.5): 208.96 (m = 1000, at theta = 314, theta2 = 153), 487.94 (m = 2000, at 559, 240);
  SPW (w_a = 0.3, rho = 0.5):     0.00 (m = 1000), 0.00 (m = 2000) at every grid point.
On SPW the planted pairs at v have codegree below the maximum codegree of the present edges at v in every sample, so
g(X) = 0 forces theta2 above every planted codegree and no planted pair can flip g (the exact first-order statement is
R276(b) / R277; here it holds sample by sample). The giant-part control reproduces F165 with the optimiser (n * disc
grows linearly in m).
Bearing: direct (computational confirmation at the fluctuation level that SPW removes the mechanism of F165; R275-type
narrow gates have zero discrepancy on SPW in all samples).

## 53. Round 1194: dense cores on SPW (computation); closing summary of item 61
Computation (experiments/s41/r1194_dense_core.py, output r1194_out.txt; exhaustive over all 13552 connected rooted
patterns with 4 extra vertices; patterns with host density 0, i.e. K_k-completion patterns that cannot occur inside the
(k-1)-partite host, are excluded and counted separately):
- q = 4 (k = 6), w_a = 0.3, eps = 0.25 or 0.3, p = 0.6: 1 pattern with host density 0; maximum finite ratio 2.3333,
  attained by u adjacent to a K_4 = K_q on the extras with v adjacent to three of them; it violates the HD hypothesis
  (dense core next to u). In the planted density the K_q must use all q dense parts; for a host edge (u in a dense
  part) one clique vertex is pushed into the sparse part, costing a factor eps per edge.
- q = 6 (k = 8), eps = 0.3, p = 0.7: no pattern with host density 0, maximum ratio 0.5143 overall and among
  HD-violating patterns (with 4 extras a dense core cannot force all 6 dense parts).
Reading. The only violations of domination found on SPW come from colour-forcing cores: a set of vertices next to u
whose proper colourings must use all q dense parts. Any such core has chromatic number at least q on the dense side,
hence at least C(q, 2) edges, costing p^(-C(q,2)) = m^(Theta(log m)) in the CLIQUE range k = Theta(log m): out of reach
of polynomial size. Conjecture DC (recorded in OPEN_PROBLEMS): on SPW with eps <= p/2, every rooted pattern R with
t_R(host) > 0 and t_R(planted) > t_R(host) contains, within distance 1 of u, a subgraph whose dense-side colourings use
all q dense parts; in particular e(R) >= C(q, 2).
Closing summary of item 61 (rounds 1185-1194).
- R274 (JH, DNFs up to spreadness parameters; constant repaired by audit 71), R273 aligned to SF'.
- NEGATIVE: R275 / F165: the giant-part witness fails at the B-scale (local degree-gated codegree test, failure factor
  m/q); route (a) with that witness closed, CT60 vacuous.
- R276 (GRAM): criterion for local codegree detectability; norm-maximal parts are always detectable.
- The sparse-part witness SPW: R277 (DOM), R279 (HD) local layer; R278 (UNI) count layer with a uniform constant (R270
  amplification absent); R280 (SP2) probes; R281 (MS2) mixed-primitive sprinkling; computations r1187-r1194, including
  zero discrepancy for adversarially tuned R275 tests (r1193) and dense cores only through colour-forcing K_q (r1194).
- SPW is the working witness. The remaining statement is C1179 on SPW: every small monotone circuit is approximated, per
  critical pair, by wide / count primitives; equivalently (JOINT with the ChatGPT round-25 scalar sprinkling lemma)
  critical gates are wide on most critical samples.
Bearing: direct.

## 54. Round 1195: narrow depth-2 circuits (monotone DNFs) on SPW (Theorem DNF-SPW, R282)
Theorem DNF-SPW. On SPW (iid labels, densities p and rho p, p uniform on an interval, Russo-weighted host average), let D
be a monotone DNF whose terms are edge sets T_t on fixed vertices, and suppose every term pattern has maximum degree
<= q/2. Then
  avg_G Inf(D) / avg_H Inf(D) <= (omega / (kappa - pi)) * 2 max(1, 1/rho) / (w_a (1 - w_a)),
with omega, kappa, pi the spreadness parameters of Lemma JH (kappa as repaired by audit run 71), whenever kappa > pi.
Proof. Lemma JH (a) (Harris, given the labelling L) bounds the planted-direction influence by w(L) cr_i(L); JH (b) (Harris
on the conditioned product measure plus inclusion-exclusion, constant kappa) bounds the host influence below by
w(L) kappa cr_j(L) - Pi_j(L); both use only that X given L is a product measure, true on SPW. Averaging over L and
directions leaves the creation ratio (E_L sum_{i in G} cr_i / |G|) / (E_L sum_{j in H} beta_j cr_j / sum beta), which is
the weighted average over terms of the first-order constants of their patterns; by the label transfer of Lemma UNI (R278),
applied term by term, each is <= 2 max(1, 1/rho)/(w_a (1 - w_a)). []
So on SPW narrow gates are harmless one level up: an OR / threshold of narrow AND gates is controlled by the term
patterns (no R275-type amplification, since there is no heavy planted part) and by the spreadness parameters.
Computation (experiments/s41/r1195_narrow_dnf.py, output r1195_out.txt; exact influences given X; random DNFs of copies
of edge / P3 / triangle / K_(1,3) / C4 / K4 - e on random vertices, number of terms set so that Pr[D = 0] is between 0.1
and 0.85; 1500 samples; q = 4). Ratio avg_G Inf / avg_H Inf on SPW (w_a = 0.3, rho = 0.5), m = 60 / 120:
edge 0.99 / 0.91, P3 0.65 / 0.59, triangle 0.49 / 0.47, K_(1,3) 0.39 / 0.32, C4 0.35 / 0.42, K4 - e 0.48 / 0.33.
Control on the giant-part witness (w_a = 0.5): edge 0.98 / 1.03, P3 0.75 / 0.63, triangle 1.12 / 1.08, K_(1,3) 0.44 /
0.47, C4 0.46 / 0.45, K4 - e 0.89 / 0.87. All SPW ratios are <= 1 and smaller than the giant-part ones for every pattern
with a triangle.
What remains for C1179 on SPW: (i) omega (label dependence of Pr[D = 0 | L]) for structured DNFs, (ii) kappa - pi > 0
fails for overlapping sunflowers (the audit-71 example: per-direction domination false, averaged domination true), (iii)
depth >= 3 (narrow gates feeding narrow gates), where the inputs of a top gate are no longer edge indicators.
Bearing: direct (depth-2 narrow circuits on SPW reduced to spreadness parameters, with a uniform term constant).

## 55. Round 1196: omega is not needed: a creation-count bound for monotone DNFs on SPW (Lemma LAM, R283); the lambda-reduction problem
Example (why omega can be large but harmless). Fix a vertex set V0 of size r and a set W; let D1 = OR_{v in V0} [v has
>= t neighbours in W] (a DNF of stars) with t between the planted-part and dense-part degree into W, and D2 = OR_{u, v in
V0} x_uv. Then Pr[D = 0 | L] is about 1{V0 inside the planted part} (omega is of order w_a^(-r)), and on that event the
planted pair flips D exactly when it lies inside V0, while host directions almost never do; so the per-direction ratio of
(*) is large. But the discrepancy is Pr[V0 inside a] C(r, 2)/|G_a| = O(1/n): host domination in the multiplicative form
(*) fails while the B-target holds. This says the right target is the additive discrepancy bound, and suggests bounding
the discrepancy by expected creation counts instead of Pr[D = 0]-weighted influences.
Lemma LAM. On SPW (iid labels, densities p and rho p, p uniform on [p0, p1], Delta = p1 - p0), let D = OR_t [T_t subset of X]
be a monotone DNF whose term patterns have maximum degree <= q/2, and lambda(p) = sum_t Pr_p[T_t subset of X] (expected
number of satisfied terms). Then
  E D(X + e) - E D(X) <= C_UNI * lambda(p1) / (Delta * n_beta),
C_UNI = 2 max(1, 1/rho)/(w_a (1 - w_a)) (R278), n_beta = sum_{host pairs} beta = Theta(n) (Russo weights 1 and rho).
Proof. D(X + e) - D(X) <= #{t : T_t - e subset of X, e in T_t} (number of terms completed by e). Its expectation over
the planted pair is the planted creation count of the term patterns; by the label transfer of Lemma UNI (term by term, in
the iid-label limit) it is at most C_UNI times the Russo-weighted average host creation count,
(1/n_beta) sum_j beta_j E[#terms completed by j]. By Russo's formula for the count N = #satisfied terms (a sum of
products of independent indicators), sum_j beta_j E[#terms completed by j] = d lambda/dp. Averaging over p uniform on
[p0, p1] gives (1/Delta) (lambda(p1) - lambda(p0)) <= lambda(p1)/Delta. []
[Auditor, run 72: no gap found, with one MINOR: the comparison with C_UNI holds up to a factor 1 + o(1) (|G_a| is
replaced by its mean w_a^2 C(m, 2), and n_beta by C(m, 2) norm), and uses rho <= 1 as in R278. Checked: (i) the bound
by completed terms; (ii) the planted and host creation counts of one term are exactly the numerator and denominator
of C_P of Section 48 after dividing by C(m, 2); (iii) Russo: d lambda/dp = sum_t sum_{ab in T_t} E_L[beta_ab(L)
Pr(T_t - ab in X | L)], with 'completed by j' NOT requiring j absent; (iv) C_P does not depend on p.]
Consequence. For DNFs with lambda = polyloglog(n) the B-target holds on SPW, with no spreadness parameter at all
(omega, kappa, pi of R282 are not needed). The remaining DNFs are those with Pr[D = 0] bounded below but lambda large,
i.e. with strongly positively correlated (overlapping, sunflower-like) terms.
Problem C1196 (lambda-reduction, recorded in OPEN_PROBLEMS). On SPW, can every monotone DNF D of size s with bounded-degree
term patterns be replaced by a monotone DNF D' with lambda(D') = polyloglog(n) (C(s)) such that the critical pairs of D
are covered by those of D' up to probability C(s)/n? Sunflower plucking (Erdos-Rado; Alweiss-Lovett-Wu-Zhang) is the
natural tool: plucking replaces petals by cores, which lowers lambda only if the core is rarer than the union of
petals; R273 / SF' shows that a single sunflower's critical pairs are controlled without plucking, so the target is
a recursive plucking with per-level critical-pair error.
Bearing: direct (DNF case of C1179 on SPW reduced to a quantitative sunflower / lambda-reduction statement, with the
discrepancy bounded by expected counts rather than by Harris-weighted influences).

## 56. Round 1197: grouped creation counts (Lemma GRP, R284): the lambda-reduction as a choice of grouping
Lemma GRP. On SPW let D = OR_g E_g where the E_g are monotone events (groups of terms), and define for each group its
first-order constant C_g = (planted creation rate of E_g) / (Russo-weighted average host creation rate of E_g), where
"creation by a pair j" means E_g(X) = 0 and E_g(X + j) = 1. Then
  E D(X + e) - E D(X) <= max_g C_g * Lambda(p1) / (Delta n_beta),   Lambda = sum_g Pr[E_g].
Proof. D(X + e) - D(X) <= #{g : E_g created by e}; take expectations, compare planted and host creations group by group
(constant C_g), and use Russo's formula for N = sum_g 1[E_g]: sum_j beta_j E[#groups created by j] = d Lambda / dp
(for a monotone event, the pivotal probability along j equals the creation probability at X_j = 0 times (1 - p_j),
and (1 - p_j) >= 1 - p1 is absorbed in the constant); integrate over p. []
[Auditor, run 72: no gap found; MINOR on the parenthesis. With 'creation' defined as in the statement (E_g(X) = 0,
E_g(X + j) = 1), sum_j beta_j Pr[E_g created by j] = sum_j beta_j (1 - p_j) Pr[j pivotal] <= d Pr[E_g]/dp, which is
the direction needed, so nothing has to be absorbed and the inequality is exact with C_g as defined (sup over p in
[p0, p1]). The price is elsewhere: for singleton groups this C_g is the C_P of R278 divided by an average of
1 - p_j, so 'C_g <= C_UNI' in the next paragraph should read C_g <= C_UNI/(1 - p1).]
The two extremes: singleton groups give LAM (R283) with C_g <= C_UNI and Lambda = lambda; one group (E = D) gives
Lambda <= 1 and C_g = the (*) constant of D itself. So C1196 is the choice of an intermediate grouping with both small:
sunflower groups E_i = K_i AND (OR_j P_ij) have Lambda = sum_i Pr[K_i and some petal] (smaller than lambda by the mean
number of present petals), and C_g controlled by SF' (audit run 71) when no petal pair lies inside V(K_i) (the SPW
version of SF' is the same label transfer with the factor of UNI; not written out here).
Computation (experiments/s41/r1197_lambda_check.py, output r1197_out.txt; SPW m = 80, q = 4, w_a = 0.3, rho = 0.5, 1500
samples; exact discrepancy given X):
- spread DNFs: 40 random P3 copies: n * disc 0.54, lambda 3.65 (ratio 0.15); 60 random triangles: n * disc 1.55,
  lambda 1.68 (ratio 0.92);
- sunflower DNFs (cores = triangles, petals = single edges from a core vertex): r = 3, 20 petals: n * disc 0.41,
  lambda 0.50, Lambda_grp 0.08; r = 6, 20 petals: 0.85, 0.98, 0.15; r = 3, 60 petals: 0.40, 1.61, 0.08.
  n * disc / Lambda_grp = 5.12, 5.66, 4.74: the group constant is about 5 and stable while lambda / Lambda_grp grows
  with the number of petals (6.3 to 20).
So n * disc / lambda <= 0.92 in all runs (LAM's constant is far from tight), and grouping by sunflowers trades a
bounded constant (about 5) for a reduction of lambda by the petal multiplicity, which is the behaviour C1196 needs.
Bearing: direct (C1196 restated as an optimal grouping problem with an exact inequality; first quantitative evidence
that sunflower grouping has a bounded constant on SPW).

## 57. Round 1198: recursive grouping: the per-level constant must be 1 + O(1/t) (Lemma REC, R285) and what spreadness gives
Setting: D a monotone DNF of size s on SPW whose terms are pair sets of size <= t with bounded-degree patterns; balanced
DNFs (Pr[D = 0] bounded away from 0 and 1) have t = O(log n / log(1/p)).
Observation (the naive recursion loses n^Omega(1)). Group by cores (sunflower extraction), then group the cores, and so
on; each level replaces a family by (core AND OR of links). If each level multiplies the group constant by a fixed
C0 > 1 (as SF' gives: about 5 numerically, r1197), then after up to t levels (core sizes decrease by >= 1 per level) the
constant is C0^t = n^(Omega(log C0 / log(1/p))): polynomial, far from the B-scale. So a level must cost 1 + O(1/t).
Lemma REC (conditional recursion). Suppose the terms of D admit a hierarchical decomposition of depth L <= t: level-l
groups are events E = [S subset of X] AND OR_{T in F} [T subset of X], where S is the level-l core and the link family F
(of level-(l+1) groups) is R_l-spread relative to S on the label-conditioned product measure, i.e.
Pr[T1 and T2 | S, T1] <= Pr[T2 | S] (1 + 1/R_l) summed in the Janson sense: Delta_l <= 1/R_l. Then the group constants
satisfy C(level l) <= C(level l + 1) * kappa_l^(-1) with kappa_l >= 1 - Delta_l - pi_l (Lemma JH with the audit-71
constant, applied to the link family given the core), and with the bottom constant C_UNI,
  E D(X + e) - E D(X) <= C_UNI prod_l (1 - Delta_l - pi_l)^(-1) Lambda_top / (Delta n_beta).
In particular, if Delta_l + pi_l <= 1/(2t) at every level, the product is <= e and the discrepancy is
O(C_UNI Lambda_top / (Delta n)).
Proof. Induction from the bottom: for a level-l group, JH (a) and (b) applied to the link family on the conditioned
measure given the core S (still a product measure given the labelling) compare planted and host creations of the group
with those of its links, losing omega_l / (kappa_l - pi_l); within a group the label weight variation omega_l is
absorbed into the link constants because the links are compared on the same conditioned measure (creation counts, as
in LAM, not Harris-weighted influences, so only kappa_l - pi_l enters). Lemma GRP at the top level finishes. []
[Auditor, run 73: second AI audit: OPEN GAP. The step 'omega_l is absorbed' is false, and with it the recursion
C(level l) <= C(level l + 1) kappa_l^(-1). Example E2 (L = 1): D = OR of all pairs inside a fixed vertex set V0,
|V0| = r; the terms are distinct single pairs, so no term is near another (Delta_0 = 0, Pi_0 = 0, kappa_0 = 1) and the
bottom constant is C_edge = 1; but the group constant of D (planted creation rate over Russo-weighted host pivotal
rate) is 1.64, 4.1, 37.4, 186.5 for r = 3, 5, 10, 14 (q = 4, w_a = 0.3, rho = 0.5, p = 0.6; exact), growing
geometrically in r, because Pr[D = 0 | L] is carried by labellings with V0 inside the sparse part, where no pair of V0
is a host pair. The factor omega_l of R274 (c) / R282 cannot be dropped. The final inequality of the Lemma is therefore
not proved (it is not refuted by E2, where n * disc stays O(1)). See 'Auditor revision (run 73)' at the end.]
What remains (the exact obstruction for DNFs on SPW). Two quantitative inputs are needed and neither is proved:
(i) spreadness strong enough that Delta_l + pi_l <= 1/(2t) at each level: the ALWZ / Rao spread lemma gives cores with
spreadness R = O(t log t) (relative to the uniform measure on pairs), which yields Delta_l = O(1/log t), not O(1/t);
whether the label-conditioned SPW measure allows R = Omega(t^2) at the price of more cores is open; (ii) Lambda_top
small: the top-level cores may themselves be numerous and individually likely; Lambda_top <= #top groups is useless.
So the DNF case of C1179 on SPW reduces to a quantitative "fine spread decomposition": cores with relative spreadness
Omega(t^2) and polyloglog expected number of satisfied top cores. This is the CLIQUE / SPW form of the obstruction that
the ChatGPT round-25 lemma meets on the matroid side (probes must be grouped without multiplicative losses per level).
Bearing: direct (locates the DNF obstruction precisely: the per-level loss must be 1 + O(1/t), which standard spread
bounds do not give).
Literature: Alweiss, Lovett, Wu, Zhang (sunflowers, spread lemma); Rao (coding for sunflowers); Frankston, Kahn,
Narayanan, Park (spread families and thresholds); Harris and Janson inequalities (already in LITERATURE.md).

## Auditor revision (2026-12-06, second AI audit, run 72)
Scope: Sections 49 to 56 (rounds 1190 to 1197). Original text kept; annotations are marked '[Auditor, run 72: ...]'.
Script: audits/scripts/audit_r1190_r1197_spw.py (modes hd, sp2, sup). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md.
1. Lemma SP2 (R280): GAP in the proof (a supremum over the point was taken inside the integral over p), repaired.
   Auditor Lemma PM (point mass of a sum of Bernoulli variables with proportional parameters). Let X_1, ..., X_h be
   independent given p with Pr[X_i = 1] = c_i p, rho <= c_i <= 1, S = sum X_i. Then for every k,
     int_0^1 Pr_p[S = k] dp <= min( 1/k , 1/(rho (h - k)) ) <= (1 + rho)/(rho h) <= 4/(rho (h + 1))   (h >= 1).
   Proof. Let F_k(p) = Pr_p[S >= k] and S^(i) = S - X_i. Then dF_k/dp = sum_i c_i Pr[S^(i) = k - 1] >= 0.
   (i) k Pr[S = k] = sum_i Pr[X_i = 1, S = k] = p sum_i c_i Pr[S^(i) = k - 1] <= F_k'(p), so the integral is
   <= (F_k(1) - F_k(0))/k <= 1/k. (ii) (h - k) Pr[S = k] = sum_i Pr[X_i = 0, S = k] <= sum_i Pr[S^(i) = k]
   <= (1/rho) F_(k+1)'(p), so the integral is <= 1/(rho (h - k)). If k >= rho h/(1 + rho) use (i), otherwise
   h - k > h/(1 + rho) and use (ii). For h >= 1, 1/h <= 2/(h + 1). []
   Consequence: Lemma SP2 holds as stated with 4 in place of 2 (for h = 0 the point mass is <= 1 <= 4/rho); every use
   of R280 is at the level O(1/(rho Delta n)) and is unaffected. Exact check (Fractions; rho in {1/10, 1/4, 1/2, 3/4,
   9/10, 1}, h1, h2 <= 12, all k: 13176 cases): Lemma PM holds, and rho (h + 1) int_0^1 Pr[S = k] dp <= 1 in every
   case, so the stated constant 2 (even 1) is numerically true but not proved. Not rechecked: the graph ratios R(B) of
   r1191 (the SPW analogue of Claim GR is numerical only, as the text says).
2. Lemma HD (R279): no gap found (annotation in Section 49). The extension of R278 claimed after the proof is correct
   in the form C_P <= (norm/(w_a (1 - w_a))) max_b rho^(d_b - 2) (1 - 2/q)^(-(d_b - 1)), bounded for rho <= 1 - 2/q.
3. Section 51 (SUB2, MS2, R281): the sprinkling rates were rederived (dense q', sparse-dense rho q'(1 - p)/(1 - rho p),
   exact shift to p + q'(1 - p), no second-order remainder; each absent pair enters with probability >= rho q'(1 - p1));
   the shift bound E[g(Z) - g(X)] <= q'(1 - p0)/Delta is the total variation of the two uniform laws. No gap found in
   these steps; the proof of Theorem MS (Section 34) on which MS2 rests was not reread in this pass.
4. Section 54 (Theorem DNF-SPW, R282): the reduction to JH and UNI was read, not rederived (it inherits the repaired
   JH (b) and the 1 + o(1) of item 5). Sections 52, 53: computations, not rerun.
5. Lemma LAM (R283) and Lemma GRP (R284): no gap found; MINOR annotations in Sections 55 and 56 (1 + o(1) in the
   iid-label limit; the factor 1/(1 - p1) belongs to the singleton comparison, not to the Russo step).


## 58. Round 1199: additive accounting of levels (Lemma ADD, R286) and two-level sunflower DNFs (computation)
Alignment (audit run 72): R280 (SP2) holds with constant 4 in place of 2 via the auditor's Lemma PM; R284 for singleton
groups reads C_g <= C_UNI/(1 - p1).
Lemma ADD. On SPW let D be organised as a hierarchy of groups (levels l = 0..L; level-0 groups are the top cores with
their links; a level-l group is a core S plus its link family of level-(l+1) groups; level-L groups are terms). For a
direction j let piv_l(j) be the expected number of level-l groups that are PIVOTAL along j inside their parent (the parent
core present, no sibling satisfied, the group created by j). Then
  E D(X + e) - E D(X) <= sum_l C_l^cr * (sum_j beta_j piv_l(j)) / n_beta + sum_l Err_l,
where C_l^cr is the term-level creation constant of the level-l patterns (UNI type) and Err_l is the expected number of
planted-pair creations at level l that are not pivotal (another sibling already satisfied), so that the losses ADD over
levels instead of multiplying. By Russo, sum_j beta_j piv_l(j) = d/dp of the expected number of satisfied level-l groups
whose parent is otherwise unsatisfied, which integrates to at most Lambda_l^piv / Delta with Lambda_l^piv <= Lambda_l.
Proof. D(X + e) - D(X) = 1 forces a chain: a top group created by e, inside it either the core completed by e with a
link already satisfied (level-0 core creation) or a link created by e while the core is present and no sibling link is
satisfied (pivotal at level 1), and so on down to a term. Each such chain is counted once at the level where e lies in
the core of the created group; compare planted and host pivotal creations at that level by the label transfer (UNI,
term-level constant), keeping the non-pivotal planted creations as Err_l. Sum over levels; Russo and p-integration as in
LAM. []
[Auditor, run 73: second AI audit: ERROR; Lemma ADD is false as stated. (1) The comparison of planted and host
PIVOTAL creations by the label transfer is the transfer under a decreasing conditioning ('no sibling satisfied'),
which Section 59 (F166) itself shows to fail. Counterexample E1 (one level, empty top core; the example of Section
55 with |V0| = 2): D = [deg_W(u) >= t] OR [deg_W(v) >= t] OR x_uv, |W| = h, terms = stars K_(1,t) and the pair uv, with
q = 4, w_a = 0.3, rho = 0.1, p in [0.55, 0.65], t = 3h/20. Term-level constants: C_edge = 1, C_star <= norm/(rho w_a
(1 - w_a)) = 19.5. For every p in the interval (exact binomial bounds): h = 200: n * disc >= 0.999999, n * (host
pivotal rate) <= 1.1e-4, n * Err <= 3.0e-2 (ALL planted star creations counted with multiplicity); h = 400:
>= 1 - 1e-9, <= 3.4e-10, <= 1.3e-5. So the right side is exponentially small in h and the left side is 1/n, even with
the constant C_UNI/(1 - p1) = 272. (For rho = 1/2 the term Err_l, counted with multiplicity, is exponentially LARGE
in this example, so the inequality is void there rather than violated.) (2) 'By Russo, sum_j beta_j piv_l(j) = d/dp
of the expected number of satisfied groups whose parent is otherwise unsatisfied' is false: that count is not
monotone. Two sibling single pairs x_1, x_2: sum_j piv(j) = 2(1 - p), d/dp E[N^piv] = 2 - 4p, and on [0, 1] the
integral of the left side is 1 while Lambda^piv(1) = 0. The correct bound is sum_j beta_j piv_l(j) <= d Lambda_l/dp,
which is LAM / GRP again. See 'Auditor revision (run 73)' at the end.]
So the multiplicative loss of R285 is replaced by sum_l (C_l^cr Lambda_l^piv / (Delta n_beta) + Err_l); the bound is
useful when the pivotal counts Lambda_l^piv are small (spread links: a link is pivotal only if its siblings are absent)
and Err_l is controlled by the local Janson parameter of level l (Err_l <= Delta_l times the planted creation count at
level l).
Computation (experiments/s41/r1199_two_level.py, output r1199_out.txt; SPW m = 80, q = 4, w_a = 0.3, rho = 0.5; terms =
triangle core + edge to a new vertex v + edge from v; 1500 samples, two independent runs of the estimator):
r = 3 cores, 5 links, 8 petals: n * disc 0.49 (rerun 0.25), lambda 0.34, Lambda_top 0.067, Lambda_mid 0.125;
r = 3, 10 links, 8 petals: 0.29 (0.27), 0.56, 0.064, 0.226; r = 6, 5 links, 8 petals: 0.49 (0.73), 0.69, 0.136, 0.237;
r = 3, 5 links, 20 petals: 0.27 (0.31), 0.98, 0.078, 0.137. So n * disc / Lambda_top lies between 3.43 and 7.33, the same
range as for one-level sunflowers (4.74-5.66, r1197), not the product of two level constants (about 25): in these
examples the per-level constants do not multiply, consistent with the additive accounting of Lemma ADD. (The two runs
of the estimator differ by up to a factor 2 at this sample size; the conclusion uses only the range.)
Bearing: direct (removes the multiplicative per-level loss in favour of additive pivotal counts; numerical evidence on
two-level hierarchies).

## 59. Round 1200: pivotal counts and the conditioning on D(X) = 0: the label transfer breaks (F166)
Goal of the round: bound sum_l Lambda_l^piv of Lemma ADD for every DNF of size s, or find the obstruction.
Two ways to close ADD, and why each fails as stated.
(a) Without conditioning (pivotal = parent core present and siblings absent, D otherwise arbitrary): by Russo the host
side integrates to E[N_l^piv(p1)]/Delta, where N_l^piv counts satisfied level-l groups that are the unique satisfied
child of a present parent. This count is not bounded by Pr[D] or by s: different parents are independent sources, and
for a DNF that is balanced at p0 it can be of order lambda(p1) at the top of the p-range (the DNF saturates). So (a) is
LAM / GRP again, with the same dependence on expected counts.
(b) With the conditioning D(X) = 0 (the natural one: a flip needs D(X) = 0): the host side is controlled by Russo for
Pr[D] itself, sum_j beta_j Pr[j pivotal for D] = d Pr[D]/dp, which integrates to <= 1/Delta (the right B-scale quantity).
But the planted side must be compared with the host side ON THE EVENT D(X) = 0, and the label transfer (UNI, DOM, HD)
changes the label of a real vertex b from the sparse part to a dense part; under the monotone coupling this densifies
EVERY pair at b (density eps -> p on about (1 - w_a) m pairs), so D(X') >= D(X) and the event {D = 0} shrinks by the
factor Pr[D(X') = 0 | D(X) = 0, chain]. That factor is not bounded below in general: in the label-gated example of
Section 55 (degree gates at a set V0 plus pairs inside V0) it is 0 whenever b is in V0, since a dense b passes its
degree gate. So the transfer cannot be applied under the conditioning, and the per-direction comparison is genuinely
false there (as in the audit-71 sunflower example and the omega example).
F166 (recorded in FAILED_APPROACHES). Label transfer under the conditioning D(X) = 0 (vertex-label densification
destroys the conditioning). Consequence: on SPW the B-scale statement for DNFs cannot be proved by any argument that
compares planted and host creations configuration by configuration through vertex relabelling; what remains possible is
(i) absolute bounds on the planted side for label-gated configurations (their probability is small: the gated example
has discrepancy O(1/n) although its ratio is infinite) or (ii) a comparison that relabels only the planted PAIR's
contribution (e.g. a pair-level coupling that adds one host pair instead of relabelling a vertex). Option (ii) is the
CLIQUE analogue of the matroid-side comparison U_i = 1 versus U_i = 0 of ChatGPT round 28, which works there because a
matroid element carries no vertex label.
Bearing: direct (negative: identifies vertex-label densification as the reason the label-transfer method cannot reach
general DNFs on SPW; points to pair-level couplings as the remaining route).

## 60. Round 1201: pair-level couplings on SPW reduce to a label change (F167) and the posterior-odds formulation (C1201)
Attempt. Keep the labelling L fixed, take u, v in the planted part and a host pair (u, w), and compare
I_uv(L) = Pr[D(X) = 0, D(X + uv) = 1 | L] with I_uw(L) under the SAME product measure mu_L (no relabelling).
Why it fails. Under fixed L the two events concern different pairs, and a DNF may contain terms through uv and none
through uw (or the converse); there is no inequality between them for a fixed DNF. Averaging over the random labelling
is the only source of symmetry, and by exchangeability of labels the comparison of a planted pair uv with host pairs is
exactly the comparison of I_uv under labellings with v in the planted part against I_uv under labellings with v in a
dense part: a change of the label of an endpoint, i.e. the vertex-label transfer of F166 again. On SPW the planted pair
differs from host pairs ONLY through the labels of its endpoints, so every planted/host coupling changes an endpoint
label, and the conditioning D(X) = 0 is label-sensitive (degree gates).
F167 (recorded in FAILED_APPROACHES). Pair-level couplings with fixed labels (CLIQUE analogue of the round-28 U_i
comparison): they reduce by exchangeability to endpoint relabelling (F166). The matroid-side comparison works because the
planted element and host elements differ in membership of a random hyperplane but not in a per-element label visible
to local statistics; on SPW the label of a vertex is visible through its degree (Lemma LR).
Posterior-odds formulation (exact). Write F_uv(X) = {D(X) = 0, D(X + uv) = 1, uv not in X}, an event of X alone. Then the
discrepancy and the Russo-weighted host average are
  disc = sum_uv Pr[F_uv(X), u, v in a] / E|G_a|,   host = sum_uv Pr[F_uv(X), uv host] beta(uv) / n_beta,
so the host-domination constant is an average of POSTERIOR ODDS: for each pair uv and each X in F_uv, the ratio of
Pr[u, v in a | X] to Pr[uv host, weighted by beta | X], normalised by the prior ratio. Since labels are revealed by
degrees, these posterior odds can be large for individual X (label-gated configurations), and the B-target holds iff
the F_uv-weighted average of the posterior odds is polyloglog, i.e.
C1201 (OPEN_PROBLEMS). On SPW, for every monotone circuit g of size s: sum_uv E[1{F_uv(X)} Pr[u, v in a | X]] <=
C(s) sum_uv E[1{F_uv(X)} beta-weighted Pr[uv host | X]] * (E|G_a| / n_beta) + C(s)/n.
[Auditor, run 73: MINOR. With 'uv not in X' inside F_uv the host expression is the creation rate, i.e. the Russo
pivotal rate with an extra factor 1 - p_uv <= 1 per pair (as in the run-72 note on GRP); the formulas are otherwise
exact in the iid-label model with |G_a| replaced by its mean.]
This is the precise form of "critical gates are wide on most critical samples" on SPW: the posterior of the planted type
given a critical configuration must not concentrate on planted-type pairs beyond polyloglog odds on average.
Bearing: direct (negative for the pair-coupling route; exact reformulation of C1179 on SPW as a posterior-odds bound,
which isolates label revealing as THE obstruction).

## 61. Round 1202: typical planted endpoints are possible: vertex-transitive K_k-saturated hosts without codegree elevation (computation; candidate witness VTW)
Idea (from F166/F167). On SPW the obstruction is that the planted endpoints carry a locally visible label (low degree).
A witness whose planted endpoints are statistically typical needs a host in which all vertices look alike. Take a fixed
vertex-transitive K_k-free graph H, let X be the p-blow-up of H (blobs of size m/|H|, density p between adjacent blobs,
0 inside blobs and between non-adjacent blobs), and plant e between two NON-ADJACENT DISTINCT blobs. If H is
K_k-saturated (every non-edge of H lies in a K_k of H + that non-edge), Y = X + e contains K_k with probability bounded
below (transversal clique through the planted blobs, first moment as in CW). Every vertex of X has the same local
distribution (transitivity), so the label-revealing mechanism of F166/F167 is absent; what must be checked is that pair
statistics of the planted pair (codegree, rooted counts) are not ELEVATED above those of host edges at the same vertex
(the R275 / R276(a) mechanism). Within-blob pairs (twins) have maximal codegree, but they are neither host pairs nor
planted pairs, so they never enter X or Y.
Lemma (twin obstruction, Cauchy-Schwarz). In the blow-up, for a vertex x, the codegree of x with a vertex of blob h' is
m p^2 |N_H(h) cap N_H(h')|/|H|; among all blobs the maximum is attained at h' = h (twins), strictly above every blob
adjacent to h. Hence planting INSIDE a blob is always detected (this is R276(a)); planting between distinct non-adjacent
blobs is not covered by the lemma and must be checked case by case.
Computation (experiments/s41/r1202_circulant_search.py, output r1202_out.txt; all circulants C_n(S), n <= 22, clique
number w >= 3, k = w + 1): 285 are K_k-saturated; 34 of them have codegree margin >= 0 (every non-edge (0, j) has codegree
<= the largest codegree of an edge at 0); 12 have both codegree margin >= 0 and rooted-triangle margin >= 0 (number of
edges inside the common neighbourhood). Examples: n = 17, S = {1, 2, 3, 4, 5, 8}, k = 7: codegree margin 0, triangle
margin 0; n = 18, S = {1, 2, 4, 5, 6, 7, 9}, k = 7: codegree margin 0, triangle margin 1. (n = 13 and n = 19 cases with
k = 5 have codegree margin 0 but triangle margin -2 and -4: the rooted triangle count separates them.)
Status: the blow-up of such an H is a candidate witness VTW (vertex-transitive witness) with typical endpoints and no
first-order elevation of codegree and rooted triangle counts at these sizes; margins are 0 (ties), so second-order
(fluctuation) effects decide the local layer. For a CLIQUE lower bound one needs a FAMILY with k = Theta(log m), i.e.
vertex-transitive K_k-saturated graphs H_k with non-elevated rooted statistics up to polynomial cost (C1202).
Bearing: direct (first CLIQUE witness candidate in which the F166/F167 obstruction is absent by symmetry).

## 62. Round 1203: optimised local codegree test on VTW blow-ups (computation)
Computation (experiments/s41/r1203_vtw_stress.py, output r1203_out.txt). Blow-up of a circulant H with blobs of size B,
density p uniform on [0.4, 0.6] between adjacent blobs; planted pair uniform among pairs between non-adjacent distinct
blobs; test g = OR_u (x_vu AND [codeg(v, u) >= theta2]) at a fixed vertex (no degree gate: all vertices typical), the
threshold maximised over all values, discrepancy exact given X, 300 samples. Maximum of n * discrepancy:
  H = C_18({1,2,4,5,6,7,9}) (k = 7, codegree margin 0): 0.719 (B = 40, m = 720), 0.555 (B = 80, m = 1440);
  H = C_13({1,2,3,5}) (k = 5, codegree margin 0):        0.617 (B = 60, m = 780), 0.520 (B = 120, m = 1560).
So with first-order ties the optimised test reaches only n * disc = O(1), decreasing in m (fluctuation level: a planted
pair must beat the maximum of about p (deg H) B fluctuating codegrees of present edges at v), compared with 209 / 488 on
the giant-part witness (r1193). The R275 mechanism is absent on VTW at margin 0; the C_13 host is separated only by the
rooted triangle count (margin -2, Section 61), not by codegree.
Bearing: direct (VTW passes the optimised codegree test at the fluctuation level; ties are harmless for this test).

## 63. Round 1204: first growing-family search for VTW (computation); closing summary of item 62
Computation (experiments/s41/r1204_family_search.py, output r1204_out.txt; random connection sets of circulants C_n(S),
n = 23..41 odd, 400 tries per n, keeping K_k-saturated hosts with codegree margin >= 0 and rooted-triangle margin >= 0):
found at n = 31 (k = 6, S = {1,2,3,4,6,8,12,14,15}, margins 1 and 0), n = 33 (k = 6 and k = 7; k = 7 example S =
{2,3,4,6,7,10,11,12,14,16}, margins 1 and 3), n = 35 (k = 8, S = {2,5,6,7,8,9,11,13,15,16,17}, margins 3 and 12); none
at n = 23..29 and 37..41 within 400 tries. So VTW hosts with STRICTLY positive codegree and triangle margins exist at least
up to k = 8 (n = 35), and the hosts found have k growing with n in this range; random search does not give a family.
Closing summary of item 62 (rounds 1195-1204).
- SPW, DNF line: R282 (DNF-SPW, narrow depth-2 circuits up to spreadness), R283 (LAM, discrepancy <= C_UNI lambda /
  (Delta n_beta)), R284 (GRP, grouped counts), R285 (REC, multiplicative per-level loss), R286 (ADD, additive levels);
  computations r1195, r1197, r1199.
- Obstruction: F166 (vertex-label transfer incompatible with conditioning on D(X) = 0), F167 (pair couplings reduce to
  relabelling); exact form of the B-target on SPW: the posterior-odds bound C1201 (label revealing by degrees).
- New witness candidate VTW (blow-ups of vertex-transitive K_k-saturated hosts; planted pair between non-adjacent blobs;
  typical endpoints, so F166/F167 are absent by symmetry): circulant hosts with non-elevated codegree and rooted triangle
  counts (r1202: 12 hosts at n <= 22; r1204: up to k = 8 at n = 35 with strictly positive margins); optimised codegree
  test n * disc 0.52-0.72 (r1203).
- Next: C1202 (a family with k = Theta(log m)) and the transfer of the SPW machinery (R277-R286) to VTW.
Bearing: direct.

## 64. Round 1205: cyclotomic VTW hosts with growing k: complements of sextic cyclotomic classes (computation)
Computation (experiments/s41/r1205_cyclotomic.py, output r1205_out.txt). Cayley graphs Cay(Z_p, S), p prime 13..97,
S a union of r < d cosets of the subgroup of d-th powers (d in {3, 4, 5, 6, 8}, -1 in the subgroup so S = -S); clique
number w, k = w + 1, K_k-saturation, codegree margin and rooted-triangle margin (largest value on an edge at 0 minus the
largest value on a non-edge at 0; the d-th powers act as automorphisms fixing 0, so one non-edge per coset suffices).
Result: 224 K_k-saturated hosts; 64 with both margins >= 0; k values among those: 7, 8, 9, 10, 11, 12, 14, 15, 20.
Largest: p = 97, d = 6, S = union of 5 of the 6 sextic classes (|S| = 80): k = 20, codegree margin 2, triangle margin
106; p = 61, d = 6, five of six classes (|S| = 50): k = 15, margins 1 and 30 (all six choices of the omitted class
qualify); p = 71, d = 5, four of five classes (|S| = 56): k = 15, margins 3 and 97.
Candidate family CS6 (recorded for C1202): H_p = Cay(Z_p, Z_p^* minus one sextic cyclotomic class), p = 1 mod 12. Its
complement is the generalized Paley graph GP(p, 6) (up to the choice of class), so the clique number of H_p is the
independence number of GP(p, 6), and the planted pairs (non-edges of H_p) are exactly the edges of GP(p, 6). In the two
primes found k is about 2 sqrt(p) (15 at p = 61, 20 at p = 97), consistent with the classical sqrt(p) scale for
cliques / independent sets of generalized Paley graphs (Yip, Exact values and improved bounds on the clique number of
cyclotomic graphs, arXiv:2304.13213; Hanson-Petridis bound). If k ~ c sqrt(p), a host with k = Theta(log m) needs only
p = Theta(log^2 m) vertices, so the blow-up has blobs of size m / polylog(m), and the K_k first moment in Y is governed by
the blob-level transversal cliques as in CW.
Open: (i) whether K_k-saturation and the positive margins persist for all p = 1 mod 12 (a character-sum argument would
be needed: saturation asks that the common neighbourhood of every GP(p, 6)-edge contains an independent set of GP(p, 6)
of size k - 2); (ii) margins for rooted K_4 and larger statistics; (iii) the optimised local tests on blow-ups of H_61 and
H_97.
Bearing: direct (first algebraic candidate family for C1202 with k growing; VTW becomes a plausible B-scale CLIQUE witness).

## Auditor revision (2026-12-06, second AI audit, run 73)
Scope: Sections 57 to 63 (rounds 1198 to 1204). Original text kept; annotations are marked '[Auditor, run 73: ...]'.
Script: audits/scripts/audit_r1198_r1204_spw.py (modes rec, add, vtw). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md.
1. Lemma REC (R285): OPEN GAP. The recursion step C(level l) <= C(level l + 1) kappa_l^(-1) is false (example E2:
   OR of all pairs inside V0; Delta = Pi = 0, bottom constant 1, group constant growing geometrically in |V0|). What
   the cited tools give is the per-level factor omega_l / (kappa_l - pi_l) of R274 (c) / R282 (for L = 1 this is R282
   itself; for L >= 2 no proof is written: core creations and nested conditioning are not treated). The Observation
   (a fixed per-level constant C0 > 1 costs C0^t) and the 'What remains' paragraph are unaffected, and become stronger:
   the per-level loss includes omega_l.
2. Lemma ADD (R286): ERROR (counterexample E1, annotation in Section 58), and the Russo identity for pivotal counts is
   false (the pivotal count is not monotone). What survives is the chain decomposition itself:
     E D(X + e) - E D(X) <= sum_l (planted rate of level-l pivotal creations),
   with no host comparison; the host comparison is exactly what F166 (Section 59) shows to be unavailable. The
   computation r1199 (per-level constants do not multiply in the two-level sunflower examples) is numerical evidence
   about those examples only and was not rerun (numpy is not available to the auditor).
3. Sections 59 and 60 (F166, F167, C1201): negative results and a reformulation; the label-gated example was checked
   quantitatively (it is E1). MINOR annotation on the posterior-odds formula. F166 applies already to the 'no sibling
   satisfied' conditioning of ADD, not only to D(X) = 0.
4. Section 61: the twin statement needs no Cauchy-Schwarz: |N(h) cap N(h')| <= deg with equality iff N(h) = N(h'), and
   h' adjacent to h has h in N(h') but not in N(h). 'Y contains K_k with probability bounded below' is a first-moment
   heuristic, not proved (the text presents VTW as a candidate). Rechecked exactly (mode vtw): the six circulants quoted
   in Sections 61 to 63 (n = 17, 18, 13, 31, 33, 35): clique numbers 6, 6, 4, 5, 6, 7, K_k-saturation, and the
   codegree / rooted-triangle margins (0, 0), (0, 1), (0, -2), (1, 0), (1, 3), (3, 12) all agree with the text. Not
   rechecked: the counts 285 / 34 / 12 of r1202, the simulations r1203, the search statistics of r1204.

## 65. Round 1206: rooted clique statistics of the CS6 hosts (computation)
Computation (experiments/s41/r1206_cs6_rooted.py, output r1206_out.txt). H_p = Cay(Z_p, Z_p^* minus the sextic class C_0),
p = 1 mod 12. For the non-edge (0, j), j in C_0, and the edges (0, i), one i per included class (the sextic subgroup acts
as automorphisms fixing 0), count K_r inside the common neighbourhood, r = 1 (codegree), 2 (edges), 3 (triangles), 4 (K_4):
  p = 61:  non-edge (41, 684, 6163, 33521),       max over edges (42, 714, 6502, 35349),       margins (1, 30, 339, 1828);
  p = 97:  non-edge (65, 1747, 25871, 237207),    max over edges (67, 1853, 28168, 264169),    margins (2, 106, 2297, 26962);
  p = 109: non-edge (75, 2291, 37945, 383293),    max over edges (77, 2433, 41978, 444582),    margins (2, 142, 4033, 61289);
  p = 157: non-edge (105, 4600, 112540, 1734220), max over edges (111, 5124, 131494, 2114070), margins (6, 524, 18954, 379850).
All margins are positive and grow with p; relative margins at p = 157: codegree 5.7%, edges 11.4%, triangles 16.8%,
K_4 21.9% (the relative margin grows with r, as the rooted K_r count of a planted pair lags behind the best edge class by
a factor that compounds with r). So on CS6 every rooted K_r statistic with r <= 4 is strictly larger on some host edge than
on the planted pair, at first order. (K_k-saturation was verified in round 1205 for p = 61, 97 only.)
Towards a proof for all p = 1 mod 12. The codegree of (0, j) in a Cayley graph of a union of cyclotomic classes is a sum
of cyclotomic numbers (i, l)_6 of order 6, which have closed forms (Dickson; via Jacobi sums of order 6) with main term
p/36 and error O(sqrt(p)); the codegree margin is a fixed combination of these errors, so its sign is decided by Jacobi
sums, and a margin of order sqrt(p) (as observed: 1, 2, 2, 6) is the natural scale. Rooted K_r counts are r-fold
cyclotomic sums with error O(p^(r - 1/2)) by the Weil bound; positivity of their margins needs the main terms to differ,
which they do not (all classes have the same density 5/6), so the margins live at the square-root scale and their sign
comes from character sums: a structural proof needs the exact Jacobi-sum evaluation, not only the Weil bound.
Bearing: direct (CS6 passes rooted clique tests up to K_4 at four primes; identifies cyclotomic numbers of order 6 as
the tool for the margins and shows that margins are square-root-scale, i.e. fluctuation-level, at first order).

## 66. Round 1207: clique number and saturation of CS6 (computation); alignment with audit run 73
Alignment (audit run 73). R286 (Lemma ADD) is FALSE as stated (auditor counterexample E1); only the chain decomposition
disc <= sum_l (planted pivotal creation rates) survives, without the host comparison. R285 (Lemma REC) is an OPEN GAP (the
per-level factor must include omega_l). Neither is cited as established below; the two-level computation r1199 stands as a
computation only.
Computation (experiments/s41/r1207_cs6_clique.py, output r1207_out.txt; exact maximum cliques by branch and bound, using
vertex-transitivity: w(H_p) = 1 + w(H_p[N(0)]); saturation checked on one non-edge (0, j), j in C_0, which suffices since
the sextic group fixes 0 and is transitive on C_0):
  p = 61:  w = 14, k = 15, 2 sqrt(p) = 15.6, max clique in the common neighbourhood 13 = k - 2: saturated;
  p = 73:  w = 16, k = 17, 2 sqrt(p) = 17.1, max clique in the common neighbourhood 14 < k - 2 = 15: NOT saturated;
  p = 97:  w = 19, k = 20, 2 sqrt(p) = 19.7, 18 = k - 2: saturated;
  p = 109: w = 20, k = 21, 2 sqrt(p) = 20.9, 19 = k - 2: saturated;
  p = 157, 181, 193, 229, 241: time budget exceeded (no result).
So w(H_p) is close to 2 sqrt(p) - 1 at all four primes computed, but K_k-saturation fails at p = 73: there a planted pair
(an edge of GP(73, 6)) completes only a K_16, which H_73 already contains, so the blow-up of H_73 is not a CLIQUE witness.
CS6 is therefore a family with gaps; the saturated primes found are 61, 97, 109.
K_k first moment of the blow-up. With blobs of size B, density p_d between adjacent blobs and N_H >= 1 copies of K_(k-2) in
the blob-level common neighbourhood of the planted blobs, the expected number of K_k created by the planted pair is
N_H B^(k-2) p_d^(C(k,2) - 1); it is >= 1 as soon as B >= p_d^(-(k+1)/2) N_H^(-1/(k-2)) (roughly), e.g. k = 20, p_d = 1/2:
B of order 2^10.5. Since |H_p| is about k^2/4, the blow-up has m = |H_p| B vertices with k = Theta(log m) when B = m^(Theta(1)),
i.e. the CLIQUE range is reachable with a host of size polylog(m) (second moment not checked).
Bearing: direct (CS6 is K_k-saturated at 61, 97, 109 but not at 73: the family needs a selection rule for p; k grows like
2 sqrt(p)).

## 67. Round 1208: saturation pattern of cyclotomic hosts (computation)
Remark. x -> g x maps Cay(Z_p, S) onto Cay(Z_p, g S), so omitting any ONE sextic class gives isomorphic hosts (the choice of
the omitted class is irrelevant); non-isomorphic variants arise from omitting unions of classes. Also, saturation may be
required only for the class in which the pair is PLANTED: non-edges of other omitted classes are neither host nor planted.
Computation (experiments/s41/r1208_cs6_criterion.py, output r1208_out.txt; symmetry breaking w = 2 + max over class
representatives x of w(N(0) cap N(x)); saturation per omitted class; p = A^2 + 3 B^2):
  p = 61  (A, B) = (7, 2): omit {0}: k = 15, saturated; omit {0,1}: k = 8, class 1 saturated; {0,2}: k = 11, none; {0,3}: k = 9, none.
  p = 73  (5, 4):  omit {0}: k = 17, NOT saturated; {0,1}: k = 13, class 1 saturated; {0,2}: k = 10, none; {0,3}: k = 9, none.
  p = 97  (7, 4):  omit {0}: k = 20, saturated; {0,1}: k = 11, both; {0,2}: k = 12, class 2; {0,3}: k = 9, both.
  p = 109 (1, 6):  omit {0}: k = 21, saturated; {0,1}: k = 13, class 1; {0,2}: k = 11, none; {0,3}: k = 10, both.
  p = 157 (7, 6):  omit {0}: timeout; {0,1}: k = 13, class 1; {0,2}: k = 14, none; {0,3}: k = 12, both.
Observations. (i) No visible dependence of the single-class saturation on (A, B) at these primes (73 fails with
(5, 4), 97 succeeds with (7, 4)). (ii) Omitting two ADJACENT classes {0, 1} and planting in class 1 is saturated at all
five primes, but k does not grow (8, 13, 11, 13, 13), because the host is sparser (4/6 of the residues). (iii) The only
variant with k growing like 2 sqrt(p) is the single omission, saturated at 61, 97, 109 and not at 73.
So a growing saturated family needs either a proof that single-omission saturation holds for a positive-density set of
p (with the failures characterised), or a different construction in which k grows and saturation is forced (e.g. the
planted class chosen among several omitted classes adaptively).
Bearing: direct (narrows C1202: the growth of k comes only from dense hosts, and saturation of dense cyclotomic hosts is
irregular in p).

## 68. Round 1209: square-order cyclotomic hosts are rigid but codegree-elevated (F168)
Computation (experiments/s41/r1209_square_order.py, output r1209_out.txt). F_q with q = r^2 (r = 5, 7, 11; F_r[t]/(t^2 - c)),
d | r + 1 so that F_r^* lies in the d-th powers; host H = Cay(F_q, F_q^* minus C_j), j != 0. Results (w = clique number,
k = w + 1, margins = best edge class minus the omitted class):
  q = 25:  d = 3: w = 5, not saturated, margins -3 / -18;  d = 6: w = 5, saturated, margins -5 / -75;
  q = 49:  d = 4: w = 7, not saturated, -5 / -100;          d = 8: w = 7, saturated, -7 / -245;
  q = 121: d = 3, 4, 6: w = 11, not saturated, codegree margins -5, -7, -9, rooted-edge margins -174, -357, -648;
  q = 169: timeout.
So the clique number is exactly r = sqrt(q) (the subfield lines a F_r + b with a outside C_j), as the subspace structure
predicts, saturation holds only for d = r + 1, and in EVERY case the codegree and rooted-edge margins are NEGATIVE: the
planted pair (a non-edge in the omitted class) has more common neighbours and more edges in its common neighbourhood
than every host edge, i.e. it is detected by the R275 / R276(a) mechanism.
Reason (heuristic). The omitted class C_j is a single multiplicative class, and in square order the cyclotomic numbers of
the classes are given by semi-primitive Gauss sums (Stickelberger), which make the omitted class a "uniform" class with
the extremal Gauss sum; its self-difference count (codegree of its non-edges) is the extremal one, the square-order
analogue of the twin obstruction. In prime order the Gauss sums are generic and the omitted class need not be extremal
(CS6 has positive margins).
F168 (recorded in FAILED_APPROACHES). Square-order (semi-primitive) cyclotomic hosts as VTW hosts: rigid cliques
(subfield lines) but the planted class is codegree-elevated at q = 25, 49, 121 for all tested d; R275-type tests detect
the planted pair. The VTW family must come from prime (non-semi-primitive) orders, where saturation is irregular
(Section 67).
Bearing: direct (negative: closes the subfield route to forced saturation; the margins and the saturation pull in
opposite directions in the two cyclotomic regimes).

## 69. Round 1210: bitset scan of prime-order cyclotomic hosts: saturation and non-elevation are independent (computation)
Computation (experiments/s41/r1210_bitset_scan.py, output r1210_out.txt; bitset branch and bound with greedy colouring,
symmetry breaking as in Section 67; H = Cay(Z_p, Z_p^* minus one class of d-th powers), (p - 1)/d even, d in {4, 6},
p = 37..313, 40 s per host). Completed hosts (k = w + 1; margins = best edge class minus the omitted class):
  saturated AND both margins >= 0: p = 61 d = 6 (k = 15; 1, 30), p = 89 d = 4 (k = 14; 3, 105), p = 97 d = 6 (k = 20; 2, 106),
    p = 109 d = 6 (k = 21; 2, 142), p = 233 d = 4 (k = 20; 7, 636);
  saturated, margins negative: p = 37 d = 6 (k = 10), 73 d = 4 (k = 12), 137 d = 4 (k = 11), 193 d = 4 (k = 15), 241 d = 4 (k = 14);
  not saturated, margins positive: p = 41 d = 4, 97 d = 4, 157 d = 6 (w = 26 > 2 sqrt(p)), 257 d = 4, 281 d = 4;
  not saturated, margins negative: p = 73 d = 6, 113 d = 4;
  timeouts: p = 181, 193, 229, 241, 277, 313 (d = 6) and 313 (d = 4).
Reading. Among the 17 completed hosts the two properties look independent (5 both, 5 saturated only, 5 non-elevated only,
2 neither); saturation does NOT force elevation in prime order (contrast F168 for square order). The hosts satisfying
both have k = 14, 15, 20, 20, 21 at p = 89, 61, 233, 97, 109: VTW hosts exist at a positive fraction of the primes tested,
with k growing roughly like sqrt(p) (more slowly for d = 4). A family for C1202 can therefore be defined by SELECTION
(primes for which both hold), provided the selected set is infinite; this is a number-theoretic statement about cyclotomic
numbers of order d and clique numbers of generalized Paley graphs, beyond current methods for the clique-number part.
Bearing: direct (positive at the computational level: the tension suspected in round 1209 is absent in prime order; VTW
hosts with k up to 21 and positive margins exist; C1202 reduces to an infinitude-of-selected-primes statement plus the
rooted statistics beyond edges).

## 70. Round 1211: VTW needs random blob labels; orbital pattern constants are about 1 (Lemma VLAM, R287)
Remark (random labels are necessary). If the blob assignment of the VTW blow-up were FIXED, the monotone DNF
OR_{uv of planted type} x_uv (all pairs between non-adjacent distinct blobs, a fixed set) would be 0 on X and 1 on Y:
discrepancy 1. So VTW must use a uniformly random assignment of the m vertices to the blobs (equivalently a uniformly random
labelling by V(H) with equal blob sizes), exactly as CW / SPW use a random partition; all statements below are for random
labels. The labels are then hidden, and since H is vertex-transitive every vertex has the same label-marginal behaviour
(no degree-type label revealing as in F166/F167); pair TYPES (orbitals) are still inferable from X, but a monotone circuit
can only certify presence of structure, and planted-type pairs are characterised by absence of edges between their blobs.
Lemma VLAM (transfer of LAM, R283, to VTW). On a VTW blow-up of a vertex-transitive host H (random labels, density p uniform
on [p0, p1] on adjacent blob pairs), define for a pattern P its orbital constant
  C_P(H) = [sum_{ab in E(P)} avg_{x in non-edge orbital} hom(P - ab; a -> 0, b -> x)] / [same with the edge orbital].
Then every monotone DNF D whose term patterns P satisfy C_P(H) <= C has E D(X + e) - E D(X) <= C lambda(p1) / (Delta n_H),
lambda the expected number of satisfied terms and n_H the number of host pairs.
Proof. As LAM: discrepancy <= expected number of terms completed by the planted pair; with random labels, the planted
creation rate of a term with pattern P is proportional to the numerator of C_P(H) (labels of the term's vertices are a
uniformly random injective labelling, homomorphisms up to o(1)), and the average host creation rate to the denominator;
Russo for the term count and integration over p conclude. []
So on VTW the role of the label transfer (UNI) is played by a property of the HOST: the orbital constants C_P(H).
Computation (experiments/s41/r1211_vtw_constants.py, output r1211_out.txt; exact homomorphism counts on the five selected
hosts, all connected patterns on 3 and 4 vertices, every edge as the planted position): max C_P(H) = 1.0124 (p = 61, d = 6,
attained at K_4), 1.0000 (p = 89, d = 4), 1.0000 (p = 97, d = 6), 1.0206 (p = 109, d = 6, at K_4), 1.0000 (p = 233, d = 4);
max rooted ratio (non-edge orbital / best edge class) = 1.0000 on all five hosts (attained by the degree-type pattern, where
the two orbitals tie exactly).
So for small patterns the orbital constants are 1 + O(0.02): VLAM gives discrepancy (1 + o(1)) lambda/(Delta n_H) for DNFs
of 3-4-vertex terms, the best constant of any witness so far (SPW: C_UNI = 2 max(1, 1/rho)/(w_a (1 - w_a))).
Bearing: direct (the count layer transfers to VTW with constant about 1; the remaining issues are the same as on SPW minus
the label revealing: large-lambda DNFs (grouping) and the second-order / general-circuit statement C1179).

## Auditor revision (2026-12-06, second AI audit, run 74)
Scope: Sections 64 to 69 (rounds 1205 to 1210, computations on cyclotomic VTW hosts). Original text unchanged; this
section only adds remarks. Script: audits/scripts/audit_r1205_r1210_cyclotomic.py with audit_r1205_r1210_clique.c
(written from the definitions, without the s41 scripts). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md.
Result: every number recomputed agrees with the text (list in the audit file); no GAP, no ERROR. Four MINOR remarks.
1. Auditor Lemma CM (exact codegree margin; sharpens the 'sum of cyclotomic numbers' remark of Section 65). Let F be a
   finite field with q elements, d | q - 1, -1 a d-th power, C_0, ..., C_(d-1) the cyclotomic classes, f = (q - 1)/d,
   (i, j) = #{z in C_i : z + 1 in C_j}, and H = Cay(F, F^* minus C_o). For a pair (0, x) with x in C_c put
   e = o - c mod d. Then codeg(0, x) = q - 2 - 2 f + 2 [e = 0] + (e, e).
   Proof. y is a common neighbour iff y, y - x are non-zero and not in C_o; with z = y/x: z not in {0, 1}, z not in C_e,
   z - 1 not in C_e. Among the q - 2 such z, f - [e = 0] have z in C_e (1 lies in C_0), f - [e = 0] have z - 1 in C_e
   (-1 lies in C_0), and (e, e) have both. Inclusion-exclusion. QED.
   Consequence: codegree margin (best edge class minus the planted class) = max over e != 0 of (e, e) - (0, 0) - 2:
   only the DIAGONAL cyclotomic numbers enter. Checked against direct counts for 27 prime-order hosts (d = 4, 5, 6,
   mode cm), including the six d = 6 primes that timed out for cliques in Section 69: margins 3, 0, -6, 2, 10, -3 at
   p = 181, 193, 229, 241, 277, 313.
2. Section 68 (F168), codegree part in closed form. For q = r^2, r prime, d | r + 1, the cyclotomy is uniform
   (Baumert, Mills, Ward, Uniform cyclotomy, J. Number Theory 14 (1982); quoted, not reproved here): with
   eta = -(r + 1)/d, (0, 0) = eta^2 - (d - 3) eta - 1 and (i, i) = eta^2 + eta for i != 0. With Lemma CM the codegree
   margin is -(d - 2)(r + 1)/d - 1 < 0 for every such r and d. This reproduces all seven values of Section 68 and the
   direct counts at q = 121, d = 12 (-11) and q = 169, d = 7, 14 (-11, -13) (mode square). So the codegree elevation
   in F168 is not an accident of small q (conditional only on the quoted formula); the rooted-edge margins and the
   clique numbers remain computations.
3. Section 64, 'consistent with the classical sqrt(p) scale ... Hanson-Petridis bound'. The cited bounds concern
   cliques of GP(p, 6), that is independent sets of H_p, not w(H_p). What is provable for w(H_p) = alpha(GP(p, 6)) is
   the Hoffman ratio bound: the eigenvalues of GP(p, d) are the Gauss periods, of absolute value at most
   ((d - 1) sqrt(p) + 1)/d, so w(H_p) <= p t/(f + t) with t = -(least period) <= ((d - 1) sqrt(p) + 1)/d, hence
   w(H_p) < (d - 1) sqrt(p) + 1. (Values of p t/(f + t): 20.6, 18.4, 29.3, 30.2, 42.1 at p = 61, 73, 97, 109, 157 against
   w = 14, 16, 19, 20, 26.) So O(sqrt(p)) is an upper bound; the growth w about 2 sqrt(p) is empirical (ratios
   w/sqrt(p) = 1.79, 1.87, 1.93, 1.92, 2.07, increasing) and no lower bound of order sqrt(p) is proved. The conclusion
   'host of size polylog(m)' needs the lower bound.
4. Section 67, class labels. Replacing the primitive root g by g^a (a = 5 mod 6) and rescaling turns 'omit {0, 1},
   plant in class 1' into 'omit {0, 1}, plant in class 0' (similarly for {0, 2}). The table is reproduced with the
   SMALLEST primitive root; observation (ii) should be read as 'for the labelling by the smallest primitive root', or
   canonically as 'at least one of the two adjacent omitted classes is saturated'.
5. Wording. 'Rooted-triangle margin' (Sections 61, 64) and 'rooted-edge margin' / 'r = 2' (Sections 65, 68, 69) are the
   same statistic (edges inside the common neighbourhood). The margins are one-sided (planted class against the BEST
   edge class); the planted class is not below every edge class (p = 61: edge classes 42, 41, 41, 39, 41, planted 41).
Not rerun: the totals 224 / 64 of Section 64 (only the three quoted hosts, p = 61, 97 with d = 6 and p = 71 with d = 5).
Section 70 (round 1211, R287) arrived during the run and is not audited.

## Auditor revision (2026-12-06, second AI audit, run 74, addendum: Section 70, Lemma VLAM, R287)
Lemma VLAM rederived term by term (audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md): no gap found. Three MINOR points.
1. The bound holds with a factor 1 + O(v^2 |H| / m) for terms on at most v vertices (balanced random labels against
   independent uniform labels: each label assignment of the v - 2 free vertices has probability
   |H|^(-(v-2)) (1 + O(v^2 |H| / m)) uniformly), not exactly as displayed; n_H = (deg H / |H|) C(m, 2) (1 + O(|H|/m)).
2. In the proof, 'uniformly random injective labelling' should read 'nearly independent uniform labels': the
   homomorphisms counted in C_P(H) need not be injective (two term vertices may lie in one blob).
3. 'The edge orbital' in the denominator of C_P(H) means ALL neighbours x of 0 (the union of the edge orbitals; this is
   what Russo's formula produces and what r1211 computes), and patterns with hom(P, H) = 0 (e.g. P containing K_k) have
   C_P = infinity and are excluded by the hypothesis. Since the denominator is an average, C_P can exceed 1 although
   the planted class is below the BEST edge class (K_4 at p = 61: 1.0124).
Recomputed from the definition (audits/scripts/audit_r1211_vlam.py): max C_P = 1.0124 (p = 61, d = 6, K_4), 1.0000
(p = 89, d = 4), 1.0000 (p = 97, d = 6), 1.0206 (p = 109, d = 6, K_4); rooted ratio 1.0000: agree. p = 233 not rerun.

## 71. Round 1212: type-exploiting local tests on a VTW blow-up (computation)
Audit run 74 (other surface) reproduced Sections 64-69 and rederived R287 (VLAM) with no gap found; noted here.
Computation (experiments/s41/r1212_vtw_typed_tests.py, output r1212_out.txt). VTW blow-up of H_61 (p = 61, d = 6) with
uniformly random blob labels, blob size B, density p uniform on [0.4, 0.6], 60 samples. At a fixed vertex v, tests
g_S = OR_u (x_vu AND [S(v, u) >= theta]) for four statistics, the threshold maximised over all values (adversarial), the
discrepancy computed exactly given X with the planted pair uniform over all planted-type pairs:
  codeg(v, u): n * disc 0.406 (B = 10, m = 610), 0.203 (B = 20, m = 1220);
  tri(v, u) (edges inside the common neighbourhood): 0.609, 0.406;
  twin(v, u) (number of TWINS of v adjacent to u; twins certified monotonically by codeg >= a threshold, set with oracle
    knowledge above all non-twin codegrees, which only favours the test): 0.000, 0.000;
  twinco(v, u) (max over twins w of v of codeg(w, u)): 0.305, 0.203.
All values are O(1) and decrease with m (fluctuation level); the twin statistic, the natural certificate of blob structure,
gives zero because a planted pair (non-adjacent blobs) has no twins of v adjacent to u, while host edges have many: the
monotone direction of every type certificate favours host pairs. So inferable pair types do not help monotone local tests
on VTW at these sizes.
Bearing: direct (VTW passes type-exploiting local tests; the inferability of orbitals is harmless for monotone tests of
this form).

## 72. Round 1213: 5-vertex orbital constants on VTW hosts; the conditional theorem for VTW (Theorem CT63)
Computation (experiments/s41/r1213_vtw_5vertex.py, output r1213_out.txt; exact rooted homomorphism counts with three free
vertices, all 21 connected 5-vertex patterns, every edge as the planted position):
  p = 61, d = 6: max C_P(H) = 1.0249 (at K_5); max rooted ratio non-edge / best edge class = 1.0000;
  p = 89, d = 4: max C_P(H) = 1.0000; max rooted ratio = 1.0000;
  p = 97, d = 6: max C_P(H) = 1.0000; max rooted ratio = 1.0000.
(The rooted maxima 1.0000 are attained by the star K_(1,4), a degree statistic, where the two orbitals tie.) Together with
Section 70: on the selected hosts every connected pattern on <= 5 vertices has orbital constant <= 1.0249, increasing slowly
with the clique size of the pattern (K_4: 1.0124 / 1.0206; K_5: 1.0249 at p = 61).
Theorem CT63 (conditional, VTW). Assume
  (H1) [C1202, selection] there are hosts H_j (vertex-transitive, K_(k_j)-saturated, k_j -> infinity, |H_j| <= k_j^O(1))
       whose orbital constants satisfy C_P(H_j) <= C for every pattern P of size <= t_j = O(log n), C an absolute constant
       (or polyloglog(n));
  (H2) [C1179 on VTW] every monotone circuit of size s on the VTW blow-up of H_j has its critical pairs covered, up to
       probability C(s)/n, by those of a monotone combination of poly(s) count thresholds of patterns of size <= t_j.
Then every polynomial-size monotone circuit has discrepancy <= polyloglog(n)/n on the VTW witness, i.e. the B-target holds,
and with the ChatGPT line's reduction (premise) milestone B follows for CLIQUE with log2 n - o(log log n) NOT gates.
Proof. (H2) reduces a circuit to count thresholds (Section 38 reduction); count thresholds and their AND / OR combinations
have discrepancy <= C lambda/(Delta n_H) per primitive by R287 (VLAM) with the constant of (H1), and the combination step
uses the composition layer (R269-type substitute sets; on VTW the sprinkling is uniform since all host pairs have density
p, so R269 applies verbatim with the host pairs of the blow-up). Random blob labels are part of the witness. []
What is proved and what remains.
  PROVED (pending audit): R287 (count layer with orbital constants; audit 74 no gap); the fixed-label obstruction (random
  labels necessary); the absence of label revealing (vertex-transitivity).
  COMPUTED: hosts with both saturation and non-elevated codegree / rooted-edge counts at p = 61, 89, 97, 109, 233 (k up to
  21); orbital constants <= 1.0249 for patterns <= 5 vertices; local tests (codegree, triangles, twins) at fluctuation
  level on blow-ups.
  OPEN: (H1) infinitely many selected hosts and bounded constants for patterns up to size O(log n) (number theory:
  cyclotomic numbers and clique numbers of generalized Paley graphs); (H2) the circuit-to-count reduction on VTW (the
  analogue of the ChatGPT round-25 scalar sprinkling lemma; the same open core as on every witness).
Bearing: direct (the cleanest conditional theorem so far: one combinatorial-number-theoretic hypothesis on the host and the
universal approximation statement).

## 73. Round 1214: growth of clique-pattern constants on VTW hosts (computation); closing summary of item 63
Computation (experiments/s41/r1214_kr_growth.py, output r1214_out.txt; exact clique counts by bitset recursion;
C_(K_r)(H) = #K_(r-2) in the common neighbourhood of a non-edge / average over edge classes):
  p = 61, d = 6 (k = 15): K_3..K_7: 1.0049, 1.0124, 1.0249, 1.0451, 1.0770 (ratio to the best edge class 0.976-0.948);
  p = 89, d = 4 (k = 14): 0.9796, 0.9596, 0.9443, 0.9362, 0.9375 (best-class ratio 0.941 down to 0.810);
  p = 97, d = 6 (k = 20): 0.9848, 0.9725, 0.9631, 0.9573, 0.9558 (best-class ratio 0.970 down to 0.882).
At p = 89 and 97 the clique constants stay BELOW 1 up to K_7; at p = 61 they grow by a factor of about 1.02-1.03 per step.
They must diverge as r -> k (only planted pairs complete K_k), so the bound required in (H1) can hold only for patterns
well below the clique size; cliques of size close to k cost p^(-Omega(k^2)) and are out of reach of polynomial size, so the
relevant range is r = O(sqrt(log n)) for cliques and size O(log n) for sparse patterns. Among the selected hosts, p = 97
(the largest d = 6 host) has the most favourable profile.
Closing summary of item 63 (rounds 1205-1214).
- Hosts: cyclotomic Cayley graphs; CS6 family; saturation irregular in prime order (61, 97, 109 yes; 73 no); square
  order fails (F168: codegree-elevated); bitset scan: 5 selected hosts with saturation and non-elevated counts (p = 61,
  89, 97, 109, 233; k up to 21); saturation and non-elevation independent in prime order.
- VTW theory: random blob labels necessary; R287 (VLAM, count layer with orbital constants, audit 74 no gap); orbital
  constants <= 1.0249 for all patterns <= 5 vertices, clique constants < 1 up to K_7 at p = 89, 97.
- Local layer: optimised codegree tests (r1203) and type-exploiting tests (r1212) at fluctuation level.
- Conditional Theorem CT63: (H1) selected host family with bounded orbital constants plus (H2) C1179 on VTW imply the
  B-target and milestone B. (H2) is the shared open core with the ChatGPT round-25 lemma.
Bearing: direct.

## 74. Round 1215: grouped counts on VTW (Lemma VGRP, R288) and sunflower group constants near 1 (computation)
Lemma VGRP (transfer of GRP, R284, to VTW). On a VTW blow-up (random blob labels, p uniform on [p0, p0 + Delta]), for any
decomposition D = OR_g E_g into monotone groups, E D(X + e) - E D(X) <= max_g C_g(H) Lambda(p1)/(Delta n_H), where
C_g(H) is the ratio of the planted-orbital creation rate of E_g to its average host creation rate (orbital constant of
the group event). Proof: as GRP (expected number of groups created by the planted pair; Russo for the group count;
p-integration), with orbital rates in place of label-transferred rates. []
Reading of the numbers. The bound reads n_H disc <= (C/Delta) Lambda; with Delta = 0.2 the proxy n_H disc / Lambda is
at most 5 C, so a measured proxy of about 5 means C about 1.
Computation (experiments/s41/r1215_vtw_grouping.py, output r1215_out.txt; VTW blow-up of H_97 (d = 6) with B = 2, m = 194;
random labels; 1500 samples; exact discrepancy given X):
  sunflowers (triangle cores, single-edge petals), grouped by core: r = 3, 30 petals: n_H disc 1.100, lambda 2.709,
  Lambda_grp 0.213, proxy 5.172 (C about 1.03); r = 6, 30 petals: 1.723, 5.357, 0.418, proxy 4.123 (C about 0.82);
  r = 3, 80 petals: 1.063, 7.918, 0.231, proxy 4.610 (C about 0.92); n_H disc / lambda = 0.41, 0.32, 0.13.
  Spread families (200 random triangles, 60 random P3) are saturated at this size (lambda 15.0 and 10.6, Pr[D = 0] tiny):
  n_H disc 0.040 and 0.000, uninformative.
So on VTW sunflower grouping has group constant about 1 (0.82-1.03 after the 1/Delta normalisation; the same reading of
the SPW numbers of r1197, proxies 4.74-5.66, also gives C about 1), while lambda / Lambda_grp grows with the petal number
(12.7 to 34.3). Grouping by cores therefore costs nothing at one level on VTW; the multi-level question (audit 73: R285
open, R286 false) remains.
Bearing: direct (one level of grouping on VTW with constant about 1).

## 75. Round 1216: two-level hierarchies on VTW as whole group events (computation); the correct form of the recursion
Correct form (avoiding the R286 error). R288 (VGRP) already allows ANY grouping into monotone events; a multi-level
hierarchy is used by taking its TOP-level groups as the events and comparing each whole top-level event (core of cores
plus everything below it) between the planted orbital and the host orbitals. No level-by-level host comparison is made, so
the counterexample of audit run 73 to R286 does not apply. The content of the recursion is then entirely in the single
number C_top(H) = max over top groups of the orbital creation constant of the whole event, and Lambda_top.
Computation (experiments/s41/r1216_vtw_two_level.py, output r1216_out.txt; VTW blow-up of H_97, m = 194, random labels,
1500 samples; terms = triangle core + (core vertex, link vertex v) + (v, petal vertex w); top groups = cores; with
1/Delta = 5 the proxy n_H disc / Lambda_top is <= 5 C_top):
  r = 2 cores, 6 links, 6 petals per link: n_H disc 0.823, lambda 0.949, Lambda_top 0.137, proxy 6.024 (C_top about 1.20);
  r = 3, 6, 6:   1.127, 1.553, 0.219, proxy 5.152 (about 1.03);
  r = 2, 10, 6:  0.710, 1.761, 0.157, proxy 4.532 (about 0.91);
  r = 3, 4, 12:  1.087, 2.215, 0.218, proxy 4.985 (about 1.00).
So whole two-level groups have C_top about 0.91-1.20 on VTW, the same range as one-level sunflower groups (0.82-1.03,
r1215): the constants do not multiply across levels in these examples, and lambda / Lambda_top is 6.9 to 11.2.
What a proof needs: a bound on the orbital creation constant of an arbitrary nested group event on VTW. Since the event is
monotone and the planted / host comparison is a comparison of orbital creation rates of ONE event, the natural tool is the
host-level homomorphism expansion of the event's creation probability (a polynomial in p whose coefficients are orbital
pattern counts); C_top is then a weighted average of orbital constants of the patterns appearing, provided the weights are
positive (inclusion-exclusion signs are the danger).
Bearing: direct (multi-level grouping on VTW at constant about 1 numerically, in the correct whole-event form).

## 76. Round 1217: an analytic bound on group constants on VTW (Lemma JHV, R289) and its gap to the numbers
Setting: VTW blow-up, labels L uniformly random (blob assignment), X given L a product measure (density p on pairs whose
labels are adjacent in H, 0 otherwise). A group event E = OR_{t in g} B_t, B_t = {T_t subset of X}, T_t edge sets of
bounded-degree patterns on fixed vertices. For a pair j put A_t^j = {T_t - j subset of X} (t with j in T_t),
w(L) = Pr[E = 0 | L], cr_j(L) = sum_t Pr[A_t^j | L]. Orbital creation rates: planted = average of
Pr[E(X) = 0, E(X + j) = 1] over planted-type j; host = Russo-weighted average over host-type j.
Lemma JHV. Let lambda_g^max = sum_{t in g} p1^(e(T_t)) (expected number of satisfied terms if every term were
label-compatible) and assume p1^(e(T_t)) <= 1/2 for all t. Then
  C_g(H) <= e^(2 lambda_g^max) * C_pat(H) / (kappa_g - pi_g),
where C_pat(H) = max over the term patterns of their orbital constants (R287), and kappa_g, pi_g are the local-Janson and
double-creation parameters of the group (Lemma JH, audit-71 form), provided kappa_g > pi_g.
Proof. Planted side: given L, {A_t^j} is increasing and {E = 0} decreasing, so by Harris
Pr[E = 0, E(X + j) = 1 | L] <= w(L) cr_j(L) <= cr_j(L). Host side: as JH (b), Pr[E = 0, E(X + j) = 1 | L] >=
w(L) kappa_g cr_j(L) - Pi_j(L) >= w(L) (kappa_g - pi_g) cr_j(L). Lower bound on w(L) uniform in L: labels can only make
terms incompatible (probability 0), so Pr[E = 0 | L] >= Pr[no term satisfied | all compatible] >= prod_t (1 - p1^(e_t))
(Harris for decreasing events) >= e^(-2 lambda_g^max). Averaging over L and over the two orbitals, the ratio of the
averaged cr's is the weighted average of orbital pattern constants (R287), <= C_pat(H). []
Comparison with the numbers. For the sunflower groups of r1215 (30 petals of 4 edges, p1 = 0.6) lambda_g^max is about 3.9
and the factor e^(2 lambda^max) is about 2400, while the measured constants are about 1. So JHV proves bounded group
constants only for groups with lambda_g^max = O(1) (e.g. groups of O(1) terms or of rare terms); for large groups the label
weight w(L) evidently cancels between the planted and host averages (the numbers show it), but the proof loses it in the
uniform lower bound on w(L). Closing this gap needs a comparison of w(L) on planted-type versus host-type labellings of the
pair's endpoints (on VTW the two endpoints' labels enter w(L) symmetrically by vertex-transitivity, which is the reason to
expect cancellation).
Bearing: direct (first analytic bound for group constants on VTW; identifies the label weight as the only loss).

## 77. Round 1218: the label weight on VTW: locality and the core bound (Lemma LW, R290)
Lemma LW. On a VTW blow-up let E = OR_{t in g} B_t be a group event and j = (u, v) a pair. Write w(L) = Pr[E = 0 | L].
(a) (core bound) w(L) >= 1 - pi_g^max for every L, where pi_g^max = max_L Pr[E | L]; if all terms of g contain a common
    core K (sunflower or nested groups), pi_g^max <= p1^(e(K)).
(b) (locality) Let V_j be the vertex set of the terms through j and N_j the set of terms meeting V_j (including those
    through j). Then for every L, w''(L) prod_{t in N_j}(1 - p1^(e_t)) <= w(L) <= w''(L), where w''(L) = Pr[no term outside
    N_j is satisfied | L] depends only on the labels outside V_j; hence the planted / host ratio of E_L[w(L) cr_j(L)] is at
    most e^(2 lambda(N_j)) C_pat(H) / (kappa_g - pi_g) with lambda(N_j) = sum_{t in N_j} p1^(e_t) (when all p1^(e_t) <= 1/2).
(c) Consequently in Lemma JHV (R289) the factor e^(2 lambda_g^max) can be replaced by min(1/(1 - pi_g^max), e^(2 lambda(N_j))).
Proof. (a) w(L) = 1 - Pr[E | L] >= 1 - max_L Pr[E | L]; every term contains K, so E is contained in {K subset of X}, whose
probability given L is at most p1^(e(K)). (b) Terms outside N_j avoid V_j; by Harris (all events {B_t false} decreasing on
the label-conditioned product measure) w(L) >= Pr[no term outside N_j] prod_{t in N_j} Pr[B_t false | L] and
Pr[B_t false | L] >= 1 - p1^(e_t); the upper bound drops the constraint on N_j. Since cr_j(L) depends only on the labels of
V_j and w''(L) only on the labels outside V_j, and labels are exchangeable (independent up to the equipartition
constraint, an O(1/m) correction), E_L[w'' cr_j | type] = E[w''] E[cr_j | type] (1 + o(1)), so the w'' factors cancel in the
planted / host ratio; the residual factor is the bound on prod_{t in N_j}. []
Evaluation. For the sunflower groups of r1215 (triangle core, p1 = 0.6), (a) gives 1/(1 - 0.216) = 1.28 instead of
e^(2 lambda^max) of about 2400; the measured constants (0.82-1.03) are below the JHV' bound C_pat * 1.28 / (kappa - pi)
whenever kappa - pi is close to 1. The remaining weak point is kappa_g for sunflower groups: siblings of a petal through j
are likely once the core is present (local Janson parameter of order (#petals) * p), so kappa_g is small; for sunflowers
the exact product formula of Lemma SF (R273 / SF', no inclusion-exclusion) should be used instead of JH, and there the
'no other petal' factor is common to planted and host directions given the core labels.
Bearing: direct (removes the exponential label-weight loss: the label weight costs at most 1/(1 - p1^(e(core))) for
core-grouped events on VTW; the remaining loss is local Janson inside groups, handled exactly for sunflowers by SF).

## 78. Round 1219: the exact sunflower formula on VTW (Lemma SFV, R291)
Setting. VTW blow-up of a selected host H, labels uniform, edge probability p1 * A[label, label] between blobs. A sunflower
group event E = [K subset of X] AND OR_{i <= s} [P_i subset of X], core K, petals P_i pairwise edge-disjoint, edge-disjoint
from K, with private vertex sets Z_i (Z_i disjoint from each other and from V(K)).
Lemma SFV. (a) Exact product: Pr[E | L] = Pr[K | L] (1 - prod_i (1 - Pr[P_i | L])).
(b) Petal pair j in P_i: the creation probability is Pr[K | L] Pr[P_i - j | L] F_i(L), F_i = prod_{i' != i}(1 - Pr[P_i' | L]);
    F_i depends only on the core labels and the labels of Z_{i'} (i' != i), which are uniform given the core labels up to
    O(1/m). Hence the planted / host ratio of the petal-position discrepancy is at most
    rho_pet(H) = max over core labellings of E[Pr[P_i - j | L] | core, planted type] / E[... | core, host type].
(c) Core pair j in K: the creation probability is Pr[K - j | L] (1 - prod_i (1 - Pr[P_i | L])); since 1 - (1-a)^s over
    1 - (1-b)^s is at most max(1, a/b), the ratio is at most C_pat(K)(H) * max(1, rho_cod(H)), rho_cod the ratio of the
    petal-completion probabilities for the two orbital types of j (for single-vertex petals: the codegree ratio).
(d) Hence C_sunflower(H) <= max(rho_pet(H), C_pat(K)(H) max(1, rho_cod(H))) (1 + O(1/m)), with no inclusion-exclusion
    and no label-weight factor (the factor 1/(1 - p1^(e(K))) of R290 is not needed: the core indicator multiplies both
    directions exactly).
Proof. (a) independence of edge-disjoint events given L. (b) differentiate (a) in x_j: only Pr[P_i | L] depends on j.
F_i is a function of the other petals' labels and the core labels; conditioning on the type of j fixes the orbital of the
labels of j's endpoints (in Z_i or V(K)) and leaves Z_{i'} uniform, so E[A F | core, type] = E[A | core, type] E[F | core];
the ratio of sums of products with a common nonnegative factor is at most the max pointwise ratio. (c) same, with
monotonicity of 1 - (1 - a)^s / (1 - (1 - b)^s) in s (it decreases from a/b to 1 when a > b). []
Computation (experiments/s41/r1219_sunflower_exact.py, r1219_out.txt): triangle core, single-vertex petals joined to
two core vertices, on the five selected hosts. Worst-case conditional ratio max rho_pet: 1.2564 (p=61), 1.1315 (89),
1.1572 (97), 1.2535 (109), 1.0174 (233); codegree ratios 0.96-1.014. The actual weighted constants for p1 in {0.3, 0.6},
s in {2, 8, 32}: petal constants 0.9557-1.0413, core constants 0.9628-1.0131 (consistent with the measured 0.82-1.03 of r1215).
Nested sunflowers (outline). A nested sunflower is a sunflower whose petals are themselves sunflower events with a
common sub-core; (a) holds level by level, (b) and (c) apply recursively, giving C <= max over levels of the level ratio,
i.e. a constant independent of the depth when every level ratio is bounded by max(rho_pet, rho_cod, C_pat) of the
host. Gap: general DNFs are not sunflowers; the sunflower lemma (Erdos-Rado / ALWZ) gives a decomposition into
sunflowers plus a spread remainder, where R288/R289 apply; the interface between the two is open.
Bearing: direct (sunflower group events on VTW have constants bounded by host orbital ratios, about 1.26 in the worst case
and about 1 weighted, with no exponential or label-weight loss).

## 79. Round 1220: the decomposition interface: Janson for up-sets bounds Lambda (Lemma DEC, R292)
Setting. VTW blow-up; labels L; given (L, p) the edges form a product measure. D = OR_t B_t a monotone DNF; a grouping
D = OR_g E_g into monotone groups (sunflower groups with cores, nested groups, singletons for the spread remainder).
Lambda = sum_g Pr[E_g | L, p]; g ~ h if E_g, E_h depend on a common pair; Delta_grp = sum_{g ~ h, g != h} Pr[E_g and E_h | L, p]
(ordered pairs); delta = Pr[D = 0 | L, p]; ell = log(1/delta).
Lemma DEC. (a) Lambda <= 2 ell + sqrt(2 ell Delta_grp).
(b) For every pair j: Pr[D(X) = 0, D(X + j) = 1 | L, p] <= min(delta, sum_g Pr[E_g created along j | L, p]).
(c) Plugging (a) into VGRP (R288) pointwise in (L, p) and using (b) on the set {delta < delta0}:
    disc <= delta0 + max_g C_g(H) (2 log(1/delta0) + sqrt(2 log(1/delta0) Delta_grp^max)) / (Delta n_H),
    where Delta_grp^max = sup over (L, p) with delta >= delta0. With delta0 = 1/n and groups from R291 (C_g <= 1.2564 on the
    selected hosts, sunflower groups) plus singletons (C_pat <= 1.0249, R287): disc = O((log n + sqrt(log n Delta_grp^max))/(Delta n_H)).
Proof. (a) The E_g are up-sets in the product space; Riordan-Warnke (Janson inequalities for general up-sets, RSA 2015):
Pr[no E_g] <= exp(-Lambda^2 / (2 (Lambda + Delta_grp))). Since {D = 0} = {no E_g}, delta <= that bound, so
Lambda^2 <= 2 ell (Lambda + Delta_grp), whence Lambda <= ell + sqrt(ell^2 + 2 ell Delta_grp) <= 2 ell + sqrt(2 ell Delta_grp).
(b) Creation along j requires D(X) = 0, and if D is created some group is created (union bound). (c) R288 bounds the
discrepancy by the group-creation count, which (R288's proof, Russo for the group count) is at most C_max Lambda/(Delta n_H)
pointwise; split on delta >= delta0. []
What this settles. The interface asked for in round 1219: overlapping parts cost nothing beyond Delta_grp; no
inclusion-exclusion between groups is needed, only the pairwise dependency mass of the chosen groups.
Gap (two items). (i) Choice of grouping with Delta_grp^max = O(log n): the spread decomposition (ALWZ / Rao / FKNP: take a
maximal core S whose link family is over-represented, group by S, iterate) makes the core family spread, which is exactly a
bound on the pairwise overlap mass of the groups; the quantitative form at the densities of VTW is the next step.
(ii) The loss log n: the B-target asks polyloglog / n; DEC gives log n / n (from ell <= log n). The log n is the Janson
lower-tail cost of an arbitrary gate with Pr[D = 0] >= 1/n; it can only be beaten using that gates feeding the NOT gates are
balanced (Pr[D = 0] bounded below), which is the regime of C1179 (ell = O(1) there gives disc = O(1 + sqrt(Delta_grp))/(Delta n_H)).
Bearing: direct (the DNF case of (H2) on VTW reduces to choosing a grouping with small pairwise dependency mass; for
balanced gates the bound is O(1)/n_H times (1 + sqrt(Delta_grp))).
Literature: Riordan, Warnke, The Janson inequalities for general up-sets, Random Structures Algorithms (2015), arXiv:1203.1024.

## Auditor revision (2026-12-06, second AI audit, run 75)
Scope: Sections 71 to 78 (rounds 1212 to 1219): Lemmas VGRP (R288), JHV (R289), LW (R290), SFV (R291) read line by
line and tested; Theorem CT63 read for logic only; the computations r1212 to r1216 were NOT rerun. Original text
unchanged; this section adds corrections. Script: audits/scripts/audit_r1215_r1219_vtw_groups.py (standard library,
written from the definitions). Details and outputs: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 75.
Convention used below: 'creation' is E(X) = 0, E(X + j) = 1 as in GRP (R284); for a host pair this is (1 - p) times the
pivotal probability. All ratios below are in pivotal form (host side without the factor 1 - p); the creation form is
larger by 1/(1 - p) <= 1/(1 - p1).
1. Lemma SFV (R291), part (b): ERROR (second AI audit). The step 'E[A F | core, type] = E[A | core, type] E[F | core]'
   is false: with balanced labels, the labels of the other petals are not independent of the labels of Z_i, and the
   dependence is of constant order (not O(1/m)) as soon as the petals cover a constant fraction of the vertices.
   Counterexample (exact in the limit B -> infinity, mode sfvc). Triangle core (c0, c1, c2); petal i = one vertex z
   joined to c0 and c1; j = (c0, z); three families of n = 1000 single-vertex petals joined to (c0, c1), (c0, c2),
   (c1, c2); every remaining vertex w is a single-edge petal {w c2}; p1 = 0.6. Given all labels, the number of
   single-edge petals whose label is adjacent to the label of c2 is deterministic (B deg(H) minus the number of named
   vertices with such a label), so F_i carries the factor (1 - p1)^(-[label(z) adjacent to label(c2)]); the three small
   families concentrate the weight on core labellings whose three pairs lie in the edge class of least codegree.
   Limiting planted / host ratio of the creation probability at j against rho_pet(H) = max over core labellings of the
   conditional ratio of E[Pr[P_i - j | L]] (the quantity of r1219):
     p = 89, d = 4: 1.2316 against 1.1315;  p = 97, d = 6: 1.2004 against 1.1572;  p = 109, d = 6: 1.5101 against 1.2535
   (p = 61: 1.1628 against 1.2564, no violation). So 'the planted / host ratio of the petal-position discrepancy is at
   most rho_pet(H)' is false on three of the selected hosts. Without the small families the ratio conditional on the
   core labelling already exceeds rho_pet (max over cores 1.4881, 1.2857, 1.2950, 1.5101 at p = 61, 89, 97, 109,
   exact at B = 2000, mode sfv), while the core-averaged ratio is below it (1.0075, 0.9670, 0.9770, 1.0154), and
   differs from the value predicted by the cancellation (1.0015, 0.9752, 0.9827, 1.0091) by an amount that does not
   decrease with B.
   Repair (auditor Lemma SFV'). Let q = max over i' != i and over L of Pr[P_i' | L] (<= p1^(min e(P_i'))) and
   z_i = |Z_i|. Then for every core labelling, E[A F_i | core, planted] / E[A F_i | core, host]
   <= (1 - q)^(-z_i) E[A | core, planted] / E[A | core, host], hence the petal-position ratio is at most
   rho_pet(H) (1 - q)^(-z_i) (1 + O(|H|/m)).
   Proof. Fix the core labels. For two labellings l, l' of Z_i the conditional laws of the remaining labels are the
   uniform balanced completions with count vectors differing by at most z_i unit moves. Coupling: move, z_i' <= z_i
   times, a uniformly random vertex of an over-full label to an under-full label; this maps the uniform completion of l
   to the uniform completion of l' (each target has the same number of preimages with the same probability). A moved
   vertex lies in at most one private set Z_i', so each move changes at most one factor 1 - Pr[P_i' | L] of F_i, and
   every factor lies in [1 - q, 1]. So F_i changes by a factor in [(1 - q)^(z_i), (1 - q)^(-z_i)] pointwise under the
   coupling, and E[F_i | core, l] <= (1 - q)^(-z_i) E[F_i | core, l'] for all l, l'. Since A depends only on the core
   labels and l, E[A F_i | core, planted] <= max_l E[F_i | core, l] E[A | core, planted] and the host side is bounded
   below with min_l. The factor 1 + O(|H|/m) is Pr[type | core] against Pr[type]. QED.
   In the counterexample the bound reads 1.2535 / 0.4 = 3.13 against the true 1.51. When all petals outside petal i
   have only o(m/|H|) private vertices in total, the factor (1 - q)^(-z_i) can presumably be replaced by 1 + o(1); this
   is not proved here.
2. Lemma SFV, parts (c), (d). (c): no counterexample found, but rho_cod must be the WORST-CASE ratio over core
   labellings compatible with K - j (max over planted-type labellings of the petal-completion probability divided by
   the min over host-type labellings), not the ratio of averages printed by r1219 (codegrees of the edge classes at
   p = 61 are 39, 41, 42 against 41 for the planted class: worst case 1.051, average 1.005); with that reading the
   proof is correct for independent uniform petal labels (the inequality (1 - prod(1 - a_i))/(1 - prod(1 - b_i)) <=
   max(1, max a_i/b_i) also holds for unequal petals: t -> 1 - prod(1 - t b_i) is concave; mode conc). For s = 1 the
   averaged form was not violated in the tests (mode core). The correction for balanced labels in (c) was not
   checked for petals with more than one private vertex. (d) must be read with item 1:
     C_sunflower(H) <= max(rho_pet(H) (1 - q)^(-max z_i), C_pat(K)(H) max(1, rho_cod^wc(H))) (1 + O(|H|/m)).
   Whether the GROUP constant (all positions together) can exceed the bound stated in (d) is not decided: the
   counterexample of item 1 violates the position-level claim (b), and its group constant is dominated by the
   single-edge petal positions. A petal pair with both endpoints in V(K) is not covered by (b) (its type is a function
   of the core labels); treat it as a core pair. 'Nested sunflowers (outline)' inherits the factor at every level
   (nothing in the outline prevents it from multiplying across levels), so 'a constant independent of the depth' is
   not established.
3. Lemma LW (R290), part (b): GAP in the proof, repaired with a weaker constant (second AI audit: gap repaired). The
   step 'E_L[w'' cr_j | type] = E[w''] E[cr_j | type] (1 + o(1))' is false in general: for
   E = [uv and uz] or OR over all pairs xy outside {u, v, z} [xy], j = uv, the number of host pairs outside V_j is
   e(H) B^2 - 3 deg(H) B + #(host pairs among u, v, z) exactly, so w'' = (1 - p)^(that number) and the planted / host
   ratio of E[w'' cr_j | type] is 1.993 (p = 61) and 2.021 (p = 97) times the ratio of E[cr_j | type] at p = 1/2, for
   every B (mode lw): a factor 1/(1 - p), not 1 + O(1/m). The final bound of (b) is not violated by this example
   (kappa_g <= 1 - p absorbs it). Correct form (same coupling as in item 1, with Harris): for labellings l, l' of V_j,
   E[w'' | l] <= e^(2 |V_j| lambda_*) E[w'' | l'], lambda_* = max over vertices x outside V_j of the sum of p1^(e_t)
   over the terms t outside N_j through x (each move of a vertex x changes w'' by a factor >= prod over these terms of
   (1 - p1^(e_t)), since the event 'no term avoiding x' does not see the label of x). So (b) and (c) hold with
   e^(2 lambda(N_j)) replaced by e^(2 lambda(N_j) + 2 |V_j| lambda_*). Also note that (b) is void for groups with a
   common core: every term meets V_j, so N_j = g. Part (a): no gap found.
4. Lemma JHV (R289): no gap found, given JH (b) in the audit-71 form. MINOR: kappa_g contains the factor
   Pr[not B_t | A_t^j] = 1 - p of the term t itself (creation needs j absent), so kappa_g <= 1 - p0 and in Section 77
   'whenever kappa - pi is close to 1' cannot happen: the JHV' bound for the sunflowers of r1215 is at least
   1.28 C_pat / (1 - p). The lower bound on w(L) needs p1^(e_t) <= 1/2, so single-edge terms are excluded at p1 = 0.6.
5. Lemma VGRP (R288): no gap found (it is GRP with the orbital definition of C_g; C_g is a supremum over p in
   [p0, p1], and the bound is with Lambda(p1) - Lambda(p0)). MINOR on 'Reading of the numbers' (Sections 74, 75): the
   scripts report Lambda_grp as the average over p uniform on [p0, p1], not Lambda(p1) - Lambda(p0); for groups with a
   triangle core the latter is about 1.17 times the former (0.152 against 0.130 in units of the p^3 coefficient), so
   'proxy <= 5 C' should read 'proxy <= 5.85 C' and the constants read off (0.82 to 1.03, 0.91 to 1.20) are about 15
   per cent too large as lower bounds for C_g; they are constants in pivotal form and say nothing about tightness.
6. Theorem CT63 (Section 72): conditional statement, proof is a sketch. Not verified this run: that R268 / R269
   (count saturation and mixed-primitive sprinkling, proved on the giant-part witness) 'apply verbatim' on VTW; R287
   alone gives C lambda / (Delta n_H) per DNF, which is useful only for lambda = O(1), so the count-threshold step for
   thresholds above 1 rests entirely on that transfer. Read CT63 as conditional on it as a third hypothesis until it
   is written out.

## 80. Round 1221: spread grouping by collapsing saturated cores (Lemma SPG, R293); why the group dependency of R292 is too coarse (F169)
Problem with R292 used directly. Riordan-Warnke counts g ~ h whenever the groups share a pair. A sunflower group covers all
pairs of all its petals, so the dependency graph of groups is dense and Delta_grp >= (density) Lambda^2 up to correlation
corrections; then (a) of R292 gives nothing (F169). The repair: apply Janson at the TERM level to a modified DNF in which
saturated cores are replaced by their principal events.
Setting. Fixed (L, p); X a product measure on pairs (probability p1 A[label, label]). D = OR_t [T_t subset of X] monotone
DNF with S terms of width <= w (edges per term), delta = Pr[D = 0] > 0. For U a nonempty edge set and a family F of edge
sets put mu_U(F) = sum_{T in F, T contains U} Pr[T - U subset of X] (link mass of U).
Collapsing procedure. Put C = 4 log(4 w S / delta) and theta_s = (2^w C)^(w - s + 1) for s = w, w-1, ..., 1. For
s = w down to 1: for every U with |U| = s and mu_U(F) >= theta_s, replace all terms containing U by the single term U
(the group g_U = terms containing U, original terms below it, with E_g contained in [U subset of X]). The final family F_f
is a DNF D_f >= D (pointwise), and the groups g (one per final term) partition the original terms; D = OR_g E_g.
Lemma SPG. (a) After the procedure every nonempty U has mu_U(F_f) < theta_1 = (2^(w+2) log(4 w S / delta))^w.
(b) Pr[D_f = 0] >= Pr[D = 0] - delta / 4.
(c) Lambda = sum_g Pr[E_g] <= lambda(D_f) <= 2 (log(1/delta) + 1)(1 + 2^w theta_1).
Hence, with R288: disc <= C_max (2 (ell + 1)(1 + 2^w theta_1)) / (Delta n_H), C_max the largest orbital creation
constant of the final (nested) groups. [Auditor, run 76: GAP in this consequence (second AI audit: OPEN GAP): the collapsed grouping depends on (L, p) through mu_U and delta, while R288 needs one decomposition for all labels and all p; (a), (b), (c) at fixed (L, p): no gap found. See 'Auditor revision (run 76)', item 1.] For constant width w, S = poly(n) and delta >= 1/n: Lambda = O(ell (log n)^w).
Proof. (a) When level s is processed every U with |U| = s and mu_U >= theta_s is collapsed, after which mu_U = 1 < theta_s
(the only term containing U is U itself; later collapses at smaller levels only remove terms); theta_s is decreasing in s,
so mu_U < theta_{|U|} <= theta_1 at the end. (b) D_f = 1 and D = 0 forces, for some collapsed U, [U subset of X] and no
term of the link of U present. At the moment U is collapsed, its link family F_U' = {T - U} has, for nonempty W in a link
set, link mass mu_{U union W} < theta_{s+1} (larger cores already processed), so Janson's Delta for F_U' is at most
mu_U 2^w theta_{s+1}, and Pr[no link set | U] <= exp(-mu_U^2 / (2 (mu_U + mu_U 2^w theta_{s+1}))) <= exp(-theta_s / (2^(w+2) theta_{s+1}))
= exp(-C/4) = delta/(4 w S) (the link events are principal up-sets on pairs outside U, independent of [U subset of X]).
Summing over at most S collapsed cores per level and w levels gives at most delta/4. (c) Term-level Janson for D_f:
Delta_f <= sum_t Pr[T_t] sum_{nonempty W subset of T_t} mu_W(F_f) <= lambda_f 2^w theta_1; Pr[D_f = 0] >= 3 delta/4 by (b)
and Pr[D_f = 0] <= exp(-lambda_f^2 / (2 (lambda_f + Delta_f))), so lambda_f <= 2 log(4/(3 delta)) (1 + 2^w theta_1);
Lambda <= lambda_f since E_g is contained in the principal event of its final term. []
Bearing: direct but lossy. The DNF case of (H2) on VTW is reduced to: (i) orbital constants of the final nested groups
(collapsed cores; SFV' of the auditor for one level), and (ii) a (log n)^w loss in Lambda against the B-target
polyloglog / n. For constant clique size k (w <= C(k,2)) this is a polylog n loss, too large for log2 n - o(log log n)
NOT gates unless the loss can be reduced; the source is the geometric threshold ladder theta_s / theta_{s+1} = 2^w C, needed
because a link is only certified saturated through Janson with the next-level link masses.
Relation to the literature: the procedure is the 'core collapsing' of sunflower / spread arguments (Erdos-Rado; ALWZ; Rao;
Frankston-Kahn-Narayanan-Park); the new point is only its use with Janson to bound the group mass by log(1/Pr[D = 0]).

## Auditor revision (2026-12-06, second AI audit, run 75, addendum: Section 79 and the twin-transfer test)
Scope: Section 79 (round 1220, Lemma DEC, R292), which arrived during the run, and a test of the conclusion of Theorem
CT63 / the bearing of Section 71. Original text unchanged. Scripts: audits/scripts/audit_vtw_twin_transfer.py,
audits/scripts/audit_r1220_dec.py. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 75 (addendum).
7. Auditor Proposition TT (twin transfer): the host-domination target fails on VTW blow-ups with large blobs
   (second AI audit: ERROR in the bearing of Section 71; the conclusion of Theorem CT63 is false for B >> polyloglog).
   Let H be the host (N labels, degree d_H), r = max over distinct labels h, h' of |N(h) cap N(h')| / d_H, and assume
   r < 1 (C_17 of Section 61: r = 9/12; H_61: r = 42/50). Fix an interval [a, a'] inside [p0, p1] with (a'/a)^2 r < 1,
   theta = (a^2 + a'^2 r) d_H B / 2, two vertices u, v, and the monotone function
     f(X) = OR over u' of ( x_(u'v) AND [codeg_X(u, u') >= theta] )      (size polynomial in m).
   Claim: if B >= C(H, a, a') log m then E f(X + e) - E f(X) >= ((a' - a)/Delta) (B / C(m, 2)) (1 - o(1)), that is
     Delta n_H disc >= (a' - a) (d_H / N) B (1 - o(1)).
   Proof. For p in [a, a']: codeg(u, u') is Bin(d_H B, p^2) for a twin u' of u (mean >= a^2 d_H B) and Bin(c B, p^2)
   with c <= r d_H for u' in another blob (mean <= a'^2 r d_H B); by Chernoff and a union bound over m vertices, with
   probability 1 - o(1) the certified u' are exactly the vertices of the blob of u (including u). If (u, v) is of
   planted type (probability n_pl / C(m, 2)), there is no edge between the two blobs, so f(X) = 0, and for each of the
   B pairs e = (u', v), u' in the blob of u (all of planted type), f(X + e) = 1. The planted pair is uniform among the
   n_pl pairs of planted type, and f is monotone, so the other values of p contribute >= 0. QED.
   Simulation (C_17({1,2,3,4,5,8}), the k = 7 host of Section 61; p uniform on [0.4, 0.6]; exact lower bound for the
   discrepancy given X; theta = 0.20 d_H B): C(m, 2) * disc >= 3.36 (B = 30, 960 samples), 2.9 to 5.4 over the
   thresholds (B = 60, 480 samples), 28.6 (B = 120, 240 samples); the tests of Sections 62 and 71 have n * disc <= 0.72,
   decreasing in m. The asymptotic value is ((a' - a)/Delta) B, about 0.35 B for this host.
   Consequences. (i) The planted-direction influence of f exceeds the average host influence 1/(Delta n_H) by a factor
   of order B, so (*) and the B-target with C = polyloglog(n) fail on VTW unless B = O(polyloglog(n)). With
   |H| <= k^O(1) and k = Theta(log m) (hypothesis (H1) of CT63, Section 61) the blob size is m / polylog(m): the
   conclusion of CT63 is false there, so (H2) (or the unverified transfer of R268 / R269, item 6) fails for f. CT63
   is vacuous in that regime. (ii) The bearing of Section 71, 'inferable pair types do not help monotone local tests
   on VTW', is false: the tests of r1212 keep the literal x_(vu) on the pair whose type is certified; f puts the
   literal on a certified TWIN of u, so that the planted pair itself completes the certificate, and host pairs
   cannot (there is none between the two blobs). (iii) The mechanism is the monotone certifiability of twins (largest
   codegree, the 'twin obstruction' lemma of Section 61); it does not use the choice of host beyond r < 1, and it
   persists for any witness in which planted pairs come in classes of B mutually certifiable copies. The only regime
   not excluded is B = O(polyloglog), that is |H| >= m / polyloglog(m) with clique number of the order wanted for k;
   the cyclotomic hosts have w about 2 sqrt(|H|) and do not fit k = Theta(log m) there. Not analysed further (this is
   an audit finding, not a new line of research).
8. Lemma DEC (R292). (a): no gap found in the derivation from the quoted inequality (Riordan-Warnke; the source was
   not read; the inequality in the quoted form, with Delta over ordered pairs sharing a coordinate, and the
   consequence Lambda <= 2 l + sqrt(2 l Delta), passed 4000 random brute-force tests, audit_r1220_dec.py). (b): OK.
   (c): GAP (second AI audit: OPEN GAP). VGRP is not a statement 'pointwise in (L, p)': C_g(H) is a ratio of
   LABEL-AVERAGED creation rates, and the bound is on the integral of d Lambda / dp. In p the restriction to
   {delta >= delta0} is harmless (delta is decreasing in p, so for fixed L the set is an interval [p0, p*(L)] and the
   integral of d Lambda_L / dp over it is at most Lambda_L(p*(L)) <= 2 l0 + sqrt(2 l0 Delta_grp)). In L it is not: the
   indicator of {delta(L, p) >= delta0} is a function of the label weight w(L) = delta(L, p), and the planted / host
   ratio of creation rates averaged over the labellings with delta >= delta0 is not bounded by C_g(H); this is the
   label-weight problem of R289 / R290 again. What is proved is (c) with max_g C_g(H) replaced by
   C^(delta0) = sup over p and g of the ratio of the label-averages restricted to {L : delta(L, p) >= delta0}. In
   addition the constant 1.2564 quoted from R291 is subject to item 1 (and is in pivotal form).
   The example f of item 7 is consistent with DEC only because its groups have unbounded C_g(H): group constants are
   bounded for sunflower groups of small patterns, not for groups containing codegree thresholds.

## 81. Round 1222: single-threshold collapsing (computation); consequence of auditor Proposition TT (F170) and the small-blob regime
Computation (experiments/s41/r1222_single_threshold.py, r1222_out.txt; H_97 blow-up, B = 2, m = 194; random triangle /
K4 DNFs on vertex pools of size 20-60, 200-1500 terms; collapse with ONE threshold theta in {1, 4}; Monte Carlo with
N = 20000, so ell is truncated at log N = 9.903 when Pr[D = 0] = 0 is observed, and the ratios are then upper bounds):
Lambda / ell <= 5.05 in all 14 runs (unsaturated runs: 1.06-1.25); lambda_C / ell (core mass) <= 7.84; collapsing with
theta = 1 lowered Lambda in the dense runs (pool 25, p1 = 0.5: 50.0 -> 37.7; K4 pool 20, p1 = 0.6: 28.0 -> 15.9) while the
core mass rose (77.6, 46.2). No (log n)^w growth is visible at this size; the single threshold suffices numerically.
This is calibration for R293, not a proof that the ladder can be removed.
Consequence of the audit (run 75 addendum, auditor Proposition TT, twin transfer). The monotone function
f = OR_{u'} (x_{u'v} AND [codeg(u, u') >= theta]) certifies the twins of u (same blob) and lets the planted pair complete
the certificate; on VTW with blob size B it has Delta n_H disc >= (a' - a)(d_H / N) B (1 - o(1)). So the B-target with a
polyloglog constant fails on VTW unless B = O(polyloglog n), and Theorem CT63 is vacuous for the selected cyclotomic hosts
(|H| = polylog m forces B = m / polylog m). This refutes the VTW route of items 63-64 in the large-blob regime (F170);
the DNF results R288-R293 remain valid as statements but no longer feed a candidate witness there.
Remaining regime and the natural host. B = O(polyloglog) requires a vertex-transitive host on m / polyloglog(m) vertices
with clique number of order k = Theta(log m). Random Cayley graphs on Z_N have clique number O(log N) (Green 2005), indeed
(2 + o(1)) log2 N with high probability (Green-Morris 2015), so the small-blob witness SBW: host = uniform random Cayley
graph Cay(Z_N, A), A symmetric random, B = O(1) blobs, random blob labels, planted pair between non-adjacent blobs, is the
only VTW-type candidate left. Differences: the orbitals of Cay(Z_N, A) are the single differences +-s (about N/2 of each
type) [Auditor, run 76: MINOR: about N/2 types, N pairs of each], so the orbital constants C_P are averages over random differences and should be 1 + O(N^(-1/2)) by concentration,
the twin obstruction costs a factor B = O(1), and the host is no longer explicit (random A; a fixed A is chosen once).
Conjecture C1222 (OPEN_PROBLEMS): on SBW with B = O(1) and k = (2 - eps) log2 N, every monotone circuit of size
2^(polylog) has discrepancy <= polyloglog(n) / n (the B-target), equivalently (H2) of CT63 with a random Cayley host.
Bearing: direct (negative for VTW with large blobs; redirects item 64 to the small-blob random Cayley regime).

## 82. Round 1223: the small-blob witness on random Cayley hosts fails (computation; F171)
Computations (experiments/s41/r1223_random_cayley.py, r1223_out.txt; r1223b_saturated_class.py, r1223b_out.txt; random
symmetric A of density 1/2 on Z_N, exact clique numbers by bitset branch and bound; omega(H) = 1 + omega(N(0)); the
planted pair (0, s) creates a clique of size omega(H) + 1 iff omega(N(0) cap N(s)) >= omega(H) - 1).
(1) Saturation fails for uniform planting. Fraction of non-edge differences that are saturated: 0.120, 0.000 (N = 101),
0.000, 0.286 (151), 0.113, 0.196 (211), 0.012, 0.012 (307), 0.011, 0.011 (401). Typically omega(N(0) cap N(s)) is
omega(H) - 2 or less, as for G(n, 1/2) (the common neighbourhood has about N/4 vertices, clique number about
2 log2(N/4) = 2 log2 N - 4). Over 24 hosts with N = 211-449 (r1223b) the saturated class has 0 to 37 differences and is
empty for 4 of them.
(2) Restricting the planted pair to the saturated class elevates rooted counts. Ratios of the rooted counts at saturated
differences to the edge-difference average: codegree 0.862-1.305, edges inside the common neighbourhood (K4 - e)
0.764-1.732; of the 20 hosts with a nonempty saturated class, 18 have a saturated difference with K4 - e ratio above 1
and 8 have all of them above 1 (selection effect: being saturated means a large clique in the common neighbourhood,
which correlates with more edges there). Correction (same round): this is a constant-factor elevation for r = 2 only;
growth with r of the K_r count in the common neighbourhood is the heuristic behind the conclusion below and was NOT
measured. A constant elevation alone would be tolerated by a polyloglog B-target constant.
Orbital constants for uniform planting are 0.958-1.261 for K4 - e and 0.983-1.195 for the codegree (r1223), but uniform
planting is not a valid witness by (1).
Conclusion. On random Cayley hosts saturation (the planted pair completes a K_k) and non-elevation (planted rooted counts
not above host counts) conflict: saturated differences are a thin, selected class whose rooted clique counts are
elevated, and a monotone count of K_r in the common neighbourhood of the pair grows with r on that class by construction.
The cyclotomic hosts avoided this conflict only through symmetry (all non-edge differences equivalent), and they are
excluded by the twin obstruction at large blob size (F170). Solid: uniform planting on random Cayley hosts is not a witness (F171). Not established: that the saturated-class
variant fails; this needs the K_r growth (r >= 3) to be measured or proved.
Bearing: direct, negative for uniform planting; (H1)+(H2) of CT63 cannot be met by cyclotomic hosts with large blobs
(F170) nor by random Cayley hosts with uniform planting (F171); the saturated-class variant remains open.

## 83. Round 1224: elevation grows with r on the saturated class (computation); the blob trade-off (Lemma BT, R294); closing item 64
Computation (experiments/s41/r1224_kr_elevation.py, r1224_out.txt; 20 random Cayley hosts on Z_N, N = 211-401, density
1/2; counts of K_r, r = 2, 3, 4, inside N(0) cap N(s); ratio to the mean over edge differences). Geometric mean over the
16 hosts with a nonempty saturated class of the mean saturated ratio: K2 1.082, K3 1.128, K4 1.194; uniform non-edge
ratios: K2 1.026, K3 1.023, K4 1.008. Largest single-host saturated ratio: K4 2.030 (N = 251). So the elevation of the
saturated class grows with r (about 4-6% per level here), while uniform planting is flat. For constant r this costs only a
constant, so it does not by itself refute the saturated variant; the decisive obstruction is Lemma BT below.
Lemma BT (blob trade-off). Let X be the p-blow-up of a K_k-free host H with blob size B, e a planted pair between
non-adjacent blobs h, h', and N_k(H, e) the number of k-cliques of H + hh' containing hh'. Then
    Pr[X + e contains K_k] <= N_k(H, e) B^(k-2) p^(C(k,2) - 1).
Proof. Blobs are independent sets and X is a subgraph of the blow-up of H, so X is K_k-free and every K_k of X + e
contains e and is transversal to k blobs forming a K_k of H + hh' through hh'; for each such blob set there are B^(k-2)
choices of the other vertices, each present with probability p^(C(k,2) - 1); first moment. []
Corollary. If the witness needs Pr[X + e contains K_k] >= c, then B^(k-2) N_k(H, e) >= c p^(-(C(k,2) - 1)), i.e.
B >= (c / N_k(H, e))^(1/(k-2)) p^(-(k+1)/2). Together with auditor Proposition TT (B = O(polyloglog n), F170): every
planted non-edge of H must lie in at least c p^(-(C(k,2)-1)) / polyloglog(n)^(k-2) k-cliques of H + hh', while every edge
of H lies in none (K_k-freeness). For k = Theta(log n) and constant p this is p^(-Theta(k^2)) = n^(Theta(log n)) cliques
through each planted pair: in random-like hosts (random Cayley, G(n, p)) the planted pair lies in O(1) such cliques
(F171, r1223), and in the cyclotomic hosts |H| = polylog forces B large (F170). So no p-blow-up witness with a single
planted pair satisfies both clique survival and the twin bound unless its host has superpolynomially many k-cliques
through every non-edge and none through any edge: an extreme rooted elevation of K_(k-2) counts.
Bearing: direct, negative: single-planted-pair blow-up witnesses are excluded in the regime of milestone B (k = Theta(log n),
constant p, B = O(polyloglog)); the planted object must be a whole clique (many pairs), as in the Razborov / Rossman
planted-clique distributions. [Auditor, run 76: overstated on both sides. (i) BT + TT as proved do not exclude all hosts: the Turan host T(N, k-1) meets the BT requirement with B = 1; it fails only by a twin argument on its parts. (ii) A planted object with many new pairs is excluded at the milestone-B scale by the edge count (auditor Lemma EW). See 'Auditor revision (run 76)', items 2 and 3.]
Closing summary of item 64 (rounds 1215-1224). Results: R287 (VLAM), R288 (VGRP), R289 (JHV), R290 (LW, (b) repaired by
audit 75), R291 (SFV, (b) false; auditor SFV'), R292 (DEC, (c) open gap), R293 (SPG), R294 (BT). Failed: F168 (square-order
hosts), F169 (group-level Janson), F170 (VTW with large blobs, auditor Proposition TT), F171 (random Cayley hosts, uniform
planting). Audits 73-75. Conclusion: the single-pair witness route to the B-target is closed by BT + TT; the DNF lemmas
R288-R293 are statements about grouped creation counts on product measures with orbital structure and transfer to any
witness with that structure.

## 84. Round 1225 (item 65): the planted-clique slice target (Lemma SLC, R295), the edge-count obstruction at fixed density, Conjecture C1225
Literature (web search): Fischer (1974): every polynomial-size circuit can be converted to one with about log2 n negations,
so log2 n is the P vs NP threshold; Amano-Maruoka (SICOMP 2005): superpolynomial size for CLIQUE detection with at most
(1/6) log log m negations, and a reduction of negation-limited size to the maximum monotone complexity of a class of
monotone functions; Blais-Canonne-Oliveira-Servedio-Tan (RANDOM 2015): structural extension of Markov's theorem (a
function computed with t negations is h(m_1, ..., m_T) with T = O(2^t) monotone m_i). Rossman: average-case monotone
lower bounds for k-clique on G(n, p) (planted-clique distributions).
Setting. mu_X and mu_Y two distributions on graphs; f a Boolean function with f = 0 w.p. >= 1 - eta under mu_X and
f = 1 w.p. >= 1 - eta under mu_Y. Markov / BCOST: if f has alternation number at most T, there are monotone functions
m_1 >= m_2 >= ... >= m_T (pointwise) with f(x) = J(x) mod 2 (or its complement), J(x) = max{i : m_i(x) = 1} (0 if none).
Lemma SLC (slice lemma, total-variation form). sum_i |E_Y m_i - E_X m_i| >= 1 - 2 eta; hence some slice has
|E_Y m_i - E_X m_i| >= (1 - 2 eta) / T. No coupling of X and Y is needed.
Proof. Pr[J >= i] = E m_i, so the law of J is determined by (E m_i)_i and
TV(law J(X), law J(Y)) <= sum_i |Pr_Y[J >= i] - Pr_X[J >= i]| (write Pr[J = i] as a difference of consecutive tails;
the telescoping gives the bound with a factor 1 that is absorbed since each tail appears in two point masses: precisely
TV = (1/2) sum_i |Delta_i - Delta_(i+1)| <= sum_i |Delta_i|, Delta_i = Pr_Y[J >= i] - Pr_X[J >= i]). f is a function of J,
so TV(law J(X), law J(Y)) >= |Pr_Y[f = 1] - Pr_X[f = 1]| >= 1 - 2 eta. []
Conditional theorem (form). With a circuit of size s and t negations computing CLIQUE_k: T <= 2^(t+1) (Markov), and under
the hypothesis (S) 'each m_i is computed by a monotone circuit of size s_i <= poly(s) 2^(O(t))' (the Amano-Maruoka
reduction gives a statement of this kind; the exact form must be read from the paper, not fetched here), Lemma SLC shows:
if every monotone circuit of size poly(n) 2^(O(t)) has advantage < (1 - 2 eta) 2^(-t-1) between mu_X and mu_Y, then
CLIQUE_k needs superpolynomial size with t negations. For t = log2 n - o(log log n) the per-slice target is
advantage <= (log n)^(o(1)) / n (the B-target scale). [Auditor, run 76: ERROR of scale (second AI audit). Here n is the number of VERTICES, but Fischer's threshold and milestone B are in the number of variables N = C(n, 2) (the convention n = C(m, 2) of Sections 4 to 83): t = log2 N - o(log log N) gives the per-slice target (log n)^(o(1)) / n^2, and the B-target scale is polyloglog / N. With the target as written, the conditional theorem is about t = (1/2) log2 N negations only. At the correct scale C1225 is false (edge-count thresholds; auditor Lemma EW). See 'Auditor revision (run 76)', item 3.]
Proposition EC (edge-count obstruction at fixed density). For mu_X = G(n, p) and mu_Y = G(n, p) + planted K_k with fixed
p, the monotone threshold [e(x) >= C(n,2) p + c] has advantage Theta(min(1, k^2 / n)) (the planted clique adds
(1 - p) C(k,2) edges in mean; the edge count has standard deviation Theta(n)), so for k = Theta(log n) the per-slice
target fails by a factor Theta(log^2 n / (log n)^(o(1))). The density mixture used throughout the project (p uniform on
[p0, p0 + Delta] for both distributions) reduces the edge-count advantage to O(k^2 / (Delta n^2)), and every subgraph
count of fixed size agrees at first order between the mixture and the planted law (each added edge contributes its
rooted count), so the first nonvanishing differences are second order (pairs of planted edges sharing a vertex).
Conjecture C1225 (planted-clique slice target). With p ~ Unif[p0, p0 + Delta], mu_X = G(n, p), mu_Y = G(n, p) + K_k on a
uniform k-set, k = Theta(log n) with k > 2 log_(1/(p0 + Delta)) n so that G(n, p0 + Delta) is K_k-free w.h.p.
(correction in the same round: an earlier draft wrote k = (2 - eps) log_(1/p0) n, which is below the clique number): every
monotone circuit of size 2^(polylog n) has advantage at most (log n)^(o(1)) / n.
Relation to the pair B-target. Adding the C(k,2) planted edges one at a time (hybrids), advantage <= C(k,2) max_e disc_e,
so the pair-level B-target polyloglog / n gives only k^2 polyloglog / n = polylog / n here: C1225 needs cancellation
across the planted edges or a pair target of order (log n)^(o(1)) / (k^2 n). This quantifies what a planted-clique witness
must add to the pair results.
Bearing: direct (the slice reduction for planted cliques in total-variation form, the necessity of the density mixture,
and the exact per-slice target scale).

## 85. Round 1226 (item 65): natural statistics under the mixture (computation), the hybrid slack (Lemma HYB, R296), and the size class of C1225 (correction)
Computation (experiments/s41/r1226_mixture_stats.py, r1226_out.txt; p0 = 0.5, Delta = 0.1, p = 0.55, k = ceil(2 log n /
log(1/0.6)) + 2; paired coupling for the planted shift E[Delta S], coupled finite difference for mu'(p); advantage of the
best threshold test estimated as E[Delta S] / (Delta mu'(p)), the equivalent density shift divided by Delta, valid when the
per-p fluctuations of S are smooth). n * advantage:
  n = 400 (k = 26): edges 7.233, sum deg^2 7.353, triangles 7.562, max degree 26.86, #(deg >= theta) 16.22;
  n = 800 (k = 29): 4.542, 4.567, 4.625, 12.69, 6.455;
  n = 1600 (k = 31, 12 samples only): 2.647, 2.642, 2.649, 0.8696, 3.863.
The global counts agree to first order (equal n * advantage; the planted clique acts as a density shift of
C(k,2)(1 - p)/C(n,2), so the prediction is n * advantage = 2 C(k,2)(1 - p)/(Delta (n - 1)): 7.33 at n = 400 against the
measured 7.23; correction in the same round: an earlier draft wrote k^2 / (2 Delta n)), and decrease like k^2 / n; the degree-tail statistics are larger at small n
but also decrease (the max-degree value at n = 1600 rests on 12 samples). No natural statistic approaches the per-slice
scale (log n)^(o(1)) / n; all are O(k^2 / n) times that scale.
Lemma HYB (hybrid decomposition and slack). Order the planted pairs e_1, ..., e_K (K = C(k,2), uniformly random order),
H_j = X + e_1 + ... + e_j. For monotone m: E m(Y) - E m(X) = sum_j E[piv_j], piv_j = 1[m(H_j + e_(j+1)) = 1 > m(H_j)]
(telescoping; each step adds one pair). Under the mixture the average pair influence in G(n, p) integrates to
(1/Delta) int sum_e Inf_e dp / C(n,2) <= 1/(Delta C(n,2)). Hence if E[piv_j] <= C_n / (Delta C(n,2)) for all j (planted-edge
influence at most C_n times the average), then advantage <= C(k,2) C_n / (Delta C(n,2)) ~ C_n k^2 / (Delta n^2), and the
per-slice target (log n)^(o(1)) / n holds as soon as C_n <= Delta n (log n)^(o(1)) / k^2. []
So on the planted-clique witness the elevation of planted-edge influences may be as large as Delta n / k^2 (polynomial in
n), whereas the single-pair witnesses of items 60-64 needed elevation at most polyloglog: the planted-clique target is
weaker by a factor about n / polylog. [Auditor, run 76: ERROR, artefact of the vertex / variable confusion: at the milestone-B scale (log n)^(o(1)) / C(n, 2) the hypothesis needed is C_n <= Delta (log n)^(o(1)) / C(k, 2) < 1, which the edge count violates (its C_n is 1 - p). No slack; see 'Auditor revision (run 76)', item 3.] (The comparison is between the hybrid measures H_j and G(n, p); a planted edge that
closes many partial cliques may be strongly elevated, which is exactly what CLIQUE-like circuits exploit.)
Correction to C1225 (size class). C1225 as written ('size 2^polylog') is FALSE: the monotone circuit for CLIQUE_k has size
O(n^k k^2) = 2^(O(log^2 n)) and advantage 1 - o(1). The per-slice target only needs monotone circuits of size
n^(O(1)) 2^(O(t)) = n^(O(1)) for t <= log2 n, so C1225 is restated with size n^(O(1)) (equivalently n^c for every fixed c,
with constants allowed to depend on c).
Bearing: direct (the planted-clique target has polynomial slack in the elevation of planted-edge influences; the natural
statistics are far below the target; the size class is polynomial).

## 86. Round 1227 (item 65): planted-edge elevation of local monotone statistics (computation); position of C1225 in the literature
Literature (web search). Rossman (FOCS 2010 / SICOMP 2014): the average-case complexity of k-CLIQUE on monotone circuits is
n^(k/4 + O(1)) (constant k, threshold density, constant success probability). Rossman, Correlation bounds against
monotone NC1 (CCC 2015): the average-case k-CYCLE problem is 1/2 + 1/poly(n) hard for monotone formulas (mNC1). C1225
asks for much more on the circuit side: advantage <= (log n)^(o(1))/n against monotone CIRCUITS of polynomial size, for a
planted K_k with k = Theta(log n) in dense G(n, p) under a density mixture. Known correlation bounds at inverse-polynomial
advantage are for formulas (mNC1); for circuits only constant-advantage average-case bounds are known. C1225 is therefore
a correlation-bound statement beyond the current literature (consistent with milestone B being open).
Computation (experiments/s41/r1227_local_elevation.py, r1227_out.txt; p0 = 0.5, Delta = 0.1, p = 0.55; C_n = shift per
planted edge / shift per average edge, equivalent-density-shift approximation; n = 400, 800, 1600 with 60, 30, 10 samples):
  edges 0.452, 0.454, 0.452 (= 1 - p, exact first order); max rooted triangles 1.377, 1.524, 0.842; max codegree 1.984,
  1.749, 0.000 (n = 1600: no change in 10 samples); max degree-of-degree 0.654, 0.586, 0.349; max two-level
  (neighbours with many common neighbours) 1.140, 1.464, 1.293.
  Slack Delta n / k^2 at these sizes: 0.059, 0.095, 0.166 (below 1).
Reading. Local monotone statistics have planted-edge elevation C_n = O(1) (0.35-1.98 here), not growing with n, while
the slack allowed by Lemma HYB grows like Delta n / log^2 n; but at n <= 1600 the slack is below 1, so the target is not
testable numerically at accessible sizes (it needs n of order k^2 / Delta, i.e. n >= 10^4 for these k). No statistic
found exploits the planted clique beyond a constant factor per planted edge; what a proof must exclude is a polynomial-size
circuit whose planted-edge pivotal probability grows polynomially, which requires detecting the clique structure itself
(non-local, Rossman-type lower bound at advantage 1/n).
Bearing: direct calibration for C1225 (no counterexample among local statistics; the open core is a correlation bound for
polynomial-size monotone circuits at advantage n^(-1) (log n)^(o(1))).

## Auditor revision (2026-12-06, second AI audit, run 76: Sections 80 to 85, rounds 1221 to 1226)
Scope: Sections 80 to 85 (R293 SPG, F169 to F171, R294 BT, R295 SLC, Proposition EC, C1225, R296 HYB). Original text
unchanged except for five bracketed annotations. Computations of Sections 81 to 83 and 85 were NOT rerun (r1226 numbers
checked against an exact computation for the edge count only). Script: audits/scripts/audit_r1225_r1226_slice_scale.py.
Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 76.
1. Lemma SPG (R293). (a), (b), (c) at fixed (L, p): no gap found, with two clarifications of the proof of (b):
   (i) the union bound is over ALL collapse steps (a core collapsed at level s may be absorbed later, and the links of
   a later core contain earlier cores, whose presence does not give D = 1): with F^(j) the family after j collapses,
   {D^(j) = 1, D^(j-1) = 0} is contained in {U_j in X, no link set of F^(j-1) at U_j in X}, and the events telescope;
   (ii) each collapse removes at least two terms and adds one (mu_U >= theta_s > 1 needs two terms, or U itself is a
   term and then nothing changes), so there are at most S - 1 collapses in total; level w is never collapsed.
   The consequence 'Hence, with R288: disc <= ...' has a GAP (second AI audit: OPEN GAP). The procedure is run on the
   product measure given (L, p): mu_U, delta, hence the set of collapsed cores and the groups, depend on L and on p.
   R288 (VGRP) is a statement about ONE decomposition D = OR_g E_g, label-averaged creation rates and the integral of
   d Lambda / dp; a decomposition that changes with L has no orbital constants C_g(H), and one that changes with p has no
   Russo identity for the group count. This is the gap of R292 (c) (run 75, item 8) in a stronger form. A
   label-independent variant (collapse with respect to the dominating measure 'every pair present with probability p1')
   gives a fixed grouping, but then (c) bounds Lambda by log(1/delta^+), delta^+ = Pr[D = 0] under the dominating
   measure, which is not controlled by delta. What is proved: for each fixed (L, p), a grouping of D with
   Lambda_(L,p) <= 2 (ell + 1)(1 + 2^w theta_1). What is missing: a single grouping valid for most L and all p in the
   window, or a version of R288 for (L, p)-dependent groupings.
2. Lemma BT (R294): no gap found (first moment; with random blob labels read B = m / |H| and p = p1; the product of
   k - 2 blob sizes has mean at most B^(k-2) by negative correlation). Exponent (C(k,2) - 1)/(k - 2) = (k + 1)/2: OK.
   The bearing 'single-planted-pair blow-up witnesses are excluded' is not proved in that generality (MINOR,
   overstatement): the Turan graph H = T(N, k - 1) is K_k-free, no edge lies in a K_k, and every non-edge hh' inside a
   part lies in (N/(k-1))^(k-2) k-cliques of H + hh', so the BT requirement B^(k-2) N_k >= c p^(-(k-2)(k+1)/2) holds
   with B = 1 as soon as N/(k-1) >= c' p^(-(k+1)/2), that is k <= 2 log_(1/p) N - O(log log N). That host is excluded
   only by the twin argument applied to its parts (vertices of one part are mutually certifiable twins: blobs of size
   N/(k-1) in disguise), which is Proposition TT for a coarser twin structure and is not covered by 'B = O(polyloglog)'.
   Correct summary: BT + TT exclude random-like hosts and polylog-size hosts; a general exclusion needs TT stated for
   classes of near-twins (codegree-certifiable classes) rather than for blobs.
3. Sections 84 and 85: scale ERROR (second AI audit: ERROR), and C1225 is false at the scale milestone B needs.
   (i) Convention. From Section 4 to Section 83, n = C(m, 2) is the number of pair variables (m vertices), milestone B
   is 'log2 n - o(log log n) NOT gates' in that n (Fischer's threshold is log2 of the number of inputs), and the
   B-target is polyloglog(n)/n in that n. Sections 84 and 85 write G(n, p) with n VERTICES and keep 't = log2 n -
   o(log log n)' and the target '(log n)^(o(1)) / n'. In the number of variables N = C(n, 2) these are
   t = (1/2) log2 N + O(1) and a target of about N^(-1/2). So Lemma SLC + (S) + C1225 as written would give a
   superpolynomial bound with about HALF of Fischer's number of negations, not milestone B, and the entry of
   OPEN_PROBLEMS 'With R295 and hypothesis (S) it implies milestone B' is not correct.
   (ii) Auditor Lemma EW (edge-weight obstruction; no coupling, no computation). For any two laws mu_X, mu_Y on
   graphs with N pair variables, the monotone thresholds Th_theta = [e(x) >= theta], theta = 1, ..., N, satisfy
       sum_theta (E_Y Th_theta - E_X Th_theta) = E e(Y) - E e(X),   so   max_theta advantage >= (E e(Y) - E e(X)) / N.
   Proof: sum_theta 1[e >= theta] = e. [] Thresholds have polynomial-size monotone circuits. Hence a witness pair
   meets a per-slice target tau / N only if E e(Y) - E e(X) <= tau; for milestone B, tau = (log N)^(o(1)).
   (iii) For the planted-clique mixture E e(Y) - E e(X) = C(k, 2)(1 - E p) = Theta(log^2 n) for k = Theta(log n), so at
   the scale of milestone B the edge-count threshold alone beats the target by a factor Theta(log^2 n / (log n)^(o(1))),
   and under the mixture by a further 1/Delta: exact values N * advantage = 987 (n = 100, k = 21), 1153 (n = 200,
   k = 23), 1468 (n = 400, k = 26) at theta = 0.55 N, equal to C(k,2)(1 - p)/Delta up to 5 percent (script, mode ec; the
   last agrees with the 7.23 to 7.33 of r1226 after multiplying by (n - 1)/2). In negations: the planted-clique mixture
   with Lemma SLC can only serve t <= log2 N - 2 log2 k + O(1), a deficit of 2 log2 log n, outside milestone B
   (deficit o(log log n)); this is the precision requirement of Lemma SCALE (Section 4) and of Theorem BAND (R262) again.
   (iv) Lemma HYB (R296): the identity and the bound advantage <= C(k,2) C_n/(Delta C(n,2)) are correct. The
   conclusion 'polynomial slack' is the artefact of (i). At the milestone-B scale HYB needs C_n <= Delta
   (log n)^(o(1)) / C(k, 2) < 1, i.e. planted-edge influences BELOW the average by a factor k^2, false for the edge count
   (every hybrid step of a monotone function is >= 0; there is no cancellation across planted edges). The paragraph
   'Relation to the pair B-target' of Section 84 (pair target (log n)^(o(1))/(k^2 n) needed) is the correct reading,
   and Lemma EW shows it cannot hold.
   (v) Lemma SLC (R295) itself: no gap found (20000 random instances, script mode slc; in fact Pr_Y[f = 1] -
   Pr_X[f = 1] = sum_i (-1)^(i+1) (E_Y m_i - E_X m_i) directly). Proposition EC: correct in vertex notation
   (mixture advantage <= C(k,2)/(Delta (C(n,2) + 1)), exact, since the p-integral of a binomial point mass over [0, 1]
   is 1/(N + 1)); only its comparison with the target is affected by (i). Hypothesis (S) remains a hypothesis.
   (vi) Consequence for the choice of witness: by BT (with item 2) a single planted pair fails on blow-ups, and by EW
   a planted object adding more than (log n)^(o(1)) pairs in mean fails at the edge count. What is left for the slice
   route at milestone-B scale: Y = X plus (log n)^(o(1)) pairs in mean (for instance completing a nearly complete
   k-set already present in X, which is a different X), or laws with E e(Y) = E e(X) that are not of the form
   Y >= X. Not analysed further (audit finding).


## 87. Round 1228 (item 65): monotone DNFs on the planted-clique witness: the missing-set inequality and peeling (Lemma DPC, R297)
Setting. X ~ G(n, p) (fixed p, then integrate over the mixture), K a uniform k-set independent of X, Y = X + E(K).
D = OR_t [T_t subset of X], terms T_t edge sets of size <= w. For an edge set F let v(F) = |V(F)| and
q(F) = Pr[V(F) subset of K] = (k)_v(F) / (n)_v(F) <= (k/n)^v(F). For a term t and a nonempty F subset of T_t put
r_t(F) = Pr[T_t - F subset of X, D(X) = 0], and N_e = #{t : e in T_t, T_t - e subset of X}.
Lemma DPC. (a) (missing-set inequality) E D(Y) - E D(X) <= sum_t sum_{nonempty F subset of T_t} q(F) r_t(F).
(b) (singletons) sum_t sum_{e in T_t} q({e}) r_t({e}) <= q_2 M(p) dE_p D/dp, where q_2 = k(k-1)/(n(n-1)) and
    M(p) = max_e E[N_e | N_e >= 1, D(X) = 0] (multiplicity of near-complete terms through a pair, given D = 0); under the
    mixture the singleton part integrates to at most q_2 M / Delta = k(k-1) M / (Delta n(n-1)).
(c) (peeling) For |F| >= 2 and e in F, with G = F - e:
    r_t(F) <= p^(-(|F|-1)) r_t({e}) + sum_{t'} sum_{nonempty F' subset of G cap T_t'} r_t'(F').
Proof. (a) D(Y) = 1 > D(X) needs a term t with T_t subset of X + E(K) and T_t not subset of X; with F = T_t - X this means
F subset of E(K) (so V(F) subset of K) and T_t - F subset of X; K is independent of X; union bound over (t, F). (b) The
singleton sum is q_2 sum_e E[N_e 1(D(X) = 0)] <= q_2 M sum_e Pr[N_e >= 1, D(X) = 0]; on that event e is not in X and
D(X + e) = 1 > D(X - e) = 0, so e is pivotal, and Russo-Margulis gives sum_e Pr[e pivotal] = dE_p D/dp; the integral of
dE_p D/dp over [p0, p0 + Delta] is at most 1. (c) Split on D(X + G): if D(X + G) = 0, the event {T_t - F subset of X,
D(X + G) = 0} has probability Pr[T_t - e subset of X, D(X) = 0 | G subset of X] <= p^(-|G|) r_t({e}) (product measure:
X + G has the law of X conditioned on G subset of X, and T_t - F plus G is T_t - e); if D(X) = 0 < D(X + G), apply (a)'s
argument with E(K) replaced by G. []
Consequences. (i) The singleton part is exactly the hybrid slack of R296 with the multiplicity M in place of C_n: it meets
the per-slice target (log n)^(o(1))/n whenever M <= Delta n (log n)^(o(1)) / k^2. (ii) Peeling expresses every F-term by
singleton rooted masses with factor p^(-(|F|-1)) plus terms with strictly smaller missing sets F' contained in V(F); since
q(F) <= (k/n)^v(F) and v(F) >= 3 for |F| >= 2, iterating (c) at most w times bounds the non-singleton part by
(k/n) * w 2^(w^2) p^(-w) times the singleton-type quantities, PROVIDED the counting of (t', F') produced by the recursion is
controlled; this bookkeeping is not done here (outline only). For w = O(1) the factors are constants; for w = Theta(log n)
the factor p^(-w) = n^(Theta(1)) and 2^(w^2) are too large, so the method gives nothing for logarithmic width.
(iii) The remaining hypothesis M is the multiplicity / grouping problem of items 60-64 (lambda-reduction) in its
planted-clique form: many near-complete terms through one pair given D = 0; the grouped versions R288 / R293 apply with
the symmetric group, so M can be replaced by a group-level multiplicity (open).
Bearing: direct: for constant-width DNFs, C1225 reduces to a bound M <= Delta n (log n)^(o(1))/k^2 on the conditional
multiplicity (plus the unchecked recursion bookkeeping of (ii)); this is polynomial slack, unlike the single-pair witnesses.

## 88. Round 1228 (continued): response to audit run 76; the planted-clique slice route at milestone-B scale fails (F172); rescaled target B' (Conjecture C1228)
The scale error of Sections 84 and 85 (n vertices used where the project's n is the number N = C(n, 2) of pair variables)
is mine; the audit's Lemma EW is accepted: for any two laws, max over thresholds of the edge-count advantage is at least
(E e(Y) - E e(X)) / N, so a witness adding Theta(log^2 n) pairs in mean (planted K_k, k = Theta(log n)) cannot meet the
per-slice target (log N)^(o(1)) / N of milestone B. C1225 as a route to milestone B is withdrawn (F172). Lemma DPC (R297,
written before the audit arrived) is a correct inequality but its bearing for milestone B falls with C1225.
Rescaled target. With Lemma SLC a per-slice bound tau / N gives a superpolynomial lower bound for t negations as long as
2^(t+1) tau < 1 - 2 eta. The planted-clique mixture can at best have tau of order C(k,2)(1 - p)/Delta (edge count, EW), so
t <= log2 N - 2 log2 k + O(1): a deficit Theta(log log N), as the audit notes. Define milestone B' as 'superpolynomial size
for CLIQUE with log2 N - O(log log N) negations'. B' is NOT milestone B (deficit o(log log N), Lemma SCALE / Theorem BAND),
and it does not bear on P vs NP by itself; it would still exceed Amano-Maruoka's (1/6) log log negations by far.
Conjecture C1228 (planted-clique slice target at scale B'). Under the density mixture, every monotone circuit of size
N^(O(1)) has advantage at most (log N)^(O(1)) / N between G(n, p) and G(n, p) + planted K_k (k = Theta(log n), above the
clique number of G(n, p0 + Delta)). With R295 and hypothesis (S): superpolynomial size with log2 N - O(log log N)
negations (milestone B'). In this scale Lemma HYB needs C_n <= Delta (log N)^(O(1)) / C(k,2) times C(k,2), i.e.
planted-edge elevation C_n <= polylog, and Lemma DPC needs the multiplicity M <= polylog: both consistent with the O(1)
elevations of r1227 (local statistics) and with EW (the edge count has C_n = 1 - p).
Bearing: negative for milestone B via planted objects adding many edges (F172); B' is calibration below milestone B. The
remaining milestone-B options listed by the audit are witnesses adding (log N)^(o(1)) pairs in mean (single-pair or
near-complete-clique witnesses, i.e. back to the families of items 58-64 with their obstructions F165-F171, R294 and TT) or
laws with E e(Y) = E e(X) not of the form Y >= X.

## 89. Round 1229 (item 65): threshold-sum moment conditions (Lemma MM, R298) and the density-matched planted clique (Proposition DM)
Scale: N = C(n, 2) pair variables, n vertices; milestone B needs per-slice advantage tau / N with tau = (log N)^(o(1)).
Lemma MM (threshold sums; generalises auditor Lemma EW). Let S be a monotone statistic with values in {0, 1, ..., R}
(e.g. the number S_F of copies of a fixed graph F) and mu_X, mu_Y any two laws.
(a) sum_{theta = 1}^{R} (Pr_Y[S >= theta] - Pr_X[S >= theta]) = E_Y S - E_X S; hence max_theta |adv| >= |E_Y S - E_X S| / R.
(b) (windows) If S(X), S(Y) lie in an interval (a, a + W] except with probability eps each, then
    max_{theta in (a, a + W]} |adv_theta| >= (|E_Y S - E_X S| - 2 eps R) / W.
(c) For fixed F the thresholds [S_F >= theta] are computed by monotone circuits of size n^(O(v(F))) (an AND per copy and a
    monotone threshold / sorting network on n^(v(F)) bits), so for every fixed F a milestone-B witness must satisfy
    |E_Y S_F - E_X S_F| <= tau W_F / N + 2 eps R_F, with W_F the window of (b). Under the density mixture
    p ~ U[p0, p0 + Delta], W_F is about Delta mu_F'(p) (spread of the mean over the window), so the condition reads
    'the mean shift of every fixed subgraph count is at most tau Delta / N times mu_F'(p)', i.e. at most tau Delta
    average edges' worth of F-copies.
Proof. (a) sum_theta 1[S >= theta] = S. (b) Restrict the sum to the window; the thresholds outside contribute at most
eps R in each law. (c) Size of the threshold circuits: standard; the rest is (b). []
Consequence for ordered witnesses (Y >= X). Every added pair adds one edge, so E e(Y) - E e(X) = mean number of added pairs
must be <= tau Delta: only witnesses adding (log N)^(o(1)) pairs in mean (single-pair-type) survive (this is EW).
Proposition DM (density-matched planted clique). Let X: p ~ U[p0, p0 + Delta], X ~ G(n, p); Y: the same p, Y = G(n, p') +
E(K) with K a uniform k-set and p' = (N p - C(k, 2)) / (N - C(k, 2)), so that E[e(Y) | p] = E[e(X) | p] exactly. Then for
every fixed F with v = v(F) vertices: E[S_F(Y) | p] - E[S_F(X) | p] = O_F(k^3 n^(v - 3)), while the allowed shift of
Lemma MM (c) is of order tau Delta n^(v - 2). The ratio is O_F(k^3 / (tau Delta n)) -> 0: the density-matched pair
satisfies every fixed-subgraph moment condition at milestone-B scale (k = Theta(log n)).
Proof sketch. Write E S_F as a sum over copies of F of products of edge probabilities. The density change p -> p' lowers
every pair by delta = p - p' = C(k,2)(1 - p')/N; to first order in delta it lowers E S_F by delta * sum over copies of
sum over their edges of p^(f - 1) = delta mu_F'(p) (1 + O(1/n)). The planted K adds, for each of the C(k,2) pairs inside K,
(1 - p') times the number of copies through that pair with all other vertices outside K, times p^(f-1): this equals the
average-pair term up to a relative error O(v k / n), so the first-order terms cancel up to O(C(k,2) k n^(v-3)) =
O(k^3 n^(v-3)). Copies using two or more planted pairs need >= 3 vertices in K: O(k^3 n^(v-3)) of them. The delta^2
terms are O(k^4 n^(v-4)). [] (Sketch: constants depend on F; uniformity in v(F) up to O(log n / log log n) not checked.)
Degree-type statistics (max degree, max codegree): first-order terms cancel by symmetry (the argmax is uniform, and the
average planted degree increase k(k-1)(1-p')/n equals the average density decrease (n-1) delta); the second-order term is of
order (k/n) k^2 g with g the density of near-ties at the maximum (about sqrt(log n / n)), i.e. O(k^3 sqrt(log n) / n^(3/2)).
Correction (round 1231): against the allowed O(tau Delta / n) the ratio is k^3 sqrt(log n) / (tau Delta sqrt(n)), which tends to
0 only for n >> (log n)^7; at computable sizes it is of order 10^3 (r1231, Section 91). So degree-type maxima are below the
allowance only asymptotically. (Heuristic; not a proof.)
Literature: matching the null's edge density to the planted law is standard in detection problems for planted structures
(e.g. planted matchings and spanning trees use G(n, q) with the same expected number of edges); new here is only the use
of the threshold-sum identity at the milestone-B scale tau / N and the observation that density matching cancels the first
order of every fixed subgraph count simultaneously.
Conjecture C1229 (density-matched planted-clique slice target). For the pair (X, Y) of Proposition DM, every monotone circuit
of size N^(O(1)) has advantage at most (log N)^(o(1)) / N. With R295 (Lemma SLC, which needs no ordering) and hypothesis (S)
this gives milestone B. Caveat: the hybrid lemmas R296 / R297 need Y >= X and do not apply; a proof needs a comparison
of non-ordered laws (e.g. a coupling Y = X - A + E(K) with A a random set of about C(k,2)(1 - p) removed pairs, and
pivotal analysis for removals and additions together).
Bearing: direct: Lemma EW does not exclude planted cliques once the null is density-matched (the ordered form Y >= X was
the obstruction); milestone B via planted cliques is reopened in the non-ordered form, with C1229 as the target.

## 90. Round 1230 (item 65): a comparison identity for the density-matched pair (Lemma NOC, R299)
Setting. N = C(n,2) pairs; for fixed p let a = C(k,2), delta' = a(1 - p)/(N - a) (so p' = p - delta' is the matched density of
Proposition DM); K a uniform k-set. Interpolation: for t in [0, 1] let mu_{K,t} be the product measure with
q_e(t) = p + t(1 - p) for e in E(K) and q_e(t) = p - t delta' otherwise. Then mu_{K,0} = G(n, p) (the law of X) and
mu_{K,1} averaged over K is the law of Y. For monotone m put I_e(K, t) = d E m / d q_e (Russo influence under mu_{K,t}) and
J_{ee'}(K, t) = d^2 E m / d q_e d q_e' (e != e'; m is multilinear so J_{ee} = 0).
Lemma NOC. (a) (exact identity) E m(Y) - E m(X) = a (1 - p) int_0^1 Gap(t) dt, where
    Gap(t) = E_K[ avg_{e in E(K)} I_e(K, t) - avg_{e not in E(K)} I_e(K, t) ].
(b) Gap(0) = 0.
(c) (second order) With the direction vector c_e = (1 - p) for e in E(K) and c_e = -delta' otherwise (sum_e c_e = 0),
    E m(Y) - E m(X) = (1/2) E_K[ c^T J(0) c ] + R_3, with R_3 the third-order Taylor remainder along t (sums of third mixed
    derivatives over triples of pairs weighted by c c c). Averaging E_K[c_e c_e'] by symmetry, with q_j = (k)_j / (n)_j:
    pairs e, e' sharing a vertex ('cherries'): E[c_e c_e'] = (1 - p)^2 q_3 (1 + O(k^2 / n));
    disjoint pairs: E[c_e c_e'] = (1 - p)^2 (q_4 - q_2^2)(1 + o(1)) = -(4/k) (1 - p)^2 q_2^2 (1 + O(1/k));
    hence (1/2) E_K[c^T J c] = (1/2)(1 - p)^2 [ q_3 S_ch - (4 q_2^2 / k) S_dj ] (1 + o(1)), where S_ch and S_dj are the sums of
    J_{ee'}(0) over ordered cherry pairs and over ordered disjoint pairs under G(n, p).
Proof. (a) The law of Y given K is the product measure mu_{K,1}; d/dt E_{mu_{K,t}} m = sum_e q_e'(t) I_e = (1 - p) sum_{E(K)} I_e
- delta' sum_{not E(K)} I_e (Russo for product measures with pair-dependent probabilities), and (1 - p) a = delta'(N - a)
by the choice of delta', so the derivative is a(1 - p)[avg_{E(K)} I_e - avg_{not E(K)} I_e]; integrate over t and average
over K. (b) At t = 0 the measure is G(n, p), independent of K, and every pair lies in E(K) with the same probability q_2 = a/N
(E(K) is not a uniform a-subset, but its marginals are uniform, which is all that is used), so
E_K[(1/a) sum_{E(K)} I_e] = (q_2/a) sum_e I_e = avg_e I_e, and likewise off E(K). (c) Taylor expansion of t -> E_{mu_{K,t}} m to second order: the first-order term is
sum_e c_e I_e(0), whose K-average vanishes by (b); the second-order term is (1/2) c^T J(0) c; then average c_e c_e' over K
using Pr[e in E(K)] = q_2, Pr[e, e' in E(K)] = q_3 (sharing a vertex) or q_4 (disjoint) and delta' = a(1 - p)/(N - a). []
Checks. For any m depending only on the edge count, J_{ee'} is the same for all e != e', so c^T J c = J ((sum c)^2 - sum c^2)
= -J sum_e c_e^2, a diagonal correction of order a/N^2 times J: negligible; consistent with exact edge-count matching.
Reading for milestone B. With tau = (log N)^(o(1)) the target tau / N requires, up to the remainder R_3,
    q_3 |S_ch| <= tau / N  and  (q_2^2 / k) |S_dj| <= tau / N,
i.e. with about n^3 cherry pairs and N^2 disjoint pairs: the AVERAGE mixed second derivative over cherry pairs and over
disjoint pairs must both be at most about tau / (k^3 N). The cherry term is the planted-clique signal: E(K) contains a
fraction about 1/k of cherries among its pairs of pairs, against about 4/n in a random set of the same size.
Bearing: direct: C1229 is reduced, at second order, to two averaged mixed-derivative bounds for polynomial-size monotone
circuits under G(n, p) (no ordering needed); the third-order remainder R_3 (triples of planted pairs, triangles inside K)
is not controlled here.
[Auditor note, run 77: R_3 is not of lower order. The weight of a set of pairs is q_(number of its vertices), so the
triangle triples inside K carry the same weight q_3 as the cherries; for m = triangle count R_3 / second order =
(1 - p)/(3p) exactly in the limit (0.273 at p = 0.55). The expansion must be ordered by vertices, not by pairs. See
Auditor revision, run 77, item 3.]

## 91. Round 1231 (item 65): degree-tail statistics on the density-matched pair (computation); the cherry term in action
Computation (experiments/s41/r1231_maxdeg_matched.py, r1231_out.txt; p0 = 0.5, Delta = 0.1, k = ceil(2 log n / log(1/0.6)) + 2;
independence approximation for degrees and codegrees (binomial tails; calibration only, since degree correlations in
G(n, p) are O(1/n) and may matter at the 1/N scale); best threshold over a grid; mixture over 41 values of p):
  N * advantage of the max-degree threshold: 3132 (n = 200), 5873 (1000), 4551 (5000), 3674 (20000), 5393 (100000);
  max-codegree threshold: 4338 (n = 200), 6432 (1000), 6563 (5000).
So at accessible sizes the density-matched pair is distinguished by degree-tail tests with N * advantage of order 10^3,
far above tau = (log N)^(o(1)).
Second-order reading (heuristic, consistent with Lemma NOC: the cherry term). For S = #{v : deg v >= theta} the first-order
terms cancel exactly (k vertices gain k(1 - p) each, all n vertices lose n delta' ~ k^2 (1 - p)/n each); the second-order
term is about (1/2) k (k(1 - p))^2 f'(theta), f the degree density, f'/f ~ z/sigma with sigma = sqrt(n p (1 - p)) and
z = (theta - n p)/sigma <= sqrt(2 log n) at the tail. Against the Lemma MM allowance tau Delta n^2 f / N ~ 2 tau Delta f this
gives N * advantage ~ (1 - p)^2 k^3 z / (2 Delta sigma) = Theta((log n)^(3.5) / sqrt(n)) [Auditor note, run 77: with N = n^2/2 the
constant is 4, not 2: (1 - p)^2 k^3 z / (4 Delta sigma); the 'predicted values 1680-3160' below are those of the formula
with 4.]: it tends to 0, but only once
n >> (log n)^7, i.e. far beyond any computable size (the predicted values 1680-3160 at n = 10^3 to 10^5 are within a factor
about 3 of the computed ones; the computed sequence is not monotone, grid effects).
Consequences. (i) C1229 is not contradicted asymptotically by degree-tail statistics, but it cannot be tested numerically:
the second-order degree term dominates up to astronomically large n. (ii) The cherry term of Lemma NOC is exactly this
degree effect: mixed second derivatives on pairs sharing a vertex are large for degree-tail functions (S_ch of order
n f'(theta) per vertex). (iii) For milestone B the needed decay (log n)^(3.5)/sqrt(n) -> 0 is polynomial, so degree tails are
harmless asymptotically; the open question is whether some polynomial-size monotone circuit amplifies the cherry
signal (k vertices with degree excess k(1 - p) each, a planted 'degree clique') beyond second order, e.g. by first
selecting the top-degree vertices and then testing density among them (the Kucera-type algorithm, which needs
k = Omega(sqrt(n log n)) for degrees alone; with k = Theta(log n) the planted vertices are not among the top degrees).
Bearing: calibration for C1229 (no counterexample; the dominating natural statistic decays like (log n)^(3.5)/sqrt(n) at the
variable scale).

## 92. Round 1232 (item 65): amplification of the degree signal, and why monotonicity is essential (computation)
(1) Amplification by selection (heuristic analysis). Let H = {v : deg v >= theta1} (tail probability Q, z = standardised
threshold) and S = e(G[H]) thresholded at theta2 (monotone, polynomial size). A planted vertex lies in H with probability
about Q e^s, s = k(1 - p) z / sigma, sigma = sqrt(n p (1 - p)); the planted clique adds about (1 - p) C(k Q e^s, 2) edges inside H.
Against the Lemma MM allowance (the mixture moves E S by Delta dE S/dp, dominated by the shift of Q, of order
Delta (nQ)^2 z sqrt(n)), this gives N * advantage of order k^2 / (Delta z sqrt(n)): smaller than the plain degree-tail rate
k^3 z / (Delta sigma) of Section 91. [Auditor note, run 77: this counts only the clique pairs inside H. The planted vertices
also change |H| at second order (by about k Q s^2 / 2 vertices, each with about n Q p neighbours in H), which gives the
SAME order k^3 z / (Delta sqrt n) as Section 91, since e(G[H]) is essentially a function of |H|. 'Does not amplify'
stands; 'smaller' does not.] Selecting high-degree vertices does not amplify: with k = Theta(log n) the planted
vertices are only e^s = 1 + O(k z / sqrt n) times more likely to be selected. Iterating the selection repeats the same
factor. (Consistent with Kucera's degree method needing k = Omega(sqrt(n log n)).)
(2) Monotonicity is essential (computation, experiments/s41/r1232_upset_geometry.py, r1232_out.txt; density-matched pair,
p0 = 0.5, Delta = 0.1; statistics e (edges) and s = sum deg^2; 6000 samples per law; sampling noise about 0.025):
  best half-plane test with nonnegative normal (an up-set): advantage 0.0298 (n = 100, k = 21), 0.0177 (n = 200, k = 23),
  i.e. at noise level;
  best ARBITRARY half-plane (normal at about 134 degrees, i.e. s - c e, a centred cherry statistic): 0.5912 and 0.2253;
  best quadrant up-set [e >= a, s >= b] (AND of two monotone thresholds, grid search): 0.0215 and 0.0340, at noise level.
  corr(e, s) under X: 0.9996, 0.9997 (the mixture moves both along a ridge).
Reading. The planted clique raises s at fixed e by about k (k(1 - p))^2 (the cherry term), against a conditional standard
deviation of order n^(3/2); a non-monotone test aligned with the normal of the ridge sees it with advantage of order
k^3 / n^(3/2) (the low-degree chi-square scale of the density-matched pair), i.e. N * advantage of order k^3 sqrt(n), GROWING.
Up-sets cannot align with that normal (it has a negative e-component), so they only see the shift along the ridge, which
the density matching has removed; quadrants see it only in a strip of e-width about sqrt(n) around the corner, of mixture
mass about sqrt(n)/(Delta N). So the planted-clique target C1229 is far from the 'low-degree' indistinguishability of
the matched pair: it holds (if at all) only because the slices are monotone and the density is mixed. A consistency check
with Lemma SLC: the centred test f = [s >= g(e)] realised as a staircase of J ~ Delta N / sqrt(n) quadrants and edge
thresholds has advantage of order k^3 / n^(3/2), so its best slice has advantage at least of order k^3 / (Delta n^3), which
is below tau / N: no contradiction.
Bearing: calibration for C1229, with a structural conclusion: any proof of C1229 must use monotonicity in an essential way
(the matched pair is NOT low-degree indistinguishable at the 1/N scale: centred degree-2 statistics have N * advantage of
order k^3 sqrt(n)).

## 93. Round 1233 (item 65): approximate domination along the mixture (Lemma RDOM, R300): reduction of C1229 to a one-density structured-versus-random sprinkling comparison
Lemma RDOM. Let X_q ~ G(n, q), p ~ U[p0, p0 + Delta], and for each p let Y_p be any law of graphs. For delta >= 0 and any
coupling (Y_p, X'_p) with X'_p ~ G(n, p + delta), every monotone m satisfies
    E m(Y) - E m(X) <= delta / Delta + avg_p Pr[m(Y_p) = 1, m(X'_p) = 0],
and symmetrically, for couplings with X''_p ~ G(n, p - delta),
    E m(Y) - E m(X) >= -delta / Delta - avg_p Pr[m(X''_p) = 1, m(Y_p) = 0].
Proof. Pr[m(Y_p) = 1] <= Pr[m(X'_p) = 1] + Pr[m(Y_p) = 1, m(X'_p) = 0]. Averaging over p, with f(q) = E m(X_q) nondecreasing
and in [0, 1]: (1/Delta) int_{p0}^{p0+Delta} (f(q + delta) - f(q)) dq = (1/Delta)(int_{p0+Delta}^{p0+Delta+delta} f - int_{p0}^{p0+delta} f)
<= delta/Delta. The lower bound is the same argument reversed. [] (No size restriction on m; for an exact domination
Y_p <= X'_p the defect is 0; CLIQUE shows that no coupling makes the defect small for all monotone m at once.)
Application to the density-matched pair (Proposition DM). Write Y_p = W + E(K) with W ~ G(n, p'), and couple
X'_p = W + Z with Z an independent random set containing each pair with probability r = (p + delta - p')/(1 - p') (so that
W + Z ~ G(n, p + delta)). Then
    E m(Y) - E m(X) <= delta/Delta + avg_p D_m(p, delta),   D_m = Pr[m(W + E(K)) = 1, m(W + Z) = 0],
where Z adds about r N = C(k,2)(1 - p) + delta N (1 + o(1)) uniformly random pairs to W, while E(K) adds the C(k,2) pairs of a
k-clique. Choosing delta = tau Delta / N: C1229 (upper side) follows from the structured-versus-random sprinkling bound
    (SPR) for every monotone m of size N^(O(1)) and every p in the window: Pr[m(W + E(K)) = 1, m(W + Z_tau) = 0] <= tau / N,
with Z_tau a random set of C(k,2)(1 - p) + tau Delta uniformly random pairs (in mean). [Auditor note, run 77: in this JOINT
form (Z independent of K) the bound fails for edge thresholds (remark (ii); exact N * defect = 271, 595, 1350 at n = 100,
200, 400), and the count-matched coupling proposed in remark (ii) does not have X'_p ~ G(n, .), so RDOM does not apply to
it. The marginal form of Section 94 is the correct one. See Auditor revision, run 77, item 5.] The lower side is the same with Z of
C(k,2)(1 - p) - tau Delta random pairs and the roles reversed (Pr[m(W + Z) = 1, m(W + E(K)) = 0] <= tau / N), which is the
statement that random pairs do not trigger m more often than the structured clique pairs.
Remarks. (i) (SPR) is a statement at ONE density with no mixture: the mixture has been used up by Lemma RDOM, which converts
it into the budget tau Delta of extra random pairs. (ii) For the edge-count threshold m = [e >= theta], E(K) adds the |E(K) - W| ~ C(k,2)(1 - p) +- O(k) missing clique pairs
while Z adds |Z| ~ C(k,2)(1 - p) + delta N +- O(k) random pairs; the defect is the probability that theta falls between
e(W) + |Z| and e(W) + |E(K) - W|, about Pr[|Z| < |E(K) - W|] * E[gap] / sd(e(W)) ~ (1/2) * O(k) / Theta(n) when delta N = tau Delta
is much smaller than k: far above tau / N = 2 tau / n^2. So the coupling must match the NUMBER of added pairs exactly
(Z = |E(K) - W| uniformly random absent pairs, plus delta N extra), otherwise RDOM loses a factor of order k n.
(Correction in the same round: an earlier draft of this remark gave an exponential defect estimate, which was wrong.) (iii) (SPR) is exactly a 'structured versus random sprinkling' comparison, the form of the
ChatGPT round-25 scalar sprinkling approximation lemma (taken as a premise per the user: a planted-clique version of it
with defect tau / N would give C1229 with RDOM). (iv) Literature: approximate stochastic dominance for all edge-monotone
properties is used to compare random geometric graphs with Erdos-Renyi graphs (sandwiching, arXiv:2408.00995); sprinkling
(two-round exposure) is classical; new here is the mixture-integration step converting a density shift delta into the
advantage bound delta/Delta for every monotone function.
Bearing: direct: C1229 reduces to (SPR), a one-density comparison of a planted clique against the same number of random
pairs, with a defect target tau/N; remark (ii) shows the pair counts must be coupled exactly.

## 94. Round 1234: (SPR) in marginal form; the max-degree defect (computation); closing item 65
Marginal form of (SPR). Lemma RDOM holds for each m separately with a coupling chosen for that m; for a single monotone
event the best coupling of the indicators gives defect max(0, Pr[m(Y_p) = 1] - Pr[m(X'_p) = 1]). So (SPR) needs no joint
coupling: it is the marginal inequality Pr[m(W + E(K)) = 1] <= Pr[m(G(n, p + delta)) = 1] + tau/N, i.e. 'adding a planted
clique to G(n, p') triggers m at most tau/N more often than G(n, p + delta)', at one density. (The count-coupling remark of
Section 93 (ii) concerns joint couplings and is superseded by this marginal form.)
Computation (experiments/s41/r1234_spr_maxdeg.py, r1234_out.txt; max-degree thresholds at one density p = 0.55,
independence approximation; defect(dN) = max over thresholds of Pr[max deg(W + E(K)) >= th] - Pr[max deg(G(n, p + dN/N)) >= th];
RDOM total N * (delta/Delta + defect) = dN/Delta + N * defect, Delta = 0.1):
  N * defect at dN = 0 (no extra pairs): 7841 (n = 200), 36220 (1000), 70010 (5000), 105600 (20000), 179100 (100000): GROWS
  (one density: no mixture smoothing; the planted second-order degree excess is resolved by the sharp max-degree law);
  extra random pairs needed to absorb it (grid 0, 1, 3, 10, ..., 30000): defect drops to <= 617 at dN = 300 for n = 200,
  20000, 100000 and to 12.7 / 0.016 at dN = 1000 for n = 1000 / 5000; best RDOM totals 3593, 10010, 10000, 3617, 3000.
Reading. At one density the max-degree threshold separates the planted clique from G(n, p) with N * defect growing (about
k^3 log n), but a density shift of a few hundred extra random pairs (heuristically k^3 sqrt(log n) / (2 sqrt n) pairs, i.e.
the second-order degree excess converted into edges) absorbs it; the RDOM total is then dominated by dN/Delta, about 3 * 10^3
at n <= 10^5, and tends to 0 only for n >> (log n)^7. Same conclusion as Section 91: no counterexample, not testable
numerically; (SPR) must be used with delta of order k^3 sqrt(log n) / (sqrt(n) N), not with delta = 0.
Closing summary of item 65 (rounds 1225-1234). Results: R295 (Lemma SLC, slice reduction in total-variation form; audit 76:
no gap), R296 (HYB, identity correct; 'polynomial slack' an artefact of the scale error), R297 (DPC; bearing withdrawn for
milestone B), R298 (Lemma MM: threshold-sum moment conditions; Proposition DM: density-matched planted clique, sketch),
R299 (Lemma NOC: exact comparison identity, second-order cherry / disjoint terms), R300 (Lemma RDOM: approximate domination
along the mixture; reduction of C1229 to (SPR)). Failed: F172 (planted-clique witnesses Y >= X for milestone B; auditor
Lemma EW; my scale error of Sections 84-85). Conjectures: C1225 withdrawn; C1228 (scale B'); C1229 (density-matched pair,
milestone B); (SPR) (one-density structured-versus-random sprinkling, marginal form). Computations r1226-r1234: natural and
local statistics consistent with C1229 asymptotically; degree tails dominate up to n >> (log n)^7; monotonicity is
essential (non-monotone centred tests distinguish the matched pair). Audit 76 (scale error, EW). Open: (SPR) for any
nontrivial class; hypothesis (S).

## 95. Round 1235 (item 66): (SPR) for DNFs: the singleton part cancels exactly by Harris on the vertex sampling (Lemma SDNF, R301)
Witness variant (binomial planting). Plant K by including every vertex independently with probability kappa/n
(|K| = kappa +- O(sqrt(kappa log n)) w.h.p.; CLIQUE_k with k = kappa - C sqrt(kappa log n) is then present in Y w.h.p.,
and k > 2 log_(1/(p0+Delta)) n keeps X K_k-free). Every pair lies in E(K) with probability q_2 = (kappa/n)^2, and
E|E(K)| = N q_2. Density matching: p' with N p = N p' + N q_2 (1 - p'), i.e. p - p' = (1 - p') q_2. Then G(n, p) = W + Z with
W ~ G(n, p') and Z the set of pairs absent from W, each kept independently with probability exactly r = q_2.
Lemma SDNF. Let D = OR_t [T_t subset of X] be a monotone DNF and W ~ G(n, p'). For a graph W let C_1(W) be the set of pairs
e not in W such that D(W) = 0 and D(W + e) = 1, and let F range over edge sets with |F| >= 2 such that, for some term t,
F = T_t - W. Then
    Pr[D(W + E(K)) = 1] - Pr[D(G(n, p)) = 1] <= sum_t sum_{F subset of T_t, |F| >= 2} (kappa/n)^(v(F)) Pr[T_t - F subset of W, D(W) = 0].
In particular (SPR) holds at delta = 0 with defect equal to the right-hand side: the single-pair completions of the planted
clique are never more likely than those of the matched random sprinkling.
Proof. Both sides contain Pr[D(W) = 1]. On {D(W) = 0}: D(W + E(K)) = 1 implies E(K) meets C_1(W) or E(K) contains a set F with
|F| >= 2 completing a term. Given W, the events {e not in E(K)} (e in C_1(W)) are decreasing in the independent vertex
indicators of K, so by Harris' inequality Pr[E(K) cap C_1(W) = empty | W] >= prod_{e in C_1(W)} (1 - q_2) = Pr[Z cap C_1(W) = empty | W];
hence Pr[E(K) meets C_1(W) | W] <= Pr[Z meets C_1(W) | W] <= Pr[D(W + Z) = 1 | W] on {D(W) = 0}. The remaining event has
probability at most the sum over (t, F) of Pr[V(F) subset of K] = (kappa/n)^(v(F)) times Pr[T_t - F subset of W, D(W) = 0]
(K independent of W). Since W + Z ~ G(n, p), subtracting gives the claim. []
Corollary 1 (sparse DNFs). |F| >= 2 forces v(F) >= 3, so for a DNF with S terms of width <= w the defect is at most
S 2^w (kappa/n)^3 (each term has at most 2^w missing sets, each weighted at most (kappa/n)^3, and Pr[T_t - F subset of W] <= 1). Hence (SPR) with tau holds for every monotone DNF with at most
tau n^3 / (2^w kappa^3 N) ~ 2 tau n / (2^w kappa^3) terms: constant-width DNFs with n / polylog(n) terms (a weak but
nontrivial class: any family of <= n/polylog terms of width w; correction in the same round: an earlier draft gave
'all DNFs whose terms live on O(n^(1/2)) vertices' as an example, which is wrong, since such DNFs can have n^(w/2) terms).
Corollary 2 (what is needed for polynomial-size DNFs). The defect is a sum over 'multi-pair missing sets' F (v(F) >= 3
vertices) weighted (kappa/n)^(v(F)); for the per-slice target tau/N one needs
    sum_{v >= 3} (kappa/n)^v E[#{distinct F with v(F) = v completing a term of D} ; D(W) = 0] <= tau / N,
i.e. given D(W) = 0, at most about tau n / kappa^3 distinct 3-vertex missing sets (cherries / triangles), tau n^2 / kappa^4
distinct 4-vertex ones, etc. Peeling (R297 (c)) bounds a 3-vertex count by p^(-1) times single-pair completions plus
smaller sets, but the passage from terms to DISTINCT missing sets is the multiplicity problem again (open).
Remarks. (i) The density budget: the singleton part cancels at delta = 0 exactly; the degree-tail defects of r1234 are
multi-pair effects (a planted vertex gains k(1 - p) pairs at once), consistent with this lemma: they live in the F-sum.
(ii) Harris needs the product (binomial) vertex sampling; for a uniform k-set the vertex indicators are negatively
associated and the inequality goes the wrong way, hence the change of witness (harmless for CLIQUE).
(iii) Literature: Harris / FKG inequality for product measures (Harris 1960); the novelty is only its use to compare
planted-clique sprinkling with matched random sprinkling.
Bearing: direct: first rigorous case of (SPR) (sparse DNFs, any width-w with n/polylog terms) and the exact reduction of
(SPR) for DNFs to counting multi-pair missing sets given D = 0.

## Auditor revision (2026-12-06, second AI audit, run 77: Sections 86 to 94, rounds 1227 to 1234)
Scope: Sections 86 to 94 (R297 DPC, F172, C1228, R298 MM and Proposition DM, C1229, R299 NOC, R300 RDOM, (SPR) in both
forms). Original text unchanged except for four bracketed annotations (Sections 90, 91, 92, 93). Computations r1227,
r1231, r1232, r1234 were NOT rerun (they use sampling or an independence approximation; the audit replaces them by exact
computations of means where it needs numbers). Script: audits/scripts/audit_r1228_r1233_matched_pair.py (modes dpc, dm,
noc, tilt, edge, pred, deg). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 77. No ERROR in this pass.
1. Lemma DPC (R297): (a), (b), (c) no gap found (rederived; exhaustive check on 5 vertices, 60 random DNFs, 566 peeling
   triples, mode dpc). MINOR: in (b) under the mixture M must be read as sup over p in the window of M(p). Consequence
   (ii) is an outline, as the text says; nothing is proved for the non-singleton part.
2. Lemma MM (R298): no gap found. In (b) the loss is at most eps (R - W), so '2 eps R' is safe. Proposition DM: the
   matching E[e(Y) | p] = E[e(X) | p] is exact; the claim O_F(k^3 n^(v-3)) is confirmed exactly for the two graphs with
   v = 3 (triangles: shift / k^3 between 0.060 and 0.068; cherries: 0.085 to 0.098; n = 10^3 to 10^6, k = 20 to 80, mode
   dm). For general F it remains a sketch (as stated). The degree-type paragraph is heuristic (as stated).
3. Lemma NOC (R299): (a), (b), (c) no gap found (the averages E_K[c_e c_e'] were recomputed: cherries (1 - p)^2 q_3
   (1 + O(k/n)); disjoint pairs -(4/k)(1 - p)^2 q_2^2 (1 + O(1/k)); the sum over all ordered pairs including the diagonal
   vanishes, as it must). The 'Bearing' is overstated (MINOR, with an exact example): R_3 is NOT of lower order than the
   second-order term. The weight of a set of planted pairs is q_j with j the number of its vertices, so the triangle
   triples inside K have weight q_3, the same as the cherries. For m = triangle count (multilinear, so (a) to (c) apply
   verbatim) the expansion stops at order 3 and second order = 3 C(n,3) p E[c c'], R_3 = C(n,3) E[c c' c''], with
   R_3 / second order -> (1 - p)/(3p) (0.273 at p = 0.55; exact values in mode noc, e.g. n = 10^5, k = 40: 3299.80 +
   900.32 = 4200.12). So C1229 is not 'reduced at second order to two averaged mixed-derivative bounds': an expansion
   that isolates a small parameter must be ordered by the number of vertices met in K (weight (k/n)^j), and at j = 3 it
   contains the triangle term as well as the cherry term; at j = 4 all graphs on 4 vertices, and so on.
4. Section 91: the displayed constant should be 4, not 2 (N = n^2 / 2): N * advantage ~ (1 - p)^2 k^3 z / (4 Delta sigma);
   the quoted predictions 1680 to 3160 are those of the formula with 4 (mode pred: 3229 at n = 10^3, 1708 at n = 10^5).
   Section 92 (1): the estimate k^2 / (Delta z sqrt n) omits the second-order change of |H| itself, which is of the
   order k^3 z / (Delta sqrt n) of Section 91; the conclusion 'no amplification' is not affected. Both MINOR, heuristics.
5. Lemma RDOM (R300): no gap found. The application in Section 93 has a GAP, which Section 94 (round 1234, pushed while
   this audit was running) closes; second AI audit: gap repaired (by the author; confirmed here).
   (i) (SPR) in the joint form of Section 93 (Z independent of K) is false for edge thresholds, as remark (ii) says:
   exact N * defect = 271.5, 594.9, 1349.9 at n = 100, 200, 400 (p = 0.55, tau = 1, Delta = 0.1; about 0.26 k N / n; mode
   edge).
   (ii) The cure proposed in remark (ii) (X' = W + as many uniformly random absent pairs as E(K) adds) does not satisfy
   the hypothesis of RDOM: that X' is not G(n, q) nor a mixture of G(n, M): given its number of edges it is not uniform.
   Exact, p' = 1/2: n = 5, k = 3: probabilities of graphs with 3 edges differ by a factor 3.73, total variation 0.0113
   to the exchangeable law with the same edge-count distribution; n = 6, k = 3: factor 8, TV 0.0063 (mode tilt). The
   weight of W is tilted by the number of k-sets of W with a given number of edges, which is a planted-type tilt.
   (iii) The marginal form of Section 94 is correct: RDOM uses only the law of X'_p, and for one monotone m the infimum
   over couplings of Pr[m(Y_p) = 1, m(X'_p) = 0] is (E m(Y_p) - E m(X_(p+delta)))^+. So RDOM is exactly
       E m(Y) - E m(X) <= delta/Delta + avg_p (E m(Y_p) - E m(X_(p+delta)))^+,
   and no joint coupling can do better. What RDOM gives up is the cancellation in p between positive and negative
   one-density advantages (the mechanism of Sections 91 and 92).
   (iv) Exact calibration of the marginal form (no independence approximation; E #{v : deg v >= theta} is a sum of
   binomial tails; Lemma MM (a) at one density): with delta N = tau Delta = 0.1, some threshold [#{deg >= theta} >= s]
   has N * (E m(Y_p) - E m(X_(p+delta))) >= 1095, 2644, 5105 at n = 10^3, 10^4, 10^5 (about 0.045 k^3, growing). The
   number of extra random pairs that absorbs the mean shift is about (1 - p)^2 k^3 z / (4 sigma): 33 (z = 1) to 157
   (z = 4) pairs at n = 10^5 (mode deg). So with delta = tau Delta / N and tau = (log N)^(o(1)), as written in Section
   93, (SPR) fails at every accessible n and can hold only once k^3 sqrt(log n) / sqrt(n) << tau Delta; this agrees
   with the last sentence of the Reading of Section 94 and makes its numbers independent of the approximation.
6. Sections 86, 88 and the closing summary of 94: read for logic; no gap found. C1228, C1229 and (SPR) are conjectures;
   attacks tried on C1229 without success (all give N * advantage of order at most k^3 / (Delta sqrt n) up to
   logarithms): slice functions [e >= theta + 1] OR ([e = theta] AND g) (mass 1/(Delta N) per slice), the monotone
   convex degree statistic sum_v ((deg v - T)^+)^2, quadrants in (e, sum deg^2), thresholds of K_j counts for fixed j.
7. Addendum of the same run: Section 95 (round 1235, Lemma SDNF, R301): no gap found (rederived: the case split on
   F = T_t - W, Harris for the decreasing events {e not in E(K)} in the independent vertex indicators, and
   {Z meets C_1(W)} subset of {D(W + Z) = 1}; exhaustive check on 5 vertices, 80 random DNFs, script mode sdnf: max
   (lhs - rhs) = 1e-16, equality cases occur). It is a statement about the binomial-planting witness, not about the
   uniform k-set of Sections 89 to 94 (as the text says). MINOR: in Corollary 1 the displayed chain is in the wrong
   direction (S 2^w p'^(-w) (kappa/n)^3 max_t p'^(|T_t|) is >= S 2^w (kappa/n)^3, since min_t |T_t| <= w); the final bound
   S 2^w (kappa/n)^3 holds directly from Pr[T_t - F subset of W, D(W) = 0] <= 1 and v(F) >= 3. The parenthetical example
   'terms on a fixed set of O(n^(1/2)) vertices' is not an example (such DNFs can have more than n terms); the
   statement 'at most about 2 tau n / (2^w kappa^3) terms' is the correct one.

## 96. Round 1236 (item 66): Lemma SDNF for every monotone function (Lemma SMON, R302); the union bound over multi-pair completions fails for star completions (F173)
Audit run 77 (addendum): Section 95 (R301) no gap found.
Lemma SMON. Binomial planting (rate kappa/n) and density matching as in Section 95. For a monotone m and a graph W with
m(W) = 0 let C_1(W) = {e not in W : m(W + e) = 1} and let M_2(W) be the family of minimal sets F of pairs absent from W with
|F| >= 2 and m(W + F) = 1. Then
    Pr[m(W + E(K)) = 1] - Pr[m(G(n, p)) = 1] <= E_W[ Pr_K[ E(K) contains some F in M_2(W) and E(K) cap C_1(W) = empty ] ; m(W) = 0 ]
                                              <= E_W[ sum_{F in M_2(W)} (kappa/n)^(v(F)) ; m(W) = 0 ].
Proof. As for Lemma SDNF: if m(W) = 0 < m(W + E(K)), then E(K) minus W contains a minimal completion set; either one of them
is a single pair (in C_1(W)), or all are in M_2(W). The single-pair case is dominated by Z (Harris on the vertex
indicators, Pr[E(K) cap C_1 = empty] >= (1 - q_2)^|C_1| = Pr[Z cap C_1 = empty]); the rest is bounded by the first line and
then by the union bound over M_2(W). [] (The first line keeps the event exact; only the second inequality is a union bound.)
Computation (experiments/s41/r1236_smon_star.py, r1236_out.txt; m = [max degree >= th], one density p = 0.55, independence
approximation, planted vertex gains Poisson(lambda) new pairs, lambda = kappa(1 - p'); threshold maximising the true defect):
  true N * defect: 1.21e4 (n = 200, kappa = 23, lambda = 10.49), 6.755e4 (1000), 1.528e5 (5000), 2.969e5 (20000), 7.584e5 (100000);
  union bound of the second line, N * RHS: 1.888e8, 9.172e9, 1.836e11, 2.454e12, 1.073e14; ratio 1.56e4 to 1.41e8.
Reading. For star completions (a vertex at degree deficit j is completed by any j new pairs at it) the union bound counts
C(n(1 - p), j)(kappa/n)^(j+1) per deficit-j vertex, i.e. the Poisson tail P(Poi(lambda) >= j) is replaced by lambda^j / j!, and
summing over j gives a factor about e^lambda = n^Theta(1) for lambda = kappa(1 - p) = Theta(log n): the second line of SMON
is useless whenever a planted vertex brings many pairs at once. The exact first line remains valid. (The true one-density
defect itself grows here as in r1234 and must be absorbed by the density budget delta, Section 94.)
Consequence. A proof of (SPR) must treat the planted clique vertex by vertex (each planted vertex brings a star of about
kappa(1 - p) pairs) rather than set by set: a 'vertex-block' version of the comparison, in which the planted star at v is
compared with the extra degree that the density shift delta gives to v (about n delta), is the natural next form. For
degree-type functions this reproduces the second-order analysis of Sections 91 and 94 (absorbable for n >> (log n)^7).
Bearing: direct: SMON holds for all monotone functions (exact form); its union-bound form fails for star completions (F173).

## 97. Round 1237 (item 66): vertex-block comparison identity (Lemma VB, R303)
Setting. Binomial planting with vertex rate a = kappa/n and density matching (Sections 95-96): W ~ G(n, p'), K_s = vertices
included independently with probability s (0 <= s <= a), Z_s = pairs included independently with probability s^2. Then
W + E(K_a) is the planted law and W + Z_a ~ G(n, p) (rate a^2 = q_2 on the pairs absent from W). For monotone m put
F(s) = E m(W + E(K_s)) and G(s) = E m(W + Z_s).
Lemma VB. (a) (exact identity)
    Pr[m(W + E(K))] - Pr[m(G(n, p))] = int_0^a sum_v ( E[Delta_v(s)] - s (1 - p') sum_{u != v} E[I_uv(s)] ) ds,
[Correction, round 1238: the factor (1 - p') was missing in the first version; with I_uv the product-measure influence
m(X + uv) - m(X - uv) under the random law X ~ G(n, q(s)), q(s) = p' + (1 - p') s^2, the derivative is
G'(s) = 2 s (1 - p') sum_e E[I_e]; equivalently I_uv may be read as the influence of the sprinkling variable, which carries
the factor Pr[uv not in W] = 1 - p'. The same factor enters the split (b). Verified by exact enumeration, Section 98.]
where Delta_v(s) = m(W + E(K_s + v)) - m(W + E(K_s - v)) is the effect of adding vertex v (its star to K_s - v), evaluated
under the planted law at rate s, and I_uv(s) = m(W + Z_s + uv) - m(W + Z_s - uv) is the pair influence under the random law
at rate s^2.
(b) (split) E[Delta_v(s)] - s sum_u E[I_uv(s)] = SX_v(s) + MC_v(s), with the star excess
    SX_v(s) = E[Delta_v(s)] - s sum_u E[I^K_uv(s)]   (I^K = pair influence of uv under the planted law at rate s)
and the measure change MC_v(s) = s sum_u (E[I^K_uv(s)] - E[I_uv(s)]). SX_v is the effect of adding the whole star at v at once
minus the sum of its single-pair effects: by telescoping along the star's pairs it is a sum of mixed differences of pairs
sharing the vertex v (cherries at v) and higher, with no union bound. MC_v compares single-pair influences under the planted
and the random law at the same rate: it has the same structure one level down (the planted law differs from the random one
only by vertex-star correlations), so (a) can be iterated.
[Auditor note, run 78: (b) as displayed predates the round 1238 correction: with the product-measure influences the
identity is E[Delta_v] - s (1 - p') sum_u E[I_uv] = SX_v + MC_v with the factor (1 - p') in SX_v and MC_v as well, and I^K
must be read as E[D_uv(Y) | uv not in W] at the planted graph. The exact and unambiguous form of the split is Lemma SXC (b),
Section 99, which was checked by exhaustive enumeration. See Auditor revision, run 78, item 2.]
Proof. (a) F and G are differentiable in s; by Russo's formula for the product measure on vertex indicators,
F'(s) = sum_v E[m(W + E(K_s + v)) - m(W + E(K_s - v))]; for pair indicators at rate s^2, G'(s) = 2s sum_e E[I_e(s)] =
s sum_v sum_{u != v} E[I_uv(s)] (each pair counted at both endpoints); F(0) = G(0) = E m(W); integrate from 0 to a.
(b) is a rearrangement. []
Scale check (second order). The star at v under rate s has about s n pairs; SX_v is to leading order sum over pairs of
star pairs of the mixed difference J_(uv, u'v), i.e. about C(s n, 2) times the average cherry mixed difference J_ch.
Integrating, int_0^a sum_v C(s n, 2) J_ch ds = J_ch n * n^2 a^3 / 6 = kappa^3 J_ch / 6. So the per-slice target tau/N requires
J_ch <= 6 tau / (kappa^3 N): the cherry condition of Lemma NOC (R299 (c)), now obtained from an exact identity in which a
whole star enters at once (so F173's union-bound blow-up does not occur: the Poisson number of star pairs is integrated
exactly inside Delta_v).
Bearing: direct: (SPR) is reduced exactly to per-vertex star-excess and measure-change terms; at second order this is the
averaged cherry mixed-difference bound J_ch <= 6 tau/(kappa^3 N) for polynomial-size monotone circuits (open). For degree
functions SX_v is the convexity of the degree-threshold in the number of added pairs at v, which is the second-order degree
effect of Sections 91 and 94.

## 98. Round 1238 (item 66): exact star excess and measure change at n = 6 (computation); correction of Lemma VB
Computation (experiments/s41/r1238_star_excess.py, r1238_out.txt; n = 6 (15 pairs), exact enumeration over all W and all
K; p = 0.4, vertex rate a = 0.5, q_2 = 0.25, p' = 0.2; 30-point Gauss-Legendre in s). The first run, with Lemma VB as first
written, had identity errors of order 1e-2 to 1e-1; adding the missing factor (1 - p') (correction noted in Section 97)
gives identity errors <= 2e-14. Results (F(a) - G(a) = planted minus matched-random probability; SX, MC integrated):
  maxdeg >= 4:  F - G = +0.042251, SX = +0.081043, MC = -0.038791 (Pr_random[m] = 0.3739)
  maxdeg >= 5:  +0.065176, +0.032848, +0.032328 (0.0578)
  triangle:     +0.110051, +0.235381, -0.125329 (0.6134)
  K4:           +0.302794, +0.206225, +0.096568 (0.0497)
  random DNF A (5 terms, 2-4 pairs): +0.004736, +0.019681, -0.014945 (0.2644)
  random DNF B (10 terms, 3-5 pairs): +0.051550, +0.060596, -0.009045 (0.1904)
  random DNF C (3 terms, 2-3 pairs): +0.030720, +0.046159, -0.015439 (0.3174)
Reading. (i) The star excess is positive in all seven cases, including OR-dominated DNFs: adding a whole star at once
completes multi-pair terms that single pairs cannot (complementarity inside terms dominates substitution between terms),
so a gate-by-gate sign argument (AND positive, OR negative) does not separate the cases. (ii) The measure change is negative
for frequent events (Pr[m] >= 0.19: planted laws make single-pair influences smaller, the star having already completed
structure) and positive for rare clique-like events (maxdeg >= 5, K4). (iii) At this tiny size the planted law is far from
the matched random one (q_2 = 0.25), so the numbers calibrate signs, not the asymptotic scale.
Bearing: calibration of R303 (identity confirmed after correction; star excess positive throughout; the measure change
partly cancels it for frequent events).

## 99. Round 1239 (item 66): the star excess is a sum of cherry second differences at the partially built star (Lemma SXC, R304)
Setting as in Lemma VB (R303, corrected). For a vertex v and rate s write Y_v = W + E(K_s - v) (the planted graph without v's
star) and S_v = {uv : u in K_s - v, uv not in W} (the star that v brings), listed in any order e_1, ..., e_j. For a graph G and
pairs e, f put D_e(G) = m(G + e) - m(G) and D2_{f,e}(G) = D_e(G + f) - D_e(G) (second difference).
Lemma SXC. (a) Delta_v = m(Y_v + S_v) - m(Y_v) = sum_i D_{e_i}(Y_v) + sum_{h < i} D2_{e_h, e_i}(Y_v + e_1 + ... + e_(h-1)).
(b) Hence, exactly,
    sum_v ( E[Delta_v(s)] - s (1 - p') sum_u E[I_uv(s)] ) = sum_v CH_v(s) + sum_v MC'_v(s),
    CH_v(s) = E sum_{h < i} D2_{e_h, e_i}(Y_v + e_1 + ... + e_(h-1))                       (cherries at v, all orders),
    MC'_v(s) = s (1 - p') sum_{u != v} ( E[D_uv(Y_v) | u in K_s, uv not in W] - E[D_uv(X_q - uv)] ),  X_q ~ G(n, p' + (1 - p') s^2).
(c) |CH_v(s)| <= E[C(|S_v|, 2)] * J_abs(v, s) with |S_v| ~ Bin(n - 1, s (1 - p')) given v, so E C(|S_v|, 2) = C(n - 1, 2) s^2 (1 - p')^2, and
    J_abs(v, s) the average over ordered cherries (uv, u'v) of E|D2| at the intermediate graphs. Integrating,
    int_0^a sum_v |CH_v| ds <= (1 - p')^2 kappa^3 J_abs / 6 (1 + O(1/n)), J_abs = sup_{s <= a} average_v J_abs(v, s).
Proof. (a) Telescoping along the star: m(Y + S) - m(Y) = sum_i D_{e_i}(Y + e_1 + ... + e_(i-1)) and
D_{e_i}(Y + e_1 + ... + e_(i-1)) - D_{e_i}(Y) = sum_{h < i} [D_{e_i}(Y + e_1 + ... + e_h) - D_{e_i}(Y + e_1 + ... + e_(h-1))]
= sum_{h < i} D2_{e_h, e_i}(Y + e_1 + ... + e_(h-1)). (b) Take expectations; E sum_{e in S_v} D_e(Y_v) = sum_u Pr[u in K_s, uv not in W]
E[D_uv(Y_v) | u in K_s, uv not in W] = s (1 - p') sum_u E[...], and E[I_uv] = E[D_uv(X_q - uv)] for the product measure. (c) Count
ordered pairs h < i and average. [] (The decomposition is exact for every ordering of the star; CH collects all
interactions within the star, MC' compares single-pair increments at the planted graph without v, given u planted, with
those under the matched random law.)
Consequence. The per-slice target tau/N follows from (i) J_abs <= 6 tau / ((1 - p')^2 kappa^3 N) (averaged absolute cherry
second difference: the cherry condition of R299 / R303 in absolute form) and (ii) a bound int sum_v |MC'_v| <= tau/N. Term (ii)
is a single-pair comparison between the planted law (conditioned on u in K) and the random law; the planted law differs from
the random one by star correlations, so (ii) has the same structure one level down and can be expanded again.
Bearing: direct: the star excess is reduced, exactly and without union bounds, to absolute cherry second differences at
partially built stars plus a single-pair measure-change term. Open: both bounds for polynomial-size monotone circuits.

## 100. Round 1240 (item 66): the absolute cherry bound fails for the max-degree threshold (F174); the budgeted (relative) form of the condition (Lemma RCH, R305)
(1) The absolute bound is false (F174). For m = [max degree >= theta] with theta at the median of the maximum (n Pr[deg >= theta]
about ln 2), a cherry (uv, u'v) at v has |D2| = 1 when v is at degree deficit 1 (substitution: either pair suffices, D2 = -1)
or deficit 2 (complementarity: both needed, D2 = +1), the two new pairs absent and no other vertex at or above theta. With
f(j) = Pr[deg v = theta - j] about (z/sigma) Pr[deg v >= theta] about 0.69 z/(sigma n), z about sqrt(2 log n), sigma = sqrt(n p(1-p)):
    J_abs about (1 - p)^2 (f(1) + f(2)) * 1/2 = Theta(sqrt(log n) / (sigma n)) = Theta(sqrt(log n) / n^(3/2)),
against the required 6 tau/((1-p')^2 kappa^3 N) = Theta(tau/(kappa^3 n^2)): too large by a factor Theta(kappa^3 sqrt(n log n)/tau).
The signed cherry term cancels at first order (f(2) - f(1) about f z/sigma), leaving CH about kappa^3 (1 - p)^2 f z/(6 sigma) =
Theta(kappa^3 log n / n^2) per unit, i.e. N * CH = Theta(kappa^3 log n): still above tau = (log N)^(o(1)), consistent with the
one-density defect of r1234 (N * defect 7841 to 179100 at n = 200 to 10^5, growing). So at delta = 0 the cherry condition fails
already for max degree even with signs; absolute values make it fail polynomially.
[Auditor note, run 78: constants only. J_abs of Lemma SXC (c) is an average over cherries of S_v, whose pairs are already
absent from W, so the factor (1 - p)^2 in the display belongs to E C(|S_v|, 2) and is counted twice here; and the signed
term carries the factor 1/2 ('no other vertex at or above theta') that the absolute term has. The orders Theta(.) and the
conclusion (F174) are unaffected. See Auditor revision, run 78, item 4.]
(2) Budgeted form. With the density budget of Lemma RDOM the comparison is against G(n, p + delta), not G(n, p).
Lemma RCH. For delta >= 0, with F_m(q) = E m(G(n, q)) and I_q(m) = F_m'(q) = sum_e Inf_e^q(m) (Russo):
    Pr[m(W + E(K))] - Pr[m(G(n, p + delta))] = int_0^a sum_v (CH_v + MC'_v) ds - int_p^{p+delta} I_q(m) dq,
so (SPR) with budget delta holds as soon as int sum_v (CH_v + MC'_v) ds <= tau/N + delta min_{q in [p, p + delta]} I_q(m).
With delta = tau Delta / N (the largest budget Lemma RDOM allows at cost tau/N) the condition reads
    N * int sum_v (CH_v + MC'_v) ds <= tau (1 + Delta min_q I_q(m)).
Proof. Lemma VB / SXC give the first difference against G(n, p); F_m(p + delta) - F_m(p) = int I_q dq >= delta min I_q. []
Reading. The allowance grows with the total influence of m: for m with I(m) large the cherry excess may be correspondingly
large. Total influence of a monotone function is at most of order sqrt(N) (maximised by majority at p = 1/2; C_p sqrt(N) at
level p), so the relative allowance is at most of order tau Delta sqrt(N)/N. For max degree, I(m) is of order n f n (1 - p) =
Theta(sqrt(n log n)) (each vertex near the top has about n(1 - p) pivotal absent pairs), so the allowance is
tau Delta Theta(sqrt(n log n)) against N * CH = Theta(kappa^3 log n): satisfied once sqrt(n) >> kappa^3 sqrt(log n)/(tau Delta),
the same n >> (log n)^7 regime as Sections 91 and 94. (The budget delta = tau Delta / N corresponds to a fraction of a pair, not
to the 'hundreds of pairs' of r1234: the relative form shows that a sharp function with large I(m) is absorbed by a tiny
density shift, which is exactly what r1234's large-dN table did not capture at small n.)
Literature: monotone total influence <= Inf(MAJ) ~ sqrt(2N/pi) at p = 1/2 and C_p sqrt(N) at level p (O'Donnell, Analysis of
Boolean Functions; Garban-Steif, Lectures on noise sensitivity, Exercise III.5); Russo-Margulis formula.
Bearing: direct: (SPR) reduces to the relative cherry condition N * int (CH + MC') <= tau (1 + Delta I(m)); absolute and
budget-free forms are refuted by max degree (F174).

## 101. Round 1241 (item 66): star-local functions against the relative condition of Lemma RCH (computation and heuristic)
Computation (experiments/s41/r1241_star_local.py, r1241_out.txt; exact binomials; p = 0.55, Delta = 0.1, tau = 1; binomial
planting a = kappa/n; planted Pr = (1 - a) T(p') + a T(p' + (1 - p') a), random T(p); worst ratio over thresholds of
N * (planted - random) at delta = 0 against the RCH allowance 1 + Delta I(m)):
  single-vertex threshold [deg(1) >= th]: worst ratio 266.9 (n = 100), 674.8 (1000), 760.4 (10^4), 592.2 (10^5), 382.9 (10^6);
  max N * defect 331.3, 1250, 2906, 5466, 9165;
  [|N(1) cap A| >= th], |A| = n/kappa: ratios 14.64, 34.7, 44.91, 42.06, 30.53; |A| = sqrt(n): 35.45, 32.46, 20.35, 9.889, 4.07.
Heuristic formula. For a single-vertex star threshold with tail T(theta) and gain g = kappa(1 - p) of a planted vertex, the
planted-minus-random difference is a T(theta) (g z / sigma)^2 / 2 to second order (first orders matched), the allowance is
1 + Delta n T z/sigma, and the worst threshold (allowance about 2) gives ratio about kappa^3 (1 - p)^2 z / (4 Delta sigma), with
sigma = sqrt(n p (1 - p)): about 463 at n = 10^6 (computed 382.9). Hence star-local functions satisfy the RCH condition only
for sqrt(n) >> kappa^3 z / Delta, i.e. n >> (log n)^7 times constants (about n >= 10^15 for these parameters); the ratio decays
like (log n)^3.5 / sqrt(n), the same rate as Sections 91, 94 and 100. Variants restricted to a fixed set A are smaller and
decay (|A| = sqrt n: 35.45 -> 4.07).
[Auditor note, run 78: the five single-vertex rows were recomputed exactly with the standard library (same thresholds,
N * defect, allowances and ratios). In the heuristic the ratio is N * defect / allowance = kappa^3 (1 - p)^2 z / (4 Delta sigma)
* (1 - 1/allowance), with z the standardised worst threshold (z = 2.40 and allowance 5.50 at n = 10^6, not allowance 2):
452.5 * 0.818 = 370.2 against the exact 382.9. Rate and conclusion unchanged.]
Reading. No star-local candidate violates the relative condition asymptotically; all violate it at computable sizes by up to
about 760 (single-vertex degree threshold), with the universal second-order rate kappa^3 z/(Delta sigma). A violation would
need a polynomial-size monotone function whose second star derivative exceeds its first edge derivative by much more than the
degree scale sigma (sharpness at scale O(1) in one vertex's degree while the global influence stays small); for degree-sequence
functions the binomial smoothing at scale sigma prevents this.
Bearing: calibration for (SPR) / C1229 (no asymptotic counterexample among star-local functions; the binding rate is
(log n)^3.5 / sqrt(n)).

## 102. Round 1242 (item 66): single-star functions: an exact second-order bound (Lemma STAR, R306) and why it is only polylog-tight
Setting: binomial planting a = kappa/n, density matching p = p' + (1 - p') a^2. Let g be a monotone function of the star of one vertex
v (the M = n - 1 pair variables at v) and phi_g(q) = mu_q(g) (product measure of density q on the star).
Lemma STAR. (a) Under the planted law the star of v is distributed as the mixture (1 - a) mu_{p'} + a mu_{q1}, q1 = p' + (1 - p') a,
whose mean density is (1 - a) p' + a q1 = p; under the random law it is mu_p. Hence
    Pr_planted[g] - Pr_random[g] = (1 - a) phi(p') + a phi(q1) - phi(p),
    |Pr_planted[g] - Pr_random[g]| <= (1/2) a (1 - a) (q1 - p')^2 sup_{[p', q1]} |phi''| = (1/2) a^3 (1 - a) (1 - p')^2 sup |phi''|.
(b) For every monotone g on M bits, |phi''(q)| <= M phi'(q) / (q (1 - q)).
(c) Consequently N |Pr_planted[g] - Pr_random[g]| <= kappa^3 (1 - p')^2 sup_q phi'(q) / (4 q (1 - q)) (1 + o(1)), i.e. at most
    kappa^3 / (4 q (1 - q) Delta) times the RCH allowance Delta I(g): a polylog factor, not o(tau).
    [Auditor note, run 78: the first clause is proved, with the sup over q in [p', q1]. The 'i.e.' clause is FALSE as
    stated: I(g) = phi'(p) is taken at p, while the sup is over [p', q1], and phi' can change by a factor n^Theta(1) on that
    interval (length kappa (1 - p')/n; by (b) only phi'(q) <= phi'(p) exp(M |q - p| / (q (1 - q)))). Counterexample: g = AND of
    (almost) the whole star: at n = 1000, kappa = 30, N |defect| = 5.0e6 * kappa^3 phi'(p) / (4 p (1 - p)), both sides of order
    1e-245. Against the full allowance tau (1 + Delta I) the clause is harmless there (the '1' dominates) and no violation
    was found in the family AND(B pairs) AND [threshold on the rest]; in general the clause needs
    sup_[p', q1] phi' <= C (1 + phi'(p)), which is not proved. See Auditor revision, run 78, item 6.]
Proof. (a) Given v not in K (probability 1 - a) the star pairs are present independently with probability p'; given v in K each
pair to K is added, so each star pair is present independently with probability p' + (1 - p') a (the other endpoint is in K
with probability a, independently). The mixture has the stated mean; E phi(Q) - phi(E Q) = (1/2) E[phi''(xi)(Q - EQ)^2] for the
two-point variable Q. (b) Russo: phi'' = sum_i sum_{j != i} E[D_j D_i g]; for h = D_i g in {0, 1}, D_j h != 0 needs h = 1 at
x^{j = 1} or at x^{j = 0}, so E|D_j h| <= E[h] (1/q + 1/(1 - q)) = E[h]/(q(1 - q)); sum over j and i with sum_i E[D_i g] = phi'. (c)
Multiply (a) by N = n^2/2 with a^3 = kappa^3/n^3 and M = n - 1. []
Comparison with the true size. For the degree threshold [deg v >= theta] the computed ratio (r1241) is kappa^3 (1 - p)^2 z/(4 Delta
sigma), smaller than (c) by the factor z/(sigma) * q(1 - q) ~ sqrt(log n / n): the crude bound (b) on phi'' (worst case AND-like
functions, phi''/phi' up to M/q) loses exactly the binomial smoothing. AND-type single-star functions [B subset of N(v)] have
phi''/phi' = (|B| - 1)/q but probability q^|B|, so their absolute defect N * defect ~ kappa^3 |B|^2 q^|B| / n is negligible.
What would close the single-star case: a bound phi''(q) <= C phi'(q) sqrt(M log(1/phi'(q)))/(q(1-q)) (sharp-threshold type, the
second derivative controlled by the first at the scale of the threshold window) or the absolute form 'phi'' large only where
phi is tiny'. Literature: threshold-interval results for monotone functions (Friedgut-Kalai; Bourgain-Kalai; window length
Theta(1/sqrt M) for majority) suggest such bounds but are not stated for phi''.
Bearing: direct (rigorous single-star bound, tight up to polylog; isolates the remaining analytic gap: a second-derivative
sharp-threshold inequality).

## Auditor revision (2026-12-06, second AI audit, run 78: Sections 96 to 102, rounds 1236 to 1242)
Scope: Sections 96 to 102 (R302 SMON, F173, R303 VB as corrected in round 1238, R304 SXC, F174, R305 RCH, r1241, R306 STAR).
Original text unchanged except for four bracketed annotations (Sections 97, 100, 101, 102). Computations r1236 and r1238
were not rerun as scripts (they need numpy / scipy); the four n = 6 values of Section 98 that the audit recomputed
independently agree to 6 digits, and r1241 (single-vertex rows) was recomputed exactly. Script:
audits/scripts/audit_r1236_r1241_star_identities.py (modes exact, deg, n6, star). Details:
audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 78.
1. Lemma SMON (R302): no gap found. Rederived: on {m(W) = 0}, {m(W + E(K)) = 1} is contained in {E(K) meets C_1(W)} union
   {E(K) misses C_1(W) and contains some F in M_2(W)} (a minimal completion inside E(K) - W is a single pair of C_1 or a set
   of M_2); Harris on the decreasing events {e not in E(K)}; {Z meets C_1} subset of {m(W + Z) = 1}; Pr[F subset of E(K)] =
   (kappa/n)^(v(F)). Exhaustive check on 5 vertices (15 monotone functions, 2 parameter sets): lhs <= line 1 <= line 2 always.
   The left side is often negative (for example max degree >= 3, edge count, random up-sets), so SMON is one-sided
   information only. F173 (factor e^lambda of the union bound): reading agreed, r1236 not rerun.
2. Lemma VB (R303): (a) in the corrected form: no gap found (F'(s) and G'(s) = 2 s (1 - p') sum_e Inf_e at density
   q(s) = p' + (1 - p') s^2 checked pointwise by finite differences, error 7e-10; the integral identity by Simpson, error
   1e-11). MINOR: (b) as displayed still lacks the factor (1 - p') and leaves I^K ambiguous (annotation); it is superseded
   by Lemma SXC (b).
3. Lemma SXC (R304): no gap found. (a) checked for two orderings of every star on 5 vertices (assertion, all W, K, v);
   (b) checked with MC'_v computed from its conditional definition (error 9e-15); E C(|S_v|, 2) = C(n - 1, 2) s^2 (1 - p')^2
   (error 2e-13). (c) is a definition of J_abs (the size-biased average of E|D2| over cherries of S_v at the intermediate
   graphs), so it has no content beyond the count; the display is correct with that reading.
   Remark on Section 98 (i): 'star excess positive in all seven cases' is not a general fact: for a submodular m (an OR of
   single pairs, [e >= 1]) every D2 is <= 0, hence CH_v <= 0.
4. F174 and Lemma RCH (R305): no gap found. RCH is VB + SXC + Russo; with delta = tau Delta / N the RDOM total is
   2 tau / N and the condition N * int <= tau (1 + Delta min I_q) follows (identity checked for delta = 0, 0.01, 0.1).
   MINOR: constants in F174 (1) (annotation). The max-degree orders (J_abs, N * CH = Theta(kappa^3 log n),
   I = Theta(sqrt(n log n))) were rederived by hand only, not computed.
5. Section 101 (r1241): single-vertex rows reproduced exactly; heuristic constant corrected by the factor (1 - 1/allowance)
   (annotation). The set-restricted rows were not recomputed.
6. Lemma STAR (R306, Section 102, pushed during this run): (a), (b) and the first clause of (c): no gap found (two-point
   Jensen remainder with Var Q = a (1 - a)(1 - p')^2 a^2; E|D_j h| <= E[h](1/q + 1/(1 - q)); the proved bound was never
   exceeded on the family AND(B pairs) AND [at least th of the others], n = 200 and 1000: largest ratio 0.027).
   ERROR in the 'i.e.' clause of (c) (comparison with the RCH allowance Delta I(g)): the sup over [p', q1] is replaced by
   the value at p. Counterexample: AND of 20 fixed star pairs and at least 979 of the other 979 pairs (the whole star) at n = 1000: N |defect| is 5.0e6 times
   kappa^3 phi'(p) / (4 p (1 - p)) (magnitudes 1e-245). Correct statement: N |defect| <= kappa^3 (1 - p')^2
   sup_[p', q1] phi' / (4 q (1 - q)) (1 + o(1)); it is at most kappa^3 / (4 q (1 - q) Delta) times Delta I(g) when phi' varies by
   a bounded factor on [p', q1], which holds for degree thresholds (window 1/sqrt(n) >> kappa/n). Against the full
   allowance tau (1 + Delta I) no violation was found in that family (largest N |defect| / (kappa^3 (1 + Delta I) / (4 p (1 - p)
   Delta)) = 0.003, at the degree threshold of r1241). What is missing for the clause in general:
   sup_[p', q1] phi' <= C (1 + phi'(p)) for monotone single-star g. The bearing 'tight up to polylog' should be read with
   this restriction.
Verdict: second AI audit: no gap found for R302, R303 (a), R304, R305; R306 (a), (b), (c) first clause no gap found, the
comparison clause of (c) false as stated (harmless counterexample), restricted statement given above.

## 103. Round 1243 (item 66): the triangle-closing signal is second order; a second-derivative sharp-threshold conjecture (C1243) and its consequence for single stars (Proposition D2S, R307)
(a) Local triangle counts (analytic). Let T_v = e(G[N(v)]) (mean about n^2 p^3/2, standard deviation of order n^(3/2)). A planted
vertex v gains about kappa(1 - p) neighbours, each bringing about n p^2 edges into N(v): a shift g_T of order kappa n p^2 (1 - p),
i.e. g_T / sd(T_v) of order kappa / sqrt(n), the same relative size as the degree gain kappa(1 - p)/sigma. The clique-specific part
(the C(kappa - 1, 2)(1 - p) planted edges among the planted neighbours) is of order kappa^2, i.e. kappa^2 / n^(3/2) in standard units:
negligible against the star effect. Codegrees of planted pairs gain kappa - 2 against a standard deviation of order sqrt(n): again
relative size kappa / sqrt(n). So triangle-closing among planted vertices does not create a new order of signal for local
statistics: thresholds of max T_v and of max codegree fall under the same second-order rate kappa^3 z/(Delta sigma) as degree
thresholds (Sections 91, 100, 101). (No new simulation: the 1/N-scale differences are below Monte Carlo resolution at n <= 2000.)
(b) Conjecture C1243 (second-derivative sharp-threshold inequality). There is an absolute C such that for every monotone
g: {0,1}^M -> {0,1} and q in (0, 1), with phi(q) = mu_q(g),
    |phi''(q)| <= C phi'(q) sqrt( M log(e / phi'(q)) ) / (q (1 - q)).
Checks (orders): thresholds [Bin(M, q) >= theta] at standardised offset z: phi''/phi' about z sqrt(M)/(sqrt(q(1-q)) q(1-q))... of the
order z sqrt(M)/(q(1-q)) up to constants, with log(e/phi') >= z^2/2 - O(log M): consistent; AND of M bits: phi''/phi' = (M - 1)/q,
log(e/phi') about M log(1/q): RHS about M sqrt(log(1/q))/(q(1-q)): consistent; tribes of width w about log M: phi''/phi' of order w/q
<< sqrt(M): consistent; dictators: phi'' = 0. Literature (web search): the Margulis-Russo formula links phi' to total influence;
sharp-threshold theory (Friedgut-Kalai, Bourgain, Keevash-Lifshitz-Long-Minzer 'hypercontractivity for global functions and
sharp thresholds') controls phi' and threshold windows, but no statement for phi'' in this form was found.
Proposition D2S (conditional; registered as R307). Assume C1243. Then for every monotone function g of the star of one vertex,
    N |Pr_planted[g] - Pr_random[g]| <= C kappa^3 (1 - p')^2 phi' sqrt(log(e/phi')) / (4 q (1 - q) sqrt(n)) (1 + o(1)),
so the RCH condition N * defect <= tau (1 + Delta phi') holds for all such g as soon as sqrt(n) >= C' kappa^3 sqrt(log n) / (tau Delta)
(when phi' >= n^(-O(1)); when phi' is smaller the left side is itself tiny). [Correction after audit run 78, item 6: phi' and
log(e/phi') on the right are the values at the maximising point of [p', q1], while the RCH allowance uses phi' on [p, p + delta];
the comparison needs sup_[p', q1] phi' <= C (1 + phi'(p)), which holds when phi' varies by a bounded factor on the window
(degree thresholds) but not for all monotone single-star g.] Proof: Lemma STAR (a) with |phi''| from C1243, M = n - 1,
a^3 N = kappa^3 / (2n). []
Bearing: direct (conditional): the single-star case of (SPR) follows from one analytic inequality (C1243); the triangle-closing
signal adds no new order for local statistics.

## 104. Round 1244: exhaustive test of C1243 for M <= 6 (computation); corrected form C1243'; closing item 66
Computation (experiments/s41/r1244_c1243_search.py, r1244_out.txt and r1244b_out.txt; all monotone Boolean functions on M <= 6
variables, 7,828,354 for M = 6, reduced to 553 distinct level-count vectors; phi, phi', phi'' exact; 197-point q grid).
(1) C1243 as stated is ill-posed: log(e/phi') is negative when phi' > e (e.g. AND of M bits near q = 1, OR near q = 0), and the
ratio blows up; max of |phi''| q(1-q) / (phi' sqrt(M log(e/phi'))) over the grid (where defined): 0.4088 (M = 2), 0.9158 (3), 1.568 (4),
1.979 (5), 2.121 (6), at AND / OR. F175 records this.
(2) Corrected form. With L(phi') = 1 + max(0, log(1/phi')) in place of log(e/phi'):
    max over monotone g on M bits and q of R = |phi''(q)| q (1 - q) / (phi'(q) sqrt(M L(phi'(q)))):
    0.0000 (M = 1), 0.4088 (2), 0.5319 (3), 0.5866 (4), 0.6142 (5), 0.6292 (6);
    maximisers: AND of all M bits (M = 3, 4, 6), the symmetric OR-like vector (0, 5, 10, 10, 5, 1) (M = 5), AND of 2 bits (M = 2).
For AND of M bits, R = (M - 1)(1 - q) / sqrt(M (1 + log^+(1/(M q^(M-1))))), bounded by an absolute constant uniformly in M
(at constant q it is about (1 - q)/sqrt(log(1/q)) <= 1; for q = 1 - c/M it is about c/sqrt(M)); thresholds and tribes have
R = O(1) by the order checks of Section 103.
Conjecture C1243' (corrected). There is an absolute constant C (numerically C >= 0.6292 is needed) such that for every monotone
g on M bits and q in (0, 1): |phi''(q)| q (1 - q) <= C phi'(q) sqrt(M (1 + log^+(1/phi'(q)))).
R307 is restated with C1243' (the factor sqrt(log(e/phi')) becomes sqrt(1 + log^+(1/phi'))); its conclusion is unchanged.
Closing summary of item 66 (rounds 1235-1244). Results: R301 (SDNF: Harris domination of single-pair completions; audit 77 no
gap), R302 (SMON, all monotone functions; audit 78 no gap), R303 (VB, exact vertex-exposure identity, corrected; audit 78 no
gap), R304 (SXC, star excess = cherry second differences; no gap), R305 (RCH, budgeted relative condition; no gap),
R306 (STAR, single-star functions; comparison clause restricted after audit 78), R307 (D2S, conditional on C1243 / C1243').
Failed: F173 (union bound over multi-pair completions), F174 (absolute / budget-free cherry conditions), F175 (C1243 ill-posed
as stated). Computations r1236-r1244. Status of (SPR): proved for single-pair completions (all monotone functions) and for
sparse DNFs; reduced exactly to cherry excess plus measure change; the relative condition holds asymptotically for every
star-local family tested (rate (log n)^3.5/sqrt(n)); single-star case conditional on C1243'. Open: multi-vertex functions
(measure change MC'), C1243', hypothesis (S).

## 105. Round 1245 (item 67): C1243' fails for thresholds (F176); corrected C1243'' (log(M/phi'^2)) survives all tests
Computations (experiments/s41/r1245_c1243p_families.py, r1245_out.txt; r1245_families_Lpp.py, r1245_Lpp_out.txt;
r1245_exhaustive_Lpp.py, r1245_exh_out.txt; mpmath at 60 digits, rechecked at 400 digits where phi is within 1e-60 of 1).
(1) C1243' (L = 1 + log^+(1/phi')) fails for thresholds. For [Bin(M, q) >= theta] at standardised offset z,
phi' ~ sqrt(M) phi_N(z)/sqrt(q(1-q)) >= 1 while |z| <= sqrt(log M), so L = 1 and the ratio is about |z| sqrt(q(1-q)), which grows like
sqrt(log M): computed 1.1698 at M = 400, theta = 200, q = 0.44 (z about 2.4; prediction 2.4 * 0.496 = 1.19), versus 0.4590 at M = 100,
theta = 50. (The value 1.2164 at M = 400, theta = 100, q = 0.69 in r1245_out.txt is a precision artefact: phi is within 1e-70 of 1
there and 60 digits do not resolve its derivatives.) F176.
    [Auditor note, run 79: MINOR. The value 0.4590 at M = 100, theta = 50 is the C1243'' ratio (r1245_Lpp_out.txt); the C1243' ratio
    there is 0.9702 on the author's grid (r1245_out.txt), 1.0004 on a grid of step 0.001. The growth of the C1243' ratio for
    theta = M/2 recomputed from closed forms: 1.0004 (M = 100), 1.1698 (400), 1.3067 (1600), 1.4335 (6400). F176 stands.]
(2) Corrected Conjecture C1243''. |phi''(q)| q (1 - q) <= C phi'(q) sqrt(M (1 + log^+(M / phi'(q)^2))).
For thresholds: in the Gaussian range M/phi'^2 is about e^(z^2) q(1-q)/(2 pi), so the ratio is about |z| sqrt(q(1-q))/sqrt(1 + z^2) <= 1/2;
    [Auditor note, run 79: MINOR misprint. M/phi'^2 is about 2 pi q(1-q) e^(z^2) (phi_N(z)^(-2) = 2 pi e^(z^2)); checked at
    M = 6400, theta = 3200, q = 0.48: 40873 against 44640, while the printed expression gives 1131. The ratio is then about
    |z| sigma / sqrt(1 + log^+(2 pi sigma^2 e^(z^2))), still at most 1/2 up to lower-order terms (computed maxima up to
    M = 25600: 0.4973).]
in the large-deviation range the ratio is |x - q| / sqrt(2 KL(x || q)) up to lower-order terms (x = theta/M), at most 1/2 by Pinsker.
For AND of M bits at constant q the ratio is about (1 - q)/sqrt(2 log(1/q)): bounded.
Exhaustive over all monotone functions with M <= 6: max ratio 0.3023, 0.3722, 0.4016, 0.4171, 0.4263 (M = 2..6).
Structured families (98 instances: tribes and dual tribes up to w = 8, t = 100; thresholds, x_1 AND / OR threshold for M = 20, 100, 400;
weighted thresholds M = 30, 200; recursive 3-majority depth <= 5; AND / OR of majorities): max 0.4904 (threshold M = 400, theta = 300),
after replacing the artefact point (recomputed at 400 digits: threshold theta = 100: 0.49032; x_1 OR threshold theta = 100: 0.48964).
Consequence for R307. With C1243'' the single-star bound reads N |defect| <= C kappa^3 (1 - p')^2 phi' sqrt(1 + log^+(n/phi'^2)) /
(4 q (1 - q) sqrt(n)): the logarithm is at most log n + 2 log^+(1/phi'), so the conclusion (RCH relative condition once
sqrt(n) >> kappa^3 sqrt(log n)/(tau Delta), with the window restriction of audit 78) is unchanged.
Bearing: direct (the analytic inequality behind single-star (SPR) is now in a form consistent with every test; constant about 1/2).

## 106. Round 1246 (item 67): Fourier form of C1243'' (Lemma FD2, R308); random DNF/CNF tests (computation); the Talagrand route loses sqrt(M) (F177)
Lemma FD2 (p-biased Fourier form). Let chi_S = prod_{i in S} (x_i - q)/sigma, sigma = sqrt(q(1 - q)), and g = sum_S ghat(S) chi_S under mu_q.
Then mu_{q+t}(g) = sum_S ghat(S) (t/sigma)^|S| exactly, hence
    phi'(q) = (1/sigma) sum_i ghat({i}),   phi''(q) q (1 - q) = 2 sum_{|S| = 2} ghat(S),
and C1243'' is equivalent to the signed level-2 inequality
    | sum_{|S| = 2} ghat(S) | <= (C/2) (W_1 / sigma) sqrt( M (1 + log^+( M sigma^2 / W_1^2 )) ),   W_1 = sum_i ghat({i}) (>= 0 for monotone g).
Proof. E_{q+t}[(x_i - q)/sigma] = t/sigma and the coordinates are independent, so E_{q+t} chi_S = (t/sigma)^|S|; differentiate at t = 0. []
Talagrand route (F177). Talagrand's lemma bounds the level-2 Fourier weight of a monotone function by its level-1 weight (sum of
squares), with p-biased versions (Keller-Kindler; Keller, 'A simple reduction from a biased measure'). Combined with Cauchy-Schwarz,
|sum_{|S|=2} ghat(S)| <= sqrt(C(M,2)) (sum_{|S|=2} ghat(S)^2)^(1/2) <= C M W_1 sqrt(log(e/W_1^(2))) (using sum_i ghat(i)^2 <= W_1^2),
i.e. |phi''| q(1-q) <= C' M phi' sqrt(log): the order M of Lemma STAR (b), not sqrt(M). Any route through squared level-2 weight loses
the sign cancellation that C1243'' needs (for thresholds the level-2 coefficients all have the same sign but their sum is only
sqrt(M) times W_1 because each is of size W_1 / M^(3/2) ... the cancellation is between the number of pairs and their size, which
Cauchy-Schwarz over C(M,2) pairs does not see). A signed level-2 inequality is needed.
    [Auditor note, run 79: ERROR in this explanation (the general statement 'the chain as written gives only order M' stands).
    For thresholds all level-2 coefficients are EQUAL, so Cauchy-Schwarz over the C(M,2) pairs is an equality and loses
    nothing. The factor sqrt(M) is lost in the step sum_i ghat(i)^2 <= W_1^2: for thresholds sum_i ghat(i)^2 = W_1^2 / M.
    Keeping the true level-1 weight W^1 = sum_i ghat(i)^2 = sigma^2 sum_i Inf_i^2, the same route gives
        |phi''| q(1-q) <= 2 sqrt(K_T) M sqrt( W^1 log(e / W^1) ),
    and when all ghat(i) are equal (symmetric or transitive functions, in particular degree thresholds, the motivating case)
    this is 2 sqrt(K_T) sigma sqrt(M) phi' sqrt(1 + log(M / (sigma^2 phi'^2))): the form of C1243'' up to log(1/sigma^2) inside
    the logarithm, conditional on the q-biased Talagrand constant K_T. So 'any route through squared level-2 weight loses the
    sign cancellation' is false for equal-influence functions; in general the route loses the factor
    sqrt(M sum_i Inf_i^2) / sum_i Inf_i, between 1 and sqrt(M). Check (audit script, mode tal): for thresholds, M = 100 to
    102400, |sum_2| / (M sqrt(W^1 log(e/W^1))) stays bounded (1.76 down to 0.52), while the F177 chain is off by sqrt(M) exactly.
    See Auditor revision, run 79, item 3.]
Computation (experiments/s41/r1246_random_dnf.py, r1246_out.txt; random monotone DNFs and CNFs with up to 3M terms of random widths,
M = 12 (150 functions), 16 (150), 20 (60), exact level counts over all 2^M points): worst C1243'' ratio 0.4447 (M = 12), 0.4480 (16),
0.4125 (20), all at width-1-dominated (OR / AND-like) functions; below the exhaustive M <= 6 maximum 0.4263 only slightly above it.
Bearing: direct (exact Fourier reformulation of the analytic premise of single-star (SPR); the standard level-2 machinery is shown
insufficient; numerical support up to M = 20).

## 107. Round 1247 (item 67): Theorem PL1 (R309): C1243'' holds when phi' <= 1 and up to sqrt(1 + log M) in general, given the q-biased level-1 inequality
Hypothesis LV1(q). For every h: {0,1}^m -> {0,1} with mean mu = mu_q(h) in (0,1), W_1(h) := sum_j hhat(j)^2 <= K_q mu^2 log(e/mu),
with K_q min(q, 1-q) <= C_0. (Level-1 inequality for the q-biased cube; it follows from hypercontractivity of general product spaces,
whose constants depend on the minimum atom probability lambda = min(q, 1-q) (O'Donnell, Analysis of Boolean Functions, Ch. 10); the
dictator shows K_q >= (1-q)/(q log(e/q)), so the order 1/min(q,1-q) cannot be improved by more than a logarithm.)
Theorem PL1. Let g be monotone on M bits, phi(q) = mu_q(g), sigma^2 = q(1-q). Under LV1(q),
    |phi''(q)| q(1-q) <= sqrt(C_0 (1 - lambda)) sqrt(M) phi'(q) sqrt(log(e M / phi'(q))).
Consequently C1243'' holds (with C = 2 sqrt(C_0)) whenever phi'(q) <= 1, and in general up to the factor
sqrt(log(eM/phi') / (1 + log^+(M/phi'^2))) <= sqrt(1 + log M).
Proof. (i) Pivot indicators. For each i let h_i(x_{-i}) = g(x_{-i}, 1) - g(x_{-i}, 0) in {0,1} (monotonicity). Russo-Margulis:
phi'(q) = sum_i Inf_i, Inf_i = mu_q(h_i). (ii) Derivative of an influence. h_i does not depend on q, so by Lemma FD2 (R308) applied on
the M - 1 other coordinates, d/dq mu_q(h_i) = (1/sigma) sum_{j != i} hhat_i(j); hence phi'' = (1/sigma) sum_i sum_{j != i} hhat_i(j).
(iii) Cauchy-Schwarz over j (M - 1 terms, not C(M,2)) and LV1:
|sum_j hhat_i(j)| <= sqrt(M W_1(h_i)) <= sqrt(M K_q) Inf_i sqrt(log(e / Inf_i)). (iv) Jensen: F(x) = x sqrt(1 - log x) is concave on
(0,1] (F'' = -(1/(2x)) L^{-1/2} - (1/(4x)) L^{-3/2} < 0, L = 1 - log x), so sum_i F(Inf_i) <= M F(phi'/M) = phi' sqrt(log(eM/phi')).
(v) Multiply by sigma^2: |phi''| sigma^2 <= sigma sqrt(K_q) sqrt(M) phi' sqrt(log(eM/phi')), and sigma^2 K_q <= C_0 (1 - lambda).
For phi' <= 1: log(eM/phi') <= 1 + log(M/phi'^2). []
Why this beats F177. Cauchy-Schwarz is applied per pivot coordinate i over the M - 1 neighbours j, with the level-1 inequality for the
pivot indicator h_i (mean Inf_i) instead of the level-2 weight of g; the signed sum over i is never squared. Thresholds show the
remaining log loss is real for this method when phi' ~ sqrt(M)/sigma: there C1243'' allows phi' sqrt(M) and PL1 gives phi' sqrt(M log M).
Computation (experiments/s41/r1247_pivot_level1.py, r1247_out.txt; random monotone DNFs, their duals, and all thresholds; q in
{0.02, ..., 0.95}): max R = |phi''| q(1-q) / (sqrt(M) phi' sqrt(log(eM/phi'))) is 0.5653 (M = 8), 0.5791 (M = 10), 0.5890 (M = 12),
attained by OR / AND; empirical level-1 constant over all pivot indicators: max min(q,1-q) K_emp = 0.5981, 0.6217, 0.6377.
Bearing: direct. The analytic premise of single-star (SPR) (R307) is now proved, modulo the standard LV1, in the regime phi' <= 1, and
up to sqrt(1 + log M) in general. Open: whether D2S (R307) tolerates the extra sqrt(log M) (the per-slice target has only (log N)^{o(1)}
slack, so it does not automatically), or whether the phi' > 1 regime can be avoided in D2S (phi' > 1 means the star statistic is in its
sharp-threshold window).
    [Auditor note, run 79: (1) Theorem PL1: no gap found; the constant C = sqrt(C_0) suffices for phi' <= 1. (2) LV1 can hold
    only with C_0 >= 1 (slices [Bin(m, 1/2) = k], the pivot indicators of thresholds: the quotient tends to 2 min(q, 1-q);
    AND of m bits gives 1/(2 ln 2)), so the empirical 0.6377 is not the constant. (3) The 'Open' question is settled at the level of
    R307 AS STATED: log(eM/phi') <= 1 + log M + log^+(1/phi'), which is not larger than the bound 1 + log n + 2 log^+(1/phi') used in
    Section 105, so PL1 with LV1 gives the conclusion of Proposition D2S (RCH relative condition once sqrt(n) >= C' kappa^3
    sqrt(log n) / (tau Delta), same window restriction) without C1243''. Whether sqrt(log n) in that condition is affordable
    is a question about R307 itself, not about PL1. See Auditor revision, run 79, items 4 and 5.]

## 108. Round 1248 (item 67): single-star (SPR) without C1243'': window regularity from PL1 (Lemma WR) and Theorem SST (R310)
Question of round 1247: does D2S (R307) need |phi''| in the sharp-threshold window phi' > 1, where PL1 (R309) loses sqrt(log M)?
Answer: no. In D2S the bound enters as sup_[p', q1] |phi''| with M = n - 1; PL1 gives |phi''| q(1-q) <= C sqrt(M) phi' sqrt(log(eM/phi')),
and the resulting condition sqrt(n) >= C' kappa^3 sqrt(log n)/(tau Delta) already carries sqrt(log n) under C1243'' (Section 103):
for phi' >= n^(-K), log(eM/phi') = O(K log n) in both forms. The only remaining gap of D2S was the audit-78 restriction
sup_[p', q1] phi' <= C (1 + phi'(p)); it follows from PL1 itself.
Lemma WR (window regularity). Assume LV1 on [p', q1] and let sigma_*^2 = min_{[p', q1]} q(1-q), u(q) = log(eM/phi'(q)) (>= 1 since
phi' <= M), eta = C kappa / (2 sigma_*^2 sqrt(n)) with C from PL1. Then for q in [p', q1] (an interval of length <= kappa/n containing p),
    phi'(q) <= phi'(p) exp(2 eta sqrt(u(p)) + eta^2).
Proof. PL1 reads |u'| = |phi''|/phi' <= C sqrt(M u)/sigma^2, i.e. |d sqrt(u)/dq| <= C sqrt(M)/(2 sigma_*^2); integrate over length
<= kappa/n (M <= n): |sqrt(u(q)) - sqrt(u(p))| <= eta, so u(p) - u(q) >= -(2 eta sqrt(u(p)) + eta^2). []
Theorem SST (single-star (SPR), conditional on LV1 only; registered as R310). Let p' be fixed in (0,1), kappa = kappa(n) with
kappa^2 log n / n -> 0, K >= 1 fixed. For every monotone function g of the star of one vertex (M = n - 1 pairs):
(i) if phi'(p) >= n^(-K): N |Pr_planted[g] - Pr_random[g]| <= (1 + o(1)) C kappa^3 (1 - p')^2 phi'(p) sqrt(log(eM/phi'(p))) / (4 p (1-p) sqrt(n));
(ii) if phi'(p) < n^(-K): N |Pr_planted[g] - Pr_random[g]| <= C kappa^3 e^(3 eta^2) e M n^(-K/2) sqrt(log n) / (p (1-p) sqrt(n)) (1 + o(1)).
Hence the RCH single-star condition N * defect <= tau (1 + Delta phi'(p)) holds for all monotone single-star g once
sqrt(n) >= C' kappa^3 sqrt(K log n) / (tau Delta) and tau >= n^(2 - K/2). The o(1) terms are uniform in g.
Proof. Lemma STAR (a): N |defect| <= (1/2) a^3 N (1 - p')^2 sup |phi''| with a^3 N = kappa^3 (1 + o(1)) / (2n); PL1 with M = n - 1:
sup |phi''| <= C sqrt(n) sup [phi' sqrt(log(eM/phi'))] / sigma_*^2, and x sqrt(log(eM/x)) is increasing on (0, M].
(i) u(p) <= (K + 1) log n + 1, so 2 eta sqrt(u(p)) + eta^2 = O(kappa sqrt(log n / n)) -> 0: sup phi' <= (1 + o(1)) phi'(p) by WR, and
sigma_*^2 = p (1 - p)(1 + o(1)). (ii) Writing phi'(p) = eM e^(-u), WR gives sup phi' <= eM exp(-u + 2 eta sqrt(u) + eta^2)
<= eM exp(-u/2 + 3 eta^2) <= eM e^(3 eta^2) n^(-K/2), using 2 eta sqrt(u) <= u/2 + 2 eta^2 and u >= K log n; the log factor is
then at most sqrt(log(eM) + u) handled by the same exponential slack. []
    [Auditor note, run 79: MINOR (constant and wording in (ii)). The clean argument: X = sup phi' <= X_0 := eM e^(3 eta^2) n^(-K/2)
    and x sqrt(log(eM/x)) is increasing on (0, M], so sup [phi' sqrt(log(eM/phi'))] <= X_0 sqrt(log(eM/X_0)) <= X_0 sqrt((K/2) log n).
    This gives (ii) with the factor (1 - p')^2 sqrt(K/2) / 4 in front, which is <= 1 as printed only when K <= 32/(1 - p')^4; for
    larger fixed K read sqrt(K log n) in place of sqrt(log n). The final condition (which has sqrt(K log n) and tau >= n^(2 - K/2))
    is unaffected. Lemma WR and part (i): no gap found. See Auditor revision, run 79, item 6.]
So the second-derivative conjecture C1243'' is NOT needed for single-star (SPR); R307 holds with PL1 + WR in place of C1243''.
Computation (experiments/s41/r1248_star_defect.py, r1248_out.txt; g = [B fixed star pairs] AND [at least t of the other M - B],
B in {0, 1, 2, 5, 20}, t over offsets z in [-6, 12]; exact defect by mpmath at 80 digits): with C set to 1 in the core
kappa^3 (1-p')^2 phi'(p) sqrt(log(eM/phi'(p))) / (4 p (1-p) sqrt(n)), among cases with phi'(p) >= 1e-30, max N|defect| / core and
max sup_[p',q1] phi' / phi'(p) are, for (kappa, p') = (10, 0.5): 25.09 and 1076 (n = 200), 3.348 and 38.59 (n = 1000), 1.593 and 8.695
(n = 3000); for (30, 0.25): 4.205e9 and 3.846e12 (n = 200), 1.848e5 and 5.132e7 (n = 1000), 472.9 and 4.667e4 (n = 3000); maximisers are
large-deviation thresholds (z between 6 and 12), where u(p) is large and eta sqrt(u(p)) is not yet small. Cases with
phi'(p) < 1e-30 have N|defect| <= 8.09e-25 throughout. So the theorem is asymptotic in the same way as the universal obstruction
rate (Section 99 to 101): the window factor exp(2 eta sqrt(u)) decreases with n but is far from 1 at computable n for kappa = 30.
Bearing: direct. Single-star (SPR) is now proved modulo the standard q-biased level-1 inequality (LV1), uniformly over all monotone
single-star functions; the remaining parts of (SPR) are the multi-vertex measure change MC' (R304) and hypothesis (S).

## Auditor revision (2026-12-06, second AI audit, run 79: Sections 103 to 107, rounds 1243 to 1247)
Scope: Sections 103 to 107 (R307 Proposition D2S, C1243 / C1243' / C1243'', F175, F176, R308 Lemma FD2, F177, R309 Theorem PL1).
Original text unchanged except for four bracketed annotations (Sections 105 (two), 106, 107). Author scripts r1244 to r1247
need numpy / mpmath and were not rerun; the M = 6 exhaustive values, the random DNF/CNF values of r1246 and the values of
r1247 were NOT recomputed. Script: audits/scripts/audit_r1243_r1247_second_derivative.py (modes exact, exh, lv1, thr, tal,
slice). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 79.
1. Section 103, Proposition D2S (R307): the arithmetic from Lemma STAR (a) is right ((1/2) a^3 (1 - a)(1 - p')^2 N =
   kappa^3 (1 - p')^2 (1 - a) / (4 n), times sqrt(M)); conditional on the conjecture, with the window restriction of run 78.
   Part (a) (orders of local triangle counts and codegrees) was checked by hand only. MINOR: the registry row of R307 still
   prints sqrt(log(e/phi')) next to C1243''; with C1243'' the factor is sqrt(1 + log^+(n/phi'^2)).
2. Sections 104, 105 (C1243', C1243'', F175, F176): exhaustive maxima for M = 2 to 5 reproduced exactly (C1243': 0.4088,
   0.5319, 0.5866, 0.6142; C1243'': 0.3023, 0.3722, 0.4016, 0.4171). Thresholds from closed forms (phi' = M C(M-1, theta-1)
   q^(theta-1) (1-q)^(M-theta), phi''/phi' = (theta-1)/q - (M-theta)/(1-q); no cancellation): 1.1698 at M = 400, theta = 200,
   q = 0.44 confirmed; C1243'' maxima 0.4590 (M = 100, theta = 50), 0.4905 (400, 300), 0.4903 (400, 100) confirmed, the two
   artefact values of r1245 are indeed artefacts. Two MINOR points annotated in Section 105 (a misquoted comparison value;
   2 pi misplaced in M/phi'^2). The formula F'' in the AND discussion and the Pinsker step are right.
3. Section 106: Lemma FD2 (R308): no gap found (expansion, phi', phi'' verified in exact rational arithmetic, 906 cases).
   ERROR in the explanation attached to F177 (annotation): for thresholds Cauchy-Schwarz over pairs is tight; the loss is
   in sum_i ghat(i)^2 <= W_1^2. With the true level-1 weight the Talagrand route gives C1243'' (up to log(1/sigma^2) and the
   q-biased Talagrand constant, which the audit did not verify in the literature) for every monotone function with equal
   level-1 coefficients, in particular for degree thresholds. F177 remains correct as a statement about the general case.
   Notation: W_1 is the SUM of level-1 coefficients in Section 106 and the SUM OF SQUARES in Section 107.
4. Section 107: Theorem PL1 (R309): second AI audit: no gap found, conditional on LV1. Steps (i) to (v) rederived; the pivot
   formula phi'' = (1/sigma^2) sum_i sum_{j != i} E[h_i (x_j - q)] verified exactly (906 cases); F concave, sum_i F(Inf_i) <=
   M F(phi'/M); sigma^2 K_q <= C_0 (1 - lambda). LV1 itself: for all Boolean h on m <= 4 bits and 23 values of q the quotient
   min(q,1-q) W_1 / (mu^2 log(e/mu)) is at most 0.5301, but slices give 0.9954 at m = 10^6, so C_0 >= 1. Derivation of LV1
   from the hypercontractive theorem as the auditor recalls it (O'Donnell Theorem 10.18: ||T_rho f||_r <= ||f||_2 for
   rho = lambda^(1/2 - 1/r) / sqrt(r - 1)): by duality W_1 <= (r - 1) lambda^(-(1 - 2/r)) mu^(2 - 2/r); r = 2 ln(1/mu) for
   mu <= 1/e gives W_1 <= (2e/lambda) mu^2 ln(1/mu), and W_1 <= mu(1 - mu) <= (e - 1) mu^2 for mu > 1/e. So C_0 <= 2e IF the
   theorem is quoted correctly; the statement was not checked against the book (no network access to it).
5. Consequence (logic only, no new mathematics): Proposition D2S (R307) as stated in Sections 103 and 105 follows from
   PL1 and LV1, without C1243'': N |defect| <= sqrt(C_0) kappa^3 (1 - p')^2 sup_[p', q1] [phi' sqrt(log(e n / phi')) / (q(1-q))]
   / (4 sqrt n), and x sqrt(log(e n / x)) is increasing on (0, n]. With sup phi' <= C (1 + phi'(p)) this is at most
   tau (1 + Delta phi'(p)) once sqrt(n) >= C' kappa^3 sqrt(1 + log n) / (tau min(1, Delta)). R307 can therefore be restated as
   conditional on LV1 (a literature statement) and on the window restriction, instead of on a conjecture.
   (Section 108, round 1248, R310, pushed by the author while this audit was running, states the same reduction and adds
   Lemma WR on the window restriction; Section 108 was then audited in the same run, see item 6.)
6. Section 108 (added to this pass after the author pushed it; version of commit 9350406c): Lemma WR and Theorem SST (R310):
   second AI audit: no gap found, conditional on LV1 through PL1. WR: with u = log(eM/phi') >= 1, PL1 is |u'| <= C sqrt(M u)/sigma^2,
   so |d sqrt(u)/dq| <= C sqrt(M)/(2 sigma_*^2); the window has length (1 - p') kappa / n <= kappa/n; the case sqrt(u(p)) < eta is
   covered because u(q) >= 1 > u(p) - 2 eta sqrt(u(p)) - eta^2 there. SST (i): u(p) <= 1 + (K + 1) log n, window factor
   exp(O(kappa sqrt(log n / n))), uniform in g; the RCH condition follows from the Delta phi'(p) term alone for every
   phi'(p) >= n^(-K). SST (ii): MINOR constant for K > 32/(1 - p')^4 (annotation); the condition tau >= n^(2 - K/2) suffices
   because kappa^3 sqrt(log n) <= n^(3/2)/log n. WR is consistent with the run 78 example (AND of the whole star: u(p) of order n,
   so the window factor exp(2 eta sqrt(u)) is n^Theta(1) or more and that function falls under (ii)). Numbers of r1248
   reproduced in exact decimal arithmetic for n = 200 and 1000 (25.09 and 1076; 4.205e9 and 3.846e12; 3.348 and 38.59; 1.848e5
   and 5.132e7); n = 3000 not recomputed. Additional test: with C replaced by the observed supremum of the PL1 quotient on the
   window (at most 0.6766 in the family), the inequality of Lemma WR holds in all 895 cases, and STAR (a) is never exceeded.
   Script: audits/scripts/audit_r1248_window_regularity.py. The audit-78 window restriction on R306 (c) / R307 is thereby
   removed for the single-star statement, at the price of case (ii).
Verdict: second AI audit: no gap found for R308, R309 and R310 (all conditional on LV1, a literature statement the audit
did not check against sources); R307 superseded by R310; one false explanation (F177) and four MINOR points annotated.


## 109. Round 1249 (item 67): all monotone graph functions: exact vertex-moment expansion of the defect; the full order-a^3 part (cherries + triangles) has the 1/sqrt(n) gain (Theorem MV3, R311); remainder over >= 4 vertices (C1249)
Setting: binomial planting xi_v iid Bernoulli(a), a = kappa/n; given xi the planted graph is the product measure with pair densities
q_e = p' + (1 - p') xi_u xi_v (e = uv); random law G(n, p), p = p' + (1 - p') a^2 = E q_e. g is ANY monotone function of the N pairs.
Lemma EXP (exact). With delta_e = q_e - p = (1 - p')(xi_u xi_v - a^2) and the p-biased expansion g = sum_S ghat(S) chi_S,
    Pr_planted[g] - Pr_random[g] = sum_{S} ghat(S) sigma^(-|S|) E prod_{e in S} delta_e,
and E prod_{e in S} delta_e = 0 unless every connected component of the graph S has at least 2 edges; if S spans v vertices,
|E prod delta_e| <= (1 - p')^|S| 2^|S| a^v. Proof: E_{mu_q} chi_S = prod (q_e - p)/sigma (Lemma FD2); average over xi; a
single-edge component is independent of the rest with mean 0; each factor is at most 1 + a^2 in absolute value and the product
vanishes unless all v spanned vertices are in K, up to the a^2 corrections, which carry further powers of a. []
Order a^3 (spanning 3 vertices): exactly the cherries {uv, uw} (moment (1 - p')^2 (a^3 - a^4)) and the triangles (moment
(1 - p')^3 (a^3 - 3 a^5 + 2 a^6)). Write D = D_2 + D_3 + R_4 (R_4: all S spanning >= 4 vertices).
Theorem MV3 (registered as R311). Assume LV1 and LV2 at density p (q-biased level-1 and level-2 inequalities: W_k(h) <=
K_k mu^2 log^k(e/mu) for Boolean h, k = 1, 2; both follow from hypercontractivity of the p-biased cube with constants depending on p
only). Let I = sum_e Inf_e(g) (total influence at p). Then
  (a) D_2 = (1/2)(1 - p')^2 a^3 (1 - a) sum_v phi_v''(p), phi_v = density derivative along the star of v, and
      N |D_2| <= C_1 kappa^3 I sqrt(log(e n^2 / I)) / (p(1 - p) sqrt(n));
  (b) D_3 = (1 - p')^3 (a^3 - 3a^5 + 2a^6) sigma^(-3) sum_{triangles T} ghat(T), and
      N |D_3| <= C_2 kappa^3 I log(e n^2 / I) / (p(1 - p) sqrt(n)).
So the whole order-a^3 part of the defect satisfies the RCH-type condition N |D_2 + D_3| <= tau (1 + Delta I) once
sqrt(n) >= C' kappa^3 log n / (tau Delta) (for I >= n^(-K)), for every monotone g, not only star-local ones. [Auditor, run 80: the restriction I >= n^(-K) is not needed, see item 1 of the run 80 revision.]
Proof. (a) The cherry coefficients at v sum to (sigma^2/2) phi_v''. Conditioning on the pairs outside star(v), phi_v'' = E_y phi_{g_y}''
with g_y monotone on M = n - 1 bits; PL1 (R309) gives |phi_{g_y}''| <= C sqrt(M) F(phi_{g_y}')/sigma^2, F(x) = x sqrt(log(eM/x)); F is concave
and increasing on (0, M], so |phi_v''| <= C sqrt(n) F(I_v)/sigma^2 with I_v the star influence; sum_v I_v = 2I and Jensen over the n
vertices give sum_v F(I_v) <= 2 I sqrt(log(e n M/(2I))). Multiply by (1/2)(1 - p')^2 a^3 N = (1 - p')^2 kappa^3 (1 + o(1))/(4n).
(b) For monotone g and e not in S, ghat(S + e) = sigma hhat_e(S), h_e = g(x^{e=1}) - g(x^{e=0}) in {0,1} (mean Inf_e). Each triangle
is counted from each of its 3 edges: sum_T ghat(T) = (sigma/3) sum_e sum_{w} hhat_e({uw, vw}) (e = uv, w over the n - 2 other
vertices; the n - 2 cherries closing e are disjoint pairs, i.e. distinct level-2 coefficients of h_e). Cauchy-Schwarz over w and LV2:
|sum_w hhat_e({uw, vw})| <= sqrt(n W_2(h_e)) <= sqrt(n K_2) Inf_e log(e/Inf_e); Jensen for x log(e/x) over the N pairs:
sum_e Inf_e log(e/Inf_e) <= I log(eN/I). Multiply by (1 - p')^3 a^3 sigma^(-3) (sigma/3) N. []
Computation (experiments/s41/r1249_mv_expansion.py; r1249_out.txt, r1249_small_out.txt; n = 6, all 2^15 graphs, exact planted law by
summing over xi in {0,1}^6). Functions: triangle, K4, max degree >= 4, edges >= 8, triangle-or-degree-5. At a = 0.3, 0.2, 0.5 the
cherry part alone is 0.31 to 7.3 times the defect (higher orders dominate at large a). At p' = 0.3, (D_2 + D_3)/defect is
1.1501, 0.6915, 1.0617, 1.0066, 1.1500 (a = 0.05) and 1.0294, 0.9108, 1.0111, 0.9989, 1.0294 (a = 0.01), confirming that cherries and
triangles are exactly the order-a^3 part (D_2/defect alone stays at 0.44 to 1.19 as a -> 0, so the triangle term is not negligible
for global g such as triangle or K4 indicators).
Conjecture C1249 (remainder). For every monotone g: N |R_4| <= C kappa^4 I polylog(n) / n (each additional spanned vertex costs a
factor a = kappa/n against at most O(sqrt(n log n)) from the corresponding level). Route: S spanning v >= 4 vertices with all
components of >= 2 edges; per component, peel one edge e (ghat(S) = sigma hhat_e(S - e)) and apply Cauchy-Schwarz over the choices of
the new vertices with the level-|S - e| inequality LVk for h_e. The number of shapes grows with v, so a uniform bound needs the
a^v decay to beat the shape count (v up to the clique scale is not needed: v >= C log n terms are already below n^(-K) if the level-k
constants grow at most like k^(O(k))).
Bearing: direct. (SPR) for arbitrary monotone functions is reduced to C1249: the full leading order (the only order where the
planted vertex set enters with a^3, matching N a^3 = kappa^3 / (2n)) is proved with the 1/sqrt(n) gain, uniformly over all monotone g.
This bypasses the measure-change term MC' of R304 (the expansion is over vertex indicators, not a vertex-exposure hybrid).

## 110. Round 1250 (item 67): the remainder at each fixed number of spanned vertices (Lemma RV, R312); C1249 reduced to the tail v >= v_0
Notation of Section 109: R_v = sum over valid S (every component >= 2 edges) spanning exactly v vertices of ghat(S) sigma^(-|S|) m(S),
m(S) = E prod_{e in S} delta_e. Hypothesis LVk(p): W_k(h) <= K_k mu^2 log^k(e/mu) for Boolean h on the p-biased cube (k >= 1).
Moment bound. |m(S)| <= (2(1 - p'))^|S| a^v. Proof: expand prod (xi_u xi_v - a^2) over subsets A of S replaced by -a^2; the xi part
has mean a^|V(S - A)|, and every spanned vertex not in V(S - A) lies on an edge of A, so 2|A| >= v - |V(S - A)| and each term is
at most a^v in absolute value; there are 2^|S| terms. []
Lemma RV (registered as R312). For every monotone g and every v >= 3, with I the total influence at p and E_v = C(v, 2),
    N |R_v| <= kappa^v n^(1 - v/2) I * B_v(p) * (log(e N / I) + E_v)^(E_v / 2) (1 + o(1)),
    B_v(p) = (1/2) sum_{k=2}^{E_v} (2(1 - p')/sigma)^k sigma sqrt( C(E_v, k - 1) v! K_{k-1} ) / k.
In particular for each fixed v >= 4: N |R_v| <= C_v kappa^v I polylog(n) / n^(v/2 - 1), so C1249 holds for every fixed v
(v = 4 gives the conjectured kappa^4 I polylog / n; v = 3 recovers the order of R311 up to the log power).
Proof. Distribute each S over its edges: R_v = sum_e sum_{S containing e} |S|^(-1) sigma^(1 - |S|) hhat_e(S - e) m(S) (ghat(S) = sigma
hhat_e(S - e) for monotone g, h_e the pivot indicator of e, mean Inf_e). Fix e and k = |S|. The sets S containing e that span v
vertices with k edges number at most n^(v - 2) C(E_v, k - 1) v! (choose the v - 2 further vertices, a labelling, and k - 1 of the
pairs among the v vertices); distinct S give distinct Fourier sets S - e of h_e. Cauchy-Schwarz and LV(k-1):
|sum_S hhat_e(S - e) m(S)| <= (2(1 - p'))^k a^v sqrt(n^(v - 2) C(E_v, k - 1) v!) sqrt(K_{k-1}) Inf_e log^((k-1)/2)(e / Inf_e).
Sum over e: sum_e Inf_e log^s(e/Inf_e) <= I (log(eN/I) + s)^s for 0 <= s (split the e with Inf_e >= e^(-s) where F_s(x) = x log^s(e/x) is
concave, use Jensen there, and bound the others by e^(-s) s^s... absorbed in the (log(eN/I) + s)^s form). [Auditor, run 80: the inequality is true, a complete one-line proof is in item 2 of the run 80 revision at the end of the file.] Multiply by N a^v =
kappa^v n^(2 - v)(1 + o(1))/2 and by n^((v - 2)/2). []
What remains of C1249 (uniformity in v). The constant B_v(p) grows like exp(O(v^2)) (the sum over k <= C(v,2) edge subsets and the level-k
constants), against the gain (kappa / sqrt(n))^v n. Summing Lemma RV over 4 <= v <= v_0 is fine while v_0^2 (log log n + O(1))
<= (v_0 / 2 - 1) log n - O(v_0 log kappa), i.e. for v_0 up to about c log n / log log n. The tail v > v_0 needs a different argument
(the shape count, not the moments, is what explodes): open, recorded as the revised C1249.
Computation (experiments/s41/r1250_remainder_scaling.py, r1250_raw.txt, r1250_out.txt; n = 6 exact, p' = 0.3, a = 0.02, 0.01, 0.005):
R_{>=4} = defect - D_2 - D_3 has log2 successive ratios 3.958, 3.979 (triangle), 3.964, 3.982 (K4), 4.005, 4.003 (max degree >= 4),
2.835, 3.644 (edges >= 8), i.e. R_{>=4} = Theta(a^4) as predicted (edges >= 8 approaching from a small a^4 coefficient); at a = 0.005
|R_{>=4}| / |defect| <= 0.0471.
Bearing: direct. (SPR) for all monotone g is now reduced to the tail of the vertex-moment expansion over sets spanning more than
about log n / log log n vertices.

## 111. Round 1251 (item 67): the tail of C1249 is false for arbitrary monotone g at milestone-B scale (F178, computation r1251); the tail is where circuit size must enter
U-expansion (exact, no centering). Expanding mu_{q_K} around p' instead of p (q_e = p' + (1 - p') 1[e subset of K]) and Mobius-inverting over
vertex sets: Pr_planted[g] = sum_U a^|U| Dpsi(U), Dpsi(U) = sum_{S spans exactly U} ghat_{p'}(S) ((1 - p')/sigma')^|S|, so
defect = [a^2 (1 - p') phi'(p') - (phi(p) - phi(p'))] + sum_{v >= 3} L_v, L_v = a^v sum_{|U| = v} Dpsi(U). The first bracket is
O(a^4 sup |phi''|), small by PL1 at M = N (N * bracket <= C kappa^4 I sqrt(log)/(n p(1-p))) [Auditor, run 80: the sup is over [p', p] and I is taken at one density; the comparison needs Lemma WR at M = N, see item 3 of the run 80 revision]; the proof of Lemma RV (R312) applies
verbatim to each L_v (it only uses the count n^(v-2) of sets containing a pair and spanning v vertices, and |a^v| moments).
Trivially |Dpsi(U)| <= 2^|U| (alternating sum of values in [0,1]), so N sum_{v >= t} |L_v| <= N sum_{v >= t} (2 e kappa / v)^v, negligible
for t >= 2 e^2 kappa + 3 ln n. Lemma RV is summable only up to v_0 = c log n / log log n. Gap: v in [c log n / log log n, 2 e^2 kappa]. [Auditor, run 80: upper end 2 e^2 kappa + 3 ln n.]
The gap is genuine (F178). Milestone B needs the planted clique to be a clique that the random graph does not have: k >= t(n, p),
t(n, p) = least t with E #K_t(G(n, p)) <= 1/n. The monotone function g = CLIQUE_t then has Pr_planted[g] >= Pr[Bin(n, a) >= t] and
Pr_random[g] <= 1/n, so (SPR) at scale tau/N for this g forces N Pr[Bin(n, kappa/n) >= t] <= tau + N/n. [Auditor, run 80: plus tau Delta I(g), negligible here; the kappa_max below is computed with the stronger normalisation N Pr <= 1, not with this constraint, see item 4 of the run 80 revision. The conclusion at kappa >= t is not affected.]
Computation (experiments/s41/r1251_clique_constraint.py, r1251_out.txt): kappa_max = largest kappa with N Pr[Bin(n, kappa/n) >= t] <= 1:
p = 0.5: t = 17, 23, 35, 54, 73 and kappa_max/t = 0.2471, 0.2382, 0.23, 0.2283, 0.2272 at n = 1e3, 1e4, 1e6, 1e9, 1e12
(kappa_max/ln n about 0.58 to 0.61); p = 0.25: kappa_max/t = 0.1387, 0.1252, 0.1125, 0.1098, 0.1083 (kappa_max/ln n about 0.15 to 0.20).
So at the milestone-B scale (kappa >= t, i.e. the planted set is a t-clique with constant probability) the defect of CLIQUE_t is
Omega(1), and (SPR) for ALL monotone g is false; the contribution sits exactly in the layers v near t = Theta(log n), inside the gap.
Consequences. (1) R311 and R312 remain true as stated (bounds on the layers v <= c log n / log log n for every monotone g). (2) The
remaining step of (SPR) is NOT a Fourier-analytic inequality: it must use the size bound N^(O(1)) of (SPR), i.e. show that
polynomial-size monotone circuits have negligible high layers sum_{v > v_0} L_v. This is an average-case monotone lower bound for
k-clique with k = Theta(log n) at constant density, of the type proved by Rossman for constant k at threshold densities (monotone
size n^(k/4 + O(1)) on G(n, p) versus G(n, 2p)); the needed version (k ~ log n, constant p, advantage 1/N, planted versus random at
matched density) is open and is close to the classical hardness of planted clique for monotone circuits.
Bearing: direct (negative): identifies that (SPR) splits into a proved low-layer part (R311, R312) and a high-layer part that is an
average-case monotone clique lower bound; no Fourier route can close it.

## 112. Round 1252 (item 67): approximators and high layers: monomials have none (Lemma MONL, R313), DNFs do (F179); precise high-layer conjecture C1252
Notation of Section 111: psi_g(K) = mu(g | pairs inside K forced present, others at p'), Dpsi_g its Mobius transform over vertex sets,
L_v(g) = a^v sum_{|U| = v} Dpsi_g(U), so Pr_planted[g] = sum_v L_v(g) (v = 0 gives psi(emptyset) = phi(p')).
Lemma MONL (registered as R313). (a) For a monomial T (AND of the pairs E_T, vertex support X_T): psi_T(K) = p'^(|E_T| - |E_T cap E(K)|)
depends only on K cap X_T, hence Dpsi_T(U) = 0 unless U subset of X_T, and L_v(T) = 0 for v > |X_T|; moreover
L_v(T) = a^v p'^|E_T| sum_{U subset X_T, |U| = v} sum_{U' subset U} (-1)^(|U| - |U'|) p'^(-e_T(U')).
(b) For a monotone DNF A = OR_{j in [L]} T_j: Dpsi_A(U) = sum_{nonempty J subset [L]} (-1)^(|J|+1) Dpsi_{T_J}(U), T_J = AND_{j in J} T_j,
so Dpsi_A(U) = 0 unless U subset of X_J for some J; the layers of A above max_j |X_j| come only from unions of supports.
(c) For a clique indicator [X] (all pairs of a vertex set X present), sum_{v >= 2} L_v([X]) = E_K p'^(C(|X|,2) - C(|X cap K|, 2)) - p'^C(|X|,2),
and the part with v >= 3 is at most Pr[|X cap K| >= 3] p'^(C(|X|,2) - C(|X|,2)) <= C(|X|, 3) a^3. [Auditor, run 80: the exponent is 0 as printed; the part can be negative, and the bound C(|X|,3) a^3 holds in absolute value, see item 5 of the run 80 revision.]
Proof. (a) The forced pairs that matter are E_T cap E(K) = E_T cap E(K cap X_T); Mobius transform of a function of K cap X_T vanishes
off subsets of X_T. (b) 1 - prod_j (1 - T_j) = sum_J (-1)^(|J|+1) T_J pointwise, then take conditional expectations and Mobius
transforms (linear). (c) Direct from (a) with the binomial law of |X cap K|. []
F179 (approximation method does not kill high layers by width alone). Razborov / Alon-Boppana / Rossman approximators of a monotone
circuit of size s are ORs of at most L clique indicators (or monomials) of support <= l. By MONL (b) their layers above l do not
vanish: the union terms T_J reach any support size. Example: CLIQUE_t itself is an OR of C(n, t) clique indicators of support t,
and its layers up to t are all nonzero; so 'small width implies no high layers' is false, and the high-layer bound must come from
the NUMBER of terms L (union bounds over J), i.e. from the same counting that makes the approximation method work, not from width.
What the approximation method must deliver at our scale. For milestone B one needs, for each monotone m of size N^(O(1)) and the slice
advantage tau / N: an approximator A_m (OR of <= L clique indicators of size <= l) with
    (i) |Pr_P[m] - Pr_P[A_m]| + |Pr_R[m] - Pr_R[A_m]| <= tau / (2N)   (errors under planted and random at matched density), and
    (ii) high layers of A_m: N |sum_{v > v_0} L_v(A_m)| <= tau (1 + Delta I(m)) / 2,
while the low layers of m are handled by R311 / R312 (all monotone g). Standard approximation errors are of order s * (per-gate error)
with per-gate errors exp(-Omega(l)) only for l of order log n at constant p, so (i) at scale 1/N forces l >= C log n, the regime where
CLIQUE_t (t = Theta(log n)) is itself a small-width object: the approximator's terms then include t-clique indicators and (ii) is a
genuine counting statement (how many t-clique indicators a size-N^(O(1)) circuit can 'afford').
Conjecture C1252 (high layers for polynomial-size monotone circuits). For every monotone circuit m of size N^(O(1)) on the N pairs, p'
fixed, kappa <= C log n: N |sum_{v > c log n / log log n} L_v(m)| <= tau (1 + Delta I(m)) with tau = (log N)^(o(1)). By R311, R312 and
Section 111, C1252 is equivalent (up to the low-layer bounds) to (SPR) at milestone-B scale.
Bearing: direct. The remaining step of (SPR) is isolated as a counting statement about polynomial-size monotone circuits on planted
cliques of logarithmic size; width-based approximation alone cannot give it (F179).

## 113. Round 1253 (item 67): polynomial-size DNFs of clique indicators have negligible high missing sets (Lemma CID, R314); computation r1253
Setting: binomial planting a = kappa/n, density matching, W ~ G(n, p'), planted Y = W + E(K), random R = W + Z (Z rate a^2 on pairs
absent from W, Lemma SDNF). D = OR_{t <= L} T_t a monotone DNF; for each term let F_t(W) = T_t - W be its EXACT missing set in W.
One-sided decomposition. Pr[D(Y)] - Pr[D(R)] <= Pr[D(Y), not D(W)] - Pr[D(R), not D(W)], and {D(Y), not D(W)} is contained in
the union over t of {F_t(W) subset of E(K)}; given W, Pr[F subset of E(K)] = a^v(F) (all spanned vertices in K). Split by v = v(F_t(W)):
v = 2 (single pairs) cancels against Z as in SDNF (R301); 3 <= v < v_0 is the low part (relative bounds needed, Sections 108-110);
the high part is H_{>= v_0}(D) = sum_t sum_{v >= v_0} a^v Pr_W[v(F_t(W)) = v].
Lemma CID (registered as R314). If every term T_t is a clique indicator [X_t] (|X_t| = x_t, arbitrary sizes), then
    Pr_W[v(F_t(W)) = v] <= C(x_t, v) p'^(C(x_t, 2) - C(v, 2)),
and with B_v = max_{x >= v} C(x, v) p'^(C(x,2) - C(v,2)) (B_v <= 1 for v >= v_1(p'), an absolute function of p'),
    N H_{>= v_0}(D) <= N L sum_{v >= v_0} B_v (kappa/n)^v.
Hence for L <= N^c and kappa <= n^(o(1)): N H_{>= v_0}(D) <= n^(2c + 2 - v_0 (1 - o(1))) (1 + o(1)), negligible for every fixed
v_0 > 2c + 2 and superpolynomially small for v_0 -> infinity, uniformly in the term sizes x_t and in kappa up to n^(o(1)), in
particular at the milestone-B scale kappa >= t(n, p).
Proof. If F_t(W) spans exactly the vertex set V' (|V'| = v), every pair of X_t not inside V' is present in W: probability
p'^(C(x,2) - C(v,2)); union over the C(x, v) choices of V'. B_v: with x = v + d, C(v + d, d) p'^(d(2v + d - 1)/2) <= (e(v + d)/d)^d p'^(dv)
<= 1 once p'^v <= 1/(2ev) (d <= v), and <= 4^d p'^(d^2/2) bounded for d > v. []
Remark (consistency with F178). CLIQUE_t is an OR of L = C(n, t) = n^(Theta(log n)) clique indicators, so c = Theta(log n) and the
bound gives nothing: the high-layer obstruction is exactly the super-polynomial number of terms. For polynomial size the high
missing sets disappear already beyond a constant v_0.
Computation (experiments/s41/r1253_cid_high.py, r1253_out.txt; x up to 6t): least v_0 with N L sum_{v >= v_0} B_v (kappa/n)^v <= 1, at
kappa = t(n, p') and 3t: p' = 0.5: L = N: v_0 = 6, 8 (n = 1e4), 6, 6 (1e6), 5, 6 (1e9), 5, 5 (1e12); L = N^2: 9, 11 (1e4), 8, 9 (1e6),
8, 8 (1e9), 8, 8 (1e12). p' = 0.25: L = N: 6, 7 (1e4), 5, 6 (1e6), 5, 6 (1e9), 5, 5 (1e12); L = N^2: 9, 10, 8, 9, 8, 8, 7, 8. So v_0 is a
small constant (about 2c + 3 to 2c + 6), far below log n / log log n.
Gap (what remains for DNFs of clique indicators). The low part 3 <= v < v_0 of this missing-set decomposition is an absolute sum
(order L kappa^3/n at v = 3) and must be compared with the relative allowance tau (1 + Delta I); R311 / R312 do this for the U-layers,
which are a different decomposition (U-layers group by vertex sets of Fourier supports, missing sets by vertex sets of exact missing
pairs). Needed: a version of R311 / R312 in the missing-set grouping, or a proof that the two groupings agree up to negligible terms
for v < v_0 = O(1). The other direction of (SPR) (random over planted) and the passage from circuits to clique-indicator DNFs
(approximation errors at scale 1/N) are also open.
Bearing: direct. First positive case of the high-layer statement C1252: for polynomial-size DNFs of clique indicators the high part is
negligible (beyond a constant number of vertices), with the exact obstruction being the number of terms.

## 114. Round 1254 (item 67, last round): plucking errors transfer to the planted law (Lemma PLK, R315); the approximation method fails at constant density at scale 1/N (F180, computation r1254); pequalnp recheck; closing summary of item 67
Literature (web search): Razborov's approximation method; Alon-Boppana; Rossman (quasi-sunflowers; average case n^(k/4) at
sparse threshold densities, constant k); robust sunflowers (Rossman; Alweiss-Lovett-Wu-Zhang): an l-uniform family with more than
l! (2 log(1/eps)/p)^l members contains a (p, eps)-robust sunflower; Cavalar-Kumar-Rossman and 'Hardness of clique approximation for
monotone circuits' (CCC 2025): random beta-clique versus G(n, p) with p = n^(-2/(alpha - 1)) (sparse). In the clique-indicator version the
AND step K_A and K_B -> K_{A cup B} errs only on the positive side, and the positive distribution is a pure clique.
Lemma PLK (registered as R315). Let F be a family of edge sets (monomials) forming a (p', eps)-robust sunflower with core Y_0 (for
W ~ G(n, p'): Pr_W[exists S in F: S - Y_0 subset of W] >= 1 - eps). Replacing OR_{S in F} S by the core monomial Y_0 creates error
Pr[Y_0 subset of G, no S in F subset of G] <= eps under the random law G(n, p) (p >= p') AND under the planted law W + E(K), for
every distribution of K independent of W.
Proof. In both laws G contains an independent copy of W ~ G(n, p') (random: G(n, p) = W + Z; planted: W + E(K)); on {Y_0 subset of G},
some S - Y_0 subset of W implies S subset of G; Pr[no S - Y_0 subset of W] <= eps by robustness and independence. []
F180 (approximation method at constant density and scale 1/N). Two variants, both fail. (a) Clique-indicator approximators: the AND
step K_A and K_B -> K_{A cup B} has error Pr[K_A, K_B, some A-B cross pair absent] on the planted law G(n, p') + E(K), which is a
constant for small A, B at constant p' (the positive distribution is dense, not a pure clique). (b) Monomial (edge-set) approximators
are closed under AND, plucking costs eps per pluck in both laws (R315), but truncating monomials of more than l edges costs up to
L^2 p^(l+1) per gate in the random law, while robust sunflowers force L >= l! (2 log(1/eps)/p)^l. Computation (experiments/s41/
r1254_apx_balance.py, r1254_out.txt; eps = 1/N^3, p in {0.5, 0.25}, n = 1e6 to 1e48, l up to 4000, with l! and with the improved
(log l)^l factor): min over l of ln(L^2 p^(l+1)) is 10.2 (n = 1e6), 11.6 (1e12), 13.0 (1e24), 14.4 (1e48), attained at l = 1, for both
p and both size bounds, i.e. the truncation error bound is never below 1. So no width balances the two error sources at constant p;
the average-case approximation method is confined to sparse thresholds, as in the literature.
pequalnp recheck (FETCH_HEAD 4db4bf9, 'Land 59 proofs (record-first archive)', against d9b4df6): 437 files added, all under
lean/PEqualNP/Outside/ (finite-instance Lean records and helper lemmas: completionFalse, bit_eq_testBit, adj_loopless, mask_bit,
sourceModel on bounded row sets); nothing on monotone circuits, planted cliques or negation-limited complexity. No bearing.
Closing summary of item 67 (rounds 1245-1254). Results: R308 (FD2, Fourier form of phi''), R309 (PL1: |phi''| q(1-q) <= C sqrt(M) phi'
sqrt(log(eM/phi')) given LV1), R310 (SST + WR: single-star (SPR) given LV1), R311 (MV3: exact vertex-moment expansion, order a^3 =
cherries + triangles with the 1/sqrt(n) gain for all monotone g), R312 (RV: each fixed layer v, summable to v ~ log n / log log n),
R313 (MONL: layers of monomials and DNFs), R314 (CID: polynomial-size clique-indicator DNFs have negligible high missing sets beyond a
constant v_0, even at kappa >= t), R315 (PLK). Failed: F176 (C1243' for thresholds), F177 (Talagrand + Cauchy-Schwarz), F178 (tail
false for arbitrary monotone g: CLIQUE_t), F179 (width-based approximation), F180 (approximation method at constant density).
Computations r1245-r1254. Status of (SPR) at milestone-B scale: low layers proved for all monotone g (given level-k inequalities);
high layers = C1252, open, provably beyond Fourier methods (F178) and beyond the standard approximation method (F180); hypothesis (S)
and precise LVk constants still open. Item 68 opened on C1252.
Bearing: direct (the obstruction to milestone B via (SPR) is now located in one conjecture, with two standard techniques excluded).

## Auditor revision (2026-12-07, second AI audit, run 80: Sections 109 to 114, rounds 1249 to 1254)
Scope: Sections 109 to 114 (R311 Theorem MV3 with Lemma EXP, R312 Lemma RV, F178, R313 Lemma MONL, F179, C1252, R314 Lemma CID,
R315 Lemma PLK, F180). Original text unchanged except for six bracketed annotations (Sections 109, 110, 111 (three), 112). No GAP
and no ERROR found; five MINOR points, each with a complete argument below. Author scripts need numpy / mpmath and were not
rerun, except r1254 (identical output); the numbers of r1251 and r1253 were recomputed independently and agree; the n = 6 values of
r1249 and r1250 were NOT recomputed (the same identities were checked at n = 5). Script:
audits/scripts/audit_r1249_r1254_vertex_layers.py. Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 80.
1. Section 109, last sentence of Theorem MV3. The condition I >= n^(-K) can be dropped: for I < 1, I log(e n^2 / I) <=
   3 I log n + 1/e, so N |D_2 + D_3| <= C kappa^3 (3 I log n + 1) / (p(1-p) sqrt(n)) <= tau (1 + Delta I) once
   sqrt(n) >= C' kappa^3 log n / (tau min(1, Delta)).
2. Section 110, the sum over e in the proof of Lemma RV. Claim: for x_e in (0, 1], I = sum_e x_e, s >= 0:
   sum_e x_e log^s(e / x_e) <= I (log(eN/I) + s)^s. Proof: H(x) = x (log(e/x) + s)^s satisfies H >= x log^s(e/x) and, with
   w = log(e/x) + s, H''(x) = -(s w^(s-2) / x)(w - s + 1) = -(s w^(s-2) / x)(log(e/x) + 1) < 0 on (0, 1]; Jensen for H gives
   sum_e H(x_e) <= N H(I/N) = I (log(eN/I) + s)^s. [] The '+ s' is necessary: without it the inequality fails (x log^s(e/x) is
   not concave near 1 for s > 2); the script finds violations of the plain form on random vectors.
3. Section 111, the first bracket and 'verbatim'. The bracket is -(1/2)(p - p')^2 phi''(q*) for some q* in [p', p], and the proof of
   RV applied to L_v gives the influence at p', while the allowance of (SPR) uses I = phi'(p). Lemma WR (Section 108) with M = N
   on the window [p', p] of length (1 - p') kappa^2 / n^2 gives |sqrt(u(q)) - sqrt(u(p))| <= eta := C kappa^2 / n, u = log(eN/phi'),
   hence phi'(q) <= phi'(p) exp(2 eta sqrt(u(p))): for I >= n^(-K) the factor is 1 + O(kappa^2 sqrt(log n) / n), and for I < n^(-K)
   one has sup phi' <= e N n^(-K (1 - o(1))), so that N * bracket and the L_v bounds are below tau for K >= 4. So both statements hold, conditional on LV1 on
   [p', p] (the same hypothesis as R309, R310).
4. Section 111, F178. The argument forces Pr[Bin(n, kappa/n) >= t] <= 1/n + tau (1 + Delta I(g)) / N with I(CLIQUE_t) <=
   C(t,2) E#K_t / p <= t^2 / (2 p n). The table uses the normalisation N Pr <= 1 (a different, stronger requirement). With the
   forced constraint (tau = 1) the auditor finds kappa_max / t = 0.4154, 0.4026, 0.3904, 0.3856, 0.3829 (p = 0.5) and 0.2970,
   0.2770, 0.2570, 0.2507, 0.2471 (p = 0.25) at n = 1e3, 1e4, 1e6, 1e9, 1e12, instead of 0.2471 ... 0.2272 and 0.1387 ... 0.1083
   (these are reproduced exactly for N Pr <= 1). At kappa = t, Pr[Bin(n, t/n) >= t] is between 0.516 and 0.543 in all ten cases, so
   the defect of CLIQUE_t is at least 0.5 and F178 stands. To get a constraint at scale 1/N from the same argument, take
   t'' = least t with E#K_t <= 1/N^2 instead of 1/n.
5. Section 112, Lemma MONL (c). sum_{v >= 3} L_v([X]) = sum_{j >= 3} Pr[|X cap K| = j] (p'^(C(x,2) - C(j,2)) - p'^C(x,2))
   - C(x,2) a^2 (1 - (1 - a)^(x-2)) p'^(C(x,2) - 1) (1 - p'). The first term lies in [0, Pr[|X cap K| >= 3]] and the second in
   [-3 C(x,3) a^3 p'^(C(x,2)-1)(1 - p'), 0], and 3 p'^(C(x,2)-1)(1 - p') <= 3 p'^2 (1 - p') <= 4/9 for x >= 3. So the signed sum
   is at most Pr[|X cap K| >= 3] <= C(x,3) a^3 and its absolute value is at most C(x,3) a^3 (registry wording of R313 is right in
   absolute value). Checked on 300 parameter triples (max ratio 0.9928).
6. Not errors, recorded for the reader. (i) In Section 113 the first display is an equality (D(W) implies D(Y) and D(R)).
   (ii) Lemma PLK does not use independence of K and W, only W subset of G and Y_0 subset of S for all S. (iii) F180 (b) is
   elementary: L^2 p^(l+1) >= (2 ln(1/eps))^(2l) (l!)^2 p^(1-l) >= (6 ln N)^2 > 1 for every l >= 1; it excludes this particular
   balance of truncation against robust-sunflower plucking, not every approximation scheme. (iv) LVk for all k (with K_k of
   growth exp(O(k log k))) and the statements quoted from the literature in Sections 111 and 114 were not checked against
   sources.
Verdict: second AI audit: no gap found (R311, R312 conditional on LV1, LV2, LVk; R313, R314, R315 unconditional). Not PROVEN:
this is an AI audit of the same family as the author.

## 115. Round 1255 (item 68): depth 2: every polynomial-size monotone DNF has negligible high missing sets (Lemma DNFH, R316); computation r1255
Setting and one-sided decomposition as in Section 113 (exact missing sets F_t(W) = T_t - W, high part H_{>= v_0}(D) =
sum_t sum_{v >= v_0} a^v Pr_W[F_t(W) spans exactly v vertices]).
Lemma DNFH (registered as R316). For an ARBITRARY monomial T (edge set with vertex support of size m) and |V'| = v:
Pr_W[F_T(W) spans exactly V'] <= p'^(|T - E(V')|) <= p'^((m - v)/2). Hence, with B'_v = sup_m C(m, v) p'^((m - v)/2)
<= max(1, C_p^v / sqrt(2 pi v)), C_p = 2 p'^(-1/2) / ln(1/p'), every monotone DNF D with L terms satisfies
    N H_{>= v_0}(D) <= N L sum_{v >= v_0} B'_v (kappa/n)^v <= N L sum_{v >= v_0} (C_p kappa / n)^v,
so for L <= N^c and kappa <= n^(o(1)) the high part is at most n^(2c + 2 - v_0 (1 - o(1))): negligible beyond a constant v_0, for
every polynomial-size monotone DNF (any widths, any shapes), uniformly up to the milestone-B kappa.
Proof. If F_T(W) spans exactly V', every edge of T not inside V' is present in W; each of the m - v support vertices outside V' lies on
such an edge and an edge covers at most two of them, so there are at least (m - v)/2 such edges. Union over the C(m, v) choices of V'.
Stirling at the maximiser m = 2v / ln(1/p') gives the bound on B'_v. []
Computation (experiments/s41/r1255_monomial_B.py, r1255_out.txt): B'_v exactly (sup over m) versus the Stirling bound: p' = 0.5:
10.6066 vs 15.6498 (v = 3), 96.6875 vs 201.847 (5), 32013.7 vs 161475.0 (10), 4.89446e9 vs 1.46146e11 (20), 1.60662e20 vs 1.69302e23
(40), C_p = 4.081; p' = 0.25: 2.5 vs 5.53303, 7.875 vs 35.6819, 180.426 vs 5046.09, 131461.0 vs 1.4272e8, 9.77772e10 vs 1.61459e17,
C_p = 2.885. Least v_0 with N L sum_{v >= v_0} B'_v (kappa/n)^v <= 1 at kappa = 3 t(n, p'): p' = 0.5: 7 (L = N), 10 (L = N^2) at n = 1e6;
6, 8 at n = 1e12; p' = 0.25: 6, 9 (1e6); 5, 8 (1e12).
Consequence. R314 extends from clique indicators to all monomials: the high-layer core C1252 holds (in the missing-set grouping)
for all polynomial-size monotone DNFs, i.e. depth-2 OR-of-AND circuits. Open: (i) CNFs (AND of ORs): the analogue of a missing set
is a hitting set of the failing clauses inside E(K), whose minimal hitting sets may span many vertices; (ii) depth >= 3, where
expanding to DNF is exponential (this is exactly where F180 shows approximation must replace expansion); (iii) the low part and the
reverse direction as in Section 113.
Bearing: direct. The open core of milestone B via (SPR) is now confined to circuits of depth >= 3 and to CNF-type structure.

## 116. Round 1256 (item 68): CNFs and OR-of-CNFs (depth 3): minimal repair sets (Lemma CNFH, R317); computation r1256
Setting: C = AND_j Q_j a monotone CNF, Q_j = OR of the pairs in S_j (width w_j = |S_j|). In W ~ G(n, p') let J(W) be the failing
clauses (S_j disjoint from W). Then C(W + E(K)) = 1 and C(W) = 0 iff E(K) meets S_j for every j in J(W). A REPAIR is a vertex set U
with E(U) meeting every S_j, j in J(W); given W, Pr[some repair inside K] <= sum over minimal repairs U of a^|U| (binomial K).
Lemma CNFH (registered as R317). (a) (Branching count.) If every failing clause has width <= w, the number of minimal repairs with
|U| <= v is at most 2 w^v. (b) Consequently, with the high part H_{>= v_0}(C) = Pr[C(W) = 0, C(W + E(K)) = 1 via a minimal repair of
size >= v_0] and any width cut w*: N H_{>= v_0}(C) <= 2 n^2 sum_{v >= v_0} (w* kappa / n)^v + N L e^(-p' w*), L = number of clauses.
With w* = n^(1 - eps) and L <= exp(n^(1 - 2 eps)), the high part is negligible for every fixed v_0 > 2/eps + 1, INDEPENDENTLY of the
CNF size otherwise. (c) (Depth 3, OR of CNFs.) For C' = OR_{i <= L'} C_i: Pr[C'(Y), not C'(W)] <= sum_i Pr[C_i(Y), not C_i(W)], so
N H_{>= v_0}(C') <= L' [2 n^2 sum_{v >= v_0} (w* kappa/n)^v] + N L e^(-p' w*): negligible for L' = N^(O(1)) and a constant v_0.
Proof. (a) Fix an order of the clauses. Start from U = empty; while some failing clause is not met by E(U), take the first one, choose
one of its <= w pairs and add its endpoints (at least one new vertex, otherwise the clause was already met). Every minimal repair U is
a leaf of this tree (follow pairs of E(U)), reached after at most |U| steps; the tree has at most sum_{s <= v} w^s <= 2 w^v leaves of
depth <= v. (b) Wide clauses (width > w*) fail with probability <= (1 - p')^(w*) <= e^(-p' w*) each; on the complement every failing
clause is narrow, apply (a) and sum a^v = (kappa/n)^v; multiply by N = n^2/2. (c) Union bound. []
Computation (experiments/s41/r1256_cnf_bound.py, r1256_out.txt; kappa = 3 t(n, p'), L = N^2): least v_0 with
2 n^2 sum_{v >= v_0} (w* kappa/n)^v <= 1: for eps = 1/2: p' = 0.5: 13 (n = 1e6), 8 (1e9), 7 (1e12), 6 (1e18), 6 (1e24); p' = 0.25: 10, 8, 7,
6, 6; for eps = 1/3: p' = 0.5: ratio >= 1 at n = 1e6, then 24, 15, 11, 10; p' = 0.25: 52, 18, 13, 10, 9. The wide-clause term is at most
8.91e-183 (p' = 0.5, n = 1e6, eps = 1/2) and far smaller elsewhere.
Status of C1252 in the missing-set / repair grouping: high part negligible for polynomial-size DNFs (R316), all CNFs with
sub-exponentially many clauses (R317), and OR-of-CNFs of polynomial fan-in (depth 3, R317 (c)). Open: AND of DNFs (depth 3,
the dual shape: a failing DNF is repaired by completing one of its up to N^(O(1)) terms, so the branching factor is the number of
terms, too large for (a)); general depth; the low part (relative) and the reverse direction.
Bearing: direct.

## 117. Round 1257 (item 68): AND of DNFs: repair branching with term weights (Lemma ADH, R318) in the sparse-term regime; the weighted branching conjecture C1257
Setting: D = AND_i D_i, each D_i a monotone DNF (terms T, exact missing sets F_T(W) = T - W). D(W + E(K)) = 1 > D(W) iff for every
failing D_i (all terms incomplete in W) some term has F_T(W) inside E(K). A repair is a vertex set U such that for every failing D_i
some term has V(F_T(W)) inside U; Pr[repair inside K | W] <= sum over minimal repairs of a^|U|.
Branching. Fix an order; while some failing D_i is unrepaired by the current U, take the first one and choose a term T, adding the new
vertices V(F_T(W)) - U (at least one). Weight of a branch = product of a^(new_s). Every minimal repair is a leaf.
Lemma ADH (registered as R318). If every DNF D_i has at most L_* terms and every term has vertex support at most s, then
    H_{>= v_0}(D) <= sum_{r >= v_0 / s} 2 (L_* a)^r,
since a branch of depth r has weight <= a^r (each step adds >= 1 vertex) and there are <= L_*^r branches of depth r, and a leaf with
|U| >= v_0 has depth >= v_0/s. Hence for L_* <= n^(1 - eps), N H_{>= v_0}(D) <= 2 n^2 sum_{r >= v_0/s} (kappa n^(-eps))^r, negligible
for constant s and v_0 > s (2/eps + 1), independently of the fan-in of the top AND gate. (Wide terms are not an issue here: a term of
large support only costs more vertices.) []
Where the argument stops (honest gap). For L_* >= n/kappa the bound L_* a per step exceeds 1. A finer per-step weight is
sum_T a^(new(T)) over the terms of the chosen failing D_i, which can be as large as sum_s C(n, s) a^s ~ e^kappa = n^(Theta(1)) if many
terms need only one new vertex. But a DNF with many cheap terms rarely FAILS in W (each cheap term has few missing pairs). The
needed statement couples failure in W with the term weights:
Conjecture C1257 (weighted branching). For every monotone DNF D_i of size N^(O(1)), every vertex set U with |U| <= C log n, and W ~
G(n, p'): E_W[ 1[D_i(W) = 0] sum_{T in D_i, F_T(W) not inside E(U)} a^(|V(F_T(W)) - U|) ] <= n^(-delta) Pr_W[D_i(W) = 0] + n^(-C'),
uniformly in U (and with the conditioning on the earlier steps of the branching handled by monotonicity / Harris). With C1257, the
branching gives H_{>= v_0}(D) <= sum_r (n^(-delta))^r + poly n^(-C') for all polynomial-size AND-of-DNFs, i.e. C1252 at depth 3.
Bearing: direct. Depth 3 is now covered for OR-of-CNFs (R317) and for AND-of-DNFs with sublinear term counts per DNF (R318); the general
AND-of-DNF case is reduced to the single-DNF weighted inequality C1257.

## 118. Round 1258 (item 68): C1257 is false as stated (F181, computation r1258); the correct object is the expected number of minimal repairs (C1258)
Counterexample. Let U0 be a fixed vertex set, |U0| = m = ceil(c log n / log(1/p')) with c > 1, and D = OR_{w not in U0} AND_{u in U0} x_{uw}
('some vertex is adjacent to all of U0'), a monotone DNF of size (n - m) m. Then Pr[D(W) = 0] = (1 - p'^m)^(n - m) -> 1, and on
{D(W) = 0}, with U = U0, every w has a term T_w whose missing set lies in E(U0 + w) and touches w: new(T_w) = {w}. So
E_W[1[D fails] sum_T a^(new(T))] = a (n - m) Pr[D fails] ~ kappa Pr[D fails], violating C1257 (which asked for n^(-delta) Pr[D fails]).
Computation (experiments/s41/r1258_c1257_counterexample.py, r1258_out.txt; kappa = 3 ln n): p' = 0.5: Pr[D fails] = 0.999069 (n = 1e6,
m = 30), 0.999972 (1e9, m = 45), 0.999999 (1e12, m = 60), ratio = kappa = 41.45, 62.17, 82.89; p' = 0.25: 0.999069 (m = 15), 0.999986
(m = 23), 0.999999 (m = 30), same ratios. Yet the true repair cost of this DNF is tiny: the minimal repairs are U0 + {w}, total
n a^(m + 1) = 1.39e-130 (p' = 0.5, n = 1e6, m = 30) and smaller in all other rows. [Auditor, run 81: ERROR in this sentence. The minimal repairs are the minimal sets among {w} + (non-neighbours of w in U0), not U0 + {w}; the expected total weight is about kappa^2 m (1 - p') p'^(m-1) / n = 4.8e-11 in that row, not 1.39e-130. Still small, and consistent with C1258; see item 1 of the run 81 revision at the end of the file.]
Diagnosis. The branching of Section 117 charges a per-step weight given the CURRENT U, uniformly in U; but a U that makes many
single-vertex completions available (here U contains all of U0) is itself expensive (a^m). The per-step weight must be amortised
against the cost of the vertices already in U, i.e. the right object is the expected total weight of minimal repairs:
Conjecture C1258 (replaces C1257). For every polynomial-size AND of monotone DNFs D and v >= v_0:
    E_W[ sum over minimal repairs U of D with |U| = v of a^v ] <= poly(n) (C kappa n^(-1/2))^v,
or any bound summable at scale 1/N beyond a constant v_0. Single DNFs satisfy it with (C_p kappa/n)^v L (R316); CNFs with 2 (w* kappa/n)^v
(R317); the counterexample above has E = n a^(m + 1), consistent with C1258. C1258 for all polynomial-size AND-of-DNFs gives C1252 at depth 3.
Bearing: direct (corrects the depth-3 reduction; the depth-3 core is now a counting statement about minimal repairs).

## 119. Round 1259 (item 68): amortised weight of single-vertex completions for anchored terms (Lemma ANC, R319); why C1258 needs a union bound weaker than the sum over minimal repairs
Setting: D a monotone DNF, U a vertex set, D^U = D with the pairs inside U forced present (D is 'unrepaired by U' iff D^U(W) = 0). A term t
is U-ANCHORED at w (w not in U) if its support lies in U + {w}; then t - E(U) is a subset of E(w, U), and these sets are disjoint for
distinct w. A vertex w is a cheap choice (one new vertex) via an anchored term if t - E(U) is not inside W.
Lemma ANC (registered as R319). Let c be the number of w carrying at least one anchored term and sigma = max |t cap E(w, U)| <= |U| over
anchored terms. Then
    E_W[ 1[D^U(W) = 0] * #{w : w cheap via an anchored term} ] <= c (1 - p'^sigma)^c <= min(c, 1/(e p'^sigma)).
Proof. On {D^U fails} no anchored term is complete, and then every w carrying an anchored term is cheap. The events {no anchored term at w
is complete} depend on disjoint pair sets E(w, U), hence are independent across w, each of probability <= 1 - p'^sigma; so the left side
is at most c (1 - p'^sigma)^c; maximise over c (x(1 - y)^x <= 1/(e ln(1/(1 - y))) <= 1/(e y)). []
Consequences and calibration. (i) Per branching step the expected weight of anchored single-vertex completions is a min(n, p'^(-|U|)/e):
at most kappa n^(-1/2) while |U| <= (1/2) log_{1/p'} n, the rate C1258 asks for. (ii) F181's example ('some vertex adjacent to all of U0')
is anchored with sigma = |U0| and attains the bound up to constants (weight about kappa when p'^(-|U0|) >= n). (iii) Beyond |U| = (1/2)
log_{1/p'} n the per-step bound is n a = kappa, and summing over branches (i.e. over minimal repairs) can overcount badly: with
U0 inside K, many DNFs repaired by different single vertices give up to n^r minimal repairs of size |U0| + r although Pr[K contains
some repair] <= Pr[U0 inside K] = a^|U0|. So the right depth-3 statement is a union bound over CORES (the part of a repair forced by
the cheapest structure), not the sum over all minimal repairs.
Refined target (C1259, replaces C1258). For every polynomial-size AND of monotone DNFs D: Pr[D(W) = 0, D(W + E(K)) = 1, and every repair
inside K has >= v_0 vertices] <= poly(n) (C kappa n^(-1/2))^(v_0) + n^(-omega(1)). (This is the high part itself; C1258 was a union-bound
proxy that may fail for the reason in (iii).)
Bearing: direct (quantifies the amortisation that F181 demanded and shows its rate is exactly n^(-1/2) per vertex up to |U| ~ (1/2) log n).

## 120. Round 1260 (item 68): the sum over minimal repairs and the repair probability agree up to polynomial factors (Lemma SQR, R320); correction to Section 119 (iii)
Notation: for a monotone circuit or formula g whose planted-minus-W event is described by repairs (DNF, CNF, AND-of-DNFs), let
S_v = E[#{minimal repairs U inside K with |U| >= v}] (expectation over W and K) and B_v = {some minimal repair inside K has >= v vertices};
the high part of the defect is Pr[H_v], H_v = {repaired, and every repair inside K has >= v vertices}, and H_v is a subset of B_v.
Lemma SQR (registered as R320). Pr[H_v] <= Pr[B_v] <= S_v <= (1 + 3a)^(n/2) Pr[B_v]^(1/2) <= e^(3 kappa/2) Pr[B_v]^(1/2).
Proof. The first two inequalities are inclusion and Markov (S_v >= Pr[at least one]). For the third, the number of minimal repairs inside K
is at most 2^|K|, so S_v <= E[2^|K| 1_{B_v}] <= E[4^|K|]^(1/2) Pr[B_v]^(1/2) (Cauchy-Schwarz) and E 4^|K| = (1 + 3a)^n for binomial K. []
Consequences. (i) For kappa = O(log n), e^(3 kappa/2) = n^(O(1)): the minimal-repair sum (C1258) and the repair probability (C1259, in
its B_v form) are equivalent up to a polynomial factor and a square root, i.e. up to doubling v_0. (ii) CORRECTION to Section 119 (iii):
the claimed bad overcount of the minimal-repair sum is at most the factor e^(3 kappa/2) Pr^(-1/2) (in the example there it is
a^|U0| kappa^r <= a^|U0| e^kappa, polynomially above Pr[U0 inside K] = a^|U0|), not unbounded; [Auditor, run 81: for r distinct vertices the count is C(n, r), so the sum is a^|U0| kappa^r / r!, which is what is below a^|U0| e^kappa; kappa^r itself is not, for r > kappa / ln kappa. See item 3 of the run 81 revision.] C1258 and C1259 are interchangeable for
the purposes of C1252. (iii) So the depth-3 core is a single statement: S_v <= poly(n) (C kappa n^(-1/2))^v for polynomial-size AND-of-DNFs.
Bearing: direct (removes a spurious distinction introduced in round 1259; the target for depth 3 is now unambiguous).

## 121. Round 1261 (item 68): the high U-layers are controlled by a repair event (Lemma ULR, R321); the low missing-set part is not needed
Notation of Sections 111 and 112: psi_g(K) = Pr_W[g(W + E(K)) = 1], Dpsi_g its Mobius transform over vertex sets, L_v(g) = a^v sum_{|U| = v}
Dpsi_g(U). For a fixed W put f_W(U) = 1[g(W + E(U)) = 1]; it is monotone in U, and a REPAIR of W is a vertex set U with f_W(U) = 1 > f_W(empty).
Lemma ULR (registered as R321). (a) If g(W) = 1 then f_W is constant and contributes only to U = empty. If g(W) = 0, the Mobius transform of
f_W is supported on unions of minimal repairs: Df_W(U) = sum over nonempty families J of minimal repairs with union U of (-1)^(|J|+1).
(b) For every monotone g and v_0 >= 1:
    | sum_{v >= v_0} L_v(g) | <= E_{W,K}[ #{U subset of K : U a union of minimal repairs of W, |U| >= v_0} ] <= e^(3 kappa/2) Pr[B'_{v_0}]^(1/2),
    B'_{v_0} = { g(W) = 0, and the union of the minimal repairs of W contained in K has at least v_0 vertices }.
[Auditor, run 81: GAP in the proof of (b), repaired. The middle term is not an upper bound (n = 3, g = 'has an edge', v_0 = 3: left side 2 a^3 (1 - p')^3, middle term a^3 (1 - p')^3), and the bound 2^|K| used in the proof is false for |K| >= 28. Correct pointwise bound: 2^(v_0) C(|K|, v_0), which gives |sum_{v >= v_0} L_v(g)| <= min((6 max(1, kappa))^(v_0), e^(4 kappa)) Pr[B'_{v_0}]^(1/2). The displayed right-hand side e^(3 kappa/2) Pr[B']^(1/2) therefore holds whenever (6 max(1, kappa))^(v_0) <= e^(3 kappa/2), in particular for constant v_0 and kappa -> infinity. See item 4 of the run 81 revision at the end of the file (auditor Lemma ULR').]
Proof. (a) f_W is the indicator of the up-set generated by the minimal repairs; the Mobius transform of such an indicator is the
inclusion-exclusion sum over families of generators (as in R313 (b)). (b) sum_{v >= v_0} L_v = E_{W,K} sum_{U subset K, |U| >= v_0} Df_W(U); by (a)
each U contributes at most the number of families with union U in absolute value... more precisely |sum_{U subset K, |U| >= v_0} Df_W(U)| =
|f_W(K) - sum_{U subset K, |U| < v_0} Df_W(U)|, which vanishes unless some union of minimal repairs inside K has >= v_0 vertices (otherwise the
truncated sum is the full sum), and is at most 2^|K| always (at most 2^|K| subsets U, each |Df_W(U)| bounded by the alternating
count, and the truncated inclusion-exclusion over the minimal repairs inside K, of which there are at most 2^|K|, is a partial sum of a
sum of total variation at most 2^|K|). Hence |sum| <= E[2^|K| 1_{B'}] <= E[4^|K|]^(1/2) Pr[B']^(1/2) with E 4^|K| = (1 + 3a)^n <= e^(3 kappa). []
Consequence (conditional one-sided (SPR) for any monotone g). By R311 / R312 the U-layers v < v_0 = O(1) are bounded relative to the
allowance for EVERY monotone g (given the p-biased level-k inequalities), and by R321 the remaining layers are at most e^(3kappa/2) Pr[B']^(1/2).
So the one-sided marginal (SPR) at scale tau/N holds for g as soon as
    Pr[B'_{v_0}(g)] <= e^(-3 kappa) (tau (1 + Delta I(g)) / (2N))^2        (*)
[Auditor, run 81: with Lemma ULR' the sufficient condition is (*') Pr[B'_{v_0}(g)] <= (6 max(1, kappa))^(-2 v_0) (tau (1 + Delta I(g)) / (2N))^2, weaker than (*) for constant v_0 and large kappa; (*) is sufficient when (6 max(1, kappa))^(v_0) <= e^(3 kappa/2).]
for some constant v_0. The missing-set 'low part' of Sections 113-117 is not needed; what remains is (*), a statement about unions of
minimal repairs of polynomial-size monotone circuits. For a single repair (union = one minimal repair) (*) reduces to the high parts already
bounded for DNFs (R316) and CNFs (R317) up to squaring; unions of several small repairs are new: they occur only on {g(W) = 0} and require
K to contain several repairs at once.
Reverse direction (note). (SPR) also needs Pr[m(W + Z') = 1, m(W + E(K)) = 0] small; in the U-expansion this is the same signed quantity
(the defect is Pr_P - Pr_R), so the U-layer bounds (R311, R312, R321) are two-sided: |defect| <= |low layers| + |high layers|. Only the
missing-set decomposition of Sections 113-117 was one-sided; through R321 the reverse direction is covered by the same condition (*).
Bearing: direct. The conditional statement for the closing theorem of item 68 is now: (SPR) (two-sided, marginal) for a monotone g follows
from the level-k inequalities and (*).

## 122. Round 1262 (item 68): multi-vertex anchored completions (Lemma ANCs, R322); what blocks C1261 for DNFs
Setting: D a monotone DNF, X a vertex set (the part of the union of repairs already inside K), D^X = D with the pairs inside X forced.
A term t is anchored at a vertex set S (S disjoint from X, |S| = s) if V(t) is contained in X + S and meets every vertex of S; then
t - E(X) is contained in the free set F(S) = E(S, X) + E(S), and F(S), F(S') are disjoint when S, S' are disjoint.
Lemma ANCs (registered as R322). Let A_s be the (structural, non-random) family of s-sets carrying at least one anchored term and
f = s|X| + C(s, 2). Then
    E_W[ 1[D^X(W) = 0] * #{S in A_s} ] <= s n^(s-1) / (e p'^f),   hence   E_W[ 1[D^X = 0] sum_{S in A_s} a^s ] <= s kappa^s / (e p'^f n).
Proof. Let Q be a maximal vertex-disjoint subfamily of A_s (chosen once, structurally). Every S in A_s meets some member of Q, so
|A_s| <= |Q| s n^(s-1). On {D^X = 0} every anchored term is incomplete; the events {no anchored term at S is complete}, S in Q, depend on the
disjoint sets F(S) and each has probability <= 1 - p'^f; so Pr[D^X = 0] <= (1 - p'^f)^|Q| and |Q|(1 - p'^f)^|Q| <= 1/(e p'^f). []
Use for C1261. While the union X of repairs inside K has fewer than v_0 vertices (v_0 constant), p'^(-f) is a constant, so each growth step
by an anchored set of size s costs at most C(s, v_0) kappa^s / n in expectation: the rate (C kappa n^(-1/2))^(v) of C1261 is beaten by n^(-1/2)
per step. [Auditor, run 81: true for s = 1 only. A step of size s costs n^(-1), against n^(-s/2) for s vertices at that rate: equal for s = 2, worse for s >= 3. What the lemma gives is n^(-1) per STEP, hence n^(-v_0/s_1) for a union of v_0 vertices built from steps of size <= s_1, enough for 'negligible beyond a constant v_0'. C(s, v_0) here is the constant s / (e p'^(s v_0 + C(s,2))), not a binomial coefficient. See the addendum of the run 81 revision.] For DNFs whose terms all have support <= s_1 (constant), every term is anchored at V(t) - X relative to every X.
What blocks the full DNF case (honest gap). (i) A repair adds only V(F_t(W)) - X, which may be a proper subset S' of V(t) - X: the other
vertices of t (edges present in W) are not in K, and t is then NOT anchored at S'; such 'pendant' vertices make candidacy random and
correlated across different S'. (ii) The natural decoupling (Harris) goes the wrong way: candidacy is increasing in the pendant edges and
failure is decreasing, so E[1_fail * #candidates] <= Pr[fail] E[#candidates] loses exactly the cancellation that ANC/ANCs exploit.
(iii) Multi-step: the steps condition on earlier candidacy events, which include pendant edges that may be free edges of later steps.
Needed: a conditional version of ANCs in which the pendant edges are revealed first (they are increasing; conditioning a product measure on
increasing events gives a measure dominating it, under which 'all free sets incomplete' still has probability <= prod (1 - p'^f)): this
works for each step separately; combining steps needs the free sets of a step to be disjoint from the pendant edges revealed earlier.
Bearing: direct. C1261 for DNFs with bounded term support is reduced to the bookkeeping of (i)-(iii); for anchored structure it holds.

## Auditor revision (2026-12-07, second AI audit, run 81: Sections 115 to 121, rounds 1255 to 1261)
Scope: Sections 115 to 121 (R316 DNFH, R317 CNFH, R318 ADH, C1257, F181, C1258, R319 ANC, C1259, R320 SQR, R321 ULR). Original
text unchanged except for four bracketed annotations (Sections 118, 120, 121 (two)). One GAP (proof of ULR (b), repaired below),
one ERROR in a side claim of F181 (the conclusion of F181 stands), three MINOR points. Author scripts need mpmath and were not
rerun; the quoted numbers of r1255, r1256 (one row) and r1258 were recomputed independently. Script:
audits/scripts/audit_r1255_r1261_repairs.py (0.7 s). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 81.
1. Section 118 (F181), 'the minimal repairs are U0 + {w}, total n a^(m + 1)': ERROR. By the definition of Section 117 a repair of
   D = OR_w AND_{u in U0} x_{uw} is a set containing V(F_{T_w}(W)) = {w} + Nbar(w) for some w, Nbar(w) = non-neighbours of w in U0.
   So the minimal repairs are the inclusion-minimal sets among {w} + Nbar(w); U0 + {w} is one only if w has no neighbour in U0.
   With X_w = |Nbar(w)| ~ Bin(m, 1 - p') (independent over w, and D fails iff all X_w >= 1):
       E[1[D fails] sum_w a^(1 + X_w)] = (n - m) a ((p' + (1 - p') a)^m - p'^m) (1 - p'^m)^(n - m - 1),
   an upper bound for the minimal-repair sum, and its part with X_w = 1 (the 2-sets {u, w}, always minimal),
   (n - m) a^2 m (1 - p') p'^(m - 1) (1 - p'^m)^(n - m - 1), is a lower bound. Values (c = 1.5): 4.80e-11 (p' = 0.5, n = 1e6, m = 30),
   4.94e-18 (1e9, m = 45), 3.58e-25 (1e12, m = 60); 7.20e-11, 3.79e-18, 5.36e-25 for p' = 0.25; not 1.39e-130. Per size v the sum is
   at most n^(1 - c) (kappa m / (p' n))^v up to constants, so the example remains consistent with C1258, and F181 itself (C1257
   false: weight a (n - m) given U = U0) is unaffected: second AI audit: no gap found for the counterexample. Two side effects:
   (i) the 2-vertex part times N is 24.0, 2.47, 0.18 (p' = 0.5) in the three rows, i.e. not negligible at scale 1/N for c = 1.5 and
   n = 1e6; it is a v = 2 (single missing pair) contribution, the part that cancels against Z in the decomposition of Section 113,
   so it does not enter any high part; (ii) the 'Diagnosis' and the example of Section 119 (iii) ('with U0 inside K ... minimal
   repairs of size |U0| + r') presuppose repairs containing U0, which this DNF does not have; Section 119 (iii) was withdrawn in
   Section 120 anyway. The same wrong figure is quoted in FAILED_APPROACHES.md (F181).
2. Section 117, Lemma ADH. No gap found. The factor 2 is not needed: the leaves of depth r number at most L_*^r and each has
   weight at most a^r, so H_{>= v_0}(D) <= sum_{r >= v_0/s} (L_* a)^r (for L_* a < 1). Checked exactly on 2000 random instances.
3. Section 120. Lemma SQR: no gap found (the chain is elementary). MINOR: (a) in consequence (ii) the count of minimal repairs
   'U0 plus r distinct vertices' is C(n, r), so the sum is a^|U0| kappa^r / r! <= a^|U0| e^kappa; kappa^r is not below e^kappa
   for r > kappa / ln kappa. (b) Consequence (i): the passage from Pr[B_v] to S_v halves the exponent, so a bound
   Pr[B_v] <= poly (C kappa n^(-1/2))^v gives only S_v <= poly (C kappa n^(-1/2))^(v/2): 'interchangeable' is correct for the
   purpose 'negligible beyond a constant v_0', not for the rate n^(-1/2) per vertex written in (iii). (c) C1259 is stated for H_v
   (every repair inside K is large); SQR compares S_v with B_v (some minimal repair inside K is large), which contains H_v and can
   be much larger; a bound on H_v does not give one on B_v or S_v.
4. Section 121, Lemma ULR (b): GAP, repaired. Part (a) is correct (checked for all 168 monotone functions on 4 points). In (b):
   - The middle term E #{U subset of K : U a union of minimal repairs, |U| >= v_0} is not an upper bound for |sum_{v >= v_0} L_v|,
     because |Df_W(U)| can exceed 1. Example: n = 3, g = 'the graph has an edge', v_0 = 3. If W is empty, f_W(U) = 1[|U| >= 2] and
     Df_W({1,2,3}) = -2; otherwise g(W) = 1. So |L_3| = 2 a^3 (1 - p')^3, while the middle term is a^3 (1 - p')^3.
   - 'at most 2^|K| always' is false: for f = 1[|U| >= 2] (same g, W empty) and |K| = k,
     sum_{U subset K, |U| >= v} Df(U) = (-1)^v (k C(k-2, v-2) - C(k-1, v-1)), which exceeds 2^k in absolute value from k = 28 on
     (k = 28, v = 15: 271158500 > 268435456) and is of order 2^k sqrt(k). ('Total variation at most 2^|K|' is not true for
     the inclusion-exclusion sum over up to 2^|K| generators.) At degenerate parameters the displayed final inequality itself
     fails: n = 40, a = 1, v_0 = 20, p' = 1e-4, g = 'has an edge': left side 1.179e12, right side (1 + 3a)^(n/2) Pr[B']^(1/2) =
     1.057e12. In the intended regime (a = kappa/n small, v_0 constant) it is true, by the following.
   Auditor Lemma ULR' (replaces the two bounds). Let f be any function from the subsets of a k-set K to [0, 1], Df its Mobius
   transform and 1 <= v <= k. Then
       T_v := sum_{U subset K, |U| >= v} Df(U) = f(K) + sum_{X subset K, |X| < v} (-1)^(v - |X|) C(k - |X| - 1, v - |X| - 1) f(X),
   hence |T_v| <= 2^v C(k, v) (and T_v = 0 for k < v).
   Proof. Df(U) = sum_{X subset U} (-1)^(|U| - |X|) f(X). The coefficient of f(X) in T_v is, with j = |X|, r = k - j,
   sum_{i >= max(0, v - j)} (-1)^i C(r, i). For j >= v this is (1 - 1)^r = 1[X = K]. For j < v (so r >= 1), with s = v - j >= 1:
   sum_{i >= s} (-1)^i C(r, i) = - sum_{i < s} (-1)^i C(r, i) = (-1)^s C(r - 1, s - 1). For the bound: C(k, j) C(k - j - 1, v - j - 1)
   <= C(k, j) C(k - j, v - j) = C(k, v) C(v, j), sum_{j < v} C(v, j) = 2^v - 1, and f(K) <= 1 <= C(k, v). []
   Consequence (repaired ULR (b)). For every monotone g and v_0 >= 1, with f = f_W: T_{v_0}(f_W, K) = 0 unless B'_{v_0} holds (by
   (a): otherwise no U inside K with |U| >= v_0 is a union of minimal repairs), so
       |sum_{v >= v_0} L_v(g)| <= E[2^(v_0) C(|K|, v_0) 1_{B'}] <= 2^(v_0) (E C(|K|, v_0)^2)^(1/2) Pr[B'_{v_0}]^(1/2).
   Since C(x, v)^2 = sum_{u = v}^{2v} C(u, v) C(v, u - v) C(x, u) (count pairs of v-sets by their union) and E C(|K|, u) = C(n, u) a^u <=
   kappa^u / u!, E C(|K|, v)^2 <= 4^v 2^v max(1, kappa)^(2v) / v!, and 2^v C(k, v) <= 3^k with E 9^|K| <= e^(8 kappa). Therefore
       |sum_{v >= v_0} L_v(g)| <= min( (6 max(1, kappa))^(v_0), e^(4 kappa) ) Pr[B'_{v_0}]^(1/2).
   For constant v_0 the factor is polylogarithmic (the author's e^(3 kappa/2) is n^(O(1))); the author's display holds whenever
   (6 max(1, kappa))^(v_0) <= e^(3 kappa/2), e.g. v_0 <= 24 at kappa = 105. The sufficient condition for (SPR) becomes
       (*')  Pr[B'_{v_0}(g)] <= (6 max(1, kappa))^(-2 v_0) (tau (1 + Delta I(g)) / (2N))^2.
   Checked: identity and bound for all monotone f on 4 points and random monotone f on 7 points; the binomial identity for x < 15.
5. Not errors, recorded for the reader. (i) Section 115: B'_v <= C_p^v uses C_p >= e (minimum of 2 p'^(-1/2) / ln(1/p') at
   p' = e^(-2)); all ten quoted values of B'_v reproduced. (ii) Section 116 (a): the count 2 w^v also covers w = 1 (one leaf);
   the row v_0 = 13 (p' = 0.5, n = 1e6, eps = 1/2) reproduced; the other rows of r1256 were not recomputed. (iii) Section 119, Lemma
   ANC: holds as stated (150 exact instances); it is a statement for a FIXED U, while in the branching U depends on W: (i)
   of that section is a heuristic, as the author says. (iv) Section 121, 'Reverse direction': marginal (SPR) (Section 94) is the
   one-sided inequality on Pr_P - Pr_R; a two-sided bound on the signed defect covers it, but does not bound
   Pr[m(R) = 1, m(Y) = 0] under a coupling. (v) The low layers v < v_0 still rest on R311 / R312 (conditional on LVk and on
   Lemma WR, see the run 80 revision); nothing in Sections 115 to 121 changes that.
Verdict: R316, R317, R318, R319, R320: second AI audit: no gap found. R321: second AI audit: gap repaired (constant
min((6 max(1, kappa))^(v_0), e^(4 kappa)) instead of e^(3 kappa/2); condition (*') instead of (*)). F181: counterexample confirmed,
ERROR in the stated repair cost. Not PROVEN: this is an AI audit of the same family as the author.
Addendum (run 81, same day): Section 122 (round 1262, Lemma ANCs, R322), which arrived during the run. Lemma ANCs: second AI
audit: no gap found. Checked: t - E(X) is nonempty and inside F(S) (|F(S)| = f), so each anchored term is complete with
probability >= p'^f; the sets F(S), S in Q, are disjoint; an s-set meets at most s C(n, s-1) <= s n^(s-1) others; x (1 - y)^x <= 1/(e y).
120 exact instances on 5 vertices (script mode ancs). MINOR (annotated in place): the comparison with the rate
(C kappa n^(-1/2))^v holds for s = 1 only; the usable statement is n^(-1) per growth step. As in Section 119, the lemma is for a
FIXED X, while in the growth process X depends on (W, K); the author lists this under (iii). The 'Needed' paragraph is a plan,
not audited as a proof.

## 123. Round 1263 (item 68): K-first decoupling of the union event (Lemma KFD, R323); how it removes the pendant-edge problem for DNFs
Setting: D a monotone DNF; B'_{v_0} = {D(W) = 0, the union of V(F_t(W)) over terms t with F_t(W) inside E(K) has >= v_0 vertices} (Section 121). [Auditor, run 82: this is NOT the event of Section 121. Section 121 takes the union of the MINIMAL repairs inside K; here the union runs over all sets V(F_t(W)) inside E(K), minimal or not. The event defined here contains the one of Section 121 (every minimal repair is some V(F_t(W))), so every upper bound below is valid for Section 121's event, but the two differ by more than any polynomial factor for DNFs with a common pair: see item 1 of the run 82 revision.]
Condition on K and on omega = W restricted to E(K); write W' for W outside E(K) (independent of (K, omega), product measure p').
For a term t put t_in = t cap E(K), t_out = t - E(K). Given (K, omega): D(W) = 0 iff D_omega(W') = 0, where D_omega = OR{ t_out : t_in subset of
omega }; and t has F_t(W) inside E(K) iff t_in is not inside omega and t_out is inside W' ('t active'); then F_t(W) = t_in - omega is fixed.
Lemma KFD (registered as R323).
    Pr[B'_{v_0}] <= E_{K, omega}[ Pr_{W'}( D_omega(W') = 0 ) * Pr_{W'}( union over active t of V(t_in - omega) has >= v_0 vertices ) ].
Proof. Given (K, omega), {D_omega(W') = 0} is decreasing in W' and the union event is increasing in W' (more pairs present activate more
terms, and each active term contributes the fixed set V(t_in - omega)); Harris for the product measure on W'. []
Why this disposes of pendant edges. In Section 122 the obstacle was that 'pendant' vertices of a term (attached by present pairs, outside
the repair) make candidacy random and correlated with failure. Here every pendant pair of an active term lies in t_out, i.e. in W', and the
union event depends on W' only monotonically; the failure factor is separated by Harris and kept (it is not discarded). The cancellation
that ANC/ANCs exploited is now carried by the explicit factor Pr[D_omega(W') = 0] (Janson: <= exp(-mu_omega + Delta_omega) with
mu_omega = sum_{t_in subset omega} p'^|t_out|), while the union factor only sees the terms ACTIVE given (K, omega).
Remaining statement (C1263, for DNFs). For polynomial-size monotone DNFs, E_{K, omega}[ Pr(D_omega = 0) * Pr(union of active >= v_0) ] <=
poly(n) (C kappa n^(-1/2))^(v_0). Calibrations: OR of all pairs (Pr(D_omega = 0) = (1 - p')^(N - C(k,2))); F181's example (union large only if
U0 inside K, probability a^|U0|); ORs of polynomially many clique indicators (active terms need |X cap K| >= 2 and t_out present; the
expected number of active terms is L sum_j C(t, j) a^j p'^(C(t,2) - C(j,2)), and failure forces L p'^C(t,2) small), all consistent.
Bearing: direct. C1261 for DNFs is reduced to C1263, a product of a failure probability and a monotone union probability given (K, omega).

## 124. Round 1264 (item 68, last round): localized circuits of any depth (Lemma LOC, R324); the conditional theorem of item 68 (Theorem CT68, R325); pequalnp recheck; closing summary
Lemma LOC (registered as R324). Let g be a monotone function of the pairs inside a vertex set V_g (any circuit, any depth). Every minimal
repair of W lies inside V_g (g(W + E(U)) depends on U only through U cap V_g), so B'_{v_0}(g) implies |K cap V_g| >= v_0 and
    Pr[B'_{v_0}(g)] <= Pr[Bin(|V_g|, a) >= v_0] <= (e kappa |V_g| / (n v_0))^(v_0).
Hence condition (*') holds for every g with |V_g| <= n^(1 - eps), for every v_0 > (2 + o(1)) / eps + O(1) (the (*') threshold is
n^(-2 - o(1)) for kappa = O(log n) and constant v_0). [] [Auditor, run 82: MINOR, wrong constant. N = C(n, 2), so (tau / (2N))^2 = n^(-4 - o(1)): the (*') threshold is n^(-4 - o(1)), and the bound (e kappa |V_g| / (n v_0))^(v_0) = n^(-eps v_0 + o(1)) gives (*') for v_0 > (4 + o(1)) / eps, not (2 + o(1)) / eps. The probability bound itself is correct.]
Bearing: calibration with direct consequence: C1261 holds for all localized monotone circuits (support on n^(1 - eps) vertices) of any size
and depth; the open cases are circuits that look at a positive fraction of the vertices.
Theorem CT68 (conditional theorem of item 68; registered as R325). Fix p' in (0, 1), kappa <= C log n, tau = (log N)^(o(1)), Delta as in
R300. Assume (H1) the p-biased level-k inequalities W_k(h) <= K_k mu^2 log^k(e/mu) for k <= k_0(v_0) (used in R311, R312), and (H2) condition
(*') of R321 / auditor Lemma ULR' for every monotone circuit m of size N^(O(1)): Pr[B'_{v_0}(m)] <= (6 max(1, kappa))^(-2 v_0)
(tau (1 + Delta I(m)) / (2N))^2 for a constant v_0. Then the two-sided marginal (SPR) holds at milestone-B scale:
|Pr[m(G(n, p') + E(K)) = 1] - Pr[m(G(n, p)) = 1]| <= tau (1 + Delta I(m)) / N for every such m, hence C1229 (R300) and, with hypothesis (S)
and R295, milestone B.
Proof. Exact U-expansion (Section 111): defect = [v = 2 bracket] + sum_{3 <= v < v_0} L_v + sum_{v >= v_0} L_v. The bracket is O(a^4 sup |phi''|)
(PL1 at M = N; auditor's WR at M = N, run 80); the layers 3 <= v < v_0 are bounded relative to the allowance by R311 / R312 under (H1); the
tail is bounded by ULR' and (H2). []
Unconditional parts toward (H2): single-repair high parts of polynomial-size DNFs (R316) and CNFs (R317); OR-of-CNFs (R317 (c));
AND-of-DNFs with sublinear term counts (R318); anchored growth of the union of repairs (R319, R322); K-first decoupling for DNFs (R323,
reducing (H2) for DNFs to C1263); localized circuits of any depth (R324). Open: C1263 (DNFs), the union forms for CNFs and depth 3, general
depth (where F178 and F180 exclude Fourier methods and the standard approximation method), (H1) constants, hypothesis (S).
pequalnp recheck: FETCH_HEAD 4db4bf9 unchanged since round 1254 ('Land 59 proofs (record-first archive)'); no new material.
Closing summary of item 68 (rounds 1255-1264). Results: R316 (DNFH), R317 (CNFH), R318 (ADH), R319 (ANC), R320 (SQR), R321 (ULR, repaired by
audit run 81), R322 (ANCs), R323 (KFD), R324 (LOC), R325 (CT68, conditional). Failed / corrected: F181 (C1257 false; repair cost corrected
by audit 81); C1258 / C1259 merged by R320. Computations r1255, r1256, r1258. Item 69 opened on C1263 and the CNF / depth-3 union forms.
Bearing: direct (milestone B via (SPR) is now conditional on two explicit statements, (H1) standard and (H2) a repair-union bound for
polynomial-size monotone circuits, proved here for depth <= 2 single repairs, localized circuits and anchored growth).

## 125. Round 1265 (item 69): the Harris product of R323 is too lossy (F182); a correlation-preserving refinement (Lemma KFD', R326) and C1265
Counterexample to C1263 (bounded support, polynomial size). Fix a pair e0 and let D = x_{e0} AND TRI, TRI = OR over triples {x, y, z} of the
triangle on them; as a DNF, D has the C(n, 3) terms {e0} + triangle(x, y, z) (support <= 5). For K avoiding the endpoints of e0 (probability
1 - O(kappa/n)) and |K| >= v_0: (i) Pr_{W'}(D_omega = 0) >= Pr(e0 absent) = 1 - p'; (ii) given e0 present, every triangle of K with a pair
missing in omega is active (its outside part is just e0), so the union of active repairs is all of K up to vertices lying in no triangle
of K with a missing pair, and Pr(union >= v_0 | K, omega) >= p' (1 - o(1)) once |K| >= v_0 + 3 and omega is not complete. Hence
E_{K,omega}[Pr(D_omega = 0) Pr(union >= v_0)] >= (1 - p') p' Pr[|K| >= v_0 + 3] (1 - o(1)) = Theta(1), while the true Pr[B'_{v_0}(D)] <=
Pr[G(n, p') is triangle-free] = exp(-Omega(n^2)): on {e0 absent} no repair inside K exists, and on {e0 present} D(W) = 0 forces W
triangle-free. [Auditor, run 82: correct for the event of Section 121 (minimal repairs) and v_0 >= 3. For the event as defined in Section 123 it is false: if both endpoints of e0 lie in K and e0 is absent, every triangle inside K gives a set V(F_t(W)) inside K, and Pr[B'] >= (1 - p') a^2 (1 - o(1)). Also 'Pr(union >= v_0 | K, omega) >= p' (1 - o(1)) once omega is not complete' should read: equals p' or more exactly when at least v_0 vertices of K lie on a pair of E(K) missing from omega. The conclusion (C1263 false) is unaffected. Item 1 of the run 82 revision.] Harris separates the failure event from the union event although both depend on the same outside pair e0.
Lemma KFD' (registered as R326). For a monotone DNF D, given (K, omega), with active candidates t (t_in not inside omega, F_t = t_in - omega):
    Pr[B'_{v_0} | K, omega] <= sum over families T of candidates whose sets V(F_t) have union >= v_0 and that are minimal with this property
                               of p'^|S_T| Pr_{W'}( D_omega^{S_T}(W') = 0 ),   S_T = union over t in T of t_out,
where D_omega^{S} is D_omega with the pairs of S forced present. Proof: B' given (K, omega) implies that some minimal such family is
active, i.e. S_T inside W', and D_omega(W') = 0; Pr[S_T inside W', D_omega(W') = 0] = p'^|S_T| Pr[D_omega^{S_T}(W'') = 0] exactly (W' restricted
to the complement of S_T is a product measure). Union bound over T. []
In the counterexample every family contains e0 in S_T, and D_omega^{S_T} contains TRI, so each summand is exp(-Omega(n^2)): the refinement
keeps the correlation that Harris discarded.
Conjecture C1265 (replaces C1263). For polynomial-size monotone DNFs, E_{K, omega}[ sum over minimal families T as above of p'^|S_T|
Pr(D_omega^{S_T} = 0) ] <= poly(n) (C kappa n^(-1/2))^(v_0). Minimal families have at most v_0 members; for bounded support s_1 they have at
least v_0 / s_1 members. [Auditor, run 82: C1265 is false as stated for the same D = x_{e0} AND TRI, for every v_0 > 4 + 2 deg(poly): when K contains both endpoints of e0 and e0 is not in omega (probability (1 - p') a^2), D_omega has no terms and the triangles inside K are candidates with empty outside part, so the summand of a family of such triangles is 1. The expectation is at least (1 - p') a^2 (1 - o(1)) for every v_0. The union must be restricted to minimal repairs. Item 1 of the run 82 revision.]
Bearing: direct (corrects the DNF reduction of round 1263; the failure factor must be evaluated after forcing the outside parts of the
active terms).

## 126. Round 1266 (item 69): linear DNFs: exact factorisation of the union event (Lemma LIN, R327)
A monotone DNF is LINEAR if its terms are pairwise edge-disjoint (as pair sets). Notation as in Sections 123 and 125; s = max support,
c_s = p'^(-C(s,2)), mu = sum_t p'^|t|, and for a vertex set K: t touches K if some pair of t lies inside K (t_in nonempty),
mu_t(K) = sum over touching t of p'^|t|, and m_t(K) = sum over touching t of p'^|t_out| <= c_s mu_t(K).
Lemma LIN (registered as R327). For a linear DNF D and r = ceil(v_0 / s):
    Pr[B'_{v_0}(D)] <= E_K[ exp(-(mu - mu_t(K))) * m_t(K)^r / r! ] <= E_K[ exp(-(mu - mu_t(K))) (c_s mu_t(K))^r / r! ].
Proof. Given (K, omega): the terms are edge-disjoint, so the events {t_out inside W'} for distinct terms are independent, and D_omega's
terms (t_in inside omega) and the active candidates (t_in not inside omega) are disjoint sets of terms with disjoint pair sets; hence
Pr[B' | K, omega] = Pr(D_omega(W') = 0) * Pr(union of active >= v_0) EXACTLY (no Harris loss; the F182 mechanism needs two terms sharing a
pair). Pr(D_omega = 0) <= prod over non-touching terms (1 - p'^|t|) <= exp(-(mu - mu_t(K))) (non-touching terms belong to D_omega for every
omega). The union needs at least r active terms; the actives are independent with probabilities <= p'^|t_out|, so Pr(>= r active) <=
e_r(p'^|t_out| : t touching) <= m_t(K)^r / r!. Average over K. []
Consequences. (i) F182-type losses cannot occur for linear DNFs. (ii) (H2) for linear DNFs reduces to a large-deviation statement for the
weighted pair count mu_t(K) = sum over pairs e inside K of w_e (w_e = p'^|t_e| for the unique term containing e, 0 if none): since
E_K mu_t <= a^2 C(s,2) mu, the bound is small whenever mu is not too large and mu_t(K) rarely exceeds a constant; when mu is large, the factor
exp(-(mu - mu_t)) dominates unless K captures almost all of mu, which costs a^(|K-relevant vertices|). (iii) Example: the OR of all pairs is
linear, mu = N p', and the bound is <= exp(-N p' + k^2 p') k^(2r): negligible, as it should be.
Bearing: direct. (H2) is reduced, for linear DNFs, to a concrete large-deviation estimate for a weighted edge count inside the random set K.

## 127. Round 1267 (item 69): (H2) for linear DNFs with bounded term support, of any size (Theorem LINB, R328)
Notation of Section 126: D linear (pairwise edge-disjoint terms), support <= s, C_s = C(s, 2), c_s = p'^(-C_s), mu = sum_t p'^|t|. For a pair e
let w_e = p'^|t_e| for the unique term t_e containing e (0 if none); Lambda = sum_e w_e <= C_s mu; Lambda_max = max_u sum_{e containing u} w_e
<= C_s mu; A = a C_s mu.
Theorem LINB (registered as R328). For every linear monotone DNF with support <= s, every v_0 >= 2 and kappa = o(n):
    Pr[B'_{v_0}(D)] <= C(s, v_0) a A^(v_0 - 1)                                          if mu <= mu_0 := 8 kappa^2,
    Pr[B'_{v_0}(D)] <= C(s, v_0) mu^(ceil(v_0/s)) e^(-mu/2) + Pr[|K| >= sqrt(mu/2)]       if mu > mu_0,
with C(s, v_0) depending only on s, v_0, p'. In particular, for kappa <= C log n: if mu <= mu_0 then A <= C' kappa^3 / n and
Pr[B'] <= C (kappa/n)(C' kappa^3/n)^(v_0 - 1); if mu > mu_0 then Pr[B'] <= exp(-Omega(kappa^2)) + exp(-Omega(sqrt(mu) log(sqrt(mu)/kappa))).
Hence condition (*') holds for all such D once v_0 >= 4 + o(1) in the first regime; in the second regime the bound is
exp(-Omega(log^2 n)) for kappa = Theta(log n), superpolynomially small. So (H2) holds for every linear monotone DNF with bounded
term support, without any size restriction. [Auditor, run 82: GAP in this paragraph, repaired; the two displayed bounds are correct (the first needs A <= 1, i.e. kappa^3 <= n / (8 C_s), not only kappa = o(n)). The second-regime bound is NOT exp(-Omega(log^2 n)): at mu just above 8 kappa^2 the term Pr[|K| >= sqrt(mu/2)] = Pr[|K| >= 2 kappa] is exp(-(2 ln 2 - 1 + o(1)) kappa) = n^(-0.386 C) for kappa = C ln n, which is above the (*') threshold n^(-4 - o(1)) for C < 10.3. Repair: the proof of the first bound uses only A <= 1, so split at mu* = n^(1/8) instead of 8 kappa^2; then (*') holds for v_0 >= 5 and every kappa = n^(o(1)). Item 2 of the run 82 revision.]
Proof. Start from R327: Pr[B'] <= E_K[exp(-(mu - mu_t(K))) * E#] where E# is the expected number of families of r = ceil(v_0/s) active terms
whose in-parts span >= v_0 vertices, and mu_t(K) <= #{pairs inside K carrying a term} <= C(|K|, 2) (linearity: one term per pair).
(i) Small mu. Drop the exponential factor (<= 1). A family of r touching terms is specified by one representative pair e_i of each
term inside K (distinct terms, hence distinct pairs); the remaining in-vertices of t_i are determined by t_i and must also lie in K.
Group the representative pairs into the connected components of the graph they form; a component with v_i vertices has a spanning
tree, so the sum over its embeddings of prod w_{e} (non-tree pairs bounded by 1) is at most Lambda Lambda_max^(v_i - 2), and its vertices
lie in K with probability a^(v_i). The extra determined vertices cost a factor a each with no sum. Each active term contributes
p'^|t_out| <= c_s w_e. With A <= 1 (true for mu <= mu_0 and kappa^3 = o(n)), a component contributes <= a^2 Lambda (a Lambda_max)^(v_i - 2)
<= a A^(v_i - 1), so a configuration spanning v' >= v_0 vertices in c >= 1 components contributes <= a^c A^(v' - c) <= a A^(v_0 - 1); the
number of component shapes is bounded in terms of r and s.
(ii) Large mu. On {C(|K|, 2) <= mu/2}: exp(-(mu - mu_t)) <= e^(-mu/2), and E# <= (c_s mu)^r / r! (each active term has probability <= c_s
p'^|t| and the actives are independent by linearity). Otherwise |K| >= sqrt(mu/2) (roughly), a binomial tail. []
Bearing: direct. First class of DNFs, closed under arbitrary size, for which (H2) is proved outright; the general DNF case now needs a
decomposition into linear pieces plus overlap cores (F182 is an overlap core).

## 128. Round 1268 (item 69): (H2) for bounded-support DNFs of bounded pair-degree (Theorem PDB, R329)
Setting: D a monotone DNF with term support <= s; its PAIR-DEGREE d is the maximum over pairs e of the number of terms containing e
(linear = pair-degree 1). C_s = C(s, 2), c_s = p'^(-C_s), mu = sum_t p'^|t|, w_e = sum_{t containing e} p'^|t|, Lambda = sum_e w_e <= C_s mu,
Lambda_max = max_u sum_{e containing u} w_e <= C_s mu, A = a C_s mu, and v_1 = ceil(v_0 / (s (1 + C_s d))).
Theorem PDB (registered as R329). For every such D (any size) and kappa = o(n):
    Pr[B'_{v_0}(D)] <= C(s, d, v_0) a A^(v_1 - 1)                                                   if mu <= 8 d kappa^2,
    Pr[B'_{v_0}(D)] <= C(s, d, v_0) mu^(v_1) exp(-mu / (4 (1 + 2 C_s d))) + Pr[|K| >= sqrt(mu/(2d))] - type tail   otherwise.
So for constant s, d and kappa <= C log n, condition (*') holds once v_1 >= 4 + o(1), i.e. v_0 >= 4 s (1 + C_s d) + O(1). [Auditor, run 82: same GAP and same repair as in Section 127: the binomial tail at mu just above 8 d kappa^2 is only exp(-Theta(kappa)); split at mu* = n^(1/8). Conclusion unchanged for v_1 >= 5. Item 2 of the run 82 revision.]
Proof. (1) Extraction. If B' holds there is a minimal active family T with union >= v_0; each member has a private vertex, so v_0 / s <= |T|.
Greedily choose members pairwise EDGE-DISJOINT: each chosen member excludes at most C_s d others (pair-degree), so the chosen T' has
|T'| >= |T| / (1 + C_s d) >= v_1 members, still with private vertices; their outside parts are pairwise disjoint.
(2) Forcing and far terms. As in R326, Pr[B' | K, omega] <= sum over edge-disjoint families T' of v_1 active candidates of
prod_{t in T'} p'^|t_out| * Pr(D_omega^{S_T'} = 0). Let Z = K + V(T') and D_far the terms with no pair inside Z; their pairs avoid E(K) and
S_T', so Pr(D_omega^{S_T'} = 0) <= Pr(D_far = 0), and D_far has pair-degree <= d, hence Janson's Delta <= C_s d mu_far and
Pr(D_far = 0) <= exp(-mu_far / (2 (1 + 2 C_s d))) (Janson's inequality in the form exp(-mu^2 / (2(mu + 2 Delta)))). Moreover
mu_far >= mu - d C(|Z|, 2).
(3) Counting. Choose for each member a representative pair inside K; summing over terms through a pair gives the weight w_e (times c_s).
Components and spanning trees as in R328 give, for mu <= 8 d kappa^2 (so A <= 1 for kappa^3 = o(n)), at most C a A^(v_1 - 1) after
dropping the failure factor. For larger mu, on {d C(|Z|, 2) <= mu/2} the failure factor is <= exp(-mu / (4 (1 + 2 C_s d))) and the family count
is <= (c_s mu)^(v_1) / v_1!; the complement forces |K| >= roughly sqrt(mu / (2d)), a binomial tail. []
Calibration. F182's DNF (x_{e0} AND triangle) has pair-degree about n^3 at e0, outside the theorem, as it must be: its loss came exactly
from one heavy pair. Polynomial-size DNFs may have heavy pairs; the remaining step is to force the heavy pairs (kernels) and apply
Theorem PDB to the light remainder.
Bearing: direct. (H2) is now proved for all bounded-support DNFs of bounded pair-degree (any size); open: heavy pairs / kernels.

## 129. Round 1269 (item 69): a heavy/light split with a polynomial threshold does not work (F183); kernel iteration (C1269)
Attempt. Split the pairs of a polynomial-size bounded-support DNF (L <= N^c terms, term size <= q = C(s, 2)) into heavy pairs (in > d terms;
at most L q / d of them) and light pairs, apply Theorem PDB (R329) to the families avoiding heavy pairs, and handle a family through a heavy
pair e by forcing e (R326): with e present and D(W) = 0, the residual DNF D'_e = OR{t - e : e in t} must fail.
Why it fails (F183). (i) R329's exponent is v_1 = ceil(v_0 / (s(1 + q d))): to keep v_1 >= 4 with v_0 = O(1) one needs d = O(1), but then
heavy pairs number up to L q / d = N^(c + o(1)). (ii) A heavy pair inside K costs only a^2, and a union bound over the heavy pairs gives
a^2 L q / d = kappa^2 n^(2c - 2 + o(1)) / d, which is not small unless d >= n^(2c - 2 + Omega(1)), contradicting (i). (iii) Heavy pairs
inside K are genuinely different: if e is missing in omega, every term through e has e in F_t and is active as soon as its outside part
is present, so the active family through e can be large; its union, however, is controlled by the in-K parts t_in - omega, which for
terms with only e inside K is just the two endpoints of e. So the danger is not the number of active terms through e but the number of
distinct in-K structures they carry, which a pair-degree threshold does not measure.
Kernel iteration (C1269). For a DNF with term size <= q, call a set S of pairs a kernel of the family T_S = {t : S subset of t}; for the
union event only the in-K parts matter, so classify active terms by (S_in, S_out) = (t_in, kernel part of t_out). Conjecture C1269: for
polynomial-size bounded-support DNFs, after forcing the kernel parts of a minimal active family, the residual DNF fails with probability
at most n^(-C) times the inverse of the number of such families with the same in-K pattern (a 'rich residual or few families' dichotomy,
iterated at most q times along kernels of increasing size), which gives (H2) for all polynomial-size bounded-support DNFs. This is the
structure of the hypergraph container / Janson-with-kernels arguments and is a natural joint task.
Bearing: direct (negative): rules out the cheap extension of R329 and identifies the quantity (distinct in-K patterns per kernel) that
a proof must control.

## 130. Round 1270 (item 69): one heavy kernel (Lemma KER1, R330); conditioning on the heavy-pair pattern
Setting: D = D_L OR (x_e AND D'_e), a monotone DNF in which the pair e lies in no term of D_L, and D^e := D_L OR D'_e (e forced present).
Lemma KER1 (registered as R330). For every v_0 >= 6:
    Pr[B'_{v_0}(D)] <= Pr[B'_{v_0}(D^e)] + Pr[B'_{floor(v_0/2) - 2}(D_L)] + Pr[B'_{floor(v_0/2) - 2}(D^e)].
In particular, if D_L and D'_e have support <= s and D^e has pair-degree <= d, Theorem PDB (R329) bounds all three terms, so (H2) holds
for D with v_0 replaced by about 2 v_0 + 4, however large the degree of e is (e.g. F182's DNF: D_L empty, D'_e = triangle-exists). [Auditor, run 82: for F182's DNF the three terms are bounded directly (B'(D_L) is empty, B'(D^e) is inside {W triangle-free}), not by Theorem PDB: 'triangle-exists' has pair-degree n - 2. Lemma KER1 itself: no gap found; here B' is the minimal-repair event of Section 121, and R329 applies because it bounds the larger event of Section 123. See the addendum of the run 82 revision.]
Proof. On {e in W}: D(W + E(U)) = D^e(W + E(U)) for every U, so B'(D) and B'(D^e) coincide there. On {e not in W}: D(W) = D_L(W) (terms
through e are incomplete), and for U inside K, D(W + E(U)) = D_L(W + E(U)) if U does not contain both endpoints of e, and = D^e(W + E(U))
if it does. Hence every minimal repair of D inside K is either a minimal repair of D_L, or contains e's endpoints and is e's endpoints
plus a subset of a minimal repair of D^e (if D^e(W) = 1, e's endpoints alone form the minimal repair). So the union of minimal repairs
of D inside K is contained in (union for D_L) + {endpoints of e} + (union for D^e when D^e(W) = 0); if it has >= v_0 vertices then one of
the two unions has >= floor(v_0/2) - 2 vertices (the event for D^e requires D^e(W) = 0, i.e. it is B' for D^e). []
Many kernels: conditioning on the heavy-pair pattern. Let H be the set of heavy pairs (degree > d) and condition on the pattern
P = W restricted to H. Given P, D(W) equals the DNF D^P obtained by forcing the present heavy pairs and deleting the terms through absent
ones; every pair of D^P is light, so D^P has pair-degree <= d (forcing never increases the number of terms through a light pair). The
remaining difficulty is the repairs: a repair U inside K may switch on absent heavy pairs inside E(K), changing D^P into D^(P + H cap E(U)).
If at most h_0 heavy pairs lie inside K, KER1-type splitting h_0 times costs a factor 2^(h_0) in v_0 and gives (H2) whenever
E[2^(h_0) ...] is controlled; but for dense heavy structure (e.g. every pair heavy, as for 'triangle exists', where D(W) = 1 almost
surely anyway) h_0 is of order kappa^2 and this splitting is too costly. Open (C1270): handle many absent heavy pairs inside K at once,
using that each switched-on heavy pair adds only its two endpoints (already in K) and that D^(P') for all P' between P and P + (H cap E(K))
are light DNFs of pair-degree <= d sharing the same far part.
Bearing: direct. A single heavy kernel of any degree is harmless (R330); F182's DNF is covered; many heavy pairs inside K remain.
## Auditor revision (2026-12-07, second AI audit, run 82: Sections 123 to 128, rounds 1263 to 1268)
Scope: Sections 123 to 128 (R323 KFD, R324 LOC, R325 CT68, F182, R326 KFD', C1265, R327 LIN, R328 LINB, R329 PDB), read completely.
Section 129 (round 1269) arrived during the run and is NOT audited. Original text unchanged except for six bracketed annotations
(Sections 123, 124, 125 (two), 127, 128). One GAP (the '(H2) holds' paragraphs of LINB and PDB, repaired below), one ERROR
(conjecture C1265 and one sentence of F182, both caused by a change of definition of B'), two MINOR points. Script:
audits/scripts/audit_r1263_r1268_dnf_union.py (about 50 s). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 82.
1. Definition of B' (Section 123) and its consequences for F182 and C1265: ERROR in C1265 and in one sentence of F182.
   Section 121 defines B'_{v_0} with the union of the MINIMAL repairs of W inside K. Section 123 writes '(Section 121)' but takes
   the union of V(F_t(W)) over ALL terms t with F_t(W) inside E(K). Call the events B'(121) and B'(123). B'(121) is contained in
   B'(123) (a minimal repair U inside K is V(F_t(W)) for some t), so R323, R326, R327, R328, R329, which bound B'(123), also bound
   B'(121): nothing proved is lost. But B'(123) can be far larger. Take D = x_{e0} AND g with every term containing the pair
   e0 = {u, v} (F182's D, g = TRI; or g = OR of all other pairs). On {u, v in K, e0 absent} (probability (1 - p') a^2): D(W) = 0,
   and every term whose other missing pairs lie inside K has F_t(W) inside E(K); for F182's D these are all triangles inside K,
   and the union of their sets V(F_t(W)) is {u, v} plus every vertex of K on a pair of E(K) missing from W. So
       Pr[B'(123)_{v_0}] >= (1 - p') a^2 (1 - o(1))  for every fixed v_0 (kappa -> infinity; a positive constant times a^2 otherwise),
   while B'(121) on this event is empty for v_0 >= 3 as soon as W has a triangle (the only minimal repair is {u, v}).
   Consequences. (a) Section 125, 'the true Pr[B'] <= Pr[G(n, p') is triangle-free]': true for B'(121) and v_0 >= 3, false for
   B'(123). F182 itself (C1263 false) stands: its expectation is Theta(1). (b) 'In the counterexample every family contains e0 in
   S_T': false when u, v lie in K (then e0 is an inside pair). (c) C1265 is false as stated: on the event above D_omega has no
   term, triangles inside K are candidates with empty outside part, so some minimal family T has S_T empty and summand 1; the
   expectation is >= (1 - p') a^2 (1 - o(1)) = n^(-2 + o(1)) for every v_0, against poly(n) (C kappa n^(-1/2))^(v_0); more to the
   point it is above the (*') threshold n^(-4 - o(1)) for every v_0, so no bound on B'(123) can give (H2) for this D, although
   B'(121) has probability exp(-Omega(n^2)). (d) What a correct replacement of C1265 must contain: families T of candidates whose
   sets V(t_in - omega) are MINIMAL among the sets of active candidates, i.e. the summand must keep, besides {D_omega^{S_T} = 0},
   the event that no candidate t' with V(t'_in - omega) a proper subset of V(t_in - omega), t in T, is active. That event is
   decreasing in W', like the failure event, so it can be kept in the same factor. For linear and bounded pair-degree DNFs
   (R327 to R329) the larger event is already small, so nothing changes there; for DNFs with heavy pairs or kernels (Section 128,
   'remaining step', and item 69) minimality is essential: a kernel inside K makes every completion inside K a non-minimal repair.
   Exact check on 5 vertices (a = 1/10, p' = 1/2, D = x_{e0} AND OR(other pairs)): Pr[B'(121)_3] = 1.10e-5, Pr[B'(123)_3] = 1.06e-3.
2. Sections 127 and 128, the paragraphs deducing (H2): GAP, repaired. The displayed bounds of Theorem LINB and Theorem PDB are
   correct (rederived; the first one needs A <= 1 and D nonempty, see MINOR (ii)). The deduction is not: at mu slightly above
   mu_0 = 8 kappa^2 the second bound contains Pr[|K| >= sqrt(mu/2)] = Pr[Bin(n, kappa/n) >= 2 kappa] = exp(-(2 ln 2 - 1 + o(1)) kappa),
   which for kappa = C ln n is n^(-0.386 C), a fixed negative power of n and not exp(-Omega(log^2 n)). Exact values: n = 1e6:
   n^(-0.55) (C = 1), n^(-1.34) (C = 3), n^(-4.12) (C = 10); n = 1e12: n^(-0.49), n^(-1.27), n^(-3.99). The (*') threshold is
   n^(-4 - o(1)), so for C < 10.3 the written argument does not give (*') on the range 8 kappa^2 < mu < kappa^2 times a large
   constant depending on C (and for bounded kappa the second bound is of order 1 there). The author's own formula
   exp(-Omega(sqrt(mu) log(sqrt(mu)/kappa))) shows it: at mu = 8 kappa^2 the exponent is Theta(kappa).
   Repair (complete). (i) The proof of the first bound, part (i) of Section 127, never uses mu <= 8 kappa^2 except to get A <= 1:
   for every nonempty linear D with support <= s and A = a C_s mu <= 1, Pr[B'_{v_0}] <= C(s, v_0, p') a A^(v_0 - 1). (Rederivation:
   sum over minimal active families, m <= v_0 members; for each member the set J_t = V(t) cap K (at most 2^s choices) and a
   representative pair inside K; p'^|t_out| <= c_s p'^|t|; the graph H of representative pairs has components with v_i vertices,
   each contributing at most a^(v_i) Lambda Lambda_max^(v_i - 2) <= a A^(v_i - 1) up to a constant counting non-tree pairs; the
   vertices of the J_t outside V(H) are determined and cost a factor a each; a <= (c_s / C_s) A because mu >= p'^(C_s) for
   nonempty D; the total number of K-vertices is v' >= v_0 and A <= 1.) (ii) The second bound holds for every mu. (iii) Split at
   mu* = n^(1/8). If mu <= mu*: A <= C_s kappa n^(-7/8) <= 1 and Pr[B'] <= C (kappa / n) (C_s kappa n^(-7/8))^(v_0 - 1) =
   n^(-1 - (7/8)(v_0 - 1) + o(1)) <= n^(-4.5 + o(1)) for v_0 >= 5. If mu > mu*: mu^r e^(-mu/2) <= exp(-n^(1/8)/3), and
   Pr[|K| >= sqrt(mu/2)] <= Pr[|K| >= x] <= (e kappa / x)^x with x = n^(1/16)/2, which is exp(-Omega(n^(1/16))) for kappa = n^(o(1)).
   Hence (*') holds for every linear monotone DNF of support <= s, every constant v_0 >= 5 and every kappa <= C log n (indeed
   kappa = n^(o(1))), n large: the author's conclusion, with the same v_0. For Theorem PDB the same split works: first bound
   C(s, d, v_0) a A^(v_1 - 1) whenever A <= 1 (non-tree pairs now have weight <= d); for mu > mu*, mu^(v_1) exp(-mu / (4 (1 + 2 C_s d)))
   is exp(-Omega(n^(1/8))) and d C(|K| + s v_1, 2) > mu/2 forces |K| > sqrt(mu/d) - s v_1 >= n^(1/16) / (2 sqrt(d)); so (*') holds
   for v_1 >= 5, i.e. v_0 >= 5 s (1 + C_s d). (Any split n^(delta), 0 < delta < 1/4, works for v_0 = 5; larger delta needs
   v_0 > 1 + 3 / (1 - delta).) These are asymptotic statements: at n = 1e12 the split n^(1/2) with v_0 = 8 is already effective
   (script, mode tail), the split n^(1/8) is not.
3. MINOR. (i) Section 124, Lemma LOC: the (*') threshold is n^(-4 - o(1)) (N = C(n, 2)), not n^(-2 - o(1)); the lemma gives (*')
   for v_0 > (4 + o(1)) / eps. (ii) Theorem LINB / PDB, hypothesis 'kappa = o(n)': the first bound needs A <= 1, which for
   mu <= 8 kappa^2 means kappa^3 <= n / (8 C_s) (the proof says so); and D nonempty, C(s, v_0) depending on p' through c_s / C_s.
   (iii) Section 127, proof: 'families of r = ceil(v_0/s) active terms whose in-parts span >= v_0 vertices' should be minimal
   families of m members, r <= m <= v_0 (a constant factor). (iv) Section 128 (2): Janson's Delta over unordered pairs is
   <= C_s d mu_far / 2; the stated bound is correct. (v) Section 128 (3): the tail event is |K| > sqrt(mu/d) - s v_1, which is not
   'roughly sqrt(mu/(2d))' when kappa is bounded.
4. No gap found, recorded for the reader. R323 (KFD): the two events are monotone in W' in opposite directions given (K, omega);
   98188 conditional tests on 5 vertices, no violation, largest loss factor 4. R326 (KFD'): the identity Pr[S_T inside W',
   D_omega = 0] = p'^|S_T| Pr[D_omega^{S_T} = 0] and the union bound are correct; a minimal family has at most v_0 members (the
   first m - 1 members have distinct private vertices and union < v_0); same tests, no violation. R327 (LIN): the factorisation
   is exact (360 exact tests, equality in all) and the displayed bound holds (max ratio 0.996). R324 (LOC): bound correct.
   R325 (CT68): the assembly is as stated; it inherits the conditions of R311 / R312 (LVk, Lemma WR at M = N, run 80 revision)
   and of auditor Lemma ULR'; the comparison 'low layers <= half of the allowance' was not recomputed in this run.
Verdict: R323, R324, R326, R327: second AI audit: no gap found (R324 with the corrected threshold). R325: conditional theorem,
assembly checked, no gap found in the assembly. R328, R329: displayed bounds: no gap found; deduction of (H2): second AI audit:
gap repaired (split at n^(1/8) instead of 8 kappa^2). C1265: false as stated (counterexample in item 1); F182: confirmed, one
sentence corrected. Not PROVEN: this is an AI audit of the same family as the author.
Addendum (run 82, same day): Sections 129 and 130 (rounds 1269 and 1270; F183, C1269, R330), which arrived during the run.
Lemma KER1 (R330): second AI audit: no gap found. Rederived: on {e absent}, a minimal repair U of D inside K either misses an
endpoint of e, and is then a minimal repair of D_L (a smaller repair of D_L would repair D), or contains both; in that case
U = {endpoints} if D^e(W) = 1, and otherwise U = {endpoints} + U* for a minimal repair U* of D^e inside U (U* + endpoints repairs
D and lies in U). So the union for D lies in (union for D_L) + {endpoints} + (union for D^e), and one of the two unions has at
least (v_0 - 2)/2 >= floor(v_0/2) - 1 vertices: the lemma holds with floor(v_0/2) - 1 in place of floor(v_0/2) - 2 (slightly
stronger; v_0 >= 4 suffices). Checked pointwise on 2166464 failing triples (D, W, K) on 5 vertices (script mode ker1). The
'In particular' uses R329 for D_L, D^e (support <= s, pair-degree <= d; D_L inherits the pair-degree bound) with the deduction
of (H2) as repaired in item 2. MINOR (annotated): F182's DNF is covered by KER1 directly, not through PDB. Section 129 (F183) and
the paragraph 'Many kernels' are explanations of a failed attempt and a plan (C1269, C1270 open); their arithmetic (at most
L q / d heavy pairs; a^2 L q / d = kappa^2 n^(2c - 2) / d) is correct; they contain no proof to audit. Remark: Section 130 works with
minimal repairs, which is what item 1 above requires; (iii) of Section 129 describes the non-minimal sets V(F_t(W)) through a
heavy pair inside K, i.e. exactly the difference between the events of Sections 121 and 123.

## 131. Round 1271 (item 69): many heavy pairs inside K (Lemma HVY, R331): the heavy part of the union is paid for by the failure of the heavy residuals
Setting: D a monotone DNF with term support <= s (q = C(s, 2) pairs per term), heavy pairs H (degree > d) and light pairs (degree <= d).
For h in H let D'_h = OR{ t - h : h in t, all other pairs of t light } (the light residual at h), mu'_h = sum_{t ni h} p'^(|t| - 1) over those
terms, nu_h = min(1, mu'_h), and R = sum_{h in H} nu_h. Repairs are the vertex sets V(F_t(W)) of terms with missing set F_t inside E(K);
split the union of minimal repairs inside K into U_light (from terms whose missing set contains a light pair inside K) and U_heavy (from
terms whose missing set consists of heavy pairs only).
Lemma HVY (registered as R331). For v >= 4 and constants C = C(s, d, v, p'):
    Pr[D(W) = 0, |U_heavy| >= v] <= C a^v,
while {D(W) = 0, |U_light| >= v} is bounded by the argument of Theorem PDB (R329) applied with representative LIGHT pairs (pair-degree <= d).
Hence Pr[B'_{2v}(D)] <= C a^v + (R329-type bound with v), and (H2) holds for every bounded-support DNF with light pairs of bounded degree,
whatever the number and degrees of its heavy pairs (C1270 resolved up to the BK step below).
Proof (sketch with the one step that needs care marked). (1) Condition on the heavy pattern P = W restricted to H. Given P, D(W) = 0 forces
D^P(W_light) = 0, where D^P (present heavy pairs forced, terms through absent heavy pairs deleted) has pair-degree <= d; Janson's inequality
(exp(-mu^2/(2(mu + 2 Delta))), Delta <= q d mu) gives Pr[D^P = 0 | P] <= exp(-c_1 sum_{h in P} mu'_h) <= exp(-c_2 sum_{h in P} nu_h).
(2) |U_heavy| >= v requires a set S of at most v heavy pairs inside E(K), absent in W, spanning >= v vertices, each with its light residual
satisfied (the term through h with F_t = {h's heavy pairs} has its light part present). Given P (with S absent), the residuals at the
pairs of S are satisfied with probability <= C prod_{h in S} nu_h [BK-type step: the witnesses of different residuals may share light pairs;
with light pair-degree <= d the overlap is bounded and costs a constant factor C(s, d, v); this is the step to be written out in full]. [Auditor, run 83: GAP here, repaired. 'Each with its light residual satisfied' is false: the term t through h with F_t(W) = {h} may contain other heavy pairs that are PRESENT in W, and then D'_h need not be satisfied. Example: D = (h1 or h2) and (g1 or g2) written as four 2-pair terms, d = 1: all four pairs are heavy, all light residuals are empty (R = 0, prod nu_h = 0), yet {g1, g2 absent, h1 present, endpoints of g1, g2 in K} has positive probability and gives two kind (i) repairs. The displayed conclusion Pr[D(W) = 0, |U_heavy| >= v] <= C a^v is nevertheless true for single-pair repairs with the FULL residual, by a different argument that uses neither P, Janson nor clusters: auditor Lemma ENC, item 1 of the run 83 revision at the end of the file.] By
Harris on the light pairs (residual satisfaction increasing, D^P = 0 decreasing) the joint probability with {D^P = 0} is at most the product.
(3) Average over P: heavy pairs are independent with probability p', so E_P[exp(-c_2 sum_{h in P, h not in S} nu_h)] <= exp(-p' c_3 (R - sum_{h in S}
nu_h)). (4) Sum over S by spanning trees on the vertex set (|V(S)| = v', all in K, probability a^(v')): sum_S prod nu_h <= C (R a^2)(R a)^(v' - 2)/a^(v')
times a^(v'), i.e. the total is <= C a^(v') R^(v' - 1) e^(-c_3 p' R) <= C' a^(v') since R^(v'-1) e^(-c R) is bounded by a constant depending
on v'. With v' >= v this is <= C a^v. []
Bearing: direct. Together with R329 / R330 this covers all bounded-support DNFs whose light pairs have bounded degree, which is every
bounded-support DNF after the heavy/light split with a CONSTANT threshold d (F183's obstruction disappears because heavy pairs are now
handled through their residual failure, not by a union bound). Remaining for bounded-support polynomial-size DNFs: writing the BK step;
unbounded support; CNF and depth-3 union forms.

Correction to Section 131 (round 1271, after reading audit run 82). (1) Event. Lemma HVY must be read for the MINIMAL-repair event of
Section 121, not for the union over all V(F_t(W)) inside E(K) (the Section 123 event): for F182's DNF with both endpoints of e0 in K and e0
absent (probability (1 - p') a^2), every triangle inside K gives an all-heavy set V(F_t(W)), so the Section 123 version of 'Pr[D(W) = 0,
|U_heavy| >= v] <= C a^v' is FALSE. (2) Gap. Step (2) of the proof treats only terms whose all-heavy missing set is a SINGLE heavy pair
(then the light residual must be satisfied); terms whose missing set consists of several heavy pairs inside K were not handled. For the
minimal-repair event these terms matter only when no smaller repair exists (in F182's example, only when W is triangle-free), but this
has not been proved in general. Status: R331 is restricted to the single-heavy-pair case (minimal-repair event); the multi-heavy case
is open (C1271). [Auditor, run 83: for bounded support the multi-heavy case follows from auditor Lemma ENC (run 83 revision, item 1): Pr[B'_{v_0}(D)] <= C(s, v_0, p') a^(v_0) for every monotone DNF of support <= s, with no condition on pair-degrees.]

## 132. Round 1272 (item 69): classification of minimal repairs with heavy pairs (Lemma MH, R332)
Setting: D a monotone DNF with term support <= s, heavy pairs H (degree > d), light pairs (degree <= d); minimal-repair event of Section 121.
For a heavy pair h let R_h = OR{ t - h : h in t } (full residual, any pairs) and eta_h = Pr_W[R_h(W - h) = 0]. Let P be the heavy pattern.
Lemma MH (registered as R332). (a) Every minimal repair U inside K of W (with D(W) = 0) is of exactly one of three kinds:
  (i) U = {endpoints of h} for an absent heavy pair h inside E(K) with R_h(W) = 1;
  (ii) |U| >= 3 and E(U) contains an absent heavy pair h; then every absent heavy pair h inside E(U) has R_h(W) = 0;
  (iii) E(U) contains no absent heavy pair; then U is a minimal repair of the light DNF D^P (pair-degree <= d).
(b) Consequently Pr[B'_{3v}(D)] <= Pr[kind (i) union >= v] + a^2 (1 - p') sum_{h in H} eta_h + E_P Pr[B'_v(D^P) | P],
where the first term is the single-heavy case (R331, minimal-repair event) and the last is bounded by Theorem PDB (R329) for every P. [Auditor, run 83: interface GAP, repaired. Kind (i) uses the FULL residual R_h (witness terms may contain present heavy pairs); R331 + R333 treat only the LIGHT residual D'_h (all other pairs of the witness light). So the first term is not bounded by R331 + R333 as written. It is bounded by C(q, v, p') a^v by auditor Lemma ENC (run 83 revision, item 1). Part (a) and the three-way split of (b): no gap found.]
Proof. (a) If U contains the endpoints of an absent heavy pair h with R_h(W) = 1, then some term t through h has t - h inside W, so
{endpoints of h} is a repair inside U; minimality forces U = {endpoints of h}: kind (i). Otherwise either some absent heavy pair lies
inside E(U) (then all of them have R_h(W) = 0: kind (ii)), or none does: then adding E(U) switches on no heavy pair, D(W + E(U')) =
D^P(W + E(U')) for all U' inside U, and U is a minimal repair of D^P: kind (iii). (b) The union of minimal repairs splits by kind; if it
has >= 3v vertices one of the three unions has >= v. Kind (ii) requires an absent heavy pair inside E(K) with failing full residual:
probability <= sum_h a^2 (1 - p') eta_h (h inside K and absent are independent of the residual pairs; the residual excludes h). []
Calibration. F182's DNF: e0 is heavy with R_{e0} = 'triangle exists', eta_{e0} = exp(-Omega(n^2)); triangle pairs are heavy with residuals
containing e0 AND (two pairs), failing with probability about 1 - p'^3 (n - 2)... = (1 - p'^3)^(n-2) up to the e0 factor: all eta_h are
exponentially small, so kind (ii) is negligible, as the true answer requires. [Auditor, run 83: ERROR in this calibration. For a triangle pair h = {x, y} every term through h contains e0, so R_h fails whenever e0 is absent: eta_h = (1 - p') + p' (1 - p'^2)^(n-2) >= 1 - p' (exact value 91/128 on 5 vertices at p' = 1/2), not exponentially small. Hence a^2 (1 - p') sum_h eta_h is about (1 - p')^2 kappa^2 / 2 for F182's DNF and R332 (b) says nothing there; F182's DNF is covered by R330 (and by Lemma ENC). Run 83 revision, item 2.] Limitation: a heavy pair of moderate degree (d < deg(h) <=
C log n) can have eta_h of order n^(-O(1)) or larger, and the sum over up to N^c such pairs may not be small; raising d to C log n makes
eta_h small for spread residuals but then R329's exponent v_0 / (s(1 + C(s,2) d)) degrades to O(1 / log n). So Lemma MH settles (H2) for
bounded-support DNFs whose heavy pairs have rich residuals (sum_h eta_h <= n^(-epsilon) kappa^(-2)), up to the BK step of R331.
Bearing: direct. The multi-heavy case (C1271) is reduced to residual richness; the moderate-degree regime remains (C1272).

## 133. Round 1273 (item 69): the residual-witness step of R331 by a cluster expansion (Lemma CLU, R333)
Setting of Section 131 (restricted form): heavy pattern P fixed; S a set of absent heavy pairs inside E(K); for h in S the light residual
D'_h = OR{t - h : h in t, all other pairs of t light}, mu'_h = sum p'^(|t| - 1), nu_h = min(1, mu'_h); light pair-degree <= d; q = C(s, 2).
Lemma CLU (registered as R333). Let Sat(S) = {every D'_h, h in S, is satisfied by W}. Then
    Pr[Sat(S)] <= sum over partitions of S into 'clusters' C_1, ..., C_m of prod_j ( max_{h in C_j} nu_h ) (q d |S|)^(|C_j| - 1),
and in each cluster C_j every pair h of C_j other than the first lies inside a vertex set of size <= 2s determined (up to (q d |S|)
choices) by the witnesses already chosen. Consequently, in the sum over S of Section 131 step (4), a clustered heavy pair costs a factor
a per new vertex and a bounded number of choices, with no sum over n, and the final bound C a^(v') R^(m - 1) e^(-c R) <= C' a^(v') holds
with C' depending on s, d, v', p'. This completes the proof of R331 in its restricted form (minimal-repair event, single heavy pair).
Proof. Sat(S) means there are witnesses t_h (h in t_h, t_h - h inside W, other pairs light). Build a graph on S joining h, h' when t_h - h and
t_h' - h' share a light pair; its components are the clusters. For a cluster, order it along a spanning tree: the first witness contributes
p'^(|t| - 1) summed over its terms (<= mu'_h, and <= 1 as a probability, hence <= nu_h up to the trivial bound); each later witness shares a
light pair with an earlier one: at most q |S| earlier light pairs, at most d terms through each, so at most q d |S| choices, each with
probability factor <= 1, and its heavy pair lies in the support (<= s vertices) of the chosen term. Distinct clusters use disjoint light
pairs, so by independence (union bound over witness systems) the probability factorises over clusters. [] [Auditor, run 83: MINOR. A union bound over witness systems gives prod_j mu'_h (q d |S|)^(|C_j| - 1), with mu'_h and not nu_h = min(1, mu'_h). To cap each cluster factor at 1 one needs the van den Berg-Kesten inequality (the clusters are increasing events occurring on disjoint sets of light pairs): Pr[Sat(S)] <= sum over partitions of prod_j Pr[cluster j has a connected witness system], and each factor is <= min(1, mu'_h (q d |S|)^(|C_j| - 1)) <= nu_h (q d |S|)^(|C_j| - 1). With BK the lemma is correct. It concerns light residuals only, see the annotation in Section 131.]
Status after R333: (H2) holds, with explicit constants, for bounded-support DNFs whose heavy pairs have rich full residuals
(sum_h eta_h <= n^(-eps) kappa^(-2), R332), by R329 (light repairs), R331 + R333 (single-heavy repairs) and R332 (multi-heavy repairs). Open:
moderate-degree heavy pairs (C1272), unbounded support, CNF / depth-3 union forms, general depth.
Bearing: direct.

## 134. Round 1274 (item 69, last round): truncation of long terms (Lemma TRUNC, R334); why bounded support does not follow; pequalnp recheck; closing summary of item 69
Lemma TRUNC (registered as R334). Let D be a monotone DNF with L <= N^c terms, l = C log n, D_short the terms with at most l pairs and
LONG = {some term with more than l pairs is complete in W + E(K)}. Then (minimal-repair event of Section 121)
    B'_{v_0}(D) is contained in B'_{v_0}(D_short) union LONG,   Pr[LONG] <= L max_{|t| > l} E_K p'^(|t - E(K)|) <= n^(-C')
with C' -> infinity as C -> infinity (C' >= C log(1/p') / 4 - 2c - o(1)).
Proof. Off LONG, a minimal repair of D inside K completes a short term, so it repairs D_short; a smaller repair of D_short would repair D;
conversely every minimal repair of D_short inside K is a repair of D, and a strictly smaller repair of D would complete a short term
(LONG excluded), i.e. repair D_short. So the minimal repairs inside K coincide, and D(W) = 0 implies D_short(W) = 0. For the bound: for a
term t with m support vertices and U = K cap V(t), |t - E(K)| >= max(|t| - C(|U|, 2), (m - |U|)/2); split according to |U| < sqrt(l)
(factor p'^(l/2)), |U| >= sqrt(l) with m <= n^(1/2) (factor (e kappa m/(n sqrt(l)))^(sqrt(l)), superpolynomially small) and m > n^(1/2)
(factor p'^(m/4) unless |U| >= m/2, which costs (2e kappa/n)^(m/2)). []
Why this does not reduce to bounded support (calibration). After truncation the support is O(log n), not O(1). The bounded-support
theorems lose in the exponent: R329 gives about n^(-v_1) with v_1 = v_0 / (s (1 + C(s,2) d)), while (*') asks for n^(-4 - 2 v_0 log(6 kappa) / log n).
Matching requires s C(s,2) d <= (log n) / (2 log(6 kappa)), i.e. s up to about (log n / log log n)^(1/3) for d = O(1); support C log n is out of
reach of the present constants. So the DNF part of (H2) is proved for bounded support (R328-R333, with rich heavy residuals) and reduced,
by R334, to support O(log n); the gap is the s-dependence of the constants.
pequalnp recheck: FETCH_HEAD 4db4bf9 unchanged (last change 'Land 59 proofs (record-first archive)'); nothing new.
Closing summary of item 69 (rounds 1265-1274). Results: R326 (KFD', correlation-preserving union bound), R327 (LIN, exact factorisation for
linear DNFs), R328 (LINB) and R329 (PDB): (H2) for linear / bounded pair-degree bounded-support DNFs of any size (deductions repaired by audit
run 82), R330 (KER1, one heavy kernel), R331 (HVY, restricted after audit 82) + R333 (CLU, completes it), R332 (MH, classification of minimal
repairs with heavy pairs), R334 (TRUNC). Failed: F182 (Harris product of R323), F183 (heavy/light split with polynomial threshold), F184 (Section
123 union with heavy pairs); C1265 false as stated (audit 82). Status of (H2): localized circuits of any depth (R324); bounded-support DNFs with
bounded pair-degree or rich heavy residuals (R329-R333); open: moderate-degree heavy pairs (C1272), support between O(1) and O(log n) (constants),
CNF / depth-3 union forms in the minimal-repair form, general depth; hypothesis (S) untouched. Item 70 opened.
Bearing: direct.

## 135. Round 1275 (item 70): polynomial dependence on the support (Theorem PDB', R335); (H2) for polynomial-size DNFs of pair-degree n^(o(1))
Where R329 lost the support. (a) The greedy edge-disjoint extraction divided v_0 by s(1 + C(s,2) d). (b) The conversion p'^|t_out| <=
c_s p'^|t| with c_s = p'^(-C(s,2)), superpolynomial for s of order log n. Both losses are avoidable.
Theorem PDB' (registered as R335). Let D be a monotone DNF with L <= N^c terms, support s <= n^(o(1)) and pair-degree d <= n^(o(1)); put
j_0 = 2c + 5 and q = C(s, 2). Then for every constant v_0 >= 6 and kappa <= C log n,
    Pr[B'_{v_0}(D)] <= L (e s a)^(j_0) + C(c, v_0, p') [ a (A + q d v_0 a)^(v_0 - 1) + exp(-n^(1/8) / (4 (1 + 2 q d))) ] + Pr[|K| >= n^(1/16)],
with A = a q mu' (mu' = sum_t p'^(|t|) restricted to the regime mu <= n^(1/8); for larger mu the Janson term applies). Every term is
n^(-4 - Omega(1)) for v_0 >= 6, so (*') holds, and with R334 (truncation to support O(log n)) (H2) holds for every polynomial-size monotone
DNF whose pair-degree is at most n^(o(1)).
Proof (structure; each step as in R329 / R333). (1) Terms with at least j_0 vertices inside K: union bound over the L terms and their
j_0-subsets of support vertices: <= L C(s, j_0) a^(j_0) <= L (e s a)^(j_0) = n^(2c - j_0 + o(1)) <= n^(-5 + o(1)). Off this event every active
term has fewer than j_0 vertices in K, hence |t_in| <= C(j_0, 2) and p'^|t_out| <= p'^(-C(j_0, 2)) p'^|t| with a CONSTANT factor (repairs loss (b)).
(2) No extraction: take a minimal active family T with union >= v_0 (each member has a private vertex inside K, |T| <= v_0). Cluster the
members by shared outside pairs (as in R333): the first member of a cluster carries its weight p'^|t_out|; every further member shares a pair
with an earlier one (at most q v_0 pairs, at most d terms each: <= q d v_0 choices) and contributes its private vertex at cost a, with no sum
over n. The first members are counted through representative pairs and spanning trees as in R328 (Lambda, Lambda_max <= q mu, constant
p'^(-C(j_0, 2))). Each vertex of the union beyond the first two therefore costs at most A + q d v_0 a (repairs loss (a): no division of v_0).
(3) Large mu (> n^(1/8)): the failure factor of the far terms by Janson with Delta <= q d mu_far gives exp(-mu_far / (2(1 + 2 q d))), and
mu_far >= mu - d C(|Z|, 2) >= mu/2 unless |K| >= n^(1/16). [] [Auditor, run 83: MINOR, two constants. (i) With |K| < n^(1/16) one has d C(|Z|, 2) of order d n^(1/8), which is not <= mu/2 at mu just above n^(1/8) for any d >= 1; take the tail event |K| >= n^(1/32) instead (then d |Z|^2 = n^(1/16 + o(1))). (ii) C(c, v_0, p') is n^(o(1)), not a constant: a non-tree representative pair carries up to d terms and the choices of later cluster members number q d v_0. The conclusion (every term n^(-4 - Omega(1)) for v_0 >= 6) is unaffected. Step (2) is a sketch; it was checked for consistency only, not written out. For support n^(o(1)) the statement follows, without any pair-degree hypothesis, from auditor Corollary ENC' (run 83 revision, item 1).]
Bearing: direct. (H2) is now proved for all polynomial-size DNFs of pair-degree n^(o(1)) (any support, after R334); the remaining DNF case is
pairs of degree >= n^(Omega(1)), where R332 requires rich residuals and log-size terms may have residual failure probability n^(-O(1)) (C1272).

## 136. Round 1276 (item 70): R335 up to pair-degree n^(1/2 - eps) (Theorem PDB'', R336); decomposition by the completed term; C1276
Theorem PDB'' (registered as R336). The conclusion of R335 holds for polynomial-size DNFs with support s <= n^(o(1)) and pair-degree
d <= n^(1/2 - eps) (any fixed eps > 0): Pr[B'_{v_0}] <= L(e s a)^(2c+5) + C[a (A + q d v_0 a)^(v_0 - 1) + exp(-n^(1/2)/(4(1 + 2 q d)))] +
Pr[|K| >= n^(1/8)], with the small/large-mu split moved from n^(1/8) to mu* = n^(1/2).
Proof. Only two places used d <= n^(o(1)). (i) Extra cluster members cost a q d v_0 = kappa q v_0 d / n <= n^(-1/2 - eps + o(1)) per private vertex.
(ii) Small regime: A = a q mu <= kappa q n^(-1/2) for mu <= n^(1/2). Large regime: Janson for the far terms gives exp(-mu_far/(2(1 + 2qd))) with
mu_far >= mu - d C(|Z|, 2) >= mu/2 when |K| <= n^(1/8) (d |Z|^2 <= n^(1/2 - eps + 1/4 + o(1)) <= mu/2), and mu/(1 + 2qd) >= n^(eps - o(1)):
superpolynomially small. [] [Auditor, run 83: GAP in two places, repaired. (i) 'd |Z|^2 <= n^(1/2 - eps + 1/4 + o(1)) <= mu/2' is false for eps < 1/4 (exponent 3/4 - eps > 1/2). Repair: use the tail event |K| >= n^(eps/3); then d |Z|^2 <= n^(1/2 - eps/3 + o(1)) <= mu/2 for mu >= n^(1/2), and Pr[|K| >= n^(eps/3)] is superpolynomially small. (ii) With the split at mu* = n^(1/2) the first-regime bound is a A^(v_0 - 1) = n^(-1 - (v_0 - 1)/2 + o(1)), which is n^(-3.5) for v_0 = 6 and n^(-4) for v_0 = 7: not below the (*') threshold. 'The conclusion of R335 holds' therefore needs v_0 >= 8 (run 82 revision, item 2: a split n^delta needs v_0 > 1 + 3/(1 - delta)). With these two changes: no gap found beyond the sketch status of step (2) of Section 135. Superseded for support n^(o(1)) by auditor Corollary ENC' (run 83 revision, item 1), which needs no pair-degree hypothesis.]
Decomposition by the completed term (replaces the kinds of R332 for the heavy threshold d = n^(1/2 - eps)). Given the heavy pattern P, a
minimal repair U inside K completes some term t (U = V(F_t(W))). (A) t contains no absent heavy pair: U is a minimal repair of D^P (light,
pair-degree <= d): bounded by R336 conditionally on P. (B) t contains absent heavy pairs, all inside E(K): U = V(F_t(W)) contains their
endpoints. Heavy pairs number at most L q / d = N^c n^(-1/2 + eps + o(1)).
Conjecture C1276 (type (B)). For polynomial-size DNFs, Pr[D(W) = 0, the type-(B) minimal repairs inside K have union >= v] <= n^(-4 - Omega(1))
for a constant v. Evidence: the single-heavy-pair case is R331 + R333 (light residual satisfied, Janson on D^P pays through
exp(-c sum_{h present} nu_h)); for terms with several heavy pairs the Janson weight of t in D^P appears only when ALL its heavy pairs are
present (probability p'^(#heavy(t)) under P), so E_P exp(-X) with X = sum_t 1[heavy(t) inside P] p'^|light(t)| is not a product over heavy
pairs; a Harris / FKG argument for E_P exp(-X) (X increasing in P) or a further cluster expansion over shared heavy pairs is needed. [Auditor, run 83: C1276 follows from auditor Corollary ENC' for polynomial-size DNFs of support n^(o(1)), hence with R334 for all polynomial-size monotone DNFs (run 83 revision, item 1, remark (c)); this is an AI argument and needs independent verification.]
Bearing: direct. (H2) for DNFs is now reduced to type (B) repairs through heavy pairs of degree > n^(1/2 - eps).

## 137. Round 1277 (item 70): heavy configurations inside K are not rare (F185); reduction of C1276 to an exponential-moment inequality over the heavy pattern (C1277)
Attempt (from round 1276). Heavy pairs (degree > d = n^(1/2 - eps)) form a graph G_H with at most M = L q / d edges. A type-(B) term with >= 2 absent
heavy pairs inside K forces K to contain the >= 3 vertices of a 2-edge subgraph of G_H; union-bound over such subgraphs.
Why it fails (F185). M can be as large as N^c n^(-1/2 + eps + o(1)); two disjoint heavy edges inside K have expected count about M^2 a^4 =
n^(4c - 1 + 2 eps - 4 + o(1)) kappa^4, and a heavy path of length 2 about sum_v deg_H(v)^2 a^3 <= M Delta_H a^3; both are >= 1 for c >= 2
(polynomial-size DNFs with N^2 terms already allow this). So heavy configurations inside K occur with probability bounded away from 0 in
general, and the bound must come from the failure of D, not from the rarity of heavy structure.
What does hold (calibration). Discard terms with >= j_0 = 2c + 5 vertices in K (R335 (1)). For the remaining type-(B) terms t, with j = |V(t) cap K|
and h_in(t) <= C(j_0, 2) absent heavy pairs inside K, the activity weight (heavy pairs inside K absent, all other pairs of t outside E(K) present)
is at most (1 - p')^(h_in) p'^(|t| - |t cap E(K)|) <= p'^(-C(j_0, 2)) p'^|t|, i.e. within a CONSTANT factor of the weight with which t enters
Janson's inequality for D^P once all its heavy pairs are present. So the activity is controlled by the same weights that drive failure; the
only obstruction is that failure is computed under P (all heavy pairs of t present), activity under the complementary event for the heavy
pairs inside K.
Conjecture C1277 (replaces C1276 for multi-heavy terms). With X(P) = sum over terms t with heavy(t) inside P of p'^|light(t)| and Y(P) the
expected number (over light pairs and K) of type-(B) active families with union >= v, E_P[exp(-c X(P)) Y(P)] <= n^(-4 - Omega(1)). Both factors are
monotone in P in opposite directions for the heavy pairs outside K and in the same direction for those inside K; the proof should
condition on the heavy pairs inside E(K) (at most C(|K|, 2) of them) and apply Harris to the rest.
Bearing: direct (negative for the union-bound route; positive reduction to one exponential-moment inequality).

## 138. Round 1278 (item 70): C1277 is false as stated (F186); minimality must enter the activity count; the recursion through forced heavy pairs (C1278)
Counterexample to C1277. Let h be a pair and D = x_h AND D'_h with D'_h a polynomial-size DNF of support <= s rich enough that many terms
through h contain any prescribed extra vertex u with weight w_{h,u} of order 1. Then X(P) = 1[h in P] mu'_h, and on {h absent} (probability
1 - p'), Y counts the families of terms through h whose in-K parts have union >= v: with the a-costs of the private vertices, Y is about
a^2 (sum_u a w_{h,u})^r ~ a^2 kappa^r. So E_P[exp(-c X) Y] >= (1 - p') a^2 kappa^r (1 - o(1)) = n^(-2 + o(1)), far above n^(-4). But (H2) holds
for this D by Lemma KER1 (R330): on {h absent} the minimal repairs through h are h's endpoints plus minimal repairs of D'_h, and when
D'_h(W) = 1 the endpoints alone are the unique minimal repair. C1277 counted all active families, not minimal ones.
F186. Any formulation of the type-(B) bound must count MINIMAL repairs; by R332 a type-(B) minimal repair of size >= 3 forces every absent heavy
pair inside it to have a failing full residual (kind (ii)).
Recursion (C1278). On {h absent inside K, R_h(W) = 0} the minimal repairs through h are h's endpoints plus minimal repairs of the forced DNF
D^h (Lemma KER1), so Pr[kind (ii), union >= v] <= sum over heavy h of a^2 Pr[B'_{v/2 - 2}(D^h)]. [Auditor, run 83, second part: this inequality is NOT justified as written (it is part of a conjecture, nothing registered depends on it). (i) The kind (ii) repairs may pass through many different absent heavy pairs; if their union has >= v vertices, no single h need carry v/2 - 2 of them (v/3 pairs h with one three-vertex repair each), so the right-hand side must sum over sets of up to v heavy pairs, or the union must be replaced by the repairs through one h. (ii) {endpoints of h in K} and B'(D^h) both depend on K: the factor is a^2 Pr[B'(D^h) | endpoints of h in K], with a factor (1 - p') for h absent. For support n^(o(1)) the recursion is not needed if auditor Corollary ENC' (run 83 revision, item 1) is correct.] The prefactor M a^2 (M <= N^c n^(-1/2 + eps) heavy
pairs) is n^(2c - 5/2 + o(1)), so the sub-problem must be solved at a correspondingly smaller scale; each recursion level forces a further
absent heavy pair inside K (at least one new vertex, a factor a) and halves v. Conjecture C1278: the recursion closes with v_0 depending
only on c (not on kappa), i.e. the number of levels at which the a-factors do not pay for the prefactors is bounded by a constant.
Bearing: direct (negative for C1277; identifies the recursive structure of the last DNF configuration).
## Auditor revision (2026-12-07, second AI audit, run 83: Sections 131 to 136, rounds 1271 to 1276)
Scope: Sections 131 to 136 (R331 HVY with its correction, R332 MH, R333 CLU, R334 TRUNC, R335 PDB', R336 PDB'', C1276), read completely.
Original text unchanged except for eight bracketed annotations (Sections 131 (two), 132 (two), 133, 135, 136 (two)). Findings: one GAP
at the interface R331 / R332 (repaired by a new, self-contained lemma), one GAP in R336 (two exponents, repaired), one ERROR in the
calibration of Section 132, two MINOR points. Script: audits/scripts/audit_r1271_r1276_heavy_pairs.py (3 s). Details:
audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 83.
1. R331 / R332 / R333: the single-pair repairs. GAP, repaired by auditor Lemma ENC.
   The gap. R332 kind (i) is 'U = endpoints of an absent heavy pair h with R_h(W) = 1', R_h the FULL residual. R331 step (2) and
   R333 bound the probability that the LIGHT residuals D'_h (witness terms whose other pairs are all light) are satisfied. A witness
   term may contain further heavy pairs that are present, so 'each with its light residual satisfied' is false and the first term
   of R332 (b) is not covered. Example: D = (h1 or h2) and (g1 or g2) as four 2-pair terms, d = 1: every pair is heavy, every light
   residual is empty, the proof of R331 bounds the event by C prod nu_h = 0, and the event has probability 3/160000 for a = 1/10,
   p' = 1/2 on 5 vertices (script, mode hvy). The statement of Lemma HVY (bound C a^v) is not contradicted, only its proof.
   Definitions. For W with D(W) = 0 the MISSING SET of a term t is F_t(W) = t - W; a minimal missing set is one that is
   inclusion-minimal among all F_t(W). Fact 1: every minimal repair U (Section 121) equals V(F) for a minimal missing set F
   (U completes some term t, F_t inside E(U); take a minimal missing set F' inside F_t; V(F') is a repair inside U, so V(F') = U).
   Lemma ENC (auditor; encoding). Let D be a monotone DNF whose terms have at most q pairs (any number of terms, any pair-degrees),
   rho = (1 - p')/p', and for k >= 1 let Val_k(W) be the family of pair sets G with |G| <= k that are unions of minimal missing sets
   of W. Then
       E_W[ |Val_k(W)| ; D(W) = 0 ] <= N(k, q) max(1, rho)^k,   N(k, q) = (2^(k+1) min(2^q, (q + 1)^k))^k.
   Proof. Map (W, G) to W' = W + G (G is disjoint from W); Pr[W] = rho^|G| Pr[W']. It suffices to show that for a fixed W' at most
   N(k, q) pairs (W, G) have image W'. Let E be the set of terms contained in W' (ordered in a fixed way). For t in E,
   F_t(W) = t cap G; for t not in E, F_t(W) is not inside G. So G satisfies: (1) G meets every t in E (D(W) = 0); (2) G is a union
   of TRACES t cap G, t in E, that are inclusion-minimal among the traces. Reconstruct G by a branching procedure that keeps a
   set X of pairs and G_0 = G cap X, starting from X = G_0 = empty. Phase A: while some t in E is disjoint from G_0, take the first
   such t; then t cap G is nonempty and disjoint from X; guess it (at most min(2^q, (q+1)^k) choices), put X := X + t,
   G_0 := G_0 + (t cap G). Phase B: now G_0 meets every t in E. Either G = G_0 (guess 'stop'), or some pair h of G - G_0 lies in a
   minimal trace F = t* cap G; put B = F cap G_0 = t* cap G_0, nonempty, and guess B (at most 2^k choices). Every t in E with
   t cap G_0 inside B must meet G - G_0: otherwise its trace t cap G = t cap G_0 is nonempty and properly contained in F (h is in
   F - B), against minimality of F. The family of such t is nonempty (it contains t*); take the first one, guess t cap (G - G_0)
   (nonempty, disjoint from X), update X and G_0 as before, and return to Phase A. Every step adds a pair to G_0, so there are at
   most k steps, each with at most 2^k min(2^q, (q+1)^k) + 1 choices; the final G_0 is G. []
   Theorem ENC (auditor). For every monotone DNF D with terms of at most q pairs and every v_0 >= 1, with k = v_0 q:
       Pr[B'_{v_0}(D)] <= N(k, q) max(1, rho)^k a^(v_0)        (B' the minimal-repair event of Section 121).
   Proof. On B' choose at most v_0 minimal repairs inside K whose union has >= v_0 vertices (add repairs one at a time, each adding
   a vertex, and stop at v_0), write them as V(F_i) by Fact 1, G = union of the F_i: G is in Val_k(W), V(G) lies in K and has
   >= v_0 vertices. K is independent of W, so Pr[B'] <= sum_G a^|V(G)| Pr[D(W) = 0, G in Val_k(W)] <= a^(v_0) E[|Val_k| ; D = 0]. []
   Consequences. (a) R331 and the first term of R332 (b): the union of two-vertex minimal repairs (missing set one pair, heavy or
   not, full residual) of size >= v has probability <= C(q, v, p') a^v, with C independent of d. For k = 1 the count is at most q
   (the pairs of the first term inside W'), which is the classical bound E[#pivotal absent variables] <= q (1 - p')/p' for a width-q DNF. (b) For bounded support s (q = C(s, 2)): (*') holds for
   every monotone DNF of support <= s, of any size and any pair-degrees, for every constant v_0 >= 5 and kappa = n^(o(1)), since
   a^(v_0) = n^(-v_0 + o(1)). This contains the (H2) conclusions of R328, R329, R330, R331 + R333, R332 and closes C1271 and C1272
   for bounded support. (c) Corollary ENC' (support n^(o(1))). Let D have L <= N^c terms and support <= s, j_0 = 2c + 5,
   b = C(j_0 - 1, 2), k = v_0 b. Off the event {some term has >= j_0 support vertices in K} (probability <= L (e s a)^(j_0), step (1)
   of Section 135) every minimal repair inside K has fewer than j_0 vertices and comes from a minimal missing set of at most b pairs;
   the proof of Lemma ENC with sets G that are unions of at most v_0 minimal missing sets of at most b pairs each gives
       Pr[B'_{v_0}(D)] <= L (e s a)^(j_0) + (2^(k+1) (q + 1)^k)^k max(1, rho)^k a^(v_0),   q = C(s, 2),
   which is n^(-5 + o(1)) for s, kappa = n^(o(1)) and constant v_0 >= 5. With R334 (terms of more than C log n pairs) this gives (*')
   for every polynomial-size monotone DNF, i.e. C1276 and the DNF part of (H2), with no heavy / light split. Remark (c) goes
   beyond a repair; it is recorded so that the author and a human referee can check it. All of item 1 is an AI argument.
   Tests (script). dec: on 400 random hypergraphs the branching procedure lists every valid G (745 sets, none missed). enc: on 5
   vertices, 120 exact tests: Fact 1 never fails, Pr[B'] <= sum_G a^|V(G)| Pr[valid] always (ratio up to 1.000). unif: for random
   width-3 DNFs on 12 variables with 1 to 128 terms, E[#valid G of size 1, 2, 3 ; D = 0] stays below 0.9, 1.4, 1.5.
2. Section 132, calibration: ERROR. For F182's DNF and a triangle pair h, every term through h contains e0, so eta_h >=
   Pr[e0 absent] = 1 - p'; exactly eta_h = (1 - p') + p' (1 - p'^2)^(n-2) when h is disjoint from e0 (91/128 on 5 vertices, p' = 1/2,
   script mode eta). 'All eta_h are exponentially small' is false and R332 (b) gives nothing for F182's DNF (its middle term is of
   order kappa^2). No registered statement depends on this sentence. Lemma MH (a) and the split in (b): no gap found.
3. Section 136 (R336): GAP, repaired. (i) The inequality d |Z|^2 <= mu/2 with |K| <= n^(1/8) fails for eps < 1/4; use |K| <=
   n^(eps/3). (ii) With mu* = n^(1/2) the first-regime bound a (A + q d v_0 a)^(v_0 - 1) is n^(-1 - (v_0 - 1)/2 + o(1)): v_0 = 6 gives
   n^(-3.5), v_0 = 7 gives n^(-4 + o(1)); the (*') threshold n^(-4 - o(1)) needs v_0 >= 8. Corrected statement: R336 holds for every
   constant v_0 >= 8 with the tail term Pr[|K| >= n^(eps/3)] (script mode exp).
4. MINOR. (i) Section 133: the factor nu_h = min(1, mu'_h) needs the BK inequality, not a union bound. (ii) Section 135: tail
   threshold n^(1/32) instead of n^(1/16); the factor C(c, v_0, p') is n^(o(1)). (iii) Section 135 step (2) and its use in 136 are
   sketches ('as in R328 / R333'); checked for consistency of the per-vertex cost max(A, q d v_0 a) only.
5. No gap found: R334 (TRUNC): containment and the three-case bound rederived (|t - E(K)| >= |t| - C(|U|, 2) and >= (m - |U|)/2;
   exponents C ln(1/p')/2 - 2c in the first case). R332 (a). The arithmetic of 'why bounded support does not follow' (Section 134).
Verdict: R331: second AI audit: gap repaired (statement true for single-pair repairs with full residual by Lemma ENC; the original
proof covers light residuals only). R332: (a) no gap found; (b) gap repaired (first term via Lemma ENC); calibration sentence false.
R333: no gap found with BK. R334: no gap found. R335: no gap found in the checked parts (sketch), two constants corrected. R336:
gap repaired (v_0 >= 8, tail n^(eps/3)). Not PROVEN: this is an AI audit of the same family as the author; Lemma ENC in particular
needs an independent reader.
Addendum (run 83, same day): Sections 137 and 138 (rounds 1277, 1278; F185, C1277, F186, C1278), which arrived during the run. They
contain no registered lemma. F185: arithmetic OK (M^2 a^4 = n^(4c - 5 + 2 eps + o(1)) >= 1 already for c >= 5/4; 'occur with
probability bounded away from 0' is shown only in expectation, MINOR); the activity weight bound p'^(-C(j_0, 2)) p'^|t| is correct.
F186 (C1277 false): confirmed; E_P[exp(-c X) Y] >= (1 - p') a^2 kappa^r (1 + o(1)) because Y counts non-minimal families; this is the
same phenomenon as item 1 of the run 82 revision, and it is consistent with Lemma ENC, which uses minimality (in the form: G is a
union of inclusion-minimal missing sets). The displayed inequality of the recursion paragraph (C1278) is not justified as written
(one annotation in Section 138: several heavy pairs; dependence on K).

## 139. Round 1279: hypothesis (S) holds with polynomial slice sizes (Lemma SLS, R337)

Hypothesis (S) of Section 84 (R295) asked that the Markov slices m_1 >= ... >= m_T of a function f computed with t negations be
computed by monotone circuits of size poly(s) 2^(O(t)). Literature check (round 1279): Blais-Canonne-Oliveira-Servedio-Tan
(RANDOM 2015, Corollary 1.2) give f = h(m_1, ..., m_T) with T = O(2^t) monotone m_i but no size bound for the m_i; Amano-Maruoka
(SICOMP 2005) prove their clique bound by restriction plus approximation and announce 'a general relationship between
negation-limited circuit size and monotone circuit size' (proceedings version, full text not read). So (S) had no citable source.
The following lemma proves it, with a polynomial factor in place of 2^(O(t)).

Setup. C is a circuit of size s over AND, OR, NOT with negation gates N_1, ..., N_t listed in a topological order. For
b in {0,1}^t let g_j^b(x) be the value at the input of N_j when the outputs of N_1, ..., N_(j-1) are replaced by the constants
b_1, ..., b_(j-1); it depends only on b_(<j) and is computed by a monotone circuit of size <= s (constants absorbed). Let C_b(x) be
the output with all negation outputs replaced by b (monotone, size <= s). Let a*(x) in {0,1}^t be the true negation outputs:
a*_j(x) = 1 - g_j^(a*(x))(x). Order {0,1}^t lexicographically with coordinate 1 most significant and 1 > 0; let b^(0) > b^(1) >
... > b^(2^t - 1) be the vectors in decreasing order and R(x) = r iff a*(x) = b^(r).

Lemma SLS (slice sizes). Put K(x) = 2 R(x) + f(x) and m_j = [K >= j] for 1 <= j <= T = 2^(t+1) - 1. Then m_1 >= ... >= m_T,
f = J mod 2 with J = max{j : m_j = 1} (J = 0 if none), and each m_j is computed by a monotone circuit of size
<= (2t + 1) s + O(t^2). In particular (S) holds with s_i <= (2t + 1) s + O(t^2).

Proof. f(x) = C_(a*(x))(x), so K mod 2 = f, and J = K because the m_j are threshold indicators of the same K. It remains to give
monotone circuits. Step 1: for b in {0,1}^t,
   [a*(x) <=_lex b] = E_b(x) OR OR_(i : b_i = 1) T_i^b(x),
   E_b = AND_(j : b_j = 0) g_j^b,   T_i^b = g_i^b AND AND_(j < i : b_j = 0) g_j^b.
Case a* = b: for b_j = 0 the true g_j equals g_j^b and is 1 (a*_j = 0), so E_b = 1. Case a* <_lex b, first difference at i
(a*_i = 0, b_i = 1): the prefixes agree, so g_i^b = true g_i = 1 and for j < i with b_j = 0, g_j^b = true g_j = 1; T_i^b = 1.
Case a* >_lex b, first difference at k (a*_k = 1, b_k = 0): g_k^b = true g_k = 0. E_b contains g_k^b, so E_b = 0; T_i^b for i > k
contains g_k^b, so it is 0; for i < k with b_i = 1 we have a*_i = 1, so g_i^b = true g_i = 0 and T_i^b = 0. All gates are AND/OR of
the t monotone circuits g_j^b: size <= t s + O(t^2).
Step 2: [K >= 2r] = [R >= r] = [a* <=_lex b^(r)]. [K >= 2r + 1] = [R >= r + 1] OR ([R >= r] AND C_(b^(r))), because on R = r the
true circuit value is C_(b^(r)) (for r = 2^t - 1 the first disjunct is absent). Size <= 2(t s + O(t^2)) + s + 2. []

Remark. Monotonicity of K (hence of R) is a consequence, not an input: along any chain the vector a* is lexicographically
non-increasing (while a*_(<j) is constant, g_j is monotone in x), which is Markov's alternation bound 2^(t+1) - 1 in this form.

Computation (experiments/s41/r1279_slice_sizes.py): 300 random circuits with n <= 6 inputs, t <= 3 negations, size <= 14; all
8736 inputs: the formulas of Steps 1 and 2 equal [K >= j], and every slice is monotone on every cube edge. Output: 'circuits 300
inputs 8736 violations 0'.

Bearing on the route. Direct: R295 (Lemma SLC) now needs no hypothesis on slice sizes; the chain reads milestone B <= (SPR) <=
C1229 (R300) <= R295 + R337. Every slice of a circuit of size s with t <= log2 n negations is a monotone circuit of size
O(s log n), so the planted-clique slice target (C1225, with the audit run 76 correction to the scale N = C(n, 2)) is a statement
about polynomial-size monotone circuits, which is the class for which (H2) is being proved. It also gives the converse picture:
by Fischer's theorem every polynomial-size circuit has an equivalent one with about log n negations, so every f in P/poly is
J mod 2 of a nested chain of poly(n) polynomial-size monotone functions. This is likely folklore (the Amano-Maruoka general
relationship may contain it); it is registered PENDING AUDIT with that caveat.

## 140. Round 1280: C1278 superseded; Lemma ENC for monotone functions with short minterms (R338); the large-repair event

Status of C1278. Audit run 83 (item 1, Corollary ENC', remark (c)) bounds Pr[B'_{v_0}(D)] for every monotone DNF with
L <= N^c terms and support n^(o(1)) by L (e s a)^(2c+5) + n^(o(1)) a^(v_0), with no heavy / light split. With R334 this is the
DNF part of (H2). The recursion through forced heavy pairs (C1278) is therefore not needed; it is recorded as superseded. A
quantitative remark that explains why it could not have closed by itself: in C1278 the halving v -> v/2 - 2 costs a factor
(6 kappa)^(v + 4) against the target of (*'), and refining the prefactor M a^2 (M <= n^(2c - 1/2 + eps) heavy pairs, so
M a^2 <= n^(2c - 5/2 + eps)) to (heavy degree at a vertex) x a gains nothing, because a vertex lies in up to n - 1 heavy pairs and
(n - 1) a ~ kappa. So one level closes only for c < 5/4 - eps/2 (the threshold of F185), and the union bound over h is the loss.
Lemma ENC avoids it because it never sums over terms: it counts preimages of W' = W + G.

Lemma ENC-m (R338). Let m be a monotone function of the pairs whose minterms have at most q pairs each (the number of minterms is
arbitrary), rho = (1 - p')/p', j >= 2 and k = v_0 C(j - 1, 2). Let B'_{v_0, < j}(m) be the event: m(W) = 0 and the minimal repairs
inside K that have fewer than j vertices have union >= v_0 vertices. Then
    Pr[B'_{v_0, < j}(m)] <= (2^(k+1) (q + 1)^k)^k max(1, rho)^k a^(v_0).
Proof. Apply the auditor's proof of Lemma ENC and Theorem ENC to the DNF whose terms are the minterms of m. That proof (i) uses Fact 1,
which holds for any monotone DNF; (ii) for a fixed W' lists the terms contained in W' in a fixed order and branches at most k times,
each time guessing a nonempty trace t cap (G - G_0) of size <= k inside a term of <= q pairs ((q + 1)^k choices) or a subset of G_0
(2^k choices); no sum over the terms of D occurs, so the number of terms does not enter. On B'_{v_0, < j}, choose at most v_0
minimal repairs with fewer than j vertices whose union has >= v_0 vertices; each is V(F) for a minimal missing set F with at most
C(j - 1, 2) pairs, so G = union of the F's has |G| <= k, V(G) inside K, |V(G)| >= v_0. Sum a^|V(G)| over G as in Theorem ENC. []

Consequence. For m with minterms of at most q = n^(o(1)) pairs (for example every monotone function whose minterms are cliques or
bounded unions of cliques on (log n)^(O(1)) vertices) and constants j, v_0: Pr[B'_{v_0, < j}(m)] <= n^(o(1)) a^(v_0) = n^(-v_0 + o(1)).
So (*') for such m, at v_0 >= 5 and kappa = n^(o(1)), reduces to the large-repair event
    L_j(m) = {m(W) = 0 and some minimal repair inside K has >= j vertices}.
For DNFs, L_j is bounded by the union over terms, L (e s a)^j; for a general circuit the number of minterms is exponential and that
union bound is unavailable. Conjecture C1279: for every monotone circuit of size N^c there is j = j(c) with
Pr[L_j(m)] <= n^(-5). Note that the bound must use the circuit, not only short minterms: Pr[L_j] counts single repairs of >= j
vertices inside K, i.e. events of probability about a^j times the expected number of minimal missing sets on j vertices, and that
expectation can be exponential in j for functions with many minterms.

Bearing. Direct: (H2) now reduces, for monotone functions with short minterms, to one event (large minimal repairs inside K); the
only remaining source of loss is the number of minimal missing sets with many vertices, which is where circuit size must enter.
Minterm size is not bounded for general poly-size monotone circuits (connectivity-type functions have minterms of n - 1 pairs), so
R338 does not yet give (H2) in general: the factor (q + 1)^k is n^(O(k)) there.

## 141. Round 1281: condition (*') is false for the edge-count threshold (F187); C1279 is false; the first-moment form (**) (R339)

Question of round 1281: can the trace guesses of Lemma ENC-m (R338) be made independent of the minterm size q? Answer: no, and the
reason is not technical. The quantity E[|Val_1(W)|; m(W) = 0] (expected number of pivotal absent pairs on {m = 0}) is the total
influence up to the factor (1 - p')/p' (Russo), [Auditor, run 84: MINOR. With I(g) = sum_e Pr[e pivotal] (the convention of Lemma RCH and of Lemma RMI, where u = 2 is an equality) the factor is (1 - p'), not (1 - p')/p'. Nothing depends on it.] and the total influence of a monotone function on N pairs can be of order sqrt(N)
(majority, O'Donnell, Ch. 2). So no bound on E|Val_k| independent of q exists, and long minterms are a real obstruction. Following it
to the end gives a counterexample to (*') itself.

F187 (edge-count threshold). Let g = [|W| >= theta] with theta at the centre of the density window (a monotone circuit of size
O(N log N) via a sorting network). On {|W| = theta - 1} every absent pair inside K is a minimal repair, so B'_{v_0}(g) holds as soon
as the absent pairs inside K cover >= v_0 vertices, which for p' bounded away from 1 and |K| >= v_0 + 2 happens with probability
bounded below. K is independent of W. Hence
    Pr[B'_{v_0}(g)] >= c Pr[|W| = theta - 1] Pr[|K| >= v_0 + 2],
which is Theta(1/n) for fixed p' and Theta(1/(Delta N)) under the density mixture of width Delta. The allowance of (*') is
(6 max(1, kappa))^(-2 v_0) (tau (1 + Delta I(g)) / (2N))^2 <= (6 kappa)^(-2 v_0) tau^2 (1 + C Delta sqrt(N))^2 / (4 N^2) =
O(kappa^(-2 v_0) tau^2 Delta^2 / n^2), using I(g) <= C_p sqrt(N) (Section 100). Computation (experiments/s41/r1281_threshold_Bprime.py,
kappa = log n, v_0 = 8, Delta = 0.1, tau = 1): the mixture lower bound exceeds the allowance by factors 1.2e28, 3.3e30, 1.9e32 at
n = 1e3, 1e4, 1e5. So (H2) as stated in CT68 ('(*') for every monotone circuit of size N^(O(1))') is false, and C1279 is false
(on {|W| = theta - r}, r ~ j^2/4, minimal repairs have about j vertices; Pr[L_j] >= Theta(1/(Delta N)) >> n^(-5)).
Diagnosis. The loss is the Cauchy-Schwarz step of auditor Lemma ULR' (run 81): |sum_{v >= v_0} L_v(g)| <= E[2^(v_0) C(|K|, v_0) 1_{B'}]
<= 2^(v_0) (E C(|K|, v_0)^2)^(1/2) Pr[B']^(1/2). The square root turns a probability of order I(g)/N into one of order (I(g)/N)^(1/2).

Lemma FM (first-moment form; R339, conditional on the structure of CT68). In the proof of CT68 (Section 124), condition (*') is used
only to bound the tail |sum_{v >= v_0} L_v(g)| by tau (1 + Delta I(g)) / (2N). Therefore (SPR) also follows from (H1) and
    (**)  E[ 2^(v_0) C(|K|, v_0) 1_{B'_{v_0}(g)} ] <= tau (1 + Delta I(g)) / (2N)
for every monotone circuit g of size N^(O(1)), because the first inequality of ULR' (before Cauchy-Schwarz) bounds the tail by the
left side of (**). []
(a) Threshold. For g as in F187, B' requires |W| in theta - [C(|K|, 2)] and K, W independent, so under the mixture the left side
of (**) is <= 2^(v_0) E[C(|K|, 2) C(|K|, v_0)] / (Delta (N + 1)) = O(kappa^(v_0 + 2) / (Delta n^2)), against a right side of order
tau Delta / n; the ratio is O(kappa^(v_0 + 2) / (tau Delta^2 n)) -> 0. Computation (same script, v_0 = 3, kappa = log n): ratio 5.8e3,
2.1e3, 6.0e2, 1.4e2 at n = 1e3 to 1e6, decreasing like (log n)^5 / n; it drops below 1 only near n = 1e9 to 1e10 (a real
constant-factor cost, recorded). [Auditor, run 84: ERROR in (a) (second AI audit). The left side is averaged over the density mixture while the right side uses I(g) of order sqrt(N), which holds only at the one density where theta is central; Section 143 itself fixes the convention 'pointwise in p'. With one convention on both sides (**) FAILS for this g when kappa -> infinity. Pointwise at the central density: left side >= 2^(v_0) c E C(|K|, v_0) Pr[|W| = theta - 1], right side <= tau Delta Pr[Bin(N - 1, q) = theta - 1] (1 + o(1)) / 2, ratio >= c (2 kappa)^(v_0) / (v_0! tau Delta). Averaged over the mixture on both sides: left side >= c (2 kappa)^(v_0) / (v_0! Delta N), right side <= tau (1 + Delta (1/Delta)) / (2N) = tau / N by Russo. Script audits/scripts/audit_r1279_r1284_slices_repairs.py, mode thr (v_0 = 3, kappa = log n): ratio 4.3e3, 1.0e4, 2.0e4, 3.5e4 at n = 1e3 to 1e6, increasing like kappa^3 / (tau Delta). So the edge-count threshold already refutes (H2') at kappa = Theta(log n); it satisfies (**) only for kappa = O(1) and suitable constants. Lemma FM itself (the implication) is not affected. See 'Auditor revision (run 84)', item 1.] (b) Bounded-support and polynomial-size DNFs. Conditioning on V(G) inside K, E[C(|K|, v_0) | V(G)
inside K] <= C(v_0) (1 + kappa)^(v_0), so the encoding bounds (auditor Theorem ENC, Corollary ENC', R338) give the left side of
(**) <= n^(-v_0 + o(1)) (plus the term-truncation tail), and the right side is >= tau / (2N) = n^(-2 - o(1)): (**) holds for
v_0 >= 3 instead of v_0 >= 5 or 8. (c) (**) is linear in the allowance, so sharp functions with large I(g) are absorbed: the
relative allowance of Lemma RCH (Section 100) now acts at first order, as it does in the low layers.

Bearing. Direct and corrective: CT68 must be read with (H2) replaced by (**) (call it (H2')); with (*') the hypothesis is false for a
polynomial-size monotone circuit. C1279 is replaced by the corresponding first-moment target C1280:
E[C(|K|, v_0) 1_{L_j(g)}] <= tau (1 + Delta I(g)) / (C N) for monotone circuits of size N^c and some j = j(c). The bound must use
the influence: it is the large-repair mass relative to I(g) / N, not its absolute size, that has to be small.

## 142. Round 1282: Theorem CT68' with the first-moment condition (R341); repair mass is linear in the influence (Lemma RMI, R340)

Re-derivation of CT68 (Section 124) with (**). The proof of CT68 splits the exact U-expansion of the defect into three parts:
(i) the v = 2 bracket, bounded by PL1 / WR at M = N (a statement about phi'' of the single-star profile; no repair event enters);
(ii) the layers 3 <= v < v_0, bounded by R311 / R312 under (H1) (level-k inequalities; no repair event enters);
(iii) the tail sum_{v >= v_0} L_v, bounded by auditor Lemma ULR'. ULR' consists of two inequalities: the tail is at most
E[2^(v_0) C(|K|, v_0) 1_{B'_{v_0}}] (repaired ULR (b)), and this is at most min((6 max(1, kappa))^(v_0), e^(4 kappa)) Pr[B']^(1/2)
(Cauchy-Schwarz). Only (iii) involves B', and only the second inequality takes a square root. Hence:
Theorem CT68' (R341; replaces the use of (H2) in R325 after F187). Under the hypotheses of CT68 on p', kappa, tau, Delta, assume (H1) and
(H2') for every monotone circuit m of size N^(O(1)): E[2^(v_0) C(|K|, v_0) 1_{B'_{v_0}(m)}] <= tau (1 + Delta I(m)) / (2N) for a constant
v_0. Then (SPR) holds at milestone-B scale, hence C1229 (R300) and, with R295 and R337 (hypothesis (S) proved), milestone B. []
(H2) implies (H2') by Cauchy-Schwarz, so CT68' is at least as strong; (H2) is false (F187), (H2') is not known to be.

Lemma RMI (repair mass vs influence; R340). Let g be monotone on the N pairs, W ~ G(n, p'), I(g) = sum_e Inf_e^(p')(g). Call U a repair
of W if g(W + E(U)) = 1. For u >= 2,
    E[ #{repairs U : |U| = u} ; g(W) = 0 ] <= (1 - p') (1 + 1/p')^(C(u,2) - 1) C(n - 2, u - 2) I(g),
with equality for u = 2. Consequently, K independent of W,
    E[ #{repairs U inside K : |U| = u} ; g(W) = 0 ] <= (1 - p') (1 + 1/p')^(C(u,2) - 1) kappa^u I(g) / (n^2 (u - 2)!).
Proof. If g(W) = 0 and U is a repair, add the pairs of E(U) - W one at a time in a fixed order; some pair e flips g, so e is absent and
pivotal at X = W + S for some S inside E(U) - e. For fixed X containing S, Pr[W + S = X] = Pr[W - S = X - S] = p'^(-|S|) Pr[W = X], and
pivotality of e does not depend on the state of e, so Pr[e absent, e pivotal at W + S] <= p'^(-|S|) (1 - p') Inf_e(g). Sum over S
inside E(U) - e (sum_S p'^(-|S|) = (1 + 1/p')^(C(u,2)-1)), over U containing e (C(n - 2, u - 2) sets) and over e. For u = 2, S is empty and
the map is a bijection onto absent pivotal pairs. The second display multiplies by Pr[U inside K] = a^u and uses
C(n - 2, u - 2) a^u <= kappa^u / (n^2 (u - 2)!). []
Computation (experiments/s41/r1282_repair_influence.py; n = 6, all 2^15 graphs, p' in {0.3, 0.5}; threshold |W| >= 8, triangle,
max degree >= 4, two vertices of degree >= 3): u = 2 equality in all eight cases; u = 3, 4 the bound holds with room (for example
triangle at p' = 0.5: u = 3 all repairs 3.533, minimal 0.8521, bound 29.91). Minimal repairs are a small part of all repairs at u = 4.
Reading for (H2'). Under the density mixture p ~ U[p0, p0 + Delta] with p' = p'(p) and dp'/dp bounded below, the averaged influence is
(1/Delta) int I_{p'(p)}(g) dp <= C / Delta because int I_q dq = F_g(q2) - F_g(q1) <= 1 (Russo). So the mass of single repairs of size u
inside K is <= C(u, p') kappa^u / (Delta N) for EVERY monotone g, against the allowance tau / (2N) of (H2'): a gap of
C(u, p') kappa^u / (tau Delta), polylogarithmic for kappa = O(log n). Thus (H2') is a polylog-factor statement for every monotone g; the
edge-count threshold (F187) sits at this boundary and is saved only by min_q I_q being of order sqrt(N) at its centre.
Bearing. Direct: CT68' is the corrected conditional theorem; Lemma RMI shows that the influence enters (H2') linearly and that the
trivial bound misses the allowance only by kappa^(u + v_0)-type factors, so the remaining question is whether the extra factor
kappa^u (choice of the other u - 2 vertices in K) can be paid by Delta I(m) or must be cancelled. Literature: the pivotal-shift step
is the standard Russo-Margulis / 'insertion tolerance' argument (Grimmett, Percolation, Section 2.4); no statement of RMI in this form
was found in a search.

## 143. Round 1283: minimality does not remove the factor n^(u-2); (H2') fails for the max-degree threshold at kappa = Theta(log n) (F188)

Question (round 1282, self-critique 1): does minimality cut the count n^(u-2) of extra vertices in Lemma RMI? Answer: no, already for
u = 3, and the same example shows that every absolute-value form of the tail condition fails at the planted-clique scale.

Example. g = [max degree >= d], d one above the median of the maximum degree of G(n, p'), p' = 1/2 (a monotone circuit of polynomial
size: degree thresholds by sorting networks, then an OR). On {maxdeg(W) = d - 2} no pair is a repair (no vertex has degree d - 1), so every
U = {x, y, z} with deg x = d - 2 and xy, xz absent is a minimal repair; their number is about #{x : deg x = d - 2} n^2 (1 - p')^2 / 2.
On {maxdeg(W) = d - 1} the pivotal absent pairs are the absent pairs at the vertices of degree d - 1, about #{top} n (1 - p').
The maximum degree of G(n, 1/2) spreads over many consecutive values, so Pr[maxdeg = d - 2] and Pr[maxdeg = d - 1] are comparable and
    E[#minimal 3-repairs ; g = 0] = Theta(n) (1 - p') I(g),
i.e. the factor n^(u-2) of RMI is attained by minimal repairs. Computation (experiments/s41/r1283_maxdeg_minimal.py, Monte Carlo,
p' = 1/2, lower bound for minimal 3-repairs divided by the pivotal mass): ratio 14, 22.4, 49.9, 55.8 at n = 100, 200, 400, 800, i.e.
ratio / n = 0.14, 0.112, 0.125, 0.0698 (600, 600, 600, 200 samples; the last value has large sampling error since
Pr[maxdeg = d - 2] = 0.040 there). So C1281 is false: minimal 3-repairs inside K have mass Theta(kappa^3 I(g) / N), against
C(3) tau (1 + Delta I(g)) / N.

F188 ((H2') at the planted-clique scale). For the same g, on {maxdeg(W) = d - 1}, if a top vertex x lies in K then every absent pair xy,
y in K, is a minimal repair, and their union is x plus its absent K-neighbours, which has >= v_0 vertices once |K| >= C v_0 / (1 - p').
For kappa = Theta(log n) (the milestone-B regime: |K| ~ Bin(n, kappa / n) plays the planted clique of size Theta(log n)) this has
probability 1 - o(1) given x in K. K is independent of W, so
    Pr[B'_{v_0}(g)] >= c E[#{top} ; maxdeg = d - 1] kappa / n >= c' kappa I(g) / n^2,
and E[2^(v_0) C(|K|, v_0) 1_{B'}] >= c'' (2 kappa)^(v_0) kappa I(g) / (v_0! N). The (H2') allowance is tau (1 + Delta I(g)) / (2N) with
I(g) = Theta(sqrt(n log n)) >> 1 (Section 100). The ratio is of order kappa^(v_0 + 1) / (tau Delta) -> infinity for kappa = Theta(log n)
and tau = (log N)^(o(1)). So (H2') of CT68' (R341) is false for a polynomial-size monotone circuit, while (SPR) itself holds for this g
(Section 100: the relative cherry condition is met once n >> (log n)^7). The loss is the absolute value in the first inequality of ULR':
the layers L_v of the vertex-moment expansion cancel for max degree, and any bound through E[... 1_{B'}] discards the signs.
Consequences. (a) F187 (threshold) and F188 (max degree) together: no condition of the form 'mass of the repair event <= allowance'
can serve as (H2) at kappa = Theta(log n); the threshold escaped (**) only because its repair mass is O(1/(Delta N)), independent of I. [Auditor, run 84: the threshold does not escape (**); see the annotation in Section 141 (a). F187's function and F188's function both violate (H2') at kappa = Theta(log n), by the same factor of order kappa^(v_0) / (tau Delta); the first half of (a) stands and is reinforced.]
(b) For kappa = O(1) the example gives ratio O(1 / (tau Delta)) and does not refute (H2'); the obstruction is the size of K.
(c) Lemma RMI is tight up to constants for minimal repairs at u = 3 (this example) and at u = 2 (equality).

Allowance (self-critique 2 of round 1282). The allowance in (SPR), CT68 and CT68' is tau (1 + Delta min_{q in [p, p + delta]} I_q(m))
(Lemma RCH, Section 100) at the matched density, pointwise in p, not the mixture average; Section 142's averaged-influence reading
(C / Delta) is an upper bound for the left side only and does not lower the allowance. F188 uses the pointwise form.

Bearing. Direct and corrective: the tail of the vertex-moment expansion must be bounded with signs. The open statement is now C1282:
|sum_{v >= v_0} L_v(m)| <= tau (1 + Delta I(m)) / (2N) for every monotone circuit m of size N^(O(1)), at kappa = Theta(log n), which is
the original tail requirement of CT68 with no repair-event relaxation. The repair-event results (R324, R326-R336, R338-R340, auditor
ENC/ENC') remain valid as sufficient conditions for the classes they cover (localized circuits, DNFs), where the repair mass is
genuinely small (n^(-v_0 + o(1))).

## 144. Round 1284 (item 70, last round): the signed tail cancels for max degree (computation); pequalnp recheck; closing summary of item 70

Computation (experiments/s41/r1284_maxdeg_tail.py). For g = [max degree >= d] (d one above the median), W ~ G(n, 1/2), K ~ Bin(n, kappa/n)
with kappa = 6, the tail of the U-expansion given (W, K) is the truncated Moebius sum
    tail(W, K) = f(K) - sum_{|U'| < v_0} f(U') (-1)^(v_0 - 1 - |U'|) C(|K| - |U'| - 1, v_0 - 1 - |U'|),   f(U) = g(W + E(U)),
which equals sum_{U inside K, |U| >= v_0} mu_f(U). Monte Carlo output:
    n = 100, v_0 = 3, 30000 samples: Pr[tail != 0] = 0.0637, N E[tail] = 142.9 (se 9.85), N E|tail| = 376.2, ratio 0.38;
    n = 100, v_0 = 5, 30000 samples: Pr[tail != 0] = 0.03757, N E[tail] = -56.27 (se 56.2), N E|tail| = 797.8, ratio 0.0705;
    n = 200, v_0 = 3, 20000 samples: Pr[tail != 0] = 0.0181, N E[tail] = 236.8 (se 23.2), N E|tail| = 404, ratio 0.586.
Reading. At v_0 = 3 the tail contains the order-3 layer, which is not small for this g (it is handled by (H1) / R311-R312 in CT68, and
its size here reflects n = 100, 200 << (log n)^7, Section 100). At v_0 = 5 the signed tail is statistically indistinguishable from 0 at
precision 56 / N while the absolute tail is 798 / N: a cancellation by a factor >= 7 within the sampling error, [Auditor, run 84: MINOR. With se 56.2 the data give |N E[tail]| <= 169 at two standard errors, i.e. a factor >= 4.7; the factor 14 is the point estimate.] of the kind F188 says
any repair-event bound must miss. The absolute tail E|tail| is itself an upper bound of the repair-event type (|tail| <= 2^(v_0)
C(|K|, v_0) 1_{B'}), so the gap between the two columns is exactly what C1282 has to capture. Not a proof; small n.
Heuristic mechanism (to be proved in item 71). For max degree, f(U) = OR_{x in U} [c_x(U) >= r_x(W)], where c_x(U) is the number of
absent pairs from x to U - x and r_x = d - deg_W(x). When one vertex x is critical (r_x = 1 is the typical case near the top), f(U) =
[x in U and U - x meets the non-neighbourhood of x], whose Moebius transform is supported on sets of size <= 2 containing x (a
'star of order 2'); higher Moebius coefficients come only from interactions of several critical vertices or from r_x >= 2, both of which
need more coincidences. So the high layers of degree-type functions are governed by the number of simultaneously critical vertices,
not by the repair mass. Lemma to aim for (item 71): for f = OR of single-vertex threshold events with thresholds r_x, mu_f(U) = 0
whenever |U| > 1 + sum over critical x in U of r_x, plus inclusion-exclusion over sets of critical vertices. [Auditor, run 84: ERROR in this heuristic (second AI audit; nothing is registered). For one critical vertex x with r_x = 1 and S = the non-neighbours of x in K, f(U) = [x in U and U - x meets S] is an OR, and mu_f(x + S') = (-1)^(|S'| + 1) for EVERY nonempty S' inside S: the support is not 'sets of size <= 2'. Example: mu_f({x, y, z}) = -1 for y, z in S, although |U| = 3 > 1 + r_x. The signed tail of this configuration is sum_{|U| >= v_0} mu_f(U) = (-1)^(v_0) C(|S| - 1, v_0 - 2), nonzero for |S| >= v_0 - 1. For deficit r_x = 2 the coefficients are (-1)^|S'| (|S'| - 1), of the opposite sign at equal size, so the cancellation seen in r1284 must come from averaging over deficits and over K, not from a vanishing of the high coefficients. The lemma 'mu_f(U) = 0 whenever |U| > 1 + sum r_x' is false as stated. Script mode moeb, including the actual max-degree function on 7 vertices. See 'Auditor revision (run 84)', item 2.]

pequalnp recheck (round 1284): FETCH_HEAD 4db4bf9 ('Land 59 proofs (record-first archive)'), unchanged since round 1254; no new material.

Closing summary of item 70 (rounds 1275-1284). Results: R335 / R336 ((H2) for DNFs of pair-degree n^(1/2 - eps); exponents repaired by
audit 83); R337 (Lemma SLS: hypothesis (S) holds with monotone slice size (2t + 1) s + O(t^2)); R338 (Lemma ENC-m: the auditor's
encoding for any monotone function with short minterms); R339 / R341 (first-moment form (**) and Theorem CT68'); R340 (Lemma RMI:
repair mass <= C(u) n^(u-2) I(g), equality at u = 2). With audit 83's Corollary ENC' and R334, the repair-event condition holds for all
polynomial-size monotone DNFs. Refuted: F185, F186 (C1277), F187 ((*') false for the edge-count threshold; C1279 false), F188 ((H2')
false for the max-degree threshold at kappa = Theta(log n); C1281 false). Superseded: C1278. Status of the route: milestone B <=
(H1) + C1282 (signed tail) + R295 + R337; the repair-event route covers DNFs and localized circuits only. Item 71 opened on C1282
and on planting with kappa = O(1).
Bearing: direct. Item 70 removed one hypothesis ((S)) and showed that the remaining general-circuit hypothesis cannot be a
repair-event bound: it must be a cancellation statement for the vertex-moment layers.

## Auditor revision (2026-12-07, second AI audit, run 84: Sections 139 to 144, rounds 1279 to 1284)
Scope: Sections 139 to 144 (R337 SLS, R338 ENC-m, F187, R339 FM, R341 CT68', R340 RMI, F188, the computation and heuristic of Section
144), read completely. Original text unchanged except for five bracketed annotations (Sections 141 (two), 143, 144 (two)). Findings:
two ERRORS in unregistered or auxiliary statements (one of them repeated in the registry row of R339), two MINOR points; no gap found
in the four lemmas. Script: audits/scripts/audit_r1279_r1284_slices_repairs.py (0.5 s; modes sls, rmi, moeb, thr). Details:
audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 84.
1. Section 141 (a) and Section 143, Consequence (a): ERROR. 'The edge-count threshold satisfies (**) asymptotically' compares a left
   side averaged over the density mixture with a right side evaluated at the single density where I(g) is of order sqrt(N). (SPR),
   (*') and (**) are statements at one density, for every p in the window (Section 93, remark (i); Section 143, 'Allowance'). At the
   central density, with g = [|W| >= theta]: B'_{v_0} contains {|W| = theta - 1} cap {the absent pairs inside K cover >= v_0
   vertices}, K is independent of W, so the left side of (**) is >= 2^(v_0) c(v_0, p') E C(|K|, v_0) Pr[|W| = theta - 1] with
   E C(|K|, v_0) = C(n, v_0) a^(v_0) ~ kappa^(v_0) / v_0!, and the right side is tau (1 + Delta I_q(g)) / (2N) with I_q(g) =
   N Pr[Bin(N - 1, q) = theta - 1], which is at most (1 + o(1)) N Pr[|W| = theta - 1]. Ratio >= 2 c (2 kappa)^(v_0) / (v_0! tau Delta)
   (1 - o(1)), unbounded for kappa = Theta(log n). The same ratio appears if both sides are averaged over the mixture (the average of
   I_q is <= 1/Delta by Russo). Hence the threshold is a second, simpler counterexample to (H2') at kappa = Theta(log n); the
   conclusion of Section 143 (no repair-event condition can serve at that scale) is unchanged and no longer depends on the Monte
   Carlo estimates behind F188. What remains true: Lemma FM as an implication; (b) for DNFs; and for kappa = O(1) neither example
   refutes (H2').
2. Section 144, heuristic mechanism: ERROR (unregistered; target of item 71). See the annotation: the Moebius transform of an OR
   over the non-neighbours of a critical vertex has full support on the stars x + S', with alternating signs, and the signed tail of
   one critical vertex of deficit 1 is (-1)^(v_0) C(|S| - 1, v_0 - 2). A correct statement of this type: for
   f(U) = [x in U and |U cap S| >= r], mu_f(x + S') = (-1)^(|S'| - r) C(|S'| - 1, r - 1) for |S'| >= r (checked for r = 1, 2), so the
   tail is a signed binomial sum in |S cap K| whose sign alternates with r. Any proof of C1282 for degree-type functions has to
   average these over the deficit distribution and over K; no coefficient vanishes.
3. MINOR. (i) Section 141, first paragraph: the factor is (1 - p'), not (1 - p')/p'. (ii) Section 144: 'factor >= 7 within the
   sampling error' is 4.7 at two standard errors.
4. No gap found. R337 (Lemma SLS): the three cases of Step 1 and the two identities of Step 2 rederived; the size bound can be
   improved to 3s + O(t^2) (for fixed b all g_j^b are wires of ONE monotone circuit of size <= s), not needed. Interface with Lemma
   SLC (Section 84): nested slices, f = J mod 2, T = 2^(t+1) - 1 <= 2^(t+1): matches. Independent test: 400 random circuits with
   up to 4 negations (also as output gate), 10068 inputs, 0 violations, slices monotone on every cube edge. R338 (Lemma ENC-m): a
   minimal repair with fewer than j vertices is V(F) with |F| <= C(j - 1, 2), so |G| <= k = v_0 C(j - 1, 2) and the proof of
   Theorem ENC applies verbatim with the minterm DNF; the number of terms does not enter N(k, q). R340 (Lemma RMI): the injection
   (W, U) -> (e, S), the change of measure p'^(-|S|) and the three sums rederived; exhaustive test on 5 vertices, 42 monotone
   functions, p' in {0.3, 0.5, 0.7}, u = 2 to 5: 0 violations, equality at u = 2 to 4e-16. R341 (CT68'): follows from the first
   inequality of ULR'; it is a conditional theorem whose hypothesis (H2') is false at kappa = Theta(log n) (F188, and item 1), as
   the author states. F187 against (*'): confirmed, and stronger pointwise (Pr[B'] is of order 1/n against an allowance of order
   1/n^2). F188: orders of magnitude rederived by hand (I(g) = Theta(sqrt(n log n)); Pr[B'] >= c kappa I(g) / n^2); the Monte Carlo
   scripts r1283, r1284 (v_0 = 5) rerun, same output. The truncated Moebius formula of Section 144 is Lemma ULR' with v = v_0.
Verdict: R337, R338, R340: second AI audit: no gap found. R339: implication no gap found; remark (a) false as stated. R341: no gap
found (conditional, hypothesis false at kappa = Theta(log n)). Not PROVEN: this is an AI audit of the same family as the author.

## 145. Round 1285: single critical vertex; the signed tail alternates in the threshold and sums to zero (Lemma CSV, R342)

Correction to the heuristic of Section 144 (C1283 as stated is false). For one critical vertex x with threshold r = 1,
f(U) = [x in U][U meets Abar(x)] (Abar(x) = absent K-neighbours of x), and the Moebius transform of an OR of m variables is nonzero on
every nonempty subset, so mu_f is supported on {x} + V for ALL nonempty V inside Abar(x) cap K, not only on sets of size <= 2. The
support of mu_f is bounded by the vertices involved (U inside {x} + Abar(x)), not by their number. What cancels is the sign pattern in
the threshold r, as follows.

Setting. Fix W and K with g(W) = 0, a vertex x in K, Abar = Abar(x) cap K with m = |Abar|, and r >= 1. Let f(U) = [x in U][|U cap Abar| >= r]
for U inside K (a single critical vertex: r = d - deg_W(x)).
Lemma CSV (R342). (a) For v_0 >= 2 the tail of the U-expansion is
    sum_{U inside K, |U| >= v_0} mu_f(U) = A(m, r, v_0 - 1),   A(m, r, s) = sum_{j >= max(s, r)} (-1)^(j - r) C(m, j) C(j - 1, r - 1).
(b) sum_{r = 1}^{m} A(m, r, s) = 0 for every m and every s >= 2 (and A(m, r, s) = 0 for r > m).
(c) Consequently, if the threshold r is random with weights w_1, ..., w_m (and w_{m+1} = 0), then by Abel summation
    sum_r w_r A(m, r, s) = sum_{r = 1}^{m - 1} (w_r - w_{r+1}) B_r,   B_r = sum_{r' <= r} A(m, r', s)   (B_m = 0),
so |E A| <= max_r |B_r| sum_r |w_r - w_{r+1}|: the signed contribution is controlled by the variation of the threshold law, not by its mass.
Proof. (a) f(U) = [x in U] phi(U cap Abar) with phi(V) = [|V| >= r]; the factors depend on disjoint coordinates, so mu_f = mu_[x in .] x mu_phi,
mu_[x in .] = delta_{{x}}, and mu_phi(V) = (-1)^(|V| - r) C(|V| - 1, r - 1) for |V| >= r, 0 otherwise (Moebius transform of a threshold
function; standard, e.g. by sum_{V' inside V} mu_phi(V') = [|V| >= r] and Pascal). Coefficients on sets meeting K - ({x} + Abar) vanish.
Summing over V inside Abar with |V| + 1 >= v_0 gives (a). (b) Exchange sums: sum_r A = sum_{j >= s} C(m, j) sum_{r=1}^{j} (-1)^(j - r) C(j - 1, r - 1)
= sum_{j >= s} C(m, j) (1 - 1)^(j - 1) = 0 since j >= s >= 2. (c) Abel summation with B_m = sum_r A = 0 by (b). []
Computation (experiments/s41/r1285_single_critical.py): (a) checked by brute-force Moebius inversion for |K| <= 8, all m < |K|, all r, all v_0:
1295 cases, 0 mismatches; (b) checked for m < 30, 2 <= s < 12. Example A(8, r, 4), r = 1..8: -35, 85, -55, 1, 1, 1, 1, 1 (sum 0);
A(8, r, 6): -21, 99, -181, 155, -55, 1, 1, 1 (sum 0).

Application to the max-degree threshold (heuristic part, to be made rigorous in item 71). On the event that exactly one vertex x of K can
reach degree d using pairs inside K, the tail given (W, K) is A(m, d - deg_W(x), v_0 - 1). Averaging over W, the weights are
w_r proportional to Pr[deg x = d - r, x the only critical vertex], and for the binomial degree law near the top
w_(r+1) / w_r = 1 + O(z / sqrt(n p (1 - p))) with z = Theta(sqrt(log n)) the standardized position of d. With m = O(kappa) (|K| ~ kappa) the
variation sum_r |w_r - w_(r+1)| is O(m sqrt(log n / n)) times max w, so by (c) the single-critical part of the signed tail is smaller than
its absolute value by a factor O(kappa sqrt(log n / n)) (times max |B_r| / max |A_r|, a function of m and v_0 only). At n = 100, kappa = 6
this factor is not small, consistent with r1284 (signed tail -56 +- 56 against absolute 798, in units 1/N). The remaining parts are
events with two or more critical vertices in K, of probability smaller by a further factor O(kappa I / n) heuristically.
Literature: Moebius transform of threshold functions and the alternating identity are standard (inclusion-exclusion; e.g. Stanley,
EC1, Ch. 3; Grabisch, Set Functions, Games and Capacities, Ch. 2). The use as a cancellation mechanism for planted vertex-moment layers is
not in the literature found.

Bearing. Direct: first exact cancellation identity for the signed tail C1282 (degree-type functions, single critical vertex). It turns
F188 around: the repair mass is large, but its signed weight is a discrete derivative of the threshold law, which is small for smooth
degree statistics.

## 146. Round 1286: geometric threshold weights give cancellation of order (lambda - 1)^(v_0 - 2k) (Lemma GEO, R343); k critical vertices

Computation (A) (experiments/s41/r1286_cancellation_scaling.py). Exact cancellation factor rho = |E A| / E|A| for the single-critical
tail of the max-degree threshold in G(n, 1/2), with r = d - deg(x), deg(x) ~ Bin(n - 1, 1/2), d defined by n P[deg >= d] ~ 1,
m ~ Bin(|K| - 1, 1/2), |K| ~ Poisson(kappa), kappa = ln n:
    n = 1e3: rho = 1.401e-3 (v_0 = 5), 1.287e-7 (v_0 = 7);    n = 1e4: 1.184e-4, 5.347e-8;
    n = 1e5: 7.165e-6, 6.357e-10;                           n = 1e6: 3.74e-7, 8.266e-11. [Auditor, run 85: ERROR in two data values (second AI audit). The script evaluates the binomial weights through floating-point lgamma, whose relative error (about 1e-9 at n = 1e6) exceeds the quantity computed. In exact rational arithmetic, same model: v_0 = 7 gives 5.946e-10 at n = 1e5 and 4.376e-12 at n = 1e6 (not 6.357e-10 and 8.266e-11); the v_0 = 5 column and the n = 1e3, 1e4 rows are confirmed (3.744e-7 at n = 1e6). Script mode rho. See 'Auditor revision (run 85)', item 1.]
Section 145 predicted kappa sqrt(log n / n) (0.574, 0.280, 0.124, 0.051): the true cancellation is far stronger (about n^(-1.2) at
v_0 = 5 over these three decades) and improves with v_0. The reason is the following identity.

Lemma GEO (R343). (a) For every m, s >= 2 and lambda,
    sum_{r=1}^{m} lambda^(r - 1) A(m, r, s) = sum_{j >= s} C(m, j) (lambda - 1)^(j - 1).
So for geometric threshold weights w_r = w_1 lambda^(r - 1) the single-critical tail is O_m(|lambda - 1|^(v_0 - 2)) times the weight scale,
instead of O_m(1).
(b) (k critical vertices.) Let C be a set of k vertices of K, Abar_x inside K for x in C (overlaps and y in Abar_x allowed), and for a
threshold vector r in prod_x [1, m_x] let f_r(U) = OR_{x in C} [x in U][|U cap Abar_x| >= r_x]. For weights w(r) = prod_x lambda_x^(r_x - 1),
    sum_r w(r) Tail_{v_0}(f_r) = sum_{S nonempty, S inside C} (-1)^(|S| + 1) prod_{x not in S} G_x Tail_{v_0}( prod_{x in S} [x in U] (lambda_x^(c_x(U)) - 1)/(lambda_x - 1) ),
G_x = sum_{r=1}^{m_x} lambda_x^(r - 1), c_x(U) = |U cap Abar_x|, and every Moebius coefficient of the last product on a set T has a factor
prod_{x in S} (lambda_x - 1)^(|V_x| - 1) with sum_x (|V_x| - 1) >= |T| - 2|S|. Hence the weighted tail is
O(max_x |lambda_x - 1|^(v_0 - 2k)) (constants depending on k, v_0 and the m_x). (c) At lambda_x = 1 for all x and v_0 > 2k the weighted
tail is exactly 0: the unweighted sum over all thresholds vanishes.
Proof. (a) A = sum_{j >= s} C(m, j) sum_{r <= j} (-1)^(j - r) C(j - 1, r - 1) lambda^(r - 1) = sum_j C(m, j) (lambda - 1)^(j - 1) (binomial theorem).
(b) f_r = sum_{S} (-1)^(|S|+1) prod_{x in S} h_x with h_x = [x in U][c_x >= r_x]. Summing over r_x for x not in S gives G_x; for x in S,
sum_{r=1}^{m_x} lambda^(r-1) [c_x >= r] = (lambda^(c_x) - 1)/(lambda - 1) (c_x <= m_x). Since lambda^(c_x) = prod_{a in Abar_x} (1 + (lambda - 1)[a in U]),
(lambda^(c_x) - 1)/(lambda - 1) = sum_{V nonempty, V inside Abar_x} (lambda - 1)^(|V| - 1) [V inside U]. The product over x in S, times prod [x in U],
is a combination of monomials [T inside U] with T = S + union V_x and coefficient prod (lambda_x - 1)^(|V_x| - 1); the Moebius transform of
[T inside U] is delta_T, and |T| <= |S| + sum |V_x|. The tail keeps |T| >= v_0, so sum (|V_x| - 1) >= v_0 - 2|S| >= v_0 - 2k. (c) Put lambda = 1. []
Computation (B) (same script): random instances with |K| in [4, 7], k in {1, 2}, overlapping Abar sets: 128 instances with v_0 > 2k, the
unweighted sum of tails over all threshold vectors is 0 in every instance. Computation (C): identity (a) checked in exact rationals for
m < 16, 2 <= s < 10 and lambda in {3/2, 7/5, -2/3, 5}.

Application (max degree; partly heuristic). Near the top of Bin(n - 1, 1/2) consecutive degree probabilities have ratio
lambda = P[deg = d - r - 1] / P[deg = d - r] = 1 + Theta(sqrt(log n / n)), and lambda varies with r only at relative order 1/n, so the weights
are geometric up to a correction of order m^2 / n. By (a) the single-critical signed tail is O((log n / n)^((v_0 - 2)/2)) relative to its
absolute value, plus the non-geometric correction O(kappa^2 / n); the computed rho (n^(-1.2) at v_0 = 5) is consistent with the
correction term dominating at these n. [Auditor, run 85: this reading is wrong, in the favourable direction. For ARBITRARY weights sum_r w_r A(m, r, s) = sum_{j=s}^{m} C(m, j) (Delta^(j-1) w)(1) (Delta the forward difference), so only differences of order >= v_0 - 2 of the degree law enter and there is no separate correction of order kappa^2 / n: sum_r P(r) A(m, r, s) = 0 for every polynomial P of degree < s - 1. With exact binomial weights and m = 8 fixed, E A / E|A| divided by (lambda - 1)^(v_0 - 2) is 0.20, 0.28, 0.32, 0.34 (v_0 = 5) and 0.0005, 0.015, 0.025, 0.031 (v_0 = 7) for n = 1e3, ..., 1e6: the order (lambda - 1)^(v_0 - 2) is the true one, the non-geometric part only changes the constant by a relative O(1 / log n). See 'Auditor revision (run 85)', item 2.] With k critical vertices in K (probability O((kappa I / n)^(k-1)) relative, heuristically) the
cancellation is O(|lambda - 1|^(v_0 - 2k)) by (b). Literature: (a) is a binomial-theorem identity; its use for planted vertex moments is
not in the literature found.

Bearing. Direct: for degree-threshold functions the signed tail C1282 reduces to (i) the deviation of the degree law from geometric
weights (order kappa^2 / n), and (ii) configurations with more than v_0 / 2 critical vertices in K. Both are quantitatively small in the
milestone-B regime; making (i) and (ii) rigorous gives C1284. The mechanism is algebraic (binomial theorem in the threshold), which
suggests looking for the same structure in general circuits: the dependence of a gate's value on a vertex through a count statistic.

## 147. Round 1287: thresholds of polynomial count statistics (Lemma GEO-Phi, R344); the triangle-count threshold

Lemma GEO-Phi (R344). Let Phi(U) = sum_T c_T [T inside U] be a polynomial count statistic on subsets U of K, with nonnegative integer
c_T and monomial vertex sets T of size <= t, and f_r(U) = [Phi(U) >= r]. For every lambda != 1,
    sum_{r >= 1} lambda^(r - 1) f_r(U) = (lambda^(Phi(U)) - 1)/(lambda - 1),
and every Moebius coefficient of the right side on a set S with |S| >= v_0 is O(|lambda - 1|^(ceil(v_0 / t) - 1)) (constants depending on
the c_T, the number of monomials and v_0). Hence for geometric threshold weights the weighted U-expansion tail is
O(|lambda - 1|^(ceil(v_0 / t) - 1)); at lambda = 1 (unweighted sum over r up to max Phi) it is exactly 0 once v_0 > t.
Proof. lambda^(Phi(U)) = prod_T (1 + (lambda^(c_T) - 1)[T inside U]); expanding, the coefficient of [S inside U] is
sum over families F of monomials with union S of prod_{T in F} (lambda^(c_T) - 1), and each factor is O(|lambda - 1|). A family with union S
has at least ceil(|S| / t) members. Subtracting 1 removes the empty family and dividing by lambda - 1 lowers the order by one. The
Moebius transform of [S inside U] is delta_S. At lambda = 1 the right side is Phi(U), a combination of monomials of size <= t. []
Lemma GEO (R343) (a) is the case Phi(U) = [x in U] c_x(U), where the monomials {x, a} share x and the exponent improves to v_0 - 2.
Computation (B) (experiments/s41/r1287_triangle_tail.py): random Phi on |K| = 8 with 12 monomials of size <= t, fitted exponent of
|Tail| between lambda - 1 = 1e-3 and 1e-4: t = 2: 1.004, 2.004, 2.009, 3.005 for v_0 = 4, 5, 6, 7 (predicted 1, 2, 2, 3); t = 3: 1.004,
1.007, 1.019, 2.006 (predicted 1, 1, 1, 2). The exponent ceil(v_0 / t) - 1 is attained.

Triangle-count threshold. For g = [#triangles >= theta], given (W, K) with g(W) = 0, f(U) = g(W + E(U)) = [Phi(U) >= r] with
r = theta - #tri(W) and Phi(U) = number of triangles whose missing pairs M all lie in E(K), counted when V(M) inside U (monomial size
t <= 3). The threshold r is distributed like theta minus the triangle count, whose law is locally smooth on the scale of its standard
deviation (order n^2 for G(n, 1/2)), so consecutive weights have ratio 1 + O(1/n^2) near theta, [Auditor, run 85: not supported by the cited theorems. A local limit theorem gives Pr[count = k] up to a relative error o(1), hence consecutive ratios 1 + o(1) only; and ratios 1 + O(eps) alone give a cancellation of first order in eps, not of order eps^(ceil(v_0/t) - 1) (weights 1 + eps (-1)^r: signed tail = eps times 2752 against absolute 2756 for m = 10, s = 6). What the mechanism needs is smallness of the finite differences of order >= ceil(v_0/t) - 1 of the threshold law. See 'Auditor revision (run 85)', item 3.] and by R344 the signed tail is
O(n^(-2 (ceil(v_0/3) - 1))) relative to the absolute tail, up to the non-geometric correction. Computation (A) (same script, n = 40,
kappa = 4, 3000 samples each, theta one above the median):
    v_0 = 4: N E[tail] = -10.92 (se 18.3), N E|tail| = 147.2;   v_0 = 5: 21.06 (se 44.8), 289.9;   v_0 = 6: -5.98 (se 36.1), 211.9.
In all three the signed tail is consistent with 0 while the absolute tail is 5 to 15 standard errors away from 0.

Bearing. Direct: the cancellation mechanism of items 70/71 is not special to degrees: any monotone function that is a threshold of a
polynomial count statistic with a locally smooth law (degree, subgraph counts) has a signed tail of order (local ratio - 1)^(ceil(v_0/t) - 1).
This is the class of 'sharp threshold of a smooth count' functions, which is exactly where F187 and F188 broke the repair-event bounds.
What remains for general circuits is a structural statement: express g(W + E(U)) on subsets of K as a threshold of a count statistic whose
threshold law (over W) is smooth, or reduce to such functions. Literature: (lambda^Phi - 1)/(lambda - 1) as a generating function of
thresholds is elementary; smoothness of subgraph-count laws is classical (local limit theorems for subgraph counts: Gilmer and Kopparty,
'A local central limit theorem for triangles in a random graph', 2016; Berkowitz 2018 for general subgraph counts).

## 148. Round 1288: compositions of smooth thresholds (Lemma COMP, R345); the order drops by one per threshold

Lemma COMP (R345). Let f_i(U) = [Phi_i(U) >= r_i], i = 1, ..., k, be thresholds of polynomial count statistics on subsets of K with
monomials of size <= t, and let h be any Boolean function of k variables (monotone or not), written as its multilinear polynomial
h(y) = sum_{J inside [k]} hhat_J prod_{i in J} y_i. For independent geometric weights w(r) = prod_i lambda_i^(r_i - 1) over threshold
ranges r_i in [1, R_i], with R_i >= max_U Phi_i(U) + 1,
    sum_r w(r) h(f_1, ..., f_k)(U) = sum_J hhat_J prod_{i not in J} G_i prod_{i in J} (lambda_i^(Phi_i(U)) - 1)/(lambda_i - 1),
G_i = sum_{r=1}^{R_i} lambda_i^(r - 1), and the Moebius coefficients of the J-term on sets of size >= v_0 are
O(max_i |lambda_i - 1|^(ceil(v_0 / t) - |J|)). Hence the weighted tail of h(f_1, ..., f_k) is O(max |lambda_i - 1|^(ceil(v_0 / t) - k)) times
the weight scale prod G_i, and it is exactly 0 at lambda = 1 when v_0 > k t.
Proof. Sum each threshold variable separately: sum_{r_i} lambda_i^(r_i - 1) f_i = (lambda_i^(Phi_i) - 1)/(lambda_i - 1) and
sum_{r_i} lambda_i^(r_i - 1) = G_i for i not in J. By Section 147, each factor (lambda_i^(Phi_i) - 1)/(lambda_i - 1) is a sum over nonempty
families F_i of monomials with coefficient O(|lambda_i - 1|^(|F_i| - 1)); the product over i in J is a sum over tuples (F_i) with union
of monomials S and coefficient O(eps^(sum |F_i| - |J|)), and sum |F_i| >= ceil(|S| / t). The Moebius transform of [S inside U] is
delta_S. At lambda = 1 the J-term is prod_{i in J} Phi_i(U), of Moebius degree <= |J| t <= k t. []
Computation (B) (experiments/s41/r1288_composition_tail.py): AND of two random count statistics with 10 monomials of size 2 each on
|K| = 8: fitted exponents 0.007, 1.003, 1.009, 2.004 for v_0 = 4, 5, 6, 7 (predicted ceil(v_0 / 2) - 2 = 0, 1, 1, 2). The loss of one order
per extra threshold is real.
Computation (A) (same script; n = 40, kappa = 4, 2500 samples each; d, theta one above the medians of max degree and triangle count):
    [maxdeg >= d] AND [#tri >= theta]: v_0 = 4: N E[tail] = -7.488 (se 12.9), N E|tail| = 97.97; v_0 = 5: -19.34 (se 18.4), 101.7.
    [maxdeg >= d] OR  [#tri >= theta]: v_0 = 4: -9.672 (se 12.9), 103.9;                    v_0 = 5: -19.66 (se 23.3), 155.7.
The signed tails are consistent with 0 (within 1.1 standard errors) while the absolute tails are about 100 to 156 / N.

Obstruction for general circuits (recorded, not an F-entry yet). The order ceil(v_0 / t) - k is useful only for k < v_0 / t: a circuit that
combines k smooth thresholds keeps the cancellation only when v_0 grows linearly in k. Polynomial-size circuits have polynomially many
gates, and a gate that thresholds a count of other gates is not a count statistic of the input. Two ways forward: (i) depth: thresholds
of thresholds are again thresholds of a (non-polynomial) statistic whose law may still be smooth; (ii) correlation: the threshold laws of
different gates are strongly dependent (all functions of W), and independence of the weights is what costs one order per gate; a joint
local limit theorem may recover the order. Conjecture C1286 records (ii).

Bearing. Direct: the cancellation survives bounded Boolean combinations of smooth count thresholds, with one order lost per threshold;
it does not by itself survive polynomial-size composition. The open part of milestone B for general circuits is now the dependence of
the cancellation order on circuit size (C1286), a quantitative question rather than an unknown mechanism.

## 149. Round 1289: search for a counterexample to C1282; non-smooth outer thresholds still cancel (computation); the last-crossing principle

Goal: a polynomial-size monotone circuit with a large signed tail at kappa = Theta(log n). By R342-R345 the cancellation comes from
averaging the threshold r over W, so a counterexample needs a threshold law that is NOT locally smooth in the coordinate that K moves.

Candidate 1 (clique indicator at the critical density). Out of scope: at constant p' the k-clique indicator is nontrivial only for
k ~ 2 log_(1/p') n, where it has no polynomial-size monotone circuit (Razborov, Alon-Boppana); for constant k it is identically 1 with
high probability. Moreover for |K| >= k planting K already creates the clique, so this function is the planted-clique detector itself.

Candidate 2 (count of high-degree vertices). g = [#{v : deg v >= d} >= s] (sorting networks; polynomial size). The outer threshold
r = s - Z(W), Z(W) = number of vertices of degree >= d, has a Poisson-like law (consecutive ratio Theta(1), not 1 + o(1)), so the outer
threshold is non-smooth. Computation (experiments/s41/r1289_count_of_high_degrees.py; n = 100, kappa = 6, v_0 = 5, 30000 samples, d one
above the median of the s-th largest degree):
    s = 2 (d = 61): Pr[tail != 0] = 0.04263, N E[tail] = -60.22 (se 48.3), N E|tail| = 777;
    s = 4 (d = 59): Pr[tail != 0] = 0.05067, N E[tail] = 35.97 (se 60.5), N E|tail| = 1025.
Both signed tails are within 1.3 standard errors of 0; the absolute tails are 16 to 17 standard errors from 0. No counterexample.
Explanation (last-crossing principle). On {Z(W) = s - 1}, f(U) = OR_{x in U} [deg x + c_x(U) >= d], exactly the max-degree structure of
R342 / R343, with the smooth inner threshold d - deg(x); on {Z(W) = s - j} f is a threshold-j combination of inner degree thresholds
(R345, order lost per inner threshold, still smooth). The outer law only reweights these events; what averages out is the law of the
threshold that the vertices of K actually cross. So non-smoothness must sit in the last crossing.

Where a non-smooth last crossing could come from. (a) Symmetric (graph-property) g: every nontrivial monotone graph property has a
sharp threshold of width O(log(1/eps)/log n) (Friedgut-Kalai 1996), improved to O(1/log^(2-gamma) n) (Bourgain-Kalai); sharpness says
little about the local smoothness of the last crossing, so this is not a proof, but the natural candidates (degrees, subgraph counts,
their thresholds) have smooth last crossings by local limit theorems. (b) Non-symmetric g supported on few vertices: covered by R324
(repair mass small, no cancellation needed). (c) Arithmetic statistics (e.g. the number of edges modulo a structure made monotone by a
threshold) are where to look next; a lattice-supported last crossing (all increments of the statistic divisible by q >= 2) would make
the weights w_r vanish on every q-th r, and Lemma GEO with weights supported on a coset of qZ gives sum_r w_r A(m, r, s) at order
(lambda_q - 1)^0 only if the sum over a coset of A(m, ., s) is nonzero: computing it is the next test (C1287).
Literature: Friedgut and Kalai, Every monotone graph property has a sharp threshold, Proc. AMS 124 (1996) 2993-3002; Bourgain-Kalai
improvement to O(1/log^(2-gamma) n) (as cited in Goel-Rai-Krishnamachari, random geometric graphs).

Bearing. Direct: no counterexample to C1282 among the natural non-smooth candidates; the cancellation is governed by the last crossing
(C1287 states it). A counterexample, if it exists, needs a last crossing with lattice or other arithmetic structure.

## 150. Round 1290: lattice last crossings (Lemma LAT, R346): coset weights do not cancel, but exact lattices are removable

Lemma LAT (R346). (a) For q >= 2, r_0 in [1, q] and omega = e^(2 pi i / q),
    sum_{r = r_0 mod q} A(m, r, s) = (1/q) sum_{l=0}^{q-1} omega^(-l (r_0 - 1)) sum_{j >= s} C(m, j) (omega^l - 1)^(j - 1),
and the terms with l != 0 have |omega^l - 1| = 2 sin(pi l / q) >= 2 sin(pi / q), not small; so threshold weights
supported on a coset of qZ give signed tails of the order of max_r |A(m, r, s)|, with no cancellation. [Auditor, run 85: MINOR. An individual coset sum can vanish (m = 6, s = 6, q = 3, r_0 = 2: sum 0, in the author's own output); what holds in the range tested (m <= 14, q <= 5) is that the cosets never all vanish and the largest coset sum is between 0.43 and 2.39 times max |A|. The formula itself is correct.]
(b) If a count statistic satisfies Phi(G) = c mod q for EVERY graph G (a deterministic lattice), then Phi = q Psi + c with Psi integer-
valued, and [Phi(W + E(U)) >= theta] = [Psi(W + E(U)) >= ceil((theta - c)/q)] for all U. So a deterministic lattice changes nothing: the
relevant threshold law is that of Psi in its own unit, and Lemmas GEO / GEO-Phi apply to Psi (if Psi is a polynomial count statistic,
with possibly larger monomials).
Proof. (a) Roots-of-unity filter applied to Lemma GEO (a) at lambda = omega^l. (b) Immediate. []
Computation (experiments/s41/r1290_lattice.py): the filter formula matches the direct coset sums for m in {6, 8, 10}, s in {4, 6},
q in {2, 3}; max |coset sum| / max |A| ranges from 0.900 to 1.600 (for example m = 10, s = 6, q = 2: coset sums -1376, 1376 against
max |A| = 1001).
Consequence for C1287. A large signed tail needs the law of the last-crossing threshold to be non-smooth in the natural unit of the
statistic that K moves; by (b) this cannot come from a deterministic congruence. For G(n, p') with p' constant every graph has positive
probability, so the only remaining sources are (i) failure of a local limit theorem for the statistic (for subgraph counts excluded by
Gilmer-Kopparty and Berkowitz), or (ii) approximate lattices: a law concentrated near a coset, e.g. Phi = 2 E(W) + X with X a rare
event. In (ii) the threshold splits into a smooth threshold of E and the event X; if X is local (depends on few pairs) its repair
mass is small (R324), and if X is global it has its own last crossing. So no counterexample arises from arithmetic structure of
polynomial count statistics; a counterexample would need a statistic without a local limit theorem in its natural unit.

Bearing. Direct: the lattice route to a counterexample of C1282 is closed for exact lattices and reduced to local limit theorems; the
signed-tail program now rests on (1) local smoothness of last-crossing laws (C1287), and (2) the many-gate question (C1286).

## 151. Round 1291: an explicit approximate lattice cancels (computation); choice of direction for the rest of item 71

Approximate lattice (experiments/s41/r1291_approx_lattice.py). g = [2 E(W) + X(W) >= theta] with E the edge count, X = [maxdeg >= d']
(d' one above the 0.9-quantile of the maximum degree, so Pr[X] is about 0.1) and theta = 2 floor(N/2) + 1 odd (a monotone threshold
of a monotone integer combination; polynomial size). The law of 2E + X is concentrated near the even integers, with odd values coming
only from X = 1, so the threshold law in the unit of 2E + X is far from smooth. Monte Carlo (n = 100, kappa = 6, v_0 = 5, 12000 samples):
    2E + X: Pr[tail != 0] = 0.0865, N E[tail] = 250 (se 516), N E|tail| = 4877;
    E only ([2(E + e) >= theta + 1]): 0.0865, -118 (se 506), 4853;
    X only: 0.01033, 28.88 (se 33.1), 156.8.
All signed tails are within 0.9 standard errors of 0. Explanation by R345: with theta = 2t + 1, [Auditor, run 85: MINOR. R345 assumes independent weights for the k thresholds; here the two edge thresholds t + 1 - E and t - E are one variable, so R345 is not applicable as stated. The conclusion is right by a direct computation: with S = (lambda^Phi - 1)/(lambda - 1), sum_{r >= 1} lambda^(r-1) ([Phi >= r] OR ([Phi >= r - 1] AND X)) = S + X lambda^Phi, and both terms have Moebius coefficients of the orders of R344 / R345. Script mode dep.]
[2(E + e) + X >= theta] = [E + e >= t + 1] OR ([E + e >= t] AND X(U)), a Boolean combination of the edge threshold (smooth in the unit of E,
consecutive ratio 1 + O(1/n)) and the degree threshold behind X (smooth, R343). The approximate lattice in the unit of 2E + X is
invisible once g is written through its two smooth constituents. (The edge part has a large absolute tail at n = 100 because the edge
count near its median is crossed with probability about 1/sigma_E per pair; its relative standard error here is about 10%, so the
test is weak.)

Choice of direction (self-critique 3 of round 1290). kappa = O(1) planting: K ~ Bin(n, kappa/n) with kappa = O(1) plants a clique of
size Poisson(kappa) = O(1), which at constant p' is everywhere in G(n, p'); superposing many independent such plantings gives many small
disjoint cliques, not one clique of size Theta(log n), and no amplification from the former to the latter is known (planted-clique
hardness is not known to be preserved under such superpositions). So (H2') at kappa = O(1) (F188 (b)) does not serve milestone B, and the
remaining rounds 1292-1293 of item 71 go to C1286 (many gates) through the last-crossing principle: a monotone circuit has, for each
input (W, K), a set of gates whose value changes as U grows inside K; the cancellation of R342-R345 should be organized gate by gate
along the first gate that flips (the 'first crossing'), not by independent weights.

Bearing. Direct: approximate lattices built from smooth constituents cancel; the kappa = O(1) route is set aside with a reason; the
last two research rounds of item 71 target C1286.

## Auditor revision (2026-12-07, second AI audit, run 85: Sections 145 to 151, rounds 1285 to 1291)
Scope: Sections 145 to 151 (R342 CSV, R343 GEO, R344 GEO-Phi, R345 COMP, R346 LAT, the computations and heuristic applications,
the choice of direction of Section 151), read completely. Original text unchanged except for five bracketed annotations (Sections
146 (two), 147, 150, 151). Findings: no gap found in the five lemmas; one ERROR in data (two values of the table of Section 146);
two statements of the heuristic applications corrected (one in the favourable direction, one a missing hypothesis); two MINOR.
Script: audits/scripts/audit_r1285_r1291_signed_tail.py (6 s; modes csv, fd, geo, phi, comp, dep, lat, rho, osc). Details:
audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 85.
1. Section 146, Computation (A): ERROR in data. r1286 computes Pr[Bin(n - 1, 1/2) = d - r] as exp of a difference of lgamma values;
   at n = 1e6 these are of size 6e6, so the weights carry a relative error of about 1e-9, larger than the ratio rho being
   computed for v_0 = 7. Exact rational recomputation (weights from the exact ratios k / (n - k)), same model:
       n = 1e3: 1.401e-3, 1.287e-7;  n = 1e4: 1.184e-4, 5.347e-8;  n = 1e5: 7.165e-6, 5.946e-10;  n = 1e6: 3.744e-7, 4.376e-12.
   The two v_0 = 7 entries at n = 1e5 and 1e6 (6.357e-10, 8.266e-11) are numerical noise (the second by a factor 19). The value
   quoted in the registry row of R343 (3.74e-7, v_0 = 5) is confirmed. Lemma GEO does not depend on the table.
2. Auditor identity (supersedes the 'non-geometric correction' of Section 146 and of C1284, refined). For arbitrary weights w_1..w_m,
       sum_{r=1}^{m} w_r A(m, r, s) = sum_{j=s}^{m} C(m, j) (Delta^(j-1) w)(1),   (Delta w)(r) = w_(r+1) - w_r.
   Proof: the inner sum of the definition of A is sum_{r=1}^{j} (-1)^(j-r) C(j - 1, r - 1) w_r = (Delta^(j-1) w)(1). []
   Lemma CSV (b) is w = 1, Lemma GEO (a) is w_r = lambda^(r-1), Lemma LAT (a) is w = indicator of a coset. Consequences:
   (i) sum_r C(r - 1, a) A(m, r, s) = C(m, a + 1) [a + 1 >= s]; in particular every polynomial weight of degree < s - 1 = v_0 - 2 is
   annihilated; (ii) the single-critical signed tail is a combination of the differences of order v_0 - 2, ..., m - 1 of the
   threshold law, and nothing else. For a law that is geometric up to a factor exp(O(r^2 / n)) (binomial near the top) the
   differences of order j - 1 are of order (lambda - 1)^(j-1) (Hermite corrections of relative order 1 / log n), so there is no
   separate term of order kappa^2 / n. Numerically (exact, m = 8): E A / E|A| / (lambda - 1)^(v_0 - 2) = 0.20, 0.28, 0.32, 0.34
   (v_0 = 5) and 0.00045, 0.015, 0.025, 0.031 (v_0 = 7) at n = 1e3, 1e4, 1e5, 1e6. The observed n^(-1.2) at v_0 = 5 is
   (log n / n)^(3/2) with a constant that still grows with kappa = ln n, not a kappa^2 / n term (which would be 1.9e-4 at
   n = 1e6 against 3.7e-7 observed). Part (i) of C1284 (refined) should read: differences of order >= v_0 - 2 of the conditional
   degree law are of relative order O((log n / n)^((v_0 - 2)/2)); this is a statement about a binomial law and looks provable.
3. Sections 147, 149, 150 (applications of R344 to R346; C1287, C1288): missing hypothesis. 'Locally smooth law', 'consecutive
   ratios 1 + o(1)' (C1288) and the cited local limit theorems give ratios 1 + o(1) and no more. By item 2 (and its analogue for
   Phi: sum_r w_r [Phi >= r] = F(Phi), F(c) = sum_{r <= c} w_r, whose Moebius coefficients are mixed differences of F), what the
   cancellation of order eps^(ceil(v_0/t) - 1) needs is that the differences of the threshold law of order ceil(v_0/t) - 1 and
   higher are small. Ratios 1 + O(eps) alone give only first order: for w_r = 1 + eps (-1)^r, m = 10, s = 6, the signed tail is
   2752 eps against an absolute tail 2756 (geometric weights with the same ratios: 6.8e-7 at eps = 0.01). So (a) the sentence of
   Section 147 'ratio 1 + O(1/n^2) ..., by R344 the signed tail is O(n^(-2(ceil(v_0/3) - 1)))' does not follow from Gilmer-Kopparty;
   it needs a local limit theorem with control of higher differences (an Edgeworth-type statement), which the auditor does not
   know for triangle counts; (b) C1288 as worded would give a first-order cancellation only; whether first order suffices for
   C1282 is not examined in the file. The lemmas R344 to R346 are unaffected (they are identities for exactly geometric weights).
   Literature remark (from the auditor's memory, not checked online in this run): the local limit theorem for general connected
   subgraph counts is due to Sah and Sawhney (2020); Berkowitz (2018) treats cliques.
4. MINOR. (i) Section 150, Lemma LAT (a): single coset sums can vanish (m = 6, s = 6, q = 3, r_0 = 2); never all of them for
   m <= 14, q <= 5; ratio max|coset| / max|A| between 0.43 and 2.39 on that range (the file's 0.90 to 1.60 is for its 12 cases).
   (ii) Section 151: R345 is not applicable as stated to the two linked edge thresholds; direct identity
   sum_{r >= 1} lambda^(r-1) ([Phi >= r] OR ([Phi >= r - 1] AND X)) = S + X lambda^Phi, S = (lambda^Phi - 1)/(lambda - 1); orders as claimed
   (240 exact polynomial cases). (iii) Lemma CSV (b), (c) need s >= 2, i.e. v_0 >= 3, as stated; for v_0 = 2, sum_r A(m, r, 1) = m.
   (iv) The archived r1287 runs 4000 samples by default; the numbers of Section 147 are those of 'r1287_triangle_tail.py 40 3000'
   (reproduced). With 4000 samples the v_0 = 6 signed tail is -59 (se 41). All Monte Carlo tests of Sections 147 to 151 have
   standard errors of 10 to 20 percent of the absolute tail: they exclude a signed tail above about one third of the absolute
   tail and say nothing about the orders of magnitude predicted.
5. No gap found. R342 (a): product structure and the threshold coefficients (-1)^(|V| - r) C(|V| - 1, r - 1) rederived; brute
   force for |K| <= 7 (378 tails, every coefficient). (b), (c): rederived. R343 (a), (b), (c): rederived; (b) tested as an exact
   polynomial identity in eps (lambda_x = 1 + c_x eps) for k = 1, 2, 3 critical vertices with overlapping sets, |K| <= 6: 504
   cases, valuation >= v_0 - 2k always, attained in 404; (c) 171 cases. R344: 240 cases (t = 1, 2, 3, integer c_T in {1, 2}),
   valuation >= ceil(v_0/t) - 1, attained in 163, constant term 0 for v_0 > t. R345: 180 cases with arbitrary (also non-monotone)
   h of k = 2, 3 thresholds; valuation >= ceil(v_0/t) - k; zero at lambda = 1 for v_0 > kt. R346 (a): formula matches direct sums
   for m <= 14, q <= 5; (b) immediate. The hypothesis R_i >= max Phi_i + 1 of R345 can be R_i >= max Phi_i. In R343 (b) and R345
   the bound O(max |lambda - 1|^e) uses |lambda_x - 1| <= 1.
Verdict: R342, R343, R344, R345, R346: second AI audit: no gap found (lemmas as stated). Table of Section 146: two values wrong.
The heuristic applications (Sections 145 to 151) are not proofs, as the author says; item 3 states a hypothesis they need.
Not PROVEN: this is an AI audit of the same family as the author.

## 152. Round 1292: only active gates cost an order (Lemma ACT, R347); many degree gates (computation)

Definitions. Fix (W, K) and a monotone circuit whose gates compute f_1, ..., f_k as functions of the input graph. Gate i is ACTIVE at
(W, K) if U -> f_i(W + E(U)) is not constant on subsets U of K; the active set is A(W, K). The first-crossing order lists the active
gates by the minimal size of a U inside K at which they flip (ties broken by a fixed order).

Lemma ACT (R347). (a) For g = h(f_1, ..., f_k) (h Boolean), U -> g(W + E(U)) on subsets of K equals h_A((f_i)_{i in A}) with h_A obtained
from h by fixing the inactive f_i at their (constant) values; in particular the U-expansion tail depends only on the active gates.
(b) If the active gates are count thresholds f_i = [Phi_i >= r_i] with monomials of size <= t and the threshold weights given the
inactive values are geometric with ratios lambda_i, the weighted tail on {A(W, K) = A} is O(max_{i in A} |lambda_i - 1|^(ceil(v_0/t) - |A|))
(Lemma COMP applied to h_A). So the order is lost per ACTIVE gate, not per gate. (c) Consequently
    |E[tail]| <= sum_j Pr[|A(W, K)| = j] O(eps^(ceil(v_0/t) - j)) + (non-geometric corrections),
and for gates each of which is active only if one of its own vertices lies in K and its threshold is within reach (vertex-local gates,
e.g. degree thresholds), Pr[|A| >= j] <= C(k, j) (rho kappa / n)^j, rho = max_i Pr[gate i within reach].
Proof. (a) Inactive gates are constant on the lattice of subsets of K. (b) R345 for h_A with |A| thresholds. (c) Sum over A; for (c)'s
bound, activity of j distinct vertex-local gates needs j vertices of K among their own vertices. []
[Auditor, run 86: ERROR in the last display of (c), repaired for degree gates. Pr[|A| >= j] <= C(k, j) (rho kappa / n)^j is not an inequality: the proof gives the factor (kappa / n)^j only if the gates have pairwise distinct own vertices, and it gives no factor rho^j (the reach events are not independent, and they depend on K). Exact values in the model of the computation below (n = 100, kappa = 6, d = 50): Pr[one gate active] = 0.013526, Pr[two gates at distinct vertices both active] = 2.6413e-4 = 1.44 x the square; for k = 5 this gives Pr[|A| >= 2] about 0.0026 (measured below: 0.0025) against C(5, 2) x 0.013526^2 = 0.0018. For two gates at the SAME vertex (levels d and d + 1) the joint probability is 0.0095 = 52 x the square. What does hold: E|A| <= k max_i Pr[gate i active], and auditor Lemma ACT' in the run 86 revision at the end of the file (degree thresholds at pairwise distinct vertices: Pr[j given gates all active] <= (2 kappa (kappa + j) m* / n)^j, m* = max_k Pr[Bin(n - j, p') = k] = O(n^(-1/2))). For general 'vertex-local' gates a joint anti-concentration statement is needed and is not proved. Parts (a), (b): no gap found.]
Computation (experiments/s41/r1292_many_gates.py; n = 100, kappa = 6, v_0 = 5, 20000 samples each; g = [#{i <= k : deg(i) >= d} >= ceil(k/2)]
with d the median degree, vertices 1..k fixed):
    k = 5:  Pr[|A| >= 1] = 0.06505, Pr[|A| >= 2] = 0.0025; N E[tail] = 4.702 (se 63.6), N E|tail| = 463.1;
    k = 10: 0.1226, 0.01105; 131.7 (se 65.2), 570.2;
    k = 20: 0.2366, 0.0382; -47.52 (se 90.9), 881.6;
    k = 40: 0.379, 0.1172; -78.46 (se 98.2), 1225.
The absolute tail grows with k (more active gates), the signed tail stays within 2.1 standard errors of 0 in all four cases (k = 10 is the
largest deviation, 2.0 se). The number of active gates, not k, is what matters, as (a)-(c) say.

Obstruction that remains. (c) controls E[tail] when the expected number of active gates is O(1), i.e. k rho kappa / n = O(1) for vertex-
local gates. A polynomial-size circuit can have k >> n gates that each depend on many vertices (e.g. thresholds of counts of large
subgraphs); then many gates can be active at once, and R345's loss of one order per active gate is fatal. What is needed is the joint
smoothness of C1286 restricted to the active gates: the thresholds of simultaneously active gates are correlated (they are crossed by the
same pairs inside K), and the conjecture is that the order lost is per independent statistic, not per gate. A test: OR of many thresholds
of the SAME statistic at different levels is a single threshold (no loss), so the loss must be measured by the rank of the statistics
involved; formalizing this is the task for round 1293.
Literature: no statement of an 'active gate' reduction for vertex-moment expansions was found in a search; it is elementary.

Bearing. Direct: the many-gate obstruction of R345 is reduced to the number of simultaneously active gates; for circuits with O(n)
vertex-local gates it disappears in expectation. The remaining case is many simultaneously active global gates (C1286, restricted).

## 153. Round 1293: the loss is per independent statistic, not per gate (Lemma ONE, R348; computation for d = 2)

Lemma ONE (R348; thresholds of one statistic). Let Phi be a polynomial count statistic on subsets of K (monomials of size <= t), and let
k gates be thresholds of the same statistic at levels shifted by a common W-dependent amount: f_i(U) = [Phi(U) + psi >= theta_i]. For any
Boolean h, h(f_1, ..., f_k) = F(Phi(U) + psi) with F(x) = h([x >= theta_1], ..., [x >= theta_k]) = sum_j beta_j [x >= c_j] (a finite
combination of at most k + 1 thresholds, sum_j |beta_j| <= 2k). For geometric weights lambda^psi on a window of shifts that contains
all c_j - Phi(U) with margin, the weighted function is sum_j beta_j lambda^(c_j) (lambda^(-Phi(U)) - lambda^(-M))/(1 - lambda^(-1)) up to the
fixed window end M, so its U-expansion tail is O(sum_j |beta_j| |lambda - 1|^(ceil(v_0/t) - 1)): no loss in k.
Proof. F is piecewise constant with jumps at the c_j; write it as the stated combination. Each term is a single threshold of Phi with a
shifted level; summing lambda^psi over the window gives the single-threshold generating function of Lemma GEO-Phi (R344), with the
window end contributing a U-independent constant; the Moebius coefficients of lambda^(-Phi(U)) on sets of size >= v_0 are
O(|lambda - 1|^(ceil(v_0/t))) and the division by 1 - lambda^(-1) costs one order. []
[Auditor, run 86: MINOR, misprint in the displayed generating function. For the window psi in [m_0, M] (m_0 <= c_j - Phi(U) <= M), sum_psi lambda^psi [Phi(U) + psi >= c_j] = (lambda^(M+1) - lambda^(c_j - Phi(U))) / (lambda - 1): the coefficient of lambda^(-Phi(U)) is - lambda^(c_j) / (lambda - 1) and the constant is lambda^(M+1) / (lambda - 1), not as displayed (Phi = 1, c = 6, M = 12, lambda = 7/5, window from 0: direct sum 184.98, displayed formula 18.36). The function is still affine in lambda^(-Phi(U)), which is all the proof uses. Also F(x) = F(-infinity) + sum_j beta_j [x >= c_j] with at most k jumps and beta_j in {-1, 1}, so sum_j |beta_j| <= k; the constant has zero tail. Lemma ONE: no gap found (180 exact polynomial cases, k up to 6).]

Computation (experiments/s41/r1293_rank_loss.py; |K| = 7, base statistics with 5 random monomials of size 2 each (t = 2), gates
[a_i . (Psi(U) + psi) >= theta_i] with a_i in {1, 2}^d, h = [at least ceil(k/2) of k gates], weights prod lambda^(psi_l) on [-B, B]^d,
exact rational arithmetic, fitted exponent of |Tail_{v_0}| between lambda - 1 = 1/1000 and 1/10000; 'nan' means the tail is exactly 0):
    d = 1 (B = 12): k = 2: 1.998 (v_0 = 5), nan (v_0 = 7); k = 4: 1.999, 2.999; k = 6: 1.999, nan. Predicted ceil(v_0/2) - 1 = 2, 3.
    d = 2 (B = 8):  k = 2: 0.045, 1.995; k = 4: -0.002, nan; k = 6: 1.000, nan.
    d = 2 (B = 20, new random instances): k = 2: 0.011, nan; k = 4: 1.005, 1.003; k = 6: 1.005, nan.
Reading. For d = 1 the exponent is ceil(v_0/2) - 1 for every k up to 6, as Lemma ONE says. For d = 2 the exponent is ceil(v_0/2) - 2 or
ceil(v_0/2) - 3 (loss d or d + 1), and it does not decrease with k (k = 6 never worse than k = 2), whereas Lemma COMP's bound
ceil(v_0/2) - k would be -3 at k = 6. The extra order for d = 2 appears with and without enlarging the window, so it is not only a
window artifact; a plausible source is the corners where both base statistics sit at their window ends.

Conjecture C1289 (replaces C1286 restricted). For gates that are thresholds of integer combinations of d base count statistics
(monomials of size <= t), with locally geometric joint weights, the weighted tail of any Boolean combination of the gates is
O(eps^(ceil(v_0/t) - d - 1)), independent of the number of gates. With Lemma ACT (R347) the relevant d is the rank of the base statistics
that are active at (W, K).

Bearing. Direct: the many-gate obstruction of R345 is an artifact of counting gates; the loss is governed by the number of independent
active statistics. For a polynomial-size circuit the question becomes how many independent count statistics can be simultaneously
active at a random (W, K); in the milestone-B regime the active statistics are those with a threshold within reach of the pairs inside
K, whose number is controlled by Lemma ACT's activity bound.

## 154. Round 1294 (item 71, last round): the exact finite-difference identity (Lemma DIFF, R349); the d + 1 loss is a window artifact; pequalnp recheck; closing summary of item 71

Lemma DIFF (R349). For all m >= 1, s >= 2 and every weight sequence w_1, ..., w_m,
    sum_{r=1}^{m} w_r A(m, r, s) = sum_{j = s-1}^{m-1} (Delta^j w)_1 C(m, j + 1),
where (Delta w)_r = w_(r+1) - w_r. In particular |sum_r w_r A(m, r, s)| <= sum_{j >= s-1} C(m, j+1) max |Delta^j w|.
Proof. Newton's forward formula w_r = sum_j C(r - 1, j) (Delta^j w)_1. By Lemma GEO (a), sum_r lambda^(r-1) A(m, r, s) =
sum_{i >= s} C(m, i) (lambda - 1)^(i-1); taking (1/j!) d^j/d lambda^j at lambda = 1 gives sum_r C(r - 1, j) A(m, r, s) = C(m, j + 1) if
j + 1 >= s and 0 otherwise. []
Consequences. (a) Lemma GEO (a) is the case w_r = lambda^(r-1) ((Delta^j w)_1 = (lambda - 1)^j). (b) For polynomial-times-geometric weights
w_r = r^D lambda^(r-1) the leading difference is of order (lambda - 1)^(s-1-D): D orders are lost (computation (A): fitted exponents 3.000,
2.001, 1.002 for D = 0, 1, 2 at m = 10, s = 4, and 5.000, 4.001, 3.002 at m = 12, s = 6). (c) But the loss is only apparent for weights
that are smooth on a scale sigma: if |Delta^j w| <= C_j sigma^(-j) max w for j <= m - 1 (as for a locally Gaussian or binomial law of
standard deviation sigma, where the polynomial prefactor's slope is itself O(1/sigma)), then the weighted single-critical tail is
O(sigma^(-(s-1))) max w, with no loss.
The corner term (C1289, d = 2). One gate on d = 2 base statistics, [Psi_1 + Psi_2 + psi_1 + psi_2 >= theta], is a threshold of the single
statistic Phi = Psi_1 + Psi_2 whose weight is the pushforward W(z) = sum_{psi_1 + psi_2 = z} lambda^(psi_1) mu^(psi_2) of the box weights.
On a box [-B, B]^2 the line psi_1 + psi_2 = z has 2B + 1 - |z| points, so W is (linear) x (geometric): by (b) one order is lost at
fixed B (computation (B), exact rationals, B = 20: fitted exponents 1.008 and 2.004 at v_0 = 5, 7 with theta in the middle, against
ceil(v_0/2) - 1 = 2, 3), and near the window edge (theta = -2B + 3) two further orders are lost (exponents -0.023, -0.024): the window's
hard cut-off acts as a non-smooth weight. In both cases the relative slope of the prefactor is of order 1/B, which in a real joint law
[Auditor, run 86: MINOR. At the far corner the fitted exponent is 0 for both v_0 (no cancellation at all): that is one order below the middle value for v_0 = 5 and two for v_0 = 7, not 'two further orders' in both cases. The other corner (theta = 2B - 3, also printed by r1294_corner.py) behaves like the middle (1.016, 2.014). Also W(z) is (linear) x (geometric) only for lambda = mu.]
is comparable to lambda - 1 (both are 1/sigma), so by (c) the lost orders are paid back. Hence the 'd or d + 1' losses of Section 153
are window artifacts of fixed-B boxes with lambda -> 1, and the correct smoothness hypothesis is finite-difference smoothness of the
pushforward weight of each active gate statistic.
Conjecture C1290 (replaces C1289). For every active gate of a polynomial-size monotone circuit at a random (W, K) in the milestone-B
regime, the law over W of the distance to its threshold, in the gate statistic's natural unit, satisfies |Delta^j w| <= C_j sigma^(-j) max w
for j < v_0 with sigma -> infinity; with R347-R349 this gives C1282 for circuits whose gates are thresholds of polynomial count
statistics. Computation (C): Lemma DIFF checked in exact integer arithmetic on 200 random instances (m <= 12, 2 <= s <= 8).
Literature: Newton's forward-difference formula and its use for alternating binomial sums are classical (e.g. Graham-Knuth-Patashnik,
Concrete Mathematics, Section 5.3). Its use as a smoothness criterion for planted vertex-moment tails is new as far as searched.

pequalnp recheck (round 1294): FETCH_HEAD 4db4bf9, unchanged since round 1254; no new material.

Closing summary of item 71 (rounds 1285-1294). Results: R342 (Lemma CSV: single critical vertex, alternating tail summing to 0), R343
(Lemma GEO: geometric weights, k critical vertices), R344 (Lemma GEO-Phi: thresholds of polynomial count statistics), R345 (Lemma COMP:
Boolean combinations, one order per threshold under independent weights), R346 (Lemma LAT: coset weights do not cancel; exact lattices
removable), R347 (Lemma ACT: only active gates cost), R348 (Lemma ONE: one statistic, no loss in k), R349 (Lemma DIFF: exact
finite-difference identity; losses from polynomial prefactors are paid back by smoothness). Computations r1285-r1294 (max degree,
triangles, compositions, count of high degrees, approximate lattice, many gates, rank loss, corner term). Corrected or set aside: C1283
(support claim false), F189 (kappa = O(1) planting), C1286 and C1289 (replaced by C1290). Open: C1284 (non-geometric correction and many
critical vertices for degrees; now covered in form by R349 (c)), C1285 (structural reduction of general gates to count statistics),
C1287 / C1288 (last-crossing smoothness), C1290. Status of the route: milestone B <= (H1) + C1282 + R295 + R337, and C1282 <= R347-R349 +
C1290 for circuits of count-threshold gates; general monotone gates need C1285. Item 72 opened.
Bearing: direct. Item 71 found the cancellation mechanism behind the signed tail (finite differences of the threshold law) and reduced
the general-circuit question to (i) expressing general monotone gates through count statistics (C1285) and (ii) finite-difference
smoothness of their threshold laws (C1290).

## 155. Round 1295: count statistics for general gates; the threshold law decides the cancellation (computation); the local/global dichotomy (C1291)

Definition (count representation of a gate at (W, K)). For fixed (W, K) the monotone set function F(U) = g(W + E(U)) on subsets of K can
always be written as F(U) = [Phi_{W}(U) >= r(W)] with Phi_W(U) = sum_T c_T(W) [T inside U], c_T(W) >= 0 integers. Two extreme
representations exist: (D) the DNF form, Phi_W(U) = number of minimal sets of F inside U and r(W) = 1 (the threshold is deterministic);
(C) the count form for count-threshold gates, Phi a W-independent statistic of the added pairs and r(W) = theta - Phi(W) random with a law
inherited from W. Lemmas CSV-DIFF (R342-R349) give cancellation exactly when the threshold r(W) is random with a smooth law; in form (D)
there is nothing to average, and the U-expansion tail is small only if the repair mass is small (auditor ENC, R338). The distance
d_g(W) = min number of pairs to add to W to make g true is representation-free and equals r(W) in form (C).
[Auditor, run 86: MINOR. d_g(W) = r(W) in form (C) only when Phi is the edge count (each added pair raises Phi by exactly 1), as in the computation below; for a triangle or K4 count the distance in pairs and theta - Phi(W) differ, and the relevant smoothness (C1290) is that of theta - Phi(W), not of d_g.]

Computation (experiments/s41/r1295_local_dnf.py; n = 12, p' = 1/2, K a uniform 6-subset, 20000 samples):
    local DNF (44 random 4-clique terms): law of d_g at 1, 2, 3 = 0.52, 0.0544, 0.0004 (non-smooth, ratio about 0.1 per step);
        v_0 = 4: E[tail] = -0.189 (se 0.005), E|tail| = 0.3548, |E tail| / E|tail| = 0.532; v_0 = 5: -0.2545 (se 0.0048), 0.3286, 0.774;
    edge-count threshold: law of d_g at 1..5 = 0.0958, 0.0942, 0.087, 0.0748, 0.0604 (smooth, ratio about 0.9 to 0.98 per step);
        v_0 = 4: -0.2384 (se 0.028), 1.887, 0.126; v_0 = 5: -0.09705 (se 0.029), 2.027, 0.0479.
The function with the smooth distance law cancels by a factor 8 to 20; the one with the non-smooth law cancels only by a factor 1.3
to 1.9, and its signed tail is 38 to 53 standard errors from 0. (Here K covers half the vertices, so the DNF is not small relative to
K; in the milestone-B regime a DNF of bounded support has repair mass n^(-v_0 + o(1)) by ENC, which is why it needs no cancellation.)

Conjecture C1291 (local/global dichotomy; refines C1285). For every polynomial-size monotone circuit g and a random (W, K) in the
milestone-B regime, F(U) = g(W + E(U)) splits as F = F_loc OR F_glob (up to an event within the allowance), where F_loc has small repair
mass (an encoding bound as in ENC applies) and F_glob = [Phi(U) >= r(W)] has a threshold law with finite differences
|Delta^j w| <= C_j sigma^(-j) max w (C1290). Literature context: Friedgut's sharp-threshold theorem ('Sharp thresholds of graph properties,
and the k-sat problem', JAMS 1999) shows that a monotone graph property with a coarse threshold is approximated by a local property
(containing a small subgraph); C1291 asks for a quantitative, per-(W, K) version at constant density, where the 'local' alternative is
measured by repair mass inside K and the 'global' alternative by smoothness of the distance law. Neither direction is implied by Friedgut's
theorem as stated (it concerns thresholds in p, not the vertex-moment layers).

Bearing. Direct: the general-circuit part of milestone B is reformulated as a dichotomy whose two halves are already handled by existing
tools (ENC / R338 for the local half, R342-R349 for the global half); what is missing is the splitting itself.

## 156. Round 1296: splitting a local OR a global part (Lemma SPLIT, R350); computation in the regime |K| << n

Lemma SPLIT (R350). Fix (W, K) and monotone set functions F_loc, F_glob on subsets of K, F = F_loc OR F_glob. Then
    Tail_{v_0}(F) = [F_loc(empty) = 0] Tail_{v_0}(F_glob) + R,
where R = 0 unless F_loc is non-constant on subsets of K (i.e. g_loc(W) = 0 and some repair of g_loc lies inside K), and always
|R| <= 2^(v_0 + 1) C(|K|, v_0).
Proof. If F_loc(empty) = 1 then F_loc = 1 (monotone), F = 1 and Tail(F) = 0. If F_loc is identically 0 then F = F_glob. Otherwise F_loc is
non-constant; R = Tail(F) - Tail(F_glob) and |Tail(h)| <= 2^(v_0) C(|K|, v_0) for every Boolean h on subsets of K (truncated Moebius
formula, auditor ULR (b)). []
Consequence. E[Tail(F)] = E[[g_loc(W) = 0] Tail(F_glob)] + E[R], where |E[R]| <= 2^(v_0 + 1) E[C(|K|, v_0) 1{g_loc(W) = 0, a repair of g_loc
inside K}], a local repair-mass quantity (ENC / R338 type), and the first term is the signed tail of the global part under the law of W
conditioned on the local event {g_loc = 0}; its cancellation needs the threshold law of the global statistic to stay smooth under this
conditioning (for a local event of probability bounded below, conditioning changes a global count's local law only at relative order
O(1/sigma) per unit, which Lemma DIFF absorbs).
Computation (experiments/s41/r1296_split.py; n = 100, kappa = 6, v_0 = 5, 20000 samples; F_loc a DNF of 40 four-clique terms on random
4-sets of [n] (Pr[g_loc] about 1/2), F_glob = [edge count >= N/2 + 1]; tails in units 1/N):
    OR: N E[tail] = -120.3 (se 251), N E|tail| = 1881;   glob: 190.1 (se 436), 4518;   loc: -0.2475 (se 0.247), 0.2475;
    AND: 310.1 (se 353), 2639;   [g_loc = 0] x glob: -119.8 (se 256), 1901;   remainder R: -0.495 (se 8.57), N E|R| = 20.79.
Pr[g_loc(W) = 0 and a repair of g_loc inside K] = 0.00865; R was nonzero only when the local part was non-constant (no violation in
20000 samples). The naive inclusion-exclusion (OR = loc + glob - AND) is useless here because AND = glob on {g_loc = 1}; Lemma SPLIT
removes that event first, and the remainder is 90 times smaller than the global part in absolute value.
Literature: Hatami (Annals 2012) shows that Boolean functions with small total influence are approximated by pseudo-juntas, improving
Bourgain's appendix to Friedgut 1999; this is the structural fact behind 'local' parts. It concerns approximation in L1, not the
per-(W, K) splitting needed here, and does not address functions of large influence (the global parts).

Bearing. Direct: C1291 reduces to (i) the existence of the splitting F = F_loc OR F_glob for each gate (now the only structural gap) and
(ii) two estimates already of known type (ENC-type repair mass for R, Lemma DIFF under conditioning for the global term).

## 157. Round 1297: local patterns for any Boolean combination (Lemma LOCPAT, R351); the K4-count threshold (computation)

Lemma LOCPAT (R351; generalizes R350 to AND and to any combination). Fix (W, K). Let F = H(L_1, ..., L_a, G_1, ..., G_b) with H any Boolean
function, L_i ('local parts') and G_j ('global parts') monotone set functions on subsets of K. Let Const = {every L_i is constant on
subsets of K} and, on Const, l = (L_i(empty))_i its value vector ('local pattern'). Then
    Tail_{v_0}(F) = sum_{l in {0,1}^a} [Const, L(empty) = l] Tail_{v_0}(H_l(G_1, ..., G_b)) + R,   H_l = H(l, .),
with R = 0 on Const and |R| <= 2^(v_0) C(|K|, v_0) always; and Const fails only if some L_i has L_i(empty) = 0 and a repair inside K
(monotone set functions are constant iff F(empty) = F(K)).
Proof. On Const, F = H_l(G) identically on subsets of K. Off Const, bound both sides by the truncated Moebius bound (and put R = Tail(F)
there, the sum being 0 off Const). []
Special cases. (i) OR (R350): H_1 = 1 (tail 0), H_0 = G. (ii) AND: H_0 = 0 (tail 0), H_1 = G, so Tail(L AND G) = [L = 1 on K] Tail(G) + R.
(iii) Induction on a monotone formula with local and global leaves is not needed: the lemma applies to the whole formula at once, and the
global combination H_l(G) is handled by R345 / R347 / R348 / R349. Consequence:
    |E[Tail(F)] - sum_l E[[Const, L(empty) = l] Tail(H_l(G))]| <= 2^(v_0) E[C(|K|, v_0) 1{some local part has a repair inside K and is 0 at W}].
The remainder is a union over local parts; with a local parts the union bound costs a factor a, which is the remaining issue for
polynomially many local gates (each local gate's repair-inside-K probability must be summed).

Computation (experiments/s41/r1297_k4_threshold.py; global count of local structures): g = [#K4(W) >= theta], n = 40, p' = 1/2,
kappa = 4, theta one above the median K4 count (1405), 2500 samples; f(U) = [Phi(U) >= theta - #K4(W)] with Phi the number of 4-sets
completed by E(U) (monomials of size <= 4):
    v_0 = 5: Pr[tail != 0] = 0.086, N E[tail] = 147.9 (se 135), N E|tail| = 361.3;
    v_0 = 6: Pr[tail != 0] = 0.0572, N E[tail] = -264.6 (se 250), N E|tail| = 480.5.
Both signed tails are within 1.1 standard errors of 0, but the absolute tails are only about 2.7 and 1.9 standard errors from 0, so this
test is weak: it does not refute C1290 for the K4 count and does not confirm it either (R344 predicts order ceil(v_0/4) - 1 = 1 at
fixed scale, and the local ratio of the K4-count law is 1 + O(1/sigma) with sigma of order n^3).

Bearing. Direct: every Boolean combination of local and global parts reduces to conditioned global tails over local patterns plus a
remainder controlled by local repairs inside K. The open parts of C1291 are now: (1) existence of a local/global decomposition of each
gate; (2) the union over polynomially many local parts in the remainder; (3) C1290 for global counts of local structures.

## 158. Round 1298: the remainder over many local parts (Lemma REM, R352); influence as the local/global criterion (C1292)

Setting. In Lemma LOCPAT (R351) the remainder R is nonzero only if some local part L_i is non-constant on subsets of K, i.e.
L_i(W) = 0 and L_i(W + E(K)) = 1. Bounding the union over i one gate at a time costs a factor a (number of local parts); the encoding
argument removes this when the local parts are combined into one function.

Lemma REM (R352). Let NC = {some L_i is non-constant on subsets of K}. Assume every minimal repair of
every L_i (as a function of the added vertex set) has fewer than j_0 vertices (bounded-support local parts). Then
    Pr[NC] <= sum_i sum_{u=2}^{j_0 - 1} (1 - p') (1 + 1/p')^(C(u,2) - 1) kappa^u I(L_i) / (n^2 (u - 2)!),
and E|R| <= 2^(v_0) E[C(|K|, v_0) 1_NC] <= C(v_0, j_0, p') max(1, kappa)^(v_0 + j_0) (sum_i I(L_i)) / n^2.
Proof. If L_i is non-constant there is a minimal repair U inside K of L_i at W; by assumption |U| < j_0. Lemma RMI (R340) bounds the
expected number of repairs of size u inside K by (1 - p')(1 + 1/p')^(C(u,2)-1) kappa^u I(L_i) / (n^2 (u - 2)!). Sum over u < j_0 and i.
For the second bound, conditionally on U inside K, E[C(|K|, v_0) | U inside K] <= C(v_0) (1 + kappa)^(v_0) (|K| - |U| is Bin(n - |U|, a)). []
Comparison with the allowance. R is admissible (|E R| <= tau (1 + Delta I(g)) / (C N)) as soon as
    sum_i I(L_i) <= c(v_0, j_0, p') tau (1 + Delta I(g)) / max(1, kappa)^(v_0 + j_0).
So the local parts must carry at most a polylogarithmically small fraction of the influence that the allowance grants: when g has a
genuinely global part, I(g) is of order sqrt(N) / polylog or more (sharp count thresholds), and local parts of bounded total influence
are harmless; when g is purely local, LOCPAT is the wrong tool and the encoding bound (auditor ENC, R338) applies directly to g with
union >= v_0, which gains a^(v_0) instead of a^2.
This suggests the criterion for the decomposition: influence, not support. A gate is 'local' if its influence is small (Hatami 2012:
small total influence means approximation by a pseudo-junta, so its repairs concentrate on a bounded number of variables per input) and
'global' if its influence is large (Friedgut-Kalai / Bourgain: sharp thresholds).

Conjecture C1292 (influence cut; makes C1291 precise). For a polynomial-size monotone circuit g and a parameter I_0 = (log n)^(C), call a
gate local if its total influence at p' is at most I_0 and global otherwise. Then (i) the local gates feeding into the topmost global gates
and into the output can be grouped so that the hypotheses of REM hold with sum of influences <= poly(I_0) times the number of distinct
local functions that are active at (W, K) (in expectation O(1)); (ii) the global gates' threshold laws satisfy C1290. (i) is a statement
about the circuit's structure; (ii) about the input distribution.
Literature: Lemma RMI (R340) and the pivotal-shift argument; Hatami, Annals 176 (2012); Friedgut, JAMS 12 (1999).

Bearing. Direct: the remainder over local parts is controlled by their total influence relative to the allowance, so the local/global
cut should be made by influence. The general-circuit question is now C1292 (structure) + C1290 (smoothness).

## 159. Round 1299: the influence cut on small random monotone circuits (computation)

Setup (experiments/s41/r1299_influence_cut.py). n = 9 (N = 36 pair variables), p' = 1/2. Primitives: degree thresholds [deg v >= 5],
the edge threshold [E >= 19], 'v lies in a triangle', and 12 random pair variables; then 40 gates, each an AND or OR of two random
earlier nodes; output = last gate. Influences by sampling (600 graphs, all 36 pairs). Cut: a node is local if its influence is at most
I_0 = median influence of the non-input nodes. Expansion from the output: a local node becomes a local leaf, a global primitive a global
leaf, a global AND/OR is expanded. Then at random (W, K) with |K| = 5 (1500 samples), v_0 = 4: (b) number of local leaves non-constant
on subsets of K, (c) the LOCPAT remainder R = Tail(F) 1{some local leaf non-constant}.
Output (six random circuits):
    circuit 0: I(out) = 1.503, I_0 = 1.787, local leaves 1, global leaves 0, (a) 0.463, (b) 0.166 (Pr[>= 2] = 0), (c) E[tail] = -0.0173, E|tail| = 0.0440, E[R] = -0.0173, E|R| = 0.0440;
    circuit 1: I(out) = 2.117, I_0 = 1.479, local 1, global 2, (a) 0.388, (b) 0.147 (0), (c) E[tail] = -0.0440, E|tail| = 0.2480, E[R] = 0.0000, E|R| = 0.0333;
    circuit 2: I(out) = 0.962, I_0 = 1.235, local 1, global 0, (a) 0.338, (b) 0.167 (0), (c) 0.0127, 0.0127, 0.0127, 0.0127;
    circuit 3: I(out) = 0.847, I_0 = 1.234, local 1, global 0, (a) 0.525, (b) 0.073 (0), (c) -0.0273, 0.0780, -0.0273, 0.0780;
    circuit 4: I(out) = 0.088, I_0 = 1.514, local 1, global 0, (a) 0.388, (b) 0.004 (0), (c) -0.0007, 0.0073, -0.0007, 0.0073;
    circuit 5: I(out) = 1.178, I_0 = 1.422, local 1, global 0, (a) 0.475, (b) 0.082 (0), (c) -0.0527, 0.1180, -0.0527, 0.1180.
Reading. (a) Influence decreases along 34 to 53 percent of the wires: global-ness is not inherited upward, so the cut must be made by
expansion from the output (as done), not by a level of the circuit. (b) At most one local leaf was ever active (Pr[>= 2 active] = 0 in all
six). (c) In five of the six circuits the output itself falls below the cut (random AND/OR compositions of thresholds drift to small
influence), so the decomposition is trivial (one local leaf, R = Tail); only circuit 1 has global leaves, and there the remainder carries
E|R| = 0.0333 of E|tail| = 0.2480 (13 percent) with E[R] = 0.0000 against E[tail] = -0.0440. At n = 9 the test is therefore mostly
uninformative: random circuits are local, and the interesting circuits (sharp global outputs) are rare among random ones. No systematic
failure of the cut was seen; not an F-entry.

Bearing. Calibration: the influence cut must be applied by top-down expansion; random monotone circuits rarely have global outputs, which
is consistent with the milestone-B picture (circuits that distinguish planted from random must be either local, handled by encoding, or
sharp, handled by the signed-tail cancellation). A meaningful test needs circuits built to have a global output (e.g. thresholds of sums
of local gates), at larger n.

## 160. Round 1300: active local parts vs the influence of their OR (Lemma DISJ, R353); the top-down influence cut fails for global gates built from local inputs (F190)

Lemma DISJ (R353; reverse union bound for disjoint supports). Let L_1, ..., L_a be monotone functions of the pairs with pairwise disjoint
supports, q_i = Pr[L_i(W) = 0], and L = OR_i L_i. Then, at p',
    I(L) = sum_i I(L_i) prod_{j != i} q_j,
so sum_i I(L_i) <= I(L) / prod_j q_j, and E[#{i : L_i(W) = 0, L_i non-constant on subsets of K}] <= C(j_0, p') max(1, kappa)^(j_0) I(L) / (n^2 prod_j q_j)
under the bounded-repair assumption of Lemma REM.
Proof. A pair e in the support of L_i is pivotal for L iff it is pivotal for L_i and every L_j (j != i) is 0; the events are independent
by disjointness. Then Lemma REM's bound with sum_i I(L_i). []
So a reverse union bound holds exactly when the local parts are simultaneously 0 with probability bounded below; if many local parts
are each 0 with probability bounded away from 1, prod_j q_j is exponentially small and the active count is not controlled by I(L).

F190 (top-down influence cut). In Section 158 / C1292 the decomposition expands global AND/OR gates down to local leaves. For a global
gate built from local inputs, e.g. the edge-count threshold computed by a sorting network from the N pair variables (each a local
function of influence 1, q = 1 - p'), the expansion reaches the input variables themselves: the local leaves are the N pair variables,
and at a random (W, K) the active ones are the absent pairs inside K, about (1 - p') C(|K|, 2) = Theta(kappa^2) of them, not O(1).
LOCPAT's remainder is then the whole tail and REM's bound is sum_i I(L_i) = N, far above the allowance. Here prod_j q_j = (1 - p')^N, so
Lemma DISJ gives nothing either. Hence C1292 (i) is false as stated: the cut cannot stop at influence; it must stop at gates that are
count thresholds of their own (the internal gates of a sorting network compute 'at least k of a subset of pairs', which ARE count
thresholds of subsets, Lemma GEO-Phi type). Back to C1285: the decomposition needs a notion of the count statistic of a gate, and
influence alone does not provide it.
Recorded as F190 in FAILED_APPROACHES.md.

Bearing. Corrective: the influence cut is the wrong criterion for where to stop expanding; the leaves of the decomposition must be gates
whose restriction to subsets of K is a threshold of a count statistic with a smooth threshold law (sorting-network gates qualify).
C1292 is replaced by C1293: every gate of a polynomial-size monotone circuit, restricted to subsets of K at a typical (W, K), is either
constant, a local function with a repair inside K (rare), or a threshold of a count statistic of the added pairs with a threshold law
satisfying C1290; equivalently, the circuit can be cut at count-threshold gates.

## Auditor revision (2026-12-07, second AI audit, run 86: Sections 152 to 159, rounds 1292 to 1299)
Scope: Sections 152 to 159 (R347 ACT, R348 ONE, R349 DIFF, R350 SPLIT, R351 LOCPAT, R352 REM, the computations and the heuristic
readings, C1289 to C1292), read completely. Section 160 (round 1300) was added during the run and is NOT covered. Original text
unchanged except for four bracketed annotations (Sections 152, 153, 154, 155). Script: audits/scripts/audit_r1292_r1299_active_split.py
(about 100 s; modes act, actc, one, diff, split, rem). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 86.
1. Section 152, Lemma ACT (R347) (c): ERROR in the bound Pr[|A| >= j] <= C(k, j) (rho kappa / n)^j; (a) and (b): no gap found.
   The proof of (c) shows only that j active gates with pairwise distinct own vertices need j vertices of K. Two things fail.
   (i) Gates may share a vertex: [deg(1) >= d] and [deg(1) >= d + 1] are both active with probability 0.0095 at n = 100, kappa = 6,
   d = 50, which is 52 times the square of the single-gate probability 0.013526. (ii) For distinct vertices the reach events are
   positively correlated (two vertices of K serve as each other's absent neighbour, and all reach events grow with |K|): exact
   ratio Pr[both active] / Pr[one active]^2 = 1.44 (n = 100, kappa = 6), 1.54 (n = 1000, kappa = 6), 2.99 (n = 1000, kappa = 2),
   1.13 (n = 1000, kappa = 20); formula checked against brute force over all graphs and all K at n = 5. The author's own
   measurement (k = 5: Pr[|A| >= 2] = 0.0025) already exceeds C(5, 2) x 0.013526^2 = 0.0018; exact union bound C(5, 2) Pr[both] = 0.0026.
   Auditor Lemma ACT' (repair for degree gates). Let W ~ G(n, p'), K independent with vertex probability a = kappa / n, and let J be
   a set of j pairwise distinct vertices with degree-threshold gates [deg(x) >= d_x], x in J (arbitrary levels). Then
       Pr[all gates of J active] <= (kappa / n)^j m*^j E[(|K| - 1)^j | J inside K] <= (2 kappa (kappa + j) m* / n)^j,
   m* = max_k Pr[Bin(n - j, p') = k] = O_(p')(n^(-1/2)). Hence for k such gates at distinct vertices
       Pr[|A| >= j] <= C(k, j) (2 kappa (kappa + j) m* / n)^j   and   E|A| <= 2 k kappa (kappa + 1) m* / n.
   Proof. Gate x is active iff x in K, deg_W(x) < d_x and deg_W(x) + #{absent K-neighbours of x} >= d_x; so deg_W(x) lies in a set
   of at most |K| - 1 consecutive values determined by K and d_x. Write deg_W(x) = e_J(x) + deg'(x), where e_J(x) counts the pairs
   inside J and deg'(x) the pairs from x to the complement of J. The deg'(x), x in J, are independent Bin(n - j, p'), independent of
   the pairs inside J and of K. Conditionally on K and on the pairs inside J, each event has probability <= (|K| - 1) m*, and they
   are independent. Multiply by Pr[J inside K] = a^j. Given J inside K, |K| - 1 = j - 1 + X with X ~ Bin(n - j, a); E[X^j] <=
   sum_i S(j, i) kappa^i <= sum_i C(j, i) j^(j-i) kappa^i = (kappa + j)^j (factorial moments of a binomial are at most those of the
   Poisson law; S(j, i) <= C(j, i) i^(j-i)), and E[(j + X)^j] <= 2^(j-1) (j^j + (kappa + j)^j) <= (2 (kappa + j))^j. []
   Checked numerically for j = 1, 2 in four parameter sets (exact value <= middle <= right side). With eps at least of order n^(-1/2) the sum
   sum_j Pr[|A| = j] eps^(-j) of (c) is then bounded by sum_j (C k kappa (kappa + j) / n)^j / j!, finite and O(1) for
   k <= c n / kappa^2 distinct-vertex degree gates. So the conclusion of Section 152 for O(n / kappa^2) degree gates at distinct
   vertices stands (with ACT' in place of the display); for general 'vertex-local' gates (several own vertices, shared vertices,
   other statistics) the product bound needs a joint anti-concentration statement that is not in the file: OPEN.
2. No gap found: R347 (a), (b) (the event {A(W, K) = A} is exactly r_i in [1, Phi_i(K)] for i in A, which is the range of R345 with
   R_i = max Phi_i; 240 exact polynomial cases with frozen inactive gates). R348 (180 cases, k in {1, 2, 4, 6}; misprint in the
   generating function, annotation in Section 153). R349 (same identity as item 2 of the run 85 revision, rederived by the
   author's route through Newton's formula; 300 random integer instances; valuations s - 1 - D for r^D lambda^(r-1) confirmed
   exactly: 3, 2, 1 and 5, 4, 3). R350, R351 (three cases each rederived; 400 + 400 random instances with random H, also
   non-monotone; the bound 2^(v_0) C(|K|, v_0) is auditor ULR' and was retested on 400 arbitrary Boolean functions). R352: the
   reduction to RMI (R340) is correct (non-constant L_i has a minimal repair inside K, of size < j_0; K independent of W); the
   second bound follows from E[C(|K|, v_0) | U inside K] <= sum_i C(u, i) kappa^(v_0 - i) / (v_0 - i)! <= 2^(j_0) max(1, kappa)^(v_0),
   so the constant depends on j_0 as stated in the final display (the intermediate 'C(v_0) (1 + kappa)^(v_0)' should read
   C(v_0, j_0)). Exact check of Pr[NC] against the bound at n = 5 for three families of local parts and two values of kappa: holds
   with large slack (a weak test: at n = 5 the bound exceeds 1 in three of six cases).
3. MINOR: the three annotations of Sections 153, 154, 155. Author scripts rerun: r1293 (same exponents as the text, default
   cases), r1294 (same). r1296 did not finish in 100 s and was not rerun; r1292, r1295, r1297, r1299 not rerun.
4. Not audited as proofs (they are stated as heuristics or conjectures): 'the lost orders are paid back' (Section 154 (c) applied
   to a real joint law), 'conditioning on a local event changes a global count's law at relative order O(1/sigma)' (Section 156),
   C1289 to C1292, the readings of the Monte Carlo tables (standard errors of 30 to 100 percent of the absolute tail in Sections
   152, 156, 157: they say nothing about orders of magnitude, as the author notes for Section 157).
Verdict: R347 (a), (b), R348, R349, R350, R351, R352: second AI audit: no gap found. R347 (c): second AI audit: gap repaired for
degree-threshold gates at distinct vertices (auditor Lemma ACT'); OPEN GAP for general vertex-local gates. Not PROVEN: this is an
AI audit of the same family as the author.
## 161. Round 1301: the finite-difference identity for any count statistic (Lemma DIFF-Phi, R354); subset-count gates (Lemma SUB)

Lemma DIFF-Phi (R354; generalizes R344 and R349). Let Phi(U) = sum_T c_T [T inside U] be a polynomial count statistic on subsets of K
(c_T >= 0 integers, |T| <= t), and w_1, ..., w_R weights with R > max Phi. Then
    sum_{r=1}^{R} w_r Tail_{v_0}([Phi >= r]) = sum_{j >= ceil(v_0 / t) - 1} (Delta^j w)_1 Tail_{v_0}( C(Phi, j + 1) ),
where C(Phi, j + 1) is the binomial coefficient of the integer Phi(U).
Proof. Newton: w_r = sum_j C(r - 1, j) (Delta^j w)_1. For each U, sum_{r=1}^{R} C(r - 1, j) [Phi(U) >= r] = sum_{r=1}^{Phi(U)} C(r - 1, j) =
C(Phi(U), j + 1). The tail is linear. C(Phi, j + 1) is a polynomial of degree j + 1 in the monomials [T inside U], hence a combination
of monomials [S inside U] with |S| <= t (j + 1); its Moebius transform vanishes on sets of size > t(j + 1), so its tail is 0 unless
t (j + 1) >= v_0. []
Corollary. If |Delta^j w| <= C_j sigma^(-j) max w for j < R, the weighted tail is O(sigma^(-(ceil(v_0/t) - 1))) max w, with constants
depending on t, v_0, |K| and the c_T (|Tail(C(Phi, j+1))| <= 2^(v_0) C(|K|, v_0) max C(Phi, j+1)).
Computation (A) (experiments/s41/r1301_subset_count.py): identity exact on 25 random instances (t in {2, 3}, 3 to 8 monomials,
v_0 in [3, 6], random integer weights), and Tail(C(Phi, j + 1)) = 0 for every j < ceil(v_0/t) - 1 in all instances.

Lemma SUB (subset-count gates; sorting-network gates). For a gate [|X cap S| >= k] with S a set of pairs, at (W, K):
f(U) = [Phi_S(U) >= r(W)] with Phi_S(U) = number of pairs of S cap E(U) absent from W (monomials of size t = 2) and
r(W) = k - |W cap S|; conditionally on the pairs of E(K), |W cap (S - E(K))| ~ Bin(|S - E(K)|, p'), independent of the K-part, so the
threshold law is binomial with sigma_S^2 = |S - E(K)| p'(1 - p'). Computation (B): for |S| = 1e2, 1e3, 1e4, 1e5 (p' = 1/2) and
windows of 12 consecutive thresholds at the centre (z = 0) and at z = 2 standard deviations, max |Delta^j w| / max w times sigma^j
for j = 1..4 stays between 0.073 and 5.616 (it grows with z like a Hermite polynomial, not with |S|). Hence, by DIFF-Phi, the weighted
tail of a subset-count gate is O((1 + |z|)^(C) sigma_S^(-(ceil(v_0/2) - 1))). If sigma_S = O(1) (|S| = O(1)), there is no gain, but then the
gate is a junta on O(1) pairs and is active at (W, K) only if one of them lies in E(K) (probability O(|S| kappa^2 / n^2)): it is local and
the encoding / repair-mass bounds apply. Intermediate |S| (between 1 and kappa^2 log n, say) gives gain sigma_S^(-(ceil(v_0/2)-1)) and
activity probability O(|S| kappa^2 / n^2): both mechanisms are partial and their product is what matters.
Literature: Newton's forward differences; local limit theorem with derivatives for the binomial law (Hermite corrections; e.g. Petrov,
Sums of Independent Random Variables, Ch. VII).

Bearing. Direct: sorting-network gates (thresholds of counts of subsets of pairs) satisfy the global half of the dichotomy with an
explicit rate, and the cut-off between 'local' and 'global' is quantitative (sigma_S). Together with F190 this suggests the decomposition
of a general circuit should be in terms of the gates' own counting structure, which sorting networks have and general circuits may not.

## 162. Round 1302: the signed tail requirement holds for every edge-count threshold (Proposition EDGE, R355); alignment with audit run 86

Alignment. Registry rows R347 and R348 were aligned with audit run 86: R347 (c)'s product bound is false; E|A| <= k max_i Pr[gate i
active] and the auditor's Lemma ACT' (degree thresholds at distinct vertices) hold; R348's displayed generating function was misprinted
(the function is affine in lambda^(-Phi(U)), which is what the proof uses).

Observation (sorting networks). For a circuit whose OUTPUT is itself a count threshold (a sorting network computing [|X| >= theta], or
[|X cap S| >= k]), no decomposition of the circuit is needed: the U-expansion tail depends only on the output function's restriction to
subsets of K, and Lemma DIFF-Phi (R354) applies to it directly. The internal gates (counts of subsets) are irrelevant for C1282; they
matter only when the output is a combination of them (Lemma LOCPAT / R345 / ACT').

Proposition EDGE (R355; conditional on a uniform derivative local limit theorem for the binomial law). Let g = [|X| >= theta] (edge-count
threshold) at fixed p' in (0, 1), theta = N p' + z sigma, sigma^2 = N p'(1 - p'), kappa <= C log n, v_0 >= 3. Assume (LLT') for the law
of B = Bin(M, p') with M = N - O(kappa^2): for j <= C log^2 n and |x - M p'| <= sigma^(1 + o(1)),
|Delta^j Pr[B = x]| <= C_j (1 + |x - M p'| / sigma)^j sigma^(-j) max(Pr[B = x], Pr[B = x + j]) (Hermite form). Then
    |E[Tail_{v_0}(W, K)]| <= C(v_0) max(1, kappa)^(C v_0) (1 + |z|)^(C v_0) sigma^(-ceil(v_0/2)) e^(-z^2/2)(1 + o(1)),
while the allowance is tau (1 + Delta I(g)) / (2N) >= c tau Delta e^(-z^2/2) / sigma (I(g) = N Pr[|X| = theta - 1] (1 - p')-type, Russo).
Hence the signed-tail requirement C1282 holds for g as soon as
    max(1, kappa)^(C v_0) (1 + |z|)^(C v_0) sigma^(1 - ceil(v_0/2)) = o(tau Delta),
i.e. for every v_0 >= 3 and |z| <= sigma^(o(1)) when kappa, 1/tau, 1/Delta are polylogarithmic (sigma = Theta(n)); for |z| larger both sides
are both small (the left side carries e^(-z^2/2) as well), and the requirement holds with room.
Proof (given LLT'). Condition on K and on the pairs of E(K) (c of them present). Then f(U) = [Phi(U) >= r] with Phi(U) = number of absent
pairs of E(U) (monomials of size 2) and r = theta - c - |W - E(K)|, where |W - E(K)| ~ Bin(M, p'), M = N - C(|K|, 2), independent of the
K-part. By R354, the conditional expectation of the tail is sum_{j >= ceil(v_0/2) - 1} (Delta^j w)_1 Tail(C(Phi, j + 1)), with
w_r = Pr[Bin(M, p') = theta - c - r], and |Tail(C(Phi, j + 1))| <= 2^(v_0) C(|K|, v_0) C(C(|K|, 2), j + 1). Only j < C(|K|, 2) <= C log^2 n
occur. By LLT' each term is at most C_j (1 + |z|)^j sigma^(-j) e^(-z^2/2) / sigma (1 + o(1)) times the combinatorial factors; the smallest j
is ceil(v_0/2) - 1, giving sigma^(-ceil(v_0/2)). Average over K (|K| ~ Bin(n, kappa/n): E[C(|K|, v_0) C(C(|K|,2), j+1)] <= max(1,kappa)^(C v_0)
for the relevant j after summing with the sigma^(-j) factors). The allowance bound uses Russo: I(g) = sum_e Inf_e = N Pr[|X - e| = theta - 1]
>= c N e^(-z^2/2) / sigma. []
Notes. (1) F187 showed that the repair-event (absolute) condition fails for this g; EDGE shows that the signed tail is fine at fixed p'
without the density mixture. (2) The same proof applies to [|X cap S| >= k] with sigma_S in place of sigma, as long as
sigma_S^(ceil(v_0/2) - 1) beats max(1, kappa)^(C v_0) / (tau Delta) relative to the gate's own allowance; small S are local (Section 161).
(3) LLT' is a standard Edgeworth / Hermite-type statement for binomial probabilities and their differences (Petrov, Ch. VII); the
uniformity in j up to log^2 n is what must be checked; computation r1301 (B) supports it for j <= 4.
Literature: Petrov, Sums of Independent Random Variables (1975), Ch. VII (local limit theorems with asymptotic expansions).

Bearing. Direct: first complete (modulo a standard local limit statement and (H1)) verification of the signed-tail requirement for a
polynomial-size monotone circuit family where the repair-event condition fails (F187): every edge-count threshold, by sorting networks.

## 163. Round 1303: derivative bounds for binomial probabilities (Lemma BIN-DIFF, R356); Proposition EDGE becomes unconditional (modulo (H1))

Lemma BIN-DIFF (R356; proves C1294 in a slightly weaker but sufficient form). Let B ~ Bin(M, p'), sigma^2 = M p'(1 - p') >= 1, and
x = M p' + z sigma an integer with |z| <= sigma / 4. There is an absolute C = C(p') such that for all 1 <= j <= sigma^2 / 4,
    |Delta^j Pr[B = x]| <= C^j ((1 + |z| + sqrt(j)) / sigma)^j max_{0 <= i <= j} Pr[B = x + i].
Proof. Extend phi(y) = exp(H(y)), H(y) = log Gamma(M + 1) - log Gamma(y + 1) - log Gamma(M - y + 1) + y log p' + (M - y) log(1 - p'), to real
y in (-1, M + 1); phi(x) = Pr[B = x] at integers. (i) Mean value theorem for finite differences: Delta^j phi(x) = phi^(j)(xi) for some
xi in [x, x + j]. (ii) Derivatives of H: H'(y) = -psi(y + 1) + psi(M - y + 1) + log(p'/(1 - p')) = -(y - M p')/sigma^2 + O(1/sigma^2), so
|H'| <= C (1 + |z|) / sigma on [x, x + j] [Auditor, run 87: false for j > sigma (1 + |z|); the correct bound is
C (1 + |z| + sqrt(j)) / sigma, which gives the same conclusion; see item 3 of the run 87 revision at the end of the file]; for m >= 2, H^(m)(y) = -psi^(m-1)(y + 1) + (-1)^m psi^(m-1)(M - y + 1) and
|psi^(m-1)(u)| <= C (m - 2)! u^(-(m-1)) for u >= 1, with y + 1, M - y + 1 >= c sigma^2 on the window, so |H^(m)| <= C (m - 2)! (c sigma^2)^(-(m-1)).
(iii) phi^(j) / phi = j! [t^j] exp(sum_m H^(m) t^m / m!). With A_1 = C (1 + |z|) / sigma and sum_{m >= 2} |H^(m)| t^m / m! <= C' t^2 / sigma^2
for t <= c sigma^2 / 2, Cauchy's bound gives |phi^(j)| / phi <= j! t^(-j) exp(A_1 t + C' t^2 / sigma^2). Take A = max(A_1, sqrt(j) / sigma) and
t = j / A (allowed since j <= sigma^2 / 4 makes t <= sigma sqrt(j) <= c sigma^2 / 2 after adjusting c): A_1 t <= j and t^2 / sigma^2 = j^2 / (A sigma)^2 <= j,
so |phi^(j)| / phi <= j! (A / j)^j e^((1 + C') j) <= (C A)^j by Stirling. (iv) phi(xi) <= max_{0<=i<=j} phi(x + i) times a factor e^(C j (1+|z|)/sigma)
<= e^(C j) from H' (phi is log-concave between integers), absorbed in C^j. []
Computation (experiments/s41/r1303_bin_diff.py; p' = 1/2, 200-digit arithmetic): the effective constant C_eff = Q_j^(1/j), with
Q_j = |Delta^j Pr[B = x]| / max_i Pr[B = x + i] times (sigma / (1 + |z| + sqrt(j)))^j, for j in {1, 2, 4, 8, 16, 24, 32, 40}:
M = 1e4 (sigma = 50): max C_eff = 0.525, 0.463, 0.584 at z = 0, 1, 3; M = 1e6 (sigma = 500): 0.528, 0.467, 0.598. (An 80-digit run gave
C_eff = 1.257 at j = 40, M = 1e6, z = 0; at 200 digits it is 0.528: the earlier value was a precision artifact.)
Consequence for Proposition EDGE (R355). LLT' (C1294) is replaced by BIN-DIFF, whose extra sqrt(j) is harmless: in the proof of EDGE the
j-th term carries C(C(|K|, 2), j + 1) ((1 + |z| + sqrt(j)) / sigma)^j <= (C kappa^2 log n / sigma)^j for j <= C log^2 n, a convergent
geometric series dominated by j = ceil(v_0/2) - 1 since sigma = Theta(n). So EDGE holds with no hypothesis beyond those of CT68's
structure; the signed-tail requirement C1282 is proved for every edge-count threshold [|X| >= theta] with |z| <= sigma^(o(1)) (and for
|z| larger by the e^(-z^2/2) factors on both sides, using BIN-DIFF up to |z| <= sigma/4 and trivial bounds beyond).
Literature: mean value theorem for divided differences (e.g. de Boor, A Practical Guide to Splines, or any numerical analysis text);
derivative bounds for polygamma functions psi^(m)(u) ~ (-1)^(m+1) (m-1)! / u^m (Abramowitz-Stegun 6.4.11).

Bearing. Direct: C1282 holds for the edge-count threshold family (the F187 family) by a complete argument at fixed p'; together with
CT68' (R341) and (H1), this gives the two-sided marginal (SPR) for every edge-count threshold circuit at the milestone-B scale. This is a
small family (it does not distinguish a planted clique), but it is the first family where the absolute repair-event route provably fails
and the signed route provably succeeds.

## 164. Round 1304 (item 72, last round): degree thresholds and subset counts in one statement (Proposition DEG-EDGE, R357); pequalnp recheck; closing summary of item 72

Large-|K| tail. For every monotone g, |Tail_{v_0}(W, K)| <= 2^(v_0) C(|K|, v_0) (truncated Moebius bound). With L = max(e^2 kappa, 5 log n),
Pr[|K| >= L] <= (e kappa / L)^L <= e^(-L) <= n^(-5), and E[2^(v_0) C(|K|, v_0) 1{|K| >= L}] <= n^(-5 + o(1)), below every allowance
tau / N = n^(-2 - o(1)). So in all signed-tail estimates one may assume |K| <= L = O(log n), and all combinatorial factors in |K| are
polylogarithmic.

Proposition DEG-EDGE (R357). Fix p' in (0, 1), kappa <= C log n, tau, 1/Delta polylogarithmic, v_0 >= 3.
(a) (Edge count, R355 + R356.) For g = [|X| >= theta], theta = N p' + z sigma: |E Tail| <= polylog (1 + |z|)^(C v_0) sigma^(-ceil(v_0/2)) e^(-z^2/2)
and the allowance is >= c tau Delta e^(-z^2/2) / sigma; ratio polylog sigma^(1 - ceil(v_0/2)) -> 0 (sigma = Theta(n)).
(b) (Degree.) For g = [deg x >= d], d = (n - 1) p' + z sigma_x, sigma_x^2 = (n - 1) p'(1 - p'): g is active at (W, K) only if x in K (probability
kappa / n); then f(U) = [x in U][c_x(U) >= r] with r = d - deg_{W - E(K)}(x) - (present K-neighbours), whose law is binomial with
sigma_x^2 = (n - |K|) p'(1 - p'), and by Lemma DIFF (R349) the conditional tail is sum_{j >= v_0 - 2} (Delta^j w)_1 C(m, j + 1),
m = number of absent pairs from x into K. With BIN-DIFF (R356): |E Tail| <= (kappa / n) polylog (1 + |z|)^(C v_0) sigma_x^(-(v_0 - 2))
e^(-z^2/2) / sigma_x. The allowance: I(g) = sum over the n - 1 pairs at x of Pr[pivotal] >= c (n - 1) e^(-z^2/2) / sigma_x, so
tau (1 + Delta I(g)) / (2N) >= c tau Delta e^(-z^2/2) / (n sigma_x). Ratio: polylog sigma_x^(-(v_0 - 2)) = polylog n^(-(v_0 - 2)/2) -> 0 for v_0 >= 3.
(c) (Subset count.) For g = [|X cap S| >= k] with sigma_S^2 = |S| p'(1 - p') and mu_q(S) = E[number of q-sets of pairs of S inside E(K)]:
|E Tail| <= polylog sum_{j >= ceil(v_0/2) - 1} mu_(j+1)(S) ((1 + |z| + sqrt(j)) / sigma_S)^j e^(-z^2/2) / sigma_S, and the allowance is
>= c tau Delta |S| e^(-z^2/2) / (N sigma_S). Since mu_q(S) <= |S| a^2 times (number of ways to extend a pair of S inside K to q pairs of S
inside K) <= |S| a^2 polylog, the ratio is polylog N sigma_S^(-ceil(v_0/2)+1) a^2 / ... = polylog sigma_S^(1 - ceil(v_0/2)) kappa^2 (N / n^2):
it tends to 0 whenever sigma_S >= (log n)^(C(v_0)), i.e. |S| >= polylog; for |S| polylogarithmic the gate is local (activity
probability |S| a^2 = polylog / n^2) and the encoding / repair-mass bounds apply.
Proof. (a) is R355 with R356 and the large-|K| reduction. (b) and (c): same template: condition on K and on the pairs of E(K); the
threshold distance is binomial (independent of the K-part); apply R349 (single star) or R354 (general count, t = 2) and R356; average over
K with |K| <= L; the allowance by Russo. []
Literature: as in Sections 161-163 (Newton differences, polygamma bounds, Petrov Ch. VII for comparison).

Bearing. Direct: the signed-tail requirement C1282 holds for all degree thresholds and all subset-count thresholds with |S| >= polylog,
at fixed p' and at the milestone-B scale (kappa = Theta(log n)), the latter including every gate of a sorting network for a symmetric
threshold. These are exactly the families that defeated the repair-event conditions (F187, F188).

pequalnp recheck (round 1304): FETCH_HEAD 4db4bf9, unchanged since round 1254; no new material.

Closing summary of item 72 (rounds 1295-1304). Results: R350 (SPLIT), R351 (LOCPAT), R352 (REM), R353 (DISJ), R354 (DIFF-Phi, SUB),
R355 (EDGE), R356 (BIN-DIFF), R357 (DEG-EDGE). Refuted / corrected: C1292 (F190: influence cut fails for global gates built from local
inputs); R347 (c) corrected by audit run 86 (auditor Lemma ACT'). Computations r1295-r1303. Open: the structure of general gates (C1285,
C1291, C1293: what count statistic a general gate restricted to subsets of K is a threshold of, if any); C1290 for subgraph counts
(triangles, K4) where the threshold law is not binomial. Status of the route: milestone B <= (H1) + C1282 + R295 + R337; C1282 proved for
count-threshold outputs with binomial threshold laws (edge counts, degrees, subset counts) by R354-R357; open for general circuits.
Item 73 opened.

## 165. Round 1305: subgraph counts: matching conditioning fails (F191); finite differences from characteristic-function bounds (Lemma CHF, R358); the conditioning on pairs touching K

F191 (conditioning on a matching). Conditioning the triangle count on all pairs except a matching M_0 of disjoint pairs gives
T = T_0 + sum_{e in M_0} x_e Y_e with Y_e the number of common neighbours of the endpoints of e (about n p'^2). Its conditional law is
supported on T_0 plus subset sums of the Y_e, numbers of order n spread over an interval of width O(sqrt(n)): at unit scale it is a
sparse comb, not locally smooth (its j-th differences are of the order of its values). Lemma DIFF-Phi needs unit-scale smoothness, so this
conditioning destroys exactly what is needed; unit-scale smoothness of subgraph counts comes from the arithmetic variety of the Y_e,
which is what local limit theorems for subgraph counts prove by Fourier methods (Gilmer-Kopparty 2016 for triangles; Sah-Sawhney 2022
for all connected subgraph counts at constant p). Recorded in FAILED_APPROACHES.md.

Lemma CHF (R358; finite differences from characteristic-function bounds). Let X be integer-valued with phi(theta) = E e^(i theta X), and suppose
|phi(theta)| <= exp(-c sigma^2 theta^2) for |theta| <= theta_0 and |phi(theta)| <= eps for theta_0 <= |theta| <= pi. Then for all integers x and j >= 0,
    |Delta^j Pr[X = x]| <= C_j (c sigma^2)^(-(j+1)/2) + 2^j eps,
where C_j (c sigma^2)^(-(j+1)/2) = (1/2 pi) int |theta|^j e^(-c sigma^2 theta^2) d theta = Gamma((j+1)/2) / (2 pi (c sigma^2)^((j+1)/2)).
Proof. Pr[X = x] = (1/2 pi) int_{-pi}^{pi} phi(theta) e^(-i theta x) d theta, so Delta^j Pr[X = x] = (1/2 pi) int phi(theta) e^(-i theta x) (e^(-i theta) - 1)^j d theta,
and |e^(-i theta) - 1| <= min(|theta|, 2). Split the integral at theta_0. []
So a derivative local limit bound of the BIN-DIFF type (|Delta^j w| <= C_j sigma^(-j) max w, max w of order 1/sigma) follows from the
two characteristic-function bounds with eps <= sigma^(-(j+1)) 2^(-j); for j <= C log^2 n this needs eps = n^(-omega(1)) -- more than the
existing LLTs state, but of the type their proofs give (they bound |phi| on [theta_0, pi] by decoupling / hypercontractivity).

Reduction for subgraph-count thresholds (why conditioning on pairs touching K is the right one). For g = [#H(X) >= theta] the statistic of
added pairs Phi_W(U) (copies of H completed by E(U)) depends on W through the pairs touching K (a copy with some vertices outside K is
completed only if its outside pairs are present). Condition on all pairs touching K (at most |K| n of them). Then Phi = Phi(U) is fixed,
and the threshold r = theta - #H(W) splits as a fixed part plus #H(W_out) + (linear and lower terms in the pairs outside K with
coefficients determined by the conditioning), where W_out is G(n - |K|, p'). Lemma DIFF-Phi (R354) then applies with weights w_r equal to
the conditional law of this statistic, and Lemma CHF reduces C1290 for H-count thresholds to:
Conjecture C1295. For connected H, the subgraph count #H(G(m, p')) plus a polynomially bounded linear statistic of its pairs (the
linear part coming from the conditioning) has |phi(theta)| <= exp(-c sigma^2 theta^2) for |theta| <= theta_0 and <= n^(-omega(1)) for
theta_0 <= |theta| <= pi, uniformly over the conditioning outside an event of probability n^(-5).
Literature: Gilmer-Kopparty (RSA 48 (2016) 732-750) prove the triangle LLT via such characteristic-function bounds; Sah-Sawhney (J. London
Math. Soc. 105 (2022)) prove an LLT for all connected subgraph counts at constant p by a framework combining Fourier analysis, decoupling and
hypercontractivity; Sah-Sawhney-Zhu (2024) extend to joint counts. Whether their bounds on [theta_0, pi] reach n^(-omega(1)) is the question
behind C1295.

Bearing. Direct: the extension of the signed-tail result from binomial laws (R357) to subgraph-count thresholds is reduced to a
characteristic-function decay statement (C1295) of the kind proved in the subgraph-count LLT literature; the naive conditioning (F191) is
excluded with a reason.

## 166. Round 1306: Monte Carlo characteristic function of the triangle count (computation); what it can and cannot say about C1295

Computation (experiments/s41/r1306_triangle_charfn.py; G(n, 1/2), S = 200000 samples per row, 721 values of theta in [0, pi], Monte Carlo
floor about 1/sqrt(S) = 2.2e-3; 'cond K' = pairs touching K = {0, 1, 2, 3} fixed at one random realization, the rest random):
    n = 20 free:   sigma = 32.2,  max |phi| on [3/sigma, pi] = 1.75e-2 at theta = 0.096; |phi| at pi, pi/2, pi/3 = 3.9e-3, 1.9e-3, 1.8e-3;
    n = 20 cond K: sigma = 28.5,  1.77e-2 at 0.109; 7.9e-4, 2.0e-3, 1.6e-3;
    n = 30 free:   sigma = 74.8,  7.89e-3 at 0.044; 2.3e-3, 2.5e-3, 2.3e-3;
    n = 30 cond K: sigma = 65.8,  1.17e-2 at 0.048; 2.4e-3, 1.1e-3, 5.0e-4;
    n = 40 free:   sigma = 134.6, 5.56e-3 at 1.811; 9.6e-4, 8.1e-4, 1.0e-3;
    n = 40 cond K: sigma = 118.7, 1.14e-2 at 0.026; 2.3e-4, 2.1e-3, 4.5e-4.
Reading. (i) The maxima on [3/sigma, pi] sit at the left end (theta about 3/sigma), where the Gaussian value e^(-9/2) = 1.1e-2 is expected,
except n = 40 free, whose maximum 5.56e-3 at theta = 1.811 is about 2.5 times the floor, the size expected for the largest of 721 noise
values (floor times sqrt(ln 721) is about 2.6 floor). (ii) No value at theta = pi/q, q = 1, 2, 3, rises above the floor: no visible lattice
peaks, with or without the conditioning on pairs touching K. (iii) Away from 0 the estimates are at the Monte Carlo floor 2e-3, so the
data are consistent with C1295 but cannot test its quantitative content (decay to n^(-omega(1))): resolving 1e-6 would need about 1e12
samples. Exact computation of phi is out of reach beyond n of about 10 (2^45 graphs). The limitation is recorded; C1295 must be
attacked by proof (decoupling as in Gilmer-Kopparty: |phi(theta)|^(2^k) is bounded by an average of products over a k-dimensional
'cube' of pair flips, which yields exp(-c n^2 ...) decay away from 0 for theta outside small neighbourhoods of rationals with small
denominators -- the standard route).

Bearing. Calibration: no lattice obstruction is visible for triangle counts at n <= 40 at the 2e-3 level, with or without conditioning on
pairs touching K; C1295 stays a proof question.

## 167. Round 1307: unit-scale differences are the wrong currency for subgraph counts; the mesoscopic reduction (Lemma MESO, R359)

Bookkeeping for triangle-count thresholds (self-critique 2 of round 1306). Conditionally on the pairs touching K, the added-pair statistic is
Phi(U) = sum_T c_T [T inside U], where T runs over the missing-pair vertex sets inside K (|T| <= 3) and c_T counts completed triangles; for a
missing pair inside K the third vertex may lie outside K, so c_T is of order n p'^2 and Phi_max is of order kappa^2 n. In R354 + R358 the
term j carries |Tail(C(Phi, j + 1))| up to (kappa^2 n)^(j+1) / (j+1)! and the eps-part of R358 contributes 2^j eps, so the sum over j is of
order eps exp(2 kappa^2 n): unit-scale bookkeeping would require eps = exp(-C kappa^2 n), far beyond any LLT. This is F191 again in another
form: the statistic moves in steps of order n, so unit-scale smoothness of the threshold law is neither available cheaply nor needed.

Lemma MESO (R359; mesoscopic reduction). Let Z be an integer random variable (the threshold statistic, independent of the added pairs given
the conditioning), F(x) = Pr[Z <= x], Phi(U) in [0, X] integer-valued on subsets of K, and f(U) = Pr_Z[Z <= Phi(U) - c] for a fixed c (the
weighted threshold function, = F(Phi(U) - c)). For every C^infinity function G,
    |Tail_{v_0}(F(Phi - c)) - Tail_{v_0}(G(Phi - c))| <= 2^(v_0) C(|K|, v_0) sup_{a, 0 <= l <= X} |Pr[a < Z <= a + l] - (G(a + l) - G(a))|,
and |Tail_{v_0}(G(Phi - c))| <= 2^(v_0) C(|K|, v_0) sum_{m >= ceil(v_0 / t)} sup |G^(m)| X^m / m! (Moebius degree of Phi^m is <= m t).
Proof. The tail of a constant is 0, so subtract F(-c) and G(-c); the first bound is the truncated Moebius bound applied to the difference
(F - G)(Phi(U) - c) - (F - G)(-c). For the second, Taylor-expand G at -c; the polynomial part of degree m has Moebius support on sets of
size <= m t, and the remainder is bounded as stated. []
Fourier form of the window error. With phi the characteristic function of Z and g-hat the Fourier transform of G', and the window kernel
|sum_{a < y <= a + l} e^(i theta y)| <= min(l, pi / |theta|):
    sup_{a, l <= X} |Pr[a < Z <= a + l] - (G(a + l) - G(a))| <= (1/2 pi) [ X int_{|theta| <= theta_1} |phi - g-hat| d theta + pi int_{theta_1 <= |theta| <= pi} (|phi| + |g-hat|) / |theta| d theta ].
[Auditor, run 88: this display is FALSE as stated (the sum over integers and the integral have different kernels, and g-hat lives on the whole line): for Z = Bin(400, 1/2), G its Gaussian approximation, X = 5, theta_1 = pi the left side is 5.97e-3 and the right side 1.25e-4. Corrected form: add (X/2) int_{|theta| <= theta_1} |theta| |g-hat| d theta + 2 int_{|theta| > pi} |g-hat| / |theta| d theta inside the bracket; for a Gaussian of scale sigma the additional terms are at most X / (2 pi sigma^2) + e^(-sigma^2 pi^2 / 2), negligible in the application below. See 'Auditor revision (run 88)'.]
Consequence for triangle-count thresholds. Take G the Gaussian (or one-term Edgeworth) approximation, sigma_T of order n^2, X of order
kappa^2 n. The smooth part: G is a CDF of scale sigma_T, so sup |G^(m)| <= C_m sigma_T^(-m) for m >= 1, and the second bound is
O((kappa^2 n / sigma_T)^(ceil(v_0/3))) polylog = O(n^(-ceil(v_0/3))) polylog, admissible against tau Delta / sigma_T = n^(-2) polylog^(-1)
once ceil(v_0/3) >= 3, i.e. v_0 >= 7. The allowance is
tau (1 + Delta I(g)) / (2N) with I(g) of order N / sigma_T (Russo), i.e. of order tau Delta / sigma_T (this is the comparison used for the smooth part above). The window error must be o(1 / (sigma_T polylog)), which by the Fourier form needs
[Auditor, run 88: MINOR. For a triangle-count threshold a pair changes T by about n p'^2, so I(g) is of order N n p'^2 / sigma_T (of order n), not N / sigma_T; the comparison above uses an allowance smaller by a factor n than the true one, which is conservative.]
    (i) X int_{|theta| <= theta_1} |phi - g-hat| = o(1 / (sigma_T polylog)) (Edgeworth accuracy near 0 at the mesoscopic scale), and
    (ii) int_{theta_1 <= |theta| <= pi} |phi(theta)| / |theta| d theta = o(1 / (sigma_T polylog)),
both POLYNOMIAL requirements (no n^(-omega(1)) and no unit-scale differences). C1295 is replaced by C1296 = (i) + (ii).
Literature: the LLT proofs of Gilmer-Kopparty (2016) and Sah-Sawhney (2022) bound int_{theta_0}^{pi} |phi(theta)| d theta = o(1 / sigma);
(ii) asks for the 1/|theta|-weighted integral, which differs only near theta_1 where the Gaussian decay dominates; Berkowitz's quantitative
triangle LLT gives explicit rates (arXiv 1610.01281).

Bearing. Direct: extending the signed-tail result to subgraph-count thresholds needs only mesoscopic, polynomial-accuracy Fourier bounds
(C1296), of the type proved in the LLT literature, not unit-scale derivative bounds; the earlier route (R354 + R358 at unit scale) is
recorded as inefficient (it would require exp(-kappa^2 n) decay).

## 168. Round 1308: single-vertex decoupling for the triangle count (Lemma DEC1, R360); what it covers of C1296 (ii); the gaps near 0 and near pi

Lemma DEC1 (R360). Let T be the triangle count of X ~ G(n, p') plus any statistic L that is linear in the pairs not touching a fixed vertex
v (in particular the linear perturbation from conditioning on pairs touching K, for v outside K). Split the star of v as y = (y_1, y_2) with
y_1 the pairs from v to A and y_2 the pairs from v to B (A, B a partition of the other vertices, |A| = m, |B| = n - 1 - m), and let Z be the
A-B pairs. Then
    |E e^(i theta (T + L))|^2 <= D(theta) := E_{Z, y_1, y_1'} prod_{u in B} |q + p' e^(2 i theta a_u)|,   a_u = sum_{w in A} Z_{uw} (y_1,w - y_1',w),
[Auditor, run 88: ERROR. The factor 2 is wrong: Q(y) = sum_{u<w} y_u y_w X_uw contains each pair {u, w} once, so the cross term of Q(y_1, y_2) - Q(y_1', y_2) is sum_{u in B} y_2,u a_u and the bound is D'(theta) = E prod_{u in B} |q + p' e^(i theta a_u)| (= D(theta / 2)). Counterexample to the display as stated: n = 3, p' = 1/2, theta = pi/2: |phi|^2 = 50/64 = 0.78125 > D = 0.75. With D' the bound is NOT vacuous at theta = pi (at p' = 1/2, D'(pi) = Pr[all a_u even] = 2^(-|A|) + (1 - 2^(-|A|)) 2^(-|B|)), so readings (b), (c), the Consequence and C1297 (b) below change: see 'Auditor revision (run 88)', Lemmas DEC1' and DEC1''. Also the hypothesis on L does not cover the perturbation from conditioning on pairs touching K (it has terms linear in the star of v); DEC1' allows them.]
q = 1 - p', y_1' an independent copy of y_1.
Proof. Condition on all pairs other than y. T + L = Q(y) + (terms not involving y), with Q(y) = sum_{u<w} y_u y_w X_uw (triangles through v);
the linear statistic L does not involve y (v not in its pairs). Cauchy-Schwarz over y_2: |E_y e^(i theta Q)|^2 <= E_{y_2} |E_{y_1} e^(i theta Q)|^2 =
E_{y_1, y_1', y_2} e^(i theta (Q(y_1, y_2) - Q(y_1', y_2))); in the difference the terms depending on y_2 only cancel and the cross terms give
theta sum_{u in B} y_2,u a_u (the A-B part) plus terms in y_1, y_1' only; averaging over the independent y_2,u gives, after writing the cross terms as 2 theta sum_u y_2,u a_u (each A-B triangle through v counted from both
[Auditor, run 88: the rewriting 'as 2 theta sum_u y_2,u a_u' in the line above is the error: there is no symmetric double count, the sum over u < w lists each triangle through v once.]
sides of the symmetric form), prod_u |q + p' e^(2 i theta a_u)|. Take absolute values and average over the
conditioning. []
Computation (experiments/s41/r1308_decoupling.py; p' = 1/2, |A| = (n - 1)/2, 4000 samples; -log D / n):
    n = 30:  theta = 0.03: 0.001; 0.1: 0.008; 0.3: 0.057; 1: 0.202; pi/3: 0.201; pi/2: 1.456; 2: 0.207; pi: -0.000 (D = 1.00);
    n = 60:  0.002, 0.015, 0.092, 0.206, 0.204, 3.803, 0.215, -0.000;
    n = 120: 0.003, 0.025, 0.149, 0.209, 0.203, 4.917, 0.218, -0.000.
[Auditor, run 88: by D(theta) = D'(2 theta) the columns are values of the correct bound D' at 2 theta (0.06, 0.2, 0.6, 2, 2 pi/3, pi, 4, 2 pi). The column 'pi/2' (1.456, 3.803, 4.917) is a Monte Carlo artefact: exactly, D(pi/2) = D'(pi) = 2^(-|A|) + (1 - 2^(-|A|)) 2^(-|B|), i.e. -log D / n = 0.310, 0.328, 0.337; the event y_1 = y_1' (probability 2^(-|A|)) is not seen by 4000 samples.]
Reading. (a) For theta bounded away from 0 and pi, D(theta) <= exp(-0.2 n) (rate about 0.20 to 0.22, stable in n): superpolynomial decay,
uniformly in the linear perturbation. (b) For small theta, -log D grows like theta^2 n^2 (at theta = 0.03, n = 120: 0.37 total, with
theta^2 n^2 = 13), so decay sets in only for theta >= n^(-1 + delta): the single-vertex star has fluctuations of order n, not sigma_T of
order n^2. (c) At theta = pi the bound is vacuous (D = 1): the decoupling doubles the frequency (2 theta = 2 pi), so the parity
E (-1)^T is not controlled; at theta = pi/2 the rate is largest (2 theta = pi).
Consequence for C1296 (ii): int over theta in [n^(-1+delta), pi - n^(-1/2+delta)] of |phi(theta)| / theta is at most exp(-c n^(2 delta)) log n, far
below n^(-2). Remaining: C1297 (a) the range [theta_1, n^(-1+delta)] with theta_1 about n^(-2) polylog, to be handled by a cumulant
(Gaussian) expansion of log phi or by decoupling over many vertices at once; (b) a neighbourhood of theta = pi, where the parity of the
triangle count must be shown to be nearly unbiased (|E(-1)^(T+L)| small) by a decoupling that does not double the frequency (e.g. a
second-order Gowers-type bound for the GF(2) cubic T mod 2).
Literature: Gilmer-Kopparty (2016) use decoupling of this kind together with a separate treatment of small theta; the bias of low-degree
GF(2) polynomials is the subject of Gowers-norm estimates (e.g. Viola-Wigderson); not checked for the conditioned triangle count.

Bearing. Direct: C1296 (ii) holds for the triangle count on most of [theta_1, pi] with superpolynomial decay, uniformly in the linear
perturbation that the conditioning on pairs touching K introduces; the remaining ranges are explicit (C1297).
## Auditor revision (2026-12-07, second AI audit, run 87: Sections 160 to 164, rounds 1300 to 1304)
Scope: Sections 160 to 164 (R353 DISJ, F190, C1293, R354 DIFF-Phi and Lemma SUB, R355 EDGE, R356 BIN-DIFF, R357 DEG-EDGE, the
large-|K| reduction, the closing summary of item 72), read completely. Sections 165 onward are NOT covered. Original text unchanged
except for one bracketed annotation (Section 163, step (ii)). Script: audits/scripts/audit_r1300_r1304_count_thresholds.py (about
3.5 minutes; modes disj, diffphi, mob, bindiff, hprime, edge, deg, bigk). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass
of run 87.
1. Section 160, Lemma DISJ (R353): no gap found (identity confirmed exactly on 300 random instances). F190: the argument is correct
   (the pair variables are local parts of influence 1, the active ones are the absent pairs of E(K)).
2. Section 161, Lemma DIFF-Phi (R354): no gap found. The hypothesis R > max Phi is used (control in the script). The constant of
   the Corollary, |Tail_{v_0}(F)| <= 2^(v_0) C(|K|, v_0) max |F| for an arbitrary real F on subsets of K, is correct: the tail equals
   F(K) [|K| >= v_0] + sum_{|U| < v_0} F(U) (-1)^(v_0 - |U|) C(|K| - |U| - 1, v_0 - |U| - 1), and
   C(k, u) C(k - u - 1, v_0 - u - 1) <= C(k, v_0) C(v_0, u).
3. Section 163, Lemma BIN-DIFF (R356): the statement stands; four steps of the proof need a correction (small gap, repaired here).
   (a) Step (ii): on the window [x, x + j], y - M p' ranges up to |z| sigma + j, so |H'(y)| <= C (|z| sigma + j) / sigma^2 + O(1 / sigma^2)
   <= C (1 + |z| + sqrt(j)) / sigma (use j / sigma^2 <= sqrt(j) / sigma for j <= sigma^2). The bound C (1 + |z|) / sigma of the text is
   false for j > sigma (1 + |z|): at z = 0, j = sigma^2 / 4, p' = 1/2, |H'(x + j)| = 0.25 while (1 + |z|) / sigma = 1 / sigma (script,
   mode hprime). Put A_1 = C (1 + |z| + sqrt(j)) / sigma in step (iii); the rest is unchanged and the final bound is the stated one.
   (b) Step (ii): |psi^(m-1)(u)| <= C (m - 2)! u^(-(m-1)) is not uniform in m: exactly
   |psi^(k)(u)| = k! sum_{i >= 0} (u + i)^(-(k+1)) <= (k - 1)! u^(-k) (1 + k / u), and the factor 1 + k / u is unbounded for k > u.
   The extra term contributes sum_{m >= 2} (m - 1)! t^m / (m! u^m) <= (t / u)^2 for t <= u / 2 to the exponent in (iii), which is
   <= C t^2 / sigma^4: harmless.
   (c) Step (iii): with y + 1, M - y + 1 >= sigma^2 / 2 on the window (c = 1/2), the Cauchy radius must satisfy t <= sigma^2 / 4, while
   t = j / A with A >= sqrt(j) / sigma only gives t <= sigma^2 / 2. Take A = max(A_1, 2 sqrt(j) / sigma): then t <= sigma sqrt(j) / 2 <=
   sigma^2 / 4. This changes C only.
   (d) Step (iv): log-concavity of phi gives a lower bound for phi(xi) between integers, not an upper bound. The claim holds for a
   different reason: xi is within distance 1 of an integer point x + i of the window, so phi(xi) <= phi(x + i) e^(max |H'|) and
   max |H'| <= C (1 + |z| + sqrt(j)) / sigma <= C' because |z| <= sigma / 4 and j <= sigma^2 / 4.
   Test (mode bindiff, exact integer arithmetic, every j <= sigma^2 / 4 and |z| <= sigma / 4, p' = 1/2, 1/3, 1/10, 9/10, M up to
   1600): the effective constant stays below 0.64; without the sqrt(j) term it grows with j (5.6 at M = 1600), so the sqrt(j) of
   the statement cannot be dropped in a bound of the form C^j (it is the hypothesis LLT' of Section 162 with C_j = C^j that would
   be false, not BIN-DIFF).
4. Section 162 and 163, Proposition EDGE (R355): no gap found, with three reading notes. (a) (Delta^j w)_1 is, up to sign, the
   j-th difference of the binomial probabilities at x = theta - c - 1 - j, so BIN-DIFF is applied on the window [x, x + j] ending
   at theta - c - 1. (b) 'e^(-z^2/2) / sigma' stands for the binomial point probability at theta; it is the Gaussian value up to a
   constant only for |z| = o(sigma^(1/3)). The comparison of the two sides does not need this: both contain a binomial point
   probability, of Bin(M, p') on one side and Bin(N - 1, p') on the other, at points differing by O(|K|^2), and their ratio is
   exp(O((1 + |z|) |K|^2 / sigma)). (c) For |z| above sigma / polylog the requirement follows from the trivial bound
   |E Tail| <= 2^(v_0) E[C(|K|, v_0)] Pr[f non-constant] against the allowance tau / (2N), as the text indicates.
   Test (mode edge): the exact conditional expectation of the tail divided by Pr[B = theta] sigma^(-(ceil(v_0/2) - 1)) stays
   bounded for M = 400 to 25600, v_0 = 3 to 6, z = 0, 1, 3 (and does not tend to 0 for v_0 = 5: the order is attained).
5. Section 164: large-|K| reduction: no gap found. Proposition DEG-EDGE (R357): no gap found, two notes on (c). The displayed
   ratio omits the factor (1 + |z|)^(C v_0) present in (a), (b); and BIN-DIFF needs j <= sigma_S^2 / 4 for all j < |S cap E(K)| <=
   C(L, 2), i.e. sigma_S^2 >= 2 L^2 = O(log^2 n) (covered by '|S| >= polylog', but it is this condition that fixes the polylog
   together with the convergence of the series in j). In (c) no factor 2^(v_0) C(|K|, v_0) is needed: C(Phi_S, j + 1) is the number
   of (j + 1)-sets of absent pairs of S inside E(U), a sum of monomials, and its tail is the number of those sets spanning at
   least v_0 vertices. Test (mode deg): the conditional tail of a degree gate divided by Pr[B = d] sigma^(-(v_0 - 2)) is bounded.
Verdicts: R353, R354, R355, R357: second AI audit: no gap found. R356: second AI audit: gap repaired (proof steps (ii) to (iv);
statement unchanged).

## 169. Round 1309: the parity of the triangle count is exponentially unbiased (Lemma PAR, R361)

Lemma PAR (R361). Let T be the triangle count of X ~ G(n, 1/2) and L any integer statistic of the pairs not touching a vertex v (e.g. the
linear perturbation from conditioning on pairs touching K, v outside K). Let X' be the graph on the m vertices that the free part of the star
of v can reach (m = n - 1 without conditioning, m = n - 1 - |K| when the pairs from v to K are fixed). Then
    |E (-1)^(T + L)| <= E_{X'} 2^(-rank_GF(2)(A(X')) / 2) <= C 2^(-m/2),
with A(X') the adjacency matrix of X' over GF(2) and an absolute constant C.
Proof. Condition on all pairs not in the free star y of v. Then T + L = (terms not involving y) + Q(y) + l(y), where Q(y) = sum_{u<w} y_u y_w X'_uw
(triangles through v) and l is linear (triangles through v and a fixed pair from v to K). Over GF(2), Q + l is a quadratic form whose
polar bilinear form is A(X'), an alternating matrix; the Gauss sum gives |E_y (-1)^(Q(y) + l(y))| = 2^(-rank/2) or 0 (y uniform on {0, 1}^m).
For the second inequality: the number of alternating m x m matrices over GF(2) of rank m - 2k (or m - 1 - 2k) is at most
2^(C(m,2)) 2^(-k(2k - 1) + O(k)) (MacWilliams' count of alternating matrices by rank), so sum_k Pr[corank >= 2k] 2^(k) converges. []
Computation (experiments/s41/r1309_parity_bias.py). (A) Exact E(-1)^T for n = 3..8 (one-vertex reduction, all graphs): 0.75, 0.5,
0.21875, 0.0898438, 0.0247803, 0.00805664, against 2^(-(n-1)/2) = 0.5, 0.354, 0.25, 0.177, 0.125, 0.0884 (the true bias decays faster than the
bound). (B) Monte Carlo (400 samples) of E 2^(-rank/2) for m = 9, 19, 39, 79 (and m = 5, 15, 35, 75, i.e. 5 vertices removed): ratio to
2^(-m/2) between 1.598 and 1.697 in all eight cases, i.e. C is about 1.7.
Consequence for C1297 (b). At theta = pi exactly, |phi(pi)| <= 1.7 2^(-(n - |K| - 1)/2): the parity obstruction feared in Section 168 does not
[Auditor, run 88: with the corrected DEC1 (factor theta, not 2 theta) there is no gap near pi at all: Lemma DEC1'' of 'Auditor revision (run 88)' gives |phi(theta)|^2 <= 2 exp(-c n^(2 delta)) on the whole range n^(-1+delta) <= |theta| <= pi. The sentence 'DEC1 applies with 2 theta = 2 pi + 2 eta' rests on the wrong factor. Lemma PAR itself is correct (exact constant: sup_m 2^(m/2) E 2^(-rank/2) = 1.6460) and sharper at theta = pi; C1297 (b) is void, only C1297 (a) remains.]
exist. For theta = pi + eta with |eta| >= n^(-1+delta), DEC1 (R360) applies with 2 theta = 2 pi + 2 eta and gives the same decay as at small
theta = eta. What remains near pi is |eta| < n^(-1+delta), where neither argument applies directly; heuristically
E e^(i(pi + eta) T) is close to E(-1)^T times a Gaussian factor plus terms of size 2^(-c n). C1297 (b) is narrowed to this window.
Literature: Gauss sums of quadratic forms over GF(2) (e.g. Lidl-Niederreiter, Finite Fields, Ch. 6); MacWilliams, 'Orthogonal matrices
over finite fields' (1969) for the number of alternating matrices of given rank.

Bearing. Direct: the only arithmetic (mod 2) obstruction for the triangle-count characteristic function is excluded with an exponential
rate, uniformly in the conditioning on pairs touching K; the remaining Fourier gaps for triangle thresholds are two windows of width
n^(-1+delta), around 0 and around pi.

## 170. Round 1310: two-level gates; the first non-cancelling signed tail at n = 60 (computation)

Gates (experiments/s41/r1310_two_level.py). G2 = [some vertex x has deg x >= d AND tri(x) >= t] (an OR over vertices of an AND of two
count thresholds of different statistics at the same vertex); G3 = [at least 3 vertices x have deg x >= d AND tri(x) >= t]. Both are
polynomial-size monotone circuits and neither is a plain count threshold. Parameters: n = 60, p' = 1/2, kappa = 6, v_0 = 5, 8000 samples,
d = 35 (median of the 5th largest degree), t = 355 for G2 and 313 for G3 (one above the medians of the relevant order statistics of tri(x)
over vertices with deg >= d). Only (W, K) with f non-constant on subsets of K were expanded.
Output:
    G2: Pr[non-constant] = 0.1406, Pr[tail != 0] = 0.09425, N E[tail] = -232.5 (se 46.5), N E|tail| = 631.7;
    G3: Pr[non-constant] = 0.1541, Pr[tail != 0] = 0.1115,  N E[tail] = -73.23 (se 76.3), N E|tail| = 857.3.
Reading. G3's signed tail is within 1 standard error of 0 (|E| / E|.| = 0.085). G2's signed tail is 5.0 standard errors from 0 and 37
percent of its absolute tail: the first function in items 70-73 whose signed tail does NOT cancel at the tested size. Two explanations
compete. (a) Lemma COMP (R345): at the critical vertex x in K both thresholds (degree, monomials {x, a}; triangles at x, monomials of size
2 and 3 containing x) are active simultaneously, so the order is ceil(v_0/t) - 2 or less, i.e. at most 1 at v_0 = 5 instead of 2 or 3; a
genuine but polynomially decaying signed tail is predicted, and it should shrink relative to the allowance as n grows (sigma's grow).
(b) The joint law of (deg x, tri(x)) is strongly correlated (tri(x) is about deg(x)^2 / 4), so the AND of the two thresholds is close to a
threshold of a single statistic along the correlation direction, and the effective threshold law may be less smooth at n = 60.
No conclusion about C1282 or C1293 can be drawn from one size; the test that decides between 'slow cancellation' and 'obstruction' is the
scaling of N E[tail] relative to the allowance with n (C1298).
Literature: no prior computation of this kind was found; the composition loss is Lemma COMP (Section 148), with the audit-86 correction
to activity bounds (auditor Lemma ACT').

Bearing. Direct (warning): a two-level gate built from an AND of two correlated count thresholds at one vertex shows a signed tail at 37
percent of the absolute tail at n = 60. If this does not decay relative to the allowance, it is a counterexample candidate for C1282 among
polynomial-size monotone circuits (with the CT68' structure), and the signed route would need the higher layers handled differently.

## 171. Round 1311: scaling test for G2 (computation); the order loss of composite gates and the role of v_0 (C1299)

Computation (experiments/s41/r1311_g2_scaling.py; G2 = [exists x: deg x >= d and tri(x) >= t], thresholds at matched quantiles as in
Section 170, kappa = 6, influence I(G2) estimated from 3000 random pairs; allowance in units 1/N is tau (1 + Delta I) with tau = 1,
Delta = 0.1):
    n = 40, v_0 = 5 (d = 23, t = 159, 12000 samples): I = 17.94, N E[tail] = -55.57 (se 26.3), N E|tail| = 456.4, allowance 2.79;
    n = 60, v_0 = 5 (Section 170, 8000 samples):       N E[tail] = -232.5 (se 46.5), N E|tail| = 631.7;
    n = 80, v_0 = 5 (d = 46, t = 612, 5000 samples):   I = 25.28, N E[tail] = -124.5 (se 93.7), N E|tail| = 814.6, allowance 3.53;
    n = 60, v_0 = 7 (d = 35, t = 353, 8000 samples):   I = 23.01, N E[tail] = 90.27 (se 186), N E|tail| = 1395, allowance 3.3.
Reading. (i) At v_0 = 5 the signed tail is negative at all three sizes (2.1, 5.0 and 1.3 standard errors), with |E| / E|.| = 0.12, 0.37, 0.15:
no decay with n is visible over 40 to 80, and the combined evidence (three negative values, one at 5 se) indicates a genuine non-cancelling
part at v_0 = 5. (ii) At v_0 = 7 (n = 60) the signed tail is consistent with 0 (0.5 se) while the absolute tail doubles. (iii) At these n
neither the signed nor the absolute tails are within the allowance (ratios 20 to 35 in absolute value, with large errors), as for every
function tested in items 70-73 at small n; the allowance comparison is not informative below n of order 10^3.
Interpretation. This matches Lemma COMP (R345): at the critical vertex the gate is an AND of two simultaneously active thresholds (degree:
monomials {x, a}; triangles at x: monomials of size 2 and 3 containing x), so the cancellation order drops by one per active threshold;
v_0 = 5 leaves order at most 1 (not enough), v_0 = 7 restores it. G2 is therefore not a counterexample to C1282 (which allows a constant
v_0 chosen for the circuit), but it shows that the required v_0 grows with the number of simultaneously active thresholds at one vertex.
Conjecture C1299 (v_0 versus composition). For a monotone circuit in which at most k count thresholds (of independent statistics in the
sense of Lemma ONE / Section 153) are simultaneously active at a typical (W, K), the signed-tail requirement holds with v_0 >= t (k + 2).
For C1282 at polynomial size this needs k = O(1) at typical (W, K); circuits whose critical vertices see unboundedly many independent
statistics (deep compositions of distinct counts at the same vertex) would need v_0 growing with depth, which CT68' does not allow
(constant v_0). Whether polynomial-size circuits can force k to grow is now the sharp form of the general-gate question.

Bearing. Direct: the first non-cancelling signal (G2 at v_0 = 5) is explained by the composition order loss and disappears at v_0 = 7; the
general-circuit question becomes how many independent count statistics can be simultaneously active at one vertex of K (C1299).

## Auditor revision (2026-12-07, second AI audit, run 88: Sections 165 to 169, rounds 1305 to 1309)
Scope: Sections 165 to 169 (F191, R358 CHF, C1295, the computation of 166 read but not rerun, R359 MESO and its Fourier form, C1296,
R360 DEC1, C1297, R361 PAR), read completely. Sections 170, 171 (computations, C1298, C1299) are NOT covered. Original text unchanged
except for six bracketed annotations (Sections 167, 168, 169). Script: audits/scripts/audit_r1305_r1309_fourier_triangle.py (about
45 s; modes chf, tmb, win, dec, rate, par). Details: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, pass of run 88.

Findings. R358 (CHF), R361 (PAR), Lemma MESO proper (the two displayed bounds of R359): second AI audit: no gap found. The Fourier
form of the window error (Section 167, part of R359): false as displayed, repaired below (two more terms; consequence unchanged).
R360 (DEC1): ERROR in the statement (factor 2 theta; counterexample n = 3), repaired below (DEC1'); the numerical readings (a), (b)
are replaced by a proved rate (DEC1''), and the gap near theta = pi (C1297 (b)) disappears.

Corrected Fourier form of the window error (replaces the display of Section 167). Let Z be integer-valued with characteristic function
phi, G' integrable with integrable g-hat(theta) = int G'(y) e^(i theta y) dy, 0 < theta_1 <= pi. Then
    sup_{a, 0 <= l <= X} |Pr[a < Z <= a + l] - (G(a + l) - G(a))|
      <= (1/2 pi) [ X int_{|theta| <= theta_1} |phi - g-hat| + (X/2) int_{|theta| <= theta_1} |theta| |g-hat|
                    + pi int_{theta_1 <= |theta| <= pi} (|phi| + |g-hat|) / |theta| + 2 int_{|theta| > pi} |g-hat| / |theta| ].
Proof. Pr[a < Z <= a + l] = (1/2 pi) int_{-pi}^{pi} phi(theta) D(theta) d theta with D(theta) = sum_{a < y <= a + l} e^(-i theta y), and
G(a + l) - G(a) = (1/2 pi) int_R g-hat(theta) C(theta) d theta with C(theta) = int_a^(a + l) e^(-i theta y) dy. On [-pi, pi]:
|D| <= min(l, pi / |theta|), |C| <= min(l, 2 / |theta|), and |D - C| <= l |theta| / 2 (each term e^(-i theta y) differs from
int_(y-1)^y e^(-i theta s) ds by at most |theta| / 2). Write phi D - g-hat C = (phi - g-hat) D + g-hat (D - C) on |theta| <= theta_1,
bound |phi D| + |g-hat C| on theta_1 <= |theta| <= pi, and |g-hat C| <= 2 |g-hat| / |theta| for |theta| > pi. []
The term (X/2) int |theta| |g-hat| is the difference between a sum over integers and an integral (of size l sup |G''| / 2); it is not an
artefact: for Z = Bin(M, 1/2), G its Gaussian approximation, theta_1 = pi, X = 5, 10, 20 and M = 400, 1600, 6400 the left side is
5.97e-3, 2.97e-3, 1.48e-3, the right side as originally displayed 1.25e-4, 3.1e-5, 7.8e-6, the corrected right side 8.08e-3, 4.01e-3,
2.00e-3 (script, mode win; a second counterexample with right side exactly 0 is the lattice law with the Fejer density).
Consequence for Section 167: for G Gaussian (or Edgeworth) of scale sigma_T the additional terms are at most X / (2 pi sigma_T^2) (1 + o(1)),
i.e. kappa^2 n / n^4, far below the required 1 / (sigma_T polylog) = n^(-2) / polylog. The requirements (i), (ii) of C1296 are unchanged.
(Replacing G(x) by G(x + 1/2) removes the term to first order, if a sharper form is ever needed.)

Lemma DEC1' (auditor; corrected and extended form of R360). Let v be a vertex and A, B disjoint sets of other vertices, |A| = m. Let
y = (y_1, y_2) be the pairs from v to A and to B and Z the A-B pairs; assume the coordinates of (y, Z) are independent Bernoulli(p') and
that y is independent of all the other pairs (which may have any law, e.g. be fixed). Let
    S = Q(y) + sum_{u in A u B} lambda_u y_u + M,   Q(y) = sum_{u < w in A u B} y_u y_w X_uw,
where the lambda_u and M are arbitrary real functions of the pairs other than y. Then for all real theta
    |E e^(i theta S)|^2 <= D'(theta) := E_{Z, y_1, y_1'} prod_{u in B} |q + p' e^(i theta a_u)|,   a_u = sum_{w in A} Z_uw (y_1,w - y_1',w).
This covers the triangle count of G(n, p') conditioned on all pairs touching K, v outside K, A u B = V \ (K u {v}): triangles {v, u, k}
with k in K give lambda_u = sum_k y_k X_uk (fixed star pairs y_k), all triangles not through v and any statistic of pairs not touching
v go into M.
Proof. Condition on all pairs other than y. Q(y) = Q_A(y_1) + Q_B(y_2) + sum_{u in B} y_2,u sum_{w in A} Z_uw y_1,w (each pair {u, w}
with u in B, w in A occurs once). The factor e^(i theta (Q_B(y_2) + sum_{u in B} lambda_u y_2,u + M)) does not depend on y_1 and has
modulus 1, so by Cauchy-Schwarz over y_2
    |E_y e^(i theta S)|^2 <= E_{y_2} |E_{y_1} e^(i theta (Q_A(y_1) + sum_{w in A} lambda_w y_1,w + sum_{u in B} y_2,u sum_w Z_uw y_1,w))|^2
      = E_{y_1, y_1'} [ e^(i theta (terms in y_1, y_1' only)) E_{y_2} e^(i theta sum_{u in B} y_2,u a_u) ]
      <= E_{y_1, y_1'} prod_{u in B} |q + p' e^(i theta a_u)|.
Average over the conditioning (|E W|^2 <= E |W|^2); the right side depends on the other pairs only through Z. []
Exact check (script, mode dec): n = 3 to 6, p' = 1/2, 1/3, 2/3, with and without random integer perturbations on the pairs off v and
on the star of v, 48 values of theta: no violation of DEC1'; the original display is violated at n = 3 (25 of 48 grid points).

Lemma DEC1'' (auditor; proved rate for D'). In the setting of DEC1', for |theta| <= pi,
    D'(theta) <= exp(-p' q m / 4) + exp( -p' q |B| (1 - exp(-2 (p' q)^2 m theta^2 / pi^2)) ).
Proof. Given (y_1, y_1') let s be the number of w in A with y_1,w != y_1',w; s is Bin(m, 2 p' q). Given (y_1, y_1') the a_u, u in B, are
independent and identically distributed, each a sum of s independent terms +- Z_uw, so |E e^(i theta a_u)| = |q + p' e^(i theta)|^s =
(1 - 2 p' q (1 - cos theta))^(s/2) =: rho <= exp(-p' q s (1 - cos theta)) <= exp(-2 p' q s theta^2 / pi^2) (1 - cos theta >= 2 theta^2 / pi^2
on [-pi, pi]). Since |q + p' e^(i x)|^2 = 1 - 2 p' q (1 - cos x), Cauchy-Schwarz gives E |q + p' e^(i theta a_u)| <=
(1 - 2 p' q (1 - Re E e^(i theta a_u)))^(1/2) <= (1 - 2 p' q (1 - rho))^(1/2) <= exp(-p' q (1 - rho)). Hence
E[prod_u | y_1, y_1'] <= exp(-p' q |B| (1 - rho)); on {s >= p' q m} this is the second term, and Pr[s < p' q m] <= exp(-p' q m / 4)
(Chernoff, mean 2 p' q m). []
Checks (script, mode rate): exact D' for n = 5, 6 (p' = 1/2, 1/3, 2/3): max D' / bound = 0.546; Monte Carlo for n = 30, 60, 120: bound
holds. The bound is far from sharp in the constant (rate about 0.03 n against observed 0.2 n) but is a proof.
Consequence (replaces readings (a) to (c) and the Consequence of Section 168, and the Consequence of Section 169). For constant p' and
|A|, |B| >= n/3: |phi(theta)|^2 <= e^(-c n) + exp(-c min(n, n^2 theta^2)) for ALL |theta| <= pi, uniformly in the conditioning on
pairs touching K and in the perturbation. So int_{n^(-1+delta) <= |theta| <= pi} |phi(theta)| / |theta| d theta <= exp(-c n^(2 delta)) log n:
C1296 (ii) holds on the whole of [n^(-1+delta), pi] (proved, not only computed), there is no exceptional neighbourhood of pi, and
C1297 (b) is void. What remains of C1296 (ii) is C1297 (a) only: the range [theta_1, n^(-1+delta)]; and C1296 (i) is untouched.

Remarks (MINOR). (1) Section 165: after conditioning on the pairs touching K the extra terms are linear in the outside pairs only for
H with at most 3 vertices (triangle, path); for larger H (K4 with one vertex in K: X_ku X_kw X_kz x_uw x_uz x_wz) they are polynomials
of degree up to e(H) - delta(H), so C1295 as worded ('linear statistic') describes the triangle case only. (2) Section 165: the
sentence after Lemma CHF needs max w >= c / sigma, true when sigma^2 is the variance. (3) Section 167, Lemma MESO: the Taylor argument
gives the single term m = ceil(v_0 / t) (remainder form), which is smaller than the displayed sum; the truncated Moebius bound is used
for real-valued functions, where it reads |Tail(h)| <= 2^(v_0) C(|K|, v_0) sup |h| (checked for |K| <= 40). (4) Section 167: I(g) is
of order N n p'^2 / sigma_T, see the annotation. (5) Section 169: the exact constant is sup_m 2^(m/2) E 2^(-rank/2) = 1.6460 (odd m
tend to 1.6460, even m to 1.6234; MacWilliams' formula checked against all alternating matrices for m <= 6); 'the true bias decays
faster than the bound' compares with 2^(-(n-1)/2) without the constant, which the exact values exceed at n = 3, 4 (0.75 > 0.5,
0.5 > 0.354); against E 2^(-rank/2) (0.75, 0.5625, 0.398, 0.289, 0.202 for n = 3..7) the statement holds. (6) Section 168 table: the
column theta = pi/2 is a Monte Carlo artefact, see the annotation.
## 172. Round 1312: three statistics at one vertex (G4, computation); probability-weighted accounting of active thresholds (C1299 refined)

Computation (experiments/s41/r1312_g4.py; G4 = [exists x: deg x >= d AND tri(x) >= t AND c4(x) >= u], c4(x) the number of 4-cycles through x,
n = 40, p' = 1/2, kappa = 6, 20000 samples per row, thresholds at matched quantiles: d = 23, t = 146 or 147, u = 2878 to 2927):
    v_0 = 5: Pr[tail != 0] = 0.1588, N E[tail] = -97.11 (se 46.2, 2.1 se), N E|tail| = 807.5, |E| / E|.| = 0.120;
    v_0 = 7: 0.1208, 66.73 (se 123, 0.5 se), 1855, 0.036;
    v_0 = 9: 0.0597, 225.9 (se 436, 0.5 se), 2871, 0.079.
Reading. With three statistics at one vertex, v_0 = 7 already suffices (consistent with 0), whereas C1299's literal bound t (k + 2) with
t = 4 (4-cycle monomials) and k = 3 would ask for v_0 >= 20. The effective number of independent active statistics is smaller: degree,
triangles and 4-cycles at x are all driven by the star of x (tri(x) and c4(x) are, to first order, functions of deg(x) and of the
neighbourhood's edge count), which is Lemma ONE's 'rank' effect (Section 153), and only thresholds that are still unsatisfied and within
reach of the pairs inside K are active.
Probability-weighted accounting (heuristic). At a critical vertex x in K, a threshold i of statistic Y_i is active only if Y_i is within the
reach r_i of the added pairs (r_i = O(kappa) for degree, O(kappa n) for triangles at x, ...) below its threshold, an event of relative
probability about r_i / sigma_i given the other conditions (sigma_i the standard deviation of Y_i). Each extra simultaneously active
threshold costs one order of cancellation, i.e. a factor of order sigma_i / r_i in the signed tail, and gains the probability factor r_i /
sigma_i: the two balance. So the contribution of configurations with k active thresholds is of the same order for every k, and a gate that
is an AND of k_total thresholds at one vertex has signed tail at most about k_total times the single-active case, not exponentially worse.
For k_total = O(log n) this is a polylogarithmic loss, absorbed by the allowance's polylog freedom (tau = (log N)^(o(1)) is borderline:
a loss of log n factors exceeds (log N)^(o(1)), so the accounting must be sharpened to constant loss, or tau relaxed).
Conjecture C1299 (refined). For a polynomial-size monotone circuit, at a typical (W, K) the signed tail decomposes over the set A of active
thresholds at the critical vertices, each configuration contributing O(polylog) times the single-threshold signed tail (which is small by
R357 / R359 / R361 type results), with sum over A of the contributions O(polylog) times the single-threshold scale; C1282 then holds with a
polylog-relaxed tau. The rank of the active statistics (not their number) governs the order, as G4 shows.
Literature: no prior treatment of this accounting found; the balance 'probability of activity times lost order' is analogous to the
counting in Janson-type inequalities, not a cited result.

Bearing. Direct: three correlated statistics at one vertex cancel at v_0 = 7; the feared growth of v_0 with the number of statistics does not
appear because activity is rare and the statistics share their source; the remaining quantitative question is whether the per-
configuration loss is O(1) or polylog (affects tau only).

## 173. Round 1313: alignment with audit run 88; the balance lemma for degree-type ANDs (Lemma BAL, R362); synthesis of item 73 (first part)

Alignment. Registry rows R358-R361 aligned with audit run 88: R358 and R361 no gap found; R359's Fourier form of the window error repaired
(two extra terms, consequence unchanged); R360's factor corrected (D'(theta) = D(theta / 2)) with the auditor's DEC1' (any linear
perturbation) and DEC1'' (|phi(theta)|^2 <= e^(-c n) + exp(-c min(n, n^2 theta^2)) for all |theta| <= pi), which removes the near-pi gap: C1297
(b) is settled by DEC1'' and only C1297 (a), the window theta in [theta_1, n^(-1+delta)], remains for triangle thresholds.

Lemma BAL (R362; activity balances lost order for degree-type ANDs). Let x in K, S_1, ..., S_k disjoint vertex classes, Abar_i the absent
pairs from x to K cap S_i (m_i of them), and f(U) = [x in U] prod_{i=1}^{k} [|U cap Abar_i| >= r_i] with thresholds r_i drawn independently with
laws w^(i) (the degree of x into S_i outside K is binomial, independent over i). Then
    sum_r prod_i w^(i)_(r_i) Tail_{v_0}(f) = sum over (V_1, ..., V_k), V_i nonempty inside Abar_i, 1 + sum_i |V_i| >= v_0, of prod_i (Delta^(|V_i| - 1) w^(i))_1,
and with BIN-DIFF (R356), max w^(i) <= C / sigma_i and sigma_i = sigma for all i:
    |weighted tail| <= (C k)^(C v_0) sigma^(-(v_0 - 1)) polylog,
which is the order of the single-threshold case (k = 1: (1/sigma) sigma^(-(v_0 - 2))).
Proof. The factors depend on disjoint coordinates, so the Moebius transform of f is delta_{x} times the product of the threshold
transforms mu_i(V_i) = (-1)^(|V_i| - r_i) C(|V_i| - 1, r_i - 1); averaging each over r_i gives (Delta^(|V_i|-1) w^(i))_1 (the per-set form of
Lemma DIFF: sum_r w_r (-1)^(m - r) C(m - 1, r - 1) = (Delta^(m-1) w)_1 for m >= 1). A set V_i of size 1 contributes (Delta^0 w^(i))_1 = w^(i)_1 <= C / sigma
(the 'activity probability' of threshold i); a set of size m_i contributes sigma^(-(m_i - 1)) times C / sigma. The total power is
sum_i (|V_i| - 1) + k = sum_i |V_i| >= v_0 - 1. The number of tuples is at most (k + 1)^(v_0) times binomial factors in |K| = O(log n). [] [Auditor, run 89: identity verified exactly (k = 2, 3); no gap found. MINOR: (i) the identity as displayed needs every r_i >= 1; if threshold i is already met with probability W0_i (r_i <= 0), terms with V_i empty and weight W0_i appear (script, mode bal); they have the same total power and the bound is unchanged. (ii) All V_i must be nonempty, so for k > v_0 - 1 the leading order is sigma^(-k), smaller than stated. (iii) 'polylog' is (C log n)^(O(v_0)) and uses BIN-DIFF on its window (|z| <= sigma/4, j <= sigma^2/4), with the factor (1 + |z| + sqrt(j))^j. See item 1 of the run 89 revision.]
So each additional active threshold costs one order of the finite differences and pays exactly one factor 1/sigma of activity
probability: the balance of Section 172 is exact for degree-type ANDs, and an AND of k such thresholds loses only a factor (C k)^(C v_0),
polylogarithmic for k = O(log n) and constant for k = O(1).

Synthesis of item 73 (first part; completed in round 1314).
Proved (all PENDING AUDIT): count thresholds with binomial laws satisfy the signed-tail requirement C1282 (R354-R357); for triangle-count
thresholds the requirement is reduced by MESO (R359) to Fourier bounds, of which the range |theta| >= n^(-1+delta) is settled by DEC1''
(auditor) and the parity question by R361, leaving the window [theta_1, n^(-1+delta)] (C1297 (a)); ANDs of degree-type thresholds at one
vertex lose no order (R362).
Explained by computation: two- and three-statistic gates at one vertex (G2, G4) cancel at v_0 = 7, failing at v_0 = 5 as Lemma COMP predicts.
Open: C1293 (what count structure a general gate has when restricted to subsets of K), C1297 (a), C1299 for statistics that are not
binomial or not independent, and the tau question (polylog losses against tau = (log N)^(o(1))).
Bearing. Direct: the signed-tail route is now proved for count-threshold gates and their ANDs at one vertex; the general-circuit gap is
structural (C1293) plus the small-theta window for subgraph counts.

## 174. Round 1314 (item 73, last round): the small-theta window by cumulants (Lemma CUM, R363); pequalnp recheck; closing summary of item 73

Lemma CUM (R363). Let T be the triangle count of G(m, p') (or T plus a linear perturbation with coefficients bounded by O(log n), as after
conditioning on pairs touching K), sigma^2 = Var T (of order m^4). There is c = c(p') > 0 such that for |theta| <= c / m,
    |log E e^(i theta T) - i theta E T + sigma^2 theta^2 / 2| <= sigma^2 theta^2 / 4,   hence |phi(theta)| <= exp(-sigma^2 theta^2 / 4).
Proof. T is a sum of N = C(m, 3) indicators (plus O(m^2) bounded linear terms) with a dependency graph of maximal degree D = O(m) (triples
sharing a pair; pairs sharing a vertex for the linear part). By the Feray-Meliot-Nikeghbali bound, |kappa_r(T)| <= 2^(r-1) r^(r-2) N D^(r-1) A^r
with A = O(log n) for the perturbed version. So for r >= 3, |kappa_r| |theta|^r / r! <= C (C' m |theta| log n)^(r-2) m^4 theta^2 e^r / r^2, while
sigma^2 >= c'' m^4; summing over r >= 3 gives at most sigma^2 theta^2 / 4 once |theta| <= c / (m log n) (c / m without perturbation). [] [Auditor, run 89: GAP in the perturbed case, repaired and strengthened. With a uniform bound A = O(log n), A^r = A^2 A^(r-2): the display drops the factor (log n)^2, and the argument as written needs |theta| <= c / (m (log n)^3). Repair: put Y_tau = 1_tau + sum_{e in tau} a_e X_e / (m - 2); then T + L = sum_tau Y_tau, |Y_tau| <= 1 + 3 max|a_e| / (m - 2) <= 2, same dependency graph, so the lemma holds for |theta| <= c / m in the perturbed case as well (needs a_e >= 0 or |a_e| <= (m - 2) p'^2 / 2 for sigma^2 >= c m^4). See item 2 of the run 89 revision.]
Consequence for C1297 (a). With DEC1'' (|phi|^2 <= e^(-c n) + exp(-c min(n, n^2 theta^2)), audit run 88) and CUM, |phi(theta)| <= n^(-C) holds for
|theta| <= c / (n log n) only where sigma^2 theta^2 >= C log n (i.e. |theta| >= sqrt(C log n) / n^2, so the Gaussian region near theta_1 is fine),
and for |theta| >= C sqrt(log n) / n by DEC1''. The remaining window is
    c / (n log n) <= |theta| <= C sqrt(log n) / n,
a window of logarithmic width around 1/n, where neither the cumulant series (it diverges for n |theta| log n of order 1) nor single-star [Auditor, run 89: with the repaired CUM the remaining window is c / n <= |theta| <= C sqrt(log n) / n; C1300 is still open.]
decoupling (its exponent n^2 theta^2 is O(log n)) gives the needed n^(-2-epsilon). This is C1300; it is exactly the range Gilmer and
Kopparty treat with an additional argument (decoupling over many vertices, exponent of order n^4 theta^2 / polylog), so C1300 is expected to
hold by their method.
Literature: Feray, Meliot, Nikeghbali, Mod-phi convergence I: normality zones and precise deviations (Springer Briefs, 2016), bound on
cumulants for sums with a dependency graph (Theorem 9.8 there; restated as Theorem 34 of 'Mod-phi convergence II', arXiv 1705.10485).

pequalnp recheck (round 1314): FETCH_HEAD 4db4bf9, unchanged since round 1254; no new material.

Closing summary of item 73 (rounds 1305-1314; completes the synthesis of Section 173). Results: R358 (CHF), R359 (MESO, Fourier form
repaired by audit 88), R360 (DEC1, corrected by auditor DEC1' / DEC1''), R361 (PAR), R362 (BAL), R363 (CUM). Failed / corrected: F191
(matching conditioning), C1295 (replaced by C1296), C1297 (b) (closed by DEC1''). Computations r1306 (characteristic function), r1308
(decoupling), r1309 (parity), r1310-r1312 (two- and three-statistic gates G2, G3, G4). Open: C1293 (structure of general gates), C1296/C1300
(the window of logarithmic width around 1/n for triangle counts), C1299 for correlated statistics (G2, G4 cancel at v_0 = 7 numerically;
BAL covers independent degree-type thresholds), and the tau question (polylog losses). Status of the route: milestone B <= (H1) + C1282 +
R295 + R337; C1282 proved for count thresholds with binomial laws and their degree-type ANDs; for triangle thresholds up to C1300; for
general circuits open (C1293). Item 74 opened.
Bearing: direct; the probability side of the signed-tail route is nearly complete for count thresholds; the structural side (which
circuits reduce to count thresholds) is now the main open problem.

## 175. Round 1315: the tau question (Lemma TAU, R364); the multivariate finite-difference identity (Lemma MDIFF, R365); count-threshold circuits (Theorem CTC, conditional)

The tau question. Section 84 (audit run 76) and OPEN_PROBLEMS C1228 already fix the scale: with planted cliques of size k = Theta(log n),
the edge-count threshold alone has advantage C(k, 2)(1 - p)/(Delta N) (auditor Lemma EW), so the planted-clique route can only serve the
per-slice target tau / N with tau = (log N)^(O(1)), which through Lemma SLC (R295) and Lemma SLS (R337) gives superpolynomial size with
log2 N - O(log log N) negations (milestone B', not milestone B; F172).
Lemma TAU (R364; bookkeeping). In CT68' (R341), replacing tau = (log N)^(o(1)) by tau = (log N)^(C) for a constant C changes the conclusion
from milestone B to milestone B' and nothing else: (SPR) with allowance tau (1 + Delta I(m)) / N gives per-slice advantage O(tau / N) for every
slice; R295 needs (1 - 2 eta)/T > tau / N with T = 2^(t+1), i.e. t <= log2 N - log2 tau - O(1) = log2 N - O(log log N); R337 keeps the slices
polynomial-size monotone circuits. [] Consequently every polylogarithmic loss in items 70-73 (BAL's (Ck)^(C v_0), the Hermite factors
(1 + |z|)^(C v_0), the kappa^(O(v_0)) factors) is harmless for milestone B', which is the strongest statement the planted-clique route can
give anyway (F172); for milestone B itself a different planted distribution is needed regardless of these losses.

Lemma MDIFF (R365; multivariate form of R354). Let Phi_1, ..., Phi_k be count statistics on subsets of K (monomials of size <= t) and w(r) any
weights on r in prod_i [1, R_i] (R_i > max Phi_i). Then
    sum_r w(r) Tail_{v_0}( prod_i [Phi_i >= r_i] ) = sum_{j in N^k} (Delta_1^(j_1) ... Delta_k^(j_k) w)(1, ..., 1) Tail_{v_0}( prod_i C(Phi_i, j_i + 1) ),
and the tail on the right vanishes unless t sum_i (j_i + 1) >= v_0.
Proof. Newton's formula in each coordinate: w(r) = sum_j prod_i C(r_i - 1, j_i) (Delta^j w)(1); sum_{r_i <= Phi_i} C(r_i - 1, j_i) = C(Phi_i, j_i + 1);
the product of the C(Phi_i, j_i + 1) has Moebius degree <= t sum (j_i + 1). []
Computation (experiments/s41/r1315_mdiff.py): identity exact on 12 random instances (k = 2, t = 2, |K| = 7, random integer weights), and
the low-order tails (t (j_1 + j_2 + 2) < v_0) vanish in all of them.
Reading. If the joint threshold law is smooth in the multivariate sense, |Delta^j w| <= C_j prod_i sigma_i^(-j_i) max w with max w of order
prod_i sigma_i^(-1) (a nondegenerate k-dimensional local law), then each term is of order prod_i sigma_i^(-(j_i + 1)), and with sigma_i >= sigma
the weighted tail is O(sigma^(-ceil(v_0 / t))): the same order for every k. This is BAL (R362) without independence: what is needed is a
joint local limit law of the k leaf statistics at the scale of their standard deviations, nondegenerate. For strongly correlated statistics
(degree and triangles at x, G2) the relevant sigma's are the principal standard deviations of the joint law; the smaller one (the
conditional spread of tri(x) given deg(x), of order n) governs, which explains why G2 needed v_0 = 7.

Theorem CTC (R366; count-threshold circuits, conditional). Let g = H(L_1, ..., L_a, G_1, ..., G_b) where H is a monotone formula, the L_i are
local parts (repair mass as in Lemma REM) and the G_j are thresholds of count statistics with monomials of size <= t. Assume (J) for every
subset S of the G_j active at a typical (W, K), the joint law of their threshold distances (conditionally on the pairs touching K) is
locally smooth and nondegenerate at scale sigma_S = min principal standard deviation, with |Delta^j w| <= C prod sigma_S^(-j_i) max w and
max w <= C sigma_S^(-|S|); and (A) the number of active G_j has an exponential moment: E C^|S| = O(1). Then the signed tail of g satisfies
|E Tail| <= polylog (sum over l of local remainders (R352)) + polylog E[sigma_S^(-ceil(v_0 / t))] , so C1282 holds (with tau polylog, Lemma TAU)
whenever sigma_S >= n^(epsilon) typically and v_0 >= t (2 / epsilon + 1).
Proof. LOCPAT (R351) splits off the local parts and their remainder (R352). On a fixed local pattern, H restricted to the global leaves is a
Boolean function of the active ones (ACT, R347); expand it multilinearly: each monomial is a product of thresholds, handled by MDIFF with
(J); inactive leaves are constant. Sum over monomials (at most 2^|S| of them) and over S with (A). [] [Auditor, run 89: sketch, checked for consistency only. MINOR, three points of statement: (i) (J) must hold conditionally on the local pattern l and on the values of the inactive leaves (the proof applies MDIFF inside each such pattern; the unconditional (J) does not imply it); (ii) the multilinear coefficients of H on S are integers of absolute value up to C(|S|, |S|/2), so the sum is at most 4^|S| terms and the constant C of (A) must exceed 4 times the constant of (J); (iii) the constant in |Delta^j w| <= C ... cannot be uniform in j (for binomial laws it grows like sqrt(j!)): assume it for j <= max Phi_i = polylog with C^j sqrt(j!), which suffices when sigma_S >= n^epsilon. Only (A) is used about activity, not R347 (c) (false in general, run 86). See item 3 of the run 89 revision.]
Bearing. Direct: the general-gate question is reduced to two explicit, checkable properties of the circuit's count-threshold gates
(joint smoothness (J), bounded activity (A)), with polylog losses absorbed at the milestone-B' scale. What CTC does not cover: gates that are
not count thresholds at all (C1293 proper).

## 176. Round 1316: classification of natural gates restricted to subsets of K; the 'neither' class is the clique-detection core (C1302)

For fixed (W, K), F(U) = g(W + E(U)) on subsets of K always has the form [Phi_W(U) >= r(W)] (Section 155). The relevant distinction is how
r(W) and Phi_W arise. Candidates (p' = 1/2, |K| = Theta(log n)):
(1) Razborov-type clique approximators (ORs of clique indicators on vertex sets of bounded size, after sunflower plucking): DNFs with
    bounded-support terms and polynomially many terms; LOCAL, covered by auditor ENC / ENC' (repair mass n^(-v_0 + o(1))).
(2) [W contains a k-clique] with k near the clique number 2 log2 n: deterministic threshold r = 1, Phi_W(U) = number of k-cliques completed by
    E(U) (cliques with some vertices in K and the rest common neighbours outside K). Minimal repairs can have up to k vertices inside K and
    the DNF has n^(Theta(log n)) terms: neither local (ENC' needs polynomially many terms) nor a count threshold with a random threshold.
    It is the planted-clique detector itself and has no polynomial-size monotone circuit (Razborov; Alon-Boppana).
(3) Global polynomial-time monotone properties (perfect matching, Hamiltonicity, connectivity, k-connectivity for constant k): at constant [Auditor, run 89: MINOR, Hamiltonicity is NP-complete, not known to be polynomial-time; the probability statement is correct for it (and for perfect matching when n is even).]
    p' they hold with probability 1 - exp(-Omega(n)), so F is constant at typical (W, K) (contribution negligible). Perfect matching also
    needs superpolynomial monotone circuits (Razborov 1985), so it is outside the class in any case.
(4) Thresholds of k-clique counts for constant k: count thresholds (Lemma GEO-Phi / MDIFF), covered by Theorem CTC under (J), (A).
(5) Extreme-statistic thresholds (max degree, max triangle count at a vertex, their ANDs and ORs): count thresholds at the critical vertex
    (Sections 143-172), covered.
Observation (the 'neither' class). A gate escapes both mechanisms exactly when its restriction at typical (W, K) is a deterministic-
threshold DNF (r = 1, no averaging) whose minimal repairs inside K have >= v_0 vertices and whose number of potential minimal repairs is
superpolynomial: a clique-like detector. For such gates the signed tail is the probability that a large repair is completed inside K, i.e.
the gate's own advantage at detecting the planted structure. So C1293 for polynomial-size circuits contains, as its core, the statement
that polynomial-size monotone circuits cannot contain clique-like detectors with non-negligible planted advantage, at precision tau / N.
This is circular with the target only in appearance: it is a statement about individual gates (sub-circuits), each of which is itself
a polynomial-size monotone circuit, but at the same time it is the average-case monotone hardness of planted clique at very fine
precision. The known results are much weaker in precision: Rossman (SIAM J. Comput. 43 (2014)) shows that the average-case monotone
complexity of k-clique on G(n, p) at the threshold density is n^(k/4 + O(1)), via quasi-sunflowers, i.e. constant advantage is impossible for
small circuits; the milestone-B' route needs advantage at most polylog / N.
Conjecture C1302 (quasi-sunflower approximation at fine precision). Every monotone circuit of size N^(O(1)) agrees, outside an event of
probability polylog / N under both G(n, p') and the planted law, with a function whose restrictions to subsets of K at typical (W, K) are
local (encoding bound) or count-threshold combinations satisfying (J), (A). With R366 this gives C1282 at the milestone-B' scale.
Literature: Rossman, The monotone complexity of k-clique on random graphs (SIAM J. Comput. 43 (2014) 256-279) and his thesis (MIT 2010);
Razborov (1985) for perfect matching; Friedgut-Kalai / Bourgain for sharp thresholds (Section 149).

Bearing. Direct and clarifying: the general-gate question C1293 is equivalent, at its core, to a fine-precision average-case monotone lower
bound for planted-clique-like detectors; the existing quasi-sunflower technique is the natural tool, and the precision gap (constant
advantage in Rossman versus polylog / N needed here) is the real difficulty of the route, now isolated.

## 177. Round 1317: precision of the approximation method; what C1302 needs from robust sunflowers (C1303)

Literature check. Razborov's approximation method, in the robust-sunflower form of Rossman (SIAM J. Comput. 2014) and Cavalar-Kumar-
Rossman (Algorithmica 84 (2022) 3655-3685, using the Alweiss-Lovett-Wu-Zhang bounds), replaces every gate of a monotone circuit by an
approximator (a DNF of terms of size <= w) and charges each gate an error eps measured under the test distributions; a circuit of size s
then agrees with its approximator outside probability s eps under each test law. The robust-sunflower lemma lets eps be chosen freely,
at the price of approximators with up to (C w log(1/eps))^w terms (the ALWZ-type bound on set systems without an eps-robust sunflower).
Precision needed for C1302. C1302 asks for agreement outside probability polylog / N under G(n, p') (density mixture) and under the planted
law, for every circuit of size s = N^c. With per-gate error eps this needs s eps <= polylog / N, i.e. eps = N^(-c-1) polylog: an
inverse-polynomial per-gate error of arbitrary fixed degree. The method allows this: take log(1/eps) = O(log n); the approximators then
have at most (C w log n)^w terms.
What the approximators must satisfy. For C1302 the approximator must be 'local' in the sense of the encoding bound at the milestone-B'
scale: the signed (or absolute) U-expansion tail of a DNF with L terms whose minimal repairs inside K are large must be O(polylog / N).
Auditor Corollary ENC' (Section 135 revision) handles L <= N^c terms of support n^(o(1)) via the truncation L (e s a)^(j_0) with j_0 = 2c + 5.
Robust-sunflower approximators have L = (C w log n)^w terms; for w = O(log n) this is n^(O(log log n)) (quasi-polynomial), so the
truncation exponent must be j_0 = Theta(log log n), and ENC' then gives L (e s a)^(j_0) + n^(o(1)) a^(v_0) with a^(v_0) = n^(-v_0 + o(1)) for constant
v_0, and L (e s a)^(j_0) = n^(O(log log n)) n^(-j_0 (1 - o(1))): small once j_0 >= C log log n. The encoding count N(k, q) of ENC with
k = v_0 C(j_0 - 1, 2) = Theta((log log n)^2) and q = C(s, 2) is n^(o(1)) only if (q + 1)^k = exp(O((log log n)^2 log s)) is n^(o(1)), true for [Auditor, run 89: MINOR, the count of ENC' is (2^(k+1) (q + 1)^k)^k, of logarithm k^2 log q = O((log log n)^4 log s); Section 178 uses the correct exponent.]
s = n^(o(1)). So the approximator side is plausibly within reach for term sizes w = O(log n) and supports s = polylog, i.e. for the regime
where the planted clique has k = Theta(log n) vertices.
The real gap. Approximation methods prove lower bounds by showing that the approximator ERRS on one test law (it cannot detect the planted
clique); here we need more: that the approximator's distinguishing advantage between the density-matched null and the planted law is at
most polylog / N. For local DNFs with polynomially many terms this is the content of items 68-70 (encoding, (H2') for DNFs) and of the
first-moment condition (R339); for quasi-polynomial DNFs it is C1303 below. If C1303 holds, C1302 follows for circuits of size N^(O(1)) whose
approximators are local, and the remaining global parts are count thresholds (R366).
Conjecture C1303 (quasi-polynomial ENC'). For monotone DNFs with L <= n^(C log log n) terms, each of support at most C log n vertices, the
signed U-expansion tail at kappa = Theta(log n) is O(polylog / N) at the milestone-B' scale, uniformly.
Literature: Cavalar-Kumar-Rossman 2022 (robust sunflowers in monotone lower bounds; abstract read via search); Alweiss, Lovett, Wu, Zhang,
'Improved bounds for the sunflower lemma' (STOC 2020); Rossman 2014. The exact per-gate error formula of these papers was not read
(web fetch not approved); the estimate above uses the standard form 'eps-robust sunflower free systems of w-sets have at most
(C w log(1/eps))^w members'.

Bearing. Direct: the precision gap between known average-case monotone bounds (constant advantage) and C1302 (polylog / N) is not a gap in
the approximation step (inverse-polynomial per-gate error is affordable) but in the analysis of the approximators, which here must be shown
nearly indistinguishable at precision polylog / N; for quasi-polynomial local DNFs this is the encoding-type statement C1303, within the
tools of items 68-70.

## 178. Round 1318: quasi-polynomial ENC' (Lemma QENC, R367) and where the CLIQUE DNF breaks it

Input (auditor Corollary ENC', audit run 83, Section 135 revision; taken as stated). For a monotone DNF D with L terms of support at most s
vertices, j_0 >= 2, b = C(j_0 - 1, 2), k = v_0 b, q = C(s, 2), rho = (1 - p')/p':
    Pr[B'_{v_0}(D)] <= L (e s a)^(j_0) + (2^(k+1) (q + 1)^k)^k max(1, rho)^k a^(v_0),   a = kappa / n.
Lemma QENC (R367). Let kappa = O(log n), s <= n^(o(1)), v_0 >= 3 fixed, and choose j_0 = ceil(log L / ((1 - o(1)) log n)) + 4. Then
    Pr[B'_{v_0}(D)] <= n^(-3) + exp(O(v_0^2 j_0^4 log s)) n^(-v_0 + o(1)),
so Pr[B'_{v_0}(D)] = n^(-v_0 + o(1)) + n^(-3), and the first-moment quantity (**) E[2^(v_0) C(|K|, v_0) 1_{B'}] is O(polylog / n^3) (well inside the
milestone-B' allowance of order n^(-2) / polylog), whenever
    v_0^2 j_0^4 log s = o(log n),   i.e.   log L = o( log n (log n / log s)^(1/4) / sqrt(v_0) ).
In particular every DNF with L <= n^(C log log n) terms of support s <= (log n)^(C) satisfies it (j_0 = O(log log n), j_0^4 log s =
O((log log n)^5) = o(log n)).
Proof. e s a = n^(-1 + o(1)), so L (e s a)^(j_0) <= exp(log L - j_0 (1 - o(1)) log n) <= n^(-4 (1 - o(1))) <= n^(-3) by the choice of j_0. In the second
term, log[(2^(k+1)(q + 1)^k)^k max(1, rho)^k] = O(k^2 log q) = O(v_0^2 j_0^4 log s), which is o(log n) under the stated condition, giving the
factor n^(o(1)). For (**), E[C(|K|, v_0) | B'] = polylog since |K| <= L' = O(log n) outside an event of probability n^(-5) (Section 164). [] [Auditor, run 89: arithmetic checked, no gap found given ENC'. MINOR: (i) for v_0 = 3 the quantity (**) is n^(-3 + o(1)), not O(polylog / n^3): the factor exp(O(v_0^2 j_0^4 log s)) is exp(Theta((log log n)^5)) in the main example, not polylogarithmic; the comparison with the allowance n^(-2) / polylog is unaffected; for v_0 >= 4 the claim holds. (ii) The statement is asymptotic only: with j_0 >= 5 the encoding count is at least n^(17) at n = 10^1000 for s = 8 and exceeds n^(v_0) for every n <= 10^1000 in the cases tried (script, mode qenc). See item 4 of the run 89 revision.]
Where the CLIQUE DNF breaks. For CLIQUE_k with k = Theta(log n) (the planted size), L = C(n, k) = n^(Theta(log n)) and s = k: the choice of j_0
forces j_0 = Theta(log n), and then (i) the encoding count is exp(Theta(v_0^2 (log n)^4 log log n)) = n^(omega(1)), so the second term is useless,
and (ii) j_0 exceeds what the truncation can use: terms have only s = k = Theta(log n) support vertices, so the event 'some term has j_0
support vertices in K' is the planted clique being found. Both factors fail exactly at the planted-clique scale, as they must (CLIQUE_k
detects the planted clique). The threshold of QENC, log L = o(log n (log n / log s)^(1/4)), separates the quasi-polynomial approximators of
Section 177 (log L = O(log n log log n)) from the clique DNF (log L = Theta(log^2 n)) by a margin of (log n)^(3/4) / polyloglog.
Consequence. C1303 holds (modulo ENC', which is an auditor result taken as stated) for robust-sunflower approximators with w = polylog-size
terms and L = n^(O(log log n)) terms. Hence C1302 reduces to: (1) the robust-sunflower approximation of every polynomial-size monotone
circuit by DNFs with n^(O(log log n)) terms of polylog support, up to an inverse-polynomial per-gate error under BOTH the null mixture and the
planted law, with (2) the non-local remainder of the approximation being count thresholds (R366). Point (1) is the classical approximation
step at a new precision and for the planted law; whether the approximator's term count can be kept at n^(O(log log n)) while the per-gate
error is N^(-c-1) is the quantitative crux (C1304).
Literature: approximation method term counts (Rossman 2014; Cavalar-Kumar-Rossman 2022; ALWZ 2020): the bound (C w log(1/eps))^w with
log(1/eps) = O(log n) and term size w (in pairs) gives (C w log n)^w terms, i.e. log L = w log(C w log n); QENC needs this to be o(log n (log n / log s)^(1/4)), true for w <= (log n)^(5/4 - epsilon);
this is checked in C1304.

Bearing. Direct: the encoding side of C1302 is settled for quasi-polynomial local DNFs (R367), with an explicit margin to the clique DNF; the
remaining crux is the term count of fine-precision approximators (C1304).

## 179. Round 1319: a vertex-based encoding count (sketch) and why it does not widen QENC toward the clique scale (F192)

Vertex-based count (sketch). In Lemma ENC the encoding is W -> W' = W + G with G a set of at most k = v_0 C(j_0 - 1, 2) pairs, and the
decoding guesses pair sets (traces t cap G), giving N <= exp(O(k^2 log q)) = exp(O(v_0^2 j_0^4 log s)). Alternative: encode W -> W' = W + E(U)
with U the union of at most v_0 minimal repairs (|U| <= m = v_0 j_0 vertices) and sum over the absent set A inside E(U) with weights rho^|A|
instead of guessing it. Decoding U by the same Phase A / Phase B branching but over VERTEX traces V(t) cap U (at most 2^s choices per step,
at most m steps, one new vertex per step) gives a count
    N_V <= 2^(O(m s)) (1 + rho)^(C(m, 2)) = exp(O(v_0 j_0 s + v_0^2 j_0^2)).
(This is a sketch: the branching must be re-checked with W unknown during decoding, as in the auditor's proof; it is recorded only to
compare ranges.)
Comparison. With j_0 = log L / log n + O(1):
    pair-based (R367): needs v_0^2 j_0^4 log s = o(log n);   vertex-based: needs v_0 j_0 s + v_0^2 j_0^2 = o(log n).
The vertex-based count is better only when s << j_0^3 log s, i.e. for small supports; for supports s = Theta(log n) (the relevant scale for
approximators of polynomial-size circuits that try to imitate clique detection) it needs j_0 s = o(log n), i.e. L = n^(o(1)), which is [Auditor, run 89: MINOR, since j_0 >= 5 always, j_0 s = o(log n) is impossible for s = Theta(log n) whatever L is: the vertex-based count gives nothing at that support, not even for L = n^(o(1)); F192 holds a fortiori. The count N_V is a sketch and was not audited.]
WORSE than R367 (which allows L = n^(C log log n) for s = Theta(log n)). For the CLIQUE_k DNF (s = Theta(log n), log L = Theta(log^2 n)) both
counts fail by large margins (pair-based: j_0^4 log s = Theta(log^4 n log log n); vertex-based: j_0 s = Theta(log^2 n)).
F192 (recorded in FAILED_APPROACHES.md): improving QENC's range by counting vertex sets instead of pair sets does not help in the critical
regime s = Theta(log n); QENC's condition log L = o(log n (log n / log s)^(1/4)) stands as the working range, with margin (log n)^(3/4) /
polyloglog below the clique DNF.

Bearing. Calibration: the encoding side cannot easily be pushed closer to the clique scale; the margin (log n)^(3/4) must be enough, which
puts the burden on C1304: fine-precision approximators of polynomial-size circuits must have log L <= (log n)^(5/4 - epsilon).

## Auditor revision (2026-12-07, second AI audit, run 89: Sections 172 to 178, rounds 1312 to 1318)

Scope: Sections 172 to 178 as of commit f748fb0 (R362 BAL, R363 CUM, R364 TAU, R365 MDIFF, R366 CTC, R367 QENC; C1299 refined, C1300,
C1302, C1303, C1304). Original text kept; seven bracketed annotations '[Auditor, run 89: ...]' were inserted. Section 179 (round 1319)
arrived during the run and is not audited. Full pass: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 89); script:
audits/scripts/audit_r1312_r1318_bal_cum_mdiff_qenc.py. This is an AI audit of the same model family as the author, not an independent
human review.

1. Section 173, Lemma BAL (R362): second AI audit: no gap found. The identity was verified exactly for class sizes (3, 3), (2, 4),
   (2, 2, 2), (1, 2, 3), all v_0, random integer weights. Three points of wording. (a) The display assumes r_i >= 1 for every i. If
   threshold i is already met with probability W0_i = Pr[r_i <= 0], the Moebius transform of the factor [|U cap Abar_i| >= r_i] is 1 at
   the empty set, and the identity reads: sum over (V_1, ..., V_k), V_i inside Abar_i possibly empty, 1 + sum |V_i| >= v_0, of
   prod_i c_i(V_i), c_i(empty) = W0_i, c_i(V) = (Delta^(|V| - 1) w^(i))_1 otherwise (verified, mode bal). The power of 1/sigma is still
   sum_i |V_i| >= v_0 - 1, so the bound is unchanged. (b) With all r_i >= 1 every V_i is nonempty, so the leading order is
   sigma^(-max(k, v_0 - 1)): for k >= v_0 the weighted tail is smaller than stated, never larger. (c) The estimate uses BIN-DIFF
   (R356) in its window: integer x = M p' + z sigma with |z| <= sigma / 4 and j <= sigma^2 / 4, bound C^j ((1 + |z| + sqrt(j)) / sigma)^j
   max Pr; with |z| <= C sqrt(log n) (outside probability n^(-5)), j <= |K| = O(log n) and m_i <= |K|, the sum over all tuples is at
   most (C log n)^(C v_0) sigma^(-(v_0 - 1)) for k <= v_0 - 1: this is the meaning of 'polylog'.

2. Section 174, Lemma CUM (R363): second AI audit: gap repaired (perturbed case); the unperturbed case has no gap.
   The gap. With variables bounded by A the cited bound is |kappa_r| <= 2^(r-1) r^(r-2) N (D + 1)^(r-1) A^r, and
   N D^(r-1) A^r = m^4 A^2 (C m A)^(r-2). The display in the proof keeps (C' m |theta| log n)^(r-2) but drops A^2 = (log n)^2; with it,
   the sum over r >= 3 is <= sigma^2 theta^2 / 4 only for |theta| <= c / (m (log n)^3), not c / (m log n).
   Repair (stronger than the statement). Let L = sum_e a_e X_e over the pairs e of the m vertices, a* = max |a_e|. Every pair lies in
   m - 2 triples, so T + L = sum_tau Y_tau with Y_tau = 1_tau + (1 / (m - 2)) sum_{e in tau} a_e X_e, |Y_tau| <= A := 1 + 3 a* / (m - 2).
   Y_tau depends only on the three pairs of tau, so the dependency graph is the one of the unperturbed count (N = C(m, 3),
   D = 3 (m - 3)), and |kappa_r(T + L)| <= 2^(r-1) r^(r-2) N (D + 1)^(r-1) A^r with A <= 2 as soon as a* <= (m - 2) / 3, in particular for
   a* = O(log n). Variance: for independent X_e, Var f >= sum_e Var E[f | X_e], and E[T + L | X_e] = const + ((m - 2) p'^2 + a_e)(X_e - p'),
   so sigma^2 >= p' q' sum_e ((m - 2) p'^2 + a_e)^2 >= c m^4 if a_e >= 0 (the case of the application: a_e counts common neighbours in K)
   or |a_e| <= (m - 2) p'^2 / 2. Convergence: the cumulant series converges absolutely on |theta| < c' / m and equals log phi there
   (phi is entire and equals exp of the series near 0, hence on the disc). Therefore:
   Lemma CUM' (auditor). For T + L as above with a_e >= 0, a* <= (m - 2) / 3, there is c = c(p') > 0 with
       |log E e^(i theta (T + L)) - i theta E(T + L) + sigma^2 theta^2 / 2| <= sigma^2 theta^2 / 4 for |theta| <= c / m.
   Checks (mode cum, exact rationals, p' = 1/2, m = 4, 5, 6, a_e in {0..3} random): the cumulant bound with A = 1 + 3 a* / (m - 2) holds
   for r = 2..8, the variance bound holds, and the displayed inequality holds for m theta up to 3.
   Consequence. The window left for C1297 (a) is c / n <= |theta| <= C sqrt(log n) / n (not c / (n log n) <= ...); C1300 keeps its
   meaning and is still open; the sentence 'the cumulant series diverges for n |theta| log n of order 1' should read 'for n |theta| of
   order 1'. The cited theorem (Feray, Meliot, Nikeghbali) was used from memory in the standard form above and not opened.

3. Section 175. Lemma TAU (R364): no gap found in the slice count (t <= log2 N - log2 tau - O(1) from R295 with T = O(2^t)); the
   clause 'and nothing else' was not rechecked against every use of tau = (log N)^(o(1)) inside CT68 (scope limit).
   Lemma MDIFF (R365): second AI audit: no gap found; identity verified by an independent implementation for k = 2 (monomials of
   size <= 3, coefficients 1 or 2), k = 3, and the vanishing of the low-order tails on 6 instances; the author's script reproduces
   (12 instances). The sum over j is finite (terms with j_i >= Phi_i vanish), so w need not be extended.
   Theorem CTC (R366, conditional): the proof is a sketch; second AI audit: no gap found in the reduction, with three points of
   statement that a use of the theorem must respect: (a) hypothesis (J) is needed conditionally on the local pattern l of LOCPAT and
   on the values of the inactive leaves (conditioning on a pattern changes the joint law of the threshold distances; MDIFF is applied
   inside one pattern); (b) the multilinear expansion of H on the active set S has integer coefficients of absolute value up to
   C(|S|, floor(|S|/2)), so 'at most 2^|S| monomials' costs up to 4^|S| in total and the constant in (A) must be taken accordingly;
   (c) the constant of (J) cannot be uniform in j; C^j sqrt(j!) for j <= polylog is what binomial-type laws give and is enough.
   The 'Reading' paragraph of MDIFF is heuristic (it also needs the sizes of Tail(prod C(Phi_i, j_i + 1)), which are polylog).

4. Sections 176 to 178. Section 176 and 177 are classification, conjectures (C1302, C1303) and literature; not audited as statements.
   Two MINOR corrections annotated (Hamiltonicity is not known to be polynomial-time; exponent k^2 log q of the encoding count).
   The bibliographic data (Rossman 2014; Cavalar, Kumar, Rossman 2022; Alweiss, Lovett, Wu, Zhang 2020) agree with the auditor's
   memory; no paper was opened. Lemma QENC (R367): second AI audit: no gap found, conditional on auditor Corollary ENC' (run 83,
   itself an AI argument; its bound is explicit in k and j_0, so j_0 growing with n is allowed). Arithmetic rechecked: first term
   n^(-4 (1 - delta)) with delta = log(e s kappa) / log n, <= n^(-3) once delta <= 1/4; second term exponent k (k + 1) log 2 +
   k^2 log(q + 1) + k log max(1, rho) = O(v_0^2 j_0^4 log s). Two MINOR: (a) for v_0 = 3, (**) is n^(-3 + o(1)) and not O(polylog / n^3);
   (b) the result is asymptotic in a strong sense: (log log n)^5 / log n is 9.0 at n = 10^6 and 12 at n = 10^1000, and the encoding
   count exceeds n^(v_0) for all n <= 10^1000 in the cases computed. Nothing numerical at feasible n should be inferred from R367.

5. Addendum of run 89 (second part). Section 179 (round 1319, F192): comparison of ranges only; one MINOR annotated (at support
   s = Theta(log n) the vertex-based condition fails for every L); the vertex-based count itself is a sketch and is not audited.
   Auditor Lemma ENC, Theorem ENC and Corollary ENC' (run 83 revision, Section 135, item 1), on which R367 rests, were reread step
   by step by this run and the decoding procedure of the proof was implemented and run with the true G as oracle on every pair
   (W, G) for 12 monotone DNFs on the pairs of 5 vertices (audits/scripts/audit_enc_decoder.py): no assertion of the proof fails, the
   procedure stops with G_0 = G after at most |G| steps, and for fixed W' distinct (W, G) give distinct transcripts. second AI
   audit (second pass, same model family): no gap found. Observation, not a result: the count N(k, q) is extremely loose on these
   instances (at most 452 preimages of one W' against N = 1.15e18 for the 4-clique DNF), so the range of R367 is a property of the
   counting argument, not evidence about the true threshold.


## 180. Round 1320: parameters of the approximation method; the mismatch is the density, not the term count (F193); count-threshold approximators (C1305)

Literature (via search). Razborov (1985) and Alon-Boppana (1987): an (m, l)-approximator is an OR of at most m clique indicators on vertex sets
of size at most l; the tests are k-cliques (positive) and (k - 1)-colourings (negative); the lower bound n^(Omega(sqrt k)) uses l about
sqrt(k) and sunflower size p (Jukna, Boolean Function Complexity, Ch. 9; Cavalar-Kumar-Rossman 2022, Section 1). Rossman's robust sunflowers
(SIAM J. Comput. 2014) replace the colouring negatives by G(n, p) below the k-clique threshold (sparse p = n^(-2/(k-1))); a family of l-sets
with more than l! (2 log(1/eps) / p)^l members contains a (p, eps)-robust sunflower (as quoted in Cavalar-Kumar-Rossman). Blasiok-Meierhofer
(CCC 2025) treat G(n, p) negatives against planted beta-cliques with alpha beta < n^(1 - delta) / log n, again at sparse p.
Term count is not the problem. For per-gate error N^(-c-1) on the positive side one needs l + 1 >= 2c + O(1) (the planted set contains a
given l + 1 set with probability about (k / n)^(l+1)), and on the negative side a sunflower size p' of order (c log n)/log log n; then
m <= l! (p')^l = (log n)^(O(c)), so log L = O(c log log n) with term support s = l = O(c): deep inside QENC's range (R367).
The density is the problem (F193). At constant density p' = 1/2 every fixed set of l = O(1) vertices spans a clique with constant probability
2^(-C(l, 2)), and small cliques are everywhere in G(n, 1/2). The approximation steps of Razborov / Alon-Boppana / Rossman (discarding terms
larger than l at AND gates, plucking sunflowers at OR gates) are accurate only because, under their negative tests (colourings, or G(n, p)
below the l-clique threshold), small clique indicators are rare. At p' = 1/2 discarding a term T_1 cup T_2 of size > l changes the gate on
the NULL law with probability of order 2^(-C(l+1, 2)) = Omega(1) for l = O(1), and plucking a sunflower's petals (each present with
constant probability) changes the gate with probability bounded below unless the sunflower has n^(Omega(1)) petals. So the per-gate error
under G(n, 1/2) is constant, not N^(-c-1), for clique-indicator approximators of bounded support; and with support l = Theta(log n) (where
indicators become rare at density 1/2) the term count is n^(Theta(log n)), outside QENC (Section 178). Either way the classical approximation
method does not give C1304 at constant density. [Auditor, run 90: MINOR, two points. (i) What is shown is that the classical ERROR ANALYSIS gives no bound below a constant at density 1/2 (the discarded term T_1 cup T_2 is true with probability between 2^(-C(2l, 2)) and 2^(-C(l+1, 2)), an upper bound on the change); a lower bound on the error of every clique-indicator approximator is not proved, so F193 reads 'the classical analysis fails', not 'the per-gate error is constant'. (ii) p' denotes the sunflower size in the term-count paragraph and the density afterwards. The quoted robust-sunflower bound was not checked against the source.]
What the right approximators must be. At constant density the gates of a polynomial-size circuit see counts (how many small cliques, how
many edges, degrees), not single small cliques; the natural approximators are thresholds of count statistics (Sections 147-175), for which
Theorem CTC (R366) and Lemma QENC (R367) already give the signed-tail bound.
Conjecture C1305 (count-threshold approximation; replaces C1304 at constant density). Every monotone circuit of size N^c is approximated,
with per-gate error N^(-c-1) under both the density-matched null and the planted law, by bounded Boolean combinations of thresholds of count
statistics with monomials of bounded size (satisfying (J), (A)) and local DNFs inside QENC's range.
Literature: Jukna, Boolean Function Complexity (Springer 2012), Ch. 9 (Razborov / Alon-Boppana approximators); Blasiok-Meierhofer, Hardness
of clique approximation for monotone circuits (CCC 2025); Cavalar-Kumar-Rossman (2022).

Bearing. Direct (negative for the classical tools, positive for the direction): the term-count side of C1304 is fine, but the classical
approximators fail at constant density; the approximation step must use count-threshold approximators, which is a new kind of
approximation method (C1305) and the crux of the route at the milestone-B' scale.

## 181. Round 1321: condition (A) fails for a majority of subset majorities (F194, computation); mean-field collapse of many active gates (C1306)

Computation (experiments/s41/r1321_active_gates.py). Inner gates [|E(S_i) cap X| >= theta_i], S_i a uniformly random half of the vertices,
theta_i one above the median; outer gate a threshold over the inner gates (a polynomial-size monotone circuit of depth 2 in threshold gates,
polynomial size as monotone circuits by sorting networks). Inner gate i is active at (W, K) iff 0 < theta_i - |E(S_i) cap W| <= number of absent
pairs of E(K cap S_i). With kappa = ln n, 300 samples:
    n = 60,  m = 60 gates:   mean active 2.017, Pr[>= 1] = 0.620, Pr[>= 2] = 0.437, max 11;
    n = 60,  m = 600:        23.783, 0.813, 0.800, max 146;
    n = 120, m = 120:        3.293, 0.740, 0.550, max 20;
    n = 120, m = 1200:       30.550, 0.890, 0.880, max 213;
    n = 240, m = 240:        4.193, 0.813, 0.683, max 32.
The mean number of active inner gates is proportional to m (each inner gate is active with probability about reach / sigma, reach of order
kappa^2 and sigma of order n), so for m = n^(1+delta) gates it is n^(delta) polylog, unbounded.
F194 (recorded in FAILED_APPROACHES.md): condition (A) of Theorem CTC (R366) (exponential moment of the number of active count-threshold
gates) fails for natural polynomial-size circuits (majorities of polynomially many subset-edge-count majorities); the bounded-combination
form of C1305 is false as stated. [Auditor, run 90: OK, reproduced by an independent implementation (audits/scripts/audit_r1320_r1324_pool_active.py active: mean 1.99 at n = m = 60, 2.99 at n = m = 120, i.e. about 0.12 to 0.13 (ln n)^2). Remark: (A) fails already for m = n gates, not only for m = n^(1+delta): the mean grows like (ln n)^2 and the empirical exponential moments are E 2^|S| = 71.5, E 4^|S| = 1.9e5 at n = 60 and 595, 2.4e7 at n = 120.]
Why this is not fatal: mean-field collapse. All inner gates are thresholds of restrictions of ONE kind of statistic: given K, gate i depends
on U only through Phi_{P_i}(U) = number of absent pairs of E(U cap P_i), P_i = S_i cap K, and there are at most 2^|K| = n^(O(1)) patterns P.
Within a pattern P the number of satisfied gates is F_P(Phi_P(U)) with F_P(x) = #{i : P_i = P, r_i <= x} an empirical distribution function of
the (independent, smooth) thresholds r_i; summing over P, the outer gate sees Psi(U) = sum_P F_P(Phi_P(U)), and its own threshold is
[Psi(U) >= T - (number of inner gates satisfied at W)]. When many gates share a pattern, F_P(x) concentrates around its mean m_P G_P(x)
with G_P a smooth distribution function (Lemma BIN-DIFF scale), so Psi(U) = sum_P m_P G_P(Phi_P(U)) + fluctuations, a smooth function of a
bounded number of count statistics (the Phi_P with large m_P) plus a noise term, and the outer threshold law is that of a sum of m weakly
dependent indicators (smooth, sigma of order sqrt(m)).
Conjecture C1306 (mean-field form of C1305). The approximation in C1305 may use unboundedly many active gates provided that, level by level,
the gates' restrictions to subsets of K are thresholds of a bounded number of distinct count statistics (up to patterns P that are rare),
and the next level sees them through empirical distribution functions that concentrate; the signed tail then reduces, via MDIFF (R365) and
MESO (R359), to finite differences of the smooth mean functions plus fluctuation terms of relative order m_P^(-1/2).
Literature: concentration of empirical distribution functions (Dvoretzky-Kiefer-Wolfowitz inequality) is standard; the collapse of large
threshold circuits on random inputs to few effective statistics is in the spirit of mean-field analyses of threshold networks; no direct
reference for its use in vertex-moment expansions.

Bearing. Direct: the bounded-activity hypothesis (A) is false for natural circuits, but the failure comes with a mechanism (many gates on few
statistics) that keeps the structure count-like; C1306 replaces (A) by a mean-field condition.

## 182. Round 1322: test of the mean-field form (computation): many gates cancel, few gates do not

Computation (experiments/s41/r1322_majmaj_tail.py). g = [#{i : |E(S_i) cap X| >= theta_i} >= T] with m uniformly random half-subsets S_i,
theta_i one above the median of |E(S_i) cap X|, T one above the median number of satisfied inner gates; n = 40, p' = 1/2, kappa = 6, v_0 = 5,
12000 samples each; only (W, K) with f non-constant on subsets of K expanded:
    m = 40  (T = 20):  Pr[non-constant] = 0.1938, N E[tail] = -108.6 (se 35.7, 3.0 se), N E|tail| = 666.3, |E| / E|.| = 0.163;
    m = 400 (T = 184): Pr[non-constant] = 0.1945, N E[tail] = -42.18 (se 96.4, 0.4 se), N E|tail| = 1477,  |E| / E|.| = 0.029.
Reading. With m = 10 n inner gates the signed tail is consistent with 0 and only 3 percent of the absolute tail (which doubles), as the
mean-field picture of C1306 predicts: many inner gates on the same few pattern statistics make the outer gate a smooth function of those
statistics. With m = n the signed tail is 3.0 standard errors from 0 and 16 percent of the absolute tail: with few gates per pattern the
empirical distribution functions F_P do not concentrate, the outer gate is a genuine Boolean combination of several active thresholds, and
the composition loss of Lemma COMP (as in G2 at v_0 = 5) appears. So the two regimes of C1306 are visible: concentration (many gates) gives
cancellation, few gates fall back to the bounded-combination regime, where a larger v_0 is needed (G2: v_0 = 7 sufficed). [Auditor, run 90: ERROR in the reading (the two printed lines are reproduced exactly, with seed 1 for m = 40 and seed 2 for m = 400, each seed being a different random circuit). The contrast between m = 40 and m = 400 is not statistically supported. (a) Ten seeds each (12000 samples per seed): m = 40 gives z values -3.0, 0.2, 0.6, 1.5, 0.0, -1.6, -0.9, -0.2, -0.6, 0.3 (the quoted run is the only one beyond 1.6 se), pooled N E[tail] = -12.2 (se 13.8), pooled ratio 0.018 (noise 0.020); m = 400 gives pooled -25.0 (se 29.4), ratio 0.019 (noise 0.022); the mean of the per-seed ratios is 0.052 in both cases. (b) The same two circuits with fresh samples: seed-1 circuit, m = 40, 14 runs (168000 samples): N E[tail] = -28.7 (se 11.4, 2.5 se), ratio 0.041 (noise 0.016); seed-2 circuit, m = 400, 32 runs (384000 samples): -31.2 (se 16.4, 1.9 se), ratio 0.023 (noise 0.012). So the signed tails of the two circuits are equal within errors (about -30 in units of 1 / N); the ratio is smaller for m = 400 only because the absolute tail doubles, and the difference of the ratios, 0.018 (se 0.020), is not significant. The quoted 0.163 against 0.029 is a fluctuation of single runs. Also, the mean-field regime is not reached in this test: the number of patterns is 2^|K| >= 32 for |K| >= v_0 = 5, so m = 400 gives at most 12.5 gates per pattern (about 6 at |K| = 6) and F_P has relative fluctuations of order 0.3 to 0.4. Consequence: 'the two regimes of C1306 are visible' and 'first numerical support for the mean-field mechanism' (Bearing below) are withdrawn by this audit; what the data show is a signed tail of about 2 to 4 percent of the absolute tail for both sizes at n = 40, of borderline significance. Scripts: audits/scripts/audit_r1320_r1324_pool_active.py pool, audits/scripts/audit_r1322_same_circuit_fresh_samples.py.]
Consequence for C1306: the conjecture should be stated with both regimes: patterns with m_P large go through the mean-field reduction; patterns
with m_P small contribute bounded combinations of active thresholds, handled by MDIFF (R365) with v_0 >= t (k + 2) for the number k of
such active thresholds; the intermediate regime (m_P moderate, k large) is the hardest case and is exactly where m = n sits here.
Literature: as in Section 181.

Bearing. Direct: first numerical support for the mean-field mechanism (cancellation improves when the number of gates grows from n to 10 n);
the intermediate regime is identified as the hardest case for C1306.

## 183. Round 1323: synthesis of item 74 (rounds 1315-1323) and the conditional chain for milestone B'

Proved in item 74 (PENDING AUDIT): R364 (Lemma TAU: polylog tau gives milestone B', the planted-clique route's limit); R365 (Lemma MDIFF:
multivariate finite-difference identity, exact); R366 (Theorem CTC: count-threshold circuits satisfy the signed-tail requirement under (J)
joint smoothness and (A) bounded activity); R367 (Lemma QENC: the auditor's ENC' extends to DNFs with log L = o(log n (log n / log s)^(1/4))).
Refuted or corrected: F192 (vertex-based encoding does not widen QENC), F193 (classical clique-indicator approximators have constant per-gate
error at density 1/2), F194 ((A) fails for majorities of many subset majorities); C1304 replaced by C1305, C1305's bounded form replaced by
C1306. Computations: r1315 (MDIFF), r1321 (active gates), r1322 (mean-field test: m = 10 n cancels, m = n does not at v_0 = 5).
Classification (Section 176): natural gates restricted to subsets of K are local, constant, count thresholds, or clique-like detectors; the
last class is the core.

The conditional chain for milestone B' (log2 N - O(log log N) negations for CLIQUE at k = Theta(log n)):
    milestone B'  <=  (H1) p-biased level inequalities  +  C1282 signed tail (at tau = polylog, R364)  +  R295 (slice lemma)  +  R337 (slice sizes),
    C1282  <=  R366 (CTC) + R367 (QENC) + R357 / R359-R363 (count thresholds: binomial laws, triangles up to C1300)  +  C1306 (mean-field
              count-threshold approximation of every polynomial-size monotone circuit at per-gate error N^(-c-1) under both laws).
Honest assessment. Every link except C1306 is either proved (pending audit) or a technical statement of known type ((H1) constants; C1300, a
Fourier window of logarithmic width for triangle counts; C1301, smoothness and activity for specific gate families). C1306 is the real
difficulty: it is a fine-precision (polylog / N) average-case monotone approximation statement at constant density, of a kind not provided
by the classical approximation method (F193: its approximators fail at density 1/2) nor by Rossman's average-case bounds (constant precision,
sparse density). It contains, at its core (Section 176), the statement that polynomial-size monotone circuits cannot detect planted cliques of
size Theta(log n) at constant density with advantage above polylog / N. So the route has converted milestone B' into a precise average-case
monotone approximation conjecture; it has not made that conjecture easier than the known open problems around planted clique, and it should
not be presented as close to milestone B'.
What would move it. (i) A count-threshold approximation lemma for one gate (AND / OR of two count-threshold combinations approximated by a
count-threshold combination at error N^(-c-1)), i.e. the inductive step of C1306; (ii) the intermediate regime of Section 182 (few gates per
pattern) quantified by MDIFF; (iii) independent checks: does C1306 imply known lower bounds (it should imply average-case monotone lower bounds
for planted clique at constant density; if it implied something known to be false, the route would be refuted).
Computation (round 1323; experiments/s41/r1322_majmaj_tail.py with v_0 = 7): m = n = 40, 12000 samples: Pr[non-constant] = 0.1368,
N E[tail] = 403.2 (se 229, 1.8 se), N E|tail| = 1960, |E| / E|.| = 0.206. Compared with v_0 = 5 (-108.6, 3.0 se, ratio 0.163) the deviation
from 0 is smaller in standard errors but the ratio to the absolute tail is not smaller, and the sign changed. So, unlike G2, raising v_0 to 7
does not clearly restore cancellation for the intermediate regime at this size; the composition-loss explanation of Section 182 is NOT
confirmed. The intermediate regime (moderate number of gates per pattern, several active thresholds) remains the weakest point of C1306,
and its behaviour at larger n is unknown. [Auditor, run 90: the line is reproduced (seed 3). Over ten seeds at v_0 = 7, m = n = 40: pooled N E[tail] = 79.6 (se 64.9, 1.2 se), pooled ratio 0.046 (noise 0.038), no seed beyond 1.8 se. Together with the note in Section 182 there is no numerical evidence at n = 40 that the m = n case behaves differently from m = 10 n, at v_0 = 5 or 7; 'the intermediate regime is the weakest point' is a theoretical expectation, not an observation. The entry 'm = 10 n cancels, m = n does not at v_0 = 5' in the synthesis above should be read accordingly.]

## 184. Round 1324 (item 74, last round): consistency check of C1306 against simple monotone tests; pequalnp recheck; closing of item 74

Simple monotone distinguishers (density mixture p ~ U[p0, p0 + Delta] versus G(n, p') + planted K_k with p' density-matched).
(i) Edge count: matched in mean; the residual advantage is the auditor's Lemma EW scale C(k, 2)(1 - p)/(Delta N) (Section 84), i.e. polylog / N.
(ii) Triangle count: the planted edges create about p'^2 (1 - p) C(k, 2) n triangles through outside vertices, and the density matching removes
3 p^2 delta C(n, 3) = p^2 (1 - p) C(k, 2) n (1 + o(1)) of them: the first-order effects cancel; the residual is C(k, 3)(1 - p^3) = O(log^3 n) against a
spread of order n^2 (more under the mixture): advantage polylog / N.
(iii) Max degree (computation, experiments/s41/r1324_maxdeg_test.py; independent-degree approximation, p0 = 1/2, Delta = 0.1, k = 2 log2 n + 2,
maximum over thresholds d):
    n = 1000 (k = 21):  max_d N |adv| = 1570  (log n)^3 = 329.6, ratio 4.76;
    n = 4000 (k = 25):  1396, (log n)^3 = 570.6, ratio 2.45;
    n = 16000 (k = 29): 1088, (log n)^3 = 907.1, ratio 1.2.
N |adv| stays of order C(k, 2) / Delta (it decreases slowly), i.e. polylog / N, the same scale as the edge-count threshold: under the density
mixture the max degree is spread over Delta n, so a planted boost of about k / 2 at k vertices moves it by O(k^2 / (Delta n)) / n per pair. [Auditor, run 90: the three lines are reproduced exactly (29 s). MINOR: against C(k, 2) / Delta = 2100, 3000, 4060 the values are 0.75, 0.47, 0.27 of it, so 'stays of order C(k, 2) / Delta' is an upper bound with a decreasing ratio, not a two-sided scale; the conclusion (advantage at most polylog / N) is unaffected. The independent-degree approximation is not justified in the text, and the threshold grid has step 5 at n = 16000. The triangle arithmetic of (ii) was checked by hand: 3 p^2 delta C(n, 3) = p^2 (1 - p) C(k, 2) (n - 2) with delta = C(k, 2)(1 - p) / C(n, 2).]
(iv) Max codegree and counts of high-degree vertices: by the same mechanism (spread Delta n or Delta n^2 under the mixture, planted shift
polylog), advantage polylog / N.
Conclusion. No simple count-based monotone test beats polylog / N; the density mixture is what keeps every monotone statistic's advantage at the
edge-count scale (this is R300's approximate domination). C1306 is consistent with all tests tried; the true constraint is that the planted
clique sits slightly above the clique number of the null, where only clique-detection-type tests could do better, and those are believed to
need superpolynomial monotone size (Razborov; Rossman for the average case at sparse density).

pequalnp recheck (round 1324): FETCH_HEAD 4db4bf9, unchanged since round 1254.

Closing summary of item 74 (rounds 1315-1324): R364-R367; F192-F194; computations r1315, r1321, r1322, r1324; conditional chain of
Section 183; consistency check above. Open: C1306 (main difficulty; intermediate regime not confirmed at v_0 = 7), C1301, C1300, (H1) constants.
Item 75 opened.

## 185. Round 1325 (item 75, round 1/10): closed-walk (spectral-type) monotone tests

Topic check: thresholds of tr(A^L), L = 3, ..., log n, are monotone and are the natural spectral-type distinguishers; if one beat polylog/N, C1306 and the route would fail. Computation (experiments/s41/r1325_closed_walks.py, exact expectations by linearity over the number of planted vertices in each walk support) shows they do not.

**Computation (exact means, p = 1/2, Delta = 0.1, density matching p' = p - C(k,2)(1-p)/N, k = floor(2 log2 n) + 2).** Proxy for the best threshold advantage: N |E_planted - E_null| / (Delta dE/dp) (mean shift divided by the spread of the statistic under the density mixture).

| n | k | edge-count scale N adv | tr(A^3) | tr(A^4) |
|---|---|---|---|---|
| 200 | 17 | 680 | 69.3 | 55.1 |
| 1000 | 21 | 1050 | 26.7 | 20.4 |
| 5000 | 26 | 1625 | 10.4 | 7.84 |
| 20000 | 30 | 2175 | 4.06 | 3.05 |

**Observation 185.1 (heuristic scaling, PENDING AUDIT).** After density matching the first-order (edge-count) part of the shift of tr(A^L) cancels; the residual is dominated by closed walks with all L vertices in K, of order k^L (1-p^L), while the mixture spread is of order Delta L n^(L-1) p^(L-1). Hence N adv(tr(A^L)) = O(k^L n^(3-L) / Delta), which is O(k^3/Delta) = polylog at L = 3 and decreases geometrically in L for k << n; at L = log n it is n^(-Omega(log n)). The table confirms the decrease (the L = 3, 4 values fall below the edge-count scale and decrease with n). Bearing on P vs NP: no spectral-type monotone test refutes C1306; consistent with k = Theta(log n) being far below the sqrt(n) spectral threshold. Not a proof of C1306 (thresholds of combinations of tr(A^L) are not covered). [Auditor, run 90: ERROR in the scaling for L >= 4 (the table is reproduced exactly). Density matching cancels only the walks with ONE planted pair (two vertices in K). The leading residual comes from walks through two adjacent planted pairs (three consecutive vertices in K, the rest outside), of order k^3 n^(L-3), which exceeds k^L for k << n; and the mixture spread is Delta dE/dp of order Delta L n^L p^(L-1) (not n^(L-1)). Hence the proxy is Theta(k^3 / (Delta n)) for every fixed L >= 3 and does NOT decrease geometrically in L. Exact computation for the L-cycle part (audits/scripts/audit_r1325_r1326_walks_and2.py cycles): proxy / (k^3 / (Delta n)) = 0.28 to 0.30 (L = 3), 0.22 to 0.23 (L = 4, 5, 6) for n = 200 to 20000; e.g. L = 6, n = 20000: proxy 3.05 against the claimed order k^6 n^(-3) / Delta = 9e-4; L = 5, n = 5000: 7.83 against 4.75. The author's own table shows it: tr(A^4) / tr(A^3) = 0.75 to 0.79 at every n, not of order k / n. So the bound O(k^L n^(3-L) / Delta) is false for L >= 5 (and not sharp at L = 3, where the truth is k^3 / (Delta n)), and 'n^(-Omega(log n)) at L = log n' is unfounded. Corrected statement: for fixed L the mean-shift proxy of the L-cycle count is Theta(k^3 / (Delta n)), which still tends to 0 and is below the edge-count scale, so the conclusion 'no closed-walk threshold of fixed length beats polylog / N' stands; nothing is established for L growing with n.]

Self-critique: (1) Means-only proxy; tails of tr(A^L) are not Gaussian at L ~ log n (top eigenvalue dominates), but the top-eigenvalue shift k p/... is O(k) against spread O(sqrt n) fluctuation scale times Delta n, so no change. (2) Combinations of walk counts with different L could cancel the density direction exactly (a polynomial in p eliminated); the residual of such a combination is still O(k^L n^(3-L)) per term, not checked numerically. (3) The real gap remains the one-gate inductive step of C1306 (item 75 (i)).

## 186. Round 1326 (item 75, round 2/10): the one-gate step of C1306 for an AND/OR of two edge-count thresholds (Lemma AND2, R369)

Topic check: the inductive step of C1306 for one gate is the first concrete piece of the main difficulty; for an AND or OR of two edge-count thresholds it reduces to MDIFF (R365) with explicit bivariate difference bounds, and the only degenerate case (threshold distances locked up to a small random shift) still keeps the ratio bounded. No refutation; the error has an explicit form.

Setting. Gates G_i = [|E_i cap X| >= theta_i], i = 1, 2, E_i edge sets (for vertex subsets S_i, E_i = E(S_i)). Given K and W, Phi_i(U) = number of pairs of E_i inside K present under U (a count statistic, monomials of size t = 2), and the threshold distance is r_i = theta_i - D_i with D_i = |E_i cap W| over pairs not inside K. Conditionally on the pairs touching K (as in CTC), D_1 = A + C, D_2 = B + C with A, B, C independent binomials over E_1 \ E_2, E_2 \ E_1, E_1 cap E_2 (pairs not touching K), standard deviations s_A, s_B, s_C. OR = G_1 + G_2 - AND, so it suffices to treat AND.

**Lemma AND2 (R369, PENDING AUDIT).** With w(x, y) = Pr[r_1 = x, r_2 = y] and J = j_1 + j_2 + 2,
    |(Delta_1^(j_1) Delta_2^(j_2) w)(x, y)| <= C_(j) min( s_A^(-(j_1+1)) s_B^(-(j_2+1)), ||b_C||_inf ||Delta^(j_1) b_A||_2 ||Delta^(j_2) b_B||_2 ) <= C_(j) min( s_A^(-(j_1+1)) s_B^(-(j_2+1)), s_C^(-1) s_A^(-(j_1+1/2)) s_B^(-(j_2+1/2)) ),
and hence, by MDIFF (only terms with 2J >= v_0 survive),
    |sum_r w(r) Tail_(v_0)(G_1 AND G_2)| <= C_(k, v_0) sum_(2J >= v_0) min( s^(-J), s_C^(-1) s^(-(J-1)) ) * max_(j) |Tail_(v_0)(C(Phi_1, j_1+1) C(Phi_2, j_2+1))|,  s = min(s_A, s_B),
with j_i <= max Phi_i = O(kappa^2) (constants C_(j) as in auditor point (iii) of run 89: C^j sqrt(j!)). In the locked case A = B = 0 the AND is the single threshold [min(Phi_1, Phi_2 - c) >= r_1] with a one-dimensional law of scale s_C.
Proof. w(x, y) = sum_c b_C(c) b_A(theta_1 - x - c) b_B(theta_2 - y - c); the differences fall on b_A and b_B. First bound: sup of each factor and sum_c b_C = 1. Second: sup b_C and Cauchy-Schwarz in c. Binomial difference bounds ||Delta^j b||_inf <= C_j s^(-(j+1)), ||Delta^j b||_2 <= C_j s^(-(j+1/2)) are BIN-DIFF (R356). Insert into MDIFF (R365). []
Reading (normalization of R357: ratio = s_C x signed tail). Generic overlap (s_A, s_B, s_C all of order n): ratio O(s^(1 - ceil(v_0/2))), as for a single threshold. Near-locked (E_1, E_2 differ in few pairs outside K, s = O(1)): ratio O(s^(-(ceil(v_0/2) - 1))) = O(1), bounded but not decaying in n. So C1282 holds for AND/OR of two edge-count thresholds with tau polylog in all overlap regimes; decay needs s >= n^epsilon and v_0 >= 2 (1/epsilon + 1). For vertex-subset gates E(S_i) the near-locked regime does not occur (s_A = 0 or s_A of order sqrt(n |S|)); it occurs for general edge-set gates.

Computation (experiments/s41/r1326_and2.py; exact rational arithmetic; |K| = 8, P_1 = {0..6}, P_2 = {1..7}; NA, NB, NC = sizes of the three pair classes, p = 1/2, thresholds centred on the active window):

| case | v_0 | NC = 1024 | NC = 4096 | prediction |
|---|---|---|---|---|
| generic NA = NB = NC, signed x s^2 | 5 | -6.6, -5.8, -2.1 at NC = 64, 256, 1024 | | decays (order s^(-3)) |
| locked NA = NB = 0, signed x s_C | 5 | -0.77 | -0.21 | decays |
| near-locked NA = NB = 4, signed x s_C | 5 | 2.58 | 3.71 | bounded, no decay |
| locked, signed x s_C | 7 | -0.149 | -0.036 | decays |
| near-locked NA = NB = 4 | 7 | -0.43 | -0.30 | bounded |
| near-locked NA = NB = 16 | 7 | -0.922 | -0.913 | flat: s_C^(-1) s^(-(J-1)) with s = 2 |

The data match the two regimes of AND2: generic overlap decays; near-locked thresholds give signed tail of exact order s_C^(-1) (flat at NA = 16 for v_0 = 7, growing slightly at NA = 4, v_0 = 5 before saturating); the ratio stays O(1).

Bearing on P vs NP. Direct but partial: the base case of the induction in C1306 (one gate, two count thresholds) holds at the milestone-B' scale with explicit errors, and the overlap structure of the gates (s = min principal standard deviation, as in CTC (J)) is the only parameter. The mean-field part of C1306 (m_P^(-1/2) fluctuations of empirical distribution functions) is not touched by a single gate.

Self-critique: (1) The normalization 'ratio = s_C x signed tail' is taken from R357; if the allowance in C1282 is per gate rather than per circuit, near-locked pairs repeated m times could add up (m s_C^(-1)), which is exactly the intermediate regime of Section 182. (2) The bound uses independence of A, B, C given the pairs touching K; for subgraph-count statistics (t = 3) the classes are dependent and MESO (R359) is needed. (3) Only depth one: the induction needs the output law of AND2 (a non-count statistic, min of counts) to feed the next level, which MDIFF does not cover; this is the real inductive step. [Auditor, run 90, on Lemma AND2 and its Reading. The two difference bounds and the Cauchy-Schwarz step are correct, and the table is reproduced by an independent implementation (audits/scripts/audit_r1325_r1326_walks_and2.py and2). Four points. (1) GAP in the Reading for the near-locked regime, repaired. BIN-DIFF (R356) needs sigma^2 >= 1 and j <= sigma^2 / 4, so for s = O(1) it gives nothing for j > s^2 / 4 (only the trivial ||Delta^j b|| <= 2^j ||b||), and in any case the sum over J does not decay when s is bounded: with |K| up to L = O(log n) the factors C_(j) max |Tail(C(Phi_1, j_1 + 1) C(Phi_2, j_2 + 1))| reach exp(c (log n)^2), so 'C_(k, v_0)' is not polylogarithmic and 'ratio O(1)' holds only for bounded |K|. The expansion is useful exactly when s >= C L^2 (then the terms decay geometrically, ratio (C L^2 / s) per unit of J). Repair for small s: by the truncated Moebius bound of Section 164, |Tail_(v_0)| <= 2^(v_0) C(|K|, v_0) for every monotone g, so |sum_r w(r) Tail_(v_0)(G_1 AND G_2)| <= 2^(v_0) C(|K|, v_0) Pr[1 <= r_1 <= R_1] <= 2^(v_0) C(|K|, v_0) C(|K|, 2) C / max(s_A, s_C), which is polylog / s_C on |K| <= L: the same order s_C^(-1) as claimed, with a polylogarithmic constant, without MDIFF. (2) MINOR, missing case: for s_A = 0 < s_B (nested sets S_2 containing S_1, natural for vertex-subset gates) the bound with s = min(s_A, s_B) is void, but the law is still smooth: w(x, y) = b_C(theta_1 - x) b_B(theta_2 - theta_1 + x - y), and the Leibniz rule for differences gives |Delta_1^(j_1) Delta_2^(j_2) w| <= C_(j) s_C^(-1) s_B^(-1) min(s_B, s_C)^(-(j_1 + j_2)); what matters is that two of the three classes are nondegenerate (computation: NA = 0, NB = NC decays like the generic case). Also 's_A of order sqrt(n |S|)' should read s_A >= sqrt(d |S_1 cap S_2|) / 2 - o(1) with d = |S_1 - S_2| >= 1; near-locked pairs do occur for vertex-subset gates on sets of polylogarithmic size. (3) ERROR in the table's prediction 'locked: decays': it is special to the offset c = theta_2 - theta_1 - (R_2 - R_1)/2 = 0 of the script, where Psi = min(Phi_1, Phi_2) = C(m, 2) + m x_0 x_7 (m = |U cap P_1 cap P_2|) has Moebius degree 3. With offset 1 or 3 the locked case is flat like the near-locked one: signed x s_C tends to +13.9 (offset 1, v_0 = 5; equal to Tail_5(Psi_1) / sqrt(2 pi) = 35 / 2.507) and to -34.7, -16.7 (offset 3, v_0 = 5, 7). In general the locked and near-locked signed tail is s_C^(-1) (2 pi)^(-1/2) E_c Tail_(v_0)(min(Phi_1, Phi_2 - c)) (1 + o(1)). (4) The near-locked values saturate: NA = NB = 4, v_0 = 5: 4.02, 4.10, 4.12 at NC = 16384, 65536, 262144; v_0 = 7: -0.256; NA = NB = 16, v_0 = 7: -0.913. The OR reduction and the terms with r_1 <= 0 < r_2 (one gate already satisfied) are single thresholds with law Pr[r_1 <= 0, r_2 = y], smooth at scale s_B (or s_C^(-1) ||Delta^j b_B||_1); they are outside the box of MDIFF and are not treated in the lemma.]

## Auditor revision (2026-12-07, second AI audit, run 90: Sections 180 to 184, rounds 1320 to 1324)

Scope: Sections 180 to 184 as of commit 5774803 (F193, F194, C1305, C1306, the computations r1321, r1322, r1324, the synthesis of item 74;
no new R-numbered result). Original text kept; five bracketed annotations '[Auditor, run 90: ...]' were inserted. Full pass:
audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 90). This is an AI audit of the same model family as the author, not an
independent human review.

1. Section 182 (and its echoes in Section 183, OPEN_PROBLEMS.md 'C1306 (status, round 1322)', CHANGELOG.md, JOINT_MILESTONE_B.md,
   STATUS_ROUTE_B_CLAUDE.md round 1322): ERROR in the reading of a computation. The claim that m = 10 n inner gates cancel while m = n
   do not rests on one run per size, each on a different random circuit. With ten seeds per size, and with the two original circuits
   rerun on fresh samples (168000 and 384000 samples), the signed tails are equal within errors (N E[tail] = -28.7 (se 11.4) and
   -31.2 (se 16.4)); the ratio to the absolute tail is 0.041 (noise 0.016) against 0.023 (noise 0.012). The mean-field mechanism is
   neither supported nor contradicted by this test, which also does not reach the mean-field regime (at most 12.5 gates per pattern).
2. Section 183: the statement that the intermediate regime is the weakest point has no numerical basis at n = 40 (ten seeds at
   v_0 = 7: 1.2 se pooled). The conditional chain and the 'honest assessment' are unaffected: C1306 remains a conjecture without
   numerical support in either direction.
3. Section 181: F194 reproduced independently and strengthened: (A) fails already at m = n.
4. Sections 180, 184: MINOR points of wording (see the annotations).


## 187. Round 1327 (item 75, round 3/10): min-of-counts inputs; a closed formula for the tail (Lemma TAILF, R370); the decay is lost but the ratio stays polylog

Topic check: the outputs of AND2 (Section 186) are psi = min(Phi_1, Phi_2 - c), not count statistics; their low-order tails do NOT vanish (exact computation), so the two-level gate loses all decay in sigma, but a closed formula for Tail_{v_0} bounds the loss by k^(O(v_0)) = polylog, which is still inside the milestone-B' scale. Not an F-entry; the cost moves to the accumulation over depth (C1307).

Identity (trivial extension of DIFF/MDIFF). For any integer psi >= 0 on subsets of K and weights w on [1, R], R > max psi: sum_r w(r) Tail_{v_0}([psi >= r]) = sum_(j >= 0) (Delta^j w)(1) Tail_{v_0}(C(psi, j+1)) (Newton's formula; no structure of psi is used). For count statistics the right side starts at 2(j+1) >= v_0 (R354); for min/max of counts it starts at j = 0.

**Lemma TAILF (R370, PENDING AUDIT; closed form of the tail).** For any f on subsets of K, |K| = k > v_0 >= 1,
    Tail_{v_0}(f) = f(K) + sum_(|V| < v_0) (-1)^(v_0 - |V|) C(k - |V| - 1, v_0 - |V| - 1) f(V).
Proof. Tail_{v_0}(f) = sum_V f(V) sum_(U >= V, |U| >= v_0) (-1)^(|U - V|); with a = k - |V|, the inner sum is sum_(i >= max(0, v_0 - |V|)) (-1)^i C(a, i), which is 0 for |V| >= v_0, V != K (full alternating sum), 1 for V = K, and (-1)^(v_0-|V|) C(a - 1, v_0 - |V| - 1) for |V| < v_0 (partial alternating sum). []
Corollary (two-level gate). For psi = min or max of two edge counts (t = 2) with offset c, and a threshold with smooth weights |Delta^j w| <= C_j sigma^(-(j+1)):
    |sum_r w(r) Tail_{v_0}([psi >= r])| <= sum_j C_j sigma^(-(j+1)) ( C(psi(K), j+1) + C(k, v_0) 2^(v_0) C(C(v_0, 2), j+1) ),
so sigma x signed tail <= C_0 (psi(K) + k^(v_0) C_(v_0)) + O(k^4 / sigma) = polylog (k = O(log n), psi(K) <= C(k, 2)), with no decay in sigma for any v_0. For a count statistic the j = 0 and low terms vanish and the ratio decays like sigma^(1 - ceil(v_0/2)) (R357). Reading of AND2 (Section 186): the locked case [Phi_1 >= r][Phi_2 >= r + c] = [min(Phi_1, Phi_2 - c) >= r] decays only for c = 0 (where Tail(psi) = 0 in the computed cases), and gives the bounded, non-decaying ratio for c != 0. [Auditor, run 91: TAILF and the Newton identity: no gap found (TAILF also holds for k = v_0). MINOR: (i) psi must be clipped at 0 (as the script does) when c > 0; (ii) the j >= 1 terms are O(k^4 / sigma) only for sigma >= C k^2 with the constants C_j of BIN-DIFF; (iii) 'Tail(psi) = 0 for c = 0' holds only where the Moebius degree of min(Phi_1, Phi_2) is below v_0 (degree 3 for the 7-sets, 5 for the 6-sets, 8 for disjoint halves, 2 for P_1 = P_2 = K): in this section's own table the c = 0 tail is 8 (6-sets, v_0 = 5), -30 and -66 (halves), so the locked case with c = 0 does not decay in general. See Auditor revision, run 91.]

Computation (experiments/s41/r1327_min_counts.py; exact integers). |K| = 8, P_1, P_2 in {overlapping 7-sets, overlapping 6-sets, disjoint halves, P_1 = P_2 = K}, c in {0, 2, 5}, v_0 in {5, 7}: Tail_{v_0}(C(psi, j+1)) for j = 0..5. Count statistics would vanish for j < 2 (v_0 = 5) and j < 3 (v_0 = 7); for min(Phi_1, Phi_2 - c) the j = 0 tail is nonzero in 15 of 24 cases (e.g. P_1 = P_2 = K, c = 5: 93 at v_0 = 7; disjoint halves, c = 0: -66), and max with c > 0 vanishes at low order when P_1 = P_2 (max(Phi, Phi - c) = Phi). Growth with |K| (v_0 = 7, c = 5, overlapping): |Tail| = 16, 325, 2030, 7938, 23760 at |K| = 8, 10, 12, 14, 16, ratio of consecutive values 20, 6.2, 3.9, 3.0, i.e. polynomial growth of degree about v_0, matching the k^(v_0) term of the corollary. Closed formula TAILF checked on 20 random f at |K| = 10. [Auditor, run 91: all printed values reproduced, except the count: the j = 0 tail of the min is nonzero in 19 of 24 cases, not 15. The true order of the tail for bounded psi on small sets is k^(v_0 - 1) (sum_(i < v_0) C(k, i) C(k - i - 1, v_0 - i - 1) ~ (2k)^(v_0 - 1) / (v_0 - 1)!), not k^(v_0); the local exponents 8 to 9 at |K| <= 16 are pre-asymptotic.]

Conjecture C1307 (depth accumulation). Each composition level that feeds a non-count statistic (min/max of counts, outputs of AND2) to a threshold costs a factor polylog in the ratio without decay; for C1282 along a circuit of depth d the losses must not multiply, i.e. the ratio should be polylog uniformly in d. If they multiply, the route needs depth O(log n / log log n) or a re-expansion of each level's output into count statistics (min(a, b) = (a + b - |a - b|)/2 does not help: |a - b| is not a count statistic either).

Literature: the closed formula is the standard partial alternating binomial sum sum_(i <= m) (-1)^i C(a, i) = (-1)^m C(a - 1, m) (e.g. Graham-Knuth-Patashnik, Concrete Mathematics, (5.16)).

Bearing on P vs NP. Direct: identifies where the inductive step of C1306 loses: not at one gate, but in the loss of decay at every level with non-count outputs; at constant depth the planted-clique route still reaches milestone B' scale, unbounded depth is the open point (C1307).

Self-critique: (1) The polylog bound uses k = |K| = O(log n); the large-|K| tail (R357) must be redone for psi since psi(K) grows like k^2. (2) Only two-input min/max; general Boolean combinations of several active thresholds give psi as lattice polynomials in counts, whose Moebius degree is full; TAILF handles any f, so the bound is k^(v_0) max over small V of |f(V)| plus |f(K)|, but the constant in front grows with the number of inputs. (3) Depth accumulation (C1307) is a guess: the ratio at level l+1 involves the level-l output law, which is no longer a smooth binomial; the smoothness hypothesis |Delta^j w| <= C sigma^(-(j+1)) at deeper levels is unproved.

## Auditor revision (2026-12-07, second AI audit, run 90, second part: Sections 185, 186, rounds 1325, 1326)

Scope: Sections 185 (Observation 185.1, R368) and 186 (Lemma AND2, R369) as of commit 6f2b144. Original text kept; two bracketed
annotations '[Auditor, run 90: ...]' were inserted. Full pass: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 90, second
part); script: audits/scripts/audit_r1325_r1326_walks_and2.py. AI audit of the same model family as the author, not an independent
human review.

1. R368 (Observation 185.1): ERROR in the scaling. The proxy for closed walks of length L is Theta(k^3 / (Delta n)) for every fixed
   L >= 3 (leading residual: walks through two adjacent planted pairs, order k^3 n^(L-3)), not O(k^L n^(3-L) / Delta); the stated bound
   is false for L >= 5 and the geometric decrease in L does not exist (exact cycle counts, L = 3 to 6). The conclusion for fixed L
   (below the edge-count scale, tending to 0) stands; the case L = log n is open.
2. R369 (Lemma AND2): the lemma as stated (constants depending on k = |K|, v_0): second AI audit: no gap found. Its Reading in the
   near-locked regime (and the registry phrase 'times polylog'): gap repaired by the truncated Moebius bound, which gives
   polylog / max(s_A, s_C) directly; the MDIFF expansion has polylogarithmic constants only for s >= C (log n)^2. Missing case
   s_A = 0 < s_B supplied (Leibniz rule). The table's 'locked: decays' is an artefact of the offset 0 (Moebius degree 3 of
   min(Phi_1, Phi_2)); with offsets 1, 3 the locked case is flat at order s_C^(-1).

## 188. Round 1328 (item 75, round 4/10): the depth question dissolves at the milestone-B' scale (Lemma FLIP, R371); the core becomes a flip bound (C1308)

Topic check: by TAILF (R370) the tail of ANY Boolean g restricted to subsets of K vanishes unless K flips g, and is then at most B(|K|, v_0) = (|K|)^(O(v_0)) = polylog in absolute value, independently of depth; so at the milestone-B' scale (tau polylog, R364) C1307 is not needed and C1282 reduces to an absolute flip bound. The flip bound is a clean restatement of fine-precision monotone planted-clique hardness: progress in clarity, not a proof.

**Lemma FLIP (R371, PENDING AUDIT).** Let g be any monotone Boolean function of the edges, W the base graph and K the planted vertex set, f_W(U) = g(W + E(U)) for U subset of K, k = |K| > v_0. Then
    Tail_{v_0}(f_W) = 0 if g(W) = g(W + E(K)), and |Tail_{v_0}(f_W)| <= B(k, v_0) := 1 + sum_(i < v_0) C(k, i) C(k - i - 1, v_0 - i - 1) <= (2k)^(v_0) otherwise.
Hence, for every monotone circuit m (any size, any depth),
    |sum_(v >= v_0) L_v(m)| <= E[ B(|K|, v_0) 1{m(W) = 0, m(W + E(K)) = 1} ] <= (2 C log n)^(v_0) Pr[flip] + n^(-5)
(the last step uses the large-|K| bound of R357: Pr[|K| >= max(e^2 kappa, 5 log n)] <= n^(-5); for |K| <= v_0 the tail is empty).
Proof. If f_W is constant on subsets of K it is c times the constant function, whose Moebius coefficients vanish off the empty set, so Tail_{v_0} = 0 for v_0 >= 1. Otherwise apply TAILF with |f_W| <= 1. Monotonicity gives non-constant <=> f_W(empty) = 0, f_W(K) = 1. [] [Auditor, run 91: second AI audit: no gap found. Checked: sum_(v >= v_0) L_v(m) = E_(W, K) Tail_(v_0)(f_W) from the definition of L_v (Section 111); B <= C(k, v_0) 2^(v_0); exhaustive check on the 7581 monotone functions of 5 points and 2003 graph cases. MINOR: (i) 'for |K| <= v_0 the tail is empty' should read |K| < v_0; at |K| = v_0 the tail is the top Moebius coefficient and TAILF, hence the bound B(v_0, v_0) = 2^(v_0), still holds; (ii) the remainder is E[B(|K|, v_0) 1{|K| >= T}], not Pr[|K| >= T]; it is below n^(-5) as well (numerically below 3e-4 n^(-5) for n >= 10^3, v_0 <= 7); (iii) the lemma needs v_0 constant, as in CT68' (for v_0 = c log n / log log n the factor (2 C log n)^(v_0) is a power of n).]
Corollary (C1282 at the milestone-B' scale). C1282 with tau polylog (Lemma TAU) follows from
    (FLIP) Pr[m(W) = 0, m(W + E(K)) = 1] <= polylog (1 + Delta I(m)) / N  for every monotone circuit m of size N^(O(1)), at kappa = Theta(log n), p' in the mixture range.
Consistency with F187/F188: those refute the absolute (repair-event) form only at tau = (log N)^(o(1)); their ratios are kappa^(v_0 + 1) / (tau Delta), polylog, so at tau polylog they are compatible with FLIP (edge threshold: Pr[flip] ~ C(kappa, 2) I / N; max degree: ~ kappa I / N by Section 143).
Reading. Pr[flip] = E m(W + E(K)) - E m(W) is the unmatched planted advantage; adding C(kappa, 2) uniformly random edges changes E m by about C(kappa, 2) I(m) / N (Russo). FLIP says that the C(kappa, 2) edges of a planted clique are no more effective than random edges, up to polylog: exactly fine-precision monotone hardness of planted clique at clique size Theta(log n). Depth plays no role; the cancellation machinery (R342-R370) was needed only for the milestone-B scale tau = (log N)^(o(1)), which Lemma TAU already showed out of reach of the planted-clique route.

Computation (experiments/s41/r1328_flip_bound.py). B(k, v_0) for k = 8, 16, 32, 64: v_0 = 3: 98, 450, 1922, 7938; v_0 = 5: 770, 25090, 537602, 9840642; v_0 = 7: 770, 397826, 5.2e7, 4.6e9 (order (2k)^(v_0 - 1) / (v_0 - 1)!, polylog for k = O(log n)). At k = 8 the largest |Tail| found over threshold-of-size functions and 300 random monotone g: 155 (v_0 = 5), 125 (v_0 = 7), below B = 770.

Status changes. C1307 (depth accumulation): not needed at the milestone-B' scale (Lemma FLIP); kept only as a milestone-B question, which F172 already places out of reach of this distribution. C1306: superseded at the milestone-B' scale by C1308.
Conjecture C1308 (flip bound). (FLIP) above. It is implied by an average-case monotone lower bound for planted clique at precision polylog (1 + I) / N (Rossman 2014 gives the qualitative version, advantage o(1), for k-clique at k = Theta(log n) by quasi-sunflowers; the needed precision is far finer). It is the single remaining hypothesis of the chain milestone B' <= (H1) + C1308 + R295 + R337 + R364 + R371.

Literature: Russo's formula (Russo 1981; Margulis 1974) for the random-edge comparison; Rossman, SIAM J. Comput. 43 (2014) for the qualitative average-case bound.

Bearing on P vs NP. Direct and simplifying: the conditional chain for milestone B' loses all hypotheses about circuit structure (count thresholds, mean-field, depth) and keeps one: the flip bound C1308. This is honest about where the difficulty lies (fine-precision planted-clique hardness for monotone circuits), and it is the same difficulty the earlier items reached through C1306.

Self-critique: (1) FLIP may be too strong: for m = [some vertex of K-like structure], e.g. thresholds of the number of vertices of degree >= d, does Pr[flip] stay at polylog I / N? Planting raises kappa degrees by about kappa/2 each, which random edges also do in sum; to check numerically (next round). (2) The reduction is lossy by (log n)^(v_0): harmless for B' but it means nothing finer than B' can ever come from it. (3) Is FLIP perhaps equivalent to (SPR) itself, making the vertex-moment expansion vacuous? (SPR) is density-matched and mixture-averaged, FLIP is unmatched; FLIP + Russo comparison imply (SPR) up to polylog, but the converse is unclear; if they are equivalent the whole item 70-75 detour adds nothing beyond R371.

## 189. Round 1329 (item 75, round 5/10): stress test of the flip bound (computation); FLIP is equivalent to (SPR) up to polylog, so R371 is circular (F195)

Topic check: Monte Carlo shows planted-clique edges are at most about twice as effective as the same number of random edges for degree-count, codegree, triangle and two-level top-degree thresholds at n = 100..800, consistent with C1308. But the flip bound is equivalent to (SPR) itself up to polylog, so Lemma FLIP (R371) is a correct but circular reduction: it does not advance milestone B', and the signed-cancellation route (C1306) is again the only non-circular route to C1282.

Computation (experiments/s41/r1329_flip_stress.py). p' = 1/2, kappa = ln n, K ~ Bin(n, kappa/n). Circuits m = [S >= theta], theta averaged over a window of one null standard deviation around the median. F = flip mass of E(K); F_rand = flip mass of the same number M of uniformly random absent pairs; R = F / F_rand. By Russo, F_rand is about M I / N, so N F / (1 + I) is about M R, with M = 5 to 11 here. Statistics:
- (a) number of vertices of degree >= the 0.95-quantile;
- (b) max codegree;
- (c) max number of triangles through a vertex;
- (d) max number of neighbours among the top n^(1/2) degree vertices (two-level);
- (e) edge count (control: R = 1 exactly).

| n | samples | M | (a) R | (b) R | (c) R | (d) R |
|---|---|---|---|---|---|---|
| 100 | 4000 | 5.2 | 1.33 | 1.41 | 1.43 | 1.27 |
| 200 | 4000 | 6.9 | 1.28 | 1.32 | 1.39 | 1.26 |
| 400 | 2000 | 8.7 | 1.20 | 0.96 | 1.01 | 1.18 |
| 800 | 800 | 11.2 | 2.08 | 2.04 | 1.41 | 1.43 |

The n = 800 row rests on few flip events (F_rand of about 0.004 to 0.007 at 800 samples), so its values of about 2 are within noise of the smaller-n values. No growth faster than polylog is visible, and N F / (1 + I) is about M R = O(kappa^2). [Auditor, run 91: script rerun on five other seeds (n = 100, 4000 samples, seeds 11 to 13; n = 200, 3000 samples, seeds 11, 12): R between 1.11 and 1.62 for (a) to (d), R = 1 for (e); consistent with the table.] No F-entry against C1308.

**Proposition (FLIP vs SPR; settles self-critique (3) of Section 188; PENDING AUDIT).** Pointwise in p and up to polylog factors and the regularity of q -> I_q(m) on [p, p + delta], FLIP at p' is equivalent to the density-matched planted advantage bound (SPR at p).
Proof sketch. Write
    Pr[flip] = E_(p') m(W + E(K)) - E_(p') m(W) = [E_planted(p') m - E_p m] + [E_p m - E_(p') m].
The second bracket is (p - p') I + O((p - p')^2 sup |d^2/dq^2|) = C(kappa, 2)(1 - p) I / N (1 + o(1)) by Russo, which is polylog I / N. So |Pr[flip] - matched advantage| <= polylog (1 + I) / N, in both directions. The mixture average in (SPR) costs only the regularity of I_q, as in Lemma RCH. [] [Auditor, run 91: sketch, no gap found given the stated regularity; 'p' in C(kappa, 2)(1 - p) should be p'. Two directions need no regularity: (a) FLIP implies the joint form Pr[m(W + E(K)) = 1, m(W + Z) = 0] <= Pr[flip] for every Z, by monotonicity; (b) Pr[flip] >= 0 gives the lower side E_planted m - E_p m >= -(E_p m - E_(p') m), so at the B' scale only the upper side of (SPR) has content. See Auditor revision, run 91.]
Consequence: F195. The chain milestone B' <= (H1) + C1308 + R295 + R337 + R364 + R371 of Section 188 is circular, because C1308 is (SPR) up to polylog. R371 stays a valid statement: an absolute tail bound for every monotone circuit. But as a route it only says that C1282 is no harder than the target, which was already known. Statuses are corrected as follows:
- C1306 (signed cancellation, mean-field): again the non-circular route to C1282 at the B' scale.
- C1307 (depth accumulation): reopened as part of C1306.
- C1308: kept as a restatement of (SPR) with numerical support.

Literature: Russo 1981 / Margulis 1974 (as in Section 188). No reference compares planted-clique edges with random edges for monotone statistics at this precision. Rossman 2014 gives the qualitative statement only.

Bearing on P vs NP. Corrective. The one-hypothesis chain of round 1328 is circular, and the real content remains the signed cancellation of the vertex-moment tail (C1306/C1307) for general monotone circuits. The numerics give honest support that the target (SPR) itself is true for natural cooperative statistics (ratio R of about 1 to 2, no growth), which is evidence for the route's premise, not a step of proof.

Self-critique:
1. The ratio R is a property of natural statistics. A circuit built to exploit clique structure (thresholds of K_s counts for s of about 2 log n) is not polynomial-size, but quasi-polynomial-size ones are not covered, and the precision of the test cannot see factors of (log n)^2.
2. The n = 800 data have about 4 to 8 random-flip events per statistic, so they are too few to estimate R to better than a factor of about 2.
3. The equivalence uses the regularity of I_q, which fails for sharp-threshold circuits where I is not smooth in q. There the two sides can differ by more than polylog, which is exactly where earlier items located the difficulty.

## Auditor revision (2026-12-07, second AI audit, run 91: Sections 187 to 189, rounds 1327 to 1329)

Scope: Sections 187 (Lemma TAILF, R370, corollary, computation), 188 (Lemma FLIP, R371, corollary, C1308) and 189 (computation,
Proposition FLIP vs SPR, F195) as of commit 404239c. Original text kept; five bracketed annotations '[Auditor, run 91: ...]' were
inserted. Full pass: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 91); script:
audits/scripts/audit_r1327_r1329_tailf_flip.py. AI audit of the same model family as the author, not an independent human review.

1. R370 (Lemma TAILF, Newton identity, corollary): second AI audit: no gap found. The lemma also holds at k = v_0. The reading
   'the locked case decays for c = 0' is not general: Tail_(v_0)(min(Phi_1, Phi_2)) vanishes exactly when the Moebius degree of
   the min is below v_0 (3, 5, 8, 2 in the four configurations), and the section's own table has nonzero c = 0 tails (8, -30, -66).
   Count corrected: 19 of 24 nonzero. Growth order of the tail is k^(v_0 - 1).
2. R371 (Lemma FLIP): second AI audit: no gap found, for constant v_0. Three MINOR (boundary |K| = v_0, weighted remainder,
   constant v_0); none changes the statement.
3. Proposition (FLIP vs SPR) and F195: sketch; second AI audit: no gap found given the regularity of q -> I_q(m), which is a
   hypothesis and not proved (the author's self-critique 3). Additions: FLIP implies the joint sprinkling form without any
   regularity; the lower side of the two-sided marginal (SPR) at polylog allowance follows from Pr[flip] >= 0 and the same
   regularity, so the content of (SPR) at the B' scale is its upper side, which is FLIP. The circularity verdict F195 stands.
4. Computations: r1327 (all printed values), r1328 (B values and maxima) and r1329 (five other seeds) reproduced.

## 190. Round 1330 (item 75, round 6/10): the signed tail is a Newton extrapolation error (Lemma NEWTON, R373); clique-size profiles (computation)

Topic check: averaging TAILF over W turns the signed tail into an exact, depth-free statement about the clique-size profile a(i) = E_W m(W + E(V)), |V| = i: E Tail_{v_0} = a(|K|) - (Newton interpolant of degree v_0 - 1 through a(0..v_0 - 1)) evaluated at |K|. This is an exact reformulation of C1282 (not of (SPR)), so it is non-circular; its content is that high-order differences of the profile are small. Numerically the signed tail is consistent with 0 for the statistics of round 1329 at n = 100..400.

**Lemma NEWTON (R373, PENDING AUDIT).** Fix K with |K| = k > v_0 and let W be independent of K with an exchangeable law on the vertices of K (as in G(n, p')). Put a(i) = E_W m(W + E(V)) for any V subset of K with |V| = i (well defined by exchangeability). Then
    E_W Tail_{v_0}(f_W) = sum_(u = v_0)^(k) C(k, u) (Delta^u a)(0) = a(k) - P_(v_0 - 1)[a](k),
where P_(v_0 - 1)[a] is the polynomial of degree <= v_0 - 1 interpolating a at 0, 1, ..., v_0 - 1. Equivalently, by TAILF, E Tail = a(k) + sum_(i < v_0) C(k, i) (-1)^(v_0 - i) C(k - i - 1, v_0 - i - 1) a(i).
Proof. E_W f_W(U) = a(|U|) for every U subset of K, and Tail is linear, so E Tail = Tail_{v_0}(a(|.|)). For a symmetric function the Moebius coefficient at U is (Delta^(|U|) a)(0), so Tail = sum_(u >= v_0) C(k, u) (Delta^u a)(0). Newton's forward formula a(k) = sum_(u = 0)^(k) C(k, u) (Delta^u a)(0) gives the second form, since the terms u < v_0 sum to P_(v_0 - 1)[a](k). []
Corollary (form of C1282). C1282 holds at (W-average, fixed |K|) if and only if the clique-size profile of m is predicted at |K| = Theta(log n) by Newton extrapolation from clique sizes 0, ..., v_0 - 1, up to tau (1 + Delta I(m)) / (2N). In particular:
- if a(i) = Q(i) + rho(i) with deg Q < v_0, then |E Tail| <= (1 + B(k, v_0)) max_i |rho(i)| (TAILF), with B = polylog;
- for a(i) = G(phi(i)) with phi a polynomial of degree t in i (count statistics: phi(i) = C(i, 2)(1 - p) for edges) and |G^(j)| <= C_j sigma^(-j), the Taylor expansion gives (Delta^u a)(0) = O_u((k^t / sigma)^(u / t)) and E Tail = O(polylog sigma^(-ceil(v_0 / t))), recovering R354/R357.
  [Auditor, run 92: MINOR. The bound per order u has constants O_u with u up to k = Theta(log n), so the sum over u is not controlled as written. Clean route through the first bullet: take Q = Taylor polynomial of G of order J - 1 in phi, J = ceil(v_0 / t), of degree t (J - 1) < v_0 in i; the remainder is at most C_J (max_i |phi(i)| / sigma)^J / J!, so |E Tail| <= (1 + B) C_J (k^t / sigma)^J / J!. Same conclusion.]
No circuit structure or depth enters; the hypothesis is smoothness of the profile in the clique size.

Computation (experiments/s41/r1330_clique_profile.py). Setup: nested planted sets V_0, ..., V_k inside one random W, with common random numbers; k = 12, v_0 = 5, p' = 1/2; thresholds averaged over a window of one null standard deviation (smooth threshold law). Per-sample tails T_s = sum_i beta_i m_s(i). Signed tail E T against the absolute tail E|T|:

| n | samples | (a) degree count | (b) max codegree | (c) max triangles at a vertex | (d) two-level top-degree | (e) edges |
|---|---|---|---|---|---|---|
| 100 | 3000 | 3.4 (2.1 se) / 19.5 | 0.97 (0.8 se) / 12.9 | -0.20 (0.2 se) / 10.6 | 1.78 (1.3 se) / 20.1 | 0.38 (1.0 se) / 10.7 |
| 200 | 3000 | 0.25 (0.3 se) / 8.8 | -0.30 (0.4 se) / 4.1 | 0.14 (0.3 se) / 4.2 | 0.90 (0.9 se) / 9.6 | 0.11 (0.6 se) / 4.9 |
| 400 | 800 | -1.16 (1.2 se) / 4.5 | -0.54 (0.7 se) / 1.3 | 0.07 (0.1 se) / 1.6 | -0.59 (0.7 se) / 3.0 | -0.02 (0.1 se) / 2.0 |

Reading the table:
- Every signed tail is within 2.1 standard errors of 0 (16 of 20 are within 1.2), while the planted advantages a(k) - a(0) are 0.04 to 0.35. The tails therefore cancel to within the noise floor, about 0.1 to 0.3 of E|T|.
- The profiles are fitted by a polynomial of degree 4 in i to within 2.5e-3 (n = 100) and 1.3e-3 (n = 400), which is the regime of the corollary. The differences (Delta^u a)(0) for u >= 4 are at the Monte Carlo noise level and alternate in sign.
- This precision cannot distinguish polylog/N from 1/sqrt(N): it is a consistency check, not a scaling test.

Literature: Newton's forward-difference formula; extrapolation error bounds for polynomial interpolation (the error a(k) - P(k) = a^(v_0)(xi) k(k - 1)...(k - v_0 + 1)/v_0! for smooth a; e.g. Davis, Interpolation and Approximation, Ch. III). No reference uses clique-size profiles of monotone functions.

Bearing on P vs NP. Direct: C1282 now has an exact, structure-free and depth-free equivalent, smoothness of the clique-size profile of the circuit at sizes up to Theta(log n). This is a cleaner target than C1306: it asks how a polynomial-size monotone circuit responds to planted cliques of size i as a function of i, and it is non-circular, because (SPR) concerns a(k) - a(0) whereas NEWTON concerns the deviation of a(k) from low-order extrapolation. Conjecture C1309 below states it.

Conjecture C1309 (profile smoothness). For every monotone circuit m of size N^(O(1)) and kappa = Theta(log n), at k = |K| <= C log n:
    |a(k) - P_(v_0 - 1)[a](k)| <= polylog (1 + Delta I(m)) / N.
By R373 it is equivalent to C1282 (fixed-|K| form). It is implied by C1306, and it subsumes C1307 since depth plays no role.

Self-critique:
1. The equivalence is exact, so C1309 is no easier than C1282. The gain is in form: one function of one integer variable per circuit. A proof still needs a mechanism that makes the profile smooth, for example a representation a(i) = E G(phi(i)) with smooth G, which is C1285 in disguise.
2. A sharp threshold in the clique size (a(i) jumping at some i_0 <= log n) would break C1309. A planted-clique detector with threshold near i_0 = 2 log2 n is quasi-polynomial (Rossman), but polynomial-size circuits that detect cliques of size i_0 at much smaller i_0 (say 5) would make a jump at i_0 < v_0 harmless and at v_0 <= i_0 <= k harmful. Such circuits (K_5 detection, size n^5) are polynomial, so C1309 must be checked for subgraph-detection circuits [contains K_s] with v_0 <= s <= log n (next round).
3. The computation fixes k = 12 rather than k ~ Bin(n, kappa/n), and its noise floor is far above polylog/N.

## 191. Round 1331 (item 75, round 7/10): subgraph-detection circuits against profile smoothness (C1309): no jump at constant density; the sparse regime is excluded by the mixture

Topic check: the natural candidates for a jump in the clique-size profile are K_s-detection circuits. At constant density p' in [1/2, 0.6] the count form [#K_s >= theta] has a profile that is a smooth function of a degree-s polynomial in i at scale n^(s-1), with Newton extrapolation error far below the allowance. The detection form [contains K_s] is constant up to exp(-Theta(n^2)) for fixed s. A genuine jump needs sparse p' or s near the clique number, and both lie outside the milestone-B' setting (constant-density mixture, polynomial size). No F-entry.

Analysis, count form m = [#K_s >= theta] (size O(n^s), monotone). Planting V with |V| = i adds in expectation
    mu_extra(i) = sum_(j = 2)^(min(i, s)) C(i, j) C(n - i, s - j) p^(C(s,2) - C(j,2)) (1 - p^(C(j,2)))
copies, a polynomial of degree s in i. The count fluctuates at scale sigma_s, of order sqrt(N) n^(s-2) (edge-fluctuation part, Janson-Luczak-Rucinski Ch. 6). In units of sigma_s the j-th term is of order k^j n^(1-j), so a(i) = G(x(i)) with x(i) = sum_j C(i, j) n^(1-j) (1 + o(1)) and G smooth at scale 1 (local limit law of subgraph counts, as used in MESO, R359). The v_0-th order part of the profile is at most max((k^2/n)^(ceil(v_0/2)), k^(v_0) n^(1 - v_0)), polylog n^(-ceil(v_0/2)). Against the allowance (1 + Delta I)/N with I of order sqrt(N), this gives N |err| / (1 + I) of order polylog n^(2 - ceil(v_0/2)), which is <= polylog for v_0 >= 3 and decays for v_0 >= 5. The planted copies inside V (j = s) contribute C(i, s)/sigma_s = O(k^s n^(1-s)), so there is no jump at i = s.
[Auditor, run 92: MINOR. With I of order sqrt(N), N / (1 + I) is of order n, so the product is polylog n^(1 - ceil(v_0/2)), one power of n better than stated. The table agrees: at v_0 = 5 the ratio falls by 10^(-1.33) per decade of n while k^5 grows by 10^(0.55), i.e. n^(-1.9). Recomputed in floats for v_0 = 5: all nine values of the table reproduced; v_0 = 7 not recomputed.]

Computation (experiments/s41/r1331_ks_profile.py; mpmath, 80 digits; Gaussian local law with the edge-fluctuation variance; threshold at the null median; k = round(2 ln n)):

| s | n | k | a(k) - a(0) | I | N\|err\|/(1+I), v_0 = 5 | v_0 = 7 |
|---|---|---|---|---|---|---|
| 4 | 1e3 | 14 | 0.0529 | 564 | 0.117 | 3.0e-3 |
| 4 | 1e4 | 18 | 0.0087 | 5.6e3 | 5.4e-3 | 2.7e-5 |
| 4 | 1e5 | 23 | 0.0014 | 5.6e4 | 2.5e-4 | 2.1e-7 |
| 5 | 1e3 | 14 | 0.0538 | 564 | 0.119 | 5.2e-3 |
| 5 | 1e5 | 23 | 0.0014 | 5.6e4 | 2.5e-4 | 3.1e-7 |
| 6 | 1e3 | 14 | 0.0548 | 564 | 0.112 | 7.9e-3 |
| 6 | 1e5 | 23 | 0.0014 | 5.6e4 | 2.5e-4 | 4.1e-7 |

(The s = 5 and 6 rows at n = 1e4 match s = 4 to three digits; see the script output.) The extrapolation error is far below the allowance and decays in n. The advantage a(k) - a(0) itself is of order k^2/n, the edge-count scale, which the density matching of (SPR) removes and the Newton extrapolation absorbs (j = 2 term, degree 2 < v_0).

Detection form m = [contains K_s]:
- At constant density, Pr[G(n, p') has no K_s] = exp(-Theta(n^2)) for fixed s (Janson's inequality), so a(i) = 1 - exp(-Theta(n^2)) for every i and the extrapolation error is exp(-Theta(n^2)) times polylog.
- A jump a(i) = q + (1 - q)[i >= s] with q bounded away from 1 needs p' of order n^(-2/(s-1)) (the K_s threshold). There the Newton error at v_0 <= s <= k is of order (1 - q) C(k, s)-type polylog, which is Theta(1) and far above polylog/N, so C1282 and C1309 would fail.
- That regime is excluded twice. First, the milestone-B' construction uses the constant-density mixture p ~ U[p, p + Delta] (Lemma RCH, Section 100). Second, at p' = n^(-2/(s-1)) a planted clique of size k >= s is trivially detected in polynomial time, so no hardness is claimed there.
- Near the clique number (s of about 2 log2 n at p' = 1/2), [contains K_s] has Pr about 1/2, but its circuit size is n^(Theta(log n)), excluded. Moreover k = |K| is about ln n < 2 log2 n, so the planted clique never forces K_s.

Observation 191.1 (PENDING AUDIT, registered as R374). Sharp jumps of the clique-size profile at sizes v_0 <= i <= C log n occur exactly for circuits that detect cliques of size i at a density where the null rarely contains them. At constant density this requires i >= (2 - o(1)) log2 n, beyond the planted size and beyond polynomial size. So C1309 can fail only through non-smooth but jump-free profiles, not through detection jumps.

Literature:
- Janson, S., Luczak, T. and Rucinski, A., Random Graphs (Wiley 2000), Ch. 3 (Janson's inequality) and Ch. 6 (asymptotic distribution of subgraph counts).
- Matula 1976 and Bollobas-Erdos 1976 (clique number of G(n, 1/2) concentrated at 2 log2 n).

Bearing on P vs NP. Direct, consistency: the most natural obstruction to profile smoothness (subgraph detection) is harmless in the milestone-B' regime. It explains why the constant-density mixture is essential: at sparse density the same circuits detect the planted clique, and C1282 is false there, as it must be.

Self-critique:
1. The Gaussian local law for #K_s is used at precision far below 1/N in the tails of the window. A local limit theorem for subgraph counts at that precision is not proved (only the characteristic-function bounds of R358 to R361 for triangles).
2. Only single-count thresholds. Circuits combining K_s counts with different s, or counts restricted to vertex subsets, could build profiles with steeper high-order differences. The degree-s polynomial structure still holds for each count, so MDIFF applies, but the joint law is needed.
3. Observation 191.1 is an argument, not a theorem. Non-smooth jump-free profiles (oscillating a(i)) are not excluded, and no polynomial-size example has been tried.

## 192. Round 1332 (item 75, round 8/10): monotone profiles: the increment form of the Newton error (Lemma INC, R375); monotonicity alone reduces C1309 only to FLIP (F196)

Topic check: for monotone m the profile a(i) is nondecreasing, and the Newton error is a linear form in the increments with coefficient 1 on every increment at sizes >= v_0 and large alternating coefficients (polylog) below v_0. So monotonicity bounds the error by the planted advantage itself, which is FLIP and is circular by R372. Monotonicity gives no non-circular progress; the cancellation must come from smoothness of the profile at the scale of k, as in the count-statistic case.

**Lemma INC (R375, PENDING AUDIT).** Let d_l = a(l) - a(l - 1), l = 1..k. Then
    a(k) - P_(v_0 - 1)[a](k) = sum_(l >= v_0) d_l + sum_(1 <= l < v_0) gamma_l d_l,   gamma_l = 1 + sum_(i = l)^(v_0 - 1) beta_i,
with beta_i = C(k, i)(-1)^(v_0 - i) C(k - i - 1, v_0 - i - 1) (the TAILF/NEWTON weights). Hence, for nondecreasing a,
    |err| <= [a(k) - a(v_0 - 1)] + Gamma(k, v_0) [a(v_0 - 1) - a(0)],   Gamma = max_(l < v_0) |gamma_l| = O(k^(v_0 - 1)).
Over nondecreasing a with a(k) - a(0) = delta, the maximum of |err| is delta max_l |gamma_l|, attained by a single step (linear programming over a cone: the extreme rays are steps).
Proof. a(i) = a(0) + sum_(l <= i) d_l. The error is linear and vanishes on constants. Increment d_l enters a(k) with coefficient 1 and a(i), i < v_0, with coefficient [l <= i], so its coefficient is 1 + sum_(i >= l, i < v_0) beta_i. The extreme rays of the cone of nondecreasing sequences with fixed total increase are single steps. []

Computation (experiments/s41/r1332_monotone_profiles.py).
gamma_1..gamma_(v_0 - 1):
- v_0 = 5, k = 16: 1365, -4459, 4901, -1819 (max 4901; 1266, 29855, 102921 at k = 12, 24, 32).
- v_0 = 7, k = 16: 5005, -27027, 58773, -64427, 35673, -8007 (max 64427).
Growth is of order k^(v_0 - 1)/(v_0 - 1)!, which is polylog.

Examples at k = 16, v_0 = 5:

| profile | delta | err |
|---|---|---|
| C(i, 2) | 120 | 0 |
| step at 6 | 1 | 1 |
| step at 3 | 1 | 4901 |
| logistic (scale 3) | 0.87 | -0.71 |
| Phi(C(i, 2)/40) | 0.50 | -0.47 |

Smooth profiles cancel only when their scale in i is large compared with k. For count statistics this scale is (sigma / (1 - p))^(1/2), about n^(1/2) for edge counts, far above k = O(log n), which is why R357 and R374 work. A profile that is smooth only at scale O(k) gives err of the order of delta.

F196 (recorded in FAILED_APPROACHES.md). Monotonicity of the profile as a route to C1309. By Lemma INC the only bound monotonicity gives is
    |err| <= [a(k) - a(v_0 - 1)] + polylog [a(v_0 - 1) - a(0)].
The first bracket is at most the unmatched planted advantage, which is FLIP, equivalent to (SPR) by R372. The second bracket is the advantage of planting a clique of constant size v_0 - 1. So the reduction is circular. The extremal (step) profiles show the bound is tight for monotone sequences in general. Excluding steps needs information about the circuit (no constant-size or Theta(log n)-size clique detection at constant density, R374), not monotonicity.

What survives. Lemma INC isolates the two non-circular ingredients:
- (i) a(v_0 - 1) - a(0) <= polylog (1 + I) / N. Planting a constant-size clique costs at most a constant number of edge pivotalities; this is a constant-size statement, (H1)-type.
- (ii) cancellation between sum_(l >= v_0) d_l and the low-order extrapolation. This holds when the profile is smooth at a scale in i much larger than k.
Conjecture C1310 (scale of the profile). For every polynomial-size monotone m at constant density, a(i) = G_m(i) + r(i) on 0 <= i <= C log n, where G_m extends to a function with |G_m^(j)| <= C_j (delta_m / s_m^j) for a scale s_m >= k (log n)^(C), delta_m = a(k) - a(0), and |r| <= polylog (1 + Delta I)/N. With C1310, the error is O(delta_m (k / s_m)^(v_0)) + polylog |r|. This is within the allowance once delta_m <= polylog (no bound on delta_m needed beyond 1) and s_m >= k N^(1/v_0) polylog. That form is weaker than (SPR) and non-circular, but it asks for a profile scale of N^(1/v_0), which needs v_0 >= 2 log N / log n of order 4 for edge-type scales n^(1/2). Consistent with the count-statistic results.

Literature: extreme rays of monotone cones (standard convex geometry). For the scale condition, cf. the role of the 'width' of the threshold window in sharp-threshold theory (Friedgut-Kalai 1996; Bourgain's appendix to Friedgut 1999): a polynomial-size monotone property has threshold width at least about 1/log n in p, here translated into the clique-size variable. No direct reference.
[Auditor, run 92: ERROR in the sentence on threshold width (not used in any proof). Friedgut-Kalai give an UPPER bound O(log(1/epsilon) / log n) on the width of symmetric monotone properties; there is no lower bound of order 1 / log n for polynomial-size monotone properties. Counterexample: the edge majority [#edges >= N/2] has polynomial size and width Theta(1/n). Section 195 (F197) states the correct direction.]

Bearing on P vs NP. Direct and clarifying: profile smoothness cannot come from monotonicity; it needs a scale statement about how fast a polynomial-size monotone circuit's acceptance probability can change as the planted clique grows. C1310 states that scale requirement. It is close in spirit to sharp-threshold width bounds, which is a known and non-circular kind of statement.

Self-critique:
1. C1310 asks for s_m >= k N^(1/v_0), which for v_0 = 5 is n^(0.4) log n. Edge-count profiles have s of about n^(1/2), but statistics with larger per-vertex effect (degree counts at a top vertex) have smaller s. Section 182's intermediate regime may sit exactly there.
2. The analogy with threshold width is loose. Friedgut-Kalai bound the width in p for symmetric properties, whereas the clique-size variable moves a structured set of edges.
3. Ingredient (i) is assumed (H1)-type but was not checked here for general circuits.

## 193. Round 1333 (item 75, round 9/10): profile scale of per-vertex and two-level statistics (computation, R376); synthesis of item 75 (rounds 1325-1333)

Topic check: the statistics expected to have the smallest clique-size profile scale do not have small scales:
- max degree has an exact Newton error far below the allowance for v_0 >= 5 at n = 1e3..1e6;
- the majority-of-subset-majorities circuits of Section 182 have edge-type profiles (curvature proportional to 1/n, scale of order sqrt(n)), not the n^(1/4) a naive independence heuristic suggests.
No polynomial-size circuit with polylog profile scale was found, so there is no F-entry against C1310.

Part A (exact, mpmath 60 digits). Max-degree threshold at the median of the maximum degree, Poisson model a(i) = 1 - exp(-Lambda(i)), where each planted vertex has degree Bin(n - i, 1/2) + (i - 1). The influence I is computed by Russo as d a(0)/dp. k = round(2 ln n).

| n | k | d | a(k) - a(0) | I | N\|err\|/(1+I), v_0 = 3 | v_0 = 5 | v_0 = 7 |
|---|---|---|---|---|---|---|---|
| 1e3 | 14 | 551 | 0.0124 | 73.7 | 38.0 | 1.58 | 0.046 |
| 1e4 | 18 | 5191 | 5.8e-4 | 277 | 27.9 | 0.49 | 9.0e-4 |
| 1e5 | 23 | 50688 | 2.9e-5 | 992 | 19.9 | 0.095 | 1.0e-4 |
| 1e6 | 28 | 502414 | 1.4e-6 | 3474 | 12.3 | 0.012 | 3.2e-6 |

v_0 = 3 gives a ratio that is polylog but not decaying, whereas v_0 >= 5 decays. The profile scale is of order sqrt(n / log n) (a planted vertex gains about i/2 neighbours against a degree tail of slope sqrt(2 log n)/(sqrt(n)/2)), above k N^(1/v_0) for v_0 >= 5 at large n.
[Auditor, run 92: MINOR, two points. (1) The v_0 = 3 column does decrease (38.0, 27.9, 19.9, 12.3), slowly. (2) 'above k N^(1/v_0) for v_0 >= 5 at large n': sqrt(n / ln n) / (k N^(1/5)) is 0.062, 0.053, 0.047 at n = 1e3, 1e4, 1e5 and still decreasing; it exceeds 1 only beyond about n = 1e30. The observed decay of the table comes from the factor I in the allowance, not from the sufficient condition of C1310. Rows n = 1e3, 1e4, 1e5 reproduced with decimal arithmetic; n = 1e6 and Part B not rerun.]

Part B (Monte Carlo, nested planting, 20000 samples, k = 10, smooth outer threshold window; experiments/s41/r1333_profile_scale.py B). Circuit: majority of m subset-edge-count majorities.

| n | m | a(k) - a(0) | Delta^2 a(0) | Delta^3 | Delta^4 | Delta^5 |
|---|---|---|---|---|---|---|
| 40 | 40 | 0.431 | 1.25e-2 (se 3e-4) | 1.7e-4 (se 7e-4) | 1.5e-3 (se 1.7e-3) | -7.5e-3 (se 3.6e-3) |
| 40 | 400 | 0.425 | 1.35e-2 (se 2e-4) | 6.8e-4 (se 5e-4) | -1.3e-3 (se 1.1e-3) | -5.7e-4 (se 2.3e-3) |
| 80 | 80 | 0.272 | 6.54e-3 (se 2e-4) | 4.0e-5 (se 4e-4) | 4.3e-4 (se 9e-4) | -1.9e-3 (se 1.9e-3) |
| 80 | 800 | 0.286 | 6.94e-3 (se 1e-4) | -1.5e-4 (se 2e-4) | 1.2e-4 (se 5e-4) | -5.1e-5 (se 1.1e-3) |

Reading the table:
- The curvature Delta^2 a(0) halves when n doubles (1.25e-2 to 6.5e-3), for both m = n and m = 10n. This is the edge-count scaling c ~ (1 - p)/(2 sigma_edges) ~ 1/n, so the profile is G(c i^2) with i-scale 1/sqrt(c), of order sqrt(n).
- The third to fifth differences are within 2 standard errors of 0. The scale estimate sqrt(|Delta^2|/|Delta^4|) is noise-limited (2.9 to 7.6) and is only a lower bound.
- The m = n circuits (the non-cancelling intermediate regime of Section 182 at v_0 = 5) show no visible small scale either.
- Why not n^(1/4): the inner gates are positively correlated through the global edge count, so the outer count fluctuates on the scale m, not sqrt(m), and the planted shift is measured against that.

**Observation R376 (PENDING AUDIT).** Max-degree thresholds have exact Newton error N|err|/(1+I) of 0.012 (v_0 = 5) and 3.2e-6 (v_0 = 7) at n = 1e6, decaying in n. Majority-of-subset-majorities circuits (m = n, 10n; n = 40, 80) have profile curvature proportional to 1/n and no resolved higher-order structure. No candidate for a polylog profile scale.

### Synthesis of item 75 (rounds 1325-1333)

Results (all PENDING AUDIT):
- R368: closed-walk tests stay at polylog/N.
- R369 (AND2): one gate, explicit errors.
- R370 (TAILF): closed form of the tail.
- R371 (FLIP): absolute, depth-free tail bound by the flip probability.
- R372 (FLIP-SPR): FLIP is equivalent to (SPR), so it is circular (F195).
- R373 (NEWTON): the averaged signed tail equals the Newton extrapolation error of the clique-size profile.
- R374: K_s circuits are fine at constant density; jumps need sparse density.
- R375 (INC): the increment form; monotonicity is circular (F196).
- R376: per-vertex and two-level profiles have scale of order sqrt(n).

The conditional chain now reads:
    milestone B' <= (H1) + C1282 + R295 + R337 + R364,
    C1282 (fixed |K|) <=> C1309 (profile smoothness)   [R373, exact],
    C1309 <= C1310 (profile scale s_m >= k N^(1/v_0) polylog) + constant-clique bound ((H1)-type)   [R375],
with C1306/C1307 (structural, circuit-level) as one possible mechanism for C1310.

What changed in item 75:
- The tail condition lost all reference to circuit structure and depth. It is now a statement about one function of one integer variable per circuit.
- Two tempting shortcuts were closed as circular: FLIP (F195) and monotonicity (F196).
- The remaining hypothesis C1310 is a quantitative scale condition. It is non-circular because it allows a large advantage delta_m and asks only that the advantage grow smoothly in the clique size. It is in the spirit of threshold-width results.
- Every natural polynomial-size statistic tested has scale of order sqrt(n) or more, enough for v_0 >= 5.

Honest assessment: C1310 is still average-case monotone planted-clique hardness in disguise. A circuit with a sharp profile at sizes v_0..C log n would distinguish planted cliques by size, which polynomial-size monotone circuits are believed (Rossman) not to do. The gain is a clean, one-dimensional target that can be tested and attacked by threshold-width methods.

Bearing on P vs NP. Direct: item 75 reduces the main open condition of the milestone-B' route to a one-dimensional smoothness statement (C1310), with all structural detours either proved (TAILF, NEWTON, INC) or shown circular (F195, F196).

Self-critique:
1. The majority-of-majorities estimates resolve only Delta^2. Higher differences are noise-dominated, so C1310 is untested beyond curvature at these sizes.
2. The max-degree model is Poisson. Dependence between vertex degrees is ignored, which is accurate in the tail but not at the precision 1/N without proof.
3. The synthesis rests on many PENDING AUDIT items (R368 to R376). In particular R373's exchangeability assumption needs K independent of W and exchangeable inside K, which holds for the planted model of Section 143 but should be checked against the actual slice construction of R337.

## 194. Round 1334 (item 75, round 10/10): exchangeability in NEWTON corrected (Lemma NEWTON', R377); random-|K| form; pequalnp recheck; closing summary of item 75

Topic check: R373 claimed that a(i) = E_W m(W + E(V)) depends only on |V| "by exchangeability", but that needs m to be vertex-symmetric, and the slices m_j of R337 are not graph properties in general. The corrected statement averages over the planted set instead: since K is uniform given |K| and independent of the vertex-exchangeable W (for G(n, p') and for the density mixture), NEWTON holds with the averaged profile a-bar(i) = E m(W + E(V)) over a uniformly random i-set V, the same function for every |K|. Nothing downstream changes, because C1309 and C1310 are restated for a-bar.

**Lemma NEWTON' (R377, PENDING AUDIT; replaces the exchangeability clause of R373).** Let W have a law invariant under vertex permutations (G(n, p') or any mixture over p), K a random vertex set independent of W with Pr[K = A] depending only on |A| (e.g. each vertex independently with probability kappa/n), and m any function of the edges (no symmetry assumed). Put a-bar(i) = E m(W + E(V)) with V uniform among i-subsets of [n], independent of W. Then:
- for every k, E[Tail_{v_0}(f_W) | |K| = k] = a-bar(k) - P_(v_0 - 1)[a-bar](k);
- averaging over |K|, E Tail_{v_0} = E[a-bar(|K|) - P_(v_0 - 1)[a-bar](|K|)], where the interpolant P_(v_0 - 1)[a-bar] through a-bar(0), ..., a-bar(v_0 - 1) does not depend on |K|;
- for |K| < v_0 the error term vanishes (the interpolant is exact), consistent with the empty tail.

Proof. By TAILF, for fixed K, Tail_{v_0}(f_W) = sum_V c_V(|K|) m(W + E(V)), V subset of K, with c_V depending only on |V| and |K|. Given |K| = k, K is a uniform k-set, so for each i a uniformly chosen i-subset of K is a uniform i-subset of [n], independent of W. Hence E[sum_(|V| = i) m(W + E(V)) | |K| = k] = C(k, i) a-bar(i). Then E Tail = sum_i C(k, i) c_i(k) a-bar(i), which is the Newton form of R373 for the sequence a-bar. Averaging over k completes the proof. The vertex-exchangeability of W is used only to make a-bar independent of which uniform set is chosen; that holds without it, by the definition of a-bar as an average. []

Consistency with the slice construction (R337) and the mixture. The slices m_j = [J >= j] are monotone circuits built from a circuit for f and its negation outputs. They need not be vertex-symmetric even when f is (the negation outputs a*(x) are arbitrary sub-functions). NEWTON' needs no symmetry of m, so it applies to every m_j. The milestone-B' planted model draws W from the density mixture p ~ U[p_0, p_0 + Delta] and then G(n, p') with density matching, which is vertex-exchangeable, and draws K independently by vertex-wise Bernoulli(kappa/n), so it is uniform given its size. Both hypotheses hold. The computations of Sections 190, 191 and 193 used symmetric statistics, where a = a-bar, and are unaffected.

Restated conjectures (same content):
- C1309: |E_(|K|)[a-bar(|K|) - P_(v_0 - 1)[a-bar](|K|)]| <= polylog (1 + Delta I(m))/N; it suffices for every k <= C log n.
- C1310: a-bar = G_m + r on 0..C log n with the scale condition of Section 192.

pequalnp recheck (/home/claude/ext/pequalnp-proofs, git fetch --depth=1): FETCH_HEAD = 4db4bf9, unchanged since round 1284. No new files and no bearing. Next recheck in round 1344.

### Closing summary of item 75 (rounds 1325-1334)

Results (all PENDING AUDIT; R370, R371 and the FLIP-SPR proposition passed audit 91 with MINOR annotations):
- R368: closed-walk tests.
- R369 (AND2): one-gate step with explicit errors.
- R370 (TAILF): closed form of the tail.
- R371 (FLIP): absolute, depth-free bound.
- R372 (FLIP-SPR): equivalence, hence circular (F195).
- R373/R377 (NEWTON, NEWTON'): the signed tail equals the Newton extrapolation error of the averaged clique-size profile.
- R374: K_s circuits.
- R375 (INC): increment form; monotonicity is circular (F196).
- R376: profile scales of per-vertex and two-level circuits.

Conditional chain at the close of item 75:
    milestone B' <= (H1) + C1282 + R295 + R337 + R364,
    C1282 <=> C1309 (profile smoothness of a-bar)   [R373, R377],
    C1309 <= C1310 (profile scale) + constant-clique bound   [R375].

Main open problem: C1310. It is a one-dimensional smoothness statement about how fast a polynomial-size monotone circuit's acceptance probability can change with the planted clique size, at sizes up to C log n and to precision polylog (1 + I)/N. Item 76 attacks it with threshold-width methods.

Literature (round 1334): no new reference; the pequalnp repository is unchanged.

Bearing on P vs NP. Direct: item 75 removed all circuit-structure and depth hypotheses from the tail condition (exact equivalence with profile smoothness, valid for the non-symmetric slices of R337 after the correction above), closed two circular shortcuts, and left a single, testable, non-circular hypothesis.

Self-critique:
1. NEWTON' averages over K. C1282 as stated in Section 143 is an expectation over (W, K), so the averaged form is what is needed, but any later use of per-K tails (for example in variance or Cauchy-Schwarz steps of ULR') would need the unaveraged form, which is not a function of |V| alone.
2. The density matching shifts p' by C(kappa, 2)(1 - p)/N depending on |K|, so in the mixture W and |K| are not exactly independent. Conditioning on |K| first and then drawing W at the matched density keeps NEWTON' valid conditionally, but a-bar then depends on k through p'(k). That adds a smooth k-dependence of order k^2/N, which the extrapolation absorbs only up to its own v_0-th difference, of order k^(2 v_0)/N^(v_0), negligible.
   [Auditor, run 92: MINOR. With the density matching of Sections 95 and 96 (p = p' + (1 - p') a^2, a = kappa / n, a function of the rate and not of the realised |K|), W and K are independent and this point does not arise. If the matching were tied to |K|, the second bullet of NEWTON' (interpolant independent of |K|) would be false and only the first bullet (one profile a-bar_k per k, at density p'(k)) would hold; the estimate 'k^(2 v_0) / N^(v_0)' is then not what is needed, the requirement is C1309 for each profile a-bar_k.]
3. Item 75 produced reformulations and consistency checks, not a proof. The hard core, average-case monotone hardness of planted clique at polylog/N precision, is unchanged in substance; only its form is cleaner.

## 195. Round 1335 (item 76, round 1/10): the clique-size path in the edge lattice; star-to-random ratio (Lemma STAR, R378); threshold-width theorems point the wrong way (F197)

Topic check: along the nested path X_i = W + E(V_i), step i adds a star from a uniform new vertex to V_(i-1). The first difference of the averaged profile is exactly (i - 1)(1 - p)(I/N) rho_m(i), where rho_m(i) is the star-to-random effectiveness ratio and rho_m(2) = 1 exactly. Threshold-width theorems (Friedgut-Kalai, Bourgain, Hatami) bound the width from above, i.e. influence from below. C1310 needs upper bounds on high-order differences of the profile, which is the opposite direction, so the transfer fails (F197). The right object is the smoothness of rho_m in i; for max degree rho(i) = exp((i + O(1))/s) with s of order sqrt(n / log n).

Setting. Fix a uniform random order x_1, x_2, ... of [n] independent of W ~ G(n, p') (or the mixture), V_i = {x_1, ..., x_i}, X_i = W + E(V_i). Then a-bar(i) = E m(X_i) (V_i is a uniform i-set), X_0 = X_1 = W, and X_i - X_(i-1) = the absent pairs of the star {x_i y : y in V_(i-1)}, about (i - 1)(1 - p) of them.

**Lemma STAR (R378, PENDING AUDIT).** For every monotone m, with I(m) = sum_e Pr_W[e pivotal for m],
    a-bar(i) - a-bar(i - 1) = (i - 1)(1 - p) (I(m)/N) rho_m(i),   rho_m(i) >= 0,   rho_m(2) = 1,
where rho_m(i) is defined by this identity. Further:
- rho_m(i) = 1 for all i if m depends on W only through the edge count, to first order in 1/sigma.
- The Newton error of the profile is err = (1 - p)(I/N) [sum_(l >= v_0) (l - 1) rho(l) + sum_(l < v_0) gamma_l (l - 1) rho(l)] (Lemma INC).
- So C1309 at the milestone-B' allowance tau (1 + Delta I)/N holds iff the Newton-type error E_rho of the sequence (l - 1) rho_m(l) is at most tau Delta (1 + o(1)) up to the 1/I part.
Proof.
1. X_2 - X_1 is the single pair x_1 x_2, a uniform pair independent of W. So a-bar(2) - a-bar(1) = Pr[x_1 x_2 absent in W and pivotal] = (1 - p) (1/N) sum_e Pr[e pivotal] by independence of e's status from its pivotality. This gives rho(2) = 1.
2. Monotonicity gives a-bar(i) - a-bar(i - 1) >= 0.
3. The Newton form follows by substituting the increments into INC (R375). []
[Auditor, run 92: MINOR. Step 1 uses that the status of e is independent of its pivotality, which holds in G(n, p') for a fixed p'. For the density mixture named in the Setting, the identity is a-bar(2) - a-bar(1) = E_p[(1 - p) I_p] / N, and rho_m(2) = 1 fails if rho is normalised by the mean p and the mean I (monotone m on 4 vertices, p in {3/10, 7/10}: rho(2) = 0.724). Either work conditionally on p or normalise by E_p[(1 - p) I_p]. The lemma also needs I(m) > 0.]
Consequences.
(a) If rho_m(l) <= polylog for all l <= k, then |E_rho| <= polylog sum_l |gamma_l| l = polylog. So C1309 holds at the B' scale with no smoothness. But sum_l (l - 1) rho(l) (1 - p) I/N = a-bar(k) - a-bar(0) is the unmatched advantage, so per-step boundedness of rho (rho >= 0) is equivalent to FLIP, hence circular (R372). This is the step-wise form of F195/F196.
(b) The non-circular content of C1310 in this language: rho_m may be large, but l -> (l - 1) rho_m(l) must have small v_0-th differences relative to its size (smoothness of the star-effectiveness ratio along the clique path).

Calibration (experiments/s41/r1335_star_vs_random.py; Poisson model of R376, exact in mpmath). Max-degree threshold at the median, rho(i) for i = 2..k:
- n = 1e3 (k = 14): 1.00, 1.08, 1.16, ..., 2.24, 2.41;
- n = 1e4 (k = 18): 1.00, 1.03, ..., 1.54, 1.58;
- n = 1e5 (k = 23): 1.00, 1.01, ..., 1.23, 1.24.
rho(2) = 1 exactly as the lemma says, and rho(i) is about exp((i - 2)/s) with s = 14, 37, 99. The predicted sqrt(n / log n) is 12, 33, 93. The star edges become more effective because they pile up at one vertex, but only on the degree-tail scale sqrt(n / log n), which is far above k. So the profile is smooth at that scale, consistent with R376.

F197 (recorded in FAILED_APPROACHES.md). Threshold-width (sharp-threshold) theorems as a route to C1310.
- Friedgut-Kalai (symmetric monotone properties have threshold width O(log(1/epsilon)/log n) in p), Bourgain/Friedgut (non-sharp thresholds are approximated by local properties) and Hatami's structure theorem all give lower bounds on total influence (sharpness) or structure when influence is small.
- C1310 needs upper bounds on the high-order differences of a-bar(i), equivalently smoothness of rho_m(l); a lower bound on I says nothing about them.
- The only general upper bound for monotone m, I(m) = O(sqrt(N)) (from the edge-isoperimetric/majority bound), controls first differences of the p-profile and, via STAR, only first differences of a-bar if rho is bounded, which is circular by (a).
- So no transfer of width bounds gives s_m >= k N^(1/v_0), or even s_m >= polylog. Item 76 (i) should instead look for a smoothness mechanism for rho_m (for example concentration of the planted-law influences I^(pl)_l along the path).
What survives: Hatami's theorem in the low-influence regime (I = O(1)) gives m close to a junta-like local function; for those, profiles are polynomial in i of bounded degree up to small error, i.e. smooth. This could cover the case I(m) <= polylog, where the allowance is about 1/N and smoothness matters most. To be examined in round 1336.

Literature: Friedgut, E. and Kalai, G., Proc. AMS 124 (1996); Friedgut, E., JAMS 12 (1999) with Bourgain's appendix; Hatami, H., A structure theorem for Boolean functions with small total influences, Ann. of Math. 176 (2012) 509-533; Kahn, J., Kalai, G. and Linial, N., The influence of variables on Boolean functions, FOCS 1988 (influence bounds for monotone functions). No reference treats influence along a planted-clique path.

Bearing on P vs NP. Direct and corrective for item 76: the natural tool family (sharp thresholds) points the wrong way. The precise object is now the star-effectiveness ratio rho_m(l) along the clique path, with rho_m(2) = 1 exact. Its boundedness is equivalent to the target, which is circular; its smoothness is the non-circular C1310.

Self-critique:
1. The claim that width theorems give only lower bounds on influence is correct for the cited theorems. But Bourgain's and Hatami's theorems also give structure (approximation by juntas) in the low-influence case, which could imply smoothness there; this is not yet used.
2. The calibration uses one symmetric statistic. Circuits with rho_m growing fast but smoothly (for example exp(l^2/s)) would satisfy C1310 with s replaced by sqrt(s), so the real requirement is on the exponent's scale, not on rho itself.
3. Lemma STAR uses the uniform-order coupling. For non-symmetric slices m_j the identity holds in the averaged form (R377), but rho_m(l) then mixes the effects of different stars and may hide cancellations.

## 196. Round 1336 (item 76, round 2/10): low-influence monotone functions: exact vertex-juntas have polynomial profiles (Lemma VJUNTA, R379); the junta-approximation route fails at precision 1/N (F198); deep-tail max-degree thresholds (computation)

Topic check: a monotone function that depends only on pairs inside a vertex set S has a clique-size profile that is a polynomial of degree |S| in i, with its degree->= v_0 part of size (2|S| k/n)^(v_0). So exact vertex-juntas satisfy C1309 with room to spare. But Friedgut/Hatami give junta approximations only to error epsilon with junta size exp(O(I/epsilon)), useless at epsilon = polylog/N, so the low-influence case is not closed by structure theorems (F198). Deep-tail thresholds (rare events) are harmless, because their absolute profile is tiny.

**Lemma VJUNTA (R379, PENDING AUDIT).** Let m depend only on the pairs inside S, |S| = s, and let a-bar be its averaged profile. Then
    a-bar(i) = sum_(T subset of S) g_T h_(|T|)(i),   g_T = E_W m(W + E(T)),   h_t(i) = [i]_t [n - i]_(s - t) / [n]_s
([x]_j the falling factorial), a polynomial of degree <= s in i. For k <= C log n and s <= polylog,
    |a-bar(k) - P_(v_0 - 1)[a-bar](k)| <= (1 + B(k, v_0)) 2^s (2 s k / n)^(v_0),
which is polylog n^(-v_0) and far below 1/N for v_0 >= 3.
Proof.
1. V_i is a uniform i-set independent of W, and m(W + E(V_i)) depends on V_i only through T = V_i cap S. Pr[V_i cap S = T] = h_(|T|)(i).
2. Expanding h_t(i) in powers of i/n: [n - i]_(s-t)/[n]_s = n^(-t) prod_j (1 - (i + j)/n)/(1 - j/n) up to the factors from [n]_s. The coefficients of i^j for j >= v_0 are at most C(s, j) n^(-j) in absolute value times n^(-t) [i]_t, which is bounded by 1.
3. Take Q = the truncation of a-bar to degree < v_0 in this expansion; it is a polynomial of degree < v_0 in i. Then max_(i <= k) |a-bar(i) - Q(i)| <= 2^s sum_(j >= v_0) C(s, j)(k/n)^j <= 2^s (2sk/n)^(v_0).
4. By TAILF (R370) the Newton error is at most (1 + B) times this maximum. []
[Auditor, run 92: GAP in steps 2 and 3, repaired. The monomial coefficients of [i]_t are Stirling numbers, and the claimed coefficient bound and the truncation 'in this expansion' are not justified as written. The stated bound is nevertheless true (exact worst case over 0 <= g <= 1 on a grid n = 50..1e6, s = 3..60: at most 3.3e-5 of it). A complete proof of a stronger bound, without the factors 2^s and (1 + B) and valid for every s, is Lemma VJUNTA' in the Auditor revision of run 92 at the end of this file: |err| <= sum_(u = v_0)^(min(s, k)) C(k, u) 2^(u-1) C(s, u) / C(n, u) <= (2sk/n)^(v_0) e^(2sk/n) / (2 v_0!).]
Remark. Vertex-juntas include edge-juntas on few edges (the dictator x_e: a-bar(i) = p + (1 - p) C(i, 2)/N, degree 2, Newton error 0) and all functions of the subgraph induced by a fixed small vertex set.

F198 (recorded in FAILED_APPROACHES.md). The junta-approximation route to C1310 in the low-influence case. Friedgut's junta theorem gives, for I(m) <= C, a junta J on exp(O(C/epsilon)) coordinates with Pr_W[m != J] <= epsilon. Hatami's theorem gives a similar statement for p-biased measures with 'pseudo-juntas'. Three reasons this fails:
- Precision. The Newton error of m - J is at most (1 + B) max_i |a-bar_m(i) - a-bar_J(i)|, and the profiles are expectations under the planted laws X_i, not under W. Contiguity of X_i to W costs at least the planted advantage, which is circular (F195). Even ignoring this, epsilon must be polylog/N, which forces a junta size of exp(N), not polylog.
- No exact substitute. LOCPAT (R351) splits off local parts exactly, but a low-influence monotone function is typically an OR of many rare local events (e.g. [some vertex has degree >= d] for d deep in the tail), which is not a vertex-junta. Inclusion-exclusion over the local events has as many terms as events, with no control on its profile beyond the trivial one.
- What does work for such ORs is absolute smallness, below.
So structure theorems do not give C1310 at the needed precision; the low-influence case must be handled by absolute size, by exact locality, or by a different mechanism.

Computation (experiments/s41/r1336_tail_maxdeg.py; exact mpmath, 80 digits, Poisson model). m_d = [max degree >= d], d moved from the median d_med of the maximum degree to n - 2 (fractions 0 to 1); k = round(2 ln n). The profile scale shrinks from sqrt(n) to O(1): a(k)/a(0) grows up to 54 at n = 200 and 113 at n = 1000. But N|err|/(1 + I) is:

| n | frac 0 (median) | 0.25 | 0.5 | 1.0 |
|---|---|---|---|---|
| 200 (v_0 = 5) | 0.78 | 1.7e-2 | 1.2e-10 | 4.4e-50 |
| 1000 (v_0 = 5) | 1.58 | 1.2e-17 | 3.3e-62 | 1.0e-287 |
| 5000 (v_0 = 5) | 0.84 | 2.8e-84 | 4.0e-307 | 9.7e-1489 |

The ratio is largest at the median (polylog, decaying for v_0 = 7: 0.33, 0.046, 4.2e-4). Steep profiles occur only where the absolute probability is exponentially small, so N a(k) is tiny. This is the general picture for rare-event ORs: the steepness of the profile is paid for by the smallness of a(k). For monotone m with a(0) <= epsilon_0, |err| <= (1 + B) a(k), and a(k) <= a(0) exp(O(k s^(-1))) on the scale s of the tail.

Observation 196.1 (heuristic, recorded with R379). The low-influence danger zone for C1310 is not 'rare events' (absolute smallness) and not 'juntas' (VJUNTA), but functions with I(m) <= polylog, Pr[m] in [epsilon_0, 1 - epsilon_0], that are not close to vertex-juntas. By Friedgut-Kalai such functions are far from symmetric; for slices m_j of R337 this is possible, since they need not be graph properties.
[Auditor, run 92: GAP in the inference 'By Friedgut-Kalai such functions are far from symmetric'. Friedgut-Kalai give I >= c log n for symmetric monotone properties with probability in [epsilon_0, 1 - epsilon_0]; that excludes symmetry only when I = o(log n), not when log n <= I <= polylog. The observation is correct with 'I(m) = o(log n)' in place of 'I(m) <= polylog'.]

Literature: Friedgut, E., Boolean functions with low average sensitivity depend on few coordinates, Combinatorica 18 (1998) 27-35; Hatami 2012 (as in round 1335). No reference gives junta approximations at precision polynomially small in the number of variables. Known lower bounds on junta size (tribes-type functions) show that error 1/N with polylog juntas is impossible in general.

Bearing on P vs NP. Direct and partial: the low-influence case splits into three parts:
- exact vertex-juntas: proved (R379);
- rare events: harmless by absolute size (computation);
- constant-probability low-influence non-local functions: open, and structure theorems cannot reach it (F198).
The last part matters because the R337 slices are non-symmetric.

Self-critique:
1. VJUNTA's bound is crude (2^s); with s = polylog it is n^(o(1)) and harmless, but for s = n^(epsilon) it fails, and juntas on n^(epsilon) vertices are polynomial-size circuits.
   [Auditor, run 92: superseded by Lemma VJUNTA' (Auditor revision, run 92): the factor 2^s is not needed. For s = n^epsilon the Newton error is at most polylog n^(-(1 - epsilon) v_0), below 1/N as soon as (1 - epsilon) v_0 > 2.]
2. The rare-event computation is for one family. An OR of rare events, each with steep profile, whose union has constant probability (e.g. many tail statistics on different vertex subsets) would combine constant a(0) with steep pieces. This is the intermediate regime again, and it is not covered.
3. Observation 196.1 is a heuristic classification, not a theorem; whether non-symmetric constant-probability low-influence slices actually arise from circuits for CLIQUE-like f is unknown.

## 197. Round 1337 (item 76, round 3/10): ORs of many rare steep events with constant total probability (computation, R380): no violation; steepness and hitting probability trade off

Topic check: the danger case of Section 196 (an OR of polynomially many rare events, each with a steep clique-size profile, at constant total probability) does not violate C1309. The ratio N|err|/(1+I) stays at most 5.2 for v_0 = 5 and decays for v_0 = 7 over n = 200..5000, t from 2 log2 n to n/2, M = n, n^2. Mechanism: a planted vertex hits a given S_j with probability t/n, and the steepness per hit is exp(lambda) with lambda of order sqrt(log(Mt)/t). Their product bounds the effective growth rate of the profile in i by about sqrt(t log n)/n <= sqrt(log n / n), so the profile scale is at least sqrt(n / log n), as for max degree.

Construction. m = OR_(j <= M) E_j, E_j = [some vertex of S_j has >= d neighbours inside S_j], S_j uniform t-subsets, d the integer making Lambda(0) closest to ln 2. Poisson/independence model across j: a(i) = 1 - exp(-Lambda(i)), Lambda(i) = M E_r[(t - r) q_(t-1)(d) + r q_(t-r)(d - r + 1)], r ~ Hypergeom(n, t, i). The averaged profile is approximated by the exponential of the averaged intensity, which is justified by the law of large numbers over j. This is a polynomial-size monotone circuit (sorting-network degree thresholds inside each S_j, then an OR).

Computation (experiments/s41/r1337_or_rare.py; mpmath, 60 digits; exact hypergeometric and binomial tails; k = round(2 ln n)). N|err|/(1+I), v_0 = 5 / v_0 = 7 (cases with a(0) about 1, where the integer d overshoots, omitted):

| n | t | M = n | M = n^2 | I (M = n^2) |
|---|---|---|---|---|
| 200 | 14 to 16 | 0.027 to 0.20 / 1e-3 to 2e-3 | (a(0) about 1) | |
| 200 | 50 | 0.021 / 0.066 | 1.63 / 0.118 | 17.8 |
| 200 | 100 | 1.74 / 0.353 | 2.91 / 1.31 | 33.0 |
| 1000 | 20 to 32 | 1e-3 to 0.012 / 2e-5 to 5e-5 | 0.034 / 1e-4 | 17.2 |
| 1000 | 250 | 0.709 / 4.9e-3 | 1.31 / 0.034 | 68.1 |
| 1000 | 500 | 2.16 / 0.041 | 5.22 / 0.071 | 94.2 |
| 5000 | 25 to 71 | 3e-4 to 1.5e-3 / 1e-7 to 1e-6 | 5.2e-3 / 1.8e-6 | 35.2 |
| 5000 | 1250 | 0.326 / 3.9e-4 | 0.745 / 3.1e-3 | 166 |
| 5000 | 2500 | 1.10 / 5.7e-3 | 2.37 / 0.024 | 236 |

Reading the table:
- The largest values come from large subsets (t = n/2) with many events (M = n^2). They stay bounded (2.9, 5.2, 2.4 at v_0 = 5) and decay quickly at v_0 = 7 (1.31, 0.071, 0.024).
- Small subsets (t of order log n) are steep per hit (lambda = O(1)), but the profile is a polynomial in i with coefficients (t e^lambda / n)^j, as in VJUNTA (R379). The degree->= v_0 part is negligible.
- The influence grows with t (I of order t / sqrt(log) in the large-t regime). This raises the allowance and compensates the larger advantage.

**Observation R380 (PENDING AUDIT).** For ORs of rare degree-type events on t-subsets, at constant probability, the effective profile growth rate per planted vertex is at most (t/n)(e^lambda - 1), with lambda the log-slope of the per-event tail at probability 1/(Mt):
- lambda = O(sqrt(log(Mt)/t)) for t >> log(Mt);
- lambda = O(1) for t of order log(Mt).
Hence the rate is O(sqrt(t log n)/n + log n / n) = O(sqrt(log n / n)), and the profile scale is at least sqrt(n / log n) in all regimes. Computation as above. A heuristic statement for this family, consistent with C1310.

Mechanism, general form (conjectural, part of C1310). Steepness in i requires a planted vertex to meet a structure on which the circuit is sensitive to a large local change. At constant density a structure of size t is met by a planted vertex with probability t/n, and is sensitive to a local change of size r only through a tail slope that decreases like t^(-1/2) once t >> log n. Both effects keep the scale >= sqrt(n / polylog). This is the clique-size analogue of the fact that local events cannot create sharp thresholds in p at constant density.

Literature: hypergeometric local limits and Poisson approximation for unions of rare dependent events (Barbour-Holst-Janson, Poisson Approximation, Oxford 1992, Ch. 2) justify the independence model up to the dependency-graph error; that error is not computed here.

Bearing on P vs NP. Consistency: the most promising construction against C1309 in the low-influence/constant-probability regime fails for a quantitative reason (hitting probability t/n against steepness), which suggests the shape of a proof of C1310 for OR-type circuits.

Self-critique:
1. The independence model across j ignores the correlation through shared vertices and edges. For M = n^2 subsets of size n/2 every pair overlaps heavily, and the true union probability is not 1 - exp(-Lambda). The error enters a(i) at order Lambda^2 times the correlations, which are not computed.
2. Only degree-type events. Events with steeper local response (for example 'S_j contains a K_r' for r about log t, where planting r vertices of S_j completes the clique at once) have lambda growing with r. This is the subgraph-detection mechanism of R374 restricted to subsets, and needs a separate check (next round).
3. The averaged-profile approximation E[1 - exp(-Lambda_V)] of about 1 - exp(-E Lambda_V) uses concentration over j. With M = n and steep events, Lambda_V may be dominated by a few j with large r, and then Jensen's gap matters.

## Auditor revision (2026-12-07, second AI audit, run 92: Sections 190 to 196, rounds 1330 to 1336)

Scope: Sections 190 (Lemma NEWTON, R373, corollary, C1309), 191 (Observation 191.1, R374), 192 (Lemma INC, R375, F196, C1310), 193 (R376, synthesis), 194 (Lemma NEWTON', R377), 195 (Lemma STAR, R378, F197) and 196 (Lemma VJUNTA, R379, F198, Observation 196.1) as of commit 7e1d637. Original text kept; nine bracketed annotations '[Auditor, run 92: ...]' were inserted. Full pass: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 92); script: audits/scripts/audit_r1330_r1336_newton_inc_star_vjunta.py.

Findings.
- R373 (NEWTON, symmetric m), R377 (NEWTON'), R375 (INC), R378 (STAR, fixed p'): second AI audit: no gap found. NEWTON' was checked by brute force from the Moebius definition of the tail for a random non-symmetric, non-monotone m on 5 vertices (exact rationals, p' = 1/2 and 1/3, k = 3, 4, 5, all v_0 < k).
- R379 (VJUNTA): identity: no gap found. Bound: second AI audit: gap repaired (steps 2 and 3 of the proof), by the following lemma.
- ERROR (Section 192, literature paragraph, no downstream use): 'a polynomial-size monotone property has threshold width at least about 1/log n'. False (edge majority, width Theta(1/n)); Friedgut-Kalai is an upper bound on the width.
- GAP (Observation 196.1, heuristic): Friedgut-Kalai exclude symmetry only for I = o(log n).
- MINOR: seven (see the annotations): constants in the second bullet of the corollary of NEWTON; exponent n^(1 - ceil(v_0/2)) in Section 191; 'v_0 = 3 not decaying' and 'above k N^(1/v_0)' in Section 193; density matching in Self-critique 2 of Section 194; rho_m(2) = 1 under the mixture; 'forces a junta size of exp(N)' in F198 (the theorem's bound becomes vacuous; nothing is forced).

**Lemma VJUNTA' (auditor, run 92; replaces steps 2 to 4 of the proof of R379).** Let m be any function with values in [0, 1] that depends only on the pairs inside S, |S| = s, and let a-bar be its averaged profile. Then for all 1 <= v_0 <= k,
    |a-bar(k) - P_(v_0 - 1)[a-bar](k)| <= sum_(u = v_0)^(min(s, k)) C(k, u) 2^(u - 1) C(s, u) / C(n, u) <= (2sk/n)^(v_0) e^(2sk/n) / (2 v_0!).
Proof. Write g(T) = E_W m(W + E(T)) for T subset of S, so a-bar(j) = E g(V_j cap S) with V_j a uniform j-set (step 1 of the author's proof). Fix u and a uniform u-set V_u. A uniform j-subset of V_u is a uniform j-set, so C(u, j) a-bar(j) = E sum_(U subset of V_u, |U| = j) g(U cap S), and
    (Delta^u a-bar)(0) = sum_j (-1)^(u - j) C(u, j) a-bar(j) = E [ sum_(U subset of V_u) (-1)^(u - |U|) g(U cap S) ].
If V_u contains a vertex x outside S, the terms U and U + x cancel in pairs, so the inner sum is 0. If V_u is contained in S, the inner sum has 2^(u - 1) terms of each sign, each in [0, 1], so its absolute value is at most 2^(u - 1). Since Pr[V_u subset of S] = C(s, u) / C(n, u), |(Delta^u a-bar)(0)| <= 2^(u - 1) C(s, u) / C(n, u), and it vanishes for u > s. By Newton's formula (as in R373) the error is sum_(u = v_0)^(k) C(k, u) (Delta^u a-bar)(0), which gives the first bound. For the second, C(k, u) <= k^u / u! and C(s, u) / C(n, u) = [s]_u / [n]_u <= (s/n)^u, so the sum is at most (1/2) sum_(u >= v_0) (2sk/n)^u / u! <= (2sk/n)^(v_0) e^(2sk/n) / (2 v_0!). []
Remarks. (1) No monotonicity is used. (2) The first bound is attained on the test grid (ratio of the exact maximum over 0 <= g <= 1 to the bound: 1). (3) There is no factor 2^s and no factor (1 + B): vertex-juntas on s <= n^epsilon vertices have Newton error at most polylog n^(-(1 - epsilon) v_0), which answers Self-critique 1 of Section 196.

Tests: python3 audits/scripts/audit_r1330_r1336_newton_inc_star_vjunta.py (about 15 s; parts A to F). Reproduced: gamma values and the five examples of Section 192; max-degree tables of Sections 193 (n = 1e3, 1e4, 1e5), 195 (rho) and 196 (n = 200, 1000); K_s table of Section 191 at v_0 = 5. Not rerun: r1330 and r1333 part B (Monte Carlo, numpy absent in this run), n = 1e6 and n = 5000 rows, v_0 = 7 column of Section 191.

## 198. Round 1338 (item 76, round 4/10): ORs of subset clique events (computation, R381): the per-hit steepness 2^(C(j,2)) is paid by the multi-hit probability (rt/n)^j

Topic check: ORs of rare clique events [S_j contains K_r], at constant probability and polynomial size, keep the Newton ratio small: at most 4.0 at v_0 = 5 (n = 200) and below 0.33 for n >= 1000, decaying in n. Planting j vertices of S_j at once multiplies the chance of a K_r by 2^(C(j,2)), but j planted vertices land in the same t-set with probability about (kt/n)^j. The degree->= v_0 part of the profile is therefore of relative size (r/n)^(v_0) 2^(C(v_0,2)), a constant times n^(-v_0): the VJUNTA mechanism. No F-entry.
    [Auditor, run 93: MINOR. Three different small parameters are written for the same quantity: (rt/n)^j in the section title, (kt/n)^j and (r/n)^(v_0) in this paragraph, (rk/n)^(v_0) in R381. From the formula for Lambda(i) the degree-j part is C(t, j) [i]_j / [n]_j times C(t - j, r - j) / C(t, r), of order (r i / n)^j / j!, so (rk/n)^j of R381 is the right one. Sections 197 and 198 were read for consistency only; their tables (mpmath, Poisson model) were not recomputed in run 93.]

Construction. m = OR_(j <= M) [S_j contains K_r], S_j uniform t-subsets, M = ln 2 / (C(t, r) 2^(-C(r,2))) (Pr[m] about 1/2 in the Poisson model). r is the largest value with M <= n^2. The circuit size is about M C(t, r) = ln 2 * 2^(C(r,2)), polynomial iff r = O(sqrt(log n)). Poisson model:
    Lambda(i) = M E_rr[ sum_j C(rr, j) C(t - rr, r - j) p^(C(r,2) - C(j,2)) ],   rr = |V_i cap S_j| ~ Hypergeom(n, t, i).

Computation (experiments/s41/r1338_subset_cliques.py; mpmath 60 digits; k = round(2 ln n)):

| n | t | r | size | a(k) - a(0) | I | N\|err\|/(1+I), v_0 = 5 | v_0 = 7 |
|---|---|---|---|---|---|---|---|
| 200 | 5 | 5 | 7.1e2 | 0.0116 | 6.9 | 0.053 | 1.5e-3 |
| 200 | 11, 14 | 7 | 1.5e6 | 0.0293 | 14.6 | 1.45 | 0.055 |
| 200 | 21 | 8 | 1.9e8 | 0.0447 | 19.4 | 4.01 | 0.694 |
| 1000 | 7 | 6 | 2.3e4 | 1.0e-3 | 10.4 | 0.014 | 2.4e-5 |
| 1000 | 32 | 10 | 2.4e13 | 3.3e-3 | 31.2 | 0.323 | 0.031 |
| 5000 | 9 | 8 | 1.9e8 | 1.1e-4 | 19.4 | 2.0e-3 | 3.8e-6 |
| 5000 | 71 | 12 | 5.1e19 | 2.6e-4 | 45.7 | 0.014 | 2.1e-4 |

At fixed n the ratio grows with r (through 2^(C(v_0,2))-type constants and the influence), but at fixed r it falls by about n^(-1) per factor of 5 in n. The worst case (n = 200, r = 8) has circuit size 1.9e8 > n^3, near the polynomial boundary for this n.

**Observation R381 (PENDING AUDIT).** For ORs of subset clique events at constant probability, the clique-size profile is, in the Poisson model, a sum over j of hypergeometric terms with weights 2^(C(j,2)). Its part of degree >= v_0 in i has relative size O((rk/n)^(v_0) 2^(C(v_0,2))). Hence N|err|/(1+I) = O(r^(v_0) 2^(C(v_0,2)) k^(v_0) n^(2 - v_0) / I) up to the Poisson error. This is polylog n^(2 - v_0) for r = O(sqrt(log n)) (polynomial size) and v_0 constant, and it decays for v_0 >= 3.

Combined picture of item 76 so far (rounds 1335-1338). Every polynomial-size monotone family examined has a clique-size profile whose degree->= v_0 part is suppressed by (k t/n)^(v_0) or by (k/s)^(v_0) with s >= sqrt(n/polylog):
- vertex-juntas (R379);
- deep-tail thresholds (R379 computation);
- ORs of rare degree events (R380);
- ORs of subset clique events (R381);
- per-vertex and two-level statistics (R376).
The two suppression mechanisms are locality (few planted vertices hit any bounded structure) and tail slope (global statistics respond on the scale sqrt(n)). Conjecture C1311 (locality-or-spread dichotomy, a mechanism for C1310): for every polynomial-size monotone m at constant density, each contribution to a-bar(i) of degree >= v_0 in i either comes from structures of size t hit by v_0 planted vertices (weight (kt/n)^(v_0) times polylog steepness) or from statistics of spread >= sqrt(n / polylog) (weight (k^2/s)^(v_0/2)).

Literature: Poisson approximation for clique counts near the clique number (Bollobas-Erdos 1976; Barbour-Holst-Janson Ch. 2); the polynomial-size constraint r = O(sqrt(log n)) is elementary.

Bearing on P vs NP. Consistency plus a candidate mechanism: the steepest local events available to polynomial-size circuits at constant density (clique events inside small subsets) are suppressed by the multi-hit probability. C1311 states the dichotomy that would prove C1310, and it is non-circular (it bounds high-order differences, not the advantage).

Self-critique:
1. The Poisson model for K_r counts near the clique number of G(t, 1/2) is poor (counts are far from Poisson there, and different S_j share vertices). The computed ratios are model values, not exact.
2. The table shows the ratio increasing with r at fixed n. For r = C sqrt(log n) with a large constant C, 2^(C(v_0,2)) is fixed but the influence and k^(v_0) factors may combine badly at moderate n; the asymptotic decay n^(2 - v_0) may set in late.
3. C1311 is a description of the examples, not a theorem. Circuits mixing local and global statistics (AND of a rare local event with a global threshold) are the natural next test.

## 199. Round 1339 (item 76, round 5/10): global counts of local events fall on the spread side: the first Hoeffding projection forces sigma >= sqrt(p(1-p)/N) dmu/dp (Lemma PROJ, R382)

Topic check: thresholds of global counts of local events [#{j : S_j contains K_r} >= T] could be steep only if their fluctuation were as small as for independent events, which would give a ratio up to 19 to 41 at n = 200, as a stress test. But any count of monotone events has a linear (edge-density) component of variance that cannot be removed: Var(C) >= p(1 - p)(d mu/dp)^2 / N. With it the profile is G(x(i)), x(i) of order i^2 rho-bar / n, and the Newton ratio stays <= 0.68 (v_0 = 5) and decays. Such counts are on the spread side of C1311. No F-entry.

**Lemma PROJ (R382, PENDING AUDIT).** Let C be any function of the edges with mu(p) = E_p C. Then under G(n, p)
    Var(C) >= p(1 - p) sum_e (d_e mu)^2 >= p(1 - p) (d mu / dp)^2 / N,
where d_e mu = E[C | x_e = 1] - E[C | x_e = 0].
Consequence. If moreover C satisfies a local limit law at scale sigma = sd(C), then m = [C >= median] has
    a-bar(i) = G((mu-bar(i) - mu-bar(0)) / sigma),   |mu-bar(i) - mu-bar(0)| / sigma <= sqrt((1 - p)/p) N^(-1/2) sum_(l <= i) (l - 1) rho_mu(l),
where mu-bar(i) = E C(W + E(V_i)) and rho_mu is the star ratio of Lemma STAR applied to the mean of C (a linear object, computable exactly).
So the profile is steep only if planted stars raise the mean of C by a factor of about n / k^2 more than random edges.
Proof.
1. The first Hoeffding (Efron-Stein) projection of C is sum_e (d_e mu)(x_e - p). Its variance is p(1 - p) sum_e (d_e mu)^2, and the projection is orthogonal to the remainder.
2. Cauchy-Schwarz over the N pairs gives the second inequality, since d mu / dp = sum_e d_e mu (Russo).
3. The consequence substitutes STAR (R378) for the mean: mu-bar(i) - mu-bar(0) = sum_(l <= i) (l - 1)(1 - p)(mu'/N) rho_mu(l). Dividing by sigma >= sqrt(p(1-p)/N) mu' gives the bound. []

Computation (experiments/s41/r1339_count_local.py; mpmath 50 digits; Gaussian threshold law; Poisson within each set; t = 2 ln n and 4 ln n, r with C(t, r) 2^(-C(r,2)) closest to ln 2, M = n and n^2). Two variance models:
- IND: independent events, sigma^2 = M pi(1 - pi). Not attainable; a stress test.
- PROJ: adds the projection lower bound, p(1-p) mu'^2 / N.

N\|err\|/(1+I), v_0 = 5 / 7:

| n | t, r | M | IND | PROJ |
|---|---|---|---|---|
| 200 | 11, 5 | n^2 | 6.92 / 14.7 | 0.679 / 0.015 |
| 200 | 21, 6 | n^2 | 19.0 / 41.0 | 0.594 / 0.017 |
| 1000 | 14, 5 | n^2 | 7.19 / 2.0 | 0.074 / 4.7e-4 |
| 1000 | 28, 7 | n^2 | 17.5 / 19.7 | 0.131 / 6.8e-3 |
| 5000 | 17, 6 | n^2 | 1.97 / 0.035 | 0.015 / 1.9e-4 |
| 5000 | 34, 7 | n^2 | 5.71 / 0.558 | 0.014 / 8.5e-5 |
| all | | M = n | <= 0.81 / 0.03 | <= 0.40 / 7e-3 |

Reading the table:
- In the unattainable IND model, M = n^2 events make the count fluctuate only like sqrt(M). The planted clique, which completes K_r in every S_j containing >= r planted vertices, then gives a(k) - a(0) of 0.4 to 0.5 (saturation) and Newton ratios up to 41.
- With the projection variance the advantage drops to 0.015 to 0.16 and the ratio to <= 0.68, decaying in n. The density component, sigma >= M pi' / (2 sqrt(N)), grows linearly in M exactly as the planted mean shift does, so increasing M cannot sharpen the profile.

Interpretation for C1311. Global counts of local events are 'spread' statistics: Lemma PROJ makes their scale at least the edge scale divided by the mean star ratio, sqrt(n / rho-bar_mu). rho_mu is a linear (mean) quantity of VJUNTA/hypergeometric type, bounded by 1 + O(polylog (kt/n) 2^(C(r,2))) for these events. This is the first part of C1311 made rigorous modulo the local limit law: for any statistic C, rigidity of the linear projection prevents the 'independent fluctuation' scenario that would make counts of local events steep.

Literature:
- Efron, B. and Stein, C., The jackknife estimate of variance, Ann. Statist. 9 (1981) 586-596 (Efron-Stein / Hoeffding decomposition).
- Janson-Luczak-Rucinski Ch. 6 (subgraph-count variance dominated by edge overlap: the same phenomenon for subgraph counts).
- Russo's formula for d mu/dp = sum_e d_e mu.

Bearing on P vs NP. Direct, partial: removes the most dangerous family for C1311 by a rigorous variance lower bound. Thresholds of any edge-function C are smooth in the clique size unless the mean of C responds superlinearly to planted stars (rho_mu of order n/k^2). That is a statement about linear quantities, checkable for any explicit statistic. What remains for C1310: (a) the local limit law at scale sigma (only the variance is controlled); (b) non-threshold compositions, where the outer function is not a threshold of a single C.

Self-critique:
1. Lemma PROJ bounds the variance, not the local shape. A count with a lattice or multimodal distribution (for example dominated by rare large jumps) could have Newton error beyond the Gaussian model even with a large variance.
2. The PROJ model adds the projection variance to the independent part. The true variance may be larger (smoother profile), and the Gaussian approximation of the count near the clique number of G(t, 1/2) is questionable for t of order log n.
3. For general monotone circuits m (not thresholds of one count), Lemma PROJ applied to m itself gives only Var(m) >= p(1-p) I^2 / N, which is trivial. The lemma helps when the circuit factors through a count statistic, as in C1306's mean-field picture.

## 200. Round 1340 (item 76, round 6/10): the vertex-span spectrum (Lemma VSPEC, R383): exact Fourier form of the signed tail; unconditional below the clique number; the whole difficulty sits at spans >= the clique number (F199, C1312)

Topic check: in the p-biased Fourier-Walsh basis the averaged signed tail is exactly sum_(v = v_0)^(k) c_v [k]_v / [n]_v, where c_v collects the Fourier coefficients of m on edge sets spanning v vertices. Cauchy-Schwarz then bounds it, for every Boolean m with no circuit hypothesis, by polylog n^(-v_0/2) as long as k stays below the clique number 2 log_(1/p) n - 2 log_(1/p) log n of G(n, p). Below that threshold the planted model is statistically undetectable, so this proves C1282 exactly where the route is vacuous (F199). Above it, the tail is governed by the high-span spectrum (spans >= the clique number), which is where circuit size must enter (C1312). This reduces C1306-C1311 to one Fourier statement about spans of order log n.

**Lemma VSPEC (R383, PENDING AUDIT).** Let W ~ G(n, p) (pointwise in p), K independent and uniform given |K| = k, m any function of the edges with p-biased Fourier-Walsh expansion m = sum_S m-hat(S) chi_S, chi_e = (x_e - p)/sqrt(p(1 - p)). Then
    E[Tail_(v_0) | |K| = k] = sum_(v = v_0)^(k) c_v [k]_v / [n]_v,   c_v = sum_(S : |V(S)| = v) m-hat(S) r^(|S|),   r = sqrt((1 - p)/p),
where V(S) is the set of vertices spanned by S and [x]_v is the falling factorial. Equivalently, a-bar(i) = sum_v c_v [i]_v/[n]_v, and the Newton extrapolation error of [i]_v from 0..v_0 - 1 is exactly [k]_v for v >= v_0 and 0 for v < v_0.
Proof.
1. Setting the edges of E(V) to 1 sets chi_e = r on them. The other chi_e are independent with mean 0. So E_W m(W + E(V)) = sum_(S subset E(V)) m-hat(S) r^(|S|).
2. For V uniform among i-sets, Pr[S subset E(V)] = Pr[V(S) subset V] = [i]_v/[n]_v with v = |V(S)|. This gives the formula for a-bar.
3. [i]_v vanishes at i = 0..v - 1, which contains 0..v_0 - 1 when v >= v_0. So its interpolant through 0..v_0 - 1 is 0 and its Newton error at k is [k]_v. For v < v_0 the polynomial [i]_v has degree < v_0, so its error is 0.
4. Conclude by NEWTON' (R377). []
Computation (experiments/s41/r1340_vspec.py; exhaustive, n = 7, all 2^21 graphs, exact p-biased transform). For a random monotone DNF, a random weighted edge threshold and the triangle-count threshold, at p = 0.5 and 0.6 and (v_0, k) in {(3,5), (4,6), (4,7), (5,7)}, the direct averaged tail and the VSPEC formula agree to <= 2.3e-12 in all 24 cases.

**Corollary CS (R383 continued).** With W_v = sum_(|V(S)| = v) m-hat(S)^2 <= Var(m) <= 1/4 and Cauchy-Schwarz over the at most C(n, v) 2^(C(v,2)) sets S spanning v vertices (sum of r^(2|S|) over S subset E(U) equals p^(-C(v,2))):
    |E[Tail_(v_0) | |K| = k]| <= sum_(v = v_0)^(k) sqrt(W_v) T_v,   T_v = p^(-C(v,2)/2) [k]_v / sqrt(v! [n]_v).
log T_v is convex in v, so the sum is controlled by its endpoints:
    [Auditor, run 93: MINOR. log T_v is not convex on the whole range: T_v = C(k, v) / sqrt(E #K_v) exactly (E #K_v = C(n, v) p^(C(v,2))), a log-concave factor times a log-convex one, and the second difference of log T_v is negative in the last two or three layers below k (v = 36, 37 for n = 1e6, k = 39, p = 1/2). The conclusion survives with a constant: on a grid of (p, n, k) the interior maximum exceeds max(T_(v_0), T_k) by a factor at most e^1.6. Note also T_k^2 = 1 / E #K_k, so 'T_k < 1 iff k is below the clique number' is exact, and the bound is the chi-square bound for the planted law.]
- T_(v_0) = O_(v_0, p)(k^(v_0) n^(-v_0/2)), which is polylog/N for v_0 = 4 and o(1/N) for v_0 >= 5;
- log T_k = k [ (k/4) ln(1/p) + (1/2) ln k - 1/2 - (1/2) ln n ] (1 + o(1)), which is negative iff k < 2 log_(1/p) n - 2 log_(1/p) k + O(1), i.e. k below the clique number omega(n, p) of G(n, p) (Matula; Bollobas-Erdos).
Hence for k <= omega(n, p) - C, with C a large constant, the averaged signed tail is O(k^(v_0) n^(-v_0/2)) for every Boolean function m, with no size, depth or monotonicity assumption. Numerics (same script; v_0 = 4):

| n | p | k / log_(1/p) n | max_v log10 T_v | log10 T_(v_0) | log10 (1/N) |
|---|---|---|---|---|---|
| 1e6 | 0.5 | 1.0 | -6.8 (at v_0) | -6.8 | -11.7 |
| 1e6 | 0.5 | 1.5 | -6.0 (at v_0) | -6.0 | -11.7 |
| 1e6 | 0.5 | 2.0 | +17.7 (at v = k) | -5.5 | -11.7 |
| 1e9 | 0.5 | 1.5 | -11.3 (at v_0) | -11.3 | -17.7 |
| 1e9 | 0.5 | 2.0 | +32.1 (at v = k) | -10.7 | -17.7 |
| 1e9 | 0.6 | 1.5 | -11.0 (at v_0) | -11.0 | -17.7 |
| 1e9 | 0.6 | 2.0 | +55.3 (at v = k) | -10.4 | -17.7 |

(T_(v_0) of about k^4/n^2, polylog times 1/N.) The bound is uniform up to about 1.5 log_(1/p) n and explodes at 2 log_(1/p) n, exactly at the clique number.

F199 (recorded in FAILED_APPROACHES.md). VSPEC with Cauchy-Schwarz as a proof of C1282 for the milestone route. It proves the tail bound for every Boolean function when |K| < omega(n, p) - C. In that range a planted clique is statistically undetectable: no function, in particular no f that the route needs to separate the laws with constant advantage (R295), distinguishes them. So the unconditional part is vacuous for the lower bound. The contribution of |K| >= omega(n, p) - C is where the route's f gains its advantage. There the high-span terms (v of order omega) dominate T_v by factors 10^17 to 10^55 at n = 1e6..1e9, and signs must cancel, which requires circuit structure. For kappa <= 0.6 ln n (p = 1/2), Pr[|K| >= omega] <= n^(-2), so C1282 holds for all functions but the route is vacuous. For kappa >= 0.7 ln n the large-|K| part carries the whole difficulty.

**Conjecture C1312 (high-span spectrum of polynomial-size monotone circuits).** For every monotone circuit m of size N^(O(1)), every p in the mixture range and every k with omega(n, p) - C <= k <= C' log n,
    | sum_(v = omega(n,p) - C)^(k) c_v(m) [k]_v / [n]_v | <= polylog (1 + Delta I(m)) / N.
With VSPEC and Corollary CS (for v < omega - C), C1312 is equivalent to C1282 (averaged form), hence to C1309. It supersedes C1306, C1307, C1310 and C1311 as the precise remaining statement: all statistics tested in items 75-76 (counts, degrees, subset events, compositions) live on spans far below omega and are covered unconditionally by Corollary CS. Interpretation: c_v at v of about 2 log n is the signed Fourier mass of m on edge sets spanning a clique-sized vertex set. A circuit detecting cliques of size omega has this mass of order 1, as the CLIQUE function does; polynomial-size monotone circuits should not (Razborov 1985; Alon-Boppana 1987; Rossman 2014 in the average case). C1312 is a Fourier-analytic form of average-case monotone clique hardness, now localized at spans of order 2 log n, at precision polylog/N.
    [Auditor, run 93: GAP in the constant, repaired by auditor Lemma LAYERS' (Auditor revision of run 93). T_v depends on k through C(k, v): for k up to C' log n the layers v < omega - C are below polylog / N only if C is taken large in terms of C' (C = C_1(p, epsilon) with (1 + epsilon) t(n, p) >= C' log n). With the same C for all C' the middle layers are not covered.]

Literature:
- O'Donnell, R., Analysis of Boolean Functions (Cambridge 2014), Ch. 8 (p-biased Fourier analysis);
- Matula 1976 and Bollobas-Erdos 1976 (clique number 2 log_(1/p) n - 2 log_(1/p) log_(1/p) n + O(1));
- Razborov 1985 and Alon-Boppana 1987 (monotone clique lower bounds);
- Rossman 2014 (average case). The statistical threshold for planted clique detection at 2 log_(1/p) n is classical.

Bearing on P vs NP. Direct and decisive for the structure of the route: the signed-tail condition is unconditionally true below the clique number, which explains why every statistic in items 70-76 behaved, and it is vacuous there. The whole content of C1282 is C1312: polynomial-size monotone circuits carry negligible signed Fourier mass on clique-sized vertex spans, at precision polylog/N. This is a sharper and more standard-looking target than any previous form. Its precision (polylog/N rather than o(1)) is still far beyond Rossman's theorem.

Self-critique:
1. Corollary CS discards all signs (W_v <= 1/4). For k slightly above omega it may be far from tight; C1312 might hold for all functions in a window above omega, where the planted clique is detectable only by quasi-polynomial-size circuits. The exact threshold where C1312 needs circuit size is not determined.
2. VSPEC is pointwise in p and uses a product measure. With the mixture and density matching, p' depends on k, which is harmless conditionally on k, but the formula must be averaged with Pr[|K| = k]. The large-|K| part, needed above omega, is not covered by Corollary CS.
3. The identification of the route's regime (f must separate the laws with constant advantage, hence planted size above omega with non-negligible probability) rests on R295's statement, which I read as requiring advantage (1 - 2 eta)/T per slice from a constant-advantage f. If R295 only needs a smaller f-advantage, a regime below omega with weak detection could matter.

## 201. Round 1341 (item 76, round 7/10): the route needs planted size above the clique number (R295); separation of CLIQUE from polynomial-size count circuits above omega (computation, R384); final form of C1312

Topic check: R295 needs a function f that separates the null law from the planted law with error eta < 1/2, i.e. constant advantage. For a planted K_k this is possible only if k >= omega(n, p) + 1 (statistical detectability), so the route lives entirely above the clique number. There Corollary CS (R383) gives nothing, and F199 is confirmed. Above omega, K_3/K_4-count thresholds keep the Newton ratio small and decaying (0.0029 to 0.0105 at n = 1e5, k = 2.0 to 2.5 log2 n), while CLIQUE_s (s just above omega, superpolynomial size) has Newton error 0.97 to 0.999, about 10^5 to 10^9 times the allowance. This is the separation C1312 asserts.

(1) Regime of the route. R295 (Lemma SLC): if f = J mod 2 separates mu_X, mu_Y with error eta, then sum_i |E_Y m_i - E_X m_i| >= 1 - 2 eta, so some slice has advantage >= (1 - 2 eta)/T. The slices of a circuit for f each need advantage <= tau/N for the contradiction, and f itself must have constant advantage 1 - 2 eta. In C1228/C1229 the planted law is G(n, p') + planted K_k with fixed k = Theta(log n). A test of constant advantage exists iff k >= omega(n, p) + 1 up to o(1) terms: below omega, G(n, p) already contains cliques of size k w.h.p. and the planted law is contiguous to the null. The vertex-moment expansion's K ~ Bin(n, kappa/n) is a device inside the analysis of the slices; to represent the route's planted K_k it must put its mass at sizes >= omega. Precise kappa ranges, at p = 1/2:
- (a) Corollary CS proves C1282 for all functions iff Pr[|K| >= omega - C] <= polylog/N. For |K| ~ Poisson(kappa) this means kappa <= 0.6 ln n (Section 200). There the route is vacuous: f cannot separate.
    [Auditor, run 93: MINOR. Only 'if' is proved; Corollary CS is an upper bound and says nothing when it is large.]
- (b) The route needs the planted size at k >= omega + 1, i.e. kappa >= (2 + o(1)) log2 n if Bin(n, kappa/n) is used, or the fixed-size planted K_k of C1229. There C1282 reduces exactly to C1312.
- No intermediate regime is useful: weak detection (advantage o(1)) gives slice advantages o(1)/T, which is no contradiction with tau/N, because T is of order N/tau.

(2) Computation, part A (experiments/s41/r1341_highspan.py; n = 10..16, 20000 samples, nested planting; a-bar = CDF of the first planted size tau where m = 1; D_v = C(n, v) Delta^v a-bar(0)). At these n the clique number is 4 to 5 and planted cliques of size of order sqrt(n) are detected even by triangle counts. Both CLIQUE_s and the triangle threshold have alternating D_v up to 10^4 that cancel to O(1) sums, so small n cannot show the separation (uninformative; recorded for completeness).

Part B (experiments/s41/r1341_above_omega.py; mpmath, Gaussian local law for counts as in r1331; k = ceil(c log2 n) above omega; s = the smallest size with expected number of K_s < 1/20). N|err|/(1+I), v_0 = 5 / v_0 = 7:

| n | k (c) | K_3-count | K_4-count | CLIQUE_s: s, Newton error |
|---|---|---|---|---|
| 1e3 | 20 (2.0) | 1.12 / 0.021 | 1.21 / 0.062 | 16: 0.968 |
| 1e3 | 25 (2.5) | 4.53 / 0.077 | 5.01 / 0.333 | 16: 0.968 |
| 1e4 | 27 (2.0) | 0.069 / 3.5e-4 | 0.070 / 7.4e-4 | 22: 0.997 |
| 1e4 | 34 (2.5) | 0.289 / 2.0e-3 | 0.293 / 4.4e-3 | 22: 0.997 |
| 1e5 | 34 (2.0) | 2.9e-3 / 2.2e-6 | 2.9e-3 / 4.5e-6 | 28: 0.999 |
| 1e5 | 42 (2.5) | 0.0104 / 1.1e-5 | 0.0105 / 2.3e-5 | 28: 0.999 |

For CLIQUE_s the Newton error (not divided by the allowance) is 1 - q, against an allowance of polylog/N = polylog x (2e-6, 2e-8, 2e-10).

**Observation R384 (PENDING AUDIT).** Above the clique number:
- polynomial-size count circuits (K_s-count thresholds, s = 3, 4) satisfy the C1312 bound with decaying ratio;
- the superpolynomial CLIQUE_s (s just above omega) violates it by a factor of about N/polylog: its profile jumps from q to 1 at i = s, and its signed high-span spectrum sum_(v >= omega) c_v [k]_v/[n]_v equals 1 - q + o(1).
So C1312 is exactly the statement that separates polynomial-size monotone circuits from the clique detector at planted sizes above omega.

**C1312, final form.** Let p be in the mixture range, omega = omega(n, p) the clique number, and k in [omega + 1, C log n]. For every monotone circuit m of size N^(O(1)),
    | sum_(v = omega - C_0)^(k) c_v(m) [k]_v / [n]_v | <= polylog(n) (1 + Delta I(m)) / N,
with c_v(m) = sum_(S : |V(S)| = v) m-hat_p(S) ((1 - p)/p)^(|S|/2). Equivalently, by VSPEC and Corollary CS: the profile a-bar_m(i) = E m(W + E(V_i)) satisfies
    | a-bar_m(k) - P_(omega - C_0 - 1)[a-bar_m](k) | <= polylog (1 + Delta I)/N,
i.e. the response of m to a planted clique of size k is predicted, to precision polylog/N, by polynomial extrapolation from planted sizes below the clique number. Together with (H1), R295, R337 and R364, C1312 gives milestone B'. It is false for CLIQUE_s (R384), as it must be.

Literature:
- detection threshold for planted cliques at 2 log_(1/p) n (classical, e.g. the information-theoretic lower bounds in the planted-clique literature);
- Rossman 2008 (AC0 complexity of k-clique) and Rossman 2014 (monotone average case);
- the extrapolation form is reminiscent of 'low-degree' heuristics for planted problems (Hopkins 2018, Kunisky-Wein-Bandeira 2019), where low-degree polynomials fail to detect a planted structure. Here the analogue is low vertex-span, with polynomial size replacing low degree.

Bearing on P vs NP. Direct: the route's open hypothesis is now a single, precisely stated Fourier/extrapolation inequality at the clique-number scale, separating polynomial-size monotone circuits from the clique detector, with numerical evidence on both sides. It resembles the low-degree conjecture for planted clique but with monotone circuit size in place of polynomial degree and an unusually fine precision (polylog/N).

Self-critique:
1. The K_s-count side uses a Gaussian local law far into the tails, as in R374, so it is a model computation. The CLIQUE side uses a first-moment step profile, accurate for s above omega.
2. The connection to the low-degree framework is an analogy: low-degree hardness of planted clique holds only up to k of order sqrt(n), and our k = Theta(log n) is far below. The relevant hardness here is circuit-size-based, not degree-based.
3. The regime analysis assumes the vertex-moment device K ~ Bin(n, kappa/n) can represent a fixed planted K_k above omega with appropriate weights. If the CT68 machinery fixes kappa = Theta(log n) with a small constant, its planted sizes may mostly lie below omega, and the machinery would then have to be re-derived for the fixed-size planted law.

## 202. Round 1342 (item 76, round 8/10): alignment with Section 111 (VSPEC is the averaged U-expansion of round 1251); Lemma LAYERS (R385): for a fixed planted size k at the clique threshold, every layer except a top window of width O(log log n) is controlled for every Boolean function

Topic check: VSPEC (R383) is the K-averaged form of the U-expansion of Section 111 (round 1251: Dpsi(U) = sum over S spanning exactly U of g-hat(S) ((1 - p')/sigma')^|S|), and the conclusion of R384 that the route needs planted size >= t(n, p) restates F178 and the kappa_max computation of round 1251. What is new is Corollary CS applied layer by layer at a fixed planted size. It controls every layer 5 <= v <= v_c for every Boolean function, where v_c = k - O(log log n), so the gap [c log n / log log n, 2 e^2 kappa + 3 ln n] left by Lemma RV in round 1251 shrinks to a top window of about 5 to 16 layers at n = 1e4..1e12. C1312 becomes a statement about that window only (C1313).

Alignment (corrections to Sections 200-201):
- (a) Lemma VSPEC's identity is not new: it is the U-expansion of Section 111, averaged over a uniform K of size k (Pr[U subset K] = [k]_v/[n]_v replaces the Bin(n, kappa/n) weight a^v). R383 is kept for the averaged/fixed-size form and for Corollary CS.
- (b) F199 and the regime statement of R384 restate F178 and the round-1251 constraint (N Pr[Bin(n, kappa/n) >= t] <= tau forces kappa <= about 0.6 ln n at p = 1/2, kappa_max/t of about 0.23). Same conclusion, same numbers (Section 200's 0.6 ln n matches kappa_max/ln n = 0.58 to 0.61).
- (c) Section 111 already concluded that 'no Fourier route can close' the high layers. Corollary CS is a Fourier bound, but it closes only layers where T_v is small for every function, consistent with that conclusion.

(i) Fixed-size planted K. The U-expansion is exact for any law of K independent of W: for a fixed k-set K, E Pr_planted[g] = sum_(U subset K) Dpsi-bar(U), and averaging over a uniform k-set gives sum_v [k]_v/[n]_v c_v (VSPEC). The Bin(n, kappa/n) law enters only through the weights a^v = Pr[U subset K] = (kappa/n)^v. So the machinery runs verbatim for the fixed-size planted K_k of C1229, with a^v replaced by [k]_v/[n]_v, which is at most (k/n)^v.
(ii) Low layers. Lemma RV (R312) and PL1/WR (Section 111) use the weights only through |a^v| and C(n, v)-type counts. With [k]_v/[n]_v and k <= C log n, the factors change by C(k, v)-type polylogs for v <= 4, so layers v <= 2 (PL1/WR, density matching) and v = 3, 4 ((H1)/RV) are unchanged up to polylog.
(iii) Middle layers by Corollary CS (computation, experiments/s41/r1342_layers.py). T_v = p^(-C(v,2)/2) [k]_v / sqrt(v! [n]_v) is the CS bound on the layer-v contribution of any Boolean function (times sqrt(W_v) <= 1/2). log T_v is convex in v: it decreases up to about 0.85 log_(1/p) n and then increases up to v = k. With t(n, p) the least t with E #K_t <= 1/n, and v_c the largest v with T_(v') <= (ln n)^8 / N for all 5 <= v' <= v:

| p | n | t | k | T_v decreasing up to | v_c | uncovered top window |
|---|---|---|---|---|---|---|
| 0.5 | 1e4 | 23 | 23 | 9 | 18 | 19..23 (5 layers) |
| 0.5 | 1e6 | 35 | 35 | 16 | 30 | 31..35 (5) |
| 0.5 | 1e9 | 54 | 54 | 25 | 48 | 49..54 (6) |
| 0.5 | 1e12 | 73 | 73 | 35 | 67 | 68..73 (6) |
| 0.5 | 1e12 | 73 | 81 | 34 | 65 | 66..81 (16) |
| 0.6 | 1e9 | 71 | 71 | 34 | 65 | 66..71 (6) |
| 0.6 | 1e12 | 97 | 107 | 46 | 88 | 89..107 (19) |

For comparison, Lemma RV's range c log n / log log n is 4.1 to 8.3 here.

**Lemma LAYERS (R385, PENDING AUDIT).** Let the planted law be G(n, p') + K_k, K a uniform k-set with t(n, p) <= k <= (1 + epsilon) t(n, p), density matched, and v_0 = 5. For every Boolean m the averaged planted defect splits as
    [layers v <= 2: PL1/WR] + [v = 3, 4: (H1)/RV, polylog/N] + [5 <= v <= v_c: Corollary CS, <= k (ln n)^8 / N] + [v_c < v <= k: top window],
with v_c >= k - C(p, epsilon) log log n. The last bracket is sum_(v = v_c + 1)^(k) c_v(m) [k]_v/[n]_v. Its size for CLIQUE_k is about 1 (R384).
    [Auditor, run 93: ERROR in this bound for fixed epsilon > 0 (second AI audit). For v <= t, T_v increases with k, and T_t >= (E #K_t)^(-1/2) >= sqrt(n), so v_c <= t - 1 for every k >= t: the window has at least k - t + 1 layers, which is of order epsilon log n when k = (1 + epsilon) t, not O(log log n). The author's own table shows it (k = 81, t = 73: 16 layers; k = 107, t = 97: 19 layers); at n = 1e96, p = 1/2, k = 1.1 t the window has 71 layers against log log n = 5.4. Correct statement, proved in the Auditor revision of run 93 (Lemma LAYERS'): t - C_1(p, epsilon) <= v_c <= t - 1, so the window width is between k - t + 1 and k - t + C_1; it is O(1) (better than O(log log n)) for k = t + O(1). The splitting into four brackets is not affected, only the location of v_c.]
Proof sketch.
1. The first three brackets are R311/R312, PL1/WR and Corollary CS, with the fixed-size weights of (i) and (ii).
2. For v_c: on the increasing branch, log T_v = v[(v - 1)/4 ln(1/p) + (1/2) ln k - (1/2)(ln v - 1) - (1/2) ln n] + o(v). Setting it equal to ln((ln n)^8/N) = -2 ln n + 8 ln ln n gives v_c = k - O(log_(1/p) log n) when k = t(n, p) + O(1), using t(n, p) = 2 log_(1/p) n - 2 log_(1/p) log_(1/p) n + O(1).
    [Auditor, run 93: MINOR. The displayed expansion of log T_v is off by a term of order v ln k (ln [k]_v is v ln k for v << k and k ln k - k at v = k, not (v/2) ln k), so it is not correct to o(v); the conclusion for k = t + O(1) is right and in fact v_c = k - O(1). A complete proof that does not use the expansion is Lemma LAYERS' in the Auditor revision of run 93.]
3. The table confirms that the window width is 5 to 6 at k = t and grows linearly in k - t. []

**Conjecture C1313 (top-window form of C1312).** For every polynomial-size monotone circuit m, p in the mixture range and t(n, p) <= k <= (1 + epsilon) t(n, p),
    | sum_(v = v_c + 1)^(k) c_v(m) [k]_v / [n]_v | <= polylog (1 + Delta I(m)) / N,   v_c = k - C log log n.
    [Auditor, run 93: With v_c = k - C log log n and k up to (1 + epsilon) t, the layers t - C_1 < v <= k - C log log n are covered neither by LAYERS nor by this conjecture, so 'with LAYERS ... it gives milestone B'' holds only for k <= t + O(log log n). Either restrict C1313 to that range (k = t suffices for the route by Section 201 (b)), or put the lower limit of the sum at v = t - C_1(p, epsilon) + 1; the window then has k - t + O(1) layers.]
With LAYERS, (H1), R295, R337 and R364 it gives milestone B'. It concerns only the signed Fourier mass of m on edge sets spanning between k - C log log n and k vertices, i.e. on near-complete spans of the planted clique.

Literature: as in Sections 111 and 200. For the window form, cf. the 'top layers' of the sunflower/approximation analyses (Razborov; Rossman 2014 works with near-clique-sized structures). No reference bounds the signed spectrum on near-clique spans.

Bearing on P vs NP. Direct and clarifying: the open part of the planted-clique route is now localized to O(log log n) layers of the U-expansion at the clique scale, everything else being unconditional (CS) or standard ((H1), PL1/WR). Item 76 also identifies that R383/R384 rediscovered Section 111's framework (an honest correction), with the genuinely new piece being the layer-by-layer Corollary CS that shrinks round 1251's gap.

Self-critique:
1. The polylog threshold (ln n)^8 in v_c is a choice. Allowing a larger polylog widens the covered range only by O(1) layers; allowing only (ln n)^0 removes v = 5 at small n. The window width O(log log n) is robust, the constant is not.
2. Corollary CS uses W_v <= 1/4 for each v separately and sums the bounds, losing a factor of up to k. This is harmless at polylog scale.
3. C1313's window is where Section 111 already placed the difficulty: CLIQUE_t lives there. The reformulation does not make the remaining problem easier, only smaller and better delimited. Whether C1313 is closer to known monotone lower-bound technology than C1252 (Section 112) is unclear.

## 203. Round 1343 (item 76, round 9/10): C1313 versus C1252; DNFs of clique indicators in the top window (computation, R386)

Topic check: given Lemma LAYERS, C1313 (top window only, at the B' scale, fixed planted size) is equivalent to C1252 (all layers above c log n / log log n) restricted to the B' scale and fixed size. It is weaker as a statement but has the same content, because LAYERS proves the middle layers for every function. Lemma CID (R314, round 1253) already gives the top-window bound for polynomial-size DNFs of clique indicators. Numerically their top-window mass is 1e-50 to 1e-160, while CLIQUE_s has mass 0.63 to 1.0 for s >= t - 1. As in round 1252 (F179), the open case is circuits not equal to polynomial-size DNFs.

Comparison:
- C1252 (Section 112): N |sum_(v > c log n / log log n) L_v(m)| <= tau (1 + Delta I(m)), tau = (log N)^(o(1)) (milestone-B scale), Bin(n, kappa/n) planting.
- C1313 (Section 202): the same with the sum restricted to v_c < v <= k, v_c = k - O(log log n), tau = polylog (B' scale), fixed planted size k in [t, (1 + epsilon) t].
- Relations:
  - C1252 at the B' scale implies C1313, since the window lies inside the high layers.
  - C1313 + LAYERS (R385) implies C1252 at the B' scale for fixed k, since the layers between c log n / log log n and v_c are bounded for every function by Corollary CS.
    [Auditor, run 93: Valid for k <= t + O(log log n), or for all k <= (1 + epsilon) t with the corrected window v > t - C_1(p, epsilon); see the note on Lemma LAYERS.]
  - So C1313 <=> C1252 (B' scale, fixed k), modulo R385.
- The gain of item 76 is therefore a proof (pending audit) that the middle layers are not where the difficulty lies, not a weaker target.
- MONL (R313) transfers directly: a monomial with vertex support X has no layers above |X|, so monomials of support < v_c contribute nothing to the window.
- F179 transfers too: a DNF's window mass comes only from unions of supports reaching v_c, and CLIQUE_t (an OR of C(n, t) indicators) has window mass of order 1.
- CID (R314) bounds the window for L <= N^c clique-indicator terms by N L sum_(v > v_c) B_v (k/n)^v, superpolynomially small.

Computation (experiments/s41/r1343_dnf_window.py; mpmath, 400 digits; Poisson model a-bar(i) = 1 - exp(-L E_r p^(C(s,2) - C(r,2))), r hypergeometric; window mass = a-bar(k) - P_(v_c)[a-bar](k); p = 1/2, k = t):

| n | k = t | v_c | s | L = n^2 | L = n^4 | CLIQUE_s (L = C(n, s)) |
|---|---|---|---|---|---|---|
| 1e4 | 23 | 18 | 23 | 2.8e-62 | 2.8e-54 | 0.652 |
| 1e4 | 23 | 18 | 22 | 2.8e-58 | 2.8e-50 | 0.997 |
| 1e4 | 23 | 18 | 21 | 1.4e-54 | 1.4e-46 | 8.3e-6 (a(0) about 1) |
| 1e6 | 35 | 30 | 35 | 1.0e-158 | 1.0e-146 | 0.633 |
| 1e6 | 35 | 30 | 34 | 1.0e-152 | 1.0e-140 | 1.000 |
| 1e6 | 35 | 30 | 33 | 5.2e-147 | 5.2e-135 | 1.3e-57 (a(0) about 1) |

For s <= t - 2, CLIQUE_s is already 1 on the null graph (a(0) of about 1), so it has no window mass. Only s in {t - 1, t} gives the order-1 window mass that detection requires.
    [Auditor, run 93: MINOR. The values 0.652 and 0.633 for s = t = k are artefacts of the Poisson model, which gives a-bar(k) = 1 - exp(-Lambda(k)) with Lambda(k) = 1.06 and 1.00, although CLIQUE_s is identically 1 once s planted vertices are present. With a-bar(i) = 1 for i >= s the window mass is 1.0000 in both rows (audits/scripts/audit_r1337_r1343_proj_vspec_layers.py window). The s = t - 1 rows (0.997, 1.000) are unaffected. The conclusion (mass of order 1) is unchanged.]

**Observation R386 (PENDING AUDIT).**
- Polynomial-size DNFs of clique indicators (any term sizes, L <= N^c) have top-window mass superpolynomially small, consistent with CID (R314).
- CLIQUE_s has window mass 0.63 to 1.0 exactly for s in {t - 1, t}.
- C1313 <=> C1252 at the B' scale and fixed planted size, modulo LAYERS.

## 204. Synthesis of item 76 (rounds 1335-1343)

Results (all PENDING AUDIT):
- R378 (STAR): profile increments via star-to-random ratios.
- F197: sharp-threshold theorems point the wrong way.
- R379 (VJUNTA) and F198: exact vertex-juntas are fine; junta approximation is too coarse.
- R380, R381: ORs of rare degree and subset-clique events.
- R382 (PROJ): counts of local events are on the spread side.
- R383 (VSPEC + Corollary CS) and F199: the exact vertex-span form, unconditional below the clique number and vacuous there. The identity is the averaged U-expansion of Section 111.
- R384: the route needs k above the clique number, restating F178; numerical separation of CLIQUE from count circuits.
- R385 (LAYERS): every layer 5..k - O(log log n) is controlled for every function at a fixed planted size near t.
- R386: DNFs versus CLIQUE in the top window; C1313 <=> C1252 (B' scale) given LAYERS.

Conditional chain at the end of item 76:
    milestone B' <= (H1) + C1313 + R295 + R337 + R364 + R385,
    [Auditor, run 93: R385 with the correction of run 93 (Lemma LAYERS'); as written the chain is valid for t <= k <= t + O(log log n).]
    C1313: for polynomial-size monotone m, p in the mixture range, t(n,p) <= k <= (1 + epsilon) t(n,p):
           | sum_(v = k - C log log n)^(k) c_v(m) [k]_v/[n]_v | <= polylog (1 + Delta I(m))/N.
Known special cases of C1313: polynomial-size DNFs of clique indicators (CID, R314); count circuits (R374, R384 numerics). Known non-example: CLIQUE_s for s in {t - 1, t} (superpolynomial size).

Honest assessment: item 76 sharpened the location of the difficulty, from 'all high layers' (Section 111) to the top O(log log n) layers, by an unconditional per-layer Fourier bound. It also corrected the record: the vertex-span expansion and the clique-number constraint were already in Section 111, and items 75-76 rediscovered them in other forms. The remaining statement, C1313, is equivalent to the planted-clique route's original high-layer conjecture C1252 at the B' scale. In substance it is average-case monotone hardness of detecting a planted clique at the clique-number scale with precision polylog/N, and nothing in items 75-76 reduces that core.

Bearing on P vs NP. Direct, with a sobering conclusion: the route's open hypothesis is unchanged in substance since round 1252, now localized and with all peripheral conditions proved or standard. Further progress needs a genuinely new monotone lower-bound technique at precision 1/N: approximation-method counting beyond DNFs, in the spirit of CID, for general circuits.

Self-critique:
1. The equivalence C1313 <=> C1252 is at the B' scale and for fixed planted size. C1252 was stated at the milestone-B scale with Bin(n, kappa/n) planting, so the comparison is between closely related, not identical, statements.
2. The DNF computation uses a Poisson model with independent random terms, so structured DNFs (overlapping terms) are not covered beyond CID's one-sided bound.
3. The synthesis repeats the round-1252 bottom line. A referee would ask what item 76 contributes beyond LAYERS; the honest answer is that it closes the middle layers unconditionally and nothing more.

## 205. Round 1344 (item 76, round 10/10): pequalnp recheck; status table of R368-R386; closing summary of item 76

Topic check: no new external input (pequalnp unchanged). Of the nineteen results of items 75-76:
- eleven are kept as they stand;
- two are identities already present in Section 111 in another form;
- two were corrected or superseded;
- four are numerical consistency checks.
The open core of the route is C1313, equivalent to the round-1252 high-layer conjecture C1252 at the B' scale.

pequalnp recheck (/home/claude/ext/pequalnp-proofs, git fetch --depth=1): FETCH_HEAD = 4db4bf9, unchanged since round 1284; no bearing. Next recheck in round 1354.

Status table of items 75-76:

| result | content | status |
|---|---|---|
| R368 | closed-walk tests at polylog/N | kept (consistency) |
| R369 | AND2, one-gate step with explicit errors | kept; its target C1306 is superseded by C1313 |
| R370 | TAILF, closed form of the tail | kept (audit 91: no gap; c = 0 reading corrected) |
| R371 | FLIP, absolute depth-free bound | kept as a bound; circular as a route (F195) |
| R372 | FLIP equivalent to SPR | kept (audit 91: no gap given regularity of I_q) |
| R373 | NEWTON, tail = extrapolation error | corrected by R377 (symmetry clause) |
| R374 | K_s circuits at constant density | kept (consistency, model computation) |
| R375 | INC, increment form | kept; monotonicity route circular (F196) |
| R376 | profile scales of per-vertex and two-level circuits | kept (consistency) |
| R377 | NEWTON' for non-symmetric m | kept (replaces the symmetry clause of R373) |
| R378 | STAR, star-to-random ratio | kept |
| R379 | VJUNTA | kept |
| R380 | ORs of rare degree events | kept (consistency, Poisson model) |
| R381 | ORs of subset clique events | kept (consistency, Poisson model) |
| R382 | PROJ, projection variance bound | kept |
| R383 | VSPEC + Corollary CS | identity = averaged U-expansion of Section 111 (rediscovery); Corollary CS new |
| R384 | route regime above omega; separation | regime = F178 of Section 111 (rediscovery); separation numerics new |
| R385 | LAYERS | kept, the main new result of item 76 |
| R386 | top window: DNFs versus CLIQUE; C1313 <=> C1252 | kept (calibration) |

Superseded conjectures: C1306, C1307, C1309, C1310, C1311 and C1312 are all subsumed by C1313 (Sections 200-202). C1308 is a restatement of (SPR) (F195).

Closing summary of item 76. Item 76 set out to prove the profile scale condition C1310 by threshold-width methods.
- It found that those methods point the wrong way (F197) and that junta approximation is too coarse (F198).
- It checked every family of polynomial-size circuits it could think of: juntas, rare-event ORs, subset clique ORs, counts of local events.
- It then reached the exact vertex-span form of the tail (VSPEC). That form turned out to be the averaged U-expansion of round 1251, and the regime statement turned out to be F178.
- The new and lasting contribution is Lemma LAYERS (R385). At a fixed planted size near the clique number, every layer from 5 to k - O(log log n) is bounded for every Boolean function by a per-layer Cauchy-Schwarz bound. This shrinks round 1251's gap from [c log n / log log n, 2 e^2 kappa + 3 ln n] to a top window of 5 to 19 layers at n up to 1e12.
    [Auditor, run 93: the 16- and 19-layer windows are the k = 1.1 t rows; the window has k - t + O(1) layers (Lemma LAYERS', Auditor revision of run 93 at the end of this file), so 'k - O(log log n)' holds only for k <= t + O(log log n). Section 205 (status table, no new mathematics) was read in run 93; nothing else to report.]
- The remaining hypothesis C1313 is C1252 at the B' scale, localized to that window. It is known for polynomial-size DNFs of clique indicators (CID, R314) and fails for CLIQUE itself.

Chain at the close of item 76:
    milestone B' <= (H1) + C1313 + R295 + R337 + R364 + R385.

Literature (round 1344): no new reference; the pequalnp repository is unchanged.

Bearing on P vs NP. Direct, as a consolidation: items 75-76 cleaned the route down to one localized average-case monotone clique statement (C1313) and corrected the record about what was new. Item 77 attacks C1313 by extending the DNF counting of CID to general approximators.

Self-critique:
1. Two of the results registered as new (R383 identity, R384 regime) were rediscoveries, which shows that the earlier record (Sections 111-113) was not consulted early enough in item 75. Item 77 must start from Sections 112-113 and C1252 explicitly.
2. LAYERS relies on Corollary CS with W_v <= 1/4. The table of R385 uses a polylog threshold (ln n)^8 chosen by hand, so the window width is robust only up to O(1) layers.
3. Item 77's plan (approximators on the top window) inherits the obstacle noted in Section 112: approximation errors exp(-Omega(l)) at precision 1/N force l >= C log n, where approximator terms are clique-sized. Whether the window form relaxes this is the first question to settle, and it may simply reproduce the old obstruction.

## Auditor revision (2026-12-07, second AI audit, run 93: Sections 197 to 204, rounds 1337 to 1343)

Scope: Sections 197 (R380), 198 (R381, C1311), 199 (Lemma PROJ, R382), 200 (Lemma VSPEC, Corollary CS, R383, F199, C1312), 201 (R384), 202 (Lemma LAYERS, R385, C1313), 203 (R386) and 204 (synthesis) as of commit 18c08b8. Original text kept; eleven bracketed annotations '[Auditor, run 93: ...]' were inserted (ten in Sections 198 to 204, one in Section 205, which arrived during the run). Full pass: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 93); script: audits/scripts/audit_r1337_r1343_proj_vspec_layers.py.

Findings.
- R382 (Lemma PROJ) and R383 (Lemma VSPEC; Cauchy-Schwarz step of Corollary CS): second AI audit: no gap found. Both verified in exact rational arithmetic on 5 vertices for arbitrary real-valued and arbitrary Boolean (non-monotone) functions, p = 1/2, 1/3, 3/5 (VSPEC: all v_0 <= k <= 5) and p = 1/2, 1/4, 2/3 (PROJ).
- R385 (Lemma LAYERS): ERROR in the statement for fixed epsilon > 0: v_c >= k - C log log n is false; the window has at least k - t + 1 layers. Second AI audit: gap repaired by Lemma LAYERS' below (t - C_1 <= v_c <= t - 1). Consequences: C1313, the equivalence of Section 203 and the chain of Section 204 hold as written only for k <= t + O(log log n); for larger k the window must start at t - C_1. The same dependence of the constant on k / t is missing in C1312 (Section 200).
- R380, R381, R384, R386: observations on model computations. Hand statements read; no gap found in the reductions. Tables of Sections 200 and 202 reproduced exactly; CLIQUE_s rows of Section 203 reproduced (0.6522, 0.9974, 0.6329, 0.9996), with the remark that 0.63 is a Poisson-model artefact (true value 1). NOT recomputed: tables of Sections 197, 198, 199, 201 and the DNF columns of Section 203 (mpmath absent; model computations).
- MINOR: five (see the annotations): log T_v is not convex in the last layers; 'iff' in Section 201 (a); the expansion in step 2 of LAYERS; the 0.63 artefact; three notations for one small parameter in Section 198.

**Lemma LAYERS' (auditor, run 93; replaces the bound on v_c in Lemma LAYERS and its proof step 2).** Fix p in (0, 1) and epsilon >= 0, write b = 1/p, E_v = C(n, v) p^(C(v,2)) (the expected number of K_v in G(n, p)), t = t(n, p) the least t with E_t <= 1/n, and T_v = p^(-C(v,2)/2) [k]_v / sqrt(v! [n]_v). Let J = ceil(2 (1 + epsilon) ln 4 / ln b) + 6 and C_1 = J + 1. Then for all n >= n_0(p, epsilon) and all t <= k <= (1 + epsilon) t:
    (a) T_v = C(k, v) / sqrt(E_v) for every v;
    (b) T_v <= (ln n)^8 / N for every 5 <= v <= t - C_1;
    (c) T_t >= sqrt(n).
Hence t - C_1 <= v_c <= t - 1, and the uncovered top window v_c < v <= k has between k - t + 1 and k - t + C_1 layers: O(1) layers for k = t + O(1), of order epsilon log n layers for k = (1 + epsilon) t.
Proof.
(a) [k]_v = C(k, v) v! and [n]_v = C(n, v) v!, so T_v^2 = C(k, v)^2 v!^2 / (p^(C(v,2)) v! v! C(n, v)) = C(k, v)^2 / E_v.
(c) By (a), T_t >= E_t^(-1/2) >= sqrt(n) since C(k, t) >= 1 and E_t <= 1/n.
(b) Size of t. From E_t <= 1/n and C(n, t) >= (n/t)^t: b^(t(t-1)/2) >= n (n/t)^t, so b^(t-1) >= n^2 / t^2 (1). From E_(t-1) > 1/n (minimality of t) and C(n, t-1) <= (e n / (t-1))^(t-1): b^((t-1)(t-2)/2) < n (e n / (t-1))^(t-1), so b^(t-2) < n^(2 + 2/(t-1)) e^2 / (t-1)^2 (2). By (1) t >= log_b n for large n, and then by (2) t <= 2 log_b n + c(p). So t is of order log n and 4^k <= 4^((1 + epsilon) t) <= c' n^A with A = 2 (1 + epsilon) ln 4 / ln b.
Log-concavity. rho_v = E_v / E_(v+1) = (v + 1) b^v / (n - v) is increasing in v, so v -> E_v is log-concave and its minimum on an interval is attained at an end point.
Lower end, 5 <= v <= v_1 = floor(log_b n). Here C(k, v) <= k^v, E_v >= (n/v)^v b^(-v(v-1)/2) and b^((v-1)/2) <= sqrt(n), so T_v^2 <= (k^2 v / sqrt(n))^v <= (k^3 / sqrt(n))^5 = k^15 n^(-5/2) for large n, which is below (ln n)^16 / N^2 (of order (ln n)^16 n^(-4)).
Upper end, v_1 <= v <= t - 1 - J. For v <= u <= t - 2, rho_u >= b^u / n. With u >= t - 1 - J and (1), b^u >= n^2 / (t^2 b^J), so rho_u >= n / (t^2 b^J) and
    E_(t-1-J) = E_(t-1) prod_(u = t-1-J)^(t-2) rho_u > (1/n) (n / (t^2 b^J))^J.
At v_1, E_(v_1) >= (sqrt(n) / v_1)^(v_1), which is larger than any fixed power of n. By log-concavity E_v >= n^(J-1) (t^2 b^J)^(-J) on the whole interval, and with C(k, v) <= 2^k,
    T_v^2 <= 4^k / E_v <= c' n^(A + 1 - J) (t^2 b^J)^J <= n^(-5 + o(1)),
since J >= A + 6. This is below (ln n)^16 / N^2 for large n. []
Remarks. (1) The constant is not optimized: for p = 1/2, epsilon = 0 the lemma gives C_1 = 11, the computation gives t - v_c = 5 to 6 for n = 1e4 to 1e96; for epsilon = 0.5 it gives t - v_c = 11 to 12 (p = 1/2), 13 to 14 (p = 0.6). (2) Any fixed power of ln n in the threshold gives the same statement. (3) By (a) the Cauchy-Schwarz bound of Corollary CS is sum_v sqrt(W_v) C(k, v) / sqrt(E_v); using sum_v W_v <= 1/4 instead of W_v <= 1/4 for each v removes the factor k from the middle bracket of LAYERS: it is at most (1/2) (sum_(5 <= v <= v_c) T_v^2)^(1/2).

Tests: python3 audits/scripts/audit_r1337_r1343_proj_vspec_layers.py (about 7 s; parts vspec, proj, tv, layers, window).

## 206. Round 1345 (item 77, round 1/10): what approximation error the top window needs (Lemma WERR, R387); the window form does not relax Section 112's requirement (F200)

Topic check: starting from Section 112's requirement (i) (approximation error at precision tau/N under both laws), I asked whether the top-window form of C1313 tolerates coarser approximators. It does not. Naive interpolation through the window amplifies errors by B(k, v_c + 1), of order N to 10^4 N. Splitting the window as Tail_5 minus the middle layers removes the amplification, but the result still needs Pr[m != A] <= polylog/N under the planted law at size k and polylog/(N k^4) under the null. That is Section 112's requirement unchanged, so the window form neither helps nor hurts the approximation step.

**Lemma WERR (R387, PENDING AUDIT).** Let m, A be Boolean functions of the edges, g = m - A, k = |K| >= 5, X_i = W + E(V_i) the nested planted laws, eps_0 = Pr_W[m != A] and eps_k = Pr_(X_k)[m != A]. Then
    |window(m) - window(A)| <= eps_k + p^(-6) B(k, 5) eps_0 + sqrt(eps_0) sum_(v = 5)^(v_c) T_v,
with window(g) = sum_(v_c < v <= k) c_v(g) [k]_v/[n]_v, B(k, 5) = 1 + sum_(i < 5) C(k, i) C(k - i - 1, 4 - i) = O(k^4), and T_v the Corollary CS weights of R383 (sum <= k (ln n)^8/N in the LAYERS range).
Proof.
1. window(g) = Tail_5(g) - sum_(5 <= v <= v_c) c_v(g) [k]_v/[n]_v (VSPEC, R383).
2. By TAILF (R370) averaged (R377), Tail_5(g) = a-bar_g(k) + sum_(i < 5) beta_i a-bar_g(i) with sum_(i<5) |beta_i| <= B(k, 5).
3. |a-bar_g(k)| <= eps_k. For i <= 4 the law of X_i has density at most p^(-C(4,2)) = p^(-6) with respect to W, so |a-bar_g(i)| <= p^(-6) eps_0.
4. The middle layers are bounded by Corollary CS with W_v(g) <= E_W g^2 = eps_0. []
    [Auditor, run 94: Lemma WERR: no gap found (second AI audit). Steps 1 to 4 rederived; VSPEC and Corollary CS apply to the real-valued g = m - A by linearity; the density of the law of W + E(V_i) with respect to W is p^(-C(i,2)) on the graphs containing E(V_i) and 0 elsewhere. Table reproduced (k, v_c, both amplification constants). MINOR: (i) the constant in front of p^(-6) eps_0 can be B(k, 5) - 1 (the leading 1 of B is the weight of a-bar(k)); (ii) eps_0 is under the density-matched null G(n, p'), the one for which VSPEC is used. Exact test of the TAILF step and of the density step on 6 vertices: audits/scripts/audit_r1345_r1350_werr_cross_mu.py, part T2.]

Computation (experiments/s41/r1345_window_error.py; p = 1/2, k = t(n, p), v_c from R385):

| n | k | v_c | naive B(k, v_c + 1) | N | split B(k, 5) |
|---|---|---|---|---|---|
| 1e4 | 23 | 18 | 3.2e9 | 5.0e7 | 1.3e5 |
| 1e6 | 35 | 30 | 8.9e13 | 5.0e11 | 7.9e5 |
| 1e9 | 54 | 48 | 1.5e21 | 5.0e17 | 4.9e6 |
| 1e12 | 73 | 67 | 3.9e27 | 5.0e23 | 1.7e7 |

Naive interpolation over the window amplifies by 64 to 7700 times N. The split costs only O(k^4).

Consequence (error requirement for C1313 via approximators). If A satisfies the window bound of C1313 (for example a polynomial-size DNF of clique indicators, by CID, R314), then m satisfies it provided
    eps_k <= polylog (1 + Delta I)/(3N)   and   eps_0 <= polylog (1 + Delta I)/(3 N B(k, 5) p^(-6)),
and the middle-layer term is harmless for any eps_0 <= 1. These are exactly the two halves of requirement (i) of Section 112 (errors under the planted and the random law at precision 1/N), with an extra polylog k^4 on the null side.

F200 (recorded in FAILED_APPROACHES.md). The hope that the top-window form tolerates coarser approximators. The window mass of m - A depends on the planted law at size k and the null law at sizes <= 4, at the same precision polylog/N as the full high-layer statement. The naive window interpolation is worse (amplification N to 10^4 N). So the approximation method still needs per-gate error exp(-Omega(l)) with s exp(-Omega(l)) <= 1/N, i.e. l >= C log n. Then the approximator's terms are clique indicators of size Theta(log n), the regime where CLIQUE_t itself is a small-width object (Section 112, F179). The window localisation does not move the obstruction.
    [Auditor, run 94: MINOR (scope of F200). WERR is an upper bound on the window of m - A; it shows that errors polylog/N suffice, not that they are necessary. 'It does not tolerate coarser approximators' is a statement about this proof technique: no example of an (m, A) with larger errors and a large window of m - A is given.]

What remains for item 77. The approximation route needs an approximator family with error polylog/N under both laws that still has small window mass. By CID this holds for ORs of at most N^c clique indicators, so the question is purely whether polynomial-size monotone circuits admit such approximators at error 1/N. Standard sunflower-plucking (Razborov; Alon-Boppana; robust sunflowers of Alweiss-Lovett-Wu-Zhang and Rao) gives errors exp(-Omega(l)) per gate at l = Theta(log n), with the number of terms L = (l log l)^(O(l)) = n^(O(log log n)) at l of order log n. That is quasi-polynomial, exceeding N^c, so CID's bound N L sum B_v (k/n)^v must be checked with L quasi-polynomial (next round).

Literature:
- Razborov 1985; Alon-Boppana 1987; Rossman 2014 (approximators and errors);
- Alweiss, R., Lovett, S., Wu, K. and Zhang, J., Improved bounds for the sunflower lemma, Ann. of Math. 194 (2021) 795-815;
- Rao, A., Coding for sunflowers, Discrete Analysis 2020:2;
- Cavalar-Kumar-Rossman 2022 (robust sunflowers and monotone circuit lower bounds).

Bearing on P vs NP. Corrective, preventing a false hope: localizing C1313 to the top window does not weaken the approximation requirement. The next question is whether CID survives quasi-polynomially many terms at the window, since that is what the best sunflower bounds give at l of order log n.

Self-critique:
1. The density bound p^(-C(4,2)) for X_i, i <= 4, is crude but harmless (a constant). A finer statement would use the actual likelihood ratio.
2. eps_k is the error under the planted law at the single size k. The C1313 statement ranges over k in [t, (1+eps) t], so the requirement is uniform over that range.
3. F200 assumes the approximator must satisfy C1313 through CID. An approximator with signed cancellations in its own window (not a DNF) could avoid CID's union bound, but no such family is known.

## 207. Round 1346 (item 77, round 2/10): CID on the top window tolerates quasi-polynomially many terms (Lemma CIDW, R388); the bottleneck is approximation error at constant density, not term count (F201)

Topic check: with fixed-size weights, CID's window bound tolerates ORs of up to L_max = 10^55 to 10^700 clique indicators at n = 1e4..1e12. That is far more than the n^(O(log log n)) terms of sunflower approximators at l = 2 log_(1/p) n (10^52 to 10^203), and less than C(n, t) for CLIQUE_t (10^70 to 10^770), which is where CLIQUE fails. So term count is not the obstruction. What blocks 'CID + robust sunflowers implies C1313' is the approximation error at constant density, already identified in F193: plucking or discarding changes gates on G(n, 1/2) with constant probability. A second block is that count-type circuits (edge majority) admit no clique-indicator or small-support DNF approximation at precision 1/N at all.

**Lemma CIDW (R388, PENDING AUDIT).** Let D be an OR of L clique indicators [X_j] (arbitrary sizes), planted size k, v_c as in R385. Then
    |window(D)| <= L sum_(v > v_c) B_v [k]_v/[n]_v,   B_v = max_(x >= v) C(x, v) p^(C(x,2) - C(v,2)),
(Section 113's missing-set argument with the weights Pr[V' subset K] = [|V'|]... replaced by the fixed-size weights [k]_v/[n]_v, restricted to missing sets spanning more than v_c vertices). [Note: CID is a one-sided bound on missing sets and the window is a signed Fourier quantity; the transfer uses that, for an OR of clique indicators, the planted acceptance increment from missing sets spanning v vertices dominates |c_v [k]_v/[n]_v| summed over v > v_c. That holds up to the low/high regrouping issue left open in Section 113 ('the two groupings agree up to negligible terms').]
    [Auditor, run 94: ERROR (second AI audit), in agreement with the author's withdrawal in Section 211 (F202), with two precisions. (1) The n = 7 table of Section 211 refutes the proof (the single-missing-set quantity H1 does not bound the window), but not the displayed inequality: B_v >= 1 (take x = v), so the right side is at least L (k - v_c) = 36 in the row with window -4.408. (2) The displayed inequality is itself false at finite parameters. D = OR of all C(y, 2) pairs inside a vertex set Y (clique indicators of size 2) has exactly c_v(D) = (1 - p)^C(y,2) (-1)^v (v - 1) C(y, v) (checked by brute force), and at p = 0.02, n = 1e10 (k = t = 13, v_c = 8), y = 30, L = 435: |window(D)| = 1.75e4 [k]_9/[n]_9 against the bound 435 [k]_9/[n]_9 (factor 40; also at n = 1e8). For fixed p and n to infinity this family does not violate the inequality ((1 - p)^C(y,2) C(y, v) tends to 0 for y >= v > v_c), so the asymptotic truth of the displayed inequality at fixed p is open; it is not what Section 113 proves. Unconditional substitute for terms living on a small vertex set Y: auditor Lemma VJUNTA' (run 92) gives |window(D)| <= sum_(v > v_c) C(y, v) 2^(v-1) [k]_v/[n]_v for ANY function of the pairs inside Y, superpolynomially small for |Y| <= n^(1 - delta). Script part T4.]

Computation (experiments/s41/r1346_cid_window.py; p = 1/2, k = t, x up to 6t, polylog = (ln n)^8):

| n | t | v_c | log10 L_max (window CID) | log10 L, sunflower at l = 2 log_2 n | log10 C(n, t) (CLIQUE_t) |
|---|---|---|---|---|---|
| 1e4 | 23 | 18 | 55.0 | 51.6 | 69.6 |
| 1e6 | 35 | 30 | 144.8 | 86.4 | 170.0 |
| 1e9 | 54 | 48 | 364.5 | 142.8 | 414.6 |
| 1e12 | 73 | 67 | 700.3 | 202.7 | 770.4 |

Reading the table:
- L_max is about n^(0.9 t), a quasi-polynomial n^(Theta(log n)) with a large constant. Sunflower approximators at l = 2 log_(1/p) n fit under it with room growing with n.
- CLIQUE_t exceeds it by 10^15 to 10^70. As CID's remark in Section 113 says, the obstruction for CLIQUE is the number of terms.

F201 (recorded in FAILED_APPROACHES.md). 'CID on the window + robust-sunflower approximators' as a proof of C1313. Term counts are fine (CIDW), but two independent obstructions remain at constant density:
- (a) Per-gate approximation error is constant at p' = 1/2 (F193): plucking a sunflower or discarding a term of size l + 1 changes a gate on the null law with probability bounded below. Lemma WERR needs total error polylog/N.
- (b) Count-type gates are not approximable by ORs of clique indicators, or of small-support monomials, at precision 1/N under G(n, 1/2): the edge-count majority accepts sets of about N/2 arbitrary pairs. Their window mass is small for a different reason, cancellation of low-span Fourier mass (PROJ, R382; VSPEC, R383).
So the approximator family must be hybrid: clique-indicator parts, whose window is controlled by CIDW, plus count-threshold parts, whose window is controlled by low span. This is the structure of C1305 (Section 180), now with a precise window criterion.

**Conjecture C1314 (hybrid approximation at precision 1/N).** Every monotone circuit m of size N^(O(1)) agrees, except with probability polylog/N under both G(n, p') and the planted law at size k in [t, (1 + epsilon) t], with a function A = H(D_1, ..., D_a, G_1, ..., G_b), where:
- H is a monotone combination;
- the D_i are ORs of at most n^(0.8 t) clique indicators;
- the G_j are thresholds of count statistics with monomials of bounded vertex span;
- the window mass of A is bounded by CIDW for the D-parts plus Corollary CS for the G-parts, which requires H to preserve these bounds (open: composition, as in Section 187).
With WERR (R387), C1314 implies C1313.

Literature: as in Section 206; for hybrid (threshold plus DNF) approximators, cf. the monotone threshold-circuit lower bounds via approximation (Harnik-Raz 2000). No reference achieves precision 1/N at constant density.

Bearing on P vs NP. Direct and clarifying: the approximation-method route to C1313 is not blocked by term counts (quasi-polynomial is allowed on the window). It is blocked by the constant-density error of sunflower plucking and by counting gates. Both point to hybrid approximators (C1314), the same structure as C1305, now with explicit window criteria.

Self-critique:
1. CIDW transfers a one-sided missing-set bound to the signed window. The bracketed caveat (regrouping between missing sets and U-layers) is exactly the gap Section 113 left open, so CIDW is conditional on it.
2. The sunflower term count (l log l)^l is a heuristic scale for one approximator level. Composite approximators through s gates may need larger l, and term counts compound.
3. C1314 is close to C1305, which item 74 already found hard (F194: unbounded activity). The window criterion does not obviously help with the composition of count-threshold parts through H.

## 208. Round 1347 (item 77, round 3/10): composition of a clique-indicator DNF with a count threshold (Lemma PROD, R389): a tilted part and a cross term; the cross term needs cancellation (C1315)

Topic check: for A = D AND G (and D OR G = D + G - D G) the tail splits exactly into two parts. The first is D's tail under the measure tilted by G at the base graph; this tilted measure is a mixture of edge-count slices, so CIDW-type bounds apply slice by slice. The second is a cross term Tail(D (G(W + E(U)) - G(W))). The trivial TAILF bound on the cross term is k^(v_0) k^2/sigma_G, of order polylog/n, too weak by a factor of about n for precision 1/N, so cancellation is needed there (C1315). Exhaustive n = 7 data show no creation of tail mass beyond |Tail D| + |Tail G|, but n = 7 cannot test the 1/N scale.

**Lemma PROD (R389, PENDING AUDIT; exact identities).** For Boolean D, G on the edges and Tail = Tail_(v_0) of U -> E_W f(W + E(U)) over subsets U of a fixed K:
    Tail(D G) = Tail^(G)(D) + Tail(D . dG),   Tail(D v G) = Tail(D) + Tail(G) - Tail(D G),
where:
- Tail^(G)(D) is the tail of U -> E_W[D(W + E(U)) G(W)], i.e. D's tail under the unnormalised measure G(W) dP(W);
- dG(W, U) = G(W + E(U)) - G(W).
If G = [|X| >= theta] (edge count), the tilted measure is a mixture over edge-count slices |W| = j >= theta. On each slice W is uniform among graphs with j edges, an exchangeable law to which NEWTON' (R377) applies. VSPEC's product-measure formula holds only approximately there (slices versus G(n, j/N)). Moreover:
    |Tail(D . dG)| <= B(k, v_0) max_(U subset K) Pr_W[dG(W, U) != 0] <= B(k, v_0) C(k, 2)(1 - p) max_j Pr[|W| = j] = O(k^(v_0 + 2) / sqrt(N)),
from TAILF (R370) and the local limit law of the edge count.
Proof. Pointwise D(W + E(U)) G(W + E(U)) = D(W + E(U)) G(W) + D(W + E(U)) dG(W, U), and Tail is linear in the profile. The OR identity is pointwise. For the bound, dG != 0 requires the edge count to lie in a window of length at most |E(U) - W| <= C(k, 2) below theta. []
    [Auditor, run 94: Lemma PROD: no gap found (second AI audit). Identities pointwise; the six rows of the table reproduced with the author's script (the file prints five of them), and T1 + T2 = Tail(DG), the OR identity and |Tail(DG)| <= |Tail D| + |Tail G| rechecked on the printed values. MINOR: (i) the factor (1 - p) does not follow from 'window of length at most |E(U) - W|' (that length depends on W); it follows by conditioning on L = W restricted to E(K): Pr[dG != 0] <= E_L[Delta_L(U)] max_j' q(j') = (1 - p) C(|U|, 2) max q, with q the law of the outside count, whose maximum is that of |W| up to 1 + o(1); (ii) B(k, v_0) = O(k^(v_0 - 1)), so the bound is O(k^(v_0 + 1)/sqrt N), slightly better than stated.]

Computation (experiments/s41/r1347_product.py; exhaustive, n = 7, all 2^21 graphs, p = 1/2, K = all vertices; D an OR of 3, 6 or 10 K_4 indicators on random 4-sets; G = [edge count >= theta], theta near the median):

| D terms | theta | v_0 | Tail D | Tail G | Tail DG | T1 (tilted) | T2 (cross) | Tail D v G |
|---|---|---|---|---|---|---|---|---|
| 6 | 12 | 4 | -0.647 | -1.737 | -0.497 | -0.396 | -0.101 | -1.887 |
| 6 | 12 | 5 | -2.924 | -0.132 | -2.749 | -0.442 | -2.307 | -0.308 |
| 10 | 12 | 5 | -3.740 | -0.132 | -3.507 | -0.420 | -3.087 | -0.365 |
| 3 | 10 | 4 | +0.026 | -0.391 | +0.039 | -0.149 | +0.187 | -0.404 |
| 3 | 10 | 5 | -1.567 | +1.594 | -1.560 | -0.946 | -0.614 | +1.587 |

The OR identity checks exactly. In all cases |Tail(DG)| <= |Tail D| + |Tail G|, so no new tail mass is created. At v_0 = 5 the cross term T2 carries most of Tail(DG): at this n, planting affects D and G jointly through the same few pairs. n = 7 is far too small to separate the 1/N scale, so this is an algebraic check, not evidence for the asymptotic bound.

**Conjecture C1315 (cross-term cancellation).** For D an OR of at most n^(0.8 t) clique indicators and G a threshold of a bounded-span count statistic with a local limit law at scale sigma_G, at planted size k in [t, (1 + epsilon) t]:
    |window(D . dG)| <= polylog (1 + Delta I(D G))/N.
Heuristic support: dG(W, U) depends on U only through the count shift, a low-span smooth function (PROJ, R382). Its product with D's high-span part should inherit D's window bound times the local density of G's statistic, i.e. CIDW times O(k^2/sigma_G). That would be smaller than CIDW alone. Proving it needs the product structure of the Fourier convolution at the window, which is not done here.

Bearing on P vs NP. Direct, partial: one composition step of C1314 (D with G) reduces exactly to a tilted CIDW bound plus a cross term. The cross term is where low-span counting meets high-span clique structure, and its required cancellation (C1315) is the first concrete composition obstacle of the hybrid approximation route.

Self-critique:
1. The tilted measure is a mixture of edge-count slices, not a product measure. CIDW (R388) was derived for G(n, p'), and on slices the missing-set probabilities change by factors (1 + O(k^2/N)), presumably harmless but unchecked.
2. The trivial bound on the cross term, O(k^(v_0 + 2)/sqrt(N)), is about polylog/n against the needed polylog/N. The heuristic for C1315 relies on CIDW being small, which holds only for D with at most n^(0.9 t) terms.
3. Only one composition (AND or OR of one D and one G). Circuits compose many such parts, and C1314's H may iterate the cross term, which is the depth question of Section 187 in a new form.

## 209. Round 1348 (item 77, round 4/10): the cross term for count thresholds factorises (Lemma CROSS, R390): local density of G's statistic times a shifted window of D

Topic check: for G = [|X| >= theta], conditioning on the pattern L of W inside K and on the edge count j' outside E(K) makes dG an indicator of a window of j' of length Delta_L(U) = |E(U) - L|. Summing over j' with the smooth slice law turns the cross term into rho * Delta_L(U) * h_L(U) plus higher Taylor terms, where rho = O(1/sqrt N) is the local density of the edge count. Multiplying by the quadratic count Delta_L(U) only shifts the Moebius tail by two levels (a planted pair e inside U). So the cross term is O(k^2/sqrt N) times a shifted window of D. For polynomial-size clique-indicator DNFs that window is tiny by CIDW, so C1315 holds for edge-count thresholds, modulo a local limit law on slices and smoothness of D's acceptance in the density. The same argument covers degree-type and subset-count thresholds with rho replaced by their local densities.

Setting. K fixed with |K| = k; L = W restricted to E(K); W_out = W off E(K), with edge count j'; theta' = theta - |L|. Given (L, j'), W_out is uniform among j'-subsets of the pairs off E(K) (slice exchangeability). For U subset of K, Delta_L(U) = number of pairs of E(U) absent from L, and
    dG(W, U) = 1{theta' - Delta_L(U) <= j' < theta'},   h_(L,j')(U) = E[D(W_out + L + E(U)) | j'].

**Lemma CROSS (R390, PENDING AUDIT; proof sketch with two explicit hypotheses).** Assume:
- (LL) the law q(j') of the outside edge count satisfies |Delta^r q| <= C_r rho^(r+1) with rho = O(N^(-1/2)) (binomial local limit, R356);
- (SM) j' -> h_(L,j')(U) is smooth at scale N/polylog: |Delta_(j')^r h| <= C_r (polylog/N)^r uniformly in U.
Then, for v_0 >= 3,
    |Tail_(v_0)(D . dG)| <= sum_(r >= 0) C_r (C(k,2) rho)^(r+1) max_L max_(|F| <= 2(r+1)) |Tail_(v_0 - |V(F)|)^(F)(h_L)| + O(N^(-1) polylog) x (same),
where Tail^(F)_(w) denotes the tail of order w of the restriction of the profile to U containing the vertex set V(F) of a set F of planted pairs (the 'link' at F).
Proof sketch.
1. Sum over j': E[D . dG](U) = sum_L Pr(L) sum_(j' = theta' - Delta_L(U))^(theta' - 1) q(j') h_(L,j')(U).
2. Expand q h around j' = theta' by the discrete Taylor (Newton) formula in j'. The zeroth-order term is Delta_L(U) q(theta') h_(L,theta')(U). The r-th term is a polynomial of degree r + 1 in Delta_L(U) times differences of q h, bounded by (LL) and (SM) as (C(k,2) rho)^(r+1).
3. Delta_L(U)^(r+1) = sum over (r+1)-tuples of absent pairs e_i of prod 1{e_i subset U}. A product of indicators 1{V(F) subset U} times a profile has Moebius coefficients supported on U containing V(F), equal to the Moebius coefficients of the link profile. Its tail of order v_0 is the link tail of order v_0 - |V(F)|.
4. Sum over L with Pr(L) <= 1 and over F: at most C(k,2)^(r+1) choices, absorbed in (C(k,2) rho)^(r+1). []
    [Auditor, run 94: steps 1 and 3 verified (the form of dG exhaustively on 5 vertices; the link identity mu_(1{A subset U} h)(U) = mu_(h^A)(U - A) on random profiles; script part T5). Three defects in the statement and in steps 2, 4 (second AI audit: OPEN GAP, see the Auditor revision of run 94). (G1) max_L makes the bound useless for the application: for D = [X] with X inside K, |X| > v_c, and L = E(K) minus a perfect matching of X, h_L(U) = [X subset U] and the link tail is 1, so the right side is of order k^2 rho, although Pr(L) is 2^(-C(k,2)). The sum over L must be kept as the expectation E_L. (G2) Pointwise smallness (SM) of the differences of h does not bound their Tail: Tail is a signed functional of l1 norm B(k, v_0). What step 2 gives is: r-th term <= sum_(s <= r) C(r, s) |Delta^s q| C(k,2)^(r+1)/(r+1)! times the link tails of the profiles h_(L, theta' - i), 0 <= i <= r - s; the maximum must run over these j' as well, and for the terms where the link tail is not small one needs (SM) multiplied by B(k, v_0) <= 2^k. The term 'O(N^(-1) polylog) x (same)' has no derivation. (G3) (LL) is used for r up to C(k, 2), of order (log n)^2, so the constants C_r must be explicit (for the binomial they grow like c^r sqrt(r!), which is enough).]
Consequence for C1315. The link tails of h_L are window-type quantities of D at a nearby density with a few planted pairs fixed. For D an OR of at most n^(0.8 t) clique indicators they are bounded by CIDW (R388), applied to the link and shifted by at most 2(r+1) <= O(1) levels, plus Corollary CS for the middle levels. Hence
    |window(D . dG)| <= O(k^2/sqrt N) * [CIDW(D, shifted) + k (ln n)^8/N],
which is polylog/N times O(k^2/sqrt N) = o(polylog/N). With PROD (R389), C1315 and the D AND G step of C1314 follow for edge-count G, modulo (LL), (SM) and the slice version of CIDW (Section 208, self-critique 1).
    [Auditor, run 94: GAP in this consequence (second AI audit: OPEN GAP), independent of the later downgrade to 'conditional on C1316'. (a) With v_0 = 5 the term r = 1 contains link tails of order 5 - |V(F)| = 1 or 2 (two absent pairs span 4 or 3 vertices); these are low layers of the link (Tail of order 1 is h(K) - h(V(F))), not window quantities, and neither CIDW nor Corollary CS says anything about them. With the trivial bound they contribute O(k^5 rho^2) = polylog/N, so 'o(polylog/N)' is not obtained, only polylog/N. (b) Corollary CS is a statement for product measure averaged over a uniform K (VSPEC); it is not available for the profiles h_(L, j'), which are conditioned on the pattern L inside the fixed K and on a slice. Repair of the reduction (not of the conjecture): the window of ANY averaged profile equals the averaged tail of order v_c + 1 (TAILF and the Newton form hold for profiles F(W, U), not only for m(W + E(U))), so Lemma CROSS should be applied with v_0 = v_c + 1. Then no middle layers appear, the link tails for r <= r_0 = O(1) are link windows of order v_c + 1 - 2(r + 1), and the terms r > r_0 need (SM) at order r with the loss B <= 2^k. What remains open is exactly: E_L of the link windows of h_(L, j') for |F| <= 2 r_0 (C1316 in link and slice form) and (SM) of order r >= r_0 outside the Poisson model.]

Extension to other count thresholds. For G = [Phi >= theta] with Phi a bounded-span count (degree of a vertex, subset edge counts, triangle counts), the same conditioning works with:
- Delta_L(U) = the shift of Phi caused by planting U, a polynomial of bounded degree in the indicators of vertices of U;
- rho = the local density of Phi at theta (sd^(-1): n^(-1/2) for degrees, |S|^(-1) for subset counts).
The factor becomes (shift * rho)^(r+1), e.g. O(k / sqrt n) for a degree threshold. That is larger than k^2/sqrt N but still o(1), multiplied by the tiny window of D. For statistics of span t the link shift is t levels per factor instead of 2.

Bearing on P vs NP. Direct, partial progress on the hybrid route: the first composition obstacle (C1315) reduces to two standard smoothness hypotheses ((LL), (SM)) and the slice version of CIDW. The mechanism is that low-span counting interacts with high-span clique structure only through local shifts, which cost a small density factor and a bounded level shift.

Self-critique:
1. (SM) asks that D's acceptance probability vary slowly with the outside edge count at fixed local pattern. For ORs of clique indicators this is a derivative of order I(D)/N per unit of j'. I(D) can be as large as sqrt(N) polylog, so (SM) holds at scale sqrt(N), not N; then the Taylor terms are bounded by (C(k,2) rho)^(r+1) (sqrt N)^(-r), still summable but with weaker constants. To be checked.
2. The link tails of D at fixed planted pairs are not literally covered by CIDW (R388), which was stated for an unconditioned planted set. The extension (fixing O(1) pairs) is plausible by the same missing-set count but not written out.
3. No computation this round: the 1/N scale is out of reach of exhaustive small-n checks, and Monte Carlo cannot resolve 1e-50-size windows. The lemma is a proof sketch, to be audited.

## 210. Round 1349 (item 77, round 5/10): the loose ends of CROSS: (SM) holds at the relative scale N/polylog for clique-indicator DNFs (Lemma SMD, R391); link and slice versions of CIDW (Lemma CIDW', R392)

Topic check: both loose ends of Lemma CROSS (R390) close for ORs of clique indicators. One more outside edge changes the acceptance by a relative factor of about C(s,2)/j', so (SM) holds at the relative scale N/polylog, not sqrt N: self-critique 1 of Section 209 compared an absolute derivative with an O(1) quantity and overstated the loss. CID's missing-set count carries over to uniform edge-count slices with no loss and to links with O(1) fixed planted pairs at a constant factor p^(-|F|). So C1315 holds for edge-count thresholds G and DNF parts D, modulo the local limit law (LL), standard by R356. With PROD and CROSS this proves the D AND G and D OR G steps of the hybrid approximation C1314 (pending audit).

**Lemma SMD (R391, PENDING AUDIT).** Let D be an OR of L clique indicators with terms having at most e pairs outside E(K), let W_out be uniform among j'-subsets of the M' outside pairs, and let h_(j')(U) = E[D(W_out + L + E(U)) | j']. In the Poisson/independent-terms model h = 1 - exp(-Lambda_(j')), Lambda_(j') = sum_terms [j']_(e_t)/[M']_(e_t). For Lambda <= polylog,
    |Delta_(j')^r h_(j')(U)| <= C_r (e/j')^r polylog,
uniformly in U. Without the Poisson model, the same holds for Pr[some term present] by inclusion-exclusion over at most polylog overlapping terms in expectation.
Proof. [j' + 1]_e/[j']_e = (j' + 1)/(j' + 1 - e) = 1 + e/j' + O(e^2/j'^2). Each Lambda_(j') is a sum of such ratios times constants, so Delta^r Lambda = O((e/j')^r Lambda). Then compose with 1 - exp(-.) by the discrete Faa di Bruno formula. []
    [Auditor, run 94: the computation is correct for the model function 1 - exp(-Lambda) (first two relative differences at n = 1e3 recomputed with Decimal: 7.77e-5, 2.36e-9; script part T6; the table itself needs mpmath and was not rerun). For the true h only r = 1 has a proof, and a simple one that needs no model: couple the slices j' and j' + 1 by adding a uniform absent outside pair; then 0 <= h_(j'+1) - h_(j') = E[number of pivotal absent pairs]/(M' - j') <= sum_t e_t [j']_(e_t - 1)/[M']_(e_t - 1) / (M' - j') = sum_t e_t (M' - e_t + 1)/((j' - e_t + 1)(M' - j')) [j']_(e_t)/[M']_(e_t) <= C e Lambda / j' at j' of order M'. For r >= 2 the same argument needs the expected number of r-families of terms that are simultaneously within r pairs of being present, a factorial-moment quantity that is not bounded by Lambda^r when terms overlap heavily. So 'without the Poisson model the same holds' is unproved for r >= 2 (GAP, as in the author's self-critique 1).]
Computation (experiments/s41/r1349_sm.py; mpmath; L chosen so that h is about 1/2 at j' = M'/2):

| n | s | e | relative differences, r = 1..5 | e/j' | 1/sqrt(N) |
|---|---|---|---|---|---|
| 1e3 | 8 | 28 | 7.8e-5, 2.4e-9, 6.2e-13, 1.3e-16, 5.7e-22 | 1.1e-4 | 1.4e-3 |
| 1e4 | 10 | 45 | 1.3e-6, 6.4e-13, 2.5e-18, 8.9e-24, 2.7e-30 | 1.8e-6 | 1.4e-4 |
| 1e5 | 12 | 66 | 1.8e-8, 1.4e-16, 7.8e-24, 4.2e-31, 2.6e-39 | 2.6e-8 | 1.4e-5 |

Successive ratios are at or below e/j' (for example 5e-7 to 4e-6 at n = 1e4), far below 1/sqrt(N). So in CROSS the r-th Taylor term carries (C(k,2) rho)^(r+1) (e/j')^r, and the series is dominated by its first term O(k^2/sqrt N).

**Lemma CIDW' (R392, PENDING AUDIT; link and slice versions of CIDW).** Let D be an OR of L clique indicators [X_t].
- (a) Slice: if W is uniform among graphs with j edges (or W_out uniform with j' outside edges), then Pr[a fixed set of m pairs present] = [j]_m/[N]_m <= (j/N)^m. So CID's bound Pr_W[v(F_t(W)) = v] <= C(x_t, v) p_j^(C(x_t,2) - C(v,2)) holds with p_j = j/N, and CIDW (R388) holds on each slice with p replaced by p_j.
- (b) Link: if a set F of pairs inside K is forced present (|F| = O(1)), the missing set of each term shrinks by the pairs of F, and Pr_W[v(F_t(W)) = v | F forced] <= C(x_t, v) p^(C(x_t,2) - C(v,2) - |F|). So the link window, the tail of order v_0 - |V(F)| restricted to U containing V(F), is at most p^(-|F|) L sum_(v > v_c - |V(F)|) B_v [k]_v/[n]_v.
Proof. (a) Hypergeometric probabilities of m fixed pairs are at most the binomial ones, since [j]_m/[N]_m <= (j/N)^m. The rest of CID's union bound is unchanged. (b) Forcing F removes at most |F| pairs from the set that must be present outside the missing vertex set V'; the union bound over V' is unchanged. The shift of the window by |V(F)| <= 2|F| levels changes v_c by O(1), which costs a factor of at most n^(O(1)) on (k/n)^v; this is absorbed since CIDW's margin is n^(0.9t)/L. []
    [Auditor, run 94: the two probability bounds of (a) and (b) are correct ([j]_m/[N]_m <= (j/N)^m; forcing F frees at most |F| pairs). The window conclusions inherit the error of CIDW (annotation in Section 207): they bound single missing sets only. MINOR: in a link at V(F) inside K the weights are [k - f]_(v - f)/[n - f]_(v - f), f = |V(F)|, not [k]_v/[n]_v.]

Consequence (status of the hybrid route). By PROD (R389), CROSS (R390), SMD (R391), CIDW' (R392) and (LL) (R356): for D an OR of at most n^(0.8 t) clique indicators and G an edge-count threshold,
    |window(D AND G)|, |window(D OR G)| <= polylog (1 + Delta I)/N,
at planted size k in [t, (1 + epsilon) t]. Degree-type and subset-count G follow with their local densities (Section 209). What is not covered:
- iterated compositions H of many D- and G-parts (C1314's H, the depth question);
- the approximation step itself (WERR's errors polylog/N at constant density, F193/F201).

Literature: discrete Faa di Bruno formula (standard); hypergeometric-versus-binomial comparison of fixed-set inclusion probabilities (standard). No new external reference.

Bearing on P vs NP. Direct, partial: the first composition layer of hybrid approximators (one clique-indicator DNF with one count threshold) satisfies the top-window bound, with all hypotheses standard. The route's remaining obstacles are now explicit and separate: (i) iterated composition, and (ii) the precision-1/N approximation of polynomial-size monotone circuits by hybrid functions at constant density (C1314 proper).

Self-critique:
1. SMD uses the Poisson/independent-terms model for the DNF. Overlapping clique terms are correlated, and the inclusion-exclusion remark controls this only when the expected number of present terms is polylog.
2. CIDW' (b) absorbs the window shift into CIDW's margin n^(0.9 t)/L. For L close to n^(0.9 t) the margin disappears; the lemma is stated for L <= n^(0.8 t).
3. The consequence assumes CIDW itself (R388), which is conditional on the missing-set/U-layer regrouping left open in Section 113. That condition is still the weakest link of the D-part bounds.

## 211. Round 1350 (item 77, round 6/10): the regrouping gap is real: window mass comes from unions of small missing sets (F202); exact Moebius formula and the union version of CID (Lemma MU, R393; Conjecture CIDU, C1316)

Topic check: for a DNF of clique indicators the vertex-Moebius coefficient is exactly a signed count of families of missing vertex sets whose union is U (Lemma MU). Exhaustive n = 7 computations show window mass up to 4.4 in cases where no single missing set spans more than v_c vertices, i.e. where CID's single-missing-set quantity H1 is 0. So CIDW (R388) as stated is false: the window must be bounded through unions of missing sets (C1316), and the consequences built on R388 (R392 and C1315's DNF part) are downgraded to conditional on C1316. In all six cases |window| <= H1 + U2 (single sets plus pairwise unions).

**Lemma MU (R393, PENDING AUDIT; exact).** Let D = OR_t [X_t], W with D(W) = 0, F_t(W) = E(X_t) - W the missing pairs and V_t = V(F_t(W)) their vertex sets. For U subset of K, D(W + E(U)) = 1 iff V_t subset U for some t, so f_W(U) = OR_t [V_t subset U] and
    mu_W(U) = sum_(J nonempty, union_(t in J) V_t = U) (-1)^(|J| + 1)   (only minimal V_t matter),
and mu_W = 0 off the empty set when D(W) = 1. The averaged window is
    window(D) = E_(W, K) sum_(U subset K, |U| > v_c) mu_W(U).
Proof. A pair set F_t lies inside E(U) iff its spanned vertices lie in U. Moebius inversion of the OR of principal up-sets gives inclusion-exclusion over families with union exactly U. The window identity is VSPEC (R383), read in vertex-Moebius form (Section 111's Dpsi). []

Computation (experiments/s41/r1350_regroup.py; exhaustive, n = 7, all 2^21 graphs grouped by missing-set pattern, K = all vertices, p = 1/2):
- window = signed sum over |U| > v_c;
- A = E sum |mu|;
- H1 = CID's single-missing-set quantity, sum_t Pr[|V_t| > v_c];
- M = minimal sets of size > v_c;
- U2 = pairs of minimal sets, each of size <= v_c, whose union has size > v_c.

| terms | v_c | window | A | H1 | M | U2 |
|---|---|---|---|---|---|---|
| 12 x K_4 | 4 | -4.408 | 14.76 | 0 | 0 | 24.30 |
| 6 x K_4 | 3 | -0.445 | 8.61 | 3.70 | 2.56 | 0.909 |
| 3 x K_4 | 3 | +0.044 | 3.41 | 1.89 | 1.70 | 0.322 |
| 6 x K_3 | 3 | -1.495 | 4.05 | 0 | 0 | 3.65 |
| 3 x K_4 | 4 | -1.293 | 1.45 | 0 | 0 | 1.89 |
| 6 x K_4 | 4 | -3.286 | 8.60 | 0 | 0 | 9.93 |

Four of six cases have H1 = 0 but a window of -1.29 to -4.41, so the window is produced entirely by unions of small missing sets. In every case |window| <= H1 + U2.
    [Auditor, run 94: Lemma MU: no gap found (second AI audit); the formula, the identity c_v = sum_(|U| = v) E_W mu_W(U) and 'window by MU = window by the profile' verified in exact arithmetic on 6 vertices (script part T3); the six rows of this table reproduced with the author's script. ERROR in the reading '|window| <= H1 + U2': it is false in general. D = [01] v [23] v [45] on 6 vertices, K = all vertices, v_c = 5 (or 4), p = 1/2: H1 = U2 = 0 and window = +1/8 (the three missing sets are disjoint pairs and only their triple union is in the window); three triangles in a ring, v_c = 5: H1 = U2 = 0, window = +0.387. So unions of three or more sets are needed (self-critique 2 is settled in the negative), and the correct general statement is the all-j family bound, which is Lemma CIDU-P (a) of Section 212.]

F202 (recorded in FAILED_APPROACHES.md). CIDW (R388) in its single-missing-set form. CID's quantity sum_t sum_(v > v_c) Pr[v(F_t(W)) = v] (Section 113) does not bound the window. Unions of two or more small missing sets inside K span window-sized vertex sets and carry signed Moebius mass (Lemma MU), as the n = 7 table shows. Section 113's 'regrouping' question is answered negatively for the single-set form. R392 and the DNF part of C1315 (Section 210) are therefore conditional on the union version C1316.

**Conjecture C1316 (CIDU, union version of CID).** For D an OR of L clique indicators at constant density and planted size k in [t, (1 + epsilon) t],
    |window(D)| <= sum_(j >= 1) E_W #{ j-families of minimal missing vertex sets inside K whose union spans > v_c vertices }.
For polynomial-size (or L <= n^(0.8 t)) D this is <= polylog/N.
    [Auditor, run 94: the first display of C1316 is not conjectural: it is the triangle inequality applied to Lemma MU (bound each family by 1), now Lemma CIDU-P (a). Only the second sentence (the family count is <= polylog/N) is a conjecture.]
Heuristic. Let lambda_a = E #{terms whose missing vertex set has size a}, for instance lambda_2 of order I(D) for single missing pairs. A family of j missing sets of sizes a_i lies in K with probability about prod (k/n)^(a_i). If the missing sets were independent, the j-th term would be at most (sum_a lambda_a (k/n)^a)^j / j!, restricted to sum a_i > v_c. With lambda_a <= polylog n^(a/2) (pivotal-type counts) each factor is at most polylog (k^2/n)^(a/2), and j >= v_c / max a, so the bound is superpolynomially small. The open issues are correlations between missing sets of overlapping terms (FKG-type positive correlation goes the wrong way) and the size of lambda_a for a > 2. The first inequality is supported by the table (|window| <= H1 + U2 in all cases).

Bearing on P vs NP. Corrective: the D-part bound of the hybrid route rested on a regrouping that fails (F202). The correct statement (C1316) involves unions of missing sets, a Janson-type second-moment quantity, natural but not yet proved. The first composition layer of C1314 is now conditional on C1316.

Self-critique:
1. n = 7 with K = all vertices is far from the asymptotic regime: v_c = 3 or 4 and unions of two K_4 missing sets easily cover 5 vertices. The table proves the failure of the single-set form (an exact counterexample to the regrouping), not the size of the union terms at large n.
2. The inequality |window| <= H1 + U2 held in all six cases, but there is no proof that unions of three or more sets are not needed in general. The formula in Lemma MU has all j.
3. R392's consequence was registered one round ago as holding 'modulo (LL)'. It was over-claimed, and this entry corrects it. The correction must be propagated to OPEN_PROBLEMS (C1315 status) and the dependency graph in this commit.

## 212. Round 1351 (item 77, round 7/10): the union version of CID in the Poisson model (Lemma CIDU-P, R394): a deterministic family bound plus an exponential generating function; C1316 holds in the model for polynomially many terms

Topic check: a crude but rigorous bound, |sum over the window of mu_W(U)| <= the number of families of terms with all missing vertex sets inside K and union larger than v_c, together with the Poisson/independent-sets model, gives a window bound equal to the tail of an exponential generating function. For DNFs of n^2 or n^4 random clique indicators it is 1e-42 to far below 1e-700 at n = 1e4..1e12, far below the allowance. With n^(0.8 t) terms it is below the allowance only for n >= 1e9, after conditioning on D(W) = 0. So C1316 holds in the model for polynomial-size DNFs; correlations between overlapping terms are the remaining gap.

**Lemma CIDU-P (R394, PENDING AUDIT).** (a) Deterministic. For any W with D(W) = 0 and any v_c,
    | sum_(U subset K, |U| > v_c) mu_W(U) | <= #{ nonempty J subset of terms : V_t(W) subset K for t in J, |union_J V_t| > v_c }.
(b) Model bound. Let N_a be the number of terms whose missing vertex set has exactly a vertices, with E N_a <= lambda_a = min(L, L C(x,a) p^(C(x,2) - C(a,2))). Assume:
- the N_a are independent Poisson;
- each missing set is a uniform a-subset of [n], independent of K, landing in K with probability [k]_a/[n]_a.
Then, with g_a = lambda_a [k]_a/[n]_a and G(z) = sum_(a >= 2) g_a z^a,
    E_W[ |window part| ; D(W) = 0 ] <= Pr[D(W) = 0] * sum_(m > v_c) [z^m] exp(G(z)).
Proof.
(a) By Lemma MU (R393), the window sum is sum over J with |union| > v_c of (-1)^(|J|+1), restricted to J whose sets lie in K. Bound each term by 1.
(b) For Poisson N_a, E C(N_a, j) = lambda_a^j / j!. Independent landing in K multiplies by ([k]_a/[n]_a)^j. Since |union| <= sum of sizes, the count of families with union > v_c is at most the count with sum of sizes > v_c, which is the stated tail of exp(G(1)) by the multinomial expansion. []
    [Auditor, run 94: Lemma CIDU-P: no gap found (second AI audit); arrived during the run, read once. (a) holds with families of terms (inclusion-exclusion over all terms is valid, not only over minimal sets). (b) is an identity in the stated model: E prod_a C(N_a, j_a) g-weights = prod_a g_a^(j_a)/j_a!, and D(W) = 0 is the event N_0 = 0, independent of the other N_a in the model. First table row checked by hand (g_19 + g_20 = 5e-51); the other rows need mpmath and were not rerun. The model is the whole content: nothing here bears on overlapping terms.]

Computation (experiments/s41/r1351_cidu.py; mpmath, 80 digits; p = 1/2, k = t, v_c from LAYERS; lambda_0 = L p^C(x,2) is the expected number of terms present):

| n | x | L | lambda_0 | log10 bound | log10 ((ln n)^8 / N) |
|---|---|---|---|---|---|
| 1e4 | 20 | n^2 | 6e-50 | -50.3 | 0.02 |
| 1e4 | 23 | n^4 | 7e-61 | -53.6 | 0.02 |
| 1e6 | 35 | n^(0.8t) | 8e-12 | -1.98 | -2.58 (exceeds) |
| 1e9 | 54 | n^(0.8t) | 1e-42 | -25.8 | -7.17 |
| 1e12 | 70 | n^(0.8t) | 6e-27 | -34.3 | -12.2 |
| 1e12 | 73 | n^(0.8t) | 5e-91 | -69.6 | -12.2 |

For L = n^2, n^4 and n >= 1e6, the tail is below the numerical floor, beyond 1e-100. Cases with lambda_0 >> 1 (n^(0.8 t) terms of size t - 3 at n <= 1e9) have D(W) = 1 with probability 1 - exp(-lambda_0), so the window is 0 there. The unconditioned bound printed by the script (positive log10) is vacuous for them and is removed by the factor Pr[D(W) = 0].

Consequence. In the Poisson/independent-sets model, C1316 holds for DNFs of up to n^4 clique indicators of any size at every n tested, and for up to n^(0.8 t) terms at n >= 1e9. In particular, polynomial-size DNFs (CID's original class) satisfy the window bound through unions, restoring R388 and R392 for that class within the model. The family bound (a) is crude, ignoring signs and using |union| <= sum of sizes, yet it already suffices.

Gap (what the model assumes). Missing sets of different terms are dependent: overlapping cliques share pairs, and W's absent pairs are shared. Positive correlation, by Harris/FKG, increases the probability that several missing sets are small simultaneously. A rigorous version needs a Janson-type inequality for the joint event 'j specified terms each have missing set of size a_i inside K'. The standard Janson bounds control lower tails of counts, so the needed upper bound on correlated small-missing-set families is a second-moment (Delta-type) computation over overlapping term pairs. It is plausible for random DNFs; for structured DNFs (the approximators of real circuits) it is the substantive issue.

Literature: Janson, Luczak and Rucinski (2000), Ch. 2 (Janson's inequality, Delta terms) and Harris (1960) / Fortuin-Kasteleyn-Ginibre (1971) for positive correlation of increasing events. These are classical and I am confident of the attributions.

Bearing on P vs NP. Direct, partial repair: after F202 the D-part of the hybrid route is restored in the Poisson model for polynomial-size DNFs, through a rigorous deterministic family bound. The remaining gap is a correlation inequality for overlapping terms, a classical type of question.

Self-critique:
1. Polynomial-size clique-indicator DNFs with small expected numbers of present terms are a narrow class. The approximators of general circuits have structured, heavily overlapping terms (sunflowers), exactly where the Poisson model fails.
2. The n = 1e6, L = n^(0.8 t) row slightly exceeds the allowance. The term-count margin of CIDW (n^(0.9 t)) does not survive the union version at moderate n, so the claimed tolerance of quasi-polynomially many terms (R388) must be revised to 'polynomially many, plus n^(0.8 t) only for n >= 1e9'.
3. The deterministic bound (a) counts all subfamilies, exponentially many in the number of terms inside K. In expectation this is controlled by exp(G), but with heavy correlations the expectation of 2^(#terms in K) can blow up even when the expected count is small.

## 213. Round 1352 (item 77, round 8/10): sunflower-structured DNFs: core correlation raises the window bound by 10^9 to 10^30 over the independent model but leaves it astronomically below the allowance (Lemma CIDU-S, R395)

Topic check: for the approximator shape (terms Y u P_t with a common core Y and disjoint petals), conditioning on the core state and on K cap Y makes the terms conditionally independent. The exact family bound exceeds the independent Poisson model of R394 by factors of 10^9 to 10^30: the core's missing set lies in K once for all terms. But it is still 10^-58 to 10^-730 against an allowance of at most 1. Sunflower correlation does not blow up the window. The reason is that every family reaching the window must still place more than v_c - c petal vertices of term-specific missing sets inside K, and each costs k/n.

**Lemma CIDU-S (R395, PENDING AUDIT).** Let D = OR_(t <= L) [Y u P_t] with |Y| = c, pairwise disjoint petals |P_t| = x - c (so L <= n/(x - c)). Write q = |K cap Y|, kn = k/n, P = x - c and
    psi_q(r) = L C(P, r) p^(C(P,2) + cP - C(r,2) - q r) kn^r.
Then
    E_(W,K) |window part of D| <= sum_(q = 0)^(c) C(c, q) kn^q p^(C(c,2) - C(q,2)) * sum_(m > v_c - q) [z^m] exp( sum_(r >= 1) psi_q(r) z^r ).
Proof.
1. By CIDU-P (a) (R394) the window part is at most the number of term families with missing sets in K and union > v_c.
2. Condition on Q = K cap Y. Pr[Q] <= C(c, q) kn^q (approximately, for k << n).
3. The core missing set C_Y must lie in Q, with probability p^(C(c,2) - C(q,2)): the pairs of Y outside E(Q) are present.
4. Given (Q, W on E(Y)), the terms depend on disjoint pair sets (petal pairs and core-petal pairs), hence are independent. A term's missing set lies in K iff its core vertices lie in Q and its petal part R (|R| = r) lies in K, probability at most kn^r for disjoint petals. Its missing pairs all lie inside E(Q u R), so the other C(P,2) + cP - C(r,2) - qr pairs are present.
5. The union size is at most q + sum r. Expanding prod (1 + psi) <= exp(sum psi) by size gives the tail. []

Computation (experiments/s41/r1352_sunflower.py; mpmath; x = t, k = t, p = 1/2, L = floor(n/(x - c)), the maximum for disjoint petals):

| n | c = 1 | c = x/4 | c = x/2 | independent model | allowance |
|---|---|---|---|---|---|
| 1e4 | -58.0 | -57.9 | -57.8 | -66.9 | 0.02 |
| 1e6 | -151.5 | -151.4 | -151.2 | -165.5 | -2.58 |
| 1e9 | -385.2 | -385.1 | -384.9 | -407.4 | -7.17 |
| 1e12 | -729.8 | -729.7 | -729.5 | -760.2 | -12.2 |

(log10 of the bounds.) Core correlation costs a factor of 10^9 (n = 1e4) to 10^30 (n = 1e12) relative to the independent model, almost independent of c. The margin to the allowance is 58 to 717 orders of magnitude.

Extension (unions of sunflowers). An approximator is an OR of at most M sunflowers with distinct cores. Families mixing sunflowers are bounded by the product of the per-sunflower generating functions, by the same conditioning on each core separately (cores of different sunflowers may overlap; conditioning on all cores jointly multiplies the core factors). For M <= n^(O(1)) the bound grows by at most M^(O(1)) on its logarithmic scale. That is negligible against margins of 58+ orders of magnitude, provided the joint core conditioning does not create new correlations. The latter is plausible for cores of size O(log n) and not proved.

Bearing on P vs NP. Direct, partial: the structured case that broke the independence heuristic (shared cores) costs only polynomial-in-n factors on a bound with margins of n^(Theta(log n)). So for DNFs with sunflower structure and polynomially many terms the window condition holds with enormous room (C1316 for this class, modulo the unions-of-sunflowers extension). This leaves the D-part of the hybrid route essentially settled for polynomial-size approximators. The open issues of C1314 are the approximation step at precision 1/N (F193/F201) and the composition of D- and G-parts beyond one layer.

Self-critique:
1. Disjoint petals force L <= n. Real approximators have overlapping petals, a sunflower of sunflowers, and their correlation structure is recursive. The extension paragraph is an argument sketch.
2. The bound ignores the conditioning D(W) = 0 (an upper bound) and the exact Pr[K cap Y = Q] (hypergeometric, approximated by binomial with kn = k/n). Both are harmless.
3. The large margins come from the fact that window families need about k planted vertices each costing k/n. This is the same counting that makes CLIQUE need about n^k terms. The lemma confirms, rather than circumvents, that the planted-clique hardness of the D-part is a term-count phenomenon.

## Auditor revision (2026-12-07, second AI audit, run 94: Sections 206 to 212, rounds 1345 to 1351)

Scope: Sections 206 (Lemma WERR, R387, F200), 207 (Lemma CIDW, R388, F201, C1314), 208 (Lemma PROD, R389, C1315), 209 (Lemma CROSS, R390), 210 (Lemma SMD, R391; Lemma CIDW', R392), 211 (Lemma MU, R393, F202, C1316) as of commit 6655b93, and Section 212 (Lemma CIDU-P, R394; commit e785353), which arrived during the run and was read once. Original text kept; eleven bracketed annotations '[Auditor, run 94: ...]' were inserted. Full pass: audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (pass of run 94); script: audits/scripts/audit_r1345_r1350_werr_cross_mu.py.

Findings.
- R387 (WERR), R389 (PROD), R393 (MU), R394 (CIDU-P, a model statement): second AI audit: no gap found. Three MINOR (constant B(k,5) - 1; the factor 1 - p in PROD needs conditioning on the pattern inside K; F200 is a limit of the technique, not a proved necessity).
- R388 (CIDW): ERROR, already withdrawn by the author (F202). Two precisions: the n = 7 table of Section 211 refutes the proof, not the displayed inequality (its right side is at least 36 there); the displayed inequality is false at finite parameters by an explicit family (all pairs inside a set of 30 vertices, p = 0.02, n = 1e10: factor 40), and for that family it is not violated as n tends to infinity at fixed p. Its asymptotic status at fixed p is open.
- Section 211, reading of the table: ERROR. '|window| <= H1 + U2' is false in general (three disjoint pairs on 6 vertices: H1 = U2 = 0, window = 1/8). The correct general bound is the all-families bound CIDU-P (a); the first display of C1316 is that bound, hence a theorem, and only its second sentence is conjectural.
- R390 (CROSS) and its consequence for C1315: second AI audit: OPEN GAP. (G1) max_L instead of E_L makes the bound of order k^2 rho for a single clique indicator. (G2) (SM) is pointwise and does not control tails; the maximum must also run over j' in [theta' - r, theta']. (G3) constants of (LL) up to order (log n)^2. (G4) with v_0 = 5 the terms r >= 1 are low-order link tails, covered by neither CIDW nor Corollary CS; the conclusion is polylog/N, not o(polylog/N). (G5) Corollary CS is not available for profiles conditioned on the pattern inside K and on a slice.
- R391 (SMD): proved in the Poisson model only. Outside the model the case r = 1 has a short proof (given in the annotation); r >= 2 is open (factorial moments of nearly present overlapping terms).
- R392 (CIDW'): the two probability bounds are correct; the window conclusions fall with CIDW.

Corrected form of the reduction of Sections 208 to 210 (what a proof of the D AND G step would have to establish; not a proof).
1. For every averaged profile a-bar(i) = E F(W, V_i), window = E_K Tail_(v_c + 1) (TAILF and NEWTON' hold for profiles F(W, U)). Apply PROD and CROSS with v_0 = v_c + 1; no middle layers and no Corollary CS are needed.
2. E Tail_(v_c + 1)(D . dG) = E_L sum_(r >= 0) sum_(s <= r) (coefficients bounded by C(r, s) |Delta^s q(theta_L)| / (r + 1)!) sum over (r + 1)-tuples F of absent pairs of L of the link tails of order v_c + 1 - |V(F)| of the profiles h_(L, theta_L - i), 0 <= i <= r - s.
3. Needed: (i) for r <= r_0 (a constant), E_L of the absolute link windows of h_(L, j') at |V(F)| <= 2 r_0 + 2 is at most polylog/(N k^2 rho) (this is C1316 in link and slice form; the model statement is CIDU-P); (ii) for r > r_0, |Delta^r h| <= (polylog/N)^r uniformly, used with the l1 norm B(k, v_c + 1) <= 2^k of the tail functional (SMD outside the model, order r >= r_0); (iii) (LL) with explicit constants.
None of (i), (ii) is proved in the repository. The registry consequence of R392 ('window(D AND G), window(D OR G) <= polylog (1 + Delta I)/N') is therefore conditional on (i), (ii), (iii), not only on C1316.

Tests: python3 audits/scripts/audit_r1345_r1350_werr_cross_mu.py (32 s, standard library). Author's scripts r1347_product.py and r1350_regroup.py rerun (all printed values reproduced). Not rerun: r1346, r1349, r1351 (mpmath absent; the first two relative differences of r1349 at n = 1e3 and the first row of the table of Section 212 were recomputed independently).
