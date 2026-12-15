# Round 71: Sparse hitting descriptions and swap restrictions for succinct mixed-modulus ACC sampling

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: proved a general PH-oracle sampling/short-seed equivalence, a sufficient high-accuracy average evaluation criterion, and a fixed-time-exponent sampler for a specified mixed-modulus constant-depth circuit subclass with global literal MOD gates and sublinear-support internal exceptional gates. Via Santhanam's theorem this yields a uniform noncontainment for the specified subclass, not for unrestricted ACC. No claim of priority, full ACC separation, NP not subset P/poly, or P != NP. Exterior-border branch stays frozen.

## 1. Source and target

Read main proofs/BARRIER_ATLAS_CHATGPT.md, blob 5b7b75fb323fb5d5ce70fb0473dee197bb0a133f. R70 chooses the uniform ACC direction; no other research track is changed.

Primary reference: Rahul Santhanam, An Algorithmic Approach to Uniform Lower Bounds, CCC 2023, https://doi.org/10.4230/LIPIcs.CCC.2023.35 . Full PDF at https://drops.dagstuhl.de/storage/00lipics/lipics-vol264-ccc2023/LIPIcs.CCC.2023.35/LIPIcs.CCC.2023.35.pdf . Read Definitions 13, 17, 18, Theorem 21, Corollary 22, Theorem 42, Corollary 43, Theorem 49, Section 6, and explicit encoding convention p.35:13; visually inspected PDF pages 35:13,15,16,21,22,23. Relevant primitive: for each fixed prime p, Theorem 42 provides a single polynomial-time computable hitting-set generator G_p,l for l-bit AC0[p] circuits with seed length l-floor(sqrt(l)) (rounding inessential), useful against every fixed polynomial-size and constant-depth family with density at least 1/l. In particular the evaluation time exponent of the generator is independent of the circuit's size exponent. We use exactly this published statement, not a logarithmic-seed generator, a generator for composite modulus ACC, or an NE-computable generator. Theorem 49 treats bottom MOD gates using evaluation in fixed polynomial time; the source assumes normalized irredundant modular weights accessible in the direct connection language.

Approximate counting: Stockmeyer, The Complexity of Approximate Counting, STOC 1983, https://doi.org/10.1145/800061.808740 ; On Approximation Algorithms for #P, SIAM J. Comput. 1985, https://doi.org/10.1137/0214060 . We use the deterministic PH multiplicative approximate-count version, also relative to a fixed PH oracle. Equivalently use randomized NP-oracle approximate count threshold tests and the relativizing BPP subset Sigma2 intersect Pi2 inclusion, with a fixed number of further PH levels and a search over geometrically spaced estimates. No exact modular-count oracle is used.

Related current records inspected (abstract/search level): Chen et al., Strong Average-Case Circuit Lower Bounds from Non-trivial Derandomization, https://eccc.weizmann.ac.il/report/2020/010/ , an NE intersect coNE /1 generator useful infinitely often, not the uniform polynomial-time generator we require; Optimal Lower Bounds for Symmetric Modular Circuits, ICALP 2026, https://doi.org/10.4230/LIPIcs.ICALP.2026.187 (restricted modular models); Hitting Set Generators for low-degree F2-polynomials with almost optimal density, https://eccc.weizmann.ac.il/report/2026/267/ (October 2026); Optimal Hitting Set Generators via A Potential-Descent Framework, https://eccc.weizmann.ac.il/report/2026/178/ (September 2026). None of the latter results is invoked. No exhaustive search for priority or updated status of the general uniform ACC question.

Input: 1^n and explicit compact Boolean circuit D of size <=n, describing by its direct connection language an n-input circuit F of size <=n^b, b any fixed constant. Addresses and arities use standard binary encodings of polynomial length in n, and the address width is given or inferable from D's input format. A direct connection query costs a fixed polynomial in n by explicit evaluation of D. Our algorithms allow D to be a general Boolean circuit (stronger than requiring D itself from the target subclass). F has density at least 2/3. For each fixed integer k>=1, the goal is to output a distribution with some satisfying y of point mass >=n^k/2^n, in time n^{O(1)} with the exponent independent of b, using a fixed PH oracle. The algorithm may output unsatisfying strings on other seeds; no verification or overall success guarantee is required. All asymptotic claims are for each fixed b and sufficiently large n. Counting the density of F is not an available oracle.

