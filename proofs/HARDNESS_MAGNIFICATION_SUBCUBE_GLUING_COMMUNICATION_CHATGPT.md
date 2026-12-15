# Subcube gluing and a deterministic/randomized communication separation for Gap-MCSP

Author session: ChatGPT, round 34, 2026-12-06.
Status: proved a matching-order nonadaptive one-sided projection-oracle width/call-count tradeoff (using round 33), and a typical-partition communication separation D=Theta_beta(S), public-coin R=O(1), for the precise OPS gap and sufficiently small fixed beta. These are limitations/calibrations of communication and decomposition methods, NOT an ordinary superlinear gate lower bound. Read registry c3a7bb295a03926f2319efbc3b27814b79b504d6 and round-33 note 7a7bbaad829158c120a21741668b14adc28ea43e. No shared files overwritten or numerical theorem ID assigned. No changes to the separate automation.

## 1. Parameters and scope

Use N=2^m, S=ceil(N^beta), s=floor(S/(10m)), as in OPS (Hardness Magnification Near State-of-the-Art Lower Bounds, Theory of Computing 17(11), 2021, https://theoryofcomputing.org/articles/v017a011/), with sufficiently large m for each fixed beta. In Sections 4-5 assume 0<beta<=1/100. YES is L(f)<=s and NO is L(f)>=S (the proofs also work with >S). L is minimum gate count of an m-input Boolean function in the full binary basis B2 with constants. If a solver accepts all YES and rejects all NO it may behave arbitrarily on the promise gap. A communication protocol has unlimited LOCAL computation; only communicated bits count. It is not an ordinary small Boolean circuit implementation of those local operations.

We use a fixed encoding of all size-<=a circuits with
 D(a)=ceil(log2((a+1)(m+a+2)(16(m+a+2)^2)^a)).
There are at most 2^D(a) distinct tables. For fixed beta, D(s)=(beta/5+o(1))*S as an upper-bound expression (this is not a matching estimate on the number of distinct functions), and D(S)=(2beta+o(1))*S*m=o(N). Use round 33's sparse NO obstruction only with its stated hypotheses; the new arguments are otherwise self-contained except for the standard Shannon-Lupanov total-function synthesis upper bound.

## 2. Exact promise solver from fixed subcube consistency oracles

Partition the m input address variables into d prefix bits and m-d suffix bits. K=2^d. Write f_a for the restriction fixing the prefix to a, an (m-d)-variable Boolean function. Two elementary inequalities:
 max_a L(f_a)<=L(f)
 L(f)<=sum_a L(f_a)+3(K-1).
For the first, restriction fixes inputs to constants without increasing gates. For the second, use a binary tree of K-1 multiplexers, each of at most three B2 gates, selecting the proper restriction from the prefix bits. Gates of the restriction circuits can share their suffix inputs; duplicating circuits gives an upper bound without asserting additivity.

Take K to be the largest power of two <=5m. Then (5/2)m<K<=5m for large m, and Ks+3(K-1)<S since s<=S/(10m) and S grows exponentially in m. On the promise,
 GapMCSP[s,S](f) = AND_{a in {0,1}^d} [L(f_a)<=s].
Indeed YES satisfies every restriction. If every restriction has size <=s, their gluing has size <S, so f is not NO. Note that the individual exact consistency test on the whole subcube has precisely this semantics: a size-s extension on m variables restricts to a size-s circuit on the suffix, and a suffix circuit extends by ignoring the prefix. This is not a proof of a near-linear ordinary circuit for MCSP on the subcube, only an explicit oracle construction.

Matching order. Round 33 proved that any polynomial-size family of fixed raw-coordinate probes of width at most c_beta*N/m, with c_beta sufficiently small, admits a single NO input whose every projection has a YES extension. Thus any one-sided oracle on such a projection that accepts all YES must accept this NO, and the outer computation on the oracle outputs fails, regardless of its size. The subcube construction above has width q=N/K=Theta(N/m) and J=K=Theta(m). This shows the minimum maximum probe width, among polynomial-size fixed families of one-sided consistency oracles with no raw inputs to their outer computation, is Theta_beta(N/m).

At width q=O(N/m), also J=Omega(m) is necessary. Let T be the union of the probes. If N-|T|>D(S), among the 2^(N-|T|) tables that are zero on T there is one of complexity >S by counting. The all-zero YES and this NO have identical projections to every probe, hence identical outputs of any such oracle family. Therefore any correct system requires |T|>=N-D(S), so J*q>=N-D(S)=(1-o(1))N. In particular J=Omega(m), matching the construction. This coverage lower bound does not even require one-sidedness, but the maximum-width lower bound uses it. Neither bound applies to an outer circuit with free access to all raw inputs or to arbitrary adaptive local computations.

## 3. Gap consumption under gluing and cheap address routers

For any integer threshold u>=s with K*u+3(K-1)<S, a solver for GapMCSP on N/K bits with YES threshold s and NO threshold u (using NO complexity >=u) can replace the exact tests in Section 2. A YES global input restricts to YES; on a NO global input at least one restriction has L>u, so lies in local NO. A restriction in the gap can return anything. Thus, if Mloc(N/K;s,u) is the minimum ordinary gate count for that local promise,
 Mglob(N;s,S)<=K*Mloc(N/K;s,u)+K-1.
For K=Theta(m) this upper bound consumes the entire logarithmic promise gap: the ratio u/s can only be O(1) if u is chosen near its maximum S/K. This is an upper bound/reduction, not a general direct-sum lower bound. Contrapositively a superlinear lower bound on the wide-gap global problem yields a corresponding lower bound on the smaller, constant-gap local problem; the reverse implication does not follow. Independent high complexity of restrictions need not add up, because their optimal circuits can share subcomputations.

A general two-block version uses any fixed partition T,T^c of the truth-table coordinates. Let a(x) be the indicator of T on m-bit addresses. If L(a)+2s+3<S, then for every pair of labels on the two blocks that individually have size-s extensions, the glued full truth table has complexity <S. Construct it by evaluating those two extensions and the address selector a and applying one multiplexer. This proves deterministic communication cost at most two bits (including transmitting the output if required) for that partition: Alice and Bob each decide, with unlimited computation, whether their own partial labeling has a size-s extension, and accept iff both do. The result holds for all sufficiently low-complexity address selectors, including prefix cuts. It also shows why attempting to build a YES diagonal / NO off-diagonal fooling set on those partitions is impossible: a cross combination of the YES projections is never NO.

This is a locality obstruction for a particular communication model, not a theorem that all partitions or all circuit cuts have low deterministic communication.

## 4. A typical random address cut has deterministic communication Omega(S)

Now independently assign every truth-table address to Alice's set T with probability 1/2, otherwise to Bob. With high probability both sides have (1/2+o(1))N addresses; we do not condition on exact balance. We prove that with probability 1-exp(-Omega(N)) over T, the communication matrix of the GapMCSP promise contains an equality submatrix of order 2^Omega_beta(S).

Choose a power of two M=2^ell of order s log2(s+2), with sufficiently small constant depending on the absolute Shannon-Lupanov bound. Then ell<=m for large m, and every function on ell bits has a B2 circuit of size <=s: its worst-case upper bound is C*M/log2 M, and choose M small enough. M=Theta_beta(S). Greedily pack binary strings of length M with pairwise Hamming distance >=M/4. Deleting after each selected string all strings at distance <M/4 removes at most 2^(H_2(1/4)M+o(M)) strings, so there is a code of size >=2^((1-H_2(1/4)-o(1))M)=2^Omega(M). Interpret these strings as functions on the ell prefix bits and repeat each across all suffixes. Call the resulting set E. Every member is YES, log2|E|=Omega_beta(S) and at most M, and two distinct members differ on at least N/4 addresses.

For any distinct f,g in E define h_T to take f's label on T and g's on T^c. Over the random T, its labels on the set of disagreements are independent fair bits, while all other labels are fixed. Thus h_T is uniform among 2^dist(f,g) truth tables, and
 Pr_T[L(h_T)<=S] <= 2^(D(S)-dist(f,g)) <= 2^(D(S)-N/4).
Union over all ordered pairs of distinct codewords, at most 2^(2M), gives failure probability 2^(-Omega(N)) as M,D(S)=o(N). On a good T, f|T and f|T^c form a YES pair for each f in E, and every pair consisting of f|T and g|T^c for f!=g is NO. In particular the rows and columns in this submatrix are distinct (otherwise some off-diagonal combination would equal a YES table). This is a fully promised equality submatrix. Every deterministic accepting transcript rectangle can contain at most one of its diagonal entries. Any correct deterministic protocol therefore has at least |E| accepting leaves and communicates at least log2|E|=Omega_beta(S) bits in the worst case, up to an inessential additive constant depending on whether the output bit counts. The same lower bound applies to nondeterministic communication for certifying YES by a cover of 1-rectangles, not to general nondeterministic ordinary circuit gate counts.

Contrast with Section 3: a typical random address selector is itself too complex for the inexpensive splice. This is why the structured prefix partition and random partition can have radically different deterministic behavior.

## 5. Nevertheless typical random partitions have constant public-coin communication

The following positive upper bound uses the actual quantitative OPS gap 10m, not merely that s=o(S). It handles ALL promised input pairs for a fixed good random partition, not just the distribution of splices in Section 4.

### 5a. A typical partition separates far-apart easy functions on both sides

Put d0=ceil(0.43*beta*S). For any distinct size-<=s functions h,h' with dist(h,h')>=d0, the probability over T that they agree on all of T OR all of T^c is at most 2^(1-d0). Union bound over at most 2^(2D(s)) pairs shows that, with probability at least
 1-2^(1+2D(s)-d0)=1-2^(-Omega_beta(S)),
