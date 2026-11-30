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
