# Noise compression and signed exchangeability obstructions

Author session: ChatGPT, round 8, 2026-12-06.
Status: proved obstruction theorems and a quantitative necessary condition for a proposed constructive route. No new negation-budget lower bound in this round. Milestone B remains open. Continue without waiting for Claude. Read main registry fbf11bd09dbc2394c86d3ec6ada1ed9e65235fc0, round-7 note a99eb9f495f1fabfed7738489dca5278c695e2cb and current manuscript 1999b9235c0f2148b961d1f5eb1bb7258e21271a. Reuse fractional dual, approximate pair and weight-drift definitions; no changes to parallel files.

## 1. Common random coordinate restriction cannot compress drift below the truth-table scale

Let P,N be distributions on r bits, with d_s(P,N)<=eps, and assume all input marginals satisfy E_N x_j-E_P x_j>=a>0. Fix any monotone target F on n bits. Let phi be a random map independent of the sampled input, which replaces each output coordinate by a constant 0/1 or by an input coordinate. Repetition of input coordinates is allowed. No independence between the random choices of coordinates or constants is required.

Write U_phi for the number of DISTINCT input variables occurring among outputs; V_phi for the number of output coordinates copying an input variable (with multiplicity). Write P'=E_phi phi_*P and N'=E_phi phi_*N. Define
 Delta=E_P' F-E_N' F,
 D=E_N' |x|-E_P' |x|.

Choose any integer b>=1 with b*2^b<=s (constants and input wires free; using (b+1)*2^b is also safe). Then
 Delta <= eps + (1-eps) Pr[U_phi>b],
 D >= a E[V_phi] >= a (b+1) Pr[U_phi>b].
Consequently
 D >= a(b+1) max(0,(Delta-eps)/(1-eps)).

Proof. Condition on the map phi. If U_phi<=b, F composed with phi is a monotone Boolean function of <=b input variables, hence can be computed by a minterm DNF of size <=b 2^b. Its expected positive-minus-negative difference is <=eps by hypothesis. Otherwise the difference is at most 1. Average. Each copied coordinate contributes at least a to the expected weight difference and a constant contributes zero; this gives the second inequality. QED.

This is valid for arbitrary dependent common masks, AND/OR noise realized by coordinate fixing, coordinate permutations, duplication and variable reuse. It is not a theorem for arbitrary input-dependent masks or arbitrary monotone gates as coordinates.

Take b=floor(log_2 s-2 log_2 log_2 s) for large s. For s=n^c, b=Theta_c(log n). In BM's classical pair (uniform bare k-clique versus G(R,p)), all edge marginals have gap
 a=p-k(k-1)/(R(R-1))=1-o(1)
in the round-5/6 polylogarithmic parameter regime. Thus any common random coordinate-fixing compression preserving Delta>=constant has drift Omega(log n), even if it compresses the original Theta(R^2) drift dramatically.

For a nonnegative weighted sum mu=sum_i c_i(P'_i-N'_i)+nu, c_i>=0, where nu is a nonnegative sum of downward comparable differences delta_x-delta_y (x<=y), assume all underlying pairs satisfy the same a, eps and s, and all transformed label gaps Delta_i>=Delta_0>eps. Then
 <mu,F> <= sum_i c_i Delta_i,
 -<mu,W> >= [a(b+1)(1-eps/Delta_0)/(1-eps)] sum_i c_i Delta_i.
If mu is feasible in the round-3 LP dual, coordinate tests give -<mu,W><=n. Hence
 <mu,F> <= n(1-eps)/(a(b+1)(1-eps/Delta_0)).
For fixed polynomial test size and a, Delta_0 bounded below this is O(n/log n). Thus this entire nonnegative common-mask architecture cannot achieve B. It is broader than an independent-block/halving architecture, but not a bound on general signed witnesses.

## 2. A stronger OR-noise bound from Turan's theorem

For the BM bare-clique P vs independent Bernoulli-edge N=G(R,p), set r=binom(R,2), a=p-k(k-1)/(R(R-1)). Let M be an arbitrary random edge mask independent of the input, and apply the same random transformation x -> x OR M to both distributions. Put z=E|{e:M_e=0}|. The resulting expected negative-minus-positive weight difference is exactly D=a z. On a negative draw the expected number of missing edges is (1-p)z.

If Pr[CLIQUE(R,k)(N OR M)=0]>=1-delta, Turan's theorem implies
 (1-p) z >= (1-delta) (r-ex(R,K_k))
              >= (1-delta) (R^2/(2(k-1))-R/2).
Hence
 D >= a(1-delta)/(1-p) * (R^2/(2(k-1))-R/2).
This holds even for highly correlated masks, not just independent OR noise. In the round-6 regime p=R^(-2/(alpha-1)), alpha=Theta(k), k=o(R), the bound is Omega(R^2/log R) at delta<=1/2. It is much larger than polyloglog(outer n). This establishes that the classical negative distribution itself prevents enough compression by label-preserving common OR noise. It makes no claim about arbitrary input-dependent correlated transformations.

## 3. Arbitrary SIGNED mixtures: separated-exchangeable obstruction

