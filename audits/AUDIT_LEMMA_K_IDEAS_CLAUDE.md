# Audit of proofs/LEMMA_K_IDEAS_CLAUDE.md

## Pass 1, 2026-12-13 (run 189)

Audited file: proofs/LEMMA_K_IDEAS_CLAUDE.md, last research commit 2836f5c, blob ba21168890 before the auditor
note. 84 lines, read completely. No registry row; the file backs F116 and F117 of FAILED_APPROACHES.md and is the
source of idea K-I2 (rounds 911 to 917 of proofs/STATUS_ROUTE_B_CLAUDE.md). First audit of this file.

Scope actually checked: every mathematical sentence of rounds 911 and 914. NOT checked: the literature statements
(BCS97 Prop. 15.30, CVZ), the census counts of round 916 (64341 / 43095 / 37462 / 36847 / 1832 of 2000) and the
generator counts of round 917 (2648 / 2594 / 54): the census data and the SAT generator were not rerun.

### Findings

K-O1 (F116). OK.
- supp <2,2,2> = {(e_ij, e_jk, e_ki)}: 8 cells, linear, connected, tight, every value in exactly two cells, two
  cells per first-coordinate group, nu_ind = 2: all confirmed by brute force (script, part 1).
- Q = 2: confirmed independently in run 188 (F_2, F_3, F_5, F_7).
- border subrank 3. Lower bound rederived by hand: with a(i,j) = i^2 + 2ij - 2i, b(j,k) = j^2 + 2jk - 2j,
  c(k,i) = k^2 + 2ki - 2k + 1 the weight of the cell (i,j,k) is (i + j + k - 1)^2, zero exactly on the three cells
  with i + j + k = 1, which are pairwise distinct in all three coordinates: a combinatorial degeneration to <3>
  (script, part 1). Upper bound: geometric rank 3 (the variety XY = 0 in pairs of 2 x 2 matrices has
  q^4 + (q^2-1)(q+1)q^2 + (q^2-1)(q^2-q) points, of order q^5, codimension 3; counts 58, 417, 4705 reproduced for
  q = 2, 3, 5) and border subrank <= GR (Kopparty-Moshkovitz-Zuiddam, quoted, not checked against the source).
- The conclusion (no bound that is also a border-subrank bound can give Q <= nu_ind on this class) follows.

K-I1 and its withdrawal in round 914 (F117). OK. Rederived: if every row of A, B, C has a single nonzero entry, at
positions a_i, b_i, c_i, then the restricted tensor is diagonal iff T[a_i, b_j, c_k] != 0 exactly for i = j = k;
a_i = a_j with i != j would make the off-diagonal entry (j, i, i) nonzero, so the three index maps are injective and
the cells (a_i, b_i, c_i) form an induced matching; the converse is clear. With injective weights a homogeneous row
has one nonzero entry. Checked exhaustively on 300 random supports in [3]^3, r = 2, 3: 6,123,600 monomial triples,
0 mismatches (script, part 2).

K-I2. One ERROR in a side sentence, corrected by annotation; the rest OK.
- B S(Phi) C^T = diag(t_i(Phi)) for Phi in the row space of A, with t_i the coordinates of Phi in the rows of A
  (independent because the first flattening of <r> has rank r): rederived, OK. Cauchy-Binet: OK.
- Maximum degree two of the (v, u) graph, hence paths and even cycles: OK (for a linear support the graph is simple).
- ERROR (harmless): 'the full minor of a cycle is a binomial (two perfect matchings)'. The two matchings have
  disjoint edges but may carry the same groups; then the two monomials coincide. Counterexamples inside the class
  (linear, tight, value degree two, two cells per group; 0/1 coefficients):
    6-cycle with groups p r q p r q:   det S(Phi) = 2 pqr   (one monomial; zero in characteristic 2);
    8-cycle with groups p q r s q p s r: det S(Phi) = 0 identically.
  The 4-cycle with groups p q p q (det = p^2 - q^2) is linear but not tight, so the smallest tight example is the
  6-cycle. General form: M_1 + (-1)^(m-1) M_2 for a cycle with 2m edges.
