# Round 67: Anchor rigidity and an exact factor-two border-strength gap

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: proved a restricted linear factor-map classification over F2, a lift-preserving anchor obstruction, a contraction-based border-strength lower bound, and an explicit family of exact strength 2t and border strength t whose degenerations enter the R66 fixed generic chart. The inverse has an explicit first-order pole. No general worst-case algorithm, class separation, or theorem that all anchor reductions fail. Only this new CHATGPT file is added.

## 1. Scope and literature

Read current MASTER.md (d91efa910d33bc95800695a170aa429297d9133d), selected registry entries (7b20318338ea3ec9f6570c5774f788d340696acb), ADDITIVITY_HIGH_RANK.md (7662245b480ce10dcd8f735faec597d52da0f1f8), and R66 (ab857211d434836624f7a94380097e55915a19aa). R028 already establishes additivity with sufficiently high-rank disjoint anchors; we do not claim it as new or rely on its conditional sharpened bound. R007/R008 remain pending audit. R63's cubic divided-power theorem and R66's explicit reconstruction chart are used; their required field extension details are given below. The user's working assumption VP_F2 != VNP_F2 is retained, but none of the main results here requires it. Do not infer a Boolean separation.

Related literature: Westwick, Linear Transformations on Grassmann Spaces III, https://www.tandfonline.com/doi/abs/10.1080/03081087408817069 ; Additive decomposability preserving maps between exterior powers of vector spaces, Linear and Multilinear Algebra 73 (2025), https://www.tandfonline.com/doi/full/10.1080/03081087.2024.2382977 . Their abstract records establish that classification of decomposability preservers is classical; we give an elementary special case starting from the different hypothesis of product-kernel compatibility. No claim that the resulting Grassmann-space classification is new. An Algorithmic Proof of Kruskal's Tensor Decomposition Theorem, ICALP 2026, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2026.31 , concerns a distinct tensor model and illustrates the distinction between unique-decomposition conditions and worst-case hardness. Faster & Deterministic FPT Algorithm for Worst-Case Tensor Decomposition, ICALP 2025, https://drops.dagstuhl.de/storage/00lipics/lipics-vol334-icalp2025/html/LIPIcs.ICALP.2025.28/LIPIcs.ICALP.2025.28.html , concerns tensor rank over other input domains. These are related literature records, not theorems transferred to exterior strength. Border rank and nonclosed rank loci are classical phenomena; the explicit exterior strength family and its intersection with the particular R66 chart are the present contribution. No exhaustive priority check, no independent full proof audit of the cited works.

## 2. An obstruction for anchors that preserve all lifts

Let V=X direct-sum Y, E_X=Lambda^2 X, and let i:E_X->Lambda^2 V be the inclusion. Write L_t(Q) for the set of bivectors of rank <=2t mapping to Q under exterior multiplication mu.

Lemma A. For any injective linear map L:E_X->E', any linear M on quartic spaces satisfying mu' (Lambda^2 L)=M mu_X, any fixed bivector H of rank <=2s with mu'(H)=P, and any Q, the affine transformation

    T -> (Lambda^2 L)(T)+H

injects L_t(Q) into L_(t+s)(M Q+P).

Proof. Exterior square of an injection is injective, translation preserves distinctness, and applying the displayed compatibility yields the desired product image. Alternating rank is invariant under injective embedding of the support and subadditive under addition, so the rank is <=2t+2s. QED.

This includes coordinate padding, arbitrary invertible coordinate changes (even selected as a function of the input Q), disjoint anchors, overlapping fixed additive anchors, and any injective linear factor embedding compatible with the product kernel. It does not cover arbitrary nonlinear reductions, transformations whose choice depends on the unknown lift, or a budget strictly smaller than t+s.

Explicit obstruction. With Q=x1 x2 x3 x4 and t=1, the three distinct rank-two lifts (x1 x2) wedge (x3 x4), (x1 x3) wedge (x2 x4), (x1 x4) wedge (x2 x3) are all valid over F2. In fact R64 counted 336 rank-two lifts in dimension four. Any transformation as in Lemma A preserves at least three valid lifts. R66's chart requires exactly one bounded-rank lift for every YES instance, so no such transformation with that budget can land in the chart for all inputs. This conclusion requires neither NP-hardness nor strength additivity. Even if the anchor has exact additive strength, as in R028, nonuniqueness is preserved.

