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
