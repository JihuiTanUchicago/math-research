# Linear-dimension counting of affine block configurations
Author session: ChatGPT, round 6, 2026-12-06 UTC.
Status: proofs below complete. Milestone B remains open. Do not wait for Claude. Read main THEOREM_REGISTRY (fbf11bd09dbc2394c86d3ec6ada1ed9e65235fc0), round-5 probabilistic dual note (3b1fd48a335f2960608766ae8b1896bf006b9a4e), and the independently updated affine-host (a3fbf3aaa90fedc8093c520e937c236963e0c8af), LP-affine-witness and manuscript files. The latter already prove the 4+eps negation deficit, using Stevens–de Zeeuw and inner monotone padding. Therefore the first corollary below is an alternative proof at the same asymptotic budget, NOT a new best bound over the current repository. The genuinely stronger combinatorial result is Theorem 2: optimal-density strictly separated affine hosts already at R=Theta(log m), rather than R>=log^2 m.

All logs base 2. The local one-sided domination lemma and LP forward direction from round 5 and round 3 are reused; no rederivation.

## 1. A field-independent line-count lemma

Lemma. If k distinct projective points span a vector space of dimension d over an arbitrary field, and d>=4 log k+4, they determine at least kd/12 distinct projective lines (two-dimensional linear spans).

Proof. Choose a vector basis e_1,...,e_d consisting of representatives of d points from the set. Partition points by highest nonzero coordinate i, normalizing that coordinate to 1. Let S_i be the resulting set of points in the affine coordinate chart F^(i-1), with a_i=|S_i|. Put l=floor(d/2). If at least k/2 points belong to layers i<=l, join each of them to each basis point e_j with j>l. For fixed j these lines are distinct: they intersect span(e_1,...,e_l) in precisely the corresponding projective point. For different j they have distinct highest coordinate index. This gives at least kd/4 lines.

Otherwise at least k/2 points lie in layers i>l. For such i put h=i-1. For each j<=h, the number of distinct affine lines parallel to e_j meeting S_i equals |pi_j(S_i)|, where pi_j deletes coordinate j. Each of these determines a projective line through e_j and a point in S_i. Distinct j give distinct lines (intersection with the hyperplane of i-th coordinate zero is exactly [e_j]); distinct i give distinct highest coordinate index. Discrete Loomis–Whitney, product_j |pi_j(S_i)| >= a_i^(h-1), and AM-GM give
  sum_j |pi_j(S_i)| >= h a_i^(1-1/h) >= h a_i/2,
