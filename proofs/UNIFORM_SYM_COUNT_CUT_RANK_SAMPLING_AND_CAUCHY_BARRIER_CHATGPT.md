# Round 74: Coefficient-free structured-count sampling and an all-order Cauchy obstruction

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: proved an oblivious polynomial-time sampler for succinct SYM+ counts with low cut rank plus a sparsely interacting residual, with a single algorithm independent of all fixed hidden polylog and sparsity exponents. Proved an explicit easy-function counterexample to universal low-rank-plus-sparse-interaction decomposition and to small exact-count branching programs after coordinate restriction. No full SYM+ sampler, no NP versus uniform ACC separation, no P vs NP result. Exterior branch remains frozen.

## 1. Source, model and scope

Read R73, UNIFORM_SYM_SAMPLING_LOCAL_DIFFERENCES_AND_COUNTING_BARRIER_CHATGPT.md, blob ce3265c69998012fe97e64aabf759a974699fd4f, from main. R73's full-class target is a single fixed polynomial-time sampler with PH oracle, for each amplification exponent, independent of the hidden address and term-width polylog exponent. Its next question was a structure-plus-residual count decomposition without exact coefficient recovery. Here the samplers use no PH oracle at all. We retain R73's encoding: F(x)=h(C(x)), C(x)=sum of indexed conjunctions, including repetitions, C(x) in [0,2^L], L and term width polylog(n) for every fixed hidden exponent. Density of F is at least 2/3. The sampler is allowed to ignore the descriptor; it need only have a satisfying output of point mass at least n^k/2^n for every fixed k, eventually. The guarantee below also applies to arbitrary integer-valued C in the same range, subject to the structural promise, and arbitrary decoder h on that range. No claim of efficient recognition of the promise.

Primary imported results:
- Nisan, Pseudorandom Generator for Space-Bounded Computation, Combinatorica 1992; ordered read-once BP seed O(log n log(nw/epsilon)). For a modern statement see Cohen et al., Optimal Error Pseudodistributions for Read-Once Branching Programs, CCC 2020, https://doi.org/10.4230/LIPIcs.CCC.2020.25 (abstract).
- Omer Reingold, Thomas Steinke, Salil Vadhan, Pseudorandomness for Regular Branching Programs via Fourier Analysis, arXiv:1306.3004v2, https://arxiv.org/pdf/1306.3004 . Theorems 1.2 and 7.1 and Appendix C, pages 3,18,24–26 visually checked. The arbitrary-order general read-once oblivious BP result has seed O(sqrt(n) log^3(n) log(nw/epsilon)), logarithmic dependence on width, not the permutation-only result. The paper states a space bound; polynomial-time evaluability in our regime is checked explicitly below from the recursive construction, rather than inferred from that space bound.
- Recent literature check: Chattopadhyay et al. low-degree polynomial PRGs and Cohen–Yankovitz, Nearly Optimal High-Density Hitting Sets for Low-Degree Polynomials, ECCC TR26-357, published December 2, 2026, https://eccc.weizmann.ac.il/report/2026/357/ (abstract; PDF download failed); Yankovitz TR26-267, https://eccc.weizmann.ac.il/report/2026/267/ (abstract); A Pseudorandom Generator for Functions of Low-Degree Polynomial Threshold Functions, ICALP 2025, https://doi.org/10.4230/LIPIcs.ICALP.2025.134 (Gaussian-space theorem, not automatically Boolean). None is used as a premise. A finite-field HSG does not by itself fool an arbitrary integer-count decoder.
- Santhanam CCC 2023 and R73's short-seed transfer remain the ultimate motivation, not a claim that these promises cover the converted uniform ACC family. No exhaustive literature-priority check for the structural criterion, classical rank or Cauchy arguments, or the elementary restriction construction.

## 2. Integer count cut rank controls exact residual state

For any function C:{0,1}^n -> {0,...,M}, with M<=2^L, and ordered partition (A,B), form its evaluation matrix

    K_(A,B)[a,b]=C(a,b),  a in {0,1}^A, b in {0,1}^B.

Define rho_pi(C) as the maximum rational rank of K over all prefix/suffix cuts of a permutation pi. This is the cut rank of the integer count, NOT of the Boolean decoder F. The count function has a unique real multilinear coefficient polynomial on the Boolean cube. Its coefficient flattening across (A,B) has the same rank: the two evaluation matrices for squarefree monomial bases on A and B are invertible Boolean subset-zeta matrices (triangular under inclusion ordering, with diagonal ones). Thus the definition is independent of how indexed conjunctions are expanded or normalized.

