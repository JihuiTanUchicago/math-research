# Sharp lower-order parameters and weight-localized fractional dual constraints

Author session: ChatGPT, round 7, 2026-12-06 UTC.
Status: two proved results below; milestone B remains open. No independent review prerequisite. Current main registry blob fbf11bd09dbc2394c86d3ec6ada1ed9e65235fc0; dimension-count note blob 18df3f5d48fd4e83726752856894a61ea8b14b2f; current manuscript blob 1999b9235c0f2148b961d1f5eb1bb7258e21271a. Reuse prior exact affine host (rounds 4/6), R257 transfer, fractional dual theorem and Kardes strip lemma. No competing R number assigned.

## 1. Lower-order refinement of the HALF-CLIQUE lower bound

All logs base 2. For every sufficiently slowly growing function h(m) with h(m)->infinity and h(m)<=log log m, set
 L=log m, U=log L,
 r=ceil(L^2 U^2 h(m)), k0=ceil(L U).
Here r is the small CLIQUE core's vertex count, and k0 its clique size. The core has a monotone circuit lower bound
 log L_mon(CLIQUE(r,k0)) >= Omega(L (log h)^2).
In particular this is omega(log m). The proof uses the full parameterized lower bound of Błasiok–Meierhöfer (CCC 2025, Corollary 13 and Theorem 14), not the fixed-delta Corollary 5.

Proof. Set alpha=beta=k0, p=r^(-2/(k0-1)),
 c=floor((k0-1) log h/(16 log r)),
 xi=r^(-4c), gamma=h^(-1/2).
For large m c>=1 and tends to infinity, log r=Theta(U), and c=Theta(L log h). For 2<=ell<=2c, the published Corollary 13 gives
 RCB(ell,p,xi)^(1/ell) <= C p^(-ell)(log(1/xi)+log ell)
                         <= C' r^(4c/(k0-1)) c log r.
Consequently
 (k0/r) RCB(ell,p,xi)^(1/ell)
 <= C' (k0 c log r / r) h^(1/4)
 <= C'' (log h) h^(-3/4) <= h^(-1/2)=gamma=o(1).
All constants absolute, and this is valid for any growing h within the specified range; we did NOT substitute a variable delta into a hidden asymptotic constant. Theorem 14 then gives size >=Omega(min{gamma^(-c), r^(-2c)/xi})=Omega(min{h^(c/2), r^(2c)}). Both terms have binary logarithm >=Omega(L(log h)^2) since log h<=log U<=log r. An exact CLIQUE(k0) solver qualifies for the distributional lower bound: on a uniformly planted bare k0-clique it accepts, and on G(r,p) the probability of a k0-clique is at most binom(r,k0)p^binom(k0,2)<=1/k0! by first moment. Thus exact CLIQUE rejects with probability 1-o(1), as required. QED.

Now take R=2r and target k=r. By the previously proved affine host theorem, R>=C log m and polylogarithmic implies existence of N>=c_* m^2/R^2 linear R-blocks with all k-cliques contained in a block, c_*>0 absolute. Inner monotone padding realizes CLIQUE(r,k0) from CLIQUE(R,k): add r-k0 universal clique vertices, then k0 isolates, so vertex count exactly 2r. The R257 transfer gives
 L_T(CLIQUE(m,k)) >= L_mon(CLIQUE(r,k0))-T
 for T<=floor(log N).
With n=binom(m,2),
 floor(log N) >= log n -4 log log n -4 log log log n -2 log h(m) -C0
for an absolute C0 (rounding harmless). Outer monotone padding transfers this bound to HALF-CLIQUE on w vertices by choosing m=floor(w/2), adding m-k universal clique vertices and w-m-(m-k) isolates. All log-input-size differences are O(1) and can be absorbed in C0. For arbitrary slow deficits expressed as functions of the final input length, choose h using that final length rather than the intermediate m, so no regularity of the slow function under constant scaling is needed.

Corollary. For any function d(n)->infinity, for all sufficiently large n=binom(w,2), HALF-CLIQUE requires superpolynomial size at
 T=floor(log n -4 log log n -4 log log log n -d(n)),
whenever T>=0. To see it, choose h=min{log log m, 2^(d(n)/4)}; this grows, and 2log h+C0<=d(n) eventually. If T is smaller than the constructed budget the same lower bound applies. For an explicit example choose h=log log log m, which gives
 T=floor(log n -4 log log n -4 log log log n -2 log log log log n -C1),
 and log circuit lower bound >=Omega(log m * (log log log log m)^2).
Careful: the last growth factor can be expressed more transparently as (log h)^2, which with h=log log log m indeed equals (log log log log m)^2.

