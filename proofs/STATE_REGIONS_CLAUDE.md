# Beyond halving: state regions with a shared monotone skeleton (queue item 55)

## 1. Lemma SR (round 1139): the region structure
Let C be a circuit over {AND2, OR2, NOT} of size s with NOT gates g_1, ..., g_T in topological order, and let
z(x) in {0,1}^T be the vector of their outputs on input x. For z in {0,1}^T let C_z be the monotone circuit obtained by
replacing each g_i by the constant z_i (same skeleton, size <= s).
(a) C(x) = C_{z(x)}(x) for all x.
(b) If x <= y (coordinatewise) then z(y) <=_lex z(x) (lexicographic order, g_1 most significant).
(c) For every z, U_z = {x : z(x) >=_lex z} is a down-set; the regions R_z = {x : z(x) = z} are differences of
consecutive members of a chain of at most 2^T down-sets, and on R_z the function C agrees with the monotone C_z.
(d) Each U_z is decided by a circuit of size O(T s) (compare z(x) with z lexicographically using the NOT outputs).
Proof. (a) Substitution. (b) Induction on i: if z_j(y) = z_j(x) for j < i, the input of g_i is the same monotone
function of (input, z_1..z_{i-1}) evaluated at y >= x, hence >= its value at x, so z_i(y) <= z_i(x); the first index
where they differ therefore has z_i(y) < z_i(x). (c) From (b): x <= y and z(y) >=_lex z give z(x) >=_lex z(y) >=_lex z.
(d) Direct. []
This is the structural core of the Markov / Blais et al. decomposition. Halving arguments (Lemma D0) locate a large
subcube (a fixed assignment h on one half with all copies 0) inside a single region and read off a monotone circuit
there; F145 shows that any argument using one region on a subcube with r free variables loses log2 log2 n NOT gates.
## 2. Target (round 1139)
Find an explicit monotone f and a lower-bound argument against representations (a)-(d) with T >= log2 n - o(log log n)
that uses many regions at once: e.g. a family of hard critical pairs or hard sub-instances spread so that every chain
of <= 2^T down-sets (each computable in size poly(s)) leaves some region containing a hard sub-instance of size
omega(log n) bits on which C_z must be a monotone circuit of super-polynomial size. Counting alone fails (there are only
2^T regions but the regions are adaptive); the chain condition (c) and the shared skeleton must be used.
Bearing: direct.

