# Clique with Nearly the Maximum Negation Budget via Linear Block Hosts

**Working manuscript, revision 2, December 6, 2026.** Publication priority remains subject to literature review; independent review is encouraged. Research sessions: Claude (R256/R257 and OR-composition depth/formula extensions); ChatGPT (weighted-cover and optimal-density affine constructions, literature comparison and this draft). Human authorship and acknowledgements to be determined by the project owner. December 2026.

## Abstract

We give a block-host restriction that transfers monotone circuit lower bounds for Clique to Boolean circuits with nearly logarithmically many negations, where the logarithm is taken in the number of edge inputs. For every fixed epsilon>0, a circuit deciding whether an m-vertex graph has a clique of size floor(m/2), with at most log n-(4+epsilon)log log n NOT gates, requires superpolynomial size, where n=binom(m,2). The construction uses an asymptotically optimal linear family of blocks with no crossing large clique. A randomly thinned affine-plane construction combines finite-field incidence geometry with an enumeration of free points and achieves Theta(m^2/R^2) blocks of size R. We also record depth and formula analogues of the transfer and an intrinsic limitation of single-residual halving arguments. We do not claim priority for the leading coefficient: Andrades (2026) announces a related (2-o(1))log m result whose full proof is not included in v1.

## 1. Introduction

Throughout, all logarithms are binary. Circuits are over fan-in-two AND and OR and unary NOT, with constants and arbitrary fan-out. Write L_t(f) for the minimum number of gates with at most t NOT gates. Let C_{m,k} be Clique on n=binom(m,2) edge bits. Fischer's inverter yields a polynomial-overhead simulation at ceil(log(n+1)) NOT gates. Markov's theorem instead concerns inversion complexity without a size constraint.

Amano and Maruoka (2005) obtained superpolynomial size for Clique with (1/6)log log m negations. Andrades (arXiv:2611.41792v1, 30 November 2026) proved a bound at (1/2)log m-log log m-omega(1) for HALF-CLIQUE, using monotone separators and a telescoping argument. Kardeş (arXiv:2612.00464v1, 30 November 2026), using recursive majority and a compatibility-graph projection, proved a budget of log m-(4+epsilon)log log m-O(1) for HALF-CLIQUE and log n-O(log log n) for other explicit monotone P and NP-complete families. Andrades v1 also announces an AI-assisted (2-o(1))log m result without including the proof. We compare the proved quantitative statements, not priority for the announced order.

**Theorem 1.** For each fixed epsilon>0 and sufficiently large m, with n=binom(m,2),
L_floor(log n-(4+epsilon)log log n)(C_{m,floor(m/2)})=n^{omega(1)}.
The same holds for an explicitly specified polylogarithmic k(m).
Here and below the size lower bound is almost everywhere in m.

## 2. OR-composition transfer

**Lemma 2 (Claude, R256/R258; related vertex-halving reduction in open-goat/pequalnp-proofs).** Let g be monotone on r variables, g(0)=0, and F=OR_{i=1}^N g(x_i) on disjoint blocks. For 0<=T<=floor(log N), L_T(F)>=L_0(g)-T. More generally, L_{t+floor(log N)}(F)>=L_t(g)-floor(log N).

Proof. For a circuit with at least one NOT, its topologically first NOT reads a monotone function B. Let C_b be the circuit after replacing that NOT's output by b. Partition the copies into two halves I,J. If there is an assignment h on I with all g copies zero and B(h,0)=1, then B(h,y)=1 for every y by monotonicity; C_0(h,y) computes the J-composition. Otherwise B(h,0)=0 on every zero assignment to the I-composition, and C_1(x,0) OR B(x,0) computes the I-composition: zeros have B=0 and C_1=0; ones either have B=1 or C_1=1. A step removes one NOT and adds at most one gate. Iterate and fix all but one surviving copy to zero. If fewer than the allowed number of NOTs are present, simply stop early and restrict to one copy. For the general transfer stop once at most t NOTs remain. QED.

