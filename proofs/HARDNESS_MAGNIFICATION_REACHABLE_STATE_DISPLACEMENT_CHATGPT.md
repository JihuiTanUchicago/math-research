# Round 46: Hardness displacement on reachable states and an AC0 sketch obstruction

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: proved a strategy-independent complete-invariant lemma, a circularity equivalence for succinct semantic lifting, a cheap reachable-state solver for the entire round-45 SAT test family, and an obstruction to nonadaptive short AC0 sketches for approximate MCSP. No separation or super-threshold ordinary lower bound. Read the round-45 main-branch proof (commit ff33c7b39462755a6cc687de20d06f11f2bd5965) and rechecked MMW Section 2.1 / Theorem 1.1. Only this new file is added. No Claude files, shared registries or automation changed.

## 1. Model and strategic goal

N=2^n, fixed standard complete bounded-fanin basis with constants, s=n^c for a fixed integer c>=1. A deterministic bottom-up merge strategy A has a fixed tree of contiguous dyadic intervals. A successful state at node v includes a circuit of size <=s agreeing with the input on I_v; a failure state means no such circuit exists. The computation at v depends only on bits within I_v and fixed node/length advice. No canonicality or minimization is required. Output codes have fixed polynomial length (pad them if necessary). The main target is NP not subset P/poly or P != NP. The nonexistence of a valid strategy with poly(s)-size local transitions on its own reachable inputs would imply NP not subset P/poly by MMW and PH subset P/poly under NP subset P/poly. Its equivalence to that separation is not proved.

Round 45's full-domain FEAS is equivalent to UNSAT under nonuniform polynomial reductions. It does not imply a lower bound for actual states. We now completely refute the particular candidate from that round.

## 2. Complete invariant of a fixed deterministic strategy

Write R_(A,v)(C) for the state produced on the truth table of C restricted to I_v, provided |C|<=s. More generally define R_(A,v)(f) on any extendible partial table. Then for any two extendible partial tables,

    R_(A,v)(f) = R_(A,v)(g) iff f|I_v = g|I_v.                (1)

Proof: equal raw input bits yield equal states by deterministic bottom-up computation, even with arbitrary fixed advice or arbitrary deterministic choices of witnesses. Conversely an identical successful state includes an identical circuit D agreeing with both tables on I_v. Thus they coincide. This is a complete invariant for semantic equality on a fixed interval, not necessarily a canonical full-domain circuit. The classical theory of complete invariants and canonical forms is discussed in Fortnow--Grochow (arXiv:0907.4775); equation (1) is a direct application of that idea, not a new general theory.

Define the succinct semantic lift L_(A,v)(C)=R_(A,v)(C) for size-s circuits described succinctly, rather than as explicit truth tables. Choose a node family I_v with n-O(log n) free address bits (e.g. the first child of the balanced MMW root of arity poly(s)). Given a formula phi of encoding length m, take n=K(m+1) for fixed sufficiently large K, pad unused free variables, and ensure |C_phi|<=s. A nonuniform poly-size lift for this node family implies

    phi is unsatisfiable iff L_(A,v)(C_phi)=L_(A,v)(0).

This yields UNSAT in P/poly, then NP subset P/poly. It even suffices to compute the state for C_phi and hardwire the zero state. It is independent of whether the strategy's own transitions are fast. The reverse implication holds existentially over strategies: under NP subset P/poly use the canonical minimum representative on each interval; every output bit of the representative is in PH by the round-45 argument, and PH subset P/poly. The canonical strategy realizes exactly these representatives by induction because the agreement constraint is extensional. Therefore

    (exists a deterministic valid strategy with poly-size succinct semantic lifting)
        iff NP subset P/poly.                              (2)

The same argument for a lift with success probability >=2/3 works in the nonuniform case: compare with the hardwired correct zero state, amplify independent attempts to error <2^(-m-1), and fix the random bits simultaneously over all length-m formula encodings. A lift that returns any list containing the actual state and consisting ONLY of codes semantically correct on the interval also suffices, by testing membership of the zero state (if randomized with bounded error, amplify as above). A list allowed to contain false semantic candidates is not covered.

