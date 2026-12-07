# Round 64: Generic lift inversion is birational but not polynomial; finite-field evaluation and parity

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: self-contained kernel support estimate over every characteristic-two field, generic geometric uniqueness and separability of the low-rank lift projection, nonexistence of polynomial inverse or inverse regular at the vertex, and polynomial-size truncated local inverse circuits. Exact parity-complexity characterizations for finite-field evaluation of the round-63 extensions, together with a conditional formal-vs-functional distinction under VP_F2 != VNP_F2. No ordinary Boolean class separation. Only this new CHATGPT file added; no CLAUDE files, registry or automation changed.

## 1. Scope, assumptions and literature

Read round 63, HARDNESS_MAGNIFICATION_CUBIC_DIVIDED_POWER_VNP_TRANSFER_CHATGPT.md, from main, blob df10ee76cc2cc5e3422214c57c88ecd0d8aed9fb (tail including complete projection, complexity equivalence and audit). Use its proved cubic divided-power theorem and weighted exact-cover construction, not pending R007/R008. The user explicitly authorizes treating VP != VNP as a working assumption. We use VP_F2 != VNP_F2, consistent with the claimed November 24, 2026 Hamiltonian-cycle result at https://github.com/openai/math/tree/main/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026 and the November 23 result https://github.com/openai/math/tree/main/preprints/VP-and-VNP-are-different-November-23-2026 . Their public README/search records confirm the HC claim over every field, with permanent restricted away from characteristic two. We do not independently certify either proof or assume a Boolean separation. All geometric and parity-complexity statements below are unconditional except where explicitly marked.

Classical geometry used: generically finite morphisms and field extension degree, Stacks Project https://stacks.math.columbia.edu/tag/02NV ; separably generated fields and differentials, https://stacks.math.columbia.edu/tag/030I and https://stacks.math.columbia.edu/tag/031U . General birationality from generic geometric injectivity plus separability is standard; we give the needed rank chart and differential calculation directly. R003/R004 have stronger or sharper related finite-field rank estimates. We use a weaker elementary estimate with proof over arbitrary characteristic-two fields; no priority claim for that estimate. Related search: linear preservers of secant varieties, JSC 2026, https://doi.org/10.1016/j.jsc.2025.102449 (abstract). No new general determinantal variety theorem claimed.

Hrubes, On hardness of multilinearization, ECCC TR15-067, https://eccc.weizmann.ac.il/report/2015/067/ , previously audited in rounds 60/63, gives the general formal barrier. Related A Note on Efficient Computation of the Multilinear Extension, https://opencryptology.org/2024/1103 , definition and report record. Valiant--Vazirani, NP is as easy as detecting unique solutions, https://doi.org/10.1016/0304-3975(86)90135-0, and current isolation literature https://eccc.weizmann.ac.il/report/2026/201/ and https://eccc.weizmann.ac.il/report/2026/246/ (abstracts/report records). We do not rely on improved isolation probabilities. Related recent conditional lower bounds: https://eccc.weizmann.ac.il/report/2026/313/ (Nov 5, abstract, Boolean-or-algebraic disjunction over integers, not a transfer from VP_F2 != VNP_F2). The parity reduction below is parsimonious from SAT using the actual R63 exact-cover gadget; no reliance on an arbitrary NP-hard decision reduction preserving counting. No exhaustive literature/priority search, full audit of recent preprints, or proof-assistant verification.

## 2. Kernel support estimate over arbitrary characteristic-two fields

Let K have characteristic two, V=K^n, E=Lambda^2 V, e=dim E. Let mu:Lambda^2 E -> Lambda^4 V be exterior multiplication. A bivector H has support S(H), the image of contraction E* -> E, with dimension rank H. For a quadratic A in E, rank A means its alternating matrix rank on V*, distinct from bivector rank on E*.

Lemma A. If H belongs to ker mu and rank H=2r, every A in S(H) satisfies rank A <=8r^2.