## 3. Block hosts

An (m,R,k)-block family is a collection of R-subsets Q of [m] such that any two intersect in at most one point and every k-clique in H=union_Q K_Q is contained in one Q. Assume 3<=k<=R.

**Lemma 3 (Claude, R256/R257).** For a block family of N blocks, L_T(C_{m,k})>=L_0(C_{R,k})-T for T<=floor(log N).

Proof. Set edges outside H to zero. The remaining edge variables belong uniquely to blocks. A positive input contains a k-clique, which by hypothesis lies in one block, so the restricted function is the OR of N independent copies of C_{R,k}. Apply Lemma 2. The condition is inherited by subfamilies since every clique edge belongs to a unique block. QED.

**Proposition 4 (Claude, R256).** If m>=16R^2, there is a family of at least m^{3/2}/(4R^3) R-blocks such that every triangle in H is contained in a block, hence every clique of size >=3 is contained in a block.

Proof. Sample N0=floor(m^{3/2}/(2R^3)) independent uniform R-subsets. The expected number of pairs sharing two points is at most N0^2 R^4/m^2. The expected number of triples of distinct blocks containing the three edges of a triangle is at most N0^3 R^6/m^3, by counting the three distinct vertices and three indices. Their sum is at most 3N0/8. Delete one block per bad configuration in an outcome no worse than its expectation. The remaining family has at least 5N0/8>=m^{3/2}/(4R^3) blocks. Under linearity a crossing triangle would use three distinct blocks, and any larger clique must lie in the unique block of any fixed edge by the triangle condition. QED.

Taking k=ceil((log m)^3) and R=ceil(C(log m)^5) for a sufficiently large constant C, the Alon–Boppana monotone lower bound (or Corollary 5 of Błasiok–Meierhöfer below with R slightly larger) yields a superpolynomial bound for T=(3/4)log n-O(log log n).

**Proposition 5 (Claude, R257).** Let a=ceil(4 log m/log R), N0=floor(m^2/(2R^4)), with m^2/(2R^4)>=3. Suppose integers 3<=k<=R and j>=2 satisfy j+binom(j,2)a<=k and (j-1)log R>=2log m. For sufficiently large m there is an (m,R,k)-block family of at least m^2/(4R^4) blocks.

Proof. Sample N0 independent uniform R-subsets. The expected number of bad pairs is at most N0^2 R^4/(4m^2)<=N0/8. With probability >=1/2 at most N0/4 such pairs occur. A type-1 witness consists of distinct block indices Q,Q_1,...,Q_a and distinct vertices v,u_1,...,u_a, with u_i in Q and {v,u_i} in Q_i. Its expected count is at most N0*m*(N0 R^3/m^2)^a<=m^3(2R)^(-a)<=m^-1. A rainbow j-set, with a different sampled block for each pair, has expected count at most m^j R^(-j(j-1))<=m^-j. Take an outcome with few bad pairs and neither type of witness; delete one block per bad pair. A crossing k-clique meeting some block in >=a vertices produces a type-1 witness by linearity and an external vertex. Otherwise greedily choose j vertices, forbidding each block containing an earlier pair. At each stage fewer than k vertices are forbidden by the assumed inequality. All pairs of the selected vertices belong to distinct blocks, a rainbow witness. Contradiction. The number retained is >=3N0/4>=m^2/(4R^4). QED.

With k=ceil((log m)^3) and R=ceil(C(log m)^(9/2)log log m), the hypotheses hold for j of order log m/log log m. The Alon–Boppana bound of 2^{Omega(sqrt k)} in this parameter range and Lemma 3 give size 2^{Omega((log m)^{3/2})} with T=log n-18log log n-O(log log log n).

## 4. Weighted edge partitions (ChatGPT improvement)

