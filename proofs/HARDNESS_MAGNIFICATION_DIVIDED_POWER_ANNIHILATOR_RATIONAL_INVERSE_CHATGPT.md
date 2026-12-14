# Round 65: Divided-power annihilators, explicit generic rational lift inversion, and coefficient hardness

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: proved a self-contained generic inverse formula for exterior quadratic-product lifts for n>=12t, polynomial numerator/denominator degree, and uniform construction of 2^{O(t)} poly(n)-size rational circuits; proved conditional VNP hardness of a constituent coefficient even with a supplied high-rank decomposition. No Boolean class separation or lower bound on the inverse rational functions themselves. Only this new CHATGPT file added; no other files or automation changed.

## 1. Context and literature

Read round 63 (HARDNESS_MAGNIFICATION_CUBIC_DIVIDED_POWER_VNP_TRANSFER_CHATGPT.md, blob df10ee76cc2cc5e3422214c57c88ecd0d8aed9fb) and round 64 (HARDNESS_MAGNIFICATION_LIFT_BIRATIONALITY_AND_PARITY_EVALUATION_CHATGPT.md, blob ff89996408636810a655b72fdc2cad722cd6e285) from main, including their decisions and audit. This follows the open degree/circuit question of R64. The previously authorized working assumption is VP_F2 != VNP_F2. All reconstruction identities and upper bounds below are unconditional; the superpolynomial coefficient lower bounds use that assumption. We do not certify the November 2026 arithmetic separation preprints, and do not assume any Boolean separation or pending R007/R008 claims.

For division elimination see Hrubes--Yehudayoff, Arithmetic Complexity in Ring Extensions, https://users.math.cas.cz/~hrubes/PDFs/Extensions.pdf (search excerpt concerning finite-field division elimination), and Dutta--Jindal--Pandey--Saxena, Arithmetic Circuit Complexity of Division and Truncation, CCC 2021, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CCC.2021.25 (abstract and bibliographic record). We supply the elementary polynomial-degree version needed for rational circuits below, without relying on a stronger high-degree result. Hrubes, https://eccc.weizmann.ac.il/report/2015/067/ , establishes the known characteristic-two multilinearization barrier and recalls HC completeness. Mahajan--Saurabh, Some Complete and Intermediate Polynomials in Algebraic Complexity Theory, https://eccc.weizmann.ac.il/report/2016/038/ (revision 2 abstract inspected), considers related 3D-matching polynomials, including families with Booleanized coefficient indicators; distinguish their polynomial definitions from our weighted sum over perfect matchings, with one monomial per matching. We make no claim about their intermediate-polynomial results. Search also included recent mixed discriminant/pfaffian and tripartite matching work, including Matching in Geometric Uniform Hypergraphs, ESA 2026, https://drops.dagstuhl.de/storage/00lipics/lipics-vol388-esa2026/html/LIPIcs.ESA.2026.48/LIPIcs.ESA.2026.48.html (search excerpt). We did not find an identical annihilator recovery formula in this limited search. No exhaustive priority claim, no full audit of these papers, and no reliance on a decision-only reduction as a weighted algebraic reduction.

## 2. Definitions and the divided-power identity

Work over any field K of characteristic two, using the algebraic closure for geometric statements. V=K^n, E=Lambda^2 V, e=binom(n,2), r=2t. Let mu:Lambda^2 E -> Lambda^4 V be the product map. X_t is the affine variety of bivectors of rank <=r, and Y_t is the Zariski closure of its image. For a bivector T, U(T) is its contraction support. For an even homogeneous exterior form H define gamma_j(H) by the squarefree monomial product generating function used in R63.

For Q=mu(T), with T=sum_(i=1)^t A_i wedge B_i (pad with zero pairs if needed), the identity is

    gamma_t(Q) = product_(i=1)^t A_i B_i.                       (1)

It follows from the divided-power addition identity and gamma_j(AB)=0 for j>=2 for quadratic A,B. The latter holds over every characteristic-two field, not just F2: the integral identity gamma_j(AB)=j! gamma_j(A)gamma_j(B) in the universal polynomial exterior algebra on symbolic coefficients reduces modulo 2, and can then be specialized to K. The same reasoning yields gamma_j(Q)=0 for j>t. If rank T=r, choose A_i,B_i a basis of its support by alternating normal form. Because every quadratic squares to zero in characteristic two, (1) shows

    U(T) subset Ann_2(gamma_t(Q)),
    Ann_2(P)={ C in Lambda^2 V : CP=0 }.                        (2)

