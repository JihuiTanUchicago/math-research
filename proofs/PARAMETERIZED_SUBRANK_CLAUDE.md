# Queue item 35 (from round 983): parameterized complexity of order-3 subrank (C658)

## Question
Is deciding Q_F(T) >= k for order-3 tensors fixed-parameter tractable in k (time f(k) poly(n)), or W[1]-hard? Known:
XP over every finite field and over R (Proposition prop:fixedk (since round 990: Lemma lem:proj and Theorem thm:fptR) / R233: a witness lives in a k^2 x k^2 x k^2 coordinate
subtensor, time (n_1 n_2 n_3)^{k^2} times the cost of one bounded instance); W[1]-hard with ETH lower bound for unbounded
order (R210, Q(T_G) = alpha(G)); open at order 3 and 4 (C658). Why this item can produce a positive theorem: unlike (H_F),
both answers are plausible, and an FPT algorithm would be a theorem that does not require any lower bound on subrank of
specific gadgets beyond structure theorems that already exist.

## Route to FPT (plan)
1. Dichotomy from structure theorems: Chen-Ye (arXiv:2506.16132) bound the geometric rank of an order-3 tensor by a
   quadratic polynomial in its subrank over every field, and give upper bounds for partition rank (= slice rank at order
   3) in terms of subrank. Hence there is a function f with: Q(T) < k  =>  sr(T) <= f(k). So either sr(T) > f(k) (answer
   yes) or T has a slice decomposition with at most f(k) terms.
2. Algorithmic gap 1: decide sr(T) > f(k) or find a decomposition with <= f(k) terms in FPT time. Slice rank is NP-hard
   in general (BILPS), but for a fixed finite field and parameter s an FPT algorithm is plausible (compare Yang,
   arXiv:2405.11699, FPT for tensor rank over F_q); check the literature (Karam on minimal slice decompositions).
3. Algorithmic gap 2: given T = sum over f of terms in U_f (x) (other factors) with dim U_f <= s, decide Q(T) >= k in time
   g(s, k, q) poly(n). After a change of basis, T vanishes on K_1 x K_2 x K_3 with codim K_f <= s_f, i.e. every support
   cell has a coordinate among the first s_f in some factor f; the remaining freedom is three families of matrices
   (slices through the special coordinates), each of unbounded size. A kernelisation would compress these matrices to
   size h(s, k) without changing Q >= k (for instance by keeping only k^2 representative columns, using the projection
   lemma in each factor).
4. Alternatively W[1]-hardness: a reduction from multicoloured clique whose soundness can be checked on bounded-size
   subtensors (by the projection lemma every witness touches at most 3k^2 indices); the structure theorem in step 1
   shows that such instances must have slice rank at most f(k) when Q < k, which constrains the gadgets.
First step (round 983): the dichotomy in step 1 is recorded as a consequence of Chen-Ye, to be checked against the paper's
exact statement (the abstract states the partition-rank bound only qualitatively).

## Round 984: structure of the bounded-slice-rank case and a first FPT reduction
(Chen-Ye full text could not be read this round: fetching the arXiv HTML needs an approval that was not given; the
dichotomy remains as stated from the abstract.)
Normal form. If T = T_1 + T_2 + T_3 with T_f having its factor-f vectors in a subspace U_f of dimension s_f, then after a
change of basis in each factor supp T is contained in {i <= s_1} u {j <= s_2} u {l <= s_3}: every support cell has a
"special" coordinate in some factor. Q(T) <= s_1 + s_2 + s_3, so only k <= s matters.
Case s_2 = s_3 = 0 (T = sum_{a <= s} e_a (x) M_a, a space of s matrices of size n_2 x n_3). Over F_q this case reduces in
FPT time to a matrix-space problem: enumerate the q^{ks} choices of A in F_q^{k x s} (rows x_i); for each, put
N_i = sum_a A_{ia} M_a; then, by the witness characterisation, Q >= k with this A iff
  (KMW) there are y_1, ..., y_k in F_q^{n_2} such that the vectors N_i^T-images v_ij = N_i y_j satisfy: v_11, ..., v_kk are
        linearly independent modulo span{v_ij : i != j}