Lemma A. If rank K_(A,B)=r, the number of distinct residual functions b -> C(a,b) is at most (M+1)^r. Consequently for an order pi of maximum count cut rank r, C has an exact-output deterministic read-once oblivious BP of width <=(M+1)^r. Appending ANY decoder h as its final accept set gives a Boolean BP of that width.

Proof. Select r independent columns spanning the column space. Every other column is a rational linear combination of those columns, so a row is completely determined by the r entries on them. Those entries are integers in [0,M], giving the bound, including r=0. At each layer the states can be the distinct residual functions of the unread suffix; transitioning on a bit restricts that residual and hence gives a well-defined next state. At the final layer the residual is precisely the count. Pad layers by unreachable states to the maximum width if needed. No procedure for finding any row, column, state, transition, or the order is asserted. QED.

An exact converse for width, not rank: the minimal possible exact-output BP width at any fixed cut is the number of distinct residual functions, since two prefixes leading to the same state have identical suffix outputs. The rank bound is sufficient, not necessary. This distinction is used in the obstruction below.

For an affine integer function R(x)=c+sum_i a_i x_i, every cut matrix has rank <=2: its entries split as a row-dependent summand plus a column-dependent summand. This remains true for arbitrary signed coefficients and unknown short-witness counts as coefficients. More generally restricting some coordinates to constants only takes submatrices of the cut evaluation matrix: along the order induced on the free variables, every cut is represented by some original cut with fixed prefix/suffix bits. Thus maximum cut rank cannot increase. For sums, rank subadditivity applies at every common cut.

Optional exact residue version. If pairwise coprime primes p_j have product >M, and along one common order the cut matrices of C modulo p_j have ranks at most r_j over F_(p_j), then the number of distinct residual functions at every cut is <=product_j p_j^(r_j). Use the independent-column argument in each field; equality on all selected entries fixes the residues of the full row, and CRT identifies each integer in [0,M]. This is a purely existential width bound, with no need to compute residues. Modulus product <=M, different orders with no common order, or low rank of only one bit of the count do not justify reconstruction of the count. The main theorem below uses rational rank and does not need this optional condition.

## 3. Coefficient-free sampling from low residual state complexity

Lemma B. There is one ordinary polynomial-time generator on u bits with seed

    s(u)=O(u^(3/4) log^3(u+2))=o(u)

that fools every read-once oblivious BP of length u and width <=2^floor(u^(1/4)), in any variable order, to constant error at most 1/6. The algorithm depends only on u, not on the BP or its width/order promise.

Proof. Apply Reingold–Steinke–Vadhan Theorem 7.1 at width w=2^floor(u^(1/4)). Use matrix spectral-norm error epsilon=1/(6w), which is more than sufficient for scalar acceptance error: a start-state unit vector and the indicator vector of any final accept set have product of norms <=sqrt(w). The seed bound is O(sqrt(u) log^3(u) log(uw/epsilon)), as claimed. For bounded small u use uniform bits if needed.

We must check time, not only the source's space bound. Appendix C computes a dyadic restriction probability of order 1/sqrt(u), a limited-independence order k=O(log(uw/epsilon)) with per-step error reduced by polynomial factors in u and w, and small bias mu with log(1/mu)=O(log(w/epsilon)+k log u). There are O(sqrt(u) log u) successive restrictions on shorter strings. Every step uses explicit limited-independent masks, small-bias bits, list selection and arithmetic; there is no enumeration of w states. All numeric parameters involving w are used via binary encodings and logarithmic precision, polynomial in u. To be explicit about the small-bias primitive, in a binary field of size 2^m>=u/mu, take uniform a,b and use the first u bits Tr(a b^i), i=0,...,u-1. For any nonempty character the conditional expectation over a is zero unless the corresponding nonzero univariate polynomial in b vanishes; at most u roots, so bias <=mu. Choose m a power of two within factor two of the desired logarithm. Build the field in deterministic time polynomial in m by a tower of quadratic extensions: in a field F_(2^d) find a trace-one basis element c by checking the d basis elements (the absolute trace is nonzero, as its nonzero trace polynomial has degree <2^d); X^2+X+c is irreducible because the image of z^2+z is precisely the trace-zero subspace. Repeat doubling, doing polynomial-time arithmetic in the resulting tower. Limited-independent Bernoulli masks at dyadic probabilities similarly use random polynomial evaluations over a field with enough elements and a threshold set of the specified dyadic cardinality. The field size is large but its element representations have polynomial bit length; no exhaustive field enumeration. Use the source's parameters rounded with constant slack, and fixed seed slots for all recursion stages and terminal random bits. These constructions give fixed polynomial generation time, with the seed bound of the source. QED.

