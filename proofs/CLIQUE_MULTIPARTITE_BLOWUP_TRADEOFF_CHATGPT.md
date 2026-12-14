# Multipartite blow-up hosts and a stronger size-negation tradeoff for HALF-CLIQUE

Author session: ChatGPT, round 10, 2026-12-06 UTC.
Status: theorem proved below. This is a quantitative improvement in a middle range of negation budgets, not the near-Fischer milestone B. Reuse R256/R257 OR transfer, previous affine-host counting and Błasiok–Meierhöfer CCC 2025 Corollary 5. Current registry blob fbf11bd09dbc2394c86d3ec6ada1ed9e65235fc0, affine host note a3fbf3aaa90fedc8093c520e937c236963e0c8af, previous hidden-color note 391adaa3accd83f7dbfbf14015ba6912d08caf2e. Continue without waiting for Claude. No numerical theorem ID assigned to avoid concurrency conflicts.

## 1. Main theorem

Let n=binom(w,2) be the number of edge variables of HALF-CLIQUE on w vertices. For every fixed 1/4<tau<1/2, t=floor(tau log_2 n) (or t=tau log_2 n+O(1)), and every fixed eps>0, all sufficiently large w satisfy
  L_t(HALF-CLIQUE) >= 2^{n^{beta(tau)-eps}},
  beta(tau)=min(tau/2,(1-tau)/4).
Equivalently, a bound 2^{n^{beta(tau)-o(1)}} holds. For tau=1/3 this gives 2^{n^{1/6-o(1)}}. The previous simple complete-block construction at R=Theta(sqrt(w)) supplies 2^{n^{1/8-o(1)}} at these budgets; the new exponent is strictly larger for every fixed tau in the stated open interval. This compares to our previous explicit construction, not to every possible published lower-bound method. The proof also works for 0<tau<1/4, but the simple vertex-disjoint block bound is then at least as good. Near log n, the round-7 refined budget remains the stronger applicable result. No assertion that B has been solved.

## 2. Affine hosts on GROUPS rather than vertices

Let m=floor(w/2). Choose an absolute constant A large enough, and a prime q in [A 2^{t/2},2A 2^{t/2}] by Bertrand's postulate, with rounding harmless. Since tau<1/2, q^2=o(m). Let b=floor(m/q^2), so b->infinity. Start with the q^2 points of the prime affine plane F_q^2 as groups; each group contains b distinct original graph vertices. Unused vertices are isolated.

Independently retain each nonvertical affine line with a small absolute probability theta>0. A retained line contains q groups. Its block host is the complete q-partite graph on those groups, each of size b. The blocks may share b original vertices, but their EDGE sets are disjoint: two distinct affine lines share at most one group, and no block contains an edge within a group. This avoids the complete-block restriction that original blocks share at most one vertex.

Put k=floor(q/2). With probability 1-o(1) every k-clique of the UNION OF GROUP-LINES graph (on q^2 group vertices) is contained in a retained line, and at least theta q^2/2 lines are retained. This is precisely the earlier affine-host proof, with R=q, group vertex count M=q^2, and k=floor(q/2), rather than R polylog M. Verify all asymptotic conditions:
- Stevens–de Zeeuw Corollary 14, arXiv:1609.06284v4, applies because k=Theta(q)=o(q^{7/6}). Its dichotomy gives a line with >=c0 k points or >=c1 k^{8/7} determined lines.
- Rich-line crossing cliques are excluded by the binomial estimate in the affine-host note: at most M^3 ordered line/external-point choices; each has probability <=2^{-Omega(q)} of having >=ceil(c0 k) neighbors on the line. Their product is o(1).
- For a non-rich k-set, order points and call a point free if it lies on no line determined by two previous points. With j free points the candidate count is <=binom(k,j) M^j (k^2 q)^{k-j}; determined lines are >=max(binom(j,2),c1 k^{8/7}). As in the existing proof, writing lambda=log_2(1/theta), use j log M <= (lambda/2) binom(j,2)+O_theta(log^2 M). The exponent is then <=-Omega_theta(k^{8/7})+O_theta(log^2 M+k log(kq)). This tends to minus infinity faster than log k since k=Theta(q), M=q^2.
- Chernoff bounds the retained line count, so a fixed good host exists with N>=theta q^2/2. Take A large enough that N>=2^t.

No new finite-field incidence inequality is assumed, and there is no need to deterministically compute the host. The extension of the previous counting proof to this polynomial block size is valid because k remains within the characteristic condition of the cited incidence theorem.

