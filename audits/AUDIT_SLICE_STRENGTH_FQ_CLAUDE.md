# Second AI audit of proofs/SLICE_STRENGTH_FQ_CLAUDE.md (R092, R093 and later rounds; 2512 lines, audited in slices)

## Pass 1, slice 1: 2026-12-06 (recurring audit session, run 57, checklist item 26c-21a)

Audited file: blob  before the auditor revision (last commit touching it: 7fc5cbc).
Scope: lines 1 to 140, read line by line. Proof content is in lines 1 to 80 (characteristic-free Lemma, Theorem
R092, self-audit of round 521, k-slice strength R093, round 524 padding and mirror construction). Lines 81 to 140
(rounds 525 to 528, Chow rank) contain literature notes, data and a failed attempt, no proof; read, nothing to
check by hand. NOT checked: arXiv:2607.02241 itself (no network; Lemmas 9, 10 taken as described in the self-audit
of round 521); the author's SAT scripts r520, r521, r523, r524, r527 (not read, not rerun; replaced by an
independent exact method, below); the data "pr = tr on all 255 tensors 2 x 2 x 2" of round 527.

### Findings

- Lemma (substitution). Rederived. Reduced echelon basis with pivot = least index, free part on larger non-pivot
  indices; phi kills span(l_i), so phi(f) = 0 for f in the ideal. A monomial of phi(X^b) comes from b by raising
  each pivot index (with multiplicity) to a larger non-pivot index, so it Gale-dominates b, with equality iff
  b has no pivot index. If a has no pivot index and no other support element lies below a, the coefficient of X^a in
  phi(f) is c_a != 0. OK. Homogeneity of the l_i, same-degree comparison, non-multilinear b: implicit, MINOR
  (note 1 of the auditor revision). The direction of the order matters and is the right one (test "lemma").
- "In particular": the pivot set P is a hitting set of the support, |P| <= s. OK.
- R092. Upper bounds by grouping (any field, any coefficients); S_{d-1,1} <= S_{d-2,1,1}; chain
  vc = hs <= S_{3,1} <= S_{2,1,1} <= vc for the twin construction. OK. NP membership over finite fields (formal
  identity, s <= number of variables may be assumed, sizes polynomial for fixed d): OK.
- Self-audit round 521. Lemma 10 antichain (u <= u', v <= v', and the two reversed inequalities): OK. Lemma 9:
  last coordinate gives j <= i, the rest gives S_i <= S_j componentwise hence lexicographically: OK (the sets are
  distinct and listed in lexicographic order). Padding with private variables above all indices: OK; the remark
  that shared padding variables would be wrong is correct.
- R093. Antichain (last coordinate, then the blocks of copies in order), hs(supp) = hs, hs_k <= hs by the k copies of
  a hitting element, S_{d-k,1^k} <= hs_k by grouping: OK.
- Round 524. Padding: blocks disjoint, block of larger i lower; antichain OK. Index convention is 0-based here and
  1-based in R093: with the 1-based reading B = kn collides with the copy c_{k-1}(n). MINOR (note 2).
  Mirror construction (d = 2k, k >= 2): block 0 gives (u, v) <= (u', v'), block 1 the reverse: OK; values OK.
  The resulting range (k = 1, d >= 3; k >= 2, d >= 2k) is what the constructions give. OK.
- Lines 81 to 140: no claims of proof ("Status: open", "nothing proved").

### Tests

Independent of the author's SAT encodings: f = sum_{i <= s} l_i g_i iff phi_L(f) = 0 for L = span(l_i), so
S_{d-1,1}(f) = min dim L with phi_L(f) = 0, computed exactly by enumerating all subspaces (reduced echelon forms).

    python3 -u audits/scripts/audit_r520_r524_slice.py lemma 1        (about 20 s)
      lemma: 8879 pairs (f, L) with f in ideal(L); 3261 (L, a) checks, violations: 0; with the order reversed the
      conclusion fails 46 times
      (random f over F_2 and F_3, 4 to 6 variables, degree 3 and 4, arbitrary coefficients, squares allowed)
    python3 -u audits/scripts/audit_r520_r524_slice.py constr 1       (under 1 s)
      negative control (x0+x1)(x2+x3)(x4+x5) over F_2: S = 1  hs = 2
      constr: 107 (construction, graph, field) cases, mismatches: 0
      (Lemma 9 d = 3, Lemma 10 d = 4, mirror k = 2, padded Lemma 10 d = 5; all graphs on 3 vertices and those on 4
      vertices with at most 7 variables; random nonzero coefficients over F_2 and F_3: antichain, hs = vc and
      S_{d-1,1} = vc in every case)
  Not tested numerically: S_{d-k,1^k} for k >= 2 (only its lower end S_{d-1,1} = vc and the upper end hs_k <= vc by
  hand).

### Verdict

Lines 1 to 80 (Lemma, R092, R093 with round 524): second AI audit: no gap found; three MINOR notes appended to the
proof file as "Auditor revision" (at the end of the file). Nothing appended to the shared files.
Next slice: from line 141 (round 532 onward). A later pass should look at: Lemmas 9 and 10 of arXiv:2607.02241 in the
original. (The registry rows R092, R093 were compared with the file: same ranges of (k, d), same statements.)

