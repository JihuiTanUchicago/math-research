# Round 51: Succinct DISJ refuters require more than P versus NP; linear sketches and fast-forwarding diagnose the remaining bottleneck

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: proved stronger necessary complexity consequences for the round-50 refuter targets, an exact nonuniform quantifier reformulation, a linear-sketch/free-decoder upper bound, an equivalence for time-invariant linear streaming on a width-three OBDD promise, and a PSPACE-complete succinct state-prediction example. No actual refuter against the required arbitrary fast streaming machine, ordinary circuit lower bound, or P vs NP separation. Read round 50 from main (blob 83efcb138f0c1cab6a44e3b9a143106d1e335736). Only this new CHATGPT file is added; no CLAUDE files, registry, README, or automation changed.

## 1. Scope and notation

Let M=2^n and let the stream be x||y, two M-bit truth tables in lexicographic address order. DISJ=1 iff there is no address a with x[a]=y[a]=1. A succinct input means that the combined table has ordinary Boolean circuit complexity <=n^k, for a fixed k. The budget in round 50 was b(n)=2^ceil(sqrt(n)). Let U_b be the statement that every deterministic uniform one-pass machine using O(b) state and O(M b) total time on all inputs has an infinitely-often succinct refuter family (k may depend on machine). Let NU_b be the analogous statement for nonuniform streaming circuits of b-bit state, size-b position-dependent transitions and size-b final decoder (constant-factor slack allowed). These are different models: the uniform total-time model allows a long final computation. The nonuniform final decoder in NU_b is explicitly small.

CJSW, Constructive Separations and Their Consequences, TheoretiCS 2024, https://arxiv.org/abs/2203.14379, and MMW STOC 2019, https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf, are the source of the conditional succinct-streaming algorithm. The previous round audited their primary proofs. In this round searched these results again, Student-Teacher Constructive Separations (ECCC TR25-045), exact learning with equivalence queries and NP/PH oracles, OBDD conjunction and weighted counting, and 2025--26 follow-ups. No exhaustive search for the particular new formulations. All proofs below are self-contained apart from standard complexity-class facts, finite-field root counting and the known model of circuits.

## 2. The stronger conditional upper bound

Define QP = union_{c>=1} DTIME[2^(log(m+2))^c] and QSIZE = union_{c>=1} SIZE[2^(log(m+2))^c], where m is the length of an ordinary decision input. The precise choice of additive constants or multiplicative constants in the exponent does not affect the classes.

Lemma 1. NP subset QP implies PH subset QP. NP subset QSIZE implies PH subset QSIZE.

Proof. Induct on the fixed PH level using NP oracle machines. Suppose the lower-level oracle is decidable in quasipolynomial time. A guessed nondeterministic witness for the next level can be checked by deterministic quasipolynomial-time computation, including all adaptive lower-level queries. Its computation can be encoded as a SAT formula of quasipolynomial length (Cook-Levin). A quasipolynomial SAT algorithm on this length still takes quasipolynomial time in the original input length, since quasi-polynomial functions are closed under composition. Complement is closed as well. In the nonuniform case, hardwire lower-level circuits for the polynomially many possible query lengths up to the fixed polynomial bound. The resulting deterministic witness-checking circuit has quasipolynomial size; construct its satisfiability instance with the source input fixed. Its description length is quasipolynomial. Compose with the quasipolynomial-size Circuit-SAT family, using fixed-length padded encodings or a multiplexed family for all possible lengths up to the bound. The total size remains quasipolynomial. Complement and induction finish. QED.

Theorem A. U_b implies NP not subset QP; NU_b implies NP not subset QSIZE.

Proof. Take a uniform time-constructible cap s(n)=n^ceil(log_2(n+2)), so s eventually exceeds every fixed power of n. Maintain the binary merge stack of size-s representative circuits. For each merged interval, with child circuits C_1,C_2 and their intervals, the candidate feasibility predicate is

    exists D of size <=s (with a prescribed code prefix)
       forall a: D(a) agrees with each C_i on I_i.