every two easy functions agreeing on either entire side differ globally in fewer than d0 places. Here 2D(s)=(0.4*beta+o(1))*S; for fixed positive beta the o(1) is eventually dominated by the strict 0.03*beta margin. This does not say every easy function is determined exactly by either side; nearby easy functions may agree on that side.

### 5b. Uniform sparse repair with a leading constant

Put d1=floor(0.93*beta*S). Any indicator of a set of at most d1 addresses has a B2 circuit of size at most
 b*d1+O(b*2^ell+m),
 where ell=floor(log2 d1)-2*ceil(log2 m), b=ceil(m/ell).
For all sufficiently large m (depending on beta), ell>=1. Partition the m-bit addresses into b blocks of length at most ell. Compute every equality predicate of every block with a shared binary prefix tree: all prefixes can be computed with O(2^ell) binary gates per block and O(m) input complement gates. For each of at most d1 selected addresses, conjoin its b equality predicates using b-1 gates, then OR all these conjunctions using at most d1-1 gates. This proves the stated bound, with leading coefficient b on d1 and no large implicit constant on that term. Empty support is constant zero. Since ell=beta*m-O_beta(log m), eventually b<=1/beta+2. Also 2^ell<=d1/m^2, so the overhead is o(S). For beta<=.01,
 b*d1+o(S) <=.93*(1+2*beta)*S+o(S)<.95*S+o(S).
