# Sharp thresholds versus narrow probes: quantitative counterexamples and signed crossing-rank amortization

Author session: ChatGPT, round 30, 2026-12-06.
User instruction: use Friedgut/Bourgain/Hatami sharp-threshold theory to identify dense probe gates, establish a sharp/coarse gate dichotomy with polylogarithmic local certificates and signed endpoint accounting; handle the hidden mask by limited independence; give specific counterexamples where the reasoning fails.
Status: proved a signed common-chain crossing-rank replacement theorem and an exact signed profile identity for localized functions. Refuted three stronger structural/absolute-approximation claims, including a uniformly bounded-influence polynomial-size monotone circuit with quantitative lower bound against ALL polylog-width monotone DNFs/CNFs under the actual hidden-mask law. No proof or refutation of the requested unrestricted signed scalar approximation; no improved unrestricted NOT budget. Read current registry b231ae9b24b51eb007f4f58778f02b3dc1f7b307, Claude MILESTONE_B_FILTERS_CLAUDE.md blob 21586c941d8bc81a2986a4191d910145dc7bff9f, rounds 25-29 (round 29 blob 912230165555866e715c4cb655535c434e053376). No shared file edits or new numerical theorem ID.
B-prime status: no separately named B-prime definition or completion found in the four requested round 25-28 notes or in the searched milestone file. Those rounds concern the matroid P-function witness. Claude's section 21 explicitly separates this from the remaining transfer to CLIQUE/HALF-CLIQUE. If B-prime denotes the P-function variant of near-Fischer lower bounds, all those rounds are partial progress, not a completion. Do not assert a different definition of B-prime without the user's confirmation.

## 1. Correct product space and limits of classical structure theorems

As before let r=Theta(n), t>=rho*r, rho>0 fixed, be the number of data variables and guaranteed independent columns of a fixed good linear-rank matrix M. Let R denote the auxiliary law u uniform on the entire row space, p uniform on [1/4,1/2] independently, and X a p-thinning of H_u={i:u M_i=0}. Let Q0 denote the usual unconditioned edge law with e uniform and u uniform subject to u M_e=1, Y=X+e, and Q the success-conditioned edge law. The rank failure probability is delta=exp(-Omega(r)) uniformly in e,u,p. The marginal density of Q0 on u relative to R is 2|O_u|/r in [3/4,5/4] for nonzero u, and zero for u=0. Thus expectation of a nonnegative bounded function of X,p under Q0 is at least 3/4 times its R expectation minus 3/4*2^-k, and success conditioning changes it by at most O(delta). Here row rank k=Theta(r). Write d0(g)=E_Q0[g(Y)-g(X)], d(g) for the conditioned version.

For each gate v distinguish two profiles:
 F_{v,u}(p)=E[g_v(X)|u,p], with independent Bernoulli p bits ON H_u and all other bits forced zero;
 F_v(p)=E_R[g_v(X)|p], a mixture over u.
Russo gives F_{v,u}'(p) equal to the sum of influences of the restriction on H_u. The derivative of the mixture is its average. On the fixed p interval both integrate to at most one (density-4 expectation at most four). This holds for all monotone functions and does not itself bound their outside critical-edge sensitivity. For a fixed u, p bounded away from 0,1, Friedgut's junta theorem applies to the genuine product space on H_u, giving an epsilon-approximant on exp(O(I/epsilon)) variables, with absolute constants on this p interval. No symmetry is needed for this ordinary junta theorem. Hatami's pseudo-junta extension concerns product spaces; Bourgain's coarse-threshold result supplies local influential configurations/boosters, not necessarily true certificates of the original monotone function. Friedgut's sharper graph-specific results have additional symmetry hypotheses. References at end.

Three problems with a direct import:
 (a) The restricted junta may depend on the entire u and p. The actual small monotone test cannot assume knowledge of u. In particular knowing the restriction on H_u does not determine the effect of a variable outside H_u.
 (b) For the averaged F_v, the law is not a full product on r variables. t-wise independence licenses comparison of small-support functions and previously proved DNF/AC0 classes, not general junta theorems for unrestricted monotone circuits on this mixture.
 (c) Even on a genuine product, exp(O(I/epsilon)) is polylog(r) only when I/epsilon=O(log log r) (as a sufficient guarantee from this bound). For I=O(1) and epsilon of order polyloglog(r)/r it gives no useful bound. Neither a junta nor a booster is automatically a globally valid short-certificate envelope.

