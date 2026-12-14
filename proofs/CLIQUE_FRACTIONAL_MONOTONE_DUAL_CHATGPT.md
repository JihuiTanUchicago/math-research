# Fractional monotone decompositions and LP duality for negation-limited circuits

Author session: ChatGPT, round 3, 2026-12-06 UTC.
Status: exact negation-budget equivalence (up to polynomial size), LP dual, and strip identity proved below. Independent audit and priority review pending. No new asymptotic CLIQUE lower bound in this round; milestone B remains open.
Read current main registry (blob fbf11bd09dbc2394c86d3ec6ada1ed9e65235fc0), the prior nested-cut/rank-budget and greedy-block notes. Registry round 1139 has aligned R255-R258 with the first ChatGPT note; its Andrades arXiv identifier is a typo (correct: 2611.41792, not 2612.00464). Do not overwrite Claude's live registry.

## 1. Fractional monotone complexity

Let M_s be the finite set of nonzero Boolean monotone functions on n inputs computable by AND/OR circuits of at most s gates, including constant 1 and input projections. For f Boolean, define the linear program
  Lambda_s(f) = min sum_g b_g
  subject to f = sum_g (a_g-b_g) g pointwise, a_g,b_g>=0.
Assume s>=n for finiteness: the conjunctions on subsets of variables, including the empty conjunction, form a basis by Mobius inversion. Every nonzero monotone g has g(1^n)=1, so any feasible representation has positive coefficient mass = negative mass + f(1^n). The main application is nonconstant monotone f, where f(1^n)=1 and f(0^n)=0.

Theorem. For integers t>=0 and K=2^t:
(i) If L_t(f)<=u then Lambda_{3(t+1)(u+1)+2}(f)<=K-1.
(ii) If Lambda_s(f)<=K-1, then L_t(f)<=poly(n,K,s), with fixed absolute polynomial. In particular the number of NOT gates does not increase in either direction. Consequently for any sequence t(n)=O(log n), polynomial-size circuits with <=t(n) NOT gates exist iff the fractional mass is <=2^t-1 for some polynomial-size monotone component bound. A superpolynomial lower bound on L_t is equivalent to Lambda_s>2^t-1 for every fixed polynomial s=n^c eventually (with the same almost-everywhere versus infinitely-often quantifier conventions).

Proof of (i): By the nested-cut lemma, obtain monotone A_0=1>=A_1>=...>=A_K=0 and H_i agreeing with f on R_i={A_i=1,A_{i+1}=0}, size at most (t+1)(u+1). Set B_i=A_{i+1} OR (A_i AND H_i). The identity f=sum_{i=0}^{K-1} B_i - sum_{i=1}^{K-1} A_i holds pointwise. The negative mass is at most K-1 and all components have size at most 3(t+1)(u+1)+2. Zero components can be omitted. QED.

Proof of (ii): Let a=sum b_g<=K-1 and b=sum a_g=a+f(1^n)<=K. Write U=sum a_g g and V=sum b_g g, so U-V=f. A naive exact implementation could require exponentially many component functions; sparsification is essential.

Set eps=1/(100K), h=1-4eps. For each nonzero coefficient mass, sample independently J=ceil(C K^2 eps^-2 (n+1)) components with probability proportional to the corresponding coefficients. Replace U and V by the mass times the empirical average of the selected Boolean functions, denoted Uhat,Vhat. By Hoeffding and a union bound over the 2^n inputs and both sums, for sufficiently large absolute C, some samples satisfy |Uhat-U|<=eps/2 and |Vhat-V|<=eps/2 simultaneously on every input. Zero mass is represented by zero. Thus |Uhat-Vhat-f|<=eps, and 0<=Vhat<=a exactly. J=O(n K^4). Each threshold of Uhat or Vhat is an ordinary cardinality threshold of the corresponding J sampled outputs, computable by a polynomial-size monotone sorting network. No weighted-threshold theorem is needed, and real coefficients need not be encoded in the circuit: each resulting threshold is an integer cutoff.

