# Round 61: Core proof audit and exact Boolean synthesis beyond the exterior top symbol

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: same-session fresh derivation and audit, not independent expert review. The principal R53, R58 and R60 claims survive the checks below. New results: exact two-AND-layer synthesis via a quotient of the Boolean function ring; an explicit family of homogeneous degree-d functions with an exterior top-symbol synthesis of at most d-1 ANDs but unrestricted exact Boolean synthesis requiring at least ceil(d(d+1)/4) ANDs; polynomial-time exact evaluation of that family. No P vs NP separation. Only this new CHATGPT file is added; no other files or automation changed.

## 1. Sources, scope and prior art

Fetched the main-branch notes:
- Round 53, HARDNESS_MAGNIFICATION_OBDD_DETERMINISTIC_BALANCED_MERGE_CHATGPT.md, blob d282c12719b926a9ca70c9943311ea254d1ae8ac.
- Round 58, HARDNESS_MAGNIFICATION_TOTAL_SEARCH_HALVING_AND_ROUND_BARRIER_CHATGPT.md, blob 471a0176e728434635f8cd948d3043c3a1c73079.
- Round 60, HARDNESS_MAGNIFICATION_EXTERIOR_BOOLEAN_TRANSFER_CHATGPT.md, blob 586211a7949ffc98c0b5c5a7546c9b597245f7b4.
This audits selected core theorems, not every auxiliary claim of every round or the full theorem registry.

Rechecked GKST, Deterministic Identity Testing for Sum of Read-once Oblivious Arithmetic Branching Programs, CCC 2015, https://drops.dagstuhl.de/storage/00lipics/lipics-vol033-ccc2015/LIPIcs.CCC.2015.323/LIPIcs.CCC.2015.323.pdf , Sections 3.1--3.2, Theorem 3.2, PDF page 11 (zero-indexed) screenshot. The whitebox result applies over an arbitrary field; the large-field requirement is introduced separately in Section 4 for blackbox PIT. The proof below rederives its multilinear Boolean-grid special case and is not a new PIT theorem. Bisht--Saxena, https://eccc.weizmann.ac.il/report/2020/042/ , concerns O(log s)-variate size-s constant-width ROABPs. It does not provide polynomial-in-n blackbox PIT for our n-variable size-O(n) unknown-order class.

Boolean MC literature: Boyar et al., Boolean Functions with Multiplicative Complexity 3 and 4, https://www.nist.gov/publications/boolean-functions-multiplicative-complexity-3-and-4 , classical dimension lower bound; Mirwald--Schnorr, The Multiplicative Complexity of Quadratic Boolean Forms, https://www.sciencedirect.com/science/article/pii/0304397592902358 , quadratic simultaneous synthesis precedents. Related recent claims in Unrestricted Boolean Multiplicative Complexity of Four-Term Binary Polynomial Multiplication, https://arxiv.org/abs/2608.30238 , and The Multiplicative Complexity of the Three-bit Low-half Multiplier, https://arxiv.org/abs/2611.15992 , concern other specific functions and unrestricted nonlinear reuse; inspected abstracts, not their proofs. The quotient characterization and explicit top-versus-exact family below are proved independently of these claims. Cauchy--Binet, cancellation of non-involution permutations in symmetric characteristic-two determinants, and the dimension lower bound are standard. No exhaustive priority claim, including possible prior observations of the exact family. For R58 the imported Stockmeyer and relativized Sipser--Gacs--Lautemann results remain standard dependencies, as cited in R58. No new proof of these general theorems.

## 2. R53 audit: self-contained Boolean-grid whitebox PIT

All functions here are multilinear polynomials, over F_2 or any fixed finite field, represented by matrix products whose layers are univariate linear interpolants of two matrices. Equality on the Boolean grid is equivalent to formal identity. A constant-width restriction stays constant-width in its induced order; disjoint-variable products concatenate without increasing width; sums of r programs with a COMMON given order have width at most the sum of their widths (block direct sums).

Lemma A (GKST special case, rederived). Deterministic identity testing of a given sum of c such width-w programs, each with its own supplied order, takes poly(n) time and space for fixed c,w.