This is one fixed Sigma_2^P predicate on poly(n,s) bits. Witness selection can be done by sequential prefix extension; no minimization or extra PH level is required. If a child failed, propagate failure. Under NP subset QP, Lemma 1 implements each predicate and search in exp(polylog(n+s)) time and hence space. There are at most n+1 merges per received bit, and polynomial overhead for copying or scanning the stack. For this choice of s, log(n+s)=O(log^2 n); any fixed polynomial in log(n+s) is o(sqrt(n)). Thus every update and the final test of succinct intersection use 2^o(sqrt(n)) resources. If synthesis fails, use a default answer. Total time is O(M b), space O(b), on ALL inputs. On every input of CC<=s synthesis succeeds and the answer is correct. This one fixed algorithm contradicts U_b for every fixed k.

Under NP subset QSIZE use the same prefix search unrolled into a circuit, with a fixed number of output slots and polynomial-length padded query encoding. Quasipolynomial-size composition for the polynomial number of prefix steps and at most n+1 merges gives size exp(polylog(n+s)) per update and final test. State length is poly(n,s). These quantities are <=b for large n. This yields one family contradicting NU_b. Finite small lengths do not affect the infinitely-often condition. QED.

This is stronger as a consequence than the round-50 P!=NP / NP not subset P/poly implications. We do NOT prove that the stronger consequences are strictly stronger logical statements, nor that either refuter target is equivalent to them. QP upper bounds for NP are not known to imply P=NP.

## 3. Exact quantifier audit and a less demanding fixed-cap target

For fixed integer k>=1 let Q_k(n) be the minimum maximum of state width, transition gate count and final decoder gate count among nonuniform one-pass streaming circuits correct on every input with CC(x||y)<=n^k. Use the same budget convention as NU_b, or replace b by an absolute constant multiple consistently; state/transition/output encodings are fixed. The minimum exists, since storing the entire input gives some finite implementation. The Q_k are nondecreasing in k.

Theorem B. In the exact-budget convention, NU_b holds iff there exists a FIXED k such that Q_k(n)>b(n) for infinitely many n.

Proof. If the latter holds, every budget-b family errs on a cap-n^k input at each of those lengths. Conversely suppose for every k, Q_k(n)<=b(n) for all sufficiently large n. For each n choose the largest k<=n for which a solver exists, or k=0 and a default machine if none exists. Choose an appropriate solver independently at that length. For any fixed k the chosen k(n) eventually is >=k, so the family is eventually correct on all cap-n^k inputs. It has no infinitely-often succinct refuter. This contradicts NU_b. QED.

For the O(b) budget version, quantify the constant factor explicitly; for each fixed factor C use the exact characterization with Cb, and require it for every C. No uniform effective construction of the chosen sequence of solvers is assumed. The analogous quantifier exchange for arbitrary uniform machines is NOT established.

Corollary B1. NU_b implies that a fixed Sigma_2^P-complete quantified-circuit satisfiability language Q2SAT is not in the intersection over delta>0 of SIZE[2^(m^delta)]. Indeed if Q2SAT has such circuits for every delta, for each fixed k all prefix feasibility queries at cap n^k have padded input length n^D for some fixed D depending on k. Choose delta<1/(4D). All merge/search circuits have size at most poly(n)*2^(n^(1/4)), far below b. NP final succinct-DISJ reduces to the same language. Thus Q_k(n)<=b for every fixed k eventually, contradicting B. In particular NU_b would imply a stretched-exponential (some fixed positive exponent) circuit lower bound for a fixed language at the second PH level. This is not merely a polynomial lower bound for that level.

