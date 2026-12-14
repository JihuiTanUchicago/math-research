# Round 68: Exact triple gaps and a classification of border-strength-one forms

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: proved explicit families of exact strength 3t and border strength t; disproved the factor-two conjecture posed in R67; proved the optimal upper bound three for border strength one, including a normal-form characterization of its entire geometric closure; proved a pole-order bound for arbitrary t. General factor-three inequality remains open. No P vs NP separation. Only this new CHATGPT file added.

## 1. Scope and literature

Read R67, HARDNESS_MAGNIFICATION_ANCHOR_RIGIDITY_AND_BORDER_STRENGTH_CHATGPT.md (blob 78569e147bb08f40f24cb78c81e521af29f3e5b1), and R64, HARDNESS_MAGNIFICATION_LIFT_BIRATIONALITY_AND_PARITY_EVALUATION_CHATGPT.md (ff89996408636810a655b72fdc2cad722cd6e285), including the boundary/pole questions. An attempt to fetch R006_SHARP_FORCING.md returned a transport error; the proof below is self-contained and does not rely on R006/R007 or their audit status. R64's elementary kernel bound is reproved. The user's VP_F2 != VNP_F2 working assumption is retained but not needed in this round.

Related literature located: Bik--Draisma--Lampert--Ziegler, Strength and partition rank under limits and field extensions, https://arxiv.org/abs/2502.10007 , published BLMS 58 (2026), e70484, https://doi.org/10.1112/blms.70484 ; The set of forms with bounded strength is not closed, https://doi.org/10.5802/crmath.302 ; Recent Advances in Debordering Methods, https://arxiv.org/abs/2510.13049 ; Polynomial Bounds on Degeneration Order from Commutativity Properties of Tensor Slices, https://arxiv.org/abs/2608.10179 (August 2026); Demystifying Border Depth-3 Circuits via Differential Equations, https://eccc.weizmann.ac.il/report/2026/245/ . These are abstract/report-level checks, not full-paper audits. Ordinary polynomial strength allows products of different positive degrees in a polynomial ring, whereas we require (2,2)-products in a characteristic-two exterior algebra. Neither the standard nonclosedness statements nor their debordering bounds automatically imply our exact constants. No exhaustive priority claim. We use standard finite-dimensional algebraic curve selection and normalization (Stacks Project https://stacks.math.columbia.edu/tag/0BXX for the curve/function-field framework), not any quantitative degeneration theorem.

## 2. Notation and two rank lemmas

Let K be a field of characteristic two, algebraically closed when discussing border strength. V=K^n, E=Lambda^2 V, mu:Lambda^2 E->Lambda^4 V is multiplication, and sigma(Q)=min rank(T)/2 over mu(T)=Q. Rank of a bivector is its contraction-map rank; the support is its image. Write X_t={rank T<=2t}, Y_t=closure(mu(X_t)), bsigma(Q)=min{t:Q in Y_t}. All ranks and closures below refer to K unless explicitly specified. A binary example over F2 may have a different strength after extension in general; we prove equality for the constructed examples.

Lemma A (R64 elementary kernel estimate). If H in ker mu has rank 2r, every element of its support S has quadratic alternating rank <=8r^2.

Proof. Write H=sum A_i wedge B_i for r pairs. The double contraction of sum A_i B_i=0 gives H(ev_(x,y))=sum_i[(i_x A_i)(i_y B_i)+(i_y A_i)(i_x B_i)]. The right side has alternating rank <=4r, since each of the 2r products of linear forms has rank <=2. The coordinate evaluations ev_(x,y) span E*, so at most 2r of their images form a basis of S. Subadditivity gives the bound. This is the prior elementary estimate, not a new rank improvement. QED.

Lemma B (paired-anchor rank identity). Let P_1,...,P_h be independent modulo a subspace L of an ambient vector space E, and let u_1,...,u_h be independent in L. Put U=span(u_i), and let K0 in Lambda^2 L. Then

    rank(sum_i P_i wedge u_i + K0)
        = 2h + rank((Lambda^2 pi)(K0)),                      (1)

where pi:L->L/U.

Proof. In a basis consisting of the P_i, the u_i and a complement Z of U in L, the alternating matrix has blocks

       [ 0   I    0 ]
       [ I   C    D ]
       [ 0   D^T  F ].