## 2. Sparse hitting and genuinely short seeds

Theorem A. In the above succinct model, or any analogous polynomial-size descriptor promise with n-bit solutions, the following are equivalent, with the universal quantifier over every fixed k and with algorithm/query time exponents independent of the hidden size exponent b:

(A1) Santhanam nontrivial sampling with a fixed PH oracle: some solution has mass >=n^k/2^n.
(A2) A fixed PH predicate H_k(D,y) defines a set H(D) of at most 2^n/n^k n-bit strings that contains a solution.
(A3) A deterministic PH-oracle function G_k(D,s), s of length n-ceil(k log_2 n), has some solution in its image (for large n).

H need not consist entirely of solutions, and G need not be injective. Oracle levels and polynomial degrees may depend on k, but not b. No assumption about efficient solution verification is necessary.

Proof A1=>A2. Use the sampler for k+3, with probability threshold a=n^(k+3)/2^n. Fix a polynomial bound on its random tape length and pad unused random bits, so each output probability is an integer count divided by a power of two. For given D,y, use multiplicative factor-two approximation of the count of sampler random tapes mapping to y. This is a count of a fixed P^PH predicate on polynomially many tape bits, so relative Stockmeyer and PH closure give a deterministic fixed-level PH computation of an estimate p_hat with p/2<=p_hat<=2p (zero is detected exactly). Put y in H if p_hat>=a/2. Every actual point of mass >=a is in H; every member has mass >=a/4. Thus |H|<=4/a<=2^n/n^k for large n. No evaluation of the hidden F is involved. All probability thresholds have polynomial-bit rational representations, even though exponentially small.

Proof A2=>A3. Apply A2 for k+3. Let C=|H|>0 and R=2^(n-ceil(k log_2 n)). For large n, R>=4(n+1)C because R/C>=n^3/2. For every prefix u, c(u)=# elements of H with that prefix. Obtain estimates c_hat(u) within (1+-epsilon) of c(u), epsilon=1/(10n), using relative approximate counting with a fixed PH oracle; zero detected exactly. These deterministic estimates depend only on (D,u,n), so every seed sees the same values.

Allocate a contiguous interval of R integer seed slots to the empty prefix. At a node with L slots, allocate floor(L*c_hat(u0)/(c_hat(u0)+c_hat(u1))) to child 0 and the rest to child 1. When one count is zero allocate all slots to the other child. The generator follows the child interval containing the given seed, querying only two estimates per level. For each child of positive count, its allocated length L' is at least

    (1-2 epsilon) L * c(child)/c(parent) - 1.

This follows from the ratio bound (1-epsilon)/(1+epsilon)>=1-2epsilon and rounding. Inductively for any nonempty prefix u at depth j,

    L(u) >= R(1-2epsilon)^j * c(u)/C - j.

The induction uses the fact that the multiplicative child fraction is at most one. At a leaf y in H, L(y)>=R(1-2epsilon)^n/C-n>=R/(2C)-n>=1. Consequently every element of H is in the image of the generator. All slot counts and rational estimates have polynomial bit length, and n levels suffice; no enumeration of H. This proves A3. If H is empty on unpromised inputs, output 0^n.

A3=>A1: sample a uniform seed; at least one seed maps to a solution, giving point probability >=1/R>=n^k/2^n. Also A3=>A2 directly via existential seed membership in PH and the cardinality bound. QED.

This is a relative-PH normal form for the sampling task, not a construction of H for every ACC circuit. It establishes equivalence with a short-seed input-dependent generator, not with an oblivious pseudorandom generator or deterministic SAT decision. Unlike exact counting of the hidden circuit, approximating the sampler's own short random-tape counts is legal. Santhanam discusses a conditional pK interpretation after Lemma 19; we give a different explicit sparse-set and seed-slot formulation using the PH oracle. No claim that these generic sampling observations are novel in approximate counting literature.

