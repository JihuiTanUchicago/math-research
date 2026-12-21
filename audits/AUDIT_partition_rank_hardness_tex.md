# Audit of papers/partition_rank_hardness.tex

## Pass 1, 2026-12-12 (run 182): lines 1 to 111 (Introduction, Preliminaries with Lemma 2.1, Section 3: Theorem R094, corollary, R096, R097)

Audited blob: 504bb22 (before the auditor revision). The notes behind these statements
(proofs/SLICE_STRENGTH_FQ_CLAUDE.md, rounds 541 to 560) were audited in run 163 (rows 26c-21c, 26c-21d). This
pass reads the paper text alone; every proof in the slice was rederived by hand. The results table of the
introduction is a list of claims proved later in the paper: not checked in this pass.

### Findings

- Lemma 2.1 (constant-sum labelling). Statement OK (this is the correct hypothesis; the summary in round 542 of
  the notes was the false one, see run 163). Proof: MINOR, repaired by one added parenthesis. The sentence 'every
  label is alpha K + sum eps_j 4^j with alpha in {-1, 0, 1}' is false when an edge with a private vertex contains
  the last vertices of a >= 3 edges of M (k >= 4): the designated private vertex gets alpha = 1 - a. Uniqueness
  of the expansion survives (lower part < K/3 in absolute value, coefficients in {-1, 0, 1} because the edges of
  M are disjoint). The step 'distinct vertices receive distinct signed sets' was written out in full by the
  auditor: from the signed set of a designated private vertex p of e one recovers a, the M-edges m with last
  vertex in e (each has a vertex outside e, which appears with sign +), the sets e cap m, and the remaining
  fresh vertices of e minus p (sign -); so the signed set determines e minus p, and the hypothesis gives e. The
  three possible collisions (with a fresh power, with a last vertex of M, with another designated private
  vertex) each force 'e minus p is contained in another edge'.
- Theorem R094 (prk(C_k(T)) = sr(T)). OK. Upper bound: the lift is C_k applied term by term. Lower bound: K has
  dimension >= n - t, v in K equal to 1 on an information set, the contraction by v kills the t bad terms and
  keeps partition rank <= 1 for the others; the n - |S| <= t missing slices are added back as partition-rank-one
  terms (for k = 1 they are slices of T). Remark on F_2: OK.
- Corollary (NP-hardness for d >= 4). OK given the cited theorem of Blaser et al. (not read) and the
  Sawin-Tao lemma (cited).
- Example sum x_a y_b z_{n-1-a} w_{n-1-b}: antichain support, covering number n, partition rank 1. OK.
- Theorem R096. OK. Checked: existence of the functional for s outside Lead(Y) (e_s is in the projection of Y
  to the positions >= s exactly when s is a leading position); Lead(V_1 (x) F + F (x) V_2) = P_1 x [n] cup
  [n] x P_2 (inclusion by the product functional, equality by dimension r_1 n + r_2 n - r_1 r_2); the functional
  Phi psi_3 psi_4 kills all four kinds of terms and picks T(s) by the antichain property.
- Theorem R097. OK. The 0/1 choice of lambda_c in increasing order works because psi^(c') vanishes below c';
  no cancellation by injectivity of the projection to the first d - 1 coordinates; the cover has at most
  (r - r_d) + |P| <= r slices. Example R (x) (w_0 + w_2): partition rank 1, covering number 2 when sc(supp R) >= 2.
  OK.

### Test

    python3 audits/scripts/audit_prk_paper_lab.py     (2 s)
    hypothesis satisfied: instances, instances with a label of K-coefficient outside {-1,0,1}: {2: (4000, 0), 3: (4000, 0), 4: (4000, 0), 5: (4000, 0)}
    negative control (last hypothesis violated, k = 3): non-injective labellings in 2000 of 2000
    k = 4 example: label of the private vertex = -2 K + lower terms; labels injective, sums constant

The labelling of the proof, implemented from the paper text with random choices of the last and designated
vertices: constant sums, injective labels and the antichain property on 16000 random hypergraphs satisfying the
hypothesis; with the last hypothesis violated the labelling is never injective. (The random generator uses at
most two M-edges, so alpha = -2 only occurs in the deterministic example.)

Not tested by machine in this pass: R094, R096, R097 (hand proofs only; exact partition ranks need a solver).

### Verdict of pass 1 (lines 1 to 111)

second AI audit: no gap found; one MINOR in the proof of Lemma 2.1 repaired by an added parenthesis (marked by a
comment line). The tex compiles. Next slice: from line 112 (Section 4, inapproximability: R100, R101, R102,
R114, the direct reduction with the gap lemma); check there that every 'value a or b' claim has both bounds
(lesson 111).

## Pass 2, 2026-12-12 (run 183): lines 112 to 200 (Section 4: R100, R101, R102, R114, the direct reduction with the gap lemma; Section 5: R098, R099, corollary, R116)

Audited blob: 2865321 (commit 2ca8207), before the auditor revisions of this run. The notes behind these statements
were audited in runs 163 to 166 (proofs/SLICE_STRENGTH_FQ_CLAUDE.md); this pass reads the paper text alone and
rederives every proof by hand.

### Findings

- Theorem R100. OK as a reduction; MINOR, repaired by one parenthesis. Checked: the hypergraph {u, v, p_uv} is
  3-partite; Lemma 2.1 applies (G simple, so no second edge contains both u and v; if u itself has degree one,
  the other two vertices of the edge include the private p_uv); VC(H) = VC(G); sr = sc = VC(H) by Sawin-Tao;
  transfers by R094 (partition rank), R098 (cubic strength), R099 with the copy construction (slice strength: the
  copy support is an antichain with the same covering number, since a slice w^i = c can be replaced by z = c).
  MINOR: 'except for K_4 components' left the K_4 components untreated; one parenthesis added (remove them,
  VC(K_4) = 3, additive constants on both sides keep the ratio).
  Citations, checked this run through a web reader only (first 40 000 characters of each PDF; statements, not
  proofs): Berczi et al., arXiv:1612.00156, Section 3 states that vertex cover on k-partite graphs with the
  partition given in the input is hard within 2(k-1)/k - eps under UGC (their own result, Section 3.5): matches
  the use in R100 (k = 3) and R101. Chlebik-Chlebikova (100/99 on 3-regular graphs): not opened.
- Theorem R101. OK. Lemma 2.1 on all d coordinates (every edge has d - 2 >= 1 private vertices); for d >= 4 at
  least one of the first three coordinates of every edge is private, so the projection to them is injective, and
  the projected 3-uniform hypergraph satisfies the hypotheses of Lemma 2.1 (a projected edge with exactly one
  private vertex is {u, v, p} with uv an edge of the simple graph G; with two or three private vertices the
  'other' vertices contain a private one). R097 then gives prk = sc = VC(G).
- Theorem R102. OK as a reduction, conditional on the bounded-degree form of the 1.36 hardness. MINOR
  (citation), annotated: the paper quotes [DS] alone; the registry row quotes arXiv:1502.03316 Cor. 15. That
  paper (read through the web reader) states Theorem 23 'for any unweighted graph with bounded degrees' and
  attributes it to Corollary 2.3 and Appendix 8 of Dinur-Safra; Corollary 15 is the triangle-free bounded-degree
  form. One parenthesis with this pointer added. The auditor did not read [DS]: R102 stays conditional on this
  attribution. (R102 is superseded by R114 for d >= 6 in any case.)
- Theorem R114. OK. sc = VC(H) (private indices replaced by vertices); Lemma 2.1 with k + 1 parts (H has no
  repeated hyperedges); S_{D-1,1} = sr by R099; GR_D <= prk is the first sentence of the proof of R117 (read:
  a partition-rank-one term has a factor without x_D, so T(x, .) vanishes where the r such factors vanish);
  GR_D = VC(H) because T(x, .) = 0 iff every product prod_{v in e} x_v vanishes (test T5). Hardness factors of
  Guruswami-Sachdeva-Saket as quoted (k/2 - 1 + 1/(2k) - eps for k >= 4, k/2 - eps under UGC for k >= 3): from
  the auditor's memory of the abstract, not opened.
- The gadget G_phi. MINOR, repaired by one parenthesis. Checked: by the Chinese remainder theorem each (part,
  polarity) class has exactly three nodes among c_0..c_17; a variable has three occurrences, so distinct nodes
  exist; 3-clause edges are pairwise disjoint; a local edge shares at most one vertex with any clause edge whose
  literal nodes belong to different variables. The exception: a copy cycle of length one gives the clause
  (Z or not Z), a 2-clause on two nodes of the same gadget; placed on c_0 (positive, part 0) and c_1 (negative,
  part 1) it shares both non-private vertices with the local edge {c_0, c_1, f_0}, and the last hypothesis of
  Lemma 2.1 fails (the two private vertices would get the same label). Test T2. Repair: choose non-adjacent
  nodes (c_0, c_7), or give such a variable no cycle. No effect on the theorems (Feige's instances have every
  variable in exactly 5 clauses).
- Lemma 4.5 (gap). OK. Upper bound: the 9 true nodes per gadget cover the 18-cycle and every satisfied clause
  edge. Lower bound: after replacing private vertices the cover consists of literal nodes, |C| = sum (9 + ex_k);
  a gadget with ex_k = 0 holds exactly its true nodes, so false nodes of the cover lie in gadgets with ex_k >= 1,
  at most 3 clause-used nodes each. (In fact at most 2 false used nodes per variable, so the constant 1/3 can be
  1/2; not needed.) Test T1: exact VC and exact minUnsat on 372 random instances (n = 3 to 12): the bounds
  hold, with VC = 9n + minUnsat in every instance, as the paper reports for its own checks.
- Direct reduction. OK. minUnsat(phi) >= minUnsat(psi)/B rederived (unsat_psi <= unsat3 + B * #inconsistent
  variables <= B * unsat_phi); 9n + eps m/(3B) = 9n (1 + eps/(81B)) with n = 3m. Test T3. Both sides of the gap
  are proved (lesson 111): YES instances have sr = 9n exactly by the two bounds of the lemma.
- Theorem R098. OK. The limit W_0 is the associated graded of W for the weight filtration: same dimension,
  graded, and f vanishes on it because f vanishes identically on (t^a, t^b, t^c) W for every t (f is
  multihomogeneous) and vanishing on a subspace is a closed condition. Remark (not needed): W_0 is defined over
  F, so the proof gives sr_F <= str_F, that is equality over every field, in agreement with the quoted remark of
  Adiprasito-Kazhdan-Ziegler.
- Theorem R099 and the corollary. OK (same proof with d groups; a multilinear form vanishing on
  A_1 x ... x A_d has a slice decomposition with sum codim A_j terms).
- Theorem R116. OK. f and grad f lie in the ideal (g_i, h_i) in every characteristic; the stratification is
  exact: for v outside S every term of d f / d x_v contains a variable of S; for v in S the equation is one
  nontrivial linear equation in the z_e with e cap S = {v}, and these sets are disjoint. Test T4 (point counts
  over F_2, F_3 equal the stratum formula). The factor (k/2 - 1 + 1/(2k))/2 exceeds 1 only for k >= 6 (D >= 7),
  k/4 only for k >= 5: stated correctly in Theorem R117 of the paper; the registry row R116 says D >= 8
  (already recorded in run 166, M1).

### Test

    python3 audits/scripts/audit_prk_paper_sec4.py     (15 s)
    T1 gadget: Lemma 2.1 hypotheses hold, 3-partite; (n, minUnsat, VC - 9n): count
        (3, 0, 0) 150   (6, 0, 0) 147   (6, 1, 1) 3   (9, 0, 0) 57   (9, 1, 1) 3   (12, 0, 0) 11   (12, 1, 1) 1
       VC = 9n + minUnsat in every instance: True
    T2 cycle of length 1, clause on adjacent nodes c_0, c_1: hypothesis of Lemma 2.1 holds: False ; on c_0, c_7: True
    T3 copy cycles: minUnsat(psi)/B <= minUnsat(phi) <= minUnsat(psi) on 400 random formulas (n = 3m <= 15); largest ratio minUnsat(psi)/minUnsat(phi) seen: 1.0
    T4 R116: #V(grad f_H)(F_p) = sum over covers S of (p-1)^(|V|-|S|) p^(|E|-lone(S)) in 80 cases (p = 2, 3); VC <= psi <= 2 VC; pairs (VC, psi) seen: [(1, 2), (2, 4)]
    T5 R114: #{x: T(x,.) = 0}(F_p) = sum over covers S of (p-1)^(|V|-|S|) in the same cases

Limits of the tests: T1 has only 7 instances with minUnsat = 1 and none with minUnsat >= 2 (random mixed
formulas are mostly satisfiable); the lower bound of the gap lemma is therefore tested weakly, and rests on the
hand proof. T4 instances are tiny (at most 6 vertices, 4 edges) and all have psi = 2 VC.

### Verdict of pass 2 (lines 112 to 200)

second AI audit: no gap found; three MINOR points repaired by added parentheses (K_4 components in R100; source
of the bounded-degree 1.36 in R102; copy cycle of length one in the gadget), each marked by a comment line.
Conditional on the quoted hardness theorems for vertex cover (statements of two of them seen through a web
reader, none of the proofs read).

## Pass 3, 2026-12-12 (run 183): lines 201 to 262 (Section 6: R103, R107, R109, Remark F038, R108, R106, R104, R105)

Audited blob: 2865321 (before the auditor revisions of this run). Notes audited in run 164 (rows 26c-21e, f).

### Findings

- Theorem R103. OK. Equations x_u y_v for the edges between V_1 and V_2 and one f_w per w in V_3, linear in
  private variables that occur nowhere else; codimension of the stratum (A, B) is |A| + |B| + #{w : N(w) not in
  A cup B}; this set of vertices is a cover, and a minimum cover gives equality.