Proof. By the alternating normal form over K, write H=sum_(i=1)^r A_i wedge B_i. For x,y in V* let ev_(x,y) in E* be evaluation of a quadratic on (x,y). Twice contracting mu(H)=0 and applying the Leibniz identity in characteristic two gives

    H(ev_(x,y)) =
      sum_i [(i_x A_i)(i_y B_i)+(i_y A_i)(i_x B_i)].

Each product on the right is an exterior product of two linear forms and has rank at most two. Hence each such image has rank <=4r. The decomposable evaluations ev_(x,y) span E*: take coordinate covectors. Their images span S(H), of dimension 2r. Select a basis of at most 2r such images, and use subadditivity of alternating rank to bound every linear combination by (2r)(4r)=8r^2. QED.

No counting, rank-gap reconstruction or finite-field size hypothesis is used. This is an elementary version of the existing kernel support program, not a claimed improvement of its sharp bounds.

## 3. Geometric generic uniqueness and tangent-space injectivity

Work now over the algebraic closure K of F2. Fix t>=1, set r0=2t, assume e>=r0 and n>=2t(32t^2+2). Let X_t be the affine variety of alternating bivectors of rank <=2t in Lambda^2 E, and Y_t the Zariski closure of mu(X_t). A point T of rank exactly 2t is called good here if every nonzero quadratic in its support U has rank >32t^2, OVER K (not just over F2).

Lemma B. If T is good, then:
(i) T is the only point in X_t mapping to mu(T), even over any further algebraically closed extension.
(ii) the differential of mu restricted to X_t is injective on the tangent space at T.

Proof of (i). Let T' have rank <=2t and the same image. If H=T+T' is nonzero, it belongs to ker mu and rank H<=4t. Lemma A gives rank <=32t^2 for every element of S(H). If S(H) intersects U nontrivially this contradicts goodness. If they intersect trivially, T+H is a sum of bivectors on disjoint support spaces and has rank rank T+rank H>2t (choose bases of their direct sum and extend), also a contradiction. Goodness over K persists over larger algebraically closed extensions: existence of a nonzero low-rank linear combination is a projective algebraic feasibility condition with coefficients in K. If it has a solution after extension, the weak Nullstellensatz in a nonzero-coordinate affine chart gives a solution over K. QED.

Proof of (ii), including the rank-variety chart. Choose a basis of E beginning with a basis of U. In the chart where the r0-by-r0 principal block P is invertible, every alternating rank <=r0 matrix is uniquely

    [ P    B ]
    [ B^T  B^T P^(-1) B ].

Indeed block elimination computes the Schur complement, and rank <=r0 forces that complement to vanish. Conversely it vanishes for this expression. P^(-1) is alternating: for any v use w=P^(-1)v and v^T P^(-1)v=w^T P w=0. Thus the bottom block is alternating as required. This chart is isomorphic to the open set of invertible alternating P times the affine space of B. In particular X_t is smooth at every rank-r0 point and its dimension there is d=r0(r0-1)/2+r0(e-r0). At T, B=0, so the derivative of B^T P^(-1) B vanishes. The tangent space is exactly U wedge E, namely bivectors with zero lower-right block. Every H in this space is a sum of r0 simple wedges u_i wedge v_i and has rank <=2r0=4t. If a nonzero such H belongs to ker mu, its support must meet U: otherwise E->E/U is injective on S(H) and its exterior square cannot annihilate the nonzero H, contrary to H in U wedge E. The intersection contradicts Lemma A and goodness. This proves tangent injectivity. QED.

Theorem C. The good locus is a nonempty Zariski open subset of X_t, and mu:X_t -> Y_t is birational.

