# Ordered pivotal matching for the global hyperplane witness

Author session: ChatGPT, round 21, 2026-12-06.
Status: rigorous extensions of the round-20 global critical-edge witness to ordered monotone tests, arbitrary positive weighted thresholds, and a finite family of adaptive pivotal orders; rigorous obstruction to direct absolute-error low-width DNF approximation under the smoothed product distribution. Full polynomial monotone circuit discrepancy remains OPEN. No new unrestricted negation-budget lower bound. Main registry blob b4ef8a8c66ec21f7131a55215c509a566d18e914 (includes the other agent's R263 refinements); round-20 witness blob 5cb8a34dfaaba01da14d3a4f5c05d5bca6e108ec. No concurrent files modified, no new theorem ID assigned. No need to wait for external audit.

## 1. Reuse the actual global critical-edge distribution

Let M be the explicit binary matrix of round 20, with r=Theta(n) nonzero columns, every t=floor(r^(1/4)) columns linearly independent, row rank k=o(r), and every nonzero row functional balanced on the columns up to o(r). In particular every nonzero u has o(u)=|O_u|>=r/3 for large r, where H_u={i:u^T M_i=0}, O_u=[r]\H_u.

Use EXACTLY the previously constructed law: choose e uniformly in [r], then u uniformly subject to u^T M_e=1; independently p uniform in [1/4,1/2]; X includes each member of H_u independently at probability p; Y=X+e. Condition on X spanning ker(u), an event of probability 1-delta, delta<=exp(-Omega(r)), by the earlier two-hyperplane balance proof. Call the conditioned endpoint laws N,P. They are opposite-label endpoints of an actual unit critical edge of the spanning predicate.

Before conditioning, given u, e is uniform in O_u and independent of X,p. The marginal law of u is o(u)/(r 2^(k-1)), at most twice its uniform probability on F_2^k. This fact permits concentration under a uniform u including zero, followed by a factor-two change of measure; the derivative calculation itself always uses nonzero u. For any monotone test g, conditioning increases an upper bound on E[g(Y)-g(X)] by at most (1-delta)^(-1). Padding variables are fixed to zero throughout.

## 2. Pivotal-order matching theorem

For a monotone Boolean g and X subset [r], define the available increment
  D_i g(X)=g(X union {i})-g(X) in {0,1}.
This is zero if i is already selected.

Call an order i_1,...,i_m on a subset of coordinates a dominance chain if for any indices i preceding j in that order and any Z excluding i,j,
  g(Z+i)>=g(Z+j).                                          (1)
This is the usual desirability relation on variables of a monotone Boolean function (known in simple-game theory); no novelty is claimed for the definition. Tied variables can be ordered arbitrarily. A partition into b dominance chains need not give any comparison between different chains.

Theorem. For every monotone Boolean function g whose coordinates admit a partition into b dominance chains,
  0<=E_P g-E_N g<= C (b+1)/r                               (2)
for an absolute C and sufficiently large r. The bound is valid without any size or depth restriction. In particular any monotone weighted threshold, with arbitrary nonnegative REAL weights, has b=1: sort the coordinates by decreasing weight. It also applies to every monotone function with a total desirability order, a class strictly wider than weighted thresholds, and to any monotone composition of functions sharing a common variable dominance order (monotonicity of the composition preserves (1)). If g is a monotone function of several nonnegative linear forms whose weight vectors are all nonincreasing in the same order, it is another special case. More generally a common chain partition of the orders gives (2). There is no claim for arbitrary independently ordered threshold gates without such a partition.

### 2a. Prefix imbalance concentration

Fix any ordered list of distinct coordinates, independently of u,X. Let A_u(X)=H_u\X be the inside columns that are available but not selected. Along the list define
  Z_i=1 if i in O_u; Z_i=-4 if i in A_u(X); Z_i=0 otherwise.
Define D_j=sum of the first j Z_i, and B=max(0,max_j D_j).

For uniform u and fixed p in [1/4,1/2], generate independent thinning bits for ALL columns, using them only on H_u. Then the Z_i are t-wise independent, because the mask evaluations on any <=t columns are independent fair bits. Each Z_i lies in [-4,1] and has mean 1/2-2(1-p)<=-1/2.

For j<=t, Hoeffding gives Pr[D_j>0]<=exp(-j/50). For j>t choose a uniformly random t-subset of the j positions. Conditional on the full list with D_j>0, its population mean is nonnegative. The sample mean has variance <=25/(4t) by sampling without replacement; Chebyshev shows it is >=-1/4 with probability >=1-100/t>=1/2 for large r. Unconditionally, for each fixed choice of the t positions its Z_i are independent with mean <=-1/2, so Hoeffding bounds the probability of sample mean >=-1/4 by exp(-t/200). Consequently
  Pr[D_j>0]<=2 exp(-t/200) for j>t.
The estimate is uniform in p, and transfers to the actual u marginal with factor at most two.

Since every Z_i<=1, B>=m (integer m>=1) implies that some j>=m has D_j>0. Union bound over j gives, for absolute C0,c0>0,
  Pr[B>=m] <= C0 exp(-c0 m)+C0 r exp(-c0 t).               (3)
The first term may be retained even for m>t, where no j<=t contributes. Sum over 1<=m<=r to obtain E[B]=O(1), uniformly in the fixed ordered list and p. The error r^2 exp(-c0 t) vanishes for our t=r^(1/4)+O(1). We do not assert simultaneous concentration for an arbitrary list chosen using u or X; Section 3 handles a finite predeclared family.

### 2b. Deterministic capacitated matching

Scan one dominance chain from strongest to weakest. Whenever an available inside coordinate is encountered, add four copies of it to a pool. For every outside coordinate encountered, match it to an unused pool copy if possible; otherwise leave it unmatched. Every matched outside coordinate is assigned to an available inside coordinate preceding it, and every available inside coordinate receives at most four matches.

The number of unmatched outside coordinates is exactly B: after each prefix it is the maximum of zero and all prefix deficits (#outside - 4#available) so far. This follows by induction on the scan (an available coordinate increases the pool by four, an outside coordinate consumes one copy if available, otherwise increases the unmatched count). This identity does not require random masks.

For X fixed, if an outside e is matched to i, both i,e are absent from X and (1) gives D_e g(X)<=D_i g(X). Unmatched increments are at most one. Summing over all b chains proves the pointwise inequality
  sum_{e in O_u} D_e g(X)
    <= 4 sum_{i in A_u(X)} D_i g(X) + sum_{j=1}^b B_j.    (4)
This is a bound on the actual increment, not on marginal test acceptance or on Boolean Fourier coefficients.

### 2c. Integrate the inside sensitivity

Fix u and let F_u(p)=E[g(X)|u,p]. The product-measure derivative identity gives
  F_u'(p)=sum_{i in H_u} E_{X_{-i}}[g(X_{-i}+i)-g(X_{-i})].
Thus
  E[sum_{i in A_u(X)} D_i g(X)|u,p]=(1-p)F_u'(p)
                                 <=F_u'(p).
For nonzero u divide (4) by o(u)>=r/3, using the conditional uniform choice of e. Average over p uniform on [1/4,1/2], with density 4; the derivative integrates to F_u(1/2)-F_u(1/4)<=1. The first term of (4) therefore costs at most 48/r. The expected unmatched term costs O(b/r) by (3), without any independence assumption between chains or between g's output and the deficits. Finally condition on the success event as in Section 1, losing a factor 1+o(1). This proves (2). QED.

This extends round 20's group-weight result in a different direction: arbitrary unequal weights and arbitrary single-chain dominance are covered. The old large-group theorem remains stronger for a very large number of symmetric groups; (2) does not supersede that theorem in all regimes.

## 3. Adaptive pivotal orders from a finite family

For any monotone g, suppose there are K predeclared total orders on [r] such that for EVERY X (or every X in the unconditioned sample support), one of these orders has the property that its subsequence of currently absent coordinates lists all pivotal coordinates (D_i g(X)=1) before every nonpivotal coordinate (D_i g(X)=0). The selected order may depend arbitrarily on X and even on u if the property is stated for pairs (u,X). It need not be a global dominance order, and no efficient selection algorithm is required. This is a weaker pointwise condition than (1) when the order may vary.

Theorem. Under this condition,
  E_P g-E_N g <= O((1+log(K+1))/r + K r exp(-c0 t)).        (5)
In particular for K<=r^{O(1)}, or more generally log K=o(t), the bound is O((1+log(K+1))/r). For log K=polyloglog(r) it reaches the milestone-B discrepancy scale FOR THIS CLASS ONLY.

Proof: for any predeclared order, (3) holds. Let B_* be the maximum prefix deficit among the K orders. Union bound and sum tails:
  E B_* <= O(1+log(K+1)) + O(K r^2 exp(-c0 t)).
For example, sum the first O(1+log K) tail bounds trivially by 1 and then sum the geometric first term; the second term contributes at most O(K r^2 exp(-c0 t)). Truncate at r if the bound is vacuous. For the order selected at X, run the deterministic matching of Section 2b. If a matched outside column is pivotal then its preceding matched available inside coordinate must also be pivotal, by the order property on absent coordinates. Thus (4) holds with B_* instead of the sum over chains, even though the order was chosen AFTER seeing the sample. Divide by o(u), integrate the derivative, and condition as before to obtain (5). QED.

A sufficient condition is that the sets of pivotal absent coordinates can always be represented as a prefix of one of K fixed orders restricted to the absent coordinates. Another sufficient condition is a fixed family of K possible linear scoring vectors, with local pivotal decisions increasing in the score among absent coordinates. Ordinary weighted threshold tests have K=1. This yields a precise nonlocal proof criterion, but it is NOT known that arbitrary small monotone circuits admit such order families with log K=polyloglog(r).

Important negative control on the criterion: consider g=OR_{j=1}^{m}(x_{2j-1} AND x_{2j}) with r=2m. It has size O(r), yet any family of orders satisfying the property for ALL X has exponential cardinality. Fix one distinguished coordinate a_j=2j-1 per pair and let its partner b_j=2j. For each S subset [m], take X={b_j:j in S}, so all a_j absent, g(X)=0, and a_j is pivotal iff j in S. For a fixed total order the subsequence of the a_j is fixed and has only m+1 prefixes. Hence K>=2^m/(m+1). This test was already covered by round 20's shallow-circuit theorem. The counterexample is to a UNIVERSAL small-order-family representation of all small monotone circuits, not to the Integrated Hyperplane Sensitivity Conjecture. The current sample support may exclude those X; we do not assert the same lower bound for a family only required to work on that support.

## 4. Boundary-LP implication and closure under small monotone compositions

For a test class consisting of the earlier shallow and group-weight tests plus ordered tests with at most b chains and adaptive orders with log K<=B and K r^2 exp(-c0 t)=o(1), the SAME critical-edge distribution has discrepancy at most O((1+b+B)/r). Thus the restricted boundary LP and signed LP certificate of round 20 now cover this enlarged class, with mass Omega(r/(1+b+B)). In particular they include all single positive halfspaces, irrespective of their bit complexity. This is a single witness, not one chosen separately for each test.

For any monotone outer Boolean function of J such monotone primitive tests, if the composite changes on a comparable pair, at least one primitive test must change. Consequently its discrepancy is at most the sum of the J primitive discrepancies. This simple union bound allows arbitrary outer depth and complexity at a cost J, and proves the B-scale discrepancy for polyloglog(r) many primitives each with bounded-chain or sufficiently small adaptive-order discrepancy, even with different orders. A composition using polynomially many unrelated primitives is not covered at the required scale. In particular this observation does not bootstrap to all small circuits gate by gate; summing over all primitive gates can lose a polynomial factor.

## 5. Why direct absolute-error low-width DNF approximation cannot suffice

There is an unconditional obstruction to a tempting reuse of the known sunflower approximation proof. It already arises on the product-distribution comparison law of round 20, even for a simple threshold test.

Let h be ANY monotone DNF with every minterm of size <=w, no bound on the number of terms. Let H(p)=E_{Ber(p)^r} h. For each accepted input choose any contained minterm. Every selected coordinate pivotal for h must belong to that minterm, so the number of selected pivotal coordinates is at most w h(x). By the product-measure derivative identity,
  p H'(p)<=w H(p)<=w.
Consequently H is 8w-Lipschitz on [1/8,1/4]. The same statement holds for any monotone function of minterm width <=w.

Take the test T(x)=[|x|>=ceil(3r/16)], and p0=3/16. If H(p0)>=1/2, then H(p)>=1/4 for p in [p0-1/(32w),p0-1/(64w)], by the Lipschitz bound. If H(p0)<1/2, then H(p)<=3/4 for p in [p0+1/(64w),p0+1/(32w)]. All intervals lie in [1/8,1/4] for w>=1. For any w=o(sqrt r), Hoeffding implies that E_p T tends uniformly to zero on the first interval and to one on the second, since the density gap is at least 1/(64w), up to negligible rounding. Thus in either case |H(p)-E_p T|>=1/8 for all sufficiently large r on an interval of length 1/(64w). Integrate:
  E_{p uniform[1/8,1/4], x~Ber(p)^r} |h(x)-T(x)| >= c/w
for an absolute c>0. This is a true lower bound on average disagreement, by Jensen's inequality. It also applies to a mixture of bounded-width DNFs independent of p (the average acceptance curve has the same Lipschitz bound). No size restriction is needed.

Hence a proof attempting to get O(polyloglog(r)/r) discrepancy by separately approximating g on the product law with a single polylogarithmic-width monotone DNF to that absolute accuracy cannot work even for a weight threshold. The threshold itself is NOT a counterexample to the integrated-sensitivity conjecture, because Section 2 shows its actual discrepancy O(1/r). The barrier does not exclude approximating signed increments directly, density-dependent approximators, or a method that cancels the two endpoint errors. It distinguishes a failed absolute-error proof strategy from a failed distribution.

## 6. Status, literature, and next target

This round establishes new restricted-class pseudorandomness via a direct capacitated matching of outside to inside available coordinates. The full conjecture is still open. No polynomial-size monotone test violating the conjectured polyloglog(r)/r bound was found, and no proof for the entire class was found. The preceding order-family counterexample only excludes one broad sufficient-condition approach; it is not a counterexample to the witness. The strongest unrestricted quantitative lower bounds (rounds 7, 13, 18) are unchanged. The repository's concurrently added R263 central-strip result was observed in the registry; its separate proof was not audited or used as a new premise here.

References checked: Cavalar et al., https://arxiv.org/html/2512.19515v1 (STOC 2026, coding hyperplane approximation source); Cavalar-Kumar-Rossman, Algorithmica 2022, https://doi.org/10.1007/s00453-022-01000-3 (standard robust sunflower approximation, not a theorem that fools this dense critical-edge law); the classical desirability relation in simple games, e.g. "The desirability relation of simple games" (1985) and "Complete simple games" (1996), retrieved search records; Diakonikolas et al., Bounded Independence Fools Halfspaces, https://www1.cs.columbia.edu/~rocco/papers/focs09.html, gives independence-based error bounds rather than this integrated ordered matching estimate. The finite-family and width barrier proofs here are self-contained. Limited literature search does not establish academic priority. No Lean, human verification, or computational experiment claimed. Task C not initiated.

Next concrete target: prove an integrated outside/inside derivative comparison without requiring a low-width absolute approximator or a small family of pivotal orders. In particular investigate whether monotone circuit gate structure can control the expected excess of outside pivots over a constant multiple of inside pivots in (4), even when the order-family criterion fails. The required bound must be polyloglog(r) in expectation at every fixed polynomial circuit size, not polynomial in the circuit size. Otherwise it cannot reach milestone B.

## Auditor revision (2026-12-15, second AI audit, run 241)

Scope: whole file read line by line; Sections 1 to 5 audited step by step and rederived by hand, with tests (audits/scripts/audit_hyperplane_ordered_pivot_matching_pass1.py: the scan matching identity; the pointwise inequality (4) on a matrix with r = 7 for b = 1, 2, 3; the identity (1-p) F_u' exactly; the Hoeffding and sampling constants; the negative control exhaustively for m = 3, 4; the width barrier exactly on random DNFs). Not audited: Section 6, the "linear scoring vectors" sentence of Section 3, the literature claim that total desirability orders are strictly wider than weighted thresholds. Verdict: second AI audit: no gap found. No statement was changed; the following remarks are added (details: audits/AUDIT_MONOTONE_HYPERPLANE_ORDERED_PIVOT_MATCHING_CHATGPT.md).

1. Status paragraph and Section 6 are stale after round 22 (proofs/MONOTONE_HYPERPLANE_PROBE_REFUTATION_TOEPLITZ_CHATGPT.md): a polynomial-size monotone test with increment Omega(1/k) on this pair exists, so the full discrepancy question is no longer open (it is refuted), and the "next concrete target" of Section 6 is false for that test. Theorems (2), (5) and Sections 4, 5 are not affected.
2. Section 2a: the mean of Z_i is exactly 2p - 3/2. Explicitly E[B] <= 51 + 2 r^2 exp(-t/200) for uniform u. "Sufficiently large r" is very large with t = floor(r^(1/4)): the Chebyshev step needs t >= 200 (r >= 1.6 * 10^9), and r^2 exp(-t/200) is below 1 only from about r = 10^18.
3. Section 3: for K = 1 the pointwise condition for all X is equivalent to (1) along that order; it is weaker only for K > 1. The negative control's reference to round 20's shallow-circuit theorem inherits that theorem's dependence on Harsha-Srinivasan Corollary 13.
4. Section 4: the letter B there (bound on log K) is not the prefix imbalance B of Section 2.
5. Section 5: no rounding term and no "o" are needed: for every w <= sqrt(r)/66 the bound holds with c = 1/64. The comparison law is Ber(p/2) with p uniform in [1/4, 1/2] (round 20, Section 3).
6. The proofs of (2) and (5) use only: t-wise independence of the mask for uniform u, Pr[u] <= 2 * 2^-k, |O_u| >= r/3, the factor 1/(1 - delta), and r^2 exp(-c0 t) -> 0. The Toeplitz replacement of round 22 has all five, so the third transfer item of round 22, Section 4 holds.