Proof. For one program, propagate a basis of reachable prefix row vectors, starting with the initial row. At every layer multiply each basis vector by its 0 and 1 transition matrices and retain a basis. The span contains exactly the span of all actual reachable vectors, by induction. The program is zero iff the terminal column annihilates this span.

For c>1, write the target as A-B, with A one program and B a sum of c-1 given programs, incorporating signs in boundary vectors. If A is zero, recurse on B. Otherwise follow A's order. At each prefix length i, choose a basis of reachable row vectors indexed by actual prefix assignments from one-step extensions of the previous basis (initial empty prefix). For each such extension p b, record its linear dependence on the new basis, including the zero relation when appropriate. There are at most 2w such relations per layer and at most w terms on their right-hand sides. The same relations hold for the residual polynomial functions of A, since every reachable row is subsequently multiplied by the same suffix matrix product.

Test every recorded relation on the corresponding residual functions of B. Each restriction of one summand of B has width <=w and its own original induced order. For that summand combine the at most w+1 restricted programs in the relation by block direct sum, obtaining width <=w(w+1). Across different summands keep the c-1 orders separate. Thus checking each relation reduces to identity testing a sum of c-1 programs of width <=w(w+1), handled recursively. Finally verify equality A=B at every terminal basis assignment by direct evaluation.

Necessity is immediate. For sufficiency, expand the residual polynomial at an arbitrary prefix in terms of the chosen basis residuals by induction. Start at the empty prefix; when one more bit is fixed, restrict the previous expansion and substitute the recorded one-step relations. The same expansion holds for both A and B since the verified coefficients coincide. At the full prefix these residual functions are scalars, which agree on the terminal basis. Thus A and B agree at every Boolean address. Zero reachable spans may be represented by the empty basis; if A is nonzero, no prefix layer has zero span. This proves the test.

The recurrence uses O(nw) calls with c decreased by one and width changed to w(w+1), plus polynomial overhead. Fixed c,w imply polynomial time; depth-first recursion also takes polynomial space. Over a fixed field the bit cost is polynomial. No large-field evaluation or blackbox hitting set is needed. This is the substance of GKST's standard dependency method specialized to Boolean-grid evaluation rather than coefficient partials. QED.

Audit of R53's subsequent steps:
1. The residual F-L P^-1 R has at most c+r^2 c^2 terms of width w: restrictions preserve each summand's width, and left/right factors use disjoint variables. Test zero with Lemma A. A nonzero multilinear polynomial has a Boolean nonzero point, found by successively restricting variables and testing. The new pivot row/column cannot repeat, because residual vanishes on the previous pivot rows/columns. Schur complement proves exact rank increment. Stop once truncated rank exceeds w.
2. Prefix flattening rank <=w is equivalent to a width-w representation in that order. With pivot rows as bases, evaluation on chosen pivot columns solves the exact transition coefficients. For f=0 handle separately. All pivots refer to the compact given representation, not a reread of raw table.
3. The divide-and-conquer good-path search between comparable cuts considers all balanced middle vertices. Even if all middle vertices fail their good-rank test, their enumeration is charged: at depth j the work per recursion node is bounded by 2^ceil(k/2^j) poly(n), while earlier branching contributes at most product_(h<j) 2^(ceil(k/2^h)+1). Sum of exponents including the final enumeration is <=2k+O(log(k+2)). Hence O(4^k poly(n)) time and poly(n) stack space.
4. ANY balanced cut of rank r<=w gives exact skeleton factorization of f. Its scalar factors are restrictions of the ORIGINAL promised single-width-w function. Each has some good induced order even when the chosen cut is not a global prefix. Thus reconstruct each on <=ceil(k/2) variables in O(4^ceil(k/2) poly(n)) time; the at most 2w reconstructions total O(2^k poly(n)). Multiplying and summing gives <=w^2 width-w terms. No reliance on submodularity or arbitrary cut extendibility.
5. A parent of two lexicographic subtable representatives is (1-x)f0+xf1, with <=2w^2 terms. The original promise applies to every subtree restriction, so the preceding compression restores <=w^2 terms. There are 2^(n-k) nodes of height k and each costs 2^k poly(n). Sum over k and store O(n) representatives: 2^n poly(n) time, poly(n) space. Large costs at a single update and at terminal computation are allowed by this total-time model.
6. Off promise, the procedure is clocked and may return failure or may return a valid equivalent representation without certifying single-width-w membership; no decision of promise membership is claimed. The output on promise is a constant sum, not necessarily a single optimal-order OBDD or ROABP. In particular no claimed resolution of general order-finding NP-hardness.

