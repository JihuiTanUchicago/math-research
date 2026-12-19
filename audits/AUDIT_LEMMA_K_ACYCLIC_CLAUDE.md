# Audit of proofs/LEMMA_K_ACYCLIC_CLAUDE.md

## Pass 1, 2026-12-05 (run 37, checklist item 26c-6a)

Audited blob: e7a3803fae (last commit touching the file: f8064d8; repository HEAD 37047e9). Scope: the whole file
(117 lines). The file is a research log of a closed attempt (item 18, F118, F119): it contains one target statement
(not claimed), one classical fact, three consequences, and data of rounds 919 to 924. Interfaces read in
THEOREM_REGISTRY.md: R150, R151 (both rederived below), R209, R218; Lemma F (R172) is a black box, PENDING AUDIT.

### Findings

- Setting. "Linearity already excludes parallel edges": two cells with the same (b, c)-values agree in two
  coordinates. OK. Remark (not in the file): value degree <= 2 bounds the degrees of F(Z) by 2, so an acyclic F(Z)
  is a disjoint union of paths.
- Target statement and closure of the class under group deletion: a sub-support of a tight support is tight (same
  labels), sub-forests are forests, degrees do not increase. OK. The induction is that of R209 restricted to the
  class. OK (conditional on Lemma F; the statement itself is a target, nothing is claimed).
- Basic fact (rank = term rank for a forest pattern, any field, any nonzero entries). Rederived: rank <= term rank
  always; a maximum matching of size k selects a k x k submatrix whose pattern is a forest containing a perfect
  matching, which is unique, so the Leibniz expansion has exactly one nonzero term. OK. Test T1.
- Consequence (a). Contracting the first factor of (A (x) B (x) C) T = <r> with lambda gives
  B S(lambda^T A) C^T = diag(lambda). OK; the bound #supp(lambda) <= nu(F(Z)[supp Phi]) follows. (c) OK.
  (b) is unfinished text ("to be worked out"), not a claim.
- R150, R151 (interface, rederived): the solutions A' for fixed (B, C) are the rows of A plus elements of S^perp;
  a zero column q exists iff column q of A is zero or some kappa in S^perp has kappa_q != 0. In codimension one
  with independent M_p, every off-diagonal pattern m_jk lies in ker A = <kappa>, so M_p = D_p + kappa_p L. OK.
- Round 921, "for p, q in supp kappa, M_p - M_q = D_p - D_q is diagonal". MINOR: true as written only when
  kappa_p = kappa_q (always over F_2, the field of the data); in general the diagonal matrix is
  M_p / kappa_p - M_q / kappa_q. The paragraph is an abandoned attempt; nothing depends on it.
- Round 922, "zero column q possible iff every E_ii lies in span{M'_p : p != q}". OK (definition of a restriction
  with fixed B, C). "B e_v enters only through the cell (p, v, u)" for a value v of degree one. OK.
- Rounds 919 to 924, data (r919 to r924 scripts): NOT reproduced. The scripts need pysat (Glucose), which is not
  available in the audit sandbox, and the conclusions drawn from them are negative or explicitly "not proved"
  (F118, F119). The statement in round 920 that the UNSAT check of Q = d is redundant relies on Lemma F.

### Tests

T1. `python3 audits/scripts/audit_lemma_k_acyclic_gadget.py forest`
    Output: `forest: rank = term rank on 9000 random forest patterns over F_2, F_3, F_5`.

### Verdict

second AI audit: no gap found (one MINOR wording point in an abandoned attempt; the file claims no theorem beyond
the classical forest fact and its consequences (a), (c)). Data of rounds 919 to 924 not reproduced.
A later pass should look at: nothing specific unless item 18 is reopened.

## Pass 2, 2026-12-19 (run 298, checklist item 26c-6a)

Audited blob: d87602e9ed (file last modified by the auditor commit of run 37; no research commit since; HEAD 76a4a93).
Scope: the whole file reread (131 lines). Angle: the statements were rederived, and the target statement (Lemma
K_acyc, equivalently Q = nu_ind on the class given Lemma F) was tested at d = 4 over more fields, on the only
supports of the class where it is not a consequence of Lemma F at that size. Data of rounds 919 to 924 again NOT
reproduced (no SAT solver).

### Findings

- Basic fact, consequences (a), (c): rederived, OK. Note: the inequality of (a) in the weaker form "rank <= term
  rank" needs no forest hypothesis, so it holds in each of the three directions of the tensor; used in test T7 of
  audits/AUDIT_LEMMA_K_GADGET_CLAUDE.md (pass 2).
- Target statement at d = 4. By the census of pass 1 (gadget audit, T3) an acyclic tight degree-two support with
  d = 4 has nu_ind >= 2, and Q = nu_ind needs an argument beyond Lemma F only for the 212 supports with nu_ind = 2.
  Of these, 36 + 32 were settled in pass 1 (slice cover; R143, not audited). For the other 144: Q < 3 over F_2, F_3,
  F_4, F_5, F_7 by complete search (new method, tests T5, T6 of the gadget audit, pass 2); over every field for 48
  of them (hand argument in proofs/LEMMA_K_GADGET_CLAUDE.md, Auditor note of run 298); OPEN over other fields for
  96. So the target statement has no counterexample at d = 4 over these five fields, conditional on Lemma F (black
  box) for the supports with nu_ind = 3 and on R143 for 32 supports.
- MINOR of pass 1 (round 921, kappa_p = kappa_q) stands. No new finding. Proof file not changed in this pass.

### Verdict

second AI audit: no gap found (pass 2). A later pass should look at: nothing specific unless item 18 is reopened;
the 96 supports left open over general fields are recorded in the gadget audit.