A second obstruction uses the observable mixed rank in R66. At any actual rank<=r=2t image with one split X of dimension p and rank Q31=rp, the vectors y_(i,j) in R66's proof are all independent. For each nonzero A=sum lambda_i A_i in the recovered support U, its mixed X-to-Y matrix has p independent columns: a dependence among the columns would be a relation among the rp independent y_(i,j), with at least one nonzero lambda_i. Hence rank A >=p (the rank of a submatrix is a lower bound on the full alternating matrix rank). In particular every rank-two direction of U is excluded for p>2. This is independent of which X is chosen, because alternating rank is coordinate invariant. For a disjoint anchor T+H with rank exactly 2(t+s), its support contains the original support, so any low-rank direction in the original survives. If its rank is lower than the target budget, rank Q31 cannot reach the target at all. The R66 fixed chart has p=4r. Thus simply adding large independent anchors and randomly rotating variables does not turn a decomposable-factor input into an observable generic instance.

As a complexity diagnostic, a deterministic many-one reduction from SAT to strength such that every YES image has exactly one bounded-rank lift and every NO image none would imply NP=UP (guess the uniquely encoded bivector and verify mu and rank). If the images also satisfy the ambient R66 pivot promise, its deterministic algorithm gives P=NP directly. Neither argument proves impossibility of arbitrary reductions. Randomized isolation and reductions not preserving all witnesses remain distinct possibilities.

## 3. Rigidity of product-compatible linear factor embeddings

Let V and V' be binary vector spaces, dim V=n>=7. Let L:Lambda^2 V->Lambda^2 V' be linear and injective, and suppose there exists M:Lambda^4 V->Lambda^4 V' with

    L(A)L(B)=M(AB) for all A,B in Lambda^2 V.               (1)

This is the natural condition that a replacement of the unknown factors be computable from their known quartic sum, independent of the choice of decomposition. We only classify this specified hypothesis, not all strength-preserving quartic maps.

Lemma B. For a nonzero quadratic C on an N-dimensional characteristic-two space, if rank C>=6, the kernel of multiplication C:Lambda^2 V'->Lambda^4 V' has dimension one; if rank C=4 it has dimension five.

Proof. Put C=sum_(j=1)^k p_j q_j by alternating normal form, k>=2, and split off the unused coordinate complement. On the support, cross monomials with one variable in each of two distinct pairs, multiplied by C, produce terms with those two singleton pairs and one other full pair. Such a full pair is available for k>=3; the monomial identifies the source cross term. Thus no nonzero cross term is in the kernel for k>=3. Diagonal terms sum b_j p_jq_j map to coefficients b_i+b_j; the kernel there is the line K C. For k=2, multiplication within the four-dimensional support maps its six-dimensional second exterior power onto a one-dimensional space, hence kernel dimension five. Multiplication on degree one in the support is injective for k>=2, as each basis generator has an opposite full pair available, producing identifiable triple terms. Consequently the cross terms between support and complement are injected. Terms supported in the complement are injected by tensoring with nonzero C. The different complement multidegrees prevent cancellations across these pieces. QED.

For any nonzero decomposable A=x wedge y in Lambda^2 V, the (n-1)-dimensional space x wedge V is annihilated by A. By (1) its injective image under L is annihilated by L(A). Since n-1>5, Lemma B forces rank L(A)=2, i.e. L preserves decomposability. This deduction from multiplication compatibility is the important extra step; it does not assume preservation of Grassmann points in advance.

Theorem C. Under (1), either M=0 and the image of L lies in a common star v wedge V', or L=Lambda^2 g for a linear injection g:V->V'. In the latter case M=Lambda^4 g.