## 3. Round 1140: tiny cases and alignment with the ChatGPT nested-cut criterion
Computation (experiments/s37/r1140_negsave.py, output r1140_out.txt; exact SAT minimisation, NOT counted as a gate):
all 30 classes of monotone functions on 4 variables and 40 sampled classes on 5 variables have L_1 = L_0 (no class with
L_1 < L_0; max L_0 = 7 in both). Negations save nothing at this size, so exhaustive tiny tests cannot probe the
region structure; item 55 must work with distributions/families, not small truth tables. Calibration.
Alignment. The ChatGPT notes proofs/CLIQUE_NESTED_CUT_RANK_BUDGET_CHATGPT.md (commit 41d5730) and
CLIQUE_GREEDY_BLOCK_HOSTS_CHATGPT.md (930bf20) (other surface) contain (i) the nested-cut form of Lemma SR (nested
monotone A_i with monotone H_i on the regions) and an exact alternating decomposition B_i, (ii) a distributional-chain
criterion: if f has a nested-cut decomposition with K cuts at size s, then for a chain P_1, N_1, ..., P_M, N_M of
distributions on alternating levels with one-sided monotone distinguishability d_S(P_i, N_i) <= eps_i and
d_S(N_i, P_{i+1}) <= eta_i, one has M <= K - 1 + K sum eps_i + (K-1) sum eta_i (related to Andrades' Lemma 3.1), with a
capacity bound M - 1 <= n + n sum eps_i, and (iii) a degree-capped greedy packing improving the HALF-CLIQUE deficit to
(6 + eps) log log n. Lemma SR (Section 1) is the circuit-level statement behind (i). This session adopts the
distributional-chain criterion as the working framework of item 55 (attribution ChatGPT) and works on the construction
problem it leaves open.
## 4. Round 1140: what a chain must look like (Lemma CH)
Lemma CH. In the criterion with K = 2^t cuts and M > 2K, some step must have eps_i < 1/(2K) (if all eps_i >= 1/(2K)
nothing is forced) [Auditor, run 64: this sentence is false as stated; the threshold is 1/K and it concerns the mean of the eps_i, see 'Auditor revision (run 64)' note 3]. If P_i and N_i are both product-like on a block of R^2 edge coordinates and agree elsewhere, then the
coordinate functions give eps_i >= max_e (P_i[x_e = 1] - N_i[x_e = 1]); so the two core distributions must have
per-edge marginals within 1/(2K) of each other in the direction P above N, i.e. density-matched cores (a slice-type
condition on the changed block), and every monotone small-subgraph count threshold must also fail to separate them at
level 1/(2K). For K ~ n / polylog n and cores on R = polylog vertices, this asks for planted-k-clique versus k-free
distributions on a polylog-size graph with equal edge densities that no poly(n)-size monotone circuit separates with
advantage polylog(n)/n.
Bearing: direct (turns the ChatGPT checkpoint into a concrete core-distribution problem for item 55).

## 5. Round 1141: block-by-block chains reproduce halving; overlapping transitions are necessary (Lemmas BB, PREC)

Lemma BB. In the distributional-chain criterion (ChatGPT, M <= K - 1 + K sum eps + (K-1) sum eta), take a block host with
N vertex-disjoint or edge-disjoint blocks and a chain in which each step P_i -> N_i -> P_{i+1} changes only block i
(previous blocks frozen at negative cores, the current block positive in P_i and negative in N_i, the next block turned
on in P_{i+1}). Then M <= N, and even with all eps_i = eta_i = 0 the criterion gives only K >= (M + 1)/2, i.e.
T >= log2 N - 1 NOT gates [Auditor, run 64: (2) with zero errors reads M <= K - 1, i.e. K >= M + 1 and T >= log2(N + 1); see note 4]: exactly the halving bound of Lemma D0 / R257. Proof. One step per block; (2) with zero errors. []
Lemma PREC (precision needed on a core). If the chain has M > 2K steps and eps_i <= 1/(2K) is needed for the forcing,
then for every coordinate e and step i, P_i[x_e = 1] - N_i[x_e = 1] <= 1/(2K) (coordinate functions are monotone of size
0), and every monotone statistic of size <= S on the changed coordinates has advantage <= 1/(2K). For a target
T = log2 n - o(log log n), K = n / polylog(n); with cores on R = (log m)^c vertices and n = C(m,2) this asks for
monotone indistinguishability at advantage 2^(-Theta(R^(1/c))) against monotone circuits of size 2^(O(R^(1/c))) on the
R-vertex core: a strongly exponential AVERAGE-CASE monotone bound on the core, beyond Rossman's 1/poly correlation; with
large cores R = m^eps the precision is polynomial but then the number of disjoint blocks is m^(2 - 2 eps) and Lemma BB
caps the gain at (1 - eps) log2 n.
Consequence. Beating halving through the criterion needs chains with overlapping transitions: about n / polylog(n)
steps in total, each changing polylog(n) coordinates that are reused across steps, with one-sided monotone
distinguishability polylog(n)/n per step (capacity M - 1 <= n + n sum eps). The natural CLIQUE instance is a "moving
clique" chain: P_i a graph with a unique k-clique Q_i, N_i = P_i minus one edge of Q_i, P_{i+1} = N_i plus one edge
completing a new clique Q_{i+1}; its per-step hardness is an average-case critical-edge statement (Amano-Maruoka edge
covers, Andrades Lemma 3.1 telescoping over clique/Turan distributions), i.e. exactly the line along which Andrades
announces (2 - o(1)) log m. Bearing: direct (rules out the block-by-block design; identifies the overlapping
critical-edge chain, where prior work is active, as the only route through the criterion).

## Auditor revision (2026-12-06, second AI audit, run 64)

Scope: whole file, Sections 1 to 5 (rounds 1139 to 1141; blob 593cea0498, commit 35ae05e). The criterion (2) of
proofs/CLIQUE_NESTED_CUT_RANK_BUDGET_CHATGPT.md, on which Sections 3 to 5 rest, was rederived (identity
sum B_i = r + f, inequality (1), telescoping): no gap found in (2) itself; the rest of the ChatGPT notes is not audited.
No original text was deleted; two bracketed annotations were inserted (Lemma CH, Lemma BB). Tests:
audits/scripts/audit_r1135_r1141_avg_regions.py (modes sr, ch) and audits/scripts/audit_r1140_negsave4.c.

1. Lemma SR: second AI audit: no gap found; (a), (b) and the cut formulas checked on 1500 random circuits (n <= 5,
   T <= 4, all 11196 pairs (circuit, z)). Strengthening of (d), which matters for Section 2 ("each computable in size
   poly(s)") and for the monotone cuts of the nested-cut form: the complement of U_z is computed by a MONOTONE circuit
   of size <= s + T, namely the skeleton C_z itself plus T gates. Let w_i(x) be the value at the input of g_i in C_z
   (all w_i are gates of the one monotone circuit C_z). Then
     z(x) <_lex z  iff  OR_{i : z_i = 1} ( w_i(x) AND AND_{j < i, z_j = 0} w_j(x) ).
   Proof. Let i be the first index with NOT w_i(x) different from z_i (before i the true run and C_z coincide, so
   z_j(x) = z_j for j < i and z_i(x) = NOT w_i(x)). If z_i = 1, w_i = 1 then z_i(x) = 0 < z_i; if z_i = 0, w_i = 0
   then z_i(x) = 1 > z_i. So z(x) <_lex z iff a first such index exists and has (z_i, w_i) = (1, 1). If so, every
   j < i with z_j = 0 has w_j = 1, and the right-hand side holds. Conversely, if the term of index i holds, then
   (z_i, w_i) = (1, 1) is a disagreement and no j < i with z_j = 0 is one, so the first disagreement has z = 1. []
   The backward recursion of CLIQUE_NESTED_CUTS_CHATGPT.md (F_i = w_i AND F_{i+1} if z_i = 0, w_i OR F_{i+1} if
   z_i = 1) computes [z(x) <=_lex z] with T extra gates on the same single copy of C_z (also checked). Hence the bound
   (t+1)(L_t + 1) of that note can be read as L_t + t: cuts and regional circuits share one skeleton per state.
2. Section 3. The n = 4 line was confirmed without a SAT solver and in a stronger form (audit_r1140_negsave4.c, 14 s):
   for all 166 nonconstant monotone functions on 4 variables the minimum size over {AND2, OR2, NOT} with ANY number
   of NOT gates, every gate counted, equals the monotone minimum; max L_0 = 7. The n = 5 line was not re-run (python-sat
   is not available to the auditor). MINOR (wording): in "NOT counted as a gate" the script counts each NOT gate as
   one of the s gates (it is not free); with free NOT gates the experiment would be a different one and has not been
   done. MINOR: the capacity bound M - 1 <= n + n sum eps_i needs the hypothesis that each N_i is dominated by
   P_{i+1} under a pointwise comparable coupling (as in the ChatGPT note); with that hypothesis: no gap found.
3. Lemma CH, first sentence: ERROR. "Some step must have eps_i < 1/(2K) (if all eps_i >= 1/(2K) nothing is forced)"
   is the converse of the ChatGPT remark "all eps_i <= 1/(2K) implies M <= 2(K - 1)" and is false: K = 64, M = 4K,
   all eps_i = 0.6/K, eta = 0 gives right-hand side of (2) = K - 1 + 2.4 K < M, so the criterion does force.
   Correct statement: (2) is violated only if K sum eps_i < M - K + 1, i.e. the MEAN of the eps_i is
   < 1/K - (K - 1)/(K M) < 1/K; so some eps_i < 1/K, fewer than half of the steps have eps_i >= 2/K, and if all
   eps_i >= 1/K nothing is forced. The rest of Lemma CH (coordinate functions give
   eps_i >= max_e (P_i[x_e = 1] - N_i[x_e = 1])) is correct; read "within 1/(2K)" as "within 2/K on more than half
   of the steps". The asymptotic conclusion (advantage polylog(n)/n for K ~ n / polylog n) is unchanged.
4. Lemma BB: MINOR (constant). With all errors zero (2) gives K >= M + 1, hence T >= log2(N + 1), not "(M + 1)/2,
   T >= log2 N - 1". The content of the lemma (M <= N, so a block-by-block chain can never force more than
   K = N + 1 states) stands.
5. Lemma PREC: same correction as note 3: "eps_i <= 1/(2K) ... for every coordinate e and step i" should read
   "eps_i < 2/K on more than half of the steps, and on those steps for every coordinate e". The orders of magnitude
   (2^(-Theta(R^(1/c))) on cores of (log m)^c vertices; at most m^(2 - 2 eps) edge-disjoint blocks on m^eps vertices,
   so (1 - eps) log2 n) were recomputed: as stated. Not audited: the references to F145, Andrades, Amano-Maruoka.
Second AI audit: Lemma SR no gap found; Lemma CH gap repaired (threshold corrected); Lemmas BB, PREC no gap found
after the correction of constants.


## 6. Round 1142: moving-clique chains, quantitatively (Lemma MC1, conditional statement C1142)

Chain. P_i: a graph G with a unique k-clique Q_i; N_i: G after a degree-preserving 2-switch that removes one edge ab of
Q_i (remove ab, cd; add ac, bd) and creates no k-clique; P_{i+1}: N_i plus one edge completing a new k-clique Q_{i+1}
(comparable coupling N_i <= P_{i+1}, so eta_i = 0). Edge counts and degree sequences of P_i and N_i coincide, so edge-count
and degree-threshold statistics have advantage 0 (without the switch, the edge-count threshold alone has advantage about
1/sd(|E|) ~ 1/m = n^(-1/2) per step, and degree thresholds about 1/m: fatal).
Lemma MC1 (random backgrounds cap the gain at Theta(log log n)). Let the background be G(m, p) (on the vertices outside
the planted structure, independent of Q_i). (i) Uniqueness of the k-clique needs p <= C m^(-2/(k-1)) (otherwise G(m,p)
has many k-cliques). (ii) The triangle-count threshold is a monotone statistic of size poly(m); its systematic shift
between P_i and N_i is about k - 2 (triangles through ab inside Q_i) while its standard deviation is about
m^2 p^(5/2) (Var of the triangle count in G(m,p) is dominated by pairs of triangles sharing an edge), so
eps_i >= c (k - 2) / (n p^(5/2)) for large m [Auditor, run 65: for a uniformly random switch the mean shift is (k - 2)(1 - p)^2 and the standard deviation is about m^2 p^(5/2) sqrt(1 - p), so eps_i >= c (k - 2)(1 - p)^(3/2) / (n p^(5/2)); same order only for p <= 1 - delta; see 'Auditor revision (run 65)' note 1]. (iii) The criterion forces only when K sum eps_i < M - K + 1, i.e.
K < c' n p^(5/2) / k. With (i), log2 K <= log2 n - (5/(k-1)) log2 m - log2 k + O(1); minimising the deficit
5 log2 m/(k - 1) + log2 k over k gives k ~ log m / log log m and a deficit Theta(log log n) [Auditor, run 65: the minimiser is k = (5 + o(1)) ln m; and the conclusion is established only for k = O(log m): for k >= (ln m)^3 the corrected triangle bound gives no cap, OPEN GAP, see note 2]. So moving-clique chains on
random backgrounds, already against the triangle statistic, cannot beat the halving deficit order Theta(log log n).
Proof sketch. (i) First-moment/second-moment for k-cliques in G(m, p). (ii) Standard variance computation for
triangle counts; the shift is deterministic given the planted clique; a threshold at the median of the P_i-distribution
gives advantage of order shift/sd. (iii) Telescoping in the criterion with all eps_i equal. []
Conditional statement C1142. Suppose there are k = k(m) -> infinity and a structured background (e.g. a random
subgraph of a balanced complete (k-1)-partite graph with a hidden partition, which has clique number < k at constant
edge density, so (i) does not force sparsity) such that a moving-clique chain of length M >= 2K exists with
one-sided monotone distinguishability eps_i <= C k^c / n against all monotone circuits of size S = poly(s). Then by the
criterion, CLIQUE(m, k) needs size > s with up to log2 n - c log2 k - O(1) NOT gates; for k growing slowly
(e.g. k = log log log m) this is log2 n - o(log log n), beyond every halving argument (F145) and beyond the known and
announced bounds (R257 and ChatGPT: log2 n - O(log log n); Andrades: (2 - o(1)) log2 m). Triangle statistics are
consistent with C1142 at constant density (shift k, sd ~ m^2). The hypothesis is an average-case monotone critical-edge
statement at precision about k/n: plausible for statistics on O(1) vertices (the only subgraph counts poly(m)-size
monotone circuits compute exactly when k = omega(1)), unproved in general. Bearing: direct (a precise target strictly
beyond the halving frontier, and a barrier for its random-background version).

## 7. Round 1143: structured backgrounds fail too (Lemma MC2, F150)

Construction (bookkeeping). Background B: random subgraph of density q of a balanced complete (k-1)-partite graph with
hidden parts. P_i = B_i + one intra-part edge xy (it completes k-cliques: x, y plus a rainbow (k-2)-clique in their
common neighbourhood, which exists w.h.p. for constant q and slowly growing k); N_i = P_i after the degree-preserving
switch removing xy and an inter-part edge cd and adding the inter-part edges xc, yd; P_{i+1} = N_i + a new intra-part
edge. Uniqueness is not needed by the criterion; N_i is k-free because it has no intra-part edge; eta_i = 0; the chain
length is about the number of inter-part non-edges, ~ n (1 - q). So the bookkeeping of C1142 works.
Lemma MC2 (codegree tail statistic). The intra-part edge xy has expected codegree m q^2 (k-2)/(k-1), an inter-part edge
m q^2 (k-3)/(k-1); the gap is m q^2/(k-1), i.e. g = Theta(q sqrt(m) / k) standard deviations. The monotone statistic
"some edge has codegree >= tau" (an OR over pairs of [edge AND threshold of common neighbours], size poly(m)), with tau
at the level where about one inter-part edge exceeds it, has advantage about the probability that the intra-part edge
exceeds tau, i.e. about n^(-1) exp(Theta(g sqrt(log n))) for g <= sqrt(2 log n), and Theta(1) for g >> sqrt(log n).
Since C1142 needs eps_i <= C k^c / n, this forces exp(Theta(q sqrt(m log n) / k)) <= C k^c, i.e. k >= Omega(q sqrt(m log m)
/ log k): the NOT-gate count log2 n - c log2 k is then about (1 - c/4 + o(1)) log2 n, far worse than halving.
Sparser partite backgrounds (q small) reduce g but bring back the triangle/uniqueness trade-off of Lemma MC1.
Simulation (experiments/s37/r1143_codegree.py, output r1143_out.txt; 5 trials each): intra-part codegree mean versus
inter-part mean/sd/max: m = 300, k = 4: 47.4 vs 25.0/4.3/42.2 (intra above the maximum in 4/5 trials); m = 600, k = 6:
126.2 vs 89.8/8.2/125.8 (3/5); m = 1000, k = 10: 218.6 vs 194.1/12.0/249.2 (0/5); m = 1000, k = 40: 238.4 vs 236.8/13.2/297.4
(0/5). The gap matches m q^2/(k-1) and is several standard deviations at moderate k, enough for the tail statistic to
reach advantages far above k^c/n.
F150. By Kolaitis-Promel-Rothschild almost all dense K_k-free graphs are (k-1)-partite, so dense structured backgrounds are
essentially of this type; together with Lemma MC1 (random backgrounds) the moving-clique chains through the
distributional criterion stay at deficit Theta(log log n) against simple statistics (triangle counts, codegree tails).
C1142 is refuted for partite backgrounds. Bearing: direct (negative).

## Auditor revision (2026-12-06, second AI audit, run 65)

Scope: Sections 6 and 7 (rounds 1142, 1143; blob e2887fab3a, commit b0e9ba9). No original text was deleted; two
bracketed annotations were inserted in Lemma MC1. Tests: audits/scripts/audit_r1142_r1147_chains_filters.py (modes
mc1, opt). Lemma MC1 is a proof sketch in the file and stays one: the laws of P_i, N_i for i >= 2 (after i - 1
earlier switches) and the rule choosing the switch (c, d) are not specified; the notes below concern step 1 with
a uniformly random background edge cd (ac, bd non-edges).

1. Lemma MC1 (ii): MINOR/GAP (shift and variance). T(P_i) - T(N_i) = codeg(a,b) + codeg(c,d) - codeg'(a,c) -
   codeg'(b,d) (codeg' in N_i). The clique vertices other than a, b are common neighbours of a, b with probability 1,
   of a, c (and of b, d) with probability p, of c, d with probability p^2, so
     E[T(P_i) - T(N_i)] = (k - 2)(1 - 2p + p^2) = (k - 2)(1 - p)^2,   not k - 2
   (simulation, 6000 samples each: m = 300, k = 12: p = 0.2: 6.36 +- 0.07 against 6.40; p = 0.5: 2.47 +- 0.11 against
   2.50; p = 0.7: 0.73 +- 0.09 against 0.90; k = 30, p = 0.9: 0.29 +- 0.04 against 0.28). The shift is not
   deterministic: its standard deviation is of order sqrt(m) p >> k; this does not hurt (second-order term
   m p^2 / sd(T)^2 << k / sd(T)). Var T = (1 + o(1)) (m^4/2) p^5 (1 - p) (simulation m = 200: p = 0.5: sd 3678 against
   3536; p = 0.9: 7070 against 6873), so the correct bound is
     eps_i >= c (k - 2)(1 - p)^(3/2) / (n p^(5/2)).
   For p <= 1 - delta this is the stated bound up to a constant; for p -> 1 it is much weaker.