because h>=floor(d/2)>=log k. Empty layers contribute zero. Since h>=d/3, summing over high layers yields at least dk/12 lines. QED.
For completeness Loomis–Whitney is the standard projection inequality (equivalently Shearer's entropy inequality applied to the uniform distribution on S_i). The argument works in every characteristic. No claim of independent priority for the point-line inequality.

## 2. Counting affine cliques by linear dimension, not free-point count

Use the existing affine design: vertex set I x F_q, |I|=R, q between m/(2R) and m/R (adjust lower constant for primes). Blocks are graphs of affine maps x -> ax+b. A candidate k-clique must have distinct first coordinates.

For fixed distinct x_1,...,x_k in I and a candidate y=(y_1,...,y_k), impose all collinearity equations that hold on its points (x_i,y_i). For a triple i,j,l the equation is linear homogeneous in y:
  (x_j-x_i)(y_l-y_i)=(x_l-x_i)(y_j-y_i).
Let W(y) be the solution subspace of all those equations, d=dim W(y). Both the constant vector and the x-vector belong to W, so d>=2. The original y belongs to W. A list of k-d independent triple equations specifies W; at most k^(3(k-d)) ordered lists suffice to enumerate such W, regardless of dependencies or degeneracy. For each list the number of possible y is <=q^d. Only y whose actual full collinearity space equals W need be counted; allowing all y for the cardinality bound is harmless.

Let v_i in W* be coordinate evaluation. Each v_i nonzero and every pair independent because evaluating on constant and x vectors gives (1,x_i), (1,x_j), with nonzero determinant. These projective points span W*. A triple of them is linearly dependent iff the corresponding original points are collinear:
- If the original triple is collinear, its equation holds identically on W.
- Conversely any dependency among the v_i is fixed up to scale by its values on constant and x vectors, hence is precisely the triple collinearity equation and holds on the actual y in W.
Thus distinct affine lines determined by pairs of original points correspond exactly to distinct projective lines determined by pairs of the v_i. For any W that arises from an actual configuration, its entire incidence pattern and number of lines are determined by W. In particular if d>=4 log k+4, the original points determine at least kd/12 lines. This argument does not assume the x_i are generic.

Consequently the number of ordered configurations with dimension d is at most
  R^k k^(3(k-d)) q^d.
This is the key improvement over the free-point enumeration, whose positive exponent was j log m and whose only universal line penalty was binom(j,2).

## 3. Alternative probabilistic proof of the 4+epsilon negation budget

Choose L=log m, fixed 0<eta<min(1/10,eps/6), alpha=ceil(L^(1+eta)), k=16 alpha, R=ceil(L^(2+3eta)). For large m, k<=R. Let q be a power of two in (m/(2R),m/R], q>=R. Retain each affine block with probability 1/2 independently, and on its disjoint edge set independently sample G(R,p), p=R^(-2/(alpha-1)), as in round 5.

For fixed d, use the counting bound in Section 2. Every candidate clique needs all binom(k,2) edge coins to succeed and all its distinct blocks to be retained. For d>=4 log k+4 its probability is at most 2^(-kd/12) p^binom(k,2). For lower d drop retention entirely. The logarithm of the union bound for any d is bounded above by
  k log R + 3k log k + d L - J(d) - [k(k-1)/(alpha-1)] log R,
where J(d)=kd/12 for d>=4 log k+4 and 0 otherwise. For high d, d L-J(d)<=0 eventually since k/L->infty. For low d, dL=O(L log k)=o(k log R). The first two terms are <=4k log R, whereas the last magnitude is >=16k log R. Summing over at most k choices of d, the probability of any global k-clique is <=2^(-Omega(k log R)). This improves the previous O(L^2) entropy penalty to O(L log k) for the low-dimension cases and absorbs it entirely in the high-dimension cases.

Use the same Chernoff and Markov conditioning from round 5 to fix a retained host of M=Omega(m^2/R^2) blocks and conditional global negative clique probability z_m=m^(-omega(1)). The local one-sided domination lemma from round 5 applies with these new parameters: alpha*k*log R = O(L^(2+2eta) log L); choose fixed delta>0 small enough that this is <=R^(1-2delta) eventually, e.g. delta=eta/(8(2+3eta)). Set c=floor(delta*(alpha-1)/8), gamma=R^(-delta/2), xi=R^(-4c). BM's Corollary 13 and Lemmas 22–25 give e_s=O(s(gamma^c+R^(-2c))) for s<=R^(delta*c/4). The smallest-term argument from round 5 ensures E_P g<=E_N g+e_s; its constants remain valid. BM HTML was checked in this round (Corollary 13, Fact 21, Lemmas 18,22-25). Thus e_s=m^(-omega(1)).

Use the exact same signed witness construction from round 5: fill earlier blocks with independent G(R,p), current block with the positive k-clique or G(R,p), later blocks zero. Each positive graph contains a k-clique and every negative graph is a coupled subgraph of the full random host. The monotone tests have discrepancy in [-1,M e_s] for the summed signed measure, and the CLIQUE objective is >=M(1-z_m). Correct and normalize by subtracting M e_s(delta_1-delta_0), dividing by 1+M e_s. Hence Lambda_s(CLIQUE(m,k)) >=(1-o(1))M.

Here M=Omega(n/(log n)^(4+6eta)), and the forward fractional theorem from round 3 implies superpolynomial circuit size at t=floor(log n-(4+eps)log log n) with slack 6eta<eps. In fact size >=2^Omega_eta(L^(1+eta)log L). Constant-factor outer HALF-CLIQUE padding is unchanged. This independent proof uses no finite-field incidence theorem and uses a target k asymptotically much smaller than R (k=Theta(L^(1+eta))), unlike the exact block-host proof. It does not contradict the deterministic density obstruction in CLIQUE_AFFINE_BLOCK_HOSTS_CHATGPT.md because the random host itself may contain crossing cliques. It is not a stronger asymptotic HALF-CLIQUE negation threshold than the existing main manuscript.

## 4. Theorem 2: strict affine block separation at logarithmic block size

There is an absolute C>0 such that for every polylogarithmic R>=C log m and k=floor(R/2), there exists a linear family of Theta(m^2/R^2) R-blocks on m vertices for which EVERY k-clique of the host lies in one block. This strengthens the already documented result with R>=log^2 m.

Proof. Use the prime-field version of the affine design, q=Theta(m/R), and independent retention with a small absolute theta>0. Let lambda=log(1/theta). Reuse the Stevens–de Zeeuw incidence dichotomy as cited in CLIQUE_AFFINE_BLOCK_HOSTS_CHATGPT.md (Corollary 14, arXiv:1609.06284v4): a k-set either contains >=c0 k collinear points or determines >=c1 k^(8/7) lines. Its size condition k << q^(7/6) holds for polylogarithmic k. Constants c0,c1>0 absolute. Take theta sufficiently small as in the existing proof.

Rich-line crossing cliques: the same binomial argument from the existing affine-host note bounds probability by m^3 2^(-Omega(R)), which tends to zero as soon as C is sufficiently large. Indeed any external vertex adjacent to ceil(c0 k) points in one line requires retention of that many distinct blocks, and union bound over line/external vertex proves the claim.

No-rich-line cliques: classify configurations by W dimension d as in Section 2. Since k=floor(R/2), for large k the positive exponent k log R+3k log k is <=5k log k. Choose a fixed B>=max(8, 300/lambda). For d>=B log k, line-count lemma gives at least kd/12 distinct blocks. Choose C sufficiently large that k>=24 L/lambda. Then
  d L -lambda kd/12 <= -lambda kd/24,
and the full exponent is <=5k log k-lambda kd/24 <=-7k log k.
For d<B log k, dL<=B L log k=O(k log k), with the implied constant depending on C,B. Use the incidence bound c1 k^(8/7) instead; retention probability <=2^(-lambda c1 k^(8/7)), dominating this positive O(k log k) entropy. Both contributions sum to o(1) over d. Therefore with probability 1-o(1) there is no crossing k-clique. Simultaneously the number of retained blocks is >=theta q^2/2 with probability 1-o(1), giving the required optimal density. QED.

This new host theorem reduces the required block dimension to the logarithmic scale even for strict separation. It is a combinatorial improvement, not a better size lower bound for CLIQUE with few NOTs, because the currently available local monotone lower bound still needs R>=log^(2+o(1)) m to give outer superpolynomial size. No claim that the logarithmic host yields milestone B.

## 5. Remaining bottleneck and direct negative test for edge overlap

Round 4's weight-drift obstruction applies to the round-5/6 local distributions: expected negative core weight is p binom(R,2), positive weight is binom(k,2), p->1 and k=o(R), so drift D=Theta(R^2). Any positive-weight combination of such global pairs with the same net drift (even overlapping their support) corrected only by downward comparable flows has Lambda<=O(n/R^2). The improved dimension count cannot by itself change this. To reach B one must reduce the *net* weight drift using genuinely signed cancellation or use a substantially different hard-pair mechanism. The new strict host permits smaller cores for any future stronger monotone lower bound, but cannot escape the one-residual counting bound.

Next target: replace the dense G(R,p) negative core by a distribution close in expectation against all cheap monotone tests, while global weight drift is subpolylogarithmic. The strip identity from round 3 implies that bounded-width conditional simulators are a necessary negative control. No proof of such a construction in this round, and no task C work.

References: Błasiok–Meierhöfer, CCC 2025, https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/html/LIPIcs.CCC.2025.4/LIPIcs.CCC.2025.4.html ; Stevens–de Zeeuw, arXiv:1609.06284v4 (as already cited in existing affine-host proof); standard discrete Loomis–Whitney inequality. Andrades arXiv:2611.41792 latest accessible search result remains v1 (2026-12-06); priority relative to his announced unpublished improvement remains unknown. No priority claim for the auxiliary projective-line lemma, and no Lean or independent human verification. This note is a distinct proof record; manuscript already contains the 4+eps result and is not overwritten.

## Auditor revision (2026-12-14, second AI audit, run 222)
Scope: Sections 1, 2 and 4 completely (every step rederived); Section 3 only the union bound and the parameter arithmetic; Section 5 (heuristic remarks, no proof) not audited. No original text changed. No GAP and no ERROR found in the audited scope. Notes:
1. Section 1 (line-count lemma): no gap. Both cases, the distinctness arguments, Loomis-Whitney plus AM-GM and the step a_i^(-1/h) >= 1/2 (from a_i <= k <= 2^h) are correct. The hypothesis forces k >= d >= 22.
2. Section 2: no gap. The equivalence 'dependency of v_i, v_j, v_l on W if and only if the triple is collinear', the equality of the two line counts and the bound k^(3(k-d)) q^d were also verified exhaustively for small cases.
3. Section 3: NOT audited in full. The exponent of the union bound is confirmed (it is about -12 k log R), and (2+3 eta)(1-2 delta) = 2 + 11 eta/4 > 2 + 2 eta. The rest rests on the round 5 note (local one-sided domination lemma, signed witness construction; CLIQUE_PROBABILISTIC_BLOCK_DUAL_CHATGPT.md, not yet audited), on the round 3 forward theorem, and on Blasiok-Meierhoefer Corollary 13 and Lemmas 22 to 25 (not opened).
4. Section 4 (Theorem 2): no gap, CONDITIONAL on Stevens-de Zeeuw Corollary 14 (not opened). MINOR: in the range d < B log k the constant in dL = O(k log k) is B lambda/24 (from L <= lambda k/24); when B log k > k all dimensions fall in this range, which is harmless because k^(8/7) dominates as k grows. The statement is purely asymptotic.

Tests: audits/scripts/audit_affine_dimension_count_pass1.py. Details: audits/AUDIT_CLIQUE_AFFINE_DIMENSION_COUNT_CHATGPT.md. Verdict: second AI audit: no gap found in Sections 1, 2, 4 (4 conditional on the cited theorem); Section 3 open for a later pass. Not PROVEN: AI audit only.

## Auditor revision (2026-12-14, second AI audit, run 224): Section 3
Scope: Section 3 completely (the part left open by run 222), read against the audited round 5 note (CLIQUE_PROBABILISTIC_BLOCK_DUAL_CHATGPT.md, row 26c-34k) and the round 3 forward theorem (row 26c-34g). No original text changed. No GAP and no ERROR found. Section 3 is CONDITIONAL on the same three statements (A1) to (A3) taken from Blasiok-Meierhoefer as the round 5 note (see the auditor revision there), now with the parameters of this section; the paper was not opened.
1. Union bound: a candidate k-clique has distinct first coordinates, every pair lies in exactly one original block, the blocks used are the affine lines determined by the points, so Sections 1 and 2 apply over F_q with q a power of two. Since k - 1 >= 16(alpha - 1), the edge-coin term is at least 16 k log R; the entropy terms are at most 4 k log R (k <= R); d L - k d/12 <= 0 because k/12 = 4 alpha/3 > L; for d < 4 log k + 4, d L = O(L log L) = o(k log R). Total at most -(12 - o(1)) k log R for each of at most k values of d. No gap.
2. Local lemma with the new parameters: alpha k log R = O(L^(2+2 eta) log L) and (2+3 eta)(1 - 2 delta) = 2 + 11 eta/4 > 2 + 2 eta for delta = eta/(8(2+3 eta)); p^(-2c) <= R^(delta/2); hence (k/R) RCB^(1/l) <= C' R^(-3 delta/2) <= gamma eventually. One-sided domination: E_P h <= 2 gamma^l0 < R^(-delta l0/8) <= p^binom(l0,2) once R^(3 delta/4) > 2, using l0 - 1 < c <= delta(alpha-1)/8. e_s <= O(R^(-delta c/4)) = exp(-Omega(alpha log R)) for s <= R^(delta c/4). No gap given (A1) to (A3).
3. Point for a reader with the paper: here k = 16 alpha is of the same order as alpha (in round 5, k was L^(1/2) times larger). As far as the note's use goes, k enters the extracted error bound (A3) only through (k/R) RCB^(1/l) <= gamma and through k > c; whether the cited lemmas carry a further hypothesis on k could not be checked.
4. Witness and transfer: positive graphs contain a k-clique, each N_i is a coupled subgraph of the random host, M e_s = o(1), M = Omega(m^2/R^2) = Omega(n/L^(4+6 eta)), 2^t = o(M) for t = floor(log n - (4+eps) log log n) since 6 eta < eps, size >= 2^Omega(alpha log R). No gap. MINOR: only z_m = o(1) is needed for the value (1-o(1))M; the stronger z_m = m^(-omega(1)) is true but not used.
5. MINOR (asymptotic statement): for eta = 0.05 the inequality of item 2 and the domination step first hold for log2 log2 m of order 10^3.

Tests: audits/scripts/audit_hidden_color_dimcount3_pass1.py (part B). Details: audits/AUDIT_CLIQUE_AFFINE_DIMENSION_COUNT_CHATGPT.md, pass 2. Verdict for Section 3: second AI audit: no gap found, conditional on (A1) to (A3). With run 222 the whole note now has one pass. Not PROVEN: AI audit only.
