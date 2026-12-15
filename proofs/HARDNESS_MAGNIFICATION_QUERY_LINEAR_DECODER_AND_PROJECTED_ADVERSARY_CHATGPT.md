# Round 55: Linear decoding cannot beat quadratic sampling; nonlinear decoding is essential

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: proved a quadratic query lower bound for arbitrary real linear threshold decoders with arbitrary nonadaptive addresses and advice; an unconditional uniform nonlinear subquadratic-query algorithm for the entire explicit counterexample family; an adaptive deterministic query lower bound for arbitrary decoders matching the previous conditional upper bound up to logarithmic factors; and a derandomization diagnostic. No refuter against all polynomial-time subquadratic-query algorithms, no complexity separation. Read round 54 from main (blob f7bc5716986ec5e0b6b2fcb6f2335eacfaf85ba5). Only this new CHATGPT file is added; no CLAUDE files, README, registries or automation changed.

## 1. Model and sources

As in round 54, n address bits, N=2^n, fixed integer k>=1, s=n^k, epsilon=n^-(k+2). Promise-Majority asks whether mean(f)>=1/2+epsilon or mean(f)<=1/2-epsilon on Boolean truth tables of circuit size <=s. All constants and sufficiently-large-n conditions may depend on the fixed k. Use a standard complete binary basis, e.g. AND, OR and NOT (even charging NOT). Denote the signed table by h=2f-1. Uniformity is irrelevant in the lower bounds below.

Carmosino--Dang--Jackman, Constructive Separations from Gate Elimination, arXiv:2604.23958v1, https://arxiv.org/html/2604.23958v1, Theorems 3, 5, 7, 8 and Section 1.3 inspected in primary HTML. They give efficient refuters for MUX, affine disperser lower-bound arguments and XOR, including checking optimal XOR circuits. These are refuters against circuits of specified small gate count; they do not guarantee an error with small address circuit complexity for a decoder acting on a polynomial number of queried bits. The following proof uses Fourier/Parseval, not gate elimination. No claim to have extended their method to unrestricted superlinear gate budgets.

Naor--Schulman--Srinivasan, Splitters and near-optimal derandomization, FOCS 1995, https://www.wisdom.weizmann.ac.il/~naor/PAPERS/splitters.pdf, Theorem 6, Section 5.2, PDF page 6 (0-indexed) screenshot checked: construct (n,l)-universal sets of size 2^l l^O(log l) log n, listable in time polynomial in output length. This is the imported theorem in Section 3. Standard small-bias work (Naor--Naor, https://doi.org/10.1137/0222053) is relevant precedent for the Fourier support bound, though no specialized small-bias theorem is needed here. CAPP / PromiseBPP completeness is standard; related deterministic black-box sampler vs hitting-set results: Cheng--Hoza, CCC 2020 / ToC 2022, https://doi.org/10.4230/LIPIcs.CCC.2020.10 and https://eccc.weizmann.ac.il/report/2020/016/. See also Promise Problems Meet Pseudodeterminism, https://arxiv.org/abs/2103.08589, for distinctions between deterministic and pseudodeterministic acceptance probability estimation. Search included 2025--26 small-bias/universal-set and hitting-set work; no exhaustive priority check. The 2026 gate-elimination paper was read as HTML, not a PDF.

## 2. Unconditional quadratic lower bound for signed linear threshold decoders

Theorem A. For all sufficiently large n, any deterministic nonadaptive query algorithm of the form

    output YES iff sum_(i=1)^q w_i (2 f(a_i)-1) >= theta

with arbitrary real w_i, theta, arbitrary addresses a_i (including repetitions), and q < (1/256) epsilon^-2, fails on a promised f of DeMorgan size <=n (therefore <=s). No bounds on computing the weights or addresses are assumed. Reversing strict/non-strict threshold tie conventions does not affect the proof. Indeed the witness family consists of a nonconstant affine parity on at most floor(n/10) variables with a coordinate subcube of density between 2epsilon and 4epsilon overwritten by a constant, the parity remaining balanced on that subcube.

Proof. Project every address to its first d=floor(n/10) bits, and aggregate weights at identical projected addresses, obtaining a signed function W on F_2^d of support <=q. We will construct a function depending only on these d bits, so this aggregation exactly preserves every score. If W=0, the decoder cannot distinguish the constant all-zero/all-one tables. Otherwise write

    H(u)=sum_a W(a) (-1)^(u dot a).