Uniform analogue under a single algorithm for Q2SAT with running time 2^(m^o(1)): run in parallel independent binary-merge solvers with caps n^k, k=1,...,floor(log n), each with a per-update and final-step clock 2^(c sqrt(n)) for a sufficiently small fixed c. A timeout aborts that copy forever. For every fixed k, the actual cost of the exact prefix search is 2^(n^o(1)), uniformly on all input states, so that copy eventually never times out. An un-aborted successful representation is sound on all inputs. If any copy succeeds, output its correct answer; otherwise output a default. The total simulation overhead on a fixed multitape machine is polynomial in the per-update clock times poly(n), so choose c small enough to fit b. Under the assumed algorithm this is a single correct-on-all-succinct-families streaming machine. Thus U_b rules out a SINGLE Q2SAT algorithm of time 2^(m^o(1)); no uniform conclusion about intersections of time classes with unrelated algorithms is claimed.

Strategic change. We do not need b=2^sqrt(n) at all for the original separation. Fix k once and target impossibility of a uniform deterministic one-pass solver correct on all CC<=n^k inputs, for all polynomial-in-n space and M poly(n) total-time bounds. Under P=NP, MMW's binary merge at cap n^k supplies such a solver, hence the target would imply P!=NP. Its nonuniform version is Q_k(n) not polynomially bounded, implying NP not subset P/poly by PH collapse. This nonuniform target is implied by NU_b but not established equivalent to it. Even for a fixed k one must exclude EVERY polynomial exponent in the resource bound, not merely one chosen exponent. For any slowly growing superpolynomial budget b'(n) with a computable update clock, a parallel-cap construction under P=NP also yields a universal solver, since every fixed k has polynomial update cost. Changing the budget does not itself prove a lower bound. No reason to demand the stronger QP/stretched-exponential conclusions when the original goal is P vs NP.

## 4. Efficient linear updates are possible unconditionally if final decoding is free

Theorem C. Let E_s be the set of combined 2M-bit tables with circuit size <=s. There exists a nonuniform time-invariant linear streaming recurrence over F_2 with state width r=O((s+1)log(s+n+2)+n), update gate count O(r^2), and an unrestricted final Boolean decoder, correct for DISJ on all E_s.

Proof. Standard counting gives |E_s|<=2^L for L=O((s+1)log(s+n+2)). Pick a finite field F_{2^r} with integer r>=2L+n+3. For each table T, form

    H_T(X)=sum_(i=0)^(2M-1) T[i] X^(2M-1-i).

Different tables give different polynomials, whose difference has at most 2M-1 roots. Union-bound over fewer than 2^(2L) pairs. The number of bad alpha in F_{2^r} is less than 2^(2L+n+1)<2^r. Thus a fixed alpha, depending only on n and s, makes H_T(alpha) injective on E_s. Fix a binary field basis and hardwire alpha. Starting z=0, update z <- alpha*z + T[i]. In binary coordinates this is a linear map of state and next input bit; the matrix has O(r^2) ordinary gates. After the stream z=H_T(alpha). Since it uniquely identifies any promised table, define the final decoder to output its DISJ value, with arbitrary behavior off the promised image. QED.

For s=n^ceil(log n), r and r^2 are much smaller than b(n), and s dominates all fixed polynomial caps. This strengthens round 50's free-transition prefix-trie counterexample: even simple linear state updates suffice to retain all the information in succinct streams. It is NOT an upper bound in NU_b, since the decoder may be enormous. Uniform poly(n) construction of an injective alpha for arbitrary small-circuit tables is not established.

For general circuit representations, computing H_T(alpha) from a succinct description is expressible using polynomially many ParityP queries on poly(n,s,r)-bit inputs (each field-coordinate parity is over addresses satisfying a polynomial-time bit test, using repeated squaring). An NP^ParityP predicate guesses a small representation with the given hash and an intersecting address. If both NP and ParityP have quasipolynomial-size circuits, this predicate has quasipolynomial-size circuits by hardwiring the inner oracle in the verifier and using Circuit-SAT circuits. That assumption suffices to implement the decoder in b at the above cap. P=NP alone does not establish the requisite parity collapse, so a lower bound confined to linear updates for the full small-circuit promise is not a valid separation by that route.

Boundary: injection is only on the promised finite family; no compression of all 2^(2M) streams. A random alpha has low probability of colliding within the promise, but this does not remove the final decoding cost. The proof does not say every linear sketch works. In particular a single parity bit is not injective.