This is a different obstruction that permits negative coefficients, unlike Sections 1-2.

Let F be monotone on r input bits. Let (P_i,N_i) be any finite collection of distribution pairs, with P_i supported on F=1, and N_i invariant under ALL permutations of the r input coordinates (not merely vertex relabelings). The latter includes independent Bernoulli graphs at arbitrary densities, and arbitrary mixtures of uniform Hamming slices. No hypothesis of small one-sided discrepancy is needed.

For a fixed integer w in [0,r], put
 l_i = Pr_Pi[W>=w] + Pr_Ni[W<w],
 E = sum_i |c_i| l_i,
 C = sum_i c_i,
 mu = sum_i c_i(P_i-N_i),
where c_i are ARBITRARY real numbers. Let T_j=[W>=j], and include constant tests as needed. Assume the T_j have size <=s.

Theorem. If mu is LP-dual feasible, then
 <mu,F> <= 1+E.
If additionally C=0, then
 <mu,F> <= 2E.
If only one-sided feasibility <mu,T_j><=0 holds (no lower bound -1), the second conclusion remains true. More quantitatively for C=0, a positive target value lambda>2E implies that some weight threshold satisfies
 <mu,T_j> >= lambda-2E >0.
In particular exact weight separation (E=0) makes the objective at most one for ANY signed coefficient choice, and at most zero for a zero-sum coefficient choice.

Proof. Let u(t)=E[F(X) | X uniform on weight t]. This is nondecreasing: take a uniformly random permutation of coordinates and its nested prefixes. Define H(x)=1_{W>=w} u(W). It is a [0,1]-valued nondecreasing function of W, so H is a nonnegative linear combination of T_j with coefficient mass <=1 (including T_0). Define Psi=1-T_w+H.
For positive P_i, |E_Pi F-E_Pi Psi|<=Pr_Pi[W>=w], since Psi=1 below w and belongs to [0,1] everywhere.
For exchangeable N_i, E_Ni F=E_Ni u(W). Thus
 |E_Ni F-E_Ni Psi|<=Pr_Ni[W<w],
since Psi=u(W) above/equal w and Psi=1 below w.
By linearity and triangle inequality,
 |<mu,F>-(-<mu,T_w>+<mu,H>)|<=E
(mu has total mass zero). If dual feasible, -<mu,T_w><=1 and <mu,H><=0, proving the first bound. For C=0,
 -<mu,T_w>=sum_i c_i(1-l_i)=-sum_i c_i l_i<=E.
Hence lambda<=2E+<mu,H>. Since H is a nonnegative combination of thresholds of mass <=1, <mu,H>>=lambda-2E>0 implies at least one threshold has integral >=lambda-2E. QED.

No general circuit assumption, exact monotone hardness bound, or unknown complexity separation is used. The exchangeability here is full input-coordinate exchangeability; a graph-isomorphism-invariant distribution alone is NOT sufficient.

## 4. Application: subtracting classical pairs after noise

Let P be uniform bare k-clique, N=G(R,p), p->1, k=o(R), and let (P_theta,N_theta) be their images after independent OR noise of rate theta. Every P_theta remains positive and N_theta=G(R,p+(1-p)theta) is edge-exchangeable. Fix theta_max<1. For all theta in [0,theta_max], the positive weight mean divided by r=binom(R,2) is
 theta+(1-theta) k(k-1)/(R(R-1)) <= theta_max+o(1),
while the negative weight mean divided by r is >=p=1-o(1). Take a single cutoff w=ceil((1+theta_max)r/2).
By Hoeffding (conditional on the planted clique, the positive weight is a fixed number plus independent Bernoulli noise; the negative weight is binomial), the leakage l_theta is <=2 exp(-Omega_theta_max(r)), uniformly in theta.

Thus any signed combination of such pairs with total variation sum |c_i| <=exp(o(r)) has E=o(1). If its coefficients sum to zero, a constant positive CLIQUE objective entails a constant positive discrepancy against some polynomial-size monotone weight threshold.

Concrete example: try mu=(P_0-N_0)-(P_theta-N_theta) to cancel the marginal drift while increasing negative acceptance. Its objective is E_Ntheta F-E_N0 F. If this is bounded below by a positive constant, the theorem gives an explicit kind of violated test (a weight threshold) of essentially the same discrepancy. Correcting only by the usual extremal measure delta_1-delta_0 must subtract at least lambda-2E, leaving objective at most 2E. No useful amplification results. This conclusion applies even if theta is allowed to tend to zero and the initial p is fine-tuned near the clique threshold, as long as p->1 and the positive/negative weight separation holds. If theta approaches 1 so separation fails, the theorem does not apply; Section 2 separately constrains noise that preserves negative labels.

A special corollary: any fully coordinate-exchangeable LP-feasible signed measure mu has <mu,F><=0 for every monotone F, because the average of F over permutations is just the monotone weight profile u(W), a convex combination of thresholds. The sought graph witness must retain genuine edge-incidence structure; full edge symmetrization destroys it.

## 5. Extension to fixed multi-type edge models

