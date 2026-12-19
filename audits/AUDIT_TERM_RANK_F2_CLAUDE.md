# Audit of proofs/TERM_RANK_F2_CLAUDE.md (R224, R225, R226, R227)

## Pass 1, 2026-12-05 (audit run 39)

Audited file: blob 3d32929122 (last modified by commit 3781883 = repository HEAD at audit time). 146 lines, read
completely. The author's reviews (proofs/REVIEW_R224_AGENT.md, REVIEW_R226_AGENT.md, REVIEW_R227_AGENT.md) were
not read; all checks below are independent. Not in scope: papers/term_rank_char2.tex (drafted in rounds 959, 960),
the author's SAT scripts (they need pysat), the literature statements of Remark (4) (citations not verified).

### Findings by statement

**Lemma A (intersecting families in X1 x X2 x X3).** Rederived.
- Case "every two distinct cells share at least two coordinates": two distinct cells then share exactly two; with
  u = (a, b, c), v = (a, b, c'), a cell w with (w1, w2) != (a, b) would need w3 = c and w3 = c'. OK. MINOR: the case
  |Z| <= 1 is not mentioned (trivial: a star).
- Case u = (a, b, c), v = (a, b', c') sharing exactly coordinate 1. Off-a cells have (w2, w3) in {(b, c'), (b', c)}:
  (w2 = b or w3 = c) and (w2 = b' or w3 = c'), and b != b', c != c'. OK. Two off-a cells of different types share a
  coordinate only through the first one. OK. The three subcases (no off-a cell; one type; both types) are exhaustive
  and each conclusion was rechecked: with one type (x, b, c'), an on-a cell (a, y, z) has y = b or z = c', so it agrees
  with p = (a, b, c') in two coordinates, and the off-a cells agree with p in coordinates 2 and 3; with both types the
  on-a cells are (a, b, c) and (a, b', c'). OK.
- Test (mode lemmaA): all maximal intersecting families (maximal cliques, Bron-Kerbosch) in ten box formats up to
  5 x 5 x 5, including non-cubical ones, and 9000 random non-maximal families up to 6 x 6 x 6.

**Theorem R224.**
- Star: slice rank 1, Q <= 1. OK.
- M(p): T = x (x) e_b (x) e_c' + e_a (x) y (x) e_c' + e_a (x) e_b (x) z is the image of W under three linear maps
  (not necessarily injective; restriction allows that). OK. Q(W) = 1 is used without proof; it holds over every field
  (if <2> were a restriction of the 2 x 2 x 2 tensor W the maps would be invertible, since <2> is concise, and W has
  rank 3). Confirmed by brute force over F_2, F_3, F_4, F_5 (mode cube).
- Even cube with at most three cells: OK (any two cells of an even cube share exactly one coordinate; any three lie in
  a majority family).
- Full even cube over F_2 = structure tensor of F_2[Z/2]; in the basis 1, e = 1 + g it has the cells (0,0,0), (0,1,1),
  (1,0,1). OK.
- Sharpening (coefficients alpha, beta, gamma, delta): MINOR, the parenthesis "slice pencil determinant
  lambda mu^2 - nu^2" is unreadable. The argument is: the first-coordinate slices are diag(alpha, beta) and
  antidiag(gamma, delta), the pencil determinant is alpha beta s^2 - gamma delta t^2, and a 2 x 2 x 2 tensor has Q = 2
  iff it is isomorphic to <2> iff this binary quadratic form has two distinct roots in P^1(F). In characteristic 2,
  (s/t)^2 = gamma delta / (alpha beta) has at most one solution in F (Frobenius is injective), also over
  non-perfect fields; in characteristic != 2 there are two roots iff alpha beta gamma delta is a nonzero square. OK.
  Test (mode cube): exhaustive over F_2, F_3, F_4, F_5 by brute force over GL_2 x GL_2, 0 mismatches.
- Test (mode q1): all 5949 intersecting supports in [3]^3 (all subsets of the 90 maximal families) have Q <= 1 over
  F_2, by complete search over the rank-2 maps in the first two factors (no SAT solver).

**Lemma R225.** T = T' + (slice through v), sr of the slice is 1, nu(supp T') <= k - 1; with R220 applied to
<r> = g T' + g S one gets Q(T) <= Q(T') + 1. OK, conditional on R220 (papers/partition_rank_hardness.tex, lem:Qsr;
not audited by this session). Test (mode r220): R220 at r = 3, s = 1 over F_2, exhaustive (10046 tensors). R225 is
not used by R226.

**Lemma (char-2 Cauchy-Binet) and Theorem R226.** Rederived from the definitions.
- First factor: expansion over maps phi; for phi(i) = phi(i'), composing sigma and tau with the transposition (i i')
  exchanges the factors i and i' of the product, which are entries of the same slice. Fixed-point free, so
  N(phi) = 0 in characteristic 2. Injective phi: N(phi) = P(X[J]), and the sum of prod A[i, phi(i)] over bijections is
  per A[:, J] = det A[:, J]. OK.
- Second and third factors: sum over sigma of prod_i B[sigma(i), psi(i)] is the permanent of the matrix with columns
  B[:, psi(i)], = its determinant in characteristic 2, zero when psi is not injective. OK.
- R226: P(<q>) = 1; a nonzero P(T[J1, J2, J3]) has a nonzero term, i.e. q support cells pairwise distinct in each
  coordinate. The definition of Q used (arbitrary linear maps A, B, C) is the one the identity needs. OK.
- Tests. Mode cb: the identity on 690 random rectangular instances over F_2 and 690 over F_4 (orders 3 and 4, q = 2
  and 3, three densities), 0 mismatches; F_3 control fails as it should. Mode orbit: all 790272 = 168^3 / 6 tensors
  of the orbit of <3> under GL_3(F_2)^3 have P = 1. Together with mode q1 this confirms R226 exhaustively for
  3 x 3 x 3 tensors over F_2 (Q = 3 forces nu = 3; nu = 1 forces Q <= 1). Mode cube: all 256 tensors of format
  2 x 2 x 2 over F_2 (108 have Q = 2, each with nu = 2).

**Round 957 (R227).**
- Order d: same argument; tested for d = 4 (mode cb). OK.
- (a) nu(supp T_G) = nu(G): a cell of T_G contains the two endpoints and private indices only, so two cells are
  disjoint in all coordinates iff the edges are disjoint. OK. MINOR: the lower bound nu(G) <= Q(T_G) "over every field"
  is stated without its reason, and nu(supp T) <= Q(T) is false for general tensors (the sub-box of a matching can
  contain further cells; example: the all-ones 2 x 2 x 2 tensor (e_0 + e_1)^{(x)3} has rank 1, so Q = 1,
  and nu = 2). For T_G it holds because every cell has a private index
  used by no other cell, so the sub-box spanned by a matching contains the matched cells only. Added as a remark.
- (b) OK.
- (c) MINOR: the sentence starts with "For order 3" but the R119 hypergraph tensors have order k + 1 >= 4; equality
  Q = nu there is R119 (every field), not a consequence of R226.
- (d) is a research remark. OK.
- Strengthenings: Q <= pq(T) is what the proof of R226 shows. Border version: over the field F((eps)) of
  characteristic 2 the identity holds, P is homogeneous of degree q, so P(eps^h (<q> + eps R)) = eps^{hq}(1 + O(eps))
  is nonzero; and P(T[J]) is in F. OK.

### Tests run

    cd audits/scripts
    python3 audit_term_rank.py lemmaA   # 1.7 s
    python3 audit_term_rank.py cube     # 10 s
    python3 audit_term_rank.py q1       # 3 s
    python3 audit_term_rank.py cb       # 1 s
    python3 audit_term_rank.py orbit    # 9 s
    python3 audit_term_rank.py r220     # seconds

Output:

    lemmaA (2, 2, 2) maximal families 16 {'majority': 8, 'star': 6, 'cube': 2}
    lemmaA (3, 3, 3) maximal families 90 {'star': 9, 'majority': 27, 'cube': 54}
    lemmaA (4, 4, 4) maximal families 508 {'majority': 64, 'star': 12, 'cube': 432}
    lemmaA (3, 4, 5) maximal families 432 {'cube': 360, 'majority': 60, 'star': 12}
    lemmaA (5, 5, 5) maximal families 2140 {'star': 15, 'majority': 125, 'cube': 2000}
    (five more formats, all classified) ; random intersecting families (3,3,3), (4,4,4), (6,6,6) ok
    cube F2 |GL2| = 6 tensors 1 with Q = 2: 0 mismatches with criterion: 0
    cube F3 |GL2| = 48 tensors 16 with Q = 2: 8 mismatches with criterion: 0
    cube F4 |GL2| = 180 tensors 81 with Q = 2: 0 mismatches with criterion: 0
    cube F5 |GL2| = 480 tensors 64 with Q = 2: 32 mismatches with criterion: 0
    cube: Q(W) = 1 over F2, F3, F4, F5
    cube: all 256 tensors of format 2x2x2 over F2: 108 have Q = 2, each with nu = 2
    q1: intersecting supports in [3]^3: 5949 (from 90 maximal families); with Q_F2 >= 2: 0
    cb F2 d = 3 q = 2 instances 450 mismatches 0 ; d = 3 q = 3: 120, 0 ; d = 4 q = 2: 120, 0
    cb F4 d = 3 q = 2 instances 450 mismatches 0 ; d = 3 q = 3: 120, 0 ; d = 4 q = 2: 120, 0
    cb F3 (control) mismatches 218 / 450, 66 / 120, 43 / 120
    orbit: distinct tensors in GL3(F2)^3 . <3>: 790272  with P != 1: 0
    r220: all 10046 tensors <3> + C over F2 with C a slice-rank-one tensor have Q >= 2

The counts 16, 90, 508 of maximal families agree with the file (round 952). Note for script reuse: "<2> is a
restriction of a 3 x 3 x 3 tensor" is tested as "rows (0,0), (1,1) of the flattening independent modulo the span of
rows (0,1), (1,0)"; a first version of the script required the latter rows to vanish, which is correct only for
2 x 2 x 2 tensors, and was corrected before the runs recorded here.

### Verdict

Second AI audit: no gap found in R224, R226, R227; R225 no gap found, conditional on R220 (not audited). Three
wording remarks (the sharpening parenthesis, the reason for nu(G) <= Q(T_G), "order 3" in (c)), recorded in an
"Auditor revision" section of the proof file; no statement was changed. Status stays PENDING AUDIT. R226 is short,
new and the basis of a paper draft: it is the result of this file most worth a human expert's reading (the proof is
ten lines; the open question for a human is novelty, see Remark (4), not correctness).