Now replace each group vertex by its b independent original vertices, and each group edge by all edges between the two groups. Any k-clique in the blown-up union uses k distinct groups, and projects to a k-clique in the group graph. It is therefore contained in a retained multipartite block. Thus under restriction of nonhost edges to 0,
 CLIQUE(m,k) = OR_N of independent copies of h,
where h is k-clique in a fixed complete q-partite host with b vertices per part and all cross edges variable. The copies have disjoint edge-variable sets, though the vertex sets need not be disjoint. The established OR transfer gives
 L_t(CLIQUE(m,k)) >= L_mon(h)-t.

## 3. Color-coding transfer to multipartite monotone hardness

Here is a general lemma. Let a fixed host have L groups of b vertices each, r=Lb, with no edges within a group. Let h0 be its k0-clique function for 2<=k0<=L. Write S=L_mon(h0). Then
 L_mon(CLIQUE(r,k0)) <= J(S+1),
where J<=ceil(e^{k0}(k0 ln r+1))+1, hence log_2 J=O(k0+log(k0 ln r+2)).

Proof. Choose a uniformly random balanced partition of the r labeled vertices into L groups of b vertices. Each fixed k0-set is colorful (its vertices land in distinct groups) with probability
 (L)_{k0} b^{k0}/(r)_{k0}
 >= (L)_{k0}/L^{k0}
 >= k0!/k0^{k0} >= e^{-k0}.
The middle inequality follows by comparing each factor (1-i/L) with (1-i/k0). The last follows from the elementary factorial lower bound. By independent sampling and union bound over at most r^{k0} k0-sets, a fixed list of at most J partitions covers every k0-set. For each partition use a permuted copy of the S-gate monotone solver h0, ignoring edges within groups. OR the answers. Every true k0-clique is colorful in at least one partition, and every accepted colorful clique is a true clique. Total gate count <=J S+J-1. QED. This is standard color-coding logic (Alon–Yuster–Zwick); the use here is as a quantitative MONOTONE lower-bound transfer, allowing exponentially many copies because the known lower bound is exponential in k0 log r.

Apply the lemma inside the q-partite block h from Section 2. For any 2<=k0<=k, reserve k-k0 groups and choose one vertex in each as universal padding, fixing their mutual edges and their edges to all remaining active groups to 1, and isolating all other vertices of the reserved groups. Leave the edges between the L=q-k+k0 active groups variable. On this restriction h=h0, with r=(q-k+k0)b. This is exact: a k0-clique in active groups combines with all padding vertices, and any k-clique uses at most k-k0 padding vertices, hence contains an active k0-clique. Isolated vertices cannot affect the target since k>=2. In particular L_mon(h)>=S.

Let r0=(q-k)b=Theta(m/q). Fix 0<delta<1/4 and choose
 k0=floor(min(k, r0^{1/2-delta}/(log_2 r0)^2)).
This is >=2 eventually, and r>=r0 implies k0<=r^{1/2-delta}/(log_2 r)^2 for sufficiently large r (the RHS is eventually increasing). Błasiok–Meierhöfer CCC 2025 Corollary 5 therefore gives
 L_mon(CLIQUE(r,k0)) >= r^{Omega_delta(k0)}.
Subtract log J=O(k0+log(k0 ln r+2)) from the logarithmic lower bound. Since delta is fixed and r->infinity, the color-coding overhead is negligible:
 log_2 L_mon(h) >= Omega_delta(k0 log_2 r).
This uses the existing exact monotone clique lower bound rather than redoing the approximation method on multipartite graphs.

## 4. Parameters and comparison

Since q=Theta(2^{t/2})=Theta(n^{tau/2}), m=Theta(sqrt n),
 r0=Theta(m/q)=Theta(n^{(1-tau)/2}).
Therefore
 k0 = n^{min(tau/2,(1-tau)(1/2-delta)/2)-o(1)}.
Combining Section 3 and OR transfer, the additive t loss in size is negligible; for any desired eps>0, choose fixed delta sufficiently small relative to eps and tau, then absorb log factors to give
 L_t(CLIQUE(m,k)) >= 2^{n^{min(tau/2,(1-tau)/4)-eps}}.
Outer monotone padding into HALF-CLIQUE on w vertices is the same as previous rounds: add m-k universal clique vertices and fill the remaining w-m-(m-k) vertices with isolates. The target is m, so the restriction exactly computes CLIQUE(m,k). Our t and q were defined using final n already, so no rounding issue in the NOT budget. QED.