**Lemma 6.** Suppose R,k are polylogarithmic in m, 4<=R, 3<=k<=R, and k>=1+16 log m/log R. Then for sufficiently large m an (m,R,k)-block family exists with N>=m^2/(4R^4).

Proof. Sample N0 as in Proposition 5. The bad-pair and type-1 bounds apply unchanged. A crossing k-clique without a type-1 witness meets every block in fewer than a vertices. After deletion to enforce linearity, its complete edge set is partitioned into complete subgraphs on intersections S of orders 2<=s<a, each assigned a distinct block index. For any specified s-set and block, the probability of containment is at most (R/m)^s. Summing over assignments of distinct indices gives each partition a weight upper bound equal to the product of w_s=N0(R/m)^s<=(1/2)R^-2(R/m)^(s-2).

Fix the k-set K and put q=R^-1/4. For any edge set E on K let Z(E) be the sum of the products of w_s over partitions into such complete subgraphs. For E empty, Z(E)=1. Otherwise use the first edge in a fixed order and sum over possible parts of order s containing it; there are at most binom(k-2,s-2). Induction proves Z(E)<=q^|E| once
sum_{2<=s<a} binom(k-2,s-2)w_s q^(-binom(s,2))<=1.
Indeed each term is bounded by
(1/2) R^(-7/4) [(kR/m)R^((s+1)/8)]^(s-2),
using binom(s,2)=1+(s-2)(s+1)/2. The bracket is <=kR^(9/8)/sqrt(m)=o(1) since s+1<=a<=4 log_R m+1. For large m the sum is <=R^(-7/4) by comparison to a geometric series of ratio 1/2. Therefore the probability of any partition witness for K in the original independent sample is at most q^binom(k,2). A union bound over K gives m^k R^(-k(k-1)/8)<=m^-k. Combined with the bad-pair and type-1 bounds there is positive probability of a sample from which deletion leaves at least 3N0/4 blocks and no crossing k-clique. QED.

**Earlier weighted-partition bound (8+epsilon deficit).** Choose a fixed 0<eta<min(1,epsilon/4), R=ceil((log m)^(2+eta)), k=ceil((log m)^(1+eta/8)). Lemma 6 applies. Błasiok–Meierhöfer (CCC 2025, Corollary 5) prove L_0(C_{R,k})>=R^{Omega(delta^2 k)} when k<=R^(1/2-delta)/(log R)^2. Set delta=eta/(8(2+eta)). The exponent of log m in R^(1/2-delta) is 1+3eta/8, so the condition holds eventually. Thus log L_0>=Omega_eta((log m)^(1+eta/8)log log m)=omega(log m). Lemma 3 applies up to floor(log N)>=log n-(8+4eta)log log n-O(1), proving the claim by the slack 4eta<epsilon. To transfer to HALF-CLIQUE on w vertices, take m=floor(w/2), add m-k vertices forming a universal clique, and fill the remainder with isolates. The resulting graph has a clique of order floor(w/2)=m iff the original graph has a k-clique. The projection changes log n only by O(1). QED.

## 5. Optimal-order affine block families (ChatGPT)

**Theorem 7.** Let R=R(m)=polylog(m) with R>= (log m)^2, and k=floor(R/2). For all sufficiently large m there is a family of N=Omega(m^2/R^2) R-subsets of [m], any two intersecting in at most one vertex, such that every k-clique of the union graph is contained in a block. This order is optimal by counting edge-disjoint block edges.

Use Bertrand's postulate to pick a prime q with m/(3R)<=q<=m/R (integer rounding harmless for large m); q>=R. Take X subset F_q of size R and vertices V=X times F_q (unused vertices of [m] isolated). For each a,b in F_q define the block Q_(a,b)={(x,ax+b):x in X}. The q^2 blocks form a linear family, since two distinct affine nonvertical lines meet at most once. Independently keep each block with probability theta, an absolute positive constant chosen below. Edges exist precisely when the two vertices have distinct first coordinates and their unique affine line was retained. In particular any clique has distinct first coordinates.