The first two block rows form an invertible 2h principal block whose inverse has zero bottom-right h-by-h block. Its Schur complement on Z is exactly F. Equivalently the kernel equations force the U-coordinate of a kernel covector to vanish, determine its P-coordinate uniquely from its Z-coordinate, and impose precisely Fz=0. Hence rank is 2h+rank F. QED. The formula is valid over any characteristic two field; it needs both independence assumptions.

For any even degree >=2, gamma_j denotes the divided powers of R63/R65, constructed using the product of (1+u times a squarefree monomial). Addition is multiplicative for generating functions. In particular gamma_j(AB)=0 for j>=2 for A,B quadratic, by the integral identity gamma_j(AB)=j! gamma_j(A)gamma_j(B) with universal coefficients reduced to characteristic two. Thus gamma_t(Q)!=0 implies sigma(Q)>=t. For cubics, the same squarefree construction is GL-equivariant (diagonal scalings, permutations, transvections, which split each monomial into terms sharing at least one coordinate). Therefore gamma_j(lB)=0 for j>=2 for a linear l and quadratic B. On an actual t-product sum, a single contraction is a sum of 2t such cubics, so gamma_j(i_v Q)=0 for j>2t; the polynomial identities persist on Y_t. This is precisely R67's border lower bound, not a new proof of ordinary strength from the closure.

## 3. A threefold gap for every t

Theorem C. For each t>=1 there is a binary quartic Q_t on n=1+4t+2t(288t^2+2) variables with

    sigma_F2(Q_t)=sigma_(algebraic closure)(Q_t)=3t,
    bsigma(Q_t)=t.

The bound two conjectured in R67 is false; the gap three is already attained for border strength one.

Construction. Take low variables a and b_i,c_i,d_i,e_i for i=1,...,t. Let X be their span. Take 2t disjoint private blocks, also disjoint from X, each of dimension B=288t^2+2, with full-rank standard alternating quadratics P_i,R_i on their respective blocks. Set

    Q_t=sum_i [a b_i P_i + a c_i R_i + b_i c_i d_i e_i].       (2)

The displayed expression gives sigma<=3t over F2.

Lower bound. Put u_(2i-1)=a b_i, u_(2i)=a c_i and U=span of these 2t independent quadratics. Take the reference lift

    T0=sum_i [P_i wedge u_(2i-1) + R_i wedge u_(2i)
                        + (b_i c_i) wedge (d_i e_i)].

It has rank 6t because its 6t displayed factors are independent. Suppose another lift T has rank <=6t-2. Then H=T+T0 is in ker mu with rank <=12t-2. Lemma A implies all quadratic elements of S=supp H have rank <=8(6t-1)^2 < B. Let L=Lambda^2 X+S. The span of the 2t anchors P_i,R_i has zero intersection with L: a nonzero anchor combination plus any quadratic in Lambda^2 X has rank at least B on some private block, hence cannot belong to S. Thus the anchors are independent modulo L.

Let K0=H+sum_i (b_i c_i) wedge (d_i e_i), a bivector in Lambda^2 L. Its multiplication image is the residual F=sum_i b_i c_i d_i e_i. Apply Lemma B with h=2t, giving rank T=4t+rank(pi_2 K0). Now project V to span(b_i,c_i,d_i,e_i) by killing a and all private blocks. The induced map on L kills U, so factors through L/U. Therefore the projected K0 is an actual lift of F of rank <=rank(pi_2 K0). The t monomials of F are pairwise disjoint, so gamma_t(F) is their nonzero product; every lift of F has rank >=2t. Consequently rank T>=4t+2t=6t, contradiction. This proves the lower bound over every characteristic-two field. It is a direct probe-forcing proof specialized to (2), not an appeal to any pending hardness theorem.

Degeneration. Over the Laurent series field, define

    A_i(lambda)=a b_i + lambda c_i d_i + lambda^2 R_i,
    B_i(lambda)=a c_i + lambda b_i e_i + lambda^2 P_i.

Both the constant and linear coefficients of A_i B_i vanish, because every such product repeats a, b_i or c_i. Thus

    q(lambda)=lambda^(-2) sum_i A_i(lambda)B_i(lambda)
             = Q_t + lambda sum_i(c_i d_i P_i + b_i e_i R_i)
                    + lambda^2 sum_i R_i P_i.

This is a degree-two polynomial curve with q(0)=Q_t and sigma(q(lambda))<=t for lambda!=0. Hence bsigma<=t. Contracting (2) by the coordinate covector dual to a gives sum_i (b_i P_i+c_i R_i), a sum of 2t cubics on disjoint variable groups. Its gamma_(2t) equals their nonzero product. The contraction border lower bound of Section 2 gives bsigma>=t. QED.

