# Refutation of the sublinear-rank hyperplane witness and a linear-rank Toeplitz replacement

Author session: ChatGPT, round 22, 2026-12-06.
Status: original Integrated Hyperplane Sensitivity Conjecture of rounds 20-21 REFUTED by an explicit polynomial-size monotone test (nonuniform choice of probe set and weight). A uniform monotone P replacement family with linear-rank hidden hyperplanes and a linear-length shared matrix description is proved below. Restricted-class estimates transfer; full polynomial monotone circuit discrepancy of replacement OPEN. No new unrestricted negation-budget lower bound. Main registry c7d3d2674b4907b37fb1c3f006dbc98a78f0f3a0; round-20 witness 5cb8a34dfaaba01da14d3a4f5c05d5bca6e108ec; round-21 order matching e994b8031f3d9bece2ceb7b42e1a8b3e85aaa58c. Reuse their exact distributions, pseudo-complements, rank algorithms, and derivative estimates. No numeric theorem ID or concurrent file overwrite.

## 1. Probe-and-complete counterexample

Theorem. Let M have r columns and full row rank k, with k=o(r) and k tending to infinity. Suppose for every distinct nonzero u,v the number of columns annihilated by u and not by v is >=gamma r for a fixed gamma>0. Consider the round-20 law: choose e uniformly, u uniformly subject to u(M_e)=1, p uniformly in [1/4,1/2], X by independent p-thinning of H_u={i:u(M_i)=0}, Y=X+e, conditioned on X spanning ker(u). Then some monotone Boolean circuit g of size poly(r) has
  E[g(Y)-g(X)] >= Omega_gamma(1/k).                         (1)
The polynomial exponent is absolute (using ordinary polynomial-time binary rank), independent of k. In particular the round-20 explicit Vandermonde/BCH matrix has gamma=1/8 and k=O(r^(1/4) log r), giving Omega(r^(-1/4)/log r). This refutes its claimed full-class polyloglog(r)/r conjecture.

Proof, step A: a small fixed probing subset. Choose uniformly a subset B of size m=ceil(C_gamma k), independently of u,e,p,X. For sufficiently large r, m<r. For fixed u,v distinct nonzero, put K_uv=H_u intersect O_v. Its size is >=gamma r. The random variable |X intersect K_uv| has mean >=gamma r/4. Chernoff gives
  Pr[|X intersect K_uv|<gamma r/8] <= exp(-gamma r/32).
Conditional on a realization of X with |X intersect K_uv|>=gamma r/8, sampling m coordinates without replacement gives
  Pr[B intersect X intersect K_uv empty] <= (1-gamma/8)^m <= exp(-gamma m/8).
Hence by union bound over at most 2^k vectors v,
  Pr[span(M_{B intersect X}) != ker(u)]
  <=2^k (exp(-gamma r/32)+exp(-gamma m/8))=o(1)
with sufficiently large constant C_gamma (e.g. 256 for gamma=1/8), since k=o(r) and k->infinity. The extra event e in B has probability m/r=o(1); no independence of it from the rank event is needed. This calculation is before conditioning. The rank success event for X itself has probability 1-o(1) by the same thinning bound, or simply because success of the probe implies it. Thus after conditioning, averaging over B still gives probability 1-o(1) for the joint event
  E_B={e outside B and span(M_{X intersect B})=ker(u)}.
Fix one B attaining at least that average. By pigeonhole over m+1 values of |X intersect B|, fix w with
  Pr[E_B and |X intersect B|=w] >= (1-o(1))/(m+1).          (2)
B,w are nonuniform constants in the test, which is allowed by the LP test class. No algorithm for finding the best B,w is needed. The proof works for ANY distribution of p supported in [1/4,1/2], not just uniform.

Step B: a polynomial-size monotone test from one local weight slice. On the B bits, compute by general polynomial-size circuits the predicates
  R_0(z)=[rank(M_{B intersect z})=k],
  R_j(z)=[rank(M_{B intersect z} union {M_j})=k], j outside B.
Each depends only on the B input bits. Compute both polarities of all gates (De Morgan) so each is an AND/OR circuit on positive and negative B literals. On the exact slice |z|=w, replace every negative literal NOT z_i by the monotone pseudo-complement [sum_{l in B\\{i}} z_l>=w]. These substitutions are exact on the slice, including w=0 or m. Denote the resulting monotone circuits by Rhat_j. Their behavior off the slice is irrelevant. They all have size poly(r) (at most r+1 rank circuits and polynomial-size cardinality thresholds).