Proof. Use the following elementary Grassmann-space fact: a vector subspace of Lambda^2 V' of dimension >=4 all of whose nonzero elements are decomposable is contained in a common star v wedge V'. Indeed any two distinct associated two-planes intersect, since the sum of decomposable bivectors from disjoint planes has rank four. Fix two planes meeting in a line l and spanning a three-space H. If a third plane lacks l, its intersections with the first two are distinct lines, hence it lies in H. Every other plane must meet all three, so it too lies in H: a plane outside H meeting the first two must contain l and intersect H exactly in l, and would miss the third. Then the bivector subspace has dimension at most dim Lambda^2 H=3, contradiction. Thus every plane contains l. This also proves uniqueness of the common line for dimension >=4.

For each coordinate basis vector e_i of V, L(e_i wedge V) has dimension n-1 and consists of decomposable bivectors. Let v_i denote its common nonzero star generator (unique over F2). If all v_i coincide, the image lies in one star, all its products vanish, and M=0 because products span Lambda^4 V. Otherwise no two v_i coincide: if v_i=v_j and v_k differs, the independent vectors L(e_i wedge e_k),L(e_j wedge e_k) would both lie in the one-dimensional intersection of the two distinct stars, contradiction. Hence the v_i are pairwise distinct and

    L(e_i wedge e_j)=v_i wedge v_j,

since the intersection of distinct stars is exactly that line, and F2 has no nontrivial scalar. For fixed i the n-1 displayed wedges are independent, which forces the v_j modulo v_i to be independent, and thus the full v_i list independent. Define g(e_i)=v_i. The basis equality gives L=Lambda^2 g; (1) on basis quartic products gives M=Lambda^4 g. QED.

Over larger characteristic-two fields the same argument forces preservation of decomposable bivectors, but scalar compatibility in the full classification is not asserted here. n>=7 is a sufficient hypothesis for the elementary annihilator argument; no claim about n<=6. The trivial common-star case cannot give a faithful quartic embedding. An induced injective variable embedding preserves strength by inclusion and projection onto its image (extend a linear left inverse to the exterior algebra), and preserves quadratic ranks. It cannot cure the low-rank directions identified above. Thus the most straightforward product-compatible injective linear factor inflation, with or without additive anchor, supplies no genericization mechanism. No classification of affine factor substitutions with nonzero factor offsets, noninjective maps, or nonlinear encodings is claimed.

## 4. Border strength and a universal contraction lower bound

Work over the algebraic closure K of F2, V=K^n. Define X_t as the rank<=2t bivector cone, Y_t=closure(mu(X_t)). For Q define border strength bsigma(Q)=min{t:Q in Y_t}. This is a geometric closure, NOT strength computed over a larger finite field, and not a claim of existence of an actual decomposition.

We use characteristic-two cubic divided powers gamma_j(H), defined for a homogeneous cubic by the coefficient of u^j in the product over its squarefree monomials (1+u h_I x_I). The same definition and proof as R63 work over any characteristic-two field K: addition follows from squares of monomials being zero; equivariance follows by diagonal scalings, permutations, and transvections generating GL(V). A transvection splits a cubic monomial into terms sharing two variables, whose product is zero. Therefore gamma_j(lB)=0 for j>=2 for a linear l and quadratic B, by changing basis to make l a coordinate. For quadratic products AB the even-degree integral universal-coefficient identity gamma_j(AB)=j! gamma_j(A)gamma_j(B) gives the same vanishing for j>=2. No odd-degree division over the integers is needed.

Theorem D. For every covector v in V*, and every Q in Y_t,

    gamma_j(i_v Q)=0 for j>2t.                             (2)

Consequently bsigma(Q)>=ceil(h_gamma(i_v Q)/2).

Proof. On actual images write Q=sum_(i=1)^t A_i B_i. The contraction is sum of 2t cubics (i_v A_i)B_i and A_i(i_v B_i). Each has all higher divided powers zero, so additivity gives (2). Every coordinate of the left side is an ordinary polynomial of degree j in Q's coordinates for fixed v. Thus it vanishes also on the Zariski closure. QED.

