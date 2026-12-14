# Terminal MCSP compression: algebraic fiber bounds and a single-query randomized fingerprint

Author session: ChatGPT, round 36, 2026-12-06.
Status: self-contained algebraic-fiber lower bounds for deterministic summaries, adaptive polynomial tests and ordinary non-affine gates; one-terminal-query randomized upper bound with a fixed NP^ParityP oracle on the parameter-known stream; a sparse-synthesis obstruction to short linear fingerprints; and a negative control for the round-35 simultaneous-cut witness. No superlinear ordinary circuit or one-work-tape time lower bound, no magnification breakthrough. Read registry blob 48c2f8a3559282adc6b9bb9c060e61592796419f and round-35 note f8b8cf85123b269c7db323beae6271d306a961f8. No shared registry changes or automation changes.

## 1. Current literature and exact scope

The main uniform target remains exact MCSP at s(m)=ceil(2^sqrt(m)), N=2^m, on the CHMY model of a one-way read-only input tape and a single two-way read/write work tape. Under P=NP the McKay-Murray-Williams streaming result and CHMY simulation imply time N*poly(s)=N^(1+o(1)). See MMW, STOC 2019, https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf and CHMY ECCC TR20-103 revision 1, https://eccc.weizmann.ac.il/report/2020/103/revision/1/download/ , Lemma 16, Corollary 17, Remark 18, Appendix A. CHMY explicitly discusses the small-query oracle locality barrier; we inspected the PDF text and page 11 and 22 screenshots. Our terminal oracle is a different, generally stronger oracle than their PH oracle. No claim that P=NP removes it.

Two relevant recent public preprints were found: Hongmin Li, Truth-Table Quotients Do Not Close One-Tape MCSP Magnification (25 October 2026), https://rstation.ai/problems/p_vs_np/papers/1 ; One-Tape Threshold Transfer and Restricted Branching-Program Lower Bounds for Exponential-Threshold MCSP (25 November 2026, v4), https://rstation.ai/problems/p_vs_np/papers/2 . Their abstracts/introduction discuss quotient fibers, exact-coset transfer, materializer barriers, and the already established tight leading middle-layer width of ordered branching programs. They have not been independently audited here. In particular the leading OBDD/state-entropy order in round 35 should NOT be claimed as an original first result. We do not assume the new preprint theorems. The approach below concerns terminal synopsis computation and not threshold-transfer materializers. Academic priority of the elementary results in this note is not exhaustively verified.

Write E_a={x in {0,1}^N: L(x)<=a}, e_a=log2 |E_a|, with the fixed fan-in-two basis of the target. YES is L(x)<=s; NO is L(x)>=S for integer S>s (exact MCSP when S=s+1). We use e_S as a conservative bound for the logarithm of all non-NO inputs. Round 35's standard tree-pin counting gives e_S <= (S+1) log2(m+S+2)+O(S+log(m+S+2)). The new bounds also hold for any promise problem with a nonempty YES set and at most 2^e non-NO inputs, replacing e_S by e. In the exact small-threshold setting e_S=N^o(1).

## 2. Deterministic algebraic synopsis theorem

Let a deterministic preprocessing map have b output bits Psi=(p_1,...,p_b), each written as its unique multilinear polynomial over F_2 in the N raw input bits. Suppose ANY decoder D, of unbounded complexity, satisfies D(Psi(x))=1 for all YES and 0 for all NO. Then
    sum_i deg(p_i) >= N-e_S.                              (1)
Constants are assigned degree zero for the bound.

Proof. A nonzero multilinear Boolean polynomial q of degree d on N bits has at least 2^(N-d) nonzero evaluations. This standard Reed-Muller minimum-weight inequality follows by induction: for a nonconstant q choose a variable belonging to a highest-degree monomial and write q=x_N q_1+q_0 after permuting variables. The polynomial q_1 is nonzero of degree d-1; at every setting with q_1=1 exactly one of the two values of q is one. Apply induction to q_1. The constant-one case is immediate.

Choose any YES y (e.g. the all-zero table) and let c=Psi(y). The fiber indicator
    F_c(x)=product_i (1+p_i(x)+c_i)
is a nonzero Boolean polynomial (F_c(y)=1), of degree at most sum_i deg(p_i) after multilinearization. Its support is contained in the non-NO set, since every input in the fiber is accepted by the same decoder. Thus 2^(N-deg(F_c))<=|E_S|. This proves (1). In fact use the sharper |E_(S-1)| if desired. QED.