Verdict: main deterministic R53 theorem passes this fresh derivation, with a self-contained proof of the needed PIT special case. Did not implement the full GKST/merge pipeline, certify novelty or independently review R53's separate randomized jet result. No change to R53 status in registry.

## 3. R58 audit: oracle-totality and a sharper negative control

The finite-description version-space algorithm is correct with a deterministic verifier and totality on EVERY oracle function. The predictor may be improper, and it must be fixed throughout one simulated verification; it is defined by a fixed deterministic predicate on the transcript. Multiplicity of descriptions does not matter: on a failed prediction, at least a constant fraction of the actual surviving descriptions disappears; the true description remains. Counts N0,N1 are #P counts on explicit polynomial-length inputs, including all transcript bits and padded circuit encodings. A fixed-factor Stockmeyer approximation with NP oracle gives a BPP^NP promise comparison. A total fixed PH language extending the forced answers follows by relativized SGL. It chooses a bit supported by at least 1/3 of descriptions. It need not give exact counts. The existential witness-prefix predicate with the deterministic predictor is in a fixed PH level. At most ceil(L/log_2(3/2))+1 batches, each at most r word queries, suffice. All PH calls have short ordinary inputs and no direct hidden oracle access. Under P=NP they run in ordinary polynomial time; under NP subset P/poly they have nonuniform polynomial-size circuits. The latter statement uses fixed PH levels and all-length nonuniform circuits, not a uniform NP algorithm.

One minor wording clarification: with an integral class size bound |H|<=2^L, the exact-halving proof ensures at most floor(log2 |H|) failed rounds, followed by a success; with approximate halving one can use the stated safe ceiling bound. No reliance on learning the unique underlying representation. The singleton-indicator partial-promise counterexample remains valid, since the all-zero improper predictor has no accepted witness.

New observation strengthening the existing pointer control: the exponential two-batch lower bound holds even with a NONADAPTIVE three-query verifier. Change the witness from the final value C to the full tuple (A,B,C) and check f(0,0)=A, f(1,A)=B, f(2,B)=C. All three addresses are determined by the proposed witness before the verifier reads any answers. The relation is total for all functions, and a valid tuple necessarily contains the final value. On the same sparse family of O(n)-gate maps, every two-batch solver of this new relation would solve the old task by returning its third component, so the existing distributional lower bound applies without any change. Three sequential queries solve it. Thus nonadaptivity of verification alone cannot replace the robust-trace condition in R57. This is a simple consequence, not a new computational separation.

Verdict: the main halving/PH theorem passes the fresh audit. No full independent proof of Stockmeyer, and no new general oracle lower-bound mechanism. Do not equate P=NP with exact counting or apply the algorithm to arbitrary partial promises.

## 4. R60 audit and exact two-layer synthesis formula

Let B=F_2[x_1,...,x_n]/(x_i^2-x_i), the Boolean function ring, with its unique multilinear ANF basis. Let B_{<=j} denote its degree filtration, A=B_{<=1} its affine subspace, and E the homogeneous quadratic subspace in the chosen input coordinates. Identify E with Lambda^2 V as vector spaces, NOT as rings. A decomposable quadratic means the degree-two component of the Boolean product of two linear forms, equivalently their exterior wedge. Zero is harmless.

R60's top-only formula is correct: if W is the span of first-layer degree-two parts and T is the lift of the selected second-layer products, U(T) subset W and rank(T)/2 <= number of second gates. Conversely any lift can be produced from a decomposable-spanning cover of U(T) and the alternating normal form. This uses the equality of the top-degree multiplication with exterior multiplication only when the degrees of the two inputs are bounded by two. The top-only formula does NOT control cubic or quadratic contamination.

Theorem B (exact synthesis). For a specified Boolean function f of ANF degree <=4, write M_2(f) for its minimum AND count among XOR--AND circuits of AND-depth <=2 with exact output f. For every subspace W of E generated by decomposable quadratics let H_W=A direct-sum W, a vector subspace of B_{<=2}. Define the linear map

    m_W: Lambda^2 H_W -> B_{<=4}/H_W,
    m_W(u wedge v) = uv + H_W,

