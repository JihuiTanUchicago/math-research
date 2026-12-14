# Round 69: Simultaneous pole localization and polynomial debordering of exterior strength

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: proved a dimension-free polynomial upper bound on actual (2,2)-exterior strength in terms of border strength, independently of degeneration order; a stronger small-variable localization and quotient structure theorem; necessary conditions on a potential border-two counterexample to the factor-three bound. No counterexample to factor three, no full border-two classification, no P vs NP separation. Only this CHATGPT file is added.

## 1. Scope and literature

Fetched README.md (blob d81dbb9d66725be87bbc47ed90906d34572a13f4) and R68, HARDNESS_MAGNIFICATION_EXACT_TRIPLE_BORDER_GAP_CHATGPT.md (blob e801c34f9907bcea9cb942528ff43cee6aed7392), from main, with the final pole-order theorem and open questions. We use R68's border-one classification for a secondary corollary, but the principal bound does not depend on it, the pending NP-hardness/FPT proofs, or the user's authorized working hypothesis VP_F2 != VNP_F2. The main theorem extends the R64 double-contraction argument to Laurent series and simultaneously localizes all pole factors. This is not a refinement of the earlier finite-field FPT running-time exponent.

Related literature checked at abstract/bibliographic level: Bik--Draisma--Lampert--Ziegler, Strength and partition rank under limits and field extensions, arXiv:2502.10007, https://doi.org/10.1112/blms.70484 (BLMS 58, 2026); Polynomials and tensors of bounded strength, https://arxiv.org/abs/1805.01816; Partition Rank and Algebraic Circuit Lower Bounds, ESA 2026, https://doi.org/10.4230/LIPIcs.ESA.2026.63; Polynomial Bounds on Degeneration Order from Commutativity Properties of Tensor Slices, https://arxiv.org/abs/2608.10179; Demystifying Border Depth-3 Circuits via Differential Equations, https://eccc.weizmann.ac.il/report/2026/245/. Ordinary polynomial strength, tensor partition rank, and circuit debordering are different from our exact characteristic-two exterior (2,2)-product model. We do not transfer their bounds without proof, claim a first debordering theorem in general, or claim exhaustive priority for the specific argument here. No full-paper audit. Standard algebraic curve selection, DVR lattices and alternating congruence are used as in R68.

### Round 70 audit addendum: comparison with uniformity for limits of tensors

Owner audit: the alternating Smith/congruence form, integral evaluation extraction, double contraction identity and saturated-lattice specialization in R69 were checked and accepted on December 6, 2026. This is recorded as owner review, not external peer review.

Bik, Draisma, Eggermont and Snowden, *Uniformity for limits of tensors*, arXiv:2305.19866, https://arxiv.org/abs/2305.19866 (Introduction, Sections 1.1 and 1.7, Theorem 1.2, checked in the HTML full text), prove dimension-independent existence of a bound on degeneration order for ordinary strength, in their characteristic-zero GL-variety framework. Their strength permits mixed positive-degree factors in a symmetric polynomial ring. Their Theorem 1.2 gives a constant depending on degree and border parameter, not the explicit polynomial dependence in R69. Their bound on order implies a qualitative actual-strength bound by expanding the product coefficients. R69 is different in three precise respects: (i) characteristic two, in the exterior algebra, with only degree-(2,2) products, not mixed-degree symmetric strength; (ii) the explicit bound sigma(Q)<=16t^4-2t^2+2t for geometric border strength <=t; (iii) localization of all pole-pair cancellation into a shared variable subspace D of dimension <=8t^2, with a quotient of exact strength <=s-h. R69 bounds actual strength, not minimal degeneration order, so it neither improves nor replaces their order-uniformity theorem in its own setting. The qualitative idea of dimension-independent debordering is prior art; the claimed distinctive contribution is the elementary characteristic-two localization and explicit bound, subject to a full originality review. No claim that a characteristic-zero argument can simply be reduced modulo two.

## 2. Set-up and integral symplectic frame

Work over an algebraically closed field K of characteristic two. Let V=K^n, E=Lambda^2 V, mu:Lambda^2 E -> Lambda^4 V the exterior multiplication map. X_t={T: rank T<=2t}, Y_t=closure(mu(X_t)), and sigma(Q), bsigma(Q) denote exact and border strength over K.