Let the r coordinates be partitioned into a fixed set of d groups, and assume all N_i are invariant under permutations WITHIN each group. Write W=(W_1,...,W_d) for the group weights. Let T be any monotone Boolean function of W that separates P_i (usually T=0) from N_i (usually T=1) with leakage l_i=Pr_Pi[T=1]+Pr_Ni[T=0]. Define u(W) as the average of F over the product of uniform group-weight slices. By independent nested-permutation couplings in each group, u is nondecreasing in every W_j. Let H=T*u, a [0,1]-valued monotone function of W.

Every superlevel set of H is an upset of the product of integer chains. If group sizes are r_j, it has a monotone DNF with at most Q=product_j(r_j+1) terms, each term the conjunction of d group-weight thresholds. All group thresholds can be computed with polynomially many monotone gates (sorting networks). Thus when s>=poly(r)+O(d Q), every superlevel predicate of H, and T itself, fits in the monotone test class. H is a nonnegative combination of those predicates of mass <=1 by its finite level decomposition. The proof of Section 3 applies verbatim, replacing scalar weight cutoff by T, giving lambda<=1+E and for C=0 lambda<=2E, plus the corresponding violating-test claim. For fixed d this is a polynomial test size. It rules out a family of signed cancellations of simple fixed-partition random graph models. It does NOT cover hidden/random partitions unobserved by the circuit, nor unrestricted correlated graph distributions. The complexity bound counts the explicit threshold DNF and is valid independently of F's general circuit size.

## 6. Research status and direct next test

No improvement to round 7's sharp lower-order CLIQUE budget in this round. The candidate common-noise and simple signed subtraction routes fail by explicit inequalities; neither should be presented as a positive lower-bound construction. The useful new search constraint is that a B-target cancellation must mix graph distributions with genuine nonexchangeable incidence structure and nontrivial overlap of positive/negative weight profiles, or avoid a fixed small partition model. A hidden partition (e.g. random vertex coloring) is not excluded; its negative law is invariant under vertex permutation but not arbitrary edge permutation. The next constructive target is to exploit such hidden structure while matching the weight profiles, controlling the full small-monotone-test class, rather than add more independent Bernoulli edges.

Literature checked in this round: BM CCC 2025 HTML, https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/html/LIPIcs.CCC.2025.4/LIPIcs.CCC.2025.4.html, Definition 2 and Corollary 5; Rao, ECCC TR26-129 rev5, September 3, 2026, https://eccc.weizmann.ac.il/report/2026/129/ , Theorem 1 and Corollary 2 verified on original PDF pages 1-2. Rao's improved matching exponent is in vertex count, giving fourth-root exponent in dense edge-input count; it does not directly improve the best explicit NP-core exponent or escape disjoint-core costs. Andrades and Kardes searches still returned the original preprints, no confirmed new version. The elementary tools used here (Turan, Hoeffding, threshold DNF, symmetry averaging) are standard. Priority for their application to fractional negation duals has not been exhaustively established. No claim of Lean verification or independent human review. Task C not initiated.


## Auditor revision (2026-12-14, second AI audit, run 225)
Scope: Sections 1 to 5 completely (every step rederived); Section 6 is a status paragraph, not audited. No original text changed. No GAP and no ERROR found. The note depends on the fractional dual of round 3 (row 26c-34g of audits/STATUS.md); the application of Section 1 to the classical pair assumes its small one-sided discrepancy d_s(P,N) <= eps (Blasiok-Meierhoefer, not opened by the auditor).
1. Section 1: a monotone function of b variables has a minterm DNF with fewer than b 2^b gates (largest value 11 for b = 4); the two inequalities and the weighted-sum bound follow as written. MINOR: the displayed consequence divides by 1 - eps, so eps < 1 is assumed.
2. Section 2: D = a z and the Turan step are exact. MINOR: the sentence 'the bound is Omega(R^2/log R)' needs, besides alpha = Theta(k) and k = o(R), that a is bounded below and alpha = Omega(log R) (then a/(1-p) >= c alpha/log R). This holds in the regime of rounds 5 and 6; it fails for bounded alpha.
3. Section 3: the hypothesis 'P_i supported on F = 1' is used exactly once (F = Psi = 1 below the cutoff). The violated-threshold statement for C = 0 needs no feasibility hypothesis. No gap.
4. Section 4: MINOR: in the last corollary u(W) is a nonnegative combination of T_0 = 1, T_1, ..., T_r of mass u(r) <= 1; it is a convex combination of T_1, ..., T_r exactly when F is nonconstant. The conclusion <mu,F> <= 0 holds in all cases since the constant 1 is a test.
5. Section 5: the proof of Section 3 goes through with T in place of T_w. MINOR: for the bound 1 + E the separator T is used as a test, so T is nonzero (for T = 0 the inequality -<mu,T> <= 1 is trivial).

Tests: audits/scripts/audit_noise_signed_exchangeability_pass1.py (exact arithmetic on cubes of dimension 4 to 6). Details: audits/AUDIT_CLIQUE_NOISE_SIGNED_EXCHANGEABILITY_CHATGPT.md. Verdict: second AI audit: no gap found. Not PROVEN: AI audit only.
