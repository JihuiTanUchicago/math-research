# Round 73: Succinct SYM+ sampling, short-witness counting, and local differences

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: exact target and quantifier audit; a sufficient short-seed diagonalization transfer; equivalence of exact succinct SYM+ evaluation to short-witness counting, even for dense inputs with distinct positive monomials; constructive sampling without global exact counting under a low-active-incidence promise. No sampler for unrestricted SYM+, no full uniform ACC lower bound, no P vs NP separation.

## 1. Sources and model

Read R72, proofs/UNIFORM_ACC_BLOCK_MODULE_AND_QUADRATIC_ISOTROPIC_FIBERS_CHATGPT.md, blob 7815356d19bcf8bfa09f5880426b381734ae4246. Continue the SYM+ target selected there; exterior-border branch remains frozen.

Rahul Santhanam, An Algorithmic Approach to Uniform Lower Bounds, CCC 2023, https://doi.org/10.4230/LIPIcs.CCC.2023.35 , especially Definition 18, Theorem 21, Section 6. Conference PDF pages 35:15 and 35:23 visually checked; ECCC extended version https://eccc.weizmann.ac.il/report/2023/028/download/ pages 15–16 visually checked for the actual proof of Theorem 21. That theorem has a fixed polynomial time exponent independent of hidden polynomial-size exponent. Section 6 proposes its SYM+ analogue; do not treat the latter as literally Definition 18 with no change to the size promise.

Ryan Williams, Non-Uniform ACC Circuit Lower Bounds, JACM 2014, https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf , Lemma 4.1 (page 39:14 visually checked), Lemma 4.2 and Appendix A. Eric Allender and Vivek Gore, A Uniform Circuit Lower Bound for the Permanent, https://people.cs.rutgers.edu/~allender/papers/newsiam.pdf , Definitions 2.8–2.10, Theorem 3.1, Appendix A.3 Definition A.22 and final proof, text inspected; requested screenshots of its pages 5 and 20 failed, so no claim of visual verification of that particular PDF. Their uniform transformation and Williams's quantitative size bound are the relevant existing results. They already observe the connection of evaluating SYM+ to counting accepting paths. Our contribution is the precise dense succinct-evaluation reduction and the alternative sampling criterion, not discovery of the general connection to counting. Related recent search included Vyas–Williams, Lower Bounds Against Sparse Symmetric Functions of ACC Circuits, https://doi.org/10.1007/s00224-022-10106-8 ; and Equivalence Between Coding and Complexity Lower Bounds, ICALP 2026, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2026.110 (search records only, not used as premises). No exhaustive novelty or subsequent literature certification.

For this round make the stronger, explicit succinct model:
- Input 1^n and a general Boolean descriptor of total size <= n (or total encoding length <= n, with harmless padding in reductions). It encodes a finite indexed list of conjunctions A_j, j in {0,1}^L, enabled by a descriptor predicate. Disabled slots contribute zero. Repeated conjunctions at different indices count as distinct gates, as in a symmetric gate's input list.
- Each enabled conjunction has at most W distinct variables; positive or negative literals are permitted. Normalize repeated literals and discard contradictory conjunctions. The descriptor supplies membership of each signed literal at each index and the enabled bit, or an equivalent polynomial-time accessible incidence encoding. The sampler can read a whole term by n membership queries, without traversing the list of terms.
- L,W <= (log_2(n+2))^a for some fixed a, allowing constant factors by enlarging a. Their actual integer values are supplied, with L,W <= n checked on input. The count is C(x)=sum_j A_j(x), an integer in [0,2^L].
- The symmetric decoder h:{0,...,2^L}-> {0,1} is given by a compact Boolean circuit in the descriptor, on L+1 count bits. Thus h is computable in fixed polynomial time; an uncharged arbitrary truth table is not allowed.
- F(x)=h(C(x)), with density >=2/3. The goal is some satisfying y with output probability >=n^k/2^n, for each fixed k, for every fixed a, eventually. A sufficient full-class target has a SINGLE sampler per k, fixed PH oracle, fixed polynomial exponent independent of a and the hidden family. The restricted results below explicitly state other fixed parameters.
- This model allows arbitrary descriptors, not merely descriptors from ACC or SYM+. This is a sufficient strengthening useful in the proof below, not an asserted equivalent of every possible formalization of the open question.

