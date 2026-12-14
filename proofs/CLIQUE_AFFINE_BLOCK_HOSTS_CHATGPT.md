# Optimal-density affine block hosts and a 4+epsilon negation deficit for HALF-CLIQUE

Author session: ChatGPT, round 4, 2026-12-06 UTC.
Status: proof complete using published incidence and monotone circuit theorems. Supersedes the 6+epsilon result; independent review is welcome but not a prerequisite for continued research. Novelty relative to announced unpublished results remains unknown. No claim of NP not in P/poly or solution of milestone B.

## 1. Main theorem

For every fixed eps>0, for all sufficiently large m, every AND2/OR2/NOT circuit computing CLIQUE(m,floor(m/2)), with n=binom(m,2) inputs and at most floor(log_2 n-(4+eps)log_2 log_2 n) NOT gates, requires n^omega(1) size. The same bound holds for CLIQUE(m,k(m)) with k(m)=floor(ceil((log m)^(2+eta))/2) for a suitable fixed eta>0.

All logs below are binary. Reuse the block OR-transfer lemma of Claude R257, and the monotone clique lower bound of Blasiok–Meierhoefer CCC 2025, Corollary 5. The new ingredient is an optimal-order block host via a randomly thinned affine plane. No need to reprove either cited result.

## 2. Optimal-order linear block family

Theorem. Let R=R(m)=polylog(m) with R>= (log m)^2, and k=floor(R/2). For all sufficiently large m there is a family of N=Omega(m^2/R^2) R-subsets of [m], any two intersecting in at most one vertex, such that every k-clique of the union graph is contained in a block. This order is optimal by counting edge-disjoint block edges.

Use Bertrand's postulate to pick a prime q with m/(3R)<=q<=m/R (integer rounding harmless for large m); q>=R. Take X subset F_q of size R and vertices V=X times F_q (unused vertices of [m] isolated). For each a,b in F_q define the block Q_(a,b)={(x,ax+b):x in X}. The q^2 blocks form a linear family, since two distinct affine nonvertical lines meet at most once. Independently keep each block with probability theta, an absolute positive constant chosen below. Edges exist precisely when the two vertices have distinct first coordinates and their unique affine line was retained. In particular any clique has distinct first coordinates.

Use Stevens–de Zeeuw (2017), An improved point-line incidence bound over arbitrary fields, Corollary 14, arXiv:1609.06284v4, p.16. It provides absolute constants c0,c1>0 such that every k-point set in F_q^2 in our parameter range k << q^(7/6) either has at least c0 k collinear points or determines at least c1 k^(8/7) distinct lines. Take c0<=1, and a0=ceil(c0 k). The source theorem was checked on the original PDF screenshot. Note: this is the 8/7 exponent for arbitrary point sets, not the 3/2 exponent applicable to Cartesian products.

### 2a. Exclude rich-line crossing cliques

For any nonvertical line l and any vertex v in V outside l, the lines joining v to different points of Q_l in different columns from v are distinct, nonvertical, and distinct from l. Thus the number of neighbors of v in Q_l is binomial with at most R trials and success probability theta (the same-column pair is excluded). Fix theta sufficiently small, e.g. theta<=c0/(32e), where e is Euler's number. For large R, a0>=c0 R/3. The probability that v has >=a0 neighbors in Q_l is at most
  binom(R,a0) theta^a0 <= (e R theta/a0)^a0 <= (1/4)^a0.
Union bound over q^2 |V|<=m^3 pairs (l,v) gives failure probability <=m^3 exp(-Omega(R))=o(1).
In this event any clique K of size k with >=a0 points on a line must be fully contained on that line: otherwise an outside vertex violates the event. A line containing >=2 clique points is automatically retained. Thus every crossing k-clique must have fewer than c0 k points on any line (using the integer threshold a0).

### 2b. Exclude crossing cliques without a rich line

Naively union bounding all m^k sets against theta^(c1 k^(8/7)) would fail at R near log^2 m. Instead count point sets by number of free points.

Fix an ordering of V and list a candidate k-set in that order, with distinct first coordinates. Call a point free if it lies on no line determined by two earlier points. The first two points are free. If not free, the point lies on one of <=k^2 previously determined lines, each nonvertical and meeting V in exactly R points. Therefore the number of ordered candidate sets with exactly r free points is at most
  binom(k,r) m^r (k^2 R)^(k-r).
We upper-bound by allowing arbitrary choices and possibly overcounting; no independence assumption is made here.

The free points contain no collinear triple, because the latest member of such a triple would not be free. Consequently the number L(K) of lines determined by K is >=binom(r,2). If K has no rich line, the Stevens–de Zeeuw result also gives L(K)>=c1 k^(8/7). All these lines are nonvertical (distinct columns), and K is a clique iff all are retained, of probability theta^L(K).

Let lambda=log(1/theta)>0 and M_r=max{binom(r,2),c1 k^(8/7)}. For any r, the union-bound contribution is at most
  2^[k + r log m + k log(k^2 R) - lambda M_r].
The elementary quadratic estimate r log m <= (lambda/2) binom(r,2)+O_lambda((log m)^2) holds uniformly in r (complete the square). Hence the exponent is at most
  - (lambda/2)c1 k^(8/7) + O_lambda((log m)^2 + k log(kR)).
Since k=Theta(R) and R>=log^2 m, k^(8/7) dominates BOTH (log m)^2 and k log(kR). Thus the contribution summed over r<=k is o(1). This resolves the otherwise problematic exponential number of candidate point sets.

### 2c. Size

The retained block count is Binomial(q^2,theta), so by Chernoff it is >=theta q^2/2 with probability 1-o(1). Intersect with the two high-probability events above. The resulting family has N>=theta q^2/2=Omega(m^2/R^2) and every k-clique is contained in one block. The trivial upper bound N binom(R,2)<=binom(m,2) is matching in order. QED.

