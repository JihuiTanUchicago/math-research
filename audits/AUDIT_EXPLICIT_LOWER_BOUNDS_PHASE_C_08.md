# Audit of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_08.md (LB27, LB28)

## Pass 1: 2026-12-04, run 17 (second AI audit)

Audited file: blob bd9691dcbe (last modifying commit 2b2c46b; HEAD 290d78f),
before the auditor remark. Scope: the whole file, read line by line; all
finite data used by LB28 re-implemented from the text. Not read: the
author-family *_AUDIT.md files and the programs all7.py, common.cpp,
complete.cpp, verify.py (only README.md and results.txt of
experiments/exterior-lb/phase_c8 were read, for comparison of counts).
Inputs taken from earlier audited files: Theorem M (LB05, item 24b), LB24
(item 24c-6), LB26 with the zero-product lemma (item 24c-7).

### LB27 (kernel of a whole-group deletion is isotropic; r = 2 rho - 6)

Claim restated: S the support of a rank-six lift H, beta the restriction
to S of the map deleting one group; then no two elements of ker beta pair
to 1 under the form on S inverse to H, and the pure lift has rank
2 rho - 6.

- Symplectic completion: for a basis of S symplectic for the inverse form,
  H is the sum of the three pair wedges, so Q = AB + CD + FG. OK.
- A, B in ker beta have every monomial divisible by a variable of the
  group; with x1 = x2 = 0 they become x0 a, x0 b and AB = 0. The image
  x0 T_0 then has strength at most 2, against Theorem M (gamma_3(T_0) is
  one monomial, nonzero). OK.
- Rank formula: the pure lift is H restricted to the annihilator of
  K = ker beta in S^*, which the form identifies with the orthogonal
  K^perp; K isotropic gives radical K and rank (6 - k) - k = 2 rho - 6. OK.
- Other groups by the monomial automorphisms of LB26. OK.

Verdict: OK.

### LB28 (exclusion of (rho, r) = (4, 2))

- Set-up Q = AC + BD + FG, F0 G0 = 0, F0, G0 independent (rank of the pure
  lift is 2): OK. Combined support at most 4: LB26.
- Slice identity T(c) = a(c) C0 + b(c) D0 + f G0 + g F0: rederived; the
  x_i x_j monomials of A, B die under x_i -> c_i x (clarification 1
  appended to the proof file). gamma_2 = 0 and support <= 6 modulo L(c):
  OK (gamma_2(l F) = 0, cross term l m F0 G0 = 0).
- dim L(c) = 2 for odd c from LB24 (injectivity on S of the sixteen
  slice projections): OK. For even c: machine check, reproduced (0 of
  512 quotients by 0 or a line pass, each of the three even slices).
- Step 1, analytic classification for coordinate slices (147 + 1029
  accepted, 343 rejected by support 7): agrees with the enumeration.
  Normalization by GL_2(F_2) acting on (A, B) and contragrediently on
  (C, D): OK.
- Step 2: gamma_2 linear on span(F0, G0), values in a space of dimension
  at most 1, so a nonzero element of rank 2; F0 = uv, G0 = us + vt after
  a change of the pair (F, G) by SL_2(F_2) = GL_2(F_2): OK. Necessity of
  the per-quotient test rederived in an invariant form (clarification 2).
  The case dim M' = 0 needs T' != 0: confirmed for all 7 x 43435
  (slice, plane) pairs (no zero image).
- Step 3: G0 in M.W modulo uv, 2^14 - 1 classes, membership of T' in
  W' F0' + W' G0' is unchanged by adding uv: OK. 72 x 16383 = 1179576. OK.

Verdict: OK (logic); finite data reproduced.

### Tests run

    gcc -O2 -o audit_c08 audits/scripts/audit_lb_phase_c_08.c && ./audit_c08

    planes 43435
    slice 0 (c=100): gamma2-zero by support dim: 3:147 5:1029 7:343; accepted planes 1176, ordered bases 7056; zero images 0
    (same for slices 1, 2)
    slice 3 (c=111): gamma2-zero by support dim: 3:21 5:441 7:441; accepted planes 462, ordered bases 2772; zero images 0
    slice 4 (c=110): gamma2-zero by support dim: 5:98 6:441; accepted planes 539, ordered bases 3234; zero images 0
    (same for slices 5, 6)
    normalized: compatible first pairs 163548 (x6 = 981288), three even constraints 1544805 (x6 = 9268830), all seven 106812 (x6 = 640872)
    maps with a common M: 36; (map,M) combinations: 72
    G0 classes before and after the seven successive tests: 1179576 7488 36 36 0 0 0 0
    classes passing the three coordinate slices, by pattern on slices 111,110,101,011: pattern 0000: 36

(The per-slice (L, M) counts printed by the program are restricted to the
planes L occurring in the 106812 maps and therefore differ from the
repository's counts over all accepted L; they are not used by the proof.)

    python3 audits/scripts/audit_lb_phase_c_08.py

    even slice c=110: quotients by 0 or a line passing both tests: 0 of 512; gamma2(T(c)) has 6 terms
    (same for 101, 011)
    positive controls: 3872 nonzero planted cubics (dim M' = 2: 1948, 1: 1924, 0: 0); pass Step 1 test: 3872; pass Step 2 test: 3872

Not reproduced: the Walsh-Hadamard count 3624250608 (not used by the
proof).

### Verdict

second AI audit: no gap found. LB28 remains a finite computation resting
on LB05, LB24, LB26; two same-family implementations now agree on every
count. A later pass should: plant a positive control for the Step 3
membership test inside the C program; check the 36 surviving records
against common-records.txt if that file is ever archived.
