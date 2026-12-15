# Refined monotone NP-complete negation bound and separation of boundary-cover from fractional dual complexity

Author session: ChatGPT, round 13, 2026-12-06.
Status: proved quantitative lower-order refinement for explicit monotone NP-complete functions, exponential existential separation of boundary-cover and full fractional dual, and a concrete failed uniform-chain HALF-CLIQUE witness. Milestone B remains open. Read current main registry fbf11bd09dbc2394c86d3ec6ada1ed9e65235fc0, latent-state note f4e2e0f9336c11719b8d8f01c8771db45b585e1a, fractional dual 6811c569bbdb2e3842240905495283916a8834f0. Reuse R258 OR-transfer and the round-3 LP, without rederiving known core lower bounds. No numerical theorem ID or competing file edits.

## 1. Explicit monotone NP-complete family with sharper lower-order deficit

All logarithms base 2. Let L=log n and U=log L. Choose any positive integer-valued, polynomial-time computable function h(n) with h(n)->infinity and h(n)<=U eventually. (Polynomial time here is in n; computability is needed for the uniform NP-family claim.) Set
  r = a prime in [ceil(L^2 U^2 h(n)), 2 ceil(L^2 U^2 h(n))].
Bertrand's postulate supplies such a prime; choosing the least prime in this interval by trial division is polynomial time in n. Use the explicit Harnik-Raz function H_r with CKR's parameters k=Theta(sqrt r), c=Theta(sqrt r/log r), as in Cavalar-Kumar-Rossman arXiv:2012.03883v2, Theorem 2.19. The theorem gives
  log L_mon(H_r) >= c_* sqrt(r)/log r >= c_1 L sqrt(h(n))
for absolute constants c_*,c_1>0 and large n, since log r=Theta(U). The parameters of CKR are fixed absolute constants and can be computed uniformly. H_r is monotone, H_r(0)=0, and is in NP: guess c polynomial coefficients in F_r, evaluate at the k prescribed points, verify that at least k/2 distinct values occur and all corresponding input coordinates are one. This certificate has polynomial length and is checked in polynomial time.

Let N=floor(n/(2r)), allocate N disjoint r-bit blocks, and let w=floor(sqrt(n/4)). Allocate an additional disjoint binom(w,2)-bit graph block, which fits (N r<=n/2 and binom(w,2)<=n/8). Define
  F_n(x)= OR_{i=1}^N H_r(x^{(i)}) OR HALF-CLIQUE_w(z).
Ignore unused bits; define finitely many small lengths arbitrarily, e.g. constant 0. The family is explicit, monotone, single-output, and belongs to NP (guess an accepting block and its witness).

It is NP-hard under polynomial-time many-one reductions. Given a CLIQUE instance (G,k) on v vertices, with 2<=k<=v (other trivial cases may be mapped to a fixed yes/no instance), take n a sufficiently large fixed constant multiple of (v+1)^2 so floor(w/2)>=v and all blocks are defined. Fix all H_r inputs to zero, and pad G to a w-vertex HALF-CLIQUE instance by adding floor(w/2)-k universal clique vertices and filling the unused vertices with isolates. This uses at most w vertices since v<=floor(w/2). The padded clique predicate equals the original CLIQUE instance. The output length and uniform construction time are polynomial in v. Thus the language of F is NP-complete.

The same restriction of the graph block to zero leaves OR_N H_r. The already established R258 gives
  L_t(F_n)>=L_mon(H_r)-t
for t<=floor(log N). This proves
  log L_t(F_n) >= Omega(L sqrt(h(n)))
for t<=floor(log n-2log log n-2log log log n-log h(n)-C)
with an absolute constant C (floor and prime-factor overhead absorbed). In particular L_t=n^{omega(1)}. The all-length construction avoids prime input-length gaps by using r as the core length, not n.

For any efficiently computable diverging deficit d(n)>0, choose h(n)=max(1,min(floor(U),floor(2^{d(n)/2}))) with the exponential capped before evaluation. Then log h(n)+C<=d(n) eventually. This yields a family hard at t=floor(log n-2log log n-2log log log n-d(n)) whenever t>=0. For an explicit slow choice h(n)=max(1,ceil(log U)), the extra loss is log log log log n+O(1), and log L_t>=Omega(log n sqrt(log log log n)). All statements involving h refer to a chosen computable family; no claim that an arbitrary noncomputable diverging d defines a uniform family.

