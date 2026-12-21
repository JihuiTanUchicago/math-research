# Audit of papers/slice_strength_all_fields.tex (R092, R093; source proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 1 to 140)

## Pass 1, 2026-12-11 (audit run 161)

Audited file: papers/slice_strength_all_fields.tex, 85 lines, blob ecb8edc4be, last modified by commit 884a6be;
repository HEAD at audit time 19887d3. Read completely, line by line. The source lines were audited in run 55
(row 26c-21a, no gap found); this pass rederives every statement of the paper from the paper alone and tests it with
a new program. Scope: the Lemma, both theorems, all four constructions (slice, twin with d = 4 and d >= 5, copies,
mirror), NP membership, the remarks of Sections 5 and 6 that can be checked by hand. Not in scope: the paper of
Brand, Kaski and Wang (unread: the sentences about their proof, "factor a!/d!", "need char F > d", "Lemma 8",
are NOT checked; nothing in the proofs below depends on them, only NP-hardness of vertex cover and of hitting set
with sets of fixed size r >= 2 is used); the SAT checks quoted in Sections 4 and 6 (not reproduced; replaced by an
exhaustive computation of S_(2,1) over F_2 on 12 small instances); Arvind, Joglekar, Raja (unread).

### Findings by statement

**Lemma (pivot lemma).** OK, any field.
- The identity is in the polynomial ring (the paper says "formal"); phi is a ring homomorphism with phi(w_j) = 0,
  so phi(l_i) = 0 and phi(f) = 0. OK.
- Every monomial of phi(X^b) comes from b by replacing each occurrence of a pivot index p_j by an index r > p_j,
  r not in P (b may be a multiset: f need not be multilinear, only a is). If the result is a, then there is a
  bijection between the entries of b and of a with (entry of b) <= (entry of a), hence the sorted sequences satisfy
  b_i <= a_i: b <= a in the Gale order (missing line, standard: the i smallest entries of a are the images of i
  entries of b, each at most its image, so the i-th smallest entry of b is at most a_i).
  By hypothesis b = a, and since a has no pivot, phi(X^a) = X^a. So the coefficient of X^a in phi(f) is that of f:
  nonzero, contradiction. OK. The hypothesis used is exactly "no other support element b <= a".
- "In particular": the pivot set has at most s elements and meets every support element. OK.
- Test: 4000 random f = sum l_i g_i over F_2, F_3, F_5 in the polynomial ring (4 to 7 variables, degree 3 and 4,
  non-multilinear monomials allowed): 1116 Gale-minimal multilinear support elements, all contain a pivot.

**Theorem 1, slice strength (d >= 3).** OK.
- Antichain: S_i u {q+1-i} <= S_j u {q+1-j} gives q+1-i <= q+1-j (last coordinates), so j <= i, and S_i <= S_j
  componentwise, hence lexicographically, so i <= j (the sets must be distinct and listed lexicographically;
  "distinct" is not said, MINOR). OK.
- S <= hs: group the monomials by an element of a hitting set of the original instance; hs(supp f) = hs(original):
  replace q+1-i by an element of S_i. The Lemma gives S >= hs(supp f). OK over every field.
- Hardness needs sets of size d - 1 >= 2: vertex cover for d = 3, hitting set with sets of size d - 1 in general. OK.
- Test: exact S_(2,1) over F_2 as the least dimension of a space K of linear forms with f in (K), ALL subspaces of
  F_2^q, q = 6 or 7, 12 random instances: S = hs(supp f) = hs(original) in all 12 (values 1 and 2).

**Theorem 1, two-slice strength (d >= 4).** OK.
- d = 4: sorted monomial of the edge u < v is (u, v, q+1-v, q+1-u); comparability gives u <= u', v <= v',
  v' <= v, u' <= u. Antichain. OK.
- S_(3,1) <= S_(2,1,1) (absorb beta into g) <= vc (for a cover C assign each edge to an endpoint u in C and factor
  X_u X_(q+1-u)) = hs(supp f) (replace q+1-u by u) <= S_(3,1) (Lemma). OK.
- d >= 5, MINOR: "multiply the monomial of each edge by d - 4 fresh variables of its own; this keeps the antichain
  property" is true when all fresh indices are above q (then the first four sorted coordinates are the old ones) or
  all below 1 (then the last four are); the paper does not say where the fresh variables are placed in the order,
  and the Gale order depends on it. Hitting-set value: a private index can be replaced by an endpoint. OK.
- NP membership over a finite field: s can be bounded by the number of monomials (or of variables for S_(d-1,1)),
  each g_i has O(q^(d-1)) coefficients, expansion is polynomial for fixed d. OK (the bound on s is not stated).