Boundary: (2) is not a statement that a cheap reachable transition implies a cheap lift. Evaluating a tree of N raw leaves can be exponentially expensive in the succinct description. An arbitrary valid strategy can be computationally expensive even if NP subset P/poly; the reverse implication is only existential. A short interval with O(log n) free bits does not encode arbitrary SAT instances by this argument. A strategy with global dependence on outside bits is not the model under consideration.

## 3. The round-45 hard family is cheap on EVERY fixed strategy's actual states

Let H be the round-45 hard advice function on k=O(log s) selector variables with CC(H)>s. At the root refine its q=2^k dyadic blocks to match the fixed MMW arity d>=q, using identical restrictions on subblocks as appropriate. For every size-<=s Boolean formula circuit phi on the remaining address variables, define F_phi(h,x,z)=H(h) AND phi(x). The previous proof showed

    CC(F_phi)<=s iff phi is unsatisfiable.                 (3)

Fix ANY valid deterministic bottom-up strategy A and choose one root child I_i in an H=1 block. The refinement only fixes extra selector/padding bits; arrange the formula variables among the remaining free bits. All root children have valid size-s representations regardless of satisfiability, because their tables equal phi or zero. Let z_i=R_(A,i)(0), a fixed advice string at length n.

By (1), on this entire promised family of actual child-state tuples, the correct root feasibility bit is simply

    FEAS_reached = [state_i == z_i].                       (4)

Equation (4) is an ordinary O(b)-gate circuit for b-bit state descriptions, with b=O(s log(s+n)) for the original circuit encoding. It uses only one child. It holds for arbitrary deterministic choices of representatives, even uncomputable ones, since advice can contain one actual zero state. Thus the family that established full-domain coNP-hardness in round 45 is easy on each fixed strategy's own reached states. This is stronger than merely observing a missing reduction. Hardness is displaced to computing the state from phi, which is circular by (2).

Generalization: at a fixed merge node, the successful tuple of child states is injective as a function of the table on their union, by (1) on every child. On a promised test family consisting of at most K distinct YES tables and any number of NO tables with successful child states, a disjunction of equality tests against the K known YES state tuples decides feasibility in O(K B) ordinary gates, where B is their total encoded length. If failures are permitted, reject any failed child first (O(number of children)); no YES instance has failed children. Thus any poly(s)-YES-family at the local polynomial-width merge scale has a poly(s)-size nonuniform decision circuit, regardless of the strategy. This is not a full MCSP upper bound and does not apply to search outputs without also hardwiring the corresponding witnesses (which is possible on this finite family with polynomial output length).

P controls and counterexamples: comparing explicit tables for equality is easy in P, and obtaining a canonical semantic representation from succinct input is coNP-hard even for zero-vs-singleton functions. A simple strategy's states may reveal unsatisfiability via one equality test; no lower bound follows from the complexity of producing that state. If the hard family has exponentially many distinct successful tables, the O(K B) bound need not be useful.

## 4. A black-box barrier, independent of any complexity assumption

On a child interval with r free address bits and s>=O(r), consider the zero function and every singleton indicator delta_a (each has O(r) circuit size; choose n with sufficient constant slack if c=1). The only access to the succinct function is through value queries. Any deterministic exact state-lifting algorithm must query all 2^r positions on zero: an unqueried a makes the transcript identical for delta_a, contradicting (1). Randomized state lifting with correctness >=2/3 on every input needs Omega(2^r) queries on worst-case paths (also in expectation on zero). Couple runs on zero and a uniformly random delta_a using the same coins. The output can differ only if the zero run queries a; this probability equals the expected number of distinct queries on zero divided by 2^r. Correctness on both requires output distributions to differ in total variation by >=1/3, since their correct states are distinct. Hence the bound. The same argument applies to raw-input membership-query reductions deciding (3) by querying F_phi: every query hits at most one possible assignment a; H=0 locations reveal nothing. It does not apply to syntax-aware reductions given phi's actual formula encoding. A solver given the true reached-state code trivially avoids the black-box bound by (4). This explicit separation of models is essential.

## 5. Audit of the proposed alternative uniform magnification route