Comparison: Kardes arXiv:2612.00464v1 Theorem 3.2 proves log n-2log log n-(2+eps)log log log n using the same CKR seed and recursive majority. The sharper lower-order parameter follows already by replacing its fixed eps with a slowly growing computable multiplier; the OR version here is a simpler proof and explicit NP-complete construction. This is a modest refinement of the published stated bound, not a new leading coefficient or a new monotone core lower bound. R258 already gives the leading 2+o(1) loss. No claim of priority for this elementary parameter optimization. In particular this still fails milestone B, which needs an o(log log n) total deficit. The best HALF-CLIQUE-specific near-Fischer budget remains round 7; do not substitute the general NP-family result for CLIQUE.

## 2. Fractional boundary-cover LP and its exact relation to comparable witness pairs

For nonconstant monotone f on n bits let E_f be its oriented critical edges (x,y), with x<=y, |y|-|x|=1, f(x)=0,f(y)=1. For each g in M_s let a_g(e)=g(y)-g(x) in {0,1}. Assume all coordinate projections belong to M_s. Define fractional boundary cover
  B_s(f) = min sum_g w_g
  subject to w_g>=0 and sum_g w_g a_g(e)>=1 for all e in E_f.
This is the fractional version of the boundary-cover approach of Amano-Mar uoka (2005), Theorem 3.2 (quoted as Theorem 2.1 in Andrades arXiv:2611.41792v1). Neither the unweighted covering theorem nor the finite LP duality used below is claimed new.

By finite LP strong duality,
  B_s(f)=max sum_e v_e,
  v_e>=0, sum_e v_e a_g(e)<=1 for all g in M_s.
Equivalently
  1/B_s(f)=min_{D probability on E_f} max_{g in M_s} E_D a_g(e).
Indeed normalize an optimal dual v (its mass >=1), or scale any probability distribution by the reciprocal of its maximum test coverage. The maximum is positive because coordinate tests cover E_f. The min is attained by compactness. Let N,P be the lower and upper endpoint marginals of D. Then d_s(N,P)=0 by the comparable coupling, while d_s(P,N)=max_g E_D a_g. This gives the exact optimization problem for a one-bit comparable-coupling hard pair.

For the round-3 fractional complexity Lambda_s(f),
  B_s(f)<=1+Lambda_s(f).
Proof directly from the primal: f=sum a_g^+ g -sum a_g^- g, and each monotone g is nondecreasing along a boundary edge, so the positive coefficients alone cover the boundary. Their total mass is 1+sum a_g^- (zero functions omitted and evaluation at 1^n). Alternatively normalize optimal boundary dual v into a signed measure nu=sum_e v_e(delta_y-delta_x). For each test 0<=<nu,g><=1, and <nu,f>=B_s. Then mu=nu-(delta_1-delta_0) is feasible for the full dual, with <mu,f>=B_s-1. This is an explicit reduction from boundary witnesses to the full signed LP, not an assertion of a converse.

The same result holds for any comparable pair distributions with positive and negative endpoints, without unit Hamming distance: select any monotone path between each coupled pair and its unique f-critical edge. By monotonicity of each g, its increment across that edge is at most its increment across the original pair. Thus restricting comparable-pair optimization to critical edges loses no power for minimizing the maximal one-sided test coverage. This is NOT a reduction from arbitrary signed measures or noncomparable pairs.

Consequence: milestone B could be reached by B_{n^c}(f)>=n/(log log n)^C for every fixed c (uniform fixed C and eventual quantifiers), but the next theorem shows that this is potentially a much stronger demand than a full fractional witness. It is not logically necessary for milestone B.

## 3. Exponential separation of full dual and boundary cover

Theorem (existential, NOT explicit NP). There are monotone functions f_n such that B_s(f_n)<=2 at any test size s covering the two relevant Hamming weight thresholds, while Lambda_s(f_n)>=2^{n/2-o(n)} for s=n^{log n}, hence also for every fixed polynomial s large enough to cover the thresholds.