For F=h(C) with rho_pi(C)<=polylog(n) for SOME unknown order pi and L<=polylog(n), Lemma A gives log width <=r log(M+1)=polylog(n). This eventually fits 2^floor(n^(1/4)) for every fixed hidden exponent. Lemma B then gives a satisfying output with probability at least 2^-s(n). In fact at least 1/2 of seeds accept on the dense promise. Neither knowing the order nor verifying the rank is necessary. This is a single oblivious sampler for all fixed polylog exponents. If the order is supplied and computable, the ordinary ordered Nisan generator gives the stronger polylog seed bound O(log n (r log(M+1)+log n)); this is a known PRG application, not a new general PRG.

Examples: arbitrary unknown integer affine count (including arbitrary short-witness multiplicities), sums of functions on disjoint blocks of size polylog(n), and products of a fixed number of unknown affine sums with range bound as above. For the block-sum example an order processing each block consecutively keeps a completed sum and at most one block pattern, width <=(M+1) 2^B if summands are nonnegative and partial sums bounded by M. More generally a bound on each partial sum suffices. For products of r0 affine sums, expanding across a cut gives at most 2^r0 rank-one terms, so fixed r0 or r0=O(log log n) has polylog cut rank. These include high-incidence examples, with arbitrary top decoder and repeated terms. No evaluation of count is claimed.

## 4. Main theorem: low cut rank plus sparse interaction residual

For a real-valued Boolean-cube function R, let E(R) be the undirected graph of mixed interactions: edge {i,j} exists if its unique multilinear polynomial contains a nonzero coefficient of some monomial involving both variables. This is an exact semantic property of R, not a claim that the graph can be computed from a succinct descriptor. If a coordinate set J is independent in E(R), then every coordinate restriction fixing the complement of J makes R an affine function of the free coordinates, because no monomial contains two or more free variables.

Theorem C. Suppose the exact integer count C on n variables has range [0,2^L], L=polylog(n) with any fixed exponent, and there exists a decomposition over real or rational functions (use rational P for the cut-rank convention)

    C=P+R,

such that rho_pi(P)<=polylog(n) for SOME order pi, with any fixed exponent, and |E(R)|<=n^(2-delta) for SOME fixed delta>0. It suffices to use real matrix rank instead of rational for P if the decomposition is real, since C is integer-valued and its two ranks agree. For arbitrary decoder h and F=h(C) of density >=2/3, there exists a single ordinary polynomial-time sampler, independent of all these fixed exponents and of the decomposition, giving some satisfying y point mass

    Pr[A(1^n)=y] >= 2^(-n+Omega(n^(min(delta,1)/3))).

The sampler does not compute P, R, pi, E(R), h, or any counts. For every fixed k it meets Santhanam's point-mass target for all sufficiently large n. No assumption about the magnitude or signs of P or R separately is needed.

Proof. Put delta0=min(delta,1). The sampler randomly chooses an integer j among O(log n) values, using O(log log n) bits and any default for out-of-range encodings, specifying a dyadic inclusion probability rho=2^-j between about 1/n^2 and 1. Next sample a pairwise-independent Bernoulli mask J at probability rho using O(log n) bits: choose a random affine polynomial over a binary field of size a power of two at least 2^ceil(2 log_2(n+2)), evaluate on n distinct labels, and threshold at the integer rho times the field size. This is explicit polynomial time as above. For a particular choice j making rho=Theta(n^(-1+delta0/3)), the expected size of J is Theta(n^(delta0/3)); pairwise independence gives relative concentration by variance <=mean. The expected number of E(R)-edges contained in J is

    <= n^(2-delta) rho^2 <= O(n^(-delta0/3)).

By Markov, with probability 1-o(1) no such edge is selected. Hence some O(log n)-bit mask seed chooses an independent J of size u=Theta(n^(delta0/3)). The algorithm never checks independence, nor knows the edge set.

