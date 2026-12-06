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
