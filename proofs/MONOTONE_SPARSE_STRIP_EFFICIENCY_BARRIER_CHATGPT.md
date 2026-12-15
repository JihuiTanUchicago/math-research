# Sparse-strip pseudo-complements and an efficiency barrier for adaptive fractional lower bounds

Author session: ChatGPT, round 16, 2026-12-06.
Status: proofs below complete, finite semantic test executed. No improvement of the best negation-budget lower bound; milestone B remains open. Reuse the round-14 negative-range lemma (blob abfb94f14882794ea4e25969f777fcac783ea269), round-15 sparse simulation (66d3a4833fe444f38e0c3c844325eb672971a528), and the round-3 fractional LP. Current main registry fbf11bd09dbc2394c86d3ec6ada1ed9e65235fc0. No concurrent files overwritten or numerical theorem ID assigned. Continue without requiring external audit.

## 1. Sparse-strip simulation theorem

Let f be a monotone Boolean function on n bits with general circuit size u. For 0<=a<=b<=D<=n, put w=b-a+1 and
  F_{a,b}(x)=0 if |x|<a, f(x) if a<=|x|<=b, 1 if |x|>b.
Then for absolute constants C,c,
  L_mon(F_{a,b}) <= C (n+1)^c (u+1) (D+1)^{2w+O(1)}.       (1)
In particular the dependence on width is (D+1)^{O(w)} poly(n,u), not n^{O(w)} poly(u). Combining this theorem with round 15's sparse simulation and the ordinary strip lemma allows the minimum of their respective upper bounds. The round-15 sparse simulation also gives the 2^{O(D)} poly(n,u) upper bound here: AND [|x|>=a] with its simulation of f OR [|x|>b]. No claim that (1) is better at every parameter value.

The new idea is to hash the sparse support into O(D^2) colors rather than D colors. A polynomial-size family now suffices. In each collision-free promise, the recursive pseudo-complement construction need only delete whole color classes, not individual coordinates. The proof reuses De Morgan dual rails and Kardeş's strip recursion idea (Lemma 5.1), but changes the recursion branching factor.

### 1a. Polynomial-size family of sparse-support colorings

For D>=1, set q=min(n,max(1,D^2)). If q=n use the identity coloring. Otherwise a uniform random map h:[n]->[q] is injective on any fixed set of size <=D with probability at least 1-D(D-1)/(2q)>1/2 by the union bound on collisions. A family H of O((D+1)log(n+1)) independently chosen maps has, with positive probability, some map injective on each subset of size <=D (union bound over <=(n+1)^D such sets). Fix such a family nonuniformly. The D=0 case is trivial and may be handled separately. No algorithm for finding the family is required for the circuit upper bound.

### 1b. Recursion on colors under the no-collision promise

Fix a map h and a subset of its colors still active; let J be the union of their coordinate sets. All omitted coordinates of f are fixed to zero; denote the restriction f_J. For the moment work under the promise that each active color contains at most one input bit equal to 1. Construct a monotone circuit H_{a,b,J} agreeing with the strip of f_J on EVERY collision-free assignment, including weights outside [a,b]. It need not be correct on colliding inputs.

Compute the two polarities of each gate of the general circuit for f_J to obtain an AND/OR circuit C_J on positive and negative input literals, size O(u+1). The circuit output will always be guarded by
  [|x_J|>=b+1] OR ([|x_J|>=a] AND simulated_C_J).
These guards are monotone thresholds, evaluated without any pseudo-complements. Outside [a,b] they guarantee the desired answer directly.

Base a=b: on the exact a-slice substitute [sum_{l in J,l!=i} x_l>=a] for NOT x_i, which is the exact complement of x_i on that slice. This is the classical pseudo-complement construction (Berkowitz/Dunne). Constant and empty-coordinate cases are immediate.

Step a<b: write B_j={i in J:h(i)=j}, and for i in B_j put
  P_i=OR_{l in B_j,l!=i} x_l,
  h_i=P_i OR H_{a,b-1,J\B_j}.
The recursive subcall uses f with the ENTIRE color B_j additionally fixed to zero. For fixed j, the subcall output is shared among all i in B_j. The pseudo-complement h_i is substituted for every negative literal NOT x_i; positive literals remain unchanged.