## 5. A width-three OBDD test: exact linear-streaming equivalence

An OBDD here is a layered ordered binary decision diagram, reading each of the n address variables once in a specified permutation, with at most 3 states in each layer and Boolean terminals. The two diagrams may use different permutations. Let W3DISJ be the promise on raw x||y that each half has such an OBDD (descriptions are NOT supplied to the streaming solver). Each promised table has ordinary circuit complexity O(n), and there are at most 2^O(n log n) distinct pairs.

Classical precedent: Darwiche--Marquis, A Knowledge Compilation Map, JAIR 2002 p.260, https://arxiv.org/abs/1106.1819 (PDF page 31 screenshot inspected), explicitly credits Meinel--Theobald Lemma 8.14 for NP-completeness of consistency of two OBDDs with different variable orders. The width-three occurrence-copy reduction is elementary and related to the known width-three ordered read-two branching-program SAT hardness; see Meinel--Theobald, Algorithms and Data Structures in VLSI Design, Theorem 4.32. A 2025 paper's OBDD ensemble discussion (https://openreview.net/pdf?id=b4CUhQewnM, Sec. 6.3 search excerpt) also describes the occurrence-copy construction. No priority claim for this source hardness. We give a full direct proof for our precise promise.

Lemma 2. Given the descriptions of two width-three OBDDs, deciding if their accepting sets intersect is NP-complete.

Proof. For a 3-CNF formula, introduce one address variable for each literal occurrence (copies of the same original variable are initially independent). OBDD X orders them clause by clause and verifies every clause: at each layer track whether the current clause already has a true literal, plus a permanently rejecting state. At each clause boundary reject if unsatisfied, otherwise reset. Width <=3. OBDD Y orders the same occurrence variables by original variable and checks all copies agree: within each group remember first bit 0 or 1, plus reject; reset at group boundary. Width <=3. Both diagrams read each copy exactly once and accept precisely the respective conditions. A common accepting address is exactly a satisfying assignment to the original formula. Construct both in polynomial time. Guessing an address proves NP membership. Padding with ignored variables makes n a fixed polynomial (even linear with a suitable encoding) in source input length and allows parameters depending only on that length. QED.

Lemma 3 (fast-forwarding). Given a fixed binary matrix A of dimension r, vectors v,z0 and a layered OBDD X on n variables (any order), compute the final state of the recurrence z <- A z + v*x[a] through the M-bit truth table of X in time poly(n,r,|X|), without expanding the stream.

Proof. The state is

    A^M z0 + P_X(A) v,
    P_X(A)=sum_(a:X(a)=1) A^(M-1-int(a)).

Here int(a)=sum_j a_j 2^j. Compute B_j=A^(2^j) by repeated squaring. All B_j commute (including for singular A), and A^(M-1-int(a))=product_j B_j^(1-a_j). At an accepting terminal set its matrix value to I; at a rejecting terminal use the zero matrix. For a node testing variable j with successors u0,u1 set

    W_node = B_j W_u0 + W_u1.

Since the diagram reads every variable exactly once on each path, induction gives the sum of matrix weights of all accepting suffix assignments. Commutativity allows an arbitrary variable permutation. Its root value is P_X(A). Compute A^M by squaring as well. All calculations are binary matrix additions/multiplications, hence polynomial in the stated parameters. For two concatenated tables the final state is

    A^(2M) z0 + A^M P_X(A)v + P_Y(A)v.

QED. No efficient construction of an OBDD from its raw table is claimed. This is a simulation given the representation, not a streaming reconstruction algorithm.

Theorem D. The following are equivalent:
(i) NP subset P/poly.
(ii) For every n there is a nonuniform time-invariant linear streaming recurrence z <- A_n z + v_n*T[i] with dimension r=poly(n), initial state depending only on n, and final decoder circuit of size poly(n), correct on W3DISJ.
The uniform variant with all recurrence parameters constructible in poly(n) time and terminal decoding in poly(n) time is equivalent to P=NP.

