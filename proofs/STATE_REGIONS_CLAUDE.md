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
nothing is forced). If P_i and N_i are both product-like on a block of R^2 edge coordinates and agree elsewhere, then the
coordinate functions give eps_i >= max_e (P_i[x_e = 1] - N_i[x_e = 1]); so the two core distributions must have
per-edge marginals within 1/(2K) of each other in the direction P above N, i.e. density-matched cores (a slice-type
condition on the changed block), and every monotone small-subgraph count threshold must also fail to separate them at
level 1/(2K). For K ~ n / polylog n and cores on R = polylog vertices, this asks for planted-k-clique versus k-free
distributions on a polylog-size graph with equal edge densities that no poly(n)-size monotone circuit separates with
advantage polylog(n)/n.
Bearing: direct (turns the ChatGPT checkpoint into a concrete core-distribution problem for item 55).