## 2. Compiler audit and a direct short-seed transfer

For explicit size s=n^b ACC[d,m], Williams Lemma 4.1 yields size s^{O(log^f s)} with bottom width O(log^f s), f=f(d,m), and takes that quasipolynomial time. Thus the number of bottom addresses has length O((log n)^{f+1}) for fixed b,d,m. An explicit conversion cannot be charged as poly(n). The explicit fast all-assignment evaluation in Lemma 4.2 has setup involving the expanded representation and total time about 2^n poly(n); it is not a fixed polynomial-time sampler.

For a fixed LOGTIME-uniform ACC family, Allender–Gore's uniform version (Theorem 3.1, Appendix A.3) of the Beigel–Tarui construction, with the quasipolynomial parameters as described by Williams, supplies polylog-time direct-connection and symmetric-decoder computations for the resulting fixed family. Simulating those fixed computations on polylog-length addresses gives Boolean circuits of polylog(n) size, constructible from binary n in polylog(n) time. Hardwire n and use a sufficiently large fixed exponent for address/width bounds. This is a statement about a FIXED uniform family, not an algorithm that converts an arbitrary supplied compact ACC descriptor into an equally compact descriptor with fixed polynomial time. Even a polynomial-time uniformity condition measured in unary n, rather than in binary addresses, would not suffice to make the descriptor-building cost independent of the hidden family.

Theorem A (sufficient transfer with explicit quantifiers). Suppose the model in Section 1 admits the full-class PH sampler, with fixed time exponent and fixed oracle independent of the hidden polylog exponent a. Then NP is not contained in LOGTIME-uniform polynomial-size ACC.

Proof. First apply the R71 sparse-set/short-seed equivalence, which is independent of the circuit class: approximate the sampler's output probabilities by relative Stockmeyer counting with a fixed PH oracle; threshold to define a PH heavy-output set of size <=2^n/n^3 that hits F; allocate seed intervals by multiplicatively approximate prefix counts. With a constant extra logarithmic saving in the original sampler, obtain a deterministic P^PH generator G(D,1^n,s) on seeds of length n-ceil(log_2 n), hitting every promised F. All running-time exponents and oracle levels are fixed independent of a. In particular this construction counts random tapes of an explicit sampler, not hidden SYM+ counts.

Assume contrary NP subset LOGTIME-uniform ACC. Polynomial-time evaluation of explicit uniform ACC gives P=NP, hence PH=P. Replace G's fixed oracle with its deterministic polynomial-time implementation, obtaining a fixed exponent q independent of a and D.

Fix a universal deterministic machine U that accepts an auxiliary input 1^n and a program consisting of a self-delimiting machine code followed by a raw bit string. Its simulation overhead is bounded by a fixed polynomial in the simulated time and input lengths (constant depending on machine allowed). Choose t large enough to simulate the fixed exponent q and an additional O(n) descriptor construction, with slack, under U. This choice of t does not depend on a language constructed subsequently. Define

    H_t = { x of length n : no p of length <=n-3 makes U(p,1^n)
                            output x within n^t steps }.

There are fewer than 2^(n-2) programs of length <=n-3, so H_t has density >=3/4 at every sufficiently large length. Its complement belongs to NP by guessing p and simulating the bounded machine. Under P=NP, H_t belongs to P. The uniform ACC hypothesis gives a fixed LOGTIME-uniform ACC family for H_t, hence the fixed uniform SYM+ family and compact descriptors D_n described above.

A fixed machine B now constructs D_n from 1^n and runs G(D_n,1^n,s). Its code length is a constant depending on the family and G. Its descriptor construction costs polylog(n) with a family-specific constant exponent, hence <=n eventually. Its output on at least one seed is in H_t. But encode B by a constant self-delimiting header followed by that seed. The resulting program length is n-ceil(log n)+O(1)<=n-3 eventually. Its execution time under U is <=n^t by choice of t. This contradicts membership in H_t. QED.

The above proof uses ordinary conditional time-bounded description length instead of the probabilistic coding theorem in Santhanam's proof; this is enabled by the PH short-seed conversion of R71. The auxiliary length 1^n is free for both the forbidden programs and the constructed program; its cost is included in time. The diagonal language is chosen AFTER the exponent q but BEFORE the hidden uniform circuit family; this ordering is essential.

