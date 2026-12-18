# Audit of proofs/GRAPH_STRENGTH_MOD_IDEAL.md (R031, Lemma C, conditional reduction)

## Pass 1, 2026-12-04 (run 11)

Audited blob 7c9eb255f9 (HEAD f0d636e). Scope: whole file, read line by
line; R030 (Lemma M in HARDNESS_ROUTE_NOTES.md) and the statement of R029
read for the interfaces; the author's r324.py, r324b.py were read, not run.

Findings.
- Setting (I monomial, sum A_e C_e = I in degree 4): OK.
- R030 as used: gamma_j(Q + sum A_e C_e) = gamma_j(Q) modulo I, then R010. OK.
- Lower bound: gamma_j(Q_G) = sum over 2j-sets (coefficient (2j-1)!!, odd);
  a monomial prod p_i lies in I iff the set contains an edge. OK.
- Upper bound: p_i p_i' = A_ii' y_i y_i' for an edge; the lift
  sum B_ii' p_i ^ p_i' has rank rank(B) because the p_i are independent. OK.
- Consistency remark and clique-cover corollary: OK (rank of J - I over F2
  is c for even c, c - 1 for odd c).
- Lemma C: OK (rank at most 2 alternating = det(w_i, w_i'); vertices with
  w_i = 0 have no non-neighbour).
- Conditional reduction: logic OK given Claim X; quotation of R029 item 3
  OK (s = 0, r = r_0 = |E|, t = |E| + 1, probes of rank > 8(2|E|+1)^2 from
  the Probes lemma). MINOR: "H with an edge" is not needed.
- Computations: C_7 reproduced independently. "All graphs on at most 5
  vertices: floor(alpha/2) = mr/2" reproduced (1099 graphs incl. N = 1..5).
  C_7 plus a chord: not reproduced.

Tests: `python3 audits/scripts/audit_item23.py` (from audits/scripts).
Output (graph part):

```
== GRAPH_STRENGTH_MOD_IDEAL.md
  gamma_j(Q_G) formula and the criterion 2j <= alpha: OK (3 graphs, j <= 3)
  all 1099 labelled graphs on <= 5 vertices: mr even, mr >= 2 floor(alpha/2), Lemma C: OK; mr = 2 floor(alpha/2) in 1099
  sigma_mod <= 1 iff mr <= 2 for 74 graphs on 2..4 vertices (exhaustive search for the product; 0 negative cases skipped, annihilator too large): OK
  C5 (control, must exist)     quadric monomials mod I  40, dim Ann 30, product exists: True
  C5 + isolated vertex         quadric monomials mod I  61, dim Ann 16, product exists: False
     (complement is the 5-wheel, not 3-colourable; mr = 4, alpha = 3; Claim X predicts False)
  C7                           quadric monomials mod I  84, dim Ann 14, product exists: False
     (alpha = 3, mr = 4; file claims dim Ann = 14 and no product) 0 s
C5 + isolated vertex admits a product modulo I: False
all assertions passed, 3 s
```

Additional exhaustive check: for all 74 labelled graphs on 2 to 4 vertices
the product search agrees with mr <= 2. New data point for Claim X:
C_5 plus an isolated vertex has sigma_mod = 2.

Verdict: second AI audit: no gap found. Claim X is open (as the file says).
A later pass: C_7 plus chord; a graph with non-3-colourable complement,
alpha <= 3 and 8 vertices (Mycielski-type complement) as a harder test of
Claim X; the Probes lemma size bound as quoted.


## Pass 2, 2026-12-18 (run 273, second AI audit, re-audit rule (b), new angle)

- File: proofs/GRAPH_STRENGTH_MOD_IDEAL.md, blob 9cefa693f0 before this
  pass (last modifying commit 24a5ce5, an auditor commit). This is the
  first of the four files of checklist row 23; the other three
  (R009_DEFINITION.md, Q3_CASE_54.md, Q3_STRENGTH_STATUS.md) were NOT
  reread in this pass.
- Scope: whole file reread line by line; R031 (both bounds), the
  consistency remark, the corollary and Lemma C rederived from the
  statements; the quotation of R030 compared with the registry row; the
  conditional section reread. New angle: exact product search in C with
  both factors in the annihilator, on C_7 plus a chord (left open by pass 1)
  and on 16 new 7-vertex instances for Claim X.
- Verdict: **second AI audit: no gap found** in R031, the corollary and
  Lemma C. One MINOR (imprecise sentence about "C_7 plus one chord",
  annotated in the proof file). Claim X remains open; 17 more instances
  agree with it.

### Findings

| Item | Check | Finding |
|---|---|---|
| Setting | I is a monomial ideal; degree-4 part = sum A_e Lambda^2 V | OK |
| R031 lower bound | gamma_j(Q_G) = e_{2j}(p): a 2j-set has (2j-1)!! perfect matchings, an odd number; monomial in I iff the set contains an edge; R030 as in the registry | OK |
| R031 upper bound | edge terms lie in I; mu of an alternating tensor of rank 2m over the p_i is a sum of m products (explicitly (sum u_i p_i)(sum v_i p_i) = sum_{i<i'} B_{ii'} p_i p_{i'} for B = u v^T + v u^T, using p_i^2 = 0) | OK |
| consistency, corollary | J - I of size a has rank a (a even) or a - 1 (a odd); non-adjacent vertices lie in different cliques of a clique partition | OK |
| Lemma C | rank <= 2 alternating = u v^T + v u^T; a vertex with w_i = 0 is adjacent in G to all others | OK |
| Computations, "the same outcome for C_7 plus one chord" | MINOR. There are two chords up to the symmetry of C_7. For the chord 0-3 (distance 3; the one run by experiments/a-strength/r324b.py) the outcome is the same: alpha = 3, mr = 4, dim Ann = 16, no product, sigma_mod = 2 (reproduced here for the first time). For a chord at distance 2 (0-2) the outcome is different: the complement becomes 3-colourable (classes {0,1,2}, {3,4}, {5,6}), mr = 2, and a product exists (12,288 of the 2^21 - 1 nonzero annihilator elements are a first factor). This agrees with Lemma C and with Claim X; only the sentence was imprecise. Annotated | MINOR, fixed |
| Claim X (open) | see the table of instances below | still open, no counterexample |

Observation (computed, not in the file): for C_7 the 14-dimensional
annihilator of Q_G in degree 2 of the quotient has all pairwise products
equal to zero modulo I, which is why no product exists there.

### Tests run

Both factors of a product Q_G = R R' (mod I) lie in the annihilator of Q_G
(R Q = R R R' = 0 and R' Q = R R' R' = 0, squares of 2-forms vanish over
F_2), so the search runs R over the annihilator by Gray code and solves a
linear system for R' in the annihilator. Pass 1 let R' be arbitrary; the
two searches agree on C_7.

```
$ cd audits/scripts && gcc -O2 -o search audit_item23_pass2_search.c
$ python3 audit_item23_pass2_export.py C7+chord03 C7+chord02 coMoser | ./search      (4 s)
C7+chord03: alpha=3 mr=4 complement 3-colourable=0, dim Ann=16, quartic coordinates=33: 0 of 65535 elements R admit R' with R R' = Q_G mod I
C7+chord02: alpha=3 mr=2 complement 3-colourable=1, dim Ann=21, quartic coordinates=46: 12288 of 2097151 elements R admit R' with R R' = Q_G mod I
coMoser: alpha=3 mr=4 complement 3-colourable=0, dim Ann=22, quartic coordinates=43: 0 of 4194303 elements R admit R' with R R' = Q_G mod I

$ python3 audit_item23_pass2_family.py 25 | ./search                                 (about 3 min; without 25: 8 s, 13 graphs)
W5+v[]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=23, quartic coordinates=35: 0 of 8388607 elements R admit R' with R R' = Q_G mod I
W5+v[0]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=24, quartic coordinates=46: 0 of 16777215 elements R admit R' with R R' = Q_G mod I
W5+v[5]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=24, quartic coordinates=36: 0 of 16777215 elements R admit R' with R R' = Q_G mod I
Moser+[]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=22, quartic coordinates=43: 0 of 4194303 elements R admit R' with R R' = Q_G mod I
W5+v[0,1]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=18, quartic coordinates=36: 0 of 262143 elements R admit R' with R R' = Q_G mod I
W5+v[0,2]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=25, quartic coordinates=57: 0 of 33554431 elements R admit R' with R R' = Q_G mod I
W5+v[0,5]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=20, quartic coordinates=42: 0 of 1048575 elements R admit R' with R R' = Q_G mod I
Moser+[(1,4)]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=20, quartic coordinates=43: 0 of 1048575 elements R admit R' with R R' = Q_G mod I
Moser+[(1,6)]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=18, quartic coordinates=35: 0 of 262143 elements R admit R' with R R' = Q_G mod I
Moser+[(1,4),(2,5)]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=19, quartic coordinates=43: 0 of 524287 elements R admit R' with R R' = Q_G mod I
Moser+[(1,4),(1,6)]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=17, quartic coordinates=36: 0 of 131071 elements R admit R' with R R' = Q_G mod I
W5+v[0,2,5]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=20, quartic coordinates=48: 0 of 1048575 elements R admit R' with R R' = Q_G mod I
Moser+[(1,4),(2,6)]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=16, quartic coordinates=33: 0 of 65535 elements R admit R' with R R' = Q_G mod I
W5+v[0,1,3]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=19, quartic coordinates=41: 0 of 524287 elements R admit R' with R R' = Q_G mod I
W5+v[0,1,2,3]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=16, quartic coordinates=34: 0 of 65535 elements R admit R' with R R' = Q_G mod I
W5+v[0,1,2,3,4]: alpha=3 mr=4 complement 3-colourable=0, dim Ann=16, quartic coordinates=35: 0 of 65535 elements R admit R' with R R' = Q_G mod I
```

The family: H = complement of G is the Moser spindle plus at most two
extra edges, or the 5-wheel plus a seventh vertex with any neighbourhood,
K4-free in both cases (with a K4 in H, alpha(G) >= 4 and sigma_mod >= 2 is
already proved by R031). The list is thinned by a degree-based invariant,
not by a true isomorphism test, so non-isomorphic graphs with the same
invariant may have been merged: 16 graphs were run, not "all" graphs of
the family. In all 16 the complement is not 3-colourable, mr = 4, and no
product exists, so sigma_mod(Q_G) = 2 = mr(G)/2 > floor(alpha/2) = 1.

### What a later pass should look at

The other three files of row 23 with a new angle (R009_DEFINITION.md; the
Q3 notes, whose SAT data were never re-run). For Claim X: every K4-free
4-chromatic H on 7 vertices with a true isomorphism test; an 8-vertex
instance (the annihilator is larger; the search needs the symmetry of H or
a meet-in-the-middle). Claim X is the single statement on which the conditional
3-colourability route rests; this pass did not search the rest of the
repository for a later proof attempt (the registry row R031 has none).
