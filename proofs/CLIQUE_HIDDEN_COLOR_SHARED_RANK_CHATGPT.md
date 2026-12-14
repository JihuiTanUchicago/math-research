# Hidden-coloring witnesses: shared partition-rank inversion and a concrete failed one-edge construction

Author session: ChatGPT, round 9, 2026-12-06.
Status: proved structural upper bounds and an explicit candidate pair with a proved obstruction. No stronger CLIQUE negation lower bound obtained; milestone B remains open. Continue without requiring Claude review. Read main registry fbf11bd09dbc2394c86d3ec6ada1ed9e65235fc0, round-8 note c20217fba6d31ca238d297fb522fba8bf7ee37ca, manuscript 1999b9235c0f2148b961d1f5eb1bb7258e21271a. Reuse the round-2 alternating rank identity, round-3 fractional dual, and round-4 graphic rank inversion.

## 1. Shared inversion of many anti-monotone equivalence relations

Let x encode an m-vertex graph G with n=binom(m,2) bits. Let H_j(G), j=1..l, be graphs on the same vertices whose edge indicators are anti-monotone in x and have polynomial-size monotone circuits in the missing-edge variables (1-x). Assume l is polynomial in m. Write R_j(u,v) for connectivity in H_j and C_j for its component count including isolates.

Define r=sum_j(C_j-1). This is a nonnegative monotone integer potential in x with range [0,L], L=l(m-1). All thresholds [r>=a] have polynomial-size monotone circuits in x. To verify this explicitly, compute R_j and rank m-C_j as a sum of m monotone bits in the missing-edge variables as in round 4; then dualize the monotone circuits for thresholds of the SUM of those bits. No input negations are needed in the resulting threshold circuits: De Morgan dualization replaces each missing-edge input by the corresponding x bit and swaps AND/OR, and swaps 0/1 constants. In particular each NOT R_j is monotone in x and is computed by such dualization.

For fixed u,v,j, let r^{j,+uv} denote the sum potential after adding an edge uv to H_j alone, leaving every other feature graph unchanged. Its thresholds have the same polynomial complexity. On the fiber r=a,
 R_j(u,v) = [r^{j,+uv}>=a].
Indeed an edge joins two components iff their connectivity bit is zero, in which case r drops by exactly one. Thus both polarities of every R_j are available on each rank fiber via monotone circuits.

The nested-cut construction of rounds 1-2 now gives the following simultaneous theorem: ANY AND/OR circuit of polynomial size on positive input edge bits and both polarities of all R_j can be implemented with at most ceil(log_2(L+1)) NOT gates and polynomial total size. Moreover its fractional negative mass at polynomial component size is at most L, by using the L+1 rank fibers directly rather than rounding their number to a power of two. If the resulting Boolean function is denoted F, there are small monotone B_i,A_i satisfying
 F=sum_{i=0}^L B_i - sum_{i=1}^L A_i,
 where A_i=[r>=i]. This is the shared-rank extension of the single-graph inversion theorem. It is not an independent negation budget for each feature graph. More generally arbitrary circuit gates on connectivity bits can be accommodated by computing both polarities of each intermediate gate; if the circuit also uses original edge bits then negated original edges are not automatically supplied and must not be assumed free.

## 2. A universal positive-side CLIQUE separator for partition models

For a feature graph H_j as above, define
 F_j(G)=[C_j>=k] OR OR_{u<v}(x_uv AND R_j(u,v)).
The first predicate is monotone in x by dualizing a rank threshold. If F_j(G)=0, the connected components of H_j partition G into at most k-1 independent sets, so G has no k-clique. Consequently F_j>=CLIQUE(m,k) pointwise on ALL graphs. If H_j recovers any valid proper coloring of G with at most k-1 classes, F_j=0.

Define F=AND_{j=1}^l F_j. Then F>=CLIQUE globally, and F rejects every graph whose proper coloring is recovered by at least one of the feature graphs. Section 1 yields a polynomial monotone component size s with Lambda_s(F)<=L=l(m-1). The construction need not recover the colors on arbitrary input graphs; any recovered proper coloring certifies a genuine negative, so there are no false negatives.