**Section 4, chain and Theorem 2.** OK.
- hs(supp f) <= S_(d-1,1) (Lemma, antichain) <= S_(d-k,1^k) (absorb k - 1 linear factors into g) <= hs_k(supp f)
  (group the monomials by a contained k-set). OK.
- Copies, d >= k r + 1: the private block has d - k r >= 1 indices above all copies, blocks of larger i lower, so
  M_i <= M_j gives i >= j from the top coordinates and S_i <= S_j from the first r coordinates, hence i <= j. hs(supp)
  = original value (replace a copy t n + j by j and a private index by an element of S_i); hs_k <= hs with the k-sets
  {c_t(h) : t < k}, h in a hitting set. With r = 2 this covers d >= 2k + 1; with k = 1, r = d - 1 it is the slice
  construction. OK.
- Mirror, d = 2k, k >= 2: blocks 0 and 1 give u <= u', v <= v' and v' <= v, u' <= u. hs(supp) = vc, hs_k <= vc. OK.
  MINOR (convention): the formula t n + (n - 1 - j) is for vertices j = 0, ..., n - 1, while Sections 1 to 3 use
  [n] = {1, ..., n} and indices q + 1 - i. Read with j in {1, ..., n} the formula is WRONG: the copy 1 of vertex
  n - 1 is n + 0 = n, which is the copy 0 of vertex n, so two different vertices share a variable (and for the edge
  {n - 1, n} the monomial is not multilinear of degree 2k). With 1-based vertices use t n + (n + 1 - j) for odd t.
  The source (round 524) is 0-based and was annotated in run 55; the paper mixes the two conventions.
- Test: 60 random graphs on 4 to 6 vertices: twin d = 4, twin with 1 or 2 fresh variables per edge (above, and
  below), copies with k = 2, 3 and private blocks of size 1, 2, mirror with k = 2, 3 (0-based): antichain in every
  case, hs(supp) = vc and hs_k(supp) = vc in every case.

**Section 5.** f = W sum X_u X_v has S_(2,1) = 1: OK. "rank(A)/6 <= rk_Ch <= rank(A)" for the trilinear polynomial
f_A = sum A_ijk x_i y_j z_k: the right inequality is clear; left: the (1,1,1)-part of a product of three linear forms
in (x, y, z) is a sum of 6 rank-one tensors. OK. The rest is a statement about the literature (not checked).

**Section 6.** (x_0 + x_1)(x_2 + x_3)(x_4 + x_5): S_(2,1) = 1, hs = 2, support not an antichain: confirmed (exact
computation over F_2, all subspaces). The SAT numbers (12 and 5 instances; the checks at the end of Section 4) were
not reproduced.

### Tests run

    python3 audits/scripts/audit_slice_strength_all_fields.py        (37 s)
    lemma: 1116 Gale-minimal multilinear support elements checked, all contain a pivot
    exact S_{2,1} over F_2 (all subspaces) = hs(supp) = hs(original): [(3, 3, 2, 2, 2), (3, 3, 2, 2, 2), (3, 3, 2, 2, 2),
      (3, 3, 2, 2, 2), (4, 3, 2, 2, 2), (4, 3, 2, 2, 2), (4, 3, 1, 1, 1), (3, 3, 2, 2, 2), (4, 3, 1, 1, 1), (3, 3, 2, 2, 2),
      (4, 3, 2, 2, 2), (3, 3, 2, 2, 2)]                               (n, m, hs original, hs(supp), exact S)
    constructions: antichain, hs = hs_k = vc on 60 random graphs (twin d = 4, 5, 6; copies k = 2, 3; mirror k = 2, 3)
    (x0+x1)(x2+x3)(x4+x5): S_{2,1} over F_2 = 1  hs = 2  antichain: False

    pdflatex papers/slice_strength_all_fields.tex: compiles, no error.

The first run of the program stopped in the third test with a sampling error of my own (7 edges requested on 4
vertices); corrected, and the whole program was run again from the start; the output above is from that run.
The exact values are small (1 and 2): the test is a consistency check of the reduction, not evidence for large cases.

### Verdict

Second AI audit: no gap found (R092 and R093 as stated in the paper, every field). Three MINOR points annotated in a
comment block at the end of the .tex file: index convention of the mirror construction (wrong if read 1-based),
placement of the fresh variables for d >= 5, distinctness of the sets. The description of the proof of Brand, Kaski
and Wang and the novelty statement rest on an unread paper. No status changed.

For a later pass: nothing mathematical; a human who has the paper of Brand, Kaski and Wang should confirm the
abstract's description of their lower bound.

## Pass 2, 2026-12-21 (audit run 336)