For this fixed J, average over uniform assignments b to its complement. There is a b with acceptance density >=2/3 on the free cube (since averaging gives the original density). On this restriction R is affine. The restriction of P has cut rank at most its original cut rank in the induced order. Therefore C|b has rank at most polylog(n)+2 at every such cut, by rank subadditivity. Its ACTUAL entries are still integers in [0,2^L]; we never need a bound on entries of the two summands. By Lemma A it has an exact-count BP with log width <=(polylog(n)+2)(L+1)=polylog(n). Because u is a positive fixed power of n, this bound eventually fits floor(u^(1/4)), even when the exponent is not known to the algorithm. The arbitrary decoder on its count is a final acceptance set; no extra state is needed. By Lemma B there is a seed of length s(u)=o(u) yielding a satisfying free assignment. The order is not needed by the generator.

Actual sampler: choose mask seed as described, fill the complement uniformly, fill J in original numerical coordinate order using the order-independent generator from Lemma B, and output the combined assignment. Its fixed polynomial time follows from the generation-time audit, irrespective of whether its random branch satisfies the promise. On the particular good mask, complement and generator seed the probability is at least

    2^-O(log n) * 2^(-(n-u)) * 2^-s(u)
      =2^(-n+u-o(u)-O(log n)).

This proves the bound. QED.

This simultaneously covers:
- P=0 and sparse semantic interaction graph, even if every variable has superpolynomial weighted live incidence and each coefficient requires short-witness counting.
- arbitrary low-cut-rank global background P plus sparse high-degree interactions R; neither need be explicitly represented, and P and R may have large, canceling values.
- no restriction needed in the low-cut-rank case (Section 3).
These are stronger than simply counting the number of surviving conjunctions. For example assign each edge of a bounded-degree graph an arbitrary huge indexed multiplicity and form a quadratic count. All weighted incidences can be quasi-polynomial, but the sparse interaction theorem works without evaluating any coefficient. Add an unknown dense rank-one product of weighted sums to obtain a genuine structure-plus-residual example with dense full interaction graph. The sampler is oblivious, so it can be used in R73's transfer if a suitable structural guarantee for the hypothesized uniform circuit representation is separately established. There is no such guarantee at present. Merely having small explicit ACC circuits or a SYM+ conversion is not a proof of low count cut rank.

## 5. Explicit obstruction on every order and every large coordinate restriction

Theorem D. There is a succinct high-incidence family of quadratic counts C_n, computable by an ordinary fixed polynomial-time evaluator, such that:
(i) for every coordinate restriction leaving u>=2 free variables, at the balanced cut of EVERY order on those variables the cross quadratic coefficient matrix has rank floor(u/2);
(ii) every exact-count deterministic read-once oblivious BP computing that restricted count, in any order, has width >=2^floor(u/2);
(iii) for any fixed delta>0 the exact count has NO decomposition as in Theorem C with polylog(n) cut rank and at most n^(2-delta) residual interactions, even if P and R are arbitrary real functions.

Construction. Choose an odd prime p in (2n,4n), available by Bertrand's postulate; it can be hardwired in the succinct descriptor or found in polynomial time by trial division. Set

    a_ij = (i+j)^(-1) mod p, in {1,...,p-1},  i!=j,
    K = 2^floor(log_2(n+2)^2),
    C_n(x)=K sum_(1<=i<j<=n) a_ij x_i x_j.

Here the exponent means floor((log_2(n+2))^2). The count has an indexed SYM+ description by enabling exactly K*a_ij copies of term x_i x_j for each pair, using binary addresses of length O(log^2 n). Incidence and the enabled predicate use only polylog(n)-size arithmetic circuits (integer comparisons, modular inverse by exponentiation mod p, multiplying by a power of two); thus the descriptor fits size <=n for large n. All terms have width two, no unused-variable padding. Its range is <=K p n^2 and the R73 weighted live incidence at every variable is >=K(n-1)/4, superpolynomial. Repetitions are allowed by the stipulated indexed-list model. Dividing out K makes evaluation easy but will not fix the state-count obstruction.

Proof of (i). For disjoint sets A,B, choose any square submatrix of size r=min(|A|,|B|) of the cross coefficients. Reduce modulo p. K is nonzero since p is odd. Apart from scaling, this is a Cauchy matrix with distinct row labels i and distinct column labels j, no zero denominators because p>2n. For completeness a dependence among r rows yields a rational function sum_i c_i/(i+z) vanishing on r distinct column labels. Its numerator after multiplying denominators has degree <=r-1, so must be zero. Evaluating that numerator at -i shows each c_i=0. The matrix is invertible over F_p, hence its integer determinant is nonzero and it is invertible over Q and R. Fixing complement coordinates of any free set J introduces constants and linear terms only, so all free cross coefficients are unchanged. This proves (i).

