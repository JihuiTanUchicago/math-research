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

## Pass 2 of Sections 1 to 4 (R237, R238, threshold-3 lemma): 2026-12-20 (recurring audit session, run 315, checklist item 26c-20a)

Audited file: blob 1e5865825e (lines 1 to 152: Sections 1 to 4 and the auditor revision of run 56; unchanged since
that revision). Scope: these lines read again line by line; Lemma 1, Lemma 2, the corrected criterion (ii)' and the
proof of R238 rederived by hand. Different angle from pass 1: a finite-field probe in which the truth "Q_F(T) >= 2"
is decided from the definition (no use of Lemma 1 / Lemma 2). NOT checked: the literature caveat (CGZ Theorem 1.10,
arXiv 2503.17273: one fetch attempted, refused); the round-1086 table (not rerun); Sections 5 to 8 (row 26c-20c).

### Findings

- Lemma 1: OK. det[s u + t m_1, t m_2] = t (s det[u, m_2] + t det[m_1, m_2]), P = det[u, m_2], discriminant P^2.
- Lemma 2: OK. Lambda^2(v^perp) has codimension n_b - 1 = dim(v ^ F^{n_b}) and pairs to zero with v ^ w;
  p ^ q in v ^ F^{n_b} iff p, q, v dependent (if p ^ q = v ^ w != 0 the two planes coincide).
- Corrected criterion (ii)' (auditor revision item 1): OK. The elementary fact (v in U cap W, dim U, dim W >= 2,
  dim(U + W) >= 3 give p in U, q in W independent of v) rederived; all genericity conditions are nonempty open
  conditions on one affine space, so they hold together.
- R238: OK with the repair of run 56. Necessity in format (2,2,2) and sufficiency when a side is >= 3 agree with
  the exhaustive data below.
- Threshold-3 lemma with the characteristic-free argument of revision item 4: OK.
- Observation (data, not a statement of the file). In every finite field and format tested, INCLUDING F_2, the
  R238 criterion holds exactly: flattening ranks all >= 2 and one >= 3 gave Q >= 2 without exception, some rank
  <= 1 gave Q <= 1, and in format 2 x 2 x 2 over F_3, F_5, F_7 one has Q = 2 iff the hyperdeterminant is a nonzero
  square. So the hypothesis "F infinite" of R237 / R238 was not seen to be necessary for the part "some r_i >= 3";
  the file has no proof for finite fields (the density argument does not apply), and none is claimed here.

### Tests

    gcc -O2 -o audit_r238_finite_pass2 audits/scripts/audit_r238_finite_pass2.c ; ./audit_r238_finite_pass2 p na nb nc N
    (columns: tensors with some flattening rank <= 1 [Q>=2 / Q<=1]; all >= 2 and some >= 3 [Q>=2 / Q<=1]; ranks (2,2,2) [Q>=2 / Q<=1])
      F_3 2x2x2 all 6561:        0 / 705;   0 / 0;        3456 / 2400; Det = 0: 0 / 1536, square: 3456 / 0, nonsquare: 0 / 864
      F_5 2x2x2 all 390625:      0 / 9505;  0 / 0;        216000 / 165120; Det = 0: 0 / 69120, square: 216000 / 0, nonsquare: 0 / 96000
      F_7 2x2x2 random 300000:   0 / 2701;  0 / 0;        164332 / 132967; Det = 0: 0 / 40362, square: 164332 / 0, nonsquare: 0 / 92605
      F_2 2x3x2 all 4096:        0 / 358;   2520 / 0;     756 / 462
      F_2 2x3x3 all 262144:      0 / 2122;  251496 / 0;   5292 / 3234      (same counts for 3x3x2)
      F_2 2x4x2 all 65536:       0 / 1486;  57960 / 0;    3780 / 2310
      F_2 3x3x3 random 2000000:  0 / 156;   1998932 / 0;  564 / 348
      F_3 2x3x2 all 531441:      0 / 6033;  449280 / 0;   44928 / 31200    (same counts for 3x2x2 and 2x2x3)
      F_3 2x3x3 random 200000:   0 / 37;    199450 / 0;   293 / 220
      F_3 3x3x2 random 200000:   0 / 50;    199431 / 0;   295 / 224
      F_3 3x3x3 random 60000:    0 / 0;     60000 / 0;    0 / 0
      F_5 2x3x2 random 200000:   0 / 164;   190238 / 0;   5517 / 4081
    No deviation line printed in any run. (In formats larger than 2 x 2 x 2 the (2,2,2)-core class is only counted,
    not compared with the hyperdeterminant of the core.)

### Verdict