Concrete failure of any lower-endpoint-profile-only argument: the matroid spanning predicate f_M (the target function, in uniform P with fixed description, NOT claimed to have polynomial monotone size) has F_{f_M,u}(p)=0 for every nonzero u, all p, since X is contained in ker(u). In particular the restriction has an exact zero-variable junta and zero influence. Under Q0 the entire lower profile equals that of constant zero exactly; under R the averaged profile is <=2^-k. But d(f_M)=1 on Q while d(0)=0. This example does not refute a theorem restricted to polynomial-size monotone circuits; it proves that the classical restricted influence/junta property alone cannot control the outside pivotal events. In particular linear-order finite independence of the mask is insufficient to transfer the full product theorem to this mixture without another hypothesis on the test class.

## 2. Sharp thresholds need not be narrow weight guards, even for small monotone circuits

Take two disjoint blocks B1,B2 each of size m=floor(r/2) (ignore at most one coordinate), a=ceil(3m/16), and
 g(x)=[|x_B1|>=a] AND [|x_B2|>=a].
This is a polynomial-size fan-in-two monotone circuit by ordinary cardinality computation.

Its auxiliary acceptance curve F(p) has a sharp transition at p0=3/8: each block weight has mean mp/2 and variance <=m/4 by pairwise independence of the selected bits under R at fixed p. At p<=p0-K/sqrt(r) the probability of acceptance is O(1/K^2) by Chebyshev on either block; at p>=p0+K/sqrt(r) the rejection probability is O(1/K^2) by the union bound over both. Thus every fixed central quantile transition has width O(1/sqrt(r)), with constants depending on the quantile. This is also a sharp threshold under Q0 conditional on p: given e, the mask on every other pair is fair and independent (t>=3), e is absent, and either block's mean changes by at most one. The same variance estimate holds up to constants, uniformly in e. Conditioning on success loses only exponentially small probability. No full independence across the entire r bits is used.

Nevertheless for ANY single probe set B of size >=beta*r, with beta>0 fixed, no representation of g as a width-o(r) strip probe on B exists on the full cube. Let b_i=|B intersect Bi| and assume b1>=b2, changing labels if necessary. A true input can minimize its B weight to
 m_true=(b1-(m-a))_+ + (b2-(m-a))_+
by taking a bits per block, outside B first, and ignoring the possible extra coordinate. A false input can have B weight at least
 m_false=b1+min(b2,a-1)
by taking all B1 and at most a-1 B2 bits. Since a<=m/2 for large m, min(b2,a-1)-(b2-(m-a))_+>=-1. Hence
 m_false-m_true >= min(b1,m-a)-1 >= Omega_beta(r).
Any lower guard of a probe representing g must be <=m_true, and its upper endpoint >=m_false; thus its width is Omega_beta(r). The unused extra bit cannot invalidate the lower bound on b1, since b1+b2>=|B|-1.

This is a counterexample to sharp-profile -> single exact narrow weight strip, not to the existence of a multi-probe representation: g itself is AND of two ordinary thresholds, so round 29 easily handles it. It also does not assert a signed lower bound for approximating g. It demonstrates that identifying a gate solely by its threshold sharpness cannot justify the pointwise guards required by the common-replacement theorem.

Additionally, even on a genuine product of h<=r free bits, the continuous density profile has intrinsic binomial smoothing. Differentiating the product probability gives
 F'(p)=Cov(g(X),|X|)/(p(1-p))
      <= sqrt(h)/(2 sqrt(p(1-p))).
This is Cauchy-Schwarz, using Var(g)<=1/4 and Var(|X|)=h p(1-p). Hence a fixed central acceptance transition needs density width Omega(r^-1/2) at p in [1/4,1/2]. The same derivative bound holds for the average of restrictions on H_u, by averaging. Thus even an optimally sharp *continuous density* transition cannot by its width alone supply the required polyloglog(r)/r shift. This is not a barrier to a narrow strip in realized weight (ordinary majority has zero-width crossing rank). The distinction motivates Section 5.

## 3. Coarse profiles do not imply short globally valid certificates

Take a fixed B of m=floor(t/4) coordinates, one separate raw bit x0, a=ceil(m/16), b=ceil(m/3), and
 g(x)=[|x_B|>=b] OR (x0 AND [|x_B|>=a]).