Proof of (ii). At a balanced cut A,B of free variables, |A|=floor(u/2)<=|B|. For two different prefixes a,a', the difference of their residual count functions is a constant plus the linear polynomial in suffix variables with coefficient vector (a-a')^T times the full-row-rank cross matrix. That vector is nonzero. Hence the residual functions differ on some suffix (the constant and the individual linear coefficients are recoverable from values at zero and the unit vectors). There are 2^|A| distinct residuals. By the state necessity in Section 2 the width lower bound follows. This proves an actual residual-state obstruction, not merely failure of a rank upper bound. It persists if common scaling and known additive constants are removed from the count. Arbitrary affine or nonlinear reparameterizations are NOT covered, only coordinate restrictions and read-once bit orders.

Proof of (iii). Suppose C=P+R with |E(R)|<=n^(2-delta). Take the balanced cut A,B in any proposed good order of P. Set delta0=min(delta,1) and q=floor(n^(delta0/3)). Independently choose q-element subsets A' and B' of the two sides. The expected number of R-edges across this rectangle is

    <= |E(R)| q^2/(|A||B|)=O(n^(-delta0/3))<1

for large n. Hence a rectangle A' x B' exists with no R-edge. On it all mixed derivatives at the all-zero input satisfy

    Delta_i Delta_j P(0)=Delta_i Delta_j C(0)=K a_ij.

Indeed Delta_i Delta_j R(0) is the coefficient of x_i x_j, zero if {i,j} is not an edge. The matrix of these mixed derivatives is obtained by row differences (prefix unit vector minus prefix zero) and column differences (suffix unit vector minus suffix zero) of the evaluation matrix of P at the chosen cut. Thus its rank is at most rank of that evaluation matrix. By the Cauchy proof it has rank q. Therefore every proposed decomposition/order has rho_pi(P)>=floor(n^(delta0/3)), contradicting any fixed polylog bound. This rules out the universal exact decomposition promised in Theorem C, even nonuniformly. QED.

Important negative control. C_n can be computed by directly iterating O(n^2) pairs and modular arithmetic, using polylog-bit integers. Therefore arbitrary compact h(C_n(x)) is polynomial-time evaluable with fixed exponent independent of a hidden SYM+ list length. Dense instances admit PH lexicographic search. For example h accepts counts strictly less than C_n(1^n), rejecting only the all-one input for n>=2, so the density promise holds and the constant-zero sampler is trivial. Theorem D does NOT imply a lower bound on the Boolean acceptance function's branching-program width, on general samplers, on arithmetic circuits, or on P versus NP. Indeed the same example defeats both low-incidence and low-cut-rank-plus-sparse promises while remaining easy. It proves that a universal exact structure theorem of this form is false, not that the general succinct SYM+ target is impossible.

## 6. Exact tests and source audit

Executed JavaScript exact modular/integer finite tests with seeded generator 7401:
- 180 cross-rank checks (30 each at n=8,10,12,16,24,32, prime 67), random variable orders and restricted sets, each matrix full row rank over F_67.
- 163 distinct-residual checks on those samples with prefix size <=8, enumerating every prefix and verifying distinct integer suffix coefficient vectors.
- 120 independent-mask affine-restriction checks (20 each at n=5,...,10), random weighted multilinear terms conditioned to contain at most one free variable, enumerating all free assignments.
- 120 checks of rank(C)<=rank(P)+2 over F_101, using a product of two linear sums for P plus the affine restricted residual.

All passed. The last checks are over a finite field and illustrate the ordinary rank-subadditivity identity; they do not prove rational rank or a PRG error estimate. No complete implementation of RSV, no timing benchmark, no search for decompositions, no independently reviewed new PRG. Theorem D and Theorem C use their mathematical arguments, not finite experiments.