For comparison, R63 proves sigma(aT)>=h_gamma(T), when a is an independent coordinate and T is a cubic in the complementary coordinates. The proof uses the zero relation among the quadratic parts not involving a. It extends verbatim over K using the equivariance and identities above: write aT=sum_(i=1)^s(A_i+a l_i)(B_i+a m_i), then sum P_i=0 for P_i=A_i B_i and T=sum(l_i B_i+m_i A_i). In a product of j>s selected slices, partition pair indices into I both, J one, K0 none. Then |I|>|K0|. Apply gamma_|I| to sum_(i in I)P_i=sum_(h in J union K0)P_h, using gamma_j(P_i)=0 for j>=2. Every resulting product on the right contains a P_h with h in J, annihilating the selected single slice at h because the repeated quadratic squares to zero. Hence every j-slice term vanishes, proving the bound over K. This includes the original F2 bound and is independent of R007/R008. It is twice as strong as (2) for aT at the actual, non-border level.

## 5. Exact factor-two gap and explicit curve into the R66 chart

Theorem E. For every t>=1 and n>=6t+1 there exists an explicitly defined binary quartic Q_* with

    sigma_K(Q_*)=sigma_F2(Q_*)=2t,    bsigma(Q_*)=t.

Moreover if n>=48t^2+28t, there is an explicit polynomial curve q(lambda) of degree <=3 in lambda, defined over F2, with q(0)=Q_*, whose generic points lie in the exact fixed R66 reconstruction chart for budget t. Its unique rank<=2t lift as a rational function of lambda has a first-order pole at lambda=0, with residue a specified nonzero rank-2t kernel element.

Proof. Choose independent coordinates a,b_i,c_i,d_i,e_i,f_i,g_i for i in [t]. Put

    A_i^0=a b_i, B_i^0=a c_i, C_i=f_i g_i, D_i=d_i e_i,
    Q_*=a sum_i (b_i d_i e_i+c_i f_i g_i).

The cubic S in this expression is the sum of 2t pairwise disjoint cubic monomials. Its gamma_(2t) equals their nonzero full product. R63's bound gives sigma_K(Q_*)>=2t, and the displayed 2t elementary products give equality over both K and F2. By Theorem D, using the covector that evaluates to one on a and zero on the other coordinates, bsigma(Q_*)>=t.

For lambda!=0, consider

    q_0(lambda)=sum_i (A_i^0+lambda C_i)(B_i^0+lambda D_i)/lambda
               =Q_*+lambda sum_i C_i D_i.

There is no pole in this polynomial expression, because A_i^0 B_i^0=0. For each nonzero lambda it has strength <=t, so Q_* belongs to Y_t. Thus its border strength is exactly t. Note that Q_* has no actual t-product decomposition even over the algebraic closure, so Y_t strictly contains the actual image. This already yields an unbounded additive gap t and a ratio exactly two.

For the stronger chart statement, choose the explicit R66 reference factors R_1,...,R_(2t) in the same ambient coordinate space; no need that their supports be disjoint from the previously chosen a,b_i,... coordinates. Define

    E_i=R_(2i-1)+A_i^0+C_i,
    F_i=R_(2i)+B_i^0+D_i,
    A_i(lambda)=A_i^0+lambda C_i+lambda^2 E_i,
    B_i(lambda)=B_i^0+lambda D_i+lambda^2 F_i,
    q(lambda)=lambda^(-1) sum_i A_i(lambda)B_i(lambda).

The constant numerator is zero, the coefficient of lambda is Q_*, and the numerator has degree at most four, so q is polynomial of degree <=3. At lambda=1 it is exactly the reference quartic mu(sum R_(2i-1) wedge R_(2i)), because coefficients are binary and 1+1=0. The finite fixed chart certificate of R66 is a product of nonzero polynomial pivot numerators/denominators, and is nonzero at this reference point. Its pullback along q is a nonzero univariate polynomial. Thus all but finitely many lambda in K belong to the ambient pivot chart; for nonzero such lambda they are actual images of rank<=2t, so by R66 are in its unique recovery locus. In particular their strength is exactly t (the full Q31 rank condition excludes shorter decompositions). This uses an infinite algebraic closure, not a claim that a random binary lambda succeeds.

The rational lift along the curve is forced by uniqueness to be

    T(lambda)=lambda^(-1) sum_i A_i(lambda) wedge B_i(lambda).