Let Q belong to Y_t. If Q=0 there is nothing to prove. Choose a Laurent arc T over F=K((lambda)) of rank r=2s<=2t, such that q=mu(T) belongs to Lambda^4 V tensor R, where R=K[[lambda]], and its reduction is Q. Such an arc exists by taking the graph closure in a projective completion times the affine target, choosing an irreducible curve meeting the original graph through a point over Q, and normalizing and completing at a point above Q (R68). K algebraically closed guarantees residue field K. This uses no quantitative bound on the order of degeneration.

The F-support of T intersects E tensor R in a saturated rank-r lattice. This is a direct summand, since R is a DVR and the quotient is torsion-free. Choose an integral basis of that lattice. Multiply T temporarily by a sufficiently large power of lambda to make its alternating coefficient matrix integral. Use alternating congruence elimination: select a minimum-valuation nonzero off-diagonal entry, absorb its unit into a basis element, eliminate all couplings to that pair by integral row/column operations, and recurse. Undo the common scaling. There results a frame A_i,B_i (1<=i<=s) in E tensor R, whose 2s reductions are independent, and integers d_i, possibly negative, such that

    T=sum_i lambda^(d_i) A_i wedge B_i.                    (1)

The primitive basis condition matters. Arbitrary integral factor representations might have linearly dependent reductions, so the coefficient-extraction step below would not follow. No bound on any |d_i| is assumed. Write h for the number of indices with d_i<0, the pole pairs. For those indices let k_i=-d_i>0.

## 3. Simultaneous pole localization

Theorem A. For the arc (1) there exists a subspace D of V of dimension at most min(n,2r^2), and quadratic forms F_i,G_i,F'_i,G'_i over K for its h pole pairs, with F_i,F'_i in Lambda^2 D, such that

    Q = Q_reg + sum_(i pole) [F_i G'_i + F'_i G_i] + Q_D,  (2)
    sigma(Q_reg)<=s-h,
    Q_D in Lambda^4 D.

Moreover F_i and F'_i are respectively the reductions of A_i and B_i in the integral frame. In particular all 2h limiting pole-factor directions lie in Lambda^2 D and are independent. Projecting by D sends Q to an actual strength <=s-h form. The theorem does not assert that the original arc projected by the fixed D has no pole.

Proof. Since the r frame reductions are linearly independent in E, choose r coordinate evaluation functionals ev_j=e_(a_j)^* wedge e_(b_j)^* in E* for which the r-by-r frame evaluation matrix has determinant nonzero modulo lambda. Its constant-term matrix is invertible over K, so its determinant is a unit in R=K[[lambda]]. The adjugate formula therefore gives an inverse with all entries in R, not just in the fraction field F. In particular the coefficients of the extraction combinations are integral; the M_i,M'_i in (4), which are those combinations of the integral double contractions of q, are integral. Consequently for every A_i or B_i there is an R-linear combination of just these r evaluations, with coefficients in R, extracting that frame vector from T after multiplication by its signed scalar in (1). More explicitly for A_i choose the dual functional whose evaluations on the B_i frame coordinate is one and all other frame coordinates zero; contracting T gives lambda^(d_i) A_i. Similarly exchange A and B to extract B_i. This solves only an integral r-by-r system; no unknown oracle or bound on the coefficients' degrees is needed for the existence proof.

For a coordinate pair x,y in V*, write ev_(x,y) for evaluation on quadratics. Double contraction in characteristic two gives

    T(ev_(x,y)) = i_y i_x q + R_(x,y),
    R_(x,y)=sum_i lambda^(d_i)
        [(i_x A_i)(i_y B_i)+(i_y A_i)(i_x B_i)].          (3)

Indeed the other two terms of the double product rule are A_i times ev(B_i) and B_i times ev(A_i), precisely the bivector contraction. The first term of (3) is integral because q is integral. The error R need not be integral.