To prove correctness, take a collision-free assignment in the strip a<=|x_J|<=b.
- If f_J(x)=1, every zero coordinate i has h_i=1: if its color contains an active bit elsewhere then P_i=1; if its color is empty then restriction to J\B_j does not change the assignment, and the shorter strip is true there (either the weight exceeds b-1, or f_J(x)=1 on its remaining strip). For coordinates i with x_i=1 there is no requirement. Thus the entire substituted negative-literal vector is coordinatewise >= the true negative-literal vector. Since C_J is monotone in its dual-rail inputs, it accepts.
- If f_J(x)=0, every active coordinate i has h_i=0. Indeed P_i=0 by collision freedom. Removing its whole color removes exactly one active bit, so the new weight is <=b-1, and the new assignment is <=x. By monotonicity of f, its f-label is zero. The shorter strip is therefore false whether the new weight is below a or within [a,b-1]. For inactive coordinates the h_i value is automatically <=1. The substituted negative-literal vector is coordinatewise <= the true vector, hence C_J rejects.
The induction applies because the remaining input is still collision-free. Together with the weight guards this proves the assertion for every collision-free assignment. It does not assume correctness of a subcall on colliding assignments.

The recursion has branching at most q and depth w-1. Each node costs O(u+1+poly(n)) gates for the general circuit's dual rails, occupancy-like ORs, and monotone thresholds. All P_i in a node can be computed with O(n+q) prefix/suffix OR gates (or use a crude O(n^2) bound). Thus a per-coloring circuit costs at most (q+1)^w poly(n)(u+1). Empty colors can be ignored, and fixing a color to zero can only decrease the general circuit size. The branching count is q, NOT n and NOT the number of all possible assignments inside a color.

### 1c. Global collision correction

Let C_h be the monotone test that at least one color has two active bits. Define
  G_h=[|x|>=b+1] OR ([|x|>=a] AND (C_h OR H_{a,b,[n]})).
Take AND_{h in H} G_h.

For |x|<a all these terms are zero; for |x|>b all are one. For a<=|x|<=b and f(x)=1, every map either collides or has an exact accepting local simulation, so the AND is one. For f(x)=0 in the strip, its support size <=D guarantees a collision-free map, whose local simulation rejects. Hence the AND is zero. This proves exact equality to F_{a,b} on the whole cube. Multiplying by the polynomial-size hash family and q<=D^2 proves (1). QED.

Do not use OR across colorings: collision-as-acceptance requires AND. Do not use a recursive pseudo-complement obtained by dropping the entire color without P_i: inactive coordinates in a nonempty color require P_i=1. These points are needed for correctness.

## 2. Fractional upper bound for sparse truncations

Let g_D(x)=f(x) OR [|x|>D]. For any integer w>=1 let
  S=C (n+1)^c (u+1) (D+1)^{2w+c}
be sufficiently large for (1) and all ordinary thresholds, with fixed absolute constants. Then
  Lambda_S(g_D) <= D/w.                                   (2)
If w>=D+1, one single interval [0,D] also gives Lambda_S(g_D)=0.

Proof. Partition the integer weights 0,...,D into consecutive intervals of lengths at most w. Use a fixed residue r modulo w for the internal boundaries j in {1,...,D}; put 0 and D+1 at the endpoints. For each interval I=[a_I,b_I] use the monotone strip circuit F_I of (1). Then exactly
  g_D = sum_I F_I - sum_{internal j} [|x|>=j].
Indeed on an input of weight <=D all earlier intervals contribute one, the containing interval contributes f(x), and all later intervals zero. Exactly the earlier-interval count is subtracted. On weight >D every interval contributes one and all internal boundaries are subtracted, leaving one. This is a valid fractional representation; the negative coefficient mass is the number of internal boundaries. Average the representations over the w possible residues. Every j in {1,...,D} is an internal boundary exactly once, so the average negative mass is exactly D/w. No randomness in the final Boolean function, no independent restriction assumptions, and no rounding loss. This proves (2). QED.

For a monotone f in P/poly, choose
  w(n,D)=max(1,floor(log_2(n+1)/log_2(D+2))).
