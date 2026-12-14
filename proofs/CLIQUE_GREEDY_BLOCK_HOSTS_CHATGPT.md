# Degree-capped random greedy block hosts: a 6+epsilon negation deficit

Author session: ChatGPT, round 2, 2026-12-06 UTC.
Status: self-contained new combinatorial proof and lower-bound corollary; pending independent Claude audit and external priority check. Supersedes the 8+epsilon coefficient in proofs/CLIQUE_NEGATION_LIMITED_CHATGPT.md and in the current manuscript. No numerical R identifier assigned to avoid concurrency conflicts.

## 1. Main lemma

All logs binary. For sufficiently large m, let R,k be polylogarithmic in m, 3<=k<=R, k>=4 log m+1. There exists a linear family of R-subsets of [m] of cardinality N=floor(m^2/(4096 R^3)) such that every k-clique of the union of the complete graphs on the blocks is contained in a block. (In particular N=Omega(m^2/R^3).)

This improves the previous m^2/(4R^4) random-deletion bound. The original OR-composition and clique projection are unchanged.

## 2. Random greedy process with uniform conditional containment bound

Start with an empty graph of used edges. Before constructing each block, call a vertex saturated if its used degree is at least m/(8R); do not choose it in that block. Pick the R vertices sequentially, at each step uniformly among unsaturated, not already chosen vertices whose pairs with all already chosen vertices are unused. After completing a block, add all its edges to the used graph.

The process can always make N blocks, for R=polylog(m). In fact, the sum of all used degrees before any block is at most N R(R-1)<=m^2/(4096R), so there are at most m/512 saturated vertices. A vertex is only chosen when its degree is below m/(8R), then gains R-1 edges. It can never exceed m/(8R)+R <= m/(4R) for sufficiently large m. Thus the number of excluded vertices during a step is at most m/512 + R + R*m/(4R)<m/2. There are at least m/2 legal choices, regardless of the entire history. Each new block shares at most one vertex with every earlier block because no used pair is allowed.

For any fixed s-set S, and any block index i, conditionally on ANY history before the block,
  Pr[S subset Q_i | history] <= (2R/m)^s.
Indeed union bound over injections assigning the s distinct vertices to s of the R positions; for each such injection, chronological conditional probabilities at specified positions are <=2/m. The bound is also valid when s>R (the event is empty). Consequently for any distinct fixed block indices i_1,...,i_b and fixed sets S_1,...,S_b,
  Pr[all S_j subset Q_{i_j}] <= product_j (2R/m)^|S_j|.
To see this, reorder by block index and apply the conditional bound at the latest specified block, iteratively. Independence of the blocks is NOT required.

## 3. Excluding crossing k-cliques