Quantifier note: a separate sampler for every a with exponent q(a) does not by this proof alone suffice if the compiled a can depend on t. For fixed ACC depth/modulus, the uniform compilation exponent can be bounded using the fixed transformation parameters (absorb b-dependent constants into one larger log power); one can then fix a beforehand and apply the corresponding sampler to get noncontainment in that fixed-depth/modulus class. Extending that variant to the union of all depths and moduli requires a common bound or an additional uniform completeness argument. The full-class sufficient formulation above avoids the issue. We do not assert a reverse implication or that this is the weakest sufficient sampler. It does not resolve the existence of a full-class sampler.

## 3. Exact evaluation is short-witness counting, even on dense distinct-term inputs

Define ShortCount_a: given 1^n and a polynomial-size Boolean predicate B(z) on L <= (log(n+2))^a witness bits, return # {z:B(z)=1}. For precision in a fixed-polynomial-runtime equivalence, use total descriptor size <=n, or allow polynomial padding whose exponent is fixed independently of the hidden exponents. The top symmetric evaluation oracle is a fixed PH oracle in the equivalences below.

Proposition B. Exact C(x) evaluation and ShortCount are polynomial-time interreducible (up to polynomial padding and constant-factor/polylog exponent slack). In fact evaluation of F at a specified point on promised dense positive SYM+ circuits with no repeated enabled terms and a single threshold-test decoder is enough to compute ShortCount, by polynomially many queries.

Upper direction: for fixed x the enabled predicate and the condition that every literal of A_j agrees with x can be tested by reading O(n) incidences. Hardwire x into the predicate on the L-bit address j and apply ShortCount. The resulting integer has L+1 bits. Evaluate h on it. Hardwiring has fixed polynomial cost, not an expanded-list cost. In particular a PP oracle suffices (binary search on counting thresholds), but PP is not an available PH oracle without an additional collapse. This is consistent with the counting simulation of Allender–Gore; no claim of new hardness for ordinary #P on polynomial witness lengths.

Lower direction: given B on L bits introduce two switches s_1,s_2 and 2L fresh variables x_(i,0),x_(i,1). Pad by unused variables to a total N polynomial in the input length n, with N>=2L+2 and descriptor size <=N. For every z in {0,1}^L with B(z)=1 include exactly one positive conjunction

    A_z = s_1 s_2 product_(i=1)^L x_(i,z_i).

Every enabled support is distinct and has width L+2. It has a short incidence descriptor: evaluate B(z) and the address-to-selected-variable rule. At the all-one point, C(1^N)=#B. Choose h_q(c)=[c<=q], where 0<=q<=2^L is explicit in binary. The circuit accepts every x with s_1 s_2=0, so has density >=3/4 regardless of B or q. Query exact F_q(1^N) and binary search over q to recover #B in L+1 queries. All counts are exact and every query satisfies the density promise. QED.

If exact dense SYM+ evaluation is polynomial time with PH for every fixed polylog exponent, take a #3SAT instance on ell variables (normalized length polynomial in ell) and pad to N=2^{ceil(ell^{1/a})+O(1)} for a fixed a>1. Its assignment predicate has size poly(ell)<=N, L=ell and the above reduction fits a fixed polylog exponent (increase a by a constant for width/address encoding if needed). This yields #3SAT in time 2^{O(ell^{1/a})} with PH oracle queries of corresponding bounded length. Without oracle collapse this is a relativized subexponential algorithm, not an unconditional contradiction. If PH=P and the proposed evaluator exists, the resulting deterministic algorithm is subexponential in ell; it would contradict the counting exponential-time hypothesis (#ETH), if that separate hypothesis were assumed. We do not assume #ETH, and do not claim P=NP alone implies this evaluator or refutes #ETH.

Important negative control. Every dense circuit used in this reduction is trivially sampled by outputting 0^N (indeed by any assignment setting one switch to zero). Thus exact counting hardness at a point, even with all the density and syntax promises, cannot serve as a lower bound on the sampling task. No claim that ShortCount has no efficient PH algorithm is proved. The argument also illustrates why multiplicative approximate counting is insufficient for arbitrary symmetric decoders: neighboring large counts can be on opposite sides of a threshold, or have opposite parity. A relative error interval containing both does not certify the output. This is an information statement about a supplied approximation interval, not a lower bound against all PH computations using the actual descriptor.

