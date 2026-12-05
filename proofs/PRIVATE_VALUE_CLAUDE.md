# Private-value supports (queue item 30, from round 962)

C962: if every support cell of a 3-tensor has a private value (a coordinate value used by no other cell), is
Q = nu(supp) over every field? Q >= nu always (every matching is induced). Known Q <= nu: characteristic 2 (R226), all
private values in one coordinate ([Sub] Theorem det / R119), every value in at most two cells (R143). Open core: C572 for
graph tensors T_G of maximum degree 3 when 2 is invertible.

## Round 963: exact decomposition model
r963_gfp.py (experiments/s24). A restriction of T_G to <q> is a decomposition <q> = sum_e x_u (x) x_v (x) c_e (factors
ordered by the colours of u, v and the remaining colour), x_w in F_p^q per vertex (possibly zero; first nonzero entry
normalised to 1 by rescaling c_e), c_e in F_p^q free per edge (round 609). One-hot SAT encoding over F_p (products and
running sums mod p), S_q broken by sorting the first vertex vector.
Sanity: triangle Q = 1 (F3, F2), path P3 Q = 1, C5: Q >= 2 true and Q >= 3 false over F3 (Q = nu = 2).
Prism C3 x K2 (cubic, nu = 3, 9 edges, parts of size 5): over F2, Q >= 4 false in 1.4 s (as R226 predicts); over F3,
Q >= 4 undecided after 440 s (5172 variables). The model with this symmetry breaking is too slow at q = 4 over F3.
Next: stronger normalisation (the target torus and the S_q action on all vertex vectors, e.g. fix a maximum matching's
vertex vectors as unit vectors up to the residual group), or a proof of the pinning lemma for the prism.

## Round 964: numerical evidence over R
r964_lm.py (trust-region least squares on all vertex and edge vectors, real numbers, random starts): sanity checks
triangle q = 2 (best residual 0.707, no solution, Q = 1), C5 q = 3 (0.707, Q = 2), prism q = 3 (solution, residual
1.9e-11 after 3 starts). Prism q = 4: best residual 1.00 over 150 starts (459 s), i.e. the optimiser reaches a
restriction onto <3> and misses one diagonal entry; numerical evidence that Q_R(T_prism) = 3 = nu. (Block coordinate
descent r964_als.py is unreliable: it did not even find the q = 3 solution in 60 starts.) Over F3 still undecided.
pequalnp recheck: ede8eb3, 112143 paths, 0 name matches.