Proof of (ii)->(i): given a 3-CNF input of length m, construct the two width-three OBDDs by Lemma 2 at a fixed n=poly(m) using dummy variables. Hardwire A_n,v_n,z0 and its decoder (all poly(n) description length). Compute the final state from the OBDD descriptions using Lemma 3 in polynomial time with this advice. Evaluate the decoder and complement DISJ. This gives SAT in P/poly, hence NP subset P/poly. The uniform version uses its polynomial-time parameter construction and decoder and decides SAT in P.

Proof of (i)->(ii): apply Theorem C to the narrower promised family W3DISJ. Its count is <=2^O(n log n), so r=O(n log n) suffices. The same finite-field Horner recurrence is time invariant. Consider the language taking n in unary, field representation, alpha and the observed z, asking whether there exist two valid width-three OBDDs X,Y whose combined truth table hashes to z and whose accepting sets intersect. This is NP: guess the descriptions (each O(n log n) bits) and a common accepted address; evaluate the two hashes in polynomial time by Lemma 3 (or scalar weighted dynamic programming over the field). Verify field encoding if desired by polynomial-time irreducibility testing. Injectivity means that on every promised table the answer is exactly NOT DISJ. Under NP subset P/poly the decoder has polynomial-size circuits; field and alpha are fixed advice for each n. Complement gives DISJ.

For the uniform reverse, assume P=NP. Choose an integer r=O(n log n) with the counting slack, using explicit uniform bounds on diagram encodings. A degree-r irreducible polynomial over F_2 exists; its irreducibility is polynomial-time testable by modular Frobenius powers and gcd tests, so conditional polynomial-time prefix search finds one. For this field, Bad(alpha) is in NP: guess two pairs of diagrams with distinct combined tables (certificate of difference is one address and half selector), and verify their equal hashes by Lemma 3. There exists an alpha with NOT Bad(alpha) by root counting. Prefix-extension search for such alpha is a fixed Sigma_2^P problem, polynomial-time under P=NP. Thus field representation, alpha and multiplication matrix can be constructed in polynomial time. The NP decoder above is also polynomial-time. This produces a single uniform recurrence construction. QED.

Interpretation: this restricted linear-update and small-terminal-decoder target is EXACTLY as hard to refute as the desired class separation, not a weaker intermediate problem. The fast-forwarding algorithm does exploit actual transition computation, but yields a circularity equivalence rather than an unconditional lower bound. Even though the individual half functions have width three, the two variable orders matter. If both OBDD descriptions use the same order, their intersection is decidable by the ordinary product construction; this is a negative control on the succinct-description problem (not an unconditional raw-stream learning algorithm).

The final decoder restriction matters: the uniform round-50 total-time model permits O(M poly(n)) time after the stream, whereas Theorem D's uniform decoder takes poly(n). For example, given the two OBDD descriptions, brute-force intersection costs O(M poly(n)) time and poly(n) space regardless of P vs NP. Lemma 3 followed by such a decoder does not give a polynomial-time SAT algorithm. Likewise, arbitrary position-dependent matrices need not admit the fast-forwarding formula, and arbitrary nonlinear transitions certainly need not. Theorem D is not an equivalence for the original unrestricted streaming target.

## 6. Universal fast-forwarding would require a much stronger collapse

Theorem E. There is a fixed deterministic one-pass streaming machine S with poly(n) state and poly(n) worst-case update time such that predicting a designated final state bit from a succinct OBDD input is PSPACE-complete, even for a width-two singleton input promise. Supply n in unary or a full n-variable order to ensure descriptor size >=n.

Proof. Fix a deterministic PSPACE-complete TQBF decider D using poly(m) space on length-m inputs. Since it halts, its runtime is <=2^poly(m) by counting configurations. S maintains the n-bit stream position. On the first received 1 at position a>0, decode a=2^m+int(u), with u the following m bits after the leading 1. Thereafter simulate one step of D(u) per incoming bit, keeping its configuration, stopping on halt and preserving its acceptance bit. Limit its space by a fixed polynomial in n, with a default answer if exceeded; ignore further 1s. All updates cost poly(n) and state is poly(n), including on nonpromise inputs.