Unnormalized Parseval gives sum_u H(u)^2=2^d ||W||_2^2. Also H(0)^2 <= q ||W||_2^2 by Cauchy--Schwarz. Since q is polynomial in n and hence <=2^(d-1) eventually, some nonzero u satisfies

    |H(u)| >= sqrt((2^d-q)/(2^d-1)) ||W||_2
             >= ||W||_1 / sqrt(2q).

Choose the sign of the parity h0(a)=+/-(-1)^(u dot a) so its score is negative with that magnitude. It has uniform mean zero. Pick one coordinate j where u_j=1. Let l=floor(log_2(1/(2epsilon))) and delta=2^-l, so 2epsilon<=delta<4epsilon. Choose any l coordinates excluding j (l=O(log n)<d). Their 2^l assignment cells partition the address cube. Some cell U has absolute weight mass sum_(a in U)|W(a)|<=delta||W||_1. Because j is free on U, h0 is balanced on U. Form h_plus by setting h0 to +1 on U and leaving it unchanged elsewhere. Its mean is exactly delta, so the Boolean table f_plus=(1+h_plus)/2 has mean 1/2+delta/2>=1/2+epsilon. The score changes by at most 2delta||W||_1<8epsilon||W||_1. With q<epsilon^-2/256, 1/sqrt(2q)>8epsilon. Thus score(h_plus)<0.

Its complement h_minus=-h_plus is a promised NO, with score strictly positive. No single threshold can label both correctly. Each Boolean table is an affine parity (at most 4(d-1)+1 gates by a direct DeMorgan implementation), followed by a subcube test (<=2l gates) and a constant overwrite (O(1) gates). For all large n their total size is <=n, also for the complement. QED.

This is an exact deterministic lower bound against *signed* weights and advice, not just empirical averages, and does not require an epsilon-biased-set lower bound stronger than Parseval. The complement construction handles arbitrary thresholds. For q=0 the constants already refute the decoder. The argument permits any nonadaptive list, but not adaptive queries or arbitrary nonlinear decoding, nor does it establish a randomized lower bound: witnesses may depend on the entire deterministic list and weights. Ordinary random sampling with O(epsilon^-2) queries succeeds with bounded error on all tables, but this is not a matching deterministic upper bound. Do not claim deterministic Theta(epsilon^-2) complexity.

## 3. The same witness family admits an unconditional uniform nonlinear algorithm

Theorem B. Suppose f is an unknown nonconstant affine parity p on n bits, overwritten by one constant c on a coordinate subcube U defined by l fixed coordinates, l=floor(log_2(1/(2epsilon))), with at least one essential parity coordinate outside U's fixed coordinates. There is a deterministic uniform nonadaptive algorithm that finds the correct Promise-Majority label with

    O(n^2 + n*2^l*l^O(log l)*log n)
      = O(n^2 + epsilon^-1 n^(1+o(1)))

queries and polynomial(n,1/epsilon) total time. It works for either sign c and includes every hard witness in Theorem A other than the degenerate zero-score constants, which are handled below. The query bound is o(epsilon^-2) for the fixed parameters.

Proof. For large n, l>=6. Construct an explicitly pairwise-independent list of binary centers: take r=ceil(log_2(n+1)), choose distinct nonzero vectors v_i in F_2^r for i=1..n, and enumerate all 2^r seeds z with center bits z dot v_i. Each pair of coordinates is uniform and independent. Query f at every center and every Hamming-distance-one neighbor, all chosen before input access.

For a center a, the values at a and its n single-coordinate flips uniquely specify an affine polynomial p_a over F_2 matching these n+1 values. If a differs from U's fixed pattern in at least two coordinates, its entire queried star lies outside U, and p_a=p. For a uniformly selected list center, the number X of mismatches on U's l coordinates has E[X]=l/2 and Var[X]=l/4 by pairwise independence. Chebyshev gives Pr[X<=1]<=l/(l-2)^2<1/2 for l>=6. Hence strictly more than half of the recovered affine polynomials equal p. Recover p by taking the majority identical coefficient vector (or coordinatewise majority, which also works under this strict-majority guarantee). The number of first-stage queries is O(n^2).

