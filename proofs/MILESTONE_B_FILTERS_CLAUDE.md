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
