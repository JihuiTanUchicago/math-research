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

## Audit pass, run 163, 2026-12-11: lines 233 to 336 (rounds 541 to 550: R095, R096, R097, R098)

Audited blob: 51a4c6dc99 of proofs/SLICE_STRENGTH_FQ_CLAUDE.md (HEAD af6b4cb; last author commit touching the repository
10e0184), before the auditor revision of this run. Scope: every line of rounds 541 to 550 read; the four theorems and
the two lemmas rederived by hand; rounds 543, 544 are literature notes and a failed attempt (no claim). NOT done: the
author's SAT runs (r541 to r550, no SAT solver here) were not re-run; Feige 1998, Karam (arXiv:2311.03344), Sawin-Tao
and AKZ (arXiv:2102.03659) are quoted from the file, not read.

### Findings

- Round 541, R095 (inapproximability of slice rank within 1 + eps/(81 B)).
  - Gap lemma, upper bound: the positive (or negative) nodes of each 18-cycle cover the local edges (consecutive nodes
    have opposite polarity) and every satisfied clause edge; one node per unsatisfied clause: OK.
  - Gap lemma, lower bound: swap of private nodes; a vertex cover of C_18 has >= 9 nodes with equality only for the
    two alternating sets; false used literal nodes in the cover: <= ex_k (consistent gadget), <= 3 <= 3 ex_k
    (inconsistent); each literal node in at most one clause edge: OK.
  - Copy-cycle gap: a variable with unequal copies violates one implication of its cycle; cycles of different
    variables are disjoint; at most B clauses per such variable change: unsat(psi) <= B unsat(phi): OK.
  - Arithmetic: n = 3m, 9n + eps m / (3B) = 9n (1 + eps / (81 B)): OK. Perfect completeness is used (YES: VC = 9n).
  - N3 (sharpening, no change of statement): the factor 1/3 is not needed. In an inconsistent gadget read nu(Y_k) from
    the majority polarity of the used literal nodes of S_k (at most three): then at most one used node of S_k is a
    false literal, and ex_k >= 1. Hence unsat(nu) <= sum ex_k and VC(G_phi) = 9n + minUnsat(phi) EXACTLY, and the
    factor of R095 improves to 1 + eps/(27 B) (eps/135 for B = 5). This agrees with the author's data (round 542:
    "VC = 9n + minUnsat in all cases") and with test T2b below.
- Round 542 (own antichain labelling). ERROR in the one-line statement of the labelling lemma as written in this file
  (E1): hypothesis "no two edges with private vertices share both other vertices" does not exclude an edge with a
  private vertex sharing its two other vertices with an M-edge without private vertex. Counterexample: parts
  {p, t}, {u, u'}, {v, v'}; edges e1 = {p, u, v}, g = {t, u, v}, e3 = {t, u', v'}; M = {g}; p, u', v' private. The
  hypotheses of the sentence hold; equal sums on e1 and g force label(p) = label(t). The lemma of
  papers/partition_rank_hardness.tex (Lemma "constant-sum labelling") has the correct hypothesis "no edge with a
  private vertex shares all of its other k - 1 vertices with another edge", which excludes the example. No
  consequence for R095: in the gadget of round 542 two distinct edges share at most one vertex, PROVIDED the two
  literals of every 2-clause belong to different variables of phi (two local edges share at most one node; a clause
  edge has at most one node in each cycle; clause edges are node-disjoint). For copy cycles this means that every
  variable of psi occurs at least twice: a cycle of length one gives the clause (Z_1 or not Z_1), whose two nodes can
  be consecutive on the cycle (i = 0 and i = 1), and then the clause edge and the local edge {c_0, c_1, f_0} force two
  equal labels in part 2 (M3, MINOR: assume every variable occurs at least twice, true for E3-SAT with exactly five
  occurrences; or drop such tautological clauses). Labelling re-implemented and checked on the gadget (T1b).
  Remaining argument of the labelling (fresh powers, closed M-vertices, private vertices; balanced expansions; labels
  only matter through their order, so the tensor has polynomial size): OK for k = 3.
- Round 543, 544: quotations and a failed proof attempt; the description of the Sawin-Tao mechanism agrees with the
  proof of R096. Nothing to verify except the data (not re-run).
- Round 545, R096. Lead sets, existence of Phi for s not in Lead(X), Lead(V_1 (x) F^n + F^n (x) V_2) = L0 (the lead
  of v (x) e_b is (lead v, b), of e_a (x) u is (a, lead u), for the lex order with x1 major; dimensions agree),
  |E| <= w, contraction with Phi (x) psi_3 (x) psi_4 (only t = s survives by (A)), covering count: OK.
  MINOR (M1): the Claim is a disjunction ("s1 in P_1, OR s2 in P_2, OR (s1, s2) in E, OR s3 in P_3, OR s4 in P_4");
  "F" in "V_1 (x) F" is the whole coordinate space F^n.
- Round 546: (B) removed (all points over a lead pair q lie in the slice x1 = q1): OK. Sharpness example F035
  satisfies (A): OK (hand check for every n). C546 is a conjecture.
- Round 547 / 548, R097. Induction rederived: psi orthogonal to V and nonzero outside Lead(V) (triangular choice of
  lambda in {0, 1}); contraction of a term whose block containing x_d has size >= 2; no cancellation by injectivity;
  inherited hypothesis; lifting of the slices; x_d must be outside the three projected coordinates (stated in 548
  item 4): OK. Sharpness examples of 548 checked by hand.
  MINOR (M2): "Given an antichain 3-projection, injectivity is equivalent to Z itself being an antichain ... So R097
  reads: Z antichain and pi(Z) antichain" is correct for d = 4 only (the context of that paragraph). For d = 5,
  Z = {(0,0,1,0,1), (0,0,1,1,0), (1,2,0,0,1), (1,2,0,1,0)} is an antichain with antichain 3-projection, pi is not
  injective, T = (e_001 + e_120) (x) (e_01 + e_10) has prk 1 and slice cover 2.
- Round 549 / 550, R098. Degeneration lemma: closedness, existence and gradedness of the torus limit, codimension,
  f(a + b + c) = f(a, b, c), slice decomposition from A, B, C: OK. Theorem and the hardness consequence: OK
  (conditional on R095 and on Sawin-Tao as quoted).
  N4 (sharpening, no change of statement): the passage to the algebraic closure is not needed; sr_F(f) <= str_F(f)
  holds over every field F, including F_2, by an elementary argument. Let W = {L_i = 0} in X + Y + Z, and
  A = {w_X : w in W}, B = {w_Y : w in W, w_X = 0}, C = W cap Z (dim A + dim B + dim C = dim W). For a = w_X with
  w = a + y + z in W, b with w' = b + z' in W, and c in C, the vector w + s w' + t c lies in W for s, t in {0, 1},
  so G(s, t) = f(a, y + s b, z + s z' + t c) = 0. Then G(s, 1) - G(s, 0) = f(a, y + s b, c) = 0, and the difference
  of s = 1 and s = 0 gives f(a, b, c) = 0. So the trilinear form vanishes on A x B x C with
  codim A + codim B + codim C = codim W <= r, and the slice decomposition is over F. Consequently
  str_F(f) = sr_F(f) for every trilinear form over every field (the statement attributed to AKZ in round 550), with
  no antichain hypothesis. Only the values of f on W are used, not ideal membership. Test T4.

### Tests

    python3 audits/scripts/audit_slice_strength_fq_r541_550.py        (about 35 s)

      T1a counterexample to the note's wording: (sums, injective, antichain) = (True, False, False)  forced: lab[p] - lab[t] = 0
      T1b gadget labelling (3-partite, constant sum, injective, antichain) ok on 14 of 14 random bom formulas
      T2  gap lemma holds on all; (n, minUnsat, VC - 9n): [(9, 0, 0), (6, 0, 0), (9, 0, 0), (6, 0, 0), (9, 0, 0), (6, 0, 0), (9, 0, 0), (6, 0, 0), (6, 0, 0), (3, 0, 0), (3, 0, 0), (6, 0, 0), (6, 0, 0), (3, 0, 0), (9, 0, 0)]
      T2b generalized formulas (<= 3 occurrences, 2- and 3-clauses), 1500 instances, VC = 9n + minUnsat asserted; histogram (minUnsat, VC - 9n): [((0, 0), 1471), ((1, 1), 29)]
      T2c adversarial signs, 40 structures, VC = 9n + minUnsat asserted; histogram (minUnsat, VC - 9n): [((0, 0), 10), ((1, 1), 30)]
      T3  max prk on 2x2x2x2 over F_2: 2 | R097 supports: 123 failures: 0 cover histogram: {1: 80, 2: 43} | R096 supports: 104 failures: 0
      T4  degeneration over F_2 (n = 3): 300 subspaces, 3226 forms vanishing on W tested on A x B x C, failures: 0

  Scope of the tests: T2 / T2b compute VC exactly (choice of a covering literal node per clause edge, cycle DP) and
  minUnsat by enumeration; formulas with at most three occurrences are mostly satisfiable: 29 + 30 instances have minUnsat = 1 and none
  has minUnsat >= 2 (also with adversarial signs, T2c), so the lower bound of the gap lemma rests on the hand proof. T3 is exhaustive on 2 x 2 x 2 x 2
  over F_2 (covers <= 2 only). T4 tests the over-F form N4 on 300 random subspaces of F_2^9.

### Verdict

Lines 233 to 336: R095, R096, R097, R098: second AI audit: no gap found. One false sentence (E1: hypothesis of the
labelling lemma as summarized in round 542; the paper has the correct hypothesis; no consequence), three MINOR
points (M1, M2, M3), two sharpenings recorded as auditor notes (N3: VC = 9n + minUnsat and factor 1 + eps/(27 B);
N4: sr_F <= str_F over every field). Not PROVEN. Next slice: from line 337 (round 551).
A later pass should look at: Feige's gap statement (perfect completeness, B = 5) and Sawin-Tao / Karam Prop. 1.3 in
the originals; an unsatisfiable bom instance with minUnsat >= 2 for the gap lemma; R096 / R097 on a format with
cover >= 3.

## Audit pass, run 163 (second item), 2026-12-11: lines 337 to 402 (rounds 551 to 560: R099, factor-2 lemma, R100, R101, R102)

Audited blob: ed1dc5a48a (the file after the auditor revision of run 163 for lines 233 to 336; lines 337 to 402 are
unchanged since commit dbf867c). Scope: every line read; R099, the factor-2 lemma of round 553, the reductions of
R100, R101, R102 and the audits of rounds 553, 556, 558, 560 rederived by hand. NOT done: the cited hardness results
(Chlebik-Chlebikova 100/99 and 53/52; arXiv:1612.00156 for 2(k-1)/k under UGC; arXiv:1502.03316 Corollary 15 for
1.36 on bounded degree) are quoted, not read; SAT data of rounds 551, 552, 554 not re-run; rounds 551 (idea (a)),
554 and the plan of 560 contain no claim.

### Findings

- Round 552, R099 (S_{d-1,1}(f) >= sr_K(f) for set-multilinear d-forms): same argument as R098 with a d-group torus:
  OK. Consequences (antichain supports; copy support is an antichain with the same slice cover, round 553 (i), (ii);
  transfer of the R095 gap): OK.
  N5 (sharpening, as N4 of the previous pass): the inequality holds over F itself. Put
  A_j = {w_j : w in W, w_1 = ... = w_{j-1} = 0}; sum dim A_j = dim W. For a_j in A_j choose w^(j) in W with zero
  components in groups < j and j-th component a_j. For s in {0,1}^d the vector sum_j s_j w^(j) is in W, so
  f(u_1, ..., u_d) = 0 with u_i = sum_{j <= i} s_j w^(j)_i. Expanding, the monomials are s_{j_1} ... s_{j_d} with
  j_i <= i; after s_j^2 = s_j the only one with all d variables is j_i = i, with coefficient f(a_1, ..., a_d). A
  function vanishing on {0,1}^d has zero multilinear polynomial, so f(a_1, ..., a_d) = 0. Hence
  S_{d-1,1}(f) >= sr_F(f) over every field. Test T6.
- Round 552, "what remains": the s-linear part of G H under w := psi s is G_0 l_H + l_G H_0: OK.
- Round 553, factor-2 lemma: psi is orthogonal to the w-parts of the L_i, so an A-product contributes L_0 H_1 and a
  B-product two products with a linear factor; R098 lemma (arbitrary L, Q allowed), Sawin-Tao on the projected
  antichain support, plus |P| <= |A| slices: sc(Z) <= 2|A| + 2|B|: OK.
- Round 555 / 556, R100. Hypergraph {u, v, p_uv}: every edge has a private vertex and no edge shares its two other
  vertices with another edge (simple graph), which is the hypothesis of the labelling lemma in its correct form
  (see E1 of the previous pass); VC(H) = VC(G); Sawin-Tao: OK. K_4 components (not 3-colourable) are removed with
  their cover number 3; a multiplicative gap alpha >= 1 survives the removal of a fixed additive part
  (VC - 3k >= alpha c - 3k >= alpha (c - 3k)): OK, this line is not in the file (MINOR, M4). Value-preserving
  transfers to prk (R094 / R097), cubic strength (R098), slice strength (R099): OK.
- Round 557 / 558, R101. (a) labelling on all d coordinates (one closing private vertex per edge, fresh powers
  elsewhere): OK. (b) every edge has a private vertex in parts 1..3; the three-coordinate labelling is injective per
  part because the two non-closing coordinates determine the edge; R097 applies with these three orders: OK.
  (c) OK. Constants: 2(d-1)/d under UGC as quoted; 100/99 for every d by padding a 3-coloured instance (a
  3-colouring is a d-colouring with empty classes): OK.
- Round 559 / 560, R102: greedy (D+1)-colouring and the R101 construction for d >= D + 1: OK, conditional on the
  quoted Corollary 15 of arXiv:1502.03316. For partition rank d >= 4 is needed (holds when D >= 3).
- Round 560, "str = 1 iff prk = 1": factors of a multihomogeneous polynomial are multihomogeneous: OK.

### Tests

    python3 audits/scripts/audit_slice_strength_fq_r551_560.py        (under 1 s)

      T5  R100 / R101 reduction: 118 random coloured graphs (d = 3, 4, 5): labels, antichain, sc = VC, 3-projection: all ok
      T6  R099 over F_2 (d = 4, groups of dimension 2): 300 subspaces, 2802 forms vanishing on W tested, failures: 0
      T6  R099 over F_2 (d = 5, groups of dimension 2): 60 subspaces, 1263 forms vanishing on W tested, failures: 0

### Verdict

Lines 337 to 402: R099, R100, R101, R102 and the factor-2 lemma: second AI audit: no gap found (R100 to R102
conditional on the quoted inapproximability theorems for vertex cover). One MINOR (M4), one sharpening (N5). Not
PROVEN. Next slice: from line 403 (round 561).
A later pass should look at: the three cited vertex-cover hardness statements in the originals (in particular that
the UG-hardness 2(k-1)/k of arXiv:1612.00156 is for instances with the k-partition given, and the bounded-degree
form of Dinur-Safra); str = prk data of rounds 551 to 554 (needs a SAT solver).

## Audit pass, run 164, 2026-12-11: lines 403 to 497 (rounds 561 to 572: notes on Question 6.1, R103, R104, R105, R106, subrank bound)

Audited text: proofs/SLICE_STRENGTH_FQ_CLAUDE.md, blob a257838e97 (HEAD 83d3081, before the auditor revision of this
run); lines 403 to 497 are unchanged since the research session wrote them. Read completely, line by line. Compared
with papers/partition_rank_hardness.tex lines 236 to 258 (R106, R104, R105 there) and registry rows R103 to R106.

### Scope

Rounds 561 to 566 (lines 403 to 448) are working notes: a conditional lemma, examples, conjectures C563 and C565,
numerical evidence. Rounds 567 to 571 contain R103 to R106 with proofs. Round 572 has one proved inequality.
Not done: the scripts experiments/s22/r561 to r572 were not re-run (SAT solver and Groebner tools are not
available here); the quoted theorems (Kopparty-Moshkovitz-Zuiddam Theorems 1 and 3.1, vertex-cover hardness in
arXiv:1612.00156 and arXiv:1502.03316, Nemhauser-Trotter) were not read in the original.

### Findings

- Round 561. (1,3)+(1,3) case via R099: OK. Common factor case (factors of a multihomogeneous form are
  multihomogeneous): OK. Conditional lemma: with a generic group weight every initial form is one multihomogeneous
  component; f is multihomogeneous, so f = in_w(f) lies in in_w(I) = (q1, q2) when q1, q2 is a regular sequence
  (standard fact, quoted); the (1,1,1,1) component of A q_i is nonzero only if q_i has a 0/1 multidegree, and is
  then a product in complementary groups: OK as a conditional statement. Example with one bad chamber: OK.
- Round 562. Both counterexamples to the chamber claim checked by hand (every element of the span keeps the common
  factor in each chamber; G1 = 2 z1^2 - y1 z2 and G2 = z1 (z2 - y1 - z1) are coprime and lie in (y1, z1)): OK.
  Test T5. The "refined lemma" is a conjecture and is labelled so.
- Rounds 563, 564. Conjecture C563, evidence, special case (both G_i multihomogeneous): OK. Status "open": correct.
- Round 565, 565b, 566. Literature and plans; M7 (the two forms of the KMZ rank-stratum formula are equivalent:
  codim{rank <= j} + j = min_{i <= j} codim{rank = i} + j >= min_i (codim{rank = i} + i), and <= is clear). C565
  is refuted later in the file (round 576); nothing in this slice depends on it.
- Round 567, R103: OK. Equations by z-index as stated; on S_{A,B} the forms f_w are linear in private variables
  with nonvanishing coefficients and disjoint variable sets, so the stratum piece is a torus times a product of
  hyperplanes: nonempty of codimension |A| + |B| + |W(A,B)|; the minimum over (A, B) covering E12 is VC(G) (both
  directions checked). The argument uses no property of the field. Tests T1, T2.
- Round 568, formula for |Z(F_q)| and the two bounds of R104: OK (T2: formula = brute force, 79 pairs).
- Round 568 Corollary and round 569, R105:
  G1 (GAP, repaired). The UG case (c < 4/3) needs n12 = O(VC); the proof assumes bounded degree, which the
  quoted UG source does not provide as quoted. Repaired by Nemhauser-Trotter preprocessing (|V| <= 2 VC on an
  induced subgraph, gap preserved); no degree bound is needed, q0 = q0(c), m = m(c, q). Test T4.
  G2 (OPEN GAP as stated). 'c < 1.36 via bounded-degree Dinur-Safra' for 3-tensors: R104 needs a 3-coloured graph;
  the bounded-degree instances have only a (D+1)-colouring (this is why R102 needs order d >= D + 1). The clause is
  unsupported in the Corollary of R104, in R105 and in registry rows R104, R105. The paper states only 100/99 and
  4/3. Missing: NP-hardness of vertex cover within 1.36 - eps on 3-colourable graphs with the colouring given.
  N6 (auditor note with proof): the order-d analogue. For the R101 tensors over F_q, q >= 3:
  VC - N log_q 2 <= AR_q <= VC + N log_q(q/(q-1)) + VC log_q 2, from the exact piece count
  (q-1)^{N-|S|-sum|L(w)|} prod a_{|L(w)|}, a_k = ((q-1)^k + (-1)^k (q-1))/q. With G1 and degree D this gives
  1.36 for analytic rank of order-d tensors, d >= d0(c), over every fixed F_q (conditional as R102). The piece
  count is tested (T1, d = 3, 4, q = 2, 3); the bounds are a three-line consequence. New text: needs its own review.
- Round 569, restriction of scalars: T(x, y, .) is F_Q-linear, so a nonzero value makes Tr o T(x, y, .) nonzero;
  |Z| is the same set, N' = mN, AR_q(T') = m AR_Q(T): OK. Test T3 (q = 2, m = 2, brute force on both sides).
- Round 570, audit items (i) to (iii): OK. R106 sketch: superseded by round 571.
- Round 571, R106: OK. Piece for exact zero set S: nonempty iff every edge avoiding V_d is hit and no |L(w)| = 1;
  codimension |S| + #{w : |L(w)| >= 2} (d >= 3 gives each edge a private coordinate among groups 1..d-1). Lower
  bound charging and upper bound construction checked; M6 (a cover vertex of V_d with no surviving edge does not
  occur for a minimum cover). Test T1: over all 2^N zero sets the minimum codimension of a nonempty piece equals
  VC(G) on 65 random instances, and the piece count equals the brute-force count over F_2 and F_3.
- Round 572: Q(T_G) >= nu(G) (a cell lies in the box of a matching only if its private index does): OK, test T6.
  nu <= Q <= GR = VC <= 2 nu: OK given KMZ. The triangle tensor is exactly the W tensor (T6). SAT values not re-run.
  C572 is a conjecture.
- M5: 'q0(c)' in the Corollary depends on D as written.

### Tests

    python3 audits/scripts/audit_slice_strength_fq_r561_572.py        (under 1 s)

      T1  R103/R106: min piece codimension = VC and piece formula = brute force count: 65 instances (d = 3, 4) ok
      T2  R104: (A,B) stratum formula = brute force, AR bounds: 79 (instance, q) pairs ok
      T3  R105 lemma: |Z(Tr o T, F_2)| = |Z(T, F_4)| on 6 instances ok
      T4  Nemhauser-Trotter: VC(G) = |V1| + VC(G[Vhalf]) and VC(G[Vhalf]) >= |Vhalf|/2 on 283 3-coloured graphs (60 with both parts nonempty) ok
      T5  round 562 examples: both pairs lie in an ideal of two variables; coprimality of example 2 ok
      T6  round 572: triangle tensor = W; matching boxes give unit tensors on 197 graphs ok

  The instances are small (at most 11 variables); T1 to T3 test formulas, not the hardness statements.

### Verdict

Lines 403 to 497. R103, R106 and the two bounds of R104: second AI audit: no gap found (hardness corollaries
conditional on the quoted vertex-cover theorems). Corollary of R104 and R105: second AI audit: gap repaired for the
constants 100/99 and 4/3 (G1); second AI audit: OPEN GAP for the clause 'c < 1.36' at order 3 (G2). Not PROVEN.
Next slice: from line 498 (round 573).
A later pass should look at: N6 (new auditor text); the KMZ statements and Nemhauser-Trotter in the originals;
later uses of R104 / R105 with the 1.36 clause (R115, R131 cite R104: check which constants they use).

## Audit pass, run 164 (second item), 2026-12-11: lines 498 to 538 (rounds 573 to 579: F037 notes, R107, F038, R108, R109, plane support)

Audited text: proofs/SLICE_STRENGTH_FQ_CLAUDE.md, blob 84c85764e6 (after the first auditor revision of run 164; lines
498 to 538 unchanged since the research session wrote them). Read completely, line by line.

### Findings

- Round 573: SAT data and a negative note (F037); no proof. Not re-run.
- Round 575, R107. Equations and the dichotomy at a non-private c (at most one M-edge; every other edge has a
  private x- or y-coordinate): OK. Pieces: |L(c)| = 1 empty; |L(c)| >= 2 solve for a private coordinate p_c of a
  surviving edge; the conditions p_c != 0 are 'sum of the other surviving terms != 0', nonzero polynomials (distinct
  edges at c have distinct (x, y) pairs) in coordinates other than the p_c', so the piece is a nonempty open subset
  of a graph over a torus: codimension |S| + #{c : |L(c)| >= 2}: OK. Lower bound: OK (M8: wording for fully private
  edges; one parenthesis not needed).
  G3 (GAP in the upper-bound step, repaired). The one-pass recipe can give an empty piece: explicit 5-edge instance
  in the class, both choices of coordinate fail (test T1b). Repair by iterating; each treated z-vertex lies in the
  cover and is treated once, so the final codimension is at most VC(H). Statement of R107 unchanged. Over all
  2^N exact zero sets the minimum admissible codimension equals VC(H) on 300 random instances (test T1), which
  confirms the statement independently of the recipe.
- Round 576: audit list OK. F038: x cross y = 0 iff parallel; dim Z = 4; GR = 2 < 3 = sc; count
  p^4 + p^3 - p verified for p = 3, 5, 7 (T3). The mod 17 observation: not re-run.
- Round 577: semicontinuity (fibres are cones, so the fibre dimension is upper semicontinuous on the base): OK.
  R108: OK. Matching inside the Levi-Civita support: OK (T5). Coverage statistics: not re-run.
- Round 578, R109: property (P) is exactly what the piece analysis uses; lower bound unchanged; upper bound with
  the repair G3: OK. Test T1 includes 150 members of class W. Symmetry of GR in the factors is quoted from KMZ.
- Round 579: exponent matrix of rank 6 (T4), so all nonzero coefficient vectors are equivalent to all ones (M9);
  valuation count: dim Z = 3; |Z(F_p)| = 4p^3 - 3p^2 verified for p = 3, 5 (T4). The n = 4 estimates: not re-run.

### Tests

    python3 audits/scripts/audit_slice_strength_fq_r573_579.py        (under 1 s)

      T1  R107 / R109: min admissible codimension = VC(H): 150 members of the matching class, 150 of class W ok
          one-pass recipe of round 575 gives a non-admissible zero set in 0 instances; the iterated recipe always ends within VC (iteration used in 0)
      T2  F_5 brute force on 40 instances: non-admissible pieces empty, admissible pieces within the bound; 629 of 629 admissible pieces nonempty over F_5
      T1b explicit instance (5 edges, cover = the three z-vertices): one-pass recipe fails for both coordinates, one more step gives codimension 3 = VC ok
      T3  F038: |Z(F_p)| = p^4 + p^3 - p for the Levi-Civita tensor, p = 3, 5, 7 ok (dim Z = 4, GR = 2)
      T4  round 579: exponent matrix rank 6; |Z(F_p)| = 4p^3 - 3p^2 for p = 3, 5 ok (dim Z = 3, GR = 3)
      T5  round 577: the Levi-Civita support contains a matching of size 3 ok

  Limitation of T1: the random instances never triggered the one-pass failure (the brute-force minimum cover
  prefers x- and y-vertices); the failure is shown only by the hand-built instance T1b.

### Verdict

Lines 498 to 538. R107, R109: second AI audit: gap repaired (G3: the upper-bound recipe must be iterated; statements
unchanged). F038, R108, round 579: second AI audit: no gap found. Not PROVEN. Next slice: from line 539 (round 580).
A later pass should look at: papers/partition_rank_hardness.tex Theorem R107 (line 210 onward) for the same
upper-bound wording; the n = 4 gap supports; KMZ Theorem 3.2 and Lemma 5.5 in the original.

## Audit pass of run 165 (2026-12-12): lines 539 to 633 (rounds 580 to 588: R110, R111, R112, F039, R113, R114)

Audited blob: 2d92d7b6d0 (file as of commit 28c4fcc, which is an auditor commit; last research commit 10e0184).
Two items: lines 539 to 588 (rounds 580 to 583) and lines 589 to 633 (rounds 584 to 588). Read line by line.
NOT read: the cited theorems (Strassen 1991 Lemma 5.1 / Prop 5.4, Christandl-Vrana-Zuiddam Thm 4.4 / Cor 4.5,
Tao-Sawin entropy bound, Kopparty-Moshkovitz-Zuiddam, Gowers arXiv:2105.08394, Sachdeva-Saket, Guruswami-Saket).
NOT re-run: the author scripts experiments/s22/r58*.py, every SAT / z3 computation (rounds 584 to 588: all
subrank values over F_2, F_3, F_5; the 512 and 8192 cases of R113 (c)), the 20 random graphs of r580_asym.txt,
the random graphs of r582_sq.txt and the 36 pairs of r583_prod.txt other than those listed under Tests.

### Findings by statement

- Round 580, tool: tight = injective u_i with u_1 + u_2 + u_3 = 0 on the support; R100 cells have a private
  index, so the labelling lemma gives tightness. OK (formula itself quoted).
- Example T: 3 x 3 x 3, four cells; labels of the note sum to 0 and are injective (test). (a) OK. (b) OK:
  exhaustive maximum induced matching of supp(T) x supp(T) is 6; for n = 3 an induced matching of size 14 found
  and verified. (c) OK given Q <= GR <= SR. (d) OK; MINOR: h* = 3/2 holds exactly (hand proof N1 in the
  Auditor revision; the note says "numerically").
- Data lines: path and cycle values and K_{3,3} reproduced by an independent optimiser (lower bounds 3.9667,
  4.7379 against 3.9685, 4.7397: my optimiser is cruder; all other values agree to 4 digits). The ranges for the
  20 random graphs: not re-run.
- R111: squeeze Q(T^n) <= GR(T^n) <= SR(T^n) with the tight formula below and the Tao-Sawin support bound above.
  OK, conditional on the three citations. The limits exist by the squeeze. Over a non-closed field: Q is taken
  over F, GR over the closure, Q_F <= Q_closure <= GR; the lower bound is by Strassen over F. OK.
- Exact values: tight implies antichain (if a <= b coordinatewise in the label orders and both sum to 0 then
  a = b); powers of tight supports are tight; hence SR = slice covering number. sc = 2, 6, 14 reproduced by an
  exact branch and bound, and the induced matchings give Q = GR = SR = 2, 6, 14. OK.
- Round 581 "Cycles: upper bound checked numerically only": superseded by the proof in round 582. Annotated.
- R112: T^{(x)n} = direct sum of binom(n,j) m^{n-j} copies of A^{(x)j}: OK. Additivity: for SR nothing beyond
  the covering number is needed (all supports are antichains); GR additive (product of zero sets): OK. Digits:
  binom(n,j) R(A^j) <= 2^n N^n < m, and the terms with j >= 2 sum to less than m^{n-1}: OK. T tight: OK (labels
  of the diagonal block far away, e.g. (M + i, M + 2i, -2M - 3i)). MINOR: "computable in polynomial time" for the
  limit means to any additive accuracy; the reduction is many-one. Annotated. Tests: n = 2, m = 3, 7 (27, 83)
  and n = 3, m = 2 (82 = 8 + 24 + 36 + 14).
- Cycle formula: averaging over the rotation by three positions, H(P_0) = log2 k + h(kb) etc.: recomputed, OK.
- Round 583 lemma: OK (restriction, additivity). Q(T_H) >= nu(H): OK (an edge outside the matching has its
  private index outside the chosen coordinates). F039: the bound VC |E| had no justification; supplied (N2).
- Round 584: evidence only, no claim audited. Reading note: "odd cycles reduce to the W tensor" is shown only
  for the triangle. The spectral bound 1.89 k for W^{(+)k}: OK (spectral points are additive).
- R113: both directions of the reformulation checked: (=>) the maps [id | phi_i] send A (+) W to A + S (no
  cross terms); (<=) Q(A) >= Q(S1) = Q(<r> - S2). OK. Case (a): OK (also when S2 = 0). Case (b): OK. Both
  constructions tested on 2357 random instances over F_2, F_3, F_5, F_7. Case (c): data only, not re-run.
  The target (L) itself: false over F_2 by R138 (round 648; SAT-based, not audited): annotated at line 598.
  Interface check: the R138 instance has supp p0 = {0}, supp q0 = {2,4}, supp s0 = {1,3}, pairwise disjoint, so
  R138 is consistent with cases (a), (b).
- Round 586, r = 3: OK; the restriction tested on all 512 instances over F_2, all 19683 over F_3, 400 over F_7.
  r >= 4 (F040): "a direct computation shows no maps X, Z make all slices E_mm": not checked (no claim follows).
- Round 587: the substitution and the three remainder coefficients verified on 200 random instances modulo
  1000003 (no other term appears). N3: lambda = 0 is also allowed when p_3 = 0.
- R114: (i) OK. (ii) OK (private labels injective because distinct hyperedges differ in a vertex and labels
  are generic). (iii) GAP: the projection to {1, 2, D} is not an antichain when two hyperedges agree on parts
  1 and 2 (102 of 150 random test hypergraphs). Already corrected by the author in round 634 (GR_D <= prk <= sr);
  that argument rechecked (G1). (iv) OK; point count over F_3 equals the sum over vertex covers C of
  (q-1)^(N-|C|) on 150 hypergraphs. MINOR: NP factor k/2 - 1 + 1/(2k) is 2/3 at k = 3 (known, registry row).
  Comparison line: 1.6 (k = 5), 2.08 (k = 6), limit D/2 - 3/2: arithmetic OK.

### Tests

    python3 audits/scripts/audit_slice_strength_fq_r580_583.py        (under 1 s)

      tight labels sum to 0: True injective: True
      n=1: sc 2 max induced matching 2
      n=2: sc 6 max induced matching (exhaustive) 6
      n=3: induced matching found 14 verified True ; sc 14
      path h*: max_t min(1 + h(t)/2, h(t) + t) on a grid = 1.5
      path 2..7 edges: Q~ >= 1.0, 1.9999, 2.8284, 3.0, 3.9667, 4.7379
      C3, C6, C9, C12: 1.8899, 3.7798, 5.6696, 7.5595 = (k/3) 2^h(1/3);  K33: 3.0
      m = 3: sc((A + <m>)^2) = 27 predicted 27;  m = 7: 83 predicted 83;  m = 2, n = 3: 82 predicted 82
      C3 sc(Phi^2) = 3; C6: 12; path5: 9; path6: 13; path8: 22;  P6 x C3: 6 >= max(VC nu) = 6

    python3 audits/scripts/audit_slice_strength_fq_r584_588.py        (11 s)

      t1: R113 (a), (b): restriction equals <r-1> in 2357 instances (p = 2, 3, 5, 7; r <= 6)
      t2: round 586, r = 3: restriction equals <2> in 20595 instances
      t3: round 587: substituted tensor equals <3> plus exactly the three stated remainder terms in 200 random instances mod 1000003
      t4: R138 instance: supp p0, q0, s0 = {0} {2, 4} {1, 3} pairwise disjoint: True
      t5: R114 (i) sc = VC, (ii) private labels injective, (iv) zero-set count over F_3: ok on 150 random hypergraphs (k = 3, 4); 102 of them have two hyperedges equal on parts 1, 2

### Verdict

Lines 539 to 588: R110, R111, R112, lemma of round 583: second AI audit: no gap found (R110, R111 conditional on the
quoted theorems). Lines 589 to 633: R113 (equivalence, cases (a), (b)), round 586 (r = 3): second AI audit: no gap
found. R114: second AI audit: gap repaired (step (iii); the repair is the author's own later correction, rechecked).
Not PROVEN. Next slice: from line 634 (round 589: F041, R115).
A later pass should look at: Strassen's tight formula and its field hypotheses in the original; R138 (the SAT
bound Q(A) <= 3 over F_2 decides whether (L) is false); R113 (c) for r = 4; whether papers/ still carry step (iii).
Papers: papers/partition_rank_hardness.tex Theorem R114 (line 136) already has the corrected proof (GR_D <= prk <= sr) and
the NP factor for k >= 4 only: nothing to change there.

## Audit pass of run 166 (2026-12-12): lines 634 to 665 (rounds 589 to 591: F041, R115, R116, F042, R117)

Audited file: blob 797967ca49 (HEAD 7c8c0be, before the auditor revision of this run). Checklist row 26c-21i.
Scope: lines 634 to 665 read line by line; every statement rederived by hand. Also read: registry rows R115 to
R117, the later mentions of R115 to R117 in the file (lines 739, 759, 836, 979, 986), the table and Theorems R116,
R117 of papers/partition_rank_hardness.tex (headers only, not the paper proofs: row 26c-5 still lists the paper).
NOT checked: experiments/s22/r589_gr.py, r590_psi.py (not read, replaced by an independent script; r590_psi.txt
compared: same formula); the hardness theorems of Sachdeva-Saket, Guruswami-Sachdeva-Saket, Guruswami-Saket (a
web lookup of arXiv:1105.4175 Section 4 and ECCC TR13-071 was made through a fetch agent in this run: gap in
normalized weight, weighted instances; this is a second-hand reading, not an audit of those papers); the literature
sentences of round 590 (Bik-Draisma-Lampert-Ziegler, Baily-Lampert) and "previously strength hardness was known
only for cubics"; exact strength of any f_H with k >= 3 (no test: only the two bounds).

### Findings

- F041 (round 589). All-ones 2x2x2 tensor: rank one, GR = sr = 1, VC({0,1}^3) = 2 (a cover must contain a whole
  part). OK. The rest is an assessment, no claim.
- R115, two-sided bound. T(x, .) = 0 iff the zero set of x is a cover; |Z(F_q)| = sum over covers of
  (q-1)^{N-|Z|}, between (q-1)^{N-VC} and 2^N (q-1)^{N-VC}. AR = N - log_q|Z| is the usual analytic rank when the
  part D variables are averaged out. Bounds follow (the upper one even with N - VC in place of N). OK.
- R115, Corollary. GAP (G1). The claim "VC >= c_k N on the hard instances" is supported by three half-sentences,
  none of which works (see G1 in the proof file); the author's own caveat says so. Registry row R115 is conditional
  and correct. Repair (a): gap form at linear scale suffices (no bound on VC/N needed), conditional on the form of
  the sources (weighted; replication argument written out; polynomial weights not verified). Repair (b):
  unconditional with q >= 2^N, |AR_q - VC| <= 1. "Every fixed q >= q_0" unconditionally: OPEN GAP.
- Lemma (singular locus bound). d(sum g_i h_i) in the ideal (g, h); 2r forms of positive degree vanish at 0, every
  component of their zero set has codimension <= 2r (over the closure). OK in every characteristic.
- R116. Upper bound: f_H = sum_{v in C} x_v g_v with g_v of degree k >= 1. Lower bound: d/dz_e = m_e, d/dx_v =
  sum_{e ni v} z_e m_e / x_v (multilinear, so no characteristic issue). On the stratum zero(x) = S: v outside S
  trivial; v in S: one linear equation in z supported on {e : e cap S = {v}}, with nonzero coefficients, and these
  supports are disjoint for different v. Codimension |S| + c(S); psi = min over covers; VC <= psi <= 2 VC (minimal
  covers). OK. Corollary: factors are half of R114's. M1: NP factor > 1 from k = 6 on (25/24), text says k >= 7.
  N1 (sharpening): psi >= 2 nu, so nu <= str(f_H) <= VC.
- Round 591, F042. (a) is a discussion. (b): K_n has psi = n; pendant edges at all vertices give psi = 2 VC with
  VC = number of original vertices (so no hardness). Confirmed. OK.
- R117. A partition-rank-one term has a factor free of x_D, vanishing on a hypersurface through 0 of
  (x_1..x_{D-1})-space; r such hypersurfaces meet in codimension <= r, inside {T(x, .) = 0}. prk <= sr. OK.
  Closedness: N2 (cone argument missing, supplied). Border strength bound: same. OK.
  Corollary: follows from R103, R106, R114 (iv) and R116 as audited; order-3 constants are the ones repaired in
  run 164 (100/99, 4/3), the 1.36 clause is not used here.

### Tests

    python3 audits/scripts/audit_slice_strength_fq_r589_591.py ar       (8 s)
      ar: 1160 (hypergraph, q) cases, count != formula or bound violated: 0; AR - VC ranged in [-2.098, -0.020]
      ar: q = 2^N: 300 instances, |AR_q - VC| <= 1 violated: 0
      (k in {2,3,4}, N <= 9, q in {2,3,5}: brute-force count of {x : all coefficients prod x_v = 0}; second line:
      exact integer comparison q^(N-VC-1) <= |Z| <= q^(N-VC+1) from the cover formula)
    python3 audits/scripts/audit_slice_strength_fq_r589_591.py psi      (11 s)
      psi: 143 (hypergraph, p) cases with p in {2,3,5}; brute count of V(grad f_H) != stratum formula, wrong
      exponent, psi outside [VC, 2 VC] or decomposition identity failing: 0
      psi: (VC, psi) histogram: [((1, 2), 123), ((2, 4), 20)]
      (gradient computed from the polynomial f_H by formal differentiation mod p, all points of F_p^(N+E)
      enumerated; small instances only, all with psi = 2 VC: the case psi < 2 VC is exercised only by 'nu' and
      'f042', through the combinatorial formula, not by point counts)
    python3 audits/scripts/audit_slice_strength_fq_r589_591.py f042     (37 s)
      K_n, n = 2..7: VC = n - 1, psi = n.  K_{n,n}, n = 1..4: VC = n, psi = 2n.
      pendant edge at every vertex (graphs, n <= 6): 200 instances, VC != n or psi != 2n: 0
      pendant hyperedge at every vertex (k = 3): 60 instances, VC != N or psi != 2N: 0
    python3 audits/scripts/audit_slice_strength_fq_r589_591.py nu       (2 s)
      nu: 400 random k-uniform hypergraphs (not partite), max(VC, 2 nu) <= psi <= 2 VC violated: 0; psi < 2 VC in
      88 of them
  Not tested numerically: R117 (hand only); any lower bound on strength itself.

### Verdict

R115 (bound), R116, R117, F041, F042: second AI audit: no gap found (hardness corollaries conditional on the quoted
vertex-cover theorems). Corollary of R115: second AI audit: gap repaired in forms (a) (conditional on the gap form
and polynomial weights of the sources) and (b) (unconditional, q >= 2^N); the original form is an OPEN GAP. Four
annotations and an Auditor revision (G1, M1, N1, N2) in the proof file; pointers appended to AUDIT.md,
CHANGELOG.md, THEOREM_REGISTRY.md. Next slice: from line 666 (round 593: F043, Chow rank of cubics). A later pass
should look at: the weights in Sachdeva-Saket Section 4 and the UG source (for G1 (a)); Theorems R116, R117 in the
paper against these notes; a point-count test of R116 on an instance with psi < 2 VC.

## Audit pass of run 166, second item (2026-12-12): lines 666 to 716 (rounds 593 to 599)

Audited file: blob after the first auditor revision of run 166 (commit 399ca8f); the audited lines are unchanged
since the research session wrote them. Checklist row 26c-21j.
Scope: lines 666 to 716 read line by line. Proof content: sandwich R/6 <= Chow <= R (593), permanent
characterization and Glynn bound (596), derivative bound (597), Lemma R118 with corollaries and the C598
counterexample (598), exact reformulation of Q(T_H) (599). The rest (C594, F043, F044, C597, data lines) is
conjecture, assessment or SAT report.
NOT checked: all SAT / z3 scripts and outputs r594 to r599 (not read, not rerun; partly replaced by exhaustive
computations below); Hastad's construction as summarized in round 595; the literature sentences (Shitov,
Brand-Kaski-Wang Remark 1, Hazan-Safra-Schwartz, depth-3 separations); the Jordan pencil data of round 596.

### Findings

- Round 593. Chow <= R: each rank-one term is a product of three linear forms. R <= 6 Chow: the block-trilinear
  component of l_1 l_2 l_3 is sum over the 6 bijections, a formal identity over any field. Chow >= str >= sr;
  R(T_G) = |E| (flattening on the private factor); S_{d-2,1,1}(f_H) in [VC, |E|] (>= S_{d-1,1} >= sr = VC by
  R099; each monomial is a product of linear forms). OK.
- Round 596. Block-trilinear part = permanent of M (column k in block k). Glynn with n = 3: four terms, the k-th
  factor a combination of column k, so 4 rank-one tensors when 2 is invertible. OK.
- Round 597. Second partials of l_1 l_2 l_3 lie in span(l_1, l_2, l_3) (formal derivatives, any characteristic);
  for f_T the mixed second partials are the slices T(., y, z) etc. and span V_1* + V_2* + V_3* when T is concise.
  OK. Pencil value (2n + 2)/3: OK.
- Round 597 (cont.). nu <= Q <= GR = VC <= k nu: OK (Q <= GR is quoted from KMZ). M1: "(k = 2 is C572)" inaccurate.
- R118. The functional lambda with all lambda_i != 0 turns <q> of order k + 1 into a tensor equivalent to <q> of
  order k and T_H into S_mu, mu_e = sum_i lambda_i C_ie. OK. (a): rank <= term rank = nu (Koenig). OK.
  (b) and the consequence chain: correct implications between conjectures.
- Correction of round 598 (F045). Support of F[Z/2] pairwise intersecting (all six pairs checked), Q = 2 in
  characteristic != 2, Q = 1 over F_2. OK.
- Round 599, reformulation. (A_1 (x) ... (x) A_k (x) C) T_H = sum_j (sum_e c_je a_e) (x) e_j, which equals <q> iff
  sum_e c_je a_e = e_j^{(x)k} for every j; C is unconstrained because the z_e are private. Both directions OK.

### Tests

    python3 audits/scripts/audit_slice_strength_fq_r593_599.py perm     (under 1 s)
      perm: 160 random triples of linear forms over F_2, F_3, F_5, F_7; block-trilinear part != permanent or Glynn
      (4 rank-one terms, p odd) != permanent: 0
    python3 audits/scripts/audit_slice_strength_fq_r593_599.py chow     (1 s)
      chow: 43680 products of three linear forms; max rank of 2x2x2 over F_2: 3
      chow: (R, Chow) histogram over all 255 nonzero 2x2x2 tensors over F_2: [((1, 1), 27), ((2, 2), 162),
      ((3, 3), 66)]  Chow != R: 0
      (Chow <= 2 decided exactly: f + p in P for some product p; Chow = 3 otherwise since Chow <= R <= 3)
    python3 audits/scripts/audit_slice_strength_fq_r593_599.py q        (13 s)
      q: parity configuration P, nu = 1: Q_F2(T_P) >= 2: False; Q_F3(T_P) >= 2: False
      q: positive control {000, 111}: Q_F2 >= 2: True
      q: k = 2, all bipartite graphs with nu = 1 on parts (2,2), (2,3) over F_2, F_3 and (3,3) over F_2: 83 cases,
      Q >= 2: 0
      q: k = 3, all 80 supports H in [2]^3 with nu = 1 over F_2: Q(T_H) >= 2 in 0 cases
      (exhaustive over all vectors u^f_v in F_p^2, span membership by Gaussian elimination)
  Not tested: the derivative bound (hand only); anything at nu >= 2.

### Verdict

Second AI audit: no gap found (R118, corollary (a), sandwiches and bounds of rounds 593, 596, 597, F045, the
reformulation). One MINOR annotation (M1) and two data notes (N1, N2) in the proof file. Nothing appended to the
shared files. Next slice: from line 717 (round 600: R119, subrank of hypergraph tensors = matching number,
NP-hardness of subrank). A later pass should look at: C594 on 2 x 2 x 3 and 2 x 3 x 3 over F_2 by the same
exhaustive method (needs C); R118 at k = 2 with nu = 2.

## Audit pass 2026-12-12 (run 167): lines 717 to 789 (rounds 600 to 610)

Audited blob: proofs/SLICE_STRENGTH_FQ_CLAUDE.md at commit 2836f5c (lines 717 to 789 unchanged since the research
session wrote them). Scope: read completely, every step rederived by hand: R119 and its two corollaries, round 601
(R120), round 602 (R121 (a), (b), (c)), rounds 604, 605 (assessments F046, F047), round 606 (F048), round 608 (hand
proof for the 8-edge example), round 609 (tools (1) to (3)), round 610 (R122). Not audited: the data files
r600_bound.txt, r601_mf.txt, r601_ex.txt, r606_mixed.txt, r610_tight.txt and the SAT runs (not re-run); the quoted
theorems (Karp, Kann, Hazan-Safra-Schwartz, Aharoni, Gallai-Edmonds, Derksen-Makam-Zuiddam) are taken as stated;
the Hazan-Safra-Schwartz abstract was looked up (one web lookup).

### Findings

- R119 (Q(T) <= m(T)). OK. Det(<q>) = 1 (only sigma_f = id). Expansion: the sum over sigma_f of
  sgn(sigma_f) prod_i A_f[sigma_f(i), a^i_f] is the determinant of the q x q matrix with columns a^1_f, ..., a^q_f of
  A_f; zero unless the a^i_f are pairwise distinct. The q support elements are distinct (distinct first coordinate).
  No use of the characteristic. The bound depends on the basis in which the support is taken; it holds in each.
- Corollary 1 (Q(T_H) = nu(H)). OK. m(T_H) = nu (support elements = edges); Q >= nu by projecting the vertex
  coordinates onto the matched vertices and the private coordinates onto the matched edges.
- Corollary 2. OK, conditional on the sources. M1: ECCC TR03-020 states O(k / ln k) for k-DM and 54/53 - eps,
  30/29 - eps, 23/22 - eps for 4-DM, 5-DM, 6-DM. The tensors have polynomial size (private side |E|).
- R120. OK. Ratio k - 1: truncated projective plane of order k - 1 (nu = 1, tau = k - 1).
  Last sentence (Q~ between nu and tau through R110/R111): order >= 4 reference not available; true by G2. Annotated.
- R121 (a). OK. The composed polynomial is identically zero as a polynomial in the map entries, so the argument
  covers both the Zariski closure and the F((eps)) definition of border subrank.
- R121 (b). OK. M_m (x) H is m disjoint copies of H; (H + M_m)^{(x)n} is the disjoint union over subsets; the
  coefficient binom(n, j) nu(H^{(x)j}) is < m when m > 2^n |E|^n; the digit of m^{n-1} is n nu(H).
- R121 (c). GAP at order >= 4 (G2): Strassen's tight formula is an order-3 theorem. Withdrawn by the author in
  round 942 (registry), place not annotated. Repaired by a direct proof (maximal matching in a type class), written
  in the Auditor revision: lim nu(H^{(x)n})^{1/n} = 2^{max_P min_f H(P_f)} for every k. Second AI audit: gap repaired.
- Rounds 604, 605. No claim beyond assessments; the facts used are correct (0/1 matrix of rank one is a rectangle;
  private flattening has rank |E|).
- F048. OK with the reading N1 (sigma_1 is a permutation of the set I2 u I3, and so on).
- Round 608. GAP in a step (G1): the memberships C z_p1 in <e_i>, A x_p6 in <e_j>, A x_p7 in <e_i> are not forced
  (cancellation in the off-diagonal entry (i, j); explicit instance in characteristic 2 in the script). The weaker
  fact that the images of y2, y3 vanish outside rows i, j is forced and suffices. Second AI audit: gap repaired;
  Q = 3 over every field unchanged.
- Round 609. (2) OK: each slice of R is killed by a rank q - 1 map on one factor of the target, and a hyperplane
  restriction of <q> restricts to <q - 1> (shear on a coordinate where the normal is nonzero, delete it in the other
  factors); images of slices stay slices. (3) OK: edges touching U have slice rank <= |U|;
  nu(G) = |A| + nu(G - A) for the Gallai-Edmonds set A; the rest is stated as unproved.
- R122. OK. L avoids each of the finitely many hyperplanes iff it is contained in none (Q infinite).

### Tests

    python3 audits/scripts/audit_slice_strength_fq_r600_610.py      (40 s)
      T2 2x2x2 over F_2: tensors with Q >= 2: 108  violations of R119: 0  of F048: 0
      T3 round 608 example: nu = 3  m_f (free = X, Y, Z) = [4, 4, 4]
         image of y2 with C z_p1 = e_i + e_j, A x_p6 = e_i: [[1,0,0,0],[0,1,0,0],[0,0,0,0],[0,0,0,0]]  diagonal: True
      T4 truncated Fano: nu(H) = 1  nu(H x H) = 4
         padding formula nu((H + M_m)^2) = m^2 + 2 m nu(H) + nu(H^2): 80 instances, failures: 0 ;
         nu(H^2) > nu(H)^2 in 8
      T5 R122 on all 255 supports in [2]^3: tight: 32  mismatches with brute force (labels in [-3,3]): 0
      T1 2x2x2x2 over F_2: tensors with Q >= 2: 648  violations of R119: 0  tensors with all m_f >= 2 but Q = 1: 60055
  Scope of T1, T2: with all sides 2 and q = 2 the maps are invertible, so the tensors with Q >= 2 are the orbit of
  <2> (648 = 6^4 / 2, 108 = 6^3 / 2): a weak test of R119 (it checks the expansion on one orbit, in every basis).
  Not tested: R119 with q >= 3 or non-square maps; Q <= 3 for the 8-edge example by machine (hand proof only);
  the new claim G2 beyond one example (n = 2).

### Verdict

R119, Corollaries 1 and 2, R120, R121 (a), (b), F048, round 609 (2), (3), R122: second AI audit: no gap found.
Round 608: second AI audit: gap repaired (G1). R121 (c) at order >= 4: second AI audit: gap repaired (G2, a new
proof that no one else has checked). Three annotations and an Auditor revision in the proof file; pointers
appended to AUDIT.md, CHANGELOG.md, THEOREM_REGISTRY.md. Next slice: from line 790 (round 611: R123). A later pass
should look at: G2 by a second reader; whether the paper (papers/partition_rank_hardness.tex) can restore the
order >= 4 asymptotic statements with G2; R119 at q = 3 on 3x3x3x3 samples (needs C).

## Audit pass 2026-12-12 (run 167, second item): lines 790 to 826 (rounds 611 to 617)

Audited blob: proofs/SLICE_STRENGTH_FQ_CLAUDE.md at commit 0357ded (these lines unchanged since the research session).
Scope: read completely and rederived by hand: R123, round 612 (definitions, assessment), R124 (reduction, soundness,
completeness), round 614, R125 and the split bound. Not audited: r611_tighttest.txt, r613_oblique.txt, r615_ann.txt,
r617_split.txt (not re-run); CGLV Section 2.1 and Chlebik-Chlebikova not looked up (taken as stated). No script
this pass: every check was by hand, nothing was tested by machine.

### Findings

- R123. MINOR (M1): the field of the bases. As written ('input over Q', 'some bases') the statement reads as
  tightness over Q, for which the test is wrong (Q(i) multiplication tensor: accepted, not tight over Q). Over the
  algebraic closure the statement is correct; registry already reworded in round 619. Annotated. N1: integer
  weights follow from R122 applied to the eigenvalue labels, without cocharacters.
- Round 612. Definitions only. The unfinished sentence about k = 2 is settled in R124 (partial matching).
- R124. OK. Atomic facts verified; triples share at most one group; position sums K make cross pairs incomparable
  (no common group: three nonzero differences with sum 0; one common group: two nonzero opposite differences).
  Injectivity per part holds for generic positions (N2).
- Round 614. OK; explicit instance for 'oblique but not tight' added: (x, y, z), (x, y, not z).
- R125. OK conditional on the quoted constants. Split bound: T_G = T_A + T_(E minus A), Q(T_A) = nu(A) (R118, k = 2),
  sr of the rest <= tau, and Q(S + R) <= Q(S) + sr(R).

### Verdict

Second AI audit: no gap found (R123 over the algebraic closure, R124, R125, split bound). One MINOR and notes in
the proof file; nothing appended to the shared files. Next slice: from line 827 (round 618: F049). A later pass
should look at: R124 by machine on a few formulas (antichain orderability by SAT or brute force on tiny instances);
the Chlebik-Chlebikova constants at the source.


## Audit pass 2026-12-12 (run 168): lines 827 to 895 (rounds 618 to 626)

Audited blob: 5219ca9230 (HEAD 38716e6; lines unchanged since the research session). Scope: round 618 (F049),
620 (C620), 621 (F050), 622 (F051), 623 (R126), 624 (R127), 625 (R128), 626 (R129), read line by line. Data
sentences (r618, r620, r621, r622, r625, r626 outputs) were read, not re-run, except the 9-edge instance of round
622, which was re-verified independently. External sources: arXiv:2307.11689 looked up (see M2); Strassen,
Sawin-Tao / Karam, Aharoni, R111's sources not read. Registry rows R126 to R129 and the round 942 note in
proofs/STATUS_ROUTE_B_CLAUDE.md were read.

### Tests

Command: `python3 audits/scripts/audit_slice_strength_fq_r618_626.py` (19 s). Output:

    t1 ok: nu(H) = 2, perfect matching of H^2 found (9 edges)
    t2 ok: tau(H) = min(m, VC(G)) + m and tight labels on 108 instances of round 625
    t3 ok: VC(G'') = N0 iff VC(G0) > t on 179 instances; 24 instances (all with t = n - 1) have part-1 vertices in no cell
       degenerate: n = 2, E0 = {}, t = 1: tensor is 2 disjoint stars, sr = asymptotic sr = 2 < 2k = 4 predicted for Q~
    t4 ok: explicit restriction to the unit tensor of size nu(projection) on 200 instances of round 618

t2 also checks injectivity of the base-M labels on the square for the instances with at most 12 cells. The
entropies and the convex programs were not recomputed by machine (the two distributions were checked by hand).

### Findings

- Round 618. OK, and stronger than stated: Q(T) = bipartite matching number of the projection to parts 1, 2 over
  every field (upper bound R119 with factor 3 free; lower bound by w_{e_i} -> g_i, everything else in factor 3 to 0).
- Round 620. OK. s = 24 f_H; (2) needs only alpha beta gamma delta = 1/24 per matched edge (no fourth roots);
  (3) grad(s o L)(y) = L^T grad s(Ly), dimension count over the algebraic closure.
- Round 621. OK (fields with a primitive 8th root of unity, characteristic >= 5).
- Round 622. OK; instance re-verified (t1). nu(H^2) > nu*(H)^2 is consistent: the product hypergraph has k vertices
  per edge, so fractional covers do not multiply.
- R126. OK conditional on the quoted 3DM statement. M2: the source states it without proof.
- R127. GAP of the kind found in run 167 (Strassen at order 4), already repaired twice (G2 here): by G2 of run 167
  and by the author's round 942 argument (regular powers plus Aharoni), which was rechecked.
- R128. GAP, repaired (G1): Strassen's lower bound is not available at order 4 and the author withdrew the order-4
  statement. New proof of 'asymptotic slice rank = 2^{max_P min_f H(P_f)} for tight supports of every order':
  powers of tight supports are tight, Sawin-Tao gives sr(T^n) = tau(Gamma^n), type-class cover for the upper
  bound, type-class maximal matching (run 167) for the lower bound. (1) and (2) of the round are correct.
- R129. M1 (MINOR, missing case): t = n - 1 with isolated vertices of G0 breaks the equivalence as written
  (two isolated vertices, t = 1); take t <= n - 2. Otherwise OK: order 3, so Strassen and R111 apply.

### Verdict

R126, R127, R129: second AI audit: no gap found (after the annotations; R126, R127 conditional on the quoted 3DM
statement). R128 at order 4: second AI audit: gap repaired (new auditor proof, not checked by anyone else; it
restores the statement withdrawn in round 942). Not PROVEN. Next slice: from line 896 (round 627: F052). A later
pass should look at: G1 of run 168 and G2 of run 167 by a human (both are new text); the 'exactly three' 3DM
statement at its source (Papadimitriou-Yannakakis adaptation); the convex programs of r625, r626.


## Audit pass 2026-12-12 (run 168, second item): lines 896 to 939 (rounds 627 to 630)

Audited blob: lines unchanged since the research session (HEAD c9004bc). Scope: round 627 (F052, C627), 628
(exception and data), 629 (F053), 630 (geometric and analytic rank data), read line by line. These rounds contain
two exact examples with proofs, one exact exception, two small exact facts, and data reports. Data (r627, r628,
r629, r630 outputs) read, not re-run. Nothing is registered from these rounds.

### Tests

Command: `python3 audits/scripts/audit_slice_strength_fq_r627_630.py` (0.3 s). Output:

    t1 ok: e000+e111+e222+e102 : rank-one elements of the a-slice space span a plane over F_2, F_3, F_5
    t1 ok: e000+e111+e222+e012 : rank-one elements of the a-slice space span a plane over F_2, F_3, F_5
    t1 ok: labels of round 627 sum to zero on the support
    t2 ok: nu = 3, nu_ind = 2, tau = 3; restriction to <3> over F_2 with a-functionals a2, a1+a3, a0+a3: b-functionals (bitmasks) (18, 3, 4) c-functionals (1, 18, 8)

### Findings

- Round 627 (F052). OK over every field. Slice space {[[x,0,y],[0,y,0],[0,0,z]]}: for y != 0 the minor on rows
  0, 1 and columns 1, 2 is -y^2, so rank-one elements have y = 0 and span a plane; a restriction of a 3x3x3 tensor
  onto <3> uses invertible maps, and 'slice space spanned by rank-one matrices' is invariant. Q >= 2 from the
  induced pair. Second example (extra cell 012): minor on rows 0, 1 and columns 0, 2 is x^2; same conclusion.
- Round 628. OK. The exception re-verified: nu = 3, nu_ind = 2, and a restriction onto <3> over F_2 with the
  stated a-functionals found independently (b-functionals b1+b4, b0+b1, b2; c-functionals c0, c1+c4, c3). Q <= 3
  because tau = 3 (a0, c1 and one more vertex). Tightness of this support was not checked.
- Round 629. OK. (a), (b) are identities; the counts add up to 231 and to 54 = 29 + 25. MINOR (N1): the text says
  '231 random tight supports of rounds 627-628' while those rounds report 63 + 177 = 240 cases; the difference
  (9) is not explained in the file (presumably the script regenerates a slightly different sample). No statement
  depends on it.
- Round 630. Numerical report. The inference 'a top component of dimension N - 2 with p^dim points would force
  values <= 2' assumes a component defined over F_p with about p^dim points (Lang-Weil); as the text says, the
  conclusion GR = tau is numerical, not proved.

### Verdict

Second AI audit: no gap found (F052 and the second example over every field; the round 628 exception over F_2;
facts (a), (b) of round 629). One reading note (N1). Nothing appended to the shared files; no edit of the proof
file. Next slice: from line 940 (round 631 onward).


## Audit pass 2026-12-12 (run 169): lines 940 to 1011 (rounds 631 to 637)

Audited blob: lines unchanged since the research session (HEAD 857f2bb). Scope: round 631 (observation, lemma,
F054), 632 (R130), 633 (R131), 634 (correction of the proof of R114, R132), 636 (R133), 637 (reduction lemma,
R134), read line by line; every proof redone by hand. The two 'why this stays open' paragraphs (C636) contain no
claim. Author scripts r631 to r636 were not read or re-run; their quoted numbers were recomputed where stated below.

### Tests

Command: `python3 audits/scripts/audit_slice_strength_fq_r631_637.py` (11 s). Output:

    t1: 60 pairs and 60 squares: violations of the lemma 0; tau(H^2) > tau^2: 2, < tau^2: 7, = : 51
    t1: example tau = 2, nu = 2, tau(H^2) = 6, edges [(0, 2, 1), (1, 2, 2), (2, 0, 2), (2, 1, 0), (2, 1, 1)]
    t2: 5160 triples (n0, t, eps): ceil((1-eps) n) = m+t+1 always; max m eps / n0 = 0.965, max z (1-eps)/(n0+2) = 0.8595238095238096
    t3: stratum formula = brute force count of Z(F_q) on 34 (graph, q) pairs
    t3: R104 bounds hold for q in {2,3,4,7,16,2^20}; R131 (b) decision correct on 240 instances (120 yes) at q = 2^(4(n12+m)), exact arithmetic
    t4: E[bias] over all 256 tensors (n = 2, q = 2) = 37/64 = closed form, <= 3 q^-n = 3/4
    t5: n = 2, j = 2, q = 2: formula 241/1024 = brute force over 256 tensors = 0.235352
    t5: n = 3, j = 2: E[bias] Q^n = 3.707 (bound 66)
    t5: n = 3, j = 3: E[bias] Q^n = 4.341 (bound 146)
    t5: n = 4, j = 2: E[bias] Q^n = 3.452 (bound 66)
    t5: n = 2, j = 3: E[bias] Q^n = 5.860 (bound 146)  [j > n: outside the theorem]
    t5: linear Cauchy-Davenport in F_4 over F_2: 16 pairs of nonzero subspaces, violations 0
    t5: linear Cauchy-Davenport in F_8 over F_2: 225 pairs of nonzero subspaces, violations 0
    t5: linear Cauchy-Davenport in F_32 over F_2: 139129 pairs of nonzero subspaces, violations 0
    t5: Gaussian binomial [j, a]_q <= 4 q^(a(j-a)) for q <= 5, j <= 11
    t5: exponent e(a, b) <= -jn for all 1 <= a, b <= j <= n <= 29
    t6: arithmetic of the reduction lemma: under (*), GR >= (1 - eps) n (the '- 1' of the text is slack)

### Findings

- Round 631. OK. Kronecker square: two pair-edges agreeing in the k non-private parts are equal (H simple), which is
  the corrected hypothesis of the labelling lemma (E1 of the earlier pass), at any order by generic labels. Lemma:
  the sets D_{e'} = {v : (v, e'_f) in D} cover H and live on disjoint vertex sets for e' in a matching. The sentence
  'tau = nu and a minimum cover inside one part give tau(H^2) = tau^2' is correct. Data: both directions
  (tau(H^2) above and below tau^2) reproduced on an independent sample (t1); the specific counts 10 and 8 of 65 not
  re-run.
- Round 632 (R130). OK. (a) fraction <= 3^r q^{r(n + n^2) - n^3} with r < (1 - eps) n. (b) N -> ceil((1 - eps) N)
  is nondecreasing with steps 0 or 1 and unbounded, so z exists; m <= (n0 + 1) / eps (t2). The support of S
  satisfies the corrected labelling hypothesis (graph cells: no second edge on the same two vertices; diagonal
  cells disjoint), so sr(S) = VC(G) + m; GR(S) = VC(G) + m is R107 for the private-vertex / matching class.
  Vertex cover on graphs with a given 3-colouring: as in R100.
- Round 633 (R131). OK. (a) closed form confirmed exactly (t4). (b) the stratum formula for |Z(F_q)| rederived
  (sum over supports A, B of the nonzero coordinates on V1, V2 with A u B independent of (q - 1)^{|A| + |B|}
  q^{sum_w deg w - #{w with a neighbour in A u B}}) and equal to brute force (t3); with q >= 2^{4 (n12 + m)} the
  total error is in [-1/4, 1/4]; the decision is correct in exact arithmetic on 240 padded instances (t3).
  MINOR: the Remark 'R114 with R097 should carry over' is the route withdrawn in round 634; annotated.
- Round 634. OK. GR_D <= prk: each partition-rank-one term has a multilinear factor without x_D; r such
  hypersurfaces through 0 meet in codimension <= r and T(x, .) vanishes there. GR_D(T_H) = VC(H) by coordinate
  subspaces. R132 (a): n^a + n^{D-a} <= n^{D-1} + n. (b): the diagonal edges are disjoint edges on fresh vertices.
- Round 636 (R133). OK. Pr_T[T(x, y, .) = 0] = q^{-n t}: the map T_c -> sum T_abc x_a y_b is F_q-linear onto XY.
  Both exponent cases redone and checked for all a, b <= j <= n <= 29; Gaussian binomial constant 4 checked;
  Cauchy-Davenport for prime degree is cited (Bachoc-Serra-Zemor), confirmed exhaustively in F_4, F_8, F_32 over
  F_2. All four quoted numbers reproduced (t5). Note N2: at j = 1 this is R131 (a) with constant 18.
- Round 637 (R134). OK, hand only. Reduction lemma: dim V = max_r (dim stratum_r + n - r); projective dimension
  theorem for the cone X_{r0}. Elimination: the projection P^{l-1} x A^{n^3} -> A^{n^3} over Z is closed, its image
  is cut out by finitely many integer polynomials, and formation of the image commutes with passing to geometric
  fibres, so the degree bound D(n, eps) does not depend on q; properness of the bad set from codim (n - r0)^2 >=
  (eps n)^2 >= n >= l for n >= 1 / eps^2. Note N1: the conclusion is GR >= (1 - eps) n (the '- 1' is slack).
  No machine test of R134 (it would need Groebner bases).

### Verdict

Second AI audit: no gap found (round 631 lemma, R130, R131, correction of R114, R132, R133, R134). One MINOR
annotation (stale R097 remark in round 633), two reading notes. R133 is conditional on the cited linear
Cauchy-Davenport theorem; R134 on the main theorem of elimination theory over Z. Not PROVEN. Nothing appended to the
shared files. Next slice: from line 1012 (round 639).


## Audit pass 2026-12-12 (run 169, second item): lines 1012 to 1075 (rounds 639 to 644)

Audited blob: lines unchanged since the research session (HEAD 857f2bb, before the auditor commits of this run).
Scope: rounds 639 (data), 640 (R135), 641 (F055), 642 (C642, graph reformulation), 643 (reformulations (i) to (iv)),
644 (R136), read line by line; proofs of R135 and R136 redone by hand. Author scripts r639 to r644 not read or
re-run; the 'Q_F2 >= 6' and SAT statements about the one-clause gadget not re-run.

### Tests

Command: `python3 audits/scripts/audit_slice_strength_fq_r639_644.py` (46 s). Output:

    t1: 2102 random tight supports: (T1), (T2) hold; 508 with nu_ind <= 1, all in a slice or a star (stars have <= 3 cells)
    t1: Lemma B over F_2: 4096 star tensors in format 2x2x2, equal to <2>: 0
    t1: Lemma B over F_3: 531441 star tensors in format 2x2x2, equal to <2>: 0
    t2: F055: tight (labels ([2, 1, -13, -6], [-2, 27, -19, -9, -10], [23, 8, None, 17])), nu = 3, nu_ind = 2, restriction = <3> over Z
    t2: degree-3 example of round 642: tight, nu_ind = 2, restriction (auditor's functionals) = [((0, 0, 0), 1), ((1, 1, 1), 1), ((2, 2, 2), 1)]
    t3: 300 random tight supports of degree <= 2: induced matchings = non-surrounding independent sets, all subsets
    t4: K4: OPT = 1, penalty form (ii) = 1; double subdivision: OPT = |E| + 1; text (iv) predicts |E| + 1; auditor's formula |E| + 1
    t4: K33: OPT = 2, penalty form (ii) = 2; double subdivision: OPT = |E| + 1; text (iv) predicts |E| + 2; auditor's formula |E| + 1
    t4: prism: OPT = 2, penalty form (ii) = 2; double subdivision: OPT = |E| + 1; text (iv) predicts |E| + 2; auditor's formula |E| + 1
    t4: K4 minus an edge: OPT = 2, penalty form (ii) = 2; double subdivision: OPT = |E| + 1; text (iv) predicts |E| + 2; auditor's formula |E| + 1
    t4: claw: OPT = 2, penalty form (ii) = 2; double subdivision: OPT = |E| + 2; text (iv) predicts |E| + 2; auditor's formula |E| + 2
    t4: K33 minus an edge: OPT = 2, penalty form (ii) = 2; double subdivision: OPT = |E| + 2; text (iv) predicts |E| + 2; auditor's formula |E| + 2
    t4: statement (iv) of round 643 fails on 3 of 6 graphs
    t5: one-clause gadget: 13 cells, format (7, 8, 9) (sorted [7, 8, 9]), nu_ind by brute force on the support = 6, DP = 6, tight: True
    t5: exact method (clause choices x cycle DP) = brute force on 25 small gadgets
    t5: 129 gadgets (123 satisfiable, 6 unsatisfiable): subcubic, properly coloured, degree 2, tight (129 of 129), OPT <= sum 2k, equality iff satisfiable

### Findings

- Round 639. Data and a heuristic conclusion; no claim to check. Not re-run.
- Round 640 (R135). OK. (T1), (T2) as stated (labels in a torsion-free group). Lemma A redone: with centre x and
  e = (x1, x2, e3), f = (x1, f2, x3), g = (g1, x2, x3), a further cell h sharing exactly one coordinate with each of
  e, f, g is impossible if it shares coordinate 1 or 2 with e, and equals (g1, f2, e3) if it shares coordinate 3:
  the Fano quadruple. So a tight support with nu_ind <= 1 outside a slice has exactly three cells (sharper than
  'in a star'). Lemma B redone: the three cases (y', v' and u', z' independent; v' in span(y') or y' = 0; u' in
  span(z') or z' = 0) are exhaustive; exhaustive machine confirmation over F_2 and F_3.
- Round 641 (F055). OK. Labels found, nu = 3 (three c-values, so also sr <= 3), nu_ind = 2, and the displayed
  functionals give exactly <3> over Z.
- Round 642. OK. The degree-3 example: nu_ind = 2, and Q = 3 over every field by an explicit restriction found by
  the auditor (a0, a2, a1; b3, b2 - b0, b1; c1 + c3, c0, c2). Graph reformulation confirmed on all subsets of 300
  supports. The counts 1090, 804, 5 of 260 not re-run.
- Round 643. (i), (ii), (iii): OK. (iv): ERROR (E1), no consequence. The formula
  OPT(H'') = |E(H)| + max_I (|I| - s(I)) is false for K_{3,3} and the prism (cubic) and for K4 minus an edge.
  Correct formula |E(H)| + max over all subsets I of (|I| - e(I) - c(I)), c = number of all-degree-3 tree
  components of H - I; proof in the Auditor revision of the proof file; confirmed exhaustively on six graphs.
  The Fernau-Manlove citation was not opened.
- Round 644 (R136). OK. Forward direction and upper bound redone (runs, sum (g_i - 1) = 2 d_x also when S misses
  the cycle; attachments pairwise at distance >= 3; 3 #(clause cells in S) <= 2 sum d_x). N1: the colouring exists
  without search. N2: tightness holds for every instance by a triangular parametrisation (the text gives a sketch
  and a numerical check). Machine: 129 gadgets, of which only 6 unsatisfiable (the 8-clause formula on three
  variables and five formulas with repeated variables, which the graph argument allows); exact optimum by
  enumeration of clause choices and a cycle DP validated against brute force.

### Verdict

R135, F055, R136: second AI audit: no gap found. Round 643 (iv): ERROR in an unregistered remark (counterexample
K_{3,3}), corrected formula supplied, conclusion unchanged. Not PROVEN. Pointers appended to AUDIT.md and
CHANGELOG.md. Next slice: from line 1076 (round 645: R137). A later pass should look at: more unsatisfiable
instances for R136 (needs a faster exact solver); E1's formula by a second reader; the SAT statements about Q on
the one-clause gadget.


## Audit pass 2026-12-12 (run 170): lines 1076 to 1167 (rounds 645 to 655)

Audited text: proofs/SLICE_STRENGTH_FQ_CLAUDE.md as of commit 1cb39f9 (lines 1076 to 1167 unchanged since the research
session wrote them). Two checklist rows: 26c-21q (lines 1076 to 1130, rounds 645 to 650) and 26c-21r (lines 1131 to
1167, rounds 652 to 655). Read completely, line by line.

### Scope

Checked by hand: R137; the reduction and the cases (i), (ii) of the star lemma (round 647); R138 including the lemma
Q(S + R) <= Q(S) + sr(R) (re-derived: kill each slice term by one hyperplane through an index of its vector, <r> goes
to <r-1>); remarks of 649; the Det-type paragraph and R139 (entropy computation redone); the reformulations of 653;
R140 (every case).
Checked by machine: see Tests. NOT checked: the author's SAT scripts were not re-run; the F_2 statements for
C3+C3+C3 and C5+C3 (round 645), C9 with counts (3,3,3) (round 652), the random-star statistics of 647 to 650
(400 / 300 / 150 / 600 stars, 28/120, 21/40), the search of round 650 and the time-outs are not reproduced.

### Findings

Slice 26c-21q
- R137: OK. Lower bound: an independent set of the cell graph is an induced matching because a cell in the box would
  have all three values shared. Upper bound: Q <= sr <= covering number = |V| - nu(Gamma) (Gallai, singletons allowed
  because of private values) = alpha(Gamma) (Konig). Note N1: the Sawin-Tao equality and tightness are not used; only
  the trivial inequality sr <= covering number.
- Remarks of 645: W is the triangle (checked on the cells); 2^{h(1/3)} k bound correct; sr(C_{2k+1}) = k + 1.
- Round 647: OK. Reduction (R_W is the star with the stated vectors), induction, cases (i), (ii) verified; the maps of
  (i) tested on 1600 random stars over F_2, F_3, F_5, F_7 (all three pairs).
- R138: OK for the theorem. MINOR M1: 'entries in {-1, 0, 1}' is false over Z (entries -3, -3, -2, -2); annotated;
  the registry row repeats the phrase (pointer appended). S + A = <5> over Z verified. Supports of u, u', w' are
  pairwise disjoint (the open case of 647). Q(A) >= 3 follows by hand; Q_F2(A) >= 4 false by exact enumeration.
- Round 649: OK (remark on the maximal jump is the lemma). Round 650: MINOR M2: 'GR >= 4 in characteristic 0' is an
  extrapolation; annotated. AR values reproduced for p <= 11.

Slice 26c-21r
- Det-type paragraph: OK (Q <= term rank of the projection to two coordinates; W gives 2; odd cycles give >= k + 1).
- R139: OK. Minimax for the upper support functionals in the given basis; the two coordinates with k + 1 values force
  the unique point p_even = 1/(k+1); third entropy log(k+1) - 2/(k+1); compactness. Note N2: implicit hypotheses
  spelled out (annotation). Numerics reproduced: 1.890, 2.982, 3.995, 4.998 for k = 1..4 (minimum on the symmetric
  line theta = (t, t, 1 - 2t)); 4.000 for C7 (2,2,3); 5.670 for C9 (3,3,3); 3.780 for C3 + C3.
- Round 653: OK (patterned decomposition; flattening bound; the pencils P_i).
- R140: OK. Steps: rank M_i <= 3 iff t_1 t_2 = 0; pigeonhole; cases A, B1, B2, B3 rechecked (see the revision note in
  the proof file for the one unstated line in B1). No field assumption is used.

### Tests

Command: python3 audits/scripts/audit_slice_strength_fq_r645_655.py (standard library; about 1 minute).
Method for exact decisions: Q(T) >= r iff some triple of surjections onto F^r (one RREF matrix per row space) maps T
to a tensor equivalent to <r>; equivalence tested through the rank-one points of the slice span.
Output (abridged):
  T0 controls: <3>, hidden <4> in format 4x4x4 over F_2, F_3, W (Q = 1), F052 (Q = 2): ok
  T1 1600 random stars with a common support index: restriction is exactly <r-1>
  T2 entries of S over Z: [1, 2, 3]; entries of A: [-3, -2, -1, 1]; cells with |entry| >= 2:
     ((0,2,1),-2), ((0,2,3),-3), ((0,4,1),-2), ((0,4,3),-3); image of W (+) A equals <5> over Z: True;
     A mod 2 has 25 cells; Q_F2(A) >= 4 (31^3 kernel triples): False; positive control: True
  T3 AR_p = 2.634, 3.187, 3.608, 3.797, 3.988 for p = 2, 3, 5, 7, 11 (counts 165, 1781, 29369, 174733, 1821401)
  T4 forced point entropies for k = 1..6: ok; minimax values as above (the grid search inside the script is coarse
     for k = 3, 4 and prints 4.000, 5.000; the refined symmetric-line search, run separately in this pass, gives
     3.9948 and 4.9979 with all three entropies equal to 1.998 and about 2.321);
     C5 both colour orders: Q >= 3 False over F_2 and F_3, Q >= 2 True; C7 (3,3,1) and C7 (2,2,3): Q_F2 >= 4 False
  T5 W (+) W: Q >= 3 False, Q >= 2 True over F_2 and F_3; rank facts of the proof of R140: ok

### Verdict

R137, round 647 (proved cases), R138 / F056, R139, R140: second AI audit: no gap found. M1 (false parenthesis in R138)
and M2 (heuristic sentence in round 650) annotated. Not PROVEN. Next slice: from line 1168 (round 656; R141 at 658,
R142 at 660, R143 at 661). A later pass should look at: Q(A) over F_3 for the R138 tensor (kernel enumeration needs
121^3 triples: feasible in C, not done); C9 (3,3,3) over F_2 (63^3 triples, feasible in C).



## Audit pass 2026-12-12 (run 171): lines 1168 to 1265 (rounds 656 to 665)

Audited text: proofs/SLICE_STRENGTH_FQ_CLAUDE.md as of commit 7c66038 (lines 1168 to 1265 unchanged since the research
session wrote them; the last commits to the file are auditor annotations elsewhere). Two checklist rows: 26c-21s
(lines 1168 to 1207, rounds 656 to 660) and 26c-21t (lines 1208 to 1265, rounds 661 to 665). Read completely, line by
line.

### Scope

Checked by hand: facts (i), (ii) of round 656; R141 (a) (degree count, reduction modulo x^q - x, monomial bound) and
(b) (hyperdeterminant as discriminant of det(x A_0 + y A_1)); remarks of 658; R142 (three cases); R143 (both bounds);
round 662 including the slice-space argument of the addendum; R144 (both directions); round 664 (both subdivision
patterns rederived); R145 (closure under deletion, (a), (b), both directions).
Checked by machine: see Tests. NOT checked: the author's programs (r656_w3.py, r657_iso.py, r661_check.py,
r663_claw.py, r664_pc.py, r665_lstar.py) were not read or re-run; Q(W^(+)3) = 3 over F_2 by SAT (round 656) is not
reproduced by computation (it follows from R142); the literature statements of round 659 and of round 660 (Chen-Ye,
Derksen-Makam-Zuiddam, gap results) were not opened; the claim mu = sum 2k_x on the R136 gadgets (round 662) was not
recomputed; the statistics '35 centres', '120 cubic graphs', '24 supports, 61 centres', 'L* failed 4 times' are not
reproduced; that the R136 instances lie in Z* (round 665) was taken from the construction audited in run 169, not
re-derived.

### Findings

R141 (a): OK. Q(T) >= r iff the indicator is not the zero function; each factor has degree 3(q-1); the reduced
polynomial has degree <= D and at most (m+1)^D monomials, m = r(n1+n2+n3). T1 runs the algorithm for q = 2, r = 2.
R141 (b): OK. Over an algebraically closed field the orbit of <2> in format 2x2x2 is {Det != 0} (pencil with two
distinct roots). Remark U1: char != 2 is not needed (Det = b^2 in characteristic 2). Remarks for F_q (q odd) and Q(i): OK
(T2).
Round 656 (i), (ii): OK. Round 657 (F058): OK, reproduced (T8: 39 of 300 random instances with Q >= 3).
R142: OK. Each of the three terms of a star contains two of u, u', w'; killing two of them with hyperplanes through
index 1 and projecting plainly on the third factor kills the star, sends <r> to <r-1> (the index-1 term dies on the
plain factor; e_l, l >= 2, are fixed by all three maps) and stars to stars. T3.
R143: MINOR M1 in the statement: 'equivalently, cell graph of maximum degree <= 2' is false, and the theorem fails under
that reading: Z = {(0,0,1), (0,1,1), (1,0,0), (1,1,0)}, 4-cycle, alpha = 2, Q = 1. Found by the class D search of
T4 and by a separate search in format 3x3x3 (also a 5-cell example with Q = 2, alpha = 3). With the first hypothesis
the proof is complete; annotated. Registry row R143 is correct as it stands.
Round 662: OK (main text is a discussion; the addendum is a complete proof of Q(claw) <= 2 over every field: the two
rank-one generators force b ~ e_i, c ~ e_j with i != j, and p p'^T + lambda E_ij diagonal with nonzero (k,k) entry has
the nonzero 2x2 minor on rows i, k and columns j, k). T7.
R144: OK. One implicit line supplied (y is not a centre, so it is not in the box of I).
Round 664: MINOR M2: for m_e = 2 the formula P(K) = max_S |S| - #trees is false over all S (S = V gives n); it needs S
independent in K or the term - e(S). Corrected formula proved in the Auditor revision (one detail: a path from S to an
outside vertex may also be left empty, at the same cost as an empty path inside the tree component, so the count does
not change). MINOR M3: for m_e in {1, 3} the description is wrong; nu_ind = n + #{e : m_e = 3} always. T6 confirms
both on K4, K_{3,3}, the prism, and on a real support for K4. The conclusion F060 stands. MINOR M4: 'every centre has
three non-centre neighbours' needs that two cells share at most one value.
R145: OK. Closure of Z* under deletion: every component of Gamma - y is a component of Gamma or contains a neighbour of
y, which is a non-centre after the deletion.

### Tests

Command: python3 audits/scripts/audit_slice_strength_fq_r656_665.py (about 20 s). Output:

```
T1 R141 (a): reduced indicator polynomial versus exact decision, q = 2, r = 2
  [0s] all 256 tensors of format 2x2x2: disagreements 0, Q >= 2 for 108
  [0s] 12 random tensors of format 3x2x3: disagreements 0, Q >= 2 for 11
T2 R141 remark: 2x2x2 over F_p (p odd) is equivalent to <2> iff Det is a nonzero square
  [0s] p = 3: 6561 tensors, 3456 equivalent to <2>, disagreements 0
  [1s] p = 5: 20000 tensors, 11035 equivalent to <2>, disagreements 0
  [1s] p = 7: 20000 tensors, 10860 equivalent to <2>, disagreements 0
T3 R142: stars
  [1s] p = 2: stars in F^2 equal to <2>: 0 (of 4096)
  [2s] p = 3: stars in F^2 equal to <2>: 0 (of 531441)
  [2s] p = 2: Q(W+W) >= 2: True, >= 3: False
  [7s] p = 3: Q(W+W) >= 2: True, >= 3: False
  [7s] substitution step verified on 1021 random stars with nonzero (1,1,1) entry (F2, F3, F5, F7; r = 3, 4)
T5 R144 / R145: combinatorial facts about nu_ind (value degree <= 2)
  [12s] 4000 random supports with centres (5900 centres, 3716 centre-centre neighbour pairs): all facts hold
T6 round 664: subdivided cubic graphs
  [12s] K4, m = 2: exact nu_ind = 7; |E| + P with all S (text, literal) = 10; S independent in K = 7; with - e(S) = 7
  [12s] K33, m = 2: exact nu_ind = 10; |E| + P with all S (text, literal) = 15; S independent in K = 10; with - e(S) = 10
  [12s] prism, m = 2: exact nu_ind = 10; |E| + P with all S (text, literal) = 15; S independent in K = 10; with - e(S) = 10
  [12s] cube (formulas only): literal P = 8, independent S: P = 2 = n/4, with - e(S): 2
  [12s] K4, m in {1, 3}: (exact nu_ind, n + #{e: m_e = 3}) = [(4, 4), (10, 10), (6, 6), (8, 8)]
  [12s] K33, m in {1, 3}: (exact nu_ind, n + #{e: m_e = 3}) = [(6, 6), (9, 9), (8, 8), (9, 9)]
  [12s] prism, m in {1, 3}: (exact nu_ind, n + #{e: m_e = 3}) = [(6, 6), (9, 9), (9, 9), (9, 9)]
  [12s] K4, m = 2 as a support in format (10, 10, 10) with 16 cells: nu_ind by the box definition = 7
T7 round 662 addendum: Q(claw) = 2 with arbitrary nonzero coefficients
  [12s] 23 coefficient choices over F2, F3, F5: Q = 2
T8 F058: symmetric slices vanishing on Z x Z, n = 4, d = 2, three slices, F2
  [15s] 300 random instances: Q >= 3 > n - d = 2 in 39; first: [(0, 0, 1), (0, 0, 2), (0, 0, 3), (0, 1, 0), (0, 1, 2), (0, 1, 3), (0, 2, 0), (0, 2, 1), (0, 3, 0), (0, 3, 1), (1, 0, 1), (1, 0, 3), (1, 1, 0), (1, 1, 1), (1, 1, 3), (1, 3, 0), (1, 3, 1), (2, 0, 0), (2, 0, 1), (2, 0, 3), (2, 1, 0), (2, 1, 1), (2, 1, 3), (2, 3, 0), (2, 3, 1)]
T4 R143: Q = alpha on supports of value degree <= 2 with a private value in every cell; variants
  [15s] class D, F2: 60 supports, Q = alpha in 59, Q = nu_ind in 33; examples of failure (cells, Q, alpha, nu_ind): [([(0, 2, 0), (1, 0, 2), (2, 1, 1), (2, 2, 0)], 3, 3, 2), ([(0, 0, 0), (0, 1, 1), (1, 1, 1)], 2, 2, 1)]
  [15s] class H, F2: 90 supports, Q = alpha in 90, Q = nu_ind in 90; examples of failure (cells, Q, alpha, nu_ind): []
  [15s] class H, F3: 25 supports, Q = alpha in 25, Q = nu_ind in 25; examples of failure (cells, Q, alpha, nu_ind): []
  [15s] class V, F2: 60 supports, Q = alpha in 37, Q = nu_ind in 58; examples of failure (cells, Q, alpha, nu_ind): [([(0, 2, 1), (0, 3, 0), (1, 0, 2), (1, 3, 2), (2, 0, 0), (2, 1, 1)], 2, 3, 2), ([(0, 0, 1), (0, 1, 1), (1, 2, 0), (1, 3, 2), (2, 0, 2), (2, 3, 0)], 3, 3, 2)]
  [15s] example [(0, 0, 0), (0, 1, 1), (0, 2, 2)]: max degree 2, value degree 3, centres [], alpha 1, nu_ind 1, Q_F2 1
  [15s] example [(0, 0, 0), (0, 0, 1), (1, 1, 0)]: max degree 2, value degree 2, centres [0], alpha 2, nu_ind 1, Q_F2 2
all tests done
```

Classes of T4: H = hypothesis of R143; D = cell graph of maximum degree <= 2 but hypothesis of R143 violated; V = value
degree <= 2 with a cell of degree 3. Extra search (not in the script, format 3x3x3, all-ones coefficients, F_2 and F_3):
smallest class D supports with Q != alpha are {(0,0,1), (0,1,1), (1,0,0), (1,1,0)} (Q = 1, alpha = 2) and
{(0,2,2), (1,0,1), (1,1,1), (2,0,0), (2,1,0)} (Q = 2, alpha = 3).

### Verdict

R141, R142, R143 (first hypothesis), R144, R145, F058, round 662 addendum: second AI audit: no gap found. Three false
side statements annotated (M1 in the statement of R143; M2, M3 in round 664). Not PROVEN.
A later pass should look at: the cited literature of rounds 659, 660; mu on the R136 gadgets; R136 instances in Z*
re-derived from the gadget definition; Q(W^(+)3) over F_2 by a C enumeration (651^3 triples).


## Run 172 (2026-12-12): lines 1269 to 1330 (rounds 666 to 672) and 1331 to 1374 (rounds 674 to 677)

Audited file state: proofs/SLICE_STRENGTH_FQ_CLAUDE.md at commit 0a6f59a (text of these rounds unchanged since the
research session; line numbers after the annotations of this run). Scope: every sentence of the two slices was read.
Proof-like content checked by hand: Observation 1 and the remark of round 666; the substitution step of round 667;
the rules and the pivot lemma of round 669; the reformulation and the kill certificates of round 670; the soundness
of the projection certificates and the example of round 671; the step of round 672; the value-deletion rule and the
meta-observation of 674; the format reduction of 675; the structure paragraph of 676; steps (1) to (8) of 677.
NOT checked: every SAT / ILP data line (rounds 666 Observation 3, 667, 669 F2 lines, 670 to 672 counts, 675 gadgets,
676, 677 counts), mu and nu_ind of the one-clause R136 gadget, the 'padding obstruction' paragraph of 676 (needs the
R136 gadget definition), the literature sentence of 674. Author programs were not read except the header of r668_mu.py.
No conjecture (C665 L*, C667, C669 / claw lemma, C676 Lemma F) is supported or refuted beyond the small tests below.

### Findings, slice 1 (rounds 666 to 672)

- Round 666, Observation 1 (tight implies two cells share at most one value): OK.
- Round 666, Observation 2 (F061, W8): linear, every value in exactly two cells, all 8 cells centres, cell graph
  isomorphic to the Wagner graph, alpha = 3, nu_ind = 2, not tight: all confirmed (T1). Q: over F2, Q = 3 (Q >= 3 true,
  Q >= 4 false). Over F3 the all-ones tensor has Q = 3. MINOR (M1, annotated): over F3 the statement depends on the
  coefficients. Value rescalings change the sign vector of the cells by even-weight vectors only, so there are two
  classes; the class with an odd number of -1 has Q = 2 = nu_ind (6 random patterns and the pattern with one -1, exact
  search), the even class Q = 3 (4 random patterns and all-ones). So W8 is a counterexample for 0/1 tensors over F2 and
  F3, which is what the consequence paragraph needs; it is not one for 'all nonzero coefficients' over F3.
- Round 666, remark (value deletions never increase nu_ind): OK, and true for every support (a deleted cell contains
  the deleted value, which no surviving cell has, so it is never in the box of surviving cells); 3000 random supports
  of arbitrary value degree, no violation (T3). The reason given in the text ('protect each other') is not needed.
- Round 667, substitution with free covering cell: OK as a restatement of R143's step. Data and C667 not rerun.
- Round 668: mu = nu_ind = 1 (W), 2 (C5); claw mu = 3, nu_ind = 2: reproduced with an independent recursion on cell
  lists (T3; also W8: mu = 3). Wagner paragraph: the author's witness (A, B, C) maps W8 to the unit tensor <3>; the
  a-columns 2, 3 of A and the b-columns 0, 2 of B coincide; merging gives exactly the listed support, with the two
  doubled pairs, nu_ind = 2 and Q >= 3 over F2 and F3 (T2). OK.
- Round 669: tau = |Z| - maximum matching holds on value degree <= 2 (400 linear and 131 non-linear random supports,
  T4); Q(claw) <= 2 over F2 and over F3 for all 16 sign patterns (T4); the hybrid value 5 for claw (+) claw follows by
  hand from the stated rules (split: 2 + tau = 5; substitution through a leaf: 1 + 4; through the centre: 1 + 3).
  Pivot lemma: OK. Checked by hand (the three projections with pivot i kill the claw image and send <r> to <r-1> plus
  the rank-one pivot term; a second projection along its first factor with pivot m, dropping m in the other factors,
  leaves <r-2>) and literally by matrices on random claw images (T5).
- Round 670: the equivalence C669 <=> claw lemma: OK in both directions (a claw-patterned C is a restriction of the
  claw; a restriction of a direct sum by block maps is a sum of restrictions). The four kill triples are exactly the
  minimal one-vector-per-factor hitting sets of the four cells (hand enumeration). The cost-2 rule (two pivots at a
  common index i, third pivot k; drop {i, k}; all three equal: pivot lemma; zero vector: free) is OK: T5 builds the
  maps and compares the image of <r> - C with the unit tensor on r - 2 or more coordinates, 14000 random images over
  F2 (r = 4, 5, 6) and F3 (r = 4, 5), no failure. Claw lemma itself at r = 4: 250 (F2) and 25 (F3) random images and
  79 sparse F2 images without kill-triple or drop2 certificate, exact search: Q(<4> - C) >= 2 in all (T6, T8).
  The author's counts were not reproduced.
- Round 671: soundness of general projection certificates: OK (hand). The explicit example: C and <5> - C as stated;
  no kill triple with intersecting supports, no drop2; no general projection certificate (exhaustive over the 10 pairs
  U and all 64^3 triples of subspaces, by signatures); the merge restriction gives <3> over F2, and over F3 with the
  sign change a-value 2 -> -x_1 (T7). OK.
- Round 672: the step is OK. MINOR (recorded, not annotated in place): the numbers of hard sparse cases differ between
  rounds 670 (479; 1101), 671 (624; 2745) and 672 (653; 1026); 44 = 26 + 18 is consistent within round 672.

### Findings, slice 2 (rounds 674 to 677)

- Round 674: value-deletion rule and leaf rule: OK (one slice; Q(S + R) <= Q(S) + sr(R)). Meta-observation: OK as
  stated (it is the trivial implication; it is not a theorem about proofs).
- Round 675, format reduction: OK (the a-flattening of <r> has rank r, so the r x r matrix A is invertible; D = A^-1).
  Tested on witnesses (below). Sanity lines: Q(<3> + e_012) = 2 over F2 and F3, Q(claw) = 2: reproduced. Gadget lines
  not rerun.
- Round 676, structure in the full case: OK (the expansion of det D is multilinearity in the rows). Lemma F is a
  conjecture; on 2885 full random tight supports (d <= 3, at most 5 b-values, F2) nu_ind = d in all.
- Round 677 (1) to (5), (7): OK. Hand check of the points the text leaves implicit: y is not in x's a-group; y != w by
  linearity; a patterned sum over a sub-support is a restriction of its support tensor; I'' + x is an induced
  matching of Z unless y or w is in its box (a deleted cell other than y, w has a deleted value different from
  x's values, which no cell of I'' + x contains).
- Round 677 (6): MINOR (M2, annotated): the case c_{y2} = 0 has to be excluded (it is, by invertibility of D).
- Round 677 (8): MINOR (M3, annotated): 'c_y has support {i, j}' is false in general; the support is {j} or {i, j}
  (c_y = (M_ii e_i - b_{y2}(i) mu e_j) / lambda). In the test all 388 instances of case (8) had support {j}. Nothing
  later depends on it. (8) ends with 'Not yet proved', which is accurate: Lemma F stays open.
- Test on witnesses: for each full support the search returns (B, C) (normalised so that every a-slice is diagonal);
  checked on 2972 singleton a-groups: (1) b_x, c_x multiples of one e_i; (2) partners have 2-cell groups (1079);
  (3) y, w in different groups, Z - {x, y, w} and Z - x full with d - 1 a-values; (6) dichotomy with c_{y2} != 0;
  (7) (691 cases); (8) t's group has two cells when t survives (388 cases). No failure.

### Tests

```
$ python3 audits/scripts/audit_slice_strength_fq_r666_672.py        (about 40 s)
T1 round 666 (F061): the support W8
  linear True  value degrees [2]  centres 8  Wagner graph True  alpha 3  nu_ind 2
  tight: (False, [(0, 0, 3), (0, 1, 2), (1, 1, 2), (2, 0, 1)])
  F2: Q >= 3 True, Q >= 4 False
  F3: Q >= 3 True, Q >= 4 False
  F3, 10 random coefficient patterns, (number of coefficients -1 mod 2, Q >= 3): count = {(0, True): 4, (1, False): 6}
  (the line 'one coefficient -1' is printed after it; an earlier variant of T1 with 6 random patterns gave 4 failures)
T2 round 668: merged support
  merging a: 3 -> 2, b: 2 -> 0 gives the listed support: True
  doubled pairs [((0, 0, 0), (0, 0, 3)), ((2, 1, 2), (2, 1, 3))]  nu_ind 2
  F2: Q(merged) >= 3 True  dims (3, 3, 4)
  F3: Q(merged) >= 3 True  dims (3, 3, 4)
  author witness of r668_wagner.txt maps W8 to [(0, 0, 0), (1, 1, 1), (2, 2, 2)] (a permuted unit tensor: True)
  columns of A for a = 2, 3 equal: True ; columns of B for b = 0, 2 equal: True
T3 round 668: mu and nu_ind (independent recursion on cell lists)
  W     cells 3  max degree 2  nu_ind 1  mu 1  muhat 1
  C5    cells 5  max degree 2  nu_ind 2  mu 2  muhat 2
  claw  cells 4  max degree 3  nu_ind 2  mu 3  muhat 3
  W8    cells 8  max degree 3  nu_ind 2  mu 3  muhat 3
  value deletion increases nu_ind: 0 of 3000 random supports (arbitrary value degree)
T4 round 669: tau and matchings
  value degree <= 2, linear: tau != |Z| - matching in 0 of 400;  non-linear: 0 of 131
  claw: tau 3  Q >= 3 over F2: False  over F3 (all signs): False
T5 rounds 669 / 670: kill certificates applied literally (random claw images, F2 and F3)
  F2 r = 4: 4000 images, certificate found 4000, image equals the unit tensor on >= r - 2 coordinates in 4000, no certificate 0  {'pivot': 906, 'drop': 3094}
  F2 r = 5: 4000 images, certificate found 4000, image equals the unit tensor on >= r - 2 coordinates in 4000, no certificate 0  {'pivot': 715, 'drop': 3285}
  F2 r = 6: 2000 images, certificate found 2000, image equals the unit tensor on >= r - 2 coordinates in 2000, no certificate 0  {'drop': 1754, 'pivot': 246}
  F3 r = 4: 2000 images, certificate found 2000, image equals the unit tensor on >= r - 2 coordinates in 2000, no certificate 0  {'drop': 1583, 'pivot': 417}
  F3 r = 5: 2000 images, certificate found 2000, image equals the unit tensor on >= r - 2 coordinates in 2000, no certificate 0  {'drop': 1672, 'pivot': 328}
T6 round 670: claw lemma Q(<4> - C) >= 2, exact search
  F2: 250 random claw images (185 with the centre off the diagonal, 0 without a kill-triple certificate): failures 0
  F3: 25 random claw images (20 with the centre off the diagonal, 0 without a kill-triple certificate): failures 0
T7 round 671: explicit example, r = 5
  C = [(1, 0, 3), (2, 2, 2), (2, 4, 3), (4, 4, 4)]  <5> - C = [(0, 0, 0), (1, 0, 3), (1, 1, 1), (2, 4, 3), (3, 3, 3)]
  kill-triple certificate: None  drop2: []
  F2 merge image: [(0, 0, 0), (1, 1, 1), (3, 3, 3)]
  F3 merge image with sign: [((0, 0, 0), 1), ((1, 1, 1), 1), ((3, 3, 3), 1)]
  general projection certificates (U, W_1, W_2, W_3) covering the example: 0 signature triples
T8 round 670: claw lemma at r = 4 on sparse images without a kill-triple or drop2 certificate (F2, exact Q >= 2)
  79 certificate-free sparse images (from 400000 draws): failures 0

$ python3 audits/scripts/audit_slice_strength_fq_r674_677.py 3000
rounds 675 to 677 on Qge witnesses over F2:
  {'supports': 3000, 'full': 2885, 'lemmaF_fail': 0, 'slices_not_diag': 0, 'singletons': 2972, 's1_fail': 0, 's2_checked': 1079, 's2_fail': 0, 's3_fail': 0, 's6_groups': 1079, 's6_fail': 0, 's6_Mii0': 388, 's7_cases': 691, 's7_fail': 0, 's8_cases': 388, 's8_fail': 0, 'zminus_x_fail': 0, 'fmt_fail': 0}
  Q(<3> + e_012) >= 3 over F2: False  over F3: False
```

Weakness of T5 / T6: random dense or semi-sparse claw images almost always have a kill-triple certificate, so these
tests exercise the certificates, not the hard cases of the claw lemma; T8 reaches only r = 4. Qge returns restrictions
equivalent (not equal) to <r>; the second script normalises them through the rank-one members of the slice pencil.

### Verdict

Rounds 666 to 672 and 674 to 677 (F061, F062, pivot lemma and kill certificates, format reduction, steps (1) to (8) of
round 677): second AI audit: no gap found in the proved parts. Three MINOR annotated (W8 over F3 depends on the
coefficients; c_{y2} != 0 in 677 (6); support of c_y in 677 (8)). C665, C669, C676 remain conjectures. Not PROVEN.
A later pass should look at: the data lines with a SAT solver; mu = 7 and nu_ind = 6 of the one-clause gadget; the
padding obstruction of round 676 from the R136 definition; whether W8 with an odd number of -1 has Q = 2 over other
odd characteristics (only F3 tested).

## Run 173 (2026-12-12): lines 1375 to 1423 (rounds 678 to 684) and 1424 to 1470 (rounds 686 to 690)

Audited blob: proofs/SLICE_STRENGTH_FQ_CLAUDE.md at HEAD 130c0f8 (last research commit touching the file: 10e0184;
line numbers before this run's annotations). Scope: every sentence of rounds 678 to 690 read; the PROOFS checked by
hand are: index structure (680), minimum-weight observation (681), row replacement (682), R146 (683), R147 and
hereditary fullness (684), R148 (687 continued), R148 strengthened (688), torus degeneration (689, 690).
NOT checked: all data lines (counts of r678 to r690 experiments; author programs not read or rerun), the heuristic
discussions of rounds 686 and 687 first part (encodings, hitting versus packing), the '12 unrescued examples'.

### Findings, slice 1 (rounds 678 to 684)

- Rounds 678, 679 (pattern version of Lemma F fails): OK for the two explicit cancellation examples (recomputed by
  hand: E00 + 2 E02 + E22 and (e0 - e2) e0^T + e2 e0^T = E00). Counts not reproduced.
- Round 680, index structure: OK. |J_p| = rank M_p in {1, 2}; Hall for the edges J_p; every component has as many
  edges as vertices. MINOR (annotated): a loop has one orientation, not two; and a double edge or loop is the cycle
  of its component but in general not the whole component (this is exactly what goes wrong in round 687 (c)).
  Rank-2 groups have all four vectors in span of J_p: OK. Rank-1 two-cell groups: b-vectors or c-vectors parallel
  (possibly zero): OK.
- Round 681, observation: OK (rows of B independent, so the selected b-values are distinct; cells in the selected
  b x c box must sit on the diagonal, one per index by linearity; A invertible gives all a-values).
- Round 682, row replacement: OK; conditions (a), (b), (c) rederived (x and its b-partner lie in different groups,
  so the off-diagonal entries of row i vanish cell by cell; D' = D with column i replaced by e_{p(x)}). Confirmed
  on 19217 replacements over F2 (T3: 0 mismatches, 4576 successful replacements).
- Round 683, R146: OK. For a selection S of one cell per a-group: S induced <=> S independent in K. Linearity is
  needed for 'b-partner != c-partner' (T1: 0 disagreements on 8205 selections of linear supports; 639 of 13326 on
  non-linear ones, where the statement is not claimed). Consequences (i) to (iii): OK as stated (conditional).
- Round 684, R147: OK (subsets of induced matchings are induced; a cell with an unused a-value is never in the
  box). T2: formula = brute force on 5000 tight supports (deficiencies 0, 1, 2). Hereditary fullness: OK (deleting
  an a-slice costs at most one in Q; rederived). 'Lemma F <=> every minimal PIM obstruction is non-full': OK
  (tight implies linear; sub-supports of tight supports are tight).

### Findings, slice 2 (rounds 686 to 690)

- R148, round 687 continued. Steps up to (b): OK. GAP in (a) / (c): 'p, q form a double edge, a whole component of
  the index multigraph' and, in (c), 'no other group has an index in {i, j}, so its cells share no value with
  cells outside' do not follow and are false. Counterexample to the step (characteristic != 2), T5:
  Z = {(0,0,0), (0,1,1), (1,2,2), (1,3,3), (2,0,2), (2,4,4)}, tight, with the full restriction
  b = e0, e1 - e0, e0 + e1, e1, e2; c = e0 + e1, e1, e0, -(e0 + e1), e2; D = [[1,1,0],[1,-1,0],[1,0,1]];
  all groups of rank 2, J = {0,1}, {0,1}, {0,2}. The cell W = (2,0,2) of the outside group shares its b-value with
  P1 = (0,0,0) and its c-value with Q1 = (1,2,2); {P1, Q1} is a perfect induced matching of Z[{0,1}], and the
  proof's recipe may use it, but {P1, Q1, (2,4,4)} surrounds W. (The theorem is not contradicted: {P1, Q2, W'} is
  a perfect induced matching.) Over F2 the step is vacuous: two rank-2 groups on the same {i, j} would give two
  equal rows (1,1) of D; so the F2 statement was proved by the original text.
- R148 strengthened, round 688: (a), (b), (c) OK; (d) has the same GAP.
- REPAIR (in the proof file, Auditor revision of run 173): Lemma DE: on a double edge of rank-2 groups one can
  choose the bijection to {i, j} and covering cells sharing no value (2 x 2 algebra: the cases bb, cc lead to the
  non-tight parity support, the cases bc, cb to proportional rows of D). With these picks, step (a) never applies
  and step (b) (which holds for every surrounded cell, whatever its group) finishes the proof; the d = 2
  enumeration r687_d2.py is no longer needed. Lemma DE confirmed exhaustively over F3 (T4: 18432 configurations,
  24064 tight sharing patterns, 0 failures; the 64 non-tight parity patterns do fail, so the test has teeth) and on
  random samples over F5, F7.
- Round 688 data ('clean full restrictions exist in all tested supports') not reproduced; in T3, 1692 of 2407
  (F2) and 177 of 242 (F3) first witnesses were clean, and every clean one has a sigma-pick system that is a
  perfect induced matching.
- Round 689 / 690, torus degeneration: OK. M'_p(t) = t^{K - L_p} diag(t^{-mu}) M_p diag(t^{-nu}); with mu = m,
  nu = n all exponents are >= 0 on the supports (a covering cell gives K - L_p >= m_i + n_i when D_{p,i} != 0);
  det D'(t) = t^E det D; for E = 0 the specialisation t = 0 is a full restriction (identity of polynomials, valid
  over any field). T3: E >= 0 in 5298 cases (labellings L and -L), E = 0 in 3347, of which 1949 shrink the
  restriction; the specialised (B0, C0) was a full restriction in all 3347. The conclusion of round 689 is
  explicitly conditional; round 690 reports that the shrink step can get stuck (not reproduced).

### Tests

```
$ cd audits/scripts; python3 -u audit_slice_strength_fq_r678_690.py t1      (each test separately; all < 15 s)
T1 R146: for EVERY selection S (one cell per a-group): induced matching <=> independent in K
  linear supports: 3000, selections: 8205, disagreements: 0
  NON-linear supports: 3000, selections: 13326, disagreements: 639
$ python3 -u audit_slice_strength_fq_r678_690.py t2
  supports 5000, deficiency histogram [(0, 4096), (1, 873), (2, 31)], formula != brute force: 0
$ python3 -u audit_slice_strength_fq_r678_690.py t3
  F2: {'supports': 2500, 'full': 2407, 'not_diag': 0, 'rank_ne_J': 0, 'not_unicyclic': 0, 'vec_outside_J': 0, 'clean': 1692, 'cancel_groups': 760, 'double_edges': 0, 'double_edge_not_component': 0, 'double_edge_shares_value_outside': 0, 'a_fail': 0, 'b_fail': 0, 'clean_no_sigma_pim': 0, 'sigma_pick_systems': 2407, 'sigma_systems_sharing': 0, 'rowrep_tests': 19217, 'rowrep_mismatch': 0, 'rowrep_ok': 4576, 'torus': 4814, 'torus_E_neg': 0, 'torus_E0': 3041, 'torus_E0_shrinks': 1773, 'torus_E0_not_full': 0, 'minweight_monomial_checked': 0}
  F3: {'supports': 250, 'full': 242, 'not_diag': 0, 'rank_ne_J': 0, 'not_unicyclic': 0, 'vec_outside_J': 0, 'clean': 177, 'cancel_groups': 66, 'double_edges': 0, 'double_edge_not_component': 0, 'double_edge_shares_value_outside': 0, 'a_fail': 0, 'b_fail': 0, 'clean_no_sigma_pim': 0, 'sigma_pick_systems': 242, 'sigma_systems_sharing': 0, 'rowrep_tests': 0, 'rowrep_mismatch': 0, 'rowrep_ok': 0, 'torus': 484, 'torus_E_neg': 0, 'torus_E0': 306, 'torus_E0_shrinks': 176, 'torus_E0_not_full': 0, 'minweight_monomial_checked': 0}
$ python3 -u audit_slice_strength_fq_r678_690.py t4
  F3 (exhaustive): configurations with invertible 2 x 2 block of D: 18432; sharing patterns: 24128 (tight: 24064); tight failures: 0; non-tight (parity) failures: 64
  F5 (random 400000): configurations with invertible 2 x 2 block of D: 299977; sharing patterns: 502024 (tight: 501638); tight failures: 0; non-tight (parity) failures: 386
  F7 (random 400000): configurations with invertible 2 x 2 block of D: 333349; sharing patterns: 467994 (tight: 467911); tight failures: 0; non-tight (parity) failures: 83
$ python3 -u audit_slice_strength_fq_r678_690.py t5
  Z = [(0, 0, 0), (0, 1, 1), (1, 2, 2), (1, 3, 3), (2, 0, 2), (2, 4, 4)]  tight: True  linear: True  value degree: 2  nu_ind: 3
  F3: full restriction: True; image = <3>: True; D = [[1, 1, 0], [1, 2, 0], [1, 0, 1]]; kinds ['rank2', 'rank2', 'rank2']; J = [[0, 1], [0, 1], [0, 2]]
  (same over F5, F7)
  {P1, Q1} is a perfect induced matching of Z[{p, q}]: True ;  {P1, Q1, W'} induced in Z: False ;  sigma-pick systems {P1, Q2, W'}, {P2, Q1, W'} induced: True True
```

Weaknesses of the tests, stated plainly. (1) T3 uses the FIRST witness of an exhaustive RREF search; these witnesses
are sparse: no double edge occurred (0 in 2649 full restrictions, F3 included) and every restriction had exactly
one sigma-pick system, so T3 does not exercise the repaired step; only T4 (the 2 x 2 algebra of Lemma DE) and T5
(one example) do. A test of the full repaired proof on restrictions with a double edge AND pendant edges is
missing. (2) The counter 'minweight_monomial_checked' is unused (always 0). (3) d <= 3 throughout. (4) The T1
count for linear supports was first run after fixing a generator that looped forever (k cells requested where
value degree 2 allows fewer); the numbers above are from the fixed script.

### Verdict

Rounds 678 to 684 (index structure, 681 observation, 682 row replacement, R146, R147, hereditary fullness):
second AI audit: no gap found (one MINOR annotated in round 680).
R148 (rounds 687, 688): second AI audit: gap repaired (double edges are not whole components; Lemma DE and a
rewritten selection argument in the Auditor revision of run 173; the repair is new auditor text and has not been
checked by anyone else). Rounds 689, 690 (torus degeneration identities): second AI audit: no gap found.
C676 (Lemma F) remains a conjecture at this point of the file. Not PROVEN.
A later pass should look at: the repaired proof of R148 by an independent reader; a planted test with a double
edge and pendant edges over F3 / F5; whether R149 and later rounds (R152, R155 to R158) quote the double-edge
step or the d = 2 enumeration; fields of characteristic 2 with more than two elements (does a double edge with a
pendant witness exist there); the data lines.

## Run 174 (2026-12-12): lines 1471 to 1516 (rounds 691 to 696: deficiency-k remark, R149, cancellation deletion lemma)

Audited commit of the proof file: aaa9b8c (last research commit touching it: 10e0184). Scope: round 691
(remark, no claim), round 692 (R149: claim S(Z, X), its induction, vanishing cells, consequence), the
corollary of round 693, the component statement of round 694, the cancellation deletion lemma of round 695,
the example of round 696. NOT reproduced: every data line of rounds 693 to 696 (run counts of r693_s.py,
4101 / 4089 / 326 repairs, component size counts, the census of 19 supports with d = 3, r694_cert, the 8444
cancellation groups, the 25 failures); the author programs were not read.

Findings by statement.

- Round 691: a description of a missing step, no claim. The reason given (merging a-values instead of
  deleting them) is correct. OK.
- Round 692, claim S(Z, X) and its induction (R149): no gap found. Rederived step by step:
  (a) R'' is a full restriction in the SAME index set minus i: row p_x of D is lambda mu e_i^T, so
  det D = +- lambda mu det D'', where D'' is D without row p_x and column i; indices of R and R'' agree,
  which the avoidance clause needs.
  (b) y2 survives because Z'' must keep the a-value of y; then c_{y2} = mu' e_j with mu' != 0, j != i,
  b_{y2} in span(e_i, e_j) with b_{y2}(j) != 0, lambda c_y = M_ii e_i - b_{y2}(i) mu' e_j. Case (i) / (ii) as
  in the file.
  (c) the only cells that x can help to surround are y and w (value degree 2); y needs its c-partner t in
  I''; in case (ii) the R''-vector of t is a NONZERO multiple of e_j, so t in I'' would be in X'' with index
  j, i.e. t = y2, against linearity.
  (d) a deleted cell other than y, w has a b- or c-value whose vector is a multiple of e_i; no cell of Z''
  contains that value, and it is not a value of x (those are shared only with y, w): uncovered.
  (e) avoidance for I: cells of I'' have no vector that is a multiple of e_i; y2, w2 (the only cells of
  X'' - X) have pure index j, j', not an index of X (rows of D'').
  MINOR 1 (wording, not annotated beyond the Auditor revision): 'proportional to e_i' in S and 'multiple of
  e_i' in step 1 must be read consistently. The deletion in step 1 must include zero vectors (auditor note
  of run 172 to round 677 (6)); the avoidance clause of S works with either reading (nonzero multiples only,
  or multiples including 0): the induction step was checked by hand and by test T1 for both.
  MINOR 2: the partners y, w need not exist; the proof then has nothing to check for them.
  MINOR 3: the induction is on |Z| for the statement 'S(Z, X) for all full restrictions and all X' with
  S(., empty) = Lemma F assumed for smaller supports; S(Z'', X'') with X'' nonempty is the induction
  hypothesis of the same statement, not an assumption. The registry row R149 states the result correctly.
  MINOR 4 (vanishing cells): for a minimal counterexample Lemma F applies to Z' directly (Z' is smaller,
  tight, full with the same d a-values: the mate of x' and the mate of its b-partner are not deleted, by
  linearity, and they exist because a zero row of D is impossible); 'S applies' is not needed. A perfect
  induced matching of Z' is one of Z because the deleted cells contain a b-value (or c-value) that no cell
  of Z' contains.
- Consequence R149: follows (a two-cell group without vanishing cell and of rank < 2 has rank exactly 1 with
  both terms nonzero; R148 for clean restrictions in the repaired form of run 173).
- Round 693, corollary: both directions checked (monomial restriction of a perfect induced matching: an
  unpicked cell has an uncovered b- or c-value; conversely a minimal counterexample is all-pairs and full
  and has no full restriction with a vanishing cell). OK. T3.
- Round 694, 'fullness and perfect induced matchings split over components; components with d <= 2 are
  settled': OK. Fullness passes to components by heredity (a component is Z[P] for its set P of a-values),
  matchings of components unite. Enumeration of all supports with two a-values, value degree <= 2 and no
  perfect induced matching redone with own code (10 classes up to relabelling; the tight linear ones are
  two cells sharing a value, with a dimension 1, and W; the parity support is linear and not tight), in
  agreement with the sentence of round 687 (c).
- Round 695, cancellation deletion lemma: no gap found (two rank-one terms with sum of rank one have
  parallel b- or parallel c-vectors; then the common direction is e_i; both cells die with index i, so the
  rest has exactly d - 1 a-values and R'' is full). T2.
- Round 696, example: all combinatorial statements confirmed, and the situation exists: over F2 the support
  has 852 full restrictions, 156 without vanishing cell, all 156 with a genuine cancellation group, 12 of
  them with the cancellation group a = 2 and rest {(0,4,3),(3,0,2),(0,5,2)} (T4). Remark: the remainder has
  a second perfect induced matching {(0,4,3),(3,2,1),(2,0,4)}; it also uses the deleted cell (3,2,1).

Tests (audits/scripts/audit_slice_strength_fq_r691_696.py; restrictions are sampled as random B and random C
in the null space of the off-diagonal conditions, about 45% of them have a vector with two or more nonzero
coordinates).

    python3 -u audits/scripts/audit_slice_strength_fq_r691_696.py t1 12000     (115 s)
    p = 2: full 12000, pairs (Z, X) 20390, steps 24691, case (i) 3224, case (ii) 3232, I'' tested 25207,
           step_fail_weak 0, step_fail_strict 0, S_empty_weak 0, S_empty_strict 0, hyp_empty 0
    p = 3: full 4000, pairs 6946, steps 8469, case (i) 1374, case (ii) 1277, I'' tested 8778, all failures 0
    p = 5: full 2000, pairs 3688, steps 4572, case (i) 731, case (ii) 708, I'' tested 4652, all failures 0
  (every claim of steps 1, 2 is an assertion; for EVERY I'' satisfying S(Z'', X'') the set I'' + x satisfies
  S(Z, X), in both readings of 'proportional'; d <= 4 over F2, d <= 3 over F3, F5.)

    python3 -u audits/scripts/audit_slice_strength_fq_r691_696.py t2 6000      (42 s)
    p = 2: vanishing values 3856, van_not_full 0, van_avalue_lost 0, PIMs of Z' 4906, not PIM of Z 0;
           cancellation groups 2144, not parallel-pure 0, a-values != d - 1: 0, rest not full 0
    p = 3: 836 / 983 / 576, all failure counters 0;  p = 5: 241 / 271 / 218, all failure counters 0

    python3 -u audits/scripts/audit_slice_strength_fq_r691_696.py t3 ; ... t4   (2 s, 40 s)
    round 696 example as stated; monomial restrictions: 3000 tested, 0 bad; T4 counts as above.

Verdict: second AI audit: no gap found (R149, corollary of round 693, cancellation deletion lemma); four
MINOR wording points recorded in the Auditor revision of run 174 of the proof file; data lines not reproduced.

## Run 174 (2026-12-12), second item: lines 1518 to 1563 (rounds 699 to 703: Lemma K', R150, R151, the claim of round 703)

Line numbers after this run's annotations (round 704 starts at line 1564). Audited commit: 5b2f2d9 (research:
10e0184). Scope: every proved statement of rounds 699, 701, 702 and the first sentence of round 703. Rounds 697,
698 are not in the file (Lemma K = C698 is stated in proofs/STATUS_ROUTE_B_CLAUDE.md: if Q(Z) = r < d, some
a-group can be deleted without lowering Q). NOT reproduced: every data line (rounds 699, 700, 701, 702, F069).

Findings.

- Round 699, description of the valid A for fixed (B, C) and Lemma K': OK (image of Psi is the diagonal space,
  of dimension r < d; a kernel vector with k_p != 0 clears column p).
- Round 701, R150: no gap found. A m_jk = delta_jk e_j (entry (j, k) of sum_p A[i, p] M_p = E_ii); W in ker A;
  the m_jj are independent modulo ker A, so S = <m_jj> (+) W; ker Psi = S^perp; with no zero column in A, column p
  can be cleared iff some kappa in S^perp has kappa_p != 0 (needed because A[:, p] != 0, sufficient by the
  formula of the file) iff e_p not in S; (c) and (d) by dimension. Corollaries (1), (2), (3): OK.
- Round 702, R151, normal form: OK (rank A = r, ker A = <kappa>, m_jk = lambda_jk kappa, L != 0, basis
  m_11, ..., m_rr, kappa, image = <r> + e_0 (x) L, |supp kappa| >= 2).
- ERROR, round 702 last clause ('a zero column needs (B, C) with a different row space'; also in registry row
  R151) and round 703 first sentence ('every restriction of the image ... has invertible B', C' and hence
  (R150) no zero column'). False: the alternative 'A has a zero column' of R150 is forgotten; the unique A' of
  (G B, H C) can have a zero column. Counterexample over F2: Z = {(0,0,0), (1,1,1), (2,2,1)}, tight, Q = 2,
  d = 3; b-vectors e1, e2, e1 + e2; c-vectors e1 + e2, e2; A = [[1,1,1],[0,1,0]] (hard case, L = E_12,
  kappa = (1,0,1)); H = [[1,0],[1,1]] gives the restriction ([[1,0,0],[0,1,0]], B, H C) with zero column 2.
  Classification ERROR (false statement in a registered row, not used by any later proof found by grep for
  'row space'); corrected by two inline notes and by a criterion proved in the Auditor revision of run 174:
  for L = E_jk a zero column p is reachable with (G B, H C) iff e_p is in span(m_jj, m_kk, kappa) and not in
  span(m_jj, m_kk). Consequence: for r = 2 it is always reachable. The F069 data are not affected (the basis
  changes are special cases of its row moves).

Tests (audits/scripts/audit_slice_strength_fq_r699_703.py).

    python3 -u audits/scripts/audit_slice_strength_fq_r699_703.py t1
    p = 2: tested 4000, A_zero_col 3847, a_true 3847, mismatch 0, W_not_in_kerA 0, dimS_wrong 0
    p = 3: tested 2000, A_zero_col 1866, a_true 1866, mismatch 0, W_not_in_kerA 0, dimS_wrong 0
  (weak test of the hard direction: only 153 + 134 instances without a zero column in the solver's A; in all
  of them the four conditions agree with the brute force over all valid A'.)

    python3 -u audits/scripts/audit_slice_strength_fq_r699_703.py t2
    image of T_Z under (A, B, C): [(0,0,0), (1,1,1)]; M_0, M_1, M_2 of rank 3; image under (A', B, H C):
    [(0,0,0), (1,1,1)] with A' = [[1,0,0],[0,1,0]]

    python3 -u audits/scripts/audit_slice_strength_fq_r699_703.py t3     (about 90 s)
    p = 2, r = 2: hard_cases 400, columns 1200, reachable 621, mismatch 0, cases_with_reachable 400
    p = 3, r = 2: hard_cases 150, columns 450, reachable 296, mismatch 0, cases_with_reachable 150
    p = 2, r = 3: hard_cases 40, columns 160, reachable 25, mismatch 0, cases_with_reachable 24
  (t3 works on images (random D, kappa), not on supports; the counterexample t2 is on a support.)

Verdict: Lemma K', R150, normal form of R151: second AI audit: no gap found. Last clause of R151 and first
sentence of round 703: ERROR (counterexample), annotated; corrected criterion in the Auditor revision (auditor
text, needs an independent reader).

## Run 174 (2026-12-12), third item: lines 1564 to 1588 (rounds 704 to 707: R152, R153, R154, R155)

Audited commit: ed75786 (research: 10e0184). Scope: the hand statements (two-cell group lemma of round 706,
soundness of the four propagation rules of R155, the logical chain 'R149 + components + census + certificate
implies Lemma F for d <= 4 over every field') and an independent implementation of the census and of the R155
certificate. NOT reproduced: the Groebner computations of R152 and R154 (sympy is not installed in the audit
container), the SAT runs over F2 (R153), the F_p Groebner runs, the conjecture data of C707 (backtracking
version, d = 5, 6), the pequalnp remark. The author programs were not read.

Findings.

- Round 706, two-cell group lemma: OK over any field (|S| = 2: rank 2, column space = span of the b's = span
  {e_i : i in S}, same for rows; S = {i}: dependent b's are multiples of e_i, possibly one of them zero;
  independent b's force rank [c_x c_y] = 1 and both c's multiples of e_i).
- R155, rules: sound over any field. Case zeroing by the lemma; a nonzero diagonal entry is a sum of two
  products, so some cell has both factors nonzero; a vanishing two-term sum with one term known to be zero
  forces the other product to be zero; rank-2 groups have independent b's (c's) inside span{e_i : i in S}.
  No rule uses the characteristic.
- Chain: a counterexample with the fewest cells among those with d <= 4 is all-pairs (R149; the supports Z'',
  Z' of R149 have at most d a-values, so the induction stays inside d <= 4), connected (heredity of fullness;
  matchings of components unite), linear (tight implies linear), hence one of the census supports; dimensions
  >= d are automatic for 2d cells of value degree <= 2. OK.
- R152 as a deduction (1 in the ideal over Q gives non-fullness in characteristic 0 and for all but finitely
  many p): OK; the computation itself was not rerun and is superseded by R155.
- Census (round 694: 19; round 705: 182064 connected linear labellings, 101904 without perfect induced matching,
  96960 of them tight, 312 classes): all five numbers reproduced with own code (T1, T5).
- R155 certificate: reproduced with an own implementation using only the four rules of the registry row.
  d = 3: all 6498 case assignments with a system of distinct representatives (no symmetry reduction) of the 19
  supports are contradictory, both for the 19 of the own census and for the 19 listed in r694_d3.txt. d = 4:
  one representative of each of the 312 classes, 625 cases each (normalisation 'index q represents group q',
  sound because the output indices can be permuted so that the SDR is the identity): 195000 cases, 0 survive.
- Soundness controls of the own implementation (T3): 300 all-pairs supports with a perfect induced matching
  keep a surviving case; on 2500 sampled full restrictions over F2, F3, F5 (2062 rank-2 groups among them) the
  actual case never reaches a contradiction and all 12583 forced statuses agree with the restriction.
- No MINOR point.

Tests (audits/scripts/audit_slice_strength_fq_r704_707.py).

    python3 -u audits/scripts/audit_slice_strength_fq_r704_707.py t2     (3 s)
    T1 census d = 3: labellings 1927, no_pim 590, tight_no_pim 512, small_dim 0; classes (b, c roles kept): 19
    instances 19, cases 6498, surviving 0
    the 19 supports listed in experiments/s22/r694_d3.txt: cases 6498, surviving 0; all tight, none with PIM
    python3 -u audits/scripts/audit_slice_strength_fq_r704_707.py t3     (15 s)
    (i) 300 tested, 0 without surviving case
    (ii) p = 2: restrictions 1500, no_case 0, case_contradiction 0, status_disagrees 0, forced 8272, rank2 974
         p = 3: 500, 0, 0, 0, 2333, 456;   p = 5: 500, 0, 0, 0, 1978, 632
    python3 -u audits/scripts/audit_slice_strength_fq_r704_707.py t5     (38 s)
    connected 182064, no_pim 101904, tight_no_pim 96960; classes without PIM 340, tight classes 312
    propagation: 312 tight classes, 195000 cases (identity SDR), surviving 0

Verdict: R153 (a) census, R155 and with it 'Lemma F for d <= 4 over every field, given R149': second AI audit:
no gap found (computer part reproduced independently). R152, R154: deduction no gap found, Groebner
computations not reproduced. The SAT statements over F2 are implied by R155.

## Run 175 (2026-12-12): rounds 708 to 713 (F070, C708, F071, R156, R157, R158, R159, F072)

Audited commit of the proof file: f376d2c (last research commit touching it: 10e0184, as recorded in run 174). Proofs of R156 to R159 are in
the rows of THEOREM_REGISTRY.md and were read there in full. Author programs (experiments/s22/r708_* to r713_*)
were not read and their data counts were not reproduced.

Findings by statement.
- Round 708 (F070, plan C708): a record of data and a plan, nothing to prove. Not reproduced.
- Round 709 (F071): the integer example was recomputed (T1): M_0 = E_00, M_1 = E_11 over Z, the carriers are
  (0,0,0) and (1,0,2) and share the b-value 0, all four cells are non-vanishing. MINOR: the text says 'the
  perfect induced matching consists of the two non-carriers'; the support has three perfect induced matchings
  (also carrier + non-carrier in both ways); only the carrier pair fails. Inline note added. OK otherwise.
- R156: OK. (i) and (ii) follow from case zeroing alone; the partners of a cell lie in other groups by
  linearity. The closing sentence ('unsatisfiable instance contains an alternating cycle') is the 2-SAT
  implication cycle; in graph terms it is a Hall-violating sub-path with forced ends (see R157). Tested (T3).
- R157: OK. Rederived without the text first. Step (2) is stated tersely; the complete Hall argument (interior
  groups free, end groups forced inward, the cycle case cut at an unusable vertex) is written in the Auditor
  revision of the proof file (MINOR, no change of statement).
- R158: OK. (1), (2), (3) rederived; the three implicit facts (a surrounded cell is non-vanishing; distinctness
  of values across types; freedom of the type of a group that is of both types) are written in the Auditor
  revision. The forced-end support claim {i_p, r} and the end contradiction (i_p not in {i_s, r'}) hold.
  Scope note (MINOR): R157 / R158 need all-pairs supports; the status sentence of round 712 was annotated.
- R159 (Laplace deletion): OK (cofactor expansion; principal submatrices of diagonal matrices). Tested (T4).
- Round 713, basis changes: OK; the conclusion is already rank invariance under invertible G, H.
- F072: the phenomenon (a perfect induced matching of Z - G_q that does not extend) occurs often in T4; the
  author's percentages were not reproduced (different sampling).

Tests (audits/scripts/audit_slice_strength_fq_r708_713.py; own sampler: all-rank-1 full restrictions with
prescribed types are constructed directly, pinned vectors random, free vectors from two linear systems;
supports random all-pairs linear value-degree-2, not necessarily tight or connected).

    python3 -u audits/scripts/audit_slice_strength_fq_r708_713.py t1
    M_0 = [[1, 0], [0, 0]]  M_1 = [[0, 0], [0, 1]]  carriers: [[(0, 0, 0)], [(1, 0, 2)]]
    all PIMs: [[(0,0,0), (1,2,3)], [(0,1,1), (1,0,2)], [(0,1,1), (1,2,3)]]
    python3 -u audits/scripts/audit_slice_strength_fq_r708_713.py t2 1500   (p = 2, 3 finished in 7 minutes)
    p = 2: restrictions 1500 (d = 2: 1149, 3: 314, 4: 35, 5: 2), type assignments 2348 (mixed 1053), bad cells 243,
           two_bad 0, bad_mate_unusable 0, choices 2541, choice_not_pim 0, no_choice 0, R157 form: 0 failures
    p = 3: restrictions 1500 (946, 439, 100, 15), type assignments 1960 (mixed 909), bad cells 441, choices 2347,
           all failure counters 0
    python3 -u audits/scripts/audit_slice_strength_fq_r708_713.py t2 300    (all four primes)
    p = 5: restrictions 300 (148, 114, 32, 6), mixed 199, bad cells 136, choices 491, all failure counters 0
    p = 7: restrictions 300 (130, 107, 49, 14), mixed 183, bad cells 133, choices 475, all failure counters 0
    python3 -u audits/scripts/audit_slice_strength_fq_r708_713.py t3 300
    supports 300 (153 with PIM), all-rank-1 cases 8704, consistent 1563, b_share_bad 0, c_share_bad 0,
    surround 0, consistent_no_pim 0, pim_no_consistent 0
    python3 -u audits/scripts/audit_slice_strength_fq_r708_713.py t4 300
    p = 2 / 3 / 5: 300 restrictions each (any ranks), 650 / 647 / 681 index checks, no_q 0, q_fail 0;
    pairs (i, q) with a PIM of Z - G_q that does not extend: 326 of 650, 427 of 765, 362 of 787
    python3 -u audits/scripts/audit_slice_strength_fq_r708_713.py t5       (exhaustive d = 2)
    p = 2: all 21 supports, 3240 full restrictions, 1728 all-rank-1, 2824 type assignments, 3496 choices, 0 failures
    p = 3: supports with at most 6 values: 19232 full restrictions, 4160 all-rank-1, 4800 choices, 0 failures;
           full_no_pim 1 (a NON-TIGHT support that is full over F3 and has no PIM; consistent with the 4-cycle
           {(0,0,0),(0,1,1),(1,0,1),(1,1,0)}, full in characteristic != 2 by b_0 = c_0 = (1,1), b_1 = c_1 = (1,-1);
           the script did not print the support; no contradiction with Lemma F, which assumes tightness)

Limits: d >= 4 is thinly covered by T2 (random supports rarely admit the prescribed all-rank-1 form); a run
restricted to d in {4, 5} did not finish in 7 minutes and is not counted.

Verdict: R156, R157, R158, R159: second AI audit: no gap found. Two MINOR wording points annotated.

## Run 175 (2026-12-12), second item: rounds 714 to 729 (F073 to F082, C710 to C713, R160, R161, round 729 remark)

Same audited commit. Scope: the hand statements only. The data of F073 to F082, C711, C713 and the d = 5 census
of R160 (SAT, pysat) were NOT reproduced: there is no SAT library in the audit environment.

- Round 715 (R4 badness 'safe for rank-1 groups'): same computation as R158 (1). OK.
- Round 718 (Laplace reduction: if q != p the group p becomes rank one, other ranks do not increase): OK.
- R160 (a), soundness of the zero-pattern conditions of r724_sat.py / the registry row (read from the encoder
  source lines 1 to 60): case zeroing; diagonal carrier; a vanishing two-term sum has both terms zero or both
  nonzero (off-diagonal and out-of-support diagonal entries); rank-2 groups have nonzero vectors, the two b's
  (c's) not supported on one common coordinate, and each of the two coordinates is used by some b (some c);
  SDR. All are necessary conditions of a full restriction over any field. OK. (b) census: NOT reproduced.
  Reproduced: numbers of partial matchings 513, 6345, 93255, 1584555 (d = 4 to 7), group orders 384, 3840,
  46080, orbit numbers 10, 16, 29 (T2).
- R161: OK. Rederived at the pattern level: every step of R158 uses only case zeroing, the diagonal carrier at
  i_p and the pairing of entries (j, i_p), j != i_p (forced end: a vanishing or bad mate has zero product at
  every (j, i_p) with j outside {i_p, r}, so the usable cell has b supported in {i_p, r} with b[i_p] nonzero;
  interior: both c[i_q] nonzero, so b_{v_{j-1}}[i_p] nonzero iff b_{v_j}[i_p] nonzero). Tested (T1 below) with
  an own complete backtracking solver of the reduced system.
- Round 729 remark (Lemma K for all subsupports <=> block-fullness; a PIM of a full r-subset of groups is an
  induced matching of Z): OK (cells of the other groups have a-values outside the matching).
- Rounds 714, 716, 717, 719, 721, 723 to 728: experiment records and conjectures; nothing claimed as proved.

Tests (audits/scripts/audit_slice_strength_fq_r714_729.py).

    python3 -u audits/scripts/audit_slice_strength_fq_r714_729.py t2      (about 20 s)
    d = 4: matchings 513, group order 384, orbits 10;  d = 5: 6345, 3840, 16;  d = 6: 93255, 46080, 29;  d = 7: 1584555
    python3 -u audits/scripts/audit_slice_strength_fq_r714_729.py t1 150  (about 1 minute)
    supports 150 (d = 2: 26, 3: 90, 4: 34; 74 with PIM), type vectors 1368, solvable 198, solutions examined 1036
    (mixed 726), bad cells 371, two_bad 0, bad_mate_unusable 0, choices 1167, choice_not_pim 0, no_choice 0,
    solvable_no_pim 0, pim_not_solvable 0

Verdict: R161 and the round 729 remark: second AI audit: no gap found. R160: rules sound, census not reproduced
(the author's own rechecks of two orbits in rounds 906 / 907 are not an independent audit).

## Audit pass 2026-12-12 (run 176): rounds 731 to 748 (C714: R162, R163, R164, R165)

Audited file: proofs/SLICE_STRENGTH_FQ_CLAUDE.md at commit f6d06a3 (last commit touching it, an auditor commit;
last research commit 10e0184; repository HEAD 58d0a46). Scope: from the heading 'Round 731: one rank-2 group
(C714)' to the end of round 748 (before 'Round 749'), read line by line; registry rows R162 to R165 read in
full. Definitions used: reduced C712 system = case zeroing, diagonal carrier, SDR, off-diagonal pairing
(OPEN_PROBLEMS.md C712); bad / forced / H_c, H_b as in R158.

Findings.
- Rounds 731, 733, 734, 736 to 741, 745: experiment records, conjectures (C713 to C716), plans. Nothing claimed
  as proved. Data NOT reproduced.
- R162 (round 735 synthesis, registry row; pattern-level Laplace deletion): OK. Hand check: a group r != q keeps
  its representative; S_r = {j, k} leaves all four vectors in {k}; carrier at the remaining indices, pairing of
  entries not involving j, SDR unchanged. Tested (t6).
- R163 (pairing-free subsystem, type problem is 2-SAT): OK by hand (a coordinate i_p of a b-value is forbidden
  exactly when the b-partner's group has type b; own type irrelevant; (A1 and A2) or (B1 and B2) is 2-CNF).
  Not tested by machine. The data sentence (43306 of 78909 etc.) not reproduced.
- Round 747, (F1): OK, including 'both cells of p are non-vanishing' (a vanishing cell would leave the other
  cell carrying i and j, and then the (i, j) entry has exactly one nonzero product). (F2), (F3): OK (R158).
- Round 747, Observation 1: OK. Tested (obs1_fail 0).
- Round 747, selection rule ('the only remaining condition is (ii)'): OK; all surround cases involving p were
  enumerated by hand (an unpicked typed cell with one partner in p and one typed partner: the typed partner is
  bad or a vector is pinned to two unit vectors). MINOR: 'a PIM exists iff' should read 'a PIM of this form
  exists iff'. Tested: 'pick is a PIM <=> (ii)' on 179207 picks, no exception.
- Round 747, Lemma (one path): parts 'some z is allowed', 'not one-sided: both z, b_zbar can stay uncovered',
  'one-sided: the blocking group is q of type c': OK. ERROR in the last three sentences: 'if p is one-sided
  ... b_y can still be left uncovered ... in every case some z is allowed with b_zbar uncovered' is false; in
  a one-sided path the value of the excluded cell is covered in every orientation. Example and proof in the
  Auditor revision (A). Tested by brute force over all orientations (t4): 8274 of 8274 one-sided paths.
- Round 747, Theorem R164: Case 1 OK as written. Case 2, free-cycle sub-case, quotes the false part of the
  Lemma: GAP, repaired by Lemma C of the Auditor revision (q lies on every cycle through e_c, so q has type c
  and P_b is not one-sided; forced groups on a cycle point the same way). Lemma C also shows that the
  hypothesis 'not both on cycles' is vacuous. Statement of R164 unchanged.
- Round 748, Lemma S: OK. Tested: 33898 cross-type solutions, lemS_fail 0, two_contact_cells 0.
- Round 748, selection, H_c' part and H_b' path case: OK line by line (c_w = {j} or {j, r}; k = 0 violates
  linearity; k >= 1: i_1 reaches supp c_x; i_1 != r because r is the index of a type-c group).
- Round 748, H_b' cycle case: conclusion correct, argument incomplete (the toggling argument presupposes that
  no cell of the cycle is vanishing): GAP, repaired by Lemma D of the Auditor revision. Tested: 966 cross-type
  cycles, all equal to p, q.
- Round 748, both-cycles paragraph: ERROR in 'a cycle through e_c contains only p and possibly q' (false with
  vanishing cells: 3-group example Z1, verified by t5; 1646 of 3035 cycles in random data contain a third
  group). The needed consequence (q on the cycle, of type c) holds: Lemma C. The '(sketch)' for vanishing
  cells is replaced by Lemmas C and D.
- Theorem R165: statement stands. No tightness hypothesis is needed in the proof; complete search (t3) finds
  no one-rank-2 solution on supports without PIM, tight or not.
- Addenda of rounds 747 and 748 (two rank-2 groups, census progress): data, not reproduced.

Tests (audits/scripts/audit_slice_strength_fq_r731_748.py; own complete backtracking solver of the four rules
with exactly one rank-2 group; all cases (p, j, types), identity SDR after relabelling coordinates; up to 3
randomly ordered solutions per case).

    python3 -u audit_slice_strength_fq_r731_748.py t2        (under 1 s)
    Z0 (non-tight support of C707) tight: False PIM: False; cases with a solution on Z0: 0 of 96
    python3 -u audit_slice_strength_fq_r731_748.py t3 6000 344   (43 s)
    supports without PIM 6000 (tight 4719, non-tight 1281): solvable_tight 0, solvable_nontight 0
    python3 -u audit_slice_strength_fq_r731_748.py t3 4000 5     (about 4 minutes)
    supports without PIM 4000 (tight 3464, non-tight 536): solvable_tight 0, solvable_nontight 0
    (also t3 300 5: 0 of 300)
    python3 -u audit_slice_strength_fq_r731_748.py t1 3000 344   (39 s)
    supports 3000 (d = 3: 1005, d = 4: 1995), solutions 36435 (all on tight supports with PIM), obs1_fail 0,
    contact 13751, nocontact 22684, two_contact_cells 0, both_cycles 0, lemS_fail 0, contact_cycle 748,
    contact_cycle_not_pq 0, picks 63050, pick_pim_neq_ii 0, no_pick_pim 0
    python3 -u audit_slice_strength_fq_r731_748.py t1 2500 5     (about 4 minutes)
    solutions 58018, contact 19302, nocontact 38716, both_cycles 0, lemS_fail 0, contact_cycle 212,
    contact_cycle_not_pq 0, picks 112388, pick_pim_neq_ii 0, no_pick_pim 0     (also t1 150 5: 2227 solutions, 0 failures)
    python3 -u audit_slice_strength_fq_r731_748.py t4 1500 344   (9 s)
    solutions 18932, nocontact 11542, cyc 1945, cyc_not_pq 1165, cyc_q_missing_or_wrong_type 0,
    cyc_with_forced 1725, cyc_free 220, cyc_free_not_pq 0, path 21139, no_z 0, one_sided 3048,
    one_sided_zbar_uncoverable 0, one_sided_zbar_always_covered 3048, one_sided_q_wrong 0, two_sided 18091,
    two_sided_zbar_not_uncoverable 0, both_one_sided 0
    python3 -u audit_slice_strength_fq_r731_748.py t4 1200 5     (about 2 minutes)
    solutions 27045, nocontact 17889, cyc 1090, cyc_not_pq 481, cyc_q_missing_or_wrong_type 0, cyc_with_forced 913,
    cyc_free 177, cyc_free_not_pq 0, path 34688, no_z 0, one_sided 5226, one_sided_zbar_uncoverable 0,
    one_sided_zbar_always_covered 5226, one_sided_q_wrong 0, two_sided 29462, two_sided_zbar_not_uncoverable 0
    python3 -u audit_slice_strength_fq_r731_748.py t5
    Z1: 2 solutions of the predicted shape; PIM True; tight True
    python3 -u audit_slice_strength_fq_r731_748.py t6 600 344
    solutions 6523, deletions 30663, fail 0

Limits of the tests: d <= 5; at most 3 solutions per case (random variable order, so not uniform); the selection
rule is tested in the form 'some admissible pick is a PIM' and 'PIM <=> (ii)', the orientation argument itself
only through t4. Lemmas C and D of the Auditor revision are hand proofs by the auditor (same model family as the
author); their conclusions agree with t1 / t4 (cyc_q_missing_or_wrong_type 0, cyc_free_not_pq 0,
contact_cycle_not_pq 0) but they have not been read by anyone else.

Verdict: R162, R163: second AI audit: no gap found. R164, R165: second AI audit: gap repaired (two false
auxiliary claims annotated, Lemmas C and D added; theorem statements unchanged).

## Audit pass 2026-12-12 (run 176, second item): rounds 749 and 750 (R166, R167; C717)

Audited file: proofs/SLICE_STRENGTH_FQ_CLAUDE.md at commit 948edc7 (auditor commit of the first item; last
research commit 10e0184). Scope: from 'Round 749' to the end of 'Round 750 (cont.)' (before 'Round 751'), line
by line; registry rows R166, R167.

Findings.
- R166 (Lemma T): OK. MINOR: 'walk' must be a path (distinct groups). Tested (walk_fail 0 of 45062).
- Round 749, consequence (1): OK, and it covers only cycles without forced groups (compare Lemma C (2) of the
  first item). Consequence (2): a plan, nothing proved. Data not reproduced.
- Round 750, C717 and the bullet list: data and conjecture, not reproduced.
- R167 step (1) (shared values): OK. Tested (shared_fail 0 of 3078; two_degenerate 0).
- R167 step (2), length 1 and 0: OK. Length 2: GAP (the order g_1 = q_p', g_2 = q_p is not treated and occurs:
  52 cases, all crossed, both ends degenerate). Repaired in the Auditor revision (item 2) with an example.
- R167 step (3): the last sentence omits cross-type contact (b_x taken directly by q_p's cell); covered by the
  R165 argument. Cycles / vanishing cells: Lemmas C, D of the first item. Not written anywhere: simultaneous
  orientation of a component with several rank-2 edges separated by forced groups. The auditor believes it
  follows from R158 but did not write a full proof: R167 remains a sketch at this point.
- R167 as a statement: no counterexample (rule_fail 0 of 9318; complete search on 3150 supports without PIM).
- Side observation: reduced C712 solutions without PIM exist on a NON-tight d = 3 support with a mutual owner
  pair (27 sampled solutions, all on non-tight supports, none without owner relation). Relevant for R169 to R172.

Tests (audits/scripts/audit_slice_strength_fq_r749_750.py).

    python3 -u audit_slice_strength_fq_r749_750.py t1 1500 344   (31 s)
    supports 1500, norel_sol 8022, rel_sol 12868, sol_no_pim 27, sol_no_pim_tight 0, sol_no_pim_norel 0,
    two_degenerate 0, shared 2688, shared_fail 0, walks 42558, walk_fail 0, walks_norel_pp 5542, walk_len2 52,
    walk_len2_not_crossed 0, walk_end_not_degenerate 0, rule_fail 0;
    solutions by (norel, |P|): (False, 2) 5669, (False, 3) 5626, (False, 4) 1573, (True, 2) 7306, (True, 3) 716
    python3 -u audit_slice_strength_fq_r749_750.py t1 250 5      (16 s; at most 250 sampled cases per support and class)
    norel_sol 1296, rel_sol 498, sol_no_pim 0, two_degenerate 0, shared 390, shared_fail 0, walks 2504,
    walk_fail 0, walks_norel_pp 804, walk_len2 0, walk_end_not_degenerate 0, rule_fail 0
    python3 -u audit_slice_strength_fq_r749_750.py t2 3000 344   (15 s)
    supports without PIM 3000 (tight 2333, non-tight 667), 231640 cases without owner relation, solvable 0
    python3 -u audit_slice_strength_fq_r749_750.py t2 150 5      (13 s)
    supports without PIM 150 (tight 133, non-tight 17), 157500 cases, solvable 0

Limits: d <= 5, at most 2 solutions per case; d = 5 is thin (1296 solutions, no length-2 segment seen there).

Verdict: R166: second AI audit: no gap found. R167: second AI audit: gap repaired (length-2 crossed order;
contact wording); one step of the sketch (several rank-2 edges in one component) is still unwritten: OPEN as a
written proof, no counterexample found.

## Audit pass 2026-12-12 (run 177): rounds 751 to 753 (Lemma S2, V3 / V4, F091, round 752 data, R168)

Audited text: proofs/SLICE_STRENGTH_FQ_CLAUDE.md at commit 7894e87 (last auditor commit; the rounds themselves are
unchanged since the research commit), from the heading 'Round 751' to the end of round 753. Read line by line.
Not re-run: the SAT enumerations r751_*, r752_*, r753_* (no SAT library here; the supports of the author's sampler
are not reproduced, so no count of rounds 751 to 753 is reproduced exactly).

Findings.
- Lemma S2 (round 751): OK. Planes {i, j}, {j, k}, k != i, meet in <e_j>; 37171 shared values, all with support {j}.
- V3, F091, V4 (round 751): data statements. F091 type example found independently on a tight d = 3 support
  (greedy rule fails exactly in the 152 sampled solutions with a killer). OK as far as tested.
- Round 752: data only; not reproduced. The sentence 'complete for these supports' is accurate as worded.
- R168 Step 1: local claims OK (no shared value / no segment between y and p'; no cross contact of p with typed
  cells: 0 in 65372). 'R164/R165 apply to each' quotes theorems stated for a typed owner for the group p whose
  owner is p': part of the GAP below.
- R168 Step 2: Lemma S in the form used follows directly from M_p (written in the Auditor revision). MINOR: the
  vanishing-cell case of q' in (b) was not treated; it cannot occur in a killer configuration (Auditor revision,
  item 1). GAP: the list (a), (b) covers forced takings only.
- R168 Step 3: OK (uses value degree <= 2 and linearity). C1: 0 failures.
- R168 Step 4: shapes OK (b_wbar = {j, k}, c_wbar = <e_k>, or dually): 152 of 152; no forcing reaches w-bar: the
  chain argument was redone (a chain ending at <e_k> must start at a forced group of index k, i.e. q', which is
  free). The existence of a compatible orientation of the remaining typed groups is not argued: GAP below.
- R168 Step 5: GAP. 'x is safe whatever p' takes' holds against forced takings only; admissible picks that
  surround x exist (1123 of 61834 solutions with a degenerate x; 43 with both values of x held by typed cells, 3
  of them without q'). A PIM avoiding it exists in all of them. The missing argument is the compatibility of the
  R158 orientations of H_b and H_c with (ii) for x; the research session recorded this later as F109 / A1 and
  claims a repair in R204 / R205 (not audited yet). Not repaired by the auditor in this run.
- R168 as a statement: no counterexample (V5: 0 failures in 65372 solutions; complete search on 440 supports
  without PIM: no solution in the R168 setting, tight or not).

Tests (audits/scripts/audit_slice_strength_fq_r751_753.py).

    python3 -u audit_slice_strength_fq_r751_753.py t3 3000       (7 s; d = 3, up to 40 solutions per case)
    sol 53694, pair_no_pim 0, shared 29504, S2_fail 0, cross_contact_p 0, p_two_degenerate 0, pp_two_degenerate 0,
    p_no_degenerate 3231, step1_share_fail 0, v5_fail_nodeg 0, p_one_degenerate 50463, step1_y_share_fail 0,
    lemS_fail 0, killers 68 (direct_through 28, through_direct 40), C1_fail 0, C2_fail 0, wbar_degenerate 68,
    wbar_cross_contact 0, killer_but_pim 0, killer_qprime_not_free 0, opkill 22508, op_not_struct 0, v5_fail 0,
    x_surroundable 572, x_both_values_typed 0, x_surround_unavoidable 0, step5_fail 0, greedy_fail 68,
    p_takes_x_fail 12752
    python3 -u audit_slice_strength_fq_r751_753.py t1 1500 4     (11 s; d = 4, up to 3 solutions per case)
    sol 9090, pair_no_pim 0, shared 6420, S2_fail 0, p_no_degenerate 206, p_one_degenerate 8884, killers 60,
    C1_fail 0, C2_fail 0, killer_qprime_not_free 0, op_not_struct 0, v5_fail 0, v5_fail_nodeg 0,
    x_surroundable 464, x_both_values_typed 24, x_both_typed_not_qprime 0, x_surround_unavoidable 0,
    step5_fail 0, greedy_fail 60
    python3 -u audit_slice_strength_fq_r751_753.py t1 250 5      (8 s; at most 250 sampled cases per support)
    sol 2588, pair_no_pim 0, shared 1247, S2_fail 0, p_no_degenerate 101, p_one_degenerate 2487, killers 24,
    C1_fail 0, C2_fail 0, op_not_struct 0, v5_fail 0, v5_fail_nodeg 0, x_surroundable 87, x_both_values_typed 19,
    x_both_typed_not_qprime 3, x_surround_unavoidable 0, step5_fail 0, greedy_fail 24
    python3 -u audit_slice_strength_fq_r751_753.py t2 400 34     (1 s)
    supports without PIM 400 (tight 307, non-tight 93), 24708 cases, solvable 0
    python3 -u audit_slice_strength_fq_r751_753.py t2 40 5       (2 s)
    supports without PIM 40 (tight 35, non-tight 5), 19200 cases, solvable 0

Limits: d <= 5, random supports of the auditor's sampler, d = 5 thin (2588 solutions); the step5 counter tests
only 'for every pickable w some admissible pick leaves a value of x free', which is weaker than a proof of the
orientation compatibility.

Verdict: Lemma S2, F091, Steps 1 to 4 as local statements: second AI audit: no gap found (vanishing-cell case of
q' written out). R168: second AI audit: OPEN GAP as a written proof at round 753 (orientation compatibility in
Steps 1, 4, 5; the author's later repair R204 / R205 is not yet audited); no counterexample found.

## Audit pass 2026-12-12 (run 177, second item): round 754 (R169, R170, Corollary)

Audited text: proofs/SLICE_STRENGTH_FQ_CLAUDE.md at commit 45103f2, from 'Round 754: an isolated mutual owner pair'
to the end of round 754. Read line by line. Not re-run: r754_mut.py, r754_cyc.py (SAT based).

Findings.
- R169 decoupling: forcing and cross contact claims OK (0 cross contacts in 42470). MINOR: walks between pair
  values with non-free interior groups are not covered by R166; one line added (Auditor revision, item 1); it
  reduces to a typed-only configuration excluded by R158. F = L in all sampled solutions, tight or not.
- R169 'L nonempty': enumeration redone by program (t0): 35 patterns, L empty exactly for the crossed four-share.
  Non-tightness of the crossed four-share checked by hand over Q; 'subset of tight is tight' OK with the
  definition used by tight() (injective u_f over Q). OK.
- R170 (1): same remark as for R169; (2) restriction: OK (restr_fail 0). Corollary: OK (cycshare_fail 0).
- The statements use tightness only through L / PIM(Z_P) nonempty; F = PIM(Z_P) holds on non-tight supports too.
  The negative control of run 176 behaves as predicted (crossed four-share, F empty).

Tests (audits/scripts/audit_slice_strength_fq_r754.py).

    python3 audit_slice_strength_fq_r754.py t0
    sharing patterns (labelled, linear): 35; L empty: the two labellings of the crossed four-share
    python3 -u audit_slice_strength_fq_r754.py t1 3000 3 40      (6 s)
    supports 3000 (tight 2626), sol 38542 (|P| = 2: 33812, |P| = 3: 4730 = all rank 2), F_neq_L 0, Fempty_tight 0,
    Fempty_nontight 616, Lempty_tight 0, restr_fail 0, cross_contact 0, typed_segment_len1 0, cycshare_fail 0,
    crossed_tight 0, crossed_nontight 616; |F| from 0 to 8
    python3 -u audit_slice_strength_fq_r754.py t1 1500 4 3       (7 s)
    supports 1500 (tight 1284), sol 3536 (|P| = 2: 2059, 3: 1038, 4: 439), F_neq_L 0, Fempty_tight 0,
    Fempty_nontight 12 (crossed 4), restr_fail 0, cross_contact 0, typed_segment_len1 0, cycshare_fail 0
    python3 -u audit_slice_strength_fq_r754.py t1 250 5 2        (6 s)
    supports 250 (tight 232), sol 392 (|P| = 2: 196, 3: 112, 4: 70, 5: 14), F_neq_L 0, Fempty 0, restr_fail 0,
    cross_contact 0, typed_segment_len1 0, cycshare_fail 0
    python3 -u audit_slice_strength_fq_r754.py t2 20000 3445     (6 s)
    supports 20000 (tight 17539): crossed pairs in tight supports 0, in non-tight supports 65

Limits: d <= 5; d = 5 thin (392 solutions); the counts of the round (60972, 53103, 66948, ...) are not reproduced
(different sampler). C718 itself (all-rank-2 on tight supports) is the subject of round 755, not audited here.

Verdict: R169, R170, Corollary: second AI audit: no gap found (sketch level; one line added for walks with
non-free interior groups).

## Audit pass 2026-12-12 (run 178): rounds 755 and 756 (structure lemma, R171, C718, RC5 / R172, R173)

Audited text: proofs/SLICE_STRENGTH_FQ_CLAUDE.md at commit 3ef78d4, from 'Round 755: owner cycles of length >= 3'
to the end of 'Round 756: d = 6 census complete (R173)'. Read line by line. Not re-run: r755_*.py, r756_*.py (SAT
based), the coverage table, the d = 6 census. proofs/LEMMA_F_PROOF_CLAUDE.md (round 757) NOT read.

Findings.
- Structure lemma S1 to S3: OK. Rederived by hand; complete enumeration (7 admissible patterns of 256). Extra fact:
  an i-cell exists iff a j-cell exists.
- R171: OK for linear supports. MINOR: linearity is used ('cannot share both values with one cell') and the text
  says only 'tightness is not used'. Without linearity the statement is false (6-cell example, t1; it has no PIM).
  Inline note added.
- Corollary (C718, all-cycle case): OK relative to R169, R170.
- R172 (sketch, status line says so): OPEN GAP as a written proof. Two sentences false as written:
  (a) 'no R166 segment through a typed group reaches the values of p': a free g = q_{q_p} joins the j-cell of p to a
      cell of q_p (a1 = 1333 at d = 3, 4; 20 at d = 5; 8 at d = 6; always of this form, as Lemma T predicts);
  (c) 'the unpicked j-cell has values only toward its owner and siblings': typed groups hold its values on the edge
      side (x_typed_share 4307); only 'not forced' is proved, the orientation compatibility is missing.
  Same gap as F109 / A1 of the research session (round 835; R204, R205, R214 claimed repairs, not audited).
  (b) OK (share_fail 0 of 56604). Cross contact with shielded groups: 0.
- RC5 as a rule: no failure on tight supports (see tests). 'Either cell' readings are all feasible without 2-cycles.
- R173: 93255 and 29 confirmed by hand formulas; census not reproduced.
- Negative check of 755: reproduced qualitatively (t3).

Tests (audits/scripts/audit_slice_strength_fq_r755_756.py).

    python3 audit_slice_strength_fq_r755_756.py t0
    patterns satisfying carrier + pairing: 7  failures: S1 0, S2 0, S3 0  (#i-cells, #j-cells) seen: (0, 0), (1, 1)
    python3 audit_slice_strength_fq_r755_756.py t1
    four rules hold: True  rule picks are a PIM: False  support has a PIM: False  tight: False
    python3 -u audit_slice_strength_fq_r755_756.py t2 6000 344 4 150       (85 s)
    supports 6000 (tight 5271), cases 900000, sol 223433, rank2_groups 356082, S_fail 0, cycles3 6851 (len 3: 6657,
    len 4: 194), cyc_rule_choices 7026, cyc_rule_fail 0, flip 20575, flip_pim 7852, share_pairs 56604, share_fail 0,
    shielded 165575, cross_contact 0, edge_typed 15490, a1 1333, a1_ok 1333, a1_other 0, x_typed_share 4307,
    rc5_sol 194293, rc5_meets 194293, rc5_all 165791, rc5_fail 0, rc5_sol_2cyc 34314, rc5_sol_chain3 26667,
    killers 185, rc5_notall_no2cyc 0, Fempty_tight 0, Fempty_nontight 226
    python3 -u audit_slice_strength_fq_r755_756.py t2 1500 5 3 150         (25 s)
    supports 1500 (tight 1334), sol 5639, S_fail 0, cycles3 117 (len 4: 15), cyc_rule_fail 0, flip 365, flip_pim 146,
    share_fail 0 of 1747, shielded 4015, cross_contact 0, a1 20 = a1_ok, x_typed_share 161, rc5_sol 5030,
    rc5_meets 5030, rc5_fail 0, rc5_sol_2cyc 408, rc5_sol_chain3 653, killers 3, rc5_notall_no2cyc 0, Fempty 0
    python3 -u audit_slice_strength_fq_r755_756.py t2 300 6 2 200          (10 s)
    supports 300 (tight 282), sol 434, S_fail 0, cycles3 10, cyc_rule_fail 0, share_fail 0 of 116, cross_contact 0,
    a1 8 = a1_ok, rc5_sol 404, rc5_meets 404, rc5_fail 0, killers 2, rc5_notall_no2cyc 0
    python3 audit_slice_strength_fq_r755_756.py t3 1500 345
    d = 3: tight 1319, tight without PIM 551; d = 4: 1342, 535; d = 5: 1481, 409 (of 1500 sampled each)

Limits: the sampler draws random case assignments (rank 2 with probability 0.55 per group, random owner), up to 4
solutions per case; owner cycles of length 5 or more not seen; d = 6 thin; few killers (190). The 'dangerous' A1
sub-case of F110 (the j-cell's other value held by a typed group of the opposite type) is not counted separately.
The author's counts are not reproduced (different sampler).

Verdict: structure lemma, R171 (linear supports), Corollary: second AI audit: no gap found. R172: second AI audit:
OPEN GAP as a written proof in this file (a sketch; the assembled proof is in LEMMA_F_PROOF_CLAUDE.md, not audited).
R173: logic no gap found, computation not reproduced.

## Audit pass 2026-12-12 (run 178, second item): rounds 757 to 768 (codimension-one Lemma K, R174)

Audited text: proofs/SLICE_STRENGTH_FQ_CLAUDE.md at commit 7810dfc, from 'Round 757: assembled proof of Lemma F
written' to the end of round 768 (the line before the first Auditor revision). Read line by line. These rounds are
mostly a research diary; only the statements that carry an argument were audited. NOT reproduced: every data line
(F092, r759 to r768 outputs), the CEGAR / Groebner certificates of 762 to 765 (withdrawn as proofs by the author),
the pattern-system counts of 766 and 768. Author programs not read, except r761_pivot2.py.

Findings.
- 759 normal form A = [I | N]: not WLOG (author's F096, round 767). Inline pointer added. MINOR (already corrected).
- 760 reformulation: OK, conditional on Lemma F for Z - G_p.
- 761 image-level deletion lemma: OK. 'Special cases' (pivot, extended pivot): ERROR. Shears from k fill (m, m')
  with -X[m,k] X[k,m'] / X[k,k]. Counterexample X = E_00 + E_02 + E_10 (r = 3, k = 0). Corrected iff-statement
  proved in the Auditor revision. F094 repeats the claim; its counts are hypothesis counts (r761_pivot2.py lines
  'delq = outside_zero(Mq) and Mk[k, k] == 1'). No downstream use (grep 'pivot' in proofs/, papers/, registry).
- 761 spurious-pattern remark: OK. 766 R174: OK. 767 rank rules and corrected normal form: OK.
- 768 reformulation: reading note (weighted merged tensor).

Tests (audits/scripts/audit_slice_strength_fq_r757_768.py).

    python3 audit_slice_strength_fq_r757_768.py t1        (about 1 s)
    F2: X with the extended-pivot hypothesis: 64  tensor full (Q = 3): 36  agreement with the criterion: 64 of 64
    (28 failures listed with rank X and rank(E_kk - X); 16 have both ranks <= 2; first: ((1,0,1),(1,0,0),(0,0,0)))
    python3 audit_slice_strength_fq_r757_768.py t2
    F3: X with the hypothesis: 729  commuting (full): 225  first disagreement with the criterion: None
    python3 audit_slice_strength_fq_r757_768.py t3        (62 s)
    F2, r = 3: solutions of M_p + M_q = E_kk (all k): 204480  rank B + rank C > 5: 0  pattern rule violated: 0

Limits: t2 uses the commutation criterion (necessary for fullness; sufficiency comes from the explicit shears when
the corrected condition holds, so the count 225 = number of X satisfying the condition is exact). R174 tested only
over F2 at r = 3 (the proof is field independent). Nothing about |K| >= 2 was tested.

Verdict: 760 reformulation, deletion lemma, R174, 767: second AI audit: no gap found. Pivot special cases of 761:
ERROR (auxiliary sentence, corrected; no registered result affected).

Addendum (run 178). Cross-reference found at the end of run 178: the CURRENT proof of Lemma F is Appendix B of papers/subrank_complexity.tex (lem:B-walk = R205 (1), lem:B-jcell = R204 / R205 (2), lem:B-cons = R214, lem:B-many = R217), and it was read completely by the second AI audit in runs 41 to 44 (rows 30a to 30d-2 of audits/STATUS.md, audits/AUDIT_subrank_complexity_appendixB.md: no gap found in any slice). So the open steps recorded for R168 (run 177) and R172 (run 178) are open in the history file proofs/SLICE_STRENGTH_FQ_CLAUDE.md only; the words 'not yet audited' in the notes of runs 177 and 178 apply to proofs/LEMMA_F_PROOF_CLAUDE.md and LEMMA_F_COMPLETE_CLAUDE.md as files, not to the Appendix B versions of R204, R205, R214. Not checked: whether Appendix B changed after run 44 (the clone's history does not reach the audited commits; the lemma labels are the same, the appendix now starts at line 219 instead of 185).

## Pass 2 of lines 1 to 140 (Lemma, R092, R093, round 524): 2026-12-20 (recurring audit session, run 316, checklist item 26c-21a)

Audited file: blob 4b091a47cd (lines 1 to 140; unchanged since pass 1). Scope: lines 1 to 80 read again line by
line and rederived (substitution Lemma, R092, self-audit of round 521, R093, padding and mirror construction);
lines 81 to 140 (Chow rank notes, no proof) read. Different angle from pass 1: (1) the cited paper, read through a
fetch agent (machine report; the auditor did not see the text itself); (2) the constructions that pass 1 did not
test: R093 copy construction with k = 2, 3 and r = 2, 3, block padding of round 524, mirror construction with
k = 3. NOT checked: the author's SAT scripts; S_{d-k,1^k} itself for k >= 2 (only its two ends).

### Findings

- Lemma: OK. Substitution raises pivot indices (with multiplicity) to larger non-pivot indices; a bijection of
  positions with b_i <= a_sigma(i) gives sorted b <= sorted a; equality forces no pivot in b. Linear forms are
  homogeneous (an affine form is not killed by phi): implicit, noted in pass 1.
- R092, round 521, R093, round 524: OK, as in pass 1.
- Citation, MINOR: in the published version (ESA 2026, LIPIcs 388, Article 63, "Partition Rank and Algebraic
  Circuit Lower Bounds") the four lemmas are numbered 10 (upper bound), 11 (lower bound, characteristic zero),
  12 (hitting set, d >= 3), 14 (vertex cover, d >= 4), not 7, 8, 9, 10. The constructions as reported
  (S'_i = S_i + {q + 1 - i}, q = n + m; X_u X_v X_{q+1-u} X_{q+1-v}, q = 2n; padding per edge) agree with the
  file. Orientation of the Gale order of the paper not compared reliably; irrelevant on antichains. Note
  appended to the proof file. This closes the item "BKW in the original" only at the level of a machine report.

### Tests

    python3 audits/scripts/audit_r523_r524_kslice_pass2.py 1          (4 s)
      cases passed: 266  failures: 0  subspaces enumerated: 375401
      copy construction (R093 / round 524): k=2 r=2 pad 0: 19 (F_2), 6 (F_3); pad 2: 5; pad 3: 5; k=2 r=3 pad 0: 7,
      pad 2: 1; k=3 r=2 pad 0: 12, pad 2: 3;  mirror: k=2 n=3: 7 + 7, k=2 n=4: 63 + 62, k=3 n=3: 7, k=3 n=4: 62
      control 1 (sets listed in reverse order): antichain property fails in 300 of 300
      control 2 (one shared padding variable, hs of the graph = 2): f in the ideal of one variable: True
  Per case: Gale antichain; hs(supp f) = hs of the instance; hs_k(supp f) = hs by brute force over families of
  k-subsets; no subspace of linear forms of dimension hs - 1 contains f in its ideal (all subspaces, reduced
  echelon forms; random nonzero coefficients over F_3); the coordinate subspace of a minimum hitting set does.
  Limits: at most 13 variables; subspaces of dimension 2 only over F_2 with at most 9 variables; F_3 only up to
  8 variables. So hs = 3 cases are thin (K_4-type instances mostly excluded).

### Verdict

Lines 1 to 80: second AI audit: no gap found (pass 2). Not PROVEN (no independent human review). One citation note
appended to the proof file. Nothing appended to the shared files. A later pass should look at: nothing specific;
an exact S_{d-k,1^k} for k >= 2 needs a SAT solver.

## Pass 2 of lines 141 to 232 (rounds 532 to 540; R094): 2026-12-20 (recurring audit session, run 317, checklist item 26c-21b)

Audited file: blob ec2bf21b31 (lines 141 to 232 unchanged since pass 1). Scope: lines 141 to 232 read again line by
line; R094 (upper bound, induction, Corollary), round 537 item 2, round 539 items (i) to (iv), round 540 items 1, 2
rederived. Different angle from pass 1: (1) an exact test of R094 where sr(T3) = 3 (pass 1 reached sr <= 2 only),
by a decision procedure for "partition rank <= 2" written and proved by the auditor; (2) the cited paper of Blaeser
et al., through a fetch agent (machine report; the auditor did not see the text). NOT checked: the author's SAT
data (rounds 532, 535, 536, 537, 538, 540 item 3); k >= 2 at sr = 3; fields other than F_2 at sr = 3.

### Findings

- R094, upper bound: OK (C_k is linear in T3; three lifts, each one partition term).
- R094, lower bound: OK. Rederived: K has dimension m >= n - t; v in K equal to 1 on an information set I, so
  |supp v| >= m (also when K = 0: v = 0, S empty, and the bound reads prk(C_{k-1}(T3)) <= n <= t <= r); a bad
  term contracts to l_i(v) R_i = 0; a good term to a product over the same bipartition minus w^k, both blocks
  non-empty; C_k(T3) contracts to C_{k-1}(T3 diag_z(v)); the map z_c -> v_c^{-1} z_c (c in S), z_c -> 0 (c not in
  S) on the z factor sends it to C_{k-1}(T3|_S) and does not increase partition rank; C_{k-1} is additive over the
  z-layers and a single layer is one partition term. Total (r - t) + (n - |S|) <= r. The induction keeps T3 fixed.
- Round 540 item 1: OK (the (1,1,1,1)-part of G H is the sum of G^alpha H^(1-alpha) over alpha in {0,1}^4 with
  |alpha| = deg G; at most 6 products, each across a bipartition). Item 2: correct description of an obstacle.
- Citation, MINOR. The file quotes "Blaeser et al. (SODA 2021) Theorem 1.4 / 5.1", "Section 5", "Lemma 5.3". In
  arXiv:1911.02534v1, as reported by the fetch agent, the slice rank hardness is in Section 8.1 without a
  numbered theorem (introduction, read verbatim by the agent: Problem 1 is posed for T in F^n x F^n x F^n with
  no hypothesis on F; reduction from bom-SAT, "every variable occurs exactly thrice, once in a 3-clause and
  twice in 2-clauses"; the labelling is Lemma 8.3; Tao-Sawin for antichain edge sets). Lemmas 8.1 to 8.3 and the
  gadget (18 literal nodes, 18 free nodes, 18 local edges, cover 9 per variable) were NOT read verbatim by the
  agent (model summary only). The agent found characteristic 0 only in Theorem 8.9 (minrank). So the numbering
  "5.x" is presumably that of the SODA version (not seen), and the field-independence quoted in round 539 is
  supported by the problem statement and the introduction, not yet by a verbatim reading of Section 8.1. Note
  appended to the proof file.

### Decision procedure used in the test (auditor)

For a 4-tensor X (a multilinear form on V_1 x ... x V_4), prk(X) <= 2 iff one of:
(a) prk(X) <= 1, i.e. one of the 7 flattenings has rank <= 1;
(b) for some group g and some hyperplane H of V_g, the restriction X|_H (group g restricted to H) has prk <= 1.
    Proof: if X = l(x_g) R + P then X|_{ker l} = P|_{ker l}. Conversely if X|_H = P, a product across a
    bipartition, extend P to V_g through a projection V_g -> H; the extension is a product across the same
    bipartition and X - P~ vanishes for x_g in H, hence equals l(x_g) R with ker l = H;
(c) both terms have 2|2 splits: the same split iff that flattening has rank <= 2; different splits s1, s2 iff for
    some A, B the s2-flattening of X - A (x)_{s1} B has rank <= 1 (2^18 pairs over F_2 in format 3^4).
The same argument with (a), (b) decides slice rank <= 2 of a 3-tensor (every slice term has a singleton block).

### Tests

    gcc -O2 -o audit_r538 audits/scripts/audit_r538_copy_sr3_pass2.c ; ./audit_r538 6000 7 6000      (37 s)
      control 1: planted two-term tensors, 28 type pairs x 20: 560 of 560 accepted (prk exactly 2: 466)
      control 2: round 536 item 1 support (slice cover 3): prk = 2
      control 3: sum_c x_c y_c z_c w_c: prk = 3 (3 means >= 3)
      control 4: 50 uniformly random 3x3x3x3 tensors: prk >= 3 in 50
      R094, k = 1, 6000 tensors T3 of format 3x3x3 over F_2: (sr, prk(C_1)) counts: (1,1) x 354 (2,2) x 2380
        (3,3) x 3266; mismatches 0
  The 6000 tensors: dense random, sparse random (3 to 9 cells), Hadamard shape l(z) o R plus one cell, sums of
  three random slice terms (a quarter each). Control 2 also confirms the F_2 claim of round 536 item 1 (prk = 2
  exactly). Limits: F_2 only; k = 1 only; a sample, not all 2^27 tensors.

### Verdict

Lines 141 to 232: R094 and its Corollary: second AI audit: no gap found (pass 2). Not PROVEN (no independent
human review). The Corollary remains conditional on the field-independence of the slice rank hardness of Blaeser
et al., now supported by a machine report of the introduction of the arXiv version only. A later pass should
look at: Section 8.1 of arXiv:1911.02534 verbatim (a human, or a fetch of the middle of the PDF); k = 2 at sr = 3.

## Pass 2 of lines 233 to 336 (rounds 541 to 550; R095 to R098): 2026-12-20 (run 317, checklist item 26c-21c)

Audited file: blob ec2bf21b31 (lines 233 to 336 unchanged since run 163; the auditor revision of run 163 at the end
of the file was not reread in full). Scope, exactly: all of lines 233 to 336 read once in this run. Rederived by
hand: R096 (including the lead-set claim) and R097 with its audit of round 548. Reread and checked, not rederived
from scratch: gap lemma and copy-cycle gap of R095, degeneration lemma of R098 and round 550. Rounds 543, 544 and
the literature sentences: read only. New test: R097 at d = 4, n = 3 with slice cover 3 (pass 1 had 2x2x2x2 only).
NOT checked: all SAT data of rounds 541 to 550; Feige, Karam, Sawin-Tao, AKZ in the originals.

### Findings

- R096: OK. The claim Lead(V_1 (x) F + F (x) V_2) = L0 = P_1 x [n] U [n] x P_2 holds: Lead is monotone, so the
  lead set contains Lead(V_1 (x) F) = P_1 x [n] (x_1-major lex: the top row index of sum_j v_j (x) e_j is the
  largest lead of the v_j) and [n] x P_2, and dim = n |P_1| + n |P_2| - |P_1| |P_2| = |L0|. The rest as in pass 1.
- R097: OK. psi(c0) = lambda_c0 + sum_{c < c0} lambda_c psi^(c)(c0) (sum over c not in P), so lambda can be chosen
  in increasing order; x_d is taken outside the three projected coordinates; no cancellation in the contraction by
  injectivity; slices of supp T' lift; total (r - r_d) + |P| <= r. Round 548 item 4 covers the inherited hypothesis.
- R095 (gap lemma, copy-cycle gap, arithmetic) and R098 (degeneration lemma, R098 chain): nothing new against
  pass 1; the false sentence of round 542 and notes N1 to N3 of run 163 stand as recorded.
- Citation: same MINOR as in the section above (BILPS numbering; "Lemma 8.1" of round 543 agrees with the arXiv
  numbering as reported; "Section 5", "Lemma 5.3" of round 541 do not).

### Tests

    same program, second part (output of the run above):
      R097, d = 4, n = 3, 6000 supports with injective antichain 3-projection: (min(sc,3), min(prk,3)) counts:
        (1,1) x 1417 (2,2) x 3875 (3,3) x 708; mismatches 0
      control 5: antichain 3-projection, repeated triples allowed: prk < sc in 6 of 400
      control 6: example of round 548: sc = 2, prk = 1
  Supports of 2 to 7 points over F_2 (coefficients 1), the three projected coordinates chosen at random among the
  four. Control 5 reproduces the sharpness claim of round 548 (injectivity cannot be dropped). Limits: F_2, d = 4,
  n = 3, covers compared up to 3.

### Verdict

Lines 233 to 336: R095 to R098: second AI audit: no gap found (pass 2; scope as stated, lighter than pass 1 for
R095 and R098). Not PROVEN. A later pass should look at: R095's gap lemma on an instance with minUnsat >= 2
(open since pass 1); Feige / Sawin-Tao / Karam / AKZ in the originals.

## Pass 2 of lines 337 to 402 (rounds 551 to 560; R099 to R102): 2026-12-20 (run 318, checklist item 26c-21d)

Audited file: blob d33359aba6 (lines 337 to 402 unchanged since pass 1 of run 163). Scope, exactly: all of lines 337
to 402 read once in this run. Rederived by hand: the factor-2 lemma of round 553 (s-linear coefficient, lead set P,
count |A| + 2|B| + |P|), the reductions of R100 and R101 (items (a), (b), (c) and audit items of round 558), the
arithmetic of the constants. Reread, not rederived: R099 (the sharpening N5 of run 163 was reread and is correct),
R102. New angle: the value sr(T_G) = VC(G) decided EXACTLY over F_2 (pass 1 tested only the combinatorial side
sc = VC and relied on Sawin-Tao). NOT checked: the three cited hardness statements (a web fetch of
arXiv:1612.00156 and arXiv:1502.03316 through a fetch agent was refused in this run: nothing was read); SAT data of
rounds 551, 552, 554; rounds 551 (idea (a)), 554, 560 (plan) contain no claim.

### Findings

- E318 (ERROR in a remark, round 557, statement of R101): '53/52 < 100/99 is smaller, so the NP constant stays
  100/99 for all d >= 3' is false arithmetic (53/52 = 1.0192 > 100/99 = 1.0101). The theorem is not affected; its
  first NP clause (53/52 - eps for d >= 4, 4-regular graphs, Brooks 4-colouring, K_5 components removed) is the
  stronger one and was discarded by the remark. Registry row R101 and the paper state 100/99 for every d (true,
  weaker). Annotated in the proof file; Auditor revision of run 318. Pass 1 (run 163) did not notice this.
- Factor-2 lemma: OK. With w := psi s, an A-product L H has s-linear coefficient L_0 H_1 because psi kills the
  w-part of L; a B-product gives G_0 l_{H'} + l_G H'_0; all four are (linear form in x) times (quadric in x);
  f_psi has support the projection of {t : psi(t_4) != 0} (injectivity: no cancellation), an antichain; cover by
  |A| + 2|B| slices, lifted, plus |P| = dim V <= |A| slices {w = a}: sc(Z) <= 2|A| + 2|B|.
- R100, R101 (a), (b), (c): OK as in pass 1. In (b) the three cases of the non-closing pair (endpoint pair, endpoint
  plus private, two privates) each determine the edge.
- R102: OK conditional on the quoted Corollary 15 (for partition rank d >= 4 is automatic once D >= 3).
- M4 of run 163 (K_4 components) stands; the same remark is needed for K_5 in the 4-regular case (in E318).

### Tests

    python3 audits/scripts/audit_slice_strength_fq_r551_572_pass2.py        (1.4 s)

      TA  triangle dims [2, 2, 2]  VC = 2, exact sr over F_2 = 2
      TA  C5       dims [3, 3, 4]  VC = 3, exact sr over F_2 = 3
      TA  control: all-ones 2x2x2 tensor: slice cover 2, exact sr = 1 (the decision procedure sees cancellation)
      TA  R100: exact sr_F2(T_G) = VC(G) on 60 random 3-coloured graphs, VC distribution [(1, 11), (2, 27), (3, 20), (4, 2)]

  Method: sr(T) = min over all pairs of subspaces (U1, U2) of codim U1 + codim U2 + dim span{T(u1, u2, .)}; all
  subspaces of the two smallest factors enumerated (dimensions at most 4 and 5). Limits: F_2 only, small graphs
  (classes of size at most 3), d = 3 only; R101 at d = 4 and R099 not retested in this run.

### Verdict

Lines 337 to 402: R099, R100, R101, R102, factor-2 lemma: second AI audit: no gap found (pass 2; R100 to R102
conditional on the quoted vertex-cover theorems, still not read). One ERROR in a remark (E318, false inequality
53/52 < 100/99; consequence: the NP constant for d >= 4 is 53/52, not 100/99). Not PROVEN. A later pass should look
at: the Chlebik-Chlebikova constants and arXiv:1612.00156 / arXiv:1502.03316 in the originals (needs a human or a
working fetch); exact prk = VC at d = 4 on graph tensors.

## Pass 2 of lines 403 to 497 (rounds 561 to 572; R103 to R106): 2026-12-20 (run 318, checklist item 26c-21e)

Audited file: blob d33359aba6 before the auditor revision of run 318 (lines 403 to 497 unchanged since run 164,
including its two bracketed annotations). Scope, exactly: all of lines 403 to 497 read once in this run, and the
Auditor revision of run 164 (G1, G2, N6, M5 to M7) reread. Rederived by hand: R103 (round 567), R104 and its
Corollary with G1, the restriction-of-scalars lemma and the inequality in the proof of R105, R106 (round 571, both
bounds), round 572 lower bound, and N6 line by line (this note had never had a second reading). Read only, not
rederived: rounds 561 to 566 (conditional lemma, examples, conjectures, literature). New angle: R104 and N6 tested
against counts of Z(F_q) taken from the definition, including F_4 and F_5 (pass 1 compared the stratum formula
with brute force for q = 2, 3 only and never tested the stated bounds of N6). NOT checked: KMZ Theorems 1 and 3.1,
Nemhauser-Trotter, the vertex-cover sources in the originals; scripts r561 to r572 (SAT, Groebner) not re-run.

### Findings

- R103: OK. On S_{A,B} each f_w is a linear form in private variables that occur nowhere else, with coefficients
  among the nonvanishing x_u, y_v; codimension |A| + |B| + |W(A,B)|, minimum VC(G). Characteristic free.
- R104: OK (each stratum term <= q^(N - VC), at most 2^(n12) strata, one term >= (1 - 1/q)^(n12) q^(N - VC)).
  Corollary: OK for 100/99 and 4/3 with G1; G2 (the clause 'c < 1.36' for 3-tensors) is still an OPEN GAP and
  is still annotated in the Corollary and in R105. Nothing new was found that would close it.
- G1 (run 164) reread: VC(G) = |V_1| + VC(G[V_half]), VC(H) >= |V(H)|/2, gap preserved: OK.
- Restriction of scalars and the proof of R105: a nonzero F_Q-linear functional is onto F_Q, so its trace is
  nonzero; AR_q(T') = m AR_Q(T); the two displayed bounds are m times those of R104: OK.
- R106, round 571: OK. Upper bound: with a minimum cover no w in C cap V_d has L(w) empty (M6); a surviving edge
  at w has a private coordinate in groups 1..d-1 because d - 2 >= 1. Lower bound charging: OK.
- N6 (auditor note of run 164): OK. Piece count (the map p_e -> m_e is a bijection of F_q^*, one p_e per surviving
  edge, a_k counts k-tuples of units with sum zero); a_k <= (q-1)^(k-1) for k >= 2 (the last unit is determined);
  a_k >= (q-1)^k / (2q) for q >= 3, k >= 2 (worst case k = 3: factor 1 - 1/(q-1)^2 >= 3/4); N <= |V| + (d-2)|E|.
  The stated two-sided bound follows. With E318 of this run the order-4 instances also give 53/52 for analytic
  rank of 4-tensors by the same note (4-regular: N <= (2 + 2 * 4) VC), conditional as there.
- Round 572: Q(T_G) >= nu(G) and nu <= Q <= VC <= 2 nu: OK given KMZ Theorem 1 as quoted.
- Round 570 consequence line ('NP-hard within 100/99 - eps (1.36 - eps for large d)' for GR_d): true; by E318 the
  constant is 53/52 for d >= 4.

### Tests

    python3 audits/scripts/audit_slice_strength_fq_r551_572_pass2.py        (same run, second part)

      TB  d = 3, q = 2:  40 instances, bounds hold; smallest slack below 1.415, above 2.322
      TB  d = 3, q = 3:  40 instances, bounds hold; smallest slack below 0.797, above 0.921
      TB  d = 3, q = 4:  38 instances, bounds hold; smallest slack below 0.596, above 0.539
      TB  d = 3, q = 5:  28 instances, bounds hold; smallest slack below 0.496, above 0.370
      TB  d = 4, q = 3:  40 instances, bounds hold; smallest slack below 2.425, above 2.914
      TB  d = 4, q = 4:  33 instances, bounds hold; smallest slack below 1.791, above 1.865
      TB  d = 4, q = 5:  13 instances, bounds hold; smallest slack below 1.476, above 1.383
      TB  R104 (d = 3) and N6 (d = 4) bounds confirmed by brute-force counts of Z(F_q); |Z| <= 2^N q^(N-VC) in all

  Honest reading of TB: the instances are tiny (N <= 9) and the bounds are loose there (slack never below 0.37),
  so the test would catch a wrong normalisation or a wrong VC, not a small error in a constant. The inequality
  |Z| <= 2^N q^(N - VC) is the lower-bound half of R103 / R106 in counting form and is the sharper check.

### Verdict

Lines 403 to 497: R103, R104 (bounds), R105 for 100/99 and 4/3 (with G1), R106, N6: second AI audit: no gap found
(pass 2). G2 unchanged: second AI audit: OPEN GAP for the clause 'c < 1.36' at order 3 (missing: NP-hardness of
vertex cover within 1.36 - eps on 3-colourable graphs with the colouring given). Not PROVEN. A later pass should
look at: KMZ and Nemhauser-Trotter in the originals; the registry rows R104, R105 still carry the 1.36 clause.

## Pass 2 of lines 498 to 538 (rounds 573 to 579; R107 to R109): 2026-12-20 (run 319, checklist item 26c-21f)

Audited file: blob 7c074ec505 before the auditor revision of run 319 (lines 498 to 538 unchanged since run 164,
including its bracketed annotation in the upper-bound step of R107). Scope, exactly: all of lines 498 to 538 read
once in this run; G3, M8, M9 of the second Auditor revision of run 164 reread. Rederived by hand: the piece
analysis, the lower bound and the iterated upper bound of R107; R109; the semicontinuity argument and R108; the
zero set and the count of F038; the valuation argument and the slice cover of round 579. Read only: round 573
(SAT data, F037), the coverage statistics of rounds 577, 578, the n = 4 gap supports. Also read:
papers/partition_rank_hardness.tex lines 220 to 230 (Theorem R107 there). NOT checked: KMZ Lemma 5.5 and
Theorem 3.2, Sawin-Tao; scripts experiments/s22/r573 to r579 not re-run.

### Findings

- R107, piece analysis: OK. At a non-private c at most one edge lacks a private x- or y-coordinate; for
  |L(c)| >= 2 solve f_c = 0 for a private coordinate p of a surviving edge; p != 0 is the condition 'sum of the
  other surviving terms != 0', a nonzero polynomial (distinct edges at c have distinct (x, y) pairs) in variables
  that are not solved for at any vertex (a solved coordinate lies in one edge, hence at one z-vertex). The piece
  is a nonempty open subset of a graph over a torus; codimension |S| + #{c : |L(c)| >= 2}.
  New in pass 2: the same analysis gives the number of F_q-points of every piece exactly (formula in the script
  header: A_k, B_k = number of k-tuples of units with sum 0, resp. a fixed unit). The sum over all exact zero
  sets equals |Z(F_q)| counted from the definition in all 480 tested (instance, q) pairs, with random nonzero
  coefficients, so the count does not depend on the coefficients, as the proof predicts. The degree of the count
  polynomial is N - VC(H) in all 120 instances: this is R107 / R109 in counting form, independent of the
  upper-bound recipe.
- R107, lower bound (with M8) and upper bound (with G3): OK. Every treated z-vertex lies in the cover and is
  treated once.
- Paper, Theorem R107: the proof sketch there says 'a minimum cover without private vertices (adjusted where
  |L(c)| = 1) gives a nonempty piece'. This wording does not exclude the iteration and is acceptable for a
  sketch; a full version should say that the adjustment is repeated until no c has |L(c)| = 1 (G3). No edit.
- Round 576 audit list: OK. F038: Z = pairs of parallel vectors, dim 4, GR = 2 < 3 = sc; count
  p^4 + p^3 - p also at p = 2.
- R108: OK. {c : GR(T_c) <= r} is closed (fibres are cones), so GR_gen is the maximum over all coefficient
  vectors including those with zeros.
- R109: OK; property (P) is exactly what the piece analysis uses (60 instances of class W in PA).
- Round 579: OK; cover 3 (the slices x = 0, y = 0 cover five of the six cells); count 4p^3 - 3p^2 also at
  p = 2, 7.

### Tests

    python3 audits/scripts/audit_slice_strength_fq_r573_583_pass2.py        (2 s; PA, PB)

      PA  exact count of Z(F_q) = sum over exact zero sets of the piece counts: 60 matching-class and 60 class-W instances, 480 (instance, q) pairs with q in {2,3,5,7}, all equal; degree of the count polynomial = N - VC(H) in all 120
          instances with an edge private in x and y: 77; fully private edge: 38; a z-vertex of degree >= 3: 55
      PB  F038: |Z(F_p)| = p^4 + p^3 - p; plane a+b+c = 2: |Z(F_p)| = 4p^3 - 3p^2, slice cover 3: ok for p = 2, 3, 5, 7

  Limits of PA: at most 5 x-coordinates and 10 x- and y-coordinates; prime fields only (F_4 not tested); the
  degree is read off at one large q from the formula, which PA validates only at q <= 7.

### Verdict

Lines 498 to 538: R107, R109: second AI audit: gap repaired (G3 of run 164; pass 2 found nothing further). F038,
R108, round 579: second AI audit: no gap found (pass 2). Not PROVEN. A later pass should look at: KMZ Lemma 5.5
and Theorem 3.2 in the original; the n = 4 gap supports; F_4.

## Pass 2 of lines 539 to 588 (rounds 580 to 583; R110 to R112): 2026-12-20 (run 319, checklist item 26c-21g)

Audited file: same blob 7c074ec505 (lines 539 to 588 unchanged since run 165, including its three bracketed
annotations). Scope, exactly: all of lines 539 to 588 read once in this run; N1, N2 of the Auditor revision of
run 165 reread. Rederived by hand: the labels, (a), (c), (d) of the example; the squeeze of R111; the direct-sum
decomposition, additivity and digit argument of R112; the cycle formula; the lemma of round 583. Read only: the
data lines (r580_asym, r580_small, r582_sq, r583_prod). NOT checked: Strassen Str91 Lemma 5.1 / Prop 5.4,
Christandl-Vrana-Zuiddam Thm 4.4 / Cor 4.5, the Tao-Sawin entropy bound, KMZ, arXiv:2105.08394 (no fetch was
attempted in this run; earlier runs were refused). R110 (i) and R111 remain conditional on them.

### Findings

- M1 (MINOR, new). h*(G), Q~(T_G) and SR(T_G (x) T_G) depend on the proper 3-colouring used to build T_G and not on
  G alone. Path with 4 edges: h* = 3/2 (colouring of the example) against 1 (2-colouring); C_6: log2 3 + 1/3
  against log2 3; slice covers of the squares 6 against 4 and 12 against 9. Both values in each pair are exact
  (a part with two, resp. three, used indices bounds the entropy; the uniform distribution attains it). No
  theorem is affected: R110 to R112 are statements about tensors. The graph-only data lines and the registry
  sentence 'h*(C_{3k}) = log2 k + h(1/3)' are for the colouring i -> i mod 3. Annotated in round 580; M1 of the
  Auditor revision of run 319. Registry not edited (MINOR).
- Example T: labels sum to 0 on the four cells and are injective per part; (a), (c), (d): OK.
- R111: OK as a squeeze, conditional on the three citations.
- R112: OK. (A (+) <m>)^(x)n = direct sum over j of binom(n,j) m^(n-j) copies of A^(x)j; binom(n,j) R(A^j) <=
  2^n N^n < m; the terms with j >= 2 sum to at most m^(n-1) - 1, so floor(R / m^(n-1)) = m + n VC(G). GR additive
  (product of zero sets), SR additive here already as a covering number. New test: A = triangle tensor.
- Cycle formula: OK for the cyclic colouring (see M1).
- Lemma of round 583 and the bound SR(T_G (x) T_H) >= max(VC nu): OK; tested with N2 on 63 pairs.

### Tests

    python3 audits/scripts/audit_slice_strength_fq_r573_583_pass2.py        (PC, PD)

      PC  path with 4 edges: h* = 3/2 for the colouring (0,1,2,0,1) of round 580, h* = 1 for the 2-colouring (Q~ = 2.83 against 2); C_6: 2^h* = 3.7798 cyclic, exactly 3 for the 2-colouring
          covers: sc(path4) = 2, 2;  sc(path4 squared) = 6 (cyclic), 4 (2-colouring);  sc(C6 squared) = 12, 9
      PD  R112, A = triangle tensor (sc 2, sc of the square 3): sc((A + <m>)^2) = m^2 + 4m + 3: m = 1: 8; m = 2: 15; m = 3: 24
          product lemma: max(VC nu) <= sc(T_G x T_H) <= min(VC |E|) on 63 pairs of coloured graph tensors (lower bound attained in 44)

  PC evaluates entropies of the uniform distribution only; the upper bounds are the hand arguments above.

### Verdict

Lines 539 to 588: R110, R111 (conditional on Strassen / CVZ, Tao-Sawin, KMZ, not read), R112, lemma of round 583:
second AI audit: no gap found (pass 2); one MINOR (M1). Not PROVEN. A later pass should look at: the cited
theorems in the originals (needs a human or a working fetch); the random-graph ranges of r580_asym.

## Audit pass of run 320 (2026-12-20), pass 2: lines 589 to 634 (rounds 584 to 588, row 26c-21h) and lines 635 to 665 (rounds 589 to 591, row 26c-21i)

Audited blob: 8a139bd0f5 (HEAD 52a8dba, an auditor commit; no research commit on the file since pass 1 of these lines).
Angle: the two items that pass 1 named as not done: the SAT data behind R113 (c) and R138 (replaced here by an
exhaustive search of my own), and a point count for R116 with psi < 2 VC. All lines read again; R113, R114 (i),
(ii), (iv) with G1, R115 bound, the singular-locus lemma, R116, R117 rederived by hand without consulting pass 1.
Also read: papers/partition_rank_hardness.tex Theorems R116, R117 (statements and proofs, lines 203 to 208 and
299 to 304).
NOT done: the cited hardness theorems (fetch of arXiv:1105.4175 refused: permission not answered); R113 (c) at
r = 5 beyond the single R138 instance (a census of two support triples, 65 536 cases, was stopped unfinished after about 200 s and
a census of all triples not in 420 s: no information); round 584 SAT data (Q_F2 of graph tensors, 2W, 3W, the 25
supports 4x4x4); round 587, 588 data over F_3, F_5; F040; exact strength of any f_H; fields other than F_2 for
subrank.

### Findings

- R113 reformulation: both directions rederived. A restriction of A (+) W is (restriction of A) + (restriction of
  W), no cross terms; (L) for A = <r> - S gives Q(A) >= r - 1; conversely Q(A) >= Q(S1) = Q(<r> - S2). OK.
  (a), (b): OK (pass 1 tests not repeated). (c): data, now reproduced and extended (P1): r = 3 all 512, r = 4 all
  245 760 cases over F_2. OK.
- Annotation of run 165 '(L) is false over F_2 by R138': confirmed without SAT: Q_F2(A) = 3 exactly (P1 (iii)).
  The identity S + A = <5> and Q(W (+) A) = 5 belong to row of round 648 and were audited in run 170.
- Round 586 (r = 3), round 587 algebra: reread, nothing new. Round 588 data: not re-run.
- R114: (i), (ii), (iv) and the repaired prk step (GR_D <= prk <= sr): rederived, OK. NP factor at k = 3 is
  2/3 (annotated in run 165). Sources unread.
- R115: exact count sum over covers of (q-1)^(N-|Z|); bounds follow. OK. Corollary: status unchanged (OPEN GAP in
  the original form; G1 (a), (b)).
- Lemma (singular locus): d(sum g_i h_i) in (g, h); V(g, h) is nonempty of codimension <= 2r and lies in
  V(grad f). OK in every characteristic (no Euler identity needed).
- R116: upper bound (assign every edge to one cover vertex), stratification, disjointness of the z-equations,
  psi in [max(VC, 2 nu), 2 VC]: OK. New test with psi < 2 VC (P2). Paper Theorem R116: same statement and proof;
  the paper's 'nontrivial for D >= 7 (NP) and D >= 6 (UG)' in Theorem R117 agrees with M1 of run 166.
- R117: GR_D <= prk <= sr; closedness with the cone argument N2 of run 166: OK. The paper proof of R117 says
  'closed by upper semicontinuity of fibre dimension' without the cone remark (MINOR, already recorded as N2; not
  edited in the paper).
- No GAP, no ERROR, no new MINOR.

### Tests

    gcc -O2 -o sub audits/scripts/audit_r585_r648_subrank_exact_pass2.c && ./sub          (1.7 s)
      control: <2> in 4x4x4, Q >= 3 ? 0 (expected 0)
      control: <4>, Q >= 3 ? 1 (expected 1)
      control: <3> in 5x5x5, Q >= 4 ? 0 (expected 0)
      control: <4> in 5x5x5, Q >= 4 ? 1 (expected 1)
      control: W in 3x3x3 (Q = 1), Q >= 2 ? 0 (expected 0)
      R113 (c), r = 3, singleton supports: 512 cases, Q >= 2 in 512, witness check failures 0
      R113 (c), r = 4, all 60 disjoint support triples: 245760 cases, Q >= 3 in 245760, witness check failures 0
      R138 tensor A = <5> + S mod 2: 25 cells; Q >= 4 ? 0 (R138 claims 0)
      R138 tensor: Q >= 3 by deleting indices (0, 0, 0): yes
    ./sub r5      (optional r = 5 census of two support triples: stopped unfinished after about 200 s; no output, no information)

    python3 audits/scripts/audit_r590_psi_lt_2vc_pass2.py                                  (6 s)
      R116 stratification on instances with psi < 2 VC: 40 (hypergraph, p) cases, mismatches 0
      (VC, psi) histogram: [((2, 3), 40)]

### Verdict

Lines 589 to 634: R113 (equivalence, (a), (b)), round 586 (r = 3), R114 (with G1 of run 165): second AI audit: no
gap found (pass 2). Lines 635 to 665: R115 bound, R116, R117: second AI audit: no gap found (pass 2); Corollary of
R115 unchanged (repaired forms (a), (b); original form OPEN GAP). Not PROVEN. A later pass should look at: the
vertex-cover hardness sources (needs a human or a working fetch); R113 (c) census at r = 5 (how many instances
besides R138 fail; needs a faster search or about an hour of CPU); subrank of the R138 tensor over F_3.


## Audit pass of run 321 (2026-12-20), pass 2: lines 666 to 716 (rounds 593 to 599, row 26c-21j) and lines 717 to 789 (rounds 600 to 610, row 26c-21k)

Audited blob: 1dc0967ad3 (HEAD 8c9dd81, an auditor commit; no research commit on the file since pass 1 of these
lines). Angle: every hand statement rederived before rereading the pass 1 notes; the items pass 1 named for a
later pass (C594 beyond 2 x 2 x 2; a second reader for G2; R119 by machine) done by new programs written from
the statements:
- audits/scripts/audit_r594_chow_2x2x3_pass2.c (gcc -O2; 30 s)
- audits/scripts/audit_r596_r610_pass2.py (python3; 5 s)

NOT done: the cited sources (Hazan-Safra-Schwartz, Kann, Karp, Aharoni; pass 1 looked up Hazan-Safra-Schwartz
only); the SAT / z3 data r594 to r601, r606 were not re-run (partly replaced by the exhaustive counts below);
C594 on 2 x 3 x 3 (2^18 tensors, 2.8 million products: not attempted); R122 by machine; round 609 (2), (3) by
machine (hand only); Q of the 8-edge example by machine (hand only, G1); rounds 594, 595, 604, 605 are
assessments and were only read.

### Row 26c-21j, lines 666 to 716

- Round 593, sandwich R/6 <= Chow <= R: rederived (a rank-one term is a product of three block forms; the
  block-trilinear part of l1 l2 l3 is a 3 x 3 permanent, six rank-one terms). OK.
- Round 596, Glynn on the transpose: perm(M) = (1/4) sum_{delta, delta_1 = 1} (prod delta) prod_k (sum_j delta_j
  M_jk); each of the four terms is rank one with factor k in block k. Test T1: exact on 500 integer matrices. OK.
- Round 597, derivative bound: the mixed second derivative in two different variables of l1 l2 l3 is a
  combination of l1, l2, l3 in every characteristic (only mixed derivatives across blocks are needed, so no
  factor 2 appears); conciseness gives a space of dimension n1 + n2 + n3. OK.
- R118: rederived (contract the last factor with a functional with nonzero coordinates). Corollary (a): rank
  <= term rank. OK.
- F045 (C598 false outside characteristic 2): support of F[Z/2] is pairwise intersecting, Q = 2 by the two
  idempotents, local algebra over F_2. OK.
- Round 599 reformulation: both directions. 'every proper extension of P inside [2]^3 has nu = 2': each element
  outside P is the complement of an element of P. OK.
- P1 (auditor data, C594; no claim changed). Chow(f_T) = R(T) for ALL 4095 nonzero 2 x 2 x 3 tensors over F_2,
  formal polynomial identities, no solver: the 349 504 products of three nonzero linear forms in seven variables
  are pairwise distinct; 63 tensors have R = Chow = 1, 1050 have R = Chow = 2, and the remaining 2982 have R = 3
  and Chow >= 3 (no sum of two products), hence Chow = 3. No tensor of this format has rank 4 over F_2, so the
  undecided case 'Chow <= 3 with R = 4' does not occur. Output:
      products of three linear forms: 349504, distinct: 349504
      R = 1, Chow = 1: 63 tensors
      R = 2, Chow = 2: 1050 tensors
      R = 3, Chow >= 3: 2982 tensors
      violations of 'Chow = R for R <= 3, Chow >= 3 for R >= 4': 0
- P2 (auditor data, C597 / R119 at the smallest case over F_3). Through the reformulation of round 599,
  exhaustively over all choices of the six vectors u in F_3^2 (up to sign, which does not change the span):
  for none of the 16 maximal pairwise intersecting supports of [2]^3 (every intersecting support lies in one)
  are e_1^{(x)3} and e_2^{(x)3} both in the span of the edge tensors. So Q_{F_3}(T_H) = 1 for every H in [2]^3
  with nu(H) = 1 (pass 1 had F_2 for all 80 supports and F_3 for the parity configuration only). Control: the
  routine finds solutions for the support {000, 111}. Test T6.

Verdict (pass 2). R118 with corollary (a), the sandwiches and bounds of rounds 593, 596, 597, F045 and the
reformulation of round 599: second AI audit: no gap found. C594 stays a conjecture (now with exhaustive data
for 2 x 2 x 2 and 2 x 2 x 3 over F_2). Not PROVEN.

### Row 26c-21k, lines 717 to 789

- R119: expansion rederived (summing over sigma_f gives the determinant of the q x q matrix of the chosen
  columns of A_f; an alternating polynomial identity, valid in characteristic 2). Test T2: over Z, the direct
  evaluation of Det on (A_1 x ... x A_k x C) T equals the expansion on 152 random restrictions (k = 2, 3;
  q = 2, 3), Det = 0 on the 38 of them with m(T) < q, Det(<q>) = 1. Corollary 1: support elements pairwise
  distinct in the k vertex coordinates are exactly matchings. Corollary 2: conditional on the quoted theorems.
- R120: restated from R119, R114, R117 (not re-audited here), Aharoni, truncated projective planes. OK.
- R121 (a): the composed polynomial is identically zero when m(T) < q (every term has a zero coefficient or a
  determinant with a repeated column), so it vanishes over every extension field and on closures. OK.
  (b): (H + M_m)^{(x)n} is the disjoint union over subsets of coordinates; m > 2^n |E|^n makes every
  binom(n,j) nu(H^{(x)j}) a base-m digit. Test T4: nu((H + M_m)^{(x)2}) = m^2 + 2 m nu(H) + nu(H x H) by exact
  matching on 50 cases. OK.
  (c) with the repair G2 of run 167: SECOND READING of G2, done before rereading it in detail. Upper bound:
  uniform distribution on a matching, injectivity of each part projection, subadditivity, concavity: OK.
  Lower bound: the part-f projection T -> T_f is onto (its image is nonempty and S_n-invariant, S_n transitive
  on T_f), fibres of equal size; maximality of M inside T gives T inside the union of k |M| fibres; type class
  size bound; supermultiplicativity (a product of matchings is a matching) and Fekete; density of rational P.
  Every step holds; no gap found in G2. Tests T5a (nu(H) <= 2^h, nu(H x H) <= 2^{2h} on 13 hypergraphs with h
  replaced by a lower estimate attained by an explicit P, which can only produce false alarms; none) and T5b
  (equal fibres, |M| >= min_f |T_f| / k on 210 random maximal matchings in 7 type classes; smallest value of
  k |M| / min_f |T_f| is 1.5). The parity configuration has nu(H x H) = 4 as stated in G2.
- Round 601, 608: the 8-edge example has nu = 3 and m_f = 4 for each of the three free factors (T7). G1 of
  run 167 reread and rederived (rows outside {i, j} of the images of y2, y3 vanish): OK. The invertibility of
  the Y-map follows from conciseness of <4>.
- F048: P(<q>) = 1 and the expansion rederived; test T3: P(<q>) = 1 for all splits (q = 2, 3), P = 0 on all 816
  (restriction, split) pairs without an admissible configuration. The fully permuted sum is zero as a
  polynomial over Z (replace every sigma_f by sigma_f tau with tau odd: P = -P), hence in every
  characteristic; confirmed on 40 random integer arrays.
- Round 609 (2): rederived. Reading note N2: 'restrict each factor of the target to the annihilator' is, in
  the proof, a composition with a corank-one quotient map of the target factor killing the image A v_s of
  the slice vector (not a restriction to a hyperplane of the source); with this reading the image of R dies
  and <q> loses at most one unit per slice (shear so that the killed vector is e_1, then project the other
  factors away from e_1). (3): Gallai-Edmonds count as in pass 1. OK.
- R122: rederived (a rational vector space is not a finite union of proper subspaces). OK, hand only.

Verdict (pass 2). R119 with Corollaries 1 and 2 (conditional on the quoted hardness theorems), R120, R121
(a), (b), F048, the lemma of round 609, R122: second AI audit: no gap found. Round 608 (repair G1) and R121
(c) (repair G2): reread, second AI audit: gap repaired, no gap found in the repairs. Not PROVEN.


## Audit pass 2026-12-20 (run 322), pass 2: lines 790 to 826 (rounds 611 to 617, row 26c-21l)

Audited blob: d39619bed6 (HEAD 52cbb1c; these lines unchanged since run 167). Angle of this pass: R124 by machine, as
asked by run 167, with the reduction rebuilt from the text of round 613 only (no author script read); the rest
reread line by line. Not done: the R123 algorithm itself was not implemented; r611, r613, r615, r617 outputs not
re-run; CGLV Section 2.1 and Chlebik-Chlebikova not opened (the constants 95/94 and 48/47 with exactly two
occurrences agree with what the auditor recalls of that paper, which is not a check).

### Tests

Command: `python3 audits/scripts/audit_r613_oblique_pass2.py` (2 s). Output:

    t0 ok: solver = brute force on 150 supports in [3]^3 (32 orderable); k = 2: orderable iff partial matching on 300 supports in [4]^2
    t1 ok: support antichain-orderable iff formula NAE-satisfiable on 90 formulas (79 satisfiable, 11 not); up to 66 support elements; assignment read off every ordering found
    t2 ok: the position-sum ordering of the completeness proof is an antichain ordering on 79 satisfiable formulas

Command: `python3 audits/scripts/audit_r611_r626_pass2.py` (8 s), line t1:

    t1 ok: g_T of the Q(i) tensor has dimension 4, X-components a I + b J (disc = -4 b^2): test accepts, no regular element diagonalizable over Q

How R124 was encoded: one clause = three fresh pair groups (literal at position f in part f), elements
(p_1, p_2, p_3), (p'_1, p'_2, p'_3), p and p' swapped for a negated literal; consecutive occurrences of a
variable in different parts are linked by the elements (a, b', c), (a', b, c) with a fresh singleton c (this
forces equal orientations); occurrences in the same part go through a fresh pair group in the next part. The
solver has one variable per unordered pair of indices of a part, two clauses per pair of elements, and
transitivity clauses; every ordering it returns is re-verified from the definition, and the assignment read off
the pair groups is checked to be consistent along copies and NAE-satisfying (the soundness direction).

### Findings

- R123. OK over the algebraic closure (M1 of run 167 stands; its example confirmed exactly, t1).
- Round 612. OK. k = 2 statement (partial matching) confirmed by brute force.
- R124. OK. Reduction, soundness and completeness confirmed by machine on small formulas; membership in NP is
  immediate (the orders are the certificate).
- Rounds 614, 615. OK (615 is data, not re-run).
- R125 and split bound. OK conditional on the quoted constants.

### Verdict

Second AI audit: no gap found. Proof file not edited.


## Audit pass 2026-12-20 (run 322), pass 2: lines 827 to 895 (rounds 618 to 626, row 26c-21m)

Audited blob: d39619bed6 (these lines unchanged since run 168). Angle: the quantities that run 168 checked only by hand
(the entropies behind Q~ = 2m and 2k, tau = n on the regular family) by machine, and a line by line rereading.
Not done: G1 of the Auditor revision of run 168 (asymptotic slice rank of tight supports at every order) was NOT
reread in this pass, so R128 still rests on one auditor reading; author scripts r618 to r626 not re-run; no
source opened (Strassen, Sawin-Tao, Aharoni, arXiv:2307.11689).

### Tests

Command: `python3 audits/scripts/audit_r611_r626_pass2.py` (8 s), lines t2 to t4:

    t2 ok: tau = n on 60 3-regular 3-partite hypergraphs (57 with a perfect matching, 3 without); tau <= 2 nu on 300 random 3-partite hypergraphs
    t3 ok: round 625 distribution: H(P_1) = log2(2m) and H(P_f) >= log2(2m) for f = 2, 3, 4 on 40 instances
    t4 ok: round 626 (t <= n - 2): |part 1| = 2k, every part-1 index in a cell, VC(G'') = N0 iff VC(G0) > t, min entropy = log2(2k) on 40 instances (13 with VC(G0) > t)

t3 and t4 build the hypergraphs of rounds 625 and 626 from the text and compute the marginals of the stated
distribution in exact rational arithmetic (entropies in floating point). With the trivial upper bound
min_f H(P_f) <= log2 |part 1| this gives max_P min_f H(P_f) = log2(2m), log2(2k). The 'tau <= 2 nu' line is only
a sanity test of the cited theorem of Aharoni on tiny hypergraphs.

### Findings

- Rounds 618, 620, 621, 622. OK (reread; 620 (3): the preimage of Sing s under a linear map has codimension at
  most codim Sing s, so r <= psi).
- R126. OK conditional on the 'exactly three' 3DM statement (M2 of run 168 stands).
- R127. OK with the annotation of run 168.
- R128. (1), (2) and the final equivalence OK; the order-4 formula is G1 of run 168 (not reread).
- R129. OK with t <= n - 2 (M1 of run 168 stands; t4 uses exactly this hypothesis).

### Verdict

Second AI audit: no gap found (R126, R127, R129); R128: unchanged, second AI audit: gap repaired (run 168).
Proof file not edited.


## Audit pass 2026-12-20 (run 323), pass 2: lines 896 to 939 (rounds 627 to 630, row 26c-21n)

Audited blob: d39619bed6 (HEAD aa5c117; these lines unchanged since run 168). Angle of this pass: the data. Pass 1
had read the outputs r627 to r630 without re-running anything; this pass regenerates the sample, recomputes every
invariant except Q with independent code, takes Q from the stored outputs line by line, and decides Q for the two
F052 tensors by exhaustive search instead of the slice-space argument. Not done: Q itself on the 244 stored cases
(the author's SAT encoding r572_subrank.py needs pysat, absent here; no SAT-free decision was written for formats
4 x 4 x 4 and 5 x 5 x 5); the fit 'GR - L / ln p' of round 630 was not redone (replaced by the ratio test of t5).

### Tests

Command: `python3 audits/scripts/audit_r627_r630_pass2.py` (34 s; compiles audits/scripts/audit_r630_pointcount_pass2.c). Output:

    t1: r627_tight_a.txt   cases  39  Q = nu_ind  39  Q < nu  3  nu_ind < Q 0
    t1: r627_tight_b.txt   cases  24  Q = nu_ind  23  Q < nu  2  nu_ind < Q 1
    t1: r628_a.txt         cases  70  Q = nu_ind  70  Q < nu 13  nu_ind < Q 0
    t1: r628_b.txt         cases 111  Q = nu_ind 111  Q < nu  6  nu_ind < Q 0
    t2: regenerated sample: 231 supports, aligned with the stored outputs (|H|, nu_ind, nu equal line by line)
    t2: (nu_ind, nu, tau) counts: (1,1,1) 14 (1,1,2) 3 (2,2,2) 113 (2,2,3) 21 (2,3,3) 18 (3,3,3) 48 (3,3,4) 5 (3,4,4) 7 (4,4,4) 2
    t2: nu_ind < tau: 54; of them nu_ind = nu < tau: 29, nu_ind < nu = tau: 25
    t2: Q (stored, F_2) < tau: 53; Q = nu_ind: 230 of 231
    t2: F053 case 3 has Q = 3 = tau > nu_ind = 2; H = [(0, 1, 4), (0, 2, 3), (0, 4, 1), (1, 3, 1), (2, 4, 0), (3, 0, 1)]; is the round 628 exception: True
    t2: F053 cases with Q < tau = sr: 24 of 25
    t3: tight: F052 True, second example True, round 628 exception True, all 231 sample supports True; 629 (a) False, 629 (b) False (not claimed tight)
    t3: exception: nu = 3, nu_ind = 2, tau = 3; every 3-matching has (0,4,1) in its box: True; cells in rows a1, a3: [(1, 3, 1), (3, 0, 1)]
    t4: e000+e111+e222+e102          frames A admitting a restriction onto <3>: F_2: 0 of 28; F_3: 0 of 234; F_5: 0 of 3875; F_7: 0 of 26068
    t4: e000+e111+e222+e012          frames A admitting a restriction onto <3>: F_2: 0 of 28; F_3: 0 of 234; F_5: 0 of 3875; F_7: 0 of 26068
    t4: control <3>                  frames A admitting a restriction onto <3>: F_2: 1 of 28; F_3: 1 of 234; F_5: 1 of 3875; F_7: 1 of 26068
    t4: control e000+e111+e222+e001  frames A admitting a restriction onto <3>: F_2: 1 of 28; F_3: 1 of 234; F_5: 1 of 3875; F_7: 1 of 26068
    t4: 629 (a) e000+e111+e001       frames A admitting a restriction onto <2>: F_2: 1 of 3; F_3: 1 of 6; F_5: 1 of 15; F_7: 1 of 28; F_11: 1 of 66
    t4: 629 (b) e000+e111+e001+e110  frames A admitting a restriction onto <2>: F_2: 0 of 3; F_3: 0 of 6; F_5: 0 of 15; F_7: 0 of 28; F_11: 0 of 66
    t5: 25 cases; AR values at p = 7, 11, 13 equal to the stored r630_gr.txt on 25
    t5: range at p = 13: tau = 3: [2.285, 2.705], tau = 4: [3.087, 3.548]
    t5: cases with AR_13 < Q (stored F_2 value): [3]
    t5: ratio |V(F_p)| / p^(N - tau) at p = 23 lies in [2.079, 11.073]; decreasing in p from 7 to 23 on 4 of 25 cases
    t5: ratios (p = 7, 13, 23) of the first three cases and of the exception: (4.306, 4.621, 4.784) (5.671, 6.26, 6.575) (2.942, 2.983, 2.994) (2.325, 2.201, 2.121)

Method of t4: Q(T) = n in format n x n x n iff there are invertible A, B, C with (A x B x C) T = <n>. For each
frame (rows of A up to scaling and order) put S_i = sum_a A_ia T_a; rows b_j of B must satisfy b_j S_i = 0 for
i != j, and the vectors b_i S_i must be independent (B is then invertible and C exists). All frames are enumerated;
the two controls (one of them e000 + e111 + e222 + e001, an absorbable extra cell as in 629 (a)) are found.
Over all six primes of t5 the ratio lies in [2.079, 11.073].

### Findings

- Round 627 (F052). OK. Both slice spaces re-derived by hand; Q = 2 confirmed without the slice-space argument
  over F_2, F_3, F_5, F_7 (t4). Data sentence (63 cases, Q = nu in 58, Q = nu_ind in 62): agrees with the stored
  outputs (t1).
- Round 628. Hand statements OK (t3: nu, nu_ind, tau, the box statement, the two pendant cells; the support is
  tight, which pass 1 had left unchecked). ERROR in the data sentence (E323 (iii)): the stored outputs have
  70 + 111 = 181 further cases, Q < nu in 19 of them, total Q = nu_ind in 243 of 244; the text says 177, 6 and
  239 of 240. The stored r628 files were produced with more trials than the text describes (r628_a.txt equals the
  first 70 generated cases of seed 11; the first 102 lines of r628_b.txt equal the 102 cases that 111 trials of
  seed 12 generate, and the file has 9 more lines). No statement depends on the totals.
- Round 629. Table reproduced exactly (t2); facts (a), (b) OK (t4). ERROR in two counts (E323 (i)): the text uses
  nu_ind as a stand-in for Q 'with one exception' but counts the exception among the cases with Q < sr. The
  exception is in the sample and belongs to the group nu_ind < nu = tau, so Q < sr in 53 cases and that group has
  24 supports where no listed bound certifies Q, plus one where sr = Q = 3. This also settles note N1 of run 168:
  the 231 supports are the prefixes of lengths 39, 24, 66, 102 of the four stored outputs. F053 unchanged.
- Round 630. All 75 stored values reproduced by an independent C program (t5). ERROR in one sentence (E323 (ii)):
  'the F_13 analytic rank exceeds nu_ind = Q on every case' fails on case 3, the exception (2.692 < Q = 3); true on
  the other 24. Remark: this is no contradiction with any theorem, because analytic rank is not an upper bound for
  subrank (AR(<1>) = 2 - log_q(2q - 1) < 1); the conclusion of the round (GR and AR do not certify Q where
  Q < tau) concerns the other 24 supports. The ratio |V(F_p)| / p^(N - tau) stays in [2.08, 11.08] for six primes
  up to 23, as dim V = N - tau predicts; like the author's fit this is numerical evidence for GR = tau, not a proof.

### Verdict

Second AI audit: no gap found in F052, the second example, the round 628 exception, facts (a), (b) of round 629.
ERROR in data sentences of rounds 628, 629, 630 (E323), annotated in the proof file; no registered statement and
neither F052 nor F053 depends on them. Entries appended to AUDIT.md and CHANGELOG.md.


## Audit pass 2026-12-20 (run 323), pass 2: lines 940 to 1011 (rounds 631 to 637, row 26c-21o)

Audited blob: d39619bed6 (these lines unchanged since run 169, apart from the run 169 annotation). Angle of this
pass: the items run 169 left without a machine test (R134; exact counts behind R130 (a); the data claim of round
631 with tau = nu), plus a second reading of every proof. Not done: R134 beyond toy size; R132 (b) by machine;
the Cauchy-Davenport sources (no fetch attempted); author scripts r631 to r636 not run (scipy / numpy based).

### Tests

Command: `python3 audits/scripts/audit_r631_r637_pass2.py` (2 s). Output:

    t1: 40 random 3-partite H with tau = nu = 3: tau(H^2) histogram {9: 34, 11: 6} ; below the lemma bound 9: 0
    t1: example with tau = nu = 3 and tau(H^2) = 11: [(0, 2, 0), (1, 0, 2), (2, 1, 0), (2, 2, 3), (3, 1, 1), (3, 3, 2)]
    t1: 15 instances with tau = nu = number of part-0 vertices used: tau(H^2) = tau^2 on all
    t2: n = 2, q = 2: tensors of slice rank <= 1: 82 of 256; bound 3 q^(n + n^2) = 192
    t2: n = 2, q = 3: tensors of slice rank <= 1: 705 of 6561; bound 3 q^(n + n^2) = 2187
    t2: n = 3, q = 2: tensors of slice rank <= 1: 10046 of 134217728; bound 3 q^(n + n^2) = 12288
    t3: n = 2, q = 3: E[bias] = 217/729 over all tensors, closed form 217/729, bound 3 q^-n = 1/3: True
    t3: error window of R131 (b) at q = 2^(4(n12 + m)), n12, m < 40: [-0.2500, 0.023277] inside [-1/2, 1/4] (in fact inside [-1/4, 1/4])
    t4: p =  2: bad event of (*) on 1241 of 4000 random pencils of 4 x 4 matrices (rate 0.3103, rate * p^3 = 2.48)
    t4: p =  3: bad event of (*) on 281 of 4000 random pencils of 4 x 4 matrices (rate 0.0703, rate * p^3 = 1.90)
    t4: p =  5: bad event of (*) on 52 of 4000 random pencils of 4 x 4 matrices (rate 0.0130, rate * p^3 = 1.62)
    t4: p =  7: bad event of (*) on 12 of 4000 random pencils of 4 x 4 matrices (rate 0.0030, rate * p^3 = 1.03)
    t4: p = 11: bad event of (*) on 4 of 4000 random pencils of 4 x 4 matrices (rate 0.0010, rate * p^3 = 1.33)
    t4: planted control (dim X_2 = 3 > n - l): bad event detected on 300 of 300
    t4: n = 3, eps = 1/3: bad on 500 of 500 random pencils (the hypothesis n >= n0(eps) is needed)
    t4: eps = 1/2: n >= 1; eps = 1/3: n >= 4; eps = 1/4: n >= 9; eps = 1/5: n >= 16; eps = 1/10: n >= 81; eps = 9/10: n >= 1
        (smallest n0 with n - floor(eps n) <= (n - floor((1 - eps) n))^2 for all n >= n0, n < 3000; last line abridged)

### Findings

- Round 631. OK. Lemma reread (the sets D_{e'} live on the disjoint vertex sets V x {e'_f}). The data claim
  'tau = tau* = nu = 3 with tau(H^2) = 11' reproduced by an exact branch and bound written for this pass (6 of 40
  instances, explicit H above); 12 was not met in this sample. The pinned case (minimum cover inside one part)
  gives tau^2 on 15 instances (t1).
- Round 632 (R130). OK. (a): the count 3^r q^{r (n + n^2)} is an upper bound for slice rank <= r; exact numbers
  at r = 1 in t2. (b): reread; S satisfies the corrected labelling hypothesis; threshold arithmetic as in run 169.
- Round 633 (R131). OK. (a) exact at n = 2, q = 3 (t3; run 169 had q = 2). (b): the error is in
  [-(n12 + m) log_q 2, -n12 log_q(1 - 1/q)], inside [-1/4, 1/4] at the prescribed q (t3), so the decision with
  threshold m + t + 1/2 is correct.
- Round 634 (R132, corrected proof of R114). OK. GR_D <= prk: in a term f(x_S) g(x_{S^c}) the factor not
  containing the index D is a nonconstant multilinear form in some of the first D - 1 blocks; r such forms
  vanish together in codimension <= r. GR_D(T_H) = VC(H) by coordinate subspaces. (a): n^a + n^(D-a) <= n^(D-1) + n.
- Round 636 (R133). OK, conditional on the cited linear Cauchy-Davenport theorem. Both exponent cases redone by
  hand: for a + b - 1 < j, e = a(j-a) + b(j-b) + n - 2jn <= j^2/2 + n - 2jn <= -jn for 2 <= j <= n; for
  a + b - 1 >= j, the partial derivative j - 2a + n >= n - j >= 0, maximum -jn at a = b = j; j = 1 gives -n.
- Round 637 (R134). OK. First machine test, toy size only (t4): at n = 4, eps = 1/2 the bad event of (*) is a
  proper set of density about p^-3 (a codimension 3 condition on pencils, as the codimension 4 of the rank <= 2
  cone predicts), the planted control is always detected, and at n = 3, eps = 1/3 the bad event always holds, so
  'n >= n0(eps)' cannot be dropped from this proof. The proof needs l = n - floor(eps n) <= (n - r0)^2; the exact
  thresholds are in t4 (the sufficient n >= 1 / eps^2 of run 169 is confirmed). The bound D / q is valid but far
  from the true order q^-3 at this size; no statement claims sharpness.

### Verdict

Second AI audit: no gap found (pass 2) for F054, R130, R131, R132, the corrected proof of R114, R133 (conditional
on the cited Cauchy-Davenport theorem), R134. No edit of these lines; notes P4 in the Auditor revision of run 323.


## Audit pass 2026-12-20 (run 324), pass 2: lines 1012 to 1075 (rounds 639 to 644, row 26c-21p)

Audited blob of proofs/SLICE_STRENGTH_FQ_CLAUDE.md: adff46c8f9 (HEAD f5aee96, auditor commit of run 323; these
lines unchanged since the research session, apart from the run 169 annotation at 643 (iv)).
Scope: lines 1012 to 1075 read completely. Angle of pass 2: R135 rederived before reading its proof; Lemma A and
Lemma B tested universally at small size; R136 instances built from the text with an exact solver written for
this pass (pass 1 had only 6 unsatisfiable gadgets). NOT re-run: the 117 / 270 case statistics of round 639, the
1090 / 260 counts of round 642 (only its displayed degree-3 example was decided), Q_F2 >= 7 on the one-clause
gadget, the author programs. E1's corrected formula of run 169 was not rederived a second time (still: second reader).

### Tests

Command: `python3 audits/scripts/audit_r639_r644_pass2.py` (standard library, 90 s). Output:

    == Test 1: Lemma A of R135 (nu_ind <= 1 on a tight support => slice or star)
      format (3, 3, 3): supports with (T1): 11775; with (T1),(T2): 10371; tight: 9711; (T1),(T2) but not tight: 660
        tight with nu_ind <= 1: 459, not in a slice or star: 0; all (T1),(T2) supports with nu_ind <= 1 not in a slice or star: 0
      format (3, 3, 4): supports with (T1): 116424; with (T1),(T2): 100188; tight: 89412; (T1),(T2) but not tight: 10776
        tight with nu_ind <= 1: 924, not in a slice or star: 0; all (T1),(T2) supports with nu_ind <= 1 not in a slice or star: 0
      random constant-sum supports in [5]^3: 3134 drawn (all tight by the rank test), 400 with nu_ind <= 1, all in a slice or a star
      control: Fano quadruple: T1 True, has_fano True, tight False, nu_ind 1, slice or star False
    == Test 2: Lemma B of R135 (no 2x2x2 tensor x(x)y(x)u + x(x)v(x)z + w(x)y(x)z is equivalent to <2>)
      F_2: orbit of <2> has 108 tensors; star-form tensors tested 4096; in the orbit: 0
      F_3: orbit of <2> has 3456 tensors; star-form tensors tested 531441; in the orbit: 0
    == Test 3: F055 (round 641) and the degree-3 example of round 642
      H tight: True; nu_ind = 2; nu = 3
      restriction of the 0/1 tensor of H over Z (all coefficients 1): [((0, 0, 0), 1), ((1, 1, 1), 1), ((2, 2, 2), 1)]
      with coefficients t1..t5: a-functional t3*a0 - t2*a1 (t2 = coeff of (0,4,1), t3 of (1,3,1)) cancels the two extra cells; diagonal entries t5, t4, t1*t3: nonzero, so Q = 3 for every coefficient choice over every field (remark, hand check)
      degree-3 example of round 642: tight True, nu_ind 2, Q_F2 >= 3: True
      controls of the Q >= 3 test: W + point (Q = 2): False; <3>: True
    == Test 4: graph reformulation of round 642 and items (i), (ii) of round 643
      400 random properly 3-edge-coloured simple subcubic graphs (342 with a degree-3 vertex, 388 with tight support): nu_ind (definition) = max non-surrounding independent set = max_I (|I| - s(I)) in all cases
      (the identities do not use tightness; simple graph = two cells share at most one value = (T1))
    == Test 5: R136 (reduction from 3-SAT), instances built from the text
      one-clause gadget: 13 cells, format (7, 8, 9), degree <= 2: True, tight: True, nu_ind from the definition: 6, solver: 6, enumeration on the graph: 6
      exact solver (clause states x cycle DP) = plain enumeration on 40 random gadgets with 1 to 3 clauses
      75 formulas (3 or 4 variables, up to 8 clauses): satisfiable 56, unsatisfiable 19; OPT <= sum 2 k_x always; OPT = sum 2 k_x iff satisfiable: all
      deficit sum 2 k_x - OPT on the unsatisfiable ones: [(1, 19)]
      colouring found, support of degree <= 2, (T1), tight (rank test over Q) on 15 of the instances (largest: 104 cells)
    ALL TESTS PASSED

### Findings

- Round 639 (data). Read only. The sentence '2 exceptions in about 270 tight cases' is a count, not reproduced.
- Round 640 (R135). OK. Rederived: (T1) two cells agreeing in two coordinates have equal third labels; (T2) the
  four label equations give 2 gamma(e3) = 2 gamma(x3), which needs labels in a torsion-free group (integers, as in
  the definition). Lemma A, the case check written out: with e = (x1, x2, e3), f = (x1, f2, x3), g = (g1, x2, x3),
  a cell h meeting each of e, f, g in exactly one coordinate and agreeing with x in at most one coordinate must be
  (g1, f2, e3) (one agreement with x contradicts the count against one of e, f, g); with e, f, g it is the Fano
  quadruple. Test 1: Lemma A holds on ALL supports of [3]^3 and [3] x [3] x [4] satisfying (T1), (T2) (10371 and
  100188 supports, 459 + 924 tight ones with nu_ind <= 1), so Lemma A uses only (T1), (T2), which is weaker than
  tight (660 and 10776 supports satisfy both without being tight). Lemma B: the form of a star tensor is preserved
  under restriction; sP + tR = y'(x)(s u' + t z') + s v'(x)z' has rank 2 for s != 0. Test 2: no tensor of the star
  form in F^2 (x) F^2 (x) F^2 lies in the GL_2^3 orbit of <2>, all 4096 (F_2) and 531441 (F_3) choices of the six
  vectors.
- Round 641 (F055). OK. Tightness by exact linear algebra, nu_ind = 2, nu = 3, restriction = <3> over Z (test 3).
  Remark (P2 of the revision): the cancellation works for arbitrary nonzero coefficients t_1..t_5 on the five
  cells (third a-functional t_3 a_0 - t_2 a_1), so Q = 3 for every tensor with this support, not only the 0/1 one.
- Round 642. OK for the graph reformulation (test 4: 400 random coloured graphs, definition against the two graph
  formulas). The displayed degree-3 example is tight, has nu_ind = 2 and Q_F2 >= 3 (test 3, exact: all pairs of
  3-dimensional quotients of the two 4-dimensional coordinates). MINOR, no edit: 'Gamma has maximum degree 3 with
  a proper 3-edge-colouring' and 'induced matching iff ...' need that two cells share at most one value (T1), true
  for tight supports; the counts 1090 / 260 were not reproduced.
- Round 643. (i), (ii): OK (test 4 covers (ii) = (i)). (iii): read, the constraint is vacuous on claw-free
  graphs (a degree-3 vertex in a triangle has two adjacent neighbours); the citation Minty / Sbihi is standard,
  not opened. (iv): run 169 annotation stands, not re-derived.
- Round 644 (R136). OK. Upper bound reread: runs of outside vertices, sum (g_i - 1) = 2 d_x (also when S misses the
  cycle: one cyclic run of length 4k, at most k <= 4k = 2 d_x attachments); attachments at distance >= 3; a clause
  vertex in S needs three attachments in runs of length >= 2; |S| <= sum 2k_x - sum d_x + floor(2 sum d_x / 3).
  Test 5: solver exact by construction (clause states in S / witness literal, cycle dynamic programme) and
  validated on 41 small gadgets against plain enumeration; 75 formulas with 19 unsatisfiable ones (the 8-clause
  formula on 3 variables, 16 formulas on 4 variables, perturbations): OPT = sum 2 k_x iff satisfiable in all; the
  deficit on unsatisfiable instances is always exactly 1. Colouring, degree 2, (T1) and tightness verified by exact
  linear algebra on 15 instances up to 104 cells; nu_ind from the support definition = 6 on the one-clause gadget.

### Verdict

Second AI audit: no gap found (pass 2) in R135, F055, the reformulations of rounds 642, 643 (i) to (iii), R136.
No edit of these lines. Notes P1, P2 in the Auditor revision of run 324.

## Audit pass 2026-12-20 (run 324), pass 2: lines 1076 to 1130 (rounds 645 to 650, row 26c-21q)

Audited blob: adff46c8f9 (as above). Scope: lines 1076 to 1130 read completely. Angle of pass 2: the item left
by pass 1 ('Q(A) over F_3, 121^3 kernel triples, needs C') was done; R137, the proved star cases and the lower
bound of R138 were recomputed from the statements. NOT re-run: the SAT data of rounds 645, 646 (C5, C7, sums of
triangles; decided exactly by run 170 for C5, C7, W (+) W), the random-star statistics of 647 to 649, the
analytic ranks of round 650 (reproduced by run 170), the search of round 650. Sawin-Tao (R137) remains unread;
run 170 showed it is not needed.

### Tests

Commands: `gcc -O2 -o /tmp/q4 audits/scripts/audit_r648_q_fp_pass2.c && /tmp/q4` (26 s) and
`python3 audits/scripts/audit_r645_r650_pass2.py` (1 s). Outputs:

    p = 2: 31 lines in F_p^5, 29791 triples
      control <5>: triples with quotient = <4>: 4205 (expected > 0)
      control g.<4>: first hit found: 1 (expected 1)
      control <3> (+) e3(x)(e3 e4 + e4 e3): first hit: 1 (expected 1)
      control <3> (+) 0: triples: 0 (expected 0)
      control <2> (+) W: triples: 0 (expected 0: the tensor lives in format 4 x 4 x 4 and is not equivalent to <4>, its slice span contains a rank-2 pencil of W)
      R138 tensor A = <5> - S: integer entries in [-3, 1]; nonzero cells mod 2: 25
      R138 tensor over F_2: triples of kernel lines with quotient equivalent to <4>: 0  => Q_F2(A) >= 4 is FALSE
    p = 3: 121 lines in F_p^5, 1771561 triples
      control <5>: triples with quotient = <4>: 110925 (expected > 0)
      control g.<4>: first hit found: 1 (expected 1)
      control <3> (+) e3(x)(e3 e4 + e4 e3): first hit: 1 (expected 1)
      control <3> (+) 0: triples: 0 (expected 0)
      control <2> (+) W: triples: 0 (expected 0: the tensor lives in format 4 x 4 x 4 and is not equivalent to <4>, its slice span contains a rank-2 pencil of W)
      R138 tensor A = <5> - S: integer entries in [-3, 1]; nonzero cells mod 3: 25
        hit: kernel lines (12020), (01101), (00102)
        hit: kernel lines (00102), (01101), (00121)
        hit: kernel lines (00102), (01101), (01121)
        hit: kernel lines (00102), (01101), (01212)
        hit: kernel lines (10202), (01101), (00102)
        hit: kernel lines (01212), (01101), (00102)
      R138 tensor over F_3: triples of kernel lines with quotient equivalent to <4>: 6  => Q_F3(A) >= 4 is TRUE

    == Test 1: W (+) A restricts to <5> over Z (lower bound of R138, every field)
      integer entries of A: [-3, -2, -1, 1]; cells: 27; image of W (+) A = <5>: True
    == Test 2: the R138 tensor over F_3 (round 649 left 'Q(A) >= 4' undecided)
      explicit maps F_3^5 -> F_3^4 (rows = functionals):
        alpha = [[0, 0, 1, 0, 1], [0, 0, 2, 0, 1], [0, 2, 0, 1, 0], [1, 1, 2, 0, 2]]
        beta  = [[0, 2, 2, 1, 2], [0, 0, 2, 0, 1], [0, 0, 0, 2, 0], [1, 0, 0, 0, 0]]
        gamma = [[0, 1, 0, 0, 0], [0, 1, 2, 0, 2], [0, 1, 0, 2, 0], [1, 0, 0, 0, 0]]
      (alpha (x) beta (x) gamma) A = <4> over F_3: True   => Q_F3(A) >= 4
      A equivalent to <5> over F_3: False (1 projective rank-one points in the slice span)   => Q_F3(A) = 4 exactly
      (A equivalent to <5> over F_2: False; 1 projective rank-one points in the slice span)
      consequence: over F_3, Q(W (+) A) = 5 = Q(W) + Q(A): no superadditivity for this A; R138 is an F_2 phenomenon
    == Test 3: proved cases (i), (ii) of the star lemma (round 647), as stated, on random stars
      897 random stars over F_2, F_3, F_5 (r = 2 to 5) falling under (i) or (ii): the stated functionals give <r-1> in all
    == Test 4: R137 (combinatorial identities): nu_ind = alpha = |V| - nu = slice covering number
      288 random supports (paths and even cycles, at most 12 cells): the three numbers agree, so alpha <= Q <= sr <= covering number forces Q = alpha
      (odd cycles: covering number = alpha + 1, as the text says; not tested here)
    ALL TESTS PASSED

### Findings

- Round 645 (R137). OK. alpha = nu_ind = |V| - nu(Gamma) = covering number on 288 random supports (test 4); the
  chain alpha <= Q <= sr <= covering number is field-free.
- Round 646 (data). Read only.
- Round 647. OK. The splitting <r> = R_W + R_A and the cases (i), (ii) executed as stated on 897 random stars
  over F_2, F_3, F_5 (test 3): the stated functionals give exactly <r - 1>.
- Round 648 (R138). OK over F_2. Lower bound: W (+) A -> <5> over Z recomputed (test 1). Q_F2(A) >= 4 false:
  third independent confirmation (run 170 Python, run 320 C, this C program with a different loop structure).
- Round 649 (data), first bullet. NEW DATUM, not an error of the text (the text says 'did not finish'): over F_3
  the R138 tensor (integer tensor <5> - S reduced mod 3, 25 cells) has Q = 4. The C program finds 6 triples of
  kernel lines with quotient equivalent to <4>; from the first one the Python script builds explicit maps
  alpha, beta, gamma: F_3^5 -> F_3^4 and verifies (alpha (x) beta (x) gamma) A = <4> from the definition of A;
  A is not equivalent to <5> (its slice span has one rank-one point). Hence over F_3: Q(A) = 4 and
  Q(W (+) A) = 5 = Q(W) + Q(A), so this A is NOT a superadditivity witness in characteristic 3; R138 is an F_2
  statement, as the text already says, and C650 / G1 (gain of W in characteristic != 2) stay open. Controls of
  the decision procedure: <5>, g.<4>, <3> (+) (one rank-2-slice term) positive; <3> (+) 0, <2> (+) W negative.
- Round 650 (data). The annotation of run 170 stands. The guess of the text ('the F2 example may well have
  Q(A) = 4 over C') is now a fact over F_3; over C it is still open (the F_3 maps do not lift automatically).

### Verdict

Second AI audit: no gap found (pass 2) in R137, the proved cases of round 647, R138 (over F_2). One bracketed
annotation added at the first bullet of round 649 (new datum Q_F3(A) = 4, original text kept). Note P3 in the
Auditor revision of run 324.

## Audit pass 2026-12-20 (run 325), pass 2: lines 1131 to 1167 (rounds 652 to 655, row 26c-21r) and lines 1168 to 1207 (rounds 656 to 660, row 26c-21s)

Audited file: proofs/SLICE_STRENGTH_FQ_CLAUDE.md, blob 0eaf6d58d1 at HEAD 7191954 (lines 1131 to 1207 unchanged since
pass 1 of run 170). Angle of this pass: (1) every proof step of R139, R140, R142, the facts of round 656 and R141
rederived by hand before looking at the notes of run 170; (2) R140 and R142 tested FROM THE STATEMENT with a
decision procedure that is not the proof and not the SAT encoding of the author: a slice-space ("pencil")
reformulation derived by the auditor, cross-checked against naive enumeration.

### Scope

Read line by line: rounds 652 to 660. Rederived: R139, R140 (all four cases), R142, facts (i), (ii) of round
656, R141 (a), (b) (degree and monomial counts). NOT done: the author programs r652_*.py, r653_f3.py, r656_w3.py,
r657_iso.py were not read or run; C9 with colour counts (3,3,3) over F_2 was again not decided by machine (it is
covered by the later theorem R143, row 26c-21t, so the datum is no longer needed as evidence); the literature
of rounds 659, 660 (Chen-Ye arXiv:2506.16132, Derksen-Makam-Zuiddam, the gap results) was not opened: the two
sentences attributing statements to Chen-Ye are UNVERIFIED; no theorem of these rounds depends on them.

### The reformulation used by the programs (auditor)

A star is S = u (x) X + v (x) Y with X = u' w^T + v' w'^T, Y = u' w'^T. Hence <r> = S_1 + ... + S_m iff
D_r = span{E_11, ..., E_rr} is contained in P_1 + ... + P_m, P_i = span{X_i, Y_i}: the e_l-slices of <r> are the
E_ll and lie in the span of the X_i, Y_i; conversely write E_ll = sum_i a_li X_i + b_li Y_i and put
u_i = sum_l a_li e_l, v_i = sum_l b_li e_l. So 'Q(W^{(+)m}) >= r' is a finite search over m-tuples of pencils
in r x r matrices. For m = 2, r = 3: dim(P_1 + P_2) <= 4 and D_3 inside force the off-diagonal parts of
P_1 + P_2 to span at most a line, which cuts the pair loop.

### Tests run

    gcc -O2 -o p2 audits/scripts/audit_r655_r660_pencils_f2_pass2.c
    ./p2 2 2 ; ./p2 3 2 ; ./p2 3 3 ; ./p2 4 3            (0.7 s in total)
    r=2 m=2 over F_2: 25 distinct pencils (as subspaces, dim <= 2)
    pairs with D_2 inside P1+P2: 92  => <2> IS a sum of 2 stars over F_2
    r=3 m=2 over F_2: 589 distinct pencils (as subspaces, dim <= 2)
    pairs with D_3 inside P1+P2: 0  => <3> is NOT a sum of 2 stars over F_2
    r=3 m=3 over F_2: 589 distinct pencils (as subspaces, dim <= 2)
    first pencil: 126 orbit representatives under S_3; pairs (P1,P2) with codim of D in P1+P2 at most 2: 20325
    triples with D_3 inside P1+P2+P3: 115343  => <3> IS a sum of 3 stars over F_2
    r=4 m=3 over F_2: 12301 distinct pencils (as subspaces, dim <= 2)
    first pencil: 748 orbit representatives under S_4; pairs (P1,P2) with codim of D in P1+P2 at most 2: 5732
    triples with D_4 inside P1+P2+P3: 0  => <4> is NOT a sum of 3 stars over F_2

    gcc -O2 -o pp audits/scripts/audit_r655_pencils_fp_pass2.c
    ./pp 2 ; ./pp 3 ; ./pp 5 ; ./pp 7                    (0.002 s, 0.01 s, 0.9 s, 20 s)
    q=2: 4096 parameter tuples, 104 distinct pencils with off-diagonal part of dimension <= 1 (4 inside D_3)
      pairs tested: 636 (largest line class 6); pairs with D_3 inside P1+P2: 0; control (D_3 inside P1+P2+<E_33>): 62
    q=3: 142884 parameter tuples, 314 distinct pencils ...; pairs tested: 1938 (largest line class 9); pairs with D_3 inside P1+P2: 0; control: 173
    q=5: 16000000 parameter tuples, 1502 distinct pencils ...; pairs tested: 9030 (largest line class 15); pairs with D_3 inside P1+P2: 0; control: 659
    q=7: 395771236 parameter tuples, 4594 distinct pencils ...; pairs tested: 26866 (largest line class 21); pairs with D_3 inside P1+P2: 0; control: 1637
      => over F_7, <3> is NOT a sum of two stars, i.e. Q(W (+) W) = 2

    python3 audits/scripts/audit_r652_r660_pass2.py      (3.4 s)
    Test 1: m_fg(W) = 2 for the three pairs; m_fg >= k+1 on 240 properly coloured odd cycles (k = 2..5)
    Test 2: colour counts (k,k,1), k = 1..7: k+1 values in the two alternating coordinates; 'both uniform' has the unique solution p_even = 1/(k+1); third entropy = log(k+1) - 2/(k+1)
       k = 1: 2^(max_P min_f H) = 1.890 (lower estimate by mirror ascent; text: 1.890; k + 1 = 2)
       k = 2: 2.982 (text: 2.982)   k = 3: 3.994 (text: 3.995)   k = 4: 4.998 (text: 4.998)
       C7 colour counts (2,3,2): 4.000 (text: 4.000)
       C9 colour counts (3,3,3): 5.670 (text: 5.670)
       W (+) W: 3.780 (text: 3.78; additivity of the support functionals gives 2 * 2^h(1/3) = 3.7798)
    Test 3: naive enumeration over F_2: 136 star tensors in 2x2x2 (<2> is a sum of two, not one), 25040 in 3x3x3; <3> = S1 + S2 has 0 solutions (pencil program: 0)
    Test 4: R142 step on 2656 random stars with S(1,1,1) != 0 (F_2, F_3, F_5, F_7; r = 2, 3, 4): star killed, <r> -> <r-1>
    Test 5: F058: 32 of 300 random triples of symmetric 4x4 slices vanishing on Z x Z (dim Z = 2) have Q = 3 > n - d = 2 (explicit first instance printed)
    ALL TESTS PASSED

The optimiser of Test 2 is a concave maximisation by mirror ascent; its values are lower estimates of the
maximum (3.994 against the quoted 3.995 is an optimiser tolerance, not a discrepancy).

### Findings

- Round 652, Det-type bounds. OK. m_fg(W) = 2 and m_fg(C_{2k+1}) >= k + 1 confirmed (test 1).
- R139. OK. With the numbering of the proof: x_0 is private in one alternating coordinate, x_{2k} in the
  other, the interior cells in the third; each alternating coordinate has k shared values and one private
  value; 'both marginals uniform' is a linear system of rank 2k + 1 (test 2, exact arithmetic), whose solution
  is p_even = 1/(k+1); third entropy log(k+1) - 2/(k+1). Q is an integer < k + 1. The chain
  Q <= asymptotic subrank <= min over theta of the upper support functional = 2^{max_P min_f H} (minimax,
  fixed basis) is the standard one; Strassen's theorem itself was not re-proved.
- Round 652 numerics. Reproduced (test 2), including C7, C9 and the direct sum (the support functionals are
  additive, so the value for W (+) W is 2 * 1.8899 = 3.78).
- Round 653. OK (reformulation; the slice-space statement for W (+) W is the m = 2 case of the pencil
  reformulation above). Timed-out F_3 run: read only.
- Round 654. Superseded by round 655; read only.
- R140. OK. Case A, B1, B2 rederived; details checked: det diag(N_1, N_2) = t_1^2 t_2^2, so rank <= 3 iff
  t_1 t_2 = 0; in B1 the two rank-one forms are independent, hence one multiple each of e_0 e_0^T and
  e_2 e_2^T; in B2 the vectors p_1, p_2 are a basis of F^2, which is what makes N^(1) q_2 = 0 a consequence of
  p_j^T N^(1) q_2 = 0. NEW in this pass: the statement decided exhaustively over F_2, F_3, F_5, F_7 by the
  pencil search (pass 1 and the author: F_2, F_3 only); positive control in each field.
- Round 656. OK. (i), (ii) rederived. Datum Q(W^{(+)3}) = 3 over F_2: CONFIRMED by an independent exhaustive
  search (./p2 4 3: no triple of pencils among 12301 contains D_4; ./p2 3 3 finds 115343 triples with the
  first pencil up to symmetry). This closes the item left by run 170.
- Round 657 (F058). OK: violations found by an independent test (32 of 300 random triples; the text reports
  28 of 398 with its own distribution).
- R141. OK. (a) deg delta = 3(q-1) r^3 in 3rn unknowns; at most (3rn+1)^D reduced monomials. (b) degree 12 in
  6n unknowns; the identity test is over the ground field, so the subfield remark is correct. Not tested by
  machine in this pass (pass 1 ran (a) for q = 2, r = 2 and the Det criterion over F_3, F_5, F_7).
- Round 659. Assessment and literature: read only, UNVERIFIED citations.
- R142. OK. The three cases cover 'two of u_1, u'_1, w'_1 nonzero'; each term of the star contains one of the
  two killed vectors in every case; the index-1 term of <r> dies through the factor with the plain projection
  or, in the first case, through gamma. Step executed on 2656 random stars over four fields (test 4), and the
  statement decided exhaustively for (r, m) = (3, 2) over F_2, F_3, F_5, F_7 and (4, 3) over F_2.
- Remarks (2) to (4) of round 660: (2), (3) follow from the proof; (4) depends on R137 and on
  Q(A (+) B) <= Q(A) + sr(B), audited in rows 26c-21q and earlier; not rederived here.

No GAP, no ERROR, no MINOR.

### Verdict

Second AI audit: no gap found (pass 2) in R139, R140, R141, R142 and the facts of rounds 656, 657. No change to
the proof file. Open for a later pass: Q(W^{(+)4}) = 4 over F_2 and Q(W^{(+)3}) = 3 over F_3 by machine (both
beyond the present pair loop); the Chen-Ye citations.


## Audit pass 2026-12-20 (run 326): rounds 661 to 665 (row 26c-21t) and 666 to 672 (row 26c-21u), pass 2

Audited blob of proofs/SLICE_STRENGTH_FQ_CLAUDE.md: 0eaf6d58d1 (last commit touching the file: 7191954, an
auditor commit; the research session has not changed these lines since pass 1). Lines 1208 to 1330 read
completely. Angle of this pass: R143, R144, R145, the claw addendum, the pivot lemma and the kill certificates
rederived by hand before reading the proofs; new programs written from the statements (no import of earlier
audit scripts, no author program read); the two items left by pass 1 for row t (R136 instances in Z* from the
gadget definition; mu on the gadgets) done.

### Scope not covered

Author programs and their stored outputs (experiments/s22/r661 to r672) not read and not rerun. All data
lines of rounds 663, 665, 666 (Observation 3), 667, 668 (mu values other than the one-clause gadget), 669
(hybrid values, SAT), 670 (r = 5, 6), 671 (counts 476/624 etc.), 672 not reproduced. W8 over F_5, F_7 not
decided. Q(W8) >= 4 not rerun (pass 1 did). Claw lemma only at r = 4. Unsatisfiable gadgets not built (too
large for the brute force used here; run 324 tested R136 on 19 unsatisfiable formulas). A 3-clause gadget
(39 cells) did not finish in the time box and was dropped from test T3.

### Findings

- R143. OK. Lower bound: a cell in the box of an independent set S has all three values shared, so no
  private value (the text says 'degree 3', which is inexact when two values are shared with the same cell;
  note P1). Upper bound: with v the f-vector of x and v_1 != 0, the maps w -> (w_l - (v_l / v_1) w_1)_{l >= 2}
  on factors f, g and the projection on the third factor send e_1^{(x)3} to 0 (third factor) and e_l^{(x)3} to
  itself for l >= 2; they kill every cell containing the f- or g-value of x, which is N[x] because f, g carry
  all shared values of x. The same maps restrict T_{Z - N[x]} onto <r-1>, and Z - N[x] satisfies the
  hypotheses, so the induction is on the class itself. alpha(Gamma - N[x]) <= alpha(Gamma) - 1. Test T1.
- Round 662 (F059). ERROR E326 in a remark: 'mu equals sum 2k_x for every formula' is false (mu = alpha(Gamma)
  >= sum 2k_x + 1 on every gadget with a clause; counterexample: the one-clause gadget, mu = 7, sum 2k = 6,
  which is also the value printed in round 668). The conclusion (mu does not separate; F059) uses only
  mu >= sum 2k_x and stands. Annotated.
- Claw addendum. OK. D_3 has dimension 3 and lies in the span of three matrices, so they form a basis of
  D_3; b q'^T and s' c^T are rank-one diagonal, hence multiples of E_ii, E_jj, and i != j by independence;
  p p'^T = M - lambda E_ij has nonzero entries (i, j) and (k, k) and zero entry (i, k): impossible in rank one.
- R144. OK. Both directions and the two nu_ind facts rederived; Z - y stays in Z_cl with fewer centres
  (deletion creates no centre). Test T2 (394 centres).
- Round 664 (F060). MINOR M326: 'every centre has three non-centre neighbours' needs linearity; annotated.
  The corrected formulas of pass 1 not rederived again.
- R145. OK. Closure of Z* under deletion: a component of Z - y either contains a former neighbour of y (now a
  non-centre, since the shared value lay in exactly two cells) or is a component of Z. (a): a cell of Z_y in
  the box of I in Z is in the box in Z_y; y (and z) are not surrounded because a non-centre y has a private
  value, and a centre y shares with z a value that lies in no other cell. (b), (i) => (ii), (ii) => (i)
  rederived; the last centre on a path to a non-centre has a non-centre neighbour. Test T2 (2513 centres).
- 'The R136 instances are in Z*', 'not in Z_cl': OK from the definition of round 644 (attachment cells and
  clause cells have three edges of three colours; the 3k non-attachment cells of a cycle have degree 2).
  Test T3 on gadgets built by an independent implementation, tightness by a rational nullspace test.
- Round 666. Observation 1 OK. F061 (W8): all stated properties confirmed (T4); coefficient dependence over
  F_3 is the pass 1 annotation, not redone.
- Round 668. Merged support: confirmed to be the image of W8 under a: 3 -> 2, b: 2 -> 0, nu_ind = 2, Q >= 3.
- Round 669, pivot lemma. OK. The image of e_i under the projection along alpha with pivot i is
  -alpha' / alpha_i, so <r> goes to <r-1> + D with D of rank <= 1; one more projection along the first factor
  of D with pivot m and dropping m in the other factors gives <r-2>.
- Round 670. Equivalence C669 <=> claw lemma OK in both directions. The four kill triples are exactly the
  triples (one vector per factor) hitting all four cells (enumeration, T6). Cost-2 certificates OK: with two
  pivots at i and one at k, after dropping {i, k} the i-term dies in the factor with pivot k and the k-term in
  a factor with pivot i. drop2 OK.
- Round 671 example. OK over F_2, and over F_3, F_5, F_7 with e_2 -> -f_1 in factor 1 (T5).
- Round 672. The one-step reduction is correct (cost 1, kills the centre and one leaf). Data not reproduced.

### Tests

Build and run:
  gcc -O2 -o qf2 audits/scripts/audit_r661_r672_qf2_pass2.c
  python3 -u audits/scripts/audit_r661_r672_pass2.py ./qf2            (tests 1 to 3: several minutes, not timed separately)
  python3 -u audits/scripts/audit_r661_r672_pass2.py ./qf2 456        (0.3 s)
Controls of the solver: claw Q >= 3: 0, Q >= 2: 1; W Q >= 2: 0, Q >= 1: 1; 4-cycle support of run 171: Q >= 2: 0.
Output (first run included a fifth formula in T3 that did not finish and was then removed from the script;
T4 to T6 from the second command):
  T1 R143 over F2: 80 supports (15 with a doubled pair, 15 not tight), skipped 0, violations 0
     control (run 171 M1, no private values): alpha 2 Q>=2: 0 Q>=1: 1
  T2 nu_ind(Z) = max_y nu_ind(Z_y) and nu_ind(Z_y) <= nu_ind(Z): 1146 supports with a centre, 2513 centres
     (L* form), 394 centres (Z_cl form), violations 0
  T3 gadget, 1 clause(s): 13 cells, max value degree 2, tight True, in Z* True, in Z_cl False, clause cells all
     centres True, #attachment centres 3, sum 2k = 6, nu_ind = 6, alpha = max_P nu_ind(P) = 7   (two formulas)
  T3 gadget, 2 clause(s): 26 cells, same properties, sum 2k = 12, nu_ind = 12, alpha = 13 (shared variables)
     and 14 (disjoint variables)
  T4 W8: every value in exactly two cells True, degrees all 3, linear True, Moebius-ladder (Wagner) True,
     alpha 3, nu_ind 2, tight False, centres 8; Q(W8) >= 3 over F2: 1; merged support of round 668: nu_ind 2,
     Q >= 3: 1; merge a:3->2, b:2->0 of W8: same support up to renaming True
  T5 round 671 example over F2, F3, F5, F7: support of <5> - C = (0,0,0), (1,0,3), (1,1,1), (2,4,3), (3,3,3);
     image under the merge restriction: three cells with coefficient 1 in distinct coordinates
  T6 kill triples found by enumeration: (a,b,g), (a,h,e), (d,b2,g), (z,b,g2)
     claw lemma r = 4 over F2: 4000 random claw images (2915 with the centre covering no diagonal index),
     3977 distinct nonzero tensors <4> - C, failures of Q >= 2: 0

### Verdict

Second AI audit: no gap found (pass 2) in R143 (first hypothesis), R144, R145, the claw addendum, the pivot
lemma, the kill certificates and the equivalence C669 <=> claw lemma. One ERROR in a remark (E326, round 662,
annotated, no consequence), one MINOR (M326, round 664, annotated). L, L*, C669 are conjectures. Open for a
later pass: W8 sign classes over F_5, F_7; claw lemma at r = 5; data lines with a SAT solver.


## Audit pass 2026-12-20 (run 327): rounds 674 to 677 (row 26c-21v) and 678 to 684 (row 26c-21w), pass 2

Audited blob of proofs/SLICE_STRENGTH_FQ_CLAUDE.md before this run: 8c93c82205 (last commit touching the file:
df829bd, an auditor commit; the research session has not changed these lines since pass 1); after the
annotations of this run: 96b0a35365. Lines 1333 to 1426 read completely. Angle of this pass: every hand
statement rederived before reading its proof; instead of one solver witness per support (pass 1), ALL full
restrictions (B, C) over F_2 are enumerated by a new C program and the statements are tested on each of them;
the two items left by pass 1 for row v (padding obstruction of round 676 from the R136 definition; Lemma F at
d = 4) done.

### Scope not covered

Author programs and stored outputs (experiments/s22/r674 to r684) not read and not rerun. Data lines not
reproduced: 675 (gadget runs 7x8x9, 7x7x10, 13x15x20), 676 (204351 / 29193 / 433000 / 50), 677 (199772 /
279860), 678 (204513 of 204535; census 20821 of 80748), 679 (F_3 solver, 42024 / 7), 680 (297085 / 610248 /
130852), 681 (852 / 804 / 12 / 36 of 840), 683 (828108 / 497963), 684 (1429156; 366 classes). Nothing was
tested over a field other than F_2. Literature sentence of round 674 not checked (no web fetch attempted).
The heuristic paragraphs (meta-observation of 674, design attempts of 682) were read only.

### Findings

- Round 674, value-deletion rule: OK (cells containing a value form one slice; Q(S + R) <= Q(S) + sr(R),
  rederived for slice rank one: project the first factor along u and keep q - 1 independent images).
- Round 675, format reduction: OK. Needs the smallest dimension equal to r (A square, hence invertible).
  Test T1.
- Round 676, structure in the full case: OK ('Cauchy-Binet' is multilinearity of det in the rows of D).
- Round 676, padding obstruction: MINOR M327. Conclusion d >= T + 1 correct; the reason given (a cycle cell
  with a private a-value is unavoidable) is false in general. Correct count d_c = T + (U_c + m) / 2
  >= T + ceil(m / 2). Annotated. Test T6.
- Round 677, steps (1) to (8) with the notes of run 172: OK. Step (4) rederived (the only cells that can
  enter the box of I' + x are y and w). Test T3: every full restriction, no violation. New facts: support of
  c_y in case (8) is {j} in half of the instances and {i, j} in the other half; the cell t of (8) never
  survives in Z'' in these formats, so the unproved avoidance step was never exercised.
- Round 678, 679 examples: OK by hand (E00 + 2 E02 + E22; (e0 - e2) e0^T + e2 e0^T = E00).
- Round 679, reformulation: ERROR E327 (remark, no registered consequence). 'Hall type or surround type' is
  not exhaustive with the stated definition of Hall type; counterexample Z0 (6 cells, tight, linear, value
  degree 2, no system with distinct b- and c-values, Hall holds in b and in c, covering number 3 = d, not
  full over F_2). Annotated with the correct trichotomy. Test T5.
- Round 680, index structure: OK (injective map edges -> vertices inside each component, equal totals, so
  every component is unicyclic); rank-2 and rank-1 group statements OK. Test T3.
- Round 681, observation: OK; one step not written (distinctness of the selected values), supplied in note
  P1 (d) of the Auditor revision.
- Round 682, row replacement: OK, rederived; equivalence confirmed on every restriction. Test T3.
- Round 683, R146: OK, rederived (u != v by linearity; the mate of y is never a partner). Consequences (i) to
  (iii): OK. Test T4 (exhaustive in two formats).
- Round 684, R147 and hereditary fullness: OK, rederived (no hypothesis on the support is needed for R147).

### Tests

Programs: audits/scripts/audit_r674_r684_full_pass2.c (all full restrictions over F_2 by enumeration of B and
linear solution for the rows of C) and audits/scripts/audit_r674_r684_pass2.py (written from the statements;
gadget() re-implements the definition of round 644; uses also the definition-based solver of run 326).
Build and run (the test selection changes the random stream; the numbers below belong to these commands):

    gcc -O2 -o full_f2 audit_r674_r684_full_pass2.c ; gcc -O2 -o qf2 audit_r661_r672_qf2_pass2.c
    python3 -u audit_r674_r684_pass2.py ./full_f2 ./qf2 156     (1 s)
    python3 -u audit_r674_r684_pass2.py ./full_f2 ./qf2 26      (20 s)
    python3 -u audit_r674_r684_pass2.py ./full_f2 ./qf2 3       (56 s)
    python3 -u audit_r674_r684_pass2.py ./full_f2 ./qf2 7       (1 s)
    python3 -u audit_r674_r684_pass2.py ./full_f2 ./qf2 4       (1 s)

Outputs (abridged):

    T1 format reduction versus Q >= d from the definition: 120 supports, 84 full, disagreements 0
    T2 Lemma F, tight, d = 3: 3000 supports, 2625 full, 2625 with a PIM, full without PIM 0, PIM but not full 0
    T2 Lemma F, tight, d = 4: 3000 supports, 2142 full, 2142 with a PIM, full without PIM 0, PIM but not full 0
       arbitrary value-degree-2 supports (d <= 3): 1500, full 1026, full without PIM 458, of which linear 0
    T3 (d in [2, 3], nb <= 4, nc <= 6): supports 1500, full_supports 1432, restrictions 377814, sanity_fail 0,
       singletons 134178, s1_fail 0, s2_checked 44162, s2_fail 0, s3_fail 0, s3_zx_fail 0, s5_fail 0, s6 44162,
       s6_fail 0, s6_cy_zero 11912, s7 23806, s7_fail 0, s8 20356, s8_c_y_support_j_only 10178, s8_t_alive 0,
       s8_fail 0, r680_fail 0, r680_sdr_count_fail 0, rank2_groups 257852, rank1_pairs 687796,
       cancellation_groups 602872, w2d 7532, w2d_fail 0, minweight_fail 0, strongF_fail 5160,
       rowrep_cases 5870178, rowrep_ok 676154, rowrep_iff_fail 0
    T3 (test 7: d = 4, nb <= 4, nc <= 5): supports 40, full_supports 21, restrictions 1728, all *_fail 0,
       s8 816, s8_t_alive 0, w2d 504, strongF_fail 0, rowrep_cases 34176
    T4 R146, ALL linear value-degree-2 supports inside (3, 3, 3): 5661 supports, 15795 selections, disagreements 0
    T4 R146, ALL linear value-degree-2 supports inside (2, 4, 4): 6392 supports, 20432 selections, disagreements 0
    T5 Z0: tight True, value degree <= 2 True, linear True, systems with distinct b- and c-values 0,
       Hall in b True, in c True, slice covering number 3 (d = 3), full over F_2 (enumeration) 0, (QF2) 0
       random tight supports (d <= 4): supports 6000, no_system 272, no_system_but_Hall 77,
       of_these_cover_d 60, of_these_full 0
    T6 300 R136 gadgets: d_colour = T + (U_colour + m) / 2 violated 0 times, U_colour = 0 in 1 case,
       d_colour >= T + ceil(m / 2) violated 0 times
       two clauses with first literals x0, not-x0 (T = 12), 4000 colourings: (d - T, U) seen: (1, 0), (2, 2), ..., (8, 14)

Limits of the tests: F_2 only; T3 has d <= 4 and small b-, c-formats, so the open case of step (8) (t alive)
is not reached; Lemma F at d = 4 only for nb <= 5.

### Verdict

Steps (1) to (8) of round 677, format reduction, index structure of round 680, observation of 681, row
replacement, R146, R147, hereditary fullness: second AI audit: no gap found (pass 2). E327 (false dichotomy in
a remark of round 679) and M327 (reason of the padding obstruction) annotated; no registered statement
affected. Lemma F (C676) remains a conjecture. Not PROVEN.

A later pass should look at: the class (ii) of the E327 annotation (is non-fullness provable there by a claw
type argument?); step (8) with t alive (needs larger formats or a proof that it cannot occur); F_3.

## Audit pass 2026-12-20 (run 328): rounds 686 to 690 (row 26c-21x) and 691 to 696 (row 26c-21y), pass 2

Audited blob: proofs/SLICE_STRENGTH_FQ_CLAUDE.md at commit a6932cb (blob 96b0a35365), lines 1429 to 1474
(rounds 686 to 690), 1475 to 1520 (rounds 691 to 696) and the Auditor revisions of runs 173 and 174 (lines 3159
to 3197). Last research commit touching the file: 10e0184 (unchanged since pass 1). Angle of this pass:
rederive Lemma DE and the R149 induction without trusting pass 1, test Lemma DE exhaustively over several
fields including characteristic 2, test the statement S(Z, X) on exhaustive sets of restrictions, redo the
censuses with own code.

### Scope

Read completely, line by line: rounds 686 to 696, both Auditor revisions. Rounds 686, 687 (first part), 691 are
heuristic (nothing claimed beyond R147, which was audited in run 327). Data lines were NOT reproduced, except
the census of round 694 and the example of round 696.

### Findings by statement

- R148, round 687 (continued) and 688, original steps: the gap of run 173 stands (a double edge is not a whole
  component). New: it is also a gap in characteristic 2 beyond F_2 (GF(4) example, test T4). Over F_2 the
  original proof is complete; in fact over F_2 the rank-2 groups never form a cycle.
- Lemma DE (run 173): OK. Formulas for c_x, c_x' checked from C^T = B^{-1} diag; cases (bb), (cc), (bc), (cb)
  checked; exhaustive machine check below.
- Repaired proof of R148, steps (1), (2): OK. Three small points for the reader are listed in the Auditor
  revision of run 328 (sigma stays a bijection; one-element J cannot be doubled; role of tightness).
- Rounds 689, 690 (torus degeneration): OK by hand (all identities; E = 0 criterion).
- R149 (round 692): OK. Rederived: y has a mate; the mate survives (three sub-cases all make two rows of D
  proportional to e_i); c_{y2} ~ e_j, b_{y2} in span(e_i, e_j), c_y in span(e_i, e_j); cases (i), (ii); the
  three cases of the surround check; avoidance passes from R'' to R because the vectors differ only in
  coordinate i. The case 'y and w in the same group' cannot occur (it would make the mate of y deleted).
- Round 693 corollary, round 694 component statement, round 695 cancellation deletion lemma: OK.
- Round 694, census sentence: MINOR M328. '19 ... up to relabelling' is right (independent enumeration; 12 up
  to the exchange of b and c); '(212 further non-tight ones)' is a count of labelled supports in the author's
  loop, not of classes; there are 4 non-tight classes (3 with the exchange). Annotated. No consequence.
- Round 696 example: OK (rest has one PIM, no extension, remainder has two PIMs, both use (3,2,1)).

### Tests

Programs (written from the statements): audits/scripts/audit_r687_lemma_de_pass2.c,
audits/scripts/audit_r686_r696_pass2.py; the latter uses the F_2 enumerator of run 327.

    gcc -O2 -o /tmp/lemma_de audits/scripts/audit_r687_lemma_de_pass2.c
    for q in 2 3 4 5; do /tmp/lemma_de $q full; done; for q in 7 8 9; do /tmp/lemma_de $q; done
    GF(2) full: configurations 0 (no rank-2 double edge over F_2)
    GF(3) full: configurations 18432, (configuration, pattern) pairs 42496, violations 0, some cover pair can share 5568
    GF(4) full: configurations 1749600, pairs 2834352, violations 0, some cover pair can share 429624
    GF(5) full: configurations 44236800, pairs 60481536, violations 0, some cover pair can share 8330240
    GF(7): configurations 15603840, pairs 18328320, violations 0, some cover pair can share 2031816
    GF(8): configurations 59122224, pairs 66897936, violations 0, some cover pair can share 6126960
    GF(9): configurations 188375040, pairs 207735808, violations 0, some cover pair can share 15859168
    (cover-equivalence failures 0 everywhere; total time about 1 minute)

    gcc -O2 -o /tmp/full_f2 audits/scripts/audit_r674_r684_full_pass2.c
    python3 audits/scripts/audit_r686_r696_pass2.py        (about 45 s)
    T1-T3 supports 1480, full_supports 443 (d = 3: 384, d = 4: 59), restrictions 149434, clean 84030,
          clean selections 84030 (all PIM), S_inst 215308, steps 267724, stepI 298250, case_i 28080,
          case_ii 23832, cancellation groups 80037 (b-parallel 42830, c-parallel 37207), restrictions with a
          vanishing cell 115312
    T4  GF(4): the 6-cell example is a clean full restriction with double edge J_0 = J_1 = {0,1} and pendant
        edge J_2 = {0,2}; 1 of 4 PIMs of Z[{0,1}] is surrounded after adding W'; 2 cover selections, both
        without shared value, both PIMs
    T5  d = 3 all-pairs, no PIM: 23 classes without the exchange of b and c (raw 590): tight 19, not tight 4;
        15 classes with the exchange: tight 12, not tight 3; tight classes full over F_2: 0 of 12
    T6  two a-values, no PIM: {(0,0,0),(1,1,0)} tight; {(0,0,1),(0,1,0),(1,0,0)} (W) tight, not full over F_2;
        parity support, not tight
    T7  round 696 example confirmed
    T8  planted, F_3, F_5, F_7: tried 18000, tight clean full with a double edge 12542, selections without a
        shared value 94869 (all PIM), selections with a shared value 5715 (always inside a double edge),
        original recipe: 146 of 178870 selections are not PIMs
    ALL TESTS PASSED

Limits: T1 to T3 are over F_2 with d <= 4 (restrictions sampled down to 4000 per support when there are more);
over F_2 the selection of R148 has no freedom, so R148 beyond F_2 rests on T8 (planted family: a double edge on
{0,1}, every further index attached to an earlier one, optionally one singleton group; no vanishing cells) and
on the exhaustive check of Lemma DE. S(Z, X) not tested at d = 5.

### Verdict

R148 with Lemma DE, torus degeneration, R149, corollary of 693, component statement of 694, cancellation
deletion lemma: second AI audit: no gap found (pass 2). M328 (wording of a count in round 694) annotated. The
repair of run 173 (Lemma DE) is auditor text and still has no independent human reader. Lemma F (C676) is not
proved by these rounds. Not PROVEN.

A later pass should look at: S(Z, X) at d = 5 or over F_3 (needs a new enumerator); Lemma DE over GF(16) (not
needed if the hand proof is accepted); a planted R148 family with vanishing cells and with longer cycles.

## Run 329 (2026-12-20), pass 2: lines 1523 to 1567 (rounds 699 to 703, row 26c-21z) and lines 1569 to 1595 (rounds 704 to 707, row 26c-21aa)

Audited blob e8004e3798 (last commit touching the file: 88915c0, an audit commit; last research commit 10e0184
as before). Pass 1 was run 174. Angle of this pass: (i) everything of run 174 on rounds 699 to 703 was tested on
matrix images (random D, kappa), and the corrected criterion of run 174 is auditor text 'not checked by anyone
else': this pass rederives it without reading its proof first and tests R150, Lemma K' and the criterion on
restrictions of actual supports T_Z; (ii) pass 1 of rounds 704 to 707 reproduced the propagation certificate
R155: this pass does not use propagation at all and decides fullness of the census supports by exhaustion over
B over F_2, F_3, F_5, F_7 (d = 3) and F_2, part of F_3 (d = 4).

Findings, rounds 699 to 703.

- Round 699, Lemma K': OK (rederived). With all M_p diagonal the image of Psi is D_r, so dim ker Psi = d - r > 0;
  any k != 0 in ker Psi and any p in supp k work. Test a1: 1194 sampled restrictions with W = 0 on supports, a
  zero column reachable in all (Kprime_fail 0).
- Round 701, R150 and corollaries (1) to (3): no gap found (rederived: A m_jk = delta_jk e_j; ker Psi = S^perp;
  the rows move independently in A_i + ker Psi, so column p can be cleared iff some kappa in ker Psi has
  kappa_p != 0 or the column is already zero). Run 174 noted its own test of the hard direction as weak (287
  instances without a zero column). Test a1 here: 13500 restrictions of random supports (F_2, F_3, F_5; r = 2, 3;
  d = r + 1 to r + 3), of which 4746 have no zero column and no reachable one ('hard') and 2918 have no zero
  column but a reachable one; (a) by brute force over A + ker Psi agrees with (b), (c), (d) in all 13500, and
  the structure statements (A m_jk = delta_jk e_j, dim S = r + dim W) hold in all.
- Round 702, R151 normal form: OK (dim ker A = 1 and W in ker A; L != 0 since dim S = d; kappa = c e_p would give
  a zero column).
- Round 702 last clause and round 703 first sentence: the ERROR of run 174 stands (annotated there). Use by
  later text: grep for 'row space', 'R151' in proofs/, papers/, registry: proofs/LEMMA_K_ACYCLIC_CLAUDE.md
  (lines 23, 69, 79) quotes only the normal form; no file uses the false clause. Registry row R151 still carries
  the clause in its statement, with the auditor note of run 174 (registry line 1323).
- Corrected criterion of run 174 (single entry L = E_jk, d = r + 1): independently rederived, no gap found.
  My derivation: V = span{M_q} = D_r + <E_jk> (the d = r + 1 independent M_q lie in it); zero column p for
  (G B, H C) iff the r independent rank-one matrices g_i h_i^T lie in, hence span, the hyperplane U_p =
  span{M_q : q != p}; rank-one elements of V are c E_ii, e_j (delta e_j + tau e_k)^T and (tau e_j + delta e_k)
  e_k^T (a matrix diag(delta) + tau E_jk with tau != 0 has rank >= 2 as soon as some delta_i, i not in {j, k},
  is nonzero or delta_j delta_k != 0); a basis of left vectors and of right vectors forces all E_ii (i not in
  {j, k}), one element of the second kind with delta != 0 and one of the third kind with delta != 0 (two of
  the same kind share the left vector e_j or the right vector e_k); so U_p = U_{t,s}, and M_q in U_{t,s} reads
  kappa_q = t m_jj(q) + s m_kk(q). Same statement as run 174. One point that run 174 leaves implicit and that
  the first version of my test tripped on: for general (G, H) the pair (G B, H C) is NOT the (B, C)-part of any
  restriction (E_ii need not lie in span{G M_q H^T}); only the pairs with G^{-1} D_r H^{-T} inside V are. The
  criterion handles this correctly (it requires g_i h_i^T in U_p), and 'same row spaces' in the statement means
  B' = G B, C' = H C (B, C have rank r). Not a finding.
  Test a2 (on supports, brute force over GL_r x GL_r, every hit re-verified on the tensor T_Z): 535 single-entry
  hard cases (F_2, F_3, F_5 with r = 2; F_2 with r = 3), 1665 columns, 0 mismatches; reachable in all 475 cases
  with r = 2 (consequence (1) of run 174) and in 39 of 60 with r = 3.

Findings, rounds 704 to 707.

- Round 704: 'full means every M_p diagonal with independent diagonals' OK (r = d: A invertible, so all
  off-diagonal patterns m_jk vanish). Nullstellensatz step OK. Computation not rerun (no computer algebra).
- Round 705: 'all dimensions >= 4 automatically' OK (8 cells, value degree <= 2). Components: fullness passes to
  any union of a-groups (take |P| diagonal positions where the diagonals of the M_p, p in P, have an invertible
  minor and keep those rows of B, C), hence to components; perfect induced matchings of components unite. OK.
- Round 706, two-cell group lemma: rederived, OK over any field. 'S_p need distinct representatives' (a nonzero
  term of det D) and 'a value shared by two rank-2 groups needs meeting supports' (its vector is nonzero and
  lies in both coordinate spans): OK.
- Round 707, rules: sound over any field (as in pass 1).
- Direct non-fullness, new in this pass (the statements of R152, R153, R154 over small fields, without
  Groebner bases, SAT or propagation): the 19 supports of experiments/s22/r694_d3.txt have no full restriction
  over F_2, F_3, F_5, F_7 (all 19), and over F_11, F_13 for the 11 supports with min(nb, nc) = 3; the 312
  supports of r705_d4.txt have no full restriction over F_2 (all 312, program of run 327), and over F_3 for the
  120 supports with min(nb, nc) = 4 and the first 12 with min(nb, nc) = 5 (132 of 312). Exhaustive over B
  (rows up to scaling and order), linear algebra for C. This closes 'SAT runs not reproduced' of pass 1 for
  F_2, and covers the F_p timeouts recorded in round 705 for p = 3, 5, 7 at d = 3 (instance 14 included).
- Controls: new program against the run-327 program on 3000 random 6-cell supports over F_2 (263 full, 2737
  not, 0 disagreements); supports with a monomial full restriction over F_3, F_5, F_7 (d = 3) and F_3 (d = 4):
  126 of 126 found full.
- No new GAP, ERROR or MINOR point.

Tests. Build: gcc -O2 -o /tmp/a329/fullp audits/scripts/audit_r704_r707_fullp_pass2.c ;
gcc -O2 -o /tmp/a329/full_f2 audits/scripts/audit_r674_r684_full_pass2.c

    python3 -u audits/scripts/audit_r699_r707_pass2.py a1      (about 90 s)
    a1 p=2 r=2 d=3: n 1500, nozero 980, a 719, mism 0, struct 0, diag 202, Kprime_fail 0, hard 781
    a1 p=2 r=2 d=4: n 1500, nozero 770, a 1217, mism 0, struct 0, diag 38, Kprime_fail 0, hard 283
    a1 p=2 r=2 d=5: n 1500, nozero 820, a 1500, mism 0, struct 0, diag 13, Kprime_fail 0, hard 0
    a1 p=2 r=3 d=4: n 1500, nozero 624, a 1306, mism 0, struct 0, diag 430, Kprime_fail 0, hard 194
    a1 p=2 r=3 d=5: n 1500, nozero 326, a 1460, mism 0, struct 0, diag 99, Kprime_fail 0, hard 40
    a1 p=3 r=2 d=3: n 1500, nozero 1177, a 364, mism 0, struct 0, diag 41, Kprime_fail 0, hard 1136
    a1 p=3 r=2 d=4: n 1500, nozero 1014, a 773, mism 0, struct 0, diag 3, Kprime_fail 0, hard 727
    a1 p=3 r=3 d=4: n 1500, nozero 588, a 1269, mism 0, struct 0, diag 357, Kprime_fail 0, hard 231
    a1 p=5 r=2 d=3: n 1500, nozero 1365, a 146, mism 0, struct 0, diag 11, Kprime_fail 0, hard 1354
  (n: restrictions; nozero: the sampled A has no zero column; a: (a) true by brute force; diag: W = 0;
  hard: no zero column and (a) false. r = 3 uses planted unit
  columns on three cells, see the script.)

    python3 -u audits/scripts/audit_r699_r707_pass2.py a2      (about 4 min)
    a2 p=2 r=2: hard1 300, cols 900, reach 405, mism 0, cases_reach 300, multi 42, valid_GH 2400
    a2 p=3 r=2: hard1 150, cols 450, reach 236, mism 0, cases_reach 150, multi 22, valid_GH 43200
    a2 p=5 r=2: hard1 25, cols 75, reach 41, mism 0, cases_reach 25, multi 5, valid_GH 320000
    a2 p=2 r=3: hard1 60, cols 240, reach 46, mism 0, cases_reach 39, multi 3, valid_GH 1440
  (multi: codimension-one hard cases with more than one off-diagonal entry in L, skipped; valid_GH: pairs
  (G, H) for which (G B, H C) is the (B, C)-part of a restriction.)

    python3 -u audits/scripts/audit_r699_r707_pass2.py b1      (20 s)
    fullp p = 2, 3, 5, 7: supports with a full restriction: 0 of 19 each (p = 7: 16 s); full_f2: full 0 of 19
    python3 -u audits/scripts/audit_r699_r707_pass2.py b2
    b2: random d = 3 supports 3000, full 263, not full 2737, disagreements 0
    python3 -u audits/scripts/audit_r699_r707_pass2.py b3 0 2 ; ... b3 1 2      (26 s each)
    supports 156 + 156, with a full restriction over F_2: 0, refused 0
    python3 -u audits/scripts/audit_r699_r707_pass2.py b4
    p = 11: full 0 of 11 (1 s); p = 13: full 0 of 11 (2 s)
    python3 -u audits/scripts/audit_r699_r707_pass2.py b5 4 ; ... b5 5 12
    d = 4, p = 3, min(nb, nc) = 4: full 0 of 120 (3 s); min(nb, nc) = 5: full 0 of 12 (42 s)
    python3 -u audits/scripts/audit_r699_r707_pass2.py b6
    controls: 40 of 40 (p = 3, d = 3), 40 of 40 (p = 5, d = 3), 6 of 6 (p = 7, d = 3), 40 of 40 (p = 3, d = 4)

Not done: data lines of rounds 699 to 703 and F069 (author programs need SAT; not read); Groebner computations;
C707 data (d = 5, 6); d = 4 census over F_3 for the remaining 180 supports with min(nb, nc) = 5 (about 3.5 s
each with fullp, 10 minutes in total) and over F_5; the census numbers themselves (reproduced in pass 1, not
again); general L in the codimension-one hard case. No web fetch attempted.

Verdict: rounds 699 to 703: second AI audit, pass 2: no gap found in Lemma K', R150, the normal form of R151;
the ERROR of run 174 stands and its corrected criterion is confirmed by an independent derivation and by tests
on supports (still auditor text: no human reader). Rounds 704 to 707: second AI audit, pass 2: no gap found;
non-fullness of the census supports confirmed by a third method. Not PROVEN.

## Run 330 (2026-12-20), pass 2: lines 1597 to 1631 (rounds 708 to 713, row 26c-21ab) and lines 1633 to 1710 (rounds 714 to 729, row 26c-21ac)

Audited blob of the proof file: 630f6b1748 (last commit touching it: b8177db, an auditor commit; no research
commit since run 329). Read line by line: rounds 708 to 729; registry rows R156 to R159 in full; round 699 and
the R150 row for the remark of round 729. Author programs (experiments/s22/r708_* to r729_*) not read.

Angle of this pass. Pass 1 (run 175) tested R157 / R158 on restrictions CONSTRUCTED with prescribed types and
was thin at d >= 4. Here nothing is constructed: every full restriction over F_2 of every support in a
complete family is listed by exhaustion over B (audit_r708_r713_rank1_pass2.c, a copy of the run-327 lister
with a rank-one filter), and the statements are evaluated on all of them.

Findings by statement.
- R156: reread; (i), (ii) follow from case zeroing; OK (no new test: propagation level, covered by pass 1).
- R157: OK. Rederived (private c-values; Hall on the b-value graph; propagation of the i_p-coordinate).
- R158: OK. (1), (2), (3) rederived. The end cases m = 1 were written out: both cells vanishing contradicts
  delta != 0; one vanishing and one bad contradicts 'the mate of a bad cell is non-vanishing'; two bad cells
  contradict (1). One silently used fact (every rank-1 two-cell group of a full restriction has a type) is
  proved in the Auditor revision of run 330 (rank of [b_x b_y][c_x c_y]^T); MINOR, no change of statement.
- R159: OK; verified on every full restriction of d = 3 (t159), not on a sample.
- Round 713, basis changes: OK; exhaustive over GL_2(F_2)^2 and GL_3(F_2)^2 (tbasis): the pairs (G, H) with
  G E_ii H^T diagonal for all i are exactly the r! pairs G = H = permutation matrix.
- F072: phenomenon confirmed at the level of supports (723 of the 1296 (support, i, q) triples of d = 3 that are
  valid for some full restriction have a PIM of Z - G_q that does not extend); the author's 84 % (other
  population) not reproduced.
- Rounds 714 to 728: experiment records; hand sentences of 715 and 718 as in pass 1 (not retested).
- Rounds 721 / 722: counts of the input side reproduced (below). SAT side NOT reproduced.
- R161: not retested in this pass (pass 1: rederived, own solver).
- Round 729 remark. First sentence (Lemma K for all subsupports <=> block-fullness; Lemma K + Lemma F give
  C642): OK. Second sentence: ERROR E330. 'With (B, C) fixed, block-fullness is reachable iff the group
  matrices span only r dimensions' is false in the 'only if' direction. Counterexample: Z = {(0,0,0), (1,1,1),
  (2,0,1)}, B = C = I_2, r = 2 = Q(Z) (two b-values) < d = 3; M_0 = E_00, M_1 = E_11, M_2 = E_01; the span has
  dimension 3 and the groups {0, 1} are a full 2-subset through the same (B, C). In R150 terms this is the
  alternative 'A has a zero column', which the sentence drops. Correct: a full r-subset S through (B, C) exists
  iff span{M_p : p in S} = D_r for some S. Consequence: none found (grep 'block-full': only the first sentence
  is quoted, in STATUS_SUBRANK_ORDER3_CLAUDE.md line 98 and CHANGELOG); the 81 % is a lower bound. Annotated.

Tests (run from audits/scripts; build: gcc -O2 -o /tmp/a330/full_r1 audit_r708_r713_rank1_pass2.c).

    python3 -u audit_r708_r713_pass2.py tbasis
    r = 2: |GL_r| = 6, pairs with G E_ii H^T diagonal for all i: 2, not monomial 0;  r = 3: 168, 6, 0
    python3 -u audit_r708_r713_pass2.py t3            (62 s)
    d = 3: 51 partial matchings, 5 b-orbits; supports 199, with a full restriction 144 (all 144 have an
    all-rank-1 one), full and without PIM 0; full restrictions 2600916, all-rank-1 1151868, no_type 0,
    type assignments 1696356 (mixed 1235928, uniform 460428), bad cells 170004, two_bad 0, bad_mate_vanishing 0,
    choices 2804604, choice_not_pim 0, no_choice 0, R157 form: 744624 choices, not PIM 0, no choice 0
    python3 -u audit_r708_r713_pass2.py t4 5 ORBIT    for ORBIT = 4, 6, 7, 8, 9 (nb = 5, 5, 5, 4, 4; 1 to 4 min each)
    orbit 8: supports 328, full 33, restrictions 20160, rank1 3264 (all uniform), choices 3264
    orbit 9: 326, 19, 7776, 2016 (all uniform), 2016
    orbit 4: 362, 67, 310464, 88992, type assignments 95616 (mixed 42624), bad cells 4896, choices 113088
    orbit 6: 364, 111, 804096, 189696, 223008 (156960), 25920, 255648
    orbit 7: 363, 125, 847320, 245448, 296280 (240984), 126480, 334584
    sum: 1743 supports, 355 full, 1989816 full restrictions, 529416 all-rank-1, 620184 type assignments
    (440568 mixed), 157296 bad cells, 708600 choices; no_type, two_bad, bad_mate_vanishing, choice_not_pim,
    no_choice, r157_choice_not_pim, r157_no_choice, supports_full_no_pim: all 0
    python3 -u audit_r708_r713_pass2.py t4s 15 SEED   for SEED = 1, 2, 3, 4 (nb = nc = 6; 2 to 3 min each)
    60 supports (53 full), 1239024 full restrictions, 419280 all-rank-1, 521856 type assignments (386688 mixed),
    175920 bad cells, 571392 choices; all failure counters 0
    python3 -u audit_r708_r713_pass2.py t159          (about 3 min)
    d = 3: supports 199, full 2600916, index_checks 7802748, no_q 0, q_with_D_nonzero 9539244, q_minor_ok 7802748,
    q_ok_but_not_full 0; valid_pairs 1296, pairs_with_nonextending_pim 723
    (q_minor_ok = index_checks: over F_2 the Laplace expansion of an odd determinant has an odd number of
    nonzero terms; the count says exactly one such q per (restriction, i) on average, not a claim.)
    python3 audit_r721_r722_counts_pass2.py 4 ; ... 5        (1 s; about 2 min)
    d = 4: matchings 513, b-orbits 10, connected linear supports 3321, without PIM 1745
    d = 5: matchings 6345, b-orbits 16, connected linear supports 64341, without PIM 43095
    python3 audit_r729_pass2.py
    t1: M_p = E_00, E_11, E_01, dim span 3, X (groups 0, 1 full through (B, C)) True, Y (span of dimension r) False
    t2: valid 20000, X 6688, Y 932, Y_not_X 0, X_not_Y 5756

Coverage statement for d = 4: by the b/c exchange the family 'nb <= 5 or nc <= 5' is covered completely; the
supports with nb >= 6 and nc >= 6 only through the 60 samples with nb = nc = 6. Everything is over F_2 and for
all-pairs supports (the hypothesis of R157 / R158); connectedness and tightness are not imposed.

Not done: d = 5 (the lister stops at d = 4); other fields in this pass (pass 1: F_3, F_5, F_7 by
construction); R156 and R161 not retested; all author data lines (F070, F072 percentages, r710 to r712 counts,
F073 to F082, C711, C713); the SAT side of the R160 census (d = 5: '6 with a pattern, all non-tight'), which
no audit run has reproduced; author programs not read. No web fetch attempted.

Verdict: rounds 708 to 713 (R156 to R159): second AI audit, pass 2: no gap found. Rounds 714 to 729: second AI
audit, pass 2: no gap found in the hand statements except ERROR E330 in the remark of round 729 (annotated,
corrected statement given, no consequence); R160: census input counts reproduced, census itself not. Not PROVEN.

## Run 331 (2026-12-21), pass 2: lines 1713 to 1902 (rounds 731 to 748, row 26c-21ad) and lines 1904 to 1998 (rounds 749, 750, row 26c-21ae)

Audited blob of the proof file: 487646f8fb (last commit touching it: 4156b93, an auditor commit; no research
commit since run 330). Read line by line: rounds 731 to 750; the Auditor revisions of run 176 (both items) in
full, as a hostile reader of the auditor's own Lemmas C and D. Registry row R167 and its auditor note read.
Author programs (experiments/s22/r731_* to r750_*) not read. Registry rows R162, R163 not reread (pass 1 did).

Angle of this pass. Pass 1 (run 176) tested on sampled supports with an own solver (d = 3, 4, 5). Here nothing
is sampled: the lemmas about cycles and segments use only the rules of the groups on the cycle or segment, so
they are statements about a small abstract constraint system, and ALL its solutions are enumerated.

Findings by statement.
- Rounds 731 to 745: experiment records and plans; nothing claimed as proved; read only.
- (F1), (F2): OK (F1 'both cells non-vanishing': a vanishing cell would make the other carry i and j, and the
  (i, j) entry is then unpaired). (F3): OK, including forcing by a bad cell: by (B) the taken vertex has
  support {i_f, r}, r the index of a type-b group, and r would propagate to p as well, so a forced group that
  reaches p through free groups is forced by a vanishing cell (remark, not needed).
- Observation 1, selection rule ('an unpicked cell with both partners picked is non-vanishing'): OK.
- One-path Lemma in the corrected form (a), (b), (c) of run 176: OK. Original last sentences: ERROR of run 176
  stands.
- R164 with consequence (ii) of Lemma C: OK.
- Lemma S: OK, rederived. Path case of round 748: OK (supp c_w is {j} or {j, r}; chain index i_1 reaches c_x).
- Lemma C (auditor, run 176): OK, each step rederived. Sharpening found: q is g_1 or g_k (adjacent to p), and
  with a forced group q is forced and takes a b-value of p; proof in the Auditor revision of run 331.
- Lemma D (auditor, run 176): OK, steps 1 to 3 rederived.
- R165: OK through Lemmas C, D.
- R166 (Lemma T): OK (path reading as in run 176).
- R167 steps (1), (2): OK (length 2 crossed order of run 176 rederived). Step (3): per-group part OK; the
  simultaneous choice is NOT proved, and the parenthesis of run 176 that it 'follows from R158's two-forced-ends
  argument applied between consecutive forced groups' is withdrawn: the (ii) conditions of different rank-2
  groups are demands on the orientation of shared runs and on the pick of a common owner. Precise statement of
  what is missing: Auditor revision of run 331, item 4. GAP, open (known since run 176; now stated precisely).

Tests (run from audits/scripts).

    gcc -O2 -o /tmp/lcd audit_r747_r748_lemmasCD_pass2.c
    for k in 1..6, d = k + 2 (also k + 3 for k <= 3), j = 1..k + 1:  /tmp/lcd C k d j ;  /tmp/lcd D k d j     (< 1 s in all)
    mode C (Lemma C), solutions / violations of (1), (2), (3):
      k = 1: j = 1: 7 solutions (3 without vanishing cell, 2 + 2 forced one way); j = 2 (q off the cycle): 0
      k = 2: j = 1: 4 (all forced backward), j = 2: 4 (all forward), j = 3: 0
      k = 3: j = 1: 8, j = 3: 8, j = 2, 4: 0;  k = 4: j = 1: 16, j = 4: 16, others 0
      k = 5: 32, 32;  k = 6: 64, 64; others 0.  Violations of (1), (2), (3): 0 everywhere. Same counts for d + 1.
    mode D (Lemma D; contact cell w tried at both cells of q):
      k = 1, j = 1: 3 solutions = 2 with w at v_k (w and x would share both values: not a linear support) + 1
      satisfying the conclusion (no vanishing cell, c_w = c_y, c_w' = c_x)
      k >= 2: solutions only for j = k and only with w at v_k (2, 4, 8, 16, 32 for k = 2..6): exactly the
      configuration excluded in step 2 of Lemma D by linearity. Violations: 0.
    control: gcc -DNOPAIR (pairing rule of the cycle groups dropped): C 2 4 1: 232 solutions, 48 violations of
      (2), 28 of (3); C 2 4 3: 112 violations of (1); D 2 4 1: 48 violations; D 2 4 2: 48 violations.

    python3 audit_r749_r750_segments_pass2.py                 (< 1 s)
    k=1 d=3 {'sol': 3, 'T_viol': 0, 'r167_cases': 1, 'r167_viol': 0, 'crossed': 0}      (same for d = 4)
    k=2 d=4 {'sol': 1, 'T_viol': 0, 'r167_cases': 1, 'r167_viol': 0, 'crossed': 1}      (same for d = 5)
    k=3, k=4: no solution (d = k + 2, k + 3)
    control (no pairing) k=2 d=4 {'sol': 480, 'T_viol': 348, 'r167_cases': 252, 'r167_viol': 251, 'crossed': 1}

Scope of the abstract models (limits). Pinned values are private and only the rules of the cycle or segment
groups and (for cycles) of p are imposed; for segments only 'the end vector lies in the plane of p and is
nonzero' is imposed at the ends. A relaxation: what holds for all model solutions holds for all reduced
solutions; the solution COUNTS are counts of support patterns of the model, not of restrictions. The models
do not test the selection rule, (ii), Observation 1 or the path arguments (hand only in this pass; pass 1
tested them on samples).

Not done: t1 / t4 of run 176 at d = 6 (not rerun); data of rounds 731 to 750; author programs; the missing
step of R167 (not written; a complete case analysis is needed, see the revision); R162, R163 not retested.

Verdict: R162 to R166: second AI audit, pass 2: no gap found (R164, R165 through the run-176 repairs, which
now have a second auditor reading but still no human reader). R167: second AI audit: OPEN GAP as a written
proof (simultaneous compatibility of the (ii) conditions). Not PROVEN.

## Run 332 (2026-12-21), pass 2: lines 2000 to 2148 (rounds 751 to 753, row 26c-21af) and lines 2150 to 2211 (round 754, row 26c-21ag)

Audited blob of the proof file: 8bd0d79806 (last commit touching it: aaf1f7d, an auditor commit; no research
commit since run 331). Read line by line: rounds 749 to 754 (749, 750 as context), with the auditor notes of
runs 176, 177. Registry rows R168, R169, R170 read. Not read: author programs experiments/s22/r751_* to r754_*,
LEMMA_F_PROOF_CLAUDE.md (R204 / R205), Appendix B of papers/subrank_complexity.tex.

Angle of this pass. Pass 1 (run 177) tested on sampled supports with the complete solver of run 176. Here
nothing is sampled and no earlier solver is used: the local statements mention only the groups p, p', q' (or
the mutual pair), so they are statements about a small abstract constraint system; ALL sharing patterns among
the cells of these groups and ALL support patterns of their value vectors are enumerated (a relaxation of the
reduced system: values may also be held by outside groups whose rules are not imposed).

Findings by statement, row 26c-21af.
- Lemma S2: OK (0 of 10896 shared values in the model off <e_j>).
- 'degenerate ... at most one by Lemma S' (round 750, used in 751 to 753): OK; two degenerate cells never
  occur for p or for p' (hand: b_x = b_y = {j} kills the carrier at i; b_x = {j} gives c_y = {i} != {j}).
- Lemma S in the form of Step 2: OK.
- V3, F091, V4, round 752: data and rules; nothing claimed as proved; not reproduced.
- R168 Step 1: local claims OK in the stronger form 'q'' with non-vanishing cells (free not needed)'.
- R168 Step 2: shapes OK (through-contact: the vector of w is {j, k} and the value of x is on <e_j>). The
  note of run 177 stands: (a), (b) list forced takings only.
- R168 Step 3: OK; a killer is never direct / direct or through / through; never two killers.
- R168 Step 4: shape of w-bar OK in all 16 killer solutions of the model (per type of q': the F091 shape is
  the only one; w-bar is always degenerate for p'); no cell of q'' at the direct-side value of w-bar; in a
  killer configuration no cell of q'' vanishes (claim of run 177, item 1: confirmed exhaustively).
- R168 Step 5 and the theorem: the OPEN GAP of run 177 stands unchanged (compatibility of the typed
  orientations with (ii) for x; Steps 1, 4, 5). Nothing in this pass bears on it; it is a statement about
  whole components, not about the triple p, p', q'. As recorded in checklist row 26c-5i, the final proof of
  Lemma F is Appendix B of the paper (audited in runs 41 to 44), not this history sketch.

Findings by statement, row 26c-21ag.
- R169, 'L nonempty': OK; third independent enumeration: 35 sharing patterns, every one has model solutions,
  L is empty exactly for the two labellings of the crossed four-share. The crossed four-share HAS model
  solutions (2), so the rules of the pair alone do not exclude it: tightness is really used. Non-tightness of
  the crossed four-share rederived by hand over Q (the four equations give 2 gamma_0 = 2 gamma_1).
- R169 decoupling: the sketch is correct but leans on three facts it does not state; all three written out
  and proved in the Auditor revision of run 332 (MINOR, completeness of the sketch):
  (D1) H_c' and H_b' have maximal degree 2 (value degree 2), so every component is a path or a cycle; without
       this, 'oriented away from the pair' would fail for a typed cycle hanging off a pair value;
  (D2) growth lemma: along a run of type-c groups with non-vanishing cells starting at a forced-out cell, the
       supports strictly grow; hence two forced groups never face each other through free groups, and no group
       is forced toward a rank-2 value through free groups unless its index lies in the plane. This answers
       the question left by pass 1 ('two forced groups facing each other: confirm directly'): excluded by the
       rules alone, no Hall argument needed;
  (D3) a typed group adjacent to a pair value is free or forced AWAY from it.
- R170 (1): same remarks. MINOR (wording): 'an unpicked typed cell whose partners include a rank-2 pick would
  need its group''s index in I_P' is false as a blanket sentence: a type-c cell u at a b-value of a rank-2
  group exists in the model (same-side contact; 3 of 6 neighbour patterns). It is true for cross-side
  contact. The conclusion (no induced violation at u) holds: the c-value of u cannot be taken by a pick
  (argument in the Auditor revision). No consequence.
- R170 (2), Corollary: reread, OK; not retested (pass 1 did).

Tests (run from audits/scripts; all under 3 s).

    python3 audit_r751_r753_ownerpair_pass2.py 4
    patterns 3854 (per type of q'' 1927), sol 26452, p_nodeg 2204, p_onedeg 24248, shared 10896, through 144,
    killers 16, wbar_degenerate 16; F1, S2, deg2, deg2p, lemS, st1a, st1b, st1c, st1d, st2, st2b, qvan, C1, C2,
    st4x, kk: all 0
    python3 audit_r751_r753_ownerpair_pass2.py 5
    sol 47172, p_nodeg 3884, p_onedeg 43288, shared 19856, through 144, killers 16; all failure counters 0
    python3 audit_r751_r753_ownerpair_pass2.py 4 nopair       (control: pairing rule dropped)
    sol 7398188, F1 3341656, lemS 2590736, st1b 4928, st1d 15184, st2 3920, st2b 5280, qvan 1008, C2 2016,
    st4x 864 (S2, deg2, st1a, st1c, C1, kk stay 0: they do not use the pairing rule)
    python3 audit_r754_mutualpair_pass2.py
    sharing patterns 35, sol 315, patterns_with_solution 35, crossed_sol 2; L empty exactly for the two crossed
    patterns; typed neighbour: 6 patterns, 3 with u vanishing (all forced away), 3 with u non-vanishing (u''
    non-vanishing, b_u'' = b_u + {index}); 0 failures
    python3 audit_r754_forced_runs_pass2.py
    m = 1: B 0;  m = 2: A 0, B 0 (control without pairing: A 69696, B 3168);  m = 3: A 0, B 0

Scope of the abstract models (limits). Relaxations: counts are counts of model patterns, not of restrictions
or supports. They test the local statements only. Not tested here: the selection rule, (ii), any orientation
statement (hand only in this pass), V5 as a rule (pass 1: 65372 solutions), F = L and F = PIM(Z_P) as
statements about whole supports (pass 1: 42470 solutions).

Not done: author data of rounds 751 to 754 and author programs; R204 / R205 in LEMMA_F_PROOF_CLAUDE.md;
segments with m >= 4 in audit_r754_forced_runs_pass2.py (the hand proof of D2 is for all m); R170 (2) and the
Corollary not retested.

Verdict: Lemma S2, R168 Steps 1 to 4 as local statements: second AI audit, pass 2: no gap found. R168 as a
written proof: second AI audit: OPEN GAP (unchanged since run 177). R169, R170, Corollary: second AI audit,
pass 2: no gap found; three implicit facts of the decoupling written out, one sentence of R170 (1) corrected
in the Auditor revision (MINOR). Not PROVEN.

## Audit pass 2026-12-21 (run 333, pass 2): rounds 755 and 756 (structure lemma, R171, Corollary, RC5 / R172, R173)

Audited text: proofs/SLICE_STRENGTH_FQ_CLAUDE.md, blob ece220bb17 (HEAD 6764aa0), lines 2213 to 2317 (from 'Round
755: owner cycles of length >= 3' to the end of 'Round 756: d = 6 census complete (R173)'), with round 754 (R169,
R170, lines 2150 to 2206) reread for the interface of the Corollary. Read line by line. Angle of this pass,
different from run 178 (sampled supports with a solver): the structure lemma, R171 and the rank-2 part of
sentence (e) of R172 on an ABSTRACT model, exhaustively: all local patterns, all sharings, values of any degree,
cycles of length 3 to 6 (run 178 had seen lengths 3 and 4 only), with attached off-cycle children.
NOT done: author programs and data (r755_*.py, r756_*.py, coverage table), the d = 6 census of R173,
LEMMA_F_PROOF_CLAUDE.md, anything about typed groups in R172 (hand reading only).

Findings by statement.
- Structure lemma S1 to S3: OK. Rederived from the two rules without reading the proof: with plane {i, j}, the
  rules are carrier at i and at j and the two pairing equivalences b_x[i] c_x[j] <-> b_y[i] c_y[j],
  b_x[j] c_x[i] <-> b_y[j] c_y[i]. If b_x = {i}: carrier at j is in y, so j is in b_y and in c_y; then
  b_y[j] c_y[i] must equal b_x[j] c_x[i] = 0, so c_y = {j}. The other three cases are the same after exchanging
  b / c and i / j. S2, S3 follow as written. Enumeration written anew: 7 patterns of 256, none with an empty
  vector, S1 to S3 hold, an i-cell exists iff a j-cell exists (agrees with run 178).
- Theorem R171: OK for linear supports (hypothesis made explicit by run 178). New in this pass: (i) values of
  degree 3 or more do not matter (a value common to three cycle groups would have the zero vector; two cells of
  one group cannot share a value on a linear support); (ii) exhaustive on the abstract cycle for m = 3, 4, 5, 6:
  every choice allowed by the rule is a perfect induced matching of the cycle cells; (iii) the mirror rule
  (non-j-cells) also works, as the symmetry of the two rules in i and j predicts; (iv) consequence of 'i-cell iff
  j-cell': when a cycle group has an i-cell, the rule picks its j-cell. Control: without linearity the rule fails
  (512 of 2299 solutions at m = 3), which contains the example of run 178.
- Corollary (C718, all-cycle case): OK relative to R169 and R170. Interface checked: R170 reduces the question to
  a PIM of Z_P; different cycles have disjoint index sets, so share no values; R171 (m >= 3) and L nonempty (m = 2,
  tightness) give a PIM of each cycle; a union of PIMs of value-disjoint sub-supports is a PIM.
- R172 (sketch): OPEN GAP as a written proof, unchanged (run 178: sentences (a) and (c)). One more sentence is
  false as written, MINOR because the rule is not affected on the rank-2 part:
  (e) 'attached children share only with a cycle group's i-cell, which stays unpicked'. A child k of the cycle
  group p_t (plane {i_k, i_t}) can share the value with vector e_{i_t} with the j-cell of the cycle PREDECESSOR
  p_{t-1} (plane {i_{t-1}, i_t}): child and predecessor are siblings at the index i_t. That cell is PICKED by
  the rule of R171 (iv above). Smallest instance: p_{t-1} and k both with the diagonal pattern
  x = (b, c) = ({j}, {j}), y = ({i}, {i}), the two x-cells sharing their b-value; picks: x in p_{t-1}, y in k; the
  unpicked j-cell of the child has lost its b-value to a pick. Sentence (c) has the same oversight ('siblings,
  whose picks are non-j-cells': true for off-cycle siblings only).
  What remains true (proved here and confirmed exhaustively): the unpicked j-cell x of the child loses AT MOST ONE
  value to rank-2 picks. Proof: x has a vector exactly e_{i_t}, say b_x; by S1 the index i_t is in c_x. A rank-2
  cell sharing c_x needs c_x in a second plane, so c_x = e_{i_t} (the child's own children have planes
  {., i_k}, and i_k alone is not c_x). The holders of a vector e_{i_t} are: the i-cell of p_t (unpicked), j-cells
  of other off-cycle children of p_t (unpicked) and the j-cell of p_{t-1} (one cell, by S3; picked). On a linear
  support that one cell cannot share both values with x. QED.
  Consequence for the open gap: the j-cell of a child of a cycle group is one more cell with a value lost
  deterministically, so the typed groups holding its other value on their edge side (type b at c_x, or type c at
  b_x) must be oriented away from it; by (D3) of run 332 none of them is forced toward it, and the simultaneous
  compatibility is the same open point as in (c) (F109 / A1). No counterexample to RC5 is known (run 178: 0
  failures in 199727 solutions on tight supports; this configuration was not counted separately there).
- R173: not re-audited (run 178: counts 93255 and 29 confirmed, census not reproduced).

Tests (audits/scripts/audit_r755_r756_cycle_children_pass2.py; arguments: cycle length, then the cycle groups to
which children are attached).

    python3 audit_r755_r756_cycle_children_pass2.py 3
    local patterns 7, solutions 1799, rule choices 2064; zero, S1, S2, S3, ij_iff, r171, dual: all 0
    python3 audit_r755_r756_cycle_children_pass2.py 3 nonlinear        (control)
    solutions 2299, r171 512, dual 512
    python3 audit_r755_r756_cycle_children_pass2.py 4
    solutions 22017, rule choices 26400; all 0
    python3 audit_r755_r756_cycle_children_pass2.py 5
    solutions 267911, rule choices 336192; all 0
    python3 audit_r755_r756_cycle_children_pass2.py 6                  (40 s)
    solutions 3263313, rule choices 4285056; all 0
    python3 audit_r755_r756_cycle_children_pass2.py 3 0                (one child at p_0)
    solutions 31537 (3264 with a value of degree >= 3), e_only 11936, e_pick 11936, rc5 0, lost2 0
    python3 audit_r755_r756_cycle_children_pass2.py 3 0 0              (two children at p_0; 9 s)
    solutions 717143 (185216 of degree >= 3), e_only 495808 = e_pick, rc5 0, lost2 0
    python3 audit_r755_r756_cycle_children_pass2.py 3 0 1              (children at p_0 and p_1; 8 s)
    solutions 561623, e_only 430336 = e_pick, rc5 0, lost2 0
    python3 audit_r755_r756_cycle_children_pass2.py 4 0                (5 s)
    solutions 385031, e_only 145568 = e_pick, rc5 0, lost2 0

e_only counts (child cell, cycle cell) pairs that share a value where the cycle cell is not the i-cell of the
owner; e_pick = e_only says that this cycle cell is always a picked one. rc5 = 0: cycle groups non-i-cells and
children non-j-cells are a perfect induced matching of all model cells in every solution.

Scope of the model (limits). Rank-2 groups only: no typed group, no outside group, so nothing here bears on the
open part of R172. Solutions are model patterns (support patterns of the vectors with a sharing), a relaxation of
actual reduced solutions; children of children and 2-cycles are not in the model.

Verdict: structure lemma, R171 (linear supports), Corollary: second AI audit, pass 2: no gap found. R172: second
AI audit: OPEN GAP as a written proof (unchanged); sentence (e) corrected in the Auditor revision of run 333
(MINOR). R173: not re-audited in this pass. Not PROVEN.

## Audit pass 2026-12-21 (run 334, pass 2): rounds 757 to 768 (row 26c-21ai: 760 reformulation, 761 deletion lemma and pivot cases, R174, 767, 768)

Audited blob of proofs/SLICE_STRENGTH_FQ_CLAUDE.md: d82ffc1c07 (HEAD 14c5f41; only auditor commits since run 178).
Lines 2317 to 2541 read completely. Angle of this pass, different from run 178: (i) the auditor's own corrected
pivot criterion of run 178 was reread cold and tested by a third, independent method on all X, not only on those
with the hypothesis of the round; (ii) R174 enumerated completely where run 178 did not go (F_2 at r = 4, F_3 at
r = 3 with both weights); (iii) the example of F093 quoted in round 760 checked by hand.

Scope NOT covered (unchanged from run 178): every data line of rounds 757 to 768 (CEGAR and Groebner runs, pattern
systems, counts on sampled supports), the author programs under experiments/s22/, proofs/LEMMA_F_PROOF_CLAUDE.md
(round 757 is only a pointer to it), and Lemma F itself, on which the reformulation of round 760 is conditional.

Findings by statement.

1. Round 759, normal form A = [I | N]: not without loss of generality (author's own correction, round 767 / F096;
   inline note of run 178). Reread: the stabilizer of the unit tensor in the first factor is monomial, so
   left multiplication of A by A_R^{-1} changes the target unless A_R is monomial. OK as annotated.

2. Round 760, reformulation (codimension-one Lemma K iff nu_ind >= r, given Lemma F on the supports Z - G_p).
   Both directions rederived: Z - G_p has r groups, so Q(Z - G_p) = r iff it has a full restriction; it is tight
   of degree 2 as a subsupport; a PIM of Z - G_p is an induced matching of Z because the a-value p is unused;
   conversely an induced matching of size r = d - 1 misses exactly one group. OK, conditional on Lemma F as run
   178 says (only for 'Lemma K implies nu_ind >= r').
   F093 example quoted there (FAILED_APPROACHES.md): Z' = {(0,1,2), (0,2,3), (0,3,1), (1,0,2), (2,1,0)}.
   Checked by hand: tight (labels u_a = (0, 1, 5), u_b = (0, 1, 2, 4), u_c = (-6, -4, -1, -2)); no PIM (the cell
   (0,1,2) shares b = 1 with (2,1,0); with (0,2,3) or (0,3,1) the cell (0,1,2) lies in the product of the
   coordinate sets); full restriction over EVERY field, not only F_2: b_0 = c_2 = e_i, b_1 = c_0 = e_j,
   b_2 = -e_j, c_3 = e_i, b_3 = c_1 = e_k gives M_1 = E_ii, M_2 = E_jj, M_0 = E_ji - E_ji + E_kk = E_kk. OK.

3. Round 761, image-level deletion lemma (first sentence): reread, OK ((I, B, C) restricted to the groups other
   than q maps Z - G_q onto the tensor with slices E_ll and X; a 3-tensor of format r x r x r has subrank r iff
   it is equivalent to <r>, since <r> is concise).

4. Round 761, 'special cases' sentence: ERROR of run 178 confirmed by a third method, and the corrected criterion
   COMPLETED (MINOR addition): run 178 proved, for X[k,k] != 0, 'equivalent to <r> iff S is diagonal off row and
   column k'. The case X[k,k] = 0 was left out. Statement of run 334:

       Let V = <E_ll (l != k), X>. If X[k,k] = 0, the tensor with these slices is never equivalent to <r>.

   Proof. Suppose V = P Diag Q with P, Q invertible. The rank-one elements of V are, up to scalars, exactly the r
   matrices P E_ii Q = u_i v_i^T, with (u_i) independent and (v_i) independent. The r - 1 matrices E_ll = e_l e_l^T
   (l != k) lie in V and have rank one, so they are r - 1 of these; the last one, u v^T, has u outside
   <e_l : l != k> and v likewise, hence u_k != 0 and v_k != 0 and its (k,k) entry is nonzero. But every element of
   V has (k,k) entry c X[k,k] = 0. Contradiction. QED.

   So the complete criterion is: the tensor with slices E_ll (l != k) and X is equivalent to <r> if and only if
   X[k,k] != 0 and X[m,m'] X[k,k] = X[m,k] X[k,m'] for all m != m' outside k. The proof of run 178 (item 1 of its
   Auditor revision) was reread: P, Q there are the shears; an invertible element of V has c != 0 and is block
   diagonal; N_l N_m and N_m N_l have row spaces <e_m^T> and <e_l^T>, so both vanish; correct.
   Remark: in the setting of the round X + N Y = E_kk, so X[k,k] = 0 means Y[k,k] = 1/N: then the image-level
   deletion of q is impossible, and that of p_k is governed by the same criterion applied to Y.

5. Round 761, remark on the spurious pattern (two terms with b-support {0,1} and c-support {1,2} cannot give E_11
   on rows {0,1} x columns {1,2}): rederived (rank one forces parallel b's or parallel c's, and then the column or
   row space is spanned by a vector of full support). Enumerated over F_2, F_3, F_5, F_7: 0 solutions. OK.

6. Round 766, R174 (Sylvester rule). Proof reread: rank(B W C^T) >= rank(B W) + rank(C) - 4 with 4 the inner
   dimension; <e_k> = column space of s E_kk lies in the column space of B (and <e_k> in that of C by transposing);
   if rank B <= 2 the b_i lie in a plane <e_k, w> (in <e_k> if rank B = 1). OK. The weights N and the scalar s can
   be absorbed in the vectors (scale b_3, b_4 by N and all b_i by 1/s), so they play no role in the lemma: the
   two F_3 enumerations below agree digit for digit, as they must.
   Complete enumerations (new): F_2, r = 4 and F_3, r = 3: no solution with rank B + rank C > 5, none violating
   the pattern rule, none violating the sharper form 'rank B <= 2 implies equal b-supports outside k' (dually C).
   The bound 5 is attained and in most solutions exactly one side has equal supports, so the rule cannot be
   strengthened to both sides. Registry row R174 agrees with the lemma as proved.

7. Round 767. Rank rules: alpha = (N_m, -N_l) is nonzero in both entries for l, m in K = supp N; Sylvester gives
   2 >= rank B + rank C - 4; void at r = 3 as the text says. Corrected normal form M_p + N_p M_q = D_p with
   D_p = sum_k (A_R^{-1})[p,k] E_kk: rederived, OK.

8. Round 768, reformulation of |K| = 1: T' (a-values p and q merged with weight N_p) is a restriction of T, so
   Q(Z) >= Q(T') and (I, B, C) maps T' to independent diagonal slices. OK, with the reading note of run 178
   (weighted tensor, not the support, outside F_2).

Tests (all from audits/scripts/).

    python3 audit_r761_r766_pivot_sylvester_pass2.py p1 2 3
    F_2, r = 3: X tested 512; equivalent to <r>: 64; agreement with the criterion: 512 of 512; first disagreement: None
       X[k][k] = 0: 256, of them equivalent to <r>: 0;   original hypothesis of round 761: 64, of them equivalent: 36 (false: 28);   rank-one points in a full space: 3
    python3 audit_r761_r766_pivot_sylvester_pass2.py p1 3 3
    F_3, r = 3: X tested 19683; equivalent to <r>: 1458; agreement with the criterion: 19683 of 19683; first disagreement: None
       X[k][k] = 0: 6561, of them equivalent to <r>: 0;   original hypothesis of round 761: 1458, of them equivalent: 450 (false: 1008);   rank-one points in a full space: 3
    python3 audit_r761_r766_pivot_sylvester_pass2.py p1 2 4            (all 65536 matrices; about 15 s)
    F_2, r = 4: X tested 65536; equivalent to <r>: 512; agreement with the criterion: 65536 of 65536; first disagreement: None
       X[k][k] = 0: 32768, of them equivalent to <r>: 0;   original hypothesis of round 761: 512, of them equivalent: 144 (false: 368);   rank-one points in a full space: 4
    python3 audit_r761_r766_pivot_sylvester_pass2.py p1 5 3 20000      (random sample, seed 334)
    F_5, r = 3: X tested 20000; equivalent to <r>: 623; agreement with the criterion: 20000 of 20000; first disagreement: None
       X[k][k] = 0: 3982, of them equivalent to <r>: 0;   original hypothesis of round 761: 633, of them equivalent: 83 (false: 550);   rank-one points in a full space: 3
    python3 audit_r761_r766_pivot_sylvester_pass2.py p1 3 4 20000      (random sample, seed 334)
    F_3, r = 4: X tested 20000; equivalent to <r>: 15; agreement with the criterion: 20000 of 20000; first disagreement: None
       X[k][k] = 0: 6657, of them equivalent to <r>: 0;   original hypothesis of round 761: 13, of them equivalent: 2 (false: 11);   rank-one points in a full space: 4
    python3 audit_r761_r766_pivot_sylvester_pass2.py p2 P   (P = 2, 3, 5, 7)
    full-support tuples 1, 256, 65536, 1679616; solutions 0, 0, 0, 0

    gcc -O2 -o sylv audit_r766_sylvester_pass2.c
    ./sylv 2                                                            (1 s)
    F_2, r = 4, N = 1: solutions 740160; rank B + rank C > 5: 0; = 5: 534240; pattern rule violated: 0; sharp form violated: 0; exactly one side with equal supports: 604800; rank B >= 3: 302400
    ./sylv 3                                                            (about 40 s)
    F_3, r = 3, N = 1: solutions 31901040; rank B + rank C > 5: 0; = 5: 21565440; pattern rule violated: 0; sharp form violated: 0; exactly one side with equal supports: 22457088; rank B >= 3: 12130560
    F_3, r = 3, N = 2: the same seven numbers

The count 28 of false cases over F_2, r = 3 agrees with run 178 (found there by complete search over GL_3 x GL_3);
the method here (enumerate V, collect the rank-one points, look for r of them with independent left and right
factors) shares no code and no criterion with run 178. The test of 'equivalent to <r>' is exact.

Verdict: round 760 reformulation (conditional on Lemma F), image-level deletion lemma, remark on the spurious
pattern, R174, rank rules and corrected normal form of 767, reformulation of 768: second AI audit, pass 2: no gap
found. 'Special cases' sentence of round 761: ERROR of run 178 confirmed; corrected criterion completed for
X[k,k] = 0 (MINOR). No new GAP or ERROR. Not PROVEN.
