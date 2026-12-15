# Round 72: Block-module invariant moves and quadratic isotropic fibers

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: proved two fixed-time-exponent succinct sampling constructions, extending the R71 swap reservoir to distinct signatures and to certain genuinely global nonliteral modular gates. Proved a sharp qualitative obstruction to the common-invariant-fiber strategy for arbitrary global gate families. No full uniform ACC separation or P vs NP result. Exterior-border branch remains frozen.

## 1. Scope, literature and model

Fetched R71, proofs/UNIFORM_ACC_SAMPLING_SPARSE_HITTING_AND_SWAP_RESTRICTIONS_CHATGPT.md, blob 6c257ffce4aabcf175fc1ddb6336aa80ad05cdf9. Continue its precise open problem, not its numerical probability exponent.

Primary source Rahul Santhanam, An Algorithmic Approach to Uniform Lower Bounds, CCC 2023, https://doi.org/10.4230/LIPIcs.CCC.2023.35 . Full PDF https://drops.dagstuhl.de/storage/00lipics/lipics-vol264-ccc2023/LIPIcs.CCC.2023.35/LIPIcs.CCC.2023.35.pdf , visually checked zero-indexed pages 15 and 20 (Theorem 21, Corollary 22, Theorem 42, Corollary 43); Definition 18 and Section 6 located in text. Use exactly the published polynomial-time cryptographic hitting generator for AC0[p], for fixed prime p, seed u-floor(sqrt(u)) on u variables, against all fixed polynomial-size constant-depth families. No generator for full composite-modulus ACC assumed. Theorem 21 applies to any polynomially simulatable circuit class, not necessarily closed under projections. Section 6 explicitly suggests succinct quasi-polynomial SYM+ sampling for the full uniform ACC problem. Our results do not yet solve that problem.

Related limited current literature check: Optimal Lower Bounds for Symmetric Modular Circuits, ICALP 2026, https://doi.org/10.4230/LIPIcs.ICALP.2026.187 (syntactic symmetry, restricted modular circuits); Lower Bounds for (MODp-MODm) Circuits, https://doi.org/10.1137/S0097539798340850 (random clustering for modular circuits); Lower Bounds Against Sparse Symmetric Functions of ACC Circuits: Expanding the Reach of #SAT Algorithms, https://link.springer.com/article/10.1007/s00224-022-10106-8 (different NEXP/NQP circuit-lower-bound regime). These records do not establish priority of the constructions below; only abstract/search-level checks were made outside the primary source. In particular the underlying group-invariance, pigeonhole matching and quadratic polar forms are classical. No claim of first uniform lower bounds for these restricted subclasses without a separate literature comparison.

As in R71 the sampler receives 1^n and a compact direct-connection circuit D of size <=n describing a dense n-input constant-depth circuit F of size <=n^b, density >=2/3. The algorithm's time exponent must be independent of every fixed b. It may use a fixed PH oracle and output unsatisfying assignments on other seeds. For every fixed k there must exist a satisfying y of mass >=n^k/2^n, for all sufficiently large n (for each fixed b). The descriptor may itself be an arbitrary Boolean circuit, stronger than requiring it to belong to the target class. Gate types, input positions, and adjacency/child incidences use ordinary binary address encodings; path existence of fixed depth is a short PH query. All promised structural operations can be terminated at their stated polynomial bounds on malformed or unpromised inputs.

Fix prime p and constant depth d, with a fixed finite set of allowed moduli. Good gates are AND, OR, NOT, MOD_p. Exceptional gates are the others. Structural support is the set of original input variables reachable backwards from a gate. A gate's support size can be tested against a polynomial bound by guessing distinct variables and bounded-length paths. All statements about reading large modular gates below explicitly require normalized coefficient access, not the ability to count arbitrary repeated occurrences by PH.

## 2. A common fiber-to-sampler lemma

Lemma A. Suppose a fixed polynomial-time PH algorithm, given D and uniform x in {0,1}^n, identifies a partition cell (fiber) containing x, with a canonical parameterization by K independent bits, such that:

1. Each original coordinate, on that fiber, is a constant, one of the K bits, or its negation. The K bits correspond to disjoint nonempty sets of input coordinates.
2. The designated global exceptional gates are constant on each fiber.
3. With probability 1-o(1) over uniform x, K>=c n^kappa/(log n)^C for fixed c,kappa>0 and C>=0.
4. The remaining exceptional gates have structural support <=n^(kappa-eta) for some fixed 0<eta<kappa.
5. Given the fiber identifier, its K-bit encoding and decoding are computable in fixed polynomial time with PH. A uniform input samples each fiber with probability exactly 2^(K-n). This follows automatically from an actual partition into cells of size 2^K with injective parameterizations, not from a procedure that merely finds a cube containing x.

Then there is efficient nontrivial succinct sampling with PH oracle. Some satisfying output has mass >=2^(-n+Omega(n^(eta/4))-O(log^2 n)). If there are no remaining exceptional gates, no mask is needed and the saving is floor(sqrt(K)) bits.

Proof. The average density over fibers is >=2/3, so there is a good-dimensional fiber with density >=1/2. Fix it in the existence argument only. Select a subset J of its K orientation coordinates with expected size Theta(n^(eta/2)) using log-wise independence, exactly as in R71 Section 5: uniform polynomial of degree ceil(log_2 n)-1 over a binary extension field of size between n^2 and 2n^2, threshold its evaluations at distinct coordinate labels. Total seed length O(log^2 n); rounding is negligible. Pairwise independence yields |J|>=c' n^(eta/2) with probability 1-o(1). A remaining exceptional gate depends on at most its original support count of orientation coordinates. For any such support S, expected intersection is <=O((log n)^C n^(-eta/2)); the probability of an intersection of size >=ceil(log_2 n) is at most (O((log n)^C n^(-eta/2)))^ceil(log_2 n). Union bound over n^b gates succeeds for every fixed b. Hence a good short seed exists. Fix that seed and by averaging choose a completion of the non-J bits with density >=1/2 on J.

Global exceptional gates are already constant; remaining exceptional gates now depend on O(log n) bits, so may be replaced by their truth-table DNFs, producing an AC0[p] representation of polynomial size in u=|J| (since u is a fixed positive power of n). No such DNF needs to be computed by the sampler. Apply Santhanam's Theorem 42 to get a satisfying generator output. Actually sample the fiber by uniform x, choose the short mask seed, fill its complement with fresh uniform bits and fill J with the generator output. The probability of the specified satisfying string is at least

    2^(K-n) * 2^-O(log^2 n) * 2^(-(K-u)) * 2^(-(u-floor(sqrt(u)))).

This equals the claimed lower bound. If no remaining exceptional gate, apply the generator directly on K bits and omit the mask and completion costs. On every branch the sampler uses only the polynomial-time fiber construction, explicit short-seed operations and the fixed generator. If K is too small, any output convention suffices. No evaluation of hidden F required. QED.

The key difference from arbitrary affine fibers is condition 1: substituting a dense parity of orientation bits into AC0[p] for odd p can destroy the class. All constructions below maintain disjoint supports and coordinatewise literal substitution.

## 3. Block-separable modular sums with a low row module

Fix constants 0<delta<1, A>=0, C0>0 and a fixed set of moduli, with least common multiple M>=2. Classify exceptional gates with structural support >n^(1-delta) as global; all others are small. Impose these promises on the global gates.

(a) Each global gate is a modular sum/test of literal conjunctions and constants. A literal conjunction is an AND of a set of positive/negative input literals, including a single literal. Canonically normalize the conjunction by deleting duplicate literals; discard contradictory terms, ignore constants for invariance. Each distinct nonconstant normalized conjunction occurs at most once in a given modular sum, or its multiplicity modulo that gate's modulus is directly computable in fixed polynomial time with PH from the descriptor. The multiplicity alternative is an explicit encoding promise, not a consequence of succinctness. Negated output conventions do not matter.