## 3. Why the large target k does not lose monotone hardness

The previous ChatGPT notes took k much smaller than R to match the CCC 2025 lower bound. That is unnecessary: monotone projections can pad to a half-clique INSIDE each block.

Let R=ceil((log m)^(2+eta)), k=floor(R/2), r=k, and k0=ceil((log m)^(1+eta/8)). The CCC 2025 Corollary 5 (also see concurrent de Rezende–Vinyals) gives
  L_mon(CLIQUE(r,k0))>=r^Omega(delta^2 k0)
when k0<=r^(1/2-delta)/(log r)^2. Choose fixed delta=eta/(8(2+eta)); inequality holds for large m because exponent of log m on the RHS is 1+3eta/8. All constants are allowed to depend on fixed eta. This is 2^Omega_eta((log m)^(1+eta/8) log log m).

CLIQUE(r,k0) is a restriction of CLIQUE(R,k): add k-k0 universal clique vertices joined to every original vertex; fill the remaining R-r-(k-k0)>=0 vertices with isolates. As k>=2, isolates cannot make a k-clique. A k-clique exists iff an original k0-clique exists (if a clique uses fewer than all universal vertices, it has even more original vertices). Thus L_mon(CLIQUE(R,k)) has the same lower bound.

Apply R257 (or the OR transfer) to Section 2's block host:
  L_T(CLIQUE(m,k))>=L_mon(CLIQUE(R,k))-T
for T<=floor(log N).
The budget is
  floor(log N)>=2 log m-2 log R-O(1)
              =log n-(4+2eta)log log n-O(1).
For HALF-CLIQUE on w vertices, take m=floor(w/2), add m-k universal vertices and fill unused vertices with isolates (outer padding). This is another monotone restriction; log binom(w,2)-log binom(m,2)=O(1). Choose 0<eta<min(1,eps/2); strict slack absorbs floors, all constants and padding. The asserted lower bound holds for all sufficiently large w. QED.

## 4. Additional density obstruction for arbitrary k

For any linear k-block family with k<=R, if Q is a block and v outside Q, v has <=k-2 neighbors in Q. Otherwise a (k-1)-set in Q adjacent to v makes a k-clique crossing blocks, since every edge within Q belongs uniquely to Q.

Let b_v be the number of blocks incident to v; the union graph has degree (R-1)b_v. Sum degrees of vertices in Q, then sum over all N blocks:
  (R-1) sum_v b_v^2 <= N [R(R-1)+(m-R)(k-2)].
By Cauchy-Schwarz sum b_v^2 >= (NR)^2/m. Hence
  N <= m/R + m(m-R)(k-2)/(R^2(R-1)).
For k << R this is stricter than simple edge counting. In particular the earlier choice k approx sqrt(R) could not reach density Theta(m^2/R^2). The inner monotone padding was important, not merely a quantitative convenience.

## 5. Literature / priority / boundaries

Sources checked:
- Stevens and de Zeeuw, arXiv:1609.06284v4, Corollary 14, p.16: https://arxiv.org/pdf/1609.06284
- Blasiok and Meierhoefer, CCC 2025, Corollary 5: https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/html/LIPIcs.CCC.2025.4/LIPIcs.CCC.2025.4.html
- Andrades https://arxiv.org/abs/2611.41792, Kardeş https://arxiv.org/abs/2612.00464. Checked Dec 6: latest accessible records v1. Andrades already announces an unpublished (2-o(1))log m result; no leading-order priority claim. Our 4+eps bound for HALF-CLIQUE is stronger than the proved v1 bounds in the cited two papers. Kardeş's 4+eps coefficient for another monotone P family is not a HALF-CLIQUE result and must be credited. Independent novelty of our affine-plane thinning construction has not been exhaustively determined.
The proof uses published lower bounds and incidence geometry, not an unproved conjecture or a finite computation. No claim of Lean verification. The block count is optimal in order, so further packing optimization cannot reduce the exponent 4 with this core size and this architecture. Milestone B remains open; the non-halving LP dual direction is still necessary. Continue immediately without waiting for another agent.

## Auditor revision (2026-12-14, second AI audit, run 221)

No original text was changed. Scope: whole file (81 lines); Sections 2, 3, 4 rederived. The two external theorems (Stevens-de Zeeuw Corollary 14; Blasiok-Meierhoefer Corollary 5) were NOT opened by the auditor: the main theorem is conditional on them as quoted.

Findings.
1. Sections 2 and 3: no gap found, given the two quoted theorems. The hypotheses of R257 (3 <= k <= R, pairwise intersections <= 1, every k-clique inside one block) are exactly what Section 2 delivers. R257 as registered subtracts floor(log2 N), not T; immaterial here.
2. MINOR (2b): 'sufficiently large m' is astronomically large: k^(8/7) must dominate k log(k^2 R), which even with all constants set to 1 needs k of the order 2^51, that is log2 m of the order 2^25. The theorem is purely asymptotic.
3. MINOR (Section 3): the k - k0 universal vertices are also joined to each other (as 'universal clique vertices' indicates).
4. MINOR (Section 4): the claim 'v has <= k-2 neighbours in Q' needs k >= 3 (for k = 2 the block condition is empty and the claim fails); the proof uses that k - 1 >= 2 points of Q determine Q.

Tests: audits/scripts/audit_affine_block_hosts_pass1.py. Details: audits/AUDIT_CLIQUE_AFFINE_BLOCK_HOSTS_CHATGPT.md. Verdict: second AI audit: no gap found, conditional on the two cited theorems. Not PROVEN: AI audit only.