## Pass 1, slice 2: 2026-12-06 (run 58), lines 141 to 232 (rounds 532 to 540; R094)

Audited version: blob 51a4c6dc99 (last commit touching the file: e021f76; the only change since slice 1 is the auditor
revision at the end). Lines 141 to 232 read completely. Registry row R094 compared with the file: same statement.

### Findings

- Rounds 532, 533 (lines 145 to 165): data and failed attempts, "nothing proved"; the two formal remarks of round
  533 (multidegree parts; rank(T_x) <= 3r because each derivative of a product of three linear forms lies in the
  span of the three pairwise products) are correct. SAT data not re-run.
- Round 535: the structured instance is (sum_a x_a z_{n-1-a})(sum_b y_b w_{n-1-b}), partition rank 1; its support
  is an antichain with slice cover n (n^2 cells, n per slice). OK; n = 2 confirmed.
- Round 536 item 1: support {(a,b,2-a,2-b): a != b}: antichain, rectangle-free for the three splits, slice cover 3,
  13|24 flattening J + I of F_2-rank 2: all confirmed by the script; so prk <= 2 < 3. OK. Items 2 to 4: data, not
  re-run.
- Round 537 item 2: upper bound and partial lower bound: OK (superseded by round 538).
- Round 538, Theorem R094 (prk(C_k(T3)) = sr(T3), every field). Upper bound: C_k is linear in T3 and the lift of
  each slice term is one partition term ({x} | rest, {y} | rest, {z, w^1..w^k} | {x,y}): OK. Lower bound, checked
  step by step: (a) K = common kernel of the t bad linear forms, dim m >= n - t; an information set I exists and
  v in K with v = 1 on I exists (the projection K -> F^I is bijective): OK over every field including F_2.
  (b) Contraction of w^k with v: bad terms vanish; a good term keeps both blocks non-empty (the block of w^k has
  size >= 2), so it stays a partition term of the remaining 2 + k groups or becomes 0; for k = 1 every bipartition
  of {x,y,z} is a slice: OK. (c) The contraction of C_k(T3) is C_{k-1}(T3 diag_z(v)): OK. (d) Rescaling z on
  S = supp(v) and killing the other z-coordinates is a linear map on one factor, so prk(C_{k-1}(T3|_S)) <= r - t:
  OK. (e) The n - |S| <= n - m <= t missing layers cost one term each: OK. (f) Induction on k with the SAME T3 and
  base prk = sr for 3-tensors: OK. No gap found.
  Corollary: the map T3 -> C_{d-3}(T3) has size a b n^(d-2), polynomial for fixed d; NP membership over finite
  fields for fixed d: OK. The field-independence of the slice-rank hardness of Blaeser et al. (round 539) is quoted,
  NOT checked by the auditor.
- Round 539 self-audit items (i) to (iv): agree with (b) to (e) above.
- Round 540 item 1: the (1,1,1,1)-component of G H with deg G = e is the sum over alpha in {0,1}^4, |alpha| = e, of
  G^alpha H^(1-alpha): 4, 6, 4 terms for e = 1, 2, 3, each a partition term (alpha and its complement non-zero):
  sr(T) = prk(C_1(T)) <= 6 str(F_T), and <= 3 str for cubics: OK. Items 2, 3: an obstacle and data (C540 is a
  conjecture). Item 4: immediate from R094.

### Tests

    python3 -u audits/scripts/audit_r532_r540_copy.py        (0.7 s)
      partition-rank-1 terms: 2x2x2: 81   2x2x2x2: 2601
      slice rank, all 2x2x2 tensors over F_2: 1 / 81 / 174 tensors of rank 0 / 1 / 2
      partition rank, all 2x2x2x2 tensors: 1 / 2601 / 62934 of rank 0 / 1 / 2
      R094, k = 1, all 256 tensors T3 of format 2x2x2: (sr, prk(C_1)) = (0,0) x 1, (1,1) x 81, (2,2) x 174, mismatches 0
      round 535 instance n = 2: prk = 1
      round 536 item 1: antichain True, rectangle-free [True, True, True], slice cover 3, flattening ranks [6, 2, 6]
  Scope of the test: exhaustive but small (ranks <= 2). Larger formats (sr = 3 needs 3x3x3, i.e. 81 cells for
  C_1) were not computed by the auditor; the author's SAT runs (d = 4, 5) were not re-run. The verdict rests on the
  hand check of the proof.

### Verdict

Lines 141 to 232: R094 and its Corollary: second AI audit: no gap found (Corollary conditional on the quoted
field-independence of Blaeser et al.). Nothing appended to the proof file or to the shared files.
Next slice: from line 233 (round 541, R095 onward). A later pass should look at: Blaeser et al. Theorem 1.4 / 5.1 in
the original; papers/partition_rank_hardness.tex against round 538 (row 26c-5).