Partition by i=floor(Vhat/h), with i=0,...,ell, ell=floor(a/h)<=K-1. The latter holds since a/h <= (K-1)/(1-1/(25K)) < K. Put A_i=[Vhat>=ih], for i=1,...,ell, with A_0=1,A_{ell+1}=0. Define H_i=[Uhat>=ih+1-2eps]. On region i, if f=0, Uhat<=Vhat+eps<(i+1)h+eps=ih+1-3eps, so H_i=0. If f=1, Uhat>=Vhat+1-eps>=ih+1-eps, so H_i=1. This is valid also in the final region since Vhat<(ell+1)h. The nested-cut converse computes f as OR_i (A_i AND H_i AND NOT A_{i+1}) with at most ceil(log(ell+1))<=t NOT gates using Fischer on the ell nonconstant boundary predicates. Total size polynomial in n,K,s (evaluate sampled components, threshold circuits, inverter and final OR). This proves (ii) even at the exact threshold K-1, not merely up to a constant factor. QED.

Remark: The existence of polynomial monotone circuits for weighted threshold functions is independently known (Beimel-Weinreb, CCC 2005 / IPL 2006), but would not by itself solve the exponential support issue. The proof above avoids that issue by sampling plus a strict margin.

## 2. Exact LP dual and equivalent distribution ratio

By finite LP strong duality, for s>=n,
  Lambda_s(f) = max_mu sum_x mu(x) f(x)
  subject to -1<= sum_x mu(x) g(x) <=0 for every g in M_s.
Here mu is an arbitrary real signed measure on the Boolean cube, not a probability measure. Proof: dual variable for each equality at x is unrestricted; a_g has cost 0, so <mu,g><=0; b_g has cost 1, so -<mu,g><=1. Feasible and finite by Section 1. This is an exact lower-bound certificate, not a relaxation of the fractional model.

For a nonconstant monotone f, we may impose sum_x mu(x)=0 without changing the optimum: add the needed mass at 0^n, since all nonconstant monotone g and f vanish there, and constant 1 then has integral zero. For probability measures P,N, let d_s(P,N)=max_g (E_P g-E_N g), including constant 1, so d_s>=0. Normalize the positive and negative parts of a nonzero zero-mass mu to P,N. It follows that
  Lambda_s(f)=max(0, sup_{P,N: d_s(P,N)=0, d_s(N,P)>0}
     (E_P f-E_N f)/d_s(N,P)).
Proof: any pair in the supremum gives a dual certificate mu=(P-N)/d_s(N,P). Conversely any nonzero zero-mass feasible mu has mu=c(P-N) with c>0 and c*d_s(N,P)<=1, so for a positive objective it is no larger than the ratio. If d_s(N,P)=0 as well, the monomial basis implies P=N and no nonzero witness exists. The pair P,N need NOT be supported solely on opposite f-levels; that constraint would lose generality.

Useful robust corollary: for arbitrary P,N, let alpha=d_s(P,N), beta=d_s(N,P), and Delta=E_P f-E_N f. If alpha+beta>0 then
  Lambda_s(f) >= (Delta-alpha)/(alpha+beta).
Subtract alpha*(delta_{1^n}-delta_{0^n}) from P-N. Every nonconstant monotone Boolean g integrates this correction to alpha; constants integrate to zero. Thus all corrected integrals lie in [-alpha-beta,0]. Divide by alpha+beta. Since f(1^n)-f(0^n)=1, the objective is as claimed.

For milestone B, it suffices to find for every fixed exponent c and all large n a pair P,N for HALF-CLIQUE (or another explicit monotone NP family) with Delta bounded below by a positive constant and alpha+beta=O((log log n)^C/n), where C is a fixed absolute constant independent of c (the multiplicative constant may depend on c). Then Lambda_{n^c}>=Omega_c(n/(log log n)^C) and the forward direction gives a superpoly lower bound at t=log n-O(log log log n). More precisely choose the deficit coefficient slightly larger than C to absorb c-dependent constants and floors. The construction of such distributions is OPEN. This criterion is weaker than demanding exponentially small two-sided indistinguishability, which would risk already implying general lower bounds.

