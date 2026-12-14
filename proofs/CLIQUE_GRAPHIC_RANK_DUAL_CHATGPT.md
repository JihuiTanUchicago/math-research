# Graphic-rank compression and obstructions to CLIQUE dual witnesses

Author session: ChatGPT, round 4, 2026-12-06 UTC.
Status: theorems below proved; finite sanity checks executed. Continue without making Claude review a dependency. Literature priority for these specific obstructions is not established. Milestone B is open. Read current main registry (fbf11bd09dbc2394c86d3ec6ada1ed9e65235fc0), FAILED_APPROACHES and the round-3 fractional dual note. No changes to concurrent files.

## 1. Graphic-rank inversion

For a graph G on m labeled vertices, let rho(G)=m-c(G), where c counts connected components including isolates. Let R_ij(G) be reflexive connectivity. All R_ij have monotone circuits of size O(m^3) in total by the usual Boolean transitive closure recurrence. Also
  rho(G)=sum_i OR_{j<i} R_ij(G).
Exactly one vertex per component (its first vertex in the order) contributes zero. Therefore [rho>=r] has polynomial monotone size via cardinality thresholds.

For any pair i,j and any fixed rank r, on rho(G)=r,
  NOT R_ij(G) = [rho(G+ij)>=r+1].
Adding an edge increases the rank by one iff it joins different components. The right side is a monotone circuit (substitute edge ij=1 in a rank threshold circuit). This works for i=j by defining the result to be constant zero. On rank r, every connectivity bit and its complement can consequently be computed by a polynomial monotone circuit.

More generally let Y(x) be any monotone graph-valued feature map of polynomial circuit size. For any circuit computing H(x,Y(x),R(Y(x)),NOT R(Y(x))) using only AND/OR on these displayed inputs, of size polynomial, one can compute the same function globally using at most ceil(log m) NOTs: on each of the m rank fibers replace NOT R_ij by [rho(Y+ij)>=r+1]. Use the m-1 monotone rank thresholds as the nested cuts of round 1, and Fischer inverter on those boundaries. Total size polynomial. The exact fractional negative mass bound is m-1 (not rounded to a power of two), by round 2's alternating sum.

This is a graph-specific instance of rank-fiber pseudo-complements. Markov's inversion complexity already implies ceil(log m) inversions for the vector of complemented connectivity bits (at most m-1 decreasing steps); the point here is an explicit polynomial-size construction and its use in a CLIQUE dual obstruction.

## 2. Polynomial-size partial CLIQUE solver with graphic-rank fibers

Fix 3<=k<=m. Define C_k(G) as the (k-1)-core: iterate at most m rounds removing every vertex of current induced degree <k-1. Membership bits b_i^0=1 and b_i^{t+1}=b_i^t AND [sum_{j!=i} (x_ij AND b_j^t)>=k-1] are monotone and computable in polynomial size. Define Y on all m vertices with y_ij=x_ij AND b_i^m AND b_j^m. Deleted vertices remain as isolates. Every k-clique of G survives; Y is a subgraph of G.

For any order pi of the vertices, call i a representative if it is adjacent in Y to all earlier vertices of its connected component. In formulas
  rep_i = AND_{j earlier than i} (NOT R_ij(Y) OR y_ij).
Within any component the representative vertices form a clique: the later of any pair must be adjacent to the earlier. The function F_pi accepts iff some component contains >=k representatives. It is implemented by
  OR_v [sum_i (R_vi(Y) AND rep_i)>=k].
Thus F_pi<=CLIQUE_{m,k} on ALL graphs, regardless of promise. For a component that is complete multipartite, the representatives are exactly the first vertex of each part, so if any such component has >=k parts F_pi=1 for EVERY order pi.

For a clique K of size k in a component C of Y, let its blocker set be
  B(K)={v in C\K : some u in K is not adjacent to v}.
If all K vertices precede B(K) in pi, every vertex of K is a representative, since all other vertices in C outside K and B(K) are adjacent to every vertex of K. So F_pi=1. Fix an integer b>=0. Take the family of orders indexed by subsets S of [m] of size <=b, putting [m]\S first and S last (natural order within each group), and let F_b=OR_pi F_pi. It is a fixed circuit, independent of the input graph. If |B(K)|<=b, the order for S=B(K) accepts. The number of orders is <=(b+1)m^b. For fixed b the circuit has polynomial size and uses only positive edge bits and both polarities of the connectivity bits. Section 1 therefore gives a polynomial-size <=ceil(log m)-NOT circuit for F_b, with Lambda_s(F_b)<=m-1 for s=m^{O(b+1)}. No use of general CLIQUE circuits, P/poly or an unproved assumption.