Proof. Let w=floor(n/2), M=binom(n,w). Independently assign a fair sign sigma_x in {-1,+1} to every input x of weight w. Define the monotone single-slice extension
  f(x)=0 for |x|<w; f(x)=(1+sigma_x)/2 for |x|=w; f(x)=1 for |x|>w.
Every critical edge crosses weight w or w+1, so thresholds T_w and T_{w+1} cover the entire boundary and B_s<=2. In particular any probability distribution on critical edges gives at least one of these thresholds coverage >=1/2.

Let nu=M^{-1} sum_{|x|=w} sigma_x delta_x. For a fixed Boolean test g, <nu,g> is the normalized sum of independent bounded centered random variables, so
  Pr[|<nu,g>|>eta] <= 2 exp(-M eta^2/2).
The number of syntactic fan-in-two AND/OR circuits of size <=s on n inputs, constants included, is at most Q=(n+s+2)^{C(s+1)} for an absolute C (enumerate two predecessors and gate type in topological order plus the output). Include the constant 1 test. Take eta=sqrt( 4 log_e(2 Q+2)/M ). With positive probability every test has absolute integral <=eta by union bound. For s=n^{log n}=2^{(log n)^2}, log Q=2^{o(n)} and M>=2^n/(n+1), hence eta=2^{-n/2+o(n)}. Fix signs realizing this event. The signed objective is
  <nu,f> = fraction of positive signs = (1+<nu,1>)/2 >=(1-eta)/2.
Normalize the total mass: nu0=nu-<nu,1> delta_0. This does not affect integrals against nonconstant monotone tests or f, because they all vanish at 0; constants integrate to zero. Define
  mu=(nu0-eta(delta_1-delta_0))/(2eta).
Every nonconstant monotone test then has integral in [-1,0], and constants have integral zero. Thus mu is a full dual witness with
  Lambda_s(f)>=<mu,f> >= ((1-eta)/2-eta)/(2eta) = Omega(1/eta)
           >=2^{n/2-o(n)}.
Choose one such sign assignment for each n. QED.

This proves that no reverse inequality bounding Lambda_s by a polynomial in B_s and n holds in general, even for monotone Boolean functions and even when the test size is superpolynomial. It explains why replacing the full LP by a boundary search would be an unjustified restriction. These f_n have arbitrary truth tables on the middle slice; their explicit uniform NP membership is NOT established. In fact their general circuit hardness follows from the earlier Fischer and fractional equivalence. This example is solely a separation of proof measures, not a solution of B or C. It does not establish a similar separation for explicit monotone P/NP families.

## 4. Test of a concrete critical-edge distribution for HALF-CLIQUE

Take a uniformly random ordering of the n=binom(m,2) graph edges. Let G_j be the first j edges in this ordering and T the first j such that HALF-CLIQUE_m(G_j)=1 (target k=floor(m/2), m large). Form N=G_{T-1}, P=G_T. This is an actual comparable unit-distance pair with target gap one, and vertex symmetry makes the added edge uniform among all n edges, hence each coordinate's discrepancy is exactly 1/n.

Nevertheless this distribution fails for the full monotone test class. Let a=ceil(16m), j_0=n-a (positive for large m). G_{j_0} is uniform with exactly a missing edges. For any fixed k-set, with K=binom(k,2),
 Pr[all its edges present] = binom(n-K,a)/binom(n,a)
                         <= (1-K/n)^a <= exp(-a K/n).
For all sufficiently large m, K/n>=1/5. A union bound over <=2^m sets gives Pr[F(G_{j_0})=1]<=exp(-Omega(m)). Thus T>n-a with probability 1-exp(-Omega(m)). Some t in {n-a+1,...,n} has Pr[T=t]>= (1-exp(-Omega(m)))/a=Omega(1/m). The small monotone weight threshold g_t=[|x|>=t] distinguishes P from N exactly when T=t. Consequently d_s(P,N)>=Omega(1/m) for polynomial test size s. The target B needs approximately polyloglog(n)/n, so a uniformly random maximal chain cannot supply the required witness for HALF-CLIQUE, despite optimal single-coordinate discrepancy. The argument generalizes to a fixed target k=Theta(m) with a constant depending on k/m. It does not rule out carefully nonuniform chains or noncomparable pairs; the separation theorem in Section 3 gives an independent reason not to restrict all efforts to comparable pairs.

## 5. Status and next research choice