## 4. General local-difference sampling lemma

For a restriction fixing the complement of J to b, let I(J,b) be the enabled AND addresses whose restricted terms are nonconstant and not identically zero. Let c(J,b) count the restricted constant-one terms. We can write exactly

    C(b,z) = c(J,b) + sum_(j in I(J,b)) A_j|_(b)(z).        (1)

The integer c can be quasipolynomial, with difficult exact computation, even if I is tiny. No need to evaluate c. Repeated indexed terms remain repeated in the sum; nothing is deduplicated.

Theorem C. Suppose a fixed polynomial-time PH mask generator with s(n)=polylog(n) uniform seed bits outputs J. Assume for a dense F there exists a mask seed with |J|=u, a complement assignment b, such that:
1. there exists a satisfying extension on the resulting fiber;
2. |I(J,b)| <=n^A for a fixed constant A;
3. u-s(n)-(L+1) >= k log_2 n for the desired amplification (for all k eventually if u is polynomial in n).

Then a fixed polynomial-time PH sampler produces some satisfying assignment with mass >=2^(-n+u-s(n)-(L+1)). It need not identify the good mask or evaluate c.

Proof. Sample a mask seed, draw complement b uniformly, enumerate I up to n^A+1 using NP prefix search over L-bit addresses, excluding the already enumerated polynomial-size list. The predicate that a normalized enabled term survives and depends on a free coordinate is evaluable with O(n) incidence queries. After enumeration, evaluate each restricted term by explicit polynomial-size data. Abort with default output if the cap is exceeded. Guess c uniformly from L+1 bits. For a guess, use PH existential prefix search on z for a solution to

    h(c + sum_(j in I) A_j|_(b)(z)) = 1,

rejecting guessed counts outside the domain. Return the lexicographically first solution if any. With the correct c for the specified restriction, this is an exact search predicate and the selected fixed y satisfies F. The event of the specified mask seed, b, and correct guess has probability 2^(-s(n)) 2^(-(n-u)) 2^(-(L+1)). All operations and oracle queries have polynomial cost with exponent independent of the hidden address/width exponent, but possibly depending on A. This uses NO PP oracle or approximate count of c. QED.

The same lemma holds if the variable part in (1) has a directly evaluable compact representation with bounded additional guess cost, rather than an indexed term list; the additional bits are subtracted from u in the mass calculation. This is a sufficient valid-completion principle, not an assumption that such a representation always exists. The algorithm may return wrong answers on other guesses; the task does not require verification or overall success probability.

## 5. A PH-computable weighted-incidence criterion guaranteeing good local differences

For each variable i define its expected live incidence

    w_i = sum_(enabled noncontradictory j: i in S_j) 2^(-|S_j|),

where S_j is the distinct support of term j. Equivalently w_i is the expected number of enabled terms containing i that are true under a uniform full assignment. The sum counts indexed occurrences, not just distinct support patterns. The full expected count may be quasipolynomial; only the incidences on a reservoir will be bounded.

Theorem D. Fix constants A>=0 and 0<kappa<=1. Suppose at least n^kappa variables have w_i<=n^A. There is a single fixed polynomial-time sampler with PH oracle, independent of the hidden polylog exponent a, and a satisfying y of mass

    >= 2^(-n + Omega(n^(kappa/2)) - O(W log n+L)).

For every fixed a and k, this meets the required n^k/2^n for all large n. No condition on h besides compact evaluation, or on the total expected count, is required.

Proof, step 1: weighted-incidence approximate counting. Multiply w_i by 2^W, which is an integer count of pairs (j,r), where j is an enabled noncontradictory term address containing i and r is a W-bit dummy string constrained to have its first |S_j| bits zero. There are exactly 2^(W-|S_j|) extensions. The test uses the explicit incidence descriptor and n membership checks. Relative approximate counting with PH provides a deterministic factor-two approximation of this integer, with exact zero detection. Divide by 2^W to estimate w_i. Select R={i: estimate<=2 n^A}. It contains all low-incidence variables and every selected variable has w_i<=4n^A. Thus |R|>=n^kappa. The counting oracle works on L+W<=2n guessed bits and polynomial-size explicit queries, no matter how large the hidden list. Counts and rational thresholds have polynomial bit length.

