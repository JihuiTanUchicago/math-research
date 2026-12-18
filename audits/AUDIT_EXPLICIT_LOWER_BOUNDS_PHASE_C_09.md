# Audit of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_09.md (LB29, LB30, LB31)

## Pass 1: 2026-12-04, run 17 (second AI audit)

Audited file: blob 0abacc1f08 (last modifying commit 2b2c46b; HEAD 290d78f),
before the auditor remark. Scope: the whole file, line by line; finite
data of LB29 and LB31 re-implemented from the text. Not read: the
author-family *_AUDIT.md files, phase_c9_pencils.py,
phase_c9_constraints.py (only phase_c9_results.txt, for comparison), and
the cited papers (no access).

### LB29 (four independent quadrics on F_2^9 with FG = DE: support <= 8, an element of rank <= 4)

Case 1 (the span contains a rank-two element F = uv).
- Expansion by degree in u, v rederived: D0E0 = 0; D0 c + E0 a = 0;
  D0 k + E0 b = 0; G0 = d E0 + e D0 + ak + bc. OK.
- D0, E0 independent: zero-product lemma (LB26, valid in any dimension)
  gives L0 of dimension <= 4; the components of the middle equations
  outside L0 are D0 c'_z + E0 a'_z = 0 coefficient by coefficient, so
  a, b, c, k lie in L0. Support <= 2 + 4 + 2. OK.
- span(D0, E0) of dimension 1: after SL_2 on (D, E), E0 = 0; E not in
  <F> gives (c, k) != 0; D0 c = D0 k = 0 gives D0 of rank two with c, k
  in its support. Support <= 2 + 2 + 4. OK.
- D0 = E0 = 0: support inside span(u, v, a, b, c, k, g, h). OK.

Case 2 (all nonzero elements of rank >= 4).
- Reduction to pencils span(F, D) of minimum rank >= 4 up to congruence,
  by the cited classification. NOT verified by the auditor beyond
  dimensions 4 and 5 (brute force, below). This is the one external
  dependency of LB29 (remark 1 appended to the proof file).
- The three trivial solutions (F,0), (0,D), (D,F) and invariance of the
  span under them: OK. Enumerating one representative per coset is
  complete.
- Exception (five zero blocks plus the block of x^2+x+1; quotient
  dimension 28): hand argument checked. Bidegree (2,2) gives
  G_YY = E_YY = 0; bidegree (3,1) gives F g_j = D e_j; multiplication by
  a rank-four F is an isomorphism X -> Lambda^3 X; hence the mixed part
  of G is obtained from that of E by a fixed map on the X factors and
  both use at most four directions of Y. Support <= 8, and F has rank 4.
  OK.

Verdict: no gap found in the argument; conditional on the cited
classification in dimension 9.

### LB30 (degree cap)

Rederived: j - t = d - u; gamma_d of the sum of the P_i over D equals
their product because gamma_k(AB) = 0 for k >= 2 (R010, item 2); the
addition formula; J meeting S_1 dies after multiplication by the single
factors; surviving terms have l >= j - t >= 1. Consequences (triple
products vanish for rank four; dim im mu_2 <= 14 and dim im mu_3 <= 14
for rank six, using injectivity of s -> H ^ s on a six-dimensional
symplectic space; im mu_4 = Q3 im mu_2 using the two shapes
(d,s,u) = (2,0,1), (1,2,0)): OK. Not machine tested.

### LB31

- Existence of lambda from LB29: OK. Contracted equation: OK (remark 3).
- b = 0 test: B_i = a_i c + V_i, so B0 B1 B2 = V0 V1 V2 = 0 modulo (c)
  by LB30; x in (c) iff cx = 0: OK. Arithmetic 8416 - 502 = 7914: OK.
- P T_i = a_i P C0: MINOR, the proof is referred to a "previous turn"
  that is not in the file; derivation supplied (remark 2).
- Rank-six example with full support nine: OK.

### Tests run

    python3 audits/scripts/audit_lb_phase_c_09.py orbits

    C: n = 4: 16 block representatives fall into 15 congruence orbits covering 4096 of 4096 ordered pairs of alternating forms
    C: n = 5: 20 block representatives fall into 19 congruence orbits covering 1048576 of 1048576 ordered pairs of alternating forms

    python3 audits/scripts/audit_lb_phase_c_09.py

    D: zero triple products 9 annihilator dimensions [(2, 316), (4, 147), (6, 39), (8, 9)] allowed (lambda, c) at b = 0: 7914
    D: joint map P -> (P T_0, P T_1, P T_2) on Lambda^4: rank 81 kernel 45
    A/B: syzygy histogram: identical, entry by entry, to the first line of experiments/exterior-lb/phase_c9_results.txt (35 classes, 215 pencils)
    A/B: {'pencils': 215, 'pencils min>=4': 176, 'left to the analytic argument': 1, 'enumerated pencils': 175, 'pencils admitting an independent relation': 52, 'min>=4, support 8: rank multiset 4^3 8^12': 544} independent quadruple representatives 160781
    A/B: (min rank, max rank, support) spectra [((2, 4, 5), 3522), ((2, 4, 6), 5730), ((2, 6, 6), 28398), ((2, 6, 7), 2286), ((2, 6, 8), 1), ((2, 8, 8), 2332), ((4, 4, 5), 528), ((4, 4, 6), 1328), ((4, 6, 6), 115580), ((4, 6, 7), 532), ((4, 8, 8), 544)]
    A/B: pencils not enumerated: [('K0+K0+K0+K0+K0+R2:3', (4, 4, 4), 28, 4)]