Before accessing f, also construct an (n,l)-universal set using NSS Theorem 6 and query every point and each of its n single-bit flips. By universality at least one center a satisfies U's fixed pattern. If p(a)!=c, a is a mismatch f(a)!=p(a). If p(a)=c, flipping a free essential parity coordinate gives a point still in U with p unequal to c, hence a mismatch. Every mismatch anywhere has f value equal to c, by definition. After recovering p, find any stored mismatch and return YES iff its f value is 1. Since p is balanced on U, mean(f)=1/2+(2c-1)delta/2 and this label is correct.

If also allowing the constant zero and one functions, the same majority-of-stars computation recovers their constant affine formula, and the algorithm returns that constant label. A promised nonconstant parity-overwrite never takes this branch. All query addresses for both stages were computed before any answers. NSS yields 2^l l^O(log l) log n points, and for l=O(log n), l^O(log l) log n=n^o(1); enumeration including their n-bit descriptions is polynomial. For finitely many small n with l<6 or invalid subcube dimensions, exhaustive queries can be hardwired, without affecting polynomial time or the asymptotic query bound. QED.

This is the negative control for Theorem A: even the exact hard witness family has an unconditional polynomial-time nonlinear decoder beating the quadratic barrier. Lower-bounding the linear decoder is not enough for the round-54 target. The result is not a learner for arbitrary circuits, and no claim is made that every function obtained by modifying a parity on an arbitrary small set has this algorithm. The coordinate-subcube and free-essential-variable conditions matter.

## 4. Arbitrary-decoder lower bound via projected exceptions, including adaptivity

Theorem C. For fixed k as above, every deterministic adaptive or nonadaptive algorithm correct on all promised size-s tables needs at least

    Omega_k(s/(epsilon log n))

raw queries in the worst case. The decoder, address generation, runtime and nonuniformity are unrestricted. The lower bound holds at every sufficiently large n. In particular it applies to the ordinary deterministic model of round 54; it does not imply a quadratic-in-1/epsilon query lower bound.

Proof. Let l0=floor(log_2(1/(8epsilon))), delta0=2^-l0, so 8epsilon<=delta0<16epsilon. The first l0 address coordinates partition the cube into K=1/delta0 cells. Fix V as the all-zero cell. Let baseline g(x) equal the (l0+1)-st coordinate except on V, where it is zero. Its mean is 1/2-delta0/2<=1/2-epsilon, and its gate count is O(log n), so it is a promised NO. Execute the deterministic algorithm on g, recording q queried addresses including duplicates. If it already errs, done. Suppose q<=c_k s/(epsilon log n), for a sufficiently small constant c_k to be chosen.

Choose two cells distinct from V with smallest total number of queries. Their union U has density 2delta0. By averaging the number of queries in U is at most 2q/(K-1)<=4q delta0 (K>=2, and sufficiently large n gives K>=3). Set

    d=max(l0+1, ceil(log_2(16(q+1)))).

Since q is polynomial in n, d=O_k(log n) and d<=n for sufficiently large n. Project all addresses to the first d bits. Let E be the set of projected query addresses whose original query lies in U. Then |E|<=4q delta0, and the predicate E(x_prefix) defines the union of |E| full fibers of the projection. Modify g by

    g_plus(x)= g(x) OR (1_U(x) AND NOT 1_E(x_prefix)).

All recorded queries see exactly the same bit as under g. Because the algorithm is deterministic, even adaptive queries follow the identical transcript and output. Without the exceptions E, overwriting U by 1 raises the mean by delta0 (the baseline is balanced on U). Exceptions lose at most |E|2^-d <=delta0/4. Thus mean(g_plus)>=1/2-delta0/2+delta0-delta0/4=1/2+delta0/4>=1/2+epsilon.

The circuit for the exception predicate is an OR of equality tests on d-bit projected patterns, cost O((|E|+1)d). The other gates cost O(l0). Hence g_plus has size at most C_k(q epsilon+1) log n for a constant C_k. By taking c_k small enough and n large, this is <=s. The baseline g also satisfies the cap. The two tables are both promised and have opposite labels, yet their transcripts are identical. Contradiction. QED.