- The acyclic case (all minors 0 or +- one monomial), the only one used later: confirmed on 311 random acyclic
  linear supports with value degree <= 2 in [3]^3, [4]^3 (all square minors expanded symbolically); on 89 cyclic
  ones the minors have up to 4 monomials and coefficients of absolute value 1 or 2.
- Repair: bracketed note in K-I2 and an 'Auditor revision' section at the end of the proof file; bracketed note in
  round 914 of proofs/STATUS_ROUTE_B_CLAUDE.md. Nothing downstream uses the sentence (grep for 'binomial' in
  LEMMA_K_ACYCLIC_CLAUDE.md, LEMMA_K_GADGET_CLAUDE.md, ACYCLIC_REDUCTION_CLAUDE.md, the registry: no use).

### Tests

    python3 audits/scripts/audit_lemma_k_ideas.py      (about 10 s)
    1. supp <2,2,2>: cells 8 linear True connected True tight True value degrees [2] cells per first-coordinate group [2] nu_ind 2
       combinatorial degeneration: weights >= 0 True zero set [(0, 1, 2), (1, 2, 0), (2, 0, 1)] is a matching of size 3: True
       q = 2 #{XY = 0} = 58 formula 58 ratio to q^5: 1.812
       q = 3 #{XY = 0} = 417 formula 417 ratio to q^5: 1.716
       q = 5 #{XY = 0} = 4705 formula 4705 ratio to q^5: 1.506
    2. monomial restriction to <r> <=> induced matching of size r: tested 6123600 mismatches 0
    3. random linear value-degree-<=2 supports: acyclic 311 with a minor that is not 0 or +-monomial: 0 | cyclic 89 max number of monomials in a minor 4 abs coefficients seen [1, 2]
       6-cycle p r q p r q        linear True tight True value degrees [2] nu_ind 2 full minor {'pqr': 2}
       8-cycle p q r s q p s r    linear True tight True value degrees [2] nu_ind 2 full minor {}
       4-cycle p q p q            linear True tight False value degrees [2] nu_ind 1 full minor {'pp': 1, 'qq': -1}
       6-cycle with six groups    linear True tight True value degrees [1, 2] nu_ind 3 full minor {'ace': 1, 'bdf': 1}
    4. max of |Z| / nu_ind over 300 random linear value-degree-<=2 supports: 4.00 (greedy bound 10)
    5. W tensor: #{(x, y) : W(x, y, .) = 0}: q=2: 8; q=3: 21; q=5: 65   (= 2q^2 - q, dimension 2, GR(W) = 2)

### Verdict of pass 1

second AI audit: gap repaired (one false side sentence of the idea K-I2 corrected by annotation, with two
counterexamples; no result depends on it). K-O1 / F116 and F117: no gap found. Census counts of rounds 916, 917 not
reproduced. A later pass should: rerun r916 / r917 if the census data are available; decide whether the two
degenerate cycle supports (tight, two cells per group, singular or one-term pencil) are interesting test cases for
C642 over F_2 (their exact Q was not computed here).

## Pass 2, 2026-12-21 (run 348)

Audited file: proofs/LEMMA_K_IDEAS_CLAUDE.md, blob 940b15016d (last research commit 2836f5c; only the auditor note of run
189 since). 111 lines, read completely again, including the run 189 revision. Angle of this pass: the three items
pass 1 left open or only spot-checked (exact Q of the two degenerate cycle supports; the 'correct statement' of the
revision as a formula on cyclic supports; the census counts of round 916).

Scope NOT covered: literature statements (BCS97, CVZ, Kopparty-Moshkovitz-Zuiddam); round 917 counts (they need the
SAT generator of r761_pivot2.py; only the arithmetic of the stored output was compared: 2590 + 4 = 2594 acyclic,
51 + 3 = 54 cyclic, total 2648, 4 acyclic with two cells per group: agrees with the text); Q of the 8-cycle support
over F_3 at r = 3 (the decider needs hours at 4 x 4 x 4 over F_3) and over other fields.

### Findings

K-O1 / F116, K-I1, round 914 (F117): reread, OK, nothing new.