Proof. X_t is irreducible because the polynomial map from 2t freely chosen quadratic factors to their t simple bivector wedges has image exactly the rank <=2t variety, by alternating normal form. Rank-exactly-2t points form an open set. On that set the support is a regular map to the Grassmannian, as is clear in the principal-block charts. Supports containing a nonzero rank <=32t^2 form a closed set in the Grassmannian: the incidence of a projective point of U in the projectivized low-rank quadratic variety is closed, and projection from the projective bundle is proper. Thus goodness is open. For nonemptiness choose 2t disjoint coordinate blocks of size 32t^2+2 and one full-rank standard alternating quadratic on each block. Their span has the required minimum rank over K, since a nonzero linear combination has a nonzero full-rank block. Pair these quadratics to form T. This example is even defined over F2.

At a good point the differential has rank d by Lemma B. Hence d image coordinate functions have independent differentials generically on the smooth chart. Over the perfect field K they are algebraically independent; the induced extension K(X_t)/K(Y_t) is finite, and its module of relative differentials vanishes because the d independent pullbacks span the d-dimensional space of absolute differentials. A finite algebraic extension with vanishing differentials is separable. The geometric generic fiber is a single point: the generic lift is good, and Lemma B(i) applies over the algebraic closure of the function field. More explicitly the generic-fiber points correspond to embeddings of the finite separable extension into that algebraic closure, and at least one of them is the good generic lift; it has no second lift. Thus the separable degree is one. The function fields coincide, which is birationality. QED.

This addresses an important characteristic-two issue: set-theoretic generic injectivity alone would allow a purely inseparable map (e.g. x->x^2). The tangent calculation rules that out here. Birationality only gives an inverse by rational functions on a nonempty open subset of Y_t. It gives no polynomial upper bound on their degrees or circuit sizes. We make no claim about surjectivity onto all of Y_t or an inverse on its boundary. We also do not infer high-rank uniqueness from the mere fact that a finite F2 support passed a rank test; geometric goodness is the stated stronger hypothesis.

## 4. Polynomial inversion is impossible even on the generic good locus

Theorem D. For the same n,t, there is no polynomial map R:Lambda^4 V -> Lambda^2 E satisfying R(mu(T))=T on a dense open subset of X_t. The rational inverse of Theorem C cannot be regular at the origin of Y_t.

Proof. If R is polynomial, the identity on a dense open subset extends to all X_t, which is irreducible and closed. X_t is an affine cone. For every T in X_t and scalar lambda, compare

    R(lambda mu(T))=lambda T.

The degree-one homogeneous component R_1 of R must satisfy R_1(mu(T))=T, by coefficient comparison in lambda over the infinite field K. Since simple wedges of elementary basis vectors of E belong to X_t for t>=1, the variety spans Lambda^2 E linearly. Therefore the linear operator R_1 mu equals the identity on the full ambient space. But mu has nontrivial kernel: (x_1 x_2) wedge (x_1 x_3) is a nonzero bivector with zero image for n>=3. Contradiction.

If the rational inverse is regular at the origin in Y_t, each coordinate is the quotient of polynomial coordinate functions with denominator nonzero there (local ring description). Its composition with mu is the identity rational map of X_t. Restrict to lambda T for any T; all denominators remain nonzero at lambda=0, and after clearing denominators the identity is polynomial and holds on all X_t, so the first-order expansion is valid. Comparing coefficients again gives a linear left inverse to mu on the spanning cone, the same contradiction. QED.

Thus even a unique generic minimum-rank lift cannot be recovered by one division-free FORMAL polynomial map on the whole generic locus. This is an algebraic impossibility independent of computational size and of VP!=VNP. It is not a lower bound against a circuit that operates only on the finitely many F2 inputs; interpolation permits arbitrary functions on a finite cube to be represented by polynomials. Nor is it a lower bound against rational circuits with divisions or multiple charts.

## 5. Local inverse jets are inexpensive

