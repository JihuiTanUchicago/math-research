# Round 47: Fine-grained oracle-independent reduction barriers and a masked partial-MCSP magnification target

Author: Todd Tan (ChatGPT session), 2026-12-06.
Status: proved a resource-preserving elimination lemma for large-query oracle-independent reductions; a single explicitly decidable subexponential-time adversarial oracle against all such reductions from a tally hierarchy language; a distributional affine-query barrier even for a hierarchy-hard source; and a conditional near-linear-time algorithm for partial MCSP with a succinct mask. No hierarchy transfer, ordinary superlinear lower bound, or separation proved. Only this new CHATGPT file is added. Previous round read from main (blob 852d2cad84ffcaeff346f971c6eac9eaa8d5a429); no CLAUDE files or automation changes.

## 1. Literature and scope

Murray--Williams, On the (Non) NP-Hardness of Computing Circuit Complexity, ToC 2017, proves local-reduction barriers. Hirahara--Watanabe, Limits of Minimum Circuit Size Problem as Oracle, CCC 2016, Theorem 1.1 and Lemma 4.1, show intersection over all A of P with MCSP^A oracle is P (in their circuit-description-length framework). Their proof embeds tables on a simulated path into a chosen oracle and then diagonalizes; this is the source of the idea below. We strengthen the resource accounting in the restricted fixed-threshold, large-query regime, not their general theorem. The original PDF sections 1.2 and 4 and screenshots were checked. MMW STOC 2019, Theorems 1.1--1.3 and Sec 2.1 were rechecked, including the PDF screenshot. Their efficient conditional solver uses oracle circuits with polynomially bounded descriptions; throughout the oracle-embedding lemmas we can conservatively charge the number of incoming wires plus a constant number of gates for a single oracle gate. All constructed witnesses have explicit descriptions of length O(s log s). We do not use a model of unbounded uncharged gate descriptions.

Recent literature: Ilango's SAT Reduces to the Minimum Circuit Size Problem with a Random Oracle, ECCC TR23-165 revision 2025, SICOMP June 2026, concerns almost-every random oracle, with P/poly reductions or uniform reductions with access to that oracle; neither a fixed PH oracle nor a near-linear hierarchy transfer is established by that statement. Hirahara--Ilango FOCS 2025 conditional hardness and ECCC TR26-091 (Goldberg--Juvekar--Kabanets) conditional non-Levin hardness of implicit MCSP have different assumptions/models. Hirahara FOCS 2022 (ECCC TR22-119) proves randomized polynomial-time NP-hardness for partial MCSP. No known result from these abstracts establishes deterministic near-linear hardness with succinct masks and polylogarithmic threshold; the full partial-MCSP reduction is not yet audited.

## 2. Fine-grained elimination for large queries

Use source length M, table length N=2^n, threshold s=n^c for fixed integer c>=2. Fix alpha>0 and D>=1. A reduction R is a fixed deterministic machine with explicit query strings, time T(M)<=M^D (including query writing), and each valid queried table has M^alpha<=N<=M^D. The restrictions hold on every answer path, or are enforced by a wrapper that stops on violation. R has access to the MCSP^A decision oracle only, not separate direct access to A. Constants are available in circuits at O(1) cost. Require R to decide a language L for every finite A, using the same machine. Each finite A belongs to P (no uniform description bound across A is presumed).

Theorem I. Under these conditions L has a deterministic oracle-free algorithm of time O(T(M) polylog M), and for a fixed decision reduction the all-YES path itself computes L for all sufficiently large M.

Proof. On input x, simulate R giving answer YES to every query. Obtain at most M^D query tables T_1,...,T_q. Set p=ceil(D log_2(M+2))+2 and choose a common oracle arity ell=2p+O(1), or pad to any larger ell<=min_i s(n_i)-O(1). Because n_i>=alpha log_2 M and c>=2, such an arity exists for all large M. Encode a query index i using p bits, followed by its address a of n_i bits padded to p bits. Define the finite language A_x on these strings so that A_x(i,a padded)=T_i[a], with zeros elsewhere. There are no conflicts (distinct i have distinct tags). Every T_i is computed by one A_x gate whose input is a fixed tag, its n_i address wires, and constants for padding. Even charging ell incoming wires and O(1) gates, its size is <=s(n_i). All queries on the simulated path therefore really are YES for MCSP^{A_x}. By induction R^{MCSP^{A_x}} follows exactly this path, so its output equals L(x) by the universal correctness assumption. No computation of A_x is needed to simulate R. Handle finite small M by hardwiring. QED.