A stronger chart version: since n is greater than the R66 dimension threshold, take its fixed reference factors F_1,...,F_(2t). Add to A_i(lambda) the term lambda^3(F_(2i-1)+A_i(1)), and to B_i(lambda) the term lambda^3(F_(2i)+B_i(1)). The constant and linear numerator coefficients remain zero, and the degree-two numerator coefficient is unchanged. The resulting q has degree <=4, agrees with Q_t at zero, and at one is the R66 reference image. Hence all but finitely many parameters over the algebraic closure lie in that fixed generic chart. Its unique lift is lambda^(-2) sum_i A_i(lambda) wedge B_i(lambda) with the new corrections, and the leading coefficient H0=sum_i (a b_i) wedge (a c_i) is nonzero of rank 2t in ker mu. The pole has order exactly two. The order is not an artifact of the chosen chart: Section 5 proves that no rank<=2t arc with pole order at most one can specialize to (2). This construction is not a reduction for arbitrary instances.

## 4. Complete geometric classification at border strength one

Theorem D. Over an algebraically closed field K of characteristic two, Y_1 consists precisely of quartics of the following types (allow overlaps and zero):
(i) A B for arbitrary quadratics;
(ii) A P+B R where A,B are independent quadratics satisfying AB=0 and P,R are arbitrary quadratics;
(iii) a b P+a c R+b c d e, where a,b,c are independent linear forms, d,e are arbitrary linear forms in a complementary coordinate space to span(a,b,c), and P,R are arbitrary quadratics.
In particular every element of Y_1 has strength <=3. The bound is optimal by Theorem C.

The reverse containment is explicit: type (i) is an actual product; type (ii) is the constant term of lambda^(-1)(A+lambda R)(B+lambda P) (AB=0); type (iii) is the constant term of lambda^(-2)(ab+lambda c d+lambda^2 R)(ac+lambda b e+lambda^2 P), by the same expansion as above. No poles in the product images. For d,e dependent the third product can vanish.

For the forward direction, take a nonzero Q in Y_1. We use the standard algebraic curve selection argument to choose a rank<=2 bivector T(lambda) over K((lambda)) with mu(T(lambda)) in Lambda^4 V[[lambda]] and reduction Q. Briefly, take the closure of the graph of mu|X_1 in the product of a projective completion of the bivector space with the affine quartic space. Projective projection is proper and its image contains exactly the closure of the original image. Choose a point above Q, choose an irreducible curve through it meeting the dense original graph (standard algebraic curve selection in finite-dimensional varieties), normalize the curve and complete at a point over the chosen point. Because K is algebraically closed, the completed local ring of the normalized curve is K[[lambda]]. Pulling back the graph coordinates supplies the arc and its Laurent lift. If the point is already an actual image the theorem is immediate. This argument is valid in positive characteristic, does not require complex analytic Puiseux series, and imposes no bound on the original pole order.

Write R0=K[[lambda]], F0=K((lambda)). The 2-dimensional support of T(lambda) over F0 intersects E tensor R0 in a saturated rank-two lattice. Over a DVR a saturated submodule of a finite free module is free and a direct summand. Choose a basis A(lambda),B(lambda) of this lattice. Their reductions A0,B0 are independent; T(lambda)=s(lambda) A(lambda) wedge B(lambda). Absorb the scalar unit into A. If s is integral then Q is type (i). Otherwise s=lambda^(-k) for some integer k>=1, AB is divisible by lambda^k and Q is the degree-k coefficient of AB. In particular A0 B0=0.

We use the elementary annihilator fact from R67: a rank>=6 quadratic annihilates only its own line in degree two; a rank-four quadratic has its degree-two annihilator supported on the same four-dimensional coordinate support. Proof by standard alternating form C=sum p_jq_j: cross monomials in distinct pairs multiplied by C have an available third full pair if rank>=6, yielding distinct identifiable monomials; diagonal coefficients satisfy b_i+b_j=0 for every pair. For rank four, all complement-degree terms are injected because multiplication on degree one inside the four-dimensional support is injective, and multiplication of complement quadratics is tensoring with C. Thus the asserted kernel description holds. Consequently neither A0 nor B0 can have rank>=6. There are two cases.