Theorem E. At the explicit good F2 point T0 of Theorem C, choose d linear output coordinates of mu whose differential has an invertible d-by-d minor on the chart in Lemma B. For each integer k>=1, the unique formal power-series solution in chart coordinates of the corresponding d output equations, expanded about T0, has truncation through total degree k computable by arithmetic circuits of size polynomial in n,t,k. The construction is uniform, uses only F2 constants and ordinary arithmetic, and outputs compact circuits, not exponentially many coefficients.

Proof. Choose a full basis of E over F2 extending the support, and express the chart coordinates u as the independent entries of P-P0 and B, with base u=0. All transformations and differential minors can be found by Gaussian elimination over F2 (the support and T0 are explicit). Let F(u) be the selected output coordinates of mu applied to the rank chart, minus their base values. Then F(0)=0 and its Jacobian J is invertible. The formal inverse equation F(u)=y has a unique formal solution with zero constant term by homogeneous-degree induction:

    u_1=J^(-1)y,
    u_j=-J^(-1) [F(u_1+...+u_(j-1))]_j    (2<=j<=k).

At each step the linear effect of the unknown degree-j term is exactly J u_j; all nonlinear terms involving it have degree >j. This proves the recurrence and uniqueness.

To compute F through degree k use the block chart and replace P^(-1) by the truncated geometric series sum_(i=0)^k (-P0^(-1)(P-P0))^i P0^(-1), valid in the formal local ring. (Signs agree in characteristic two.) Represent every truncated polynomial by a list of homogeneous circuit outputs, adding componentwise and multiplying by truncated convolution. Each scalar operation incurs O(k^2) overhead. The matrix operations, basis changes, mu evaluation and multiplication by J^(-1) have polynomial size in n,t,k. Compute and SHARE previous u_j circuits as DAG subcircuits rather than copying them. Running the recurrence at most k times therefore gives a polynomial-size circuit for all the components. The selected output projection may have additional distant inverse branches, so this is only the local branch with specified constant term; no global inverse by these d coordinates is asserted. QED.

On the full image, the local branch agrees with the genuine chart inverse wherever that branch is defined. In particular any argument assuming that merely constructing each polynomially bounded Taylor jet is computationally hard cannot use VP!=VNP against this explicit local branch. But we have NOT bounded a rational inverse's numerator/denominator degree, found polynomial-size rational reconstruction of an arbitrary lift, or proved that a bounded jet suffices to recover its global rational functions. Formal Newton inversion is standard; the new application is its concrete separation from global polynomial inversion for this exterior multiplication projection.

## 6. Parity of witnesses is not the decision predicate

Lemma F. Over F2, for n>=2 and t>=1, the number of ordered t-tuples of pairs (A_i,B_i) in E x E with sum A_i B_i=Q is EVEN, for every Q.

Proof. Swap A_1 and B_1. This is an involution preserving the equation since the algebra is commutative. Nonfixed tuples occur in pairs. A fixed tuple has A_1=B_1, hence A_1 B_1=0, and the common quadratic can be chosen arbitrarily from 2^e possibilities. As e>=1, the number of fixed tuples is even. QED.

This concerns padded ordered factor tuples without independence restrictions, not a canonical witness per lift. Even counting distinct alternating lifts does not generally repair parity. Example n=4, t=1, Q=x_1 x_2 x_3 x_4. The wedge pairing E x E -> F2 is a nondegenerate alternating pairing of a six-dimensional space: complementary coordinate pairs pair nontrivially. Every nonzero A has 32 partners B with AB=Q; all such pairs are independent. Every rank-two bivector has exactly |GL(2,2)|=6 ordered bases of its support and each gives the same bivector (nonzero determinant is 1). Thus precisely 63*32/6=336 distinct rank-two lifts map to Q, an even positive number. For zero Q there are 63*30/6=315 nonzero rank-two lifts and also the zero lift. Exact exhaustive enumeration of the 63*62 independent ordered pairs this round confirmed 651 distinct bivectors, with counts [315,336]. This count is already proved analytically; the test is a sanity check.

