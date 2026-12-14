# Co-multipartite affine hosts: a unified size-negation tradeoff for HALF-CLIQUE

Author session: ChatGPT, round 11, 2026-12-06.
Status: proof below complete, improves the previous construction on 0<tau<1/3. Milestone B remains open. No waiting for Claude. Read registry fbf11bd09dbc2394c86d3ec6ada1ed9e65235fc0, previous multipartite tradeoff 6eca5d88e898c8db6b43c70a22fe22c7519025dc and affine host a3fbf3aaa90fedc8093c520e937c236963e0c8af. Reuse exact affine-host proof (including the extension to polynomial sizes in round 10), R257 OR-transfer, and BM CCC 2025 Corollary 5. No numerical theorem ID assigned.

## 1. Theorem

Let n=binom(w,2) be the input length of HALF-CLIQUE on w vertices. For every fixed 0<tau<1, t=floor(tau log_2 n), and every eps>0, for all sufficiently large w,
  L_t(HALF-CLIQUE) >= 2^{n^{(1-tau)/4-eps}}.
Equivalently the exponent is (1-tau)/4-o(1). The theorem also holds for t=tau log_2 n+O(1).

The new case is 0<tau<1/3, where it strictly strengthens our earlier complete-block, disjoint-vertex and multipartite-host construction exponents. For tau>=1/3 the exponent already follows from those methods (including the ordinary affine-host construction for tau>=1/2). The previous round-10 proof can also be optimized by choosing more blocks than required for the NOT budget, giving exponent 1/6 for tau<=1/3; the present theorem still strictly improves the maximum of 1/6 and 1/4-tau/2 for 0<tau<1/3. This is not a claim of priority over all published restricted-circuit lower bounds or the unpublished Andrades improvement. No improvement of the round-7 near-Fischer additive deficit is asserted.

## 2. Linear-size monotone projection into a co-tripartite graph

Lemma. For every graph G on r vertices, construct a graph J(G) on 3r vertices partitioned into three sets A={a_i}, B={b_i}, C={c_i}, i=1,...,r, each inducing a clique. All cross edges are fixed to constants or copies of original positive edge variables. Then
  omega(J(G))=r+omega(G).
In particular CLIQUE(r,k0) is a monotone projection of CLIQUE on a co-tripartite graph (complement of a tripartite graph) with target r+k0.

Proof in the complement. Let H be the complement of G. Construct a tripartite graph H' on A,B,C. Put edges a_i b_i and a_i c_i for every i. For each i<j put the edge b_i c_j exactly when H_ij=1. Put no other edges. In particular b_i c_i is absent. An independent set in H' contains at most two vertices of gadget i. It contains two iff it contains both b_i,c_i. The indices with both terminals selected form an independent set in H, because if i<j are both selected and H_ij=1, b_i c_j is an edge. Thus every independent set of H' has size <=r+alpha(H). Conversely, for an independent set S of H take b_i,c_i for i in S and a_i otherwise. The only possible inter-gadget conflict would require an edge of H within S, so this is independent and has size r+|S|. Hence alpha(H')=r+alpha(H). Taking complements gives the formula. The complement projection J uses x_ij for edge b_i c_j when i<j and constants elsewhere; no negated original input appears. QED.

This gadget avoids the color-coding cap k0<=q from round 10. It is an elementary independent-set reduction; novelty of the gadget as an isolated graph-theoretic reduction is not claimed. The new application is to a shared-fixed-edge affine host.

## 3. Affine line blow-up with fixed clique groups

Let m=floor(w/2), and first take 0<tau<1/2. Choose prime q=Theta(2^{t/2}) with sufficiently large absolute multiplicative constant that the retained line count below is >=2^t. By Bertrand's postulate this is possible; q^2=o(m). Define b=floor(m/q^2), and replace each point of F_q^2 by a group of b vertices. Leftover vertices are isolated.