(b) Form the graph on n input variables joining two when they appear together in any such conjunction of any global gate. Every connected component I has size <=C0 log_2(n+2). Thus every nonconstant conjunction belongs to exactly one component. Isolated variables are singleton components.

(c) For each global MOD_m gate g, let a_(g,I)(v) in Z_m be its nonconstant local sum on component I at pattern v in {0,1}^I, including the promised multiplicities. Define a row vector R_g with coordinates indexed by (I,v), and values (M/m)*a_(g,I)(v) in Z_M. Let M_rows be the Z_M-submodule generated by all these rows. Promise |M_rows|<=n^A. Equivalently a logarithmic bound on the number of module generators is a sufficient promise (adjust A by fixed log_2 M). No restriction on the number of global gates, which may be n^b.

This extends the literal case: when every child is a literal, all I are singletons, and the table rows encode ordinary modular linear forms. A module of polynomial cardinality can still distinguish all n variable signatures, so the R71 pairing promise need not hold. It also permits many nonliteral global modular gates, such as sums of arbitrary normalized conjunctions confined to small components. It does not assert that every low-degree polynomial has this block structure; Section 4 handles a different cross-interaction regime.

Theorem B. The class satisfying (a)-(c) has efficient nontrivial succinct sampling with PH oracle, for all fixed parameters. It admits a PH-computable fiber partition with K=Omega(n/log n) orientation bits with probability 1-o(1), constant global exceptional outputs, and coordinatewise literal decoding. With small-support exceptions the mass guarantee is 2^(-n+Omega(n^(delta/4))-O(log^2 n)) as in Lemma A.

Proof, step 1: polynomial-dimensional coefficient access. The graph edge test guesses a global gate and a child conjunction containing both variables, and checks gate type, support threshold and literal incidence. All are fixed-level PH queries, without enumerating all n^b gates. Form the graph by n^2 tests, compute components. The total row dimension sum_I 2^|I| is polynomial with exponent depending only on C0. For a specified gate address g, enumerate the at most 3^|I| canonical noncontradictory literal sets in each component. Membership among g's children can be checked by a PH query: guess a child and verify its normalized literal set by the finite list of variable/literal incidence tests (n is available explicitly). For constants, repeated literal occurrences inside one AND do not affect its Boolean value. The promised multiplicity access gives a modular coefficient if normalized uniqueness is not used. Evaluate all local patterns by finite sums modulo m. Thus one row can be computed in fixed polynomial time with PH, independent of b. Additive constants in the full modular sum need not be evaluated and are intentionally omitted.

Step 2: extract a small generating list without reading every row. Starting with the zero module, ask whether a gate exists whose row is outside the module generated so far. Nonmembership of a proposed row in the current span is a PH predicate: for example existentially quantify the coefficients in Z_M, test equality in polynomially many coordinates, then complement. Search for an address by existential prefix queries. Add its row, repeat. Every strict module inclusion increases cardinality by at least two. Since |M_rows|<=n^A, there are at most floor(A log_2 n) successful steps. Stop with a generating list R_1,...,R_r, r<=A log_2 n. No field assumption is made for Z_M; this elementary cardinality argument works for composite M. Every PH query has polynomial input length and uses a fixed number of alternations; the polynomial adaptive loop stays in P^PH. If a promised bound is exceeded terminate with a default output.

Step 3: coarsen components into disjoint macroblocks. Set B=ceil((A log_2 M+3) log_2(n+2)). Accumulate consecutive components in canonical order until the total size reaches B; then start another block. Every completed block has size between B and B+C0 log_2(n+2), and a single leftover has size <B. Consequently there are J0=Omega(n/log n) completed blocks. Freeze the leftover variables. For each completed block enumerate its polynomially many binary patterns. For a pattern v, compute the r-vector of local sums of generator rows over the components in that block. Its range has size <=M^r<=n^(A log_2 M). Partition patterns by this vector, pair consecutive patterns in lexicographic order within each bin, and leave at most one unpaired in each bin.