Atserias--Muller, Simple general magnification of circuit lower bounds, arXiv:2503.24061v2 (June 2025), Theorems 11 and 27: for sigma(n)<=2^o(n), a P-uniform circuit lower bound above N^(1+epsilon+o(1)) for N^(-epsilon)-MCSP[sigma] implies P != NP^ParityP. The sketch uses sparse parity distinguishers, and its compressed consistency kernel is in NP^ParityP. P=NP is not known to imply ParityP=P. The conclusion alone fails Rule A.

More importantly, MMW Theorem 1.1 and Lemma 3.1 explicitly give a uniform local-oracle circuit family for exact MCSP. For time-constructible s=n^c (or s=ceil(2^sqrt(n)) using an integer-rounded equivalent threshold, e.g. 2^ceil(sqrt(n))), construct the balanced merge tree in N poly(s) time; each node makes a fixed PH computation on poly(s) bits. Under P=NP replace each by the circuit obtained from a fixed polynomial-time algorithm for that computation. Standard uniform simulation gives size poly(s), and its circuit description can be generated in poly(s) time. Writing gate indices adds poly(log N) factors. The resulting ordinary bounded-fanin circuit family has size N poly(s) and can be generated in N poly(s) time from unary N. The exact solver also solves the Hamming-gap promise. Thus at these thresholds, even the stronger P=NP conditional uniform size bound follows already from MMW; one cannot claim a new P-vs-NP route simply by removing the parity oracle from the 2025 construction. Likewise an oracle-robust lower bound for uniform circuits is blocked by MMW's explicit oracle family. The new construction below diagnoses only a particular alternative compression architecture.

## 6. Obstruction to short nonadaptive AC0 sketches for Hamming-gap MCSP

This section uses a different threshold s=2^ceil(sqrt(n)). Fix constants 0<epsilon<1, d>=2, and K>=1. Put N=2^n, delta=N^(-epsilon), and E_s={truth tables with circuit size <=s}. Consider a randomized seed selecting b nonadaptive Boolean features f_1,...,f_b of the N raw bits, each an AC0 circuit of depth <=d and size <=N^K, followed by an arbitrary seed-dependent decoder of the b bits. No restriction on the decoder, oracle complexity, shared preprocessing, or seed distribution is made. Each feature must itself be in the stated AC0 model; adaptive queries or nested arbitrary oracles before feature outputs are not allowed.

Theorem. If this scheme accepts every member of E_s with probability >=2/3 and rejects every table of distance >=delta N from E_s with probability >=2/3, then

    b = Omega_(d,K,epsilon)( N^epsilon / (log N)^(d-1) ).   (5)

In particular b=N^o(1) is impossible. The statement permits arbitrary two-sided error <=1/3, and extends to quasipolynomial-size feature circuits by replacing (log N)^(d-1) with the corresponding power of log(size).

Proof. We use Boppana's average-sensitivity theorem (IPL 1997): total uniform influence I(f)<=O_d((log(max(2,size)))^(d-1)) for depth-d AC0. We also use Braverman's limited-independence theorem (JACM 2010): a k-wise uniform distribution with k=(log(M/eta))^O_d(1) fools depth-d size-M AC0 to additive error eta. The latter applied to depth d+O(1), size O(N^K) and eta=N^-3 gives k=poly(n). These are established results, not new theorems of this note.

Let X be the truth table of a random degree-<k polynomial over F_(2^n), followed by a fixed nonzero linear bit functional. At any k distinct addresses the polynomial values are independent uniform field elements by Vandermonde invertibility. Thus X is k-wise independent. Every realized X has circuit complexity poly(n,k): hardwire coefficients, use Horner field arithmetic and the bit functional. For sufficiently large n this is <s. Hence X is supported on E_s.

Let r=ceil(delta N), t=2r, and independently choose a uniform t-subset J of [N]. Let Y=X xor 1_J. For every fixed x, the conditional Y is uniform over a shell of size binom(N,t). Counting bounds give |E_s|<=2^O(s log(s+n))=2^(N^o(1)). The number of y within distance r of any given easy table is at most V(N,r)=sum_(j<=r) binom(N,j). Using V(N,r)<= (r+1)(eN/r)^r and binom(N,2r)>=(N/(2r))^(2r),

    log_2(V(N,r)/binom(N,2r))
       <= -r log_2(N/r)+O(r+log N).

