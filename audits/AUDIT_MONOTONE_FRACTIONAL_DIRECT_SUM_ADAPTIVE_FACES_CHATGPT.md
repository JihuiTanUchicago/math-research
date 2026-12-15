# Audit of proofs/MONOTONE_FRACTIONAL_DIRECT_SUM_ADAPTIVE_FACES_CHATGPT.md

## Pass 1 (2026-12-15, run 238, second AI audit)

Audited file: blob abfb94f148, repository HEAD 2a5a52d (last commit of the file: 0f71e5e). Scope: the whole file
(86 lines, ChatGPT round 14), read line by line. Audited as proofs and rederived by hand: Section 1 (Lemma (1)),
Section 2 ((2), (3), duality, thresholds, the consequence for circuits with T NOT gates), Section 3 ((4), Theorem
(5), the remark on monotone lower bounds), Section 4 (bound (6) and its use). Interfaces read:
proofs/CLIQUE_FRACTIONAL_MONOTONE_DUAL_CHATGPT.md Section 1 (definition of Lambda_s and M_s, Theorem (i), the
sampling step of (ii); audited earlier, see audits/AUDIT_CLIQUE_FRACTIONAL_MONOTONE_DUAL_CHATGPT.md). Not
audited: Section 5 (status) and the literature paragraph; the remark on R258.

Verdict: second AI audit: no gap found. No GAP, no ERROR, seven MINOR (remarks; no statement changed). The note is
self-contained given the sampling step of round 3 (Hoeffding and a union bound over 2^n inputs; rechecked by
hand, not simulated).

Findings by statement:

- Section 1, setup: OK. Uhat, Vhat are nonnegative multiples of averages of monotone Boolean functions, hence
  monotone; vhat >= 0 because phi(y) >= x; uhat - vhat = Uhat(phi) - Vhat(phi). Thresholds of uhat, vhat are
  thresholds of Uhat, Vhat composed with phi (constants substituted), at shifted real levels. MINOR 1: Lambda_S(g)
  is for g as a function of the variables of I; the components are restrictions (ones of x replaced by 1, other
  coordinates by 0), which does not increase the size and cannot create the constant 1 from a zero input, and a
  component that becomes zero is omitted.
- Lemma (1): OK. Bins: for i < c, vhat in [ih - a, (i+1)h - a); for i = 0 because vhat >= 0 > -a or a = 0; on
  the last bin a g-negative has vhat <= d < (c+1)h - a since c + 1 > (d + a)/h. Tests: g = 0 gives
  uhat <= vhat + eps < ih - a + 1 - 3 eps; g = 1 with E = 0 gives uhat >= ih - a + 1 - eps. Identity: at a point
  of bin j, sum B_i = j + g and sum_{i>=1} A_i = j. MINOR 2: for i >= 1 the level ih - a is positive (a < h), so
  A_i(0) = 0 and no cut is the constant 1; the negative mass is the number of non-zero cuts, at most c.
  Averaging: floor(d/h + u) for u uniform in [0, 1) has mean d/h exactly; the representation is piecewise
  constant in a, so the average is a finite convex combination of feasible LP points and the objective is linear.
  d = 0 gives c = 0 almost surely and g = H_0 monotone, consistent. Test F1 (8116 faces, 16 shifts each).
- (2): OK. With all other blocks at F-negative values the restriction to block i is f_i; the maximiser keeps x
  negative; sum d_i = Vhat(x_end) - Vhat(0) <= A; d_i >= h Lambda_S(f_i) by (1). MINOR 3: Lambda_S(f_i) is taken
  on the variables of block i and S is the size of Section 1 for the total number n of bits; Lambda does not
  change when dummy variables are added (restrict them to 0). Test F2.
- (3): OK, for every threshold k. In a bin, F = 0 gives uhat <= vhat + k - 1 + eps < ih - a + k - 3 eps and
  F = 1 gives uhat >= ih - a + k - eps; the cap is the maximum over all inputs, at most A - Vhat(0) <= A. The
  positive mass of the count is A + N, which only enters J. Test F3.
- Duality: OK. sum c_g = 1 because every non-zero monotone g has g(1) = 1 = f(1); f^d = sum c_g g^d; g^d = 0 only
  for g = 1, and dropping it does not increase the negative mass. Test F4.
- Thresholds by restriction: OK (fixing a block to all ones or all zeros is a restriction; Lambda does not
  increase).
- Consequence: OK. A circuit with T NOT gates and size u gives Lambda_s(F) <= 2^T - 1 for
  s >= 3(T+1)(u+1) + 2 (round 3 (i)); with K >= 2^T, (2) gives 2^T - 1 >= h N L. MINOR 4: s >= n is also needed
  (finiteness of the LP), and the L in the hypothesis is Lambda_S for the S attached to (n, K, s, eps).