Case 1: one reduction has rank four, say A0. Let D be its four-dimensional support and choose complementary Z. By an invertible R0-linear coordinate change reducing to the identity in these adapted coordinates, split A=A_D+C with C in Lambda^2 Z and C divisible by lambda. This is block Gaussian elimination using the invertible alternating principal block of A on D: eliminate the cross block by a triangular change, obtaining the Schur complement on Z. The block A_D reduces to the nondegenerate A0. Write B=B_D+B_mix+B_Z. By the annihilator fact B0 is supported on D and independent of A0.

Compare the (3,1) component of AB modulo lambda^k: it equals A_D B_mix. Multiplication by the nondegenerate four-dimensional A_D on degree one has an injective reduction and hence a left inverse over R0 (choose a unit minor), so B_mix is divisible by lambda^k. The (2,2) component is A_D tensor B_Z+B_D tensor C. Independence of the reductions of A_D,B_D gives a unit 2-by-2 minor and forces both B_Z and C to be divisible by lambda^k. The remaining mixed components with C and B_mix or B_Z have order >=2k. The pure-D component of the degree-k coefficient is a scalar multiple of the volume form of D, itself A0 times some quadratic on D because A0 is nonzero. All other surviving components are A0 times the reductions of lambda^(-k)B_mix and lambda^(-k)B_Z, and B0 times the reduction of lambda^(-k)C. Thus Q=A0 P+B0 R is type (ii). The coordinate change has invertible reduction, so the conclusion also holds in original coordinates.

Case 2: both reductions have rank two. Since their product is zero and they are independent, the corresponding planes meet in exactly one line. Choose coordinates with A0=ab, B0=ac and a,b,c independent. Use the coefficient of a in each of A,B as the actual moving linear coordinates b(lambda),c(lambda), whose reductions are b,c. Extend them to an R0-basis of the complement of a; this is another invertible change with the stated reductions. We may therefore write, in the moving coordinates,

    A=ab+C, B=ac+D,
    C=alpha bc+b u+c v+C_Z,
    D=beta bc+b w+c z+D_Z,

where u,v,w,z are linear forms on the complementary space Z, C_Z,D_Z are quadratics on Z, and every displayed scalar/form coefficient on the right after ab,ac vanishes modulo lambda. In particular u,v,w,z belong to lambda Z[[lambda]].

The a-component of AB is a(b D+c C). Its divisibility by lambda^k, with decomposition by b,c, gives

    C_Z=0 mod lambda^k, D_Z=0 mod lambda^k,
    z=u mod lambda^k.

Replace a by a'=a+u+alpha c+beta b (an invertible coordinate change with identity reduction). Absorb the multiples of lambda^k into new quadratics C',D'. The exact expressions become

    A=a'b+c v+lambda^k C',
    B=a'c+b w+lambda^k D'.

The product modulo lambda^(k+1) is

    b c v w + lambda^k (a'b D'+a'c C') mod lambda^(k+1),

because v,w vanish modulo lambda, and 2k>=k+1. It follows from divisibility of AB that v w itself is divisible by lambda^k: multiply by bc is injective on Lambda^2 Z. The reduction of lambda^(-k) v w is an alternating bivector of rank <=2, since rank<=2 is closed under integral specialization. Therefore it is d e for some d,e in Z (allow zero). Taking the degree-k coefficient gives

    Q=ab D'_0+ac C'_0+bc d e.

This is type (iii). In this argument, all coefficient computations may be made in the moving basis because AB is divisible by lambda^k and the basis change is invertible over the DVR; the leading coefficient transforms only by its reduction. Thus no derivative of the coordinate change contributes to Q. QED.

The classification proves more than the upper bound: every border-strength-one quartic can be realized with a lift whose pole order is at most two, regardless of the possibly high pole order of the original witness. It is a statement over the algebraic closure; we have NOT proved that the parameters in the normal form descend to F2 for every binary Q in Y_1. The explicit examples of Section 3 do have actual binary decompositions of size 3t. No algorithm for finding the normal form on arbitrary binary inputs is claimed.

## 5. Arbitrary border parameter: a pole-order certificate

Theorem E. Suppose T(lambda) has rank <=2t over K((lambda)), its Laurent expansion has pole order <=k (k>=0), and mu(T(lambda)) is integral with reduction Q. Then sigma_K(Q)<=(k+1)t.

