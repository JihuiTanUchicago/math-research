# Audit of proofs/MONOTONE_SPARSE_HAMMING_BALL_SIMULATION_CHATGPT.md

## Pass 1 (2026-12-15, run 246, second AI audit)

Audited file: blob 66d3a4833f, repository HEAD aa6c812 (last commit of the file: 15854ec). Scope: the whole file
(103 lines, ChatGPT round 15), read line by line. Audited step by step: Section 1 (sparse simulation, with the
partitioned variant), Section 2 (two-sided Hamming ball), Section 3 (consequence for the round-14 criterion),
Section 4 (localized signed witnesses). Section 5 (the author's finite check) was not rerun; an independent
and stronger test replaces it. Section 6 (literature, priority) NOT audited. Definitions taken from
proofs/MONOTONE_FRACTIONAL_DIRECT_SUM_ADAPTIVE_FACES_CHATGPT.md (round 14: g_{x,I,D}, Lambda_S as the least
negative mass of a signed representation by monotone functions of size S); only its Section 1 and the
criterion (5) were reread, not re-audited.

Verdict: second AI audit: no gap found. No GAP, no ERROR in a theorem; four MINOR, one of which is a false
side remark (the occupancy guards are NOT needed for soundness).

Findings by section.

- Section 1, family: OK. (D)_a / D^a = prod (1 - i/D) >= prod (1 - i/a) = a!/a^a >= e^-a >= e^-D; at most
  (n+1)^D subsets; e^D D ln(n+1) + 1 random maps leave an expected number < 1 of uncovered subsets (test T6).
- Section 1, correctness: OK. |x| > D: every colouring collides. |x| <= D, f(x) = 1: a non-colliding h is
  injective on the support; with S the occupied colours every selected colour has exactly one active
  coordinate l, P_l = 0 and P_i = 1 for the other i of that colour, unselected colours are empty and receive
  (0, 1): the literal pairs are those of x. f(x) = 0: for an injective h and S inside the occupied colours the
  pairs are those of x' <= x, f(x') = 0. The circuit C is evaluated only at vectors of weight <= D whenever
  its value matters, so the promise version holds. Monotone: C is an AND/OR circuit in the literals and x_i,
  P_i, O_j, C_h are monotone.
- Section 1, cost: OK (occupancy, collision, prefix / suffix ORs are O(n + D) per map; 2^D copies).
- MINOR 1 (false remark, not used): "simulating the circuit on guessed occupied colors WITHOUT the occupancy
  guards would be unsound, since pseudo-complements on an empty color are not correct". The pseudo-complement
  on an empty colour is 0 where the true negated literal is 1, so the pair is (0, 0) <= (0, 1): the copy
  C_{h,S} without guard is dominated by the guarded copy for S minus its empty colours, and the circuit
  without guards computes the same function. Likewise in Section 2 a selected colour without missing bit
  receives (1, 1) >= (1, 0), and the guard OR_{j in S} U_j can be dropped. Test T3: no counterexample among
  all 168 monotone functions on 4 variables (D = 1, 2) and 11,520 further cases on 5, 6 variables; test T4
  runs Section 2 with and without guards. The guards are harmless; the theorems are unaffected. The second
  remark (an OR across colourings is unsound) is correct: counterexample f = 0, D = 2, x = 0011.
- Section 1, partitioned variant: OK; for fixed B only monotonicity in A is used (test T4, first assertion).
- Section 2: OK. D_- = 0 handled. For a collision-free psi and S with all colours containing a missing bit,
  R_i is the negation of x_i on these colours; H_{psi,S} is H at x with the other colours filled, which is
  >= x; H is monotone in all bits; S = the colours with a missing bit gives H(x). Colliding psi give 0 by
  E_psi. On the ball |x - a| <= D both d_+ and d_- are <= D, so Q = f.
  MINOR 2: the composition needs C_A to compute H for every value of the B bits, which Section 1 gives (the
  promise is on A only); the text does not say it.
- Section 3: OK. The restriction y -> f(x OR y) has general size <= u and is monotone; Section 1 applies with
  the outer n; with the round-14 definition a function of monotone size <= S has Lambda_S = 0 (representation
  g = 1 g - 0). Contrapositive: OK. MINOR 3: "2^O(D) poly(n, u)" at D <= c_0 log n is n^(O(c_0)) poly(n, u):
  the exponent c of the test size depends on c_0 and on the degree of u, as the text says ("for every fixed
  c_0 there exists").
- Section 4: OK. With the dual of the round-3 / round-14 LP (-1 <= <mu, t> <= 0 for all tests t), a measure
  supported in the ball has <mu, f> = <mu, Q> <= 0; with leakage the difference is at most the l_1 mass
  outside the ball (test T7). MINOR 4: ||mu||_TV must be read as the total variation (l_1) norm, not half of
  it.

Tests. `python3 audits/scripts/audit_sparse_hamming_ball_simulation_pass1.py` (19 s), last line
`ALL TESTS PASSED`. Unlike the check of Section 5 of the note, the dual-rail circuit is a real AND/OR formula
in 2n literals (minterm form and maxterm form of a formula with negations) evaluated on the substituted
pairs, consistent or not. Output:

    T1 Section 1, n = 4: all 168 monotone f, minterm and maxterm dual rails, D = 1..4, all maps: 21504 cases OK
    T2 Section 1, n = 5, 6: 25 random f each, random perfect families (sizes up to {(5, 1): 1, (5, 2): 4, (5, 3): 8, (6, 1): 1, (6, 2): 5, (6, 3): 11}), incl. circuits correct only on weight <= D: 21600 cases OK
    T3 controls: OR across colourings is wrong at (truth table, D, x) = (0, 2, 3), as the note says; WITHOUT the occupancy guards the circuit is still exact (n = 4 all f; n = 5, 6: 11520 cases): the note's remark that this 'would be unsound' is false (harmless)
    T4 Section 2, n = 4: all 168 f, all 16 anchors, D+, D- in {0,1,2}, all maps, with and without the U_j guards: 387072 cases OK (19 s)
    T5 Section 2, n = 5: 12 random f, 6 random anchors each, D in {1,2,3}, random perfect families: 20736 cases OK
    T6 n=12 D=4: 1124 random maps (twice e^D D ln(n+1) + 1) perfect in 20/20 trials
    T7 Section 4: <mu, f> = <mu, Q> on the ball and leakage bound, 200 random signed measures

Not done: a gate-level implementation with a gate counter (the size bound was checked by reading only); the
priority claims of Section 6.

What a later pass should look at: a gate-list implementation of T and Q with an exact count against
O(e^D (D log(n+1) + 1)(n + 2^D (u + D + 1))); whether dropping the guards simplifies the later notes that reuse
this construction (MONOTONE_SPARSE_STRIP_EFFICIENCY_BARRIER_CHATGPT.md).