Audited file: papers/slice_strength_all_fields.tex, blob dcc5044d81 (the text up to \end{document} hashes to
ecb8edc4be, the blob of pass 1: unchanged). Read again completely; every statement rederived from the paper alone
before reading pass 1. Angle of this pass: the random test of the Lemma is replaced by an EXACT test over all
subspaces, and the twin construction gets an exact lower-bound computation. Not in scope, as before: the paper of
Brand, Kaski and Wang and Arvind, Joglekar, Raja (unread), the SAT checks quoted in Sections 4 and 6.

### Findings

**Lemma.** OK. Rederived: reduced echelon basis with pivot = smallest index of each w_j; phi replaces a pivot
variable by a combination of strictly larger non-pivot variables; a monomial of phi(X^b) equal to X^a gives an
entrywise-increasing bijection b -> a, hence b <= a; b = a is then forced by the hypothesis, and for b = a (no
pivot in a) phi(X^a) = X^a. The points of pass 1 (b may be a multiset; the sorted-domination step) stand.
The Lemma is sharp in the following sense (control of the test): if a contains a pivot p_j, then
f = w_j X^(a - p_j) lies in (K), has coefficient 1 at a, and all its other monomials are obtained from a by
replacing p_j by a larger index, so none of them is <= a.
Exact test: over F_2 (q = 5, 6; d = 3, 4), F_3 (q = 4, 5; d = 3, 4), F_5 (q = 4, d = 3), for EVERY subspace K of
linear forms and every multilinear a, linear algebra on the columns {b <= a} decides whether (K)_d contains an f
with coefficient 1 at a and 0 at every other b <= a. Result: never when a is pivot-free (8885 pairs (K, a)),
always when a contains a pivot (139950 pairs). For these parameters the Lemma is therefore verified completely,
not sampled.

**Theorem 1, Section 3; Section 4 (chain, copies, mirror).** Rederived; no new finding. The three MINOR points of
pass 1 (0-based mirror formula, placement of fresh variables, distinct sets) stand and are in the comment block.
One further reading remark, no change needed: in the copies construction with k = 1 the bound d >= kr + 1 gives
r = d - 1, which is the slice construction, and for k >= 2, r = 2 gives d >= 2k + 1; with the mirror (d = 2k) this
is exactly the range of Theorem 2.
Exact test of the twin construction (d = 4): for ALL 63 nonempty graphs on 4 vertices (q = 8), no space K of
linear forms of dimension < vc contains f even modulo squares over F_2 (all 255 lines when vc >= 2, all planes when
vc = 3). Since f in (K) in the polynomial ring implies f in (K) modulo squares, S_(3,1)(f) >= vc over F_2 for all
these graphs, and S_(3,1) <= S_(2,1,1) <= vc by the cover: S_(3,1) = S_(2,1,1) = vc exactly. (vc = 1: 22 graphs,
vc = 2: 40, vc = 3: 1.)

**Sections 5, 6.** As in pass 1. The SAT numbers remain unreproduced; the twin test above replaces the "5
vertex-cover instances" by an exhaustive small case.

### Tests run

    python3 audits/scripts/audit_slice_strength_all_fields_pass2.py        (20 s)
    lemma  F_2 q=5 d=3: subspaces 374; (K, a) with a pivot-free: 279 (none realizable); with a pivot: 3451 (all realizable); failures 0
    lemma  F_2 q=6 d=3: subspaces 2825; (K, a) with a pivot-free: 4629 (none realizable); with a pivot: 51851 (all realizable); failures 0
    lemma  F_2 q=6 d=4: subspaces 2825; (K, a) with a pivot-free: 966 (none realizable); with a pivot: 41394 (all realizable); failures 0
    lemma  F_3 q=4 d=3: subspaces 212; (K, a) with a pivot-free: 40 (none realizable); with a pivot: 804 (all realizable); failures 0
    lemma  F_3 q=5 d=3: subspaces 2664; (K, a) with a pivot-free: 1694 (none realizable); with a pivot: 24936 (all realizable); failures 0
    lemma  F_3 q=5 d=4: subspaces 2664; (K, a) with a pivot-free: 121 (none realizable); with a pivot: 13194 (all realizable); failures 0
    lemma  F_5 q=4 d=3: subspaces 1120; (K, a) with a pivot-free: 156 (none realizable); with a pivot: 4320 (all realizable); failures 0
    twin d=4, n=4, q=8, all 63 nonempty graphs: (vc, no killer of dimension < vc): [((1, True), 22), ((2, True), 40), ((3, True), 1)]
    TOTAL FAILURES: 0

Note on the twin test: the program reduces modulo squares (squarefree algebra), which makes membership in (K)
easier; the absence of small killers there implies their absence in the polynomial ring. Values are small (vc <= 3).

### Verdict

Second AI audit: no gap found (pass 2). Nothing changed in the paper; nothing appended to the shared files.
For a later pass: nothing mathematical; the description of the Brand, Kaski and Wang proof still needs a human with
the paper.