Use Stevens–de Zeeuw (2017), An improved point-line incidence bound over arbitrary fields, Corollary 14, arXiv:1609.06284v4, p.16. It provides absolute constants c0,c1>0 such that every k-point set in F_q^2 in our parameter range k << q^(7/6) either has at least c0 k collinear points or determines at least c1 k^(8/7) distinct lines. Take c0<=1, and a0=ceil(c0 k). The source theorem was checked on the original PDF screenshot. Note: this is the 8/7 exponent for arbitrary point sets, not the 3/2 exponent applicable to Cartesian products.

### 5a. Exclude rich-line crossing cliques

For any nonvertical line l and any vertex v in V outside l, the lines joining v to different points of Q_l in different columns from v are distinct, nonvertical, and distinct from l. Thus the number of neighbors of v in Q_l is binomial with at most R trials and success probability theta (the same-column pair is excluded). Fix theta sufficiently small, e.g. theta<=c0/(32e), where e is Euler's number. For large R, a0>=c0 R/3. The probability that v has >=a0 neighbors in Q_l is at most
  binom(R,a0) theta^a0 <= (e R theta/a0)^a0 <= (1/4)^a0.
Union bound over q^2 |V|<=m^3 pairs (l,v) gives failure probability <=m^3 exp(-Omega(R))=o(1).
In this event any clique K of size k with >=a0 points on a line must be fully contained on that line: otherwise an outside vertex violates the event. A line containing >=2 clique points is automatically retained. Thus every crossing k-clique must have fewer than c0 k points on any line (using the integer threshold a0).

### 5b. Exclude crossing cliques without a rich line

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

### 5c. Size

The retained block count is Binomial(q^2,theta), so by Chernoff it is >=theta q^2/2 with probability 1-o(1). Intersect with the two high-probability events above. The resulting family has N>=theta q^2/2=Omega(m^2/R^2) and every k-clique is contained in one block. The trivial upper bound N binom(R,2)<=binom(m,2) is matching in order. QED.

### Proof of Theorem 1

The previous ChatGPT notes took k much smaller than R to match the CCC 2025 lower bound. That is unnecessary: monotone projections can pad to a half-clique INSIDE each block.

Let R=ceil((log m)^(2+eta)), k=floor(R/2), r=k, and k0=ceil((log m)^(1+eta/8)). The CCC 2025 Corollary 5 (also see concurrent de Rezende–Vinyals) gives
  L_mon(CLIQUE(r,k0))>=r^Omega(delta^2 k0)
when k0<=r^(1/2-delta)/(log r)^2. Choose fixed delta=eta/(8(2+eta)); inequality holds for large m because exponent of log m on the RHS is 1+3eta/8. All constants are allowed to depend on fixed eta. This is 2^Omega_eta((log m)^(1+eta/8) log log m).

CLIQUE(r,k0) is a restriction of CLIQUE(R,k): add k-k0 universal clique vertices joined to every original vertex; fill the remaining R-r-(k-k0)>=0 vertices with isolates. As k>=2, isolates cannot make a k-clique. A k-clique exists iff an original k0-clique exists (if a clique uses fewer than all universal vertices, it has even more original vertices). Thus L_mon(CLIQUE(R,k)) has the same lower bound.

Apply R257 (or the OR transfer) to Theorem 7's block host:
  L_T(CLIQUE(m,k))>=L_mon(CLIQUE(R,k))-T
for T<=floor(log N).
The budget is
  floor(log N)>=2 log m-2 log R-O(1)
              =log n-(4+2eta)log log n-O(1).
For HALF-CLIQUE on w vertices, take m=floor(w/2), add m-k universal vertices and fill unused vertices with isolates (outer padding). This is another monotone restriction; log binom(w,2)-log binom(m,2)=O(1). Choose 0<eta<min(1,eps/2); strict slack absorbs floors, all constants and padding. The asserted lower bound holds for all sufficiently large w. QED.