Every enumerated quadruple satisfies min rank <= 4 and support <= 8
(assertion in the script).

### Verdict

second AI audit: no gap found; one missing derivation supplied (LB31);
LB29 is conditional on the cited classification of pairs of alternating
forms over F_2 (confirmed by brute force only for n = 4, 5). A later
pass should: test the completeness of the block family for n = 6 (2^30
pairs, needs C), or check LB29 without the classification on random
pencils of minimum rank >= 4 in dimension 9; machine test LB30 on random
lifts.

## Pass 2: 2026-12-18, run 279 (second AI audit)

Audited file: blob 2d03068564; the text of LB29 to LB31 is unchanged since pass 1. Scope: the whole file (84 lines)
reread completely; every hand step rederived (list below); two of the three items pass 1 left open done (LB29
without the classification on pencils outside the block family; machine test of LB30). Not done: completeness of
the block family for n = 6; the cited papers are still unread by any auditor run. The finite data of pass 1
(215 / 176 / 160781, 7914, rank 81) were not recomputed.

### Hand steps rederived

- LB29, case F = uv: the four graded equations (the uv-part is e D0 + d E0 + ak + bc); the three subcases with
  bounds 2 + 4 + 2, 2 + 2 + 4 and 8. In the first subcase the components of D0 c + E0 a = 0 along a basis of a
  complement of L0 are c_j D0 + a_j E0 = 0, which needs D0, E0 in Lambda^2 L0 (zero-product lemma) and their
  independence. OK.
- LB29, exceptional pencil: bidegree (2,2) lives in Lambda^2 X (x) Lambda^2 Y, so F, D independent give
  G_YY = E_YY = 0; bidegree (3,1) gives F g_j = D e_j; rank-four F gives g_j = phi(e_j); support <= 4 + 4. OK.
- LB30: for D = {i, j}, U = {k}: P_i P_j = gamma_2(Q + P_k) = gamma_2(Q) + Q P_k; for (d, s, u) = (1, 2, 0):
  P_i s_j s_k = Q s_j s_k. Consequences for rank six (dimensions 15 - 1 and 20 - 6, im mu_4 = Q3 im mu_2). OK.
- LB31: x_i-coefficient of AC is a_i C0 only (A has no part of x-degree 0); contraction; P.(W U_4) = 0. OK.

### New tests

    python3 audits/scripts/audit_lb_phase_c_09_pass2.py        (1 min)

Part A, LB29 without the classification. Pencils that are not produced from the block family: all 3906 ordered
independent pairs of alternating forms on a coordinate 4-space of F_2^9, 700 random pairs of sums of at most
three decomposables on coordinate k-spaces for each k = 5..9, 400 random pairs of rank at most 4 in nine
coordinates. For each pencil the complete solution space of FG + DE = 0 modulo the three trivial solutions
(dimension histogram printed; 0 to 33), enumerated when it has at most 2^6 elements, otherwise 64 random
elements. Checked on every independent quadruple: support <= 8, an element of rank <= 4; on one in 37, the
vanishing of the four triple products (LB30 with Q = 0, t = 2).

    A: all pairs on a 4-space: pencils 3906, quads 249974, maxsup 8, min rank {2: 228476, 4: 21498}, support {5: 69, 6: 6925, 7: 91355, 8: 151625}
    A: random, support in 5 coords: quads 43534, maxsup 8, min rank {2: 34202, 4: 9332}
    A: random, support in 6 coords: quads 43805, maxsup 8, min rank {2: 30056, 4: 13749}
    A: random, support in 7 coords: quads 39056, maxsup 8, min rank {2: 34440, 4: 4616}
    A: random, support in 8 coords: quads 29754, maxsup 8, min rank {2: 28880, 4: 874}
    A: random, support in 9 coords: quads 25986, maxsup 8, min rank {2: 25906, 4: 80}
    A: random rank <= 4 pairs in 9 coords: quads 23739, maxsup 8, min rank {2: 23399, 4: 340}

455,848 independent quadruples, no violation; support 8 is attained in every family; 50,489 quadruples have no
element of rank 2 in their span (the case of the proof that rests on the classification). Triple products
tested on 12,317 quadruples, all zero. Limits, stated plainly: these are samples (64 elements of solution
spaces of dimension up to 33), and random pencils of high rank have no nontrivial relation, so the sample is
concentrated on pencils of small rank; this is evidence for LB29 independent of the classification, not a
replacement for it.

Part B, LB30 with Q != 0. The displayed identity of the proof, as an exact identity of elements, for every
shape (D, S_1, U) with j > t on random symplectic bases of sparse quadrics in 12 variables (gamma_l(Q) from the
definition by a layer recursion):

    B: LB30 identity: shapes checked 636 with nonzero product 363 (t = 3: 12 lifts, t = 4: 4 lifts, n = 12)

### Verdict

second AI audit: no gap found (pass 2). No change to the proof file. LB29 remains conditional on the cited
congruence classification of pairs of alternating forms over F_2 in dimension 9 (brute force only for n = 4, 5;
sources unread by any auditor run: this needs a human with access to Scharlau or to arXiv:1406.3163). A later
pass should: block family completeness for n = 6 in C (orbit count by Burnside or orbit enumeration of 2^30
pairs), or a classification-free proof of LB29 case 2.