A separate useful observation: suppose there is a deterministic P^PH evaluator E(D,a,x) with an unknown global advice string a of length <=n-ceil(k log_2 n), such that for at least one a the predicate x->E(D,a,x) is nonempty and its accepting set is contained in F^{-1}(1). Then guess uniform a and find the lexicographically first E-positive x by PH existential prefix search (return 0^n if none). The good advice produces one satisfying y with probability >=n^k/2^n. The sampler need not find or certify the correct advice. It is NOT sufficient to guess a gate transcript only valid at some unknown x if the lexicographic search may select an invalid one. This observation explains why one can trade almost n bits of global, valid completion information against the weak point-mass requirement; no such completion for general ACC is proved.

## 3. An average evaluation criterion and its precision barrier

Theorem B. Suppose for every fixed j>=1 one can construct/evaluate a deterministic P^PH predicate E_j(D,x), in time n^{O(1)} independent of b, with uniform-input disagreement Pr_x[E_j(D,x)!=F(x)]<=n^{-j} on the promised dense circuits. Then the Santhanam sampling task is solvable.

Proof. Fix k, set ell=ceil(k log_2 n), and take j=k+3. For large n the density of E_j is >=1/2. Its average conditional density on the 2^ell prefix cylinders is >=1/2. Enumerate these polynomially many prefixes and use PH approximate counting of E_j-positive completions to choose one prefix u whose actual E_j density in its cylinder is >=1/3. For instance estimates within 1+-1/10 and maximizing the estimated counts suffice since cylinder sizes are equal. The cylinder H={x:x starts with u} has cardinality N/2^ell, N=2^n, and contains >=N/(6 n^k) predicted positive strings. Since the global error count is <=N/n^(k+3), at least one such positive is an actual F-positive. Uniform sampling from the cylinder gives each string mass 2^ell/N>=n^k/N. This is an explicit short-seed sampler, without needing to evaluate F or even reject false positives. QED.

Precision matters. A constant-error approximation is not enough for this argument: take E=1, let u be the deterministically selected prefix, and F=NOT(prefix u). This is an elementary AC0 function, dense for large n, and differs from E on only 2^-ell fraction, yet the entire chosen cylinder is rejected. More generally agreement away from a sparse candidate set does not ensure a hit in that set. This refutes the naive inference, not all uses of constant-error approximations. Full ACC average evaluator with the stated arbitrarily high inverse-polynomial accuracy is open here.

## 4. Positive control: bounded modular fan-in

The source's bottom-MOD simulation can be understood as follows. Suppose every modular gate has at most n^a inputs for fixed a, at any level of a fixed-depth circuit; AND and OR may have n^b inputs. For an input assignment x, a fixed-level PH procedure recursively evaluates each requested gate. OR is existential child selection; AND is universal child selection. For a bounded-fan-in MOD gate, enumerate its at most n^a child indices by polynomially many existential-prefix searches, or query its explicitly indexed child list, and recursively evaluate them and add modulo the fixed modulus. Depth is fixed, so this recursion takes n^{O(a d+1)} time with a fixed PH oracle and exponent independent of b. The universal/existential child test is implemented as a query to the previous recursion level, not by enumerating n^b children. Bottom MOD on distinct literals is a special case. This supplies exact evaluation and hence lexicographic PH search, and covers bounded-fanin internal MOD gates as a direct extension of the standard simulation. It does not cover arbitrary fan-in internal MOD gates. Weighted normalized bottom gates also work if weights are directly retrievable as in the source. Repeated child occurrences must be counted or explicitly normalized, not silently deduplicated.

## 5. Main constructive result: mixed primes with a large swap reservoir

Fix a prime p, a finite set of moduli containing p, a constant depth d, constants 0<delta<1 and 0<beta<=1/2. Define a subclass C(p,d,delta,beta) of ACC as follows. Call AND, OR, NOT and MOD_p gates good (one may include constant prime powers of p via their standard AC0[p] simulation). Other modular gates are exceptional. Structural support of a gate is the set of input variables reachable from it backwards along circuit wires.