Let D_F be the F-span of all single contractions i_x A_i and i_x B_i, where x ranges over the at most 2r distinct coordinate covectors occurring in the r chosen evaluations. There are at most (2r)r generators. Hence dim_F D_F<=2r^2, and every error in (3) lies in Lambda^2 D_F. Crucially the SAME small moving variable space works for all selected evaluations and all factor pairs, including regular pairs.

For each pole pair i, multiply its coefficient-extraction equation by lambda^(k_i) and use (3). It gives

    A_i=L_i+lambda^(k_i) M_i,
    B_i=L'_i+lambda^(k_i) M'_i,                            (4)

with M_i,M'_i integral quadratics (the corresponding integral linear combinations of double contractions of q) and L_i,L'_i in Lambda^2 D_F. Because both sides and M_i,M'_i are integral, L_i,L'_i are also integral. Their reductions agree with those of A_i,B_i since k_i>0.

To specialize the moving space, let D_R=D_F intersect (V tensor R), its saturated lattice, and let D be its reduction inside V. D_R is a direct summand, so choose an integral basis of V tensor R extending a basis of D_R. In these coordinates

    (Lambda^j D_F) intersect (Lambda^j V tensor R)
        = Lambda^j D_R

for every j: both sides consist exactly of integral combinations of the basis wedges using only D_R. In particular the L_i,L'_i reduce to F_i,F'_i in Lambda^2 D, and dim D=dim_F D_F<=min(n,2r^2). This step avoids assuming the coordinatewise limit of an arbitrary list of moving generators is independent.

Expand each pole product:

    lambda^(-k_i) A_i B_i
      = lambda^(-k_i) L_i L'_i
        + L_i M'_i + L'_i M_i + lambda^(k_i) M_i M'_i.   (5)

All terms except possibly the first are integral, and all regular products in (1) are integral. Therefore the SUM

    S_D=sum_(i pole) lambda^(-k_i) L_i L'_i

is integral: subtract the integral terms from q. It lies in Lambda^4 D_F, so by the saturated-lattice identity it belongs to Lambda^4 D_R. This is the point that handles arbitrary cross-pair and high-order cancellations. We neither require individual pole products to be integral nor bound their valuations. Let Q_D be the reduction of S_D, in Lambda^4 D. Let G_i,G'_i be the reductions of M_i,M'_i. Reducing (5) and the regular products gives (2). Terms with positive d_i among the regular pairs vanish; those with d_i=0 contribute at most one product each. Finally the projection V->V/D kills the cross terms and Q_D, leaving at most s-h ordinary products. QED.

The same localization applies over a field K not algebraically closed if the specified Laurent arc already exists over K((lambda)) with the relevant reduction. It does not imply that every binary Q with low geometric border strength has such an arc defined over F2, nor that all factors descend to F2.

## 4. Dimension-free debordering

Theorem B. For every Q over the algebraic closure of F2 with bsigma(Q)<=t,

    sigma(Q) <= 2t + floor(binomial(min(n,8t^2),2)/2)
              <= 16t^4 - 2t^2 + 2t.                        (6)

For t=0 both sides are zero. More precisely, the arc of Theorem A gives

    sigma(Q) <= s+h + floor(binomial(dim D,2)/2).         (7)

Proof. In (2) the regular part costs at most s-h products, the cross terms cost at most 2h. Every quartic supported on D has a lift in Lambda^2(Lambda^2 D), since every squarefree basis quartic is a product of two basis quadratics. An alternating bivector on a space of dimension binomial(dim D,2) has even rank at most twice the floor of half that dimension. Its alternating normal form therefore expresses the residual Q_D as at most floor(binomial(dim D,2)/2) products. Subadditivity proves (7); s<=t, h<=s, dim D<=2r^2<=8t^2 give (6). QED.

This is an exact (2,2)-product bound, not ordinary mixed-degree strength or tensor partition rank. It is independent of ambient dimension n and of all pole orders. R68's bound (k+1)t depends on an available pole order k; the new result removes this parameter completely. The quartic exponent is not claimed optimal. In particular the exact triple-gap family supplies the lower bound 3t on the worst-case function, so a substantial gap remains.