(the functionals z_l are then obtained by linear algebra). So FPT for this case is equivalent to FPT for KMW with
parameter k over F_q. KMW is a k-matrix generalisation of 'find a vector y with N y not in a subspace': for k = 1 it is
'N_1 != 0'; for k = 2 it asks for y_1, y_2 with N_1 y_1, N_2 y_2 independent modulo span{N_1 y_2, N_2 y_1}.
Open sub-question (KMW): is KMW FPT in k over F_q (n unbounded)? Random choice of y works with constant probability when
it works at all? Not in general: the condition is not open (W can have lower dimension at special y), but over F_q the
set of good y is a constructible set defined by rank conditions of bounded size; a Schwartz-Zippel-type argument on the
open stratum (rank W = r maximal among witnesses) would give a randomised FPT algorithm if the good set has density
bounded below by a function of q and k. To be examined next round.
General case. With all three s_f > 0 the factor-1 enumeration still applies to the special part U_1 only; the
non-special coordinates of all three factors interact through the 'cross' slices, so a further reduction is needed.

## Round 985: subrank over F_q is fixed-parameter tractable at every fixed order (R234)
Theorem (R234). Fix an order d >= 3 and a finite field F_q. Deciding Q(T) >= k for d-tensors over F_q (dense input,
dimensions n_1, ..., n_d) takes deterministic time q^{O(d k^d)} poly(n); a one-sided randomised algorithm with expected
q^{(d-1) k^d} trials of polynomial cost is immediate. In particular C658 has a positive answer at every fixed order over
finite fields (FPT in k and q), in contrast with W[1]-hardness at unbounded order (R210).
Proof. Let (A_1*, ..., A_d*) be a witness: (A_1* x ... x A_d*)T = <k>. For fixed A_2*, ..., A_d*, the map
A_1 -> (A_1 x A_2* x ... x A_d*)T is linear, so S_1 = {A_1 : (A_1 x A_2* ... )T = <k>} is an affine subspace of
F_q^{k x n_1}, nonempty (A_1* in S_1), cut out by k^d affine equations: a uniformly random A_1 lies in S_1 with
probability q^{-codim S_1} >= q^{-k^d}. Given such A_1, (A_1, A_2*, ..., A_d*) is again a witness, and the same argument
applies to A_2 with A_1, A_3*, ..., A_d* fixed. Continuing up to A_{d-1}, Pr[(A_1, ..., A_{d-1}, A_d*) is a witness] >=
q^{-(d-1)k^d}. Finally, given A_1, ..., A_{d-1}, the existence of some A_d is linear algebra: with
v_{i_1...i_{d-1}} = T(a^1_{i_1}, ..., a^{d-1}_{i_{d-1}}, .), A_d exists iff the k diagonal vectors v_{i...i} are
independent modulo the span of the off-diagonal ones (the rows of A_d are functionals vanishing on that span and dual to the
diagonal vectors). Derandomisation: each event "A_j in S_j" is "M x = b" for a consistent system of rank c <= k^d on
x in F_q^{k n_j}; for an eps-biased distribution on F_q^{k n_j} (support poly(k n_j, 1/eps), e.g. Alon-Goldreich-Hastad-
Peralta and its F_q versions), |Pr[M x = b] - q^{-c}| <= eps, so eps = q^{-k^d}/2 gives probability >= q^{-k^d}/2;
enumerate the product of the d - 1 supports.
Remarks. (1) The argument is specific to finite fields (random points of an affine subspace); over R only XP is known
(R233). (2) It improves R141 (n^{O(q r^3)}) and Proposition prop:fixedk (since round 990: Lemma lem:proj and Theorem thm:fptR) over F_q ((n_1 n_2 n_3)^{k^2} q^{3k^3}) for order 3
to q^{O(k^3)} poly(n). (3) It is consistent with NP-hardness questions: the exponent grows with k, and at unbounded order d
the bound q^{(d-1) k^d} is not FPT (R210). (4) It does not touch (H_F), which concerns growing k.
Check (experiments/s26/r985_fpt.py, F_2, random 3 x 3 x 3 and 4 x 4 x 4 0/1 tensors): k = 2: 25 decided instances, the
randomised test agrees with the exact SAT decision on all (24 yes, 1 no; at most 597 trials needed, theory bound
2^{16}); k = 3: the theory bound 2^{54} exceeds the 3000 trials used, so 17 yes-instances were not found (expected; no
false positives, which are impossible by construction).