- Every exceptional gate with support size > n^(1-delta) is a GLOBAL LITERAL gate: its children are literals and constants, and each literal appears at most once. Alternatively normalized coefficients modulo the gate modulus may be explicitly retrievable from D; the unweighted distinct-literal case is enough for the theorem. No arbitrary large hidden multiplicity.
- Every other exceptional gate has structural support <=n^(1-delta); it may have arbitrarily large fan-in, and may occur at any level, including above other modular gates.
- For the global literal gates, two input variables are equivalent if their positive and negative membership patterns agree in every such gate. Let the equivalence classes be S_1,...,S_q. The promise is sum_j floor(|S_j|/2)>=beta*n, i.e. at least beta*n disjoint variable pairs can be chosen inside the classes.

The number of global literal gates and of small-support exceptional gates is NOT bounded by a fixed polynomial exponent independent of b. All may number n^b. The number of signature classes matters, not the number of gates. A sufficient reservoir condition is q<=(1-2beta)n, because sum floors >=(n-q)/2. For instance with g<=(1/2-epsilon)log_2 n global gates there are at most 4^g<=n^(1-2epsilon) membership signatures; this gives a reservoir for any beta<1/2 for large n. Arbitrarily many global gates using a shared variable partition with few classes are also permitted.

Theorem C. For every fixed p,d,delta,beta and moduli set, the above subclass has efficient nontrivial succinct Dense-SAT sampling with fixed PH oracle. There exists one sampler with time exponent independent of b and k and a satisfying y of probability at least

    2^(-n + Omega(n^(delta/4)) - O(log^2 n))

for all sufficiently large promised instances. Constants may depend on the fixed subclass parameters. No evaluation of the residues of the global gates, nor of the entire expanded circuit, is required.

### Step 1. Recover the exchangeable variable pairs in PH

The predicate that variable x_i is in gate g's structural support is an existential path query of length <=d, each edge check being a D evaluation. Since d is fixed, the query length is polynomial in n with an exponent independent of b. To test support >floor(n^(1-delta)), guess that many plus one distinct variable indices and paths; again total witness length polynomial in n with fixed exponent. Gate type is given by the connection language, so global-exceptional status is a fixed PH predicate.

For a literal and gate, membership of that literal among direct children can be checked by an existential child query (or direct wire query in an adjacency encoding). Compare two variables by universally quantifying over all gate addresses: at every global exceptional gate, positive/negative membership must agree. This is a fixed PH predicate. The sampler performs at most n^2 such comparisons, forms the classes, and pairs variables in index order within each class. It need not enumerate the possibly n^b global gates, nor evaluate any modular count. Standard normalized weighted version compares explicitly accessible coefficients modulo each modulus rather than positive/negative flags. The PH oracle checks only short explicit descriptions and polynomial-length witnesses, not a free n^b computation. All bounds hold in the direct-connection convention of Section 1; in a different encoding these tests would require rechecking.

### Step 2. Fiber decomposition by pair swaps

For each pair (x_i,x_j), the states 00 and 11 leave no free coordinate, while the unordered mixed state {01,10} leaves one orientation bit. Fix all unpaired variables. These choices define a partition into fibers, each of which has L orientation bits and size 2^L. Within any fiber, swapping the two variables of a mixed pair leaves every global literal MOD gate unchanged: the two variables have identical literal membership patterns in that gate, so the sum of their contributions does not depend on orientation. Constant inputs contribute a fixed but possibly unknown value. Thus all global exceptional gate outputs are constants on the fiber. We do not compute these constants.

Generate a fiber by a uniformly random n-bit string and then forgetting its mixed-pair orientations. Its probability is exactly 2^(L-n). There are at least beta*n independent pairs, so the number L of mixed pairs is binomial with mean >=beta*n/2. For large n the probability L<beta*n/4 is o(1), by the usual Chernoff or variance bound.

Because F has overall density >=2/3, there must exist a fiber with L>=beta*n/4 on which F has density >=1/2. Otherwise its global density would be <=1/2+Pr[bad fiber]/2<2/3. Fix one such fiber for the proof, not for the algorithm. On this fiber every original input variable is either fixed, a free orientation bit, or its complement. Hence any small-support exceptional gate still depends on at most n^(1-delta) orientation coordinates; this holds even if its internal computation has large fan-in.