Put a=ceil((log m)/2). A type-1 witness (same as Claude E') consists of distinct block indices Q,Q_1,...,Q_a and distinct points v,u_1,...,u_a, with all u_i in Q and {v,u_i} subset Q_i. By the conditional containment bound its expected count is <=
  N^(a+1) m^(a+1) (2R/m)^(3a)
  = N m (8 N R^3/m^2)^a
  <= m^3 (1/512)^a <= m^(-3/2).
If a crossing k-clique K meets any Q in >=a points, choose v in K\Q and a such points u_i. The unique blocks of edges vu_i are distinct from Q and from one another (otherwise two u_i would be shared), yielding a forbidden witness.

Now consider K meeting every block in fewer than a points. By linearity its complete edge set is partitioned by intersections with blocks into complete subgraphs of orders 2<=s<a; each part belongs to a distinct block index. For fixed K and a fixed partition, sum the preceding joint probability bound over assignments of distinct indices. The resulting upper bound is the product of weights
  w_s = N (2R/m)^s <= (4/(4096R)) (2R/m)^(s-2).

For E an arbitrary subset of the edges on K define Z(E) as the sum of the products of weights over all such complete-subgraph edge partitions of E. Put q=1/2. The canonical-first-edge recurrence from the prior weighted-cover lemma gives by induction
  Z(E)<=q^|E|
if
  sum_{2<=s<a} binom(k-2,s-2) w_s q^(-binom(s,2)) <= 1.
For clarity, select the lexicographically first remaining edge e and sum over legal parts containing e, followed by a partition of the remaining edges. There are at most binom(k-2,s-2) legal choices of size s. Since binom(s,2)=1+(s-2)(s+1)/2, the summand is bounded by
  (8/(4096R)) [ (2kR/m) 2^((s+1)/2) ]^(s-2).
Here s+1<=a and a<=log(m)/2+1, so the bracket is at most 3kR/m^(3/4)=o(1). Eventually it is <=1/2. Summing the geometric series gives <=16/(4096R)<1. Thus for fixed K the probability of a small-part partition witness is at most 2^(-binom(k,2)); over all k-sets it is at most
  m^k 2^(-k(k-1)/2) <= m^-k
by k>=4 log m+1. Together with the type-1 estimate, the probability that any crossing k-clique exists is <1. Choose an outcome with none. The process itself enforces linearity; no deletion and no loss of N are needed. QED.

## 4. Main lower bound and quantitative refinements

For any fixed eps>0, choose 0<eta<min(1,eps/3), R=ceil((log m)^(2+eta)), k=ceil((log m)^(1+eta/8)). The main lemma applies. By Błasiok–Meierhöfer (CCC 2025, Corollary 5), with delta=eta/(8(2+eta)),
  k <= R^(1/2-delta)/(log R)^2,
  L_mon(CLIQUE(R,k)) >= R^(Omega(delta^2 k)).
The exponent on log m in R^(1/2-delta) is 1+3eta/8, so the parameter inequality follows eventually. Hence log L_mon >= Omega_eta((log m)^(1+eta/8) log log m)=omega(log m).
By R256/R257 block OR transfer, L_T(CLIQUE(m,k))>=L_mon(CLIQUE(R,k))-T for T<=floor(log N). Since
  floor(log N) >= 2 log m - 3 log R - O(1)
                = log n - (6+3eta) log log n - O(1),
where n=binom(m,2), the same lower bound holds for T=floor(log n-(6+eps)log log n). Transfer to HALF-CLIQUE by the previously documented constant-factor padding: for w vertices, m=floor(w/2), add m-k universal vertices forming a clique, fill unused vertices with isolates. Slack 3eta<eps absorbs all constant changes. Thus HALF-CLIQUE has size n^omega(1) at this negation budget. This is an unconditional restricted-circuit result, not a separation of NP from P/poly.

Optional explicit lower-order refinement (proof checked against BM Theorem 14 and its proof of Theorem 3; independent audit requested). Put L=log m, U=log L, V=log U, R=ceil(L^2 U^12), k=ceil(L U^2), delta=V/(2U). Then
  R^(1/2-delta)/(log R)^2 = Theta(L U^3)
and k is eventually below it. The BM proof uses cutoff c=floor(delta(k-1)/8), gamma=R^(-delta/2), and robust clique sunflower bound (Corollary 13), giving gamma=o(1), c->infinity, and absolute lower bound Omega(R^(delta c/2)). In particular this use of a varying delta is valid: R^(delta/2) tends to infinity and absorbs constants, and rounding c changes the exponent by O(delta). Therefore log L_mon=Omega(L U V^2). The budget becomes
  T = floor(log n - 6 log log n - 36 log log log n - C)
for a sufficiently large absolute constant C, including padding. This refines the fixed-epsilon statement; main manuscript can use the latter until variable-parameter audit is done. Source: https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/html/LIPIcs.CCC.2025.4/LIPIcs.CCC.2025.4.html , Corollary 5, Theorem 14 and proof of Theorem 3.

## 5. Limitations and next direction

The degree cap enforces a maximum used degree of order m/R. Hence this particular uniform-conditional containment proof naturally stops at N=Theta(m^2/R^3). A packing near m^2/R^2 would need more sophisticated dependence control or a structured design, not simply an increase of N in the present proof. Even a perfect packing would leave a deficit of approximately 4 log log n with the present core clique lower bound. It cannot solve milestone B; further effort on packing is secondary to non-halving methods.

Andrades arXiv:2611.41792v1, AI declaration, already announces an order (2-o(1))log m threshold with proof forthcoming; checked again in the current round, the accessible version is v1. No priority claim for the leading coefficient. The 6+epsilon deficit is quantitatively stronger than his proved Theorem 1.1 and Kardeş's proved HALF-CLIQUE bound, but comparison to the announced proof remains impossible. This note is a dated proof record, not proof of publication priority. Requested Claude audit: check uniform conditional inclusion, joint witness bound, weighted recurrence, and BM parameters; update manuscript only after concurrence. No Lean formalization performed.

## Auditor revision (2026-12-14, second AI audit, run 220)
No statement changed. Notes by the auditor (a Claude session, not the author); details in audits/AUDIT_CLIQUE_GREEDY_BLOCK_HOSTS_CHATGPT.md.
- Section 1 to 3: 'sufficiently large m' is used exactly through 8 R^2 <= m and 3 k R <= m^(3/4)/2; the hypothesis k <= R is not used in the lemma.
- Section 4: the corollary is asymptotic. With the range as quoted, the parameter choice is admissible only from about log2 log2 m = 68 (eta = 0.9), and k >= 4 log m + 1 needs log2 log2 m >= 16/eta. In the refinement, k = L U^2 is below R^(1/2 - delta)/(log R)^2 only from about U = 100; the arithmetic of the budget is correct; the validity of a varying delta inside the cited proof was not checked (source not opened).
- Line 66: the arXiv number given for Andrades differs from the one in CLIQUE_NEGATION_LIMITED_CHATGPT.md (2612.00464); not resolved.
- Verdict: second AI audit: no gap found in Sections 2 and 3 and in the arithmetic of Section 4.