For comparison:
- Vertex-disjoint blocks have local vertex size Theta(m/2^t), so their standard BM lower exponent in n is 1/4-tau/2 (for tau<1/2).
- Complete affine blocks of size Theta(sqrt m), with Theta(m) copies, give exponent 1/8 throughout the interior range tau<1/2. This follows from the same extended affine counting in Section 2 with no blow-up.
- The new multipartite exponent is tau/2 for tau<=1/3, (1-tau)/4 for tau>=1/3, and strictly exceeds both of those explicit earlier construction exponents throughout 1/4<tau<1/2. At tau=1/3 it is 1/6.
- This is an improvement in size for a FIXED budget, not a better maximum budget in the near-Fischer regime. For tau>=1/2 the large-group blow-up parameter b is no longer available in this form. The earlier strict affine hosts with R smaller than sqrt m already apply near Fischer.

## 5. Why this does not yet solve the overlap problem B

The new blocks overlap on vertices but remain edge-disjoint. An OR transfer or a positive sum of local hard-pair witnesses still cannot reuse input edges beyond its disjoint-variable capacity. For t close to log n, each local block must contain a polylogarithmic number of edge variables to support a known monotone lower bound. No new hard pair with cost B/lambda=polyloglog(n) was constructed.

The actual new ingredient is removing the sqrt(m) core-vertex bottleneck for moderate t by making the host multipartite, combined with a quantitative color-coding reduction instead of assuming a new multipartite monotone lower-bound theorem. A further direction is to exploit a shared edge set with different clique padding choices, so the same local hard instances remain valid under many contexts. To improve B, this must avoid the weight-budget and shared-rank barriers already proved. No such construction verified in this round.

References checked or reused:
- Stevens–de Zeeuw, arXiv:1609.06284v4, Corollary 14, characteristic condition; https://arxiv.org/abs/1609.06284 .
- Błasiok–Meierhöfer, CCC 2025, Corollary 5; https://doi.org/10.4230/LIPIcs.CCC.2025.4 .
- Alon, Yuster, Zwick, Color-coding, JACM 1995 (standard underlying technique; no claim of its novelty).
- Kardeş arXiv:2612.00464v1 and Andrades arXiv:2611.41792v1, checked in this round; no stronger publicly verified version located. Guo–Komargodski 2015's structural decomposition result concerns formulas; previous fractional circuit equivalence should be compared to earlier literature before asserting priority.
- Current searches still identify CKR exp(n^{1/2-o(1)}) as the strongest established explicit general monotone circuit exponent; no external source found that automatically yields B.

No claim that this is the first published middle-budget size tradeoff; the specific improvement over our earlier documented constructions is proved. Novelty relative to announced unpublished results is unknown. No Lean or human verification claimed. No changes to manuscript or concurrent registry, no task C work. Round-7 sharp near-Fischer bound remains the best budget in this project.


## Auditor revision (2026-12-14, second AI audit, run 225)
Scope: Sections 1 to 4 completely (every step rederived); Section 5 and the reference list not audited. No original text changed. No GAP and no ERROR found.
1. The theorem is CONDITIONAL on two external statements not opened by the auditor: Stevens-de Zeeuw Corollary 14, used here for k-sets of F_q^2 with k = floor(q/2) (k of order q, a new range compared with the polylogarithmic hosts of the earlier rounds; the note states the size condition as k = o(q^(7/6))), and Blasiok-Meierhoefer Corollary 5.
2. Section 2: the counting of the affine-host note was redone with R = q, M = q^2, k = floor(q/2); it goes through. MINOR: the rich-line estimate needs theta < c0/2 (expected number theta q of retained lines from an external point to the line, against the threshold c0 k).
3. Section 2: MINOR: the transfer used is the OR-composition statement R258 (N copies of h on disjoint variables), not R257 (whose blocks share at most one vertex); as registered it gives L_mon(h) - floor(log N) for every t <= floor(log N). With N = Theta(2^t) the difference from the displayed 'L_mon(h) - t' is O(1).
4. Section 3 (colour-coding lemma, padding restriction, parameters) and Section 4 (exponents, comparisons): no gap. The probability formula and the restriction were verified exactly on small sizes.

Tests: audits/scripts/audit_multipartite_blowup_pass1.py. Details: audits/AUDIT_CLIQUE_MULTIPARTITE_BLOWUP_TRADEOFF_CHATGPT.md. Verdict: second AI audit: no gap found, conditional as in item 1. Not PROVEN: AI audit only.