For the search relation, if R is required to be correct for ANY valid returned witness, simulate it returning the explicit one-gate code with tag i at each query, and choose A_x after seeing the simulated path. Its answers are valid by the same proof; writing them costs polylog M per query. If a deterministic oracle function is required rather than per-call arbitrary witnesses, repeated identical queries must receive identical codes (a dictionary or an explicit no-repeats restriction suffices). We do not claim the same result for a search oracle required to return a minimum or canonical circuit.

Consequences: a source L outside DTIME[M^(1+eta)] for fixed eta>0 cannot have such an all-finite-oracle reduction of time M^(1+o(1)), on a compatible multitape or explicit-query model. This conclusion is unconditional. It needs no P=NP hypothesis, and is stronger than merely placing the source in P in this restricted setting.

Boundary: the oracle may depend on x and on R; it is not one fixed finite language for infinitely many input sizes. The universal correctness requirement is essential; this does not rule out a reduction to ordinary MCSP (A=empty) or a specific A in PH. It also does not apply to direct queries to A, canonical witness requirements, c=1 with the above wire accounting, or queries too short to carry the tags. A fixed source in P can of course ignore MCSP and compute its answer if given enough time. For a source that is already near-linear there is no contradiction.

## 3. One fixed subexponential-time adversarial oracle for a tally hierarchy language

Theorem II. Fix alpha>0 (rational, without loss for a lower bound on query lengths) and integer c>=2. There is a tally language L in P outside DTIME[M^2 polylog M] and a SINGLE oracle A decidable in time 2^{O(ell^(1/c))} on ell-bit inputs, such that no deterministic O(M^2)-time reduction with all queries of length N>=M^alpha to MCSP^A[n^c] decides L. The reduction machine may depend on A; it still may not separately access A. In particular this excludes M^(1+o(1))-time large-query reductions to this fixed A. No claim A is in PH.

Proof. Choose a tally L by ordinary diagonalization: on 1^M let e=v_2(M) (largest exponent of 2 dividing M); simulate machine e on 1^M for M^3 simulated steps, negate its acceptance (timeouts count as not accepting). Reject nonunary strings. Standard universal simulation takes polynomial time in M, including reading the code of e. For every machine running in M^2 polylog M time its own e occurs at infinitely many M and the time cap exceeds its runtime eventually. Thus L in P and outside the stated time class, even for algorithms only required to agree on unary inputs. For definiteness enumerate clocked oracle reduction machines R_1,R_2,... with runtime <=M^2 on every path; reductions with asymptotic O(M^2) may instead be enumerated with individual constant clock factors, or use an exponent slack for the M^(1+o(1)) target. Each R_e also has a wrapper rejecting invalid/too-short queries; exact checking of the explicit length and power-of-two condition costs O(T polylog M), which is allowed in the all-YES simulation. To cover individual constant clock factors, encode the constant in the machine index and bound it by M for stages e<=M; use sufficiently large M at each stage. Alternatively clock all machines at M^2 and state the theorem for every machine with that eventual bound, which includes every near-linear machine. Any fixed constant-factor O(M^2) reduction can be included with its own clock; the all-YES run remains O(M^2 polylog M) for that fixed machine.

At stage e simulate R_e on 1^M with every valid MCSP query answered YES, testing candidate M in increasing order. Select a sufficiently large M=M_e where this answer differs from L(1^M). Infinitely many such M exist for each e, since otherwise the all-YES simulation plus finitely many exceptions would decide unary L in M^2 polylog M. Require M>=e, and

    ell_M=floor((alpha*floor(log_2 M))^c/2)

strictly exceed the arity used at every earlier stage. Use alpha0=min(alpha,1) in this definition if desired. The queries have n>=alpha log_2 M and n<=O(log M) on the clocked path; the number is polynomial in M. Require ell_M large enough to hold fixed-width tags and padded addresses (both O(log M)), and ell_M+O(1)<=n^c for every valid query. This holds at all sufficiently large M because c>=2. Choose e and clock conventions so that at candidate M the description lengths and clock constant are <=poly(M); skip other M until these conditions hold.

At the chosen M encode all simulated query tables into A at the single fresh arity ell_M exactly as in Theorem I, with unused bits padded to zero. Define all nonencoded words to be outside A. Future stages only use strictly larger arities, so all one-gate witnesses at earlier stages remain valid. Thus the all-YES path is a genuine computation of R_e with the final MCSP^A oracle on 1^M_e, and is wrong. This diagonalizes every reduction, not only a machine common to all A.