where uv is actual Boolean-ring multiplication. Then

    M_2(f) = min_W [ dim W + (1/2) min_{m_W(T)=f+H_W} rank T ].          (1)

An empty fiber has cost infinity. Rank is the bivector contraction rank on H_W, not a flattening rank of f. The minimization includes W=0. No claim of efficient computation of the minimum.

Proof. The multiplication followed by quotient is alternating: every Boolean function satisfies u^2=u, and u belongs to H_W, so m_W(u,u)=0. It is bilinear and symmetric, giving the exterior-square map in characteristic two. For any circuit, let W be the span of first-layer quadratic components. Each component is decomposable, and dim W <= number of first-layer gates. After free affine corrections the space available between layers is precisely H_W (or a subspace thereof if the circuit does not use every available wire). Every second-layer gate multiplies two elements of H_W. The output is an element of H_W plus a sum of selected second products. Hence it supplies a lift T with rank <=2 times the number of second-layer gates, proving the lower bound.

Conversely choose W and a lift T of even rank 2r. A basis of W can be selected from its decomposable generating set. Each of the dim W basis quadratics can be obtained EXACTLY from one first-layer AND followed by a free affine correction to remove its degree <=1 part. All of H_W is now available at no extra AND cost. Alternating normal form writes T as r simple wedges, giving r second-layer products. The difference of their sum from f belongs to H_W, so add it with free XOR/affine operations, obtaining exact f. This proves (1). Full W=E ensures all degree<=4 monomials can be produced, so a finite minimum exists. QED.

The key is that the target is a coset in the Boolean-ring filtration, not an exterior quartic. The quotient retains precisely the cubic, quartic and ungenerated quadratic constraints that R60's exterior optimization discards. The formula remains valid for lower-degree functions and does not assume homogeneous first or second inputs.

## 5. Explicit homogeneous-extraction gap, valid against unrestricted exact circuits

Theorem C. For every integer d>=3, there is an explicit homogeneous degree-d Boolean ANF F_d in n=d+binom(d,2)=d(d+1)/2 variables with the following properties:
(i) F_d is the degree-d ANF component of a function computed by d-1 AND gates, arranged in a balanced product of d linear forms (depth ceil(log_2 d)).
(ii) Every XOR--AND circuit computing F_d EXACTLY, even with unrestricted AND-depth, uses at least ceil(n/2)=ceil(d(d+1)/4) ANDs.
(iii) F_d has a uniform polynomial-time evaluation algorithm in n, and hence polynomial-size ordinary Boolean circuits.
For d=4, the top-only depth-two cost is exactly 3 by R60 (or the degree-four condition), while the exact unrestricted cost is at least 5, a fortiori the exact depth-two cost is at least 5. This is not a lower bound against arbitrary P/poly evaluation or a new class separation.

Proof. Index original Boolean variables by x_i (1<=i<=d) and x_ij (1<=i<j<=d). Let A be the d-by-n binary matrix with columns e_i and e_i+e_j. Define

    y_i = x_i + sum_(j != i) x_min(i,j),max(i,j),
    z_ij = x_ij.

This is an invertible linear coordinate change. Let F_d be the homogeneous degree-d ANF part of P=product_i y_i in the original x coordinates. Computing P takes d-1 AND gates (balance the product if depth matters). The exterior top symbol is the nonzero decomposable wedge of the independent y_i.

Cauchy--Binet gives the exact polynomial identity over F_2:

    det(A diag(x) A^T) = sum_(S subset [n], |S|=d) det(A_S)^2 prod_(a in S) x_a
                      = sum_S det(A_S) prod_(a in S) x_a
                      = F_d(x).                                  (2)

The last equality follows because the coefficient of a squarefree degree-d monomial in product_i y_i is the permanent of A_S, equal to its determinant in characteristic two; Boolean reduction of repeated-variable terms of total degree d cannot affect the degree-d component. The determinants are binary scalars, so their squares equal themselves. This also establishes uniform explicitness: coefficient computation is Gaussian elimination, and evaluation of (2) on a Boolean input is polynomial time in n even without expanding the exponentially many potential monomials.