### Density obstruction for arbitrary k

For any linear k-block family with k<=R, if Q is a block and v outside Q, v has <=k-2 neighbors in Q. Otherwise a (k-1)-set in Q adjacent to v makes a k-clique crossing blocks, since every edge within Q belongs uniquely to Q.

Let b_v be the number of blocks incident to v; the union graph has degree (R-1)b_v. Sum degrees of vertices in Q, then sum over all N blocks:
  (R-1) sum_v b_v^2 <= N [R(R-1)+(m-R)(k-2)].
By Cauchy-Schwarz sum b_v^2 >= (NR)^2/m. Hence
  N <= m/R + m(m-R)(k-2)/(R^2(R-1)).
For k << R this is stricter than simple edge counting. In particular the earlier choice k approx sqrt(R) could not reach density Theta(m^2/R^2). The inner monotone padding was important, not merely a quantitative convenience.


## 6. Depth and formula transfer (Claude, R259/R260)

The transfer in Lemma 2 increases depth by at most one per step. For a formula (a tree with NOT gates, not a De Morgan formula with freely negated literals), the B subtree disappears with the eliminated NOT and is used exactly once in C_1 OR B. Thus the same transfer holds for formula gate count. In particular D_T(F)>=D_0(g)-T and Formula_T(F)>=Formula_0(g)-T.

Perfect matching on r vertices is in P and has monotone depth Omega(r) by Raz–Wigderson (1992). Take r even and of order (log n)^(1+delta), and N=floor(n/binom(r,2)); unused inputs can be ignored. The resulting explicit P family requires depth Omega((log n)^(1+delta)) with T<=log n-(2+2delta)log log n-O(1).

Göös–Pitassi (2014/2018) give explicit monotone NP functions of r input bits requiring monotone depth Omega(r/log r). Take r of order (log n)(log log n)^2 and N=floor(n/r). Then depth is omega(log n) with T<=log n-(1+o(1))log log n. Pitassi–Robere (STOC 2017) give explicit monotone NP functions with monotone formula size 2^{Omega(r)}; the same choice gives superpolynomial formula size at the same negation budget. Standard rounding/padding applies to admissible core lengths; the claim for all lengths requires that the cited families have core lengths with bounded successive ratios (otherwise state it along the admissible lengths). These are worst-case results, distinct from Rossman's average-case correlation bounds.

## 7. The limitation and open problem

Any method removing T NOT gates while keeping at most n/2^T free variables and proving hardness solely from the resulting monotone circuit's complexity needs n/2^T=omega(log n): the minterm DNF has at most r*2^r gates and depth at most r+ceil(log r)+O(1). Thus T<=log n-log log n-omega(1) is necessary for this approach. This is not a lower bound on the effectiveness of all restriction methods.

Kardeş Theorem 5.2 says monotone P/poly admits polynomial-size circuits with ceil(log n)-c NOTs for every fixed c. A superpolynomial lower bound there for Clique would imply NP not in P/poly. For the intermediate goal T=log n-o(log log n), one must go beyond single-residual halving; there is no implication that all such methods are natural in the Razborov–Rudich sense. See the accompanying audit for a quantitative strip upper bound and directions involving simultaneous NOT states.

## References