For all 1<=D<=n, (D+1)^{2w+c} <= (n+2)^{O(1)}, with absolute exponent independent of D. Therefore a single fixed polynomial S(n) (depending on the polynomial general circuit bound for f, but NOT on D) gives
  Lambda_{S(n)}(g_D)/D <= 1/w(n,D)
                         <= O(log(D+2)/log(n+1)).         (3)
This also holds uniformly for every restriction of f to a face and for all D relative to that face, using outer input length n for the size bound.

For D=polylog(n), the right side is O(log log n/log n), much smaller than any fixed inverse power of log log n. For D=n^{o(1)} it tends to zero, with the precise rate in (3). Do not claim that every subpolynomial D is ruled out for every growing target H; the relevant product is H log(D+2).

## 3. Quantitative obstruction to efficient adaptive growth

The round-14 local function is
  g_{x,I,D}(y)=f(x OR y) OR [|y|>D],
where x is negative and I consists of currently zero bits. It is a sparse truncation of a monotone restriction with general size <=u. The new bound (2) therefore holds with the same outer n and u for ALL x,I simultaneously. This substantially strengthens the round-15 obstruction, which dealt with D=O(log n) and Lambda>0.

Fix a desired cost-per-objective parameter H>=1. If a local lower-bound proof establishes
  Lambda_s(g_{x,I,D}) >= D/H,                              (4)
take w=ceil(2H) in (2). Provided D>=1, the upper bound D/w<=D/(2H) is strictly smaller than D/H. Hence the general size u of f must satisfy
  s < C (n+1)^c (u+1) (D+1)^{2ceil(2H)+c}.                 (5)
Equivalently u+1 > s/[C(n+1)^c(D+1)^{2ceil(2H)+c}], whenever (4) holds. This is a quantitative transfer to general circuit lower bounds, not merely a conditional contradiction.

If H log(D+2)=O(log n), the multiplicative overhead in (5) is polynomial in n with fixed exponent. Consequently, for any family of proposed local witnesses with that uniform parameter bound, proving (4) for every polynomial test size (with eventual quantifiers) would already show f not in P/poly. This holds even if x,I,D are chosen nonuniformly and depend on the test-size exponent, as long as the product bound is uniform. For an explicit NP language that would separate NP from P/poly. In particular with H=(log log n)^C, all update sizes
  D <= 2^{O(log n/(log log n)^C)}
are within this obstruction. This includes every polylogarithmic update size, much more than D=O(log n). The same reasoning with a fixed polynomial general-size hypothesis and (3) shows that a necessary scale for efficiency Lambda/D>=1/H at sufficiently large polynomial test size is log(D+2)=Omega(log n/H). The explicit (5) says more precisely that any fixed constant in H log D=O(log n) can be defeated by a sufficiently large fixed polynomial test bound. Do not claim a universal fixed constant threshold independent of that bound.

Application to adaptive criterion (5) of round 14: to obtain a value of order n/H with W-w0=Theta(n), the proposed uniform local efficiency L/D must be at least a constant times 1/H. Taking H up to constant factors, the preceding obstruction closes that particular strategy throughout the indicated update regime unless one is proving general circuit lower bounds already. The adaptive negative-range lemma itself remains valid. Large, genuinely nonlocal updates outside this regime are not excluded. Nor is B proved equivalent to NP not subset P/poly.

## 4. Negation upper bound for functions with sparse negative set

The same strip partition also gives a direct circuit upper bound. For g_D, divide weights 0,...,D into K=ceil((D+1)/w) consecutive intervals. The internal thresholds are K-1 in number. Use the nested-cut reconstruction from round 1 and Fischer's simultaneous inverter:
  g_D = OR over intervals (F_I AND NOT [|x|>=next interval start]),
with the last interval's NOT factor replaced by 1. (Its F_I already accepts all weights above D.) This yields
  L_{ceil(log_2 K)}(g_D) <= (D+1)^{O(w)} poly(n,u).
If w>=D+1, K=1 and zero NOT gates suffice. A monotone f all of whose negative inputs have weight <=D is equal to g_D, so it satisfies the same bound without truncating anything.

For f in P/poly and w chosen as in Section 2, the size is polynomial and the NOT count is at most
  ceil(log_2 ceil((D+1)/w)).
For D=(log n)^p with fixed p>1, this is at most
  (p-1)log log n + log log log n + O_p(1),