The fraction of singleton patterns in each block is at most M^r/2^B<=n^-3. On a pair, every generator-row contribution, hence every global gate's local contribution after multiplication by M/m, stays unchanged. Multiplication by M/m is an injective additive embedding Z_m -> Z_M. Therefore the original residue in Z_m stays unchanged as well. This is true for arbitrary module combinations and independent changes in several blocks. Constants never enter the argument.

Step 4: canonical fibers. A uniform assignment chooses a pair or singleton in each completed block and fixes the leftover. This partitions the input cube, each cell having one orientation bit per paired block, size 2^K. Each original coordinate is either fixed or one orientation bit or its complement, since the two patterns in a pair are binary strings. Probability that any of the at most n blocks is a singleton is <=n^-2. Therefore K=J0 with probability 1-o(1), and every global gate is constant on the fiber. All tables, matchings and their decoding are polynomial size and computed with fixed PH oracle. Apply Lemma A with kappa=1, C=1 and eta=delta. QED.

Example eliminating the R71 distinct-signature counterexample: n=2^j, j literal MOD_3 gates reading variable indices with the corresponding bit set, with fixed primary prime 2. Row module cardinality <=3^j=n^(log_2 3); every variable has a different membership pattern, so R71 has no pairs. Theorem B gives macroblock moves and Omega(n/log n) bits. This is an easy known bottom-MOD example, not a new lower bound on its complexity. A global nonliteral example is MOD_3 over pairwise ANDs within each of many disjoint log-sized blocks, with arbitrary normalized subsets of terms, and O(log n) generating global gate rows; the global support can be all n, and no need to compute the total global residue.

The module bound is on the actual supplied representation, not on the minimal representation of the computed Boolean function. The method can fail on a different representation of an easy function. In particular no lower bound against algorithms that first rewrite the circuit is proved.

## 4. Global quadratic parity gates with cross-block interaction

We next use a different construction for global exceptions of modulus 2. Fix an odd primary prime p, a constant alpha with 0<=alpha<1/3, and set kappa=(1-3alpha)/2>0. Every designated global exceptional gate is a quadratic polynomial in the original Boolean variables over F2, possibly complemented. Its normalized coefficients are computable in P^PH from D and its gate address, with fixed time exponent; for example a MOD_2 gate on distinct conjunctions of at most two literals, as in the preceding normalization convention, has this property by enumerating all O(n^2) possibilities and expanding the at-most-two-literal products over F2. Constants may be ignored. The designation can be made by a structural support threshold >n^(kappa-eta) for a fixed 0<eta<kappa: every other exceptional gate then has support <=n^(kappa-eta). If there are no other exceptional gates, no eta is needed.

Promise that the nonconstant coefficient vectors of all global quadratic gate functions span a space of dimension r<=n^alpha over F2. Arbitrarily many gates may be redundant linear combinations, and the forms may have dense interactions on all variables. No common block partition of their monomials is assumed. As in Theorem B, recover a basis q_1,...,q_r by PH search for a gate outside the current span, using Gaussian elimination for each tested coefficient vector. The row dimension is O(n^2), the loop has <=n^alpha iterations and no enumeration of n^b gates. If no global gate exists take r=0 (ordinary restriction lemma applies directly).

Theorem C. For 1<=r<=n^alpha, there is a PH-computable partition of the whole input cube into invariant affine fibers of the same dimension K=Omega(n^kappa), each having a disjoint-support direction basis. Every global quadratic gate is constant on each fiber. Consequently the class with the specified additional small-support exceptions admits efficient nontrivial succinct sampling. If no such exceptions, some satisfying output has probability >=2^(-n+Omega(n^((1-3alpha)/4))). Otherwise use Lemma A, with eta as specified.

Proof. For each q_h with constant term discarded, define the alternating bilinear polar form

    B_h(u,v)=q_h(u+v)+q_h(u)+q_h(v).