The improvement over hardwiring full addresses is that only O(log n) projected address bits are needed to encode exceptions; ignoring the other coordinates is deliberate and the total affected density is controlled. No promise about the algorithm on balanced/unpromised inputs is needed because the simulated baseline is a promised NO.

Compare the unconditional nonuniform query set + free decoder upper bound of round 54, O(s log(s+n)/epsilon), and the same uniform polynomial-time upper bound conditional on P=NP. Theorem C matches the information-theoretic scale up to O_k(log^2 n) factors. With epsilon=n^-(k+2), both are o(epsilon^-2); thus the actual information-theoretic query difficulty is polynomially smaller than the linear-decoder lower bound. Do not optimize the remaining logarithmic gap as a P-vs-NP main route. Because a free decoder already attains the upper bound, no information-only argument can prove the round-54 target. Randomized algorithms are not covered by this adversary; query histories depend on the chosen random tape.

## 5. Derandomization and the limits of the gate-elimination transfer

Theorem D. If for even one fixed k>=1 there exists a uniform deterministic polynomial-time raw-query solver for the fixed-cap Promise-Majority promise of round 54, with ANY polynomial query bound (not necessarily subquadratic), then PromiseBPP=PromiseP. Moreover it gives an explicit polynomial-time constructible hitting set for all sufficiently dense arbitrary Boolean circuits.

Proof. Given a Boolean circuit C of ordinary description length m and r<=m input variables (use an explicit input-wire convention), choose n=poly(m) large enough that C has at most n^k gates and n>=r. Pad by ignoring n-r address bits. Evaluate C on every queried padded address to simulate the raw-query solver. Its time remains polynomial in m. If C has acceptance probability <=1/3 or >=2/3, the padded table satisfies the Promise-Majority gap for all sufficiently large n. Thus we solve the standard constant-gap Circuit Acceptance Probability Problem in deterministic polynomial time. More directly, for any PromiseBPP verifier R(x,w) with polynomial random bits and runtime, compile its computation for fixed x into a polynomial-size circuit on w and apply this algorithm (using standard circuit simulation); the promise success thresholds ensure correctness. Finite exceptions can be handled by brute force. Hence PromiseBPP subset PromiseP, with reverse inclusion trivial.

For the hitting set, simulate the same algorithm on the all-zero table of the chosen address length, recording its queries and projecting to the first r bits. It must output NO. Every C of size within the padded cap and acceptance probability >=2/3 must accept one recorded projected address, since otherwise the algorithm would follow the same deterministic transcript and incorrectly output NO. The list depends only on the size/arity bounds, not C, and is generated in polynomial time. This works for adaptive solvers as well because the zero transcript is fixed. To hit circuits of acceptance probability >=1/2, apply the construction to the OR of two copies on independent inputs, whose acceptance probability is >=3/4, and output both r-bit components of each recorded query. At least one component hits C. Polynomially smaller density can similarly be amplified by OR of polynomially many independent copies. All padding is polynomial for inverse-polynomial density. QED.

This is a necessary condition, not an equivalence with efficient subquadratic-query algorithms and not a proof of any derandomization result. It is well known that polynomial-time hitting sets imply two-sided black-box derandomization in the ordinary polynomial-time setting (see Cheng--Hoza, Proposition 1.6 discussion). Such generic reductions, or a usual PRG guarantee, do not automatically give the stringent o(epsilon^-2) query budget here. Theorem A explicitly rules out weighted sample-mean decoding in that budget even for a simple linear-size promise. It does not rule out a PRG using more queries, or arbitrary nonlinear decoding. Similarly, a known refuter for optimal-size XOR circuits is not a refuter for a polynomial-time nonlinear algorithm whose query positions and decoder can have polynomial degree in n independent of the input's n^k circuit cap. Gate elimination on the decoder would still need to preserve realizability of every constructed answer pattern by a size-s truth-table circuit; no such preservation theorem was obtained.

Additional quantifier diagnostic: if the desired lower bound is proved by showing that NO polynomial-time uniform hitting set exists for dense circuits, it would be a failure of a standard form of polynomial-time black-box derandomization; this is a substantially different goal from proving P!=NP, and strong known hardness-to-randomness hypotheses can imply the existence of such hitting sets. We do not claim that the actual subquadratic-query target contradicts those hypotheses. It is the extra query-efficient nonlinear decoding condition that has not been analyzed by these generic reductions.