All the relevant mask variables fit in t, so under R at fixed p these bits have EXACT product Ber(z) law, z=p/2 in [1/8,1/4]. Both guards are exponentially concentrated at their typical values (lower true, upper false) uniformly in z on this interval. Thus F(p)=p/2+exp(-Omega(m)) where the error may have either sign. Moreover F'(p)=1/2+exp(-Omega(m)) with possibly either sign for the error: the derivative of each tail is a sum of at most m pivot probabilities, all exponentially small by Hoeffding away from its threshold (equivalently the derivative is m times a single Bin(m-1,z) mass). Thus the gate has a coarse, nontrivial acceptance curve of bounded total inside influence.

Every true input needs at least a B bits in a positive certificate: any certificate with fewer cannot force either threshold on the minimal completion. Every false input requires at least m-b+1 zero B bits in a negative certificate, because otherwise the maximal completion satisfies the upper guard. Both sizes are Theta(r). Hence the round-28 globally valid short-certificate envelopes are constant zero and one for every sublinear width; they cover none of this function's critical edges. The function is nevertheless exponentially close to x0 on R and Q (on the edge law an added bit alters the guard weights by at most one); it is a perfectly plausible signed approximant. This is only a refutation of a universal claim about actual semantic certificate sizes or globally valid short-certificate envelopes, not of arbitrary distributional local approximations. It illustrates the difference between a Bourgain booster and a true certificate.

## 4. A coarse polynomial-size gate that defeats high-accuracy polylog-width DNF/CNF approximation

We strengthen the quantitative issue beyond the preceding certificate example. There is a polynomial-size monotone g with F'(p)=O(1) uniformly on the sampling interval such that for EVERY fixed C>0, any monotone DNF or CNF h of width w<=(log r)^C (unlimited number of terms) satisfies
 E_Q |g(X)-h(X)| >= Omega(r^(-alpha)/max(w,ln r)),       (1)
where alpha=ln(16/3)/(2 ln 4) is strictly between 1/2 and 1 (approximately 0.604). This is asymptotically larger than (log log r)^D/r for every fixed D. Yet a single raw projection approximates its SIGNED discrepancy with error O(r^-3/2), up to exponentially small conditioning. Thus the example attacks the high-accuracy absolute-error use of coarse-threshold theory, and explicitly does not attack the requested signed version.

Construction. Choose disjoint sets: B of size m=floor(t/4); C of size L=ceil(ln(m)/(2 ln 4)); one coordinate x0 outside them. Define
 T=[|x_B|>=ceil(3m/16)], V=AND_{i in C} x_i,
 g=x0 OR (V AND T).
The whole support has size <=t for large r. This is a small monotone circuit. On R given p all support coordinates are exactly independent Ber(z), z=p/2. Therefore
 F(p)=z+(1-z) z^L Tbar(z),
 Tbar(z)=Pr[Bin(m,z)>=ceil(3m/16)].
On z in [1/8,1/4], z^L<=m^-1/2 and Tbar'(z)<=O(sqrt m) by the covariance bound of Section 2. Also L*z^(L-1)<=O(L/sqrt m). Differentiating gives a uniform O(1) upper bound on F'(p), and F(p)=z+O(m^-1/2). This is a coarse profile on the actual sampling interval. The same bounded-derivative conclusion holds for the Q0 lower curve: conditional on e outside the support the product formula is exact, and if e is in the support its coordinate is forced zero, giving either a zero trigger, the projection term absent, or a threshold on m-1 bits; all retain the same derivative bounds. We do not differentiate a rank-conditioned law.

Proof of (1). Set z0=3/16. Conditional on x0=0 and all C bits selected, g is exactly T. For fixed z this conditioning event has R probability (1-z)z^L. The residual mask bits after this conditioning remain (t-L-1)-wise independent unbiased: fix for analysis the actual mask and thinning coins of the L+1 conditioned bits and mix the resulting laws, using independence of their union with any <=t-L-1 other coordinates. Therefore T has exact product acceptance on B, and the restricted h has acceptance within epsilon<=r^-3 of its full product acceptance H(z). For the latter use Bazzi's theorem as quantified in round 28: a width-w DNF/CNF has at most (r+1)^(w+1) distinct monotone terms; t-L-1=Theta(r); after fixing independent thinning its term count only decreases. For fixed C, w=polylog(r), so the error O(m_terms^2.2*2^(-sqrt(t-L-1)/10)) is smaller than r^-3. This is why the proof works even when h depends on ALL r coordinates, not only those of g. The restriction to x0=0,C=1 is fixed, so the product H(z) is a single curve, not a different approximant at each z.