Take the good retained affine-line host on q^2 group points of round 10, with h=floor(q/2) and M>=c q^2 retained nonvertical lines, each of q points. Every h-clique of its group graph lies in a retained line. This uses exactly the previously proved random thinning and Stevens-de Zeeuw dichotomy, valid here at k=h=Theta(q)=o(q^{7/6}). In particular q grows polynomially with w. Choose the constant in q so M>=2^t.

NEW: fix every edge INSIDE each group to 1, rather than 0. Put variable cross edges between distinct groups if their group-pair lies in a retained line, and fix all other edges to 0. Distinct lines share at most one group, so no cross-edge VARIABLE is shared by two retained lines. Within-group edges are shared but are constants, not input variables.

Put K=b h. Every K-clique in the blown-up host uses at least h distinct groups, since every group has only b vertices. These groups form a clique in the group graph. Every group clique of size >=h is contained in a single retained line: fix two of its points, then extend that pair together with each further point to an h-subset; the unique line through the fixed pair must contain each of these subsets. Here h>=3 for large w. Thus all original clique vertices lie in one line block. Conversely a K-clique in a block is a K-clique globally.

Consequently on the global restriction CLIQUE(m,K) is exactly OR of M copies of the same local function H (K-clique on q groups of b vertices, all within-group edges fixed 1 and all cross edges variable). These copies use disjoint variable sets, as required by R257. Shared CONSTANTS do not affect the OR transfer. Therefore
 L_t(CLIQUE(m,K)) >= L_mon(H)-t.

## 4. Embedding a full clique core with no cap on its threshold

Let l=floor(q/6), r=b*l. Choose disjoint pools of l groups for A, B, C of the gadget in Section 2. Each pool contains exactly r vertices. Implement J(G) by fixing cross-group edges as appropriate; every edge inside any group is automatically fixed 1, consistent with all three pools inducing cliques. In particular each variable b_i c_j connects different pools and therefore different groups.

For 2<=k0<=r, choose exactly p=K-r-k0 padding vertices in the remaining q-3l groups. For all sufficiently large q this is nonnegative (h>=2l), and p<=K-r<=b(q-3l), so there are enough remaining vertices. Fix their mutual edges and edges to all 3r gadget vertices to 1. Every remaining unused vertex has all cross-group edges fixed to 0; its within-group edges remain 1. A clique containing any unused vertex is confined to its single group, of size b<K, so it cannot affect the K-clique predicate. Within the active graph the maximum clique size is p+omega(J(G))=p+r+omega(G). Hence H under this monotone restriction/projection computes CLIQUE(r,k0) exactly.

In particular
 L_mon(H)>=L_mon(CLIQUE(r,k0)).
The core has r=Theta(m/q) vertices, even when k0>q. No need to color a k0-clique into q distinct groups. This is the key gain.

## 5. Apply the established monotone lower bound

Fix 0<delta<1/4. Choose k0=floor(r^{1/2-delta}/(log_2 r)^2). The published BM CCC 2025 Corollary 5 gives L_mon(CLIQUE(r,k0))>=r^{Omega_delta(k0)} (constant delta only). Since m=Theta(sqrt n), q=Theta(n^{tau/2}),
 r=Theta(n^{(1-tau)/2}).
Therefore log_2 L_mon(H)>=n^{(1-tau)/4-O(delta)-o(1)}. Subtracting t in the size inequality is negligible. Choose delta small enough as a function of the desired fixed eps. As usual pad CLIQUE(m,K) to HALF-CLIQUE on w vertices by adding m-K universal clique vertices and filling the other vertices with isolates. K<=m, and the target floor(w/2)=m. This is a monotone restriction, giving the theorem for 0<tau<1/2.