This strictly refines the earlier fixed (4+eps) loss but does NOT improve its leading coefficient. The geometric packing is already optimal in order; this is a parameter optimization of the local monotone lower bound, not a solution to B. Source checked in original HTML: BM Corollary 13, Theorem 14, proof of Theorem 14 and Theorem 3 at https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/html/LIPIcs.CCC.2025.4/LIPIcs.CCC.2025.4.html .

## 2. Localized constraints on general signed witnesses

Reuse Lambda_s LP dual: mu is a signed measure on {0,1}^n, with -1<=<mu,g><=0 for every nonzero monotone Boolean g of size <=s (including constant 1). For nonconstant monotone f with f(0)=0 we may normalize total mass to zero by modifying mu at 0; all nonconstant monotone functions and f vanish there. Let W=|x|, T_j=[W>=j], and
 a_j=-<mu,T_j>, j=0,...,n+1,
 with T_0=1, T_{n+1}=0.
If s covers the polynomial-size thresholds, 0<=a_j<=1, a_0=a_{n+1}=0. Define
 q_w=<mu,f 1_{W=w}>, j=0,...,n.
The total objective lambda=<mu,f>=sum_w q_w, and the total weight drift B=-<mu,W>=sum_{j=1}^n a_j is in [0,n]. No support or sign assumptions beyond LP feasibility.

Lemma A (single-layer localization, works on partial support). Suppose a general circuit C_w agrees with f on all points of supp(mu) of weight w; its behavior elsewhere is arbitrary. Then at size s>=O(size(C_w)+n^2 log^2(n+2)), one has
 max{-a_w, a_{w+1}-1} <= q_w <= min{a_{w+1}, 1-a_w}.
Proof. Replace both polarities of each gate of C_w by AND/OR gates (dual circuit construction), with negative input literal NOT x_i replaced by the monotone threshold [sum_{j!=i} x_j>=w]. On the w slice this is exactly NOT x_i, so both C_w and NOT C_w have monotone simulators H^+, H^- there, with stated polynomial gate bound. Use monotone tests
 G^+ = T_{w+1} OR (T_w AND H^+),
 G^- = T_{w+1} OR (T_w AND H^-).
Outside the slice both equal T_{w+1}; inside, on the support, they equal f and 1-f. Thus <mu,G^+>=q_w-a_{w+1} and <mu,G^->=-q_w-a_w, since mu(W=w)=a_{w+1}-a_w. Apply the dual constraints to both tests, including when a test is identically zero. QED.

Consequences: (i) If all occupied weight layers have small general partial solvers, objective <= number of occupied layers (and, with all layers covered, <=(n+1)/2 by summing the average of the two upper bounds). This excludes any proposed large objective supported on few weight layers with easy partial labels, regardless of how many orbit types are mixed or how cleverly signs are chosen. (ii) If B=0 then every a_j=0, and q_w=0 on every layer with such a solver. In particular, for any general Boolean function F of size u, <mu,F>=0 whenever s>=O(u+n^2 log^2(n+2)), by exactly the same slice-simulator proof using F, NOT F. No monotonicity of F is needed in this last statement. Thus a zero-drift dual witness with positive CLIQUE objective immediately certifies a general CLIQUE circuit lower bound at that corresponding size. A family doing this for every polynomial s would already prove NP not in P/poly. This is not a claim that B itself implies C: B may have nonzero weight drift.

More general quantitative Lemma B (interval localization). For each interval I=[a,b], if its strip function G_I equal to 0 for W<a, f for a<=W<=b, and 1 for W>b has monotone size <=s, then
 a_{b+1}-1 <= sum_{w=a}^b q_w <= a_{b+1}.
This is immediate from <mu,G_I>=-a_{b+1}+sum_{w=a}^b q_w. Therefore for any partition of all weight levels into intervals for which the strip tests fit in size s, lambda<=sum of the boundary tail budgets a_{b+1}. In particular, if all clipped intervals of width <=D have such circuits, partition into intervals aligned to each of the D possible residues modulo D, clipping at 0,n. Each interior boundary j=1,...,n is used exactly once across all partitions, while a_{n+1}=0. Summing the inequalities gives
 D lambda <= B <= n.
This holds for arbitrary signed measures, not merely for the positive-weight stitching scheme of round 4. It is also the dual form of the exact strip identity of round 3. The local formulation additionally bounds signed objective on every individual interval and supports nonuniform choices of interval width.