## 3. Distributional chains are a special case, not the entire dual

For a chain of opposite-label P_i,N_i as in CLIQUE_NESTED_CUT_RANK_BUDGET_CHATGPT.md, put mu=sum_i(P_i-N_i), E=sum_i epsilon_i, H=sum_{i<M} eta_i. Then for any monotone g in M_s,
  <mu,g><=E,
  <mu,g>=E_{P_1}g-E_{N_M}g+sum_{i<M}(E_{P_{i+1}}g-E_{N_i}g)>=-1-H.
Subtract E*(delta_1-delta_0) and divide by 1+E+H. This is dual feasible and proves
  Lambda_s(f)>=(M-E)/(1+E+H).
Combined with Lambda_s<=K-1 this gives exactly M<=K-1+K E+(K-1)H, recovering round 2's theorem. A dual witness need not admit a decomposition into such a chain; no chain-decomposition theorem is assumed. In particular the LP formulation allows overlapping hard instances, branching, and signed cancellations.

Symmetry reduction: if f is invariant under an input-coordinate permutation group G, then there is an optimal G-invariant dual witness. Average mu over G; permuting coordinates preserves M_s and hence feasibility, while <mu,f> is unchanged. For CLIQUE, G=S_m acts by relabeling vertices; the dual measure can be specified by signed masses of unlabeled graph types. This does not reduce the number of constraints to symmetric monotone circuits (averages of nonsymmetric tests still need checking).

## 4. New exact strip identity and quantitative obstruction

Kardes arXiv:2612.00464v1, Lemma 5.1, verified from HTML in this round: if monotone f has general circuit size u, then F_{a,b}, equal to 0 below weight a, f on a..b, and 1 above b, has monotone size n^(b-a+1+O(1))(u+1). The bound is uniform in interval width, by the stated recursion (Dunne pseudo-complement criterion). We use the lemma as an input.

Let D>=1 be an integer and for w=1-D,...,n define g_w=F_{w,w+D-1}, with the interval clipped to [0,n] and the obvious constant values when outside. Each has monotone size <=n^(D+O(1))(u+1). At an input x of weight W exactly W of these functions are forced 1 by W>w+D-1; exactly D functions have W in their strip and equal f(x); the others are 0. Therefore
  sum_{w=1-D}^n g_w(x) = W+D*f(x).
Rearranging,
  f = (1/D) sum_w g_w - (1/D) sum_{j=1}^n x_j.
Hence
  Lambda_{n^(D+O(1))(u+1)}(f)<=n/D.
This is an exact fractional identity, not merely an inequality for a particular distribution. Through Section 1 it recovers the negation-saving scale of Kardes Theorem 5.2 and explains why no fixed positive fraction of n can be an asymptotic lower bound on Lambda for ALL polynomial component sizes when f is in P/poly.

In the special case P supported on f=1 and N on f=0, if alpha=d_s(P,N), beta=d_s(N,P) and s is large enough for the strip functions above, then
  E_N |x|-E_P |x| >= D-(n+D)alpha
  D <= n beta+(n+D)alpha.
Proof: take expectations of the strip identity, bounding each of its n+D differences by alpha; coordinate tests bound the reverse weight drift by n beta. Thus any near-indistinguishability construction with alpha+beta near 1/n must beat all narrow-strip simulators, not merely weight thresholds. For a chain with alpha_i extremely small and exact comparable links, the expected weight increase per hard transition is at least D-o(1). Telescoping with weight growth >=1 per link bounds chain length by roughly n/(D+1) for each D for which the strip circuits fit the test size. This is compatible with milestone B (D can be a constant depending on the circuit-size exponent) but rules out an attempted uniform constant-fraction chain against every polynomial size if f is in P/poly.

## 5. Concrete new test of candidate CLIQUE distributions