- (4), (5): OK. E = [|y| > D] has E(0) = 0; a g-negative y has f(x OR y) = 0 and |y| <= D; d >= h L > 0 forces
  x' != x. Before step j the weight is at most w0 + (j-1) D <= W for j <= floor((W - w0)/D) + 1. All states are
  negative and >= x0. MINOR 5: W < n is not used. Test F6 (iteration with the exact potentials).
- Remark after (5): OK. Lambda_S(g) <= 1/2 gives U <= 1/2 on negatives and U >= 1 on positives, so one threshold
  of Uhat computes g: monotone size O(J (S + log^2 J)) with J = O(n). MINOR 6: so the 'superpolynomial' lower
  bound must exceed this polynomial of S and n.
- (6): OK. a_C <= q_C; (q)_a / q^a is increasing in q, >= a!/a^a >= e^(-a); family of O(e^(2D) D log(m+1)) maps.
  If C_phi = 0 the map is injective on the active vertices of each class, extends to a permutation of each
  class, which is an automorphism of G0, and carries y onto z_phi; f is invariant. Collisions accept, so the AND
  over the family is correct on positives; on a negative with |y| <= D the injective map gives C_phi = 0 and
  H = 0. Minterms of H have size <= D + 1 among at most q^2 variables. Test F5 (m = 7, D = 1, 2, 3, five
  backgrounds, five properties, 140115 evaluations; positive control with a non-symmetric background).
- Use of (6) in Section 4, last paragraph: OK with one precision. MINOR 7: (6) refutes the hypothesis of (5)
  only at the state x = G0 itself (then Lambda_S(g) = 0 as soon as S is at least the size (6), for every I by
  restriction); states reached later are G0 plus added edges and are not covered, as the note says in its last
  sentence. Since the hypothesis of (5) includes x = x0, this is enough to exclude such seeds.

Tests: python3 audits/scripts/audit_fractional_direct_sum_adaptive_faces_pass1.py (7 s). Output:

```
F1 Lemma (1): 40 random (f, Uhat, Vhat, eps) on 4 bits, 8116 faces (x, I, E) x 16 shifts: bins, tests H_i, alternating identity, monotone components, mean number of cuts = d/h within 1/16
F2 path argument of (2): 75 random direct sums (blocks 2+2, 1+3, 2+1+1): local restriction = f_i, maximizer stays negative, sum of d_i = Vhat(end) - Vhat(0) <= max Vhat
F3 threshold representation of (3): 175 (direct sum, k) pairs x 8 shifts: tests agree on every bin, identity exact, mean number of cuts <= d/h + 1/8, d <= A + eps/2 (the eps/2 comes from the perturbation used by this test; in the note Vhat <= A exactly)
F4 duality: 200 random representations, sum c_g g^d = f^d pointwise; g^d monotone; g^d = 0 exactly for g = 1
F5 Section 4 formula = g on all y with |y| <= D + 1 (larger y are accepted by the first disjunct), m = 7, D = 1, 2, 3, 5 backgrounds x up to 5 invariant properties: 140115 evaluations; families: empty, p = 1 D=1: 5 maps; empty, p = 1 D=2: 18 maps; empty, p = 1 D=3: 10 maps; K_{3,4}, p = 2 D=1: 3 maps; K_{3,4}, p = 2 D=2: 4 maps; K_{3,4}, p = 2 D=3: 9 maps; K_3 + 4 isolated, p = 2 D=1: 3 maps; K_3 + 4 isolated, p = 2 D=2: 5 maps; K_3 + 4 isolated, p = 2 D=3: 8 maps; K_{2,2,3}, p = 3 D=1: 3 maps; K_{2,2,3}, p = 3 D=2: 6 maps; K_{2,2,3}, p = 3 D=3: 4 maps; K_2 + K_{1,4} on classes {0,1},{2},{3..6}, p = 3 D=1: 4 maps; K_2 + K_{1,4} on classes {0,1},{2},{3..6}, p = 3 D=2: 6 maps; K_2 + K_{1,4} on classes {0,1},{2},{3..6}, p = 3 D=3: 5 maps
F5 positive control: with a background that does not satisfy the symmetry hypothesis (path 0-1-2, one class) the compression changes the value (86 mismatches); injectivity probability >= a!/a^a >= e^-a for q <= 12
F6 Section 3: 60 runs of the iteration (4) with D = 1 and I = all zero coordinates: the maximizer is negative, moves at most D bits, strictly moves when d > 0, increases telescope
ALL TESTS PASSED
```

Not tested: the sampling step (Hoeffding); circuit sizes; the LP values themselves (at the sizes reachable by an
exact LP, S contains all monotone functions and both sides of (2) are zero, so the tests check the mechanism of
the proofs on arbitrary pairs (Uhat, Vhat), not the inequality between LP optima).

A later pass should look at: a non-trivial LP instance of (2) with a restricted component class closed under the
operations used in (1); the remark on R258; whether later rounds quote (5) with a promised subset of states (the
note warns that this needs an extra argument).