## 6. Audit and decision

| Claim | Status |
|---|---|
| Arbitrary signed linear threshold decoder requires Omega(epsilon^-2) queries | proved |
| Same witness family with nonlinear decoder | solved unconditionally in o(epsilon^-2) queries |
| Arbitrary deterministic adaptive decoder information-only query lower bound | proved Omega_k(s/(epsilon log n)) |
| Information-only upper bound | round 54, O(s log(s+n)/epsilon) with free decoder |
| Uniform polynomial-query solver implies PromiseBPP=PromiseP and explicit dense hitting sets | proved |
| Gate-elimination refuters transferred to arbitrary succinct-query decoding | not obtained |
| Full fixed-cap uniform subquadratic-query refuter / P vs NP | OPEN |

A: The main round-54 target would imply P!=NP; none of this round's lower bounds does. B: Theorem B is an exact P/efficient-query control on the very family establishing Theorem A; constants are separate controls. C: free PH computation or an unbounded hardwired decoder attains the previous upper bound; information-only and linear-decoder arguments cannot establish the main target. D: Theorem D identifies the derandomization burden of a constructive upper bound; no equivalence of the full target with P!=NP or with derandomization is asserted. E: gate-elimination primary HTML and NSS primary PDF checked, classical and recent literature searched; priority for the combined threshold example and projected adversary not exhaustively verified. F: signed weights, repeated addresses, adaptive vs nonadaptive, promised baseline, small n, exact circuit cap and nonlinear control explicitly handled. G: no further log-factor or constant optimization recommended.

Decision: stop the linear-decoder / sample-mean / pure-query-count approaches as primary routes. Retain round 54 only as an open benchmark; it is not yet shown easier than the class separation. A useful next step should exploit actual computation of a uniform nonlinear decoder, for example investigate whether the promised transcript-labeling problem has a special nonuniform or uniform completeness characterization WITHOUT assuming access to a generating circuit. Distinguish from ordinary CAPP: if a purported hardness reduction can efficiently produce the promised circuit itself from a source instance, direct randomized estimation would already solve the source in PromiseBPP. This diagnostic is immediate by sampling and excludes a naive SAT-hardness transfer unless NP subset BPP. It does not exclude a reduction producing only query transcripts with an existential small-circuit realization. If no such nontrivial mechanism is found, abandon this query benchmark as a main research allocation instead of introducing another restricted decoder class. No actual counterexample to the required general solver, numerical experiment, independent proof-assistant verification, or first-discovery claim.


## Auditor revision (2026-12-15, second AI audit, run 247)

Scope: whole file read line by line; Sections 2 to 5 (Theorems A, B, C, D) audited step by step, with tests (audits/scripts/audit_query_linear_decoder_projected_adversary_pass1.py; details in audits/AUDIT_HARDNESS_MAGNIFICATION_QUERY_LINEAR_DECODER_AND_PROJECTED_ADVERSARY_CHATGPT.md). Not audited: Section 1 (no paper opened; the Naor--Schulman--Srinivasan universal-set theorem is used as quoted), literature and priority remarks, the research decision. No original text was changed.

Verdict: second AI audit: no gap found (Theorem B conditional on the quoted universal-set theorem). No GAP, no ERROR, five MINOR.

1. MINOR, Theorem A: the l cell coordinates are to be chosen among the first d coordinates, so that the witness depends on the first d bits only (needed by the aggregation step).
2. MINOR, Theorem A: the proof needs only q < epsilon^-2/128; "DeMorgan size" is a gate count over AND, OR, NOT with NOT charged, at most 4(d-1)+2l+3 for both witnesses.
3. MINOR, Theorem B: with any (n,l)-universal set of size S the query count is O(n^2 + nS); the imported theorem enters only through S.
4. MINOR, Theorem C: K must be at least 4 (a power of two with two cells besides V); the constant C_k does not depend on c_k because d <= log_2(16(q+1))+1 and q <= s/epsilon once c_k <= 1; the bound is on the queries made on the single input g.
5. MINOR, Theorem D: for density rho the OR of ceil(2/rho) independent copies is used, so the padding needs ceil(2/rho) r <= n and the corresponding size within n^k.