Let k>=3 and p=binom(k,2). Define the monotone circuit G: mark each vertex v whose degree is >=k-1; count edges whose two endpoints are marked and accept iff this count is >=p. All tests are monotone; size polynomial in m via cardinality thresholds. G accepts every graph containing a k-clique. If G accepts a k-free graph, there must be at least k+1 marked vertices (with at most k marked vertices, p edges among them imply a k-clique). By the degree-sum identity the graph then has at least (k+1)(k-1)/2=p+(k-1)/2 edges. Consequently for ANY positive clique distribution P and negative N, d_s(P,N)>=Pr_N[|E|<p+(k-1)/2] at polynomial s. A sparse bare-clique/near-clique negative pair cannot produce the required tiny discrepancy unless almost all negative mass lies outside that weight band. This is a limited negative control (not a general chain obstruction).

More broadly a candidate dual witness for CLIQUE should be symmetrized and tested against: all weight thresholds, strip predicates available under a small general circuit hypothesis, degree thresholds and edge-counts among degree-marked vertices, small subgraph-presence circuits. No candidate witness with the required asymptotic discrepancy has been proved. Do not claim otherwise.

## 6. Status / next checkpoint

Round 3 has converted B into an exact fractional optimization problem; unlike the chain criterion, the LP is necessary and sufficient up to polynomial size overhead with the SAME negation budget. New priority is constructing a dual witness using signed orbit masses, potentially with approximation-method bounds for nonsymmetric tests. The obvious single-layer and sparse planted/near-clique witnesses have concrete obstructions. The earlier 6+eps CLIQUE bound remains the strongest established quantitative theorem of our session, pending Claude audit. Kardeş and Andrades latest accessible records still show v1; no priority claim beyond dated repository records. Main manuscript not modified during concurrent review. Task C not initiated.

Sources: https://arxiv.org/html/2612.00464v1 (Lemma 5.1 and Thm 5.2); https://arxiv.org/abs/2611.41792 (Andrades); prior repo notes. Fischer inverter is used in the converse. All other statements proved above. No Lean formalization. No direct access to Claude session; this note is the handoff.

## Auditor revision (2026-12-14, second AI audit, run 221)

No original text was changed. Scope: whole file (84 lines); Sections 1 to 5 rederived. Not checked: Kardes Lemma 5.1 and Theorem 5.2, Andrades, Beimel-Weinreb (sources not opened); Fischer's inverter and the state-to-cut theorem are inputs.

Findings.
1. Sections 1 to 5: no gap found. In Theorem (ii) the Hoeffding step works with C >= 4; the argument does not need K to be a power of 2 and covers a = 0. Consistency check: with the class of all nonzero monotone functions, (i) and (ii) force Lambda(f) = the maximal number of 1 -> 0 changes of f along a chain (Markov's parameter); confirmed by exact linear programming for all 256 functions of 3 variables.
2. MINOR (Section 3): the dual argument recovers inequality (2) of round 2 only for nonconstant monotone f (the direct proof of round 2 holds for every Boolean f), with Lambda taken at component size 3s + 2 where s bounds M_K(f).
3. MINOR (Section 4): the size bound of the strip functions is quoted from Kardes Lemma 5.1, which the auditor did not open. It can be replaced by R262 of this repository (Theorem BAND, MILESTONE_B_FILTERS_CLAUDE.md Section 12): a monotone circuit G of size (n+1)^(D-1) (2u + O(n^2 log n)) agreeing with f on D consecutive slices, and F_{a,b} = (G AND Th_a) OR Th_{b+1}. With this, Section 4 is internal to the repository.
4. MINOR (header and Section 4): this note gives arXiv 2612.00464 to Kardes and 2611.41792 to Andrades; LITERATURE.md and the registry note of round 1139 give 2612.00464 to Andrades. Not resolved by the auditor.
5. Section 5: the bound p + (k-1)/2 is attained (exhaustive, m = 5, 6: (m,k) = (5,3), (6,3), (6,5)).

Tests: audits/scripts/audit_rank_budget_fractional_dual_pass1.py (T4 to T8; exact rational simplex). Details: audits/AUDIT_CLIQUE_FRACTIONAL_MONOTONE_DUAL_CHATGPT.md. Verdict: second AI audit: no gap found; Theorem (ii) conditional on Fischer's inverter, Section 4 on a strip simulation (R262 or the external lemma). Not PROVEN: AI audit only.