Step 2: sample a short-seed mask in R. Let rho be n^(kappa/2)/|R| rounded down to a multiple of 1/q, where q is a binary field size between n^2 and 2n^2; replace the numerator by a suitably rounded integer. For large n, rho=Theta(n^(kappa/2)/|R|) and rho W=o(1) for any fixed a. Choose a random polynomial over F_q of degree max(2,W)-1, with independent uniform field coefficients. Evaluate at distinct labels of variables in R; select the variable if its value belongs to a fixed set of rho q field elements. This gives max(2,W)-wise independent Bernoulli selection with seed length s=O(max(2,W) log n). The field can be constructed by enumerating monic binary polynomials of degree O(log n), testing irreducibility, in fixed polynomial time. All actual L,W<=n, so even the mask generation has a fixed polynomial bound independent of a. Pairwise independence implies |J|>=c n^(kappa/2) with probability 1-o(1) by Chebyshev.

Step 3: bound surviving nonconstant terms. For each enabled noncontradictory term of width w=|S_j| and t=|S_j intersect R|, let v=|S_j intersect J|. Over a uniform complement assignment, the chance it survives and is nonconstant is 1_{v>0} 2^(-w+v), since the w-v fixed distinct literals must all agree. The mask is W-wise independent on its support, so its expectation over J equals exactly

    2^(-w) [(1+rho)^t-(1-rho)^t].

Indeed E[2^v]=(1+rho)^t and Pr[v=0]=(1-rho)^t. For t<=W and rho W=o(1), the bracket is at most 4 rho t for large n by the mean-value bound, including t=0. Summing across all enabled addresses gives

    E |I(J,b)| <= 4 rho sum_(i in R) w_i
                 <= 16 rho |R| n^A
                 = O(n^(A+kappa/2)).

This is a proof using linearity of expectation, not a loop over the list. Markov shows |I|<=n^(ceil(A)+3) with probability 1-o(1). Large |J| and the enumeration cap hold jointly with probability 1-o(1).

Step 4: density and point mass. For each mask, drawing b and then a uniform free assignment gives the uniform original input, so average restricted acceptance density is >=2/3. If every good (large J and small I) restriction had density <1/2, this average would be <=1/2+o(1), contradiction. Choose a good restriction with density >=1/2 in the existence proof. Apply Theorem C with s=O(max(2,W) log n), u>=c n^(kappa/2), cap n^(ceil(A)+3). Since L,W are polylog with fixed exponent, u dominates the guess and mask costs. QED.

Example with genuinely large baseline: take a quasipolynomial indexed list of conjunctions only on the first n/2 variables, and at most n^A additional arbitrary terms on all variables. The last n/2 variables have low live incidence even though the fixed background count can require short-witness counting. The decoder can be arbitrary and need not respect approximate values, so this includes nonmonotone acceptance and sparse accepted count sets. We do not assert that all instances of this example are hard to evaluate, or that a high global count alone makes sampling difficult.

Boundary control with distinct terms: let the bottom list contain all w-subsets of [n], w=floor((log n)^2). The list has quasi-polynomial size and each variable has incidence binom(n-1,w-1) 2^(-w), superpolynomial for large n. There is no reservoir satisfying Theorem D for any fixed A. Yet C(x)=binom(|x|,w), computable in polynomial time with polylog-bit integer arithmetic, and arbitrary compact h can be evaluated exactly. A PH lexicographic search is easy on dense instances. Thus high weighted incidence is NOT a lower bound against sampling; it only blocks this particular sufficient condition. The example can be succinctly encoded by sorted w-tuples (disabled slots), each subset once. This is a needed easy-function negative control, not evidence of general hardness.

Other easy regimes: if h is one nondecreasing threshold of the positive-literal count, all ones is a satisfying assignment whenever F is nonempty; if h is nonincreasing, all zeros works. Arbitrary h cannot be assumed monotone or stable under approximation merely because the count polynomial uses positive monomials.

## 6. Tests and audit

Actual seeded JavaScript exact finite tests, seed 7301:
- 120 random positive-term restriction instances, n=4,...,9, twenty each, 30 indexed terms per instance. Compared direct counts with (1) for all free completions: 1,276 exact comparisons passed.
- 120 checks of the mask expectation formula by exhaustive subset enumeration with independent Bernoulli probability 1/4 (numerical tolerance 1e-10), all passed.
- 100 small short-count encoding instances, witness length 1,...,5, twenty each, checking distinct enabled supports, equality at the all-one point, and that all inputs with at least one switch zero have zero count. All passed.