- Theorem R107. OK; the last sentence of the proof is a sketch, written out here. Piece for the exact zero set S:
  if |L(c)| = 1 the equation is a nonvanishing monomial; if |L(c)| >= 2 at most one surviving edge at c is in M,
  so another one, e_c, has a private x- or y-coordinate, which occurs in no other monomial; solving f_c for it
  shows that the piece is the graph of a map over the open subset {rest_c != 0 for all c} of a torus, and
  rest_c is a nonzero polynomial (distinct monomials) not involving the solved coordinates of other c. So a
  piece with no |L(c)| = 1 is nonempty of codimension |S| + #{c : |L(c)| >= 2}. Lower bound: S cup {c : L(c)
  nonempty} is a cover. Upper bound: take a minimum cover C, S = its x- and y-vertices. L(c) is empty for c
  outside C and nonempty for c in C (minimality). If |L(c)| = 1 for some c in C, replace c by the x-coordinate of
  its surviving edge: still a minimum cover, with one z-vertex less, so the procedure stops, at a piece of
  codimension |C| = VC(H). Test T1 (the procedure was needed in 230 of 400 instances).
- Theorem R109. OK: the argument above uses only 'at every non-private c at most one edge has no private x- or
  y-coordinate'. Symmetry of GR in the three factors is quoted from KMZ.
- Remark F038. OK (test T4): antichain (constant coordinate sum), covering number 3, zero set of the cross
  product of dimension 4. Valid in characteristic 2 as well (2 x 2 minors).