Proof. Multiply by lambda^k to obtain an integral alternating matrix. Over K[[lambda]], alternating congruence elimination yields a direct sum of blocks [0 lambda^d;lambda^d 0] and zero blocks, with d>=0. For completeness choose a nonzero entry of minimum valuation, move its pair to the first two coordinates, absorb its unit factor into one coordinate, and eliminate all couplings to that pair by subtracting integral multiples of its basis rows and corresponding columns, since the chosen entry divides every other entry. Induct on the complementary alternating matrix. At most t nonzero blocks occur by the rank bound over the fraction field. Undoing the congruence, write

    lambda^k T(lambda)=sum_(i<=t') lambda^(d_i) U_i(lambda) wedge V_i(lambda),

where t'<=t, d_i>=0 and the factors are integral quadratics (columns of the invertible basis change). Terms with d_i>k do not contribute to the constant coefficient of T. Otherwise the coefficient of degree k-d_i of U_i wedge V_i is a sum of k-d_i+1 simple wedges of integral coefficient vectors. Applying mu to the constant coefficient of T gives Q, with at most sum_(d_i<=k)(k-d_i+1)<=(k+1)t products. QED.

In particular first-order poles give sigma<=2t, second-order poles give sigma<=3t, and the Section 3 family attains the latter bound. Reparametrization lambda->lambda^m can make any given pole order arbitrarily large, so the relevant notion is the minimum achievable order over arcs, not the order of an arbitrarily chosen parametrization. The proof provides no uniform bound on this minimum for arbitrary t and n. The fact that every element of Y_1 admits an order<=2 arc does not imply that every element of Y_t is a sum of t elements of Y_1: taking the closure of a sum may involve cancellations among escaping terms. Thus a universal inequality sigma<=3 bsigma does not follow by subadditivity. This is the specific remaining gap. No general polynomial debordering bound or class-separation claim is made.

## 6. Finite tests

Executed exact BigInt exterior arithmetic on smaller analogues of the curve, using each private anchor of rank 10 rather than the large forcing threshold. For t=1,2,3 the numbers of variables were 25,49,73; the coefficient monomial counts of the numerator at degrees 0,1,2,3,4 were respectively [0,0,11,10,25], [0,0,22,20,50], [0,0,33,30,75]. The prescribed coefficient of lambda^2 matched (2) in every test. The gamma_(2t) cubic contraction coefficients had 25,625,15625 nonzero monomials respectively. These small tests do NOT certify the strength lower bound (the anchor ranks are deliberately too small for the theorem). Also tested the block-rank identity (1) in 240 seeded random binary alternating block matrices, h=1,...,6, 40 each, complementary dimension 7; every exact Gaussian rank comparison matched. No exhaustive search for all border-one points, full symbolic curve classification implementation or proof-assistant verification. The upper classification is based on the DVR proof, not these tests.

## 7. Audit and next decision

| Claim | Status |
|---|---|
| Universal factor-two strength/border-strength bound | REFUTED |
| Binary explicit sigma=3t, bsigma=t for all t | proved |
| Minimal pole order for these examples is two | proved |
| Degree-four curve into fixed R66 chart | proved |
| Full geometric normal forms for Y_1 | proved, over algebraic closure |
| Optimal maximum actual strength on Y_1 equals three for sufficiently large n | proved |
| Pole-order bound sigma<=(k+1)t | proved |
| All Y_t admit a second-order degeneration | OPEN |
| Universal factor-three bound | OPEN |
| Binary descent of all border-one normal forms | OPEN |
| General StrengthDecision polynomial algorithm or P vs NP separation | OPEN |

A: no class separation; B: simple explicit products, rank-two shared-variable example, and small-anchor tests used only as identity controls; C: no free oracle or enumeration of exponential coefficient data in a claimed polynomial algorithm; D: no conflation of closure membership and actual strength, no assumption that closure commutes with finite sums; E: 2026 debordering and degeneration-order literature and ordinary strength results checked at abstract level, no novelty certification; F: characteristic two, algebraic closure vs F2, pole order and reparametrization, independent anchors, actual rank and border rank distinguished; G: exact new counterexample and full border-one characterization, not parameter optimization.

Decision: R67's proposed factor-two theorem is definitively false. For standalone algebra, a next useful bounded target is to determine whether cancellations between several pole pairs force higher-order intrinsic degenerations for t>=2, or whether second-order normal forms can be generalized. The current threefold construction and classification do not give a new P vs NP mechanism. Avoid presenting the open universal factor-three conjecture as a separation target; a concrete connection to decision complexity must be separately proved. No independent review, exhaustive priority search or registry promotion. No change to Claude files, MASTER or existing automation.

## Auditor revision (2026-12-14, second AI audit, run 231)
Scope: whole file read line by line; Section 2 (Lemmas A, B, divided powers), Theorem C (both bounds and the degeneration), Theorem D (both directions, both cases), Theorem E and the table of Section 7 audited step by step and rederived by hand. Not audited as proofs: Section 1 (literature, no paper opened), the 'stronger chart version' paragraph of Section 3 (conditional on round 66, which has no second audit; only its coefficient bookkeeping was checked), Section 6 (no code in the repository). No original text changed. No GAP and no ERROR found.
1. Section 2, divided powers: MINOR: the GL-equivariance argument for cubics and the integral identity are not needed. With Gamma(c) = prod over monomials m of (1 + u c_m m) one has Gamma(c + c') = Gamma(c) Gamma(c') (because m^2 = 0), hence Gamma(lB) = prod over the coordinates x of l of (1 + u l_x x B) = 1 + u lB and Gamma(AB) = prod over the monomials m of A of (1 + u A_m m B) = 1 + u AB, both because B^2 = 0 for a quadratic B in characteristic two. This holds in the fixed basis, for coefficients in any field of characteristic two, and gamma_j is a polynomial in the coefficients, so the identities gamma_j(i_v Q) = 0 (j > 2t) pass to Y_t.
2. Theorem C, lower bound: OK as written. Steps left implicit: rank T <= 6t - 2 because ranks are even; H lies in Lambda^2 S, so K0 lies in Lambda^2 L; a nonzero anchor combination plus a quadratic on X has rank equal to the sum of the two ranks (disjoint variables), at least B > 8(6t-1)^2; the projection of V induces an algebra map, so the image of K0 is a lift of F of rank at most rank(pi_2 K0).
3. Section 3, chart paragraph: MINOR: conditional on round 66 (chart containing the reference image, uniqueness of the rank <= 2t lift on it); 576t^3 + 8t + 1 >= 48t^2 + 28t holds. Not needed for Theorem C: 'pole order at least two' follows from Theorem E alone.
4. Theorem D, annihilator fact: MINOR: the proof is a sketch. Complete argument for rank 2m >= 6 on its support: a monomial xy of D with x, y in distinct pairs gives, for a third pair k, the monomial x y p_k q_k of CD, which arises in no other way; so D = sum b_i p_i q_i and CD = sum_(i<j) (b_i + b_j) p_i q_i p_j q_j forces D in K C. Mixed and complement parts: multiplication by C is injective on degree one of the support when the rank is at least 4, and acts as a tensor factor on Lambda^2 Z. For rank 4 the annihilator is the 5-dimensional subspace of Lambda^2 D with equal coefficients on p_1 q_1 and p_2 q_2. Confirmed by exact linear algebra for n <= 8.
5. Theorem D, Case 2: MINOR (notation): the letter z denotes a linear form while Z is the complement; D' = lambda^(-k)(c(z+u) + D_Z) is not a quadratic on Z (this is harmless). Cases are exhaustive: both reductions are nonzero of rank 2 or 4.
6. Theorem D, existence of the arc: MINOR: standard and only sketched; not re-proved by the auditor. It is the only ingredient of Theorem D that was neither rederived nor executed.
7. Section 6: MINOR: the reported runs are not in the repository. The audit script audits/scripts/audit_exact_triple_border_gap_pass1.py repeats the identity checks and adds a test of the forward direction of Theorem D that does not follow the proof: over F2, solutions of 'A(lambda)B(lambda) divisible by lambda^k' (k = 2, 3) are sampled uniformly, order by order, by linear algebra, and the degree-k coefficient has the predicted normal form in every one of 5307 arcs (Case 2: residue modulo (ab, ac) equal to bc times a decomposable element of Lambda^2 Z, Z of dimension 4 and 5; Case 1: membership in A0 Lambda^2 + B0 Lambda^2).

Details: audits/AUDIT_HARDNESS_MAGNIFICATION_EXACT_TRIPLE_BORDER_GAP_CHATGPT.md. Verdict: second AI audit: no gap found (Theorem C unconditional given the divided-power facts restated in item 1; Theorem D conditional only on the standard existence of the arc; Theorem E unconditional). Not PROVEN: AI audit only.