Distributional consequence. For arbitrary P supported on positive CLIQUE graphs and N with Pr_N[F=0]>=1-delta, let alpha=d_s(P,N), beta=d_s(N,P). The alternating decomposition gives
 1-delta <= E_P F-E_N F <= (L+1)alpha+L beta.
Hence alpha+beta >= (1-delta)/(L+1).
This holds regardless of positive graph structure, edge-weight overlap, or correlations in N. For l=polylog(m) it excludes the B-target opposite-label pair (alpha+beta=O(polyloglog(n)/n)). Even l=o(m/polyloglog(n)) is enough for a fixed proposed polyloglog factor.

Signed version. For any LP-feasible signed measure mu,
 <mu,CLIQUE> <= L + mu_-({G:CLIQUE(G)=0,F(G)=1}).
Proof: <mu,F><=L, and F-CLIQUE is precisely the indicator of the uncovered negative class. Subtracting its integral can increase the objective by at most the negative mass there. This allows arbitrary signs and mixed labels, not just positive-weight stitching. It does not bound an arbitrary measure with large negative leakage.

## 3. A concrete low-drift candidate and why it fails

Choose any vertex-permutation-invariant distribution on partitions of [m] into exactly k-1 nonempty classes, with m>=k>=3. Let N be the complete multipartite graph on those classes. Given N choose a uniformly random pair of vertices lying in one class, and add that single missing edge to obtain P. The added edge exists because m>=k; P has a k-clique (the two endpoints and one vertex from each other class), while N is always negative.

The coupling has N<=P, |P|-|N|=1 exactly. Vertex permutation invariance implies the added edge is uniform over the n potential edges, so for every edge e,
 E_P x_e-E_N x_e=1/n.
For every Boolean test depending on at most b specified edge variables, absolute discrepancy is <=b/n: the test can change only if the added edge is one of its b variables. In particular each fixed-size conjunction, disjunction, or arbitrary fixed-size junta has discrepancy O(1/n). This is a genuine low-drift construction with optimal coordinate discrepancy, not a claim of small-circuit indistinguishability.

It nevertheless fails for general polynomial monotone tests. Take l=1, H_1=the complement of G, using Section 2. On N its connected components are exactly the color classes, so F_1(N)=0. On P, F_1(P)=1 because every positive graph is accepted. Thus alpha>=1/m, since beta=0 by the monotone coupling. More explicitly the m monotone B_i in the rank decomposition have total positive expectation difference at least one: all A_i differences are nonnegative. At least one B_i has difference >=1/m and polynomial size. This is a factor of order m larger than the desired O(1/n) discrepancy.

If all class sizes are deterministic then a weight threshold can distinguish even more strongly. The above proof covers arbitrary random class-size distributions, so introducing fluctuations in edge count cannot evade it. It also covers signed witnesses whose negative part is supported on complete multipartite graphs (any positive mass elsewhere), by the signed bound of Section 2. This is the promised concrete evaluation of hidden-coloring candidates, not a new lower-bound construction for unrestricted small monotone circuits.

## 4. Recovery of hidden colorings in noisy graphs

Let m=c b with integers c=k-1>=2 and b>=2. A uniformly random balanced hidden coloring partitions the vertices into c classes of b vertices. No edges inside classes; each cross-class edge is present independently with probability 1-q, 0<=q<1. Conditional on the partition this is an ordinary independent-edge model, but its unconditional law is not invariant under all edge-coordinate permutations. Every resulting graph is a negative CLIQUE instance.

For each threshold t define H_t by connecting distinct vertices u,v if they have at least t common nonneighbors in G, excluding u,v themselves. Its edge bits are monotone in missing-edge bits, via AND gates and a cardinality threshold. For every realization, H_t is a legal feature graph of Section 1.

Conditional on the coloring, the common-nonneighbor count is a sum of independent indicators indexed by other vertices w. If u,v lie in the same class its mean is
 mu_in=(b-2)+(m-b)q^2.
If they lie in different classes its mean is
 mu_out=2(b-1)q+(m-2b)q^2.
The gap is
 Delta_b=b(1-q)^2-2(1-q).
A uniform bound for either variance is V=m q^2+2b q. For Delta_b>=8, choose integer t nearest to (mu_in+mu_out)/2. Every erroneous pair is then a deviation from its mean by >=Delta_b/4. Bernstein's inequality and union bound give
 Pr[H_t does not recover the coloring exactly as disjoint cliques]
 <= 2 m^2 exp(-Delta_b^2/(32(V+Delta_b))).