Sections 1 to 4 with the auditor revision of run 56: second AI audit: no gap found (pass 2). Not PROVEN (no
independent human review). A later pass should look at: the literature overlap, still unread; a proof (or a
counterexample in a larger format) of the criterion over finite fields is research, not audit.

## Pass 2 of Sections 5 to 8 (R239, R240, C1090 data): 2026-12-20 (recurring audit session, run 316, checklist item 26c-20c)

Audited file: blob 1e5865825e (lines 154 to 285: Sections 5 to 8 and the auditor revision of run 57; unchanged
since). Scope: these lines read again line by line; criterion, R239 (i), (ii), (iii), unit lemma,
restriction-to-a-factor lemma and R240 rederived by hand; experiments/s30/r1093_f4cube.py read in full (not read in
pass 1), not rerun. Different angle from pass 1: ground fields F_3 and F_5 (pass 1 was F_2 only), with a new
program for any prime p. Literature: Chen-Ye Section 3 read through a fetch agent (machine report with quotations;
the auditor did not see the text itself). NOT checked: r1090_fieldsub.py; the Lagrange witness over Q(2^(1/n)).

### Findings

- Criterion, R239 (i), (ii), (iii), unit lemma, restriction lemma, R240: OK (same derivations as pass 1; nothing
  new found). In (ii) the count deg L_i L_j = 2r - 2 <= n - 1 and |F| >= r are the only hypotheses used.
- Section 8, script r1093_f4cube.py: OK as a method. The maps (unit scalings of all x and of all y, permutations
  of equal factors, Frobenius on single factors) send witnesses to witnesses; after the sets containing the
  representative p are searched (candidates = the current pool, which still contains every pair outside the
  removed orbits), removing the orbit of p is sound. The size-4 answer for F_4^3 is reproduced a third time below
  (1080 candidate pairs, as in pass 1).
- Section 6, literature: confirmed as far as a machine report allows. Chen-Ye Proposition 3.1 with d = 3 gives,
  through its proof, Q >= floor((l-1)/2) + 1 = ceil(l/2): the lower bound R239 (ii) is theirs. No upper bound on
  the subrank and nothing on products of fields in that paper (per the report). Note 1 of the new auditor
  revision. MINOR (information only).
- Section 6: the F_32 witness (1,1), (2,2), (29,29) is the first witness found by the new program as well.

### Tests

    gcc -O2 -o fp audits/scripts/audit_r1090_r1093_fp_pass2.c ; ./fp p R all|nonunit k1,k2,.. [time limit]
    (first pair normalised to idempotents by global unit scaling, other entries monic, pairs increasing; "all" =
    every pair with nonzero product, "nonunit" = pairs of non-units, used only for R > (n+1)/2)
    p = 2: F_4^3 size 4 nonunit: NO (exhaustive), 1080 pairs, 4.8 s.  F_32 size 3: YES.  F_2 x F_4 x F_4 size 3: YES.
    p = 3, mode all (largest size with a witness / next size refuted exhaustively):
      F_9: 1 / 2;  F_27: 2 / 3;  F_81: 2 / 3;  F_3 x F_9: 2 / 3;  F_9 x F_9: 2 / 3;
      F_3 x F_3 x F_9: 3 / 4;  F_3 x F_27: 3 / 4.
      Unit lemma: among the normalised witnesses of size > (n+1)/2 (2307 for F_3 x F_3 x F_9, 1026 for F_3 x F_27)
      none contains a unit; for size <= (n+1)/2 witnesses with units exist (e.g. 4836 of 4868 for F_9 x F_9).
    p = 3, mode nonunit: F_9 x F_27 size 4: NO (185 pairs);  F_3 x F_9 x F_9 size 3: YES, size 4: NO
      (3009 pairs, 949161 nodes, 67 s)  [new, m = 3];
      F_3^3 x F_9 size 5 and F_9^3 size 4: TIMEOUT at 300 s, no witness seen (no information).
    p = 5, mode nonunit: F_25 x F_25 size 2: YES, size 3: NO;  F_5 x F_5 x F_25 size 4: NO (3430 pairs).
  All values equal sum of ceil(n_i / 2); R240 and the norm-form values (K x F x F, cubic x F) hold over F_3, F_5.
  The program checks associativity, commutativity and the identity of each algebra before searching.

### Verdict

Sections 5 to 8: second AI audit: no gap found (pass 2). Not PROVEN (no independent human review). A short
"Auditor revision" (two notes) appended to the proof file. Nothing appended to the shared files.
A later pass should look at: F_9^3 over F_3 (size 4) with an orbit-pruned search; C1090 for m >= 3 is research.