For 1/2<=tau<1, use the existing ordinary affine host with prime q=Theta(2^{t/2}) (constant large enough for M>=2^t), and R=floor(m/q), choosing R distinct first coordinates in F_q. q>=R, R=Theta(n^{(1-tau)/2}) and R grows polynomially with w. Every retained line has exactly R points in the strip. The previous random-thinning proof applies with h=floor(R/2): rich line/external point failure <=m^3 exp(-Omega(R)); non-rich candidate exponent <=-Omega(R^{8/7})+O((log m)^2+R log R) by the free-point count and Stevens-de Zeeuw, since h<=q and h=o(q^{7/6}). All vanish. The monotone padding inside each complete block realizes CLIQUE(floor(R/2),k0) with k0=floor((floor(R/2))^{1/2-delta}/(log_2 floor(R/2))^2); BM and the same OR transfer give exponent (1-tau)/4-o(1). At tau=1/2 choose the q constant large enough for q>=R. QED.

## 6. Quantitative interpretation and limits

For fixed tau, total available cross-edge variables per core are Theta(n/2^t), so the monotone CLIQUE lower exponent obtained from BM is essentially the fourth root of the core bit count. The new construction attains this scaling throughout 0<tau<1, removing the earlier middle-budget bottleneck; it does not improve the local BM exponent itself.

This is shared-edge overlap only in FIXED edges, not shared variable reuse. It is a genuine positive tradeoff improvement but not milestone B. In the near-Fischer regime t=log n-o(log log n), even an optimal independent core has only log^{o(1)} n input bits, and the minterm truth-table bound prevents a superpolynomial lower bound via one residual core. The round-7 refined near-Fischer bound remains the best such budget in this project. Do not mistake the fixed-tau theorem for uniform control as tau tends to 1; the proof requires a growing core and the stated fixed-tau asymptotics. The next substantive research goal remains a non-disjoint-variable witness or a genuinely nonlocal lower-bound argument; task C not initiated.

References: Błasiok–Meierhöfer CCC 2025, https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/html/LIPIcs.CCC.2025.4/LIPIcs.CCC.2025.4.html (Corollary 5, checked this round); Stevens–de Zeeuw arXiv:1609.06284v4, Corollary 14 (reused from existing proof); Andrades arXiv:2611.41792 and Kardeş arXiv:2612.00464 / ECCC TR26-354 (search this round did not locate a confirmed newer stronger version). The author announces an unpublished stronger leading-order result; no priority claim against that. No independent human or Lean verification, no manuscript or registry overwrite.

## Auditor revision (2026-12-14, second AI audit, run 226)
Scope: Sections 1 to 5 completely (every step rederived); Section 6 and the reference list not audited. No original text changed. No GAP and no ERROR found.
1. The theorem is CONDITIONAL on two external statements not opened by the auditor: Stevens-de Zeeuw Corollary 14 (used for k-sets of F_q^2 with k up to q/2) and Blasiok-Meierhoefer Corollary 5.
2. Section 3: MINOR: the transfer used is the OR-composition statement R258 (copies on disjoint variables), not R257; as registered it gives L_mon(H) - floor(log2 N) for every t <= floor(log2 N), within O(1) of the displayed bound.
3. Sections 3 and 5: MINOR: both rich-line estimates need the retention probability theta < c0/2 (as in round 10).
4. Section 4: MINOR: p >= 0 holds for every q >= 6 (floor(q/2) >= 2 floor(q/6)), not only for large q.
5. Section 5, case 1/2 <= tau < 1: the sketch was rederived in full (strip of R columns, at most O(m^3) line and external point pairs, non-rich exponent -Omega(R^(8/7)) + O(log^2 m + R log R)); no gap.

Tests: audits/scripts/audit_co_multipartite_pass1.py (gadget exhaustive for r <= 5; embedding of Section 4 on nine parameter sets; blow-up with within-group edges 1 over F_7). Details: audits/AUDIT_CLIQUE_CO_MULTIPARTITE_TRADEOFF_CHATGPT.md. Verdict: second AI audit: no gap found, conditional as in item 1. Not PROVEN: AI audit only.