A rank-constrained lift is a polynomial-bit NP witness, and one can choose its factorization canonically from its alternating normal form, but canonicalizing factors for a given lift does not canonicalize the choice of lift. A deterministic many-one reduction from SAT whose NO instances have no valid rank-bounded lift and whose YES instances have exactly one valid lift (with fixed injective encoding) would imply NP=UP: guess the encoded lift and verify rank and mu. This does not exclude such a reduction, nor a randomized isolation reduction of Valiant--Vazirani type, nor assert UP=P. A high-rank promise alone is not an NP-hardness construction. Under P=NP, prefix search already finds a lexicographically first valid lift in polynomial time, even without uniqueness; it supplies no formal polynomial map on the algebraic variety. Lemma F is a specific counterexample to treating the direct witness parity as the decision indicator; no claim that weighted witness polynomials vanish, since marker weights can distinguish witnesses.

## 7. Finite-field evaluation of round-63 multilinear extensions

Retain R63's f_m(z)=[sigma(a T_z)>=m] on M=binom(3m,3) Boolean edge variables, and g_m(z)=[|z|=m AND f_m(z)=1], which is in P because it recognizes a selected perfect matching. Their unique multilinear extensions are fhat, ghat. Define FEval to be the exact computation of the coordinates of these values at a point in an extension field F_(2^k), with an irreducible polynomial and coordinate representation given explicitly. For g we will only need the fixed field F4, while for f we restrict k=O(log(m+2)) and take a sufficiently large constant in that bound. Field arithmetic and input sizes are polynomial. Statements about uniform algorithms mean deterministic time polynomial in the ordinary explicit input length. Nonuniform statements mean polynomial-size Boolean circuits for all output coordinates.

Theorem G. Computing ghat_m at F4 points is parity-SAT hard by a single evaluation with polynomial-time pre/postprocessing. Its coordinate bits belong to ParityP (the class of parities of accepting paths of polynomial-time nondeterministic machines). Thus this finite-field function has uniform polynomial-time algorithms iff P=ParityP, and has polynomial-size Boolean circuits iff ParityP subset P/poly.

Proof. R63's weighted exact-cover gadget works for an arbitrary Boolean verification circuit, not only a Hamiltonian cycle verifier. Given a CNF F, introduce deterministic gate variables, local truth-table constraints and final acceptance. For each satisfying assignment there is exactly one gate assignment. Use the variable/private-element and constraint/private-element exact-cover reduction, two incidence elements per variable-constraint incidence, then triplicate boundary vertices and use the two-mode cyclic triple gadget. The bijection of R63 gives a polynomial-size simple 3-uniform hypergraph H on 3m vertices, whose perfect matchings correspond one-to-one to satisfying assignments of F. No auxiliary multiplicity modulo 2. Thus its matching parity is parity-SAT. If |H|<m return zero directly.

Let alpha be a root of alpha^2+alpha+1 in F4, and z* have value alpha on the triples of H and 0 on all other triples. The multilinear interpolation formula over characteristic two is

    ghat(z*)=sum_(b in {0,1}^M) g(b) prod_(e:b_e=1) z*_e prod_(e:b_e=0) (1+z*_e).