For general constant term the equivalent definition adds q_h(0); invariance is unchanged by discarding it. In characteristic two the polar form of a degree<=2 multilinear polynomial is bilinear and alternating, including its linear terms which cancel.

Step 1: disjoint common isotropic directions. Set L=floor(sqrt(n/(2(r+1)))) and B=r(L-1)+1. For sufficiently large n, L>=1 and LB<=n (indeed r L^2<=n/2 and L<=n/2). Split off L disjoint coordinate blocks of B variables. Inductively choose a nonzero v_j supported on block j satisfying

    B_h(v_i,v_j)=0 for h=1,...,r and i<j.

There are at most r(j-1)<B homogeneous linear equations in B variables, so a nonzero solution exists and is computed by deterministic Gaussian elimination. The v_j have disjoint nonempty supports and are independent. Their span W is totally isotropic for every B_h. For any coset x0+W, parameterize points by z in F2^L. By the polarization identity and vanishing mixed terms,

    q_h(x0+sum_j z_j v_j)
       = q_h(x0)+sum_j z_j [q_h(v_j)+B_h(x0,v_j)].

Thus every q_h is affine linear on that coset. The constructed W is independent of the sampled input.

Step 2: disjoint kernel moves inside the coset. For each coset choose a canonical x0 by clearing the smallest supported coordinate of each v_j via that direction. Disjoint supports guarantee uniqueness and a fixed polynomial-time algorithm. Compute the r-by-L matrix of the displayed affine-linear coefficients using x0. Partition the L orientation coordinates into K=floor(L/(r+1)) disjoint groups of size r+1, leaving any leftover. In each group choose a nonzero null vector of the corresponding r-by-(r+1) coefficient matrix. These moves w'_1,...,w'_K have disjoint supports in orientation space and annihilate every row. Lift them into original space by w_l=sum_j (w'_l)_j v_j. Because the original v_j have disjoint supports and groups are disjoint, the w_l have disjoint nonempty supports. They span a K-dimensional subspace W'(x0) of W, and every q_h is constant on any coset of W'(x0) within x0+W.

Step 3: verify actual partition and probability. First partition the full cube into cosets of W. Inside each first coset, W'(x0) is determined only by its canonical representative, so partition it into subcosets of W'(x0). This avoids the invalid step of selecting a new affine space independently from each input point and claiming equal fiber probabilities. For uniform x the probability of its particular initial coset is 2^(L-n), and conditional probability of its particular final subcoset is 2^(K-L), giving exactly 2^(K-n). Use the same pivot-clearing rule for the disjoint w_l to get a canonical final representative. All input coordinates are literals or constants in the final K orientations. All global functions, being linear combinations of q_h plus constants, are constant there.

Finally L=Omega(sqrt(n/(r+1))), hence for r<=n^alpha,

    K=floor(L/(r+1))=Omega(sqrt(n)/(r+1)^(3/2))
       =Omega(n^((1-3alpha)/2)).

The floor losses are absorbed for large n since alpha<1/3. All computations after extracting the basis use polynomial-time evaluation of explicit quadratic polynomials and linear systems. The partition meets Lemma A, with no sparse mask needed in the all-quadratic-exceptions case. QED.

The use of disjoint directions is essential to the gate-class transfer; a generic common isotropic subspace of larger dimension need not have this property. The threshold alpha<1/3 is a sufficient regime for this construction, not asserted optimal. The second-stage basis depends on the canonical coset, not an unknown satisfying input. Higher degree polynomials, odd-modulus quadratic sums with cross-block interaction, or a rank exceeding this threshold are not handled by this argument.

## 5. Negative controls and exact limits

Proposition D (injective global quadratic output vector). There are polynomial-size depth-two parity-of-conjunctions gate families with global structural support for every output, whose joint output vector is a bijection of the Boolean cube. Therefore no common-output-invariant fiber, affine or otherwise, can contain two distinct assignments.

Proof. Let n be a multiple of four, n>=4. Define over F2

    q(x)=sum_(j=0)^(n/4-1) (x_(4j+1)+x_(4j+2)) (x_(4j+3)+x_(4j+4)),
    f_i(x)=x_i+q(x), i=1,...,n.

The polynomial q is unchanged by simultaneous complement x->x+1^n. Thus for f(x)=x+q(x)1^n, one has q(f(x))=q(x), and f(f(x))=x. The joint map is a bijective involution. Expanding each product gives four distinct quadratic monomials, all normalized; every variable occurs in q and thus in each f_i's representation. Each f_i is the parity of O(n) literal or quadratic monomial outputs (a MOD_2 gate, with the conventional inversion if MOD_2 tests for residue zero). The joint vector determines x exactly. In particular any fiber keeping all f_i fixed is a singleton. QED.

The nonconstant coefficient span has dimension n: if sum c_i f_i=0, the linear part is sum c_i x_i (q is homogeneous quadratic), forcing c=0. This explicitly violates Theorem C's low-rank hypothesis. The same example is syntactically block-separable with blocks of size four, but the row module is exponentially large, violating Theorem B. As a dense scalar circuit use OR(f_1,f_2), density 3/4; one may include a primary MOD_p output in a redundant tautological branch without altering the function. This is a simple P control, not an example of sampling hardness. Indeed OR(f_1,f_2) is computable in AC0[2], so known prime-field hitting suffices regardless of the frozen-output strategy. It refutes the proposed necessity of large invariant fibers in arbitrary supplied mixed-modulus descriptions, not the possibility of alternate primes, structural simplification or sampling by other means.

A second independent obstacle is multiplicity normalization. In an arbitrary succinct modular gate, many distinct child addresses can compute the same literal or conjunction. Existence of such a child is a PH query, but its count modulo m is not approximated by Stockmeyer. In a black-box child-presence model even parity of M0 unconstrained address-presence bits needs M0 deterministic queries, by flipping an unread bit. This black-box observation is not a lower bound against P^PH algorithms on an explicit succinct descriptor; no claimed separation of parityP or CH from PH. It explains the explicit normalization promise in both theorems. Do not pretend that deduplication of syntactically equal gates preserves modular counts.

Most importantly, the lower-bound target remains the entire fixed-depth ACC class. Under either Theorem B or C and the precise circuit-model conventions stated, Santhanam Theorem 21 gives NP not contained in LOGTIME-uniform polynomial-size circuits of that subclass, since explicit circuits are polynomially simulatable. No closure requirement is needed. The two subclasses can be unioned for a fixed set of parameters if the input satisfies an efficiently PH-detectable promise and we use the corresponding sampler, or simply mix a finite set of samplers at constant probability cost. We do NOT claim that this covers the union over unbounded parameters without tracking time exponents. Nor do we assert a new uniform lower bound beyond all previously known subclasses; a priority and containment analysis is incomplete.

## 6. Exact tests

Executed seeded JavaScript BigInt tests (seed 7219):
- 60 instances, 20 each for r=1,2,3, using random quadratic coefficient lists on n=L B variables, L=2(r+1), B=r(L-1)+1. Construct directions by exact binary Gaussian elimination on disjoint blocks, then two final kernel directions in groups of r+1. Tested all 4 points of each final affine fiber at a sampled base assignment. All 120 final directions and all tested fibers preserved all q_h. Checked 2400 pairwise polar orthogonality equations.
- 100 block-table matching instances, two arbitrary Z_6-valued tables on 9-bit patterns. Partitioned by table-value signatures and paired consecutive entries; verified equality for all paired patterns and the bound of 36 singleton patterns in each test.

These are exact finite tests of the underlying identities, not tests of the PH basis-extraction oracle, HSG guarantee, asymptotic time or rank regime, actual probability distribution over all fibers, or a full succinct ACC implementation. The arbitrary table test verifies the pairing primitive, not every promise of Theorem B. No claim of experimental performance or formal proof verification.

## 7. Audit and next research decision

| Claim | Status |
|---|---|
| Common literal-fiber sampling transfer | proved using R71 mask and published AC0[p] HSG |
| PH extraction of small row module | proved with normalized coefficient access |
| Low-module block-separable global MOD gates | proved sampler, removes identical-signature requirement |
| Global quadratic parity with dense cross-block interactions | proved sampler for rank <=n^alpha, alpha<1/3 |
| Exact uniform fiber probability and literal substitutions | proved |
| Uniform lower bounds for stated subclasses | follows from Santhanam Theorem 21; independent priority incomplete |
| All supplied global gate families admit nontrivial invariant fibers | refuted by explicit bijection |
| Full succinct ACC sampling | OPEN |
| NP not subset uniform ACC | OPEN |
| P vs NP | OPEN |

A: weaker uniform targets only; no general separation. B: distinct-signature easy control, prime-only easy bijection, explicit failure of normalization by existential counting. C: fixed PH queries on short descriptor, polynomial-dimensional basis vectors, no expansion of hidden n^b gates or free modular counting. D: actual partition vs pointwise affine space, disjoint-support vs dense parity substitutions, point mass vs overall success and restricted vs full class tracked. E: primary theorem pages visually verified, recent related literature checked only at record level. F: module over composite ring, normalization, fixed structural exponents, coset-dependent secondary kernel, residual support threshold, and field of quadratic coefficients distinguished. G: qualitatively handles distinct signatures and global nonliteral/cross-block gates, not merely a numerical exponent optimization.

Decision: do not optimize the two restricted exponents as an end in itself. The bijection establishes a definitive limit to treating *every* global exceptional gate as a constant while retaining free variables. The next bounded task should move beyond common invariance: investigate the exact succinct SYM+ sampling target in Santhanam Section 6, explicitly quantify the hidden quasi-polynomial size and the encoding/compilation cost, and test whether a sampler can exploit the top symmetric gate without computing its exact global count. If the source's target requires a stronger representation or uniformity condition, retain it rather than silently treating a Williams conversion as a polynomial-time descriptor compiler. No new result for SYM+ claimed this round. No exterior-border research reopened; no changes to the atlas, MASTER, registries, Claude files or unrelated automation. No independent expert review, exhaustive literature priority check, or proof-assistant verification.

## Auditor revision (2026-12-15, second AI audit, run 259)

Scope: whole file read line by line; Sections 2 to 5 audited step by step and rederived by hand; Theorem B steps 2 to 4, Theorem C and Proposition D with tests (audits/scripts/audit_uniform_acc_block_module_quadratic_fibers_pass1.py). NOT audited: Santhanam Theorems 21 and 42 (not opened in this run), round 71, the literature paragraph, the author's tests of Section 6 (program not in the repository). Verdict: second AI audit: no gap found, conditional on the cited theorems. No statement was changed; remarks only. Details: audits/AUDIT_UNIFORM_ACC_BLOCK_MODULE_AND_QUADRATIC_ISOTROPIC_FIBERS_CHATGPT.md.

1. Theorem B, step 2: 'every strict module inclusion increases cardinality by at least two' is to be read 'multiplies the cardinality by at least two' (a proper subgroup has index at least 2); the count floor(A log_2 n) uses this.
2. Promise (c): 'Equivalently' holds up to the constant A (|M_rows| <= n^A gives at most A log_2 n generators; r generators give |M_rows| <= M^r).
3. Lemma A: the hitting generator is applied to a circuit of size n^b + n^(O(1)) = u^(O(b / eta)) and depth d + 2 on u variables, of density at least 1/2; that the cited Theorem 42 covers this is taken from the source.
4. Theorem C: K >= 1 needs n >= 2 (r + 1)^3. Exhaustive check for n = 16, 18 (four parameter sets): 2^(n - K) fibers of size 2^K, every q_h constant on each. Using the second-stage space of one coset for all cosets fails at 24576 of 65536 points, so the dependence on the canonical representative in Step 3 is necessary.
5. Section 7, row 'Uniform lower bounds for stated subclasses': conditional on Santhanam Theorem 21 in this audit.