Given a TQBF instance u of length m, choose n=C(m+1)^d sufficiently large that 2^n-(2^m+int(u))-1 exceeds D's running time, and that D's space fits the state bound. Give the succinct singleton function e_a on n address bits. Its OBDD needs only two states per layer (match-so-far vs mismatch), and its description is computable in poly(m) time. The final acceptance bit of S is D(u). This proves PSPACE-hardness. On any explicitly described OBDD of n variables, simulate the M steps using a counter, evaluate each input bit on demand, and retain only the polynomial-size configuration. This is polynomial space, proving membership. QED.

This is a direct specialization of standard succinct iteration/configuration simulation, not a new general PSPACE-completeness method. It rules out treating universal fast-forwarding of arbitrary polynomial-state, polynomial-update streaming machines as a harmless PH-level preprocessing lemma: a polynomial-time such procedure implies P=PSPACE. It does NOT imply P!=PSPACE, does not show that P=NP is inconsistent with universal fast-forwarding, and does not lower-bound actual DISJ solvers. In particular, adding an unused PSPACE-simulation state component to an otherwise correct solver can make full-state prediction hard while leaving its final DISJ answer unchanged. Thus a meaningful proof must isolate semantically necessary transition information, not merely an irrelevant expensive component.

## 7. Decision and audit

Do not pursue the round-50 b=2^sqrt(n) refuter quantifiers as the primary goal: they demand the stronger QP consequences and, nonuniformly, a stretched-exponential Q2SAT circuit lower bound. Keep the weaker fixed-cap target (one k, all polynomial resource exponents) as the separation-relevant benchmark. For the special W3DISJ promise the same conditional MMW solver exists under P=NP, even with the terminal intersection computed by an explicit M-step scan of recovered descriptions. A lower bound for arbitrary polynomial-state, M poly(n)-total-time one-pass algorithms on this promise would suffice for P!=NP. No such lower bound proved.

The next bounded test should concentrate on W3DISJ in the ORIGINAL total-time model, not the circular linear/short-decoder model. The task is to test whether a one-pass learner can retain enough information to recover the two unknown width-three OBDDs (arbitrary different orders) using poly(n) state and M poly(n) total time. If such a learner exists, intersect by exhaustive address enumeration using poly(n) space and M poly(n) time; no SAT oracle needed, closing this promise as a lower-bound candidate. Conversely learner nonexistence alone does not imply DISJ solver nonexistence. Inspect known OBDD learning/reconstruction (same order versus arbitrary order, membership/equivalence queries versus fixed lexicographic input stream), and consider weighted evaluations / tensor-train structure, carefully charging initialization, input access, memory and terminal time. This is an upper-bound/negative-control test for the new promise, not a new lower-bound claim. If no route exploits actual transitions without reverting to NP-equivalent decoding, stop this branch rather than repeating communication bounds. We have not established that W3DISJ is a viable hard promise in the original model.

| Claim | Status |
|---|---|
| U_b implies NP not subset QP, NU_b implies NP not subset QSIZE | proved |
| Exact-budget nonuniform fixed-k quantifier equivalence | proved |
| NU_b implies fixed Sigma_2-complete language outside all-small-exponent subexponential circuits | proved |
| Arbitrarily slow superpoly/fixed-cap benchmarks | conditional upper bounds; no separation |
| Small linear update with free decoding on all succinct streams | proved |
| Width-three OBDD intersection hardness | classical ingredient, direct proof included |
| Linear time-invariant state fast-forwarding | proved |
| Small-terminal-decoder W3DISJ linear streaming equivalence to P=NP / NP subset P/poly | proved; circular target |
| General succinct state prediction PSPACE-complete even on singleton streams | proved |
| Arbitrary streaming W3DISJ refuter / P vs NP | OPEN |