Unlike the original quartic divided-power height lower bound, the full annihilator is a candidate recovery invariant.

## 3. An explicit witness for exactness of the annihilator

Lemma A. Let W have dimension six with basis p_1,q_1,p_2,q_2,p_3,q_3, and let A=p_1 q_1+p_2 q_2+p_3 q_3. Multiplication by A on Lambda^1 W is injective, and its kernel on Lambda^2 W is exactly K A.

Proof. Write P_j=p_j q_j. A linear basis generator multiplied by A has terms consisting of that generator and one full pair different from its own pair. Such monomials identify the linear generator uniquely and at least one is present. Hence no nonzero linear combination vanishes.

For degree two, split a form into its three diagonal coefficients of P_j and the cross terms taking one generator from each of two different pairs. Every cross monomial has exactly one remaining full pair available for multiplication by A. Its resulting four-monomial has two singleton pairs and one full pair, which uniquely identify the cross monomial. These monomials cannot cancel a diagonal contribution. Thus any kernel element has no cross terms. For a diagonal form sum b_j P_j, its product with A is sum_(i<j)(b_i+b_j) P_i P_j, zero iff all three coefficients agree. This gives K A. QED.

Theorem B. Assume n>=6r=12t. Choose r disjoint six-dimensional coordinate blocks W_1,...,W_r, each with the quadratic A_i from Lemma A, and let W_0 be the unused coordinate space. Define U_0=span(A_1,...,A_r), T_0=sum_(i=1)^t A_(2i-1) wedge A_(2i), Q_0=mu(T_0). Then

    Ann_2(gamma_t(Q_0)) = U_0,                                (3)
    mu restricted to Lambda^2 U_0 is injective.                (4)

Proof. By (1), P=gamma_t(Q_0)=product_i A_i, a nonzero element of multidegree two in every W_i for i>=1 and zero in W_0. Decompose Lambda^2 V as the direct sum of the within-block quadratics and the cross-block tensor products. Multiplication by P sends each summand to a DISTINCT multidegree, so these pieces cannot cancel. Within W_i for i>=1 its kernel is K A_i by Lemma A, tensoring with the other nonzero block factors. Within W_0 multiplication is injective because P has no W_0 variables. For a cross-block piece W_i tensor W_j, its map is the tensor product of the two injective degree-one multiplication maps (or the identity on W_0) and nonzero factors from all other blocks. Thus it is injective. The direct sum of the within-block kernels is exactly U_0. Finally the products A_i A_j for i<j are nonzero and have distinct multidegrees, so are independent. This proves (4). QED.

The six-dimensional block matters: in four dimensions multiplication Lambda^2 W -> Lambda^4 W has a larger kernel; the proof cannot replace the witness block by a single decomposable pair. No assertion that every rank-r lift or every high-minimum-rank support satisfies (3) is made.

## 4. Generic reconstruction by a fixed set of linear equations

Theorem C. For n>=12t there is a nonempty Zariski open subset O of Y_t on which the following construction gives the unique rank-<=r lift, for every point of O that is in mu(X_t). In fact the rational inverse has values in X_t and is a right inverse on O after restricting to the open set where its denominators are nonzero. In particular mu is birational. The supporting rank and uniqueness mechanism is independent of the high-rank support bound used in R64.

Proof and explicit construction. Define the matrix K(Q) of multiplication C -> C gamma_t(Q) from E to Lambda^{4t+2} V in coordinate monomial bases. Its entries are zero or coefficients of gamma_t(Q), hence homogeneous polynomials of degree t in Q. Though there are exponentially many possible rows, we will use a fixed list of at most e-r.

By (2), rank K<=e-r on the rank-exactly-r image. Such points are dense in Y_t, since X_t is irreducible and its rank-r locus is dense, so the same rank upper bound holds on all Y_t by vanishing minors. By (3) rank=e-r at Q_0. Fix an (e-r)-by-(e-r) nonzero minor at Q_0, with a specified row list I and column list J; write its determinant Delta(Q). Let the r other columns be P. For each j in P, define a vector N_j in E with P-coordinates Delta times the jth unit vector and J-coordinates given by the negative adjugate of K_(I,J) times K_(I,j). These polynomial vectors have degree d_0=t(e-r). Whenever Delta !=0 on Y_t, they form a basis of ker K(Q), after dividing by Delta if desired. The selected rows span the row space on this open set, so their kernel is the full annihilator. This statement uses the rank upper bound on Y_t, not on arbitrary ambient Q.