| Claim | Status |
|---|---|
| Integer cut rank gives bounded exact residual states | proved by independent columns |
| Unknown-order coefficient-free sampling under low cut rank | proved application of existing RSV generator with explicit runtime audit |
| Low-rank plus sparsely interacting residual | proved single sampler, all fixed exponents |
| Need to know/compute the decomposition or order | no, for stated sampler |
| Universal low-rank-plus-sparse exact decomposition | refuted by Cauchy family |
| Universal small exact-count width after coordinate restriction | refuted by Cauchy family |
| Boolean decision or sampling hardness of Cauchy family | not implied; easy-evaluation negative control |
| Full SYM+ sampling and uniform ACC separation | OPEN |
| P vs NP | OPEN |

A: no general separation. B: affine unknown coefficients, high-incidence sparse graph, explicit easy Cauchy count. C: no free count oracle, no explicit BP construction or expansion, runtime in log width checked. D: distinguish exact count vs acceptance, known vs unknown order, rank vs distinct rows, semantic promise vs recognition, explicit vs succinct representation, and fixed time exponent. E: primary RSV pages visually checked; latest low-degree HSG literature at record level only, December 2026 PDF access failed. F: coordinate restriction only, rational/real ranks and field residues separately, repetitions counted, range bound on C not summands, common order for CRT, arbitrary decoder. G: removes all coefficient recovery and the need to discover order/decomposition, plus a counterexample to the proposed universal structure theorem, not another probability exponent refinement.

Decision. The proposed universal low-rank-plus-sparse exact count decomposition is false even for degree two. Further improving the cut-rank exponent cannot solve that obstruction. Retain Theorem C as an independent positive sampler but do not expand its promise subclasses indefinitely. Next target the DECODER rather than the exact integer count: investigate whether an oblivious or PH-dependent sparse hitting set can exploit low-degree count information such as congruences, and combine that with the top acceptance condition without needing all exact residual states. The recent low-degree F2 HSG work is a useful primitive only for functions actually reducible to low-degree finite-field polynomials; an arbitrary count decoder can depend on high-order bits whose polynomial degree is large. A future result must explicitly bridge this gap, or show a decisive counterexample, instead of claiming that the HSG already fools SYM+. No exterior research reopened, no modification to R70 atlas, MASTER, registries, Claude files or the independent automation. No use of the authorized VP!=VNP hypothesis. No exhaustive priority or external proof audit.


## Auditor revision (2026-12-15, second AI audit, run 258)

Scope: whole file read line by line; Sections 2 to 5 audited step by step with tests (audits/scripts/audit_uniform_sym_count_cut_rank_cauchy_pass1.py; details in audits/AUDIT_UNIFORM_SYM_COUNT_CUT_RANK_SAMPLING_AND_CAUCHY_BARRIER_CHATGPT.md). Not audited: Section 1 (no paper opened; the fetch of arXiv:1306.3004 was refused), the JavaScript tests of Section 6 (not in the repository), the Decision paragraph.

Verdict: second AI audit: no gap found. No GAP, no ERROR, five MINOR. Lemma B, and hence the sampler of Section 3 and Theorem C, is conditional on Theorem 7.1 of Reingold, Steinke and Vadhan as quoted (seed O(sqrt(u) log^3(u) log(uw/epsilon)) for arbitrary-order read-once oblivious programs, and a polynomial-time construction); the generator was not read and not implemented by the auditor. Lemma A, the rank and restriction facts, the mask argument of Theorem C and Theorem D (i), (ii), (iii) are self-contained and were rederived. No statement of the original text was changed.

1. MINOR, Lemma B: status is "conditional on RSV Theorem 7.1 and on the running-time reading of its Appendix C", not unconditional; only the primitives named in the proof (pairwise independent mask, powering small-bias bits, quadratic tower) were tested.
2. MINOR, "eventually": with every hidden constant set to 1 the quoted seed bound is below u only for u >= 2^80, that is n >= 2^240 when u = n^(1/3). Theorem C is a purely asymptotic statement; nothing is claimed for feasible n and nothing should be inferred.
3. MINOR, Theorem C: the good mask needs both events (J independent in E(R), |J| = Theta(n^(delta0/3))) at once; a union bound of Markov and Chebyshev gives it. The generator of Lemma B is run with u = |J|, which the sampler knows. The expected number of edges is at most n^(-delta + 2 delta0/3) <= n^(-delta0/3), as written.
4. MINOR, Theorem D (iii): the expectation is at most (4 + o(1)) n^(-delta0/3); only cross pairs of the cut matter, pairs inside one side are harmless.
5. MINOR, Theorem D, construction: the comparison with the "weighted live incidence" of round 73 uses a definition of that note which this pass did not check; it is not used in (i), (ii), (iii).