Consequences at the small-threshold frontier:
- Any affine or linear deterministic synopsis, regardless of its decoder, requires b>=N-e_S=(1-o(1))N output bits. Equivalently, its kernel dimension is at most e_S; the all-zero fiber alone proves this simpler affine case.
- If b=N^o(1), at least one output has degree >=(N-e_S)/b=N^(1-o(1)). If each degree <=d, then b*d>=N-e_S. The statement is about the functions of all raw input bits represented by the FINAL state, not the degree of one transition as a function of its old state. A sequence of low-degree transitions can compose into a high-degree map.
- On ANY accepting transcript of a deterministic adaptive polynomial-query algorithm, sum of degrees of the actual queried polynomials >=N-e_S. Fix that transcript and multiply the equality indicators of its specified answers. Every input satisfying them follows that transcript, by induction through the deterministic query choices and stopping rule; the nonempty accepting fiber argument applies. No fixed number of paths is required. This includes degree-one parity queries of arbitrary length. The result does NOT hold for an arbitrary fixed accepting transcript of a bounded-error randomized algorithm: that transcript can contain NO inputs.

The theorem does not imply a physical tape-time lower bound, and in particular high algebraic degree does not imply superlinear circuit size: the AND of all N input bits has degree N and size N-1.

## 3. Ordinary non-affine gates and an oracle fan-in accounting variant

We use a standard multiplicative-complexity fact, with a short proof for completeness: if an XOR/AND/NOT circuit uses M binary AND gates, every single output has F_2 degree <=M+1. Regard the M AND outputs as formal auxiliary Boolean variables z_i in topological order. All remaining computations are affine in raw inputs and previous z_i; each z_i is a product of two such affine forms. Starting from an affine output, eliminate z_i in reverse order, multilinearizing over all still-present variables after each substitution. A monomial then contains z_i at most once, so substituting the product increases degree by at most one at that step. This proves the bound. In the full binary Boolean basis B2, every non-affine binary gate can be expressed using one AND and affine operations (its ANF is a*x*y+b*x+c*y+d); affine gates cost no ANDs. The same bound applies to the number M of non-affine binary gates.

Suppose Psi from Section 2 is computed by a shared B2 DAG with M non-affine gates, and its decoder is free. Compute F_c by one conjunction of its b equality bits, using at most b-1 additional ANDs for b>=1. The above argument gives
    M+b >= N-e_S.                                        (2)
Thus even sharing all intermediate computations cannot save more than b of the near-linear nonlinear gate budget in deterministic terminal compression. For an actual correct single-output ordinary Gap-MCSP circuit, its acceptance polynomial is nonzero and has support inside E_S, so directly
    M >= N-e_S-1.                                        (3)
This is an ordinary general-basis lower bound on the NON-AFFINE gate count (even if XOR and other affine gates are free). It is close to linear, not superlinear. No priority claim for this immediate consequence of the standard degree bound.

More generally take a deterministic acyclic circuit with M ordinary non-affine gates and K arbitrary Boolean oracle gates of input arities b_j, and suppose it solves the promise. On a fixed YES y, freeze each oracle output to its actual value at y. The resulting ordinary circuit computes all oracle-input bits and the final output using at most M non-affine gates. Form the conjunction of the equality indicators that every one of the sum b_j oracle-input bits equals its value at y, and that the frozen-circuit final output is one. This is nonzero at y and its support lies inside the accepted inputs of the ORIGINAL oracle circuit: topological induction verifies that every oracle gate sees exactly the recorded input and hence really returns the recorded output. Therefore the degree argument gives
    M+sum_j b_j+1 >= N-e_S.                              (4)
For multiple-output oracle gates the same proof uses fixed output vectors. It does not charge the internal computational complexity of an oracle or prohibit many short oracle calls. It is only a total fan-in plus nonlinear-gates lower bound, again near-linear. If final output is itself an oracle output, the constant frozen output check can be omitted. This is not a solution of the locality barrier.

## 4. One terminal query randomized fingerprint algorithm

This construction applies to the parameter-known one-way input model (m and s supplied in a short initial header, or fixed for each input length). We explicitly do not assume that an unannounced stream length can be learned in advance. For fixed s(m), the header can specify m and the machine can calculate s; its small cost does not affect this stated model. This is not a claim of a new uniform algorithm for the exact unheadered CHMY input convention.

Let D_s be an explicit integer upper bound on log2 |E_s| (use the round-35 count or even the looser round-32 count). For error epsilon in (0,1/2) take
    k=D_s+m+ceil(log2(2/epsilon))+2.
Thus k=O(s log(m+s)+m+log(1/epsilon)), and in the intended regime k=N^o(1) at constant epsilon.

Work over F=F_(2^k), choose alpha uniform in F, and read the N-bit truth table x in lexicographic order. Maintain its polynomial fingerprint
    H_alpha(x)=sum_(i=0)^(N-1) x_i alpha^(N-1-i).
Horner updates H<-alpha*H+x_i need only field multiplication and addition. For every fixed x!=y the difference is a nonzero polynomial of degree <=N-1; by the root bound
    Pr_alpha[H_alpha(x)=H_alpha(y)] <= (N-1)/2^k.
