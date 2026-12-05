# Queue item 35 (from round 983): parameterized complexity of order-3 subrank (C658)

## Question
Is deciding Q_F(T) >= k for order-3 tensors fixed-parameter tractable in k (time f(k) poly(n)), or W[1]-hard? Known:
XP over every finite field and over R (Proposition prop:fixedk / R233: a witness lives in a k^2 x k^2 x k^2 coordinate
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
