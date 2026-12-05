# Queue item 33 (from round 974): order-3 subrank over the reals, a real-algebraic route to hardness

## Why a new mechanism
Every support parameter fails on the gadgets Z(phi) in every characteristic (F129, extended round 973), closed bounds
fail (F116), and over a fixed finite field any proof of (H_F) must avoid short refutation certificates (F126). Over R
the situation is different: Q_R(T) >= k is a statement of the existential theory of the reals, and a reduction may use
sign conditions (real roots, positivity), which are neither closed in the Zariski sense nor certified by short NP
witnesses. Tensor rank is ER-complete over R and its hardness comes from algebraic encodings of polynomial systems
(Schaefer-Stefankovic, arXiv:1612.04338), not from support combinatorics. Target: NP-hardness (ideally ER-hardness) of
deciding Q_R(T) >= k for order-3 tensors, possibly for a FIXED k. Over a fixed finite field a fixed target is polynomial
(R141, n^{O(q r^3)}), so a fixed-k hardness result over R would be a genuinely real phenomenon.

## Step 1 (round 974): the threshold k = 2
Characterisation (any field F; elementary, not registered). Q_F(T) >= 2 iff there are x_1, x_2 in F^{n_1},
y_1, y_2 in F^{n_2} such that T(x_1, y_1, .) and T(x_2, y_2, .) are linearly independent modulo
W = span{T(x_1, y_2, .), T(x_2, y_1, .)}. (A restriction to <2> is (A, B, C) with rows x_i of A, y_j of B; C exists iff
C T(x_i, y_j, .) = delta_ij e_i is solvable, i.e. iff the diagonal values are independent modulo W.) Hence, with
r = dim W in {0, 1, 2}, the condition needs n_3 >= r + 2:
- n_3 >= 4: the case r = 2 is a nonempty Zariski-open condition as soon as it holds for one complex point, and real points
  are Zariski dense, so for such formats the real and complex answers agree on the open stratum; hardness cannot come from
  it.
- n_3 = 2 (matrix pencils): only r = 0 is possible: Q >= 2 iff there are x_1, x_2, y_1, y_2 with T(x_1, y_2) = T(x_2,
  y_1) = 0 and T(x_1, y_1), T(x_2, y_2) independent in F^2. Expected to be decided by the real Kronecker canonical form
  (polynomial time); to be checked, not claimed.
- n_3 = 3 (nets of matrices): r in {0, 1}; no canonical form exists (wild), so this is the first format where real
  hardness at k = 2 is plausible.
Real versus complex already differs at 2 x 2 x 2: the structure tensor of C as an R-algebra has Q_C = 2 but Q_R = 1
(x_1 y_2 = 0 forces x_1 = 0 or y_2 = 0 in a field); in general Q_R(T) >= 2 for 2 x 2 x 2 iff Cayley's hyperdeterminant is
positive (the GL-orbit of <2> over R).

## Plan (budget 974-983)
1. n_3 = 2: confirm polynomial-time decidability of Q_R >= k for real pencils via the Kronecker form (literature).
2. n_3 = 3, k = 2: look for an encoding of an NP-hard real feasibility problem (Hillar-Lim: real bilinear system
   feasibility; or nonnegativity of quartic forms, which is NP-hard) into the r = 0 / r = 1 conditions, controlling the
   escape routes through the other stratum.
3. General k: an encoding of a real polynomial system into Q_R(T) >= k in the style of Schaefer-Stefankovic, or a
   conditional theorem.
Literature (round 974): Biaggi-Draisma-Eggleston, Real subrank of order-three tensors (arXiv:2503.17273) study typical real
subranks of small formats and give no complexity results; no hardness result for real subrank was found.