### Step 3. Select a block of free variables using a short random seed

For the L orientation coordinates choose a k0-wise independent random subset J, where k0=ceil(log_2 n), with each coordinate selected with probability rho=Theta(n^(delta/2)/L). An explicit construction: choose a field F_(2^a) of size between n^2 and 2n^2, and a random degree-(k0-1) polynomial over that field. Evaluate it at the distinct coordinate labels; select coordinates whose field values lie in a fixed initial segment of cardinality floor(rho*2^a). (Set rho=n^(delta/2)/L, rounding the target count if desired.) A finite field of this size can be built in fixed polynomial time by enumerating monic binary degree-a polynomials and testing irreducibility. Seed length a*k0=O(log^2 n). Its expected subset size is Theta(n^(delta/2)), and pairwise independence gives variance at most the expectation, so with probability 1-o(1), u=|J|>=c*n^(delta/2) for a fixed c>0.

For any particular small-support exceptional gate, its support among orientation coordinates is a set S of size <=n^(1-delta). By k0-wise independence and a union bound over k0 distinct selected elements,

    Pr[|S intersect J| >= k0]
      <= binom(|S|,k0) rho^k0
      <= (O(n^(-delta/2)))^k0
      = n^(-Omega(log n)).

Here L>=beta*n/4. Union bound over at most n^b gates shows that for each fixed b, for all sufficiently large n, a seed exists for which u>=c*n^(delta/2) and every such intersection has size <k0. No gate enumeration is used by the sampler; its seed is uniformly random. The probability of this PARTICULAR seed is at least 2^-O(log^2 n). This is why the short seed matters: existence of a good mask sampled with exponentially many random bits would not yield the required point-mass conclusion by simply fixing a mask.

### Step 4. A surviving AC0[p] circuit exists on the selected block

Fix the good fiber and one good mask seed. Fill the L-u other orientations with independent uniform bits. By averaging over those bits, some completion leaves F density >=1/2 on the u remaining bits. Fix such a completion for the proof. All global exceptional outputs are constants, and each small-support exceptional gate's output is an arbitrary function of fewer than k0 free bits. Replace each of those gates by its own truth-table DNF over the remaining orientation bits. These DNFs have size O(k0*2^k0)=poly(n), use AND/OR/NOT, and do not require the algorithm to construct or know their coefficients. The restricted function is thus represented by a constant-depth AC0[p] circuit of size n^{b+O(1)} (allowing a polynomial wire overhead and a constant extra depth). In particular its size is polynomial in u because u>=c*n^(delta/2) and b,delta are fixed.

Apply the published AC0[p] hitting generator G_p,u with seed u-floor(sqrt(u)). Since the restricted function is dense, some generator output satisfies it. This reasoning is valid for each fixed original b and all sufficiently large n: any infinite counterexample sequence would provide a polynomial-size AC0[p] family violating the generator's guarantee (choose one counterexample per increasing u and pad missing lengths by constant-1 circuits).

### Step 5. The actual sampler and exact point mass

On input D:
1. Recover pairs by Step 1.
2. Draw a uniform n-bit string to determine a fiber.
3. If L is too small, return any fixed n-bit string; otherwise sample the short mask seed and derive J.
4. Fill orientations outside J with independent uniform bits, and fill J by G_p,u on a uniform seed (for degenerate u use any convention).
5. Output the complete n-bit assignment.

The algorithm never checks whether the mask is good, whether the restricted circuit is dense, or whether the output satisfies F. It does not have to. For the particular good fiber, good mask, completion, and hitting seed from the proof, a fixed satisfying y is output with probability at least

    2^(L-n) * 2^-O(log^2 n) * 2^(-(L-u)) * 2^(-(u-floor(sqrt u)))
     = 2^(-n+floor(sqrt u)-O(log^2 n))
     >= 2^(-n+Omega(n^(delta/4))-O(log^2 n)).