To decide A(w), ell=|w|, reconstruct the stages by scanning candidate M in order only while ell_M<=ell, performing the bounded simulations and the polynomial-time tally L test. Stop once ell_M>ell; no subsequent stage can change the answer. Each candidate simulation costs a fixed polynomial in M (universal simulation and explicit clocks; machine indices and constants bounded as above), and there are at most 2^{O(ell^(1/c))} candidates. If a stage uses arity exactly ell, parse w as its tag/address and retrieve the corresponding stored table bit; no second stage uses that arity. The total time is 2^{O(ell^(1/c))}; finite initial lengths can be handled separately. QED.

This is a fixed threshold and time-resource version of the oracle-encoding/finite-extension method of Hirahara--Watanabe. The padding makes the diagonal oracle subexponential-time decidable rather than arbitrary. It does not provide a PH oracle, and P=NP does not imply this A is in P. Therefore it cannot be substituted for A in the P-vs-NP application of MMW. The hierarchy-hardness of the source is unconditional, but the chosen A deliberately defeats reductions; it is not a proof of an MCSP lower bound.

## 4. Affine-query obstruction independent of relativization

Theorem III. Let H_m be any Boolean function on m bits and define the twisted inner-product source on M=2m bits:

    F(x,y)=H_m(x) xor <x,y> mod 2.

Consider a nonadaptive reduction, possibly randomized, whose q queries are affine maps of the full M-bit input into ordinary MCSP[n^c] tables of lengths M^alpha<=N_i<=M^D (query lengths fixed given the random seed), with total length at most M^(1+o(1)). Its final output may be an arbitrary function of the oracle answer bits and seed, but not of the original input separately. Then its average correctness on uniform inputs is at most 1/2+eta+o(1) for any fixed eta>0. Hence no such reduction has worst-case success >=2/3. This even permits unbounded computation for specifying maps or decoding.

Proof. For each query, the YES-set E_i has |E_i|<=2^e where e=O((log M)^c log log M) by the standard circuit counting bound, uniformly in i. Fix a seed. If an affine map has rank r, its uniform input produces a uniform point of an affine image of size 2^r; its YES probability is <=2^(e-r). Let r0=e+ceil(log_2(max(1,q)/eta))+1. Replace each answer with rank>r0 by constant NO. A union bound shows the reduction output changes on at most eta fraction of uniform inputs. The remaining answers, and their arbitrary decoder, are functions of a combined set of at most R=q r0 linear forms. Since each query length is >=M^alpha, q<=M^(1-alpha+o(1)), hence R=o(M).

The sign function f(x,y)=(-1)^F has every normalized Fourier coefficient of magnitude 2^-m: for frequency (a,b), summation over y enforces x=b and leaves 2^-m (-1)^(H_m(b)+<a,b>). A sign function g depending on at most R linear forms has Fourier support contained in their span, of size <=2^R. Parseval and Cauchy--Schwarz give

    |E[f g]| <= 2^((R-M)/2).

Thus the modified decoder agrees with F on at most 1/2+2^((R-M)/2)/2 of inputs. Restore the replaced answers, obtaining agreement <=1/2+eta+o(1). Average over the seed. QED.

Take H_m to be the polynomial-time tally hierarchy language of Section 3 restricted to length m. The twisted source is in P and remains outside near-linear deterministic time, since H_m(x)=F(x,0^m). The theorem therefore gives a rigorous obstruction to the large-query affine reduction architecture even for an explicitly hierarchy-hard source, without any oracle-independence assumption.

P control: H_m=0 gives ordinary inner product, which is computable in linear time but satisfies exactly the same reduction obstruction. Consequently this is NOT an ordinary lower bound for F or MCSP; it is a limitation of the specified reduction model only (Rule B). If the final decoder can read the original x,y, the IP control immediately breaks the claim. If many small queries are permitted, q r0 need not be o(M). Nonlinear affine-dependent output lengths and adaptive reductions are also excluded from the theorem. No priority claim for this direct Fourier/counting application.

## 5. Tally succinct reductions: a further diagnostic

