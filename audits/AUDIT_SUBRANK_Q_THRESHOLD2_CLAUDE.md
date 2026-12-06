# Second AI audit of proofs/SUBRANK_Q_THRESHOLD2_CLAUDE.md (queue items 43, 44; R237, R238)

## Pass 1: 2026-12-06 (recurring audit session, run 56, checklist item 26c-20a)

Audited file: blob 54477ad68d before the auditor revision (last commit touching it: 3cb5652 = HEAD, round 1089).
Scope: the whole file (103 lines, rounds 1086 to 1089), read line by line. NOT checked: the literature caveat
(Christandl-Gesmundo-Zuiddam, arXiv 2503.17273: no network), the 4000-restriction table of round 1086 (not rerun;
r1086_c991.py not read), the registry statement C991 beyond its use here.

### Findings

- Section 1. Det((A,B,C).T) = det(A)^2 det(B)^2 det(C)^2 Det(T) in format 2 x 2 x 2, one square class: OK.
  Conjecture C43 is superseded by R238.
- Lemma 1 (witness identity). Rederived: M_x = [u, 0], adj(M_x) M_y has trace u_1 m_22 - u_2 m_12 = P;
  f = s^2 det M_x + s t tr(adj(M_x) M_y) + t^2 det M_y; discriminant P^2. OK. Converse: OK, MINOR simplification
  (restriction equal to <2> is already of the required form), and the forward direction needs no assumption on the
  characteristic. Tested: Det = P^2 asserted on every witness of the random test below.
- Lemma 2. P = <b_1 ^ b_2, p ^ q>; annihilator of Lambda^2(v^perp) is v ^ F^{n_b}; p ^ q in it iff v, p, q dependent
  (v != 0). OK. Tested: for independent v, p, q some pair from the basis v_i e_j - v_j e_i of v^perp has P != 0
  (asserted in the random test, never failed).
- Theorem of Section 2 (span criterion, R237 (ii)): **ERROR as stated**. Counterexample e_1 (x) I_3 (1 x 3 x 3) and
  its 2 x 3 x 3 paddings: span dimension 3, invertible slice, a-flattening rank 1, Q = 1. The failing step is the
  choice of p in U = T(x)F^{n_c} and q in W = T(F^{n_a})c_2 independent together with v: needs dim U, dim W >= 2
  in addition to dim(U + W) >= 3. The clause "or any T with an invertible slice and n_b >= 3" of the Corollary is
  false by the same example. Repaired by adding the hypothesis "a- and c-flattening ranks >= 2" (necessary anyway),
  with a complete proof of the missing step: Auditor revision item 1 of the proof file.
  The failures of the original statement are exactly the tensors with span dimension >= 3 and a- or c-flattening
  rank 1.
- Corollary, field extensions of degree >= 3: OK (U = xK, W = Kc = K).
- Theorem of Section 3 (R238): statement **not affected**; proof had a GAP inherited from R237 (the cases r >= 3
  and r = 2 conclude from the span condition alone), **repaired**: under conciseness with n_a, n_c >= 2 the corrected
  criterion applies. Other steps checked: r_i <= 1 gives Q <= 1; (2,2,2) is C991; rank-<= 1 matrix spaces have a
  common column space or a common row space (true over every field); case r = 2 with Step (b) of Section 4
  (specialise x = x_0 in identically vanishing minors): OK. F infinite is used for F-points of nonempty open sets and
  for "generic rank over F = over the closure".
- Section 4, steps (a), (b): OK (given item 1). Threshold-3 lemma Q_F(Mult_K) <= n - 1: statement OK; proof OK for
  separable K / F; MINOR: a characteristic-free argument (rational zero of a linear factor) is given in the revision.
  Q_Q = 2 < 3 = Q_C for cubic fields: OK.

### Tests

    python3 audits/scripts/audit_r1087_r1088_subrank2.py cex
      e_1 (x) I_3, 1 x 3 x 3: flattening ranks (1, 3, 3), span dim 3, nonzero Det in 2000 restrictions: 0, witness: none
      slices I_3, 0 (2 x 3 x 3): (1, 3, 3), span dim 3, nonzero Det: 0, witness: none
      slices I_3, I_3 (2 x 3 x 3): (1, 3, 3), span dim 3, nonzero Det: 0, witness: none
      sum_i e_i (x) e_i (x) e_1 (3 x 3 x 2): (3, 3, 1), span dim 3, nonzero Det: 0
    python3 audits/scripts/audit_r1087_r1088_subrank2.py random 40      (0.7 s; 360 random integer tensors, 9 formats)
      R238 prediction from the flattening ranks against: an explicit witness with Det = P^2 != 0 built as in the
      proof (side >= 3: 221 tensors, witness found for all); Det = 0 on all restrictions (some r_i <= 1: 113);
      one square class (core (2,2,2): 26 square, 12 nonsquare with no square Det in 300 restrictions, 6 with Det = 0).
      all assertions passed
    python3 audits/scripts/audit_r1087_r1088_subrank2.py norm
      Q(cbrt 2), x^3 - 3x + 1: no nonzero integer zero of the norm form in [-12, 12]^3; Q(sqrt 2) x Q: 636 zeros (control)
    python3 experiments/s29/r1087_witness.py ; python3 experiments/s29/r1088_concise.py   (author's scripts, reproduce:
      all witnesses Det = P^2; 2580 concise 0/1 tensors of format 2 x 3 x 2, span dimension 3, none without witness)

Why the author's check did not see the error: r1088_concise.py enumerates concise tensors only, where the two
statements coincide.

### Verdict

R237 (ii) and the second clause of its Corollary: ERROR as stated (counterexample above); corrected statement with
proof appended to the proof file. R238: second AI audit: gap repaired (statement unchanged). Lemma 1, Lemma 2,
threshold-3 lemma: second AI audit: no gap found. A later pass should look at: the overlap with the cited literature
(CGZ Theorem 1.10; arXiv 2503.17273) once the texts can be read; finite fields and characteristic 2 are outside the
statement.