## Pass 2, 2026-12-19 (audit run 300)

Audited file: blob 4c79b3e91a (the file with the auditor revision of run 39; no research change since pass 1).
165 lines re-read completely. Angle of this pass: the Cauchy-Binet lemma, which carries R226 and R227, checked as
a polynomial identity instead of on random instances; R226 tested on planted sparse tensors beyond 3 x 3 x 3.
NOT done: the SAT data of rounds 952, 954, 955, 957 (pysat absent); the author's review files not read. Literature
(Remark (4), Amanov-Yeliussizov arXiv:2107.08864): a web fetch of the arXiv page was attempted in this run and
was not permitted in the unattended session, so the citations (Theorem 1.2, Proposition 3.6, Remark 3.4) remain
UNVERIFIED.

### Findings

- Lemma A, R224, R225: re-read step by step, OK; nothing to add to pass 1.
- Cauchy-Binet lemma. Re-derived. First factor: for a non-injective phi the transposition of a repeated pair
  (i, i'), composed with both sigma and tau, permutes the factors of the product, so the terms cancel in pairs in
  characteristic 2; the choice of the pair depends on phi only, so the map is an involution on the pairs
  (sigma, tau). Other factors: the sum over sigma is a permanent with columns B[:, psi(i)], zero in characteristic 2
  when psi is not injective. OK. The proof uses only commutativity and 2 = 0, so the identity is one of
  polynomials over F_2; this is what the new test checks.
- R226, Remark (3), R227 (order d, consequences, pq and border version): re-read, OK. The remarks 1 to 4 of the
  auditor revision of pass 1 stand.

### Tests

audits/scripts/audit_term_rank_pass2.py (standard library).

    python3 audit_term_rank_pass2.py sym
    sym: q = 2 format 3x3x3 maps in legs [0, 1, 2]: polynomial identity holds (864 monomials)
    sym: q = 2 format 4x2x2 [0], 2x4x2 [1], 2x2x4 [2]: holds (48 monomials each)
    sym: q = 3 format 4x3x3 [0], 3x4x3 [1], 3x3x4 [2]: holds (864 monomials each)
    sym: q = 3 format 5x3x3 maps in legs [0]: polynomial identity holds (2160 monomials)
    sym: q = 2 format 3x2x2x2 [0], 2x2x3x2 [2]: holds (48); 3x3x2x2 [0, 1]: holds (288); 2x2x2x2x3 [4]: holds (96)
    sym: q = 4 format 5x4x4 [0], 4x5x4 [1], 4x4x5 [2]: holds (69120 monomials each)
    sym: q = 3 format 4x4x3 maps in legs [0, 1]: polynomial identity holds (20736 monomials)
    sym: q = 3 format 4x4x4 maps in legs [0, 1, 2]: polynomial identity holds (497664 monomials)

All entries of the maps and of the tensor are independent indeterminates; both sides are expanded as polynomials
with coefficients in F_2 and compared exactly. In these formats the lemma therefore holds over every commutative
ring of characteristic 2 (every field of characteristic 2 in particular), for orders 3, 4 and 5; pass 1 had only
random numerical instances over F_2 and F_4.

    python3 audit_term_rank_pass2.py planted 300 4000
    planted: q = 2 box 3^3 instances 4000, mean support 6.3 cells, nu >= q in all; smallest nu - q seen 0
    planted: q = 3 box 4^3 instances 4000, mean support 8.6 cells, nu >= q in all; smallest nu - q seen 0
    planted: q = 3 box 5^3 instances 4000, mean support 10.5 cells, nu >= q in all; smallest nu - q seen 0
    planted: q = 4 box 5^3 instances 4000, mean support 10.2 cells, nu >= q in all; smallest nu - q seen 0
    planted: q = 4 box 6^3 instances 4000, mean support 12.0 cells, nu >= q in all; smallest nu - q seen 0
    planted: q = 5 box 6^3 instances 4000, mean support 11.4 cells, nu >= q in all; smallest nu - q seen 0

Tensors over F_2 with Q >= q by construction (<q> on [q]^3 plus random cells with an index outside [q], then up
to six random elementary operations in the legs); nu(supp) is computed by exact search. The supports are sparse
and nu = q occurs, so the test is not vacuous; it is a sample, not a proof, and the instances stay close to <q>.

### Verdict

Second AI audit, pass 2: no gap found in R224, R225 (conditional on R220, audited in row 26c-14: no gap found),
R226, R227. No new finding. Open for a human: novelty of R226 against the literature (citations still unverified).
Status stays PENDING AUDIT.