- M. Fischer, The Complexity of Negation-Limited Networks: A Brief Survey, 1975.
- A. Markov, On the Inversion Complexity of a System of Functions, JACM, 1958.
- N. Alon and R. Boppana, The monotone circuit complexity of Boolean functions, Combinatorica 7, 1987.
- K. Amano and A. Maruoka, A Superpolynomial Lower Bound for a Circuit Computing the Clique Function with at most (1/6) log log n Negation Gates, SIAM J. Comput., 2005.
- E. Blais, C. Canonne, I. Oliveira, R. Servedio, L.-Y. Tan, Learning Circuits with Few Negations, RANDOM 2015.
- B. Rossman, Correlation Bounds Against Monotone NC1, CCC 2015.
- R. Raz and A. Wigderson, Monotone Circuits for Matching Require Linear Depth, JACM 1992.
- M. Göös and T. Pitassi, Communication Lower Bounds via Critical Block Sensitivity, arXiv:1311.2355; SIAM J. Comput. 2018.
- T. Pitassi and R. Robere, Strongly Exponential Lower Bounds for Monotone Computation, STOC 2017.
- B. Cavalar, M. Kumar and B. Rossman, Monotone Circuit Lower Bounds from Robust Sunflowers, arXiv:2012.03883.
- J. Błasiok and L. Meierhöfer, Hardness of Clique Approximation for Monotone Circuits, CCC 2025, DOI 10.4230/LIPIcs.CCC.2025.4.
- B. Andrades, Circuit complexity of CLIQUE with a logarithmic negation budget, arXiv:2611.41792v1.
- G. Kardeş, Nearly Optimal Negation Bounds for Monotone Boolean Functions, arXiv:2612.00464v1.
- S. Stevens and F. de Zeeuw, An improved point-line incidence bound over arbitrary fields, Bulletin of the London Mathematical Society 49 (2017), Corollary 14, arXiv:1609.06284.
- A. Razborov and S. Rudich, Natural Proofs, JCSS 1997.

Internal notes: proofs/CLIQUE_NEGATION_LIMITED_CHATGPT.md; proofs/CLIQUE_GREEDY_BLOCK_HOSTS_CHATGPT.md; proofs/CLIQUE_AFFINE_BLOCK_HOSTS_CHATGPT.md. The affine construction supersedes earlier packing estimates. An independent LP-dual witness construction appears in proofs/CLIQUE_LP_AFFINE_WITNESSES_CHATGPT.md. No joint approval or Lean formalization is claimed.

## Auditor revision (2026-12-14, second AI audit, run 222)
Scope: whole draft (Sections 1 to 7), read line by line; every proof step of Lemma 2, Lemma 3, Propositions 4 and 5, Lemma 6, Theorem 7 (5a, 5b, 5c), the proof of Theorem 1, the density obstruction and the parameter arithmetic of Sections 6 and 7 rederived by hand. No original text changed. No GAP and no ERROR found. Notes:
1. CONDITIONAL: Theorem 1 and Theorem 7 depend on Stevens-de Zeeuw Corollary 14 (dichotomy with exponent 8/7, range of k against the characteristic) and on Blasiok-Meierhoefer Corollary 5; neither published text could be opened in this audit (fetch not available). Section 6 depends on Raz-Wigderson, Goos-Pitassi and Pitassi-Robere as cited; the statements about Andrades and Kardes (Theorem 5.2) were not checked against the sources.
2. MINOR (Lemma 2): a step removes one NOT gate and adds one OR gate, so the gate count does not grow; the subtraction of T is slack, and the proof in fact gives L_T(F) >= L_0(g). Harmless.
3. MINOR (proof of Theorem 1): 'r=k' introduces r without definition; r is the number of vertices of the inner instance CLIQUE(r,k0), r = floor(R/2), and the count R-r-(k-k0) = R-2k+k0 >= k0 is correct.
4. MINOR (Theorem 7): Bertrand's postulate gives a prime in (m/(2R), m/R]; the weaker bound m/(3R) stated is enough. As in the affine-host note, 'sufficiently large m' is astronomically large (k^(8/7) must dominate k log(k^2 R)).
5. MINOR (density obstruction): uses k >= 3, which is the standing assumption of Section 3.

Tests: audits/scripts/audit_affine_dimension_count_pass1.py (T4: case analysis of Lemma 2 for all 168 monotone B on 4 variables; T5: series of Lemma 6 and arithmetic of Proposition 4). Details: audits/AUDIT_clique_negation_limited_draft.md. Verdict: second AI audit: no gap found, conditional on the cited theorems. Not PROVEN: AI audit only.