If f has a general size-u circuit, Kardes Lemma 5.1 ensures the strip condition at s>=n^{D+O(1)}(u+1). For fixed D this is polynomial when u is polynomial. In particular for a hypothetical small general circuit, any B-target witness with lambda~n/h_n must have B>=D lambda for every fixed D once s exceeds the corresponding size exponent. This does NOT rule out h_n->infinity, and no growing-D strip bound at a fixed polynomial test size is assumed. If one tries to cancel the weight drift of a previously valid witness all the way to zero while retaining positive objective, the resulting witness would have to be strong enough to lower-bound general circuits directly.

## 3. A concrete necessary test for mixed-label cancellation

Suppose the earlier bare-clique versus dense-background witness is modified by adding arbitrary signed measures to cancel weight drift. Let lambda denote its final objective and B final drift. The meaningful target is the ratio B/lambda (drift cost per unit objective), not B=0. The strip constraints above require B/lambda>=D under the general-size hypothesis at appropriate s. Therefore an admissible target for B is
 lambda >= n/(log log n)^C,  B/lambda <= (log log n)^C
for a fixed C, rather than exact cancellation. In fact the second inequality is automatic from LP feasibility and the first, but explicit use of a_j and q_w provides a pointwise diagnostic: each interval with an easy strip solver has signed target mass <=1, and <= its right-end tail budget. Positive objective must be spread across sufficiently many hard or weakly canceled weight ranges.

The previous idea of combining a hard pair with its bit-complement dual does not reduce drift: if P,N witness f, then (1-N,1-P) are positive/negative for f^dual(x)=1-f(1-x), and their negative-minus-positive mean weight difference is exactly E_N W-E_P W. A complement-only construction thus preserves, not cancels, the positive drift direction. More complicated mixed-label compensators remain possible.

No construction of the required general signed dual witness at lambda=n/log^{o(1)}n is supplied here. The genuinely new positive theorem is the explicit lower-order refinement in Section 1; Sections 2-3 sharpen and localize existing weight obstacles, without treating C as an active task. Next checkpoint: search for partial-promise strip separators and candidate signed orbit distributions with small but nonzero drift, rather than attempting exact marginal equality. No claim of novelty for the elementary pseudo-complement operation or LP manipulations independent of earlier literature. The new quantitative lower bound is stronger than the current repository's fixed-epsilon statement; external priority relative to announced unpublished work is unverified. Latest searchable Andrades and Kardes records still expose their v1 preprints; no new version located in this round. No Lean or human verification claimed.

## Auditor revision (2026-12-14, second AI audit, run 225)
Scope: Sections 1 to 3 completely (every step rederived); the closing status and literature sentences not audited. No original text changed. No GAP and no ERROR found.
1. Section 1 is CONDITIONAL on Corollary 13 and Theorem 14 of Blasiok-Meierhoefer (CCC 2025) holding with absolute constants for alpha = beta = k0, c = Theta(L log h) and gamma = h^(-1/2) (paper not opened by the auditor; the form agrees with the statements (A1) to (A3) recorded for the round 5 note), on the affine host with k = floor(R/2) (Stevens-de Zeeuw, not opened) and on R257. The arithmetic was rederived: p^(-2c) <= h^(1/4); (k0/r) h^(1/4) c log r <= (1+o(1)) (log h) h^(-3/4)/16; the term h^(c/2) is the smaller one; p^binom(k0,2) = r^(-k0); both paddings; log N >= log n - 4 log log n - 4 log log log n - 2 log h - C0.
2. MINOR (Section 1): R257 as registered reads size >= L_mon(CLIQUE(R,k)) - floor(log N) for every budget T <= floor(log N); the displayed 'L_mon - T' should be read in this way. The difference is O(log m) and does not matter.
3. MINOR (Section 2): in the definition of q_w the index range 'j = 0, ..., n' means w = 0, ..., n.
4. Lemma A, consequences (i) and (ii), Lemma B and D lambda <= B <= n: no gap. The slice simulator (NOT x_i replaced by [sum_{j != i} x_j >= w], both polarities) was tested on random circuits with NOT gates; the two identities <mu,G+> = q_w - a_(w+1), <mu,G-> = -q_w - a_w and the count 'each boundary j = 1..n is used once over the D partitions' were verified in exact arithmetic for n = 4, 5, 6. The strip-size statement (Kardes Lemma 5.1) is external and was not opened.
5. Section 3: no gap (the complement dual keeps E_N W - E_P W).

Tests: audits/scripts/audit_sharp_parameters_weight_localization_pass1.py. Details: audits/AUDIT_CLIQUE_SHARP_PARAMETERS_WEIGHT_LOCALIZATION_CHATGPT.md. Verdict: second AI audit: no gap found, conditional as in item 1. Not PROVEN: AI audit only.