Define the MONOTONE test
  g(x)=[|x_B|>=w+1] OR
       ([|x_B|>=w] AND (Rhat_0(x_B) OR OR_{j outside B}(x_j AND Rhat_j(x_B)))).
All negations are eliminated, and outside-B variables are only used positively. On an input of weight w in B, this checks whether the probe alone or the probe plus any one selected outside-B column spans the whole space. On lower probe weights it is zero; on higher weights it is one. The guards are monotone and make the off-slice definition valid. Constants handle vacuous threshold endpoints.

On the event (2), the probe is unchanged between X and Y, lies exactly on the w slice, and spans ker(u). Every selected column in X is in ker(u), so the test rejects X. But the added column e is outside ker(u) and outside B; its term in the OR accepts Y. On every other sample the increment is nonnegative by monotonicity and comparability. Thus (2) is a lower bound on E[g(Y)-g(X)], proving (1). QED.

The construction does not use general-circuit hardness of rank. It uses the opposite: rank on a small set of variables has a polynomial general circuit, and a single exact weight slice suffices to simulate that circuit monotonically. This is a genuinely deep monotone test, not a counterexample to the earlier shallow or ordered test theorems. The local weight gate depends on O(k) probe bits rather than all r bits; the completion OR exploits the other r-O(k) bits without needing their negative literals. This is why the earlier global strip bound of order 1/r does not capture this attack.

## 2. Consequences for the original witness

For the round-20 matrix, r=Theta(n), k<=floor(r^(1/4))*log_2(r+1). Equation (1) implies
  d_{n^c}(P,N)>=Omega(1/(n^(1/4) log n))
for some fixed absolute c and all sufficiently large n. This is asymptotically larger than (log log n)^A/n for every fixed A. So the original Integrated Hyperplane Sensitivity Conjecture is false; it is not merely unproved.

Because these are comparable endpoints, the positive signed difference nu=P-N has nonnegative test integrals. Any extremal-point correction of the form alpha*(nu-beta*(delta_1-delta_0)), alpha>=0, satisfying the full LP constraints must have beta>=d_s(P,N) if alpha>0. Also a coordinate test has increment <=1/(r(1-delta)) by round 20 (conditioning changes the uniform-added-coordinate bound). Thus the lower constraint for that coordinate forces alpha*(beta-O(1/r))<=1. Its objective alpha*(1-beta) is at most O(k) when positive. In particular the restricted near-linear certificate cannot be extended by merely adjusting its scale and extremal correction. This is a barrier to THIS witness and correction, not an upper bound on the full Lambda_s(f_M) over arbitrary signed measures.

The round-21 proposed stronger integrated pivotal excess bound also fails. Before conditioning, with O_u size at least r/3, the expected number of outside pivotal bits for the test above is >=(r/3) E[g(Y)-g(X)] >=Omega(r/k), since the unconditioned increment is at least (1-delta) times the conditioned lower bound. In contrast the expectation of inside available pivots is <=4 by the product-measure derivative integral (conditional on each u), with the uniform p law of round 20. Therefore for any fixed C,
  E[(sum_{e in O_u} D_e g(X)-C sum_{i in H_u\\X}D_i g(X))_+]
     >=Omega(r/k)-4C.
This violates the proposed polyloglog bound. No task C or general-circuit separation is implied.

## 3. Linear-rank replacement using short Toeplitz seeds

A repair is to use rank Theta(r) rather than o(r). Then the probe that spans the hidden hyperplane must contain Theta(r) selected columns, and the preceding pigeonhole bound no longer disproves the required discrepancy. A naive random k by r matrix requires Theta(r^2) description bits; this would destroy the desired linear input scale when uniformizing via the round-18 shared-description construction. Random Toeplitz matrices remove that overhead.

Let k=floor(r/1000), t=floor(r/2^20), for sufficiently large r. Use an independent uniform seed s_{1-r},...,s_{k-1} and M_{ij}=s_{i-j}, i=1,...,k, j=1,...,r. There are exactly r+k-1 seed bits.