This dominates n^k/2^n for every fixed k. All sampler operations are fixed polynomial time, including PH queries, short field polynomial evaluation and the polynomial-time generator; the size exponent b enters only the proof of a good mask and the hitting guarantee, not the algorithm. No exact modular counting, #P, CH, full ACC-SAT or unknown hard polynomial is invoked. QED.

## 6. Consequences, special cases, and boundary controls

Corollary D. For each fixed parameter choice, NP is not contained in LOGTIME-uniform polynomial-size C(p,d,delta,beta), with the stated encoding and promise on expanded circuits. This class is polynomially simulatable by ordinary evaluation on explicit circuits. Theorem C supplies precisely the hypothesis of Santhanam Theorem 21, including when the compact description itself belongs to C. This is an unconditional consequence of the existing transfer theorem, not an unconditional lower bound against nonuniform C, all ACC, or a union where parameters lack common guarantees. We do not assert this subclass lower bound has not already followed from other known results; the new proof supplies an explicit sampling mechanism. The class can contain genuinely mixed moduli and multiple internal exceptional layers. It is not asserted to strictly extend the entire known AC0-on-bottom-MOD class; those classes are incomparable as syntactic promises. We retain the independent known positive control for all normalized bottom MOD gates.

If there are no global exceptional gates, no pairing is needed: choose a k0-wise independent mask among all n variables, fix the complement uniformly, and apply the same generator. This is an oblivious sampler, with support saving exp(O(n^(delta/4))) in the point mass sense. An explicit short seed of length <=n-k log n can be obtained by fixing a suitable range for mask sizes or using Theorem A; do not confuse the original algorithm's total random bits with its point-probability bound. The global swap extension is input-aware and therefore does not automatically yield an NP nonuniform lower bound by taking the complement of an oblivious generator range.

The following negative controls delimit what remains:
- Global nonliteral MOD gates: MOD_3 over all pairwise ANDs of n inputs has global support and is not a literal gate. With p=2, the syntactic promise fails even if adding an OR with two input variables guarantees density >=3/4. Put both MOD_2 and MOD_3 of such AND lists in the circuit to obtain a control where at least one global nonliteral exceptional gate exists for any prime choice. These are easy explicit functions and are not evidence of sampler hardness. Equivalent alternate representations could satisfy the promise.
- Signature separation: for n=2^j, take j global MOD_3 gates, the h-th reading exactly the variables whose index has h-th bit one, for p=2. Each has n/2 support, all variables have distinct signatures, and there is no exchangeable pair. An OR with two input variables gives a dense example. Although the circuit is still in a known easy bottom-MOD class, our particular swap method fails its promise. Hence one cannot treat the reservoir condition as automatic, even with O(log n) global gates.
- Ordinary explicit ACC-SAT does not solve the succinct sampling problem: its input length includes expanded circuit gates, and its time is exponential in the number of variables. In Section 5 we use the existence of a prime-field representation after restriction, not an uncharged conversion of D into that representation.
- The two approximations in Section 2 count only short random tapes or PH predicates; applying Stockmeyer to the hidden F directly would require a legal evaluator independent of b, which is precisely not given. Section 3's precision control prevents a false inference from coarse approximate evaluation.

An important concrete follow-up would be to replace the signature-pair reservoir by a succinctly describable collection of small, independent *multi-variable moves* preserving global modular outputs, while localizing the remaining exceptional gates. For literal linear MOD constraints one can use linear algebra over a fixed modulus if the whole coefficient matrix is explicitly available, but in this model it may have n^b rows. A dense set of independent free moves need not exist (rank can be n even for bottom gates), and global internal MOD gates may depend nonlinearly on those moves. Merely proposing such a reservoir is not a solution. A valid full ACC extension needs a new mechanism for circuits with global nonliteral exceptional gates or no surviving orientations, or a proof of Theorem B's approximation hypothesis. Do not assume general CH-to-PH collapse or a full ACC PRG.

## 7. Finite checks and audit