The displayed constant is conservative. Indeed Bernstein's bound at deviation a=Delta_b/4 is 2 exp(-a^2/(2(V+a/3))), no larger than the stated expression. Recovery implies all components are the actual independent color classes, hence F_t=0.

In the important low-noise regime q<=1/2 and m q^2<=b, V<=2b and Delta_b>=b/8 for b>=16. Thus if b/log m->infinity, recovery holds with probability 1-o(1). In particular the hidden-coloring version of the BM local parameter q=1-R^(-2/(alpha-1))=O(log R/alpha), with c~alpha, b=R/c, and alpha>>log^2 R, satisfies m q^2<=b eventually (taking the local vertex count m=R); the round-6 and round-7 choices also have b/log R->infinity. This does not rule out their use as LOCAL hard cores in larger compositions. It rules out trying to use these recovered-color negative distributions DIRECTLY as the global B witness; for a disjoint-block composition one must count all the features or analyze the full graph, not substitute the local vertex count for the global one.

For constant q<1 the simpler sufficient condition b^2/(m log m)->infinity implies recovery (and allows arbitrary fixed q bounded away from 1). Equivalently c=o(sqrt(m/log m)). For a global CLIQUE threshold polylog(m), this condition holds by a wide margin. This gives a uniform obstruction to the dense hidden-coloring model even when its weight profile has been matched to another positive distribution.

## 5. Unknown noise intensity and mixtures

A single separator may be chosen without knowing the actual noise parameter of each sample. Suppose q in [0,q_max] for a fixed q_max<1, possibly randomly chosen or correlated with the hidden balanced partition (conditional edge independence still required). Let d0=1-q_max>0 and D=b d0^2/2. For large b, Delta_b>=D. Build the feature family of thresholds t that are positive integer multiples of h=max(1,floor(D/4)), together with threshold 1 if needed, up to m. The family has l=O(m/(b d0^2)+1)=O(c/d0^2+1) members. For every q, some grid threshold lies in [mu_out+Delta_b/4, mu_in-Delta_b/4], since the interval has length Delta_b/2 and the grid step is <=Delta_b/4 for large b. Thus the same concentration argument, conditional on q and partition, gives a uniformly successful feature whenever b^2 d0^4/(m log m)->infinity. The target separator is AND over all grid features, with common rank potential bounded by l(m-1).

For q_max a fixed constant below one and c=polylog(m), we obtain a polynomial-size partial separator with fractional negative mass O(m c), which rejects the entire noisy hidden-color mixture with probability 1-o(1) while accepting EVERY CLIQUE-positive graph. Hence for ANY positive distribution P,
 alpha+beta >= Omega(1/(m c)).
This is still asymptotically larger than polyloglog(n)/n. No assumption of a known partition or a fixed observed noise parameter is used. We have not covered the high-noise regime q_max->1 without the stated concentration/rank conditions, unbalanced tiny classes, or correlated cross-edge deletions designed to defeat common-neighbor clustering.

Optional deterministic strengthening: if an arbitrary colored graph has a gap of factor >=2 between the maximum common-nonneighbor count for vertices of different classes (plus one) and the minimum same-class count, a dyadic threshold family with O(log m) members (include threshold 1 and all powers of 2 up to m) contains a recovering threshold. This follows by choosing the least power of 2 strictly greater than the cross-class maximum; it is <=2(max+1). The common rank separator then uses O(log(m log m)) NOTs and Lambda_s<=O(m log m). This works with arbitrary class sizes and correlated deletions satisfying the deterministic gap.

## 6. Status and next experiment

The new theorem excludes hidden-coloring models that can be recovered by these monotone-in-the-complement features, even under arbitrary dense positive distributions and certain signed mixtures. It identifies a concrete unexcluded regime: graphs whose hidden partition is not recoverable by cheap equivalence features, e.g. very noisy/highly correlated cross-edge models or small hidden classes. The one-edge perturbation construction shows that low drift and even optimal coordinate/junta discrepancy do not suffice. Need a positive construction with full polynomial monotone indistinguishability; none established. Do not claim that all hidden partitions are excluded or that the partial separator computes CLIQUE in general. Do not confuse local and global parameter sizes.