K-I2 and the run 189 revision: OK.
- New, the 6-cycle support p r q p r q has Q = 2 = nu_ind over EVERY field (hand proof, auditor, unreviewed).
  Here n1 = n2 = n3 = 3, so Q >= 3 would need invertible A, B, C with B S(Phi) C^T = diag(t_1, t_2, t_3)(Phi) as an
  identity of matrices of linear forms, t_i independent. Taking determinants, det B det C * 2pqr = t_1 t_2 t_3.
  Characteristic 2: the left side is 0, the right side is not. Otherwise, by unique factorisation each t_i is a
  scalar multiple of one of p, q, r, so B S_p C^T has exactly one nonzero entry and rank 1; but S_p has rank 2 (its
  two cells (p,0,0), (p,2,1) lie in different rows and columns). Contradiction. Q >= 2 from nu_ind = 2.
  Confirmed by the exact decider over F_2 and F_3. So this degenerate cycle is not a counterexample to C642.
- The 8-cycle support p q r s q p s r: Q = 2 = nu_ind over F_2 (exact decider; Q >= 3 has no solution), Q >= 2 over
  F_3. Over every field Q <= 3 because det S(Phi) = 0 identically. Q >= 3 over F_3 and other fields: NOT decided.
- The corrected statement of the revision (every minor is, up to sign, a product over components of 0, a matching
  monomial, or M_1 + (-1)^(m-1) M_2 for a whole cycle with 2m edges) was tested as a formula: prediction from the
  graph alone against the Leibniz expansion, on 608 supports (8 chosen, 600 random linear supports of value degree
  <= 2 in [3]^3 to [5]^3, half of them with groups merged at random to force coinciding matchings): 34570 minors,
  0 mismatches; 407 of them contain a whole-cycle factor that is not 0 or a single monomial. The sign (-1)^(m-1)
  is therefore confirmed for m = 2, 3, 4, 5.

Round 916: all five counts reproduced exactly from the stored census (r722_out/data.pkl, 16 orbits x 6345
matchings) with the author's enumeration functions and an independent tightness test (row space criterion over Q
instead of the sympy null space): conn_lin 64341, without PIM 43095, acyclic 37462, of which tight 36847, tight
among the first 2000 cyclic 1832. Additional number, not in the proof file: all cyclic supports without PIM: 5633,
of which tight 4752. 37462 / 43095 = 86.9 %, the 'about 87 %' of the text. Not independent of the census file
itself (the list of matchings and orbit representatives is the author's; R197 reproduced 6345 matchings and 16
orbits independently in run 345).

MINOR: none.

### Tests

    gcc -O2 -o /tmp/dec audits/scripts/audit_subrank_decide.c
    python3 -u audits/scripts/audit_lemma_k_ideas_pass2.py /tmp/dec        (about 100 s)
    1. 6-cycle p r q p r q      F_2  Q >= 2: 1
    1. 6-cycle p r q p r q      F_2  Q >= 3: 0
    1. 6-cycle p r q p r q      F_3  Q >= 2: 1
    1. 6-cycle p r q p r q      F_3  Q >= 3: 0
    1. 8-cycle p q r s q p s r  F_2  Q >= 2: 1
    1. 8-cycle p q r s q p s r  F_2  Q >= 3: 0
    1. 8-cycle p q r s q p s r  F_3  Q >= 2: 1
    2. product formula for minors: supports 608, minors 34570, mismatches 0, minors with a whole-cycle factor that is not 0 or +-monomial: 407
       control: 6-cycle p r q p r q full minor {('p', 'q', 'r'): 2} | 8-cycle p q r s q p s r full minor {}
    3. round 916 recount: orbits 16 matchings 6345 {'conn_lin': 64341, 'nopim': 43095, 'nopim_acyc': 37462, 'nopim_acyc_tight': 36847, 'nopim_cyc': 5633, 'nopim_cyc_tight_first2000': 1832, 'nopim_cyc_tight_all': 4752} time 83 s

### Verdict of pass 2

second AI audit: no gap found. The file was not changed in this pass. Left for a later pass: Q of the 8-cycle
support over F_3 (needs a faster decider at 4 x 4 x 4, r = 3); round 917 if a SAT solver becomes available.