After reading the entire stream, ask ONE oracle question:
    Is there a Boolean circuit C on m variables with <=s gates such that
    H_alpha(TT(C))=H_alpha(x)?
Accept iff yes. All YES always pass, and for any NO (indeed any x not in E_s), union bound over all easy tables gives false acceptance probability <=|E_s|*(N-1)/2^k<=epsilon/2. This is worst-case over inputs, not only uniform random NO.

Implementation in the parameter-known single-work-tape model: represent the field by an irreducible binary polynomial of degree k. It can be supplied as length-dependent setup data, or a uniform randomized setup can sample monic degree-k polynomials and check irreducibility in poly(k) time by modular squaring and polynomial gcd. The standard count of monic irreducibles is at least 2^k/(2k) for all sufficiently large k (handle the finite small k separately). Sample O(k log(1/epsilon)) candidates, failing with probability <=epsilon/2; on setup failure the machine can accept, preserving one-sided error. Use schoolbook polynomial multiplication/reduction on O(k) bits, or a polynomial-time bit algorithm simulated on the one work tape with polynomial overhead; every update and setup takes poly(k,m) time and at most poly(k,m) work bits. The stream is one-way and may pause during these updates. A counter of m+1 bits suffices to count the promised N input positions. Consequently the deterministic arithmetic between random choices and the one terminal oracle call costs N*poly(k,m) time and poly(k,m) space. At s=2^sqrt(m) and constant epsilon, this is N^(1+o(1)) time. The oracle query includes m, unary s, the irreducible polynomial, alpha and the final k-bit hash, hence has O(k+m+s)=O(k) bits in this regime. The oracle answer is not charged as ordinary computation. No free intermediate oracle calls are needed.

### A fixed complexity class for the final query

The final query language is in NP^ParityP (NP with an oracle for the class usually denoted by the circled-plus P, or the parity-SAT complete problem). Indeed guess a size-s circuit C. For each field-coordinate bit j of the sum, the bit is the parity over all m-bit addresses i of the Boolean predicate
    C(i) AND bit_j(alpha^(N-1-i)).
Repeated squaring calculates the field power in time polynomial in m,k; C(i) is computable in time polynomial in its description. Thus a parity oracle evaluates the j-th bit using a machine that guesses precisely the m address bits and accepts iff this predicate is one. Verify all k bits against the stored fingerprint using polynomially many parity queries. The unary size bound ensures the guessed description has polynomial length in the local query. Irreducibility and circuit encoding validity can be checked in polynomial time. This establishes the class upper bound for a single uniform oracle language across all parameters.

Do NOT replace this with an NP verification claim. For example at alpha=1, one coordinate of the fingerprint of a supplied circuit is the parity of its satisfying assignments, a ParityP-complete verification subproblem. This observation is for the general supplied-circuit verification problem, not a hardness result for the existential terminal oracle on the restricted reachable states. The lower bound for the verifier alone need not imply hardness of its existential projection, or of another solver. Also P=NP is not known to collapse ParityP to P, so the present oracle upper bound does not establish a new P=NP conditional ordinary-time simulation. It is a concrete refinement of locality with a potentially stronger oracle, not a replacement for MMW's magnification implication.

For any fixed NO distribution Q and any YES distribution P, fix a field and average the NO error over alpha. There is one alpha with average Q error <=epsilon/2 while all P inputs are accepted. This gives a deterministic length-dependent choice of short fingerprint plus one oracle (not a uniform ordinary machine without advice). Thus a distributional lower-bound strategy that still tolerates this terminal oracle model cannot separate even arbitrary YES and NO distributions. As in CHMY's known locality barrier, the hard computation is inside the oracle, but here the entire access to it can be deferred to one query after scanning. Priority for this application of classical polynomial fingerprints is unverified.

## 5. A complementary lower bound on short one-sided linear fingerprints

Randomness circumvents (1) because different seeds may have different false positives, but there is still a necessary condition for a linear-sketch approach with one-sided error. Suppose a linear map A:F_2^N->F_2^b has rank r. Every vector in its image has a preimage of Hamming weight <=r: choose r independent columns forming an image basis and express the vector in that basis.

Round 33 gave a standard sparse-support circuit upper bound: any m-bit function with at most h positive addresses has size O(m+h*(1+m/log2(h+2))). With s/m->infinity and log s->infinity, at s=ceil(2^sqrt(m)) choose
    h=floor(c*s*log2(s)/m)
for sufficiently small absolute c. Then log h=(1-o(1))log s, so the synthesis bound is <=s for sufficiently large m. Consequently for EVERY rank-r<=h linear map,
    A(E_s)=image(A).