Since r=Theta(N^(1-epsilon)), a union bound over E_s proves

    Pr[Y is NOT a Hamming-gap NO] <=
      2^(-Omega(r log(N/r))) = o(1).                       (6)

The bound even uses distance <=r, so rounding of the gap promise is harmless.

For a fixed feature f and fixed J, the disagreement predicate f(x) xor f(x xor 1_J) has depth d+O(1) and size O(N^K); complementing input literals does not increase depth materially. Limited independence therefore gives

    Pr_X[f(X)!=f(X xor 1_J)]
      <= Pr_U[f(U)!=f(U xor 1_J)] + N^-3,

where U is uniform. Order the t selected coordinates randomly and flip them in sequence. Conditional on that ordered list, the intermediate U remains uniform, so the union bound over flips yields sum of the influences of those coordinates. Averaging the list gives (t/N) I(f). Consequently

    Pr[f(X)!=f(Y)] <= O(delta (log N)^(d-1))+N^-3.         (7)

This is uniform over every permissible feature and seed. Couple the same random seed on X and Y. By a union bound, their b-bit sketches differ with probability at most b times the RHS of (7). When the sketches coincide, any decoder (even unbounded, or with additional random coins coupled) gives the same output. Yet X is always YES and Y is NO with probability 1-o(1), so their acceptance probabilities differ by at least 1/3-o(1). Therefore b[O(delta(log N)^(d-1))+N^-3]>=1/3-o(1), proving (5). QED.

Boundary checks: a parity of Theta(1/delta) randomly chosen raw positions has constant disagreement probability for distance delta N; parity is not polynomial-size AC0. Ordinary coordinate sampling with Theta(delta^-1 log|E_s|) positions gives an unbounded-decoder sketch, so (5) is not an impossibility of arbitrary compression. At epsilon=1 the shell argument fails because the noise has constant weight and may preserve easiness; no endpoint claim. If s is too small to contain the k-wise independent tables, the proof also does not apply. Uniformity of the feature circuit descriptions is unnecessary. A single arbitrary oracle gate reading a whole long input block can violate (7); the theorem does not lower-bound ordinary general circuits. It applies even when the decoder is a local oracle and therefore fails Rule C as a magnification lower-bound method. Its role is solely to eliminate the natural strategy of replacing parity by nonadaptive short AC0 features whose succinct evaluation might be PH-verifiable. Such features include AND/OR tests with arbitrary fixed sets of positions. No equivalence between general PH-verifiable features and AC0 is asserted.

## 7. Decision and audit

Close the specific semantic reachability transfer and the round-45 hard-advice test family. A succinct lift for some strategy is equivalent to the intended separation; the hard family is cheap on every fixed strategy's reached states; a black-box transfer must read exponentially many succinct function values. The existence/nonexistence of an efficient strategy on its own states is still open and is NOT established equivalent to the separation. Do not declare the entire mathematical target impossible.

Do not pursue parity-removal or AC0-sketch parameter refinements as main work. The 2025 uniform theorem's conclusion is too weak, and MMW already supplies a stronger conditional uniform bound for the thresholds audited here. The AC0 result is a tool-only obstruction.

