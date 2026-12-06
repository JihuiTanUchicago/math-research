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

## Pass 2: 2026-12-06 (recurring audit session, run 57, checklist item 26c-20c)

Audited file: blob c365336d72 before the auditor revision (last commit touching it: 7945ab9 = HEAD, round 1092).
Scope: Sections 5, 6, 7 (lines 154 to 236, rounds 1090 to 1092: restriction criterion for algebra tensors, R239,
unit lemma, restriction-to-a-factor lemma, R240), read line by line; the scripts experiments/s30/r1091_etale.py and
r1091_refute.py read in full (not r1090_fieldsub.py; its output file only). NOT checked: the literature paragraph
(Chen-Ye, Derksen-Makam-Zuiddam: no network); the Lagrange witness over Q(2^(1/n)) was not rerun (the proof of
R239 (ii) is complete by hand).

### Findings

- Criterion (Section 5). Restriction of Mult_A to <r> = (x_i), (y_j), (phi_k) with phi_k(x_i y_j) = delta_ijk;
  the phi_k are independent (phi_k(x_l y_l) = delta_kl), so codim W = r; converse by extending U to W: OK.
  Independence of the y_j: OK (and of the x_i by symmetry; needed later for a unit y_j: noted, MINOR).
- R239 (i). x_i != 0 is a unit; y_j in x_i^{-1} W for j != i; r - 1 <= n - r; floor((n+1)/2) = ceil(n/2): OK.
- R239 (ii). deg L_i L_j = 2r - 2 <= n - 1 for r = ceil(n/2) (n even: n - 2; n odd: n - 1), so no reduction modulo
  the minimal polynomial; for i != j every factor (theta - a_k) divides L_i L_j; evaluation at the a_k is defined on
  P_{n-1}, kills U, and L_i^2(a_k) = delta_ik L_i(a_i)^2: OK. r = 1 (n <= 2): L_1 = 1, fine.
- R239 (iii). Rederived: no unit among x_i, y_j when dim W = 1 (two independent y_j in a line); nonzero non-units
  of K_1 x K_2 live on one factor; two pairs on K_1 put w in K_1 and two diagonal products in K_1 / F w of
  dimension 1: OK. It is now the case n_1 = n_2 = 2 of R240.
- Test list of Section 5: upper bounds for Q(sqrt 2) x Q x Q and cubic x Q use the norm-form lemma for an algebra
  that is not a field. MINOR: the algebra version (same proof, plus unique factorisation) is written out in the
  auditor revision of the proof file.
- Section 6, scripts. rank(): the idiom v = min(v, v ^ b) over an insertion-ordered basis is a correct reduction
  (each basis vector lacks the top bits of the earlier ones). ok(): rank(off + dia) = rank(off) + r is the criterion.
  r1091_etale.py: first pair canonical under (x, y) -> (ux, vy), remaining pairs in increasing index order with the
  unit pruning applied only when the new size exceeds (n + 1)/2: exhaustive. r1091_refute.py: non-unit pairs only
  when R > (n + 1)/2: exhaustive by the unit lemma. All exact values reproduced by an independent program (below).
- Unit lemma (Section 7), any commutative algebra: OK. Restriction-to-a-factor lemma: off-diagonal products of
  I_t lie in W cap K_t, diagonal ones are independent modulo W; this is the criterion inside K_t: OK.
- R240. floor((n_1 + n_2 + 1)/2) <= ceil(n_1/2) + ceil(n_2/2) in the four parity cases: OK. A nonzero non-unit
  of K_1 x K_2 has exactly one zero component: OK. Equality by superadditivity of subrank under direct sum: OK.
  MINOR: finite degrees are implicit.
- "Where the general case is blocked": a remark, no claim.

### Tests

    gcc -O2 -o /tmp/audit_etale audits/scripts/audit_r1090_r1092_etale.c
    /tmp/audit_etale naive K      for K = 2 | 3 | 4 | 5 | 2,2 | 1,2 | 1,1,2 | 2,3 | 1,2,2     (each under 10 s)
      largest size with a witness: 1, 2, 2, 3, 2, 2, 3, 3, 3; number of witnesses of size > (n+1)/2 containing a
      unit: 0 in every case (1,1,2: 243 witnesses of size 3, none with a unit).  F_32: 4805 witnesses of size 3.
    /tmp/audit_etale nonunit 5 3,3 ; nonunit 4 2,4 ; nonunit 4 1,2,2         -> NO (exhaustive), 98 / 234 / 400 pairs
    /tmp/audit_etale canon 4 2,2,2      -> NO (exhaustive), 1080 pairs, 28 s      [new: F_4^3 has Q = 3 over F_2]
    /tmp/audit_etale canon 5 2,5        -> NO (exhaustive), 970 pairs
    /tmp/audit_etale canon 3 1,1,2 ; canon 3 1,2,2 -> YES (control: the canon mode finds existing witnesses)
    /tmp/audit_etale nonunit 4 2,2,2    -> no answer in 100 s (plain order; use canon)
    /tmp/audit_etale canon 5 1,1,2,2    -> no answer in 250 s (not settled)
  F_64, witness (1,1), (2,2), (16,16) with theta^6 = theta + 1 checked by hand: diagonal 1, theta^2,
  theta^3 + theta^2; off-diagonal span {theta, theta^4, theta^5}.

### Verdict

Sections 5 to 7 (R239, R240, C1090 data): second AI audit: no gap found; three MINOR notes and the datum
Q_{F_2}(Mult_{F_4^3}) = 3 appended to the proof file as "Auditor revision". Nothing appended to the shared files.
A later pass should look at: Chen-Ye Proposition 3.1 against R239 once the text can be read; any proof of C1090 for
m >= 3; the claim Q_C(Mult_K) = n uses separability (true for number fields).

### Addendum to pass 2 (same run): Section 8, round 1093 (commit cf78286, pushed while this pass ran)

Section 8 reports Q_{F_2}(Mult_{F_4^3}) = 3 from an orbit-pruned search. Scope: the paragraph only; the script of
round 1093 was NOT read or rerun. The pruning rule as described is sound: unit scalings of all x_i and of all y_j,
permutations of equal factors and Frobenius on a factor (algebra automorphisms over F_2) map witnesses to
witnesses, so once an orbit representative p has been tried as a member of a witness, no witness meets the orbit
of p. The value agrees with the independent computation of this pass ('canon 4 2,2,2' above), made before
Section 8 was seen. The decision part (F137, item 44 closed) contains no proof. Not audited further.