For a tally source L, write B={bin(M):1^M in L}. If L has no time M^(1+eta) algorithm, then B cannot have a 2^o(m)-time algorithm on m-bit binary inputs: expanding the unary input length takes at most near-linear time and 2^o(log M)=M^o(1) additional computation. If a proposed reduction computes all of its query descriptors (each of length poly(log M)), locally computes queried bits in poly(log M), makes poly(log M) adaptive queries, and postprocesses answers in poly(log M) from bin(M), with fixed represented-circuit oracle A in PH, then B is in PH. Indeed succinct MCSP is in PH: guess the candidate poly(log M)-size oracle circuit, universally quantify an address, check equality to the bit generator using PH; adaptive polynomially many such queries stay in PH. Search can likewise be implemented using bitwise PH canonicalization. Under P=NP this gives B in P and contradicts the hierarchy. Hence constructing such a reduction would already exhibit a PH language with an exponential-time obstruction, at least ruling out subexponential time. This is not an unconditional contradiction, nor a proof of circular equivalence with P!=NP. It clarifies why a highly succinct tally construction cannot simply encode an arbitrary long computation in a short PH verifier.

## 6. Constructive next target: partial MCSP with a succinct mask

Theorem IV (conditional magnification for masked partial tables). Fix an oracle A in PH and time-constructible s(n),b(n)=poly(n), s(n)>=n. An input consists of an N=2^n bit table T and a mask predicate W on n-bit addresses supplied as an ordinary circuit of description length <=b(n). Ask for any size-<=s A-oracle circuit D satisfying

    forall a, W(a)=1 implies D(a)=T[a].

Then P=NP implies an ordinary deterministic N polylog N time algorithm and polylog N working space for a one-way stream of T with W given first (length n known). Also, if the mask is instead supplied explicitly as N bits with the promise that its ordinary circuit complexity is poly(n), the same ordinary time bound follows with two passes, using MMW to first synthesize a mask circuit. No one-pass claim for a previously unknown explicit mask.

Proof. Read and store W. Maintain a small representative circuit C_i for the specified positions in each completed dyadic interval, or a failure flag. Leaf a can use the constant T[a], even if W(a)=0. Merge adjacent intervals by asking for a size-<=s circuit D such that for each child I_i,

    forall a in I_i: W(a)=1 implies D(a)=C_i(a).

The mask ensures no arbitrary choices at wildcard positions become extra constraints. By induction child representatives equal T on every specified position in their intervals; therefore the merge condition is exactly extendibility of the combined partial table. If a child failed, the combined problem is infeasible. Conversely any global solution witnesses every subinterval, so no false failure is possible. Return the first valid circuit (using a fixed polynomial-length encoding) or a failure flag. For A in PH, checking its oracle gates is a PH computation; the displayed universal constraint and existential guess and lexicographic minimization remain within PH. The input to a binary merge has poly(n,s,b) bits, so under P=NP each merge and search costs poly(n) time/space. Process the leaves in lexicographic order via the usual binary-counter stack of at most n+1 partial intervals; there are fewer than N binary merges. Working space is poly(n) and time N poly(n) on a multitape machine, including counters and work-tape movement within poly(n) space. The same proof gives a local PH-oracle algorithm unconditionally. For the unknown but succinct explicit mask first use MMW to synthesize W with an appropriately fixed polynomial cap, then run the guarded algorithm on a second pass; interleaved input pairs can be reread. QED.

This is not the false claim that arbitrary partial MCSP admits a near-linear algorithm under P=NP. E.g. an arbitrary, circuit-hard mask can be paired with all-zero values and a constant-size completion. Thus a small completion does not certify a small mask. Merely storing a representative and dropping its mask fails: on one interval with all wildcards, constant zero is legal, but forcing it at the next merge could destroy a valid solution using constant one. The mask is a critical resource. The theorem includes total MCSP by W=1; it also covers masks that are fixed intervals, unions of polylogarithmically many intervals, or any other polynomial-size address predicates. If s or b=N^delta for fixed delta>0 the conditional exponent is not near-linear without further analysis. The exact problem also solves its corresponding gap decision promise.

Strategic implication: if one proves a deterministic resource-preserving reduction from an explicit hierarchy-hard P language to this masked partial problem, with total materialized length M^(1+o(1)), time M^(1+o(1)), and polylog caps, then P!=NP. Existing randomized polynomial-time NP-hardness of general partial MCSP does NOT provide it. The next round will inspect the actual Hirahara 2022 construction and its followups, not assume they have succinct masks or low thresholds or use deterministic reductions. In particular track the mask's dependence on the random tables and constraint graph, output length, witness size, randomness, and whether the source has an unconditional deterministic time lower bound. The new conditional algorithm is a constructive research handle, not a lower bound and not itself a separation. It still tolerates short local PH oracles, so any proposed lower-bound technique must fail to extend to these oracles.

## 7. Audit and decision