Its residue at zero is

    H=sum_i (a b_i) wedge (a c_i).

These 2t quadratic factors are independent, so rank H=2t, H!=0, and mu(H)=0. All remaining terms of T(lambda) are polynomial in lambda. Therefore the pole is exactly first order, and its leading term disappears after applying mu. Equivalently, if the inverse had a finite limit, polynomial rank equations and mu would give an actual rank<=2t lift at Q_*, contrary to sigma_K(Q_*)=2t. The rational inverse cannot be regular at this boundary point. QED.

This example concerns exact strength versus border strength; it does NOT prove a universal upper bound sigma<=2 bsigma or classify all boundary points. The factor two is exact on this family only. The curve is explicitly tailored to this example and the fixed R66 witness, not a genericization procedure for arbitrary Q.

## 6. Consequences for worst-case reductions and interpolation

The usual geometric inference 'generic yes along a polynomial curve implies yes at its endpoint' is false for actual strength, even when the generic lift is unique, polynomial-size rationally computable, and the curve has degree three. It is true only for membership in the closure Y_t. Accordingly, interpolating a generic recovery circuit as if its values were polynomial and pole-free is invalid. Even knowing the whole rational lift on the curve does not give an actual endpoint lift within the budget: the nonzero kernel residue explains the escape to infinity.

The obstruction is not a complexity-theoretic impossibility for all reductions. Algorithms may detect poles and handle the exceptional point separately, use multiple curves, change the parameter, introduce nonlinear gadgets, or deliberately isolate one witness rather than preserving all. No proof that these are hard in general. Conversely a polynomial-size circuit for the defining equations of Y_t (if obtained) would not by itself decide actual strength. R66's ambient-chart membership algorithm remains exact; the present q(0) must fail some pivot condition because it belongs to Y_t but is not an actual image.

Under VP_F2 != VNP_F2, R65 still establishes hardness of a high divided-power coefficient. It does not make the pole residue hard: on our explicit curve that residue is the simple H above. This is an additional negative control against confusing generic algebraic hardness with an arbitrary Boolean lower bound. The present results do not depend on the assumption, do not invoke NP=UP or NP-hardness as premises, and do not prove P!=NP. A deterministic worst-case-to-R66-chart reduction would solve the strength decision problem; the natural lift-preserving and interpolation classes tested here do not supply it.

## 7. Exact finite checks

Executed sparse F2 exterior arithmetic in JavaScript BigInt for t=1,2,3, using the actual R66 reference construction and the polynomial coefficient expansion of sum A_i(lambda)B_i(lambda). Verified zero constant numerator, the prescribed Q_* as the linear coefficient, q(1)=reference quartic, and the nonzero top cubic divided power (product of its disjoint monomials).

| t | n | counts of monomials in q's coefficients (degrees 0,1,2,3) | reference quartic monomials |
|---|---|---|---|
| 1 | 76 | 2,59,55,967 | 913 |
| 2 | 248 | 4,215,208,6219 | 5906 |
| 3 | 516 | 6,468,459,19202 | 18435 |

These checks validate the explicit polynomial identities at the tested dimensions, not the full generic chart along the curves or independent enumeration of minimal strength. Exact strength and border strength follow from the proofs above. No standalone experiment file, external expert review, proof assistant or full implementation of pole handling.

## 8. Audit and decision

| Claim | Status |
|---|---|
| Injection of bounded lifts under compatible linear map plus anchor | proved |
| All such anchor maps reach R66 chart | refuted by monomial with multiple lifts |
| Full mixed observability implies minimum factor-space rank >=p | proved |
| Product-compatible injective binary factor embedding classification (n>=7) | proved, Grassmann classification itself classical |
| Contraction divided-power lower bound for border strength | proved |
| Explicit sigma=2t, bsigma=t over algebraic closure | proved |
| Degree-three curve enters fixed R66 chart generically | proved |
| First-order pole with explicit rank-2t kernel residue | proved |
| Universal bound sigma<=2 bsigma | not established |
| Nonlinear or isolating worst-case-to-generic reduction | open |
| P vs NP | OPEN |