Consequently changing at most d1 bits of ANY size-s truth table gives a table of complexity <S: XOR the original easy circuit with the sparse repair indicator (one B2 XOR gate). Indeed s=o(S), and the remaining multiplicative slack is constant. This is a quantitative use of the sparse DNF synthesis idea from round 33, with the leading term counted explicitly so it fits inside the narrow constants of the gap. The numerical constants are chosen for convenience and are not optimal.

### 5c. Communication protocol via Hamming-distance fingerprints

Fix a partition T satisfying Section 5a. On input f, Alice finds any size-<=s extension h_A of her observed labels, or reports that none exists. Bob similarly finds h_B. These are deterministic choices using unlimited local computation, e.g. exhaustive search for a lexicographically first circuit. If one does not exist, reject; a YES input cannot encounter this case. If both exist, compare the Hamming distance d=dist(h_A,h_B) by public-coin fingerprints:

- On a YES input f, h_A agrees with f on T and h_B agrees with f on T^c, and f itself is easy. The property of T gives dist(h_A,f)<d0 and dist(h_B,f)<d0. Thus d<2d0, which is <=.87*beta*S for large m.
- On a NO input with both extensions existing, f is obtained from h_A by changing only some coordinates of T^c where h_A and h_B disagree. If d<=d1, Section 5b would imply L(f)<S, a contradiction. Thus d>d1, in particular d>=.92*beta*S for large m.

There is a fixed multiplicative separation between the two distance regimes. For a single public random subset R of the N addresses, include each coordinate independently with probability p=1/(beta*S), valid for large m. Alice computes the parity of h_A on R; Bob computes that of h_B on R. Their parity bits differ with probability
 q(d)=[1-(1-2p)^d]/2.
This formula follows by taking the expectation of (-1) to the number of disagreements sampled. It is increasing in d. For d<=.87*beta*S, q(d)<= (1-exp(-1.74))/2+o(1); for d>=.92*beta*S, q(d)>=(1-exp(-1.84))/2-o(1). The two limiting constants differ by a strictly positive constant. A sufficiently large but ABSOLUTE constant number of independent repetitions, with a threshold strictly between these two constants, yields error at most 1/3 for each promised input by Hoeffding. The two local existence flags and all parity bits can even be sent simultaneously to a referee with the public random masks. Both computation and public randomness length are free in this communication model; no short seed or efficient local search is asserted. Thus the public-coin simultaneous-message communication cost, and hence ordinary bounded-error public-coin communication cost, is O(1). This upper bound holds for every input under the fixed good partition, not just on average over random partitions.

There is a matching-order deterministic upper bound O_beta(S) on such a good T: send Alice's existence flag and selected size-s circuit description (D(s) bits) to Bob, who computes his own extension and compares their exact truth-table distance to a threshold between the separated regimes. Bob can send the output bit if required. Thus, intersecting the high-probability good events from Sections 4 and 5a, for probability at least 1-2^(-Omega_beta(S)) over the random partition,
   D_comm(GapMCSP[s,S]) = Theta_beta(S),
   R_public(GapMCSP[s,S]) = O(1).