In the (y,z) coordinates the symmetric matrix A diag(x) A^T has diagonal y_i and offdiagonal z_ij. In the determinant expansion, a permutation with a cycle of length >=3 cancels with the permutation obtained by reversing its first such cycle (choose the cycle with smallest contained vertex, an involutive pairing). The remaining permutations are involutions, i.e. matchings on [d] with unmatched fixed points. In the Boolean ring z_ij^2=z_ij. Therefore the exact ANF in these coordinates is

    F_d(y,z) = sum_(matchings M of K_d)
                  (prod_(ij in M) z_ij) (prod_(i not covered by M) y_i).   (3)

All these monomials are distinct, and a matching of size t gives degree d-t. In particular the two highest components are

    top_d = prod_i y_i,
    top_(d-1) = sum_(i<j) z_ij prod_(k != i,j) y_k.                (4)

For a direction v=(a,b) in the new coordinates, define Boolean difference D_v F(u)=F(u+v)+F(u). If a!=0, the degree-(d-1) part of the difference of top_d is sum_i a_i prod_(k!=i) y_k, a nonzero polynomial. All lower-degree components contribute degree <=d-2. Thus D_v F is nonconstant. If a=0 and b!=0, top_d is unchanged, and the degree-(d-2) component of D_v F is sum_(i<j) b_ij prod_(k!=i,j) y_k, again nonzero by distinct monomials. The lower-degree components contribute degree <=d-3. Since d>=3, these degrees are positive. We have proved that NO nonzero direction has a constant Boolean difference. This property is invariant under invertible linear coordinate changes.

Finally, any M-AND circuit has the normal form used in R60: collect the two original-input linear forms in each AND's affine input expression in terms of original variables and previous ANDs. The output is an affine function of original variables plus a function of these <=2M linear forms. If 2M<n, some nonzero v annihilates all these linear forms, giving D_v f constant. This contradicts the property just proved. Hence M>=ceil(n/2). QED.

For d=4, n=10, the quartic exterior strength is 1, and its top-only depth-two cost is 3 by R60's lower bound 3 sigma and the balanced product. Equation (4) shows the mixed cubic coefficient matrix between the six z coordinates and six y-quadratic monomials is a permutation matrix, rank 6. Even without the dimension lower bound, if an exact depth-two circuit used only two first-layer ANDs, their two quadratic parts would have nonzero exterior product equal to F_4's top symbol; they would be supported on its four-dimensional exterior support. In the (y,z) coordinates, the mixed cubic coefficients of any sum of second-layer products must then belong to the span of those two quadratics tensored with the z space, rank <=2. This contradicts rank 6. The unrestricted dimension proof is stronger and gives the claimed lower bound 5 rather than merely excluding 3 gates.

The d-variable product P and the homogeneous polynomial F_d are DIFFERENT Boolean functions. The ratio between the lower bound for exact F_d and the d-1 gate top-only construction grows at least linearly in d; the gate cost grows quadratically in d. This is not a superlinear-in-n unrestricted Boolean lower bound (indeed the lower bound is n/2), not an exponential gap in total Boolean gate count, and not a depth hierarchy for circuits computing the same function. For d=2 the derivative argument fails because the second highest degree is linear and yields constant differences. No claim of an exact optimal AND count for F_d beyond the stated lower bound. General determinant evaluation remains in P by Gaussian elimination on F_2.

Reproducible small check (not the proof): for d=4, use bitsets for ANF monomial supports, multiply with set union (Boolean reduction) and XOR coefficients. Expand product of y_i in x coordinates, retain degree 4. There are 125 quartic monomials. Apply the involutive linear substitution x_i -> y_i+sum z_ij, x_ij -> z_ij. The only degree-4 support is all four y variables. Enumerate y-pairs and z-pairs in lexicographic order (12,13,14,23,24,34). The six mixed cubic row bitmasks are [32,16,8,4,2,1], rank 6 over F_2. No enumeration of all unrestricted circuits and no proof-assistant check was performed. Separate small exhaustive searches over two-dimensional decomposable-generated first-layer spaces and affine modifications found three-AND exact depth-two constructions for elementary S4 at n=4 and n=5; these are sanity controls, not assertions about all quartics or our n=10 family.

## 6. Consolidated assessment and next decision