- Theorem R108. OK (closedness of {GR <= r} in the coefficients; specialization to Z').
- Theorem R106. OK (d >= 3 gives every edge through w a private coordinate among the groups 1..d-1); checked
  by machine in run 164.
- Theorem R104. Formula and the two bounds: OK. Hardness clause: GAP in the UG case, repaired. The proof gets
  n_12 = O(VC(G)) from bounded degree. The 100/99 instances are 3-regular: fine. The 4/3 instances are the
  3-partite graphs of Berczi et al., for which no degree bound is quoted, so n_12 = O(VC) was unproved there
  (a star has VC = 1). This is gap G1 of run 164, found and repaired in the notes; the repair had not been
  carried into the paper. Repaired in the paper in the same way (Nemhauser-Trotter: reduce to an induced
  subgraph G' with |V(G')| <= 2 VC(G'), approximation ratio preserved, colouring inherited). Test T3.
  MINOR wording, not changed: 'isolated vertices contribute a factor q to every term' is true for the sum, not
  term by term.
- Theorem R105. Trace argument OK (T(x, y, .) is linear over the big field, so nonzero implies onto, and the
  trace is nonzero somewhere; AR_q(T') = m AR_{q^m}(T)). Same UG gap, same repair, one sentence added.
  The clause 'c < 1.36' criticized in run 164 (G2) is not in the paper.

### Test

    python3 audits/scripts/audit_prk_paper_sec6.py     (under 1 s)
    T1 R107/R109: min piece codimension = VC(H) on 400 random hypergraphs of the class; adjustment needed in 230 of them and always ends at codimension VC
    T2 R107: #Z(F_p) <= 2^N p^(N - VC) in 60 (instance, p) pairs, coefficients 1, p = 2, 3
    T3 Nemhauser-Trotter: VC(G) = |V1| + VC(G[Vhalf]), VC(G[Vhalf]) >= |Vhalf|/2 on 250 3-coloured graphs ( 46 with both parts nonempty)
    T4 F038: antichain: True ; slice cover number: 3 ; #{x cross y = 0}(F_p) = p^4 + p^3 - p: [(2, 22), (3, 105), (5, 745)] (dimension 4, GR = 2)

T2 is only a consistency check of the upper bound on the number of points; the dimension statement of R107 rests
on the hand argument above (no Groebner basis tool is available in this environment).

### Verdict of pass 3 (lines 201 to 262)

second AI audit: gap repaired (UG clause of R104 and R105: n_12 = O(VC) without a degree bound, by
Nemhauser-Trotter; text added at the end of the proof of R104 and one sentence in the proof of R105, marked by
comment lines). Everything else in the slice: no gap found. Not PROVEN. The tex compiles (19 pages); the PDF in
papers/ was not rebuilt. Next slice: from line 263 (Section 7 subrank remarks, Section 8 border versions,
Section 9 asymptotic versions).

## Pass 4, 2026-12-12 (run 183): Sections 7 to 9 (subrank remarks, border versions R117, asymptotic versions R111, R110, example, R112, remarks R122 to R124); lines 263 to 328 of blob 2865321

The notes behind these statements were audited in runs 165 to 168. Paper text read alone; every argument that is
written in the paper was rederived. Not in scope: the statements quoted from the companion paper [Sub]
(Q <= m(T), Q(T_H) = nu(H), the listed factors), the two paragraphs 'Restrictions that meet the slice cover
bound' (from 'Applied to the one-clause gadget' on) and 'Order three: the exact missing inequality', which
depend on Theorem R136 of Section 11 and go with that slice.

### Findings

- Remark R120 / R121. OK: sr = prk = GR = tau(H) is R114; nu additive on disjoint unions and
  (H + m edges)^(x)n = disjoint union of binom(n,j) m^(n-j) copies of H^(x)j give the digit extraction.
  Aharoni (tau <= 2 nu, 3-partite 3-uniform) quoted.
- Remark R126. OK: regularity gives equal part sizes n and a fractional perfect matching, so tau = n; the
  product hypergraph is again 3-partite, 3-uniform and regular, so tau(H^(x)N) = n^N and Aharoni gives
  nu >= n^N / 2; hence Q~ = n. Conditional on the quoted NP-completeness of 3DM with exactly three occurrences
  and on Q(T_H) = nu(H) from [Sub].
- Fullness statement (first two sentences of the paragraph 'Restrictions that meet the slice cover bound'). OK;
  the parenthesis is a sketch, written out: for phi in the annihilator A of the leg-1 vectors, contracting
  <q> with phi gives a diagonal matrix of rank |supp phi| that is a sum of |I_2| + |I_3| = q - |I_1| <= dim A
  matrices of rank one; over an infinite field a subspace all of whose vectors have support at most its
  dimension is a coordinate subspace F^U with |U| = dim A = q - |I_1|, so the leg-1 vectors are a basis of
  F^(J_1), J_1 the complement of U. Disjointness of J_1, J_2, J_3 (not argued in the paper): if they were not
  disjoint, some j lies in none of them; contracting legs 1 and 2 with e_j^* (which annihilates the leg-1 and
  leg-2 vectors) gives e_j in the span F^(J_3) of the leg-3 vectors, a contradiction. Test T3 (q = 2).
- Theorem R117. OK. A partition-rank-one term has a factor in a nonempty set of the groups 1..D-1; the two
  loci are closed (fibres are cones). The claim for R100 at order d >= 4 is covered by the R101 tensors of a
  3-coloured graph (R106), not by the copy tensors C_(d-3)(T_G), whose GR_d is not computed in the paper:
  reading note, no change.
- Theorem R111, Corollary R110. OK given the two quoted theorems (Strassen / CVZ for tight tensors, Sawin-Tao
  entropy bound); not opened. The numerical range [1.18, 1.41] was not re-run.
- Example. OK, reproduced (T1): slice cover numbers 2, 6, 14 (exact) and induced matchings of the same sizes
  for n = 1, 2, 3; H = 3/2 (the x- or the y-marginal has an atom >= 1/2 on three points).
- Theorem R112. OK: tightness of A + <m> (shift the labels of the second block); additivity of slice rank is
  the quoted theorem of Gowers (arXiv:2105.08394), of GR the product of zero sets; all 'digits' are at most
  2^n N^n < m. The two related facts and H(C_3k) = log2 k + h(1/3) (T4; the rotation by one vertex permutes
  the three parts, and min_i H(P_i) is concave and invariant): OK.
- Remark R122 / R123. First sentence OK (a rational vector space is not a finite union of proper subspaces).
  The RP statement is quoted from the literature: not checked.
- Remark R124. The paper gives a one-sentence sketch; the proof is in the notes (audited in run 167, no gap
  found). Nothing to check in the paper text.

### Test

    python3 audits/scripts/audit_prk_paper_sec7to9.py     (T1 under 1 s; T2 to T4 under 10 s)
    T1 n = 1 : cells 4 ; slice cover number 2 ; induced matching found of size 2
    T1 n = 2 : cells 16 ; slice cover number 6 ; induced matching found of size 6
    T1 n = 3 : cells 64 ; slice cover number 14 ; induced matching found of size 14
       marginal entropies of the uniform distribution: 1.5 1.5 1.5 (Q~ = 2^1.5 = 2.8284; 6^(1/2) = 2.4495, 14^(1/3) = 2.4101)
    T2 sc((A + <m>)^(x)2) = m^2 + 2 m sc(A) + sc(A^(x)2) for m = 1, 2 with sc(A) = 2 , sc(A^(x)2) = 4
    T3 fullness for <2> = sum of 2 slice terms, (p, ordered decompositions, statement holds): [(2, 66, True), (3, 576, True)]
    T4 C_6: uniform gives 1.918296 = log2 k + h(1/3); best of 20000 random distributions 1.905739
    T4 C_9: uniform gives 2.503258 = log2 k + h(1/3); best of 20000 random distributions 2.474983

(T2 with m = 3 did not finish in 6 minutes with this naive branch and bound and was dropped.)

### Verdict of pass 4 (Sections 7 to 9)

second AI audit: no gap found (conditional on the quoted theorems and on the companion paper); two sketches
written out in this file (fullness statement, with the disjointness step). No change to the tex.
Next slice: Section 10 (R128 to R134; the proof of R133 (b) is declared a sketch by the paper itself), then
Section 11 with the two deferred paragraphs of Section 7, then the Lemma F appendix by diff.

## Audit pass 5, 2026-12-12 (run 184): Section 10 (R128 / R129, R130 to R132, R133 / R134)

Audited text: papers/partition_rank_hardness.tex, blob 76a5fd8 (commit 6329602), lines 342 to 373 (Section
'One-shot versus asymptotic values, and natural proofs'). Read line by line; every argument written in the paper
was rederived by hand before looking at the notes. The notes behind these statements were audited in runs 168
and 169 (rows 26c-21m, 26c-21o); following lesson 114 their findings were listed first (G1 of run 168: order 4
of R128; M1 of run 168: t = n - 1 in R129) and checked against the paper. Not opened: Strassen / CVZ, Sawin-Tao,
Bachoc-Serra-Zemor / Eliahou-Lecouvey (linear Cauchy-Davenport), Razborov-Rudich.

### Findings

- Theorem R128 / R129 (statement). OK. The paper claims order 3 only ('we do not claim' an order-4 analogue),
  so G1 of run 168 does not arise here.
- Proof of R128 / R129. MINOR (M1, missing case, repaired by one parenthesis): the paper allows every t < n.
  For t = n - 1 the set Y is empty, an isolated vertex of G_0 lies in no cell of the tensor, part one has fewer
  than 2k indices in use, and the equivalence 'sr = asymptotic sr iff VC(G_0) > t' fails. Counterexample to the
  text as written: n = 2, no edge, t = 1; the tensor is two stars with 4 cells each, sr = asymptotic sr = 2,
  while VC(G_0) = 0 is not > 1. Same point as M1 of run 168 in the notes; it had not been carried into the
  paper. Repair: assume t <= n - 2 (t = n - 1 is a trivial instance since VC(G_0) <= n - 1); then Y is nonempty
  and every vertex of G_0 lies in an edge of G.
  Everything else rederived, OK:
  VC(G) = min(n, |Y| + VC(G_0)) (a cover contains V(G_0), or misses a vertex of it and then contains Y and a
  cover of G_0); double subdivision adds one per edge; the colouring given is proper (paths A B C A and
  A C A B); in the hypergraph of Theorem R100 part one consists of V(G_0), the vertex y' of each join path and
  the private vertex of the B-C edge of each G_0 path, so |part one| = k := n + |E(G)| and
  VC = VC(G) + |E(G)| <= k with equality iff VC(G) = n. After adding k stars (centre in part one, 2k cells,
  each cell with fresh indices in parts two and three) part one has 2k indices, VC = VC(G) + |E(G)| + k,
  Lemma 2.1 applies (every cell has a private vertex and no two cells share two vertices), so
  sr = GR = VC <= 2k with equality iff VC(G_0) > t. Entropy: the 2k^2 star cells have mass 1 / (4k^2) each and
  distinct indices in parts two and three, which alone contribute (1/2) log2(4k^2) = log2(2k) to each of the two
  marginal entropies; the first marginal is uniform on 2k points. Hence Q~ = 2k (R111, order 3).
- Theorem R130 to R132, part (1). OK. MINOR (M2, repaired by one parenthesis): 'a vertex cover instance
  (G, t)' must come with a proper 3-colouring, since T_G is only defined then. Choice of m and n: the map
  n -> ceil((1 - eps) n) is nondecreasing with steps 0 or 1 and unbounded, so starting from n_0 + m, where its
  value is at most m + t + 1, some n >= n_0 + m gives exactly m + t + 1; m <= n_0 / eps + 1 (T2). Then
  sr(S) = VC(G) + m >= ceil((1 - eps) n) iff VC(G) > t. GR: Theorem R107 (or additivity over direct sums).
  Order D: GR_D is additive over direct sums and GR_D(<m>) = m.
- Part (2). OK: fraction <= 3^r q^(r(n + n^2) - n^3) with r < (1 - eps) n, exponent <= -eps n^3 + n^2;
  n^a + n^(D-a) <= n^(D-1) + n (T2).
- Part (3). OK: E[bias] <= 2 q^(-n) + q^(-n); Markov gives 3 q^(-eps n). AR(<1>) = 2 - log_q(2q - 1) lies in
  (1 - log_q 2, 1); with R104 (upper error n_12 log_q(q / (q-1)) <= n_12 log_q 2) all errors are at most
  (n_12 + m) log_q 2 <= 1/4 for q >= 2^(4(n_12 + m)), so AR(S) >= m + t + 3/4 if VC(G) > t and
  AR(S) <= m + t + 1/4 otherwise. Zero padding does not change the analytic rank.
- Theorem R133 (a). OK. Pr_T[T(x, y, .) = 0] = q^(-n dim XY) (for each third index the map T_c -> sum T_abc x_a y_b
  is F_q-linear onto XY). Each (a, b) term with a, b >= 1 is at most 16 Q^(-n): the needed inequality
  a(j-a) + b(j-b) + (a+b) n - n min(j, a+b-1) <= j n holds for n >= j (case a + b - 1 <= j: j^2 / 2 <= j (j-1)
  for j >= 2, trivial for j = 1; other case: a a' + b b' <= (a' + b') n with a' = j - a, b' = j - b). At most
  j^2 such terms, plus 2 Q^(-n) for x = 0 or y = 0. Conditional on the quoted linear Cauchy-Davenport
  inequality (checked exhaustively for F_4, F_8 over F_2 in T3).
- Theorem R133 (b) = R134. The paper itself declares the proof a sketch. The reduction step is correct and
  gives slightly more than stated (GR >= (1 - eps) n): if a subspace L of x-space of dimension n - floor(eps n)
  contains no nonzero x with rank T(x, ., .) <= r := floor((1 - eps) n), the low-rank locus has dimension
  <= floor(eps n) and every stratum has dimension + n - rank <= n + eps n. The genericity step (not written):
  the rank <= r locus has codimension (n - r)^2 >= eps^2 n^2 >= n for n >= 1 / eps^2, so a generic L avoids it;
  a bound D(n, eps) uniform in the characteristic needs the degree of the image of the incidence variety, which
  is the unwritten part. Status unchanged: sketch.
- Closing remarks ('large and not constructive unless P = NP'; AR over F_Q versus GR). OK as remarks.

### Tests

    python3 audits/scripts/audit_prk_paper_sec10.py          (4 s)
    T1 instances 110 : equivalence sr = 2k = Q~ iff VC(G0) > t holds on 98 ; degenerate (a part-one vertex in no cell, all with t = n - 1): 12
       degenerate example: n = 2 E0 = [] t = 1 : sr = 2 , first dimension actually used = 2 , 2k of the paper = 4 (VC(G0) > t is false, yet sr equals the true Q~ = 2 )
    T2 choice of (m, n) verified on 3900 triples (eps, n0, t); n^a + n^(D-a) <= n^(D-1) + n; |{xy = 0}| = 2q - 1
    T3 exponent inequality for j <= 13, n in [j, j+7]; Gaussian binomials <= 4 q^(a(j-a));
       exact E[bias over F_(2^j)] * Q^n for (j, n): [(2, 2, 3.7656), (2, 3, 3.707), (2, 4, 3.4518), (3, 3, 4.3405)] (bound 2 + 16 j^2)

T1 builds the tensor literally from the paper text (n <= 4; exact hitting set of the part without stars only
when it has at most 21 cells, otherwise the formula VC(G) + |E(G)| is used), checks the hypotheses of Lemma 2.1
and the three marginal entropies of the distribution of the proof. In T1 'sr' is the vertex cover number, i.e.
Sawin-Tao is assumed, not tested.

### Verdict of pass 5 (Section 10)

second AI audit: no gap found, two MINOR points repaired by parentheses in the tex (t <= n - 2 in R129;
3-colouring in R130 (1)); R133 (b) remains a declared sketch. The tex compiles (19 pages); PDF not rebuilt.
Next slice: Section 11 (R135 to R209, lines 380 on) with the two deferred paragraphs of Section 7, then the
Lemma F appendix by diff.

## Audit pass 6, 2026-12-12 (run 184): Section 11, first half (cell graphs to Lemma lem:Qsr)

Audited text: papers/partition_rank_hardness.tex as of commit bac78b3 (blob after pass 5), from
'\section{Toward NP-hardness of order-3 subrank}' to the end of the proof of Lemma lem:Qsr (lines 380 to 439
there): cell graphs, R135, F055, R136 (statement only; proof is in the companion paper), corollary, R137, R142,
R143 with the paragraph after it, Lemma lem:Qsr. Read line by line; each written proof rederived by hand before
looking at the notes (audited in runs 169 to 171). Findings of those runs listed first (lesson 114): M1 of R143
('maximum degree <= 2' as an equivalent hypothesis) is not in the paper, whose statement is the correct one.
Not checked: the 1090 / 804 random cases; the sentence on the 'earlier, longer proof' for k = 2; the two
sentences on Strassen's support functionals and asymptotic subrank after R143; Chen-Ye not opened.

### Findings

- Cell graphs. MINOR (M3, repaired by a parenthesis): 'it is properly edge-coloured' is false for a general
  tight support (three cells with one common coordinate value; the support of F055 is an example, T2). It is
  true on supports of degree 2, the only place where it is used. Two cells agree in at most one coordinate;
  Q >= nu_ind: OK.
- Theorem R135. The paper declares the star case check unwritten. Done here, complete: if nu_ind <= 1 any two
  cells share exactly one coordinate (a third cell in the box of two cells shares two coordinates with one of
  them). If Z is not in a slice, take e, f sharing coordinate 1 (value a) and g outside the slice x_1 = a;
  g shares coordinate 2 with one of them and then coordinate 3 with the other (else e, f share two), so
  e = (a, e2, e3), f = (a, f2, f3), g = (g1, e2, f3). A further cell h shares exactly one coordinate with each:
  h1 = a contradicts g; otherwise (h2, h3) = (e2, f3) gives h = g, and (h2, h3) = (f2, e3) forces h1 = g1,
  which is the excluded quadruple. So Z = {e, f, g}. Exhaustive confirmation on the 4 x 4 x 4 grid (T1).
  The 2 x 2 x 2 step: a N + b y'z' = y'(a u' + b z') + a v'z' has rank one only for a = 0 unless v' || y' or
  u' || z'; OK. MINOR (M4, repaired by a parenthesis): the slice case was not concluded (Q <= sr = 1).
- Proposition F055. OK (T2: labels, nu_ind = 2, the restriction is exactly <3> over Z).
  Characterisation of nu_ind on degree-2 supports: OK.
- Theorem R136. Quoted from the companion paper (audited there in runs 172 to 176); not re-audited.
  Corollary: OK.
- Proposition R137. OK: each slice covers at most two cells, so sc = |Z| - nu(Gamma); Koenig for bipartite
  Gamma; private coordinates give degree <= 2, hence nu_ind = alpha.
- Theorem R142. OK. Each term of a star contains two of u, u', w'; three cases; e_1^3 is killed by the plain
  projection in the remaining factor (T4).
- Theorem R143. OK, and tightness is not needed. Lower bound: a cell in the box of an independent set would
  have no private value. Upper bound: induction on patterned decompositions (terms may vanish), killing the
  factors of x in the at most two coordinates of its shared values; the sub-support keeps the hypothesis.
  Claw example: nu_ind = 2, and the tensor is concise and not equivalent to <3> over any field (T3), so Q = 2.
- Lemma lem:Qsr. OK. P_i kills L_i and fixes e_k for k outside J_i; e_k^3 with k in one or two of the J_i dies
  on a factor where P_i e_k = e_k and pi_K e_k = 0; inclusion-exclusion gives
  |K| - m = r - sum l_i + sum |J_i cap J_j| - 2m >= r - s; 1 <= m <= s / 3 < s for the induction. Consequence OK.
  One round of the construction tested (T5).

### Tests

    python3 audits/scripts/audit_prk_paper_sec11a.py          (under 1 s)
    T1 grid 4 : sets with all pairs sharing exactly one coordinate: 4464 ; in a slice: 2304 ; not in a slice and without the excluded quadruple: 1728 (all are 3-cell stars)
    T2 F055: labels ok, nu_ind = 2 , restriction = {(0, 0, 0): 1, (1, 1, 1): 1, (2, 2, 2): 1} ; cells with third coordinate 1: 3 (two edges of colour 3 at one cell: the cell graph is not properly edge-coloured)
    T3 claw: nu_ind = 2 ; matrices M_i N^-1 commute: False (entries 0, 1, -1 only, so the failure holds in every characteristic: the tensor is concise and not equivalent to <3>)
    T4 elimination step of R142 (two of u_1, u'_1, w'_1 nonzero; S killed; <r> -> <r-1>) on 207 random stars over F_2, F_3, F_5
    T5 Lemma Qsr, one round: C killed, image of <r> = <K> + (|J_123| rank-one terms), |K| - m >= r - s on 300 random instances ( 13 with m > 0 )

T3 uses the criterion: a concise 3 x 3 x 3 tensor is equivalent to <3> only if, for an invertible N in its
slice space, the matrices M_i N^-1 commute. T4 and T5 test the mechanics of one step, not the inductions.
R143 itself was tested by brute force over F_2 in run 171 (notes); not repeated.

### Verdict of pass 6

second AI audit: no gap found; two MINOR parentheses added in the tex (cell graph colouring; slice case of
R135); the case check that the paper leaves unwritten in R135 is written out above. The tex compiles (19 pages).
Next slice: from Proposition R138 (line 441 of blob 8eea620) to Theorem R209, then the two deferred paragraphs of
Section 7, Sections 12 to 13 and the appendix.

## Audit pass 7, 2026-12-12 (run 185): Section 11, second half (R138, R145, R146 / R147, Lemma F statement, R209), the two deferred paragraphs of Section 7, Sections 12, 13 and the appendix

Audited text: papers/partition_rank_hardness.tex as of commit 4df4671 (last commit touching the file), lines 441
to 508 (Proposition R138 to the end of the appendix 'Computational checks'), and in Section 7 the paragraph
'Restrictions that meet the slice cover bound' from 'Applied to the one-clause gadget' on and the paragraph
'Order three: the exact missing inequality' (lines 292 to 296). Read line by line; R145, R146, R147 and R209 were
rederived by hand before looking at the notes. There is no Lemma F appendix in this paper (Lemma F is quoted from
the companion paper), so the 'appendix by diff' item of the earlier Next lists is void.
Not checked: Q(A) <= 3 over F_2 for the tensor of R138 was not re-run here (it was re-run by the auditor in
run 48: no restriction to <4>, audits/AUDIT_SUBRANK_GAIN_CLAUDE.md); geometric / analytic rank of A in other
characteristics; the 61 cases of L*; the random tight supports over F_2, F_3; the Wagner-graph example; the 226
cases; the 104-cell instance (only its counts 104, t = 48 were recomputed); the removal-lemma tests; the
forest remark and the two sentences quoted from [Sub] after R209; Sections 12 and 13 were read for consistency
with the theorems of the paper only (they are summaries and open problems; the bullets on Chow rank and
tau(H x H') restate earlier sections and were not rederived in this pass); bibliography not checked.

### Findings

- Proposition R138. OK. With W = e0 e0 e1 + e0 e1 e0 + e1 e0 e0 the stated basis images give exactly S, and
  S + A = <5> over Z, hence over every field (T1); a direct sum has no cross terms. Upper bound from Lemma
  lem:Qsr with sr(W) = 2; then 5 <= Q(A) + 2 gives Q(A) >= 3, so the only computer input is Q(A) <= 3 over F_2
  (see 'Not checked'). Reading note: over Z the entries of A are -3, -2, -1, 1 (the paper does not claim
  otherwise; the registry row R138 still says 'entries in {-1, 0, 1}', M1 of run 171). The sentence after the
  proposition ('geometric rank at least 4 ... so the example is specific to characteristic 2 as far as known')
  only says that the bound Q <= GR does not give Q(A) <= 3 there; it is not a proof that Q(A) >= 4. No change.
- Proposition R145. OK, complete rederivation:
  (1) on degree-2 supports a cell lies in the box of a set I iff each of its three values is shared with a cell
  of I, so induced matchings are the independent sets I of Gamma such that no centre outside I has its three
  neighbours in I (T2);
  (2) class Z is closed under deletion: a component of the smaller graph is either an old component (its
  non-centre stays a non-centre) or contains a neighbour of a deleted cell, which now has a private value (T2);
  (3) nu(Z_y) <= nu(Z): centres of Z outside I either are centres of Z_y with the same neighbours, or lost a
  neighbour to the deleted set (so not all neighbours are in I), or are the deleted pair y, z, each with the
  other as a neighbour outside I;
  (4) an optimal I of Z lies in some Z_y and is valid there (a centre of Z_y is a centre of Z with the same
  neighbours): if z in I, a non-centre neighbour is outside I by independence; if z is outside I, some
  neighbour y is outside I, and Z_y removes y, and z as well when y is a centre. Hence max_y nu(Z_y) = nu(Z) (T2);
  (5) (i) => (ii) and (ii) => (i) as in the paper; the base case is R143; a component with a centre contains a
  centre adjacent to a non-centre by connectivity. (ii) must be read for every choice of nonzero coefficients,
  with T_{Z_y} the restriction of the same coefficients: this is how the proof uses it.
  MINOR (M5, annotated in the results table of the introduction): 'Conjecture (Q) (equivalently L*)' is
  inexact. L* is equivalent to Q = nu_ind on the class Z of the proposition (every component has a
  non-centre), not on all tight supports of degree 2; (Q) implies L*, and L* suffices for NP-hardness because the
  R136 instances lie in Z. The same looseness is in the last sentence of the second open problem
  ('Equivalently: prove Conjecture (Q)'): (Q) is sufficient, not equivalent. Not changed there (route (A) is
  stated correctly two sentences earlier).
- Proposition R146 / R147. OK. (i): a perfect induced matching has one cell per group; an unpicked cell has a
  picked group partner, so it is in the box iff its second- and third-coordinate partners are both picked; the
  clause 'u, v are the partners of a common cell y' is vacuous when y is picked (y conflicts with both). u = v is
  impossible (two cells share at most one value). Pairwise constraints with at most two choices per group:
  2-SAT. (ii): subsets of induced matchings are induced matchings (the dropped cells are outside the smaller
  box), so nu >= d - k gives a matching of size exactly d - k; cells of unused groups are never in the box (T3).
  MINOR (M6, repaired by a parenthesis): the sentence after the proof says that the case Q = d 'is expected to
  be polynomial (it is if Q = d always implies nu_ind = d ...)'. It predates Lemma F: by Theorem thm:lemmaF,
  stated a few lines below as proved in the companion paper, the implication holds on tight supports of degree
  2, so there Q = d is decided by the 2-SAT instance (given Lemma F).
- Theorem (Lemma F). Quoted from the companion paper (audited there; black box here). Its hypotheses (tight,
  degree 2, d first-coordinate values, Q = d) are exactly those used in R209.
- Theorem R209. OK. Induction on d; Q <= d always; if Q = d Lemma F gives nu = d; if Q < d, Lemma K gives G with
  Q(Z - G) = Q(Z), Z - G is tight of degree 2 with d - 1 groups, and
  Q(Z) = Q(Z - G) = nu(Z - G) <= nu(Z) <= Q(Z). Conditional on Lemma K (open) and Lemma F (quoted).
- Open problems, second bullet. MINOR (M7, annotated): 'Lemma K is equivalent, for fixed B, C, to the linear
  dependence of the group matrices' drops one alternative of R150 (a restriction (A', B, C) with a zero column
  exists iff A already has a zero column or the group matrices are dependent). Explicit instance: support
  {(0,0,0), (1,1,1), (2,0,1)} (tight: labels alpha = (0,-4,-3), beta = (0,1), gamma = (0,3)), d = 3, Q = 2 by
  B = C = identity, a_0 = e_1, a_1 = e_2, a_2 = 0; the group matrices E_11, E_22, E_12 are independent and
  group 2 is deletable. Same misquotation as found in LEMMA_K1_CLAUDE (run 33) and in round 703 (run 174).
- Section 7, one-clause gadget (deferred from pass 4). Consistent summary of proofs/CLAUSE_GADGET_CLAUDE.md
  (R200, audited earlier: no gap found): 13 cells, slice cover number 7 (each slice holds at most two cells),
  nu_ind = 6, clause cell alone in its part, X = z + c4 + c5 + c6 + c7 with three leg-1 values. Not re-audited.
  The conjectured three-leg Lemma F and the 226 cases are declared as conjecture and data.
- Section 7, 'the exact missing inequality' (deferred from pass 4). OK: satisfiable gives
  Q >= nu_ind = t; (H_F) gives Q <= t - 1 otherwise; so Q >= t iff satisfiable; membership in NP over a finite
  field by the three matrices. (Q) implies (H_F) on this family. Counts of the 8-clause instance: 3 cycles of
  length 4 * 8 plus 8 clause cells = 104, t = 3 * 16 = 48: OK. nu_ind = 47 not recomputed.
- Sections 12, 13, appendix. No contradiction with the theorems found. 320 + 30 + 5 + 115 = 470: OK. All the
  script names of the appendix exist in experiments/s22.

### Tests

    python3 audits/scripts/audit_prk_paper_sec11b.py          (a few seconds)
    T1 R138: image of W under the stated maps = S: True ; S + A = <5> over Z: True ; entries of A over Z: [-3, -2, -1, 1] ; |supp A| = 27
    T2 R145: 200 random supports; 19960 sets: box definition = graph characterisation; 1234 single deletions keep the class; 402 centres with a non-centre neighbour, 1206 pairs (z,y): nu(Z_y) <= nu(Z) and max_y nu(Z_y) = nu(Z): all True
    T3 R146 (i): conflict-graph criterion = brute force on 1500 supports ( 110 with a perfect induced matching ); R147 (ii): nu_ind >= d - k iff k groups can be removed, all k, on 300 supports: True

T2 and T3 use random supports with every value in at most two cells and two cells sharing at most one value
(tightness is not used by the combinatorial statements). nu_ind by brute force from the box definition.

### Verdict of pass 7

second AI audit: no gap found; three MINOR points annotated in the tex (M5 table row, M6 stale sentence on
fullness, M7 misquotation of R150 in the open problems). R209 stays conditional on Lemma K and on Lemma F of
the companion paper. The tex compiles (20 pages); PDF in papers/ not rebuilt.
With this pass every line of the paper has been read in runs 182 to 185 (scopes and exclusions per pass above).

## Pass 2 of lines 1 to 111 (row 26c-5m), 2026-12-21 (run 340)

Audited blob: cb226647cf (file of 545 lines, after the auditor parentheses of runs 182 to 184; no research commit
since, shallow clone). Scope: Lemma 2.1 (constant-sum labelling), Theorem R094, its corollary, the 4-tensor
example, Theorems R096 and R097 and the remarks after them, proof of Theorem R100 as far as it uses Lemma 2.1.
The abstract and the results table were NOT checked; cited theorems (Blaser et al., Sawin-Tao, Karam) not read.

- Lemma 2.1. OK. Injectivity rederived without the earlier audit text: the label of a designated private vertex
  p of e is (1 - a) K - (powers of the free vertices of e - p outside the M-edges whose last vertex lies in e)
  + (powers of the vertices outside e of those M-edges); powers of an M-edge m that lie in e cancel against the
  label of the last vertex of m. The second set is nonempty for each such m, since otherwise e - p would lie in
  m, which the hypothesis forbids; so the signed sets determine e - p, hence e. Equality with the label of a last
  vertex (a = 0, e - p = m minus its last vertex) or with a free power (a = 1, e - p inside m) is excluded by
  the same hypothesis. So the hypothesis 'no edge with a private vertex shares its other k - 1 vertices with
  another edge' is used three times, and is exactly what is needed.
- Theorem R094. OK (both bounds). For k = 1 the contracted good terms are terms of a 3-tensor, where partition
  rank one is slice rank one, so the last step lands on sr(T).
- Corollary. OK given the cited theorem.
- Example before R096. OK (antichain, sc = n because every slice contains n of the n^2 points, prk = 1 with the
  split {1,3} | {2,4}).
- Theorem R096. OK. Lead(V_1 (x) F + F (x) V_2) = P_1 x [n] u [n] x P_2 by a dimension count; the functional
  for a non-leading position exists by duality; number of slices <= number of terms.
- Theorem R097. OK. The choice of lambda_c works over F_2; no cancellation because the projection to the first
  d - 1 coordinates is injective on Z. The remark 'repeating triples breaks it' is correct: for
  T = R (x) (w_0 + w_2), prk = 1 and sc = 2 as soon as sc(supp R) >= 2.
- Theorem R100, first step. OK: the hypothesis of Lemma 2.1 holds because the graph is simple.

Test (new, exhaustive, 2 s):

    python3 audits/scripts/audit_partition_rank_paper_sec23_pass2.py
    (1) R094, k = 1: (sr(T), prk(C_1(T))) distribution [((0, 0), 1), ((1, 1), 81), ((2, 2), 174)] mismatches 0
    (2) R097, d = 4: tensors satisfying the hypothesis 264 (prk, sc) distribution [((1, 1), 160), ((2, 2), 104)] mismatches 0
    (3) R096: tensors satisfying the hypothesis 104 (restricted rank, sc) distribution [((1, 1), 64), ((2, 2), 40)] violations 0
        counterexample: antichain True sc 2 prk 1 restricted rank (R096 terms) 2

All tensors of format 2x2x2 and 2x2x2x2 over F_2 (ranks at most 2, decided by membership in the complete sets of
rank-one tensors). Limit: format 2 only, so rank values 0, 1, 2; the content tested is 'no unexpected rank-one
decomposition'.

Verdict: second AI audit: no gap found. Paper not touched.

## Pass 2 of Sections 4 to 9 (row 26c-5n), 2026-12-21 (run 341)

Audited blob: cb226647cf (lines 115 to 339: Sections 4 to 9 with the auditor parentheses of run 183), last
research commit on the file as recorded in the row; blob after the one parenthesis of this run: 96f4d253bb.
Scope: every proof written in the slice was rederived from the tex alone, before the pass 1 sections of this
file were compared. Angle different from pass 1: (i) the gap lemma on instances with planted minUnsat >= 2 and
a hand proof of the equality that the data show; (ii) the degeneration step of R098 / R099 executed over F_2;
(iii) the fullness statement of Section 7 for <3> (pass 1: <2> only).
NOT in scope: the quoted theorems (vertex cover hardness, Sawin-Tao, Strassen / CVZ, Gowers additivity, Aharoni,
KMZ, the companion paper [Sub], Theorem R136), the numerical range of R110, the two R136-dependent paragraphs
of Section 7 beyond the fullness statement (audited with Section 11, row 26c-5q), Remark R124 (sketch; notes
audited in run 167).

### Findings by statement

- R100, R101, R102, R114: OK. Hypotheses of Lemma 2.1 rechecked for each construction (simple graph, so a
  projected edge with one private vertex is determined by its two endpoints; distinct hyperedges in R114).
  Value-preserving transfers: R094, R097, R098, R099 as stated. Nothing new against pass 1.
- Gap lemma (Lemma 4.5): OK, and the lower bound is not sharp. REMARK (sharper statement, with proof; the
  paper only reports the equality as an observation of its checks, pass 1 noted the constant 1/2):
      VC(G_phi) = 9n + minUnsat(phi)   for every bounded-occurrence mixed formula.
  Proof of ">=": take a minimum cover without private vertices; gadget k holds 9 + ex_k literal nodes. If
  ex_k = 0 the trace is an alternating set; read x_k from it, so every cover node of gadget k is a true literal
  node. If ex_k >= 1 give x_k the value of the majority of its three occurrences; then at most ONE of the three
  used literal nodes of gadget k is false, whatever the cover is. An unsatisfied clause edge is covered by a
  false used literal node, which therefore lies in a gadget with ex_k >= 1; each gadget supplies at most one
  such node and each node lies in one clause edge. So minUnsat <= #{k : ex_k >= 1} <= sum ex_k = VC - 9n.
  Consequence: the factor of the direct reduction can be 1 + eps/(27B) instead of 1 + eps/(81B) (same proof,
  NO instances have sr >= 9n + eps m / B). Not changed in the paper (the stated bound is correct); recorded
  for the authors. Test T1: equality on 888 instances, 14 with minUnsat in {2, 3}.
- Direct reduction: OK. minUnsat(phi) >= minUnsat(psi) / B rederived (a variable with disagreeing copies
  violates at least one cycle clause and falsifies at most B - 1 further 3-clauses). T1 exhibits why the
  loss 1/B is real: for one variable Z with p all-positive and p all-negative clauses listed in two blocks,
  minUnsat(psi) = p and minUnsat(phi) = 1.
- R098: OK. The limit of (t^a, t^b, t^c) W for t -> 0 is A + B + C with A the projection of W to the leg of
  smallest weight, B the projection of the part of W with zero first leg, C the part of W inside the last leg;
  f vanishes on it. Executed over F_2 (the limit is defined over the ground field, so the statement
  str_F >= sr_F makes sense and holds over F_2): test T2, exhaustive for 2 x 2 x 2. 'Vanishes on W' must be
  read as a polynomial identity (over F_2 it is not the same as vanishing as a function); the paper works over
  the closure, where there is no difference.
- R099 and the corollary: OK; T2 for 2 x 2 x 2 x 2 (random planted pairs).
- R116: OK (rederived; the stratification of V(grad f_H) as in pass 1).
- R103, R106, R107, R109, R108, F038: OK. For R106 the 'conversely' sentence is a sketch; written out: with
  S = the cover vertices in groups 1..d-1, a vertex w of the cover with exactly one surviving edge wu is
  handled by adding the coordinate of u to S; the quantity |S| + #{w in C : L(w) nonempty} does not increase
  and S grows, so the procedure stops at a nonempty piece of codimension at most VC(G). (Same procedure as in
  pass 1 for R107.)
- R104, R105 with the Nemhauser-Trotter repair of run 183: OK. Bounds rederived: at most 2^(n_12) strata, each
  at most q^(N - VC); the optimal stratum at least (1 - 1/q)^(n_12) q^(N - VC); AR_q(Tr o T) = m AR_(q^m)(T).
- Remarks R120 / R121: OK given [Sub].
- Remark R126: OK; MINOR (notation), one parenthesis added in the tex: in the last sentence the letter n is
  both the part size of H and the exponent ('n^n vertices per part'). With exponent N: H^(x)N is 3^N-regular
  with n^N vertices per part, tau = n^N, n^N / 2 <= Q <= n^N, so the asymptotic subrank is n.
- Fullness statement (Section 7): OK; test T3 over F_2 for <3>, all decompositions and all leg assignments.
- R117, R111, R110, the example, R112, R122 / R123: OK given the quoted theorems. R112: digits rederived
  (binom(n, j) R(A^(x)j) <= 2^n N^n < m, digit of m^(n-1) is n VC(G)); m is polynomial for fixed n.

### Tests

    python3 audits/scripts/audit_prk_paper_sec4to9_pass2.py      (11 s)

    T1 g(U) (least cover of the 18-cycle containing U): DP agrees with brute force on 8 sets
    T1 exact VC(G_phi) and exact minUnsat(phi) on 888 instances; 9n + minUnsat/3 <= VC <= 9n + minUnsat holds in all
       (family, minUnsat, VC - 9n): count
         ('copy', 0, 0) 312
         ('copy', 1, 1) 181
         ('copy', 2, 2) 12
         ('mixed', 0, 0) 380
         ('planted', 1, 1) 1
         ('planted', 2, 2) 1
         ('planted', 3, 3) 1
       VC = 9n + minUnsat in every instance: True
       instances with minUnsat >= 2: 14  largest n: 18  (4 s)
    T2 2x2x2 over F_2, exhaustive: 125030 pairs (T, W) with f_T|W = 0 as a polynomial (256 tensors, 2825 subspaces);
       T vanishes on the graded limit A x B x C for all 6 orderings of the weights, dim A + dim B + dim C = dim W: True
       (strength, slice rank) histogram: [((0, 0), 1), ((1, 1), 81), ((2, 2), 174)]  str_F2 = sr_F2 for all 256: True
       control: the product of the three projections of W (instead of the graded limit) is NOT always a zero set: fails in 1674 pairs
       format 3x3x3: 400 random pairs (W, f) with f|W = 0 (233 with f != 0), 3 random weight orderings each: f vanishes on the graded limit: True
       format 2x2x2x2: 400 random pairs (W, f) with f|W = 0 (176 with f != 0), 3 random weight orderings each: f vanishes on the graded limit: True
       (4 s)
    T3 slice-rank-one tensors in F_2^3 x F_2^3 x F_2^3: 10045 (with 10731 (leg, vector) representations)
       unordered decompositions of <3> into three slice-rank-one terms over F_2: 3844; leg assignments: 5076; violating the fullness statement: 0
       leg profiles (sorted |I_1|, |I_2|, |I_3|): count  [((0, 0, 3), 84), ((0, 1, 2), 3456), ((1, 1, 1), 1536)]
       control (three leg-1 vectors e0+e1, e0+e2, e1+e2, dependent over F_2): accepted: False  (3 s)

Limits of the tests. T1: exact VC is computed after replacing private vertices by another vertex of their
edge and splitting the cover by gadgets (exact by definition; the cost of a trace on the used nodes by DP on
the 18-cycle, checked against brute force on 8 sets); n <= 18; only 14 instances with minUnsat >= 2, all
copy-cycle formulas on at most three original variables. T2: exhaustive only for 2 x 2 x 2; over F_2 only.
T3: F_2 only, q = 3 only.

### Verdict of pass 2 (Sections 4 to 9)

second AI audit: no gap found. One MINOR (notation in Remark R126) repaired by an added parenthesis marked by a
comment line; one remark for the authors (the gap lemma is an equality, so 81B can be 27B). The tex compiles
(pdflatex, no error); the PDF in papers/ was not rebuilt. Conditional on the quoted theorems, none of which was
opened in this run. Not PROVEN.

## Pass 2 of Section 10 (row 26c-5o), 2026-12-21 (run 341)

Audited blob: 96f4d253bb (Section 'One-shot versus asymptotic values, and natural proofs', R128 / R129, R130 to R132,
R133 / R134; text unchanged since the two auditor parentheses of run 184). Shorter pass than pass 1: the section
was read line by line and every written argument rederived by hand; new tests only for R133 (a) and R130 (2).
NOT in scope: R133 (b) (declared a sketch by the paper; status unchanged), the quoted theorems, the
construction test of R128 (pass 1, T1, not repeated).

### Findings

- R128 / R129: OK with the parenthesis t <= n - 2 of run 184. Rederived: part one of the subdivided graph
  tensor is V(G_0), the middle vertex y' of each join path and the private vertex of the B-C edge of each
  G_0 path, k = n + |E(G)|; VC = VC(G) + |E(G)| + k after adding the k stars; the 2 k^2 star cells of mass
  1 / (4 k^2) with distinct indices in parts two and three give both marginal entropies >= log2(2k).
- R130 to R132: OK. (1) choice of m and n as in pass 1. (2) exponents (test T3). (3) E[bias] <= 3 q^(-n),
  Markov; AR(<1>) = 2 - log_q(2q - 1); errors at most (n_12 + m) log_q 2 <= 1/4 for q >= 2^(4(n_12 + m)).
- R133 (a): OK, conditional on the linear Cauchy-Davenport inequality for prime degree, now confirmed
  exhaustively in four more extensions (T1), with a non-prime control where it fails. Exponent inequality
  rederived in both cases (a + b - 1 <= j: j^2 / 2 <= j(j - 1) for j >= 2; otherwise a a' + b b' <= (a' + b') n).
  Remark: the constant 2 + 16 j^2 is far from the truth; the exact values of T2 tend to 3.
- R133 (b): sketch, unchanged.

### Tests

    python3 audits/scripts/audit_prk_paper_sec10_pass2.py      (4 s)

    T1 F_32 over F_2 (j = 5): 373 subspaces, 139129 pairs, violations of dim XY >= min(j, dim X + dim Y - 1): 0 (equality in 81469)
       T2 exact E_T[bias over F_32] * Q^n for n = j..j+3: [(5, 3.0276), (6, 3.0019), (7, 3.0001), (8, 3.0)]  (bound of R133 (a): 402)
    T1 F_27 over F_3 (j = 3): 27 subspaces, 729 pairs, violations of dim XY >= min(j, dim X + dim Y - 1): 0 (equality in 729)
       T2 exact E_T[bias over F_27] * Q^n for n = j..j+3: [(3, 3.5825), (4, 3.0729), (5, 3.0084), (6, 3.0009)]  (bound of R133 (a): 146)
    T1 F_25 over F_5 (j = 2): 7 subspaces, 49 pairs, violations of dim XY >= min(j, dim X + dim Y - 1): 0 (equality in 49)
       T2 exact E_T[bias over F_25] * Q^n for n = j..j+3: [(2, 4.2692), (3, 3.281), (4, 3.0573), (5, 3.0115)]  (bound of R133 (a): 66)
    T1 F_125 over F_5 (j = 3): 63 subspaces, 3969 pairs, violations of dim XY >= min(j, dim X + dim Y - 1): 0 (equality in 3969)
       T2 exact E_T[bias over F_125] * Q^n for n = j..j+3: [(3, 3.1758), (4, 3.0073), (5, 3.0003), (6, 3.0)]  (bound of R133 (a): 146)
    T1 F_16 over F_2 (j = 4, NOT prime: control): 66 subspaces, 4356 pairs, violations of dim XY >= min(j, dim X + dim Y - 1): 25 (equality in 3581)
    T3 R130 (2): exponents r(n + n^2) - n^3 <= -eps n^3 + n^2 and r(n^(D-1) + n) - n^D <= -eps n^D + n^2 for r = ceil((1 - eps) n) - 1, n < 60, D = 4, 5, 6: True

### Verdict of pass 2 (Section 10)

second AI audit: no gap found; no change to the tex. R133 (b) remains a declared sketch (the uniform degree
bound D(n, eps) is unwritten). Not PROVEN.

## Pass 2 of Section 11, first half (row 26c-5p), 2026-12-21 (run 342)

Audited text: papers/partition_rank_hardness.tex at commit b4e6d4f (blob 96f4d253bb before this pass), lines 382
to 441: paragraph 'Cell graphs', Theorem R135, Proposition F055 and the paragraph after it, Theorem R136
(statement only), the corollary, Proposition R137, Theorem R142, Theorem R143 and the paragraph after it,
Lemma lem:Qsr. Read line by line; every written proof rederived by hand before opening pass 6 above.
Angle of this pass (different from pass 6, which tested one step of each proof): the statements themselves are
tested with an exact decision procedure for Q(T) >= r written from the definition
(audits/scripts/audit_subrank_decide.c: all restrictions (A, B) up to row permutation and row scaling of A, then
C exists iff the diagonal unit matrices lie in the span of the slices).
Not checked: Theorem R136 (quoted from the companion paper); the 1090 / 804 random cases; Sawin-Tao and Chen-Ye
not opened (the antichain hypothesis of Sawin-Tao follows from tightness: ordering each coordinate by its label,
two comparable cells have label sums 0 only if equal); the sentences after R143 on the 'earlier, longer proof',
on Strassen's support functionals and on asymptotic subrank; R142 for k >= 3 and over fields other than F_2
by computation (the proof is field-independent and was rederived); R143 only with dimensions <= 4 and r <= 3.

### Findings

- Cell graphs. OK (with the parenthesis of pass 6). Two cells with pairwise distinct coordinates in a tight
  support always form an induced matching (a third cell in their box agrees with one of them in two
  coordinates), which is what R135 uses.
- Theorem R135. OK. Excluded quadruple: the two sums of label equations give 2 gamma(e_3) = 2 gamma(x_3), labels
  in Z. Case check as written out in pass 6, rederived independently (same three cases). 2 x 2 x 2 step: OK.
  Statement confirmed exactly on 600 tight supports in 4 x 4 x 4 over F_2 and 400 in 3 x 3 x 3 over F_3 with
  random coefficients (T1). The tightness hypothesis is needed over F_3: on the excluded quadruple
  nu_ind = 1 and Q = 2 over F_3 (Q = 1 over F_2) (T1 control).
- Proposition F055. OK: nu_ind = 2 by brute force and Q >= 3 over F_2 found by search (T0).
- Proposition R137. OK. Needs degree 2 (each slice covers at most two cells), which is part of Conjecture (Q).
- Theorem R142. OK; three cases rederived. k = 2 over F_2 confirmed exhaustively: no restriction of W + W
  equals <3> (T3).
- Theorem R143. MINOR (M8, repaired by a parenthesis in the tex): the proof kills the cell x covering the entry
  (1,1,1) by 'two hyperplanes ... in the (at most two) coordinates of the shared values of x'. If x has no
  shared value there is no such coordinate, and with plain projections x is not killed, so the induction would
  only give r - 1 <= alpha(Gamma). Repair: one hyperplane through the factor of x in any one coordinate; the
  remaining coordinates (at least one, by the private value) are projected along e_1, which is also what kills
  e_1^3 and was not stated. With this the step is: functionals e_l^* - (a_l / a_1) e_1^* (l >= 2) in the chosen
  coordinates kill x and its neighbours and send e_k^3 to e_k^3 for k >= 2; alpha(Gamma - N[x]) <= alpha - 1.
  Statement as written (no tightness, two cells may share two values) confirmed over F_2 on 60 random supports,
  upper bound on 39 of them (T4). Claw: Q = 2 over F_2 and F_3 by exhaustive search (T3; pass 6 used a
  commutation criterion).
- Lemma lem:Qsr. OK. Rederived: P_i kills L_i; e_k^3 survives for k in K, dies for k in one or two of the J_i,
  becomes rank one for k in J_123; |K| - m = r - sum l_i + sum |J_i cap J_j| - 2m >= r - s; m <= s / 3 < s.
  First statement confirmed exhaustively for r = 3, s = 1 over F_2 (all 10045 nonzero C of slice rank 1 in
  3 x 3 x 3) and on random instances for (r, s) = (4, 1), (4, 2) over F_2 and (3, 1) over F_3 (T2).

### Tests

    python3 audits/scripts/audit_prk_paper_sec11a_pass2.py        (20 s; compiles audit_subrank_decide.c with gcc -O2)
    T0 controls [Q(<3>)>=3, Q(<2>)>=3, Q(W)>=2 F2, Q(W)>=2 F3, F055 Q>=3 F2, <3> F3, diag(1,2,2) F3] = [1, 0, 0, 0, 1, 1, 1] ; nu_ind(F055) = 2
    T1 R135 over F_2, 4x4x4 tight supports: 600 cases, 521 with nu_ind >= 2, 21 with nu_ind <= 1 and >= 3 cells, mismatches: 0
    T1 R135 over F_3, 3x3x3 tight supports, random coefficients: 400 cases, 243 with nu_ind >= 2, mismatches: 0
    T1 control, excluded quadruple (not tight): nu_ind = 1 ; Q >= 2 over F_2, F_3: [0, 1]
    T2 lem:Qsr exhaustive, r = 3, s = 1, F_2: 10045 distinct C of slice rank 1; Q(<3> + C) >= 2 in 10045 of them
       (the bound is attained: Q(<3> + C) >= 3 fails for 235 of 252 sampled C)
    T2 lem:Qsr random, r = 4, s = 1, F_2: Q(<r> - C) >= r - s in 120 of 120
    T2 lem:Qsr random, r = 4, s = 2, F_2: Q(<r> - C) >= r - s in 300 of 300
    T2 lem:Qsr random, r = 3, s = 1, F_3: Q(<r> - C) >= r - s in 300 of 300
    T3 R142 k = 2 over F_2: Q(W+W) >= 2: 1 , Q(W+W) >= 3: 0 ; claw: Q >= 2, Q >= 3 over F_2: [1, 0] , over F_3: [1, 0] ; alpha(claw) = 3 , nu_ind(claw) = 2
    T4 R143 over F_2: 60 supports (alpha -> count [(1, 26), (2, 32), (3, 2)]); Q >= alpha always; Q >= alpha + 1 never (39 supports where alpha + 1 <= min(3, smallest dimension)): True
    all assertions passed

Weak points of the tests: in T1 only 21 of the 600 F_2 supports have nu_ind <= 1 with at least 3 cells; in T4
only 2 supports have alpha = 3. A first version of the script also asked for F055 over F_3 on 4 x 5 x 4 and did
not finish in 7 minutes; that case was removed and is not tested.

### Verdict of pass 2 (Section 11, first half)

second AI audit: no gap found; one MINOR repaired by a parenthesis in the tex (R143: the case of a cell without
shared values, and the unstated projection). The tex compiles.

## Pass 2 of Section 11, second half, deferred paragraphs of Section 7, Sections 12, 13 (row 26c-5q), 2026-12-21 (run 343)

Audited text: papers/partition_rank_hardness.tex, blob 79b3dd167b (HEAD 1e7e708), lines 446 to 519 (Proposition R138
to the end of the appendix 'Computational checks') and, in Section 7, the paragraphs 'Restrictions that meet the
slice cover bound' (from 'Applied to the one-clause gadget') and 'Order three: the exact missing inequality'.
Angle of this pass: pass 1 (run 185) rederived the proofs and tested only the combinatorial halves (nu_ind
identities). This pass rederived R145, R146 / R147 and R209 once more from the statements and then tested every
statement of the slice that involves a subrank with EXACT subrank values, using the decision procedure of run 342
(audits/scripts/audit_subrank_decide.c, Q >= r from the definition, r <= 3, sides <= 5).
Not checked: R136 and Lemma F as theorems (companion paper, black boxes here); Q(W + A) <= 5 other than through
Lemma lem:Qsr (audited in run 342); geometric rank of A in characteristic 0 (only a count over F_17, see T4); the
61 cases of L*, the 226 cases, the 104-cell instance, the removal-lemma tests (author's data, not reproduced);
the forest remark and the two sentences quoted from [Sub] after R209; Sections 12 and 13 read for consistency
only; bibliography not checked; cited theorems not read.

### Findings

- Proposition R138. OK. The restriction was executed on the 7 x 7 x 7 tensor W (+) A itself over Z (pass 1 had
  checked S + A = <5>): the image is <5> (T1). The order (w', w) of the third basis matters: with (w, w') the
  image is not <5> (control). Q(A) = 3 over F_2 confirmed by two programs: audit_r138_subrank.c of run 48 re-run
  (restriction to <3> found, none to <4>: 26040 independent sets, 32558595 nodes; its controls pass) and
  audit_subrank_decide.c (Q(A) >= 3). Then Q(W + A) <= Q(A) + sr(W) = 5 by Lemma lem:Qsr and
  5 = Q(W) + Q(A) + 1 with Q(W) = 1. Reading note as in pass 1: over Z the entries of A are -3, -2, -1, 1; modulo 2
  the support has 25 cells.
- Sentence after R138 (data, first check by an auditor). The analytic rank of A over F_17 was computed exactly
  from the rank distribution of the 5 x 5 matrices M(x): 4.1260 (paper: 4.13). OK. The rank counts (projective
  points with rank 1, 2, 3, 4, 5: 1, 37, 1147, 17668, 69888) are of the orders 17^0, 17^1, 17^2, 17^3, which
  suggests codimension 5 - r for the locus of rank <= r and hence geometric rank 5 over the closure of F_17;
  'at least 4' is consistent with this. Not a proof in characteristic 0, and the paper does not claim one
  ('as far as known').
- Proposition R145. OK (rederived; same five steps as in pass 1, no new remark). Direct test of the two
  subrank statements: on all tested supports of the class with a centre adjacent to a non-centre, with exact Q,
  Q(T_Z) <= max_y Q(T_{Z_y}) (T2: 73 pairs over F_2, 6 over F_3 with random coefficients). Small: at most 6 cells.
- Proposition R146 / R147. OK (rederived). No new test (pass 1 has an exhaustive comparison with brute force).
  The sentence 'gadgets whose smallest dimension equals the target cannot be NP-hard unless P = NP' is about
  nu_ind; for Q it needs Lemma F, as the auditor parenthesis of run 185 says.
- Theorem (Lemma F), quoted. Tested as a statement, for each of the three coordinates in the role of the first:
  Q = d_f implies a perfect induced matching in 507 applicable cases over F_2 and 31 over F_3 (T2). Small
  instances only (d_f <= 3, since exactness needs a side <= 3); the companion paper reports checks for d <= 6.
- Theorem R209 (conditional). OK: induction on d rederived (Q <= d by the first flattening; Q = d: Lemma F;
  Q < d: Lemma K, and nu(Z - G) <= nu(Z), tested: 0 violations). The hypothesis Lemma K, which is OPEN and is not
  claimed by the paper, was tested as a statement: whenever Q < d_f some group of coordinate f can be deleted
  without lowering Q, in 693 applicable cases over F_2 (112 with d_f >= 4) and 59 over F_3 (3 with d_f >= 4). No
  counterexample; this is evidence on instances with at most 6 cells, nothing more. Conjecture (Q) itself:
  Q = nu_ind on all 400 + 30 supports.
- Section 7, one-clause gadget. The 5-cell tensor X = z + c4 + c5 + c6 + c7 of proofs/CLAUSE_GADGET_CLAUDE.md
  (sides 3, 3, 4) was decided exactly for the first time by an auditor program: Q(X) >= 3 is false over F_2 and
  over F_3 (all-ones and three random sign patterns), Q(X) >= 2 is true; nu_ind(X) = 2 (T3). This agrees with
  'Q(X) <= 2 over every field' on the two smallest fields; the hand proof (Step 3 of the note) was audited
  earlier and was not re-read in this pass.
- Section 7, 'the exact missing inequality'. OK, as in pass 1 (logic only: (Q) implies (H_F) on the family;
  NP membership over finite fields by the three matrices).
- Sections 12, 13. Consistent with the theorems. The Wagner support of the second open problem: nu_ind = 2 and
  Q >= 3 over F_2 by the decision procedure (T3); Q <= 3 and the F_3 value were not recomputed in this pass
  (audited in AUDIT_SLICE_STRENGTH_FQ_CLAUDE.md). The last open problem agrees with R138 (5 = Q(A) + 2).
  Pass 1 note M5 stands: 'Equivalently: prove Conjecture (Q)' in the second open problem should read
  'It suffices to'; route (A) is stated correctly two sentences before. Not changed.

### Tests

    python3 audits/scripts/audit_prk_paper_sec11b_pass2.py 400 30        (about 4 minutes)
    T1 R138: image of the 7x7x7 tensor W (+) A under the stated maps equals <5> over Z: True
    T1 control: with the third basis sent to (w, w') instead of (w', w) the image is <5>: False
    T1 audit_r138_subrank (Q(A) over F_2): control <5>: | q=5: restriction FOUND (after 1 sets) | control <5> minus e0^3 (subrank 4): | q=4: restriction FOUND (after 3749 sets) | q=5: NO restriction (83328 independent sets, 10973193 nodes) | A = <5> - S of R138: | q=3: restriction FOUND (after 1 sets) | q=4: NO restriction (26040 independent sets, 32558595 nodes) | Q(A) over F2 = 3
    T1 Q(A) >= 3 over F_2 by audit_subrank_decide: [1] ; |supp A mod 2| = 25
    T2 over F_2: 400 distinct tight supports of degree 2 with a side <= 3 (cells 3..6; 55 with a centre), 2053 sub-tensors decided exactly
       Q histogram: {1: 28, 2: 308, 3: 64} ; Q = nu_ind in 400 of 400
       Lemma F (Q = d_f => perfect induced matching), all three coordinates: 507 applicable, 0 failures
       Lemma K (Q < d_f => some group of coordinate f deletable with the same Q): 693 applicable (112 with d_f >= 4), 0 failures
       L* (centre with a non-centre neighbour): 73 applicable, 0 failures ; nu(Z - G) > nu(Z): 0
    T2 over F_3: 30 distinct tight supports of degree 2 with a side <= 3 (cells 3..5; 4 with a centre), 190 sub-tensors decided exactly
       Q histogram: {1: 5, 2: 25} ; Q = nu_ind in 30 of 30
       Lemma F (Q = d_f => perfect induced matching), all three coordinates: 31 applicable, 0 failures
       Lemma K (Q < d_f => some group of coordinate f deletable with the same Q): 59 applicable (3 with d_f >= 4), 0 failures
       L* (centre with a non-centre neighbour): 6 applicable, 0 failures ; nu(Z - G) > nu(Z): 0
    T3 X (5 cells, sides [3, 3, 4]): [Q>=3 F2, Q>=2 F2, Q>=3 F3, Q>=2 F3, Q>=3 F3 with 3 random sign patterns] = [0, 1, 0, 1, 0, 0, 0] ; nu_ind(X) = 2
    T3 Wagner support W8: nu_ind = 2 ; Q >= 3 over F_2: [1]
    T4 A over F_17: projective rank histogram of M(x): {1: 1, 2: 37, 3: 1147, 4: 17668, 5: 69888} ; analytic rank = 4.1260

Limits of T2: exactness of Q needs a side with at most 3 values, so with degree 2 the supports have at most
6 cells, few have centres, and over F_3 no support with Q = 3 occurred in the sample of 30. Supports are
tight by construction (injective integer labels with sum 0 on every cell).

### Verdict of this pass

second AI audit: no gap found (pass 2). No change to the tex. R209 stays conditional on Lemma K (open) and on
Lemma F of the companion paper; R136 is a black box here.