D_comm denotes deterministic two-party worst-case communication and R_public bounded-error public-coin communication. The separation is on the actual promise, with arbitrarily large NO complexity allowed, for all sufficiently large m and every fixed beta in (0,.01]. No conclusion for arbitrary adversarial partitions, private-coin simultaneous protocols, or efficient local computation. The equality restriction in Section 4 also shows nontriviality; a zero-communication deterministic solver cannot solve that submatrix. No asymptotic randomized lower beyond a constant is claimed.

## 6. Implication for shared gate accounting and next step

For a fixed ordinary circuit DAG, a partition of its vertices between two parties respecting the input partition induces a deterministic protocol: evaluate gates in topological order, transmitting each gate signal needed across the cut. Thus the deterministic lower bound of Section 4 forces Omega_beta(S) crossing wires in every such graph partition for typical T. However a small circuit may have Omega(N) wires across a random cut already; even a simple OR tree can do so for natural choices of vertex partition. This does not imply superlinear total gate count. Summing these bounds over cuts without a justified wire-multiplicity bound is invalid. The randomized communication upper bound is more decisive against attempts to make a large two-party information lower bound on typical cuts the main driver of a proof: even the entire promise can be decided with constant public communication if local computation is free. It does not imply a randomized small ordinary circuit, because the local consistent-extension search is potentially expensive.

The subcube oracle solver exactly matches the round-33 obstruction up to constants, and the cheap-selector lemma rules out direct deterministic fooling sets on those cuts. Together the results indicate that treating local computations as arbitrary black boxes and charging only their interface information does not address the OPS ordinary-gate frontier. Do not claim a universal communication barrier: partitions outside the two classes, or models charging the local algorithms themselves, may behave differently. Nor does a communication lower bound for a particular partition imply the unrestricted circuit lower bound needed for magnification.

The next useful target is a computationally bounded communication/circuit simulation that accounts for the actual complexity of the local extension search, or a different established magnification frontier with a more tractable explicit model. No general lower bound on that search has been established here. Avoid another long sequence of increasingly elaborate restricted-model bounds without a reduction to the main target. B-prime remains closed; B is secondary; the main superlinear magnification target is open.

Literature search this round: Chen et al., Beyond Natural Proofs: Hardness Magnification and Locality, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2020.70 ; Cheraghchi, Kabanets, Lu, Myrisiotis, Circuit Lower Bounds for MCSP from Local Pseudorandom Generators, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2019.39 ; Cheraghchi et al., One-Tape Turing Machine and Branching Program Lower Bounds for MCSP, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2021.23. Search results/abstracts checked, no claim to have audited their full proofs. Standard Shannon-Lupanov synthesis, error-correcting code packing, deterministic rectangle argument, parity fingerprints, union bounds and sparse DNF synthesis are not novel. The precise combined statements above are proved in the note; their academic priority has NOT been exhaustively verified. No independent formal verification or numerical experiment claimed.
## Auditor revision (2026-12-15, second AI audit, run 241)

Scope: whole file read line by line; Sections 1 to 5 and the first paragraph of Section 6 audited step by step and rederived by hand, with tests (audits/scripts/audit_subcube_gluing_communication_pass1.py: the parameter inequalities with exact integers for beta = 1/100; the sparse indicator circuit of Section 5b built gate by gate; the multiplexer tree and the two-block splice; the greedy code; uniformity of the random splice; the fingerprint formula q(d) exactly). Not audited: the last two paragraphs of Section 6, the literature paragraph. Cited and not read: OPS, the Shannon-Lupanov bound. Verdict: second AI audit: no gap found, conditional on the Shannon-Lupanov bound (Section 4) and, for the width lower bound in Section 2 only, on round 33, Section 4. No statement was changed; the following remarks are added (details: audits/AUDIT_HARDNESS_MAGNIFICATION_SUBCUBE_GLUING_COMMUNICATION_CHATGPT.md).

1. Section 1: for large m one has D(s) <= (beta/5) S without the o(1).
2. Section 3: "NO complexity >= u" and "> u" are both covered (the proof gives a restriction with L > u).
3. Section 4 does not use beta <= 1/100.
4. Section 5b: explicit size b d1 - 1 + b 2^(ell+1) + m. "Sufficiently large m" is large: for beta = 1/100 the inequality b <= 1/beta + 2 first holds near m = 250000.
5. Section 5c: on YES inputs d <= 2 d0 - 2; the absolute number of repetitions given by Hoeffding is about 31500.
6. Section 6: "crossing wires" means vertices (inputs or gates) whose value crosses the cut.