A: no class-separation claim; the only direct algorithmic implication would need a new worst-case reduction. B: simple monomial and explicit disjoint cubic matching examples; pole is itself easy to compute. C: all transformations explicitly polynomial-dimensional, no free closure-membership or symbolic oracle. D: actual rank vs border rank, lift preservation vs isolation, and rational vs polynomial interpolation carefully separated. E: limited classical preserver and recent decomposition literature checked, no novelty certification. F: n>=7, F2 vs K, ambient chart vs actual image, rank budget and degenerating parameters explicit. G: new exact factor-two gap and precise obstruction rather than threshold optimization.

Decision: close the general additive-anchor and product-compatible linear factor-inflation strategy as a route to R66 genericization. The more promising bounded next algebraic question is to characterize the boundary by low-rank kernel residues and determine whether the factor-two example is extremal or larger actual/border gaps exist. This has standalone mathematical value but is not a demonstrated P vs NP route. For the class separation itself, avoid expanding another restricted model unless a concrete transfer or genuinely new algorithmic mechanism is identified. Retain VP_F2 != VNP_F2 as an authorized working assumption, but do not infer P!=NP from it. No edit to MASTER, registry, Claude files, or automation.

## Auditor revision (2026-12-14, second AI audit, run 233)
Scope: whole file read line by line; Sections 2 to 5 (Lemma A, the two obstructions, Lemma B, Theorem C, Theorem D, the round 63 bound over K, Theorem E) audited step by step and rederived by hand, with numerical tests over F2. Not audited as proofs: Section 1 (literature, no paper opened), the commentary of Sections 6 and 8, the sentence on round 65. The chart statement of Theorem E is conditional on round 66 Theorem D (second AI audit of run 232: no gap found). No statement was changed. Verdict: second AI audit: no gap found. Details: audits/AUDIT_HARDNESS_MAGNIFICATION_ANCHOR_RIGIDITY_AND_BORDER_STRENGTH_CHATGPT.md.
1. Lemma A: MINOR (types). Read L: Lambda^2 X -> Lambda^2 V' linear injective, T and H in the second exterior power of the space of quadratics, mu' the product map of V'.
2. Theorem C: MINOR (remark). Some lower bound on n is necessary: for n = 4 the complement map e_i ^ e_j -> e_k ^ e_l ({i,j,k,l} = {1,2,3,4}) is bijective, satisfies (1) with M = id, and is neither star-valued nor of the form Lambda^2 g. The note claims nothing for n <= 6; the cases n = 5, 6 were not examined. The Grassmann fact used in the proof was confirmed exhaustively up to GL in dimensions 5, 6, 7, and Lemma B numerically for N = 6, 7, 8.
3. Section 4: MINOR (simpler proof). gamma_j(AB) = 0 for j >= 2, for forms A, B of any degrees over any field of characteristic two, follows directly from the definition: Gamma(AB) is the product over index pairs (I, J) of (1 + u a_I b_J x_I x_J); in a j-subset of index pairs with nonzero product the I are pairwise distinct and so are the J; exchanging the J of the two smallest I is a fixed-point-free involution that preserves the term. This covers lB and quadratic times quadratic without equivariance and without the integral identity gamma_j(AB) = j! gamma_j(A) gamma_j(B).
4. Theorem D: MINOR. h_gamma(T) is the largest j with gamma_j(T) != 0 (definition of round 63).
5. Theorem E: MINOR. 'Generic points' refers to parameters in the algebraic closure; over F2 the only nonzero parameter is lambda = 1 (the reference point). No other point of the curve was computed by the auditor.
6. Section 6, 'q(0) must fail some pivot condition': MINOR (reason). On the ambient chart the reconstruction is regular and mu(T(Q)) = Q is a closed condition, so Y_t meets the chart only in actual images of rank <= 2t. Confirmed directly for t = 1 (Q_* fails the first fixed minor).
7. Section 7: the table rows t = 1 and t = 2 are reproduced exactly with a, b_i, ..., g_i on the first 6t + 1 coordinates (audits/scripts/audit_anchor_rigidity_border_pass1.py); t = 3 not run.
