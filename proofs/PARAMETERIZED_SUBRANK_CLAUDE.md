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