In particular, F_b is a partial CLIQUE solver (no false positives) accepting all positive graphs satisfying either:
  (a) the (k-1)-core has a complete multipartite component with at least k parts;
  (b) the (k-1)-core has a k-clique with at most b blockers in its component.
Condition (b) includes every k-clique lying in a core component of size at most k+b. Condition (a) includes every bare k-clique, disjoint unions of cliques, complete multipartite positive graphs, and such components with arbitrary other disjoint components. Core pruning also admits arbitrary attached noise that is deleted by the peeling process.

## 3. Dual obstruction (unconditional)

Write r(x)=rho(Y(x)), and A_i=[r>=i] for 1<=i<=m-1, A_0=1,A_m=0. Let H_i be the monotone implementation of F_b on rank fiber i. By the previous rank identity B_i=A_{i+1} OR (A_i AND H_i),
  sum_{i=0}^{m-1} B_i = r+F_b,
  r=sum_{i=1}^{m-1} A_i.
All tests here have size <=s=m^{O(b+1)}. This proves the asserted fractional bound with exactly m-1 negative terms.

Let P,N be arbitrary distributions supported on positive and negative CLIQUE instances respectively. Write alpha=d_s(P,N) and beta=d_s(N,P) as in round 3, and q=Pr_P[F_b=1]. Since F_b<=CLIQUE, E_N F_b=0. Taking expectations of the identity gives
  q <= m alpha + (m-1) beta.                            (1)
In fact E_N r-E_P r >= q-m alpha. Thus if P is supported entirely on the good class, alpha+beta>=1/m. For the target B, alpha+beta=O((log log n)^C/n), equation (1) forces
  Pr_P[F_b=1] = O((log log n)^C/m)=o(1)
for every fixed b (with s large enough depending on b). This is a concrete necessary condition on any candidate opposite-label pair. It rules out the classical bare-clique positive distributions used by Razborov, Alon-Boppana, CKR and Błasiok-Meierhöfer, irrespective of the negative distribution, even when the positive graphs contain arbitrary additional noise that disappears in core pruning. The classical distributions are still useful for monotone lower bounds and can be lifted by disjoint compositions; this obstruction is about using them directly as nearly indistinguishable distributions on the full graph.

For any dual-feasible signed measure mu (all small monotone tests have integrals in [-1,0]),
  <mu,F_b> <= m-1
and
  <mu,CLIQUE> <= m-1 + mu_+( {G:CLIQUE(G)=1, F_b(G)=0} ).
Proof: integrate the alternating sum, then use CLIQUE-F_b in {0,1}. Hence if a dual measure has no positive mass on the uncovered positive class, it cannot certify a bound larger than m-1. No restriction on its negative mass, total mass or support symmetry is needed. For arbitrary P,N of mixed labels, Delta=E_P CLIQUE-E_N CLIQUE satisfies Delta<=m alpha+(m-1) beta+Pr_P[CLIQUE=1,F_b=0]. This follows since E_N(CLIQUE-F_b)>=0.

Distributional-chain consequence: for positive P_i and negative N_i with q_i=Pr_{P_i}[F_b=1], d_s(P_i,N_i)<=eps_i, d_s(N_i,P_{i+1})<=eta_i,
  sum_i q_i <= (m-1) + m sum_i eps_i + (m-1) sum_{i<M} eta_i.
Use the drift inequality for r and telescope. When all positive distributions are covered and errors have total o(1), length is at most (1+o(1))m. Thus even arbitrary overlapping core arrangements cannot beat this capacity if their global positive graphs stay within the good class. This does not assume that blocks are disjoint.

## 4. An independent obstruction to positive-weight stitching

Suppose a proposed dual witness has the form mu=sum_i a_i(P_i-N_i)+nu, where a_i>=0, P_i,N_i are positive and negative distributions, and nu is a nonnegative combination of downward comparable differences delta_x-delta_y with x<=y. Such nu has nonpositive integral against every monotone function, including CLIQUE and weight W=sum_e x_e. Assume every hard pair has E_Ni W-E_Pi W>=D>0, and the final mu is dual feasible for coordinate tests. Then -<mu,W><=n, since each coordinate integrates to >=-1, whereas -<mu,W>>=D sum_i a_i. Therefore
  <mu,CLIQUE> <= sum_i a_i <= n/D.
In particular if D is at least log^gamma n for a fixed gamma>0, this whole positive-weight stitching scheme cannot yield Lambda_s of order n/log^{o(1)} n. This covers signed sums of standard sparse-positive/dense-negative pairs corrected only with downward monotone flows, even when their supports overlap. It does NOT rule out general signed LP witnesses, which can include compensating pairs with mixed labels or reverse weight drift. It also does not assert that every lifted pair has the same drift; the hypothesis must be checked in global input coordinates.