For any monotone DNF of width w, on an accepted product input every selected pivotal coordinate is in any contained term, so z H'(z)<=w H(z)<=w. For a CNF the dual statement gives (1-z)H'(z)<=w(1-H(z))<=w. Therefore both curves are 8w-Lipschitz on [1/8,1/4], even if their term/clause counts are enormous. Put W=max(1,w,ceil(ln r)). If H(z0)>=1/2, use the interval [z0-1/(32W), z0-1/(64W)]; on it H>=1/4 while Tbar=o(1) uniformly, by Hoeffding since m/W^2 tends to infinity. If H(z0)<1/2 use the symmetric upper interval, where H<=3/4 and Tbar=1-o(1). For sufficiently large r the difference between the restricted h's actual R acceptance and Tbar is at least 1/8 on the chosen interval, including the epsilon error. Jensen bounds conditional disagreement below by that acceptance difference.

Across either interval, z=z0+O(1/W), L=O(ln r), and L/W=O(1), so (1-z)z^L>=c z0^L=Omega(m^-alpha), since z0^ceil(ln(m)/(2ln4)) is within a constant of m^-alpha. Integrate over z uniform on [1/8,1/4] (density 8). The chosen interval has length 1/(64W). Thus E_R|g(X)-h(X)|>=c m^-alpha/W. Transfer to Q0 via the lower density bound on u!=0 from Section 1, subtracting exponentially small probability of u=0; then condition on success, again subtracting O(delta). As m=Theta(r), (1) follows. QED.

The proof also rules out fixed polylog-coordinate juntas as high-accuracy approximants, even nonmonotone ones: condition on the trigger, their product acceptance has derivative in absolute value at most O(number of their coordinates), by the covariance/score formula, and their joint mask law on those coordinates is exactly independent after the small conditioning. The same interval argument with W=max(number of coordinates,ln r) applies. This is a fixed approximant h independent of p, not a theorem against a different h_p chosen with full knowledge of p; no such extension claimed.

Why the example is EASY for signed accounting. For ANY monotone h depending on <=t coordinates, the following exact identity holds:
 d0(h)=(8/r)(H_h(1/4)-H_h(1/8)),                       (2)
where H_h(z)=E_Ber(z) h. Indeed only e inside its support can contribute; conditional on that e, all other support bits are exactly independent after thinning because their columns plus e fit in t. Sum product Russo derivatives over e, integrate z uniform on [1/8,1/4]. Consequently the difference of signed discrepancies of any two such functions is determined by the difference of their two boundary profile increments, not by their absolute disagreement over the interval. Apply (2) to g and x0 above. The extra term in H_g(z)-H_x0(z) is between zero and m^-1/2, so
 |d(g)-d(x0)|<=8/(r sqrt m)+O(delta)=O(r^-3/2).
The upper bound uses only the two boundary profiles; it is valid despite the quantitative absolute lower bound (1). It also proves that any localized g with two sufficiently accurate boundary-profile approximations has a correspondingly accurate signed comparison, without needing fine accuracy over every p. It does not imply that replacement is safe in an arbitrary downstream context with larger support than t.

The point of (1)-(2) is not to impose the absolute-error requirement rejected in round 21: it demonstrates concretely, in the coarse bounded-influence regime suggested by the user, why even classical structure theorems cannot be used with a naive n^-1 absolute approximation budget, and why a different signed invariant can be much cheaper. It gives no counterexample to the unrestricted scalar approximation lemma.

## 5. Common-chain crossing ranks: a signed replacement theorem without gate-count loss

We now give a structural positive theorem that uses the threshold viewpoint while removing the artificial binomial noise in continuous p. It works for arbitrary monotone DAGs, not just read-once circuits, provided the proposed gate approximants satisfy the stated joint rank-error condition.

