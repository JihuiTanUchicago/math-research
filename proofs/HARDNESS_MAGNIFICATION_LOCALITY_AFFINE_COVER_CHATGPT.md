# Hardness magnification: target selection, local projection threshold, and affine-cover obstruction

Author session: ChatGPT, round 32, 2026-12-06.
Status: new main research direction selected at user request. Two elementary diagnostic results established: a two-sided calibration of the raw-coordinate locality scale using known partial-function synthesis bounds, and a distribution-specific near-linear distinguisher for YES witnesses concentrated on a small union of affine spaces avoiding NO. These are not superlinear general-circuit lower bounds or a resolution of locality. No priority claim for these elementary results. Read main registry 7539345ee6b4198e080d29723e1e1daa81b16fbd, MASTER.md d91efa910d33bc95800695a170aa429297d9133d, B-prime proof 341ff189b59efa8ab09adac27474b7ce0c4ea5d9. No shared file overwrite or new numeric theorem ID. The previously active automated exterior-algebra research task is separate and is not changed by this note.

## 1. Decision and precise logical scope of B-prime

B-prime is closed, in the affirmative, by the existing reproof of Kardes Theorem 5.2. At every fixed constant negation deficit, non-polynomial circuit size and non-polynomial restricted circuit size are equivalent for a monotone family. The previously obtained P-function hardness at a deficit approximately 3 log log n plus lower-order terms establishes that restricted hardness at that budget does not in general separate P from NP.

It is NOT yet a theorem that every growing deficit c(n)=omega(1) has P-function superpolynomial restricted hardness: the proved hardness at 3 log log n cannot be transferred to a larger NOT budget with c(n)=o(log log n) by monotonicity. Nor does a superpolynomial compiler UPPER bound prove a superpolynomial optimal simulation cost. A growing-deficit regime with a universal polynomial simulation for P and a lower bound for an NP function is logically unexcluded, as are other special reductions. Thus the user's strategic conclusion is adopted, but the proposed universal no-intermediate-target conclusion is not asserted as a theorem.

For research priority, keep B (growing-deficit monotone circuit complexity) a separate secondary problem. No P vs NP payoff should be claimed from a restricted lower bound for a P function. The main route is now hardness magnification with a published implication to an actual major separation. No additional work on the matroid rank approximation in this round.

## 2. Fix the exact magnification target

