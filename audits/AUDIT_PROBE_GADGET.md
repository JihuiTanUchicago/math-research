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