Next direction: uniform time-hierarchy transfer to a fixed MMW search problem, allowing a fixed PH oracle in the *represented circuits* if it helps. For time-constructible s=n^c, P=NP implies N polylog N ordinary deterministic time (using MMW's streaming construction and ordinary RAM simulation), and N polylog N time to generate near-linear ordinary circuits. The goal is a genuinely near-linear-time reduction from an explicitly chosen hierarchy-hard P language to exact MCSP or search-MCSP^A for one fixed A in PH, or a direct diagonalization against these resource-bounded solvers. Such a reduction must have time and output-size bounds that preserve the time hierarchy, not a general polynomial reduction which could decide the source itself. For any constant alpha>0 a source in DTIME[M^k] outside DTIME[M^(1+alpha)] (on a compatible model) and reduction taking M^(1+o(1)) time and producing total query length M^(1+o(1)) would suffice if the oracle target under P=NP is solvable within those lengths times polylog factors. No such reduction is proved here. First inspect how sparsity and succinctness constrain these reductions, including tally hierarchy controls; do not confuse a P-language fixed-polynomial lower bound with P!=NP absent the precise transfer. The approach is a new bounded test, not a claim of a breakthrough.

Rule A: the main strategy-exclusion goal and precisely specified uniform hierarchy transfer imply separations, but the new obstruction lemmas alone do not. Rule B: equality and singleton tables are explicit P controls; a source in P requires a resource-preserving reduction before a P-vs-NP implication. Rule C: uniform local oracles already have the MMW upper bound; the AC0-sketch result tolerates arbitrary terminal decoders and is not the required lower bound. Rule D: semantic lifting and the previous full-domain costs are circular. Rule E: arXiv/ECCC searches performed; no exhaustive priority check. Rule F: boundary cases above. Rule G: no parameter refinement pursued as a main objective.

| Problem | Status |
|---|---|
| Complete invariant / succinct semantic lift | proved; existential equivalence is circular |
| Round-45 SAT family on actual states | proved cheap for every fixed deterministic bottom-up strategy |
| Black-box lifting | proved exponential query barrier |
| AC0 features for approximate MCSP | proved sketch-width barrier, not a general lower bound |
| Existence of efficient self-consistent merge strategy | open; equivalence not known |
| Near-linear uniform hierarchy transfer | open |
| NP not subset P/poly / P vs NP | open |

References: MMW, https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf, Theorems 1.1--1.3, Section 2.1, Lemma 3.1 (uniformity and merge verified in retrieved original text and PDF screenshot); Fortnow--Grochow, https://arxiv.org/abs/0907.4775 ; Atserias--Muller, https://arxiv.org/html/2503.24061v2, Theorems 11, 25, 27; Braverman, https://eccc.weizmann.ac.il/report/2009/011/ ; Boppana, https://doi.org/10.1016/S0020-0190(97)00131-2 ; related MCSP pseudorandomness work https://eccc.weizmann.ac.il/report/2019/018/ and CHOPRS https://eccc.weizmann.ac.il/report/2019/168/. Search of 2025--2026 work included ECCC TR26-114 on formula isomorphism, CCC 2026 monotone learning hardness, and the 2025 magnification paper. No exhaustive priority claim for the particular reachable-state or AC0-sketch applications. The classical complete-invariant, counting, sensitivity and limited-independence ingredients are not new. No formal proof assistant or numerical experiment was used, and this note does not independently audit earlier 2026 preprints.

## Auditor revision (2026-12-15, second AI audit, run 254)

Scope: whole file read line by line; Sections 2, 3, 4 and 6 audited step by step with tests (audits/scripts/audit_reachable_state_displacement_pass1.py; details in audits/AUDIT_HARDNESS_MAGNIFICATION_REACHABLE_STATE_DISPLACEMENT_CHATGPT.md). Not audited: Section 5 (quotations of Atserias-Muller and MMW not checked; no proof step uses it), Section 7. Imported and not read: Boppana's and Braverman's theorems (Section 6).

Verdict: second AI audit: no gap found; Section 6 conditional on the two imported theorems. No GAP, no ERROR, six MINOR. No statement of the original text was changed.

1. MINOR, Section 2, (1): "extendible" means that the restriction to I_v has a circuit of size <= s. With the failure state the equivalence fails (all restrictions without a small circuit share it).
2. MINOR, Section 2, (2), reverse direction: the strategy is "lexicographically first circuit of size <= s agreeing with the table on I_v"; it is a function of the child states, each bit of the state of a succinct C is in P^(Sigma_2), and NP in P/poly gives PH in P/poly.
3. MINOR, Section 4: explicit constant: E[number of distinct queries on zero] >= 2^r / 3.
4. MINOR, Section 4, queries to F_phi: the exponent is the number of formula variables x, not the address length.
5. MINOR, Section 6, (7): the probability is over X and J; limited independence is applied for each fixed J, the influence bound E_J Pr_U[f(U) != f(U xor 1_J)] <= (t/N) I(f) is an average over J (exact for every f, equality for a dictator); t/N <= 2 delta + 2/N.
6. MINOR, Section 6: (5) is asymptotic in n for fixed d, K, epsilon (X must lie in E_s, and N^-3 must be small against delta).