2. Lemma MC1 (iii): MINOR (minimiser) and OPEN GAP (range of k). (a) 5 log2 m/(k - 1) + log2 k is minimised at
   k = (5 + o(1)) ln m with minimum log2 log2 m + O(1), not at k ~ log m / log log m (where the value is about
   6 log2 log2 m: still Theta(log log m), so the order is right; numbers in mode opt). (b) The formula of
   (iii) grows like log2 k for large k, which is what makes the minimum Theta(log log n). With note 1 the true triangle
   constraint is log2 K <= log2 n - log2(k (1 - p)^(3/2) p^(-5/2)) + O(1), and (i) allows p = m^(-2/(k-1)) =
   1 - (2 + o(1)) ln m / k for k >> ln m, where the deficit is (3/2) log2 ln m - (1/2) log2 k + O(1): O(1) for
   k >= (ln m)^3. So "random backgrounds cap the gain at Theta(log log n)" is established (at sketch level) only for
   k = O(log m), i.e. backgrounds of density bounded away from 1; for dense (complement-sparse) random backgrounds
   with k >= (ln m)^3 the triangle statistic gives no cap. Missing: a poly-size monotone statistic with one-sided
   advantage >= (log n)^c / n on P_i against N_i when the complement of the background is G(m, q), q ~ 2 ln m / k.
   Not repaired. The same overstatement is in F150 (FAILED_APPROACHES.md), OPEN_PROBLEMS.md ("Random G(m, p)
   backgrounds cannot work") and JOINT_MILESTONE_B.md (there correctly restricted to "random sparse backgrounds").
3. Lemma MC2: second AI audit: no gap found at the level of the computation claimed (expected codegrees
   m q^2 (k-2)/(k-1) and m q^2 (k-3)/(k-1), g = q sqrt(m)/k up to the factor (1 - q^2)^(-1/2), Gaussian tail
   n^(-1) exp(g sqrt(2 ln n) - g^2/2), the condition k >= Omega(q sqrt(m log m) / log k), NOT count
   (1 - c/4 + o(1)) log2 n: recomputed). The simulation table agrees with experiments/s37/r1143_out.txt (not re-run).
   MINOR: "Sparser partite backgrounds ... bring back the trade-off of Lemma MC1" is not argued.
4. F150: MINOR (scope). What is shown is a statement about two families (G(m, p) with p <= 1 - delta, sketch; random
   subgraphs of a balanced hidden complete (k-1)-partite graph with one intra-part edge). Kolaitis-Promel-Rothschild
   is a statement about the uniform measure on K_k-free graphs and does not restrict the backgrounds a designer may
   choose (unbalanced parts, codegree-corrected backgrounds); "C1142 is refuted for partite backgrounds" should read
   "for uniformly random subgraphs of balanced hidden partite backgrounds".
Second AI audit: Lemma MC1 OPEN GAP (range k >= (ln m)^3; constants corrected); Lemma MC2 no gap found.