Write m for the number of variables of a represented Boolean function and N=2^m for the length of its truth table. Use the full fan-in-two Boolean basis B2 (the fixed complete basis conversion only changes constant factors, but keep the published promise thresholds in the theorem's own basis). Define Gap-MCSP[s1,s2] with YES truth tables of circuit size <=s1 and NO truth tables of circuit size >=s2; rounding can be fixed consistently with the source. All arguments below work with either standard strict/non-strict endpoint convention by changing integers by one.

Oliveira, Pich, Santhanam, Hardness Magnification Near State-of-the-Art Lower Bounds, Theory of Computing 17(11), 2021, abstract and main theorem, https://theoryofcomputing.org/articles/v017a011/ : there is a universal C>=1 such that, if there exists a fixed epsilon>0 for which for EVERY sufficiently small constant beta>0,
 Gap-MCSP[N^beta/(C*m),N^beta] not in Circuit[N^(1+epsilon)],
then NP not subset P/poly, and hence P != NP. The quantifier over sufficiently small beta matters. It is not enough to show a lower bound for one fixed beta unrelated to epsilon. A lower bound against formulas, monotone circuits, or bounded-depth circuits cannot simply be substituted for the general circuit model. The paper also proves near-quadratic formula bounds in relevant regimes; they are not a solution of this target.

Chen, Hirahara, Oliveira, Pich, Rajgopal, Santhanam, Beyond Natural Proofs: Hardness Magnification and Locality, ITCS 2020, Computational Complexity 2022, https://eccc.weizmann.ac.il/report/2019/168/ and https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2020.70 : the locality barrier is model- and parameter-specific. For certain magnification frontiers, efficient oracle-augmented upper bounds coexist with lower-bound techniques that extend to those local oracles. One cannot simply regard every superlinear restricted lower bound as magnifying. This note does not claim all possible lower-bound methods relativize, or that an arbitrary small oracle gate decides the full target promise.

Alternative uniform route: McKay, Murray, Williams, STOC 2019, Weak Lower Bounds on Resource-Bounded Compression Imply Strong Separations of Complexity Classes; Cheraghchi, Hirahara, Myrisiotis, Yoshida, STACS 2021, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2021.23 . A small-threshold MCSP one-tape lower bound in their particular model (one-way read-only input tape plus work tape) gives P != NP. These are credible alternatives but do not mix their models or parameter ranges with the OPS general-circuit target. Main choice here is OPS because it cleanly connects general near-linear circuit lower bounds to NP not subset P/poly.

## 3. The raw-coordinate locality scale is Theta(s1 log s1)

This section uses a known classical result, rather than treating interpolation as a new circuit synthesis breakthrough. Andreev, Clementi, Rolim, Optimal Bounds for the Approximation of Boolean Functions and Some Applications, ECCC TR95-041, https://eccc.weizmann.ac.il/eccc-reports/1995/TR95-041/index.html gives an optimal Shannon function for approximate partial-function complexity. Its exact-completion special case implies a bound O(q/log(q+2)+m) for any labeling of q distinct m-bit addresses. See also Lower Bounds for the Complexity of Restrictions of Boolean Functions, Discrete Applied Mathematics, DOI 10.1016/S0166-218X(00)2900361-9, abstract/search text describing the classical partial-function bound. For self-containment, a weaker elementary proof sufficient for the exponential-in-m parameters is below, using only the standard total-function Shannon-Lupanov upper bound O(2^ell/ell).

Let D be ANY fixed set of q addresses in {0,1}^m and prescribe arbitrary labels on D. For q>=2 choose ell=ceil(log_2 q)+2 and a random linear map h:F_2^m -> F_2^ell. Each distinct pair collides with probability 2^-ell, so the expected number of nonisolated addresses is at most q(q-1)2^-ell<=q/4 (bound by the number of ordered colliding pairs). Fix a map with at least 3q/4 isolated addresses. On the ell-bit hash domain define two total lookup tables: a validity bit equal to one exactly on isolated buckets of the CURRENT set, and a data bit equal to the prescribed label on those buckets, arbitrary elsewhere. These two lookup circuits have total size O(q/log(q+2)) by Shannon-Lupanov. The linear hash costs O(m ell) B2 gates (or constant-factor larger in an AND/OR/NOT basis).

Recur on the at most q/4 unresolved addresses using an independently chosen new hash, and return the first stage's data if valid, otherwise the next stage's output. At a key processed by a particular stage, every earlier stage had validity zero on its hash bucket, and the selected stage returns its correct label. Later stages' behavior is immaterial. The last O(1) keys can be handled by O(m) gates. No behavior is required outside D. Each priority multiplexer costs O(1) gates, so the total size is
 O(q/log(q+2) + m log^2(q+2)).
For the sum over shrinking q_j, split at sqrt(q); above that size log q_j>=0.5 log q and sum q_j=O(q); below it the remaining sum is O(sqrt q). The hash cost is O(m log^2(q+2)). This elementary bound is weaker than the classical partial-function theorem but enough here. It is not an efficient algorithm for finding minimum circuits or solving MCSP; choosing hashes with few collisions and constructing total lookup circuits is simply an existence/upper-bound argument.

Let s1=floor(N^beta/(C*m)), s2=ceil(N^beta), for fixed 0<beta<1. For sufficiently large m, s1 is exponential in m. Choose a sufficiently small absolute a>0, and q_minus=floor(a*s1*log_2(s1+2)). The synthesis bound is <=s1 for EVERY q<=q_minus (take a small enough and m large enough; m log^2 q=O(m^3)=o(s1)). Thus:

(A) Every bit pattern on ANY set of at most q_minus coordinates extends to a YES truth table.

For a counting bound, let
 D(s)=ceil(log_2((s+1)(m+s+2)(16(m+s+2)^2)^s)).
There are at most 2^D(s) functions computable with <=s gates: encode a topological list of <=s gates, the two predecessor indices and the gate type (16 binary functions) at each gate, plus the output index; constants are allowed. This overcounts and suffices. D(s)=O(s log(m+s)).

(B) Every bit pattern on ANY q coordinates extends to NO if N-q>D(s2), since it has 2^(N-q)>2^D(s2) total completions, more than all size-<=s2 truth tables. In particular the condition holds throughout (A).

(C) For ANY fixed coordinate set T of size q_+=D(s1)+lambda<=N, with integer lambda>=1, define its projection-membership oracle
 O_T(z)=1 iff there is a YES table agreeing with z on T.
It accepts every YES, and on uniform random N-bit table U its acceptance probability is <=2^(D(s1)-q_+)=2^-lambda. Uniform random U lies in NO with probability >=1-2^(D(s2)-N). Consequently under U conditioned on NO,
 Pr[O_T(U_T)=1 | U in NO] <= 2^-lambda/(1-2^(D(s2)-N)).
For constant error lambda=O(1), q_+=O(s1 log s1). No efficient circuit for O_T is asserted; it is an arbitrary oracle on q_+ bits. It is a separator for YES versus typical random NO, NOT a worst-case promise solver. For the latter (B) even every large local pattern has hard extensions.

These give the matching order Theta(s1 log s1) for the raw-coordinate projection size at which a single arbitrary local oracle can distinguish all YES from uniform NO with constant advantage. Below q_minus every possible projection is realized by a YES table, so no such oracle accepting all YES can reject any NO. At the upper scale (C) it can. This calibration uses a one-sided requirement to accept all YES, not two-sided statistical indistinguishability for some common YES distribution. Surjectivity of all small projections does not itself supply a single q_minus-wise independent YES distribution.

Additional consequence for deterministic query certificates: any accepting transcript of an adaptive raw-bit decision tree (or adaptive queries of arbitrary fixed subsets of raw bits, counting the union of all coordinates involved) must fix at least N-D(s2) coordinates, otherwise a NO completion follows the same transcript. A rejecting transcript must involve more than q_minus coordinates. For arbitrary q-ary local queries a YES path therefore needs at least (N-D(s2))/q queries. These are essentially linear-access lower bounds, not superlinear gate lower bounds. Every fan-in-two circuit reading all N bits is already consistent with the access requirement, and DAG reuse is not modeled by this transcript argument.

At the OPS scale, s1 log s1=Theta_beta(N^beta) (the constant may depend on beta and C), so this obstruction is relevant to the polynomially small local oracle fan-in occurring in magnification. It does not establish the exact published oracle-circuit theorem or its model-specific locality barrier, which is stronger.

## 4. Affine-cover obstruction for candidate YES/NO distributions

This result is an independent elementary necessary condition on a distribution-based lower-bound strategy, and applies to arbitrary adversarial NO distributions, not merely uniform ones.

Let P be any distribution supported on YES, Q any distribution supported on NO. Suppose there exist K affine subspaces A_j=a_j+V_j of F_2^N such that
 P(union_j A_j)>=1-eta,
 and A_j intersect NO is empty for every j.
The second requirement is important: it suffices that the affine subspaces contain only non-NO tables, even if some lie in the promise gap. Covering the support of P by affine spaces that also contain hard tables does not suffice.

Theorem. For any 0<delta<1 there exists a deterministic B2 circuit H of size
 O(N*K*ceil(log_2(K/delta)))
with
 E_P H >=1-eta,  E_Q H <=delta.
Thus any candidate hard pair of distributions with most YES mass in K=N^{o(1)} such spaces has a near-linear (N^{1+o(1)} for fixed delta) distinguishing circuit. In particular for any fixed epsilon>0, K<=N^(epsilon/2) is incompatible with fooling all N^(1+epsilon)-size circuits with constant error, for sufficiently large N and fixed eta,delta with eta+delta<1. Constants and log factors are absorbed by the exponent slack.

Proof. For each j, independently sample L=ceil(log_2(K/delta)) uniform vectors w_{j,l} from V_j^perp. Let H_j(x) be the conjunction of the L parity checks
 <w_{j,l},x-a_j>=0  over F_2.
Every point of A_j always passes. For any x outside A_j, x-a_j is outside V_j=(V_j^perp)^perp, so precisely half the w in V_j^perp have inner product zero. Independent checks all pass with probability 2^-L. Let H=OR_j H_j. For every NO x, which lies outside all spaces, the probability over sampled parity checks that H(x)=1 is <=K 2^-L<=delta. Averaging over Q and the sampled checks gives a FIXED selection with E_Q H<=delta. Every such selection accepts all of the union of A_j, so E_P H>=1-eta simultaneously. Each parity costs O(N) binary gates (including a possible complement for the affine constant), with O(KL) conjunction/disjunction gates. This proves the bound.

This is not a deterministic circuit solving the entire promise. Fixing the parity checks only guarantees small average Q error, and the circuit need not accept YES points outside the covered mass. The checks depend nonuniformly on the distributions; there is no assumption that the subspaces have efficiently computable bases. This is legitimate for attacking a claimed distribution pair that fools ALL size-bounded circuits. It does not refute all possible distributional methods. It refutes pairs with this specific low-affine-cover structure, even with excellent local moment matching.

For K=1 one parity suffices to accept the whole subspace and reject at least half of Q, by averaging the random check. For many subspaces the AND/OR construction above simultaneously handles the cover with an arbitrary fixed error delta. The same argument works for distributions concentrated on a subspace with eta>0. This is a simple use of standard linear hashing; no priority for it or a new general circuit lower bound is claimed.

## 5. Concrete application: linear k-wise independent YES generators do not work

A tempting transfer from the earlier hyperplane witness is to use a YES distribution supported on a high-independence code. Take F=F_(2^m) and identify addresses with its elements. Choose uniform independent coefficients a_0,...,a_(k-1) in F, and define the truth table of
 f_a(x)=Tr_F/F2(sum_(j=0)^(k-1) a_j x^j).
For any k distinct addresses the field polynomial values are uniform independent by Vandermonde invertibility, so their trace bits are also uniform independent. The set of possible truth tables is a LINEAR subspace V of F_2^N: trace and evaluation are linear in the coefficient vector. Fixing all coefficients, Horner evaluation uses O(k m^2) Boolean gates, using schoolbook multiplication modulo a fixed irreducible binary polynomial and a linear trace. Choose k=floor(s1/(C0*m^2)) with a sufficiently large absolute C0. Then V is entirely contained in YES, and its uniform distribution (obtained by uniform coefficients, even if the map has a kernel) is k-wise independent.

For uniform Q on NO, its small-coordinate distributions are exponentially close to uniform; one can make a locally matched example with arbitrary Q by considering a coset V+b disjoint from all non-NO tables. Such a coset exists whenever dim(V)+D(s2)<N, since the number of cosets is 2^(N-dim(V)) and at most 2^D(s2) meet the size-<=s2 tables. Here dim(V)<=km=O(s1/m)=o(N), D(s2)=o(N), so this condition holds. On a uniform such NO coset, every <=k coordinate marginal is exactly equal to that of the YES distribution, including all bounded-width arbitrary functions on raw inputs. Yet one parity check distinguishing the two cosets perfectly exists: choose w in V^perp with <w,b>=1. Its gate count is O(N).

This is a concrete exact negative control, not a failure of the definition of hardness magnification. It shows that even exact high-order local indistinguishability on BOTH promise sides does not suffice for the near-linear general-circuit target. Section 4 strengthens the negative control to all Q and small mixtures of low-complexity affine subspaces. In particular mixing only polynomially many in s1 such code families, with a fixed polynomial exponent, still fails to fool circuits of size N^(1+epsilon) for all sufficiently small beta, because s1=N^(beta+o(1)).

## 6. Next research target

Do not invest in extending a linear-code moment-matching bound to general circuits, because Section 5 gives an immediate O(N) counterexample. Do not use the projection membership test of Section 3 as if it were an efficient ordinary circuit. The two results isolate separate issues: small local patterns may always be compatible with easy functions, yet global parity tests can detect algebraic structure in the chosen witness; conversely a more powerful local oracle can recognize a small projection of the whole easy family against random NO without paying for its internal computational complexity.

The next step is to inspect the published anti-checker/oracle upper bound for the EXACT chosen Gap-MCSP frontier and quantify the cost of removing its local oracle gates. A useful subproblem is the circuit complexity of partial-circuit consistency on the hardwired anti-checker addresses, rather than only its query count or truth-table size. The calibration above says no local inconsistency can occur below Omega(s1 log s1) raw samples, and the affine-cover lemma supplies a cheap falsification test for proposed YES generators. A new witness would need to avoid both simple global affine tests and the known oracle/locality obstruction; avoiding them is necessary in the indicated distributional setting but not sufficient.

No near-linear magnifying lower bound has been proved. No new nonlocal general lower-bound method or solution to P vs NP is claimed. Academic priority for the particular diagnostic combination is not established; most ingredients are classical counting, partial-function synthesis, and linear algebra. No simulation or independent formal verification performed this round. Literature was checked from the journal abstract, ECCC abstract, and retrieved bibliographic/search records; the full oracle construction is a next audit target, not claimed to have been reproved here.

## Auditor revision (2026-12-15, second AI audit, run 244)

Scope: whole file read line by line; Sections 3 to 5 audited step by step and rederived by hand, with tests (audits/scripts/audit_locality_affine_cover_pass1.py: the hash construction built and evaluated on random address sets up to q = 20000; exact counts of functions with at most s gates against 2^D(s); statements (A), (B), (C) on an exact toy promise with m = 3; the half-probability of a parity check on all points of F_2^10 and the circuit H on random covers; the trace code over GF(16) and GF(32)). Sections 1, 2, 6 not audited (decision, quotations, plan); the cited papers were not opened; the only external theorem used in a proof is the Shannon-Lupanov upper bound. Verdict: second AI audit: no gap found. No statement was changed. Details: audits/AUDIT_HARDNESS_MAGNIFICATION_LOCALITY_AFFINE_COVER_CHATGPT.md. Remarks:

1. Section 3: the DOI "10.1016/S0166-218X(00)2900361-9" is malformed (presumably S0166-218X(00)00361-9); it is not used in a proof.
2. Section 3: with the Lupanov constant 1 the table term is about 10 q/log2(q+2), so the constant a is below 1/10 roughly, and m log^2 q = o(s1) needs m^3 << s1 (for beta = 1/4 about m >= 160).
3. Section 3: "the condition of (B) holds throughout (A)" is asymptotic; on a toy promise (m = 3, s1 = 2, s2 = 3) the surjectivity range for NO is smaller than that for YES.
4. Section 4: the exact average acceptance of a point outside the union is 1 - (1 - 2^-L)^K <= K 2^-L.
5. Section 5: the linear map has a large kernel (Tr(a x^(2j)) = Tr(a^(1/2) x^j)): dim V is about km/2; only dim V <= km is used.
6. Section 5, last sentence: mixtures are covered by Section 4 when each component is an affine space disjoint from NO.