| Claim | Status |
|---|---|
| R53 main deterministic streaming reconstruction | fresh self-audit passed; self-contained PIT special case |
| R58 main oracle-total halving solver | fresh self-audit passed; standard approximate-counting dependencies retained |
| Nonadaptive verifier alone implies two-batch solver | disproved by existing pointer family with full tuple witness |
| R60 exterior top-only two-layer characterization | fresh self-audit passed |
| Exact depth-two Boolean synthesis formula (1) | proved |
| Decomposable top symbol gives equally cheap exact Boolean output | refuted, gap Omega(d) in ratio |
| Explicit homogeneous family unrestricted AND lower bound | ceil(d(d+1)/4), proved by dimension argument |
| Fixed-degree or growing-degree example separates P vs NP | no; polynomial evaluation via determinant |
| General separation mechanism | OPEN |

A: no class-separation claim; all actual new results are algebraic/circuit-model facts. B: polynomial determinant evaluation and small S4 controls; pointer example solved by three queries. C: R58 fixed short PH oracle; R53 ordinary algorithm; R60 actual Boolean quotient not a conflation with formal exterior multiplication. D: no new assumption of VP!=VNP, no circular implication from restricted synthesis to P!=NP. E: GKST primary PDF and screenshot checked; relevant classical and 2026 MC literature located, not exhaustive priority. F: top vs exact, d>=3, fixed vs growing degree, depth, free XOR, actual Boolean-ring quotient, finite-field size, total time vs update time, and oracle-totality distinguished. G: exact synthesis and a strict explicit gap rather than optimizing an FPT exponent.

Recommendation: consolidate R53 as the strongest standalone algorithm paper candidate, with full implementation and literature priority review before making a novelty claim. R57/R58 can form a shorter joint query-complexity note, but compare with known learning/decision-tree formulations first. R60/R61 are an algebraic characterization note, with the explicit gap serving as a mandatory sanity control. None of these is a demonstrated P vs NP breakthrough. Do not allocate further rounds to arbitrary restricted lower bounds unless a concrete new class-separation mechanism is identified. This is a same-assistant audit, not independent peer review. No formal status promotion, no edit of Claude files or unrelated automation.


## Auditor revision (2026-12-15, second AI audit, run 256)

Scope: whole file read line by line; Section 4 (Theorem B), Section 5 (Theorem C and the d = 4 remarks) and the new observation of Section 3 audited step by step with tests (audits/scripts/audit_core_audit_exact_boolean_synthesis_pass1.py; details in audits/AUDIT_HARDNESS_MAGNIFICATION_CORE_AUDIT_EXACT_BOOLEAN_SYNTHESIS_CHATGPT.md); Lemma A of Section 2 by reasoning only. Not audited: Section 1, the assessments of rounds 53, 58 and 60 (they concern other files; the round-53 file has no audit yet), Section 6, the S4 searches.

Verdict: second AI audit: no gap found. No GAP, no ERROR, six MINOR. The "audit passed" verdicts of this note on rounds 53, 58, 60 are not confirmed by this pass. No statement of the original text was changed.

1. MINOR, Theorem B: only the alternating property of m_W is used; first-layer inputs may be affine; an unused first-layer gate still counts in dim W.
2. MINOR, Theorem B: formula (1) was confirmed against a direct search for n = 3 (all 256 functions), where every quadratic is decomposable; the restriction on W first matters for n = 4 and is untested.
3. MINOR, Theorem C: Cauchy-Binet is an identity in the polynomial ring F_2[x]; the reduction z_ij^2 = z_ij enters only when the determinant is read as a Boolean function of (y,z). Identities (2), (3) confirmed for d = 2, 3, 4, 5; no direction with constant Boolean difference for d = 3, 4, 5 (exhaustive), one for d = 2.
4. MINOR, Section 5, side argument for d = 4: it uses that both first-layer quadratic parts are decomposable (otherwise the support claim fails: q_1 = y_1 y_2, q_2 = y_3 y_4 + y_1 z) and that Boolean products of forms in the y_i contain no z.
5. MINOR, small check: the rows [32, 16, 8, 4, 2, 1] are obtained with the first pair (12) as the lowest bit.
6. MINOR, scope: the assessments of rounds 53, 58, 60 are by the same author as those rounds.