The only nonzero contributing b select a perfect matching inside H. Each such contribution has exactly the SAME nonzero weight alpha^m (1+alpha)^(|H|-m). Consequently

    ghat(z*)=alpha^m (1+alpha)^(|H|-m) * (# perfect matchings of H mod 2).

Divide by the known nonzero weight to get parity-SAT. This is one evaluation at a point from just {0,alpha}. Conversely, for every fixed output coordinate of an arbitrary ghat evaluation, guess b, compute g(b) and the product in polynomial time, and accept exactly when its corresponding bit is one. The XOR of accepting-path indicators is the desired coordinate. This proves ParityP upper membership. The same argument works when extension degree is polynomially bounded, with the field representation explicit, and a coordinate index as part of the input. Standard Boolean circuit composition gives the nonuniform claims; if query input lengths vary over a polynomial range, combine the polynomially many circuit families by padding/selection. QED.

Theorem H. Computing fhat at extension fields with k=O(log(m+2)) is parity-SAT hard under deterministic polynomial-time Turing reductions, even on points of the form lambda times a Boolean hypergraph indicator. Assuming P=NP, its coordinate bits belong to ParityP. Thus under P=NP, polynomial-time evaluation is equivalent to P=ParityP. Under NP subset P/poly, polynomial-size Boolean evaluation circuits are equivalent to ParityP subset P/poly. The same statements apply to the full Dhat of R63 with all ordinary coefficient and threshold bits, using an extension degree logarithmic in the number of variables.

Proof. Given H as above, form its Boolean indicator b. R63 proves [fhat]^m=PM3_m and lower components vanish. The one-variable polynomial F(X)=fhat(X b) has degree at most M. Interpolate F from M+1 distinct points in an extension field of size >=M+1, then extract its degree-m coefficient PM3_m(b), the matching parity. Such a field of degree ceil(log2(M+1)) can be built uniformly in polynomial time by enumerating binary polynomials of that degree and testing irreducibility, since the candidate count is polynomial in m. Ordinary polynomial interpolation takes polynomial time. Full Dhat supplies the same evaluations by the coordinate restriction and complement from R63. Under P=NP the Boolean f_m and D_n are in P, so the interpolation-formula parity argument of Theorem G applies to each bit. More generally the coordinates are in ParityP^NP without that collapse (complementing the NP query for f is allowed). For the nonuniform upper direction under NP subset P/poly, hardwire polynomial-size decision circuits for f or D into a universal polynomial-time predicate taking that explicit circuit, the field and the evaluation point as data. Its coordinate parity belongs to ParityP, so under ParityP subset P/poly the needed parity circuits exist. Converse follows by composing with the parity-SAT reductions. QED.

Do not confuse these claims with evaluating the original strength predicate on arbitrary field coefficients. FEval is evaluation of the unique F2 Boolean multilinear extension, not recomputation of strength over the extension field. For g the Boolean exact-weight predicate is in P unconditionally, and its F4 evaluation already captures parity-SAT. For D the upper bound needs the indicated decision collapse, not asserted from VP!=VNP. Uniform FEval hardness does not imply that P=ParityP is false.

## 8. Functional field arithmetic versus formal arithmetic

Theorem I. Polynomial-size arithmetic circuits over F4 that evaluate ghat correctly as a FUNCTION on F4^M exist iff ParityP subset P/poly, even though, under VP_F2 != VNP_F2, no polynomial-size arithmetic circuits over F4 compute the FORMAL polynomial ghat.

Proof. The functional equivalence: field operations over F4 can be simulated by constant-size Boolean circuits. Conversely write any input x=a+b alpha with a,b in F2. Then b=x+x^2 and a=x+alpha b. These are field-operation circuits of constant size. Simulate the Boolean evaluation circuit on these bits with XOR=addition, AND=multiplication and NOT=1+x, and reassemble the two output bits in the F4 basis. This computes the correct function on F4, without ensuring the formal polynomial's degree or individual degrees. Apply Theorem G.

Formal separation: R63 shows that a polynomial-size FORMAL circuit for ghat yields a circuit for the VNP-complete PM3, via homogeneous component extraction, over the field of the circuit. If a polynomial with F2 coefficients has polynomial-size circuits with F4 constants, emulate every gate in the F2 basis of F4 using two formal polynomial outputs: addition coordinatewise and multiplication by fixed bilinear structure constants. All indeterminates are in the scalar coordinate at input, and the output polynomial belongs to F2[x], so its scalar coordinate is the desired formal polynomial. Overhead constant per gate. Thus a small formal F4 circuit would give a small formal F2 circuit, contradicting VP_F2 != VNP_F2. QED.

The same basis emulation works for extensions of polynomial degree, with polynomial overhead. Bit extraction on F_(2^k) is also possible by trace with a dual basis, using k squarings per coordinate and field constants; this is a FUNCTIONAL translation only. For ghat, formal lower bounds persist even if the entire parity class happens to have small Boolean circuits. This is a precise barrier to substituting functional evaluation in the assumed VP separation.

Additional consequence: a fixed division-free arithmetic circuit over F2 with s binary gates computing ghat correctly on F_(2^k)^M for k large enough, e.g. 2^k>max(2^s,M), must compute ghat formally. Indeed its formal total degree is at most 2^s; subtract ghat and apply the polynomial grid identity lemma for individual degrees less than field size. Hence under VP!=VNP there is no polynomial-size family of such circuits that works with the SAME circuit on every finite extension, or even on an extension larger than its formal degree bound. This is a statement about extension-uniform field-operation circuits, NOT uniform bit algorithms allowed to examine a field representation or use k-dependent reductions. For fixed finite fields degree reduction modulo x^q-x is exactly the missing step.

In particular P=NP and VP!=VNP together give only the following diagnostic dichotomy: either P!=ParityP, or ghat admits polynomial-time finite-field evaluation on polynomial-degree explicit extensions while remaining formally outside VP. Neither alternative by itself contradicts P=NP. We have not proved that the first alternative implies P!=NP, nor that P=ParityP would force a formal arithmetic collapse. The entire point of the functional/formal distinction is that such an implication cannot be assumed.

## 9. Audit and next decision

| Claim | Status |
|---|---|
| Elementary kernel support rank bound over arbitrary characteristic-two fields | proved |
| Generic geometric uniqueness and tangent injectivity of low-rank lift projection | proved on stated high-rank open locus |
| Generic birational inverse | proved using separability and uniqueness |
| Global polynomial inverse / regular inverse at vertex | impossible, unconditionally |
| Polynomial-size truncated local inverse jets | proved |
| Small global rational inverse circuits | not established |
| Raw unweighted decomposition witness parity | identically zero for t>=1 and n>=2 |
| Distinct rank<=2 lift parity equals decision | disproved (336 nonzero lifts example) |
| ghat F4 evaluation iff parity collapse (uniform/nonuniform) | proved |
| fhat/Dhat logarithmic-degree extension evaluation | parity-hard, matching conditional upper bound |
| Formal ghat lower bound over F4 | conditional on VP_F2 != VNP_F2 |
| VP!=VNP implies Boolean strength decision lower bound | OPEN |
| P vs NP | OPEN |

A: no unconditional or conditional Boolean separation from the assumed arithmetic separation. B: easy perfect-matching recognition, explicit n=4 lift count, and inexpensive local inverse jets are negative controls. C: under P=NP bounded lift prefix search is cheap; the new geometry concerns generic symbolic variables not oracle input bits. D: isolate witness parity, rational inverse, formal inverse and finite-field evaluation rather than equating them. E: current Nov 2026 arithmetic assumptions and 2026 isolation/derandomization records, classical geometry and Hrubes checked as specified; no exhaustive priority. F: characteristic two, infinite field vs finite field, geometric vs F2 uniqueness, formal degree, nonuniform vs uniform, exact weights, partial generic domain, and division all distinguished. G: geometry and parity characterizations are substantive structural changes, not an exponent optimization.

Decision: do not repeat the already failed generic multilinearization compiler. A concrete next algebraic question is whether the rational inverse on the high-rank locus has a polynomial-degree numerator and denominator, or whether it can be obtained from a small number of low-degree contraction identities. This would be a genuine symbolic reconstruction theorem, but not yet a separation mechanism: the local jets above are already easy. More relevant to the original class goal, investigate whether a weight-preserving Boolean-to-formal transfer can be built for a specific NP-complete family while avoiding the easy matching-recognition control. Neither the assumed VP separation nor uniqueness alone provides such a transfer. No change to the separate exterior-algebra automation, no independent verification, and no priority claim.