Executed 320 small random sparse-set seed-allocation tests (n=3,...,10, 40 each) using approximate counts perturbed independently within 1+-1/(10n), with at least 4(n+1)|H| root slots. Every leaf retained at least one slot. Executed 150 literal-signature swap checks (n=4,6,8,10,12, 30 each, four membership signatures per pair), checking the exact integer sum of each gate's positive and negative literal contributions before/after random pair swaps. All passed. These are arithmetic sanity checks only; they do not test an actual PH oracle, the imported hitting generator, or the asymptotic sampler theorem on a large circuit. No standalone implementation or performance claim.

| Claim | Status |
|---|---|
| PH heavy-set and short-seed equivalence | proved |
| Valid global advice guessing observation | proved |
| Arbitrarily accurate inversepoly average evaluator suffices | proved |
| Constant-error evaluator suffices via fixed sparse prefix | refuted |
| Fixed-depth bounded modular fan-in PH evaluator | proved |
| Short random mask localizes all sublinear-support exceptions | proved for each fixed b |
| PH-recoverable literal swap reservoir and sampling | proved on stated promise |
| Uniform lower bound for the precise subclass | follows from published Theorem 21 |
| Full uniform ACC lower bound | OPEN |
| NP not subset P/poly or P!=NP | OPEN |

A: the selected goal is a weaker uniform lower-bound target, not a claimed separation of P and NP. B: pure AC0[p], bottom MOD, distinct-signature and global-nonliteral easy examples are controls. C: descriptor evaluation and fixed PH query lengths charged; no expansion of hidden n^b gates in the sampler. D: sampling point mass versus overall success, known prime-modulus HSG vs unknown composite generator, short seed vs existence, exact evaluation vs average disagreement all separated. E: primary 2023 source visually checked and limited current literature searched; no priority certification. F: global gate normalization, fixed prime/depth/moduli, syntactic support, signature reservoir, density, finite-size quantifiers and oracle levels explicit. G: a constructive sampling mechanism for a growing mixed-modulus subclass, not just a tighter numerical bound.

Decision: maintain the Uniform ACC route, but do not describe the achieved promise subclass as a solution of general ACC. The next bounded target is a structural replacement for the swap reservoir that works on actual internal global modular gates, or an accurate average evaluator independent of the hidden size exponent. The present proof is independent of VP!=VNP. No exterior-border work reopened, no modification of the atlas, MASTER, registries, Claude files or independent automation.

## Auditor revision (2026-12-15, second AI audit, run 260)

Scope: whole file read line by line; Sections 2, 3, 5 and the controls of Section 6 audited step by step and rederived by hand; Section 4 and Step 1 of Theorem C by reasoning only; Theorem A (adversarial estimates), Theorem B, steps 2 and 3 and the localisation of step 4 with tests (audits/scripts/audit_uniform_acc_sparse_hitting_swap_pass1.py). NOT audited: Santhanam's paper (a fetch was refused in this run), so Theorem C is conditional on Theorem 42 and Corollary D also on Theorem 21, exactly as quoted in Section 1; the author's tests of Section 7 (program not in the repository). Verdict: second AI audit: no gap found. No statement was changed; remarks (details in audits/AUDIT_UNIFORM_ACC_SAMPLING_SPARSE_HITTING_AND_SWAP_RESTRICTIONS_CHATGPT.md):

1. Theorem A: R >= 4(n+1)C holds from n = 4 on; the slot induction is valid also when its right side is negative.
2. Section 3 control: F = NOT(prefix u) disagrees with E = 1 on a 2^(-ell) fraction, about n^(-k), not a constant; so disagreement n^(-k) is already insufficient for this argument at parameter k.
3. Section 4: the time bound and the oracle level are asserted, not derived (not used in Theorem C).
4. Section 5, scope of the class: no exceptional gate can lie above a global literal gate (its support would exceed n^(1-delta)), so above the global literal gates the circuit is pure AC0[p].
5. Step 4 needs Theorem 42 against nonuniform families at all sufficiently large lengths (the counterexample circuits depend on a fiber, a mask and a completion); this is the form quoted in Section 1 and was not checked against the paper.
6. Theorem C is asymptotic only: with constants 1 its conditions first hold at log_2 n = 124 (delta = 1/2) and 60 (delta = 0.9).
7. Section 7, row "Uniform lower bound for the precise subclass": conditional on the cited Theorems 21 and 42 in this audit.
