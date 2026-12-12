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
