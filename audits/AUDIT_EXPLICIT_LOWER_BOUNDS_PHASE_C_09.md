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