A structural consequence stronger than mere numerical boundedness is that for a strictly border point (Q in Y_t but sigma(Q)>t), there exists D of dimension <=8t^2 such that the projected quartic Q mod D has actual strength <=t-1. Indeed any arc has at least one pole pair: if all exponents were nonnegative, its constant coefficient would already provide <=t products. In fact the discarded quartic consists of a bounded-support residual and at most 2h products with a factor in Lambda^2 D. This is not an algorithm to find D from Q. Its proof depends on an unknown degenerating lift. The dimension bound by itself gives no polynomial-time membership test for Y_t or X_t images and no FPT algorithm over finite fields.

## 5. Partial analysis of the factor-three conjecture at t=2

The R68 classification proves every point of Y_1 has actual strength <=3 over K. From this we obtain a useful necessary condition for a potential Q in Y_2 with sigma(Q)>=7:

* Every rank<=4 Laurent arc witnessing membership must have precisely two pole pairs in any primitive alternating frame of the form (1). If it has none, sigma<=2. If it has exactly one, subtract the integral regular product from q; the remaining single product has integral image and yields a border-one quartic, so sigma<=3+1=4.
* For any such two-pole frame, the two individual quartic products cannot BOTH be integral. Otherwise each has a border-one limit, and their sum has strength <=6. In fact if one is integral, the other is integral as their sum is integral.
* Consequently genuine inter-pair cancellation is necessary; independent applications of the border-one classification cannot produce a counterexample. By (2) all such cancellation can be localized in a moving variable subspace of dimension <=32. The limit has the form of at most four products with a factor in Lambda^2 D, plus a residual in Lambda^4 D. The generic numerical bound here is 252, not a proof of six.

The common-star leading-support subcase suggests a further concrete reduction. Suppose both pole pairs have a common pole order k, the support reductions are a x_1,...,a x_4 with a,x_i independent, and the frame is indexed so the a-containing part of the product sum is sum_i x_i C_i (pairing encoded by a fixed permutation). A moving linear coordinate basis absorbs the varying a-coefficients and writes the factors as a times the fixed paired x_i plus quadratics C_i on the complement of a. Integrality of q forces sum_i x_i C_i=0 modulo lambda^k. Decompose that complement into X=span(x_i) and Z. The components in Lambda^2 Z of all C_i vanish modulo lambda^k (independence of x_i); the X tensor Z parts have symmetric coefficient array, since coefficients of x_i x_j z are z_ij+z_ji. Thus, modulo lambda^k, they can be described by a symmetric matrix of moving linear forms in Z, plus arbitrary X-only quadratic terms satisfying the remaining three-X syzygies. In particular the cross-pair cancellation problem involves symplectic pairings of these symmetric arrays, not arbitrary unrelated pole products. We did not finish a normal form for that matrix family or prove that its residual strength can exceed two after projection. This is a restricted necessary condition, not a general classification of t=2 or a constructed >=7 counterexample. No computational claim of searching all symmetric arrays.

## 6. Exact finite checks

Executed sparse binary Laurent/exterior arithmetic using JavaScript BigInt monomial masks. For t_p=1,2,3 pole pairs use the R68 shared-a second-order degeneration with smaller private anchors (rank six) and add one independent regular product. Reparametrize by lambda->lambda^m for m=1,2,5, giving pole orders 2,4,10. These examples have constant evaluation pivot matrices on the selected pole coordinates, so the replacements (4) can be checked directly from (3). In each of the nine cases verify the exact identity A_i=L_i+lambda^k M_i, and similarly for B_i, integrality of L_i and M_i, integrality of the residual sum, and equality of the complete Laurent expansion (5) including the regular term. All passed.

| pole pairs | regular pairs | tested pole orders | corrected factor count per test | residual constant monomials |
|---|---|---|---|---|
| 1 | 1 | 2,4,10 | 2 | 1 |
| 2 | 1 | 2,4,10 | 4 | 2 |
| 3 | 1 | 2,4,10 | 6 | 3 |