Independent review of R234 (round 985, proofs/REVIEW_R234_AGENT.md): correct, no mathematical gap. Corrections applied:
(1) eps-bias over F_q: D is eps-biased if |E_D omega^{Tr(a . x)}| <= eps for all nonzero a; expanding 1[Mx = b] over
characters gives |Pr_D[Mx = b] - q^{-c}| <= (1 - q^{-c}) eps. (2) Constructions: Alon-Goldreich-Hastad-Peralta (Random
Structures Algorithms 1992) for F_2, Azar-Motwani-Naor (Combinatorica 18 (1998)) for Z_p (their bias notion differs by at
most a factor q, absorbed into eps); for q = p^s identify F_q^m with F_p^{sm} (trace characters are nonzero F_p-characters).
(3) Running time q^{O(d k^d)} (k n)^{O(d)}: FPT at each fixed d. (4) Codimension at step j is k rank(M_j) <=
k min(n_j, k^{d-1}) <= k^d, M_j the n_j x k^{d-1} flattening. (5) Rank analogue: J. Yang, arXiv:2405.11699 (FPT of CP
decomposition over finite fields) and follow-ups arXiv:2411.14676, arXiv:2502.12390; arXiv:2401.06857. Novelty is claimed
for the subrank result only; the random-completion step is elementary. Reviewer's empirical test (experiments/s26/
review_r234): the per-step probability is never below the bound and reaches exactly 2^{-8} for k = 2, n = 4 (n_j >=
k^{d-1}); planted k = 3 cases: per-step completion probability 2^{-9} (codim k n_1 = 9), pairs 6/2^18.

## Auditor revision (2026-12-05, second AI audit, run 49)
No statement changed. Note on round 984 (KMW): with M_a of size n_2 x n_3 the vectors are v_ij = N_i^T y_j (the text
writes N_i y_j). In the derandomisation of R234 only positivity of each step probability is used: some support point
lies in S_1, then some support point lies in S_2 for that A_1, and so on. Verdict: second AI audit: no gap found.
Details and tests: audits/AUDIT_PARAMETERIZED_SUBRANK_CLAUDE.md.

## Auditor revision (2026-12-20, second AI audit, run 307, pass 2)
No statement changed. Addition: the derandomisation of R234 can be made independent of the cited small-bias
constructions (Alon-Goldreich-Hastad-Peralta, Azar-Motwani-Naor; neither source was read by the auditor).
Lemma (auditor; a standard powering construction, proved here). Let q be a prime power, m >= 1, l >= 1, K = F_{q^l},
Tr = Tr_{K/F_q}, and D = {(Tr(y x^i))_{i = 0, ..., m-1} : x, y in K}, a multiset of q^{2l} points of F_q^m. Then D is
eps-biased in the sense of the review paragraph above with eps = (m - 1)/q^l.
Proof. Let a in F_q^m be nonzero and P_a = sum_i a_i X^i, a nonzero polynomial of degree < m. For the point of D given
by (x, y), a . point = Tr(y P_a(x)) by F_q-linearity of Tr. If P_a(x) != 0, then y -> Tr(y P_a(x)) is a surjective
F_q-linear map K -> F_q, so its value is uniform on F_q when y is uniform on K, and the average over y of the
nontrivial additive character omega^{Tr_{F_q/F_p}(.)} of F_q is 0. If P_a(x) = 0 (at most m - 1 values of x) the
average over y has absolute value at most 1. Hence |E_D omega^{Tr(a . x)}| <= (m - 1)/q^l. QED.
Use. Take l minimal with q^l >= (m - 1)/eps; then |D| = q^{2l} < q^2 m^2/eps^2. With m = k n_j and eps = q^{-k^d}/2
this is |D_j| < 4 q^{2 k^d + 2} (k n_j)^2, and the product of the d - 1 supports has size q^{O(d k^d)} (kn)^{2(d-1)},
the bound stated in correction (3). An irreducible polynomial of degree l over F_q is found by exhaustive search among
q^l < q m/eps candidates. So Theorem R234 (deterministic part) holds without any citation.
Tests (audits/scripts/audit_r234_pass2.py, prime q only): the exact maximal bias equals (m - 1)/p^l in six of seven
parameter sets and is below it in the seventh; D meets every tested affine subspace with the predicted deviation.
Verdict: second AI audit: no gap found. Not done: the abstracts of arXiv:2506.16132 (Chen-Ye, plan of round 983, not
used by R234) and arXiv:2405.11699 (Yang) could not be fetched in this run. Details: audits/AUDIT_PARAMETERIZED_SUBRANK_CLAUDE.md.
