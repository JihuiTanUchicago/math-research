# R034 generalization, step 3: fixed-pure-seed obstruction

For p=11,13 fix the original pure parts F=y_0 z_1 and G=y_0 z_2+z_1 w_2. Allow arbitrary mixed x-linear coefficients and arbitrary pure x quadrics in both orbit seed factors. Allow corrections of x-degree at least two. The x-degree-one coefficient of row a must lie in the image of the linear map (u,v) -> sum_b tau_b(uG+vF), where u,v range over the full 3p-dimensional space of y,z,w variables. Pure x quadrics cannot contribute to degree one. This condition is independent for each row.

Exact GF(2) sparse elimination, executed in JavaScript with BigInt monomial masks, returned:
p=11: image dimension 62; admissible rows [0,1,2].
p=13: image dimension 74; admissible rows [0,1,2].
The equivalent Python reproduction is experiments/exterior-lb/r034_generalization/fixed_pure_seed.py (not separately executed in this run).

Thus for this fixed seed and correction class, k=4,5,6 are impossible for both primes regardless of correction count. This does NOT exclude other pure seeds or corrections with x-degree one. The unrestricted requested search remains incomplete.

General necessary support condition: if corrections have x-degree at least two, each target row a must have at least one of its three pair-orbit labels represented in the pure parts F,G. Indeed the three pair-orbit labels of a target triple are z-y=a, w-2y=a, w-2z=-a. Each cross-group pure monomial covers at most one such row label; within-group monomials cannot contribute to a four-partite coefficient. Hence k is at most the number of distinct target-row labels represented by the union of the pure cross-pair supports. This is only a necessary condition, not a constant bound when support grows with k.

For arbitrary k-row forms, projection to a single row proves strength >=p by LB09/Theorem M. No ck p lower bound established. If a uniform k-row construction has p orbit products and f_p(k) corrections, partition into floor(p/k) consecutive blocks and handle the remainder by at most (p mod k)p monomial products. This gives sigma(Q_p) <= floor(p/k)(p+f_p(k))+(p mod k)p. For k of order sqrt(p), f_p(k)=O(p) suffices for O(p^1.5). For k=p, f_p(p)=O(p) suffices for O(p). No asymptotic classification follows from the fixed-seed exclusion.

Q3 decision remains frozen. Next: vary the pure seed support and test the joint cubic image before correction optimization. No claim of global minimum correction counts.