Total 9 arc tests and 36 individual factor replacements. Counts of complete quartic Laurent monomials (across degrees) were 23,45,67 respectively. These are identity tests, not an exhaustive check of general primitive-frame choices, moving-lattice specialization, or high intrinsic pole orders. The orders 4 and 10 come from reparametrization, not intrinsically new degenerations. No explicit inter-pair nonintegral-product example or counterexample to the factor-three conjecture was verified by these tests. No standalone benchmark code or proof-assistant formalization committed.

## 7. Audit and research decision

| Claim | Status |
|---|---|
| Integral coefficient extraction using at most 2s coordinate evaluations | proved |
| Simultaneous localization of every pole factor in a common moving small variable space modulo its own valuation | proved |
| Saturated-lattice specialization of the entire integral cancellation residual | proved |
| Dimension-free polynomial exact/border bound (6) | proved over algebraically closed characteristic-two fields |
| Small quotient reduces actual strength at a strictly border point | proved, existential |
| Any border-two point with a one-pole primitive frame has strength <=4 | proved using R68 |
| Any border-two point with both individual product images integral has strength <=6 | proved using R68 |
| Factor-three bound for all t or t=2 | OPEN |
| Existence of sigma>=7 with border strength two | OPEN |
| Efficient computation of the small variable space from Q alone | OPEN |
| Field descent to F2 in general | OPEN |
| P vs NP | OPEN |

A: standalone structural result, no class separation. B: R68 explicit examples and regular-plus-pole controls. C: no claimed free access to an arc or efficient discovery of its lattice; this is a mathematical decomposition theorem. D: no conflation of border/exact, actual/functional arithmetic or P vs NP. E: recent debordering and partition-rank literature checked at abstract level, not exhaustive. F: independent reductions of the primitive frame, field of definition, arbitrary negative valuations, shared moving space, and integral sum rather than separate terms explicitly handled. G: removes an entire dependence on unknown pole order, not merely a small exponent improvement to an existing FPT algorithm.

Decision: the general border parameter does control actual strength polynomially, which is a substantive algebraic result. However the factor-three question remains open, and t=2 now specifically requires coupled escaping pairs. Avoid extending peripheral constants indefinitely: a direct route to P vs NP still requires a new mechanism for actual decision complexity, not merely a bound on geometric degeneration. If pursuing t=2 as a standalone problem, prioritize the common-star symplectic-array reduction or a verifiable coupled-pole example with a genuine strength>=7 lower bound. Do not count reparametrized high pole orders as evidence of intrinsic high-order degeneration. No independent peer review, exhaustive priority confirmation, registry promotion, or changes to Claude files/MASTER/automation.

## Auditor revision (2026-12-14, second AI audit, run 230)
Scope: whole file read; Sections 2, 3, 4, the three bullets of Section 5 and the table of Section 7 audited step by step; Section 1, the Round 70 addendum, the last paragraph of Section 5 and Section 6 not audited as proofs. No original text changed. No GAP and no ERROR found.
1. Section 2: MINOR: the existence of the Laurent arc is quoted (round 68 and the standard valuative argument); it is not written here and round 68 has no second audit.
2. Theorem A: MINOR: sigma(Q_reg) is at most the number of pairs with d_i = 0, which may be smaller than s - h.
3. Section 5, first bullet: MINOR: uses, without saying it, that the reduction of an integral K((lambda))-point of mu(X_1) lies in Y_1, and that a rank-two arc gives Q in Y_1 directly. The bullets are conditional on the border-one classification of round 68.
4. Section 5, last paragraph: MINOR: in the 'symmetric coefficient array' the diagonal entries are unconstrained; the paragraph is a plan, not a result.
5. Section 6: MINOR: the reported runs are not in the repository and exclude cross-pair cancellation. The audit script audits/scripts/audit_pole_localization_pass1.py executes Sections 2 and 3 end to end on 200 planted arcs over F2((lambda)) in which both individual pole products are non-integral and the frame is hidden by a non-integral change of basis; (1), (3), (4), (5), (2) and the quotient statement hold in all of them.

Details: audits/AUDIT_HARDNESS_MAGNIFICATION_POLE_LOCALIZATION_POLYNOMIAL_DEBORDERING_CHATGPT.md. Verdict: second AI audit: no gap found (Theorems A and B conditional only on the standard existence of the arc). Not PROVEN: AI audit only.