Latest literature query in this round found Kardeş ECCC TR26-354 (https://eccc.weizmann.ac.il/report/2026/354/) and the same Andrades arXiv record (https://arxiv.org/abs/2611.41792), with no verified new stronger theorem. Błasiok-Meierhöfer CCC 2025 remains the cited monotone core bound (https://doi.org/10.4230/LIPIcs.CCC.2025.4). Classical random-color negative graphs are part of the Razborov/Alon-Boppana literature, not novel. Priority of the shared-rank separator application is not exhaustively established. No new asymptotic negation lower bound, no Lean claim, no task C work. The round-7 refined budget is still our strongest proved CLIQUE result.

## Auditor revision (2026-12-14, second AI audit, run 224)
Scope: Sections 1 to 5 completely (every step rederived); Section 6 is a status paragraph, not audited. No original text changed. No GAP and no ERROR found. The note depends on the nested-cut theorem and the alternating decomposition (rounds 1, 2; rows 26c-34c, 26c-34f), the fractional dual (round 3; row 26c-34g) and the graphic-rank identity (round 4; row 26c-34m), all audited earlier. Notes:
1. Section 1: r is monotone in x with range [0, l(m-1)]; on the fibre r = a, R_j(u,v) = [r^{j,+uv} >= a]; with A_i = [r >= i] and B_i = A_{i+1} OR (A_i AND H_i), sum_{i=0}^{L} B_i - sum_{i=1}^{L} A_i = F. Verified exhaustively on all graphs with 5 vertices for two pairs of feature graphs (all A_i, H_a, B_i monotone). No gap.
2. MINOR (Sections 1, 2): F_j also uses the input [C_j >= k], which is not one of 'positive edge bits and both polarities of R_j'. This is harmless: it is monotone in x of polynomial size, and the fibre construction accepts any such sub-circuit as an input.
3. Section 2: F_j >= CLIQUE on all graphs, F_j = 0 when H_j recovers a proper colouring with at most k-1 classes, 1 - delta <= (L+1) alpha + L beta, and the signed bound (weak duality plus F - CLIQUE = indicator of the uncovered negative class). No gap.
4. Section 3: the added edge is uniform, discrepancy of a b-junta at most b/n, F_1(N) = 0, F_1(P) = 1, beta = 0, alpha >= 1/m. Verified exactly for m = 5 (k = 3, 4) and m = 6 (k = 3) with the uniform law on partitions. The signed remark is correct: no complete multipartite graph lies in the class {CLIQUE = 0, F_1 = 1}. No gap.
5. Section 4: mu_in, mu_out, Delta_b, the variance bound V, the nearest-integer threshold (errors deviate by at least Delta_b/2 - 1/2 >= Delta_b/4 once Delta_b >= 2) and the constant in Bernstein's bound are correct. MINOR: in the low-noise regime the explicit bound is Pr[failure] <= 2 m^2 exp(-b/6144); 'Delta_b >= b/8 for b >= 16' is true (in fact Delta_b >= b/4 - 1), while the hypothesis Delta_b >= 8 of the previous paragraph needs b >= 36. The statement is asymptotic: the stated bound exceeds 1 for all sizes that can be simulated, and in simulation exact recovery at m = 120 with q = 0.2 or 0.3 mostly fails (it succeeds at c = 2, b = 100, q = 0.1). The sentence on 'the hidden-coloring version of the BM local parameter' is a remark about a different negative distribution than the G(R,p) of rounds 5 and 6; nothing rests on it.
6. Section 5: MINOR: 'for large b' can be read as b d0 >= 4 and b d0^2 >= 4; then Delta_b >= D and a positive multiple of h, at most m, lies in [mu_out + Delta_b/4, mu_in - Delta_b/4] (checked on a grid). The dyadic strengthening is correct (least power of two above the cross-class maximum is at most 2(max+1)).

Tests: audits/scripts/audit_hidden_color_dimcount3_pass1.py (part A). Details: audits/AUDIT_CLIQUE_HIDDEN_COLOR_SHARED_RANK_CHATGPT.md. Verdict: second AI audit: no gap found. Not PROVEN: AI audit only.