These are finite identity and construction checks, not tests of the actual PH oracle, an asymptotic mask sampler, or a SYM+ circuit compiler. No performance benchmark or proof-assistant verification.

| Claim | Status |
|---|---|
| Correct explicit vs fixed-family uniform compilation distinction | verified from cited results, no generic descriptor compiler claimed |
| Sufficient short-seed transfer with fixed exponent independent of hidden parameters | proved using R71 |
| Exact dense distinct-term evaluation equivalent to short-witness counting | proved under precise encoding/padding |
| PH-oracle subexponential counting implication of full exact evaluation | proved; no unconditional lower bound |
| Evaluation hardness implies sampling hardness | invalid, explicit zero-switch control |
| Guess-baseline local-difference sampler | proved |
| Weighted-incidence reservoir guarantees good restrictions | proved |
| Full SYM+ sampler | OPEN |
| NP not subset uniform ACC | OPEN |
| P vs NP | OPEN |

A: correct weaker uniform goal; no general separation. B: zero-switch dense counting control, all-subset high-incidence easy control. C: count only explicitly evaluable address predicates in PH approximation; no free global count, explicit costs on guessed bits and term enumeration. D: fixed-family uniformity vs arbitrary compilation, exact evaluation vs sampling, time exponent and hidden exponent separated. E: primary source theorem/section screenshots as stated, one source screenshot failed; limited recent search, no priority certification. F: density, indexed multiplicities, variable-width cap, decoder access, field seed length, and diagonalization ordering explicit. G: qualitatively new guess-baseline reduction and weighted-incidence structural criterion, not optimization of R72 parameters.

Decision: retain the precise full SYM+ target, but stop further work on increasingly narrow low-incidence subclasses unless they give a route to the hard regime. Next investigate whether high-incidence families can be decomposed into a compact count surrogate plus a sparse residual, or whether one can obtain a short-seed sampler by exploiting count structure without recovering its exact values. In particular do not spend rounds proving generic exact-counting impossibility and label that a sampling lower bound. No exterior-border work reopened, no modifications to atlas, MASTER, registries, Claude files or independent automation. The authorized VP!=VNP assumption is not used here.

## Auditor revision (2026-12-15, second AI audit, run 260)

Scope: whole file read line by line; Sections 3 to 5 audited step by step and rederived by hand, Theorem A by reasoning; identity (1), Theorem C (literal sampler, exact output distribution), Theorem D step 3 (actual polynomial mask over F_8, exact) and Proposition B with tests (audits/scripts/audit_uniform_sym_local_differences_pass1.py). NOT audited: the cited results of Santhanam, Williams, Allender and Gore (a fetch of Santhanam's paper was refused in this run), the author's tests of Section 6 (program not in the repository). Verdict: second AI audit: no gap found; Proposition B and Theorems C, D are self-contained; Theorem A is conditional on round 71 Theorem A (audited in the same run, no gap found) and on the cited uniform SYM+ compilation. No statement was changed; remarks (details in audits/AUDIT_UNIFORM_SYM_SAMPLING_LOCAL_DIFFERENCES_AND_COUNTING_BARRIER_CHATGPT.md):

1. Theorem A: H_t has density above 3/4 for every n >= 3, not only for large n; the constant of the machine B depends on t and is absorbed because t exceeds q times the overhead exponent strictly.
2. Theorem C: hypothesis 1 is only nonemptiness of the fiber; the density promise is used in Theorem D step 4, not in Theorem C.
3. Theorem D step 3: the bound (1+rho)^t - (1-rho)^t <= 4 rho t holds as soon as rho t <= ln 2; t-wise independence for t <= W is necessary for the exact formula (a mask of degree W - 2 gives a different expectation).
4. Large-baseline example: the hypothesis holds for every kappa < 1, not literally for kappa = 1.
5. Theorem D is asymptotic only: with all constants 1 its conditions first hold at log_2 n = 35 (kappa = 1, a = 2) and log_2 n = 119 (kappa = 1/2, a = 3, k = 5).
6. Section 6, row "Sufficient short-seed transfer": conditional on round 71 Theorem A and on the cited compilation in this audit.