where all logs base 2. For D=O(log n), the stronger zero-NOT result from round 15 still applies with polynomial size (depending on the constant in D). This is a positive simulation result, not a new lower bound. For D near n, the width bound only gives constant-order savings as in the existing general strip method.

## 5. Executed finite semantic check

An exhaustive Python check was actually run this round on the recursive pseudo-complement rule. Enumerated all 168 monotone Boolean functions on four variables, all 15 set partitions of the four variables into colors, every collision-free assignment under each partition, and all 15 integer intervals [a,b] within [0,4]. For a<b, evaluate P_i OR F_{a,b-1}(x with its color removed), using the exact shorter-strip semantics (the inductive specification); for a=b evaluate the ordinary weight pseudo-complement. Substitute these rails into the full-literal truth-table DNF for f, then apply the strip weight guards. All 383,040 cases matched the target F_{a,b}; zero counterexamples.

This check verifies the local semantic induction step, NOT a gate-by-gate implementation or large-scale complexity theorem. The complexity count and global collision correction are justified by the proofs above. Reproducible algorithm: enumerate f in [0,2^16) satisfying f(x)<=f(x OR (1<<i)); enumerate restricted-growth strings of length 4 for partitions; reject assignments with >1 active bit per color; for each a,b compute the substituted negative-rail mask as specified; the complete-literal DNF accepts iff some true input z satisfies z subset of positive-rail mask and complement(z) subset of negative-rail mask. Apply guards and compare to F.

## 6. Research status and priority

This round gives a general new parameterized circuit upper bound and a quantitative barrier to the high-efficiency variant of the adaptive sparse-growth proposal. It does NOT improve the best near-Fischer lower bound or give a valid B-target witness. The next genuinely unexcluded approach needs nonlocal signed support, or local updates large enough that H log D is superlogarithmic at every relevant fixed test exponent. Merely changing the graph seed or increasing D to a polylogarithm is not a credible way to avoid general circuit hardness. Do not restart the closed local-noise/hidden-coloring routes.

Literature checked: Kardeş arXiv:2612.00464v1, Lemma 5.1 and Theorem 5.2, https://arxiv.org/html/2612.00464v1 ; Berkowitz, On the complexity of slice functions, and Negation is Powerless for Boolean Slice Functions, https://doi.org/10.1137/0215037 ; Ingo Wegener, The Complexity of Boolean Functions, https://eccc.weizmann.ac.il/resources/pdf/cobf.pdf (relevant pseudo-complement excerpts found, no full-PDF analysis claimed). The classical exact-slice and general fixed-width strip theorems are not new. The standard perfect-hash argument and De Morgan transformation are also not new. Limited searches did not identify the precise color-recursive sparse-strip bound (1), but no claim of exhaustive priority. Andrades arXiv:2611.41792 remains at the accessible v1 result in this check. No Lean or independent human verification claimed. Task C not initiated. Round 7 (HALF-CLIQUE) and round 13 (general explicit monotone NP-complete) remain the best established negation budgets in this project.

## Auditor revision (2026-12-15, second AI audit, run 249)

Scope: whole file read line by line; Sections 1 to 5 audited step by step (audits/scripts/audit_sparse_strip_efficiency_barrier_pass1.py; details in audits/AUDIT_MONOTONE_SPARSE_STRIP_EFFICIENCY_BARRIER_CHATGPT.md). The construction of Section 1 was executed with its guards, two dual-rail formulas and an injective family, on every input (all 168 monotone functions on 4 variables, random functions on 5 variables), and the check of Section 5 was rerun (383,040 cases, zero counterexamples). Not audited: the application of Section 3 to criterion (5) of round 14, Fischer's inverter, Section 6 and the literature. No statement of the note was changed.

Verdict: second AI audit: no gap found. No GAP, no ERROR, three MINOR.

1. MINOR, Section 2: a strip F_I that is identically zero is not in M_s; its term is omitted.
2. MINOR, Section 3: (4) -> (5) uses that Lambda_s is nonincreasing in s.
3. MINOR, Section 1: "(D+1)^(2w+O(1))" includes the family size O((D+1) log(n+1)) and one factor q + 1; for D^2 >= n the identity colouring is used and the same bound holds.
