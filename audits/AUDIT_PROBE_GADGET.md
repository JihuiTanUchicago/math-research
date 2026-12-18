# Audit of proofs/PROBE_GADGET.md (R029)

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: git blob 4d4aee5974; repository HEAD 0e11176. The clone
  is shallow, so `git log -- proofs/PROBE_GADGET.md` only reports the shallow boundary commit 12dace6; the
  registry dates the file to rounds 322 and 323.
- Scope: whole file read line by line (theorem, proofs of items 1 to 3, remarks, probe lemma). Interfaces
  checked: R001 as stated in BASIC_IDENTITIES.md (Theorem A2), registry rows R006 and R029, the lift
  formulation of MASTER.md (strength = half the minimum rank of a lift; support = image of the lift).
  Not checked: agreement with the original R006 (the file itself says it cannot be confirmed); the use of
  R029 inside R007_LINEAR_HARDNESS.md (item 22).
- Auditor: a Claude session of the same model family as the author.

### Findings

| Step | Check | Finding |
|---|---|---|
| Identity (1) | m_{2j-1} m_{2j} expanded; cross terms give A_{2j}B_{2j} and A_{2j-1}B_{2j-1}; characteristic 2. Tested (test 1). | OK |
| Proof of 1 | For any C_i the sum over i > 2s of A_i(B_i + C_i) is a sum of r_0 products after writing the A_i in a basis of U_rad. Strength of an element of Lambda^4 X is the same over X and over V (project along Y), so sigma_mod does not depend on the ambient space. | OK |
| Proof of 2, set up | mu(H_0) = Qhat + Q_res by (1); rank H_0 <= 2s + 2r (in fact <= 2s + 2r_0); rank T <= 2t' + 2s + 2r. p = Lambda^2 of the projection to Y does not increase rank, kills Lambda^2 X, sends m_i to B_i. | OK |
| Step 1 | T is alternating of rank rho, hence a sum of rho/2 wedges F_i ^ G_i; mu(T) = sum F_i G_i = Q_res; R001 with rho/2 products gives T(x^y) = iota_y iota_x Q_res + E, rank E <= 2 rho. Contractions of an element of Lambda^4 X stay in Lambda^2 X. The functionals x^y span the dual of Lambda^2 V, so S has a basis of rho elements T(x^y). Bound 2 rho^2. Tested for rho = 2 (test 3): the bound 2 rho = 4 is attained, so it is not vacuous. | OK |
| Step 2 | p(m) = p(sigma) has rank <= 2 rho^2 <= 8(t'+s+r)^2 <= R and lies in the probe span, whose nonzero elements have rank > R. So p(m) = 0 and m = 0. The inequality directions ("greater than R" in the hypothesis, ">=" in the threshold) fit. | OK |
| Step 3 | Rank of the matrix c is r_0 because the A_i span U_rad; m'_l independent; Lambda^2 Z = Lambda^2 Z' + U_rad ^ Z direct; the 2r_0 + 2s vectors a_l, m'_l + d_l, m_j are independent modulo Z' (the a_l modulo Z', the others modulo Z by Step 2). Rank additivity for a hyperbolic block on a complement. Tested on synthetic block forms (test 4). | OK |
| Step 4 | mu(a ^ d) = ad; the projection V -> X induces an algebra map commuting with mu and not increasing the rank of a lift; a_l is a combination of the A_i, which gives the C_i. With item 1 this gives equality. | OK |
| Proof of 3 | Both directions; when t < s + r_0 both sides are false under the threshold. | OK |
| Sentence "item 3 is the statement of R006" | Holds for the registry row as far as it is defined (r_0 = r). Agreement with the recovered R006 file is item 22. | not audited here |
| Remarks 1 to 4 | Remark 1: specialization k = 2s, A_i = 0 is correct. Remark 3 follows from Step 3. | OK |
| Probe lemma | Leading-index argument: w_j has leading index j + i_0 - 1; the w_j are independent and lie in the span of the v's. Exhaustive for l <= 5, k <= 6 (test 2). Consequence: l > 4(t+s+r)^2 gives 2l - 1 >= 8(t+s+r)^2, so R = 2l - 1 is admissible. | OK |

Remark of the auditor (not a defect): rank H_0 <= 2s + 2r_0, so the proof gives the slightly weaker
hypothesis R >= 8(sigma(Qhat) + s + r_0)^2. Recorded in the proof file.

No GAP, no ERROR.

### Tests

`python3 audits/scripts/audit_probe_gadget.py` (5 s):

```
(1) identity (1) and the item-1 decomposition: 300 random instances ok
(2) probe lemma, ell <= 5, k <= 6: 600 nonzero combinations, all of rank 2*ell
(3) Step 1 for rho = 2 (dim Y = 6): 3397 pairs (F,G) with FG in Lambda^4 X, max rank of p(T(x^y)) = 4 <= 4; 2103 pairs have rank p(G) >= 4
(4) rank formula of Step 3 on 2000 synthetic block forms ok
```

The theorem itself cannot be tested by enumeration (R >= 8 forces rank > 8 probes and strength
computations far beyond reach). Only the ingredients are tested.

### Verdict

Second AI audit: no gap found. A later pass should compare the definitions of Q_res, U_rad and sigma_mod
with proofs/R006_SHARP_FORCING.md, and check how R007 quotes R029.


## Pass 2, 2026-12-18 (second AI audit, run 268; new angle)

- Audited file revision: git blob ae6b6a8cfc (unchanged since pass 1 except for
  the auditor revision of 2026-11-30; `git log -1 -- proofs/PROBE_GADGET.md`
  reports aa6c812, the shallow boundary). Repository HEAD 8676760.
- Scope: whole file reread line by line (173 lines). New in this pass:
  (a) item 2 rederived from scratch before rereading its proof; (b) Steps 3
  and 4 executed as an algorithm on random NON-minimal lifts; (c) Step 1
  tested at rank 4 to 12 with dim Y = 10; (d) the three places that quote
  R029 compared with the statement (the interface check asked for by
  pass 1): R006_SHARP_FORCING.md Sections 3, 4, 7; R007_LINEAR_HARDNESS.md
  Section 4; GRAPH_STRENGTH_MOD_IDEAL.md conditional reduction;
  HARDNESS_ROUTE_NOTES.md Context.
- Not checked: the reverse direction of R006_SHARP_FORCING.md itself (row
  22a), Theorem 3 of R007 (row 22). The theorem as a whole is still beyond
  enumeration (R >= 8 needs probes of rank >= 10 and exact strength values).

### (a) Rederivation of item 2

Observation that organises the proof: minimality of H' is used ONLY to
bound rank T <= 2t' + 2s + 2r, and the hypothesis on the probe span is used
ONLY in Step 2. For an arbitrary lift H' of Qhat, with T = H' + H_0,
S = supp T, Z = U_rad + S:

    Z cap M = 0  ==>  rank H' = rank W_0 + 2 r_0 + 2 s  and
                      Q_res + sum_l a_l rho(d_l) has a lift of rank <= rank W_0 .

Checked by hand, step by step:

| Step | Check | Finding |
|---|---|---|
| mu(T) = Q_res | (1) holds as an identity in the squarefree algebra (cross terms A_{2j}B_{2j}, A_{2j-1}B_{2j-1}; no sign); mu(H_0) = Qhat + Q_res. | OK |
| Step 1 | iota_y iota_x of a product by Leibniz twice (A1 of BASIC_IDENTITIES.md holds for every functional, not only coordinate ones); T(x^y) is the term L of R001, hence T(x^y) = iota_y iota_x Q_res + E, rank E <= 4 (rho/2) = 2 rho. A contraction of an element of Lambda^4 X by ANY functional of V stays in Lambda X, so p kills it. Monomial functionals x_i ^ x_j are a basis of E^*, so S has a basis among the T(x^y). | OK |
| Step 2 | p(a) = 0, p(m) = sum c_i B_i, p injective on M because the B_i are independent. 2 rho^2 <= 8 (t'+s+r)^2 <= R < rank of every nonzero probe combination. | OK |
| Step 3 | Columns of c independent (the A_i, i > 2s, span U_rad), so the m'_l are independent elements of <m_i : i > 2s>. Modulo Z the 2s + r_0 vectors m_1..m_2s, m'_l are independent (Step 2), the a_l are independent modulo Z'. So H' is W_0 on Z' plus s + r_0 hyperbolic pairs on a complement of Z'. | OK |
| Step 4 | rho is a coordinate projection of E; Lambda^2 rho does not increase rank; mu commutes with it; rho(a_l) = a_l. | OK |
| Item 3 | "<=" is item 1. "=>" uses item 2 at t' <= t. When t < s + r_0 both sides are false. | OK |
| Probe lemma, Consequence | leading-index argument; 2 l > 8(t+s+r)^2 so R = 8(t+s+r)^2 is admissible ("rank greater than R"). | OK |

### (d) Interfaces

| Place | What is quoted | Finding |
|---|---|---|
| R006_SHARP_FORCING.md Section 3 | Q_res, U_rad identical; sigma_U(Q) = min{a : Q + sum_{j<=a} F_j G_j in U Lambda^2 X} equals sigma_mod (strength of an element of Lambda^4 X is the same over X and over V); R006 assumes the unpaired A_i independent (r_0 = r) and t >= s + r; rank = rank of the contraction map in both files. | OK, same statement, different thresholds |
| R006 Section 4 | the forward decomposition is item 1 with the pairing (A_{2j-1}+B_{2j})(A_{2j}+B_{2j-1}), the same products as m_{2j} m_{2j-1}. | OK |
| R007 Section 4, last sentence ("R029 instead gives t <= 86m, n = O(m^2)") | radical-only case, s = 0, r = r_0 = k (a basis of U). With probes built for R >= 8(t_+ + k)^2, t_+ = t + 1: item 1 gives sigma(Qhat) <= k + sigma_mod <= t_+ (given R007's dichotomy sigma_mod in {s, s+1} of its Theorem 3, not rechecked here), so item 2 applies and gives sigma(Qhat) = k + sigma_mod EXACTLY. So with R029 the exact gap t versus t + 1 needs no monotonicity argument and no separate treatment of the budget t - 1. dim Y = 2l + k - 1 with l = 4(t_+ + k)^2 + 1: O(m^2). | OK |
| GRAPH_STRENGTH_MOD_IDEAL.md | item 3 with s = 0, r = r_0 = number of edges, t = r + 1. | OK (already noted on 2026-12-04) |
| HARDNESS_ROUTE_NOTES.md Context | item 3 verbatim. | OK |
| Remark 1 (R028 as a special case) | k = 2s, A_i = 0: Q_res = Q_X, U_rad = 0, sigma_mod = sigma(Q_X); item 2 needs R >= 8(t' + s)^2 <= 8(t_X + 2s)^2. This is never larger than the threshold 32(t_X + s)^2 of ADDITIVITY_HIGH_RANK.md, so the unconditional part of R028 follows from R029. | OK |

### Tests

`python3 audits/scripts/audit_probe_gadget_additivity_pass2.py` (seeded, 5 s):

```
(1) Step 1 of R029 / Lemma K of R028, dim X = 4, dim Y = 10:
   rho =  2, mu(T) = 0   :   37 tensors, max rank p(T(x^y)) =  2 <=  4, max rank T(x^y) =  2 <= 4r =  4
   rho =  4, mu(T) in L4X:   36 tensors, max rank p(T(x^y)) =  8 <=  8
   rho =  4, mu(T) = 0   :  104 tensors, max rank p(T(x^y)) =  8 <=  8, max rank T(x^y) =  8 <= 4r =  8
   rho =  6, mu(T) in L4X:   63 tensors, max rank p(T(x^y)) =  8 <= 12
   rho =  6, mu(T) = 0   :   36 tensors, max rank p(T(x^y)) = 10 <= 12, max rank T(x^y) = 10 <= 4r = 12
   rho =  8, mu(T) in L4X:   53 tensors, max rank p(T(x^y)) = 10 <= 16
   rho =  8, mu(T) = 0   :   34 tensors, max rank p(T(x^y)) = 10 <= 16, max rank T(x^y) = 14 <= 4r = 16
   rho = 10, mu(T) in L4X:   20 tensors, max rank p(T(x^y)) = 10 <= 20
   rho = 12, mu(T) in L4X:   17 tensors, max rank p(T(x^y)) = 10 <= 24
(2) Steps 3, 4 of R029 on random non-minimal lifts, dim X = 5, dim Y = 5, s = 1, r = 2:
   1500 lifts with Z cap M = 0: rank H' = rank W_0 + 2 r_0 + 2 s and the Step 4 identity hold (r_0 histogram {0: 2, 1: 627, 2: 871})
   negative control, Z cap M != 0: 417 lifts, rank formula fails in 241
(3) same with s = 0, r = 3 (radical-only case used by R007 and GRAPH_STRENGTH_MOD_IDEAL):
   1000 lifts with Z cap M = 0: rank H' = rank W_0 + 2 r_0 + 2 s and the Step 4 identity hold (r_0 histogram {1: 1, 2: 387, 3: 612})
   negative control, Z cap M != 0: 251 lifts, rank formula fails in 142
(4) R028 (A_i = 0, r = 0, s = 2): rank H' = rank H_1 + 2s when supp(H_1) cap B = 0:
   1000 lifts with Z cap M = 0: rank H' = rank W_0 + 2 r_0 + 2 s and the Step 4 identity hold (r_0 histogram {0: 1000})
   negative control, Z cap M != 0: 253 lifts, rank formula fails in 253
```

Reading. (1): the bound 2 rho of Step 1 is attained at rho = 4 (8 = 8) and
nearly at rho = 6 (10 of 12, with dim Y = 10 the p-rank cannot exceed 10),
so the constant is not slack in small rank. (2), (3): the lifts are sums of
random wedges over X, kernel elements over V of three types and H_0; they
are not minimal. The hypothesis "Z cap M = 0" is tested directly; the
unpaired A_i are dependent or zero in about 40 percent of the cases
(r_0 < r). Controls: when an element of M is planted in supp T, the rank
formula fails in more than half of the cases, so Step 2 is really needed.
(4) is the same for R028.

### Verdict

Second AI audit: no gap found (second pass). No finding; the proof file was
not modified.

### For a later pass

Nothing specific for the proof. The theorem is used with large parameters
only; a human reader should spend the time on Step 3 (ten lines) and on
Theorem 3 of R007, not here.