The same holds for affine maps with the natural translation. Any decoder which must accept all YES from the summary alone must then accept EVERY input for that map. For a randomized one-sided scheme, on the finite cube almost every seed is correct on all YES simultaneously; if every such seed's rank is <=h, it accepts all NO as well. More quantitatively the probability of rejection of any NO is at most the probability that the random map has rank >h. Thus a useful one-sided linear fingerprint needs rank >h on a nonnegligible fraction of seeds, and length >h. In the chosen regime h=Theta(s/sqrt(m)). This does not match the O(s log s) fingerprint upper, and does not rule out nonlinear or two-sided randomized synopses. It is a direct sparse-synthesis lower bound on linear (not just coordinate projection) sketches, allowing arbitrary global parity rows.

## 6. Negative control for the previous simultaneous-cut entropy witness

Round 35's common equality submatrix uses periodic tables with shared period P=Theta(s log s)=N^o(1). Its restricted promise contains YES tables of that period and NO tables obtained by one interior splice of two different such tables. On the promise, with P supplied to the algorithm or computed from a known explicit length parameter, the distinction is exactly whether the complete input repeats the first P bits: any periodic YES does; a splice of different patterns whose two segments each contain a whole period cannot.

A single-work-tape machine can store the first P bits consecutively, then compare each subsequent block against them by a forward sweep. Return the work head to the beginning of the stored block between blocks, pausing the one-way input head. This costs O(N+P) time after setting up block markers; even a naive counter to mark P in O(P*poly(log P)) setup is N^o(1) at the chosen threshold. It uses O(P) work cells plus setup counters. The machine needs neither the exponentially large codebook of round 35 nor an MCSP oracle. It solves ONLY the equality-grid promise, not unrestricted MCSP on periodic or arbitrary tables. This is an explicit reason why the near-maximal state entropy at all the cuts does not force high update time, even on the one-work-tape model. No extrapolation to arbitrary address-permuted promises is asserted. As a related warning, the recent Li preprint already discusses efficient transports on equality grids; no priority claim for this elementary periodic test.

## 7. What remains and next decision

The present proofs bound deterministic low-degree summaries even with an arbitrary decoder, and ordinary non-affine gate counts close to N, but do not provide a superlinear ordinary lower bound. The randomized one-terminal-oracle construction proves that many intermediate hard computations are not intrinsically necessary if a stronger final oracle is free. The relevant open computation is now very precise: can the succinct fingerprint-consistency search (or some alternative terminal decision) be executed with few ordinary gates, and can one prove that every fast uniform machine must perform comparably expensive work? No such necessary representation theorem or reduction is proved. Do not infer from the parity-complete verifier that P!=NP, or that all solvers need parity counting. For the actual magnification goal, continue to prioritize a genuinely non-oracle-robust lower-bound method over extending deterministic polynomial-query or communication bounds beyond their useful range. B-prime remains closed, B secondary; both magnification lower-bound targets remain open.

Sources: MMW and CHMY (above); Li preprint abstracts/introduction (above); standard minimum weight of binary Reed-Muller codes, polynomial root bound, finite-field construction and parity counting; multiplicative degree bound (Schnorr, as summarized in Boyar/Find literature). The relevant standard counting/sparse synthesis premises were proved in rounds 33 and 35. Search records were checked this round; no exhaustive priority check, numerical experiment, formal proof assistant verification or independent human audit claimed.

## Auditor revision (2026-12-14, second AI audit, run 229)
Scope: whole file read; Sections 2 to 6 rederived. Not checked: the literature quotations of Section 1, the round-33 sparse synthesis lemma and the round-35 counting bound (both audited separately in run 227), the one-tape time accounting beyond a reading. No original text changed. No GAP and no ERROR found.
1. Section 5: MINOR: 's/m -> infinity and log s -> infinity' does not imply log h = (1 - o(1)) log s nor the bound <= s (control: s = m log2 m). The needed hypothesis is log m = o(log s); it holds at s = ceil(2^sqrt(m)), where the statement is used.
2. Section 4: MINOR: the count of irreducibles >= 2^k/(2k) holds for every k >= 1; the irreducibility check is Rabin's test (needs the prime divisors of k).
3. Section 4: MINOR: 'O(k + m + s) = O(k)' uses log2 |E_s| = Omega(s) (true, not stated). The stated k gives false accept <= eps/8.
4. Interface: the 'version for polynomial summaries' attributed to this note by round 37 Section 3 is not stated here; it follows from (1) applied to the stacked summaries.
5. Section 2: MINOR: the exact form of (1) has |E_(S-1)| (the non-NO set), as the proof remarks.

Tests: audits/scripts/audit_terminal_fingerprint_pass1.py. Details: audits/AUDIT_HARDNESS_MAGNIFICATION_TERMINAL_FINGERPRINT_ALGEBRAIC_FIBERS_CHATGPT.md. Verdict: second AI audit: no gap found, conditional on the cited results. Not PROVEN: AI audit only.