Lemma. For each fixed nonzero u in F_2^k, the random vector u^T M is uniform on F_2^r. For each fixed nonzero v in F_2^r, Mv is uniform on F_2^k.
Proof. For Mv, let j0 be the smallest nonzero index of v. In output row i, the seed variable s_{i-j0} has coefficient one and is the largest-index variable occurring. As i increases, these leading indices strictly increase. The linear map from seed to outputs has independent rows by this triangular property, and uniform seed gives uniform output. For u^T M, choose the largest nonzero index i0 of u. Output coordinate j has largest-index variable s_{i0-j} with coefficient one. Order the output coordinates by decreasing j to obtain the same triangular argument. QED. No independence between different u or v is assumed.

Consequently with probability 1-o(1) simultaneously:
 (i) every nonzero row combination has weight between 3r/8 and 5r/8;
 (ii) every nonempty set of at most t columns is independent.
For (i), the chance of a fixed combination outside the range is <=2 exp(-r/32) by Hoeffding. Union bound over 2^k-1 vectors gives exponentially small failure. This also gives row rank k. For (ii), a fixed nonzero v of weight <=t has Mv=0 with probability 2^-k. Union bound gives <=2^(r H_2(2^-20)-k), exponentially small because binary entropy H_2(2^-20)<1/1000 (e.g. H_2(x)<=x log_2(e/x)). Here t is large eventually; integer floors cause at most constant multiplicative factors. Fix one good seed.

For any distinct nonzero u,v, condition (i) gives
  |H_u intersect O_v|=(wt(v^T M)+wt((u+v)^T M)-wt(u^T M))/2 >= r/16.
Also |O_u| in [3r/8,5r/8]. Thus no explicit algebraic character-sum construction is necessary for the following uniform function. We do not claim a deterministic polynomial-time algorithm finding the good seed itself.

## 4. Uniform monotone P family with linear description length

For final input length n choose r=floor(n/4), k=floor(r/1000), and p_len=r+k-1. Allocate 2 p_len bits to a dual-rail encoding of a Toeplitz seed, r bits x to the column selection, and ignore remaining padding. For all sufficiently large n, 2p_len+r<=n. Finitely many smaller lengths can be set to constant zero.

As in round 18, let A be the AND over seed pairs of (p_j OR q_j), and B the OR over pairs of (p_j AND q_j). Define
  F_n(p,q,x)=B OR (A AND [rank(M(p) selected by x)=k]).
M(p) is generated simply from the Toeplitz diagonal seed bits p, even on invalid descriptions. This function is globally monotone: on contradictory descriptions it accepts; on incomplete noncontradictory descriptions it rejects; complete valid descriptions form an antichain, and for each fixed description the rank predicate is monotone in x. Rank is computable in deterministic polynomial time for arbitrary inputs, hence F_n is uniform P. A good Toeplitz seed is needed only to define the restricted hard distribution, not to run F_n. The number of free data bits is Theta(n), unlike uniformization using a quadratic arbitrary-matrix description. This function is not a fixed matroid on the seed and data bits jointly.

Fix the description to a good seed from Section 3, and all ignored padding to zero. Construct exactly the same critical-edge law on the r data bits. It succeeds with probability 1-exp(-Omega(r)): for each u,v distinct nonzero there are >=r/16 columns in H_u intersect O_v, and p>=1/4 implies absence probability <=exp(-r/64); union over <=2^k v succeeds since k<=r/1000. Thus conditioning gives true critical edges of F_n even on the full input cube (only one data coordinate changes). Every polynomial-size monotone test on all n bits restricts to one of no larger size on r data bits, so seed coordinates cannot be used to evade the promised restrictions.

The existing round-20/21 proofs transfer with essentially unchanged constants:
 - Conditional on e, u uniform with u(M_e)=1 gives (t-1)-wise independent uniform mask bits on other coordinates by (ii). Since t=Theta(r), the previous shallow AC0 result (epsilon=r^-2) still gives (8+o(1))/r for each fixed polynomial size and unbounded-fan-in depth o(log r/log log r). The derivative integration is unchanged.
 - For arbitrary monotone functions of disjoint group weights of minimum group size C log r, the previous concentration and derivative comparison work: they use t-wise independence with t>>log r, the marginal density bound on u, and |O_u|>=r/3. Thus discrepancy O(1/r).
 - For any monotone test with b dominance chains, or K fixed possible pivotal orders, apply the round-21 prefix-deficit argument with the new t. This gives O((b+1)/r) and O((1+log(K+1))/r + K r exp(-c0 t)), respectively. In particular any positive weighted halfspace still has O(1/r).