A: The precise hierarchy transfer to exact low-threshold total or succinct-mask partial MCSP would imply P!=NP. Theorems I--IV alone do not separate classes.
B: IP is a linear-time P control for affine reduction impossibility; the oracle-encoding barriers are properties of reductions not source lower bounds.
C: Conditional masked algorithm also exists as an unconditional local PH-oracle algorithm. Oracle-robust lower bounds cannot cross its scale.
D: Large-query same-machine all-finite-oracle reductions are impossible for hierarchy-hard sources, not simply circular. For a fixed PH oracle, mixed query scales and nonaffine reductions no equivalence to P!=NP is established.
E: Literature above checked, including 2025--26 searches. No exhaustive priority check for the specialized resource bounds, affine application or mask extension.
F: Explicit counterexamples/boundary cases after each theorem.
G: No parameter optimization as main objective; the oracle time bound distinguishes a fixed decidable adversary from finite input-dependent adversaries and identifies why it still does not qualify as PH. Masked partial MCSP changes the target architecture.

| Problem | Status |
|---|---|
| Fixed-reduction large-query oracle independence | eliminated, including all finite A |
| Single subexponential-time adversarial A against large-query reductions | constructed for tally hierarchy source |
| Large-query affine answer-only reduction | eliminated even randomized |
| Fixed PH oracle or ordinary MCSP, arbitrary reductions | open |
| Succinct-mask partial MCSP conditional near-linear algorithm | proved |
| Deterministic resource-preserving reduction to masked partial MCSP | open |
| NP not subset P/poly / P vs NP | open |

Decision: stop pursuing oracle-independent or affine reductions as the main route; retain the time hierarchy objective. Attack the succinct-mask partial-MCSP route next with a primary-source audit of Hirahara's hardness proof and known followups. Reject any construction without a resource-preserving deterministic transfer or a new lower-bound mechanism at the magnification threshold. The four theorems in this note are self-contained except standard Fourier/diagonalization/counting ingredients and the MMW/PH premise. No independent machine formalization or priority certification.

References:
- Murray--Williams: https://eccc.weizmann.ac.il/report/2014/164/
- Hirahara--Watanabe: https://eccc.weizmann.ac.il/report/2015/198/ ; https://drops.dagstuhl.de/storage/00lipics/lipics-vol050-ccc2016/LIPIcs.CCC.2016.18/LIPIcs.CCC.2016.18.pdf (Theorem 1.1, Lemma 4.1, finite-extension proof).
- MMW: https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf (Theorems 1.1--1.3, Sec 2.1).
- Ilango: https://eccc.weizmann.ac.il/report/2023/165/ ; https://doi.org/10.1137/24M1652568 (June 2026).
- Hirahara: https://eccc.weizmann.ac.il/report/2022/119/
- Regularization of Low Error PCPs: https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ISAAC.2023.39
- Goldberg--Juvekar--Kabanets: https://eccc.weizmann.ac.il/report/2026/091/
- CCC 2026 monotone partial circuit minimization: https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.40/LIPIcs.CCC.2026.40.html

## Auditor revision (2026-12-15, second AI audit, run 251)

Scope: whole file read line by line; Theorems I to IV audited step by step, with tests of the tag encoding, the arity bookkeeping, the Fourier bound and the masked dyadic merge (audits/scripts/audit_time_hierarchy_oracle_elimination_pass1.py; details in audits/AUDIT_HARDNESS_MAGNIFICATION_TIME_HIERARCHY_ORACLE_ELIMINATION_CHATGPT.md). Section 5 read as a sketch. Not audited: the literature of Section 1 (no paper opened), Section 7. No statement of the note was changed.

Verdict: second AI audit: no gap found. Theorem IV is conditional on P = NP as stated. No GAP, no ERROR, six MINOR.

1. MINOR, Theorem I: the threshold "sufficiently large M" depends on alpha, D, c and the gate-accounting constant.
2. MINOR, Theorem II: if the wrapper stops the all-YES path at M_e, the unwrapped machine makes an invalid query in its real computation with A, so it is outside the excluded class; this case is covered but not written.
3. MINOR, Theorem II: A is well defined and decidable when M_e is the least M satisfying the explicit conditions (M >= e, M > M_(e-1), fresh arity, arity inequalities, all-YES output different from L(1^M)); "sufficiently large" is to be read this way.
4. MINOR, Theorem III: H_m is the indicator of the single string 1^m when 1^m is in L; the replaced answers cost at most eta/2.
5. MINOR, Section 5: the PH membership is asserted, not proved (standard).
6. MINOR, Theorem IV: the mask synthesis in the two-pass variant is Theorem IV with W = 1 and A empty, so the citation of MMW is not needed there.