Let c=binom(r,2). Form the matrix L(Q) whose c columns are the coefficient vectors mu(N_i wedge N_j), i<j in P. Entries have degree 2d_0. At Q_0, the N_j are a basis of U_0, so (4) gives independent columns. Fix a c-row square minor nonzero at Q_0, with determinant Theta(Q). For Q with Delta Theta !=0, solve the c-by-c system for coefficients h_ij, using these rows of Q as the right-hand side, and set

    R(Q)=sum_(i<j) h_ij N_i wedge N_j.                         (5)

On a dense subset of Y_t consisting of actual images of rank-r T with Delta Theta !=0, (2) and dimensions imply U(T)=ker K(Q). Therefore T belongs to Lambda^2 ker K and the full equation mu(T)=Q has a solution therein. The selected system is nonsingular, so R(Q)=T. This dense subset exists because its preimage contains the rank-r witness T_0, and X_t is irreducible.

The equalities mu(R(Q))=Q and rank(R(Q))<=r follow on all Y_t with Delta Theta !=0 by clearing denominators and using the polynomial identity on that dense subset. The rank bound also follows directly from (5). Thus on this nonempty open subset every Q is an actual image. To prove pointwise uniqueness, note gamma_t(Q) is nonzero there (otherwise K would vanish). Any competing lift of rank <=r must have rank exactly r, by the vanishing of higher divided powers for a shorter decomposition. Its support then equals ker K by (2). On this support mu is injective, by the nonzero Theta minor. Hence the lift equals R(Q). This proves the asserted birationality directly, without a separate tangent-space/separability argument. QED.

The open subset may exclude valid and even uniquely liftable inputs. It is not a global algorithm on every high-rank input, nor a polynomial inverse of the entire cone. R64's nonregularity theorem remains applicable. For n sufficiently large the open set here intersects R64's geometric high-minimum-rank locus, because both are nonempty opens in the irreducible X_t after pullback. We do not identify the two loci.

## 5. Degree bounds and an effective rational circuit

Theorem D. Every coordinate of the generic inverse (5) is a quotient of polynomials of degrees at most

    denominator: D=2 t(e-r) binom(r,2),
    numerator:   D+1.

In particular D=O(n^2 t^3). A rational circuit for the simultaneous inverse coordinates, over F2, of size 2^{O(t)} poly(n) can be constructed uniformly in the same time, for n>=12t. It uses ordinary arithmetic and divisions; the fixed minor denominators are nonzero on the specified open set. For t=O(log n) the size and construction time are polynomial in n. No bound on all-input finite-field success is implied.

Proof. N_i has homogeneous degree d_0, so L entries have degree 2d_0 and Theta degree D. Cramer's rule gives a common denominator Theta for the h_ij and numerators of degree 2d_0(c-1)+1 (replace one column by Q). Multiplying each numerator by N_i wedge N_j adds 2d_0, giving D+1. Sum with the same denominator. These bounds are valid even if cancellation further reduces degree. No division by Delta in the final expression is necessary because the N_i are already scaled basis vectors.