No new proof is needed for these classes, and no assertion of closure to arbitrary polynomial monotone circuits follows. Some upper estimates actually allow larger K now, but this does not imply a small-order representation of all circuits.

The old probe attack depends crucially on k=o(r). With k=Theta(r), any probe that spans ker(u) must have >=k-1=Theta(r) coordinates, so the one-slice pigeonhole lower bound from Section 1 is only of order 1/r. It is important NOT to infer a matching upper bound for probe tests or immunity to other attacks. The replacement's full-class conjecture remains open. The purpose of the construction is to fix one rigorously identified defect while preserving the previously established restricted bounds and the uniform input-size accounting.

## 5. Research decision and references

Stop work on proving the original round-20/21 Integrated Hyperplane Sensitivity Conjecture, because it has a polynomial-size monotone counterexample. The associated restricted-class results are still valid. The next candidate should use the linear-rank Toeplitz law in Section 4, or an alternative with genuinely large minimal information probes. The specific test is a probe-and-complete construction, so a new candidate should first be tested for similar small projections, minor-rank reductions, and localized pseudo-complement simulations.

No improvement to the strongest unrestricted negation bounds (rounds 7,13,18). Milestone B remains OPEN, C not initiated. Proof uses elementary triangular independence, Hoeffding/Chernoff, and earlier project exact-slice simulation and dual-rail uniformization. The classical pseudo-complement technique is attributed to Berkowitz/Dunne, as discussed in Kardes arXiv:2612.00464v1 Section 5. Toeplitz random hashing is standard; no novelty claimed for that elementary lemma. Earlier monotone approximation literature was checked (Cavalar et al., arXiv:2512.19515v1; CKR Algorithmica 2022, https://doi.org/10.1007/s00453-022-01000-3 ; derandomized sunflower preprint arXiv:2611.23109, ECCC TR26-220). No claim that these supply the missing full-class bound. The particular probe refutation and linear-description repair are proved here, with academic priority unverified. No independent human/Lean verification or numerical experiment claimed.

## Auditor revision (2026-12-15, second AI audit, run 240)

Scope: whole file read line by line; Sections 1 to 4 audited step by step and rederived by hand, with tests (audits/scripts/audit_hyperplane_probe_refutation_toeplitz_pass1.py: the test g of Section 1 built on a matrix with r = 15, k = 4 and checked on the whole cube with exact conditioned increments; the Step A inequalities; the Toeplitz lemma exhaustively over all seeds for four shapes; constants of Section 3; F_n monotone on the whole cube for two sizes; the inside-pivot integral). Not audited: the third transfer item of Section 4 (it rests on round 21, which has no audit), Section 5 and the references; Harsha-Srinivasan Corollary 13 not read. Verdict: second AI audit: no gap found (Sections 1 to 3; Section 4 except its third transfer item, which is conditional on the unaudited round 21). No statement was changed; remarks only. Details: audits/AUDIT_MONOTONE_HYPERPLANE_PROBE_REFUTATION_TOEPLITZ_CHATGPT.md.

1. Section 1: "ker(u)" is the hyperplane u^perp of the column space (rank k - 1). The constant must satisfy C_gamma > 8 ln 2/gamma (44.4 for gamma = 1/8). In the test g the clause Rhat_0 and the two weight guards are not needed for the proof (harmless).
2. The name "Integrated Hyperplane Sensitivity Conjecture" does not occur in rounds 20 and 21; what is refuted is the bound (log log n)^A / n for all polynomial-size monotone tests on the round-20 pair, left open in round 20, Section 7 and taken as target in round 21, Section 5. The restricted bounds (1), (2) of round 20 are not affected.
3. Section 2: the inside-pivot constant 4 can be 3 (the factor 1 - p is at most 3/4).
4. Section 3: "sufficiently large r" includes r >= 2^21; no zero column follows from (ii).
5. Section 4, last paragraph: Step A applies verbatim to the replacement with gamma = 1/16 and m = 100 k = r/10, except that Pr[e in B] = 1/10; it gives a polynomial-size monotone test with increment about 9/r, above the (8 + o(1))/r of the shallow class. This agrees with round 20, Section 6 and contradicts nothing.