Rules: A, fixed-cap arbitrary-streaming lower bound has direct separation implication; new upper bounds and equivalences alone do not separate classes. B, singleton, common-order OBDD and free-decoder controls stated. C, short PH gates implement binary merges; simple linear updates can retain all necessary information with free decoding. D, small-terminal linear W3DISJ target is circular; arbitrary fast-forwarding implies P=PSPACE. E, classical CJSW/MMW, Darwiche--Marquis and 2025--26 literature searched; no exhaustive priority check. F, exact vs O-budget, uniform vs nonuniform quantifiers, final-time restrictions, arbitrary order, malformed streams, free decoder and singleton controls explicit. G, the main contribution is structural/quantifier diagnosis and a change in target, not a parameter refinement. No formal proof assistant or independent audit of all cited papers. No numerical test needed for these exact arguments. No first-discovery claim.

References:
- CJSW: https://arxiv.org/abs/2203.14379
- MMW: https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf
- Student-Teacher Constructive Separations: https://eccc.weizmann.ac.il/report/2025/045/
- Darwiche and Marquis: https://arxiv.org/abs/1106.1819 (JAIR 2002, p.260; screenshot checked).
- Meinel and Theobald: Algorithms and Data Structures in VLSI Design (1998), Lemma 8.14 / Theorem 4.32 (located secondary citations and search excerpt, not full book audit).
- OBDD ensemble occurrence-copy construction, 2025 search result https://openreview.net/pdf?id=b4CUhQewnM (Section 6.3 excerpt; full proof not audited).
- Recent OBDD compilation: https://drops.dagstuhl.de/storage/00lipics/lipics-vol377-sat2026/html/LIPIcs.SAT.2026.13/LIPIcs.SAT.2026.13.html
- Exact learning with oracles: Bshouty et al., https://doi.org/10.1145/180139.181067 ; search result for polynomial-time deterministic learning with equivalence queries and Sigma_3 oracle. No such equivalence oracle is supplied by the fixed one-pass input stream.


## Auditor revision (2026-12-15, second AI audit, run 258)

Scope: whole file read line by line; Sections 2 to 6 audited (audits/AUDIT_HARDNESS_MAGNIFICATION_DISJ_QUANTIFIER_AND_FAST_FORWARD_CHATGPT.md). With tests (audits/scripts/audit_disj_quantifier_fast_forward_pass1.py): Theorem C, Lemma 2, Lemma 3, the state computation of Theorem D (ii) -> (i), the diagram and decoding of Theorem E. By reasoning only: Lemma 1, Theorem A, Theorem B, Corollary B1, the uniform analogue, Theorem D (i) -> (ii) and the uniform reverse, Theorem E. Not audited: the literature statements of Sections 1 and 5 (no paper opened), Section 7.

Verdict: second AI audit: no gap found. No GAP, no ERROR, five MINOR. Theorem A and Corollary B1 are conditional on the binary-merge solver of MMW / rounds 45 to 50 (a representative circuit of size <= s exists for every dyadic interval of a stream of circuit complexity <= s; this part was rederived, the cited papers were not read). No statement of the original text was changed.

1. MINOR, Theorem B: the equivalence uses the round-50 definition in which a refuter family is only required to exist (round 50, Section 6: "No efficient generator is required"); with an efficiently generated refuter the converse direction would not follow.
2. MINOR, Corollary B1: the conclusion is an infinitely-often bound, Q2SAT not in SIZE[2^(m^delta)] for one fixed delta > 0.
3. MINOR, Lemma 2: an occurrence variable holds the value of the underlying variable (not of the literal); the clause test is merged into the transition on the last literal of the clause, so that the boundary layer has two states. With this reading both diagrams have width at most 3 (tested).
4. MINOR, Lemma 3: the stream position of address a must be int(a) = sum a_j 2^j, the same convention as the "lexicographic order" of Section 1, and the diagram must read every variable on every path (layered, complete); B_j goes with the 0-successor (attached to the 1-successor the formula fails, tested).
5. MINOR, Theorem E: the stream is the single M-bit table of the diagram; the number of remaining steps is 2^n - a - 1 with a < 2^(m+1), enough for n = C(m+1)^d.