For the circuit construction, every selected entry of K is either zero or the coefficient of gamma_t(Q) on a specified 4t-set S (a row monomial minus the column's pair if the pair is contained in the row). For a subset R of S of size divisible by four, define H(empty)=1 and

    H(R)=sum_(B subset R, |B|=4, min(R) in B) Q_B H(R minus B).

This sums over partitions into four-sets exactly once, giving the coefficient of gamma_(|R|/4)(Q) on R. Memoize the subexpressions in a DAG over the at most 2^(4t) subsets; each recursion uses O(t^3) choices. Thus each needed matrix entry has a circuit of size 2^{O(t)}. There are at most e^2 entries in selected rows. Compute adjugates and determinants by polynomial-size division-free determinant circuits (e.g. Berkowitz) or ordinary polynomial matrix arithmetic with fixed nonzero pivot charts. Compute L, Theta and Cramer numerators, then divide by Theta. The overall size is 2^{O(t)} poly(n). All operations except this controlled coefficient computation are polynomial-size linear algebra.

The row and column lists can be selected uniformly without enumerating the ambient Lambda^{4t+2} basis: at the explicit F2 witness Q_0, gamma_t(Q_0)=product A_i has exactly 3^r monomials, each a product of one pair per block. Multiply each monomial by each coordinate pair, omitting overlaps, and XOR duplicate row entries. At most e*3^r nonzero row positions need to be stored. Gaussian elimination selects the minor of K; its selected entries as formal expressions are then computed by the recursion. Compute the basis N_j at Q_0 and choose the minor of L by polynomial linear algebra in the ordinary quartic coefficient dimension binom(n,4). This proves uniform constructibility. QED.

In particular the earlier local-jet upper bound in R64 does not by itself imply this global result; the annihilator provides an independent rational formula with a degree bound. Conversely a polynomial bound on numerator/denominator DEGREE does not give polynomial circuit size, because the coefficients of K may themselves be hard. The next section establishes that obstacle rigorously.

## 6. Weighted tripartite matching polynomial

For an even integer m=2t define

    M_m(z)=sum_(pi,sigma in S_m) product_(i=1)^m z_(i,pi(i),sigma(i)).

This is the perfect matching polynomial of the complete 3-partite 3-uniform hypergraph with m vertices in each part. It is VNP-complete over F2 under polynomial-size projections (the even-index restriction is harmless by adding a forced triple). We include the weighted reduction to avoid importing ordinary NP-completeness as a sufficient premise.

R63, Section 6 gives a weight-preserving bijection from directed Hamiltonian cycles to labeled exact covers: take a deterministic polynomial-size verifier with unique gate assignment, use private variable and constraint elements, and two incidence elements for consistency. It then uses the following triple gadget for each original set e. Triplicate each boundary vertex into one copy of each of three colors. In e enumerate these boundary copies u_j in order of complete consecutive color triples (colors j mod 3); introduce a_j,b_j,c_j for j=1,...,l where l=3|e|. Use

    S_j={u_j,a_j,b_j},
    U_j={a_j,b_(j+1),c_j}, cyclically,
    G_k={c_(3k-2),c_(3k-1),c_(3k)}.

The same local proof as R63 applies: coverage of a_j and b_j forces all S_j selected or all U_j selected. In the former mode all G_k are forced and all boundaries covered; in the latter none of the boundaries or G_k are used. Only S_1 carries the original weight, other triples weight 1. Therefore exactly one gadget matching per mode, and exactly one global matching per original exact cover.

The additional point is that this gadget is 3-PARTITE. Give u_j color d_j cycling 0,1,2. Give a_j color d_j+1, b_j and c_j color d_j+2, modulo 3. Then b_(j+1) has color d_j, so S_j and U_j each contain all three colors; each G_k also does by consecutive cycling. All three color classes have equal cardinality (triplicated original vertices plus gadgets with equal counts of each color). The result is a simple tripartite hypergraph. Project variables of its missing triples to 0 and present triples to their prescribed weights. Pad one isolated forced triple of weight 1 if the common part size is odd, yielding a polynomial-size projection of M_m to HC. Since HC is VNP-complete over F2, this proves hardness. Membership in VNP follows from the ordinary polynomial-size Boolean matching verifier with a unique gate assignment, arithmetized with a polynomial-degree product of local constraints and witness marker monomials, as in R63. No unweighted parity-only reduction or extra multiplicity is used.

## 7. Divided-power coefficient hardness, even on the good locus

Theorem E. For m=2t and V containing 2m=4t coordinate variables y_1,...,y_m,z_1,...,z_m, let

    C_i=sum_(j,k) w_(i,j,k) y_j z_k,
    Q(w)=sum_(a=1)^t C_(2a-1) C_(2a).

The coefficient of gamma_t(Q(w)) on the product of all 2m displayed variables is precisely M_m(w). Thus a single specified coefficient of the top divided power is VNP-hard even when the input comes with a decomposition into t products. The same hardness holds for an explicitly padded high-minimum-rank, geometrically unique lift family of polynomial ambient dimension.

Proof. Identity (1) gives gamma_t(Q(w))=product_i C_i. In a nonzero term contributing to the specified coefficient, the selected y-indices and z-indices are each permutations. The weights are exactly the matching monomials, each once. This proves the equality. The substitution from w into Q coefficients is a degree-two polynomial map of polynomial circuit size, and the factor list itself is linear in w. Hence a polynomial-size formal circuit for this coefficient, even with the factor list supplied, would compute M_m, contradicting VP_F2 != VNP_F2.

For the high-rank version, add r=m disjoint coordinate blocks, separate from the core y,z variables, each of even size B=32t^2+2. Let H_i be a full-rank standard quadratic in block i. Replace each C_i by A_i=C_i+H_i, and Q by the sum of the paired products of A_i. For ANY specialization of w over an algebraically closed field of characteristic two, every nonzero linear combination of the A_i has rank >=B on at least one private block, because that block contains only its corresponding H_i. Thus their span has dimension r and minimum rank >32t^2. By R64 the displayed bivector lift is the unique rank-<=r lift. Its decomposition and even its lift are already explicitly given by polynomial-size formal circuits in w. Restriction back to the core variables gives the same gamma_t coefficient, and the ambient dimension 4t+r B is polynomial in t. This proves the strong promised statement. In particular coefficient hardness does not mean finding the lift on this very family is hard: the lift is directly supplied, and the private anchors also make recovery trivial by direct coordinate reading. QED.

For a coefficient indexed by any fixed coordinate 4t-set S, rename the core into S. Thus the individual nonzero types of entries of K used in Section 4 are hard as general functions on the low-strength image when t grows and n is an appropriate polynomial in t. This is not a claim that every entry remains hard after imposing the special anchor witness or choosing a constant t.

Theorem F (rational-circuit version on a dense open). Fix a sequence n(t)>=12t polynomial in t. Under VP_F2 != VNP_F2, there is no polynomial-size family of rational arithmetic circuits over F2 that computes a specified coordinate 4t-set coefficient of gamma_t(Q) on a dense open of Y_t (for all t), with each division well-defined generically on Y_t.

Proof. Compose a hypothetical circuit with the polynomial parameterization Q=sum A_i B_i, where the factor coefficients are independent formal variables. This parameterization has dense image, hence its denominators are not identically zero after composition in the rational-function field. The result is a rational circuit for the polynomial product coefficient of degree 2t in the factor variables. Eliminate divisions at polynomial overhead in circuit size and output degree. For clarity, one elementary finite-field argument is as follows. Represent each gate as a quotient of two polynomials without expanding monomials. Their syntactic degrees are bounded by 2^{O(s)} for circuit size s (composition adds polynomial size). All required denominator and divided-numerator polynomials are nonzero. Their product has degree <=2^{O(s)}. A finite extension of F2 of degree O(s+1) has enough elements for a shift point avoiding every zero, by the grid nonzero-polynomial lemma. Fix such a shift as nonuniform constants. At that point each inversion is replaced by the truncated geometric series through degree 2t, and arithmetic is performed using homogeneous-component lists. The output is a polynomial of degree <=2t, so its entire shifted polynomial is recovered by truncation; undo the shift. This costs poly(s,t) field operations. Simulate extension-field constants and operations coordinatewise over F2, using the polynomial-degree extension basis and the scalar-coordinate output. This supplies a division-free F2 circuit of polynomial size. Now specialize the factor variables to the C_i in Theorem E, with unused coordinates zero; no rational denominator remains to cause an invalid specialization. The result computes M_(2t), contrary to VP_F2 != VNP_F2. QED.

The proof must eliminate divisions BEFORE specializing to the hard family, because a rational circuit defined generically may be undefined on that particular family. The argument uses only polynomial output degree and elementary shift/truncation, and agrees with the classical division-elimination literature. No lower bound on the rational inverse R(Q) follows: its composition with the same parameterization gives the known bivector T of degree two in the factors, not the hard product coefficient. Hard intermediate expressions might cancel in all final inverse coordinates. We have not ruled out a different polynomial-size rational reconstruction, or a determinant-ratio formula in which the hard factors cancel.

## 8. Exact finite checks

Executed sparse binary exterior multiplication and independent Gaussian rank computation at the explicit six-dimensional-block witnesses:
 t=1, n=12, e=66, nonzero matrix rows=234, rank=64, nullity=2;
 t=2, n=24, e=276, nonzero rows=9396, rank=272, nullity=4;
 t=3, n=36, e=630, nonzero rows=196830, rank=624, nullity=6.
For each test, form the 3^(2t) monomials of product_i A_i, multiply by each of the e coordinate quadratics, XOR duplicates into sparse rows, and compute row rank with exact BigInt Gaussian elimination. These confirm the annihilator dimension at the witness; they do not test all lifts or measure arithmetic circuit size. Also checked 3255 local triple color conditions for the tripartite gadget at set sizes 1 through 30. No full symbolic inverse implementation or machine-formal proof attempted. The bijection and annihilator identities rely on the mathematical proofs, not on the finite tests.

## 9. Audit and next decision

| Claim | Status |
|---|---|
| Exact annihilator at six-dimensional block witness | proved |
| Generic support recovery and birationality for n>=12t | proved with explicit open set |
| Rational inverse numerator/denominator degrees O(n^2 t^3) | proved |
| Uniform rational circuit construction 2^{O(t)} poly(n) | proved |
| Recovery on every high-rank point | not established |
| Weighted tripartite perfect matching polynomial VNP-complete | proved via R63 bijection with explicit coloring and HC completeness |
| Single top divided-power coefficient VNP-hard with supplied high-rank lift | proved |
| Polynomial rational circuit for that coefficient on dense image | ruled out under VP_F2 != VNP_F2 |
| Polynomial rational circuit for the inverse itself for growing t | OPEN |
| StrengthDecision Boolean circuit lower bound / P vs NP | OPEN |

A: no class separation, coefficient hardness is formal and conditional. B: explicitly supplied high-rank lift is a decisive easy-reconstruction control despite hard product coefficient. C: no free expansion of the exterior algebra; selected entries computed by a charged 2^{4t}-subset recursion. D: low degree does not imply small arithmetic circuits, hard entries do not imply hard ratios, P=NP does not imply formal reconstruction. E: limited literature checked as specified, no priority claim. F: fixed vs growing t, generic vs every high-rank input, finite vs algebraically closed field, rational specialization and formal vs functional computation explicitly distinguished. G: genuine inverse formula, degree bound and hardness of a constituent, not merely tightening a previous rank threshold.

Decision: preserve the annihilator formula as an independent algebraic result. The natural next bounded question is whether the ratios in (5) can be computed directly from Q using polynomially many low-degree contractions, WITHOUT computing any individual hard gamma_t coefficients. To attack the original P vs NP problem, such an algorithm would still need a specific mechanism that transfers Boolean decision complexity to a formal VNP-complete quantity; the easy-reconstruction family here explicitly rules out inferring that transfer from the divided-power evaluation itself. No demonstrated Boolean lower-bound mechanism. No independent review, formal proof verification or change to the separate automation.

## Auditor revision (2026-12-14, second AI audit, run 235)

Scope: whole file read line by line; Sections 2 to 8 (identity (1), inclusion (2), Lemma A, Theorems B, C, D, the tripartite gadget, Theorems E, F and the finite checks) audited step by step and rederived by hand, with numerical tests over F2. The parts of round 63 (Section 2, Section 6) and of round 64 (Lemma B (i)) used here were read in the same run. Not audited: Section 1 (literature; no paper opened), Section 9 (commentary), Valiant's theorem for HC. No statement was changed. Verdict: second AI audit: no gap found (this is not the independent human review the repository requires). Details: audits/AUDIT_HARDNESS_MAGNIFICATION_DIVIDED_POWER_ANNIHILATOR_RATIONAL_INVERSE_CHATGPT.md; script audits/scripts/audit_divided_power_annihilator_pass1.py.

1. Section 8: reproduced exactly (234, 9396, 196830 nonzero rows; ranks 64, 272, 624; 3255 colour conditions).
2. Theorem C: MINOR. 'for every point of O that is in mu(X_t)' is redundant, every point of O is in mu(X_t). Remark: R(Q) is a lift of rank <= r on all of Y_t with Theta != 0; Delta != 0 is used for uniqueness. Delta and Theta have F2 coefficients, so the inverse is defined over every subfield.
3. Theorem C, numerical remark: the construction was executed with one fixed chart for t = 1 (n = 12) and t = 2 (n = 24); every point with Delta Theta != 0 was reconstructed exactly. Over F2 the chart is small: among 1500 random dense F2 points (t = 1) only 5 have Delta Theta != 0, although Ann_2(gamma_1(Q)) = U(T) held at 300 of 300 such points. This agrees with the caveat 'No bound on all-input finite-field success'.
4. Theorem E: MINOR (wording). The hardness of the coefficient is under composition with the quadratic map w -> Q(w) (a circuit-size reduction), not under projections. The minimum-rank claim holds because the alternating matrix of a nonzero combination contains a full principal block c_i H_i.
5. Theorem F: MINOR (remark). The proof uses n(t) >= 4t only.
6. Section 6: the gadget is that of round 63 Section 6 Step 2 unchanged; the colouring is correct (b_1 has colour d_l because 3 divides l); sets are nonempty by round 63 Step 1.
