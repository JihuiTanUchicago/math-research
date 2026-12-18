# Audit of proofs/DIRECT_SUM_2C5.md (R025)

## Pass 1, 2026-11-30 (second AI audit): sections 1 to 3 only

- Audited file revision: git blob 419400e8d1; repository HEAD 0e11176 (shallow
  clone; `git log` reports only the boundary commit 12dace6 for this file).
- Scope: sections 1, 2 and 3 read line by line (definition of s, (L) and (S), Lemmas 2.1 to 2.4,
  3.1 to 3.5). Sections 4 to 9 NOT audited in this pass (checklist item 16). No script of
  experiments/a-strength/ was read or run in this pass, so whether the programs implement the tests
  exactly as stated in section 3 is NOT checked.
- Auditor: a Claude session of the same model family as the author.

### Findings

| Statement | Check | Finding |
|---|---|---|
| Section 1, (L) and (S) | Expansion with a^2 = 0. Lambda^2(V + a) = aV + Lambda^2 V, so s(T) is the strength sigma(aT) of MASTER.md. t < 4 is covered by t = 4 (pad with zero products). The last two points are not stated. | MINOR, clarified |
| Lemma 2.1 | Extension of the quadratic form sum x_i y_i to coefficients in the commutative ring of even elements; q^2 = 0. Tested with random bases of H. | OK |
| Corollary 2.2 | (L) is b(phi, Psi); (S) depends only on b by 2.1 (g need not preserve the quadratic form). Tested. | OK |
| Lemma 2.3 | Tensor rank of phi equals dim K, so the h_j are independent; (L) becomes T = sum f_j Q_j. | OK |
| Lemma 2.4 | dim rad <= min(r, 8 - r), r - rad even: r = 8: 0; r = 7: 1; r = 6: 0 or 2. Normal forms rederived by hand. For r = 6, rad = 2 the vectors dual to h_5, h_6 must be chosen in the orthogonal of h_1..h_4 with b(h'_5, h'_6) = 0 (possible: add a multiple of h_5 to h'_6); otherwise (S) has an extra term Q_5 Q_6. Not stated. "Up to gauge" is not needed: only a choice of bases. All four normal forms tested on random decompositions. | MINOR, clarified |
| Lemma 3.1 | f_j times a monomial of K-degree d is 0 or of K-degree d + 1. | OK |
| Lemma 3.2 | Reduction modulo (K) is a ring map. Basis-free form for r = 7: u is the element of K^* corresponding to the radical of W under K^* = W; changing the complement changes the dual vectors by multiples of u, so B lives on K^*/<u> and P(B) is defined modulo C(u) E_2. | OK |
| Lemma 3.3 | (F2) in E/(K). | OK |
| Lemma 3.4 | Rederived: q_kl + q_lk = tau_kl; degree-1 part of (S) is sum_k D_k Q_k^(1) because B is symmetric with zero diagonal; coefficient extraction of f_l is valid since the cofactor is free of K-variables. (SO) as printed (right side: sum over k < l for the fixed l). Tested with the s of actual decompositions; a wrong index convention is detected by the test. | OK |
| Lemma 3.5 | Rederived in the adapted basis: sum_k q_kl D'_k = C(u) rho_l + N q_ul; the stated condition is a relaxation, hence necessary. Lift independence identities checked by hand and numerically. | OK |

No GAP, no ERROR in sections 1 to 3. These sections give necessary conditions only, which is all that
is used.

### Tests

`python3 audits/scripts/audit_2c5_sec2_3.py` (under 1 s). Random decompositions with t = 4 that
satisfy (L) and (S) by construction (the lemmas hold for any cubic T), K spanned by variables:

```
Lemma 2.1 and Corollary 2.2: 60 random Psi, random bases and gauges ok
r = 8: normal form, Lemmas 3.1, 3.2, 3.4 (SO with the s of the decomposition): 25 random decompositions ok
r = 7: normal form, (S), 3.2, 3.5 (N = 0, R_p = R^(0)): 25 ok;  r = 6 rad 0: 25 ok;  r = 6 rad 2: 25 ok
lift independence identities of Lemma 3.5: 200 random cases ok
```

Negative controls (run once, not in the script): with Psi violating (S) the r = 8 assertions fail;
with the sum in (SO) taken over k > l they fail. Limit of the test: the random solutions of (S) are
of a special kind (two products sharing a factor, one product with a common linear factor, one zero
factor, then a random symplectic gauge).

### Verdict

Second AI audit, sections 1 to 3: no gap found; two clarifications appended to the proof file. A later
pass should check that the second-order programs in experiments/a-strength/ use the index convention
of (SO) and the module (C(u), Ann(C(u))) * (linear forms) exactly as in Lemma 3.5.

## Pass 2, 2026-11-30 (second AI audit): sections 4 to 9

- Audited file revision: git blob c327224c2b; repository HEAD 2151d29 (shallow clone).
- Scope: sections 4, 5, 6, 7, 8, 9 read line by line. Hand statements checked: Lemma 4.1,
  Proposition 4.2, Lemmas 5.1, 5.2, Corollary 5.3, the logic of the case table (that the shapes
  and arrangements listed cover every 4-pair decomposition), the use of Witt's theorem in 6.1, the
  reduction of section 7 to exact instances, the symmetries of section 8.
  Recomputed by programs written by the auditor from the statements (no shared code): the whole
  DATA block of section 4, all dihedral orbit counts, the group of section 8(b) and the stabilizer
  orbit counts behind the (3,4,1) and (3,3,2) rows, the first-order claims of 6.1 (both
  arrangements) for all 15 representative pairs.
  NOT checked (heavy enumerations, excluded by the audit rules): every "first order" and "second
  order" entry of the table for dimensions 7 and 8; the 208,320 annihilator tests of 6.1; all
  exact-satisfiability verdicts (281 instances of 6.1, 1,196 of section 7) and the RUP proofs; the
  C programs sat/so8, fo7, fo341, fo332 were not read. The theorem s(2 C5) >= 5 rests on these.
- Auditor: a Claude session of the same model family as the author.

### Findings

| Statement | Check | Finding |
|---|---|---|
| Section 4, ess | The squarefree ring over F2 is Sym(V)/(v^2 : v in V), so it is GL(V)-invariant and has the partial derivatives; the minimal space X with c in the subalgebra of X is unique (monomial basis adapted to two candidates). ess = 3 implies c = product of any basis (permanent = determinant = 1). | OK |
| Lemma 4.1 | K/(K_1 + K_2) meets both summands trivially (an element of K with second component in K_2 has first component in K cap V1). Monomial argument in E/(K) rederived. | OK |
| DATA block | Recomputed with a different method (T as a trilinear form on the dual space, ess = rank of the restriction to L^perp; all subspaces in RREF): identical in every number, including "no ess = 4" and the killer counts 30 / 7,291 / 384,851. The five 2-dim L with ess 3 are exactly <u_i, u_{i+2}>, with c the monomial of the opposite edge. | OK |
| Proposition 4.2 | Case analysis redone by hand (e <= 2, 3, 4, >= 5; k_i = 4 with e = 4 forces the other k = 0). Non-killer shapes: E_1 inside X by uniqueness of the essential space; phi(E_1) = E_2. | OK |
| Lemma 5.1 | A monomial y_i A of T2 has a K_2-variable in A (also when A contains another y); hence g_i only in K-degree >= 2. Uses only that K_2 is a killer of T2. Tested on 40 random gluings. | OK |
| Lemma 5.2 | Proof checked; confirmed exhaustively for 225 matrices B' (all with m <= 4, sample for m = 5; m + d <= 6; all borders). | OK |
| Corollary 5.3 | d = 1: m = 7, c odd, c <= 1: rank 6. d = 2: m = 6, c in {0, 2}: rank >= 4. The statement is also right if more than d forced quadrics vanish. | OK |
| Section 6, completeness | r = dim K in {6, 7, 8} by 2.3, 2.4, 4.2; every shape of 4.2 has a row; for r = 6 both arrangements are treated, for r = 7 all 127 directions u. Representatives: unordered pairs of dihedral classes; for glued shapes all gluings of the representatives are taken (over-coverage is harmless). | OK |
| Section 6, counts | 900, 15, 36,455, 241,935, 4,200, 344,035, 199,135, 13,888, 651, 208,320, 266,804 recomputed. The rows use different conventions that the text does not state: 33,164,145 = 5 x 829 x 127 x 63 (representatives, all gluings); 105,773,220 = 1,322 x 80,010 (side 1: representative and a plane X up to the stabilizer of K_1 in the group of 8(b); side 2: representative, plane and ordered basis); 80,304 = 478 x 168 (K_1 = <u_0, u_2>, 478 dihedral classes of the 4,285); 1,291,584 = 31 x 31 x 168 x 8 for the single representative pair. The numbers 829, 39,827, 478, 1,322 (= 287 + 249 + 262 + 262 + 262) were recomputed by the auditor. | MINOR, clarified |
| 6.1, radical 0 | The 15 products are independent for all 15 representative pairs (recomputed). Annihilator tests not rerun. | OK (first claim) |
| 6.1, radical 2 | Recomputed from Lemma 3.2 for all 15 pairs, all 651 U, all 28 nondegenerate B on K^*/U: exactly one solution in total, for (cover, cover), with U spanned by one direction per copy and B block diagonal. It coincides with the arrangement written in the text (f_1 = u_0 + u_1, f_2 = u_3, radical form u_1, after rotation). Witt: an isometry between subspaces of a nondegenerate alternating space extends, so the tuple (h_j) is determined up to gauge by its Gram matrix, and the Gram matrix corresponds to (U, B). The driver r297.py encodes this arrangement (slots (f_1, f_2), (f_3, f_4), (f_5, 0), (f_6, 0)). | OK |
| Section 7 | For r = 8, B = G^-1 with G the Gram matrix of the h_j, and a B a^T = J for the coordinate matrix a of (l_i, m_i) in the basis f: "Darboux basis of B" means B read as a form on K. The author's builder (darb8 in r274c.py) uses this convention. Test: in the basis of the instance first order must hold with B = J; true for 63 of 63 sampled instances (59 of them with B different from its inverse, so a confusion of B with its inverse would be seen). The gauge freedom is exhausted by one Darboux basis (Corollary 2.2, W = H). | MINOR, clarified |
| Section 8 | (a), (b), (c) checked; the group of (b) has order 10,240 and its 12 generators preserve T_C5 (recomputed). Stabilizers of the five 3-dim representatives: orders 2,048, 2,048, 512, 512, 512; orbits on lines of V/K: 29, 29, 26, 26, 26 (author: 26 to 29); on planes: 287, 249, 262, 262, 262 (author: the same multiset). | OK |
| Section 9 | The trust statement is accurate; nothing to add except the list "NOT checked" above. | OK |

No GAP and no ERROR in the hand part of sections 4 to 9.

### Tests

```
gcc -O2 -o /tmp/d audits/scripts/audit_2c5_data.c && /tmp/d /tmp/data.txt          (19 s)
dim L = 1: 1023 subspaces; ess histogram: 7:5 8:15 9:1003
dim L = 2: 174251 subspaces; ess histogram: 3:5 5:135 6:655 7:6080 8:167376
dim L = 3: 6347715 subspaces; ess histogram: 0:30 3:4285 5:61480 6:333760 7:5948160
dim L = 4: 53743987 subspaces; killers: 7291
dim L = 5: 109221651 subspaces; killers: 384851

python3 audits/scripts/audit_2c5_sec4_9.py /tmp/data.txt                             (3 s)
  killers dim 3: 30 objects, 5 orbits, orbit sizes [(5, 4), (10, 1)]
  killers dim 4: 7291 objects, 829 orbits, orbit sizes [(1, 1), (5, 198), (10, 630)]
  killers dim 5: 384851 objects, 39827 orbits, orbit sizes [(1, 7), (2, 2), (5, 2668), (10, 37150)]
  3-dim L with ess 3: 4285 objects, 478 orbits, orbit sizes [(5, 99), (10, 379)]
  covers one orbit; five 2-dim L = <u_i, u_i+2>; four-vertex subspaces are killers
  Lemma 5.2: 225 matrices ok; arithmetic of section 6 ok; a B a^T = J: 200 ok; Lemma 5.1: 40 ok

python3 audits/scripts/audit_2c5_stab_orbits.py /tmp/data.txt                        (4 s)
  order of G: 10240; generators preserve T_C5; plane orbits 287, 249, 262, 262, 262; total 1322
  (orbits from 40 random stabilizer elements: counts are upper bounds, and they equal the author's)

python3 audits/scripts/audit_2c5_dim6_firstorder.py /tmp/data.txt                    (2 s)
  rank of the 15 products = 15 for all 15 pairs; rank-4 solutions (U, B): 1 for (cover, cover), 0 otherwise

cd experiments/a-strength && python3 ../../audits/scripts/audit_2c5_sec7_convention.py
  instances in the list: 1196 | checked: 63 | first order holds with B = J in the basis of the instance: all
  of these, B is its own inverse (check not discriminating) for: 4
```

### Verdict

Second AI audit, sections 4 to 9: no gap found in the hand lemmas and in the logic of the case
table; the enumeration data of section 4, the orbit counts and the dimension-6 first-order claims are
reproduced independently. The computer-assisted core (first and second order in dimensions 7 and 8,
the exact instances) is NOT reproduced by this audit. A later pass should: reimplement Lemma 3.5 for
one (3,4,0) pair and compare the list of admissible (u, B); rerun the 281 + 1,196 exact instances
with an independent encoder; reimplement the first-order test for (2,2,3) (168 killers, cheap).

## Pass 3, 2026-12-18 (run 269, second AI audit): sections 2 to 3 as algorithms, and three rows of the case table reproduced

- Audited file revision: git blob 873b3b1837 (before the auditor note of this pass); repository HEAD 72814ca.
- Angle (new): passes 1 and 2 checked the lemmas of section 3 by inserting the data of a known decomposition, and did
  not reproduce any first or second order entry of the table in dimensions 7 and 8. This pass implements Lemma 3.2
  (r = 7 and r = 8), Lemma 3.4 and Lemma 3.5 as EXISTENCE tests, from the statements only (own squarefree arithmetic, own
  change of variables, own linear algebra; no code of experiments/a-strength is imported or was read for this purpose),
  validates them on planted decompositions of two new kinds, and runs them on 2 C5.
- Scope. Reread completely: the whole file (291 lines). Rederived by hand: Lemma 3.4, Lemma 3.5 in an arbitrary basis of
  K (see finding 3.5 below), the arithmetic of the table rows (3,4,0), (2,2,3), (4,4,0). Recomputed: see "Reproduced".
  NOT checked in this pass or any earlier one: first and second order for the rows (3,3,1), (3,5,0), (3,4,1), (3,3,2),
  (2,3,3), (2,2,4); the first-order selection of the 45 pairs among the 344,035 pairs of row (4,4,0) (17,731 + 5,253
  pairs, 45,237,184 classes); the 208,320 annihilator tests of 6.1; every exact-satisfiability verdict (281 + 1,196
  instances) and the RUP proofs. The theorem s(2 C5) >= 5 still rests on these.
- Auditor: a Claude session of the same model family as the author. Inputs taken from the author: only the names (index
  numbers) of the nine four-form killers of section 7 and the number of matrices per pair in r275_list.json (the numbers
  being compared), and the edge labelling x_i = edge (i, i+1) (verified against the cubic).

### Findings

| Statement | Check | Finding |
|---|---|---|
| Lemma 3.2, r = 8 and Lemma 3.4 | Implemented as: kernel of B -> P(B) on the 28 coordinates, all rank-8 elements, then for each B solvability of the linear system (SO) in the 36 x 12 coefficients of s. Planted decompositions (t = 4, r = 8, n = 20, (S) = the Pluecker relation among the six minors of a 2 x 4 matrix of random linear forms, plus one product with equal factors; the quadrics have parts of every K-degree): B = J passes in 40 of 40; with the right side of (SO) scrambled or with another matrix, 80 of 80 fail. | OK |
| Lemma 3.2, r = 7 (basis-free form) | Implemented as: for each of the 127 directions u, the exact space of bivectors on K^*/<u> with P(B) in C(u) E_2 modulo (K) (linear algebra in the 93 unknowns (B, R)), searched for rank 6 (Pfaffian table, 13,888 nondegenerate matrices). Planted r = 7 decompositions: the planted direction is found in 24 of 24. The planted families are degenerate (97 to 127 admissible directions each), so this control only shows that the test can answer yes; random forced quadrics give 0 admissible directions in 6 of 6. | OK |
| Lemma 3.5 | Rederived without adapting the basis: with Q: K^* -> E_2 the linear map of 2.3 and any lift B of the bivector, (S) is sum_{j<k} B_jk Q_j Q_k + Q(u) R = 0 in EVERY basis f of K (squares vanish), so the K-degree-1 part is sum_k (D_k + u_k R^(0)) Q_k^(1) + R^(1) C(u) and the statement holds verbatim for any basis and any lift. Implemented in that form (7 x 7 symmetric s, generators v C(u) and v N for a basis N of Ann_2(C(u)), independently for every l). Planted decompositions of two kinds pass in 30 of 30 (dim Ann_2(C(u)) = 1 or 23); scrambled tau fails in 30 of 30. | OK |
| Lemma 3.5, degenerate case | If C(u) = 0 then Ann(C(u)) is all of E_2/(K), the module is all of E_3/(K) and the test of 3.5 holds for every (u, B): the lemma is true but excludes nothing. Not said in the text. In the only row where 3.5 is used, (3,4,0), no admissible (u, B) has C(u) = 0 (checked on all 36,455 pairs, see below; the dimension of Ann_2(C(u)) is 1, 5 or 23 there). | MINOR, clarified in the proof file |
| Section 6, row (2,2,3) | Reproduced completely: K = <u_0, u_2> + <u'_0, u'_2> + graph of phi for the 168 isomorphisms phi of the essential spaces <x_3, u_3, u_4>, <x'_3, u'_3, u'_4> (each verified to be a killer; a gluing that is not such an isomorphism is not a killer); 168 x 127 = 21,336 pairs (K, u): no rank-6 B. The table says "0 admissible". | OK, reproduced |
| Section 6, row (3,4,0) and 6.2, first order | Reproduced completely, for the 5 dihedral representatives of the three-form killers and all 7,291 four-form killers, all 127 directions. Cover representative: admissible (u, B) for 1,791 four-form killers, 180,788 in total = 178,400 + 2,388 (the author's numbers: 2,388 on the 851 killers with one admissible direction, 178,400 on 940 killers, among them the five four-vertex killers with 23,296 each). Each of the four non-cover representatives: admissible only for the five four-vertex killers, 21,504 each (112 directions x 192 B). | OK, reproduced |
| Section 6, row (3,4,0), counts | The row says "36,455 pairs (5 reps x 7,291)" and "266,804 admissible (u, B)". Over the 36,455 pairs the number of admissible (u, B) is 180,788 + 4 x 5 x 21,504 = 610,868. The number 266,804 = 180,788 + 4 x 21,504 counts, for a non-cover representative, only ONE of the five four-vertex killers of the other copy (they are equivalent under the dihedral group of that copy, which acts independently), while for the cover all five are counted. No consequence: both ways cover every orbit. | MINOR, clarified in the proof file |
| Section 6, row (3,4,0), second order | Reproduced completely with the independent implementation of Lemma 3.5: all 610,868 admissible (u, B) fail (180,788 for the cover, 107,520 for each other representative). The table says "all 266,804 fail (3.5)". | OK, reproduced |
| Section 7, the 1,196 matrices | For each of the 45 pairs of section 7: ALL nondegenerate first-order solutions B were enumerated (3,072 for each of the 36 pairs without the four-vertex killer, 286,720 for each of the 8 pairs with one four-vertex killer; for the pair of two four-vertex killers, dim ker P = 24, by classes modulo {B : B C = 0}, which is legitimate by the note after Lemma 3.4) and Lemma 3.4 applied. The number of matrices passing equals the number of matrices of that pair in the author's list in all 45 pairs (8, 16, 24, 32, 48, 252; total 1,196). So on these 45 pairs: no first-order solution of rank 8 outside the list passes second order, and every listed one does (as a count). This also answers the question left by pass 1 (do the programs use the index convention of (SO)): an implementation written from the statement gives the same pass sets as sat/so8 here. | OK, reproduced |
| Section 9, round 298 | "for 36 of the 45 pairs ALL rank-8 first-order solutions were enumerated (110,592 matrices)": 36 x 3,072 = 110,592, reproduced. | OK |
| Sections 4, 5, 8 | Reread; nothing new against pass 2. | OK |

No GAP and no ERROR. Two MINOR points, both clarified in the proof file (auditor revision of this date).

### Tests

Scripts in audits/scripts/ (pure Python 3; run from that directory). data.txt is the output of the pass 2 program
(`gcc -O2 -o d audit_2c5_data.c && ./d data.txt`, 30 s).

```
python3 audit_2c5_p3_ctl8.py
  planted decompositions (Pluecker type), Lemma 3.1, first order, (SO) with B = J: 40 of 40 pass
  controls (scrambled tau; another matrix B): 80 of 80 fail (SO)
python3 audit_2c5_p3_ctl7.py
  planted direction admissible in 12 of 12; number of admissible u per instance: [97, 97, 97, 97, 127, 97, ...]
  random forced quadrics: admissible u per instance: [0, 0, 0, 0, 0, 0]
python3 audit_2c5_p3_so340.py control
  controls: planted r = 7 decompositions pass first order and Lemma 3.5: 30 of 30 (dim Ann_2(C(u)): [1, 23])
  controls: scrambled tau fails Lemma 3.5: 30 of 30
python3 audit_2c5_p3_fo223.py                                                        (7 s)
  controls: planted r = 7 decompositions: the planted direction u is admissible in 12 of 12; other admissible u in total: 1428
  (2,2,3): 168 killers, 21336 pairs (K, u), admissible (u, B): 0
  control for Lemma 4.1: gluing x_3+x'_3, u_3+u'_3, u_4+x'_1 is a killer: False
python3 audit_2c5_p3_fo340.py data.txt REP      for REP = 0..4                        (130 to 160 s each)
  rep 0 [64, 256, 512] | pairs: 7291 | pairs with admissible (u, B): 1791 | admissible (u, B) in total: 180788 | of these with C(u) = 0: 0 directions
  rep 1 [16, 64, 256]  | pairs: 7291 | pairs with admissible (u, B): 5 | admissible (u, B) in total: 107520 | of these with C(u) = 0: 0 directions
  rep 2 [64, 256, 528] | the same numbers     rep 3 [64, 256, 560] | the same numbers     rep 4 [64, 384, 512] | the same numbers
  (rep 0, admissible per pair: 2 (640 pairs), 4 (200), 28 (11), 32 (780), 96 (110), 224 (15), 768 (30), 23296 (5))
python3 audit_2c5_p3_so340.py data.txt REP audit_2c5_p3_fo340_repREP.json 99999      (35 to 65 s each)
  rep 0 | pairs: 1791 | admissible (u, B) tested: 180788 | fail Lemma 3.5: 180788 | dim Ann_2(C(u)): [(1, 300), (5, 3001), (23, 40)]
  rep 1, 2, 3 | pairs: 5 | tested: 107520 | fail Lemma 3.5: 107520 | dim Ann_2(C(u)): [(1, 400), (5, 140), (23, 20)]
  rep 4       | pairs: 5 | tested: 107520 | fail Lemma 3.5: 107520 | dim Ann_2(C(u)): [(1, 360), (5, 180), (23, 20)]
python3 audit_2c5_p3_so440.py "<the 44 pairs>" ../../experiments/a-strength/r275_list.json   (1 s or 60 to 80 s per pair)
  36 pairs: dim ker P = 15 | rank-8 first-order solutions: 3072 | pass (SO) = author's list (8, 16 or 32) in every pair
   8 pairs (x, 7260): dim ker P = 20 | rank-8 first-order solutions: 286720 | pass (SO) = author's list (24 or 48) in every pair
python3 audit_2c5_p3_so440z.py                                                       (54 s)
  dim ker P = 24 | dim Z = 6 | classes: 262144
  classes passing (SO): 2401 | rank-8 matrices in them: 252 | author's list: 252
```

Limits of these tests. (1) Section 7 is compared by COUNT per pair, not matrix by matrix (the author's code for the
matrices was not decoded). (2) The planted r = 7 families are degenerate at first order (see the table). (3) The killers
of row (3,4,0) come from the auditor's own enumeration of pass 2 (7,291 four-form killers, 5 representatives), not from
the author's files; the agreement of the totals 180,788 = 178,400 + 2,388 and 21,504 with the author's notes is the
cross-check.

### Verdict

Second AI audit, pass 3: no gap found. Rows (2,2,3) and (3,4,0) of the case table and the second-order selection of the
1,196 matrices of section 7 (on its 45 pairs) are now reproduced by independent programs. Still resting on the author's
programs alone: rows (3,3,1), (3,5,0), (3,4,1), (3,3,2), (2,3,3), (2,2,4), the first-order selection of the 45 pairs of
row (4,4,0), the annihilator tests of 6.1 and all exact-satisfiability verdicts. A later pass should take, in this
order: the 281 + 1,196 exact instances with an independent encoder and a brute-force or DPLL check (the instances are
reported to be refuted mostly by unit propagation); row (2,3,3) (80,304 killers, first order r = 8 with
audit_2c5_p3_lib.py: about 1 hour, or a sample); row (3,3,1) on a sample of the 241,935 killers (0.04 s each).