New positive result: a sharper explicit monotone NP-complete budget than the fixed-epsilon statement of Kardes, using CKR rather than a new core. It does not improve the coefficient 2 and does not strengthen the HALF-CLIQUE-specific budget. New structural result: the exact comparable-pair LP is bounded by the full fractional LP, and can be exponentially weaker even at huge test size. A concrete low-drift uniform-chain construction fails for HALF-CLIQUE by concentration of the crossing weight. Continue to investigate general noncomparable/signed witnesses rather than reduce the entire problem to boundary coverage. Any attempt to use a single-slice arbitrary-label construction as an explicit NP lower bound would require a general circuit breakthrough; no such assumption or conclusion is made.

Literature checked in this round:
- G. Kardes, Nearly Optimal Negation Bounds for Monotone Boolean Functions, arXiv:2612.00464v1, Theorem 3.2 and Lemma 6.2, https://arxiv.org/html/2612.00464v1 . The nonmonotone saturation mechanism is not used here because it does not address B.
- B. Cavalar, M. Kumar, B. Rossman, Monotone Circuit Lower Bounds from Robust Sunflowers, arXiv:2012.03883v2, Theorem 2.19; original PDF pp.6,12-13 inspected, https://arxiv.org/pdf/2012.03883 .
- B. Andrades, arXiv:2611.41792v1, Theorem 2.1 / boundary cover and AI declaration, https://arxiv.org/html/2611.41792v1 . The cited v1 is still the accessible version; no claim against announced unpublished results.
- STACS 2026 Conditional Complexity Hardness: Monotone Circuit Size, Matrix Rigidity, and Tensor Rank, https://doi.org/10.4230/LIPIcs.STACS.2026.28 ; its stronger near-exponential monotone lower bound is conditional and not invoked.
- Amano and Maruoka 2005, DOI 10.1137/S0097539701396959 (boundary covering).
Priority of the full LP separation theorem as a specific formulation has not been exhaustively established. No human/Lean verification claimed. Task C not initiated. No manuscript overwrite.

## Auditor revision (2026-12-15, second AI audit, run 242)

Scope: whole file read line by line; Sections 1 to 4 audited step by step and rederived by hand, with tests (audits/scripts/audit_np_sharp_bound_boundary_dual_pass1.py: parameters and padding reduction of Section 1; the LPs B_s and Lambda_s solved exactly on 3 and 4 variables with both proofs of B_s <= 1 + Lambda_s; the witness of Section 3 against all monotone tests on 4 and 5 variables; exact law of the random chain for m = 4, 5, 6). Not audited: Section 5, the literature paragraph, the comparison with the cited papers. Cited theorems (CKR Theorem 2.19, Kardes, Andrades, Amano-Maruoka) were not read. Verdict: second AI audit: no gap found; Section 1 is conditional on the cited CKR bound and on R258. No statement above was changed. Details: audits/AUDIT_MONOTONE_NP_SHARP_BOUND_BOUNDARY_DUAL_SEPARATION_CHATGPT.md. Remarks:

1. Section 1: take L = ceil(log2 n), U = ceil(log2 L) to make "ceil(L^2 U^2 h)" exactly computable; nothing else changes. The constant C = 4 suffices; c_1 can be any number below c_*/2.
2. Section 1: h <= U is used only for log r = Theta(U). The registry row R258 has "- floor(log2 N)" in place of "- t"; immaterial.
3. Section 2: in "f = sum a_g^+ g - sum a_g^- g" the coefficients are the a_g, b_g of round 3, not the increments a_g(e). d_s(N, P) = 0 uses the constant test 1.
4. Section 2: B_s(f) <= n for every f (projections), so the demand B_{n^c}(f) >= n/(log log n)^C is the trivial maximum up to a polyloglog factor.
5. Sections 3 and 4: "test size covering the thresholds" means s at least the monotone circuit size of the weight thresholds used (O(n^2) elementary). Explicit value of the witness: (1 + <nu,1> - 2 eta)/(4 eta) >= (1 - 3 eta)/(4 eta); the circuit count holds with C = 4.
6. Section 4: K/n >= 1/5 holds exactly for m >= 15 and for even m >= 6; a = 16m < n needs m >= 34; then Pr[F(G_{j0}) = 1] <= exp(-2.5 m).