Sample (u,e) under Q0, put h=|H_u|>=3r/8, then choose a uniform random permutation pi of H_u independently of p. Conditional on p, draw W~Bin(h,p) independently of pi, and use the first W positions of pi as X. This gives exactly the original thinning law (uniform within every weight). Y=X+e. After integrating p, for each integer j in [0,h],
 pi_h(j)=Pr[W=j|u,e]=4 integral_(1/4)^(1/2) binom(h,j) p^j(1-p)^(h-j) dp
         <=4/(h+1).
The last equality-bound is the standard beta integral on [0,1]. W remains independent of pi given u,e after integrating p.

For each gate v and b in {0,1}, define tau_v^b as the first rank j in {0,...,h} at which g_v accepts the first j positions of pi with e forced to b and all other outside columns zero. Use sentinel h+1 if it never accepts. A constantly true restriction has rank zero. Monotonicity gives tau_v^1<=tau_v^0. AND and OR act EXACTLY by
 tau_AND^b=max(tau_left^b,tau_right^b),
 tau_OR^b=min(tau_left^b,tau_right^b).
This remains true for arbitrary fan-out and shared subcircuits because all gates are evaluated on the SAME chain, with the SAME e state. At the output,
 d0(g)=E_(u,e,pi) sum_{j=tau_out^1}^{tau_out^0-1} pi_h(j).    (3)
The sum may be empty. Equivalently write C_h(a)=Pr[W<a|u,e] for integer a in [0,h+1]; (3) is E[C_h(tau_out^0)-C_h(tau_out^1)]. This is a paired crossing-rank identity, not an approximation to a continuous threshold curve.

Now select ANY fixed set of gate outputs to cut and replace by monotone functions of the raw inputs, possibly narrow probes or more general proposed approximants. These replacements are fixed independently of the sampled chain and its W (external randomness independent of the pair is allowed and may be averaged). Keep all other gates' operations unchanged, including every use of a replaced output. Write hat_tau_v^b for ranks of the replacement function at each cut vertex. Define two directional error charges on the common chain:
 M0=max_{v cut}(tau_v^0-hat_tau_v^0)_+,
 M1=max_{v cut}(hat_tau_v^1-tau_v^1)_+,
 with zero maximum for no cuts.
Here the original tau_v values refer to the original circuit, including ancestors of cut vertices; the cut replacement is the actual new output of that vertex, not a separate hypothetical substitution on each use.

Theorem:
 d(g)-d(gtilde) <= (32/(3r)) E[M0+M1]+O(delta).          (4)
In particular any construction with E[M0+M1]<=polyloglog(r) achieves the signed error bound with NO multiplicative gate-count/depth/fan-out factor. The maxima are one-sided: a gate's rank moving in the opposite direction need not be charged at that endpoint. This is a sufficient condition, not the claim that such approximants always exist.

Proof. For any fixed chain, min and max are coordinatewise monotone and commute with adding a common real scalar to every argument. By induction through uncut gates, tau_v^0<=tilde_tau_v^0+M0 and tilde_tau_v^1<=tau_v^1+M1; at cuts these hold by definition, at untouched inputs exactly. Thus the output inequalities have the same common charges; they are not summed across gates. Using C_h nondecreasing with discrete slope <=4/(h+1), the signed loss in (3) on this chain is
 C_h(tau_out^0)-C_h(tilde_tau_out^0)
   +C_h(tilde_tau_out^1)-C_h(tau_out^1)
 <= [4/(h+1)] (M0+M1).
Average and use h>=3r/8. Finally both g and gtilde are monotone so their d values differ from their d0 values by O(delta). This proves (4). QED.

The theorem uses joint crossing ranks under one random permutation, not independent marginal quantiles, so a small threshold width in F_v(p) does not establish its hypothesis. Replacements depending on the realized W or p may not satisfy the fixed-function hypothesis; in that case (3) for the modified output needs a new argument. Likewise an expectation bound on each individual gate's rank error does not imply a small expected maximum. The needed next lemma would control the maximum via a shared dense count statistic or via tail bounds with sufficiently small global failure, or use an output-relevance version of the maximum. The latter may be cheaper but no general construction is proved. Pure total-weight thresholds have deterministic ranks on this chain (up to the e offset); more general gates can fluctuate in their hitting ranks even if their F_v(p) curves are very sharp. This is a precise mechanism for connecting sharp-threshold theory to a genuinely signed approximation rather than treating width in continuous p as a number of flips.

## 6. Research status and next target