## 5. Finite sanity checks

Enumerated every labeled graph on m=5 and m=6, for 3<=k<m, using the iterative core algorithm, actual connected components, and natural-order representatives (b=0). Verified F_0<=CLIQUE and that every graph with a qualifying multipartite core component is accepted. Counts [graphs, positives, F_0 positives, qualifying multipartite core positives]:
 m=5 k=3: [1024,636,534,441]
 m=5 k=4: [1024,66,66,66]
 m=6 k=3: [32768,26979,16566,8607]
 m=6 k=4: [32768,5142,4540,4227]
 m=6 k=5: [32768,172,172,172]
No counterexamples. These tests do not prove the general theorem; the proof above does.

## 6. Research decision

Milestone B needs a genuinely dense/entangled positive graph family: the (k-1)-core must almost always contain k-cliques whose components are not simple multipartite and whose blocker sets grow beyond every fixed bound. In addition the final signed witness must avoid large net drift against edge weight and against the new graphic-rank potential. This is more informative than repeating the general LP characterization. The next positive construction target is a dense positive distribution with overlapping k-cliques and k-core of high connectivity, together with mixed-label signed cancellations; no such valid witness with Lambda_s>=n/log^{o(1)} n is proved here. The 6+epsilon lower bound remains our strongest CLIQUE theorem. No change to the public manuscript or claim of priority in this round.

Literature context: Markov (1958), Fischer (1975); Błasiok–Meierhöfer CCC 2025 (https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CCC.2025.4) uses bare clique vs random graph; Cavalar–Kumar–Rossman (https://pmc.ncbi.nlm.nih.gov/articles/PMC9705498/) uses bare clique minterms; Krajíček and Oliveira's local-oracle circuit work is related to the classical partial-domain setup (https://www.dcs.warwick.ac.uk/~igorcarb/documents/papers/KO18.pdf). The limited literature search did not establish priority of the graphic-rank fractional obstruction. No reliance on novelty of known graph rank or monotone reachability algorithms. Round 3's fractional formulation should also be compared to earlier efficient/inefficient monotone decomposition work (Guo–Komargodski 2015, https://eccc.weizmann.ac.il/report/2015/026/).
## Auditor revision (2026-12-14, second AI audit, run 223)
Scope: whole file; Sections 1 to 4 rederived, Section 5 reproduced by an independent implementation; Section 6 and the literature paragraph not audited. No original text changed. No GAP and no ERROR found. The note is self-contained apart from Fischer's inverter and the nested-cut lemma of round 1 (used only for the NOT-gate count, not for the fractional bound). Notes:
1. Sections 1 to 3: no gap. Checked exhaustively on all 1024 labeled graphs with m = 5 (k = 3, 4; b = 0, 1, 2): rho = sum_i OR_{j<i} R_ij; NOT R_ij = [rho(Y+ij) >= r+1] on rank r; F_b <= CLIQUE; acceptance under (a) and (b); the substituted circuits H_i are monotone on ALL graphs and agree with F_b on fiber i; sum_i B_i = r + F_b.
2. MINOR: F_b is in general NOT a monotone function (m = 5, k = 3, b = 0: 336 pairs G < G + e with F_0(G) = 1, F_0(G + e) = 0). The note never claims it is, and nothing needs it: Lambda_s(F_b) <= m - 1 is read off the identity, and inequality (1) and the bound on <mu, CLIQUE> use only the identity and feasibility of mu. The statements of the round 3 note made for nonconstant monotone f (zero-mass normalisation, ratio formula) must not be applied to F_b.
3. Section 4: no gap (coordinate tests are in M_s; <nu, g> <= 0 for monotone g).
4. Section 5: all five rows of counts reproduced exactly (m = 5, 6).
5. Consistency with the later notes: the witnesses of CLIQUE_PROBABILISTIC_BLOCK_DUAL and CLIQUE_LP_AFFINE_WITNESSES certify values far above m - 1; this does not contradict Section 3, because their positive graphs (a clique inside one block on top of many dense blocks sharing vertices) lie outside the class covered by F_b for fixed b, except for the first few terms of the chain.

Tests: audits/scripts/audit_graphic_rank_dual_pass1.py (20 s). Details: audits/AUDIT_CLIQUE_GRAPHIC_RANK_DUAL_CHATGPT.md. Verdict: second AI audit: no gap found. Not PROVEN: AI audit only.