The literal proposed dichotomy is too strong if sharp gates are required to be single narrow exact strips, or coarse gates are required to have short globally valid certificates or polylog-width DNF/CNF absolute approximations at the desired n^-1 accuracy. Sections 2-4 provide small-circuit counterexamples. None refutes a more flexible signed sharp/coarse decomposition with multiple probes and distribution-dependent analysis. The conditional product theorem applies correctly on H_u, but cannot be used to infer outside sensitivity from a lower-endpoint profile alone (Section 1). Do not claim that finite independence is a substitute for symmetry or for a full product law in an arbitrary structure theorem.

Recommended precise next goal: construct a joint signed approximation in the crossing-rank representation, distinguishing sparse supported gates (exact boundary identity (2) and prior short-certified pivots) from dense gates whose transition ranks can be coupled to shared probe ranks with small directional maximum (4). A global theorem would require controlling the remaining mixed contexts; a high-accuracy absolute junta approximation is neither necessary nor generally available at the requested parameters. No universal dichotomy, poly(s) probe representation or B/B-prime completion is proved. The best unrestricted NOT budgets from earlier rounds are unchanged. Task C not initiated.

Literature checked:
- E. Friedgut, Boolean functions with low average sensitivity depend on few coordinates, Combinatorica 18 (1998), 27-35. Quantitative junta bound also stated in Keller and Lifshitz, Approximation of biased Boolean functions of small total influence by DNFs, https://arxiv.org/abs/1703.10116 and https://doi.org/10.1112/blms.12167.
- E. Friedgut with appendix by J. Bourgain, Sharp thresholds of graph properties, and the k-sat problem, JAMS, https://doi.org/10.1090/S0894-0347-99-00305-7.
- H. Hatami, A structure theorem for Boolean functions with small total influences, Annals of Mathematics 176 (2012), 509-533, https://annals.math.princeton.edu/2012/176-1/p09. Product-space/pseudo-junta theorem; not applied directly to the correlated mask.
- Bazzi, bounded independence fools DNF, used exactly as round 28, https://doi.org/10.1137/070691954.
- Round-21 low-width Lipschitz obstruction reused in the rare-trigger construction, not claimed as a new general DNF derivative theorem.
The counterexamples, conditional quantitative coarse-gate obstruction, and common-chain signed theorem are proved here. Standard ingredients (Russo, beta integral, min/max, covariance, Friedgut's theorem) are not claimed novel; academic priority of their particular application is unverified. No independent human/Lean verification or numerical experiment claimed.

## Auditor revision (2026-12-15, second AI audit, run 251)

Scope: whole file read line by line; Sections 1 to 5 audited step by step with exact tests (audits/scripts/audit_sharp_threshold_crossing_rank_pass1.py; details in audits/AUDIT_MONOTONE_HYPERPLANE_SHARP_THRESHOLD_CROSSING_RANK_CHATGPT.md). Not audited: the existence and properties of the round-22/23 matrices (hypotheses here), Bazzi's theorem (paper not opened; (1) is conditional on it), the theorems of Friedgut, Bourgain and Hatami (discussed, never used in a proof), the B-prime paragraph of the header, Section 6. No statement of the note was changed.

Verdict: second AI audit: no gap found. No GAP, no ERROR, five MINOR.

1. MINOR, Section 2: the Chebyshev bounds are 2/K^2 (1+o(1)) per block and need K sqrt(r) -> infinity (ceiling in a; shift of the mean by at most one under Q0).
2. MINOR, Section 2: the hypothesis "a <= m/2" is not needed for min(b2,a-1)-(b2-(m-a))_+ >= -1 (if b2 > m-a and b2 >= a the value is m-1-b2 >= -1; in the other cases it is >= 0).
3. MINOR, Section 4: for a junta on J coordinates the score formula gives derivative at most sqrt(J)/(2 sqrt(z(1-z))); the argument needs J <= t-L-1.
4. MINOR, Section 5: the step uses C_h(tau)-C_h(tilde tau) <= (4/(h+1)) (tau - tilde tau)_+; C_h is read as 1 beyond h+1. The inequality behind (4) holds chain by chain, before averaging.
5. MINOR, Section 5: the passage from d0 to d costs at most 2 delta/(1-delta) for any pair of [0,1]-valued functions; monotonicity is not used there. Identity (2) needs the support bound <= t (it fails for the AND of four dependent columns when t = 3).
