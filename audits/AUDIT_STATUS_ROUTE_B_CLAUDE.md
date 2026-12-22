# Audit of proofs/STATUS_ROUTE_B_CLAUDE.md (second AI audit; proof content only)

The file is a running status log of route B (Lemma F + Lemma K) for NP-hardness of order-3 subrank: 4080 lines at
the time of the first pass, mostly round reports of computer searches. Only the mathematical statements with a
written proof (R175 onward) and the hand computations are audited; timings, CEGAR statistics and engineering
notes are not.

## Pass 1, 2026-12-12 (run 185): header and rounds 770 to 779 (lines 1 to 194)

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md, last research commit 12764f4, lines 1 to 194 (title to the end of
round 779): the header summary (proved / remaining gap / route A), round 774 (explicit point of the dump-0
circuit system and the radius-1 obstruction), R175 (round 775), R176 (round 776), R177 (round 777), F098, R178
(round 779). Interfaces read: registry rows R150, R175 to R178; the normal form F096 was rederived.
Not checked: every CEGAR run, timing and Groebner verdict (sympy is not installed here); the numeric searches of
round 773; the implementations r775_rule.py, r776_rule.py, r778_rule.py (code, including the 'core' soundness
claim of round 778); the counts of the header (12152 + 357 checks, 864 of 868, 266930 supports); Lemma F and
the 'failed approaches' list; the pequalnp recheck line.

### Findings

- Header. Normal form (F096), rederived: for a restriction (A, B, C) to <r> with d = r + 1 groups, a group q
  whose complement R has A_R invertible, and a_q = sum_{p in R} N_p a_p, one gets
  sum_{p in R} a_p (x) (M_p + N_p M_q) = <r>, so D_p = M_p + N_p M_q = sum_i (A_R^{-1})[p, i] E_ii: diagonal and
  linearly independent; K = {p : N_p != 0}; for p outside K, M_p = D_p is diagonal. Independence gives a system
  of distinct representatives p -> k_p with D_p[k_p, k_p] != 0 (the 'SDR index'). OK.
  'Codimension-one Lemma K is equivalent to: Q(Z) = d - 1 implies nu_ind(Z) >= d - 1' (given Lemma F): OK. If
  Q(Z - G) = d - 1 then Z - G is full and Lemma F gives nu(Z) >= nu(Z - G) = d - 1; conversely R147 gives a group
  G with a perfect induced matching of Z - G, so Q(Z - G) >= d - 1 (the converse does not use Lemma F).
  'Lemma K iff some optimal restriction has a zero A-column': OK.
  MINOR (M1, M2, bracketed notes): the header quotes R150 as 'for fixed B, C a zero A-column exists iff the
  group matrices are dependent' and lists dependence of the M_p for fixed (B, C) among the 'equivalent forms'
  of Lemma K. R150 has a second alternative (A already has a zero column), and dependence for a given (B, C)
  is sufficient, not equivalent. Instance: support {(0,0,0), (1,1,1), (2,0,1)} (tight), B = C = identity,
  a = (e_1, e_2, 0): Q = 2 < d = 3, group matrices E_11, E_22, E_12 independent, the third group deletable.
  Third occurrence of this misquotation (run 33, run 174).
  Reading note on 'At d = 4 ... Q <= 2 needs nothing': the reason is R135 (Q >= 2 iff nu_ind >= 2 on tight
  supports), not the sample of 266930 supports.
- Round 774. OK. The explicit rational point has exactly the prescribed zero pattern,
  M_1 + 7 M_0 = diag(5, 0, 25), M_2 - 3 M_0 = diag(-3, 24, -15), M_3 = [[0,0,0],[-10,-40,0],[0,0,0]], and
  M_3[1][0] = (lambda - N_1) b_1[1] c_2[0] (T1, exact arithmetic, independent of sympy).
- R175 (round 775). OK. (a): in rows i outside {j, j'} the entries (i, j), (i, j') of D are off-diagonal and
  only the two qualifying terms contribute, so (c_y[j], c_y[j']) = -(w_z b_z[i] / (w_y b_y[i])) (c_z[j], c_z[j']);
  the factor is nonzero. (b): rank at most one, diagonal and nonzero at the SDR index gives s E_kk, so c_z is a
  multiple of e_k. MINOR (M3, bracketed note): with c_y = mu c_z the matrix is (mu b_beta + b_beta') c_z^T, not
  (b_beta + mu b_beta') c_z^T; harmless. Application to dump 0: the pattern in r773_dump_0.pkl is as quoted
  (b_1[2] = 0, supp c_0 = {2}, supp c_1 = supp c_2 = {0, 1}, b_0[2], b_3[2] nonzero), so c_1 = mu c_2 and
  M_3 = (b_2 + mu b_1) c_2^T cannot be a nonzero diagonal matrix. Exhaustive confirmation over F_3 (T3).
- R176 (round 776). OK. (a') is (a) with a column set J not containing i ('two classes with one term each' is
  needed: several terms of one class could cancel); parallelism is an equivalence relation on nonzero vectors;
  (b') and (c) are immediate. The implementation was not audited.
- R177 and F098 (round 777). OK. [c_0 c_3] invertible on {0, 1}: otherwise M_3 has rank one and R176 (b') forces
  supp c_0 = {0}. The rest of the derivation is subsumed by R178. The explicit point of the relaxation
  (D_1 = D_2 = diag(6, 6, 5), M_3 = diag(1, 1, 0), exact pattern) is confirmed (T2); so the 'full check'
  without the independence of the D_p decides a relaxation, as F098 says.
- R178 (round 779). OK, every step rederived: row 2 of D_1 and of D_2 on the columns {0, 1} (b_0[2] = b_3[2] = 0)
  gives c_1 = alpha c_0 + gamma_1 e_2 and c_2 = alpha c_3 + gamma_2 e_2 with alpha = -b_2[2] / b_1[2];
  M_0 = alpha M_3 + w e_2^T, M_1 = u c_0^T + gamma_1 b_1 e_2^T with u = alpha b_1 + b_2; columns 0, 1 of D_1 with
  M_3 diagonal (group 3 is outside the circuit) and c_0[0], c_0[1] nonzero give u = 0; then either the supports
  of b_1, b_2 differ (contradiction) or M_1 = gamma_1 b_1 e_2^T, M_2 = gamma_2 b_1 e_2^T and
  D_1 - (N_1 / N_2) D_2 = (gamma_1 - N_1 gamma_2 / N_2) b_1 e_2^T is diagonal with b_1[0] != 0, hence zero:
  D_1, D_2 dependent, against the normal form. Exhaustive confirmation over F_3 (T3): on the r777 pattern all
  512 points with D_1, D_2, M_3 diagonal have dependent D_1, D_2; on the r778 pattern there is no point.

### Tests

    python3 audits/scripts/audit_routeB_r770_779.py          (about 5 s)
    T1 round 774: pattern ok True ; N2 = -3 ; D1 = [[5, 0, 0], [0, 0, 0], [0, 0, 25]] ; D2 = [[-3, 0, 0], [0, 24, 0], [0, 0, -15]] ; M3 = [[0, 0, 0], [-10, -40, 0], [0, 0, 0]] ; M3[1][0] = (lam - N1) b1[1] c2[0]: True
    T2 round 777: pattern ok True ; D1 = [[6, 0, 0], [0, 6, 0], [0, 0, 5]] ; D2 = [[6, 0, 0], [0, 6, 0], [0, 0, 5]] ; M3 = [[1, 0, 0], [0, 1, 0], [0, 0, 0]] ; all diagonal: True ; D1 = (N1/N2) D2: True
    T3 F_3, dump 0 (R175): (points with D1, D2, M3 diagonal; with M3 != 0; with M3 != 0 and D1, D2 independent) = (0, 0, 0)
    T3 F_3, r777 pattern (R177, R178): same triple = (512, 512, 0)
    T3 F_3, r778 pattern (R178, infeasible outright): same triple = (0, 0, 0)

T3 enumerates all points over F_3 with exactly the zero pattern of the dump, N_1, N_2 nonzero and D_1, D_2 and
the non-circuit group matrix diagonal; it tests the three pattern arguments in one characteristic only.

### Verdict of pass 1

second AI audit: no gap found (header, round 774, R175, R176, R177, F098, R178). Three MINOR bracketed notes in the
proof file (two on the quotation of R150, one misprint in R175 (b)) and an 'Auditor revision' section at its
end. Statuses unchanged (PENDING AUDIT). Next slice: from round 780 (line 197 after the notes): R179 binomial
lattice rule, round 781 soundness test, R181 (round 783), R182 (785), R183 (790).

## Pass 2, 2026-12-12 (run 186): rounds 780 to 790 (R179 to R183)

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md, last research commit 12764f4 (the file was last touched by the auditor
commit 7a4da2e), lines 197 to 344 (rounds 780 to 790): R179 (statement, hand derivation on r778_dump_4_181_1), round
781 (core argument), R180 (hand proof on r783_dump_4_191_1), R181, R182, R183 (soundness statements and the verdicts on
the recorded dumps). Code read: experiments/s22/r780_binom.py (first 80 lines), r783_subst.py, r785_reduce.py,
r790_split.py, for what they record, not for correctness of every line.
Not checked: every CEGAR run, timing and iteration count; the sympy Groebner verdicts as such (sympy is not installed);
the lattice code of R179 (integer Hermite insertion); the soundness generator r781_sound.py and its counts (1134, 215);
the core sizes (14, 24, 23, 18, 20, 24, 21 of 24) and random completions; rounds 786 to 789 (engineering); the pequalnp
lines.

### Findings

- R179 (round 780), statement. OK. The entries are sums of monomials with coefficient 1 (cells of one list give distinct
  monomials; the cells of q carry the extra factor N_p), so every binomial relation is m1/m2 = -1 and an integer
  combination gives m1/m2 = +-1 for the SDR entry; if it is -1 the entry vanishes in every characteristic (in
  characteristic 2 the sign is immaterial, and then every implied relation kills the entry). The code's extra test
  '1 = c with c in {0, 2, 1/2}' cannot fire with constants +-1 and correctly does not flag 1 = -1. The lattice
  implementation was not audited.
- R179, hand derivation on r778_dump_4_181_1. OK, rederived from the dump (supports b_0 = b_1 = {0,2}, b_2 = {0,1},
  b_3 = {1,2}, c_0 = c_2 = {0,2}, c_1 = {0,1}, c_3 = {1,2}). D_1 = b_3 x^T + y c_3^T with x = c_0 + N_1 c_1,
  y = b_1 + N_1 b_2; row 0 and column 0 give y[0] = 0 and x[0] = 0; D_2 = v c_1^T + b_2 z^T with v = b_0 + N_2 b_3,
  z = c_2 + N_2 c_3, row 2 and column 2 give v[2] = z[2] = 0. M_3(0,2) with b_1[0] = -N_1 b_2[0], c_2[2] = -N_2 c_3[2]
  reads b_0[0] c_0[2] = -N_1 N_2 b_2[0] c_3[2]; D_2(0,1) reads b_0[0] c_1[1] = -N_2 b_2[0] c_3[1]; the quotient is
  c_0[2] c_3[1] = N_1 c_3[2] c_1[1]. D_1(2,1) is N_1 b_3[2] c_1[1] + b_1[2] c_3[1] = 0. Then
  D_1[2,2] = b_3[2] c_0[2] + b_1[2] c_3[2] = 0. (Reading note: the first relation also uses the forced zeros
  y[0] = 0 and z[2] = 0, which the text mentions one line earlier.) The implementation reports M_3[0,0] forced zero; that
  is also true: M_3[0,0] = -N_1 D_2[0,0], and with M_3(2,0), D_2(1,0) one gets D_2[1,1] = 0 as well, in agreement
  with 'the binomial solution family has D1 = D2 = M3 = 0'. Test C1.
- Round 781 (2), cores. OK as an argument: a pattern that agrees with the literals deciding the two-monomial entries
  used (both monomials present, every other term absent by one zero witness) and with those of the SDR entry has the
  same relations. Sizes and completions not reproduced.
- R180 (round 782). OK, every step rederived. D_2 = u c_1^T + w c_2^T; row 2 gives w[2] = 0 (c_2[0] != 0); column 2 is
  c_1[2] u + c_2[2] w with u[2] = w[2] = 0, so the whole column vanishes and w = lambda u with
  lambda = -c_1[2] / c_2[2]; D_2 = u (c_1 + lambda c_2)^T diagonal with D_2[1,1] != 0 gives u = u[1] e_1 and
  c_1 + lambda c_2 = mu e_1. u[0] = 0 and M_3(0,1) = b_3[0] (c_3[1] - N_2 c_0[1]) give c_3 = N_2 c_0 + tau e_0
  (supports of c_0, c_3 in {0,1}). The identity for D_1 holds (test C2); column 2 gives b_1 = lambda b_3 on {0,1}
  (N_1 c_2[2] != 0); row 2 is b_1[2] (tau e_0 + N_1 c_2)^T (u[2] = b_3[2] = 0), whose entry 1 is N_1 b_1[2] c_2[1] != 0.
  Only D_2[1,1] != 0 of the SDR is used; no independence. Over every field.
- R181 (round 783), statement. OK as mathematics: v m + rest = 0 with m a monomial gives v = -rest/m on the torus;
  after clearing monomial denominators a one-term equation, an identically vanishing SDR numerator or an identically
  vanishing numerator of a solved variable is a contradiction.
  GAP in the clause 'these conclusions hold over every field' as justified by the code (repaired by note and by an
  independent run): r783_subst.py (also r785, r788, r792) records the integer coefficient of each pivot (badconst) but
  flags ANY one-term equation, whatever its integer coefficient; c m with |c| > 1 vanishes in characteristics dividing
  c. Whether such a coefficient occurred on the dumps is not recorded anywhere. Independent check (test B): a
  division-free implementation with integer coefficients closes the five dumps named in round 783 with pivot
  coefficients in {1, -1} and closing coefficient -1 (r778_dump_4_171_1), +1 (r783_dump_4_191_1) or by a vanishing SDR
  entry (the other three), and closes all five again with coefficients reduced mod 2 and mod 3. It stalls on
  r777_dump_4_171_1 and r785_dump_4_191_1 (the two relaxed-feasible patterns), as it must. So the five verdicts do
  hold over every field. (My implementation divides each equation by its monomial gcd and may choose other pivots;
  it also closes r785_dump_4_181_1 and r789_dump_4_181_1, on which the repository code stalls and needs R182 / R183.)
- R182 (round 785). MINOR (note inserted): 'sound' is sound over Q. A reduced Groebner basis {1} over Q is a
  Nullstellensatz certificate with rational coefficients, valid in characteristic 0 and in all characteristics not
  dividing its denominators, which are not recorded. The text of round 785 does not claim every field; the registry
  row says 'decides the pattern'. Confirmation in two positive characteristics (test A): r785_dump_4_181_1 has no
  point over F_3; r785_dump_4_191_1 has no point over F_3 and 24576 points with c_0 = (1,1,1) over F_5 (one per orbit
  of the diagonal torus on c_0), all with linearly dependent diagonals: 'feasible without independence, infeasible
  with it' holds over F_5.
- R183 (round 790). The rule (a product vanishes iff a factor does; a factor of a nonzero quantity is nonzero) is OK.
  GAP in the registry clause 'sound on the torus over every field' as implemented (repaired by note and independent
  confirmation): r790_split.py uses sympy.factor_list(e)[1] and discards the integer content factor_list(e)[0];
  it records neither pivot coefficients nor the coefficient of a closing monomial. A content divisible by the
  characteristic makes the equation void. (Dropping factors that divide a required-nonzero numerator is sound in
  every characteristic: if c prod g_i != 0 then every g_i != 0.) The three verdicts: r785_dump_4_181_1 and
  r789_dump_4_181_1 are closed over every field by test B; for r789_dump_4_191_1 (c_3 = 0) a hand proof over every
  field: row 1 of D_1 is N_1 (b_1[1] c_2 + b_3[1] c_1)^T (b_2[1] = 0), so c_1[j] = kappa c_2[j] for j = 0, 2,
  kappa = -b_1[1] / b_3[1], and c_1[1] != kappa c_2[1] (D_1[1,1] != 0); row 0 of D_2 = u c_1^T + w c_2^T at the columns
  2 and 1 gives w[0] = -kappa u[0], u[0] (c_1[1] - kappa c_2[1]) = 0, so D_2[0,0] = u[0] c_1[0] + w[0] c_2[0] = 0,
  against SDR 2 -> 0. No point over F_3 on any of the three (test A).

### Tests

    python3 audits/scripts/audit_routeB_r780_790.py --f5        (about 20 s; without --f5 about 3 s)
    C1 R179 hand derivation (r778_dump_4_181_1): on 200 random rational points of the family cut out by the binomial entries used, the two relations hold and D1[2,2] = 0: True
    C2 R180 step 3: D1 identity and D2 = mu u e1^T on 200 random rational parameter values: True
    B. propagator (verdict, coefficient of the closing monomial, pivot coefficients, substitutions):
       r773_dump_0 | Z: ('zero entry', None, [-1, 1], 8) | mod 2: ('zero entry', 8) | mod 3: ('zero entry', 8)
       r773_dump_1 | Z: ('zero entry', None, [-1, 1], 5) | mod 2: ('zero entry', 5) | mod 3: ('zero entry', 5)
       r777_dump_4_171_1 | Z: ('stuck', None, [-1, 1], 9) | mod 2: ('stuck', 9) | mod 3: ('stuck', 9)
       r778_dump_4_171_1 | Z: ('monomial', -1, [-1, 1], 7) | mod 2: ('monomial', 7) | mod 3: ('monomial', 7)
       r778_dump_4_181_1 | Z: ('zero entry', None, [-1, 1], 9) | mod 2: ('zero entry', 9) | mod 3: ('zero entry', 9)
       r783_dump_4_191_1 | Z: ('monomial', 1, [-1, 1], 7) | mod 2: ('monomial', 7) | mod 3: ('monomial', 7)
       r785_dump_4_191_1 | Z: ('stuck', None, [-1, 1], 10) | mod 2: ('stuck', 10) | mod 3: ('stuck', 10)
       r785_dump_4_181_1 | Z: ('zero entry', None, [-1, 1], 5) | mod 2: ('zero entry', 5) | mod 3: ('zero entry', 5)
       r789_dump_4_181_1 | Z: ('zero entry', None, [1], 6) | mod 2: ('zero entry', 6) | mod 3: ('zero entry', 6)
       r789_dump_4_191_1 | Z: ('stuck', None, [-1, 1], 9) | mod 2: ('stuck', 9) | mod 3: ('stuck', 9)
    A. F_3 points (exact pattern, off-diagonal equations, SDR entries nonzero): (points, with independent diagonals, max nullity)
       r773_dump_0 (0, 0, 2)   r773_dump_1 (0, 0, 3)   r777_dump_4_171_1 (512, 0, 3)   r778_dump_4_171_1 (0, 0, 3)
       r778_dump_4_181_1 (0, 0, 3)   r783_dump_4_191_1 (0, 0, 2)   r785_dump_4_191_1 (0, 0, 3)   r785_dump_4_181_1 (0, 0, 4)
       r789_dump_4_181_1 (0, 0, 6)   r789_dump_4_191_1 (0, 0, 5)
    A'. F_5 points with c_0 = (1,1,1): r785_dump_4_191_1 (24576, 0, 3)

Limits of the tests: A is one characteristic (two for one dump) and cannot confirm feasibility claims over Q; B is my
own propagator, validated only by agreement with the repository verdicts, by A, and by stalling on the two patterns with
known exact points; the 512 points of r777_dump_4_171_1 agree with the count of pass 1 (a different program).

### Verdict of pass 2

R179, R180: second AI audit: no gap found. R181, R183: second AI audit: gap repaired (the every-field clause was not
supported by what the code records; all recorded verdicts confirmed over every field by an independent division-free
run and one hand proof; the clause is now annotated). R182: no gap as a statement over Q; note inserted.
Statuses unchanged (PENDING AUDIT).

## Pass 3, 2026-12-12 (run 186): rounds 791 to 806 (R184 to R189; pointers to R190 to R192)

Audited text: same blob, lines 346 to 515 before the notes of pass 2 (rounds 791 to 806): R184, R185 and the round 793
observation, R186, R187, the method of R188 and of round 800, R189. R190 to R192 live in
proofs/SEGRE_SUBRANK_CLAUDE.md (audited in run 34, row 26c-2) and were not re-read.
Not checked: CEGAR and finite-field runs as such (r795 to r800 scripts, the F_3 batch, the F_5 run in three segments
with two restarts, 'nothing skipped'); the numerical exploration F099; the count '30 sampled supports, 2 isomorphism
types, 60 labeled supports' of round 805 and the identification of the second type with <2,2,2>; round 806 (d = 5
sampling, gcd of minors); literature sentence on Kopparty-Moshkovitz-Zuiddam.

### Findings

- R184 (round 792). OK. A has rank d - 1 and kernel F v; the columns other than q are independent iff v_q != 0. With
  N_p = -v_p / v_q the form is D_p = M_p - (v_p / v_q) M_q. For another anchor q' in C:
  D'_p = D_p - (v_p / v_q') D_q' for p outside {q, q'} and D'_q = -(v_q / v_q') D_q', a triangular invertible change, so
  the new matrices are diagonal and independent (test T2). Skipping (q, K) with K nonempty and q > min K is therefore
  complete; the case K empty (zero column) is kept by the rule.
- R185 and the observation of round 793. OK: M_g - (N_g / N_h) M_h = D_g - (N_g / N_h) D_h and
  M_q + (1 / N_p) M_p = D_p / N_p.
- R186 (round 795). OK, proof completed in both directions. (=>) The rows lambda^(i) of A satisfy
  sum_g lambda^(i)_g M_g = E_ii, so they are independent and span v^perp; the linear map lambda -> offdiag(sum lambda_g M_g)
  vanishes on this hyperplane, hence equals (lambda . v) X, and offdiag(M_g) = v_g X. With P = [diag(M_g)]_g
  ((d-1) x d) one has P A^T = I; choosing w with v . w = 1 (possible over every field; v . v may vanish),
  [P; v^T] [A^T | w] is block triangular with determinant 1, so det[P; v^T] != 0. (<=) The determinant forces u != 0;
  the unique lambda^(i) with P lambda = e_i, u . lambda = 0 gives sum_g lambda_g M_g = E_ii. Exhaustive for d = 3 over
  F_2 and sampled for d = 4 over F_2, F_3 (test T1). The check on the round 777 point (u = (1, -N1, -N2, 0),
  determinant 0 because D_1, D_2 are dependent) is consistent with pass 1.
- R187 (round 797). OK: M_g = u_g (X + diag(e_g)) with e_g = diag(M_g) / u_g; the R186 determinant is
  (prod u_g) det[e_g; 1]; rank M_g <= 2 for two-cell groups gives det(X + diag(e_g)) = 0.
- R188 and round 800 (method only). OK: for fixed (b, u) the system is linear in (c, X); row scalings and
  permutations are symmetries; a scaling lambda of the b-values is a symmetry exactly when some mu makes
  lambda_v mu_w constant on the cells of each group (then M_g and u_g are rescaled by kappa_g), which is the group
  Lambda; |Lambda| = 64 (seed-191 support) and 128 (control) over F_5 reproduced (test T4). The determinant has total
  degree d - 1 = 3 in c, so for p >= 5 it has a nonzero point on the solution space iff it is a nonzero polynomial
  there (degree 3 <= p - 1 in every variable). The implementation and the runs were not audited; the conclusion
  Q < 3 over F_2 for the seed-191 support is reproduced by a different criterion (test T3).
- R189 (round 803). OK. The seed-191 support is isomorphic to the support of S((a, b), (d, c)) = a c^T + d b^T
  (explicit isomorphism found by search, test T3). Zero set: the four components of dimension 4 and the family
  d = s a, b = -c / s of dimension 5, so the geometric rank is 8 - 5 = 3. Criterion: three functionals phi_l on the
  4-dimensional third leg with phi_l(N_ij) = [i = j = l] are independent, their common kernel is a line F k, every
  N_ij with i != j lies on it and N_11, N_22, N_33, k form a basis; conversely such a basis gives the phi_l. The action
  N -> g N h^T has the two orbits of nonzero matrices (rank 1, rank 2). Nothing in the criterion is special to S.

### Tests

    python3 audits/scripts/audit_routeB_r791_806.py        (about 2 s)
    T1 R186, d = 3 over F_2, all 4096 triples: equivalence holds; (no restriction, restriction) = [3550, 546]
    T1 R186, d = 4 over F_2, 6000 sampled 4-tuples of 3 x 3 matrices: equivalence holds; (no, yes) = [4735, 1265]
    T1 R186, d = 4 over F_3, 6000 sampled 4-tuples of 3 x 3 matrices: equivalence holds; (no, yes) = [3915, 2085]
    T2 R184 change of anchor (300 random rational instances): identities hold: True
    T4 round 800, |Lambda| over F_5 (seed-191 support, control): [64, 128]
    T3 R189: seed-191 support isomorphic to the polarized Segre support: True ((1, 0, 2), (0, 3, 1, 2), (1, 3, 0, 2), (0, 2, 3, 1))
    T3 generic criterion over F_2: Q >= 3 for the seed-191 support: False ; for the control: True

### Verdict of pass 3

second AI audit: no gap found (R184, R185, R186, R187, method of R188, R189). No change to the proof file for this
slice. Statuses unchanged (PENDING AUDIT). Next slice: from round 807 (exact F_2 checker for general d, d = 5 types),
proof content only.

## Pass 4, 2026-12-12 (run 186, third item): rounds 807 to 815 (R193, R194, R195, F100, round 811, deletion inequality)

Audited text: same blob, from 'Round 807.' to the end of round 815 (lines 526 to 612 after the notes of pass 2), and
the entries F100, F102 of FAILED_APPROACHES.md for the statements they prove. R198 to R200 (rounds 816, 817) live in
proofs/COVER_RIGIDITY_CLAUDE.md and proofs/CLAUSE_GADGET_CLAUDE.md, which have their own audit files.
Not checked: the d = 5 computations (R196: r807_ffd.py, r811_ffd.py, the coordinator, 'both parts DONE, found 0'), the
classification R197 (r812_enum5.py, 10 types), the data sentence 'deleting any one group leaves a d = 4 support with
nu_ind = 3', F101 (point counts), F103 (GR algorithm), the protocol paragraphs (topic checks, self-critiques,
literature), the search of F102 (91 subproblems).

### Findings

- Round 807 (2), logic. OK: in the class with nu_ind = 3 at d = 5 a counterexample to C642 has Q >= 4; Q = 5 would give
  a perfect induced matching (Lemma F), so Q = 4 = d - 1; a deletable group would leave a full d = 4 support, hence
  (Lemma F) nu_ind = 4 for it, against the data sentence. Conditional on Lemma F (R172) and on that sentence.
- Round 808, inductive bound. OK. Deleting a slice lowers Q by at most one: if (A, B, C) T = <q> and T - v = T - e_v (x) S,
  then (A, B, C)(T - v) = <q> - a (x) M with a = A e_v; if a != 0 take alpha_i != 0 in a = sum alpha_i e_i, a map L of
  rank q - 1 with kernel F a, and drop the index i in the other two legs: the L e_j (j != i) are independent, so the
  result is equivalent to <q - 1>. This is the deletion inequality of F102 (round 814). Random test T3.
- R193 (round 809). OK. supp(u) = {h} gives offdiag(M_g) = 0 for g != h; the expansion of det[diag(M_g); u] along the
  last row is +-u_h times the determinant of the diagonals of the other d - 1 groups; they span the diagonal matrices,
  so (B, C) restrict T_{Z - G_h} to <d - 1>. An induced matching of Z - G_h is induced in Z (the cells of G_h carry a
  first-leg value that the matching does not use). Conditional on Lemma F.
- R194 (round 809). OK. For Phi in u^perp, R(Phi) is diagonal (R186) and t: u^perp -> F^r, Phi -> diag R(Phi), is an
  isomorphism; with kappa . u = 1, e_w = pi(e_w) + u_w kappa, so R(e_w) = diag(t(pi e_w) + s_w kd) + s_w K0 with
  s_w = u_w, K0 = X; pi is onto u^perp, so the t(pi e_w) span F^r. Rank <= 2 because a value in at most two cells
  gives a slice that is a sum of at most two rank-one matrices. 'Codimension >= 4 per value' for r >= 4: the variety of
  r x r matrices of rank <= 2 has codimension (r - 2)^2.
- R195 (round 810). OK: 4 = rank diag(tau) <= rank A + rank A'; im diag(tau) = F^4 lies in im A + im A'; ker A and
  ker A' meet in ker diag(tau) = 0; for v in ker A, tau v = A' v, and diag(tau) is injective between spaces of
  dimension 2. Exhaustive over F_2 and sampled over F_3 (test T1).
  MINOR (bracketed note): 'such pairs exist in characteristic != 2' (R195), 'false in characteristic != 2' (F100) and
  '(char != 2 example)' suggest that characteristic 2 is different. It is not: every idempotent A of rank 2 with
  tau = (1, 1, 1, 1) is such a pair (A' = A + I is the complementary idempotent up to sign), e.g. the non-diagonal
  A = E_11 + E_12 + E_33 over F_2; over F_2 there are 560 pairs, 554 with A not diagonal; the F100 family
  tau = (a, b, -a/(1+a), -b/(1+b)) needs only a, b outside {0, -1}, i.e. a field with more than two elements. So the
  conclusion of F100 (no support bound from rank alone) holds over every field, F_2 included. The statements as
  written are true.
- Round 811, evaluation at points of weight <= r. OK: over F_2 the determinant restricted to the solution space
  (linear parametrisation) is a polynomial of degree <= r = d - 1; reduced modulo x^2 = x it is multilinear of degree
  <= r, it is the zero function iff it is the zero polynomial, and its coefficients are the Moebius sums of its values
  on the points of weight <= r. Test T2 (exhaustive for degree <= 2 in 5 variables). Agreement of r811_ffd.py with
  r807_ffd.py not re-run.

### Tests

    python3 audits/scripts/audit_routeB_r807_815.py        (about 5 s)
    T1 R195 over F_2, exhaustive (tau = (1,1,1,1)): 560 pairs with rank A, rank A' <= 2, of which 554 with A not diagonal; all conclusions hold
    T1 R195 over F_3: 300 sampled pairs (A = P Q of rank <= 2, all tau in {1,2}^4 with rank(A + diag tau) <= 2): conclusions hold
    T1 F100 family A = [[I,I],[I,I]], tau = (a, b, -a/(1+a), -b/(1+b)) over Q: rank(A + diag tau) = 2: True
    T1 over F_2: non-diagonal idempotent A of rank 2 with rank(A + I) = 2 (full-support difference in characteristic 2)
    T2 round 811: nonzero multilinear polynomials of degree <= 2 in 5 variables over F_2 vanishing on all points of weight <= 2: 0 of 65535
    T3 deletion inequality over F_2, 120 random 3 x 3 x 3 tensors, all 9 slice deletions: holds; (Q, Q after deletion) counts: {(2, 1): 75, (2, 2): 816, (3, 2): 189}

(560 is the number of idempotents of rank 2 in M_4(F_2), |GL_4(F_2)| / |GL_2(F_2)|^2 = 20160 / 36.)

### Verdict of pass 4

second AI audit: no gap found (R193, R194, R195, round 811 argument, deletion inequality; R193 and the logic of round
807 are conditional on Lemma F). One MINOR bracketed note (characteristic 2 in R195 / F100). The d = 5 statements R196,
R197 are computations that were not reproduced. Statuses unchanged. Next slice: from round 816 (R198 to R200 are
audited in their own files: read rounds 816 onward for proof content not covered there).

## Pass 5, 2026-12-12 (run 187): rounds 816 to 843 (items 3, 5, 6, 7 of the queue; F104 to F108, W_k, mixed Lemma F)

Audited text: blob at HEAD a05fef9 (last research commit of the file unchanged since pass 1; only auditor commits
since), from 'Round 816 ' to the end of round 843 (lines 625 to 960), and the entries it points to: F104 to F108 of
FAILED_APPROACHES.md, 'W_k' and 'Mixed Lemma F' of OPEN_PROBLEMS.md. These rounds are reports: the proofs they
announce live in other files with their own audit files (R198, R199, R202, R203: AUDIT_COVER_RIGIDITY_CLAUDE.md;
R200: AUDIT_CLAUSE_GADGET_CLAUDE.md; R201: AUDIT_ORDER3_CONDITIONAL_CLAUDE.md; R136 package of rounds 830, 831: row
26c of the checklist; Lemma F, A1, R204 to R206, G4 of rounds 832 to 843: AUDIT_LEMMA_F_COMPLETE_CLAUDE.md and the
SLICE_STRENGTH passes). So this pass checks only what is stated in the log and in the F / conjecture entries
themselves.
Not checked: every SAT-based number (W_k evidence 78 + 80 cases, mixed Lemma F 25 and 226 cases, Q_F2 of X and X' by
r572_subrank.py, R196 d = 5 certification), F104 local search (14 > 12, 55 > 47), F107 (ILP over 52488
decompositions, maximum 8), the A1 / G4 censuses of rounds 835 to 843, the Derksen-Makam-Zuiddam citation of F104
(not compared with the source), topic checks, literature remarks, self-critiques.

### Findings

- Round 816, 'deciding nu_ind = slice cover number is 2-SAT'. Pointer to R146 (audited, checklist row of
  SLICE_STRENGTH rounds with R146, R147). Not re-derived here.
- Round 818 (i) to (iii). Analysis without a claim, except (ii), which the author marks as unproved. OK as recorded.
- F104, logic. OK: every tensor is supported on the slices of any one leg, so the leg-split statement applied to
  T (+) S with T in leg 1 and S in leg 2 would give Q(T (+) S) <= Q(T) + Q(S); this contradicts non-additivity of
  the subrank (citation not checked against the source). The combinatorial data are upper bounds from a local search,
  as the entry says.
- Round 822 and F105, condition C_k. OK. Logic: W_k gives k parts whose removal keeps Q = q - k; the remainder is a
  sum of q - k slice parts with subrank q - k, so by R199 each leg part is full, and by Lemma F (which allows
  singleton groups: LEMMA_F_COMPLETE 0.2 (a)) it has a perfect induced matching; C_k contradicts this. The parts of a
  structured decomposition in one leg lie in pairwise different slices of that leg, so 'nu_ind(part) < number of
  parts' is the right test (the caveat of the round's self-critique is met). Numbers: one-clause gadget rebuilt from
  the cell list of CLAUSE_GADGET_CLAUDE.md with a brute-force nu_ind (direct definition of induced matching): 24
  decompositions, C_0 in 14, C_1 in 0 (test T3). The two-clause numbers (72; C_0 50, C_1 6, C_2 0) were only rerun
  with the author's r822_cond.py (10 s), not rebuilt. Conditional on W_1 (open), Lemma F (OPEN GAP as a written
  proof for d >= 7, run 181) and R199.
  Remark (not an error): the 7-part decomposition of R200 Step 1 itself satisfies C_0, its leg-1 part having
  nu_ind = 5 < 6. So R199 + Lemma F already exclude Q = 7 there; R200 Step 3 is what makes the gadget independent of
  Lemma F, as that note says.
- W_k entry, 'for 0/1 supports W_k follows from C642'. OK when the parts are sets of cells: an induced matching of
  size q - k meets at most q - k parts; remove k parts that it does not meet; it stays an induced matching of the
  smaller support, so the remainder has subrank >= q - k, and <= q - k since it is a sum of q - k slice parts.
- F106. OK, reproduced independently over F_2 and F_3 with a pure-Python enumeration (test T1): 82 (resp. 705)
  tensors of slice rank <= 1, orbit of <2> of size 108 = 216 / 2 (resp. 3456 = 48^3 / 32), 1062 pairs with 63 bad
  (resp. 27100, 1368). One counterexample checked by hand over F_2:
  Y_1 = e_1 (x) (e_0 e_1 + e_1 e_0 + e_1 e_1), Y_2 = (e_0 + e_1) (x) (e_0 e_1 + e_1 e_0),
  Y_3 = e_0 (x) (e_0 e_0 + e_0 e_1 + e_1 e_0) (all in leg 1) sum to <2>, and e.g. <2> - Y_1 has leg-1 slices E_00 and
  E_01 + E_10, a pencil with determinant y^2 (a double point), so it is not equivalent to <2>.
  MINOR (bracketed note inserted in F106): '1062 decompositions' counts unordered pairs {Y_1, Y_2} with Y_3
  determined; as multisets there are 354 decompositions, 21 bad (F_2) and 9060, 456 (F_3). The script's own output
  line says 'unordered pairs'. Conclusion unchanged.
- Mixed Lemma F entry, 's(Z) = n - mu(cell graph)'. OK: with every value in at most two cells, every slice holds at
  most two cells, a cover can be trimmed to singletons and disjoint pairs, and pairs in a common slice are edges of
  the cell graph. Brute force on the gadget: n = 13, mu = 6, cover number 7 (test T3).
- F108. OK over every field for both halves, without the SAT runs: X' has the perfect induced matching {z, c4, c7} =
  {(0,0,0), (1,1,1), (2,3,3)} (the other two cells have third value 2, outside {0, 1, 3}), so Q(X') = 3 over every
  field; Q(X) <= 2 over every field is Step 3 of R200 (audited in run 38). nu_ind(X) = 2 (test T2). X' is X with
  the second value of c7 made private, as described.
- Rounds 824 to 829, R202, R203, read-off conjecture. Statements only; the proofs are in COVER_RIGIDITY (audited).
  The read-off conjecture is recorded as open, and its Lemma F analogue C707 (a) with 'carrier' read-off is false
  (F071), which the entry does not hide (it speaks of 'some choice').
- Rounds 830 to 843. No proof text in the log; they record the author's own audit of Lemma F (gap A1 = F109, the
  false rules of F110, R204 to R206). The sentence of round 843 'Lemma F proof complete as written' must be read
  with the later second AI audit: LEMMA_F_COMPLETE_CLAUDE.md is OPEN GAP as a standalone proof (run 181, ERROR in 4.1
  and in the cycle sentences of 4.2 / 4.3); Appendix B of papers/subrank_complexity.tex is the audited version. No
  new note was inserted: the files concerned already carry the auditor revisions.

### Tests

    python3 audits/scripts/audit_routeB_r816_829.py 3        (under 1 s; without the argument only F_2 in T1)
    T1 p = 2: slice rank <= 1 tensors 82, orbit of <2> 108; pairs Y1 <= Y2 with Y3 of slice rank <= 1: 1062, without a redundant term: 63; ordered pairs 2124, bad 126; multisets {Y1, Y2, Y3}: 354, bad 21
       <2> - Y_s in the orbit of <2>: [False, False, False]   (first bad decomposition, the one checked by hand)
    T1 p = 3: slice rank <= 1 tensors 705, orbit of <2> 3456; pairs Y1 <= Y2 with Y3 of slice rank <= 1: 27100, without a redundant term: 1368; ordered pairs 54120, bad 2736; multisets {Y1, Y2, Y3}: 9060, bad 456
    T2 nu_ind(X) = 2  nu_ind(X') = 3  {z, c4, c7} induced in X': True
    T3 gadget: cells 13 nu_ind 6
       maximum matching of the cell graph 6  n - mu = 7  slice cover number (brute force) 7
       structured decompositions 24  satisfying C_0: 14  satisfying C_1: 0
       R200 decomposition: every leg part has a perfect induced matching: False  (nu_ind of its leg-1 part = 5 < 6 slices)

    cd experiments/s22 && python3 r822_cond.py               (author script, 10 s; rerun, not independent)
    1 clause cells 13 q 7 k 0 decompositions 24 satisfying C_k 14
    1 clause cells 13 q 7 k 1 decompositions 24 satisfying C_k 0
    2 clauses (satisfiable) cells 26 q 14 k 0 decompositions 72 satisfying C_k 50
    2 clauses (satisfiable) cells 26 q 14 k 1 decompositions 72 satisfying C_k 6
    2 clauses (satisfiable) cells 26 q 14 k 2 decompositions 72 satisfying C_k 0

### Verdict of pass 5

second AI audit: no gap found (logic of F104, C_k / F105, W_k from C642, F106, cover number formula, F108). One MINOR
bracketed note (F106: the counts are of unordered pairs). The log of rounds 816 to 843 contains no proof that is not
audited in its own file. Statuses unchanged; W_k, mixed Lemma F and the read-off conjecture are open, as recorded.

### Addendum to pass 5 (same run): rounds 844 to 855 (lines 961 to 1117), read for proof content

- Rounds 844 to 849 (queue item 8). Reports on the consolidation of Lemma F into LEMMA_F_COMPLETE_CLAUDE.md and
  into Appendix B of the paper. No proof text in the log. Recorded verdicts elsewhere: LEMMA_F_COMPLETE as a
  standalone proof is OPEN GAP (run 181); Appendix B of papers/subrank_complexity.tex, the current proof, was read
  completely in runs 41 to 44 with no gap found. 'Item 8 DONE' (round 849) therefore describes the appendix, not the
  markdown file.
- Rounds 850 to 855 (queue item 9, K1). R207, R208 and the converse of round 853 are in proofs/LEMMA_K1_CLAUDE.md
  (AUDIT_LEMMA_K1_CLAUDE.md, run 36: no gap found; one ERROR in the wording of R208 (1), first half, corrected by
  annotation; the log sentence of round 852 '(b) R208: with X != 0 no deletion keeps B, C (the group matrices are
  independent)' repeats that wording and is to be read with the same annotation). R209 is Theorem thm:condK of
  papers/partition_rank_hardness.tex (run 185: no gap found, conditional on Lemma K and Lemma F). F111, F112 and
  the data of round 851 are SAT results over F_2 and were not reproduced (as in run 36). K1 is open, as recorded.
- No finding. No new test.

Next slice: from round 856 (search for 'Round 856 '): parameterized subrank (rounds 856 to 859), then the subrank
paper (860 onward; papers/subrank_complexity.tex has its own rows), R211 in round 872.

## Audit pass 6 (run 188, 2026-12-12): rounds 856 to 892 (lines 1118 to 1398)

Audited file state: blob 64a7a8e569 (last commit touching the file: a05fef9, an auditor commit; no research commit
since pass 5). Scope: the log text of rounds 856 to 892 read completely. Following lesson 121, proofs that sit in
files with their own audits were not re-read; the slot went to the statements of the log that no earlier audit
had tested: the computational claims of rounds 868, 869 (Q(<2,2,2>) = 2 over F_2, F_3), of round 872 (largest
induced matching of supp <3,3,3>) and R213 of round 873 (nu_ind of supp <n,n,n>, n = 4, 5, obtained by SAT and
listed as 'NOT checked' in row 26c-5f).

### Findings by round

- Rounds 856 to 859 (queue item 10). R210, the bounded-value-degree argument of round 858 and F113 are in
  SUBRANK_PARAMETERIZED_CLAUDE.md (run 34: no gap found; clean version of round 858 (c) appended there). The
  literature statements (Yang 2024, Chen-Ye 2025, AVZ) are not verified, as before. OK.
- Rounds 860 to 867 (queue items 11, 12). Reports on writing papers/subrank_complexity.tex; no proof text in the
  log. The paper has its own rows (26c-5e to 26c-5h, 30a onward). OK.
- Rounds 868, 869. Claim: no restriction of <2,2,2> to <3> over F_2 (38700 pairs) and over F_3 (79 orbit
  representatives), both through the uniform form R186. Tested here WITHOUT R186, by a different criterion derived
  from the definition: with the rows of the first two maps written as 2 x 2 matrices A_1..A_3, B_1..B_3, the
  restricted tensor is tr(A_i B_j C_k), and a third map giving <3> exists iff for each k the product A_k B_k is not
  in the span of the other eight products A_i B_j. Exhaustive over all unordered triples of projective A's and all
  triples of projective B's: no witness over F_2, F_3, F_5. With A_1 restricted to the two orbit representatives
  E_11, I of X -> g X h^{-1} (the reduction agrees with the full enumeration for p = 2, 3, 5): no witness over F_7.
  Positive control (same code, product replaced by the coordinatewise product of F^4, that is <4>): witnesses found.
  So Q(<2,2,2>) = 2 over F_2, F_3, F_5, F_7, consistent with rounds 868, 869 and with thm:mm of the paper. OK.
  (p = 7 without the orbit reduction and p = 11 with it did not finish in 400 s; not claimed.)
- Round 872. (a), (b): citations and a consistency check; not reproduced. (c): largest induced matching of
  supp <3,3,3> is 6: confirmed by two independent exhaustive programs (2800 induced matchings in all, 36 of size
  6, none of size 7). R211 / R212 themselves: row 26c-5f (run 179: no gap found). OK.
- Round 873 (scheduled part), R213. nu_ind(supp <4,4,4>) = 9: CONFIRMED by exact backtracking without a SAT
  solver (all induced matchings containing cell (0,0,0): 226999 search nodes, 648 of size 9, none of size 10;
  the restriction to matchings containing (0,0,0) is justified by the transitive action of S_n^3 on cells, and
  the same program reproduces 2 and 6 for n = 2, 3 in both modes, with counts consistent: 8 * 27 / 6 = 36).
  nu_ind(supp <5,5,5>) >= 12: confirmed (a matching of size 12 found). nu_ind(supp <5,5,5>) <= 12: NOT
  reproduced (the exhaustive search for n = 5 did not finish in 280 s); it rests on the author's CaDiCaL run.
  Reformulation recorded for a later pass: S is an induced matching of supp <n,n,n> iff the tripartite graph on
  n + n + n vertices formed by the triangles of S has every edge in exactly one triangle, so nu_ind(supp <n,n,n>)
  is the tripartite Ruzsa-Szemeredi (induced matching / (6,3)) extremal number; values or bounds for n = 5 may be
  in that literature (not searched; no network use by the auditor).
- Rounds 873 to 881 (queue item 13, G873). Reports on the repair of the assembly of Lemma F (Lemmas B-cons,
  B-killer, B-killsib). The current proof is Appendix B of papers/subrank_complexity.tex (runs 41 to 44: no gap
  found; unchanged since, see row 26c-5e); LEMMA_F_COMPLETE_CLAUDE.md as a standalone proof is OPEN GAP (run 181).
  The pattern tests of rounds 876 to 881 (SAT) were not reproduced. No proof text in the log. OK.
- Rounds 881 to 889 (queue item 14). R215 and the criterion of round 884 are in MMN_N4_CLAUDE.md (run 26c-5a: no
  gap found). The numerical statement of round 882 (20 of 20 nonzero) and the searches of rounds 885 to 888
  (annealing, SAT; F114, F115 are records of failures) were not reproduced. OK.
- Rounds 890 to 892 (queue item 15). Citation and notation work on the paper; no proof text. Not checked against
  the sources.

### Tests run

    gcc -O2 -o /tmp/q222 audits/scripts/audit_routeB_r856_872_q222.c
    /tmp/q222 2 full   -> p=2 A-triples=455 full checks=2655 witnesses=0
    /tmp/q222 2 sym    -> p=2 A-triples=210 full checks=864 witnesses=0
    /tmp/q222 2 ctl    -> witnesses=394 (first: A = e_4, e_3, e_2, B the same)
    /tmp/q222 3 full   -> p=3 A-triples=9880 full checks=64416 witnesses=0        (0.13 s)
    /tmp/q222 3 sym    -> p=3 A-triples=1560 full checks=9680 witnesses=0
    /tmp/q222 3 ctl    -> witnesses=5772
    /tmp/q222 5 full   -> p=5 A-triples=620620 full checks=5149800 witnesses=0    (25 s)
    /tmp/q222 5 sym    -> p=5 A-triples=24180 full checks=237492 witnesses=0      (1 s)
    /tmp/q222 7 sym    -> p=7 A-triples=159600 full checks=2095424 witnesses=0    (17 s)
    python3 audits/scripts/audit_routeB_r872_im333.py
      n = 2 max induced matching = 2 counts by size = {1: 8, 2: 16}
      n = 3 max induced matching = 6 counts by size = {1: 27, 2: 270, 3: 1062, 4: 1188, 5: 216, 6: 36}
    gcc -O2 -o /tmp/im audits/scripts/audit_r213_im_nnn.c
    /tmp/im 3 all      -> max=6, counts 0:1 1:27 2:270 3:1062 4:1188 5:216 6:36
    /tmp/im 3 fix      -> max=6, counts 1:1 2:20 3:118 4:176 5:40 6:8
    /tmp/im 4 fix      -> nodes=226999 max=9, counts 1:1 2:54 3:1134 4:11178 5:50760 6:94176 7:58464 8:10584 9:648
                          example (0,0,0) (0,1,1) (0,2,2) (1,0,3) (1,3,1) (2,1,3) (2,3,2) (3,2,3) (3,3,0)   (0.05 s)
    /tmp/im 5 fix 12   -> max=12, example (0,0,0) (0,1,1) (0,2,2) (0,3,3) (1,0,4) (1,4,1) (2,1,4) (2,4,0)
                          (3,2,4) (3,4,3) (4,3,4) (4,4,2)
    /tmp/im 5 fix      -> did not finish in 280 s (upper bound 12 for n = 5 not reproduced)

### Verdict of pass 6

second AI audit: no gap found. Q(<2,2,2>) = 2 confirmed independently of R186 over F_2, F_3, F_5, F_7; R213
confirmed exactly for n <= 4, only the lower bound for n = 5. No text of the log changed; no entry in the shared
files. Statuses unchanged.

Next slice: from '## Round 893' (line 1399): rounds on the full referee report of the subrank paper, items 16 to 18.

## Audit pass 7 (run 189, 2026-12-13): rounds 893 to 956 (lines 1399 to 1660)

Audited text: blob 64a7a8e569 (last commit a05fef9, an auditor commit; no research commit since pass 6). Lines read
completely. These rounds are reports; by Lesson (121) every proof named in them was looked up in audits/ first.

Covered by their own audit files (not redone): R216 (B-toggle), G898 cycle lemma, R217 (B-many), Appendix B
restructure (AUDIT_subrank_complexity_appendixB.md, AUDIT_LEMMA_F_COMPLETE_CLAUDE.md); R218
(AUDIT_ACYCLIC_REDUCTION_CLAUDE.md); F118, F119 (AUDIT_LEMMA_K_ACYCLIC_CLAUDE.md); F120, F121
(AUDIT_LEMMA_K_GADGET_CLAUDE.md); R219, F123, F124 (AUDIT_BORDER_SUBRANK_ORDER3_CLAUDE.md,
AUDIT_ORDER4_SUBRANK_NP_HARD_CLAUDE.md); F125 (AUDIT_Q444_NUMERICAL_CLAUDE.md); R220 to R222, F127
(AUDIT_BRANCHING_HF_CLAUDE.md); R223 (AUDIT_SUBRANK_GAIN_CLAUDE.md); R224 to R226 (AUDIT_TERM_RANK_F2_CLAUDE.md,
AUDIT_CHARP_TERM_RANK_CLAUDE.md); F126 (AUDIT_ALGEBRAIC_CERTIFICATES_CLAUDE.md).

Checked here (no earlier audit): proofs/LEMMA_K_IDEAS_CLAUDE.md, the source of rounds 911, 914, 916, 917 (F116,
F117, K-I2): see audits/AUDIT_LEMMA_K_IDEAS_CLAUDE.md, pass 1.

Findings by round.
- 911 (K-O1, F116): OK; border subrank >= 3 of <2,2,2> rederived by an explicit combinatorial degeneration,
  GR = 3 by point counts.
- 914 (F117): OK. 'minors are monomials or cycle binomials': ERROR in the cyclic half (the two monomials of a cycle
  can coincide: 2 pqr on a tight 6-cycle, 0 on a tight 8-cycle); harmless, bracketed note added in the round.
- 910: 'Q(<n,n,n>) <= n^2 - n is weaker than the known border bound for n >= 4': with the border subrank
  ceil(3 n^2 / 4) the two bounds are equal at n = 4 (12 = 12) and n^2 - n is strictly weaker from n = 5. MINOR
  (wording of a log line; recorded here only).
- 931 ('constant-factor bound trivial, C = 10', no proof in the repository): rederived. On a support with every
  value in at most two cells, pick a cell z, discard the cells sharing a value with z (at most 3) and the cells
  sharing a value with those (at most 6); a cell w of Z in the box of two picked cells z_1, z_2 would put z_2 at
  distance 2 from z_1, so the picked cells form an induced matching, nu_ind >= |Z| / 10, and Q <= |Z|. OK
  (script part 4: the ratio |Z| / nu_ind is at most 4 on 300 random supports).
- 933 (F123): the triangle tensor is W; GR(W) = 2 by point counts (2q^2 - q); W does not degenerate to <2>
  (the orbit of <2> is the open one in F^2 x F^2 x F^2). OK.
- 949, 950: 2^{h(1/3)} = 1.889 < 2. OK.
- 953: F[Z/2] = F[x]/(x - 1)^2 in characteristic 2 (structure tensor W), F x F otherwise. OK.
- 896 to 908 (the three written gaps of Appendix B found and closed by the research session; counts 229/6200,
  215/6200, 832k patterns): data NOT reproduced; the final text was audited in AUDIT_subrank_complexity_appendixB.md.
- 906, 907 (d = 5 census orbits 13 and 7), 916, 917, 919 to 924, 928 to 930, 935 to 938, 952, 954, 955 (data
  sentences): NOT reproduced (census data, SAT, numerical optimisation).
- Literature and packaging rounds (893, 894, 909 to 913, 915, 939 to 945): no proof content; citations not checked.

Tests: python3 audits/scripts/audit_lemma_k_ideas.py (output in audits/AUDIT_LEMMA_K_IDEAS_CLAUDE.md).

### Verdict of pass 7

second AI audit: no gap found in the proof content of rounds 893 to 956, except the side sentence of round 914
(repaired by annotation, see AUDIT_LEMMA_K_IDEAS_CLAUDE.md). One bracketed note added to the log (round 914); no
original text deleted. Statuses unchanged.

Next slice: from '## Round 957' (line 1661).

## Audit pass 8 (run 189, 2026-12-13): rounds 957 to 1073 (lines 1661 to 2133)

Audited text: blob after the auditor note of pass 7 (no research commit to this file since a05fef9). Rounds 957 to
997 read completely (topic lines and self-critiques); rounds 998 to 1073 are 'minimal mode' status lines with no
mathematical content (round 1054 records the acceptance of the scope gap of audit run 51 on F131; a slip in the
log: round 1055 says 'since round 1063').

Covered by their own audit files (not redone): R227, F129 (AUDIT_PARITY_BOUND_CLAUDE.md, AUDIT_term_rank_char2.md);
R228, C962 (AUDIT_PRIVATE_VALUE_CLAUDE.md); R229, R230 (AUDIT_CHARP_TERM_RANK_CLAUDE.md); R231 to R233
(AUDIT_REAL_SUBRANK_HARDNESS_CLAUDE.md); R234, R235, lem:proj, thm:fptR (AUDIT_PARAMETERIZED_SUBRANK_CLAUDE.md,
AUDIT_FPT_INFINITE_FIELDS_CLAUDE.md, AUDIT_subrank_complexity_main.md); C991
(AUDIT_SUBRANK_Q_THRESHOLD2_CLAUDE.md); F131 (AUDIT_ALGEBRAIC_CERTIFICATES_CLAUDE.md).

Independent spot checks of this pass (new script, no reading of the author's code):
- rounds 989, 992: 'a 2 x 2 x 2 tensor is <2>-equivalent iff its hyperdeterminant is a nonzero square' (char != 2).
  Over F_3 and F_5 the GL_2^3 orbit of <2> was computed by breadth-first search and compared with Cayley's
  hyperdeterminant on all p^8 tensors: orbit sizes 3456 and 216000 (= |GL_2|^3 / (2 (p-1)^4)), 0 mismatches. OK.
- rounds 971, 972 (R230): nu(supp F[Z/m]) = m - 1 for even m, m for odd m: exact search for m <= 9. OK.
- round 980: {xy = 1, y = 0} has the degree-2 certificate 1 = -(xy - 1) + x y. OK.
- round 987: 'a witness involves at most k^(d-1) vectors per factor' and round 978 'k^2 third-factor vectors':
  consistent with each other at d = 3 (not rederived here; audited in the files above).

NOT reproduced: SAT and numerical data (rounds 963 to 966, 973, 977, 979, 981, 985), referee reports, citations.

Tests:
    python3 audits/scripts/audit_routeB_r957_992.py
    (a) p = 3: orbit of <2> has 3456 tensors; Delta nonzero square 3456, nonsquare 864, zero 2241; mismatches 0
    (a) p = 5: orbit of <2> has 216000 tensors; Delta nonzero square 216000, nonsquare 96000, zero 78625; mismatches 0
    (b) nu of supp F[Z/m]: {2: 1, 3: 3, 4: 3, 5: 5, 6: 5, 7: 7, 8: 7, 9: 9}

### Verdict of pass 8

second AI audit: no gap found. No text changed in this pass; no entry in the shared files.

Next slice: from '## Round 1074 (item 40 opened)' (line 2134).

## Audit pass 9 (run 189, 2026-12-13): rounds 1074 to 1122 (lines 2134 to 2332)

Audited text: same blob as pass 8. Topic lines and self-critiques of rounds 1074 to 1122 read completely (queue
items 40 to 50: tensor rank beyond 3n, Res(+), R(<3,3,3>) over F_2, subrank over Q, Clique against depth-two and
depth-three threshold circuits, threshold degree, SAT circuit constants, formula size, negation-limited circuits).

Covered by their own audit files (not redone): R236, F132 to F134 (AUDIT_TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md);
AUDIT_RES_PARITY_CLAUDE.md; F135, F136 (AUDIT_MATMUL_333_F2_CLAUDE.md); R237 to R240, F137, C1090
(AUDIT_SUBRANK_Q_THRESHOLD2_CLAUDE.md); R241 to R251, F138, F139 (AUDIT_CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md);
R252, F140 (AUDIT_CLIQUE_THRESHOLD_DEGREE_CLAUDE.md); F141 (AUDIT_SAT_CIRCUIT_LINEAR_CLAUDE.md); R253, R254, F142
(AUDIT_CLIQUE_FORMULA_CLAUDE.md); R255 to R257, F143, F144 (AUDIT_CLIQUE_NEGATION_LIMITED_CLAUDE.md). The log
itself records the corrections of audit runs 55 to 61 (R237 (ii), R241 ceiling remark, R243, R244, R250, R251) as
carried into the registry; not re-verified against the registry rows in this pass.

Independent spot check of this pass (rounds 1090, 1091, R239 over F_2), written from the definition of a
restriction, no reading of the author's code: the criterion 'x_i y_i independent modulo span(x_i y_j, i != j)' was
rederived (the functionals phi_k exist iff this independence holds) and searched exhaustively with x_1 = 1:
Q_F2(Mult F_4) = 1, Q_F2(Mult F_8) = 2, Q_F2(Mult F_16) = 2, all equal to ceil(n/2), with no witness one size larger;
for F_32 a witness of size 3 = ceil(5/2) exists over F_2 (the hypothesis abs(F) >= ceil(n/2) of R239 (ii) is not
needed there, as round 1091 says). The upper-bound argument of R239 (i) was rederived: every x_i is a unit, the
r - 1 vectors y_j (j != i) lie in x_i^(-1) W with dim W = n - r, so r - 1 <= n - r. OK.

NOT reproduced: N_2(n, d) values and integer programs (rounds 1076, 1079), parity-decision-tree depths (1082),
LP values of threshold degree (1109), exact circuit minima (1112), Monte Carlo runs (1099, 1106, 1107), all
literature statements.

Tests:
    python3 audits/scripts/audit_routeB_r1090_fieldmult.py
    n = 2: Q_F2(Mult F_4) = 1 (ceil(n/2) = 1); witness ((1,), (1,)); no witness of size 2 (exhaustive, x_1 = 1)
    n = 3: Q_F2(Mult F_8) = 2 (ceil(n/2) = 2); witness ((1, 2), (1, 2)); no witness of size 3 (exhaustive, x_1 = 1)
    n = 4: Q_F2(Mult F_16) = 2 (ceil(n/2) = 2); witness ((1, 2), (1, 2)); no witness of size 3 (exhaustive, x_1 = 1)
    n = 5: witness of size 3 over F_2: ((1, 7, 15), (9, 26, 24)) after 24133 random tries (upper bound 3 not checked here)

### Verdict of pass 9

second AI audit: no gap found. No text changed in this pass; no entry in the shared files.

Next slice: from '## Round 1123' (line 2333).

Addendum to pass 9 (same run): the registry carries the corrections of audit runs 55 to 61 named in these
rounds: rows R237 (flattening-rank hypothesis), R241 (ceiling remark, CNF half), R244 (vertex count), R250, R251
(third branch) are amended in place, and R243 by the registry note of run 58. Nothing to do.

## Audit pass 10 (run 190, 2026-12-13): rounds 1123 to 1150 (lines 2333 to 2444)

Audited text: blob 06bfe49bef (last commit touching the file: e120e00, the auditor note of run 189; these lines are
unchanged since the research commits). Topic lines and self-critiques of rounds 1123 to 1150 read completely (end of
queue item 50 and items 51 to 57 up to round 6: negation-limited circuits through OR-compositions, slice functions,
the equal-weight KW game of CLIQUE slices, average-case negation bounds, state regions and moving-clique chains,
the tensor-rank route, milestone-B filters and the Tseitin-Karp pairs).

Covered by their own audit files (read again where a status line is checked below, not redone): R258 to R260, F145,
F146, Lemma G (AUDIT_CLIQUE_NEGATION_LIMITED_CLAUDE.md, passes 1, 2); Section 2 of slice functions, Lemmas CS, BP1,
BP2, LW1, LW2, F147, F148 (AUDIT_SLICE_FUNCTIONS_CLAUDE.md, passes 1, 2); Lemma SK, F149, Lemma EMB / R261
(AUDIT_CLIQUE_SLICE_KW_CLAUDE.md: ERROR in the balancing step repaired in run 63); Lemmas AV to AV4, C1135
(AUDIT_AVG_NEGATION_CLAUDE.md); Lemmas SR, CH, BB, PREC, MC1, MC2, F150 (AUDIT_STATE_REGIONS_CLAUDE.md);
Lemma ST, F151 (AUDIT_TENSOR_RANK_ROUTE_CLAUDE.md); Lemmas BAT, CS2, OBS, SCALE, TS, HYB, SL, DC, C1147, F152,
F153 (AUDIT_MILESTONE_B_FILTERS_CLAUDE.md: Lemma TS / C1147 refuted in run 65; Lemma DC is a heuristic budget).

### Findings

- Status lines against the proof files and the registry: consistent. The parameter arithmetic of the summaries was
  rederived: n = N r, halving costs log2 N NOT gates, a monotone bound exp(r^(alpha - o(1))) beats poly(n) for
  r = (log n)^(1/alpha + o(1)), hence log2 n - (1/alpha + o(1)) log2 log2 n (R258 with alpha = 1/2, R260 with
  alpha = 1). The cap w(n - w) <= n^2/4 of round 1132 and 'agreement = 1/2 + 2 Cov for balanced f' of round 1136
  (P[f = h] = 1 - E f - E h + 2 Cov + 2 E f E h) were rederived. OK.
- Round 1133 (R261): the status line and the registry row state the original, false balancing; the correction of
  run 63 is carried by the bracketed annotation in the proof file, the registry notes at lines 662, 663 and round
  1137. The repaired construction (copy variables, k = s + 2N + 1) and the repaired range
  C(k,2) + N(k - 4) <= e < t(m, k-1) were re-read as a referee of the auditor's own text: forcing c = z through the
  two added clauses, m >= k + 2N, deg(v_i) >= m - 4 and the non-transitivity witness were rederived. OK.
- Round 1147 ('the first candidate pair that survives every filter') is superseded by round 1149 (F152, from audit
  run 65); the log keeps both lines in order, which is the right form for a log. OK.
- Round 1150 (triangle statistic): the standard deviation m^2 sqrt(p^5 (1 - p) / 2) is the leading term of
  Var = C(m,3)(p^3 - p^6) + 12 C(m,4)(p^5 - p^6) (pairs of triangles sharing an edge); at m = 100, p = 1/2 the exact
  value is 867.7 against 883.9. OK. The lemma built on it stays a heuristic (run 65 notes).
- No GAP, no ERROR, no MINOR in this slice.

### New independent checks (the two items left 'for a later pass' by AUDIT_SLICE_FUNCTIONS_CLAUDE.md, and the table
of round 1147 from the definition)

    python3 audits/scripts/audit_routeB_r1129_r1130_lw1_bp1.py lw1      (2 s)
      Lemma LW1 (i), (ii): the protocol was implemented from the statement (Alice sends |x_L|, Bob one bit) and run
      on every pair x, y in {0,1}^n with |x| > |y|, and for |x| = |y|, x != y on every possible first answer i,
      n = 2..8: always returns j with x_j = 1, y_j = 0; maximal number of bits 2, 4, 5, 7, 7, 8, 9
      ((log2 n + 1)^2 = 4.0 .. 16.0). Random pairs: n = 64: 27 bits; n = 257: 44; n = 1000: 60
      ((log2 n + 1)^2 = 49.0, 81.1, 120.2).
    python3 audits/scripts/audit_routeB_r1129_r1130_lw1_bp1.py bp1      (0.1 s)
      Lemma BP1, exact planted model by enumeration of all (K, extra edges); u, v, w, z = 0, 1, 2, 3:
      m k e | P(uv, wz present, uw absent) | P(error of the replacement) | lower bound of the proof | q^2 (1 - q)
      5 3 5 | 0.10952 | 0.19048 |  0.00476 | 0.05831
      6 3 6 | 0.08182 | 0.12636 |  0.01636 | 0.04688
      6 3 8 | 0.13258 | 0.24773 |  0.04242 | 0.10127
      6 4 9 | 0.11429 | 0.23810 | -0.01429 | 0.07407
      7 3 7 | 0.06340 | 0.09094 |  0.01961 | 0.03841
      (lower bound of the proof = (1 - 3k(k-1)/(m(m-1))) e'(e'-1)(N'-e')/(N'(N'-1)(N'-2)); it holds in all five
      cases, the exact error is 4 to 40 times larger at these sizes because pairs inside K also contribute.)
    python3 audits/scripts/audit_routeB_r1147_tseitin_karp.py           (0.1 s)
      Karp graphs of Tseitin systems built from the definition (charge 0 everywhere / charge 1 at one vertex):
      K4:       m 16, edges 48 / 48,   degree 6 / 6,   triangles 32 / 32,     C4 60 / 60,       K4 8 / 0,         omega 4 / 3
      K3,3:     m 24, edges 168 / 168, degree 14 / 14, triangles 416 / 416,   C4 3834 / 3834,   K4 336 / 336,     omega 6 / 5
      Petersen: m 40, edges 600 / 600, degree 30 / 30, triangles 4320 / 4320, C4 93270 / 93270, K4 16000 / 16000, omega 10 / 9
      identical to the table of proofs/MILESTONE_B_FILTERS_CLAUDE.md Section 6 (the script of experiments/s40 was
      not read). The WL columns were not recomputed.

NOT reproduced: the SAT minimisations of rounds 1127, 1140 (round 1127 was reproduced in run 62), the Tribes
computations and Monte Carlo runs of rounds 1137, 1138, the simulations of rounds 1143, 1146, 1150, the WL
computations of round 1147, the notes of the other surface (ChatGPT commits) and of pequalnp, all literature
statements (CKR, Goos-Pitassi, Pitassi-Robere, Rossman, O'Donnell-Wimmer, Kardes, Andrades, GGKS).

### Verdict of pass 10

second AI audit: no gap found. No text changed in this pass; no entry in the shared files.

Next slice: from '## Round 1151' (line 2445).

## Audit pass 11 (run 190, 2026-12-13): rounds 1151 to 1164 (lines 2445 to 2500)

Audited text: same blob as pass 10. Topic lines and self-critiques of rounds 1151 to 1164 read completely (end of
queue item 57 and all of item 58: per-step slice barrier, band and strip simulation, the size-deficit barrier,
symmetric-NOT circuits, the false converse of Lemma ASM, statistic cells, band hardness of CLIQUE, the CLIQUE
analogue of the hyperplane witness).

Covered by AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (runs 66, 67 and later; not redone): Lemmas PN, SLS, F154; SAND,
BB2, ASM, SLS-b; Theorem BAND / R262 (constant 2^(g+1) corrected in run 66); Lemma RL (repaired in run 67), SLB /
R263, PAD, CNT (repaired in run 67), F155; DEG, F156; Theorem SNC / R264; Theorem CF / R265, F157; Theorem MSC,
DSL, SL-DEG; Lemma BR / R266; Lemmas WB, IMP, FI, UNB, TR, F158, C1151, C1152, C1159, C1162.

### Findings

- Sections 11, 12, 17, 18 of proofs/MILESTONE_B_FILTERS_CLAUDE.md (the statements the status lines of rounds
  1152, 1153, 1158, 1159 summarise) were read again line by line as a referee and rederived:
  Lemma SAND; Lemma ASM (the partition formula is correct on every weight; a sorted chain of L thresholds is
  inverted with ceil(log2(L + 1)) NOT gates); Corollary (a) (n/b <= m/(C (log m)^4.5) gives b >= C' m (log m)^4.5
  with n = C(m,2)); Theorem BAND (slices w+1..t: for f(v) = 0 the indices j in v give G(v|_{j <- 1}) = G(v) = 0, at
  most n - |v| < n - w arguments are 1, whatever the values outside the band; slice w: the n - w raised points lie
  on slice w + 1 <= t; size sum_i n^i <= (n + 1)^(t - w)); Theorem SNC (a) (a symmetric function that is monotone
  in x on a weight interval is nondecreasing in the weight: compare x subset y; recursion
  |S_i| <= 2 |S_{i-1}| + 1); Theorem CF (3) (n + 1 > 2^t n1 weights force a band of n1 + 1 weights starting at
  a <= n2). OK.
- Round 1155: the exponent 1/6 of R263 is the Alon-Boppana / Tardos-type bound for a function in P, replaced by
  1/3 in round 1157 (citation read by the author only through another paper, as the log itself says); the width
  arithmetic (ASM needs b about 2r for log2(n/r) NOT gates) was rederived. OK.
- Round 1160, Lemma DSL: on a labelled degree-sequence slice NOT x_{uv} = [the other pairs at u carry >= d_u ones].
  OK.
- No GAP, no ERROR, no MINOR in this slice.

### New independent checks (statements only; experiments/s41 not read)

    python3 audits/scripts/audit_routeB_r1152_r1158_band.py band      (1 s)
      n = 6, 150 random monotone f. D_v taken as (1) the genuine Berkowitz circuit of the full minterm expansion of
      f, (2) the pointwise minimal sandwich function, (3) the maximal one, (4) a random monotone sandwich function.
      Lemma SAND: 1050 genuine Berkowitz circuits checked, all monotone sandwiches
      Theorem BAND, D_v = berkowitz: 3150 bands, 0 failures
      Theorem BAND, D_v = minimal  : 3150 bands, 0 failures
      Theorem BAND, D_v = maximal  : 3150 bands, 0 failures
      Theorem BAND, D_v = random   : 3150 bands, 0 failures
      (failure = disagreement with f on some slice of the band, or non-monotone). The author's run used random
      sandwich functions at n = 8; the genuine Berkowitz circuits and the two extreme families are new.
    python3 audits/scripts/audit_routeB_r1152_r1158_band.py snc       (0.3 s)
      random symmetric-NOT skeletons (q_i a threshold in the weight, nonincreasing threshold in every z_j),
      300 trials each: max breakpoints for t = 1..6: n = 20: 1, 3, 5, 7, 8, 9; n = 200: 1, 3, 6, 8, 10, 13; never
      above 2^t - 1 (the author reports 13 versus 63 at n = 200, t = 6: same value).

NOT reproduced: the switch search of round 1151, the gluing experiments of rounds 1152, 1153 (BB2), the
adversarial computation of Lemma RL, the small cases of Lemma CNT, the convexity tests of Theorem MSC, the checks
of Lemma BR, the simulations of rounds 1162 to 1164, the ChatGPT notes these rounds build on (round 1162 takes the
hyperplane witness 'as correct' by instruction of the owner), all literature (Fischer, Beals-Nishino-Tanaka,
Kardes, de Rezende-Vinyals, CKR).

### Verdict of pass 11

second AI audit: no gap found. No text changed in this pass; no entry in the shared files.

Next slice: from '## Round 1165 (item 59, round 1/10)' (line 2501).

## Audit pass 12 (run 190, 2026-12-13): rounds 1165 to 1174 (lines 2501 to 2540)

Audited text: same blob as pass 10. Topic lines and self-critiques of rounds 1165 to 1174 read completely (queue
item 59: the giant-part CLIQUE witness against single probes, codegree and local statistics, the sprinkling
composition, host domination, clique-count and pattern-count tests).

Covered by AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, passes of runs 68 and 69 (not redone): Lemma SP, Claim GR, Lemma
GR-dense, Theorem SPR-CW / R267, Lemmas ID, NP, MED, CD, F159, ALPHA, COMP, KC, Theorem CC / R268 (GAP repaired in
run 69 by auditor Lemma UE and Theorem CC'), Lemma PC, Conjecture PC (ERROR found in run 69: chromatic number).
The status lines of rounds 1173 and 1174 state R268 and the pattern corollary in their original form (O(log L / n);
'only K_k-involving tests'); the corrections are in the proof file and in later rounds of the log. Not a new finding.

### Findings

- Witness definitions (Sections 22, 23), Lemma CD (28), Lemma COMP (30), Lemma PC (33) of
  proofs/MILESTONE_B_FILTERS_CLAUDE.md read again line by line. Codegree levels of Lemma CD rederived for both
  witnesses, including the giant-small host edges that the text does not mention (codegree
  (1 - alpha)(1 - 1/(k-2)) m p^2, below that of e, so e sits strictly inside the host range when
  2(1 - alpha)/(k - 2) <= alpha). OK.
- Lemma PC: MINOR. The table is Monte Carlo (6 hosts x 400 pairs) and was not re-run in run 69. The ratios C_P
  were computed exactly at first order from the definition (uniform average over host pairs): all 15 values agree
  with the table within 0.022; the triangle ratio at m = 100, k = 6, alpha = 0.5 is 1.048, so 'at most 1.04' in
  the status line of round 1174 is a sampling value, not a bound. One bracketed annotation written into Section 33
  of the proof file. Nothing depends on it (Lemma KC gives < 3 for cliques).
- No GAP, no ERROR.

### Test

    python3 audits/scripts/audit_routeB_r1174_pattern_ratios.py      (0.3 s)
      m = 100, k = 6, alpha = 0.5, p = 0.6: P3 0.686 (reported 0.68), triangle 1.048 (1.04), C4 0.467 (0.47),
                                           diamond 0.794 (0.78), K13 0.441 (0.44)
      m = 100, k = 8, alpha = 0.5, p = 0.6: 0.658 (0.66), 0.928 (0.95), 0.464 (0.47), 0.672 (0.69), 0.402 (0.41)
      m = 150, k = 6, alpha = 0.6, p = 0.6: 0.577 (0.58), 1.000 (1.02), 0.352 (0.36), 0.646 (0.65), 0.293 (0.30)
      (part sizes rounded to integers: 50 + 13, 13, 12, 12; 50 + 9, 9, 8, 8, 8, 8; 90 + 15 x 4. Hand check of the
      triangle value: giant-internal 50 p^2, giant-small 37.5 p^2 (2500 pairs), small-small 75 p^2 (937.5 pairs),
      ratio 1.048 with ideal part sizes.)

NOT reproduced: the Beta-integral bound and the dense-probe numerics of rounds 1165, 1166, the McDiarmid numerics
of round 1167, the batteries of rounds 1169 to 1172 (round 1169 was reproduced in run 69), the sprinkle ratios of
round 1173, the ChatGPT theorems these rounds transfer (taken as correct by instruction of the owner), literature.

### Verdict of pass 12

second AI audit: no gap found; one MINOR (exact values next to the Monte Carlo table of Lemma PC, annotated in
proofs/MILESTONE_B_FILTERS_CLAUDE.md). No entry in the shared files.

Next slice: from '## Round 1175 (item 60, round 1/10)' (line 2541).

## Audit pass 13 (run 191, 2026-12-13): rounds 1175 to 1194 (lines 2541 to 2620)

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md blob 06bfe49bef as left by run 190 (HEAD 64656bf), before the notes of
this pass. Topic lines and self-critiques of rounds 1175 to 1194 read completely (queue items 60 and 61: host
domination on the giant-part CLIQUE witness, its refutation by a degree-gated codegree test, the sparse-part witness
SPW and its local, count and probe layers).

Covered by AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, passes of runs 69 to 72 (not redone): R269 (Theorem MS), Lemmas HYB, RC,
F160, F161, CF-sparse, LR, SC, F163, GATE, BR / R270, UBP / R271, SPARSE / R272, SF / R273 (OPEN GAP for petal pairs
inside the core), CT60, JH / R274, LCT / R275 / F165, GRAM / R276, DOM / R277, UNI / R278, HD / R279, SP2 / R280,
MS2 / R281. Status lines that state a result in its original form: round 1181 (size cap n^(Theta(log log log n)) from
R270: ERROR found in run 70, withdrawn by the author in round 1183), round 1182 ((*)_s: GAP of run 70), round 1185
(R274 constant: repaired in run 71), round 1187 (R276 (b): restriction to adjacent parts, run 71), round 1191 (R280:
constant 4 by auditor Lemma PM, run 72). Not new findings.

New in this pass: the two computations that run 72 read without re-running (Sections 52 and 53 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md, rounds 1193 and 1194), re-done with independent implementations, and
Conjecture DC, which no earlier pass examined.

### Findings

- Round 1193 / Section 52 (R275-type test on SPW): MINOR. The author's script counts, per sample, the planted pairs
  vu' with codeg(v, u') >= theta2, and skips the samples with deg v + 1 >= theta. The test
  g = [deg v >= theta] OR OR_u (x_vu AND [codeg(v, u) >= theta2]) has two more flip types: (B) deg v = theta - 1
  (all |a| - 1 planted pairs at v flip the degree gate); (C) a present edge vu with codeg(v, u) = theta2 - 1 and u
  adjacent to u'. First order of (B): Pr[deg v = theta - 1 | v in a] = 1/(Delta (1 - w_a) rho m) for theta in the
  degree range, times Pr[e at v | v in a] = 2/(w_a m), times Pr[v in a] = w_a: n * discrepancy =
  1/(Delta (1 - w_a) rho) = 14.29. Measured below: 12.2, 13.3, 14.4 (B) and 3.5, 3.6, 4.4 (C) at m = 500, 1000, 2000.
  So 'exactly zero' is the value of one branch; the discrepancy of g on SPW is Theta(1/n) (the single-probe scale of
  R280). The claim 'planted codegrees never exceed the largest present-edge codegree at v' holds in 1100 of 1100
  independent samples, and the comparison with the giant-part witness (209, 488, linear in m) is unaffected.
  Annotated in both proof files.
- Round 1194 / Section 53, the search: OK. Reproduced by an exact implementation with a different method (label
  classes under permutations of the dense parts, rational arithmetic): 13552 patterns, 1 with host density 0 and
  planted density > 0, maxima 7/3 and 18/35. (The pattern attaining 18/35 printed by the author's script differs from
  mine: ties.) At q = 4 exactly 10 patterns have ratio > 1, all with a K_4 inside N(u).
- Round 1194 / Section 53, Conjecture DC: ERROR in the statement of a conjecture (first clause false; nothing proved
  depends on it). Counterexample family for every q >= 2: R_q = K_(q-2) joined to the 5-cycle u x1 x2 x3 x4, v
  adjacent to K, x1, x3, x4. N(u) = K + {x1, x4} is (q - 1)-colourable, nothing within distance 1 of u forces all q
  dense parts, and t_R(planted)/t_R(host) = (1 - w_a)/w_a + 2 q (eps/p)^q > 1 for all w_a < 1/2 (hand proof in the
  Auditor revision of run 191 of proofs/MILESTONE_B_FILTERS_CLAUDE.md; exact brute force for q = 2..6 below). The
  pattern has q + 2 extras, outside the author's search at q = 4, 6. For q = 2 the search with 4 extras itself gives
  132 violating patterns with N(u) independent at the author's parameters (w_a = 0.3, eps = p/2): odd cycles through
  u. For q = 3 the 5-wheel with u on the rim is a second example (ratio > 1 for w_a <= 0.2). The mechanism is the one
  that refuted Conjecture PC in run 69 (chromatic number, not clique number: C_5 join K_(k-3)).
  Not contradicted: the clause e(R) >= C(q, 2) and the cost reading. Auditor variant DC' (R - v not q-colourable,
  hence e(R) >= C(q + 1, 2) through a (q + 1)-critical subgraph of minimum degree >= q): 0 exceptions among all
  violating patterns with 4 extras for q = 2, 3, 4 and ten parameter sets. DC' is NOT proved.
- No GAP in a proved statement.

### Tests

    python3 audits/scripts/audit_routeB_r1194_dense_core.py            (16 s)
    r = 4: 13552 connected rooted patterns (connectivity counted with vu), 52 planted label classes, 151 host label
        classes
    --- (1) Section 53 reproduced exactly
    q=4 wa=3/10 eps=1/4 p=3/5: host density 0 and planted > 0: 1; max finite ratio 7/3 = 2.3333 at [(0, 2), (0, 3), (0,
        4), (1, 2), (1, 3), (1, 4), (1, 5), (2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5)]; patterns with ratio > 1: 10,
        chromatic number of R[N(u)]: {4: 10}
    q=4 wa=3/10 eps=3/10 p=3/5: host density 0 and planted > 0: 1; max finite ratio 7/3 = 2.3333 at [(0, 2), (0, 3), (0,
        4), (1, 2), (1, 3), (1, 4), (1, 5), (2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5)]; patterns with ratio > 1: 10,
        chromatic number of R[N(u)]: {4: 10}
    q=6 wa=3/10 eps=3/10 p=7/10: host density 0 and planted > 0: 0; max finite ratio 18/35 = 0.5143 at [(0, 2), (0, 3),
        (0, 4), (0, 5), (1, 2)]; patterns with ratio > 1: 0, chromatic number of R[N(u)]: {}
    --- (2) Conjecture DC for other (q, wa), eps <= p/2: violators with chi(R[N(u)]) < q
    q=2 wa=3/10 eps=3/10 p=3/5: max ratio 13.2222; ratio > 1: 2682; of these with chi(R[N(u)]) < q: 132; with R - v
        q-colourable (auditor variant DC' fails): 0 (labels of N(u) not even forced by the whole pattern to use all q parts:
        108);
          fewest edges: 6 edges, ratio 91/72 = 1.2639, edges [(0, 4), (1, 4), (1, 5), (2, 3), (2, 5), (3, 4)],
        chi(R[N(u)]) = 1, forced by the whole pattern: False
          largest ratio: 3.3333, 8 edges, edges [(0, 2), (0, 3), (0, 5), (1, 2), (1, 3), (2, 4), (3, 5), (4, 5)],
        chi(R[N(u)]) = 1
    q=2 wa=1/5 eps=3/10 p=3/5: max ratio 64.0000; ratio > 1: 2952; of these with chi(R[N(u)]) < q: 180; with R - v
        q-colourable (auditor variant DC' fails): 0 (labels of N(u) not even forced by the whole pattern to use all q parts:
        144);
          fewest edges: 5 edges, ratio 24/19 = 1.2632, edges [(1, 4), (1, 5), (2, 3), (2, 5), (3, 4)], chi(R[N(u)]) = 1,
        forced by the whole pattern: False
          largest ratio: 5.0000, 8 edges, edges [(0, 2), (0, 3), (0, 5), (1, 2), (1, 3), (2, 4), (3, 5), (4, 5)],
        chi(R[N(u)]) = 1
    q=2 wa=1/10 eps=1/4 p=3/5: max ratio 1049.7600; ratio > 1: 2952; of these with chi(R[N(u)]) < q: 180; with R - v
        q-colourable (auditor variant DC' fails): 0 (labels of N(u) not even forced by the whole pattern to use all q parts:
        144);
          fewest edges: 5 edges, ratio 1122/457 = 2.4551, edges [(1, 4), (1, 5), (2, 3), (2, 5), (3, 4)], chi(R[N(u)]) =
        1, forced by the whole pattern: False
          largest ratio: 9.6944, 8 edges, edges [(0, 2), (0, 3), (0, 5), (1, 2), (1, 3), (2, 4), (3, 5), (4, 5)],
        chi(R[N(u)]) = 1
    q=3 wa=3/10 eps=3/10 p=3/5: max ratio 7.2593; ratio > 1: 546; of these with chi(R[N(u)]) < q: 0; with R - v
        q-colourable (auditor variant DC' fails): 0
    q=3 wa=1/5 eps=3/10 p=3/5: max ratio 21.3333; ratio > 1: 658; of these with chi(R[N(u)]) < q: 0; with R - v
        q-colourable (auditor variant DC' fails): 0
    q=3 wa=1/10 eps=1/4 p=3/5: max ratio 155.5200; ratio > 1: 666; of these with chi(R[N(u)]) < q: 0; with R - v
        q-colourable (auditor variant DC' fails): 0
    q=3 wa=1/20 eps=3/10 p=3/5: max ratio 481.3333; ratio > 1: 666; of these with chi(R[N(u)]) < q: 0; with R - v
        q-colourable (auditor variant DC' fails): 0
    q=4 wa=1/5 eps=3/10 p=3/5: max ratio 4.0000; ratio > 1: 14; of these with chi(R[N(u)]) < q: 0; with R - v
        q-colourable (auditor variant DC' fails): 0
    q=4 wa=1/10 eps=3/10 p=3/5: max ratio 9.0000; ratio > 1: 15; of these with chi(R[N(u)]) < q: 0; with R - v
        q-colourable (auditor variant DC' fails): 0
    q=4 wa=1/20 eps=1/10 p=3/5: max ratio 19.0000; ratio > 1: 15; of these with chi(R[N(u)]) < q: 0; with R - v
        q-colourable (auditor variant DC' fails): 0
    q=5 wa=1/20 eps=3/10 p=3/5: max ratio 0.6250; ratio > 1: 0; of these with chi(R[N(u)]) < q: 0; with R - v
        q-colourable (auditor variant DC' fails): 0
    --- (3) hand example (q = 2): u ~ x1, x2; path x1 - y - z - x2; v ~ y, z.  Closed form w^2 p^2 / (wa (wa eps^2 + w
        p^2))
       wa=3/10 eps=3/10 p=3/5: exact ratio 49/51 = 0.9608; closed form 0.9608; chi(R[N(u)]) = 1
       wa=1/5 eps=3/10 p=3/5: exact ratio 16/9 = 1.7778; closed form 1.7778; chi(R[N(u)]) = 1
       wa=1/5 eps=1/10 p=3/5: exact ratio 144/73 = 1.9726; closed form 1.9726; chi(R[N(u)]) = 1

    python3 audits/scripts/audit_routeB_r1194_dense_core.py 0 join     (0.3 s; brute force over all labellings)
    q=2 (4 extras, 8 edges, C(q,2) = 1) wa=3/10 eps=3/10 p=3/5: planted/host = 10/3 = 3.3333; formula 3.3333; equal:
        True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 1
    q=2 (4 extras, 8 edges, C(q,2) = 1) wa=3/10 eps=1/10 p=7/10: planted/host = 355/147 = 2.4150; formula 2.4150; equal:
        True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 1
    q=2 (4 extras, 8 edges, C(q,2) = 1) wa=9/20 eps=1/4 p=3/5: planted/host = 23/12 = 1.9167; formula 1.9167; equal:
        True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 1
    q=3 (5 extras, 14 edges, C(q,2) = 3) wa=3/10 eps=3/10 p=3/5: planted/host = 37/12 = 3.0833; formula 3.0833; equal:
        True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 2
    q=3 (5 extras, 14 edges, C(q,2) = 3) wa=3/10 eps=1/10 p=7/10: planted/host = 2419/1029 = 2.3508; formula 2.3508;
        equal: True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 2
    q=3 (5 extras, 14 edges, C(q,2) = 3) wa=9/20 eps=1/4 p=3/5: planted/host = 53/32 = 1.6562; formula 1.6562; equal:
        True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 2
    q=4 (6 extras, 21 edges, C(q,2) = 6) wa=3/10 eps=3/10 p=3/5: planted/host = 17/6 = 2.8333; formula 2.8333; equal:
        True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 3
    q=4 (6 extras, 21 edges, C(q,2) = 6) wa=3/10 eps=1/10 p=7/10: planted/host = 16831/7203 = 2.3367; formula 2.3367;
        equal: True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 3
    q=4 (6 extras, 21 edges, C(q,2) = 6) wa=9/20 eps=1/4 p=3/5: planted/host = 3793/2592 = 1.4633; formula 1.4633; equal:
        True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 3
    q=5 (7 extras, 29 edges, C(q,2) = 10) wa=3/10 eps=3/10 p=3/5: planted/host = 127/48 = 2.6458; formula 2.6458; equal:
        True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 4
    q=5 (7 extras, 29 edges, C(q,2) = 10) wa=3/10 eps=1/10 p=7/10: planted/host = 117679/50421 = 2.3339; formula 2.3339;
        equal: True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 4
    q=5 (7 extras, 29 edges, C(q,2) = 10) wa=9/20 eps=1/4 p=3/5: planted/host = 167689/124416 = 1.3478; formula 1.3478;
        equal: True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 4
    q=6 (8 extras, 38 edges, C(q,2) = 15) wa=3/10 eps=3/10 p=3/5: planted/host = 121/48 = 2.5208; formula 2.5208; equal:
        True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 5
    q=6 (8 extras, 38 edges, C(q,2) = 15) wa=3/10 eps=1/10 p=7/10: planted/host = 823579/352947 = 2.3334; formula 2.3334;
        equal: True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 5
    q=6 (8 extras, 38 edges, C(q,2) = 15) wa=9/20 eps=1/4 p=3/5: planted/host = 319753/248832 = 1.2850; formula 1.2850;
        equal: True; N(u) = K_(q-2) joined to two non-adjacent vertices, chi = 5

    python3 audits/scripts/audit_routeB_r1194_dense_core.py 5 wheel    (0.1 s)
    q=3 5-wheel, u on the rim, v isolated, 10 edges: wa=3/10 eps=3/10 p=3/5: planted/host = 0.6169; chi(R[N(u)]) = 2; R -
        v 3-colourable: False
    q=3 5-wheel, u on the rim, v isolated, 10 edges: wa=1/5 eps=3/10 p=3/5: planted/host = 0.9462; chi(R[N(u)]) = 2; R -
        v 3-colourable: False
    q=3 5-wheel, u on the rim, v isolated, 10 edges: wa=1/10 eps=1/4 p=3/5: planted/host = 1.9686; chi(R[N(u)]) = 2; R -
        v 3-colourable: False
    q=3 5-wheel, u on the rim, v isolated, 10 edges: wa=1/20 eps=1/10 p=3/5: planted/host = 4.5992; chi(R[N(u)]) = 2; R -
        v 3-colourable: False
    q=3 5-wheel, u on the rim, v ~ one rim vertex, 11 edges: wa=3/10 eps=3/10 p=3/5: planted/host = 0.6302; chi(R[N(u)])
        = 2; R - v 3-colourable: False
    q=3 5-wheel, u on the rim, v ~ one rim vertex, 11 edges: wa=1/5 eps=3/10 p=3/5: planted/host = 1.0270; chi(R[N(u)]) =
        2; R - v 3-colourable: False
    q=3 5-wheel, u on the rim, v ~ one rim vertex, 11 edges: wa=1/10 eps=1/4 p=3/5: planted/host = 2.3796; chi(R[N(u)]) =
        2; R - v 3-colourable: False
    q=3 5-wheel, u on the rim, v ~ one rim vertex, 11 edges: wa=1/20 eps=1/10 p=3/5: planted/host = 6.0563; chi(R[N(u)])
        = 2; R - v 3-colourable: False
    q=3 5-wheel, u on the rim, v ~ hub, 11 edges: wa=3/10 eps=3/10 p=3/5: planted/host = 0.7722; chi(R[N(u)]) = 2; R - v
        3-colourable: False
    q=3 5-wheel, u on the rim, v ~ hub, 11 edges: wa=1/5 eps=3/10 p=3/5: planted/host = 1.2055; chi(R[N(u)]) = 2; R - v
        3-colourable: False
    q=3 5-wheel, u on the rim, v ~ hub, 11 edges: wa=1/10 eps=1/4 p=3/5: planted/host = 2.3809; chi(R[N(u)]) = 2; R - v
        3-colourable: False
    q=3 5-wheel, u on the rim, v ~ hub, 11 edges: wa=1/20 eps=1/10 p=3/5: planted/host = 4.7587; chi(R[N(u)]) = 2; R - v
        3-colourable: False

    python3 audits/scripts/audit_routeB_r1193_full_discrepancy.py M T      (numpy; 1 s, 2 s, 10 s)
    M = 500, T = 600:  samples with a planted codegree >= max present-edge codegree: 0; (A) 0.00; (B) central window
                       12.22; (C) averaged over theta2 3.45; maxima over the grid (noisy): (B) 18.25, (C) 7.69
    M = 1000, T = 300: 0; (A) 0.00; (B) 13.26; (C) 3.63; maxima (B) 27.20, (C) 8.94
    M = 2000, T = 200: 0; (A) 0.00; (B) 14.42; (C) 4.39; maxima (B) 50.36, (C) 16.12
    (first-order prediction for (B): 14.29. The grid maxima are maxima of noisy estimates, one sample contributing
    m/T, and are not evidence of growth; the window averages are the unbiased figures.)

NOT reproduced: experiments r1178 to r1181, r1186, r1187, r1189 (numpy simulations and searches; r1188 was re-run in
run 71), the giant-part half of r1193, the ChatGPT theorems these rounds transfer, literature. The (B) and (C) terms
were not computed for the giant-part witness (first order: also O(1)). DC' was tested only on patterns with 4 extras.

### Verdict of pass 13

second AI audit: no gap found in the proved statements of rounds 1175 to 1194 (beyond the findings of runs 69 to 72);
one MINOR (round 1193: 'zero discrepancy' is one branch, the total is Theta(1/n)); Conjecture DC (round 1194) is
false as stated (counterexample family), annotated in proofs/MILESTONE_B_FILTERS_CLAUDE.md and in the status log, with
entries in AUDIT.md and CHANGELOG.md. OPEN_PROBLEMS.md (notes of rounds 1193, 1194) and proofs/JOINT_MILESTONE_B.md
(round 1194) still carry the original wording: for the research session to restate.

Next slice: from '## Round 1195 (item 62, round 1/10)' (line 2621).

## Audit pass 14 (run 191, 2026-12-13): rounds 1195 to 1204 (lines 2621 to 2660)

Audited text: same blob as pass 13 (06bfe49bef), topic lines and self-critiques of rounds 1195 to 1204 read
completely (queue item 62: DNFs on SPW, the label-revealing obstruction, the vertex-transitive witness VTW).

Covered by AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, passes of runs 72 and 73 (not redone): DNF-SPW / R282 (read only in
run 72), LAM / R283, GRP / R284, REC / R285 (OPEN GAP), ADD / R286 (ERROR, counterexample E1), F166, F167, C1201, the
twin lemma of Section 61. Rounds 1198, 1199 and the closing line of round 1204 state R285 and R286 in their original
form; they are withdrawn in round 1207 and by the registry note of run 73. Not new findings.

New in this pass: the computations of rounds 1202 and 1203, which run 73 could not re-run (no numpy then; six quoted
circulants only).

### Findings

- Round 1202 / Section 61 (exhaustive circulant search, n <= 22): OK. Independent implementation (bitmasks, own clique
  routine, no networkx): 285 K_k-saturated circulants with clique number >= 3, 34 with codegree margin >= 0, 12 with
  both margins >= 0, as reported. The 12 are four connection sets at n = 17 (k = 7), three at n = 18 (k = 7) and
  five at n = 22 (k = 9; not mentioned in the text). No host with n <= 22 has a strictly positive codegree margin.
  Counts are of connection sets, not of isomorphism classes (the four sets at n = 17 are multiples of one another).
- Round 1203 / Section 62 (optimised codegree test on VTW blow-ups): MINOR, same omission as in round 1193. The
  reported n * discrepancy 0.52 to 0.72 'decreasing in m' counts planted pairs vu' with codeg(v, u') >= theta2
  (reproduced: 0.76, 0.57, 0.55, 0.47). Not counted: u' adjacent to a present neighbour u of v with codeg(v, u) =
  theta2 - 1. That term is about 2.4 (C_18) and 3.5 (C_13) averaged over the central range of theta2, the same at
  both sizes. Total about 3 to 4, constant in m: Theta(1/n). Conclusion (no R275 mechanism at margin 0) unchanged.
  Annotated in both proof files.
- Round 1204 / Section 63: the three quoted hosts (n = 31, 33, 35) recomputed: k = 6, 7, 8, saturated, margins
  (1, 0), (1, 3), (3, 12), as reported. The random search itself (400 tries per n) was not re-run.
- No GAP, no ERROR.

### Tests

    python3 audits/scripts/audit_routeB_r1202_r1203_vtw.py search       (0.5 s)
    K_k-saturated circulants C_n(S), 7 <= n <= 22, clique number >= 3: 285; codegree margin >= 0: 34; both margins
        >= 0: 12   (reported: 285, 34, 12)
    both margins >= 0: (17, [1,2,3,4,5,8], 7, 0, 0), (17, [1,2,4,6,7,8], 7, 0, 0), (17, [1,3,4,5,6,7], 7, 0, 0),
        (17, [2,3,5,6,7,8], 7, 0, 0), (18, [1,2,4,5,6,7,9], 7, 0, 1), (18, [1,2,5,6,7,8,9], 7, 0, 1),
        (18, [1,4,5,6,7,8,9], 7, 0, 1), (22, [1,2,3,4,5,6,7,10,11], 9, 0, 1), (22, [1,2,3,4,5,8,9,10,11], 9, 0, 1),
        (22, [1,2,4,5,6,7,8,9,11], 9, 0, 1), (22, [1,3,4,6,7,8,9,10,11], 9, 0, 1), (22, [2,3,5,6,7,8,9,10,11], 9, 0, 1)
    largest k among hosts with codegree margin >= 0: 9 ; strictly positive codegree margin: []
      C_17([1,2,3,4,5,8]): k = 7, saturated True, codegree margin 0, triangle margin 0
      C_18([1,2,4,5,6,7,9]): k = 7, saturated True, codegree margin 0, triangle margin 1
      C_13([1,2,3,5]): k = 5, saturated True, codegree margin 0, triangle margin -2
      C_31([1,2,3,4,6,8,12,14,15]): k = 6, saturated True, codegree margin 1, triangle margin 0
      C_33([2,3,4,6,7,10,11,12,14,16]): k = 7, saturated True, codegree margin 1, triangle margin 3
      C_35([2,5,6,7,8,9,11,13,15,16,17]): k = 8, saturated True, codegree margin 3, triangle margin 12

    python3 audits/scripts/audit_routeB_r1202_r1203_vtw.py stress 300   (numpy; 16 s)
    C_18, B = 40 (m = 720):   max over theta2 of n * disc: (A) only 0.764; (A) + (C) 6.141; (C) central average 2.411
    C_18, B = 80 (m = 1440):  (A) only 0.570; (A) + (C) 10.957; (C) central average 2.350
    C_13, B = 60 (m = 780):   (A) only 0.552; (A) + (C) 7.022;  (C) central average 3.518
    C_13, B = 120 (m = 1560): (A) only 0.466; (A) + (C) 11.216; (C) central average 3.535
    ((A) + (C) maxima are maxima of noisy estimates over about 100 to 250 thresholds, one sample contributing up to
    several units; the central averages are the unbiased figures.)

NOT reproduced: r1195, r1197, r1199 (DNF simulations on SPW), the random search r1204, literature. R282 has still
not been rederived independently (open item of run 72).

### Verdict of pass 14

second AI audit: no gap found (beyond the findings of runs 72 and 73); one MINOR (round 1203: the reported values
omit the raised-codegree flips; total Theta(1/n), not decreasing), annotated in both proof files. No entry in the
shared files for this pass.

Next slice: from '## Round 1205 (item 63, round 1/10)' (line 2661).

## Audit pass 15 (run 192, 2026-12-13): rounds 1205 to 1214 (lines 2661 to 2700)

Audited blob of proofs/STATUS_ROUTE_B_CLAUDE.md: 577314f92b (HEAD 12883ac); proofs/MILESTONE_B_FILTERS_CLAUDE.md blob
85ef0261a2, Sections 64 to 73. Queue item 63 (cyclotomic VTW hosts, R287 VLAM, Theorem CT63).

Covered by earlier passes on the proof file (not redone): Sections 64 to 69 recomputed and Section 70 (R287) rederived
in run 74 (no gap found, five MINOR, auditor Lemma CM); Sections 71 to 73 read and CT63 examined in run 75 (CT63 rests
on an unverified transfer of R268 / R269 and is vacuous for polylog-size hosts by auditor Proposition TT; bearing of
Section 71 false). Rounds 1212 to 1214 state the readings held before run 75; round 1222 accepts TT (F170).

New in this pass: the computations that runs 74 and 75 listed as not re-run (totals of Section 64, Sections 71, 73).

### Findings

- Round 1205 / Section 64, totals '224 K_k-saturated hosts; 64 with both margins >= 0' for 'p prime 13..97,
  d in {3, 4, 5, 6, 8}': MINOR. The author's script has a 480 s limit and stopped inside p = 97 (visible in its
  output: five of the six isomorphic hosts (97, 6) are listed). Complete census with the same conventions: 271 and 73;
  on the part reached by the script 224 and 64, exactly as reported. Missing good hosts: (97, 6, omit class 0) and
  eight connection sets at p = 97, d = 8 omitting two classes at distance 2 (k = 14, margins 4, 147). The k values
  {7, 8, 9, 10, 11, 12, 14, 15, 20} and the largest hosts are unchanged. Counts are of connection sets.
- Round 1212 / Section 71: (i) bearing already refuted (TT). (ii) MINOR: the script counts only planted pairs vu'
  whose own statistic reaches theta (condition 'Mx < th'), the omission of rounds 1193 and 1203. Simulated for the
  codegree test: type (A) 0.31 / 0.18 (reported 0.406 / 0.203, 60 samples); type (C) (vu' raises codeg of a present
  edge vu at theta - 1) 2.9 / 2.8; type (C') (planted pair ub inside N(v), not containing v) 2.9 / 2.8. Total about
  6, constant in m. (C') was missing from the auditor's own run 191 notes: C_18 total about 5, C_13 about 7 (not
  '3 to 4'); corrected by bracketed notes. (C) and (C') have equal expectation: in a regular host, deg - codeg - 1
  blobs are non-adjacent to v and adjacent to u, and as many adjacent to v and non-adjacent to u; each candidate is
  present with probability p. tri and twinco tests not re-simulated. Twin statistic: the 0.000 is exact only for a
  twin threshold strictly inside the codegree gap.
- Round 1213 / Section 72 (5-vertex constants): not re-run in this pass (run 75 examined CT63 only; the K_5 value
  1.0249 at p = 61 is confirmed here through the clique profile; the other 20 patterns are NOT confirmed).
- Round 1214 / Section 73: OK, all 15 constants and the best-class ratios reproduced exactly. MINOR (a) step factors
  at p = 61 are 1.0075 to 1.0305, not '1.02-1.03'; (b) 'p = 97 (the largest d = 6 host)': p = 109 is a selected d = 6
  host (Section 69) and was not computed; (c) (H1) of CT63 as written fails for t_j >= k_j - 1 (the text of Section
  73 says so in words). Full profiles in the tests below.
- No GAP, no ERROR.

### Tests

    gcc -O2 -o kr audits/scripts/audit_r1214_kr_profile.c ; ./kr 61 6 ; ./kr 89 4 ; ./kr 97 6 ; ./kr 109 6   (0.04, 0.02, 5, 16 s)
    C_(K_r), r = 3, 4, ...:
    p = 61 (k = 15):  1.0049 1.0124 1.0249 1.0451 1.0770 1.1267 1.2048 1.3315 1.5522 1.9943 3.2096 16.6154 inf
       best-class ratio 0.9762 0.9580 0.9479 0.9483 0.9625 0.9954 1.0560 1.1413 1.2856 1.5837 2.4086 11.6308
    p = 89 (k = 14):  0.9796 0.9596 0.9443 0.9362 0.9375 0.9486 0.9689 0.9984 1.0472 1.1672 1.6484 inf
       best-class ratio 0.9412 0.8907 0.8515 0.8244 0.8096 0.8056 0.8102 0.8227 0.8509 0.9373 1.3148
    p = 97 (k = 20):  0.9848 0.9725 0.9631 0.9573 0.9558 0.9599 0.9713 0.9921 1.0256 1.0759 1.1497 1.2572 1.4142
                      1.6434 1.9709 2.4929 8.5965 inf
       best-class ratio 0.9701 0.9428 0.9185 0.8979 0.8823 0.8730 0.8717 0.8804 0.9020 0.9404 1.0019 1.0970 1.2434
                      1.4616 1.7594 2.2333 6.3913
    p = 109 (k = 21): 1.0135 1.0206 1.0210 1.0148 1.0023 0.9840 0.9614 0.9365 0.9123 0.8924 0.8809 0.8830 0.9069
                      0.9673 1.0980 1.3988 2.3430 31.3125 inf
       best-class ratio 0.9740 0.9416 0.9039 0.8621 0.8176 0.7720 0.7269 0.6845 0.6468 0.6160 0.5942 0.5843 0.5903
                      0.6211 0.6972 0.8798 1.4633 20.5151
    copies of K_(k-2) in the common neighbourhood of the planted pair: 10, 99, 1, 12; of an edge: 0 (saturation and
    clique numbers 14, 13, 19, 20 confirmed). Codegrees by class as in run 74 (p = 61: planted 41, edges 42 41 41 39 41).

    gcc -O2 -o mc audits/scripts/audit_r1205_r1210_clique.c ; python3 audits/scripts/audit_r1205_census.py ./mc   (5 s)
    complete census, primes 13..97: saturated 271 ; both margins >= 0: 73
    without p = 97, d = 8 and without (97, 6, omit class 0): 224 64
    k values among good hosts: [7, 8, 9, 10, 11, 12, 14, 15, 20]

    python3 audits/scripts/audit_r1212_codeg_flips.py 200   (numpy; 11 s)
    H_61, B = 10 (m = 610):   (A) max over theta 0.305; (C) central average 2.941; (C') 2.937; (C) + (C') 5.878
    H_61, B = 20 (m = 1220):  (A) 0.183; (C) 2.838; (C') 2.809; (C) + (C') 5.647
    C_18, B = 40 (m = 720):   (A) 0.764; (C) 2.204; (C') 2.243; (C) + (C') 4.448
    C_18, B = 80 (m = 1440):  (A) 0.652; (C) 2.418; (C') 2.428; (C) + (C') 4.847
    C_13, B = 60 (m = 780):   (A) 0.536; (C) 3.329; (C') 3.449; (C) + (C') 6.778
    C_13, B = 120 (m = 1560): (A) 0.698; (C) 3.464; (C') 3.625; (C) + (C') 7.089

NOT reproduced: Section 72 beyond K_5 at p = 61; tri / twinco tests of Section 71; p = 233 (d = 4); literature.

### Verdict of pass 15

second AI audit: no gap found (beyond the findings of runs 74 and 75); three MINOR (truncated totals of round 1205;
omitted flip types in round 1212, with a correction of the auditor's run 191 figures; wording of round 1214),
annotated in both proof files. No entry in the shared files.

## Audit pass 16 (run 192, 2026-12-13): rounds 1215 to 1224 (lines 2701 to 2742)

Same blobs. Queue item 64 (DNFs on VTW: R288 VGRP, R289 JHV, R290 LW, R291 SFV, R292 DEC, R293 SPG; F169 to F171;
R294 BT). MILESTONE_B_FILTERS_CLAUDE.md Sections 74 to 83.

Covered by earlier passes on the proof file (not redone): run 75 (Sections 74 to 79: R291 (b) ERROR, repaired by
auditor Lemma SFV'; R290 (b) gap repaired; R292 (c) OPEN GAP; R288, R289 no gap found; Proposition TT), run 76
(Sections 80 to 85: R293 (a) to (c) no gap found, its consequence with R288 OPEN GAP; R294 no gap found, bearing
overstated). Check of the status text against those verdicts: round 1219 states R291 with the worst-case constant
1.2564 (false as stated; round 1221 item (3) records the audit); round 1220 states R292 without the open gap of (c);
rounds 1221 to 1224 carry F169, F170 (TT), the correction of round 1223 and the closing of item 64. The closing
summary of Section 83 lists the audit verdicts correctly. No new note needed in the status file.

New in this pass: replication of the random Cayley computations (Sections 82, 83), which run 76 only read.

### Findings

- Rounds 1223, 1224 / Sections 82, 83: OK. Independent code, other seeds, 12 hosts (N = 211, 251, 307): saturated
  fraction of non-edge differences 0 to 0.32 (author: 0 to 0.29), empty saturated class 3 of 12 (author 4 of 24);
  geometric means of saturated ratios K2 1.124, K3 1.188, K4 1.265 (author 1.082, 1.128, 1.194 on 16 hosts up to
  N = 401); uniform non-edge 1.028, 1.024, 1.000 (author 1.026, 1.023, 1.008); largest single K4 ratio 2.497 (2.030).
  Elevation of the saturated class grows with r, uniform planting flat: confirmed. One host (N = 211, seed 0) has a
  single saturated difference with ratios below 1, consistent with 'not every host'.
- No GAP, no ERROR, no MINOR.

### Tests

    python3 audits/scripts/audit_r1223_r1224_random_cayley.py ./mc   (10 s)
    N 211: omega 13, 12, 11, 12; saturated 1/46, 1/53, 2/48, 1/46
    N 251: omega 11, 10, 11, 10; saturated 19/60, 8/61, 0/58, 0/68
    N 307: omega 8, 9, 10, 14;   saturated 7/89, 2/90, 9/76, 0/62
    hosts 12, nonempty saturated class 9
    geometric means, saturated: K2 1.124 K3 1.188 K4 1.265 ; uniform non-edge: K2 1.028 K3 1.024 K4 1.000
    (the densities of the sampled connection sets range from 0.41 to 0.59, which explains the spread of omega)

NOT reproduced: r1215, r1216, r1219, r1222 (grouping simulations; run 75 has its own script for 1215 to 1219).

### Verdict of pass 16

second AI audit: no gap found (beyond the findings of runs 75 and 76). One bracketed confirmation note in Section 83.

Next slice: from '## Round 1225 (item 65, round 1/10)' (line 2743).

## Audit pass 17 (run 192, 2026-12-13): rounds 1225 to 1234 (lines 2743 to 2785)

Audited blob of proofs/STATUS_ROUTE_B_CLAUDE.md: 43276de3a1 (HEAD 00b43dc); proofs/MILESTONE_B_FILTERS_CLAUDE.md blob
b3eb81f291, Sections 84 to 94. Queue item 65 (planted-clique slices: R295 SLC, R296 HYB, R297 DPC, F172, C1228, R298 MM,
Proposition DM, C1229, R299 NOC, R300 RDOM, (SPR)).

Covered by earlier passes on the proof file (not redone): run 76 (Sections 80 to 85: SLC no gap found but target at the
wrong scale, Lemma EW; HYB conclusion ERROR), row 26c-42j (Sections 86 to 94: DPC, MM, NOC (a) to (c), RDOM no gap
found; DM exact for v = 3 only; R_3 not of lower order; joint (SPR) GAP closed by the marginal form). Check of the
status text: rounds 1225, 1226 are followed by the correction to round 1225 and by the addendum to round 1228 (EW,
F172); round 1230 does not mention the R_3 note (it is in Section 90); rounds 1233, 1234 state the marginal form.

New in this pass: Proposition DM beyond v = 3 (lead of row 26c-42j).

### Findings

- Round 1229 / Section 89, Proposition DM: OK, and upgraded from sketch to exact evaluation for v <= 5. Exact identity
  (injective maps): E S_F(Y) - E S_F(X) = (n)_v ( sum_U C(n - v, k - |U|)/C(n, k) p'^(f - e(F[U])) - p^f ). The U with
  |U| <= 2 cancel to lower order by the choice of p'; the leading term comes from |U| = 3 with e(F[U]) = 2 or 3:
  c_F = (1 - p)^2 sum_T ( p^(f-2) [e(T) = 2] + (1 + 2p) p^(f-3) [e(T) = 3] ). Exact rational arithmetic for the 29
  connected graphs on 3, 4, 5 vertices at p = 1/2, eight (n, k) points: ratio to k^3 n^(v-3) between 0.02 and 0.47,
  and D / ((k)_3 n^(v-3)) equals c_F to 4 decimals at n = 10^6, k = 32. The derivation of c_F is by expansion and is
  verified numerically, not written out as a proof.
- Uniformity in v(F) up to O(log n / log log n): still unchecked (the author says so). Heuristic: the terms with
  |U| = r carry k^r n^(v-r) p^(-C(r,2)), so the |U| = 3 term dominates while p^(-r) k / n < 1, i.e. r < log_(1/p) (n/k).
- No GAP, no ERROR, no MINOR.

### Tests

    python3 audits/scripts/audit_r1229_dm_exact.py   (0.3 s)
    v 3 f 2 (cherry):   c_F 0.2500, D / ((k)_3 n^(v-3)) at n = 10^6, k = 32: 0.2500
    v 3 f 3 (triangle): 0.5000 / 0.5000        v 4 f 3 (star): 0.3750 / 0.3750      v 4 f 3 (path): 0.2500 / 0.2500
    v 4 f 6 (K_4): 0.2500 / 0.2500             v 5 f 5 (C_5): 0.1562 / 0.1562       v 5 f 10 (K_5): 0.0391 / 0.0391
    largest |D / (k^3 n^(v-3))| over all 29 graphs, n = 10^3..10^6, k = 2 log2 n and n^(1/4): 0.4631

NOT reproduced: r1226, r1227, r1231, r1232, r1234 (simulations and degree-tail computations); hypothesis (S).

### Verdict of pass 17

second AI audit: no gap found (beyond the findings of run 76 and row 26c-42j). One bracketed note (DM).

## Audit pass 18 (run 192, 2026-12-13): rounds 1235 to 1244 (lines 2786 to 2825)

Same blobs; Sections 95 to 104. Queue item 66 ((SPR): R301 SDNF, R302 SMON, R303 VB, R304 SXC, R305 RCH, R306 STAR,
R307 D2S, F173 to F175, C1243, C1243').

Covered by earlier passes (not redone): rows 26c-42k (R301), 26c-42l (R302 to R306; comparison clause of R306 (c)
ERROR as stated, restricted statement given), 26c-42m (R307 conditional; C1243' / C1243''). The closing summary of
Section 104 and round 1244 list these verdicts ('comparison clause restricted after audit 78').

New in this pass: the exhaustive search of round 1244 (row 26c-42m: 'r1244 M = 6 not rerun').

### Findings

- Round 1244 / Section 104: OK for the corrected form. Independent enumeration (pairs f0 <= f1): 7,828,354 monotone
  functions on 6 bits, 553 level-count vectors; maxima of R 0.4088, 0.5319, 0.5866, 0.6142, 0.6292 (M = 2..6), on
  the author's 197-point grid and on 4001 points; maximisers AND (or its dual OR) for M = 2, 3, 4, 6 and
  (0, 5, 10, 10, 5, 1) for M = 5.
- MINOR (a): the 'maxima' 0.9158, 1.568, 1.979, 2.121 quoted for the original form C1243 are not maxima: the ratio is
  unbounded where phi' tends to e from below; on other grids the same code gives 0.82 to 33. Harmless (the text uses
  them to say the form is ill-posed).
- MINOR (b): 'numerically C >= 0.6292 is needed': the displayed AND formula gives 0.6521 at M = 17 (q = 0.345),
  0.6484 at M = 10, 0.6504 at M = 30, limit 0.6382. C1243' is refuted anyway in round 1245 (F176).
- No GAP, no ERROR.

### Tests

    gcc -O2 -o lv audits/scripts/audit_r1244_levels.c ; ./lv > levels.txt   (0.9 s)
    M = 1..6: 3, 6, 20, 168, 7581, 7828354 monotone functions; 3, 5, 10, 26, 96, 553 distinct level-count vectors
    python3 audits/scripts/audit_r1244_ratios.py levels.txt 197 ; ... 4001
    corrected form: 0.4088 (M = 2), 0.5319 (3), 0.5866 (4), 0.6142 (5), 0.6292 (6) on both grids
    original form where phi' < e: 0.4088, 0.8216, 4.9654, 12.1086, 32.9936 (197 points); 0.4088, 3.5737, 8.9547,
        11.2358, 10.2568 (4001 points)
    AND of M bits, sup over q (inline): M = 6: 0.6292; 10: 0.6484; 17: 0.6521 (maximum over M <= 200); 30: 0.6504;
        100: 0.6446; 10^6: 0.6382 = sup_q (1 - q)/sqrt(log(1/q))

NOT reproduced: r1236, r1238 (n = 6 enumeration of the VB identity; row 26c-42l checked 5 vertices), r1241, r1243.

### Verdict of pass 18

second AI audit: no gap found (beyond the findings of rows 26c-42k to 26c-42m); two MINOR on round 1244, annotated.

Next slice: from '## Round 1245 (item 67, round 1/10)' (line 2826 before the notes of this run).

## Audit pass 19 (run 193, 2026-12-13): rounds 1245 to 1254 (lines 2826 to 2865)

Audited blob: proofs/STATUS_ROUTE_B_CLAUDE.md 48ae4ad749 (HEAD ba251f0) before the notes of this run;
proofs/MILESTONE_B_FILTERS_CLAUDE.md blob 689196a9af, Sections 105 to 114. Queue item 67 ((SPR) analytic premise:
F176, C1243'', R308 FD2, F177, R309 PL1, R310 SST / WR, R311 MV3, C1249, R312 RV, F178, R313 MONL, F179, C1252,
R314 CID, R315 PLK, F180).

Scope: the ten status entries read line by line against Sections 105 to 114 and against the earlier audit verdicts.
Sections 105 to 107 read completely again; Sections 108 to 114 only compared with the status text (statements,
hypotheses, which conjecture each round leaves open), not rederived.

Covered by earlier passes (not redone): rows 26c-42m (R308, R309; F177 explanation ERROR), 26c-42n (R310, WR),
26c-42o (R311 to R315, F178 to F180).

New in this pass: the computations of rounds 1245 to 1247, which rows 26c-42m listed as 'not rerun (numpy / mpmath)'.

### Findings

- Round 1245 / Section 105: OK. Exhaustive maxima of the C1243'' ratio for M = 2..6 reproduced exactly: 0.3023,
  0.3722, 0.4016, 0.4171, 0.4263 (grids of 197 and 4001 points; maximisers AND / OR). F176 reproduced.
  MINOR: '0.4904' is the maximum over the author's 98 instances; over all thresholds the maximum at M = 400 is 0.4926
  (theta = 134), and it increases to 1/2 from below (0.4996 at M = 102400). Large-deviation argument rechecked by
  hand: |phi''| q(1-q)/phi' ~ M |x - q|, denominator ~ M sqrt(2 KL(x || q)), Pinsker gives 1/2.
- Round 1246 / Section 106: Lemma FD2 OK (earlier pass). MINOR: (a) the correction of run 79 on F177 was not carried
  into the status file: note added; (b) the sentence comparing 0.4447 with 0.4263 is garbled; 0.4447 is exactly AND
  (or OR) of all 12 bits; 'below 0.45' is a property of the samples (AND of 100 bits: 0.4523).
- Round 1247 / Section 107: Theorem PL1 OK (earlier pass; Jensen step and the constant rechecked by hand: F'' < 0,
  sigma^2 K_q <= C_0 (1 - lambda)). MINOR: quoted maxima of R are grid values (AND: 0.5674, 0.5815, 0.5908 for
  M = 8, 10, 12; limit 0.6382).
- Rounds 1248 to 1254: the status text agrees with Sections 108 to 114 and with the verdicts of rows 26c-42n, 26c-42o
  (SST conditional on LV1 only; MV3 and RV conditional on LVk; F178 and F180 are computations with the caveat of run
  80 on the table of F178). Nothing in these entries claims more than the sections prove.
- No GAP, no ERROR.

### Tests

    gcc -O2 -o lv audits/scripts/audit_r1244_levels.c ; ./lv > levels.txt
    python3 audits/scripts/audit_r1245_r1247_levels.py exh levels.txt 197      (0.4 s; same maxima with 4001)
    M = 2: C1243'' max 0.3023 (AND) ; PL1 ratio max 0.3531
    M = 3: 0.3722 ; 0.4499      M = 4: 0.4016 (OR) ; 0.4971      M = 5: 0.4171 ; 0.5253      M = 6: 0.4263 ; 0.5440
    python3 audits/scripts/audit_r1245_r1247_levels.py and
    AND of 6 / 12 / 20 / 100 / 10^4 / 10^6 bits: 0.4263, 0.4447, 0.4496, 0.4523, 0.4513, 0.4513 ; limit 0.4513 at q = 0.284
    python3 audits/scripts/audit_r1245_r1247_levels.py thr                     (0.7 s; q on a grid of step 0.001)
    M = 100: C1243' max 1.0146, at theta = M/2 1.0004 ; C1243'' max 0.4846 (theta 74)
    M = 400: 1.1752, 1.1698 ; 0.4926 (theta 134, q 0.582)      M = 1600 (every 16th theta): 1.3087, 1.3067 ; 0.4964
    M = 6400: 1.4343, 1.4335 ; 0.4982      M = 25600: 0.4991      M = 102400: 0.4996
    quoted points: M = 100, theta = 50: C1243' 1.0004, C1243'' 0.4590 ; M = 400, theta = 300: 0.4905 ; theta = 100: 0.49033
    (for M >= 25600 the C1243' column is limited by the q grid and is not used)
    python3 audits/scripts/audit_r1245_r1247_levels.py dnf                     (0.7 s)
    random monotone DNF/CNF: M = 12 (150 functions): worst 0.3860 ; M = 14 (60): 0.3317 ; M = 16 (20): 0.3349
    PL1 ratio of AND (inline): 0.5674 (M = 8), 0.5815 (10), 0.5908 (12), 0.6324 (100), 0.6382 (10^6)

NOT reproduced: r1248 at n = 3000; r1249, r1250 (n = 6 tables); r1251, r1253, r1254; LV1 / LVk against the literature.

### Verdict of pass 19

second AI audit: no gap found (beyond the findings of rows 26c-42m to 26c-42o); three MINOR, annotated.

Next slice: from '## Round 1255 (item 68, round 1/10)'.

## Audit pass 20 (run 193, 2026-12-13): rounds 1255 to 1264 (lines 2866 to 2905)

Same blobs as pass 19 (STATUS_ROUTE_B_CLAUDE.md 48ae4ad749 before the notes of run 193); Sections 115 to 124 of
MILESTONE_B_FILTERS_CLAUDE.md. Queue item 68 (repairs: R316 DNFH, R317 CNFH, R318 ADH, C1257, F181, C1258, R319 ANC,
C1259, R320 SQR, R321 ULR, C1261, R322 ANCs, R323 KFD, C1263, R324 LOC, R325 CT68).

Scope: the ten status entries read line by line against Sections 115 to 124 and the earlier verdicts. Sections 115,
116, 121, 123, 124 and the run 81 revision (Lemma ULR') read completely and rederived by hand; Sections 117 to 120 and
122 only compared with the status text.

Covered by earlier passes (not redone): rows 26c-42p (R316 to R321, F181), 26c-42q (R322), 26c-42r (R323 to R325).

### Findings

- Round 1255 / Lemma DNFH: OK. Rederived: if F_T(W) spans exactly V', the edges of T not inside V' are present, each
  of the m - v support vertices outside V' lies on one, an edge covers at most two.
- Round 1256 / Lemma CNFH: OK. Branching rederived (every minimal repair is a leaf: follow pairs of E(U); the set
  reached is a repair inside U, hence U). Table of r1256 reproduced in all 20 cells.
- Round 1261 / Lemma ULR: MINOR in the status file only: the entry quoted the unrepaired constant e^(3 kappa/2); the
  repair of run 81 (Lemma ULR') is in the proof file; note added. The auditor's own Lemma ULR' was rechecked as a
  hostile reader: coefficient identity sum_{i >= s} (-1)^i C(r, i) = (-1)^s C(r - 1, s - 1) (r >= 1); T = 0 off B';
  E C(|K|, v)^2 <= 2^v max(1, kappa)^(2v) / v! (the printed 4^v 2^v is weaker, still correct); 2^v C(k, v) <= 3^k.
  No error found; confirmed end to end on 4 vertices.
- Round 1263 / Lemma KFD: OK (Harris with a decreasing and an increasing event of W' given (K, omega)); the event of
  Section 123 contains that of Section 121 (run 82), so the reduction 'C1261 for DNFs from C1263' is valid as an
  implication; C1263 itself is refuted in round 1265.
- Round 1264 / LOC, CT68: OK as stated in the status text ((H1), (H2) named, no constants quoted).
- Rounds 1257 to 1260, 1262: status text agrees with Sections 117 to 120, 122 and the verdicts of run 81.
- No GAP, no ERROR.

### Tests

    python3 audits/scripts/audit_r1261_ulr_end_to_end.py        (6 s)
    (1) monotone functions on 5 points: 7581; with f(empty) = 0: 7580; at most 10 minimal elements; ULR (a), truncation
        identity and |T_v| <= 2^v C(k, v) hold for all (max ratio 0.1875)
    (2) n = 4: 6400 cases (400 functions x 4 parameter pairs x v_0 = 1..4): expansion identity exact;
        |tail| <= E[2^v0 C(|K|, v0) 1_B'] <= 2^v0 sqrt(E C^2) sqrt(Pr B') in all; tail = 0 when Pr[B'] = 0; violations of
        the final ULR' bound: 0 (max ratio 0.0450); of the original middle term: 117; of the original
        e^(3 kappa/2) Pr[B']^(1/2): 0
    (3) p' = 0.5: n = 1e6, 1e9, 1e12, 1e18, 1e24: kappa = 105, 162, 219, 333, 450; v_0 = 13, 8, 7, 6, 6 (eps = 1/2);
        ratio >= 1, 24, 15, 11, 10 (eps = 1/3); wide-clause term 10^(-182.05) = 8.91e-183 at n = 1e6
        p' = 0.25: kappa = 57, 87, 117, 174, 231; v_0 = 10, 8, 7, 6, 6; 52, 18, 13, 10, 9
    (a first version of part 3 used lgamma(n + 1) - lgamma(n - t + 1), which cancels for n >= 1e18 and gave kappa = 36;
     replaced by sum log(n - i); recorded so that nobody reuses the bad formula)

NOT reproduced: r1255 beyond run 81, r1258, Section 122 computations; (H1) against the literature.

### Verdict of pass 20

second AI audit: no gap found beyond the gap of R321 repaired in run 81; one MINOR carry-over note (round 1261).

Next slice: from '## Round 1265 (item 69, round 1/10)'.

## Audit pass 21 (run 193, 2026-12-13): rounds 1265 to 1274 (lines 2906 to 2945)

Same blobs as pass 19; Sections 125 to 134 of MILESTONE_B_FILTERS_CLAUDE.md and the auditor revisions of runs 82, 83.
Queue item 69 ((H2) for DNFs: F182, R326 KFD', C1265, R327 LIN, C1266, R328 LINB, R329 PDB, F183, C1269, R330 KER1,
C1270, R331 HVY, R332 MH, C1272, R333 CLU, R334 TRUNC).

Scope: the ten status entries read line by line against the verdicts of rows 26c-42r, 26c-42s, 26c-42t. Sections 125
to 134 were NOT reread in full in this pass (only Section 125 and the statements quoted by the status file); the run
83 revision (Lemma ENC, Theorem ENC, Corollary ENC') was read completely and rederived, because the carried
corrections rest on it and the checklist asked for an independent route.

### Findings

- Rounds 1265, 1267, 1268, 1271, 1272, 1274: MINOR in the status file only: the corrections of runs 82, 83 (C1265
  false as stated; (H2) deductions of R328 / R329; single-pair step of R331 / R332 (b); ENC' removes the 'support
  O(log n)' obstacle of round 1274) were not carried; two notes added (rounds 1265, 1274). The author's round 1279
  adopts ENC'.
- Lemma ENC (auditor, run 83), hostile reading: OK. Checked: Pr[W] = rho^|G| Pr[W + G]; for t inside W', F_t(W) =
  t cap G, for other t F_t(W) is not inside G, so 'minimal missing set inside G' = 'minimal trace'; Phase A guesses
  are disjoint from X because G_0 = G cap X; Phase B: B = t* cap G_0 is nonempty since G_0 meets every term of E, and a
  term with t cap G_0 inside B that misses G - G_0 would have a trace properly inside F; every step adds a pair, at
  most k steps, (2^k m + 1)^k <= (2^(k+1) m)^k leaves.
- Theorem ENC: OK (at most v_0 minimal repairs with union >= v_0; Fact 1; K independent of W).
- Corollary ENC': OK (off the bad event every minimal repair inside K is V(F) with F on fewer than j_0 vertices,
  hence at most C(j_0 - 1, 2) pairs; restricted sets form a subfamily of Val_k; L (e s a)^(j_0) = n^(-5 + o(1))).
  One reading note: the lemma is applied with the alternative (q + 1)^k, q = C(s, 2) = n^(o(1)), so the constant is
  n^(o(1)) only for constant v_0, as stated.
- No GAP, no ERROR.

### Tests

    python3 audits/scripts/audit_r1271_enc_independent.py        (9 s)
    (1) q = 2, all 32767 nonempty families of 2-sets on 6 points: max #valid G with |G| <= 1, 2, 3, 4: 2, 4, 8, 20
        (families with 1, 2, 2, 3 sets) ; N(k, q) = 12, 1024, 262144, 268435456
    (1) q = 3, 3000 random families of 3-sets on 8 points (1 to 56 sets): max #valid G with |G| <= 1, 2, 3: 3, 9, 27
        (families with 1, 2, 2 sets) ; N(k, q) = 16, 4096, 2097152
    (2) 6 vertices: 9 DNFs x 2 parameter pairs x v_0 in (3, 4) = 36 exact tests; Fact 1 failures: 0;
        Pr[B'] <= sum_G a^|V(G)| Pr[G valid] in all (max ratio 0.9876); size-restricted form (j_0 = 4) in all (max ratio
        0.9810); max E[|Val_k| ; D = 0] = 25.529

NOT reproduced / not reread: Sections 126 to 134 in full (audited in runs 82, 83); R334 TRUNC; the author's computations.

### Verdict of pass 21

second AI audit: no gap found beyond the gaps repaired in runs 82, 83; carry-over notes added. Lemma ENC: second AI
reading and independent test, no gap found; it remains the statement of this stretch that most needs a human reader.

Next slice: from '## Round 1275 (item 70, round 1/10)'.

## Audit pass 22 (run 194, 2026-12-13): rounds 1275 to 1284 (lines 2946 to 2985 before this pass)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md and proofs/MILESTONE_B_FILTERS_CLAUDE.md as of commit 8d92f8e (last
commits touching them are auditor commits of run 193). Queue item 70: R335 PDB', R336 PDB'', F185, C1277, F186, C1278,
R337 SLS, R338 ENC-m, F187, R339 FM, R340 RMI, R341 CT68', F188, C1276 to C1283.

Scope: the ten status entries read line by line against the verdicts of rows 26c-42t, 26c-42u, 26c-42v (runs 83, 84).
Sections 139 to 143 of MILESTONE_B_FILTERS_CLAUDE.md and the run 84 revision were reread completely; of Sections 135,
136, 144 only the statements and the auditor notes; Sections 137, 138 NOT reread. Angle of this pass (the checklist
asked for one that differs from run 84): exact rational arithmetic for RMI, a full minimal-repair enumeration for the
threshold, negation chains for SLS, and the one step of F188 that run 84 only rederived 'by orders of magnitude'.

### Findings

- Round 1275 (R335): OK as a status line, given the run 83 notes (step (2) is a sketch; for support n^(o(1)) the
  statement follows from ENC').
- Round 1276 (R336, C1276): MINOR in the status file: the repair of run 83 (v_0 >= 8, tail n^(eps/3)) was not carried;
  note added.
- Rounds 1277, 1278 (F185, C1277, F186, C1278): OK; the author records C1277 as false and C1278 as superseded (round
  1280). The unjustified recursion inequality of C1278 (run 83, second part) is annotated in the proof file already.
- Round 1279 (R337 SLS): OK. Rederived: [a* <=_lex b] = E_b OR OR_{b_i = 1} T_i^b in the three cases; [K >= 2r] and
  [K >= 2r + 1]; g_j^b depends on b_(<j) only because the negations are listed in topological order; size
  (2t + 1) s + O(t^2).
- Round 1280 (R338 ENC-m, C1279): OK; C1279 is refuted by the author in round 1281.
- Round 1281 (F187, R339): MINOR in the status file, ERROR already recorded in run 84: 'holds for the threshold
  asymptotically' is false with one convention on both sides; not carried; note added. F187 against (*') stands.
- Round 1282 (R340 RMI, R341 CT68'): OK. RMI proof reread: if g(W) = 0 and g(W + E(U)) = 1, adding the pairs of
  E(U) - W in a fixed order produces an absent pair e pivotal at W + S, S inside E(U) - e; Pr[W + S = X] =
  p'^(-|S|) Pr[W = X] for X containing S; the state of e is independent of the event 'e pivotal at W + S' because e is
  not in S; C(n - 2, u - 2) sets U contain e; for u = 2 the correspondence is a bijection. The sentence 'every monotone
  g has single-repair mass within a polylog factor of the allowance' compares a mixture average with a pointwise
  allowance; Section 143 ('Allowance') says so itself. No change.
- Round 1283 (F188): MINOR (new): the step Pr[B'] >= c E[#top ; maxdeg = d - 1] kappa / n is a lower bound for
  Pr[some top vertex lies in K] and needs E[#top | maxdeg = d - 1] = O(1), which is not proved in Section 143. Notes
  added in both files. Not a GAP in a registered theorem: F188 is a record of a failed approach, and its conclusion
  ((H2') false at kappa = Theta(log n)) follows from the threshold example without it.
- Round 1284: OK (computation; the run 84 notes on the factor 4.7 and on the false Moebius heuristic stand).
- No GAP, no ERROR beyond those of runs 83, 84.

### Tests

    python3 audits/scripts/audit_r1275_r1284_pass22.py        (4 s; compiles audit_r1275_r1284_pass22_thr6.c with gcc)
    rmi: 3540 exact tests (rational arithmetic); violations 0; u = 2 equality failures 0
    rmi: max lhs/rhs by (n, u): (3,2) 1.0000, (3,3) 0.3058, (4,2) 1.0000, (4,3) 0.3058, (4,4) 0.1150, (5,2) 1.0000,
         (5,3) 0.3058, (5,4) 0.1150, (5,5) 0.0471
    thr (1): deficit 1: union of minimal repairs = vertices covered by absent pairs inside K: True (411840 pairs (W, K))
    thr (2): n = 6, theta = 8, p' = 1/2, tau = 1, Delta = 0.1, I = 3.1421, right side of (**) 0.04381:
             v0 = 3, kappa = 1: left 0.24947 (deficit-1 part 0.10614), ratio 5.69;  kappa = 3: 9.13818 (3.65707), 208.60
             v0 = 4, kappa = 1: left 0.07575 (0.02953), ratio 1.73;                  kappa = 3: 7.00699 (2.74464), 159.95
    thr (3): pointwise, q = 1/2, v0 = 3, kappa = log n: ratio >= 8.598e3, 2.079e4, 4.068e4, 7.026e4 at n = 1e3, 1e4, 1e5,
             1e6; 2 (2 kappa)^3 / (3! Delta) = 8.790e3, 2.084e4, 4.069e4, 7.032e4
             (run 84 script, same parameters, with c = 1/2: 4.305e3, 1.040e4, 2.034e4, 3.516e4: consistent)
    sls: 300 chained-negation circuits (t <= 5), 4164 inputs: formula violations 0; K decreasing on a cube edge: 0;
         largest K reached 63 (T <= 63)
    top: n = 100, 3000 samples, median maxdeg 62: Pr[maxdeg = median] = 0.194; #top: mean 1.225, max 4; ratio 0.9901
    top: n = 200, 1000 samples, median maxdeg 118: Pr[maxdeg = median] = 0.153; #top: mean 1.235, max 3; ratio 0.9943

Limits of the tests: the RMI functions on 4 and 5 vertices are random DNFs with at most 6 minterms, not all monotone
functions; thr (2) is at n = 6, far from the asymptotic regime, and only checks the structure of B'; thr (3) is a
floating-point evaluation of a lower bound, not a proof; top is Monte Carlo at small n.

NOT reproduced / not reread: Sections 137, 138; step (2) of Section 135; the author's scripts r1279 to r1284.

### Verdict of pass 22

second AI audit: no gap found beyond the gaps repaired in runs 83, 84; three carry-over or clarification notes added.
The statement of this stretch that most needs a human reader is unchanged: auditor Lemma ENC / Corollary ENC' (run 83),
on which the DNF part of (H2') rests.

Next slice: from '## Round 1285 (item 71, round 1/10)'.

## Audit pass 23 (run 194, 2026-12-13): rounds 1285 to 1294

Audited blobs: as in pass 22 (plus the notes of pass 22). Queue item 71: R342 CSV, R343 GEO, R344 GEO-Phi, R345 COMP,
R346 LAT, F189, R347 ACT, R348 ONE, R349 DIFF, C1284 to C1290.

Scope: the ten status entries read line by line against the verdicts of rows 26c-42w, 26c-42x (runs 85, 86). In
MILESTONE_B_FILTERS_CLAUDE.md: Sections 145, 146, 152 and the auditor revisions of runs 85, 86 reread completely; of
Sections 153, 154 the lemma statements, proofs and auditor notes; Sections 147 to 151 NOT reread (statements only, as
quoted in the run 85 revision). The auditor's own Lemma ACT' (run 86) was reread as a hostile referee because the
note at round 1292 rests on it.

### Findings

- Round 1285 (R342): OK. (a) product structure mu_f = delta_x x mu_phi and mu_phi(V) = (-1)^(|V| - r) C(|V| - 1, r - 1);
  (b) needs s >= 2; (c) Abel summation with B_m = 0.
- Round 1286 (R343): MINOR in the status file: 'reduces to the non-geometric correction of the degree law' was
  corrected in run 85 (no such term; differences of order >= v_0 - 2) and by the author in round 1294 (R349); note
  added. GEO (b) rederived: |T| <= |S| + sum |V_x| gives sum (|V_x| - 1) >= |T| - 2|S|; (c) at lambda = 1 only
  |V_x| = 1 survives, so |T| <= 2k < v_0.
- Round 1287 (R344): MINOR in the status file: 'the mechanism covers every sharp threshold of a smooth count' is a
  heuristic reading, not carried from run 85 (higher differences needed); note added.
- Rounds 1288 to 1291 (R345, R346, computations, F189): OK as status lines; the lemmas were not retested in this pass.
- Round 1292 (R347): the ERROR of (c) found in run 86 was not carried; note added. OPEN GAP unchanged: for general
  vertex-local gates no bound on Pr[|A| >= j] is proved. Lemma ACT' (auditor, run 86), hostile reading: OK. Checked:
  gate [deg(x) >= d] is active iff x in K and deg_W(x) < d <= deg_W(x) + #absent K-neighbours of x (U = K gives the
  maximum, U empty the minimum; for x outside K nothing changes); necessary condition deg_W(x) in a window of
  |K| - 1 values fixed by K and d; deg_W(x) = e_J(x) + deg'(x) with the deg'(x), x in J, on disjoint pair sets;
  conditional independence given K and the pairs inside J; E[X^j] = sum_i S(j, i) E[(X)_i] <= sum_i S(j, i) kappa^i,
  S(j, i) <= C(j, i) i^(j - i); (j - 1 + X)^j <= 2^(j-1) (j^j + X^j).
- Round 1293 (R348): OK as a status line (run 86 misprint note stands).
- Round 1294 (R349): OK. Lemma DIFF rederived directly: the inner sum over r of the definition of A is
  (Delta^(j-1) w)(1); the upper limit m - 1 is right because A(m, r, s) involves j <= m.
- No GAP, no ERROR beyond those of runs 85, 86.

### Tests

    python3 audits/scripts/audit_r1285_r1294_pass23.py        (3 s; compiles audit_r1285_r1294_pass23_act6.c with gcc)
    geo: CSV (a): 546 cases, mismatches 0; CSV (b): m < 40, 2 <= s < 16: nonzero sums 0
    geo: CSV (c) Abel form: 300 random rational weight sequences, mismatches 0
    geo: GEO: 629 (instance, v_0) pairs, k in {1, 2, 3}, overlapping Abar sets: (a) mismatches 0; (c) nonzero constant
         terms with v_0 > 2k: 0; (b) valuation below v_0 - 2k: 0
    geo: valuation exactly v_0 - 2k / all nonzero, by (k, v_0): (1,2) 36/36, (1,3) 24/24, (1,4) 17/17, (1,5) 10/10,
         (2,4) 57/62, (2,5) 36/40, (2,6) 12/16, (2,7) 2/3, (3,6) 10/14, (3,7) 3/5
    diff: Lemma DIFF: 500 random rational instances (m <= 13, 2 <= s <= m + 2): mismatches 0
    diff: valuations for r^D lambda^(r-1): (m=10,s=4) D = 0..4: 3, 2, 1, 0, 0; (m=12,s=6) D = 0..6: 5, 4, 3, 2, 1, 0, 0;
          (m=9,s=3) D = 0..3: 2, 1, 0, 0
    diff: oscillating weights 1 + eps (-1)^r, m = 10, s = 6: signed tail = 2752 eps (constant part 0); absolute 2756
    act: ACT' on 6 vertices, exact: 504 tests: exact > middle bound: 0; middle > right bound: 0;
         max exact / middle by j: j=1: 0.7710, j=2: 0.4992, j=3: 0.2223
    act: max of Pr[both active] / (Pr[one] Pr[other]) over level pairs: distinct vertices 20.19, 7.35, 3.00, 1.85
         (p' = 1/2, kappa = 1/2, 1, 2, 3) and 28.09, 11.86, 4.64, 2.46 (p' = 3/10); same vertex 19.29, 9.77, 5.10, 3.61
         and 34.66, 13.73, 4.77, 2.49

Limits of the tests: geo and diff repeat the method of run 85 with a new program (confirmation, not a new angle);
act is at n = 6, where the bounds of ACT' are far from the regime m* = O(n^(-1/2)) that matters, so it tests the
structure of the proof (characterization, conditioning, moment step), not the asymptotic use.

NOT reproduced / not reread: Sections 147 to 151; R344, R345, R346, R348; the author's Monte Carlo scripts.

### Verdict of pass 23

second AI audit: no gap found beyond the findings of runs 85, 86. second AI audit: OPEN GAP stands for R347 (c)
(general vertex-local gates). Three carry-over notes added.

Next slice: from '## Round 1295 (item 72, round 1/10)'.

## Audit pass 24 (run 195, 2026-12-13): rounds 1295 to 1304

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 138260d6d4, proofs/MILESTONE_B_FILTERS_CLAUDE.md 0639a0b47a (HEAD d3334d7,
before the notes of this pass). Queue item 72: R350 SPLIT, R351 LOCPAT, R352 REM, R353 DISJ, F190, R354 DIFF-Phi / SUB,
R355 EDGE, R356 BIN-DIFF, R357 DEG-EDGE, C1291 to C1294.

Scope: the ten status entries read line by line against the verdicts of rows 26c-42x, 26c-42y (runs 86, 87). In
MILESTONE_B_FILTERS_CLAUDE.md: Sections 155 to 164 and the auditor revisions of runs 86, 87 reread completely.
Angle of this pass: the two items the run 87 row left open (DEG-EDGE (c) had no numerical test; BIN-DIFF tested only
for M <= 1600) and the author's own doubt in self-critique (1) of round 1304 (the bound on mu_q(S)).

### Findings

- Rounds 1295 to 1299 (C1291, R350, R351, R352, C1292, computations): OK as status lines. SPLIT, LOCPAT, REM reread:
  the case analysis of SPLIT (F_loc = 1, F_loc = 0, non-constant) and the bound 2^(v_0 + 1) C(|K|, v_0) are right;
  LOCPAT only needs 'monotone and F(empty) = F(K) implies constant'. Not retested in this pass (400 + 400 random
  instances in run 86). The Monte Carlo tables of rounds 1295 to 1297, 1299 were NOT rerun.
- Round 1300 (R353, F190): OK. DISJ rederived: e in supp(L_i) is pivotal for the OR iff pivotal for L_i and all other
  L_j are 0; independence by disjoint supports.
- Round 1301 (R354, SUB): OK. Degree count: a product of j + 1 pair monomials has support <= 2(j + 1) vertices.
- Round 1302 (R355): OK as a status line ('modulo C1294' was discharged in round 1303).
- Round 1303 (R356): MINOR in the status file: the proof route named there ('mean value theorem and polygamma
  bounds') is the one whose steps (ii) to (iv) were corrected in run 87 (gap repaired); not carried: note added.
  MINOR: 'effective constant below 0.6' (author) and 'below 0.64' (run 87, M <= 1600) are not bounds: at j = 1,
  |z| = sigma / 4, p' = 1/2 the effective constant is (2/9) sigma / (2 + sigma / 4) -> 8/9. Notes added in the status
  file and in the run 87 revision. The statement of BIN-DIFF is not affected.
- Round 1304 (R357): no gap found. MINOR (constant made explicit, note added in Section 164 (c)): 'mu_q(S) <= |S| a^2
  polylog' is true only after the large-|K| reduction and with a polylog that depends on q:
      mu_q^(L)(S) := E[#q-sets of pairs of S inside E(K); |K| <= L] <= |S| a^2 C(C(L, 2) - 1, q - 1) / q,
  because C(m, q) = (m / q) C(m - 1, q - 1), m = |S cap E(K)| <= C(L, 2) and E[m] = |S| a^2. No hypothesis on how S
  meets K is needed, so self-critique (1) of round 1304 is settled. With the C^j of BIN-DIFF written out (the display
  of (c) hides it in 'polylog'), the j-th term is <= |S| a^2 (C e L^2 (2 + |z|) / (2 sigma_S))^j e^(-z^2/2) / sigma_S
  (use C(n, j) <= (e n / j)^j and (1 + |z| + sqrt(j)) / j <= 2 + |z|): geometric with ratio <= 1/2 for
  sigma_S >= C e L^2 (2 + |z|). This is the explicit form of '|S| >= polylog'; it implies j <= sigma_S^2 / 4.
- No GAP, no ERROR.

### Tests

    python3 audits/scripts/audit_r1295_r1304_pass24.py subc muq e2e      (about 20 s)
    python3 audits/scripts/audit_r1295_r1304_pass24.py bindiff           (about 150 s)
    subc: 400 random instances (|K| in 4..6, v0 in 3..6, p' in {1/5..4/5}): mismatches 0; nonzero tails 301;
          T_{j+1} != 0 with j < ceil(v0/2)-1: 0
    muq: S = all pairs, n = 1000, kappa = 7, L = 51: mu_q / (|S| a^2) = 1, 19.2, 336, 9.33e4, 4.14e8, 3.29e13, 3.43e23
         for q = 1, 2, 3, 5, 8, 12, 20 (n = 1e6, kappa = 14: 1, 63, 3.24e3, 6.28e6, 3.73e11, 6.66e17, 1.8e30)
    muq: truncated bound, n = 10, full enumeration of K, 6 families of S x 3 a x 3 L x 4 q = 216 cases: violations 0,
         max ratio 0.9996
    e2e (p' = 1/2, E|K cap V(S)| = 1/2 per side, truncated at 6 resp. 4 + 4 vertices of K in V(S)): the ratio
         E[Tail] / (|S| a^2 Pr[Bin(|S|, 1/2) = k] sigma_S^(-(ceil(v_0/2) - 1))) at z = 0, 1, 3:
         v0 = 3: clique |S| = 780 .. 51040: -0.009 .. -0.001, 0.132 .. 0.139, 0.478 .. 0.428;
                 bipartite |S| = 900 .. 57600: -0.008 .. -0.001, 0.148 .. 0.153, 0.514 .. 0.467
         v0 = 4: clique 0.013 .. 0.015 (z = 1), 0.074 .. 0.050 (z = 3); bipartite 0.028 .. 0.030, 0.124 .. 0.095
         v0 = 5: clique -0.0056 .. -0.0071 (z = 0), 0.074 .. 0.061 (z = 3); bipartite -0.013 .. -0.015, 0.139 .. 0.123
         v0 = 6: clique -0.0001 .. -0.0002, 0.0042 .. 0.0019; bipartite -0.0008 .. -0.0011, 0.0150 .. 0.0094
         (bounded and convergent in every column: the order sigma_S^(-(ceil(v_0/2) - 1)) of (c) is attained, not beaten;
         at z = 0 and v0 = 3, 4 the ratio decays like 1 / sigma_S, the odd Hermite term vanishing at the centre)
    bindiff: M = 6400, p' = 1/2, all j <= 400, 8 values of z: max C_eff = 0.7415 at (j, z) = (1, 10.0); without sqrt(j): 11.78
    bindiff: M = 6400, p' = 1/3, all j <= 355: 0.7601 at (1, -9.42); without sqrt(j): 10.90
    bindiff: M = 10000, p' = 1/2, all j <= 625: 0.7668 at (1, 12.5); without sqrt(j): 14.72
    bindiff: M = 10000, p' = 1/3, all j <= 555: 0.7882 at (1, -11.78); without sqrt(j): 13.65

Limits of the tests: e2e is at p' = 1/2 with a truncation of |K cap V(S)| (mass beyond it about 1e-6 for the clique,
3e-4 per side for the bipartite graph, not bounded rigorously), and E|K cap V(S)| = O(1), not kappa = log n; it tests the
order in sigma_S and the factor |S| a^2, not the polylog. bindiff at M = 40000 (mode 'bindiff big') did not finish in
280 s: NOT run. subc is exact but small (|K| <= 6).

NOT reproduced / not reread: the author's Monte Carlo scripts r1295 to r1299; r1301 (B); r1303 at 200 digits.

### Verdict of pass 24

second AI audit: no gap found (R350 to R355, R357); R356 as in run 87 (second AI audit: gap repaired; statement
unchanged). Four notes added (rounds 1303, 1304 of the status file; Section 164 (c) and item 3 of the run 87 revision
of MILESTONE_B_FILTERS_CLAUDE.md).

Next slice: from '## Round 1305 (item 73, round 1/10)'.

## Audit pass 25 (run 195, 2026-12-13): rounds 1305 to 1309 (a short slice: five rounds)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 30c3d3d32f, proofs/MILESTONE_B_FILTERS_CLAUDE.md 13fcb8ba20 (HEAD 51e7280, i.e. after the
notes of pass 24). First half of queue item 73: F191, R358 CHF, C1295, R359 MESO, C1296, R360 DEC1, C1297, R361 PAR.

Scope: the five status entries read line by line against the verdict of row 26c-42z (run 88). In
MILESTONE_B_FILTERS_CLAUDE.md only Section 169 (Lemma PAR, with its auditor note) was reread completely; of Sections 165
to 168 and of the run 88 revision only the statements and verdicts (NOT reread line by line in this pass). The angle is
the item row 26c-42z left open: the n = 8 value of PAR, by a route independent of the author's one-vertex reduction.

### Findings

- Round 1305 (F191, R358, C1295), round 1306 (Monte Carlo): OK as status lines (R358: no gap found in run 88; not retested).
- Round 1307 (R359): MINOR in the status file: the repair of the Fourier form of the window error (run 88) was not
  carried; note added.
- Round 1308 (R360): the ERROR found in run 88 (factor 2 theta) was not carried into this line, which still describes a
  gap near pi; note added (the author acknowledges it in round 1313). DEC1' and DEC1'' were NOT rechecked by an
  independent route in this pass: still to do.
- Round 1309 (R361): OK. Proof reread: after conditioning on everything except the free star y of v, T + L is
  constant + Q(y) + l(y) with Q(y) = sum_{u<w} y_u y_w X'_uw, polar form A(X'), alternating; the Gauss sum has modulus
  0 or 2^(-rank/2); corank 2k has probability about 2^(-k(2k-1)), so the weighted sum converges. 'Two windows' in the
  status line is superseded (note added).
- No GAP, no ERROR beyond those of run 88.

### Tests

    gcc -O2 -o par audits/scripts/audit_r1309_par_gray.c -lm && ./par        (0.6 s)
    n = 3: sum (-1)^T = 6, E(-1)^T = 0.75;  n = 4: 32, 0.5;  n = 5: 224, 0.21875;  n = 6: 2944, 0.08984375;
    n = 7: 51968, 0.0247802734;  n = 8: 2162688, 0.00805664062      (all 2^28 graphs at n = 8; equal to the author's values)
    python3 audits/scripts/audit_r1309_par_rank.py                           (0.8 s)
    rank distribution of the adjacency matrix over GF(2), all graphs on m = 2..6 vertices, equals MacWilliams' formula
    (m = 6: rank 0, 2, 4, 6: 1, 651, 18228, 13888);  E 2^(-rank/2) = 0.75, 0.5625, 0.398438, 0.288574, 0.202011
    2^(m/2) E 2^(-rank/2) from the formula: 1.4142, 1.5, 1.5910, 1.5938, 1.6324, 1.6161, 1.6426, 1.6216, 1.6452, 1.6230
    (m = 1..10), 1.646015 (odd m >= 19), 1.623447 (even m, m = 120); sup over m <= 120: 1.646015
    Gauss sum on 5 vertices: 1024 graphs x 32 linear forms: values outside {0, 2^(5 - rank/2)}: 0
    consistency: abs E(-1)^T <= E 2^(-rank/2) at m = n - 1: 0.75 <= 0.75, 0.5 <= 0.5625, 0.21875 <= 0.3984, 0.0898 <= 0.2886,
    0.0248 <= 0.2020 (n = 3..7)

Limits: PAR is tested without the conditioning on pairs touching K (L = 0) for the exact values; the Gauss-sum test
covers every linear l at m = 5. The second inequality (constant C) is checked from the closed formula, itself checked by
enumeration only for m <= 6.

### Verdict of pass 25

second AI audit: no gap found for R361 (independent route). R359, R360 as in run 88 (gap repaired; ERROR in the stated
bound of R360 repaired by auditor Lemmas DEC1', DEC1''). Three carry-over notes added to the status file.

Next slice: from '## Round 1310 (item 73, round 6/10)'.

## Audit pass 26 (run 196, 2026-12-13): rounds 1310 to 1319 (second half of queue item 73, first half of item 74)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md a8baddc087, proofs/MILESTONE_B_FILTERS_CLAUDE.md 13fcb8ba20 (HEAD 6b4acaa).
Content: C1298, C1299 (computations with G2, G4), R362 BAL, R363 CUM, C1300, R364 TAU, R365 MDIFF, R366 CTC, C1301 to C1304,
R367 QENC, F192.

Scope: the ten status entries read line by line against Sections 170 to 179 of MILESTONE_B_FILTERS_CLAUDE.md. Sections 170, 171
(never audited) were read completely and their computations redone independently (pass of run 196 in
audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md, with all commands and outputs). Sections 173 to 175 (BAL, CUM, TAU, MDIFF, CTC) were
reread completely with their run 89 notes; Sections 172, 176, 177: statements and notes only; Sections 178, 179: statement of QENC,
the comparison of 179 and the notes. The lemmas were NOT retested in this pass (run 89 tests stand); the literature statements of
rounds 1316, 1317 (Rossman, robust sunflowers) were not checked against the papers (the author says the same in round 1317).

### Findings

- Round 1310: ERROR (data): '5 standard errors, 37 percent at n = 60' not reproduced (true value about -46.5 (se 5.7), 7.1 percent).
  Note added.
- Round 1311: ERROR (reading): the signed tail of G2 at v_0 = 5 decays with n (13.8, 7.1, 3.6 percent), it does not 'stay at 12 to 37
  percent'; v_0 = 7 at n = 60 consistent with 0: confirmed. The conclusion 'not a counterexample to C1282' stands; the sentence that
  the required v_0 grows with k loses its numerical support. Note added.
- Round 1312: MINOR: the v_0 = 7, 9 rows of G4 had no power; recomputed. Note added.
- Round 1313 (R362, alignment with run 88): OK; the status line is consistent with the run 89 verdict.
- Round 1314 (R363, C1300): the run 89 repair (CUM', window c / n to C sqrt(log n) / n) was not carried. Note added.
- Round 1315 (R364, R365, R366): OK; hypotheses of CTC as in run 89. Note added.
- Rounds 1316, 1317 (C1302, C1303): discussion, no statement to check beyond consistency with Sections 176, 177. OK.
- Round 1318 (R367): OK; the range log L = o(log n (log n / log s)^(1/4)) is as in Section 178 (v_0 fixed). Note added (asymptotic only).
- Round 1319 (F192): OK, consistent with Section 179 and its run 89 note.
- No GAP in a lemma. Two ERRORs in data readings (rounds 1310, 1311).

### Tests

See the pass of run 196 in audits/AUDIT_MILESTONE_B_FILTERS_CLAUDE.md (audits/scripts/audit_r1310_r1311_g2_tail.c,
audit_r1310_batchstat.py).

### Verdict of pass 26

second AI audit: ERROR in two data readings (rounds 1310, 1311; annotated, corrected values recorded); lemmas R362 to R367 as in
run 89 (R363 gap repaired; others no gap found). Six notes added to the status file.

Next slice: from '## Round 1320 (item 74, round 6/10)'.

## Audit pass 27 (run 196, 2026-12-13): rounds 1320 to 1324 (second half of queue item 74; a short slice, no new test)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 0f033a75fb, proofs/MILESTONE_B_FILTERS_CLAUDE.md 626aa4b6cf (HEAD 3ec94c0, after the notes
of pass 26). Content: F193, C1305, F194, C1306, the computations r1321, r1322, r1324, the synthesis of item 74. No R-numbered result.

Scope: the five status entries read line by line against the verdict of row 26c-42zb (run 90). In MILESTONE_B_FILTERS_CLAUDE.md
Section 182 was reread completely with its run 90 note; of Sections 180, 181, 183, 184 only the run 90 notes and the sentences
they annotate. Nothing was recomputed in this pass (run 90 used ten seeds per row and fresh samples of the original circuits).

### Findings

- Round 1320 (F193, C1305): MINOR carried over (F193 is a statement about the classical error analysis, not a lower bound). Note added.
- Round 1321 (F194, C1306): OK; remark of run 90 carried ((A) fails already at m = n). Note added.
- Round 1322: the ERROR of run 90 (the m = n against m = 10 n contrast is a single-run fluctuation) had not been carried into the
  status line, which still reports '3.0 se (16 percent)' and 'first numerical support for the mean-field reduction'. Note added,
  with the cross-reference to the G2 finding of pass 26 (same kind of error: a signed tail with a few thousand samples).
- Round 1323: status line already says the v_0 = 7 rerun 'does not confirm'; run 90 pooled values carried. Note added.
- Round 1324: OK; MINOR of run 90 carried. Note added.
- No new GAP or ERROR in this pass.

### Verdict of pass 27

second AI audit: no gap found beyond the findings of run 90 (ERROR in the reading of Section 182, annotated there in run 90 and now
also in the status file). Five carry-over notes added.

Next slice: from '## Round 1325 (item 75, round 1/10)'.

## Audit pass 28 (run 197, 2026-12-13): rounds 1325 to 1344 (queue items 75 and 76)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 4c5c59fec7, proofs/MILESTONE_B_FILTERS_CLAUDE.md 626aa4b6cf (HEAD f211e64).
Content: R368 to R386 (closed walks, AND2, TAILF, FLIP, NEWTON, INC, NEWTON', STAR, VJUNTA, PROJ, VSPEC / CS, LAYERS and the
observations between them), F195 to F199, C1306 to C1313.

Scope: the twenty status entries read line by line against the verdicts of rows 26c-42zc to 26c-42zf (runs 90 to 93). In
MILESTONE_B_FILTERS_CLAUDE.md, Sections 185, 190, 200, 201, 202 and the auditor Lemma LAYERS' (Auditor revision of run 93) were
reread completely, LAYERS' as a hostile referee, step by step; of Sections 186 to 189, 191 to 199, 203 to 205 only the notes of
runs 90 to 93 and the sentences they annotate. New test: the table of Section 202 and statement (b) of LAYERS' by a program
written without reading the script of run 93. No Monte Carlo or mpmath table recomputed; literature not checked.

### Findings

- Round 1325 (R368): the ERROR of run 90 (scaling in L) had not been carried: the status line says 'decay in L'. Note added.
- Round 1326 (R369): lemma OK; the repaired GAP of run 90 in the near-locked reading carried. Note added.
- Round 1327 (R370), 1328 (R371): OK; MINOR points of run 91 carried. Notes added.
- Rounds 1329 (F195), 1330 (R373), 1331 (R374): OK, nothing to carry beyond the MINOR notes already in Sections 189 to 191.
  NEWTON reread: the proof is three lines (linearity, Moebius coefficient of a symmetric function is a forward difference,
  Newton's formula); no gap.
- Round 1332 (R375, C1310): the ERROR of run 92 in the threshold-width sentence carried (the status line calls C1310
  'analogous to threshold-width bounds'). Note added.
- Round 1333 (R376): MINOR of run 92 carried. Round 1334 (R377): OK; the MINOR of run 92 (density matching must be a function
  of the rate, not of the realised size of K) is in Section 194 and does not touch the status line.
- Round 1335 (R378): OK; MINOR carried (rho_m(2) = 1 needs fixed p'). Round 1336 (R379): gap repaired in run 92 (VJUNTA') and
  GAP of Observation 196.1 carried. Notes added.
- Rounds 1337 to 1339 (R380 to R382): observations and PROJ; no gap found in run 93; tables of Sections 197 to 199 still not
  recomputed (model computations with mpmath).
- Round 1340 (R383, C1312): OK; the dependence of the constant of C1312 on k / t carried. Note added. Round 1341 (R384): OK
  ('iff' of Section 201 (a) is only 'if'; not in the status line).
- Rounds 1342 to 1344 (R385, C1313): the ERROR of run 93 had not been carried: the status lines say 'every layer
  5..k - O(log log n)' and 'top O(log log n) layers' without the restriction k <= t + O(log log n). Notes added.
- NEW, ERROR in the auditor's own proof of Lemma LAYERS' (run 93), repaired: in the 'Lower end' step the bound
  T_v^2 <= (k^3 / sqrt(n))^5 = k^15 n^(-5/2) is asserted to be below (ln n)^16 / N^2, which is of order n^(-4); false for every
  large n. Repair: for 5 <= v <= 9 use b^((v-1)/2) <= b^4, giving (9 b^4 k^2 / n)^5; for 10 <= v <= floor(log_b n) keep
  b^((v-1)/2) <= sqrt(n), giving (k^3 / sqrt(n))^10 = k^30 n^(-5). Statement (b) of the lemma is unchanged and holds numerically
  (below). The n_0 of the repaired proof is very large (the bound k^30 n^(-5) is below the threshold at n = 1e96 but not at
  n = 1e30), while the true values are below the threshold from n = 1e6 on in the rows tested. Parts (a), (c), the size of t,
  log-concavity and the upper end were rechecked by hand: no gap found.
- MINOR on a note of run 93 ('the bound is the chi-square bound'): sum_v T_v^2 = E sum_v C(J, v) b^(C(v,2)) >= 1 + chi^2, an
  upper bound of the chi-square, not equal to it.

### Test

Command: python3 audits/scripts/audit_r1325_r1344_pass28_layers.py   (9 s; rows for n = 1e15 and p = 0.8 omitted below)

    part table: p, n, t, k, v_c, window, layers, t - v_c, max |logT_def - log(C(k,v)/sqrt(E_v))|
      0.5 1e+04 t=23 k=23 v_c=18 window 19..23 (5) t-v_c=5 dev=2.1e-14 = author row
      0.5 1e+06 t=35 k=35 v_c=30 window 31..35 (5) t-v_c=5 dev=4.3e-14 = author row
      0.5 1e+09 t=54 k=54 v_c=48 window 49..54 (6) t-v_c=6 dev=8.5e-14 = author row
      0.5 1e+12 t=73 k=73 v_c=67 window 68..73 (6) t-v_c=6 dev=1.7e-13 = author row
      0.5 1e+12 t=73 k=81 v_c=65 window 66..81 (16) t-v_c=8 dev=2.3e-13 = author row
      0.6 1e+09 t=71 k=71 v_c=65 window 66..71 (6) t-v_c=6 dev=1.7e-13 = author row
      0.6 1e+12 t=97 k=107 v_c=88 window 89..107 (19) t-v_c=9 dev=2.8e-13 = author row
      rows differing from the table of Section 202: 0
      new rows (not in the file): k = t + d and k = ceil((1 + eps) t)
        p=0.5 n=1e96 t=625 k=625 v_c=619 layers=6 k-t+1=1 t-v_c=6 lnln n=5.4
        p=0.5 n=1e96 t=625 k=626 v_c=619 layers=7 k-t+1=2 t-v_c=6 lnln n=5.4
        p=0.5 n=1e96 t=625 k=627 v_c=619 layers=8 k-t+1=3 t-v_c=6 lnln n=5.4
        p=0.5 n=1e96 t=625 k=630 v_c=618 layers=12 k-t+1=6 t-v_c=7 lnln n=5.4
        p=0.5 n=1e96 t=625 k=657 v_c=618 layers=39 k-t+1=33 t-v_c=7 lnln n=5.4
        p=0.5 n=1e96 t=625 k=688 v_c=617 layers=71 k-t+1=64 t-v_c=8 lnln n=5.4
        p=0.5 n=1e96 t=625 k=938 v_c=613 layers=325 k-t+1=314 t-v_c=12 lnln n=5.4
      240 settings: v_c > t - 1 in 0; max t - v_c = 30
    part proofb: lower end 5 <= v <= floor(log_b n) of step (b) of Lemma LAYERS' (auditor, run 93)
      the text bounds T_v^2 by (k^3/sqrt n)^5 = k^15 n^(-5/2) and calls it below (ln n)^16/N^2
      p=0.5 n=1e6 k=35: ln threshold^2=-11.9 | text bound 18.8 (ABOVE threshold) | true max -32.0 | repaired -8.7, 37.6 (ABOVE threshold, valid: True True)
      p=0.5 n=1e12 k=73: ln threshold^2=-56.0 | text bound -4.7 (ABOVE threshold) | true max -93.4 | repaired -70.4, -9.4 (ABOVE threshold, valid: True True)
      p=0.5 n=1e30 k=190: ln threshold^2=-207.2 | text bound -94.0 (ABOVE threshold) | true max -290.9 | repaired -268.1, -188.0 (ABOVE threshold, valid: True True)
      p=0.5 n=1e96 k=625: ln threshold^2=-796.4 | text bound -456.1 (ABOVE threshold) | true max -1038.8 | repaired -1016.0, -912.1 (below, valid: True True)
      p=0.5 n=1e300 k=1977: ln threshold^2=-2657.1 | text bound -1613.1 (ABOVE threshold) | true max -3375.9 | repaired -3353.1, -3226.2 (below, valid: True True)
      p=0.6 n=1e6 k=46: ln threshold^2=-11.9 | text bound 22.9 (ABOVE threshold) | true max -30.9 | repaired -9.6, 45.8 (ABOVE threshold, valid: True True)
      p=0.6 n=1e12 k=97: ln threshold^2=-56.0 | text bound -0.5 (ABOVE threshold) | true max -92.3 | repaired -71.2, -0.9 (ABOVE threshold, valid: True True)
      p=0.6 n=1e30 k=255: ln threshold^2=-207.2 | text bound -89.6 (ABOVE threshold) | true max -289.7 | repaired -268.8, -179.1 (ABOVE threshold, valid: True True)
      p=0.6 n=1e96 k=845: ln threshold^2=-796.4 | text bound -451.5 (ABOVE threshold) | true max -1037.6 | repaired -1016.6, -903.1 (below, valid: True True)
      p=0.6 n=1e300 k=2680: ln threshold^2=-2657.1 | text bound -1608.5 (ABOVE threshold) | true max -3374.6 | repaired -3353.7, -3217.1 (below, valid: True True)
      upper end v1 <= v <= t - 1 - J and the whole of (b): T_v <= (ln n)^8/N for 5 <= v <= t - C_1, t <= k <= (1+eps) t
        violation of (b): p=0.8 eps=0.5 n=1e4 t=58 k=87 C_1=26
      195 settings, violations of statement (b): 1
    part chi2: exact, sum_(v=0..k) T_v^2 = E[b^(C(J,2))], J = |K cap K'|, K, K' independent uniform k-sets
      297 cases; failures of [sum_v T_v^2 = E sum_v C(J,v) b^(C(v,2)) >= E b^(C(J,2)) = 1 + chi^2]: 0

Reading. All seven rows of the author's table agree. v_c <= t - 1 in all 240 settings. In part proofb, 'text bound' is the
bound of run 93 (above the threshold in every row, as it must be: exponent -5/2 against -4); 'repaired' are the two bounds of
this run, both valid, both below the threshold only for very large n. The single violation of statement (b) is at n = 1e4
(p = 0.8, epsilon = 0.5), allowed by 'n >= n_0(p, epsilon)'.

### Verdict of pass 28

second AI audit: no new gap in the author's text beyond the findings of runs 90 to 93 (three of them, R368 scaling, the
threshold-width sentence and the window of R385, had not reached the status file: twelve notes added); second AI audit: gap
repaired in the auditor Lemma LAYERS' (false arithmetic step, statement unchanged). R385 remains an AI lemma with an AI
correction; not PROVEN.

Next slice: from '## Round 1345 (item 77, round 1/10)'.

## Audit pass 29 (run 197, 2026-12-13): rounds 1345 to 1364 (queue items 77 and 78; carry-over check, one confirmation test)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 63783f3a13, proofs/MILESTONE_B_FILTERS_CLAUDE.md f4abe7fffb (HEAD 4743d22, after
the notes of pass 28). Content: R387 to R406, F200 to F207, C1314 to C1319.

Scope: the twenty status entries read line by line against the verdicts of rows 26c-42zg, 26c-42zh, 26c-42zi (runs 94 to 96).
In MILESTONE_B_FILTERS_CLAUDE.md only Lemma CIDW (Section 207) was reread completely; for Sections 206 and 208 to 226 the
auditor notes of runs 94 to 96 were read in full, the author's text only where annotated. Nothing else recomputed.

### Findings

- Round 1345 (R387, F200): OK; MINOR of run 94 carried.
- Round 1346 (R388 CIDW): the ERROR of run 94 had not been carried; the line states the withdrawn lemma as a result. Note added.
  The counterexample was re-derived by hand in this run: E_W D(W + E(V)) = 1 - q [|V cap Y| <= 1], Moebius coefficient
  q (-1)^u (u - 1) on u-subsets of Y (u >= 2), so c_v = q (-1)^v (v - 1) C(y, v); B_v = 1 at p = 0.02.
- Round 1347 (R389 PROD): OK, nothing to carry.
- Round 1348 (R390 CROSS): OPEN GAP of run 94 carried (the line says 'sketch'). Round 1349: over-claim, partly withdrawn by the
  author in round 1350; note added. Round 1350 (R393 MU): OK; ERROR of run 94 in a reading of Section 211 carried.
- Round 1351 (R394): OK. Round 1352 (R395): gap repaired in run 95; over-claim 'safe for polynomial size' carried.
- Rounds 1353, 1354 (R396, synthesis of item 77): ERROR (sign) of run 95 and the unsupported synthesis carried.
- Rounds 1355 to 1358 (R397 PREC, literature, R399, F203, R400 PREC1): OK; R399 valid through PREC1 only (note at 1357);
  literature not checked. Rounds 1359, 1360 (F204, R402 HARRIS): OK, nothing to carry.
- Round 1361 (R403, F205): OK, MINOR carried. Round 1362 (R404 COMP, F206): (ii) false, corrected by the author; note added.
- Rounds 1363, 1364 (R405 SIGN, R406 TWODIR / FLOOR, F207, C1319): the ERRORs of run 96 had not been carried; the closing line
  of item 78 states the 1.5 log2 n cap as established. Notes added.
- No new GAP or ERROR in this pass.

### Test

Command: python3 audits/scripts/audit_r1345_r1364_pass29_cidw.py   (4 s)

    part brute: c_v(D) = q (-1)^v (v-1) C(y,v) from the definition (exact)
      n=5 y=3 p=1/2: agrees
      n=5 y=5 p=1/3: agrees
      n=6 y=4 p=1/2: agrees
      n=6 y=5 p=2/5: agrees
    part big:
      n=1e8 p=0.02 t=k=11 v_c=7 y=30 L=435: |window| = 6249 x [k]_8/[n]_8, CIDW right side = 435 x the same; ratio 14.4
      n=1e10 p=0.02 t=k=13 v_c=8 y=30 L=435: |window| = 1.746e+04 x [k]_9/[n]_9, CIDW right side = 435 x the same; ratio 40.1

### Verdict of pass 29

second AI audit: no new gap beyond the findings of runs 94 to 96; fifteen carry-over notes added (four of them correct status
lines that state withdrawn or unsupported conclusions: rounds 1346, 1349, 1353 / 1354, 1364). second AI audit: OPEN GAP stands
for R390 (Lemma CROSS) and for the absorption claim of R407 (ii).

Next slice: from '## Round 1365 (item 79, round 1/10)'.

## Audit pass 30 (run 198, 2026-12-13): rounds 1365 to 1384 (queue items 79 and 80; carry-over check, one new test with a finding)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 53b7a9f8b3, proofs/MILESTONE_B_FILTERS_CLAUDE.md f4abe7fffb (HEAD 77793d1, after the
notes of pass 29). Content: R407 to R427, F208 to F217, C1319 to C1323'.

Scope: the twenty status entries read line by line against the verdicts of rows 26c-42zi to 26c-42zm (runs 96 to 99). In
MILESTONE_B_FILTERS_CLAUDE.md the auditor notes of runs 96 to 99 inside Sections 226 to 245 were read in full; the author's
text was reread completely only for Section 238 (Lemma RO) and for the definitions it uses (235.2, first halves of 236, 237);
elsewhere only the annotated sentences. The auditor lemma of run 98 (W_j <= 3) was reread line by line (lesson 129).
Not done: no Monte Carlo table rerun (Sections 227, 228, 233 to 237, 242 to 244); literature not checked.

### Findings

- Round 1365 (R407 MDW): the ERROR in (ii) and the OPEN GAP (absorption by the allowance of R385) of run 96 had not been
  carried; the line says the chain 'is not affected'. Note added.
- Round 1366 (R408 DC1): ERROR of run 96 in the reading of the residual table carried (edge entries are noise; degree residual
  decays like k^2 ln n/n^2 in the model). Answer to the question left by pass 29: item 79 uses the cap of F207 as motivation
  for Thread B (rounds 1365 to 1367) only; no lemma of item 79 or 80 depends on it.
- Round 1367 (R409 MOM): ERRORs of run 97 in two null values carried ('matched to 0.015 sd' fails for the dispersion).
- Round 1368 (R410): OPEN GAP of run 97 (AND-gate closure) carried; obstruction valid for l >= 3. Round 1369 (R411): gap
  repaired in run 97; over-claim 'hinges on one explicit constant' carried. Round 1370 (R412): boundary and window carried.
- Round 1371 (R413 RANDF): OK; two MINOR exceptions carried. Round 1372 (R414 DIFF): OK, nothing to carry.
- Round 1373 (synthesis of item 79, R415): over-claims carried ((ii) of TL is a coincidence of J q = 1; R407).
- Round 1374 (R416 SHAP): OK. Round 1375 (R417): OK, hypothesis a_j >= 0 carried. Round 1376 (R418 OWEN): OK.
  Auditor lemma of run 98 reread: |d_i (A~ - B~)| <= d_i A~ + d_i B~, sum_i q_i d_i A~(t q) = (d/dt) A~(t q) >= 0,
  Int_0^1 t (d/dt) A~ dt <= A~(q) - A~(0) <= 1; correct, the sum over i != j is bounded by the sum over all i. No gap.
- Round 1377 (R419 RO): NEW, ERROR. Run 98 had recomputed only the rows d = 2, 4 with all leaves signal and rerun the author's
  script. This run recomputed the whole table with an independent program (forward and backward pass on the tree, Owen
  integral by 96-point Gauss-Legendre, validated against the Shapley value by subsets at d = 2, 3: difference 4e-17). All
  deterministic columns agree. But claim (i), 'sum |phi| <= 1.62 sum a sens in every case', and (iii), 'no depth loss',
  describe the tested signal sets only: one signal leaf gives the exact ratios 2.203 (d = 4), 2.712 (6), 3.123 (8), 3.436
  (10). To first order sum |phi| = a_j W_j for one signal leaf, so the weight bound of R418 is attained. Exhaustive over all
  signal sets at d <= 4 (first order): the maximum is the single leaf. For larger depth W_j / sens_j = 3.66, 3.93, 4.06,
  4.11, 4.14 at d = 12, 16, 20, 24, 30: bounded as far as computed, but 2.6 times the value at depth 2.
  Classification: ERROR (false numerical statement; counterexample: d = 4, signal on leaf 0 only). Consequence: none later,
  since C1322 was withdrawn by the author in round 1378 (F215) for another reason. Notes added in both proof files.
- Round 1378 (R420 PIS, C1322'): scope of case (i) (flat OR only) and falsity of C1322' (run 98) carried.
- Round 1379 (R421 RA): ERROR of run 99 carried ('constant 2 survived': ratio 2.91 inside the searched class).
- Rounds 1380 to 1384 (R422 to R427): OK; MINOR points carried; R423 and R426 are numerical and remain not rerun.

### Test

Command: python3 audits/scripts/audit_r1365_r1384_pass30_tree.py   (2 s)

    A. Owen formula against Shapley by subsets (random q, a)
       max abs difference: 4.27e-17
    B. table of Section 238 (a = 0.01 on a random set of the stated size; 3 seeds for fractions < 1)
       d  frac  total      sum|phi|/total   sum a W/total   sum a sens/total   W
        2 1.00  1.525e-02  1.000  1.62  1.002  0.618
        2 0.50  7.601e-03/7.701e-03/7.601e-03  1.000/1.618/1.000  1.63/1.61/1.63  1.005/0.992/1.005  0.618
        2 0.25  3.820e-03/3.820e-03/3.820e-03  1.618/1.618/1.618  1.62/1.62/1.62  1.000/1.000/1.000  0.618
        3 1.00  1.908e-02  1.000  1.42  0.990  0.339
        3 0.50  9.516e-03/9.516e-03/9.477e-03  1.000/1.000/1.000  1.43/1.43/1.43  0.992/0.992/0.996  0.339
        3 0.25  4.736e-03/4.760e-03/4.736e-03  1.000/1.436/1.000  1.43/1.42/1.43  0.997/0.992/0.997  0.339
        4 1.00  2.322e-02  1.000  2.21  1.005  0.321
        4 0.50  1.161e-02/1.167e-02/1.162e-02  1.000/1.065/1.000  2.21/2.20/2.21  1.005/1.000/1.004  0.321
        4 0.25  5.846e-03/5.832e-03/5.813e-03  1.416/1.129/1.259  2.20/2.20/2.21  0.998/1.001/1.004  0.321
        5 1.00  2.924e-02  1.000  1.79  0.987  0.163
        5 0.50  1.455e-02/1.448e-02/1.451e-02  1.000/1.000/1.000  1.79/1.80/1.80  0.992/0.996/0.994  0.163
        5 0.25  7.231e-03/7.217e-03/7.227e-03  1.020/1.037/1.000  1.80/1.81/1.81  0.998/0.999/0.998  0.163
        6 1.00  3.529e-02  1.000  2.74  1.011  0.151
        6 0.50  1.773e-02/1.776e-02/1.774e-02  1.000/1.016/1.000  2.73/2.72/2.73  1.006/1.004/1.005  0.151
        6 0.25  8.902e-03/8.917e-03/8.918e-03  1.120/1.175/1.179  2.72/2.71/2.71  1.002/1.000/1.000  0.151
        7 1.00  4.486e-02  1.000  2.07  0.983  0.073
        7 0.50  2.225e-02/2.225e-02/2.224e-02  1.000/1.000/1.000  2.09/2.09/2.09  0.990/0.991/0.991  0.073
        7 0.25  1.109e-02/1.104e-02/1.106e-02  1.000/1.008/1.012  2.09/2.10/2.10  0.994/0.998/0.997  0.073
        8 1.00  5.344e-02  1.000  3.18  1.020  0.066
        8 0.50  2.699e-02/2.699e-02/2.703e-02  1.000/1.000/1.000  3.15/3.15/3.15  1.010/1.009/1.008  0.066
        8 0.25  1.356e-02/1.358e-02/1.357e-02  1.029/1.027/1.025  3.14/3.13/3.14  1.005/1.003/1.004  0.066
        9 1.00  6.891e-02  1.000  2.28  0.977  0.031
        9 0.50  3.410e-02/3.416e-02/3.408e-02  1.000/1.000/1.000  2.30/2.30/2.30  0.988/0.986/0.988  0.031
        9 0.25  1.696e-02/1.694e-02/1.695e-02  1.000/1.000/1.000  2.31/2.32/2.32  0.993/0.994/0.993  0.031
       10 1.00  8.043e-02  1.000  3.56  1.035  0.028
       10 0.50  4.099e-02/4.098e-02/4.100e-02  1.000/1.000/1.000  3.49/3.49/3.49  1.016/1.016/1.015  0.028
       10 0.25  2.066e-02/2.065e-02/2.069e-02  1.001/1.001/1.003  3.46/3.46/3.46  1.007/1.008/1.006  0.028
    C. auditor lemma of run 98 on these trees: interaction weight (<= 2) and W (<= 3), q = q*, 0.9, 0.99, 0.3
       q = 0.618: interaction weight d = 2..14: 0.368 0.262 0.259 0.144 0.136 0.068 0.063 0.029 0.027 0.012 0.011 0.005 0.004
       q = 0.900: interaction weight d = 2..14: 0.632 0.584 0.412 0.327 0.193 0.141 0.082 0.057 0.034 0.022 0.014 0.009 0.005
       q = 0.990: interaction weight d = 2..14: 0.738 0.695 0.387 0.309 0.175 0.128 0.075 0.052 0.031 0.020 0.012 0.008 0.005
       q = 0.300: interaction weight d = 2..14: 0.157 0.038 0.038 0.002 0.002 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000
    D. adversarial signal sets, first order: max over 0/1 patterns of sum|M a| / (sens * |a|)
       d = 2: exhaustive maximum 1.6180 at pattern 0001 (K by LCA height: +0.2500 -0.0590)
       d = 3: exhaustive maximum 1.4363 at pattern 00000001 (K by LCA height: +0.0773 -0.0258 +0.0333)
       d = 4: exhaustive maximum 2.2030 at pattern 0000000000000001 (K by LCA height: +0.0625 -0.0195 +0.0272 -0.0061)
       d = 5: one leaf 1.809; one block of 4 1.464; half tree 1.000; one leaf per AND 1.000; one leaf per block of 4 1.000; greedy 1.464
       d = 6: one leaf 2.712; one block of 4 2.281; half tree 1.709; one leaf per AND 1.000; one leaf per block of 4 1.000; greedy 2.712
       d = 7: one leaf 2.106; one block of 4 1.847; half tree 1.000; one leaf per AND 1.000; one leaf per block of 4 1.000; greedy 1.485
       d = 8: one leaf 3.123; one block of 4 2.794; half tree 1.739; one leaf per AND 1.000; one leaf per block of 4 1.000
       d = 9: one leaf 2.331; one block of 4 2.144; half tree 1.000; one leaf per AND 1.000; one leaf per block of 4 1.000
       d = 10: one leaf 3.436; one block of 4 3.197; half tree 1.761; one leaf per AND 1.000; one leaf per block of 4 1.000

Additional one-off checks (not in the script): Shapley by subsets with one signal leaf, a = 0.01 and a = 1e-4, at d = 2, 3, 4:
ratios 1.6180, 1.4363, 2.2030 with 2, 2, 10 negative charges; Owen formula with one signal leaf at d = 6, 8, 10: 2.7120,
3.1232, 3.4359 with 42, 170, 682 negative charges; first-order W_j / sens_j with 200 nodes at d = 12, 14, 16, 18, 20, 24,
30, 40: 3.663, 3.823, 3.933, 4.007, 4.057, 4.111, 4.141, 4.171.

### Verdict of pass 30

second AI audit: ERROR in R419 (i) and in the status line of round 1377 (constant 1.62 and 'no loss in depth'; annotated, no
dependent result). Otherwise no new gap beyond the findings of runs 96 to 99; seventeen notes added. second AI audit: OPEN GAP
stands for R407 (ii) (absorption) and R410 (AND-gate closure).

Next slice: from '## Round 1385 (item 81, round 1/10)'.

## Audit pass 31 (run 198, second part, 2026-12-13): rounds 1385 to 1404 (queue items 81 and 82; carry-over check, one new exact computation)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 6752f40051, proofs/MILESTONE_B_FILTERS_CLAUDE.md 3e7ce16eee (HEAD 1d65f1d, after the
notes of pass 30). Content: R428 to R446, F218 to F224, C1324 to C1333.

Scope: the twenty status entries read line by line against the verdicts of rows 26c-42zm to 26c-42zq (runs 99 to 102). In
MILESTONE_B_FILTERS_CLAUDE.md the auditor notes of runs 99 to 102 inside Sections 246 to 264 were read (the long ones in
their first 1300 characters, which contain the verdicts); the author's text was reread completely for Section 250 (2), Lemma
TRI, and for Sections 252, 253 (STARS, GATE and its table); elsewhere only the annotated sentences.
Not done: no Monte Carlo table rerun; depth-2 nested stars not computed exactly; literature not checked.

### Findings

- Round 1385 (R428 JH): gap repaired in run 99; the status line's 'uniformly whenever the overlap is polylogarithmic' needs
  the refined envelope. Note added. Answer to the question left by row 26c-42zm: the later sections of
  item 81 quote JH only in the form with the minimum over the two Janson bounds (Section 254 summary, tables of Sections 250,
  255), from which the refined envelope follows; the quantitative steps (TRI, L4) go through the second-moment bound SM
  (checked by a search for 'JH' in Sections 248 to 255, not by a full reading).
- Rounds 1386, 1387 (R429 SM, R430 MSF): OK; MINOR points carried.
- Round 1388 (R431 LOD, F218, C1325): OK as a lemma; the line rests the approximator side on C1325, which is false for
  growing k (run 100). Note added.
- Round 1389 (R432 TRI): reread line by line. (1 - p^2)^(d_B) > beta gives d_B (-ln(1 - p^2)) < ln(1/beta) and p^2 <=
  -ln(1 - p^2); two triangles share a pair iff they share two vertices; D(T) is a sum over three pair kernels. OK.
- Rounds 1390, 1391 (R433 L4, R434 STARS, F219, C1326): OK; notes carried.
- Round 1392 (R435 GATE, F220): OK. New exact computation, see Test: the advantage of STARS is the first term times
  1.0150, 1.0140, 1.0000, 1.0000, 1.0000; the author's table and the run 100 estimates (1.5 and 1.4 percent) are confirmed.
  The correction is independent of n: it has the same order (k/n)^2 as the first term and is small through P0, about beta.
- Rounds 1393, 1394 (R436 MK, R437 PIV): gap repaired in run 100 (PIV', PIV''); notes carried.
- Round 1395 (R438 PAIR): OK, nothing to carry. Rounds 1396, 1397 (R439 MIX, R440 NS2): OK; three corrections carried.
- Round 1398 (R441 PIVG): OK. Rounds 1399, 1400 (R442 TV, R443 COVER): ERROR in (iii) / gap, both repaired in run 101; the
  status lines are correct in the two-sided form only. Notes added.
- Round 1401 (R444 CAP, F222): OPEN GAP of run 101 had not been carried; the line states the capacity bound as a result.
- Rounds 1402, 1403 (R445 DIST, R446 PROP): OK for (i) to (iii); 'bounded factor' false asymptotically. Notes added.
- Round 1404 (close of item 82): OK (the author marks F222 as heuristic there).
- No new GAP or ERROR in this pass.

### Test

Command: python3 audits/scripts/audit_r1385_r1404_pass31_stars_exact.py   (6 s)

    A. validation against brute force (all graphs on the relevant pairs, all K), exact rationals
       n=7 k=3 d=1 r=2 p=1/3: brute 1.092522836159477e-02  formula 1.092522836159477e-02  rel diff 0.0e+00
       n=8 k=4 d=2 r=1 p=1/2: brute 8.247767857142857e-02  formula 8.247767857142857e-02  rel diff 0.0e+00
       n=9 k=3 d=2 r=2 p=2/5: brute 1.872126395622546e-02  formula 1.872126395622546e-02  rel diff 0.0e+00
       n=8 k=5 d=1 r=2 p=1/5: brute 1.492507560228571e-01  formula 1.492507560228571e-01  rel diff 0.0e+00
    B. the five rows of the table of Section 253 (n = 10 V, k = round(1 + 2 ln n/ln(1/p)))
       beta   p     d      r      n         k   exact adv    first term   exact/first-1   2nd order (run 100 formula)/first
       1e-03  0.3   252    73     1.847e+05 21  8.737825e-09 8.608370e-09 +0.01504        0.01488
       1e-03  0.05  55258  2762   1.526e+09 15  8.675482e-17 8.555680e-17 +0.01400        0.01386
       1e-10  0.2   2866   564    1.617e+07 22  1.413570e-12 1.413570e-12 +0.00000        0.00000
       1e-30  0.3   2523   732    1.848e+07 29  1.665146e-12 1.665146e-12 +0.00000        0.00000
       1e-30  0.05  552585 27596  1.525e+11 18  1.250124e-20 1.250124e-20 +0.00000        0.00000
    C. same families at other n (is the correction a second-order effect in k/n?)
       beta=1e-03 p=0.3 n=2 V (k=18): exact/first - 1 = +0.01503
       beta=1e-03 p=0.3 n=10 V (k=21): exact/first - 1 = +0.01504
       beta=1e-03 p=0.3 n=100 V (k=25): exact/first - 1 = +0.01504
       beta=1e-03 p=0.3 n=1000 V (k=29): exact/first - 1 = +0.01504
       beta=1e-03 p=0.05 n=2 V (k=14): exact/first - 1 = +0.01400
       beta=1e-03 p=0.05 n=10 V (k=15): exact/first - 1 = +0.01400
       beta=1e-03 p=0.05 n=100 V (k=17): exact/first - 1 = +0.01400
       beta=1e-03 p=0.05 n=1000 V (k=18): exact/first - 1 = +0.01400

### Verdict of pass 31

second AI audit: no new gap beyond the findings of runs 99 to 102; sixteen carry-over notes added (two of them correct
status lines that state unsupported conclusions: rounds 1388, 1401). second AI audit: OPEN GAP stands for R444 (Lemma CAP).

Next slice: from '## Round 1405 (item 83, round 1/10)'.

## Audit pass 32 (run 198, third part, 2026-12-13): rounds 1405 to 1424 (queue items 83 and 84; carry-over check, R463 (ii), (iii) rederived)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md ec2657c01f, proofs/MILESTONE_B_FILTERS_CLAUDE.md 433a1e0558 (HEAD 39f974c, after the
notes of pass 31). Content: R448 to R467, F225 to F230, C1335 to C1349.

Scope: the twenty status entries read line by line against the verdicts of rows 26c-42zq to 26c-42zt (runs 102 to 105). In
MILESTONE_B_FILTERS_CLAUDE.md: Section 281 (Lemma FP) and the statement and proof of MIX (Section 257) were reread
completely; for Sections 266 to 285 the auditor notes of runs 102 to 105 were read in their first 420 characters only (the
verdict part), together with the checklist rows. Nothing else recomputed; no Monte Carlo table rerun.

### Findings

- The author has already carried two audit findings into these rounds (round 1414: Harris direction of R451, corrected with
  a Janson term; round 1424: repair of KILL). Not carried by the author, notes added: R451 (ii) to (iv) as stated at round
  1408; constants and output step of R453 to R455 (rounds 1410 to 1412); C1344 (a) false (1417); R461 (iii) (1418);
  R462 (iii) ERROR at round 1419 ('superpolynomially rare' is false: n^(-2+o(1))); the figure n^(0.44 k) at rounds 1421,
  1423, 1424 (OPEN GAP: positive plucking errors unpriced).
- Round 1420 (R463 FP): (ii), (iii) had not been rederived (run 104). Done now.
  (ii): from PIV' (pivotal sets inside a term) and Harris, E N_a <= C(l,a) p^(-C(a,2)) mu P[C~(X) = 0]; bounding the last
  factor by 1 gives adv <= mu rho(l), bounding mu P[C~(X) = 0] by 1 + Delta/mu (Chebyshev) gives MIX. The stated bound
  (1 + Delta/mu) mu rho(l) is the product of the two factors and is therefore valid but weaker than either; mixed term sizes
  at most l are covered. OK.
  (iii): table reproduced (nine rows) with the full sum; pair term dominant up to l = k - 2. MINOR: three exponents differ
  by 0.01. Consequence for (iv): the threshold for the overlap is Delta/mu of order n^(1-o(1)).
- No new GAP or ERROR in this pass.

### Test

Command: python3 audits/scripts/audit_r1405_r1424_pass32_fp_table.py   (2 s)

    A. table of Section 281 (iii), full sum over a
       bits  k    l    log10 p   log10 rho(l)  dominant a  exponent of n   pair term log10
       64    44   11   -0.839    -32.68       2           n^-1.70        -32.68
       64    44   22   -0.839    -32.05       2           n^-1.66        -32.05
       64    44   33   -0.839    -31.69       2           n^-1.65        -31.69
       256   177  44   -0.855    -145.80       2           n^-1.89        -145.80
       256   177  88   -0.855    -145.20       2           n^-1.88        -145.20
       256   177  133  -0.855    -144.84       2           n^-1.88        -144.84
       1024  710  178  -0.863    -605.75       2           n^-1.97        -605.75
       1024  710  355  -0.863    -605.15       2           n^-1.96        -605.15
       1024  710  532  -0.863    -604.79       2           n^-1.96        -604.79
    B. largest l for which the pair term dominates the full sum (and the sum is within a factor 2 of it)
       bits 64, k = 44: pair term dominant up to l = 42 (0.955 k); sum <= 2 x pair term up to l = 42 (0.955 k)
          log10 of the a-terms at l = k: a=2: -31.4, a=3: -46.3, a=11: -138.4, a=22: -184.4, a=33: -136.3, a=42: -30.1, a=43: -15.1, a=44: 0.0
       bits 256, k = 177: pair term dominant up to l = 175 (0.989 k); sum <= 2 x pair term up to l = 175 (0.989 k)
          log10 of the a-terms at l = k: a=2: -144.6, a=3: -215.9, a=44: -2443.6, a=88: -3270.2, a=132: -2471.1, a=175: -142.1, a=176: -71.2, a=177: -0.0
       bits 1024, k = 710: pair term dominant up to l = 708 (0.997 k); sum <= 2 x pair term up to l = 708 (0.997 k)
          log10 of the a-terms at l = k: a=2: -604.5, a=3: -905.9, a=177: -40457.4, a=355: -54044.0, a=532: -40570.1, a=708: -600.9, a=709: -300.6, a=710: -0.0
    C. exact check on 5 vertices, k = 3, random triangle families (all 1024 graphs, all 10 planted sets)
       240 cases; violations of [mu rho, MIX, (1 + Delta/mu) mu rho]: [0, 0, 0]; max adv/bound: 0.871, 0.286, 0.871

### Verdict of pass 32

second AI audit: no new gap beyond the findings of runs 102 to 105; twenty carry-over notes added (status lines of rounds 1408,
1419, 1421, 1423, 1424 state conclusions that the audits do not support). R463: second AI audit: no gap found (all parts).
second AI audit: OPEN GAP stands for R451 (ii) to (iv) as stated, R453 to R455 output step, R461 (iii), and the Razborov
figure n^(0.44 k) of R464.

Next slice: from '## Round 1425 (item 85, round 1/10)'.

## Audit pass 33 (run 199, 2026-12-13): rounds 1425 to 1444 (queue items 85 and 86; carry-over check, final inequality of R477 rederived)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 25201e0382, proofs/MILESTONE_B_FILTERS_CLAUDE.md 541b7b273f (HEAD 3b47dd4, after the
notes of pass 32). Content: R468 to R487, F231 to F235, C1350 to C1363.

Scope: the twenty status entries read line by line against the verdicts of rows 26c-42zu to 26c-42zy (runs 106 to 109). In
MILESTONE_B_FILTERS_CLAUDE.md: Section 295 (Lemma CHAIN85, R477) and the run 105 note of Section 282 on the pricing were
reread completely; for Sections 286 to 305 the auditor notes of runs 106 to 109 were read in their first 900 characters
(verdicts and counterexamples), together with the checklist rows and run log. No Monte Carlo table rerun; no paper fetched.

### Findings

| round | result | verdict carried / note |
|---|---|---|
| 1425 | R468 CHAIN1 | (i)-(iii) no gap found; (iv) false unconditionally, repaired by conditioning (run 106) |
| 1426 | R469 TREE | no gap found, 13 rows reproduced (run 106) |
| 1427 | R470 UNC, F231 | OR-chain rate ERROR, exact formula, conclusion unchanged; C1350 conjecture |
| 1428 | R471 DENSE | first moment no gap found; 'forces near-exact structure' is C1351, not proved |
| 1429 | R472 SHAPE | status line states the general shape claim: ERROR (K_(5 x k/2)); OPEN GAP for (iv), C1352 |
| 1430 | R473 CORE | (ii) repaired (factor 1/beta); (iii) extension-free only; core-free term OPEN |
| 1431 | R474 ONE | no gap found, tree must not depend on X (R476) |
| 1432 | R475 CAND | status sentence false for leaves selected by K (size bias; 0.329 against 10^(-64)); (iv) / C1355 OPEN GAP |
| 1433 | R476 XS | figure 10^(-162) is 10^(-101.5) after the repair of (i); conclusion unchanged |
| 1434 | R477 CHAIN85 | combination no gap found, conditional; NEW: pricing figures corrected (MINOR, below) |
| 1435 | R478 LOCAL | no gap found with two added hypotheses |
| 1436 | R479 MIX0 | no gap found |
| 1437 | R480 CUT | status line states the cut for every certificate: ERROR (caterpillar); OPEN GAP, n^(0.18 k) for s-balanced only |
| 1438 | R481 CORECUT | no gap found, conditional on the cut hypothesis |
| 1439 | R482 SPREAD | (ii) repaired, (iii) min -> max; status line omits the cut hypothesis |
| 1440 | R483 PIECES | (ii) ERROR repaired (Janson form); conditional on the cut |
| 1441 | R484 ANCHOR | (i) repaired by hypothesis; recursion is a heuristic |
| 1442 | R485 CAL | Rossman: constant k, two densities, not planted; 'converged to a published theorem' is an extrapolation |
| 1443 | R486 | planted case at growing k is Blasiok-Meierhofer, not CKR |
| 1444 | R487 | no gap found; break one step earlier (MINOR) |

NEW (MINOR, on the auditor's own figures of run 105, quoted by R477): rederivation of the pricing. From R464 (i), (ii):
c adv <= S (kappa_large + max_g P[delta^+_g(X)]) with kappa_large <= L^2 [k]_(l+1)/[n]_(l+1) for AND unions of at most l
vertices and at most L terms per approximator. One plucking step with a core of at most one vertex and P petals of size l
has positive error (1 - p^C(l,2))^P under G(n,p). Run 105 took P = p^(-C(l,2)) (error <= 1/e) and L = l! P^l. For the
inequality to bound S one needs the positive part below c adv/2 after a union bound over the S gates and the at most L^2
plucking steps of a gate: P = p^(-C(l,2)) ln(4 S L^2). Solving for S self-consistently (variant C; variant B has the union
over gates only):

Command: python3 audits/scripts/audit_r1425_r1444_pass33_pluck_price.py   (1 s)

    bits  k     p      A: e (l)      B: e (l)      C: e (l)    e_A/sqrt(k)  e_C/sqrt(k)
       64    44 0.1450    2.80 (  3)    2.18 (  3)    2.11 (  3)   0.422       0.318
      256   177 0.1396    4.73 (  6)    4.29 (  5)    4.27 (  5)   0.355       0.321
     1024   710 0.1372    8.45 ( 11)    8.18 ( 11)    8.17 ( 11)   0.317       0.307
     4096  2839 0.1359   15.76 ( 22)   15.59 ( 22)   15.58 ( 22)   0.296       0.292
    16384 11357 0.1355   30.29 ( 44)   30.19 ( 44)   30.19 ( 44)   0.284       0.283
    check: (1 - x)^(1/x) -> 1/e: 0.3678794513918439

Variant A equals the run 105 figures to two decimals (independent program; exact integer logs, no lgamma). Variants B, C:
n^2.1, n^4.3, n^8.2, n^15.6. Asymptotics: exponent = max_l (l - ln(1/p) l^3/k) = (2/3) sqrt(k/(3 ln(1/p))) = 0.272 sqrt(k)
at p = e^(-2); the logarithmic factor costs 3 l ln k/ln n in the exponent, which vanishes relative to l.
Limits of this check: it prices the method (Erdos-Rado term bound, worst core), it is not a lower bound on S; the constant c
of 'c adv' and the hypotheses (H3) to (H6) are untouched.

### Verdict of pass 33

second AI audit: no new gap beyond the findings of runs 106 to 109; twenty carry-over notes added (status lines of rounds
1429, 1432, 1437, 1442, 1443 state conclusions that the audits do not support). second AI audit: OPEN GAP stands for
R472 (iv) / C1352, R475 (iv) / C1355 / (H5), R480 (ii) / C1359 (and what inherits it: R481 to R484 are conditional on
s-balanced certificates). R477: no gap found in the combination, conditional on four unproved hypotheses; pricing figures
corrected (MINOR).

Next slice: from '## Round 1445 (item 87, round 1/10)'.

## Audit pass 34 (run 199, second part, 2026-12-13): rounds 1445 to 1464 (queue items 87 and 88; carry-over check, R507 verified exactly)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md and proofs/MILESTONE_B_FILTERS_CLAUDE.md as of HEAD e56cc7a (after the notes
of pass 33; blob hashes in the checklist row). Content: R488 to R507, F237 to F243, C1364 to C1379.

Scope: the twenty status entries read line by line against the verdicts of rows 26c-42zz to 26c-42zzzzz (runs 109 to 111).
In MILESTONE_B_FILTERS_CLAUDE.md: Section 325 and Lemma COUPLING (i), (ii) of Section 321 were reread completely; for
Sections 306 to 324 the auditor notes were read in their first 1000 characters; Sections 312, 322, 323 have no auditor note
and were not reread (their verdict is taken from the checklist rows). No Monte Carlo table rerun.

### Findings

| round | result | verdict carried / note |
|---|---|---|
| 1445 | R488 | (ii) repaired for large nu; status line states (iv): OPEN GAP (ratio against excess), superseded by F237 |
| 1446 | R489 | (i)-(iii) no gap found; status line states (iv): OPEN GAP |
| 1447 | R490 | (ii) no gap found; (i), (iii), (iv) not checked |
| 1448 | R491 | (i) no gap found (bookkeeping MINOR); (iv) and 'C1367 is not an obstruction' are a sketch, no verdict |
| 1449 | R492, F237 | no gap found; constant 0.975 (MINOR) |
| 1450 | R493, F238 | slice sentence ERROR (error 0 for T_m(x_(-e))); repaired with minterm width |
| 1451 | R494, F239 | no finding recorded; not reread |
| 1452 | R495 | (iii) withdrawn by the author (R496) |
| 1453 | R496, F240 | (iv) MINOR; (v) GAP repaired (count resampling) |
| 1454 | R497, F241 | (ii) OPEN GAP; F241 unaffected |
| 1455 | R498, F242 | no gap found |
| 1456 | R499 | no gap found; (k/n)^3 scaling (MINOR) |
| 1457 | R500, F243 | no gap found |
| 1458 | R501 | no gap found; max not sum; half-rank range |
| 1459 | R502 | no gap found; planted side needs t >= C(k,2) + 27 C ln n |
| 1460 | R503 | no gap found; wording of the path example |
| 1461 | R504 | no gap found |
| 1462 | R505 | no gap found |
| 1463 | R506 | ERROR (i), GAP (ii), repaired by Lemma SUB (run 111) |
| 1464 | R507 | no gap found; NEW exact check below |

NEW test (R507). Rederived: f(A) = sum_S q^|S| (1-q)^(N-|S|) 2^(-rank(A_S)/2). Sets of size <= 1 have rank 0; a 2-set has
rank 2 iff it is an edge; a 3-set has rank 2 iff it contains an edge (rank of an alternating 3 x 3 matrix is 0 or 2). So
f = 1 - (1/2) [e q^2 (1-q)^(N-2) + T q^3] + O(q^4) = 1 - (e/2) q^2 + ((e (N-2) - T)/2) q^3 + O(q^4), and
e (N-2) - T = sum over 3-sets of (number of edges - 1)^+ >= 0. Target (1 - q^2/2)^r has no cubic term.

Command: python3 audits/scripts/audit_r1445_r1464_pass34_smallq.py   (6 s)

    graphs tested (N = 2..5, nonempty): 1094  matchings: 38
    (a) expansion 1 - e q^2/2 + ((e(N-2) - T)/2) q^3 violated: 0
    (b) r <= nu <= e, e = r iff matching, f = target for matchings violated: 0
    (c) C1377 violated at q = i/200: 0  max f/target: 1.0

### Verdict of pass 34

second AI audit: no new gap beyond the findings of runs 109 to 111; twenty carry-over notes added (status lines of rounds
1445, 1446, 1448, 1450, 1452, 1454 state conclusions that the audits do not support or that the author later withdrew).
second AI audit: OPEN GAP stands for R488 (iv), R489 (iv), R497 (ii). R507: second AI audit: no gap found.

Next slice: from '## Round 1465 (item 89, round 1/10)'.

## Audit pass 35 (run 199, third part, 2026-12-13): rounds 1465 to 1484 (queue items 89 and 90; carry-over check, R508 (ii) verified)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md b965b3e0ec, proofs/MILESTONE_B_FILTERS_CLAUDE.md 1834b86fc7 (HEAD 1adc1ce6, after the notes of
pass 34). Content: R508 to R527, F244 to F246, C1380 to C1392.

Scope: the twenty status entries read line by line against the verdicts of rows 26c-42zzzzz, 26c-42zzzzzz, 26c-42zzzzzzz
(runs 111 to 113). In MILESTONE_B_FILTERS_CLAUDE.md: Section 326 reread completely; for Sections 327 to 345 the auditor
notes were read in their first 850 characters; sections without a note in the body (330 to 332, 334 to 337, 340, 344, 345)
were not reread and their verdict is taken from the checklist rows. No author script rerun.

### Findings

| round | result | verdict carried / note |
|---|---|---|
| 1465 | R508 | (i) no gap found; (ii) NEW check, confirmed; two MINOR; endpoint remark proved |
| 1466 | R509 | no gap found (principal-submatrix recursion); C1382 proved later (R544) |
| 1467 | R510 | (i) no gap found; (ii) side clause ERROR, unused |
| 1468 | R511 | no gap found; injection sufficient only |
| 1469 to 1471 | R512, R513, R514, F244 | no finding recorded; not reread; F244 heuristic |
| 1472 to 1474 | R515, R516, R517 | R515 (i) no gap found; C1387 false at 9 vertices (F245) |
| 1475, 1476 | R518, R519 | no gap found |
| 1477 | R520 | (i) proof repaired |
| 1478 | R521 | (i) completed by auditor lemma; C1388 (a) false |
| 1479 | R522, F245 | reproduced |
| 1480 | R523 | (i) no gap found; (ii) ERROR (one-sided fill count); C1389 false as stated |
| 1481 | R524, F246 | reproduced; C1390 sufficient only |
| 1482 | R525 | reproduced; flat objective (MINOR) |
| 1483 | R526 | (i) no gap found; (ii) bound column unchecked |
| 1484 | R527 | (i) no gap found; C1392 evidence only |

NEW test (R508). Derivation of the endpoint remark: f(q) = sum_S q^|S| (1-q)^(N-|S|) 2^(-rank(A_S)/2); at q = 1 only
|S| = N and |S| = N - 1 contribute to f'(1) = N 2^(-r) - sum_v 2^(-rank(A_(V-v))/2). rank(A_(V-v)) is 2r or 2r - 2, so
f'(1)/f(1) = N - (N - d) - 2d = -d. With t = 1 - q^2/2: g' = ((f'/f) ln t + (ln f) q/t)/(r ln^2 t), at q = 1:
(d ln 2 - 2 r ln 2)/(r ln^2 2) = -(2r - d)/(r ln 2). d <= 2r: rank drops at v iff e_v is in col(A).

Command: python3 audits/scripts/audit_r1465_r1484_pass35_interp.py   (16 s)

    graphs: 32767  matchings: 75
    (a) non-matchings: points with D > 0 (relative 1e-9): 0  largest relative D: 0.000e+00 at graph 37, q = 1.00
    (b) matchings: max |g - 1| = 2.22e-12 ; non-matchings: min g on q <= 0.99 = 1.000093
    (c) C5: ['2.28', '2.04', '2.01', '1.76', '1.43', '1.00']
    (d) max |g'(1) + (2r - d)/(r ln 2)| = 1.11e-16 ; graphs with d > 2r: 0 ; graphs with g'(1) = 0 (d = 2r): 14323

Reading: (a) 'graph 37, q = 1.00' with relative D = 0 is the equality case d = 2r of (d), not a violation. (c) the row is
q = 0.1, 0.25, 0.27, 0.5, 0.8, 1: the section prints 2.04 under q = 0.27.
Limits: 100 grid points, order 6 only; doubles (relative threshold 1e-9); between grid points monotonicity is not proved.

### Verdict of pass 35

second AI audit: no new gap beyond the findings of runs 111 to 113; twenty carry-over notes added (status lines of rounds
1473, 1474, 1478, 1480 state conclusions that later rounds or the audits refute: C1387, C1388 (a), the min-fill table).
R508: second AI audit: no gap found (two MINOR). C1381, C1383, C1386, C1391, C1392 are conjectures.

Next slice: from '## Round 1485 (item 91, round 1/10)'.

## Audit pass 36 (run 200, 2026-12-13): rounds 1485 to 1504 (queue items 91 and 92; carry-over check, F259 and C1376 verified)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 08560ba639, proofs/MILESTONE_B_FILTERS_CLAUDE.md 5f4d6a7625 (HEAD e3f311d3, after the notes of
pass 35). Content: R528 to R547, F247 to F263, C1393 to C1404.

Scope: the twenty status entries read line by line against the verdicts of rows 26c-42zzzzzzz to 26c-42zzzzzzzzzzzzz
(runs 113 to 116). In MILESTONE_B_FILTERS_CLAUDE.md: Sections 346 to 356, 361, 363, 364 read completely (author text and
auditor notes, unlike passes 33 to 35 which read 850 characters per note); Sections 357 to 360, 362, 365 to 367: headings,
conjecture statements (C1398 to C1401) and all auditor notes read completely, author text not reread. No author script rerun.

### Findings

| round | result | verdict carried / note |
|---|---|---|
| 1485 | R528, F247 | (i) no gap found; MINOR misprint; C1392 false (14, 16 vertices) |
| 1486 | R529, C1393 | (i) no gap found; C1393 false at 12 vertices |
| 1487 | R530 | confirmed independently; finite verification, superseded by R544 |
| 1488 | R531, C1394 | no gap found; C1394 false at 10 vertices |
| 1489 | R532, F248, C1395 | reproduced; C1395 false at 8 vertices |
| 1490 | R533, C1396 | ERROR in table (max b(U) = 8); certificate for N <= 6 correct |
| 1491 | R534 | no gap found; revised C1396 retired |
| 1492 | R535, F250, F251 | reproduced; ERROR in one descriptive sentence |
| 1493 | R536, C1397 | J1-FORM no gap found; C1397 false (implies C1394) |
| 1494 | R537, F253 | no gap found; MINOR |
| 1495 | R538, C1398 | reproduced; MINOR; C1398 false (implies N_bad <= P1 at j = 1) |
| 1496 | R539, C1399 | N = 9 run never re-run; C1399 false |
| 1497 | R540, C1400 | lemma no gap found; C1400 false |
| 1498 | R541, F257, F258 | confirmed |
| 1499 | R542, F259 | NEW check: confirmed; MINOR (failure range) |
| 1500 | R543, C1401 | EXPAND no gap found; two-step data not audited |
| 1501 | R544 | no gap found; NEW direct exact test of C1376 |
| 1502 | R545, C1402 | threshold GAP repaired (run 116); C1402 false |
| 1503 | R546, C1403 | revised C1402 and C1403 false |
| 1504 | R547, C1404 | implication correct, between false statements |

NEW test 1 (F259, Section 361.3). Reduction: X_A >= 1 iff S is not independent, so P(X_A >= 1) = 1 - I_A(q) and
F_1^e = (1 - I_A) - q^2 - (1 - q^2)(1 - I_(B_e)) = (1 - q^2) I_(B_e) - I_A. The LP value max_w min_j sum_e w_e F_j^e is at
most max_w sum_e w_e F_1^e = max_e F_1^e.

Command: python3 audits/scripts/audit_r1485_r1504_pass36_f259_j1.py experiments/s41/r1499_girth5_big.txt   (0.2 s)

    line 4: N = 19, |E| = 34, degrees [3, 4]
      q^2 coefficients |E| - 1 - |E(B_e)| over pivots: [-3, -1] ; equal to 1 - (d_u-2)(d_v-2) for every pivot: True
      max_e F_1^e(q) < 0 for q in [0.001, 0.107] (107 grid points of 0.001..0.399, contiguous: True)
      most negative value of max_e F_1^e: -9.145e-04 at q = 0.062
      q = 0.062: max_e F_1^e = -9.145e-04
      q = 0.065: max_e F_1^e = -9.113e-04
    line 9: N = 20, |E| = 38, degrees [3, 4]
      q^2 coefficients |E| - 1 - |E(B_e)| over pivots: [-3, -1] ; equal to 1 - (d_u-2)(d_v-2) for every pivot: True
      max_e F_1^e(q) < 0 for q in [0.001, 0.115] (115 grid points of 0.001..0.399, contiguous: True)
      most negative value of max_e F_1^e: -9.645e-04 at q = 0.065
      q = 0.062: max_e F_1^e = -9.596e-04
      q = 0.065: max_e F_1^e = -9.645e-04

Reading: the author's LP optima (-9.1e-4 at 0.062, -9.6e-4 at 0.065) coincide with the level-1 single-pivot maxima, so
F259 is confirmed and j = 1 is the binding level. Limits: grid step 0.001, doubles; only the upper bound max_e F_1^e was
computed (it suffices for F259), not the LP itself.

NEW test 2 (C1376, Section 363.4 (ii)). Exact integers; W(L) = sum_x (-1)^(Q(x)+L.x) k^|x| (20-k)^(N-|x|), test
|W| 20^(2r) <= (400 - 2k^2)^r 20^N in 128-bit arithmetic.

Command: gcc -O2 -o c1376 audits/scripts/audit_r1485_r1504_pass36_c1376_direct.c; ./c1376 N (N = 2..7); ./c1376 N cnt 200

    N=6 alternating parts=32768 linear parts each=64
      p=k/20, k=1..10 (claimed range): triples=20971520 violations=0 equalities=1183769 max ratio=1.000000000000
      p=k/20, k=11..19 (outside the hypothesis): triples=18874368 violations=16066890 by r: r=0:0 r=1:135113 r=2:8103847 r=3:7827930
    N=7 alternating parts=2097152 linear parts each=128
      p=k/20, k=1..10 (claimed range): triples=2684354560 violations=0 equalities=118185749 max ratio=1.000000000000
      p=k/20, k=11..19 (outside the hypothesis): triples=2415919104 violations=2088504688 by r: r=0:0 r=1:802298 r=2:262858680 r=3:1824843710
    N=8 alternating parts=30000 ... triples=76800000 violations=0 equalities=3445944
    N=10 alternating parts=3000 ... triples=30720000 violations=0 equalities=1343100
    N=12 alternating parts=300 ... triples=12288000 violations=0 equalities=568329

(N = 2..5 also run: 0 violations; 47 s for N = 7, 3 s for the samples.) Limits: p on the grid k/20 only; N >= 8 sampled.

### Verdict of pass 36

second AI audit: no new gap beyond the findings of runs 113 to 116; twenty carry-over notes added (status lines of rounds
1486, 1488, 1494, 1497 name as 'the remaining step' conjectures that are false: C1393, C1394, C1400; lines of rounds 1502
to 1504 present C1402, C1403 as holding in all tests, both are false). F259: second AI audit: no gap found (one MINOR).
C1376 as a consequence of R544 and R503: second AI audit: no gap found.

Next slice (done in pass 37): from '- Round 1505 (topic check)'.

## Audit pass 37 (run 200, second part, 2026-12-13): rounds 1505 to 1524 (queue items 93 and 94; carry-over check, Theorem 377.2 and CUBIC-BIAS verified)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 978848b85a, proofs/MILESTONE_B_FILTERS_CLAUDE.md 5834adaffe (working tree of pass 36 on top of
HEAD 47786173). Content: R548 to R567, F264 to F274, C1405 to C1415.

Scope: the twenty status entries read line by line against the verdicts of rows 26c-42zzzzzzzzzzzzz to
26c-42zzzzzzzzzzzzzzzz and 26c-43a (runs 116 to 119, 125). In MILESTONE_B_FILTERS_CLAUDE.md, Sections 368 to 389 were read
completely (author text and auditor notes). No author script rerun.

### Findings

| round | result | verdict carried / note |
|---|---|---|
| 1505 | R548, C1405 | implication correct; uses the false C1403 |
| 1506 | R549, F265 | reproduced (author script) |
| 1507 | R550, F266, C1406 | no gap found; C1406 false for general nu |
| 1508 | R551 | no gap found; MINOR count |
| 1509 | R552 | no gap found |
| 1510 | R553, C1407 | reduction correct; C1407 false from m = 16 at s = 1/2 |
| 1511 | R554 | reproduced, exact certificate |
| 1512 | R555, F271, C1409 | F271 confirmed; C1409 false from m = 9 at s = 1/2 |
| 1513 | R556 | reproduced |
| 1514 | R557 | reproduced; NEW direct exact test of Theorem 377.2 |
| 1515 | R558 | no gap found; heterogeneous R544 completed; MINOR constant |
| 1516 | R559, C1410 | no gap found; MINOR inherited threshold |
| 1517 | R560, C1411 | no gap found; conditional, superseded |
| 1518 | R561, F273, C1412 | no gap found |
| 1519 | R562 | no gap found; MINOR thresholds 837 / 1667 |
| 1520 | R563, C1413 | no gap found; MINOR |
| 1521 | R564 | no gap found; NEW exhaustive test of CUBIC-BIAS |
| 1522 | R565, F274, C1414 | no gap found; MINOR rate |
| 1523 | R566, C1415 | no gap found; multi-stars incomplete (author's F277) |
| 1524 | R567 | reproduced; 'reduced to C1415' is an OPEN GAP as stated (run 125) |

NEW test 1 (Theorem 377.2). W = sum_x (-1)^(C(x)) k^|x| (20-k)^(N-|x|), t = k(20-k); test
W^2 (2*200^3)^nu <= (2*200^3 - t^3)^nu 20^(2N) in 128-bit integers; nu = 0, 1, 2 by direct search for two disjoint monomials.

Command: gcc -O2 -o nu2 audits/scripts/audit_r1505_r1524_pass37_nu2_direct.c; ./nu2 6; ./nu2 7 200000 200; ./nu2 8 100000 200;
./nu2 6 300000 200 4; ./nu2 7 100000 200 3; ./nu2 8 50000 200 4

    N=6 monomial triples=20 cubics: nu=0:1 nu=1:59048 nu=2:989527  quadratic density 0/8
      forms (L = 0, Q = 0; the statement of 377.2), p=k/20, k=1..10: pairs=10485760 violations=0 equalities=10 max ratio=1.000000000000 (nonzero cubics: 0.999929)
      with all linear parts (not claimed by 377.2): triples=671088640 violations=0 max ratio=1.000000000000 (nonzero cubics: 0.999929)
    N=7 monomial triples=35 cubics: nu=0:285 nu=1:13735 nu=2:185980  quadratic density 0/8
      forms ...: pairs=2000000 violations=0 equalities=2850 max ratio=1.000000000000 (nonzero cubics: 0.999929)
      with all linear parts (not claimed by 377.2): triples=256000000 violations=0
    N=8 monomial triples=56 cubics: nu=0:3 nu=1:1323 nu=2:98674  quadratic density 0/8
      forms ...: pairs=1000000 violations=0 equalities=30 max ratio=1.000000000000 (nonzero cubics: 0.999929)
      with all linear parts (not claimed by 377.2): triples=256000000 violations=0
    N=6 ... quadratic density 4/8: triples=192000000 violations=0 max ratio=0.998936038469
    N=7 ... quadratic density 3/8: triples=128000000 violations=0 max ratio=0.990942639791
    N=8 ... quadratic density 4/8: triples=128000000 violations=0 max ratio=0.959486468691

(N = 3, 4, 5 exhaustive as well: 0 violations. The count 989527 of cubics with nu = 2 on 6 variables agrees with run 116.
The equalities are the zero form.) Limits: p on the grid k/20; N = 7, 8 sampled; for N >= 9 (nu = 3 possible) nothing is claimed.

NEW test 2 (Lemma CUBIC-BIAS, 385.1).

Command: gcc -O2 -o cb audits/scripts/audit_r1505_r1524_pass37_cubic_bias.c -lm; ./cb N 1 (N = 3, 4, 5); ./cb 6 0; ./cb 6 2

    N=5 mode=1: polynomials=33554432, values of p=12 (k/20 for k=1..10, e^-2, 0.01): violations=0, max ratio=1.000000000000, max ratio with nonzero cubic part=0.999996 (p=0.0100, cubic mask 1)
    N=6 mode=0: polynomials=67108864, values of p=12 (...): violations=0, max ratio=1.000000000000, max ratio with nonzero cubic part=0.999996 (p=0.0100, cubic mask 1)
    N=6 mode=2: polynomials=67108864, values of p=12 (...): violations=0, max ratio=0.999977020517, max ratio with nonzero cubic part=0.999977 (p=0.0100, cubic mask 492560)

Limits: doubles with tolerance 1e-12 (the right side has half-integer powers); 12 values of p; at N = 6 one quadratic part
per cubic part, not all.

### Verdict of pass 37

second AI audit: no new gap beyond the findings of runs 116 to 119 and 125; twenty carry-over notes added (status lines of
rounds 1507 to 1514 name as targets the conjectures C1406, C1407, C1409, false for general nu; lines of rounds 1520 to 1524
say the cubic case 'is reduced to' a structure statement, which is an OPEN GAP as stated). Theorem 377.2 (nu <= 2) and
Lemma CUBIC-BIAS: second AI audit: no gap found.

Next slice: from '- Round 1525 (topic check)'.


## Audit pass 38 (run 201, 2026-12-13): rounds 1525 to 1544 (queue items 95 and 96; carry-over check, SPARSE-VDC and SPLIT-PIVOT verified exhaustively)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 92d19ec2e9, proofs/MILESTONE_B_FILTERS_CLAUDE.md 964d7b3f21 (HEAD 1e17245a).
Content: R568 to R587, F275 to F288, C1416 to C1429.

Scope: the twenty status entries read line by line against the verdicts of rows 26c-42zzzzzzzzzzzzzzzzz to
26c-42zzzzzzzzzzzzzzzzzzz, 26c-43, 26c-43b (runs 119 to 121, 160, 162). In MILESTONE_B_FILTERS_CLAUDE.md, Sections 390 to 409
were read completely (author text and auditor notes, about 137 KB). The F entries F275 to F288 were read only as they appear
inside these sections. No author script rerun. Proof of AVG-DELETION (407.1) rederived by hand.

### Findings

| round | result | verdict carried / note |
|---|---|---|
| 1525 | R568, F275 | no gap found |
| 1526 | R569, F276 | ERROR in the constant of 391.1 (repaired, run 119); 391.2 OPEN GAP (superseded by 396.4) |
| 1527 | R570 | 392.2 no gap found; write-up audited in rows 26c-43* |
| 1528 | R571, F277, C1416 | no gap found; STS-SIGMA re-confirmed on 6000 samples |
| 1529 | R572, F278 | no gap found; NEW MINOR: planted bound at C(k,2) = N^0.76 vacuous for N < 2^399 |
| 1530 | R573, C1417 | no gap found; conditional (Kaufman-Lovett quoted; C1417; middle regime) |
| 1531 | R574, F279, C1418 | no gap found; NEW exhaustive test of SPARSE-VDC; NEW MINOR: C1418 needs a range of k |
| 1532 | R575, F280, C1419 | no gap found; rate is in (n - k)^2; MINOR crossover |
| 1533 | R576, F281, C1420 | numerical; C1420 corrected (run 120); NEW: STS rows of 397.6 reproduced |
| 1534 | R577 | summary; quadratic case as audited in run 116 |
| 1535 | R578, F282, C1421 | no gap found; MINOR threshold 3688 |
| 1536 | R579, F283, C1422 | no gap found; vacuous below n - k of about 1.25e7 |
| 1537 | R580, F284, C1423, C1424 | no gap found for fixed s; C1423 proved in 403.1 |
| 1538 | R581, F285, C1425 | no gap found; MINOR (j >= 3, rate /s, 403.4 sentence) |
| 1539 | R582, F286 | no gap found; 'copies' are subgraph copies |
| 1540 | R583, F287, C1426 | no gap found; MINOR (iii) |
| 1541 | R584, F288, C1427 | no gap found; experiment not rerun |
| 1542 | R585, C1428 | no gap found; rederived |
| 1543 | R586, C1429 | SPLIT-PIVOT no gap found, NEW exhaustive test; reduction to C1429: gap repaired in run 121 (target C1430) |
| 1544 | R587 | 'general cubic case reduced to C1429': OPEN GAP as stated (null half: C1430; planted half needs C1428 in addition); join patterns only for fixed H |

NEW test 1 (SPARSE-VDC, 396.1, d = 3 and d = 2; SPLIT-PIVOT, 408.1, q_1 = p and q_1 = p/2). Left sides from truth tables,
all linear parts at once by a Walsh-Hadamard transform; right sides from integer counts of the 3^N coordinate states by
(size, rank); p = k/20 (k = 1..10), e^(-2), 0.01; a violation is lhs > rhs + 1e-12.

Command: gcc -O2 -o ss audits/scripts/audit_r1525_r1544_pass38_sparse_split.c -lm; ./ss N 1 (N = 3, 4, 5); ./ss N 3 (N = 4, 5, 6);
./ss 6 0; ./ss 6 2

    N=5 mode=1 cubic masks [0,1024): polynomials=33554432, values of p=12 (k/20 for k=1..10, e^-2, 0.01)
      SPARSE-VDC d=3     violations=0, max ratio=1.000000000000, max ratio with nonzero cubic part=1.000000 (p=0.5000, cubic mask 1)
      SPLIT-PIVOT q1=p   violations=0, max ratio=1.000000000000, max ratio with nonzero cubic part=0.999997 (p=0.0100, cubic mask 1)
      SPLIT-PIVOT q1=p/2 violations=0, max ratio=1.000000000000, max ratio with nonzero cubic part=0.999997 (p=0.0100, cubic mask 1)
    N=6 mode=3 (SPARSE-VDC, d = 2): polynomials=2097152, values of p=12: violations=0, max ratio=1.000000000000, with nonzero quadratic part=1.000000000000
    N=6 mode=0 cubic masks [0,1048576): polynomials=67108864, values of p=12 (k/20 for k=1..10, e^-2, 0.01)
      SPARSE-VDC d=3     violations=0, max ratio=1.000000000000, max ratio with nonzero cubic part=1.000000 (p=0.5000, cubic mask 1)
      SPLIT-PIVOT q1=p   violations=0, max ratio=1.000000000000, max ratio with nonzero cubic part=0.999997 (p=0.0100, cubic mask 1)
      SPLIT-PIVOT q1=p/2 violations=0, max ratio=1.000000000000, max ratio with nonzero cubic part=0.999997 (p=0.0100, cubic mask 1)
    N=6 mode=2 cubic masks [0,1048576): polynomials=67108864, values of p=12 (k/20 for k=1..10, e^-2, 0.01)
      SPARSE-VDC d=3     violations=0, max ratio=1.000000000000, max ratio with nonzero cubic part=1.000000 (p=0.5000, cubic mask 188)
      SPLIT-PIVOT q1=p   violations=0, max ratio=0.999979044535, max ratio with nonzero cubic part=0.999979 (p=0.0100, cubic mask 492560)
      SPLIT-PIVOT q1=p/2 violations=0, max ratio=0.999979361273, max ratio with nonzero cubic part=0.999979 (p=0.0100, cubic mask 492560)

(N = 3, 4 mode 1 and N = 4, 5 mode 3: 0 violations as well. The ratio 1 with zero cubic part is the trivial case rhs = 1,
lhs = 1 for the zero polynomial.) Equality in SPARSE-VDC by hand: P = x_1 x_2 x_3, p = 1/2: bias = 3/4, lhs = 9/16; S is
everything, rank M_h = 2 unless h misses {1, 2, 3} (probability 1/8), rhs = 7/16 + 1/8 = 9/16.
Limits: doubles with tolerance 1e-12; 12 values of p; at N = 6 one quadratic part per cubic part; only the null inequalities
(the planted versions are the null ones for P_K on fewer coordinates in the case of SPARSE-VDC; the planted sketch of
SPLIT-PIVOT was not tested); d >= 4 not tested here (run 119: d = 4 at N = 6, a few polynomials).

NEW test 2 (STS rows of the Monte Carlo table 397.6, never re-run before).

Command: python3 audits/scripts/audit_r1525_r1544_pass38_sts_mc.py 2000 201

    p = 0.135335, s = 0.234039, pi_0 = 0.0466804, samples = 2000, seed = 201
    m = 5, N = 31: SPARSE-VDC functional 0.421969 (se 0.007525); CUBIC-BIAS functional 0.8610 (se 0.0011); STS-SIGMA violations 0 (odd supports checked: 1027)
    m = 6, N = 63: SPARSE-VDC functional 0.068002 (se 0.002934); CUBIC-BIAS functional 0.7214 (se 0.0013); STS-SIGMA violations 0 (odd supports checked: 981)
    m = 7, N = 127: SPARSE-VDC functional 0.000602 (se 0.000093); CUBIC-BIAS functional 0.5066 (se 0.0013); STS-SIGMA violations 0 (odd supports checked: 996)

Text (200 samples): m = 6: 0.0641, 0.725; m = 7: 0.000387, 0.499. Consistent (the m = 7 SPARSE-VDC mean is heavy-tailed;
the author's standard error is not printed, mine with 200 samples would be about 0.0003). Random-cubic rows not re-run.

NEW computation 3 (size of the planted corollary of STS-BIAS, 394.3).

Command: python3 audits/scripts/audit_r1525_r1544_pass38_sts_planted_threshold.py

    null m=10: ln bound=-2.049 r=1 ... null m=40: ln bound=-2.403e+07 r=8      (as in the run 119 note of 394.4)
    C(k,2)=N^0.76: planted bound <1 first (and for the next 40 m) at m=437; smaller m with bound < 1: [399, 403, 408, ..., 435]
    C(k,2)=N^0.75: ... at m=235; smaller m with bound < 1: [219, 223, 224, 227, 228, 231, 232, 233]
    C(k,2)=N^0.70: ... at m=69; smaller m with bound < 1: [66]
    C(k,2)=N^0.60: ... at m=30; smaller m with bound < 1: [27, 28]
    C(k,2)=N^0.50: ... at m=18; smaller m with bound < 1: []

So 'planted advantage as small for C(k,2) <= N^0.76' is an asymptotic statement whose first nontrivial instance at the
endpoint has N = 2^399 (1.3e120). MINOR; nothing depends on it. (A first version of this remark, written from the
'first m' line alone, said 'vacuous for every m <= 436'; the list of smaller m corrected it before commit.)

### Verdict of pass 38

second AI audit: no new gap beyond the findings of runs 119 to 121 and 162; twenty carry-over notes added (the status
lines of rounds 1526, 1533, 1543 state as in place a constant, a conjecture and a reduction that earlier audits corrected;
the line of round 1544 says the general cubic case 'is reduced to' C1429, which is an OPEN GAP as stated). SPARSE-VDC
(d = 2, 3) and SPLIT-PIVOT: second AI audit: no gap found. Two new MINOR remarks (394.3 size; C1418 range of k).

Next slice: from '- Round 1545 (topic check)'.


## Audit pass 39 (run 202, 2026-12-13): rounds 1545 to 1564 (queue items 97 and 98; carry-over check, literature lead for the inheritance core, tables 423.2 and 425.3)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md caaec91c3e, proofs/MILESTONE_B_FILTERS_CLAUDE.md 720b9822d5 (HEAD fe606f7).
Content: R588 to R607, F289 to F304, C1430 to C1443.

Scope: the twenty status entries read line by line against the verdicts of runs 121 to 124 and 162. In
MILESTONE_B_FILTERS_CLAUDE.md, Sections 410 to 429 (lines 15121 to 15856, about 117 KB) were read completely, author text and
auditor notes. F entries read only as they appear inside these sections. No author script rerun. No proof was rederived from
scratch in this pass except the points marked NEW; the 'no gap found' verdicts below are those of runs 121 to 124.

### Findings

| round | result | verdict carried / note |
|---|---|---|
| 1545 | R588, F289, C1430 | no gap found (conditional on quoted U^3 inverse, Kaufman-Lovett); BIAS-COMPARE superseded by INVERSE-COMPARE |
| 1546 | R589, F290 | no gap found; 'equivalent' is 'implied by'; NEW: literature lead L |
| 1547 | R590, F291, C1431 | no gap found |
| 1548 | R591, F292, C1432 | no gap found |
| 1549 | R592, C1433 | theorem: no gap found, with the author's amendment 420.1; Corollary: ERROR repaired (run 122); C1433 false as stated |
| 1550 | R593, C1434, C1435 | no gap found |
| 1551 | R594, F293 | no gap found (conditional on Kaufman-Lovett); RAINBOW-BOX is sharper |
| 1552 | R595, F294, C1436 | no gap found; C1436 false as stated (C1436') |
| 1553 | R596, C1437 | no gap found; C1437 untested |
| 1554 | R597 | summary; 'same inheritance core' not proved equivalent; null side only (OPEN GAP as stated for the cubic case, run 162) |
| 1555 | R598, F295 | no gap found; proof of LOCAL-QUAD corrected (run 123) |
| 1556 | R599, F296 | no gap found; NEW MINOR M1: status line overstated |
| 1557 | R600, F297 | no gap found |
| 1558 | R601, F298, C1438 | no gap found; one proof line corrected (run 123); NEW: exact values of 423.2 for m <= 5 (T2) |
| 1559 | R602, F299, C1439 | no gap found; C1439 not well posed |
| 1560 | R603, F300, C1440 | no gap found in R603; F300 gap repaired (run 123); 'C1440 implies the cubic case': OPEN GAP as stated; NEW: table 425.3 reproduced (T1) |
| 1561 | R604, F301, C1441 | no gap found; 'C1441 implies the cubic case': OPEN GAP as stated |
| 1562 | R605, F302, C1442 | no gap found; false remark of 427.3 annotated |
| 1563 | R606, F303 | gap repaired (run 124) |
| 1564 | R607, F304, C1443 | Claim correct, two constants corrected (run 124) |

### L. Literature lead for the null half of C1417 (NEW; NOT verified against the PDF)

Source read in this run through a web-fetch agent (abstract page and a truncated HTML copy of arXiv 2212.13728v2): J. Briet,
D. Castro-Silva, 'Random restrictions of high-rank tensors and polynomial maps', Discrete Analysis 2024.
As reported: Theorem 1.8: for every d and sigma, eps in (0,1] there are kappa(d, sigma) > 0 and R(d, sigma, eps) such that
for every natural rank function rk on polynomial maps of degree <= d and every phi with rk(phi) >= R,
P_(I ~ [n]_sigma)(rk(phi restricted to I) >= kappa rk(phi)) >= 1 - eps, where the restriction sets the coordinates outside I
to ZERO (Definition 1.7), the same convention as P_S in COUPLING-D. No hypothesis on the field or the characteristic appears
in the statement. The Schmidt rank prank (least r with P = Q_1 R_1 + ... + Q_r R_r + Q_(r+1), deg Q_i + deg R_i <= d,
deg Q_(r+1) < d) is stated to be natural. Theorem 1.4 / Corollary 1.5 give the tensor version with explicit constants
(kappa = (ln 2/3)(sigma/4)^d for sigma < 1/2, probability 1 - C e^(-kappa rk)) for slice, partition and analytic rank.

Deduction (auditor; each step is short, the two quoted inputs were not read):
(a) r3(P) <= 2 prank(P) + 1 for a cubic (each product is linear times degree <= 2). So r3(P) large forces prank(P) large.
(b) Theorem 1.8 with d = 3, sigma = q, eps = eta: prank(P_S) >= kappa prank(P) with probability >= 1 - eta.
(c) r3(P_S) <= c implies, by R3-CORR (412.1), a quadratic q1 with bias(P_S + q1) >= 2^(-c/2), and a biased cubic over F2 has
bounded Schmidt rank (quoted: Haramaty-Shpilka 2010 for cubics, or Kaufman-Lovett / Bhowmick-Lovett; not read): prank(P_S) <= C(c).
Hence r3(P) > R(c, eta) implies P_S(r3(P_S) <= c) < eta, which is the null half of C1417 as used in DIRECT-NULL (411.1).
With DIRECT-NULL and LOW-R3 this would give the NULL side of the cubic case of C1373 (bias_p P small for high r3).

Limits. (1) Qualitative only (R(d, sigma, eps) for polynomials is not explicit in what was read; the tensor version is
quantitative, and Corollary 1.5 with one set I for the three legs is close to the U^3 form, but C1437 uses a split
(S1, S1^c, S1^c), which is a different restriction). (2) It does NOT touch the planted half: the OPEN GAP recorded at rounds
1544, 1554, 1560, 1561 stands. (3) The agent's copy was truncated after Section 3's first definitions; the naturality of
prank and the exact wording of Theorem 1.8 must be checked against the PDF by a human before any registry entry is changed.
No shared file was touched for this lead.

### M1 (NEW, MINOR): the status line of round 1556

R599 needs Delta <= n^(2 - 4 delta - eps)/C. This is a statement about delta: the exponent 2 - 4 delta is 1 at delta = 1/4 and
tends to 0 at delta = 1/2. For delta >= 1/4 the class does not contain cubics of primal degree n (triangle parity,
Delta = 2(n - 2), is covered by R599 only for delta < 1/4, as 421.3 itself says). 'Only very dense cubics, where a coordinate
meets a constant fraction of all monomials, remain' is therefore wrong for every delta > 0 (the uncovered range starts
polynomially below N = C(n,2)). Annotated at the status line; the theorem is unaffected.

### Tests (audits/scripts/audit_r1545_r1564_pass39_arank_sts.py; python3, standard library, 0.4 s)

Command: python3 audits/scripts/audit_r1545_r1564_pass39_arank_sts.py
Output:
  Part 1: table 425.3
    e3 N=7 arank=2.850 nu_ind=1
    e3 N=9 arank=2.961 nu_ind=1
    e3 N=11 arank=2.990 nu_ind=1   (nu_ind not computed at N = 11; printed value is the argument of run 123)
    K_(3,3,3) N=9 arank=1.541 nu_ind=1
    K_(4,4,4) N=12 arank=1.541     (nu_ind not computed)
    random 1/2 N=9 arank 6.19 to 6.41 nu_ind [1, 1, 1, 1, 1]
    random 1/2 N=11 arank 8.20 to 8.28 (nu_ind not computed)
  Part 2: projective STS, exact induced matching number
    m=3 N=7 lines=7 disjoint pairs=0 disjoint triples=0 induced triples=0  nu_ind = 1
    m=4 N=15 lines=35 disjoint pairs=280 disjoint triples=560 induced triples=0  nu_ind = 2
    m=5 N=31 lines=155 disjoint pairs=8680 disjoint triples=225680 induced triples=0  nu_ind = 2
T1: author values 2.85, 2.96, 2.99; 1.54, 1.54; 6.06 to 6.33; 8.16 to 8.27 (other samples): agreement. Closed form for e3
(N odd): for abs(h) even and h != 0 the slice is h 1^T + 1 h^T off the diagonal, rank 2, so E 2^(-rank) -> 1/8 and arank -> 3.
T2: the greedy values 1, 2, 2 of table 423.2 are exact. Proof: lines are 2-dimensional subspaces minus 0; two disjoint lines
are in direct sum; if L3 is disjoint from both and meets L1 + L2 in z != 0 then z = a + b with a in L1, b in L2 nonzero, and
{a, b, z} is a line inside the union that is not one of the three. For m <= 5, dim(L1 + L2) + dim L3 = 6 > m forces this.
So an induced matching of the projective STS has every three lines in direct sum (necessary; the rows m >= 6 were not rerun).

### Verdict of pass 39

Second AI audit: no new gap beyond the findings of runs 121 to 124 and 162 (OPEN GAP as stated: 'C1440 / C1441 implies the
cubic case of C1373', planted half). One new MINOR (M1). One literature lead (L) that may close the null half of C1417; it
needs a human check of the source. Not PROVEN: AI audit of the same family as the author.

Next slice: from '- Round 1565 (topic check)'.

### Addendum to pass 39 (same run): relation of lead L to the later rounds

The author proved an inheritance statement of this shape later: C1458 (analytic rank of a q-random coordinate restriction of
a trilinear form), R679, rounds 1638, 1639, proofs/C1458_PROOF_CLAUDE.md, audited in run 134 (no gap found). So lead L does not
close anything that is still open at the head of the repository. Its weight is different: (1) R679 is, in substance, the
analytic-rank case of Theorem 1.4 / Corollary 1.5 of Briet and Castro-Silva (published 2024), so it must be cited and cannot
be presented as new in any manuscript; (2) the published theorem is an independent check of R679 (compare the constants:
kappa = (ln 2/3)(sigma/4)^d there, c(q) in R679); (3) rounds 1546 to 1637 (the 'inheritance core' and its reformulations
C1417 null half, C1436', C1437, C1458, C1460, C1471, C1478) searched for a statement that was in the literature. Neither
proofs/C1458_PROOF_CLAUDE.md nor LITERATURE.md cites the paper (grep 'Castro' gives nothing in the repository).
To do with web access: read the PDF, compare Theorem 1.4 with R679 statement by statement, and append a citation entry.


## Audit pass 40 (run 203, 2026-12-13): rounds 1565 to 1584 (queue items 99 and 100; carry-over check, end-to-end exact test of EXP-MOMENT with the dual count, recheck of the repair of 449.2)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md b3a5bcea6a, proofs/MILESTONE_B_FILTERS_CLAUDE.md 720b9822d5 (HEAD 738043f).
Content: R608 to R626, F305 to F324, C1444 to C1459.

Scope: the twenty status entries read line by line against the verdicts of runs 124 to 127. In
MILESTONE_B_FILTERS_CLAUDE.md, Sections 430 to 449 (lines 15857 to 16616, about 115 KB) were read completely, author text and
auditor notes. F entries read only as they appear inside these sections. No author script rerun; the Monte Carlo tables
433.4, 435.3, 436.5, 438.1, 439.1, 447.2 not rerun. No proof was rederived from scratch in this pass except the points marked
NEW and the hand part (a) of the repair of 449.2 (recomputed); the 'no gap found' verdicts below are those of runs 124 to 127.

### Findings

| round | result | verdict carried / note |
|---|---|---|
| 1565 | R608, F305, C1444 | LIVE-PIVOT (i), (ii): no gap found; C1444 false as stated (C1444', C1444''); not used after round 1569 |
| 1566 | R609, F306, C1445 | no gap found; 'enough for delta < 1/2' is a null statement only |
| 1567 | R610, F307, C1446 | no gap found, null and planted; C1445 proved under a rate restriction (constant /4 for the planted term) |
| 1568 | R611, F308, C1447 | no gap found after two corrections (run 125); sequential form false for c >= 2pq; C1447 not used later |
| 1569 | R612, F309, C1448 | no gap found; NEW: end-to-end exact test E1 |
| 1570 | R613, F310, C1449 | no gap found; annealed quantifiers |
| 1571 | R614, F311, C1450 | no gap found; not used in the final chain |
| 1572 | R615, F312 | no gap found; cubic half of the status line: OPEN GAP as stated (bound void unless s > C(k,2)) |
| 1573 | R616, F313, C1451 | computation, not rerun |
| 1574 | R617, F314 | computation, not rerun; 'cubic case on C1440/C1441': OPEN GAP as stated |
| 1575 | R618, F315, C1452 | no gap found (t <= r + 1) |
| 1576 | R619, F316, C1453 | gap repaired (run 126, echelon step of 441.4); superseded by round 1577 |
| 1577 | R620, F317, C1454 | no gap found; NEW MINOR M1: 'every fixed edge density' is p in (0, 1/2] |
| 1578 | R621, F318, C1455 | Monte Carlo reproduced (run 126); FIVE-FLAT no gap found |
| 1579 | R622, F319, C1456 | no gap found |
| 1580 | F320, C1457 | table correct (two slips); 'intrinsic' only for class-level designs; overtaken by round 1587 |
| 1581 | R623, F321 | no gap found |
| 1582 | R624, F322, C1458 | DIAGONAL-EXACT no gap found; 'cubic case reduced to C1458': OPEN GAP as stated (run 127) |
| 1583 | R625, F323, C1459 | N = 7 row is a search artifact; C1459 exhaustive at N = 6 (run 127) |
| 1584 | R626, F324 | BLOCK-ARANK no gap found; 449.2 gap repaired (run 127), NEW: rechecked (E2); M1; two overtaken or open clauses |

### M1 (NEW, MINOR): 'every fixed edge density' (status lines of rounds 1577 and 1584)

The chain proves |bias_p(4-clique parity)| <= exp(-c(p) n^2) for fixed p in (0, 1/2]: degree-4 SPARSE-VDC is used with
q = 2p <= 1, K = y o S_BD has Bernoulli(q/2) = Bernoulli(p) entries, and BILINEAR-LIGHT needs beta = p <= 1/2. The registry
rows R620, R627 and the theorem of proofs/S4_CHAIN_CLAUDE.md state the range correctly; only the two status lines say 'every
fixed edge density' / 'every fixed p'. For p > 1/2 nothing is proved in the repository: writing x = 1 + x' with x'
(1 - p)-random turns the 4-clique parity into a different polynomial (sum over 4-sets of all subgraph products), so the case
does not follow by complementation. Annotated at both lines; no statement of a theorem is affected.

### Tests (audits/scripts/audit_r1565_r1584_pass40_endtoend.py; python3, standard library, 16 s)

Command: python3 audits/scripts/audit_r1565_r1584_pass40_endtoend.py
Output:
  E1 end-to-end: E_(U_AD,V_BC) 2^(-rank F) <= E_(x,y) 2^(-rank forms) = E_(x,y) E_Lambda 1[dual conditions]
    m=2 p=0.500 q=1.000:  60 instances, violations 0, mismatches of the two right sides 0, equality 26, right side < 1 in 53, max lhs/rhs 1.0000, max |S_AD| 4
    m=2 p=0.300 q=0.600:  60 instances, violations 0, mismatches of the two right sides 0, equality 58, right side < 1 in 6, max lhs/rhs 1.0000, max |S_AD| 4
    m=2 p=0.135 q=0.271:  60 instances, violations 0, mismatches of the two right sides 0, equality 60, right side < 1 in 0, max lhs/rhs 1.0000, max |S_AD| 3
    m=2 p=0.700 q=0.800:  60 instances, violations 0, mismatches of the two right sides 0, equality 32, right side < 1 in 56, max lhs/rhs 1.0000, max |S_AD| 4
    m=3 p=0.500 q=1.000:   3 instances, violations 0, mismatches of the two right sides 0, equality 1, right side < 1 in 3, max lhs/rhs 1.0000, max |S_AD| 9
    m=3 p=0.300 q=0.600:  25 instances, violations 0, mismatches of the two right sides 0, equality 19, right side < 1 in 13, max lhs/rhs 1.0000, max |S_AD| 7
    m=3 p=0.700 q=0.800:   6 instances, violations 0, mismatches of the two right sides 0, equality 0, right side < 1 in 6, max lhs/rhs 0.5792, max |S_AD| 9
  E2 449.2: a1 = 1.540568, A(2)/a1 = 1.607483, 3/a1 = 1.947333
    part (a): rho = 2 needs u <= 2 - A(2)/a1 = 0.3925; rho >= 3 needs u <= 0.4058; 0.62^2 = 0.3844
    part (b): min over 12500 cells of g(rho, q1) - kappa(q2) A(rho), rho = 2..13, and g(14, q1) - 3 kappa(q2): 0.00781
    grid q = 0.0001..0.7000, rho = 2..60: min ratio g/(kappa A) = 1.01323 at q = 0.7000, rho = 2
    first failure of the matching bound at rho = 2: q = 0.7177

E1. What is tested: for fixed (G_L, G_R, S, V_AD, U_BC), with U_AD and V_BC uniform on their S-bits, the left side is the
exact average of 2^(-rank F) over all (U_AD, V_BC) (F built from the entry formula of R605: [ac in S][bd in S] G_L[a,b]
G_R[c,d] (U[a,d] V[b,c] + V[a,d] U[b,c])); the right side is the exact average over (x, y) of 2^(-dim span of the forms
l_ad(V) = sum_(bc in S) alpha^ad_c V[b,c] beta^ad_b), also computed as the count of Lambda in F2^(S_AD) with
p_bc^T Lambda q_bc = 0 for all bc in S (when |S_AD| <= 6; for the instances with |S_AD| of 7 to 9 only the rank form was
computed). This is the composition of 434.2 (averaging U_AD, which run 125 tested alone, T4) with 434.3 (averaging V_BC,
tested alone for fixed (x, y), T5); it is the check asked for in the last column of row 26c-42-r126, here at q = 2p for
p = 0.3, 1/2, e^-2 and at (0.7, 0.8). Limits: at m = 2 and small q most instances are trivial (both sides 1: the row
'right side < 1' counts the informative ones: 53, 6, 0, 56 at m = 2 and 3, 13, 6 at m = 3); equality is frequent because the
sign factor (-1)^(x^T F_0 y) is trivial when V_AD o S or U_BC o S vanishes on the relevant blocks. The test says nothing
about the size of the right side (that is the content of rounds 1570 to 1577).
E2. Part (a) of the proof of run 127 recomputed by hand in this pass: with t = c q^3, Bernoulli gives
(1 - t)^alpha >= 1 - alpha t, so s >= alpha u suffices (u = q^2, s = 1 - (1 - u)^rho); rho = 2: 2 - u >= A(2)/a1 = 1.6075;
rho >= 3: 3 - 3u + u^2 >= 3/a1 = 1.9473 for u <= 0.4058; both hold on u <= 0.3844. Part (b) with 12500 cells instead of
8000 and the tail from rho = 14: same minimum margin 0.0078 (double precision, far above rounding). Agreement with run 127.

### Verdict of pass 40

Second AI audit: no new gap beyond the findings of runs 124 to 127 (OPEN GAP as stated: 'C1440 / C1441 implies the cubic
case of C1373' and 'the cubic case is reduced to C1458'; C1444 false as stated; gaps of 441.4 and 449.2 repaired earlier).
One new MINOR (M1). Not PROVEN: AI audit of the same family as the author.

Next slice: from '- Round 1585 (topic check)'.



## Audit pass 41 (run 204, 2026-12-13): rounds 1585 to 1604 (queue items 101 and 102; carry-over check, exact end-to-end test of RANK-CODE SELECTION, ball inequality of R643 to n = 40)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md b75dcf4ccd, proofs/MILESTONE_B_FILTERS_CLAUDE.md 720b9822d5 (HEAD 5c1ca05).
Content: R627 to R646, F325 to F335, C1460 to C1473.

Scope: the twenty status entries read line by line against the verdicts of runs 127 to 130. In
MILESTONE_B_FILTERS_CLAUDE.md, Sections 450 to 469 (lines 16618 to 17256) were read completely, author text and auditor notes.
The proof documents S4_CHAIN, S5_CHAIN, S6_CHAIN were NOT reread in this pass (audited in runs 127, 128, 130); OPEN_PROBLEMS.md
was only grepped at rounds 1594 to 1596 and 1601. No author script rerun; the tables 459.3, 460.3, 461.5, 462.3, 463.4, 466.4
not reproduced. No proof was rederived from scratch in this pass except: RANK-CODE SELECTION (462.1) and its sharp form (465.3),
the proofs of 466.2 (i) to (iv) and the corrected remark 466.3, the monomial values of the note after 451.2, and the degree
argument of 468.1 (all short; rederived by hand and tested, T1 to T5). The other 'no gap found' verdicts are those of runs 127
to 130.

### Findings

| round | result | verdict carried / note |
|---|---|---|
| 1585 | R627, F325 | S4_CHAIN: no gap found, conditional on R574 (degree 4), R575; p in (0, 1/2]; planted k <= n/8 |
| 1586 | R628, C1460, F326 | BIASED-ARANK no gap found; NEW MINOR M1: C1460 is sufficient, not 'exact'; 'C1460 gives cubic C1373': OPEN GAP of 447.3; T3 |
| 1587 | R629, C1461, F327 | no gap found; C1461 proved later by R631 / R632 |
| 1588 | R630, C1462, F328 | lemma: no gap found; reduction 453.2 valid without S-masks only, superseded |
| 1589 | R631, F329 | no gap found (unmasked); masks discharged in S5_CHAIN |
| 1590 | R632, F330 | S5_CHAIN: no gap found, conditional on R574 (degree 6), R575; two MINOR repaired (run 128) |
| 1591 | R633, F331, C1463 | no gap found |
| 1592 | R634, F332, C1464 | no gap found; C1464 proved later (R642, R645) |
| 1593 | R635 | Monte Carlo reproduced (run 128); evidence for the typical rank only |
| 1594 | R636, C1465 | APEX-FACTOR no gap found; single-apex C1465 false as stated (run 129); reading note on 'growing clique degree' |
| 1595 | R637, R638, F333, C1466 | no gap found; C1466 false as stated, corrected (run 129) |
| 1596 | R639, C1467 | gap repaired (461.3 (a), run 129); C1467 false as stated, corrected form C1467' |
| 1597 | R640, C1468 | no gap found; NEW: exact end-to-end test T2 |
| 1598 | R641, C1469 | no gap found as conditional statements; rho <= R/(72 m) |
| 1599 | R642 | no gap found; S6_CHAIN: no gap found, conditional on R574 (degree 9), R575, R622, R643; three MINOR (run 130) |
| 1600 | R643, F334 | no gap found; NEW: T1 (to n = 40, negative control) |
| 1601 | R644, C1471 | (i) to (iv) no gap found; ERROR in the constant of 466.3 carried (run 130), rechecked T4; NEW MINOR M2 |
| 1602 | R645, C1472 | no gap found (S6_CHAIN Section 10; one S-mask added in run 130) |
| 1603 | R646 | no gap found; degree count T5; hand check of the inner-edge monomials |
| 1604 | F335, C1473 | summary consistent with the audited statements; F335 script not rerun |

### M1 (NEW, MINOR): 'an exact biased analytic-rank question C1460' (status line of round 1586, 451.4 item 1)

451.1 is an identity followed by an inequality: E_S 2^(-arank_S(T)) equals the expectation of the product
prod_(pair = 00) (1 - theta 1[w_v != 0]) prod_(pair != 00) 1[w_v = 0], which is bounded by the support probability
P(w_v = 0 on supp(x1) u supp(y1)). C1460 is a bound on the support probability. So C1460 implies C1458; the converse is not
shown, and the two quantities differ already for one monomial (1 - 3 q^3/8 against 1 - 21 q^3/32, test T3; hand count: the
event fails iff all three pairs are nonzero and not all equal, 24 of 64 configurations, each of probability (q/4)^3; the exact
value is 1 - q^3 (1 - 22/64), 22 = number of linearly dependent pairs (x, y) in F2^3). The author's own item 451.4 (2) says
that the bound loses information. No theorem is affected; C1458 was proved later by another route (R679).

### M2 (NEW, MINOR): 'the open part is forms whose rank is concentrated on few coordinates' (status line of round 1601)

By the corrected remark 466.3 the open case of C1471 is arank(T) < 2 log2(1 + 7 (1 - q0)) N, a condition on the size of the
analytic rank relative to N. It contains forms with concentrated rank (the star form of run 130) and forms with spread rank and
many idle coordinates (a diagonal form on a small part of [N]; the author's 466.5 item 2 names the diagonal and induced-matching
examples). The status line describes one sub-case. Annotated.

### Carry-over not made by the author (recorded, not edited)

OPEN_PROBLEMS.md rounds 1594, 1595, 1596 print C1465 (single-apex form), C1466, C1467, which are false as literally stated (run
129), and round 1601 prints the threshold 6 (1 - q0) N (ERROR of run 130), all without a note; the file contains no auditor
annotation at all (grep 'Auditor' gives 0). The corrections are in AUDIT.md (entries of runs 129, 130) and after Sections 461
and 466.3 of the milestone file. All four statements are superseded (R642 proves C1464 directly through typical apices; R679
proves C1458), so nothing downstream depends on them. OPEN_PROBLEMS.md is a shared file and was not edited.

### Tests (audits/scripts/audit_r1585_r1604_pass41_selection.py; python3, standard library, exact rationals, 10 s)

Command: python3 audits/scripts/audit_r1585_r1604_pass41_selection.py
Output:
  T1 ball measure <= P(Bin(n,p) <= r): cases 14255, violations 0
  T1 control p = 0.7, n = 10: violations 100 (expected > 0: hypothesis p <= 1/2 is needed)
  T1 n = 200, P(Bin <= 30), p = 1/10: 0.99
  T1 n = 200, P(Bin <= 30), p = 1/5: 0.043
  T1 n = 200, P(Bin <= 30), p = 3/10: 6.52e-07
  T1 n = 200, P(Bin <= 30), p = 1/2: 3.09e-25
  T2 RANK-CODE SELECTION: 60 families, 488 (family, r, p) checks, crude bound violations 0, sharp bound (p <= 1/2) violations 0, informative (0 < P(low), sharp bound < 1): 366
  T3 monomial: exact value 1 - 21 q^3/32 and support bound 1 - 3 q^3/8 at q = 0.3, 0.7, 1: agree
  T4 corrected 466.3: 35 forms x 3 rates, violations of f_T(q0) <= 2^(-arank) (1 + 7(1-q0))^N: 0, max lhs/rhs 0.2845; MONOTONE: 3696 pairs, violations 0
  T5 PLANTED-REDUCTION degree count, s = 3..40: sets meeting K with >= D free cross edges: 0

T1. The distance from a center of weight w is Bin(n - w, p) + Bin(w, 1 - p); all (n, p, w, r) with n in {6, 10, 17, 25, 40},
p in {0.01, 0.1, 0.2, 0.35, 0.5}. The author's check stops at n = 10. The control shows that for p > 1/2 the all-zeros center
is not extremal (use the all-ones center, i.e. max(p, 1 - p), there).
T2. What is tested: for a family (Lam_c) of n = 7, 8, 9 matrices (5 x 5, 6 x 6, 4 x 7; dense, half the rows zero, or sums of
two rank-one matrices) the ranks of all 2^n subset sums are computed; for each r the smallest admissible beta n is
1 + max{|Delta| : rank < 2r}; then P_p(rank sum gamma_c Lam_c < r), computed exactly, is compared with the bound of 462.1
(sum over j < beta n of C(n,j) max(p,1-p)^(n-j); p = 0.1, 0.3, 0.5, 0.7) and with the sharp bound of 465.3
(P(Bin(n,p) <= beta n - 1); p <= 1/2). The author's check of 462.3 tests only the pairwise-difference step. Limits: small n,
so both bounds are often close to 1; the test is of correctness, not of strength. Reading point confirmed by the test: the
low set lies in a ball of radius beta n - 1 (strict inequality |Delta| < beta n), which is what both displayed bounds use.
T4. Symmetric trilinear forms of random cubics (35 nonzero forms in total, N = 5 and N = 6; densities 0.15, 0.3, 0.6), all S and all
(x, y) enumerated; rates q0 = 0.9, 17/18, 0.5. Different forms and a different implementation from B2 of run 130.
T5 is arithmetic: max over t <= s - 1 and i of i (t - i) is floor((s-1)/2) ceil((s-1)/2) < floor(s/2) ceil(s/2).
Hand check for 468.1 (one point not written in the lemma): an s-set meeting K contributes, after conditioning on the K-incident
edges, a monomial in the free edges of its part outside K, inner edges (L x L, R x R) included; the null chains condition on
G_L, G_R before SPARSE-VDC, so only the cross degree matters, and it is < D; with S-masks (q = 2p < 1) the restriction to S does
not raise degrees. So the quadratic part of D_h1 ... D_h(D-2) is that of the null model on V - K, as claimed.

### Verdict of pass 41

Second AI audit: no new gap beyond the findings of runs 127 to 130 (single-apex C1465, C1466, C1467 false as stated, corrected
forms after Section 461; gap of 461.3 (a) repaired; ERROR in the constant of remark 466.3, corrected). Two new MINOR (M1, M2).
The s = 4, 5, 6 statements of these rounds stand at the level 'second AI audit: no gap found', conditional on R574 (general
degree: R668), R575, R622, R643. Not PROVEN: AI audit of the same family as the author.

Next slice: from '- Round 1605 (topic check)'.


## Audit pass 42 (run 204, second unit, 2026-12-13): rounds 1605 to 1624 (queue items 103 and 104; carry-over check, first audit of Section 472, independent tests of C1478 and of the single-slice proof)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 2916471186, proofs/MILESTONE_B_FILTERS_CLAUDE.md 720b9822d5 (HEAD 3ae58e5).
Content: R647 to R665, F336 to F345, C1474 to C1479.

Scope: the twenty status entries read line by line against the verdicts of runs 131 (Sections 470 to 486) and 133 (487, 488).
In MILESTONE_B_FILTERS_CLAUDE.md, Sections 470 to 489 (lines 17257 to 17816) were read completely, including Sections 472
(R649) and 478 (R655), which no earlier run had read. proofs/SGEN_MULTIPARTITE_CLAUDE.md was NOT reread (audited in runs 131
to 133); Sections 477, 480, 481, 483 are summaries of it and are carried from those audits. No author script rerun; not
reproduced: tables 471.3, 473.3, 474.4, 477.3, 478.2, 480.3, 484.2, 485.3, 486.3, 487.1, 488.2, the N = 5, 6 rows of 472.1.
Rederived by hand in this pass: the nondegeneracy check of 471.2 (iv), NONDEGENERACY 474.3, the lemma of 476.2, the proof of
482.2 (all four steps), 485.2 (b) for k = 2, 486.2, 488.1. The other verdicts are those of runs 131, 133.

### Findings

| round | result | verdict carried / note |
|---|---|---|
| 1605 | R647, F336, C1474 | no gap found |
| 1606 | R648, C1475 | no gap found (s = 4, p = 1/2) |
| 1607 | R649 | FIRST AUDIT: values reproduced (U1); NEW MINOR F1: 0.620 is not the minimum at N = 4 (0.6095); N = 5, 6 rows are artifacts |
| 1608 | R650, C1476 | step (v) superseded (F337); s = 5 covered by SGEN and S5_CHAIN |
| 1609 | R651, C1477 | NONDEGENERACY no gap found; 'every fixed s': OPEN GAP for s >= 7 at this state (run 131), closed later (runs 132, 133) |
| 1610 | R652, F337, F338 | SGEN: no gap found for s <= 6, conditional on R574, R622, R640, R646 |
| 1611 | R653, C1478 | no gap found, conditional on the conjecture C1478; 'would close the cubic case of C1373': OPEN GAP of 447.3; NEW test U3 |
| 1612 | R654 | through SGEN: no gap found for s <= 6; 10 (i) for s >= 7 was the gap R4 |
| 1613 | R655 | FIRST READ: local search, not rerun; U3 as an independent sample |
| 1614 | R656 | summary; three precisions (s >= 7; cubic case; single slices proved only in round 1617) |
| 1615 | R657 | no gap found for s <= 6 (every p); table 480.3 not reproduced |
| 1616 | R658, F339, F340 | no gap found in the two repairs |
| 1617 | R659 | no gap found; extended tests U2 |
| 1618 | R660 | repair for s = 6; 'no known gap' overtaken by run 131 |
| 1619 | R661 | pencil formula no gap found; tables not rerun |
| 1620 | R662, F341 | proved pieces no gap found (U2, U4); (I1), (I2) k >= 3 open |
| 1621 | R663, F342 | no gap found (U4) |
| 1622 | R664, F343 | observation, reproduced in run 133 |
| 1623 | R665, F344 | no gap found (U4) |
| 1624 | F345, C1479 | reports run 131 correctly; wording 'independent audit' / 'confirms' |

### F1 (NEW, MINOR, data): Section 472.1, 'min arank^(0.9)/arank found' (status line of round 1607)

The table gives 0.620 (N = 4), 0.720 (N = 5), 0.767 (N = 6, short search) and displays the N = 4 form. That form is
reproduced exactly (U1: arank 1.830; ratios 0.090, 0.254, 0.620, 0.949). But a smaller value exists already on three
coordinates: the symmetric trilinear form of one cubic monomial, T = sum over the six permutations (i, j, k) of {1, 2, 3} of
x_i y_j z_k. For it T(x, y, .) = 0 iff x, y are linearly dependent in F2^3, 22 of 64 pairs, so arank = log2(64/22) = 1.5406,
and E_S 2^(-a(S)) = 1 - q^3 (1 - 22/64) = 1 - 21 q^3/32; at q = 0.9 the ratio is -log2(0.52159)/1.5406 = 0.6095. The
independent local search of this pass (random sparse starts, single-entry flips, accept strict decrease; 40 + 400 + 400
restarts with three seeds) ends at this form (on one of the triples of coordinates) each time and finds nothing lower at
N = 4. Consequences: (a) the table's N = 4 entry is a local minimum of the author's search, not the minimum; (b) adding idle
coordinates does not change a(S) statistics (f_T(q) and arank are unchanged), so the minimum over forms on N coordinates is
non-increasing in N and the entries 0.720, 0.767 are artifacts of short searches (the author's 472.3 item 1 names this risk);
(c) the exponent quoted in 472.2 becomes ln 0.6095/ln 0.9 = 4.70; (d) the minimizer is the symmetric form of a cubic, i.e.
inside the class C1458 is about (472.3 item 3 asked whether the subclass behaves better: at this size it contains the worst
form found). Whether 0.6095 is the true minimum at N = 4 is not established (local search). Nothing downstream uses these
numbers: C1471 was superseded by the proof of C1458 (R679). A note was inserted after 472.3 of the milestone file.

### Tests

Command: python3 audits/scripts/audit_r1605_r1624_pass42_c1478.py     (python3, standard library, exact where stated, 2 s)
Output:
  U1 472.1 N = 4 minimizer    arank 1.830; arank^(q)/arank at q = 0.5, 0.7, 0.9, 0.99: 0.090, 0.254, 0.620, 0.949
  U1 monomial x1 y2 z3        arank 0.415; arank^(q)/arank at q = 0.5, 0.7, 0.9, 0.99: 0.110, 0.312, 0.699, 0.966
  U1 diagonal, 5 terms        arank 2.075; arank^(q)/arank at q = 0.5, 0.7, 0.9, 0.99: 0.464, 0.669, 0.886, 0.988
  U1 bootstrap exponent ln 0.62 / ln 0.9 = 4.54
  U2 one-variable inequalities, r = 1..400, exact integers: violations 0, equality cases [('g1', 1), ('g2', 2)]
  U2 coloop facts (d <= 2; d >= 1 only on Rc u Cc; d = 2 only on Rc n Cc; |Rc|, |Cc| <= r; 2 #{d=2} + #{d=1} <= 2r): 71535 matrices, failures 0
  U3 C1478 on general trilinear forms: 1836 forms (N = 4, 5), all restrictions S: violations 0, restrictions with equality 550, max ratio at S = [N]: 3.0000
  U3 C1478 on symmetric trilinear forms of cubics: 221 forms (N = 5, 6), all restrictions: violations 0, max ratio at S = [N]: 3.0000
  U4 300 random pencils (n = 3, 4; k = 2, 3, 4): structure lemma failures 0, disjoint supermultiplicativity failures 0, rank subadditivity failures 0

Command: python3 audits/scripts/audit_r1607_pass42_search.py 40 472     (float; 1 s; also run with '400 7' and '400 99': same best value 0.6095, same form up to the choice of three coordinates)
Output:
  restarts 40: local minima (rounded) [0.61, 0.62, 0.621, 0.626, 0.627, 0.631, 0.637, 0.646, 0.648, 0.659, 0.665, 0.671, 0.673, 0.681, 0.691, 0.702, 0.712, 0.717, 0.729, 0.741, 0.743, 0.744, 0.755, 0.758, 0.759, 0.762, 0.764, 0.768]
  best ratio arank^(0.9)/arank = 0.6095, arank 1.541, 6 monomials x_i y_j z_k: [(0, 2, 3), (0, 3, 2), (2, 0, 3), (2, 3, 0), (3, 0, 2), (3, 2, 0)]

U1. a(S) by 2^(-a(S)) = E_(x in F2^S) 2^(-rank T(x,.,.)[S,S]), all S, exact rationals; f_T(q) exact; only the final
logarithms are floating point.
U2. The inequalities r g(1) <= f(r) and r g(2) <= 2 f(r) are compared as integers after exponentiation:
((2^r + 2)/(2^r + 1))^r <= 2^(r+1)/(2^r + 1) and ((2^r + 4)/(2^r + 1))^r <= (2^(r+1)/(2^r + 1))^2 (for r = 1, g(2) is
f(1) - f(0) = f(1), convention max(r - 2, 0) of 482.2 (1)). Run 131 had r <= 200 in floating point and the 4 x 4 matrices;
here r <= 400 exactly and 6000 more matrices of size 5 and 6.
U3. C1478 is tested in the product form prod_(v in S) B(S - v) <= B(S)^(|S| - 3), exact rationals, for every restriction S
with a(S) > 0 of every sampled form. General forms: random 0/1 tensors of density 0.03, 0.08, 0.2, 0.5 (N = 4: 1500 draws,
N = 5: 400 draws, empty ones skipped). Symmetric forms of cubics: densities 0.1 to 0.8 on the triples (N = 5: 200, N = 6: 40).
Equality occurs (550 restrictions): single monomials and their symmetric versions. This is a random sample of a conjecture,
not a search for counterexamples; it is independent of the author's hill climbing (476.3, 478.2).
U4. Exact on 300 random pencils of k = 2, 3, 4 matrices of size 3 or 4: the structure lemma for every x and g; pi(A u B) >=
pi(A) pi(B) for all disjoint nonempty A, B; rank(M + N) <= rank M + rank N.

### Verdict of pass 42

Second AI audit: no new gap beyond the findings of runs 131 and 133 (at the state of these rounds: OPEN GAP for s >= 7 in the
multipartite route, closed later at AI-audit level; 'C1478 would close the cubic case of C1373' is the OPEN GAP of 447.3;
C1478 itself is an open conjecture). One new MINOR in data (F1, Section 472, first audit of that section). Not PROVEN: AI audit
of the same family as the author.

Next slice: from '- Round 1625 (topic check)'.

## Audit pass 43 (run 205, 2026-12-13): rounds 1625 to 1644 (queue items 105 and 106; carry-over check, first audit of Sections 493, 494, 496 to 498, 501, 502 and of AFFINE_EXP_MOMENT_CLAUDE.md)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 020a3d7311, proofs/MILESTONE_B_FILTERS_CLAUDE.md 03ef863886,
proofs/AFFINE_EXP_MOMENT_CLAUDE.md 28bb865ae2 (HEAD 3a816c9). Content: R666 to R685, F346 to F350, C1479 to C1484.

Scope: the twenty status entries read line by line against the verdicts of runs 132 (490 to 492), 133 (495, 499, 500),
134 (503 to 506), 135 (507 to 509). In MILESTONE_B_FILTERS_CLAUDE.md, Sections 490 to 509 (lines 17819 to 18316) were read
completely. Sections 493, 494, 496, 497, 498, 501, 502 had been left out by every earlier run (row 26c-42) and were audited
here for the first time, with proofs/AFFINE_EXP_MOMENT_CLAUDE.md (52 lines, whole file). NOT reread: SGEN_MULTIPARTITE,
SPARSE_VDC, DET_FORM, C1458_PROOF (verdicts carried). No author script rerun. Not reproduced: tables 490.2, 491.3, 492.3,
493.2, the K counts of 496.1, 497.3 (N = 5), 498.2 except the diagonal row, 500, 502.3, 503.3, 504.3, 505.3, 506.3, 508.2.
External theorems: one web fetch of arXiv 2404.19704 (Lampert) and 2303.03485 (Draisma-Karam) was refused; not verified.

### Findings

| round | result | verdict carried / note |
|---|---|---|
| 1625 | R666 | run 132: no gap found (R5 to R8 repaired) |
| 1626 | R667, F346 | run 132: no gap found |
| 1627 | R668 | run 132: no gap found |
| 1628 | R669 | FIRST AUDIT: equivalence C1458 / C1480 correct up to constants, conditional on srk <= C ark over F2 (source not opened); NEW MINOR G2 |
| 1629 | R670, F347 | FIRST AUDIT: no gap found; F347 reproduced (V3) |
| 1630 | R671 | run 133: no gap found; 'quasi-polynomially small' corrected to exp(-Theta(s^2 log s)) (R11); audit status corrected in round 1636 |
| 1631 | R672, F348, C1481 | FIRST AUDIT: lemma 496.2 no gap found; NEW MINOR G1; K counts not reproduced |
| 1632 | R673, F349 | FIRST AUDIT: greedy witness lemma and formula 497.2 no gap found; G1 applies |
| 1633 | R674 | table not rerun; diagonal row rederived; write-up is row 26c-43c |
| 1634 | R675 | run 133: no gap found |
| 1635 | R676 | run 133: no gap found |
| 1636 | R677 | FIRST AUDIT: no gap found (V5); stale table annotated |
| 1637 | R678, F350 | FIRST AUDIT: no gap found; sharper bound without Chernoff; F350 rederived |
| 1638 | R679 | run 134: no gap found |
| 1639 | R680, C1482 | run 134: no gap found |
| 1640 | R681, C1483 | run 134: no gap found, conditional on Samorodnitsky, Kaufman-Lovett (texts not checked) |
| 1641 | R682, C1484 | run 134: no gap found (2 rho^2) |
| 1642 | R683 | run 135: no gap found, conditional on four external theorems; Draisma-Karam, Lampert never opened by an auditor |
| 1643 | R684 | reports run 134 correctly; 'closed by Lampert' is the author's reading |
| 1644 | R685 | run 135: no gap found; wording 'fully through AI audit', 'proved' qualified |

### G1 (NEW, MINOR, data): the constants of C1480 in 496.1, 496.3, 497.3, 497.4 and in the status lines of rounds 1631 to 1633

chat(q) = -log2 E_S 2^(-srk(T_S)) / (q^3 srk(T)). The author reports min 0.618 (q = 1/2) and 0.637 (q = 1/3) over 25 forms
at N = 4 and 0.719, 0.714 over 22 forms at N = 5, and concludes 'c about 0.6' and '0.6 to 0.7'. The form
T = x0 y1 z2 + x1 y2 z0 + x2 y0 z1 has slice rank 3 (exhaustive, two methods) and every proper coordinate restriction is 0, so
E_S 2^(-srk(T_S)) = 1 - 7 q^3/8 and chat(q) = -log2(1 - 7 q^3/8)/(3 q^3): 0.4456 at q = 1/2, 0.4278 at q = 1/3, and
7/(24 ln 2) = 0.4208 in the limit q to 0. The symmetric form of one monomial (the 3 x 3 determinant) gives the same values.
A local search over all forms on three coordinates (60 restarts) ends at 0.4456. Idle coordinates change neither srk(T) nor
the law of srk(T_S), so the minimum over forms on N coordinates is non-increasing in N; the larger N = 5 value is a sample
effect (same pattern as F1 of pass 42). Whether 0.4456 is the minimum at N = 4 is not established (random sample of 396 forms
on four coordinates: minimum 0.668; the search was exhaustive in no sense). Nothing downstream depends on it: C1480 follows
from R679 with constant alpha^3/C, and the cubic program of Sections 493 to 498 was abandoned in round 1638.

### G2 (NEW, MINOR, wording): status line of round 1628

'The cubic case of C1373 now has two equivalent formulations, the inequality C1478 ... and the slice-rank inheritance C1480'.
C1480 is equivalent to C1458 up to constants (given srk <= C ark over F2). C1478 is a conjecture that implies the cubic bound
(R653); no converse is stated or proved in Sections 476 to 493. Section 493.3 itself is worded correctly.

### Remark on R678 (502.2)

With X the number of surviving triples in the largest of 7 colour classes (pairwise disjoint coordinate sets, so independent
survival, each with probability at least q^3): E 2^(-srk(T_S)) <= E 2^(-X) <= (1 - q^3/2)^(im/7) <= exp(-q^3 im/14). This is
below both terms of the author's bound 2 exp(-q^3 im/56) + 2^(-q^3 im/14); the Chernoff step is unnecessary. Not an error.

### Tests

Command: python3 audits/scripts/audit_r1625_r1644_pass43_slicerank.py 400 60     (python3, standard library, 5 s)
Output:
  V1 srk by the definition of 494.1 = srk by the formula of 497.2, N = 3: 60 forms, mismatches 0
  V2 monomial x0 y1 z2            srk 1  nw 1  im 1  ark 0.415  chat(1/2) 0.745  chat(1/3) 0.728
  V2 diagonal, N = 4              srk 4  nw 4  im 4  ark 1.660  chat(1/2) 3.320  chat(1/3) 7.102
  V2 symmetric monomial (det_3)   srk 3  nw 1  im 2  ark 1.541  chat(1/2) 0.446  chat(1/3) 0.428
  V2 all-ones, N = 4              srk 1  nw 4  im 1  ark 0.415  chat(1/2) 7.300  chat(1/3) 19.978
  V2 2 x 2 matrix multiplication  srk 4  nw 2  im 2  ark 2.142  chat(1/2) 1.978  chat(1/3) 3.848
  V3 N = 4, 396 random forms: ark <= srk failures 0; srk(T) <= srk(T_S) + 3(N - |S|) failures 0; nw >= srk/9 failures 0 (nw < srk/2 in 26); im <= srk failures 0; R678 bound failures 0; sharper bound exp(-q^3 im/14) failures 0
  V3 forms with srk >= 3 and iw = 1 (F347): 273; iw of the diagonal: 4
  V3 min chat(1/2) over the sample: 0.668 at [(1, 0, 3), (1, 3, 0), (2, 0, 3)]
  V3 min chat(1/3) over the sample: 0.673 at [(1, 0, 3), (1, 3, 0), (2, 0, 3)]
  V4 local search on 3 coordinates: min chat(1/2) 0.4456, srk 3, chat(1/3) 0.4278, form [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
  V4 closed form for a form on 3 coordinates of srk 3 whose proper restrictions vanish: q = 1/2: 0.4456, q = 1/3: 0.4278, q -> 0: 0.4208
  V5 AFFINE-EXP-MOMENT: 300 families (a, b, K <= 4), identity, inequality, equality at F0 = 0: failures 0

Slice rank is exact (all 67 subspaces of F2^4 in two modes, rank of the forms T(x, y, .) for the third); E_S is an exact
rational; only logarithms and the R678 comparison are floating point. The sample is random forms of densities 0.05 to 0.5;
the tests at N = 4 make the lemma checks weak for the greedy lemma (srk <= 4 < 9, so it only says nw >= 1): that lemma
rests on the rederived induction, not on the test.

### Verdict of pass 43

Second AI audit: no new gap beyond the findings of runs 132 to 135. First audit of Sections 493, 494, 496 to 498, 501, 502
and of AFFINE_EXP_MOMENT_CLAUDE.md: no gap found; two MINOR (G1 data, G2 wording). Still open for an auditor: the texts of
the four external theorems behind R681 and R683. Not PROVEN: AI audit of the same family as the author.

Next slice: from '- Round 1645 (topic check)'.



## Audit pass 44 (run 206, 2026-12-13): rounds 1645 to 1664 (queue items 107 and 108; carry-over check, first audit of 523.3, Section 524 and the F355 data of 529.1)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md e48924b3cc, proofs/MILESTONE_B_FILTERS_CLAUDE.md 6614729e78 (HEAD 44ba48e).
Content: R686 to R705, F351 to F355, C1485 to C1493c.

Scope: the twenty status entries read line by line against the verdicts of runs 135 (Sections 510 to 514), 136 (515 to
521), 137 (522, 523.2, 525, 526) and 138 (527 to 529 R705). In MILESTONE_B_FILTERS_CLAUDE.md, Sections 510 to 529 (lines
18331 to 18856 before this run's notes) were read completely, author text and auditor notes. First audit in this run:
523.3 (R699 (iii)), Section 524 (R700), the F355 data of 529.1. Author scripts rerun: r1664_slice.py, r1664_slicefit.py
(complete), r1659_pairs.py (see T4). NOT audited, still: R697 (ii) (slice rank classes 140, 2220, 14008 and the BFS column
of 521.1). NOT opened: any external paper (Draisma-Karam, Milicevic, Moshkovitz-Zhu, Lampert, Tao-Ziegler, BFHHL, Naslund,
Lovett-Meshulam-Samorodnitsky, Green-Tao). No hand lemma of runs 135 to 138 was rederived again; their verdicts are carried.

### Findings by round

| round | result | verdict carried or new |
|---|---|---|
| 1645 | R686, F351 | run 135: no gap found; F351 citations not opened |
| 1646 | R687 | run 135: no gap found, conditional on external theorems. NEW MINOR W1: 'bounded U^D norm' must read 'U^D norm bounded below' |
| 1647 | R688 | run 135: no gap found; two MINOR (factor 2 convention, k^2 <= n/2) |
| 1648 | R689 | run 135: no gap found |
| 1649 | R690 | run 135: no gap found; '0.77 times the matching number' refuted by the author's F352 |
| 1650 | R691, F352 | run 136: no gap found |
| 1651 | R692 | run 136: no gap found; MINOR quantifiers |
| 1652 | R693 | run 136: (i), (ii) no gap found; (iii) is a plan |
| 1653 | R694 | run 136: script rerun; scope of 'handled' noted (mixed phases: large-rank side only) |
| 1654 | summary | as above |
| 1655 | R696 | run 136: no gap found; Tao-Ziegler not opened |
| 1656 | R697 | run 136: (i) reproduced; (ii) never audited; 'mod 8' corrected by the author (R698) |
| 1657 | R698 | run 137: no gap found; (iii) conditional on Lampert |
| 1658 | R699 | (ii) run 137: no gap found. NEW: (iii) = 523.3 first audit, no gap found with the reading fixed; MINOR A1 |
| 1659 | R700 | NEW: first audit, no gap found, all numbers reproduced; MINOR A2 |
| 1660 | R701, F353 | run 137: no gap found |
| 1661 | R702 | run 137: gap repaired |
| 1662 | R703 | run 138: no gap found |
| 1663 | R704, F354 | run 138: R704 no gap found; GAP in the conclusion of F354 (accepted by the author, round 1670) |
| 1664 | R705, F355 | run 138: R705 no gap found. NEW: F355 data reproduced; MINOR W2 |

### 523.3 (R699 (iii)): reduction of C1490 (b) in degree 4 to C1492

Claim: a biased quartic phase H has T_H of bounded partition rank; the slice pieces vanish on a subspace V of bounded
codimension; on each coset of V only pair pieces remain; so C1492 (integration of sums of pair pieces) suffices.
(a) abs(E H)^16 <= ||H||_(U4)^16 = E (-1)^(T_H) = bias(T_H): Gowers-Cauchy-Schwarz, and the fourth difference is
(-1)^(T_H) independent of x (R699 (ii), audited in run 137). OK.
(b) bounded analytic rank gives bounded partition rank over F2 for 4-linear forms: external (Milicevic; Moshkovitz-Zhu),
not opened.
(c) a partition rank decomposition of a 4-linear form consists of pieces l(x_i) C(x_j, x_k, x_m) and
B(x_i, x_j) B2(x_k, x_m); with V the common kernel of the l, codim V <= r and the slice pieces vanish on V^4. OK.
(d) coset step, marked 'stated, not checked' by the author: for h_1..h_4 in V and v0 arbitrary,
Delta_(h_1) .. Delta_(h_4) of v -> H(v0 + v) equals (-1)^(T_H(h_1, .., h_4)). So H on every coset is a phase of degree
<= 4 on V with form T_H restricted to V^4. Realizability of the restricted form is therefore automatic, and the form does
not depend on the coset. Globalization: the indicator of a coset is a function of codim V linear forms; a polynomial of
degree <= 3 on V composed with a linear projection onto V has degree <= 3. Hence H is a function of at most
codim V + 2^(codim V) (m + 1) polynomials of degree <= 3 if each coset restriction is e(R_c) times a function of m such
polynomials. OK.
MINOR A1 (ambiguity). The pieces that remain on V are unsymmetrized pair pieces with B, B2 arbitrary bilinear forms.
The registry row says 'a sum of r pair pieces B(x1,x2) B2(x3,x4) (symmetrized)'. If this is read as a sum of r forms
REAL(S(B, B2)) (the pieces integrated by R702) the reduction is false: H = e(x_0/16) has T_H = e_0^(x4), which is the
pair piece with B = B2 = e_0 e_0^T, has partition rank 1 and L_0 = 1, and is not in the span {L = 0} of the forms
REAL(S(B, B2)) (R703). Checked from the value table (T3 below). With the hypothesis 'T realizable of partition rank <= r
with pair-type pieces only' the reduction stands, and C1492 holds trivially on this example. The author reached the same
point in rounds 1662 and 1663 and left the characteristic-2 symmetrization open (527.3). No registered result depends
on 523.3; the route was replaced from round 1680 on.

### Section 524 (R700)

Independent program: values of 16 * phase in Z/16; Moebius inversion gives integer coefficients m_S; the function is a
non-classical polynomial of degree <= 4 iff 2^(|S|-1) divides m_S for all S, and then L_a = m_a, Q_ab = m_ab/2,
C_abc = m_abc/4, D = m_abcd/8 mod 2 (rule of R699 (ii)). Cross-check: fourth differences at all 16 base points along all
256 index quadruples, with the fill-in rule asserted, on 60 random members per family and 40 rejected members.
All numbers of 524.1 are reproduced (T1). Families enumerated exhaustively; (C) also with 3000 random lifts mod 8.
MINOR A2: family (B) as scripted is e((q mod 2) W/4) = e(qt W/4) (-1)^(C(qt, 2) W): degree <= 4 only because N = 4
(q = x0 x1 + x2 x3, W = x4 gives the monomial x0 x1 x2 x3 x4/2); 16 of its 31 forms have D != 0, whereas the pair form of
e(qt W/4) in R702 has D = 0. The 120 excluded members are all of the kind e((l mod 2) W3/4); self-criticism 2 names (B)
too, but no member of (B) is excluded. All 26 forms of (S) are forms of (B). The statements of R700 are about the
scripted families at N = 4 and are correct as such; the reading 524.2 (nothing is tested about C1492) is right.

### F355 data (529.1)

T2: author scripts rerun, table reproduced exactly (fixed seeds 1668, 1669). Hand example in the note after Section 529.
MINOR W2: 'at every index type' excludes [aaaa] (no mismatch reported there).

### Tests

Command: python3 audits/scripts/audit_r1645_r1664_pass44_blocks.py     (python3, standard library, 8 s)
Output (T1, T3):
  family A members 2080 rejected (degree > 4) 0 distinct nonzero forms 1 span dim 1
  family B members 16384 rejected (degree > 4) 0 distinct nonzero forms 31 span dim 5
  family C members 68536 rejected (degree > 4) 0 distinct nonzero forms 35 span dim 6
  family S members 480 rejected (degree > 4) 120 distinct nonzero forms 26 span dim 5
  family W members 15360 rejected (degree > 4) 0 distinct nonzero forms 65 span dim 15
  rejected in A, B, S: 0 0 120 ; rejected members of S of the kind e(l c/2): 0
  method 1 versus fourth differences at all 16 base points: 340 members, 0 disagreements
  block forms 114 ; reached 32768 of 32768 ; histogram {0: 1, 1: 114, 2: 3511, 3: 24282, 4: 4860}
  pair families span 11 ; S and W span 15
  pairwise overlaps: {'AB': 1, 'AC': 0, 'AS': 1, 'AW': 1, 'BC': 0, 'BS': 26, 'BW': 7, 'CS': 0, 'CW': 10, 'SW': 6}
  family B: forms with D != 0: 16 , with Q != 0: 0 , with L != 0: 0
  family C: forms with D, C or L part: 0 (35 = number of planes of F2^4: the decomposable 2-forms in the Q coordinates)
  family S: forms with Q != 0: 0 , with L != 0: 0
  F355 example: form of e(x0 x2/8) = E_{02} only: True
  SL at (0,0,2,2), (0,0,0,2), (0,2,2,2): 0 0 1  T = 1, 1, 1 there
  form of e(x0/16) is L_0 only: True ; L-coordinate set, so outside the span {L = 0} of REAL(S(B, B2))

Command: cd experiments/s41 && python3 r1664_slice.py && python3 r1664_slicefit.py     (author scripts, about 1 minute)
Output (T2):
  N = 4 P3 type full mismatches of T versus SL by number of distinct indices: {3: 360, 2: 202, 4: 72}
  N = 4 P3 type classical mismatches of T versus SL by number of distinct indices: {}
  N = 4 P3 type quad mismatches of T versus SL by number of distinct indices: {3: 360, 2: 112, 4: 96}
  N = 4 P3 type lin mismatches of T versus SL by number of distinct indices: {2: 296, 3: 324, 4: 48}
  N = 5 P3 type full mismatches of T versus SL by number of distinct indices: {2: 236, 3: 600, 4: 312}
  N = 5 P3 type classical mismatches of T versus SL by number of distinct indices: {}
  N = 5 P3 type quad mismatches of T versus SL by number of distinct indices: {3: 492, 2: 140, 4: 96}
  N = 5 P3 type lin mismatches of T versus SL by number of distinct indices: {2: 146, 3: 180, 4: 24}
  N = 4 trials 12 exact fits per (scale, add l^4): {(2, 0): 0, (2, 1): 0, (4, 0): 0, (4, 1): 0, (8, 0): 0, (8, 1): 0}
  N = 5 trials 6 exact fits per (scale, add l^4): {(2, 0): 0, (2, 1): 0, (4, 0): 0, (4, 1): 0, (8, 0): 0, (8, 1): 0}

Command: cd experiments/s41 && python3 r1659_pairs.py     (author script, about 9 minutes here)
Output (T4):
  family A size 1 span dim 1
  family B size 31 span dim 5
  family C size 35 span dim 6
  family S size 26 span dim 5
  family W size 65 span dim 15
  non-constant fourth differences 120 ; reached 32768 of 32768 ; distance histogram {0: 1, 1: 114, 2: 3511, 3: 24282, 4: 4860}
  pair families (A),(B),(C) span dim 11 ; slice and weight families span dim 15

The author's output and the independent program agree in every number (sizes, spans, 120, histogram).

### Verdict of pass 44

Second AI audit: no new gap beyond the findings of runs 135 to 138. First audit of 523.3, Section 524 and the F355 data:
no gap found; four MINOR (A1 reading of 'pair pieces' in C1492, A2 definition of family (B), W1 and W2 wording). Still
open for an auditor: R697 (ii); the texts of the external theorems behind R687, R698 (iii), R699 (iii). Not PROVEN: AI
audit of the same family as the author.

Next slice: from '- Round 1665 (topic check)'.

## Audit pass 45 (run 207, 2026-12-13): rounds 1665 to 1684 (queue items 109 and 110; carry-over check, first audit of R711 (iii), R713 (iv), R714 at d = 4, 5, R715, R723 (iii), F363 at N = 5, 6)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 5a425d78d0, proofs/MILESTONE_B_FILTERS_CLAUDE.md e0a6ae2449 (HEAD b90872f).
Content: R706 to R724, F356 to F363, C1493d to C1503.

Scope: the twenty status entries read line by line against the verdicts of runs 138 (Sections 532, 533), 139 (530, 531,
534 to 542), 140 (543 to 546.1, 548) and 141 (551). In MILESTONE_B_FILTERS_CLAUDE.md, Sections 530 to 551 (lines 18863 to
19300 before this run's notes) were read completely, author text and auditor notes. First audit in this run: the
coordinate rules of 534.2 / 535.3 (R710 (v), R711 (iii)), the F4 counts of 537.3 (R713 (iv)), the stability table 538.1
at d = 4, 5 (R714), Section 540 (R715), R723 (iii), the N = 5, 6 rows of table 549 (F363). Author scripts rerun:
r1674_fq.py (complete, 20 s), r1683_sep.py (stopped by a 4 minute limit after N = 6). NOT audited, still: compression
counts of F358 (r1671_compress.py), searches of 533.3 (r1668_aniso.py, r1668_arank.py), hill-climbing value 183 of R714,
N = 7 rows of F363, R722 line by line (it is an outline), write-up Sections 22, 23, R697 (ii). NOT opened: any external
paper (Tao-Ziegler, BFHHL, Lampert, Draisma-Karam, Milicevic, Moshkovitz-Zhu). No hand lemma of runs 138 to 141 was
rederived again; their verdicts are carried.

### Findings by round
- 1665 (R706), 1666 (R707): OK, carried from run 139.
- 1667 (R708), 1668 (R709): OK, carried from run 138. 532.4 is a route sketch, no statement to audit.
- 1669 (R710, C1497): proved parts OK (run 139). ERROR in a conjecture, NEW: C1497 is false at d = 4 (T2 below).
- 1670 (R711): (i), (ii) OK (run 139). (iii) first audit: d = 3 row exact; d = 4 exhaustive gives BEST 199, AVG 6979,
  SPARSE 106897 failures. MINOR (wording 'exactly at the non-diagonal equality cases': 3 of 27).
- 1671 (R712, F358): OK (run 139); F358 counts not rerun.
- 1672 (R713): (i) to (iii) OK (run 139, independent exhaustive code). (iv) first audit: OK (T3).
- 1673 (R714): first audit at d = 4, 5: OK on the whole orbit (T1).
- 1674 (R715, F359): first audit: OK; MINOR (F5, d = 2 has 25 forms, not 125). New data (T3).
- 1675 (R716), 1676 (R717): OK, carried from run 139.
- 1677 (R718), 1679 (R720): OK, carried from run 140.
- 1678 (R719, C1502): t = 1 OK; C1502 false at d = 5 (run 140), withdrawn by the author in round 1685.
- 1680 (R721): (i) OK (run 140); (ii), (iii) rest on H-TZ = Tao-Ziegler Theorem 1.20 as read by an AI from an arXiv
  extract in run 140; published text never opened.
- 1681 (R722): outline, no verdict (as in run 140).
- 1682 (R723): (i), (ii) OK (run 140); (iii) first audit: immediate from (ii) and R698 (ii) (R has degree <= 2, so
  D_h P is a function of m + 1 polynomials of degree <= 2 on a bias/2 fraction of h). C1503 open.
- 1683 (F363): N = 5, 6 rows reproduced exactly with the author's script; N = 7 not audited.
- 1684 (R724): OK, carried (runs 140, 141).

### Tests
Compile and run (48 s in total): gcc -O2 -o diag audits/scripts/audit_r1665_r1684_pass45_diag.c ; ./diag
T1 (part A, R714). Orbit = unordered bases of functionals; diagonal of every element checked to be the identity.
  A d=3: orbit 28 (distinct 28), elements below 3^d: 0, flips 252, drop 0 in orbit 36, drop 0 outside orbit 0
     drops: 0:36 4:96 6:72 8:48
  A d=4: orbit 840 (distinct 840), elements below 3^d: 0, flips 20160, drop 0 in orbit 576, drop 0 outside orbit 0
     drops: 0:576 12:3936 16:2592 18:2784 20:864 22:1440 24:6432 26:1536
  A d=5: orbit 83328 (distinct 83328), elements below 3^d: 0, flips 4166400, drop 0 in orbit 22400, drop 0 outside orbit 0
     drops: 0:22400 36:280960 40:11200 48:372480 52:169600 54:235520 56:33600 60:107520 64:104960 66:224000 68:94080
     70:26880 72:1100160 74:80640 76:323840 78:538880 80:192960 84:40320 86:165120 88:41280
T2 (part B, R711 (iii), C1497). p_t >= (4/3) Pr is the integer inequality 3 |Z_t| >= |Z|.
  B d=3: forms 512 (all); failures BEST 0, AVG 3 (of which |Z| = 3^d: 3; forms with |Z| = 3^d: 28), SPARSE 15; max Pr/mean p_t = 81/100 = 0.8100
     BEST failure: codes 59 47 31 1  |Z| = 65, |Z_t| = 21 21 19 21
     BEST failure: codes 59 47 31 2  |Z| = 65, |Z_t| = 21 19 21 21
     BEST failure: codes 56 46 29 3  |Z| = 65, |Z_t| = 21 21 21 19
  B d=4: forms 16777216 (all); failures BEST 199, AVG 6979 (of which |Z| = 3^d: 441; forms with |Z| = 3^d: 840), SPARSE 106897; max Pr/mean p_t = 324/336 = 0.9643
     |Z| of the BEST failures: 59:48 61:24 65:90 69:32 81:5
  (the three 'BEST failure' lines belong to d = 4; they are printed while the d = 4 loop runs.)
  Brute force recount from the definition (python, pairs (x, z), no rank computation), and the basis-free step:
  ./diag B all > list ; python3 audits/scripts/audit_r1665_r1684_pass45_c1497.py < list
  forms read 199; coordinate step holds after all (should be 0): 0; GL-invariant step fails: 0
  (|Z|, max_t |Z_t|, max_(U,u) |Z_(U,u)|): count {(59, 19, 27): 48, (61, 19, 27): 24, (65, 21, 27): 90, (69, 21, 27): 32, (81, 21, 27): 1, (81, 23, 27): 4}
  Reading: C1497 as stated in OPEN_PROBLEMS.md (round 1669: 'there is a coordinate t such that Pr[B = 0] <= (3/4)
  Pr[B_t = 0], where B_t drops coordinate t from both the variables and the target') fails for 199 normal forms at d = 4.
  The step with a hyperplane U and a vector u outside U (restrict x, z to U, read the target modulo u; D induces an
  isomorphism U -> F2^d / u, so this is a normal form of size d - 1) holds at d = 4 for all forms and gives C1496 by the
  same induction. It has not been tested at d = 5.
T3 (part C, R713 (iv), R715). |Z| = sum_x q^(d - rank M_x), field tables checked for zero divisors.
  C q=3 d=2 (all 9): spectrum 17:2 21:2 25:5
  C q=3 d=3 (all 19683): max 153 (attained by 4), at bound 149, violations 4; first violating form a = 1 1 2 1 2 1 2 1 1
  C q=4 d=2 (all 16): spectrum 31:6 49:10
  C q=4 d=3 (all 262144): spectrum 127:960 145:30240 163:60480 181:60480 199:60480 217:38304 271:10080 343:1120, violations 0
  C q=5 d=2 (all 25): spectrum 49:8 65:4 81:13
  C q=5 d=3 (all 1953125): max 1225 (attained by 16), at bound 2885, violations 32; top values 1225:16 825:16 729:2885;
     first violating form a = 3 4 0 3 0 4 0 1 1
  C q=8 d=2 (all 64): spectrum 127:28 225:36
  C q=8 d=3 (random 300000 of 134217728): max 3375 (attained by 123), violations 0
  F4 with F2 coefficients (inline python, brute force): d = 2 {49: 4}; d = 3 {127: 8, 199: 336, 271: 112, 343: 56}.
T4 (author scripts). r1674_fq.py: output identical to table 540 (its F5, d = 2 line sums to 25 forms).
  r1683_sep.py: N = 5 structured 0.2104 / 0.2416 / 0.3200, random 0.2068 / 0.2186 / 0.2553; N = 6 structured
  0.1122 / 0.1184 / 0.1350, random 0.1063 / 0.1170 / 0.1353; good h fraction 1.000 in all four; N = 7 not reached.

### Verdict
second AI audit: no gap found in the proved statements of rounds 1665 to 1684. ERROR in a conjecture: C1497 is false at
d = 4 (new); C1502 is false at d = 5 (run 140, carried). Two MINOR (count 125 in R715; wording of R711 (iii)). The
degree-4 barrier (R722) stays conditional on H-TZ and is an outline. Not an independent human review.

## Audit pass 46 (run 207, second unit, 2026-12-13): rounds 1685 to 1704 (queue items 111 and 112; carry-over check, first audit of the R733 table)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md a0014788ba, proofs/MILESTONE_B_FILTERS_CLAUDE.md a82d3cd304 (HEAD 40d97016).
Content: R725 to R744, F364 to F371, C1505 to C1512.

Scope: the twenty status entries read line by line against the verdicts of runs 141 (Sections 551 to 557), 142 (558 to
565 and FIXED_DEGREE_PLANTED_CLAUDE.md) and 143 (566 to 573) as recorded in audits/STATUS.md. In the milestone file the
AUTHOR text of Sections 552 to 572 was read completely; the auditor notes of runs 141 to 143 were read only in their
first part (this is weaker than the 'reread completely' of passes 42 to 45). No hand lemma rederived. First audit: table
560.2 (R733). NOT audited, still: R730 / table 557.1, R737 table, random rows of 567.2, table 568.2, n = 7 rows of 569.2.
NOT opened: any external paper.

### Findings by round
- 1685 (R725): OK (run 141). 1686 to 1688 (R726 to R728): gap at the classical / non-classical interface repaired in
  run 141; conditional on Tao-Ziegler Theorem 1.20. 1689 (R729): OK, table entry corrected. 1690 (R730): no verdict.
- 1691 (R731), 1692 (R732): OK (run 142).
- 1693 (R733): first audit: MINOR in data (T1).
- 1694 (R734): OK; ERROR in the conclusion about extremal examples (run 142, C1508b false).
- 1695 (R735): OK, conditional (run 142, item 30). 1696, 1697 (R736, R737): numbers OK / not re-run; ERROR in the
  conclusion D^(1/2) (run 142).
- 1698 to 1701 (R738 to R741): OK (run 143); MINOR in data for the D = 3 row of 568.2 (T1).
- 1702 (R742): OK; ERROR in the literature status of C1511 (run 143). 1703 (R743), 1704 (R744): OK (run 143).

### Tests
T1. python3 audits/scripts/audit_r1685_r1704_pass46_adv.py   (35 s)
  n = 6 k = 3: single edge                      Adv = 1/5 = 0.2000 = 1.0000 rho
  n = 6 k = 3: MAJ3 on a matching 01, 23, 45    Adv = 3/10 = 0.3000 = 1.5000 rho
  n = 6 k = 3: MAJ3 on a triangle 01, 02, 12    Adv = 11/40 = 0.2750 = 1.3750 rho
  n = 6 k = 3: MAJ3 on a star 01, 02, 03        Adv = 3/10 = 0.3000 = 1.5000 rho
  n = 6 k = 3: MAJ3 on a path 01, 12, 23        Adv = 3/10 = 0.3000 = 1.5000 rho
  n = 7 k = 3: single edge                      Adv = 1/7 = 0.1429 = 1.0000 rho
  n = 7 k = 3: MAJ3 on a matching 01, 23, 45    Adv = 3/14 = 0.2143 = 1.5000 rho
  n = 7 k = 3: MAJ3 on a triangle 01, 02, 12    Adv = 1/5 = 0.2000 = 1.4000 rho
  n = 7 k = 3: MAJ3 on a star 01, 02, 03        Adv = 3/14 = 0.2143 = 1.5000 rho
  n = 7 k = 3: MAJ3 on a path 01, 12, 23        Adv = 3/14 = 0.2143 = 1.5000 rho
     maximizer found (monomials as products of edges ij): 12.14 + 14.35 + 25.35
  n = 6 k = 3 D = 2: hill climbing best 19/80 = 0.2375 = 1.1875 rho (40 restarts, steepest ascent over 120 monomials)
     maximizer found (monomials as products of edges ij): 01.03.13 + 04.05.45 + 12.24.25
  n = 6 k = 3 D = 3: hill climbing best 39/128 = 0.3047 = 1.5234 rho (4 restarts, steepest ascent over 575 monomials)
  Reading: table 560.2 (D = 2: 0.2250, 0.1571; D = 3: 0.2773) records values below explicit degree-2 and degree-3
  polynomials. The MAJ3 triangle and matching values agree with the author's 567.2 and 571.2.

### Verdict
second AI audit: no new gap beyond runs 141 to 143; MINOR in data (R733 and the D = 3 row of 568.2). The fixed-degree
theorem (R735) stays conditional on cited theorems that no auditor has opened. Not an independent human review.


## Audit pass 47 (run 208, 2026-12-13): rounds 1705 to 1724 (queue items 113 and 114; carry-over check, hand rederivation of R752, R753, first audit of two table parts, two auditor lemmas)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md d3a39e6d0a, proofs/MILESTONE_B_FILTERS_CLAUDE.md d48064a763 (HEAD 312f0c09).
Content: R745 to R764, F372 to F376, C1513 to C1518.

Scope: the twenty status entries read line by line against Sections 573 to 592 of the milestone file. Read completely:
the author text of 573 to 592 and the auditor revisions of runs 143, 144, 145, 157 placed inside these sections. Taken
from the checklist without rereading the audit record: the run 146 verdict on 591, 592. Rederived by hand: R752, R753.
First audits: column 'symmetric on N variables' of 573.1; rows 1, 2 and the law row of 576.2. NOT audited, still: the
random and hill-climbed rows of 576.2, table 587.2, R761 (i), table 590.2, r1717_adv.c. NOT opened: any external paper
(CHLT 2019, the V. Markov coefficient theorem). No author script was run; r1708_vertexmoebius.py was read for the
definition of the two cases of 576.2 only.

### Findings by round
- 1705 (R745): OK (run 143). First audit of the symmetric column: reproduced (T1 part B).
- 1706 (R746): OK (run 144); 4 D rho rests on an unopened citation.
- 1707 (R747): OK (run 144), MINOR N1, N2 carried; conditional on CHLT Conjecture 7.
- 1708 (R748): OK (run 144). First audit of 576.2: two rows reproduced exactly; MINOR in data, law entry at u = 2
  is 0.0010, not 0.0005. Wording: 'exponentially small' is a fit at n = 7.
- 1709, 1710 (R749, R750): OK (run 144).
- 1711 (R751): data OK (run 157), searches not exhaustive at d >= 5.
- 1712 (R752): OK. Hand check: M_x x = x because x o x = x and A_k alternating; rank one forces image = span(x), so
  M_x = x v_x^T, v_x . x = 1; symmetry (alternating implies symmetric in characteristic 2) gives
  x (v_x . y) = y (v_y . x), and distinct nonzero vectors over F2 are independent, so both scalars vanish; a
  biorthogonal system is independent. Every step holds.
  NEW auditor lemmas N1EQ and N1GAP (full text in the note after Section 580 of the milestone file):
  N_1 = d + 1 iff B is in the GL_d orbit of the diagonal form; N_1 = d never occurs. Tests T2.
- 1713 (R753): OK. Hand check: abs(Z) = sum_x abs(ker M_x) = sum_x 2^(d - rank M_x), odd terms exactly for invertible
  M_x; the swap is an involution of Z by symmetry, fixed points (x, x) with B(x, x) = x = 0. Every step holds.
- 1714 (R754), 1715 (R755): OK (run 144), MINOR N3 carried.
- 1716, 1717 (R756, R757): no gap (run 145); not exhaustive.
- 1718 (R758): OK (run 145), A4.
- 1719 (R759): closed forms OK (run 145). Wording: the M^2 (k/n)^3 bound is conjecture C1517; proved for
  M <= n/(8k) only (auditor lemma J).
- 1720 (R760): (i) OK; wrong number in (ii) corrected in run 145.
- 1721 (R761): (ii) partly not converged (run 145, A3); (i) never audited.
- 1722 (R762): ERROR carried (run 145, A1; withdrawn by the author, F385). Witness recomputed here (T1 part B, last
  line): symmetric quadratic on 7 variables, all 21 level-2 coefficients equal, abs(W_2) = 21/8 > 2 = c_2(2).
- 1723 (R763): polynomial statement OK (run 146), conditional on a cited classical theorem; the status sentence is
  false as an F2-degree statement.
- 1724 (R764): identity OK (run 146); the bound clause is withdrawn.

### Tests
T1. python3 audits/scripts/audit_r1705_r1724_pass47_blocks.py   (under 5 s, exact rationals)
  Part A: table 576.2, n = 7 (mean / max abs Psi by u)
   MAJ3 matching: u=2 0.0714 / 0.5000, u=3..5 0, u=6 0.0714 / 0.5000, u=7 0
   square wave D = 4 (period 8, shift 2) on the 6 edges 01, 23, 45, 02, 14, 36:
     u=2 0.0357 / 0.1250, u=3 0.0179 / 0.1250, u=4 0.0357 / 0.1250, u=5 0, u=6 0.0357 / 0.1250, u=7 0.3750 / 0.3750
   law 2^(-(21 - C(u,2))/2): 0.0010, 0.0020, 0.0055, 0.0221, 0.1250, 1.0000
  Part B: symmetric F2-polynomials of degree <= D on N variables
   N=4 D=2: level 1 max 1, level 2 max 3/2;  N=4 D=3: 1, 3/2;  N=5 D=2: 5/4, 5/2;  N=6 D=2: 3/4, 15/8;  N=5 D=3: 5/4, 5/2
   D = 3, N = 1..64: max level-1 sum 3/2 at N = 3
   D = 2, N = 2..64: max level-2 sum 21/8 at N = 7
T2. gcc -O2 -o n1 audits/scripts/audit_r1705_r1724_pass47_n1.c && ./n1   (62 s)
  d=3 exhaustive, 512 forms: N_1 histogram 1:344 2:140 4:28; I histogram 1:196 3:224 5:84 7:8
  d=4 exhaustive, 16777216 forms: N_1 histogram 1:16310056 2:444480 3:21840 5:840;
     I histogram 1:1202880 3:4848480 5:5661600 7:3705360 9:1193920 11:154560 13:10080 15:336
  d=5, 400000 forms with 0 planted rank-one directions: N_1 1:399811 2:189 | I even: 0
  d=5, 400000 forms with 3 planted: N_1 4:347488 6:52512 | I even: 0
  d=5, 400000 forms with 4 planted: N_1 6:400000 | I even: 0
  d=6, 100000 forms with 0 planted: N_1 1:99999 2:1 | I even: 0
  d=6, 100000 forms with 4 planted: N_1 5:92957 7:7043 | I even: 0
  d=6, 100000 forms with 5 planted: N_1 7:100000 | I even: 0
  Reading: histograms equal to R752, R753; N_1 = d never occurs; d - 1 planted rank-one directions always force the
  d-th one (Lemma N1GAP). Limit of the test: at d = 5, 6 random forms almost never have rank-one fibres, so only the
  planted families test the lemma there, and planted directions are coordinate vectors (general by the GL_d action).

### Verdict
second AI audit: no new gap in rounds 1705 to 1724. Carried ERROR in the status sentences of rounds 1722 to 1724
(withdrawn lemma R762 (i)). Two auditor lemmas added (equality case and gap of N_1), one MINOR in data. The lemmas are
by an AI of the author's family: not an independent human review.

## Audit pass 48 (run 208, second unit, 2026-12-13): rounds 1725 to 1744 (queue items 115 and 116; carry-over check, hand rederivation of four lemmas, independent test of R766)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md da67e8aeab, proofs/MILESTONE_B_FILTERS_CLAUDE.md bdd736e4ac (HEAD 35df2295).
Content: R765 to R784, F377 to F385, C1519 to C1523.

Scope: the twenty status entries read line by line against Sections 593 to 612. Read completely: the author text of
593 to 612 and the auditor revisions of run 146 (B1 to B3) and run 147 (C1 to C4, D1 to D4) inside them. Taken from
the checklist: the run 148 verdicts on 608 to 612 (E2, E3). No author program was read or run. No external paper.

### Findings by round
- 1725 (R765): ERROR in the conclusion carried (B3). 1726 (R766): OK; matching rows rederived (T1).
- 1727 (R767): OK, equality by B2. 1728 (R768): OK. Hand check of 596.1: (row k of M_x) . x = (M_x x)_k = x_k; on a
  2-dimensional row space the functional r -> r . x is nonzero (take k with x_k = 1), so its kernel has exactly one
  nonzero vector.
- 1729 (R769): OK (C1).
- 1730 (R770): OK. Hand check: R_(x+y) is contained in R_x + R_y, so W_V is a subspace; if x != 0 lies in W_V and in
  V^perp, every row of M_x is orthogonal to x, so M_x x = 0, against M_x x = x; hence dim W_V <= d - dim V^perp.
- 1731 (R771): OK. B(x, y) = M_x y lies in im M_x and equals M_y x in im M_y.
- 1732 (R772): (i) OK. Hand check: arc y -> x iff B(x, y) = x; diagonal 1 since B(x, x) = x; arcs both ways between
  x != y would give x = B(x, y) = B(y, x) = y; a topological order makes N unitriangular; independent f_x of degree
  <= 2 give N_2 <= 1 + d + C(d, 2). Wording: 'cyclic iff singular' is data here.
- 1733 (R773): OK (exhaustive). 1734 (R774): d = 5 split not reproducible (C3).
- 1735 (R775): general reading false (D3). 1736 (R776): OK (D1, D2). 1737 (R777): OK for rule G.
- 1738, 1739 (R778, R779): data; 'at most two' is an artifact of d <= 6 (D4).
- 1740 (R780): OK. 1741 (R781), 1742 (R782): OK. 1743 (R783): (i) OK; d = 4 data. 1744 (R784): d = 4 counts OK; E3.

### Tests
T1. python3 audits/scripts/audit_r1725_r1744_pass48_growD.py   (10 s)
  Method: F = square wave of period 2D of the number of present edges of a matching with m edges; by R748, R749
  planted - null = sum_j C(m,j) P_2j (-1)^j a_j with a_j the Fourier coefficient of any j matching edges. Float scan
  over m <= 1.3 D^2 and all 2D shifts for the maximum of m abs(a_1); exact integers for a_1, ..., a_5 at the
  maximizer; terms j >= 6 bounded by Parseval, abs(C(m,j) a_j) <= C(m,j)^(1/2). n = 10^6.
  D   m    c   level-1 sum  Adv/(rho D)   table      a_2 = 0 exactly   bound on abs(full/first - 1), k = 32, 251, 501
  2   3    0   1.5000       0.7500        0.7500     True              2.2e-19  1.3e-15  2.0e-14
  4   13   1   2.5137       0.6284        0.6284     True              2.5e-18  1.4e-14  2.3e-13
  8   51   6   4.8341       0.6043        0.6043     True              1.1e-17  6.1e-14  9.9e-13
  16  207  8   9.5759       0.5985        0.5985     True              4.5e-17  2.6e-13  4.2e-12
  32  827  2   19.1060      0.5971        0.5970     True              1.8e-16  1.0e-12  1.7e-11
  64  3311 8   38.1891      0.5967        0.5967     True              7.3e-16  4.1e-12  6.8e-11
  Reading: the matching rows of 594.1 and 'worst abs(full/first - 1) < 1e-10' are confirmed, also for the cell
  D = 64, k = 501 that the table leaves empty. The second-order term vanishes exactly at each maximizer (m odd and
  F(m - w) = -F(w), so all even levels are 0), which is why the first order is so accurate for this family: it is a
  symmetry of the extremal family, not evidence about general polynomials. MINOR: at D = 16 the maximizer is m = 207
  (9.5759), not m = 205 (9.5756, R749); at D = 32 the value rounds to 0.5971, not 0.5970.
  Limit of the test: the scan uses floats (the maximizer is then evaluated exactly, so each printed value is a true
  lower bound on the maximum); star rows not covered.

### Verdict
second AI audit: no new gap in rounds 1725 to 1744. Carried ERRORs in conclusions (R765; cycle lengths; number of
modified witnesses; ZZ). One independent confirmation (R766 matching rows), one MINOR. Not an independent human review.

## Audit pass 49 (run 209, 2026-12-13): rounds 1745 to 1764 (queue items 117 and 118; carry-over check, hand rederivation of R795 and R798 (ii), first audit of 'trees sharing nodes', two auditor lemmas, new planted test)

Audited blobs before this pass: db3526d843 (proofs/STATUS_ROUTE_B_CLAUDE.md), ad79bb6884 (proofs/MILESTONE_B_FILTERS_CLAUDE.md), HEAD b9e2156.
Scope: the twenty status lines of rounds 1745 to 1764 against Sections 613 to 632 of the milestone file. Read
completely: the author text of Sections 613 to 632 and the auditor revisions of runs 148, 149, 149 second part,
150, 156 inside them. Read for the lemmas: 637.1 (R809 (a), (e)), 649.1 to 649.4 (F392), 653 (R825). NOT read:
the author programs r1745 to r1764; the registry rows (the statements were taken from the milestone file).
Rederived by hand: R795 (a), (c); R798 (ii) with beta = 0 and beta = 1; R809 (a). Not rederived in this pass
(verdicts carried from runs 148 to 150, 156): R786, R796, R797, R799, R800 (i), R802 (i), R803.

### Findings by round
- 1745 (R785, F386): d = 4 OK; mod-3 rule false at d = 6 (E3, carried). 1746 (R786): lemma OK; the clause on cycle
  indicators is refuted by F387. 1747 (R787, F387): OK. 1748 (R788), 1749 (R789): data, d = 4 OK; 1749 superseded.
- 1750 (R790, F388), 1751 (R791): data, confirmed again on a new distribution (T2). 1752 (R792), 1753 (R793): data;
  Y2 of run 156 limits the reading. 1754 (R794): first audit of 'disjoint for different cycles': Lemma A, Lemma B, T2.
- 1755 (R795): OK. Rederivation: (a) if x -> w, y -> w, z -> w then x, y, z lie in im M_w, rank >= 3 (the
  determinant of the text is not needed). (c) On C: column x gets row_x = 1 (B(x, x) = x), row_z = 1 (z -> x) and
  row_y = 0 (B(y, x) = x != y), sum 0. At 0: B(v, 0) = 0 != v. Off C: the entry is the number of arcs from C mod 2;
  3 is excluded by (a), and 2 arcs y -> w, z -> w give im M_w = span(y, z) containing w, so w is in span(C), where
  no point off C receives an arc from C (F1 (a) of run 149). So the sum is the indicator of the nodes with exactly
  one arc from C. MINOR (wording, new): 623.1 (c) is true with P(C) = 'nodes with exactly one arc from C'; that two
  arcs never occur is needed to identify this with 'an odd number', and is not said in 623.1.
- 1756 (R796), 1757 (R797): OK (run 149). 1758 (R798): OK; (ii) rederived for both beta. With x = c, y = succ(c),
  z = pred(c), B(s, t) = (t_x + beta t_y) x for t in span(C), so row_s(s + t) = 1 iff t_x = beta t_y and s + t in R_2.
  beta = 0: t in {0, y, z, y + z}; s + y has the single arc y -> s + y, so it is in R_2 iff it is a pendant; s + z
  receives arcs from y and z (excluded); s + y + z has B(x, .) = z, B(z, .) = y + z and itself in its image, rank 3.
  beta = 1: t in {0, z, x + y, x + y + z}; s + z would be a pendant at z with B(y, s + z) = x + y != 0, against
  R796 (ii); s + x + y receives arcs from x and y; s + x + y + z has x + z, y and itself in its image. So the row is
  the indicator of the pendant coset in both cases, and no step uses beta = 0 (question of 649.6 item 3 for R798).
- 1759 (R799), 1760 (R800), 1761 (R801, F389), 1763 (R803), 1764 (R804): carried, no gap found in the proofs.
  1762 (R802): (i) OK; reading limited by Y2.

### Auditor lemmas (written in the milestone file after Section 622)
Lemma A: for node-disjoint directed cycles the selected parts of the two pendant trees are disjoint. Proof by a
minimal common selected node: its two parents are in-neighbours, so equal (otherwise the node plus one parent is the
other parent, in R_2, and the node is unselected); equal parents contradict disjointness (both levels 1), R825 (one
level 1) or minimality. Lemma B: for two 3-cycles, no node of one is a level-1 pendant of the other (walk three times
around the second cycle with R796 (iii): the three nodes of the first would sum to 0), and the level-1 pendant sets
are disjoint. What is NOT proved: disjointness of unselected nodes at level >= 2.
Dependence: Lemma A rests on R825, which this pass read and found correct as written but which was audited in run 153.

### Tests
T1 (control). gcc -O2 -o share audits/scripts/audit_r1745_r1764_pass49_share.c; ./share E   (12 s)
T2. ./share P 2000000 seed pm 0 for (seed, pm) = (1, 60), (2, 150), (6, 30)   (about 20 s each)
  d = 6; B(e0, e1) = e0, B(e1, e2) = e1, B(e2, e0) = e2 planted; every other coefficient has each bit 1 with
  probability pm/1000, except that B(e_i, e_j), i < 3 <= j, is with probability 3/4 drawn from span(e_i, pred e_i)
  (0 with probability 1/2). The program finds all directed 3-cycles of each form, not only the planted one.
T3. ./share P 2000000 3 60 1 (second planted 3-cycle on e3, e4, e5): these forms have no pendants at all, so the run
  tests only the node-disjointness of 3-cycles (8835 pairs); it is uninformative for trees and is recorded as such.
Output:
  == ./share E
  forms 16777216 singular 55440 | 3-cycles 53760 | pendants 40320 selected 20160 | 2 arcs from C 0, 3 arcs 0
  violations: R795(c) 0  R796 0  R797 0  R798 0  tree vector not in left kernel 0
  selected pendants with beta = 1: 0 | pairs with a tree node (selected or not) on the other cycle: 0
  cosets size 1 / 2: 0 / 20160 | tree depth 0..7: 33600 20160 0 0 0 0 0 0
  pairs of 3-cycles in one form 3360 | sharing a cycle node 0 | pendant-tree node sets meet 0 | selected sets meet 0 | selected node on the other cycle 0
  == ./share P 2000000 1 60 0
  forms 2000000 singular 1205119 | 3-cycles 1217830 | pendants 854438 selected 601558 | 2 arcs from C 0, 3 arcs 0
  violations: R795(c) 0  R796 0  R797 0  R798 0  tree vector not in left kernel 0
  selected pendants with beta = 1: 115733 | pairs with a tree node (selected or not) on the other cycle: 0
  cosets size 1 / 2: 348678 / 252880 | tree depth 0..7: 733616 481059 3155 0 0 0 0 0
  pairs of 3-cycles in one form 12711 | sharing a cycle node 0 | pendant-tree node sets meet 0 | selected sets meet 0 | selected node on the other cycle 0
  == ./share P 2000000 2 150 0
  forms 2000000 singular 637032 | 3-cycles 638632 | pendants 222911 selected 169605 | 2 arcs from C 0, 3 arcs 0
  violations: R795(c) 0  R796 0  R797 0  R798 0  tree vector not in left kernel 0
  selected pendants with beta = 1: 46244 | pairs with a tree node (selected or not) on the other cycle: 0
  cosets size 1 / 2: 116299 / 53306 | tree depth 0..7: 494705 142221 1706 0 0 0 0 0
  pairs of 3-cycles in one form 1600 | sharing a cycle node 0 | pendant-tree node sets meet 0 | selected sets meet 0 | selected node on the other cycle 0
  == ./share P 2000000 6 30 0
  forms 2000000 singular 1541527 | 3-cycles 1569503 | pendants 1339776 selected 910440 | 2 arcs from C 0, 3 arcs 0
  violations: R795(c) 0  R796 0  R797 0  R798 0  tree vector not in left kernel 0
  selected pendants with beta = 1: 143418 | pairs with a tree node (selected or not) on the other cycle: 0
  cosets size 1 / 2: 481104 / 429336 | tree depth 0..7: 846744 720315 2444 0 0 0 0 0
  pairs of 3-cycles in one form 27976 | sharing a cycle node 0 | pendant-tree node sets meet 0 | selected sets meet 0 | selected node on the other cycle 0
  == ./share P 2000000 3 60 1
  forms 2000000 singular 1207837 | 3-cycles 1216672 | pendants 0 selected 0 | 2 arcs from C 0, 3 arcs 0
  violations: R795(c) 0  R796 0  R797 0  R798 0  tree vector not in left kernel 0
  selected pendants with beta = 1: 0 | pairs with a tree node (selected or not) on the other cycle: 0
  cosets size 1 / 2: 0 / 0 | tree depth 0..7: 1216672 0 0 0 0 0 0 0
  pairs of 3-cycles in one form 8835 | sharing a cycle node 0 | pendant-tree node sets meet 0 | selected sets meet 0 | selected node on the other cycle 0
  Reading: the control reproduces 55440 (singular forms at d = 4), 53760 (3-cycles), 40320 (pendants), 20160
  (selected; cosets of size 2), 33600 / 20160 (trees of depth 0 / 1), 3360 (forms with two 3-cycles). In T2 no
  violation of R795 (c), R796 ((i), (ii), no arc back), R797 (coset size <= 2, one selected), R798 (exact formula with
  Z_odd), or of the tree rule (tree vector in the left kernel); no node with two or three arcs from a 3-cycle; no
  tree of depth 3; in 42,287 pairs of 3-cycles no shared cycle node, no common tree node (selected or not), no
  tree node on the other cycle.
  Limits: one planted shape; 3-cycles only (4- and 5-cycles are neither enumerated nor used for trees); spanning
  of the left kernel not tested; the number of pairs in which a depth-2 tree is involved was not counted.

### Verdict
second AI audit: no new gap in rounds 1745 to 1764. Carried limits on conclusions (mod-3 rule at d = 6; cycle
indicators; Y2). Two auditor lemmas (disjointness of selected trees; level-1 pendants of 3-cycles), one MINOR
wording remark on 623.1 (c), one new planted test without exception. Not an independent human review.

## Audit pass 50 (run 209, second unit, 2026-12-13): rounds 1765 to 1784 (queue items 119 and 120; carry-over check, machine check of the tree induction at depth 3 with beta free)

Audited blobs before this pass: 2921c6982a (proofs/STATUS_ROUTE_B_CLAUDE.md), 155c230644 (proofs/MILESTONE_B_FILTERS_CLAUDE.md), HEAD b16affa.
Scope: the twenty status lines of rounds 1765 to 1784 against Sections 633 to 652 of the milestone file. Read
completely: the author text of Sections 633 to 652 and the auditor revisions of runs 150 (second part), 151, 151
(second part), 152. NOT read in this pass: the run 153 revision after Section 655 (its verdicts on 650 to 652 are
taken from checklist row 26c-42-r153); the author programs; the registry rows. No proof was rederived line by line
in this pass (weaker scope than pass 49); the verdicts on the proofs are those of runs 150 to 153.

### Findings by round
- 1765 (R805): OK. 1766 (R806): gap repaired in run 150 (K1), carried. 1767 (R807): OK (K2). 1768 (R808): OK.
- 1769 (R809): OK, (d), (e) computer-assisted. 1770 (R810, F390): OK. 1771 (R811): OK, no longer conditional
  (R802 (i) audited in run 156); N1 MINOR. 1772 (R812), 1773 (R813), 1774 (R814): reproduced in run 151.
- 1775 (R815), 1776 (R816): OK (run 152); confirmed by T1 at d = 7. 1777 (R817): data; depth 3 confirmed by T1.
- 1778 (R818): OK under its hypotheses; first machine check of k = 3 (T1). 1779 (R819): (i) beta defect repaired
  by the author (F392); (ii) OK. 1780 (R820): Q1 (false as stated for all pendants), P1 (gap repaired), carried.
- 1781 (R821): OK. 1782 (R822), 1783 (R823), 1784 (R824): run 153, carried; data rows beyond d = 4 not rerun.

### Tests
T0 (negative control): the same program with every pendant selected, 20000 forms: F(k) and (I_k) fail in 12,676
  cycles, the tree vector is outside the left kernel in 5,580. The checks are not vacuous.
T1. gcc -O2 -o depth3 audits/scripts/audit_r1765_r1784_pass50_depth3.c; ./depth3 1000000 seed pm keep   (7 s each)
  Family: see the header of the program (planted cycle and chain of depth 3 at d = 7, beta a random bit).
  Definitions as in 646.1: candidate of level k = point of R_2 off E(k) and off the pendants, exactly one arc from
  T(k-1), no arc to E(k), no arc from levels <= k - 2; selected iff candidate + parent is outside R_2; Z(k) = points
  of R_2 off E(k) and the pendants, annihilated by the levels <= k - 2, with an odd number of arcs from T(k-1).
Output:
  == ./depth3 1000000 1 30 900
  forms 1000000 | 3-cycles 811792 | tree depth 0..8: 37508 42807 458365 273112 0 0 0 0 0
  nodes of T(1)..T(5): 850920 1176103 293127 0 0 | selected pendants with beta = 1: 363125 | trees of depth >= 3 with such a pendant: 123303 | nodes with >= 2 arcs from C: 0
  failures: F(k) 0 | Z = L = T 0 | (I_k) 0 | (N_k) 0 | P1 0 | tree vector not in left kernel 0
  == ./depth3 1000000 2 60 700
  forms 1000000 | 3-cycles 443308 | tree depth 0..8: 62542 61572 209277 109917 0 0 0 0 0
  nodes of T(1)..T(5): 418165 488423 116952 0 0 | selected pendants with beta = 1: 146552 | trees of depth >= 3 with such a pendant: 39965 | nodes with >= 2 arcs from C: 0
  failures: F(k) 0 | Z = L = T 0 | (I_k) 0 | (N_k) 0 | P1 0 | tree vector not in left kernel 0
  == ./depth3 1000000 3 100 950
  forms 1000000 | 3-cycles 625700 | tree depth 0..8: 70907 68533 303984 182276 0 0 0 0 0
  nodes of T(1)..T(5): 603396 748106 192979 0 0 | selected pendants with beta = 1: 275890 | trees of depth >= 3 with such a pendant: 86915 | nodes with >= 2 arcs from C: 0
  failures: F(k) 0 | Z = L = T 0 | (I_k) 0 | (N_k) 0 | P1 0 | tree vector not in left kernel 0
  == ./depth3 1000000 4 20 500
  forms 1000000 | 3-cycles 642896 | tree depth 0..8: 46964 55593 349523 190816 0 0 0 0 0
  nodes of T(1)..T(5): 657352 858660 205469 0 0 | selected pendants with beta = 1: 167608 | trees of depth >= 3 with such a pendant: 50332 | nodes with >= 2 arcs from C: 0
  failures: F(k) 0 | Z = L = T 0 | (I_k) 0 | (N_k) 0 | P1 0 | tree vector not in left kernel 0
  Totals: 2,523,696 three-cycles; depth 0 / 1 / 2 / 3: 217,921 / 228,505 / 1,321,149 / 756,121; nodes of T(1), T(2),
  T(3): 2,529,833 / 3,271,292 / 808,527; selected pendants with beta = 1: 953,175; no failure.
  Limits: one planted shape (a chain; every planted tree node is a basis vector, as in the author families, though
  the program analyses all 3-cycles and all tree nodes it finds); 3-cycles only; depth 4 not reached (needs d = 8).

### Verdict
second AI audit: no new gap in rounds 1765 to 1784. Carried: two gaps repaired earlier (K1 in R806, P1 in R820),
one statement false as written and true for selected pendants (648.1), F392 repaired by the author. One new machine
check (induction at depth 3 with beta free) without exception. Not an independent human review.


## Audit pass 51 (2026-12-13, run 210): rounds 1785 to 1804 (R825 to R844)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md 75115646e4, proofs/MILESTONE_B_FILTERS_CLAUDE.md ba8b0172a4, HEAD 4783850.

### Scope
The twenty status lines of rounds 1785 to 1804 (items 121, 122) against Sections 653 to 672 of the milestone file.
Read completely in this pass: Sections 666 to 672, registry rows R842, R843, R844, the auditor revision of run 155, and
the two audit programs of run 155. NOT reread: Sections 653 to 665 (titles only; verdicts of runs 153, 154, 157 taken
from the checklist rows 26c-42-r153, r153b, r154, r154b, r157). Author programs not read. This is a weaker scope
than a line-by-line pass for rounds 1785 to 1797.

### Findings
- Rounds 1785 to 1797: carry-over only (see the notes in the status file). No new finding.
- R838 (round 1798), rederived at k = 1. N' = N + e_x delta^T, corank N = 1 with kernels v, rho. If v(x) = 0 then
  v^T N' = 0; if delta . rho = 0 then N' rho = 0. Conversely let v(x) = 1, delta . rho = 1 and N' z = 0: then
  N z = (delta . z) e_x, apply v^T: delta . z = 0, so N z = 0, z in {0, rho}, and delta . rho = 1 gives z = 0. OK.
- R841 (a), R842 (a), rederived: sum over S of l(M_x y) = l(M_x s); sum over S of l1(M_x y) l2(M_x y) = a^T Q b with
  a = M_x^T l1, b = M_x^T l2, Q = sum of y y^T. OK.
- Auditor lemma (mixed pairs). If a corank-1 N has no single repair among a family of modifications, then a pair from
  the family at two fibres of supp(v) never repairs (each delta has delta . rho = 0 by R838, so N' rho = 0), and a
  pair at two fibres outside supp(v) never repairs (v^T N' = 0). So 'each repair pairs a left-support fibre with a
  fibre outside' (R844) is forced, not an observation. Agrees with the counts below (in/in 0, out/out 0).
- ERROR in a remark (E51, harmless): 670.3 item 2 'In s = 0 forms, supp(v) lies inside S. This structural fact is
  unexplained and may be the key to a proof.' Exact at d = 4 (run 155: 151872 of 151872). False at d = 5, t = 3:
  6321 of 15,193 random corank-1 forms with s = 0. Witness (coefficients B(e_i,e_j) for the pairs 01, 02, 03, 04,
  12, 13, 14, 23, 24, 34): 15 13 24 17 0 0 7 4 4 12; |R_3| = 14, corank 1, P = {3, 4, 6, 8, 13, 20, 22},
  S = {4, 8, 12, 13, 20, 25}, s = 0. Confirmed by the independent Python program. Nothing depends on the remark.
- MINOR (scope of a data statement, D51): round 1804 'the single exception' and R844 'only the F396 form needs
  corank + 1' describe the author's hill-climbing seeds. In random sparse forms F396-type forms occur at a rate of
  about 7 per 10,000 corank-1 forms and have a different shape (s = 0, |P| = 4 or 5, |S| = 8 or 12,
  |R_3| = 14 to 19). Round 1805 already says 'F396-type forms' and 'rare', which is consistent.
- C1547 (at most corank + 1 modifications): supported, see the table. In particular no corank-2 or corank-3 form
  needing corank + 1 modifications was found, so the only known mechanism for an extra modification is corank 1
  with all support pushforwards even.

### Tests
Commands (from audits/scripts):
  gcc -O2 -o d5 audit_r1785_r1804_pass51_d5.c
  for pc in 50 30 20 12 8 5; do ./d5 2101 1000000 $pc; done        (about 60 s in total)
  python3 audit_r1785_r1804_pass51_check.py 0 0 3 24 0 2 0 2 8 8
  python3 audit_r1785_r1804_pass51_check.py 6 8 1 4 4 0 0 1 1 2
  python3 audit_r1785_r1804_pass51_check.py 15 13 24 17 0 0 7 4 4 12
Output of the C program (summary lines; the lines listing single forms are omitted; the committed program also
prints the first two s = 0 forms with supp v not inside S, which was added after this run and does not change counts):
```
seed 2101, 1000000 forms, density 50%: mean |R_3| 4.58; corank histogram 0:989718 1:10156 2:125 3:1 4:0 5:0 6:0 7+:0
 corank 1: single repair exists 10155; none 1 (of these: pair repair exists 1, NO pair repair 0; repairing pairs in/in 0, mixed 256, out/out 0)
 corank 1: R838 (k = 1) prediction mismatches 0; X1 violations 0 of 90555 fibres; s = 0 in 188 forms, supp v inside S in 80; 0 in supp v: 0
 corank 2: pair repair 125; no pair 0 (triple repair 0, NO triple 0). corank 3: triple repair 1; needs more than 3 (4-tuples not searched) 0; skipped (|R_3| > 24) 0
seed 2101, 1000000 forms, density 30%: mean |R_3| 7.10; corank histogram 0:960760 1:37652 2:1553 3:31 4:4 5:0 6:0 7+:0
 corank 1: single repair exists 37638; none 14 (of these: pair repair exists 14, NO pair repair 0; repairing pairs in/in 0, mixed 3496, out/out 0)
 corank 1: R838 (k = 1) prediction mismatches 0; X1 violations 0 of 420665 fibres; s = 0 in 1323 forms, supp v inside S in 492; 0 in supp v: 0
 corank 2: pair repair 1551; no pair 0 (triple repair 0, NO triple 0). corank 3: triple repair 31; needs more than 3 (4-tuples not searched) 0; skipped (|R_3| > 24) 2
seed 2101, 1000000 forms, density 20%: mean |R_3| 10.54; corank histogram 0:937052 1:58158 2:4316 3:433 4:41 5:0 6:0 7+:0
 corank 1: single repair exists 58110; none 48 (of these: pair repair exists 48, NO pair repair 0; repairing pairs in/in 0, mixed 12524, out/out 0)
 corank 1: R838 (k = 1) prediction mismatches 0; X1 violations 0 of 767491 fibres; s = 0 in 3723 forms, supp v inside S in 1479; 0 in supp v: 0
 corank 2: pair repair 4280; no pair 0 (triple repair 0, NO triple 0). corank 3: triple repair 433; needs more than 3 (4-tuples not searched) 0; skipped (|R_3| > 24) 36
seed 2101, 1000000 forms, density 12%: mean |R_3| 15.31; corank histogram 0:951848 1:41384 2:4979 3:1662 4:124 5:3 6:0 7+:0
 corank 1: single repair exists 41347; none 37 (of these: pair repair exists 37, NO pair repair 0; repairing pairs in/in 0, mixed 9040, out/out 0)
 corank 1: R838 (k = 1) prediction mismatches 0; X1 violations 0 of 638630 fibres; s = 0 in 5090 forms, supp v inside S in 3064; 0 in supp v: 0
 corank 2: pair repair 4923; no pair 0 (triple repair 0, NO triple 0). corank 3: triple repair 1662; needs more than 3 (4-tuples not searched) 0; skipped (|R_3| > 24) 56
seed 2101, 1000000 forms, density 8%: mean |R_3| 18.66; corank histogram 0:974677 1:20158 2:2996 3:2043 4:126 5:0 6:0 7+:0
 corank 1: single repair exists 20144; none 14 (of these: pair repair exists 14, NO pair repair 0; repairing pairs in/in 0, mixed 3368, out/out 0)
 corank 1: R838 (k = 1) prediction mismatches 0; X1 violations 0 of 338727 fibres; s = 0 in 3552 forms, supp v inside S in 2628; 0 in supp v: 0
 corank 2: pair repair 2968; no pair 0 (triple repair 0, NO triple 0). corank 3: triple repair 2043; needs more than 3 (4-tuples not searched) 0; skipped (|R_3| > 24) 28
seed 2101, 1000000 forms, density 5%: mean |R_3| 21.55; corank histogram 0:991008 1:6255 2:1088 3:1583 4:66 5:0 6:0 7+:0
 corank 1: single repair exists 6254; none 1 (of these: pair repair exists 1, NO pair repair 0; repairing pairs in/in 0, mixed 256, out/out 0)
 corank 1: R838 (k = 1) prediction mismatches 0; X1 violations 0 of 111721 fibres; s = 0 in 1317 forms, supp v inside S in 1129; 0 in supp v: 0
 corank 2: pair repair 1081; no pair 0 (triple repair 0, NO triple 0). corank 3: triple repair 1583; needs more than 3 (4-tuples not searched) 0; skipped (|R_3| > 24) 7
```
Totals: corank-1 forms 173,763 (no single repair: 115, all pair-repaired, 28,940 repairing pairs, all mixed);
R838 k = 1 mismatches 0; X1 violations 0 of 2,367,789 fibres; s = 0 in 15,193 forms, supp v inside S in 8872;
corank 2: 14,928 searched, all pair-repaired; corank 3: 5753 searched, all triple-repaired; not searched: corank >= 4
(364) and |R_3| > 24 (129). 0 in supp(v): never.
Output of the Python program (independent code) on three forms:
```
0 0 3 24 0 2 0 2 8 8: |R_3| = 19, corank 1, P = [5, 14, 20, 30], S = [1, 3, 8, 9, 10, 11, 16, 18], s = 0,
  pushforwards 5: (0,2) (1,4) (16,2); 14: (0,2) (3,2) (8,2) (11,2); 20: (10,2) (18,2) (24,4); 30: (0,2) (16,2) (27,4);
  modifications 116, single repairs 0, repairing pairs 168
6 8 1 4 4 0 0 1 1 2: |R_3| = 18, corank 1, P = [21, 23, 24, 30, 31], |S| = 12, s = 0, all pushforwards even,
  modifications 111, single repairs 0, repairing pairs 480
15 13 24 17 0 0 7 4 4 12: |R_3| = 14, corank 1, P = [3, 4, 6, 8, 13, 20, 22], S = [4, 8, 12, 13, 20, 25], s = 0,
  P inside S: False
```
Pair counts 168 and 480 agree between the two programs.

### Verdict
second AI audit: no gap found in the proved statements of the slice beyond runs 153 to 157 (weaker scope for rounds
1785 to 1797). One ERROR in a remark (E51, harmless) and one MINOR scope note (D51). C1547 strengthened by
independent data. Not PROVEN. A later pass should look at: corank >= 4 at d = 5 (4-tuples and 5-tuples); whether
F396-type forms always have |S| = 2|P| and what the common structure is (all 115 have s = 0); t = 4 at d = 5, 6;
R827 (c); F395.

## Pass 2 of the header and rounds 770 to 779 (row 26c-5r), 2026-12-21 (run 343)

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md, blob bf86d565b0 (file last touched by auditor commit 6578c30),
lines 1 to 195 (title to the end of round 779). Angle of this pass: pass 1 (run 185) rederived the normal form
F096 and the two alternatives of R150 by hand and tested only the zero patterns of the dumps over F_3. Here
(1) R175 (a), (b) with its application to dump 0 and R178 (Steps 1 to 3) were rederived once more from the group
matrices written out from the supports, without looking at pass 1; (2) F096 and R150 were tested on actual
restrictions (A, B, C) to <r> of random tight supports of degree 2 with d = r + 1 a-groups, over F_2 and F_3;
(3) the two d = 4 supports of rounds 774 and 777 were checked as supports (tight, degree 2, nu_ind, Q over F_2).
Not checked (as in pass 1): CEGAR runs, timings, Groebner verdicts (sympy not available), the numeric searches
of round 773, the rule implementations r775_rule.py, r776_rule.py, r778_rule.py and the core soundness claim of
round 778, the header counts, Lemma F, the 'failed approaches' list, the pequalnp recheck line. R176 and R177 were
read, not rederived again (R177 is subsumed by R178).

### Findings

- Header, normal form F096. OK. On every restriction found and every group q with A_R invertible,
  D_p = M_p + N_p M_q equals sum_i (A_R^{-1})[p, i] E_ii, the D_p are independent and M_p is diagonal when
  N_p = 0 (T1: 6722 normal forms, 0 failures; only 48 of them with r = 3, all over F_2).
- Header, R150 with the auditor note of run 185 (second alternative). OK. For fixed (B, C), some A' with a zero
  column exists iff A has a zero column or the group matrices are dependent: 0 failures on 3436 triples; both
  alternatives occur alone (zero column with independent group matrices: 691 triples), so the bracketed note of
  run 185 is needed and the unannotated sentence would be false as an equivalence. Proof, for the record: if
  sum lambda_p M_p = 0 with lambda_q != 0, replace a_p by a_p - (lambda_p / lambda_q) a_q; conversely, with
  independent M_p the matrix A is determined by (B, C).
- 'Codimension-one Lemma K is equivalent to Q(Z) = d - 1 implies nu_ind(Z) >= d - 1' (given Lemma F): OK, same
  two-line argument as in pass 1 (the direction from nu_ind uses R147 (ii), not Lemma F).
- Round 774, support and context. The support is tight (labels found), of degree 2, with nu_ind = 2, and
  Q >= 3 is false over F_2 (T2). So it is one of the cases 'Q = 3 with nu_ind = 2' that the d = 4 certificate has
  to exclude, and the claimed infeasibility agrees with the exact value over F_2. The explicit rational point
  was not recomputed in this pass (T1 of pass 1).
- R175 (round 775). OK. With M_0 = b_1 c_3^T + b_3 c_0^T, M_2 = b_3 c_1^T + b_0 c_2^T, M_3 = b_2 c_2^T + b_1 c_1^T
  read off the support, row 2 of D_2 on the columns {0, 1} is b_3[2] c_1 + b_0[2] c_2 (b_1[2] = 0 and
  supp c_0 = {2}), so c_1 = mu c_2, M_3 = (b_2 + mu b_1) c_2^T is diagonal of rank one with nonzero entry (0, 0),
  hence c_2 is a multiple of e_0, against supp c_2 = {0, 1}. The misprint noted in run 185 (M3 of pass 1) is
  the only remark.
- R178 (round 779). OK. Group matrices as stated agree with the support. Step 1: row 2 of D_1 and D_2 on
  {0, 1} uses only b_0[2] = b_3[2] = 0 and b_1[2] != 0; Step 2: M_0 = alpha M_3 + w e_2^T and
  M_1 = u c_0^T + gamma_1 b_1 e_2^T are identities, and u = 0 needs that M_3 is diagonal (group 3 outside the
  circuit, from the normal form) and that both c_0[0], c_0[1] are nonzero (exact support {0, 1} in the pattern);
  Step 3 as written. The proof is characteristic-free (only divisions by pattern-nonzero coordinates). The
  support is tight, of degree 2, nu_ind = 2, and Q >= 3 is false over F_2 (T2), in agreement.
- Reading note (not an error): R175 and R178 decide single zero patterns; a support is settled only when all its
  patterns are, which is what the CEGAR runs (not audited) are for.

### Tests

    python3 audits/scripts/audit_routeB_r770_779_pass2.py          (about 70 s)
    F_2 r=2 dims=(3, 3, 3): 730 pairs (B,C) admitting a restriction, 910 matrices A; R150 (zero column for some A' iff A has one or the M_g are dependent): 0 failures, positive in 453 (dependent only 167, zero column with independent M_g 213); F096: 1694 normal forms (A, q), 0 failures, |K| histogram {0: 286, 1: 928, 2: 480}
    F_2 r=2 dims=(3, 4, 4): 873 pairs, 1197 matrices A; R150: 0 failures, positive in 702 (dependent only 291, zero column with independent M_g 270); F096: 2189 normal forms, 0 failures, |K| histogram {0: 411, 1: 1160, 2: 618}
    F_3 r=2 dims=(3, 3, 3): 624 pairs, 712 matrices A; R150: 0 failures, positive in 208 (dependent only 84, zero column with independent M_g 109); F096: 1533 normal forms, 0 failures, |K| histogram {0: 124, 1: 710, 2: 699}
    F_3 r=2 dims=(3, 4, 3): 452 pairs, 596 matrices A; R150: 0 failures, positive in 256 (dependent only 133, zero column with independent M_g 94); F096: 1258 normal forms, 0 failures, |K| histogram {0: 123, 1: 568, 2: 567}
    F_2 r=3 dims=(4, 4, 4): 7 pairs, 7 matrices A; R150: 0 failures, positive in 3 (dependent only 0, zero column with independent M_g 3); F096: 15 normal forms, 0 failures, |K| histogram {0: 3, 1: 2, 2: 6, 3: 4}
    F_2 r=3 dims=(4, 5, 4): 7 pairs, 14 matrices A; R150: 0 failures, positive in 10 (dependent only 7, zero column with independent M_g 2); F096: 33 normal forms, 0 failures, |K| histogram {0: 3, 1: 8, 2: 18, 3: 4}
    F_3 r=3 dims=(4, 4, 4): 0 pairs (the random search found no restriction: this line tests nothing)
    support of round 774 (dump 0): max value degree 2 ; tight labels ((0, -4, -3, -2), (1, -4, 0, -3), (3, 6, 2, 4)) ; nu_ind = 2 ; Q >= 3 over F_2: ['0']
    support of round 777 / 779: max value degree 2 ; tight labels ((0, -4, -3, -2), (-3, 0, -2, -4), (6, 4, 3, 5)) ; nu_ind = 2 ; Q >= 3 over F_2: ['0']

(Lines 2 to 6 are abbreviated here; the program prints them in the format of line 1.) The restrictions are
found by random (B, C) and all admissible A (at most 20 per pair); at r = 3 the sample is small.

### Verdict of this pass

second AI audit: no gap found (pass 2; header normal form, R150 with both alternatives, round 774, R175, R178).
No change to the proof file. Statuses unchanged.

## Pass 2 of rounds 780 to 790 (row 26c-5s), 2026-12-21 (run 344)

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md lines 197 to 353 (rounds 780 to 790) of blob bf86d565b0 (HEAD 7b76cad).
Angle: the item pass 1 (run 186) left open, namely the lattice code of R179, read line by line (r780_binom.py complete,
r781_binom.py lines 40 to 109), tested against an independent decision procedure; the soundness test of round 781 rebuilt;
R180 rederived without the earlier audit text and tested in a second characteristic.
Not checked: CEGAR runs, timings, firing counts, core sizes and random completions; sympy Groebner verdicts; R181 to
R183 again (pass 1 stands; nothing new); rounds 786 to 789 (engineering); the pequalnp lines.

### Findings

- R179, statement. OK (as in pass 1). Sharper form used for the test: every monomial of an entry has coefficient 1
  (cells of one list have distinct (b-value, c-value) pairs, the cells of q carry N_p; asserted in the script), so every
  relation is m1/m2 = -1 and the implied relations are the Z-span L of the vectors (m1 - m2, 1) in Z^n + Z/2. A
  two-monomial SDR entry vanishes in every characteristic iff (m1 - m2, 1) is in L (if both (v, 0) and (v, 1) are in L
  then 1 = -1 is implied: no point in characteristic != 2, and the entry is 2 m = 0 in characteristic 2).
- R179, implementation. MINOR, annotated in the proof file. insert() applies the Euclidean step to (stored vector,
  new vector) at the stored pivot column only. If the new vector has a nonzero entry in a column that is not a pivot and
  lies to the left of that pivot, the stored vector (which may be swapped with the new one) gets a nonzero entry left of
  its recorded pivot; the list is then not echelon, and reduce(), which processes pivots in increasing order and gives up
  at the first non-divisible entry or leaves a nonzero remainder, can miss members of the lattice. Soundness is not
  affected: (i) every stored pair (v, c) is obtained from rows by v' = v - t w, c' = c / c_w^t and sign changes, so it is
  a valid relation; (ii) reduce() returns x^{v0} = 1/c only through such steps; (iii) in r781_binom.py the provenance of
  a Euclidean step is 'bp, p = p, bp | p', a superset of what each of the two vectors depends on, and reduce() unions the
  provenance of every vector it subtracts. The test 'res in {0, 2, 1/2}' is dead code with constants +-1 and correctly
  does not treat 1 = -1 as a contradiction.
  Consequence: the code does not decide the statement of R179; it loses prunings (about 8 percent of the lattice firings
  in T2). No verdict of the CEGAR depends on completeness of a pruning rule.
- Round 780, sentences about the dumps. OK for the complete rule too (T1): fires on r773_dump_0 and r778_dump_4_181_1;
  silent on r777_dump_4_171_1, r778_dump_4_171_1, r783_dump_4_191_1 and on the circuit-only part of r773_dump_0. So
  'needs R178, a non-binomial step' (r778_dump_4_171_1) and 'neither R176 nor R179 fires' (round 782) are statements
  about the rule, not artefacts of the incomplete code.
- Round 781 (1), soundness generator. OK as a test design (genuine torus points of the pattern over Q: off-diagonal
  equations hold exactly, chosen SDR entries nonzero). Rebuilt with exact rationals (T4): 0 firings on 497 feasible
  instances. The counts 1134 / 215 are not reproducible without sympy (nullspace basis enters the random stream).
- Round 781 (2), cores. OK: the literals of an entry fix which monomials it contains (two literals 1 per present
  monomial, one zero witness per absent one), so a pattern agreeing with the core has the same used binomials and the
  same SDR entry; with (iii) above the core contains every relation used.
- R180 (round 782). OK, rederived: D2 = u c1^T + w c2^T; (2,0): w[2] c2[0] = 0; column 2: w = lambda u; rank one and
  D2[1,1] != 0; u[0] = 0 and M3(0,1) give c3 = N2 c0 + tau e0; M1 = lambda u c0^T + tau b1 e0^T,
  N1 M0 = N1 (b1 - lambda b3) c2^T + N1 mu b3 e1^T; column 2 and then entry (2,1) = N1 b1[2] c2[1] != 0. Only SDR
  2 -> 1 is used. T5: no point over F_5.

### Tests

    python3 audits/scripts/audit_routeB_r780_790_pass2.py        (59 s)
    T1 dumps: (PORT, COMPLETE)
       r773_dump_0  fires | fires      r778_dump_4_181_1  fires | fires
       r773_dump_1, r777_dump_4_171_1, r778_dump_4_171_1, r785_dump_4_181_1, r789_dump_4_181_1, r789_dump_4_191_1: None | None
       r783_dump_4_191_1, r785_dump_4_191_1: None with a non-echelon basis in PORT | None
       r773_dump_0 circuit-only part: None | None
    T2 random patterns on the dump supports (20000)
       {'port fires': 19527, 'complete fires': 19577, 'lattice firings (complete)': 590, 'PORT ONLY (unsound)': 0, 'complete only (missed by port)': 50, 'echelon broken in port': 156}
       first missed pattern: H [(0,2,3),(0,3,1),(1,3,0),(1,1,3),(2,2,2),(2,0,1),(3,1,2),(3,0,0)] q 0 K [1,2,3] sdr {1: 2, 2: 1, 3: 0};
       zero coordinates: b0[1], b1[0], c1[0], c3[1], c3[2]
    T3 fired patterns with a torus point over F_2: 0 of 590
       exhaustive F_3 search, missed by PORT: 30 patterns, 0 points in total
       exhaustive F_3 search, fired (fewest nonzero coordinates first): 80 patterns, 0 points in total
       control (r777_dump_4_171_1, relaxed feasible, pass 1 count 512): 512
    T4 feasible instances over Q, 3000 tries: {'tried': 2332, 'feasible': 497, 'port fired': 0, 'complete fired': 0, 'two-monomial SDR entries seen': 297}
    T5 R180 over F_5 (r783_dump_4_191_1, c_2 = (1,1,1)): (points, independent, max nullity) = (0, 0, 2)

Limits: PORT reproduces the variable order (insertion order of the symbols) and term order (lex) of the sympy code by
reading it, not by running it; the patterns it misses may differ from those the repository code misses, the defect
itself is read off the code. Most 'fires' of T2 are the trivial cases (one-monomial entry, empty SDR entry); the lattice
case is 590 patterns. T3 over F_3 covers the sparser fired patterns only.

### Verdict of this pass

R179 (statement), round 781, R180: second AI audit: no gap found (pass 2). R179 implementation: MINOR, sound but
incomplete; annotated in the proof file (Auditor revision of run 344). Statuses unchanged.

## Pass 2 of rounds 791 to 806 (row 26c-5t), 2026-12-21 (run 344)

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 791 to 806 (lines 360 to 529 of the file after the note of this run
in round 780; text of the slice unchanged since blob bf86d565b0). Angle: the data sentences pass 1 (run 186) listed as
not checked, namely the classification of round 805 (60 labeled supports, 2 isomorphism types, 25 + 5 split of the
sample, identification with <2,2,2>), the F_2 verdicts of rounds 799 and 805 with a program that shares no code with
r799_ff.py, and the dimension count behind 'geometric rank 3' in R189. The proofs of R184 to R187 and R189 were read
again against the pass 1 derivations (no new derivation written; nothing to add).
Not checked: the F_3 and F_5 runs (see T2: my exact program is too slow for 4 x 4 x 4, r = 3 over F_3); r800_ffp.py;
CEGAR runs and timings of rounds 791 to 798; F099; round 806 (d = 5 sampling, gcd of minors); R190 to R192 (row 26c-2);
the literature sentence.

### Findings

- Round 805, classification. OK, reproduced by an independent enumeration (T1): 513 partial matchings of the 8 cells
  without a pair inside a group; 47879 labeled linear supports; exactly 60 are connected, tight and have nu_ind = 2;
  all have 4 b-values and 4 c-values; 2 isomorphism types under permutations of the legs and of the values, of sizes
  40 and 20. The type of size 40 is the type of the seed-191 support and of the support of
  S((a,b),(d,c)) = a c^T + d b^T; the type of size 20 is the support of <2,2,2> (cells ((i,j),(j,k),(k,i))). The 30
  supports of r799_supports.txt all lie in the class and split 25 + 5 as stated. Tightness was decided exactly over Q
  here (the repository test uses a floating-point nullspace and five random points; on these 47879 supports the two
  give the same 60, so the float test made no error on this class).
- Rounds 799 and 805, F_2 verdicts. OK (T2): Q < 3 over F_2 for all 60 supports of the class and Q >= 3 for the
  positive control, by audit_subrank_decide.c (definition of the subrank, all (A, B) up to row symmetries).
- Remark (no claim of the text is affected): the positive control of round 799 has nu_ind = 3 and is NOT tight (exact
  test); the text calls it 'induced 3-matching' only, which is all that Q >= 3 needs.
- R189 (round 803), zero set. OK (T3): the number of zeros of S over F_q is (2q^2 - 1)^2 + (q - 1)(q^2 - 1)^2 (a = 0:
  d b^T = 0; a != 0, c = 0: the same; a, c != 0: d = s a, b = -c / s), confirmed by counting for q = 2, 3, 5; leading
  term q^5, so the zero set has dimension 5 and the geometric rank is 3.
- R184, R185, R186, R187, method of R188 and round 800: nothing new; pass 1 stands. (Round 800: 'total degree <= 3 < p'
  is used on a linearly parametrized solution space, where the degree in each parameter is at most 3 <= p - 1: correct
  for p >= 5, as pass 1 noted.)

### Tests

    python3 audits/scripts/audit_routeB_r791_806_pass2.py        (75 s; compiles audits/scripts/audit_subrank_decide.c)
    T1 seed-191 support isomorphic to the support of S: True ; to the support of <2,2,2>: False
       partial matchings without a pair inside a group: 513
       labeled linear supports: 47879 ; connected, tight, nu_ind = 2: 60 ; (number of b-values, c-values): [(4, 4)]
       isomorphism types: 2 ; sizes [20, 40] ; Segre type present: True ; <2,2,2> type present: True
       r799_supports.txt: 30 supports, 25 Segre type, 5 <2,2,2> type, 0 other; all in the class: True
       controls: nu_ind(control of round 799) = 3, tight False ; nu_ind(Segre) = 2 ; nu_ind(<2,2,2>) = 2
    T2 F_2: supports of the class with Q >= 3: 0 of 60 ; control: 1   (69 s)
       F_3: skipped (one 4 x 4 x 4 tensor with r = 3 needs about 5 * 10^9 pairs (A, B); a first attempt was stopped
       after 8 minutes without a result)
    T3 zeros of S over F_q: (2, 58, 58) (3, 417, 417) (5, 4705, 4705)

Limits: '60' counts labeled supports in the normal form of r805_enum.py (groups {2k, 2k+1}, labels in matching order),
the same convention as the text; the F_3 and F_5 verdicts of rounds 799 to 802 and 805 remain unreproduced by any
auditor program (for d = 4 they are superseded by R190 to R192, which are proofs over every field, row 26c-2).

### Verdict of this pass

second AI audit: no gap found (pass 2; round 805 classification and the F_2 verdicts reproduced; R189 dimension count
confirmed). No change to the proof file for this slice. Statuses unchanged.

## Pass 2 of rounds 807 to 815, 2026-12-21 (run 345; checklist row 26c-5u)

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md, blob e0782c1101, from 'Round 807.' to the end of round 815 (lines 531 to 629);
registry rows R196, R197. Angle: the item pass 1 (run 186) named as the valuable test and left undone, namely the
d = 5 computations: R196 (Q < 4 over F_2 for the ten types) and R197 (the ten types are the whole class), each with a
program that shares no code with experiments/s22, and the data sentences of rounds 807, 808 about the ten types. The
proofs R193, R194, R195, the evaluation argument of round 811 and the deletion inequality were read again against the
pass 1 derivations (no new derivation written; nothing to add).
Not checked: F101 (point counts, GR = 4), F103 (characteristic-2 geometric rank algorithm, GR = 7 on the one-clause
gadget), the F102 search, the ILP validation of round 815, the author's programs r807_ffd.py / r811_ffd.py themselves
(sympy is not available here; their verdicts are reproduced, their code was read but not run), anything over a field
other than F_2, the protocol paragraphs (topic checks, literature, self-critiques).

### Findings

- R196 (rounds 807 to 811, completed in round 824), all ten types. OK, reproduced (T2): Q(T_Z) < 4 over F_2 for each of
  the ten supports of r807_types.txt. Method (new program audit_codim1_subrank_f2.c, from the definition of the
  subrank, without the determinant of R186): Q(T) >= r = d - 1 iff for some u != 0 in the first leg and some B the
  slices M_k of the quotient by u satisfy 'B M_k C^T diagonal for all k, the diagonals spanning F^r' for some C.
  Entry (i, j) of B M_k C^T is (row i of B M_k) . c_j, so the rows of C decouple: c_j runs over a subspace W_j cut out
  by the rows i != j, the vector of diagonal entries v_j = ((B M_k)_j . c_j)_k runs over a subspace V_j of F^r, and the
  condition is an independent choice v_j in V_j. B runs over the sets of r distinct nonzero rows of rank r (the
  condition is invariant under simultaneous row permutations of B and C). 31 x 26040 = 807240 pairs (u, B) per run;
  no run finds a restriction. Each type was run with the enumerated leg b, with the enumerated leg c where c has 5
  values (types 6, 8), and with the legs a and b exchanged (u on the b-leg): 22 runs, all negative; two positive
  controls with an induced 4-matching are found. The program agrees with audit_subrank_decide.c (run 342, plain search
  over (A, B)) on 1500 random 3 x 3 x 3 tensors (r = 2; 232 negative) and on 43 tensors of format 4 x 4 x 4 (r = 3; 27
  negative, among them the Segre type and <2,2,2>). Together with nu_ind = 3 (T3) this gives Q = 3 over F_2 for the
  ten types, as the registry row says.
- R197 (round 812), classification. OK, reproduced (T4, audit_routeB_r812_enum5.py, standard library, exact tightness
  over Q through the kernel of the incidence matrix): 6345 partial matchings of the 10 cells without a pair inside a
  group, 16 orbits of the b-matching under S_5 x (Z/2)^5, 367 supports in the class, 10 isomorphism types (leg and
  value permutations, exact backtracking), in bijection with the ten supports of r807_types.txt. The numbers 16, 367
  and 10 are those of the registry row and of r812_enum5.txt. At d = 4, nu_ind = 2 the same script gives 513
  matchings and the 2 types of round 805. So the LP tightness test of the repository made no error on this class.
- Round 807 (2), data sentences. OK (T3): the ten supports satisfy the class conditions, are pairwise non-isomorphic,
  have nu_ind = 3, and each of the 50 group deletions leaves nu_ind = 3; exactly 8 types have two c-values lying in a
  single cell (types 6 and 8 have none: all three legs have 5 values).
- Round 808, 'types 6 and 8: every bipartite graph between two legs is 2-regular on 5 + 5 vertices'. OK (T3), and
  these are the only two such types.
- Remark (no statement affected): experiments/s22/r810_f2_status.txt still shows types 5 to 10 as incomplete; it is
  a snapshot of round 812. The segment files r807_out/seg_p{0,1}_t{5..10}_* each contain a DONE line and no FOUND
  line, in agreement with the round 824 sentence of the registry row R196.
- Remark: type 6 has no pair (u, B) at all with every V_j != 0 (in each of its three runs), i.e. for type 6 the
  diagonal condition alone already fails; for the other types candidates exist (24 to 1684 pairs) and fail only at
  the independence of the diagonals. This could be a starting point for a hand proof at d = 5 for type 6 (research,
  not audit).

### Tests

    python3 audits/scripts/audit_routeB_r807_815_pass2.py 40        (about 45 s; compiles the two C programs)
    T1 3 x 3 x 3, r = 2: 1500 random tensors (1 to 14 cells), agreement True, Q >= 2 in 1268
       4 x 4 x 4, r = 3: Segre type, <2,2,2>, control, 40 random tensors (3 to 9 cells): agreement True; values (Segre, <2,2,2>, control) = [0, 0, 1]; Q >= 3 in 15 of the random ones
    T2 r807_types.txt: 10 types; numbers of (a, b, c) values: (5, 5, 6) except types 6 and 8: (5, 5, 5)
       22 runs (type, leg arrangement), 807240 pairs (u, B) each: Q >= 4: 0 in every run
       pairs with all V_j != 0, enumerated leg b: 398, 462, 1344, 1644, 694, 0, 1684, 180, 1470, 303 (types 1 to 10)
       types with Q >= 4 over F_2: 0 of 10 ; controls (nu_ind = 4, 4): [1, 1]   (5 s)
    T3 class conditions (two cells per group, b- and c-values in at most two cells, linear, connected, tight over Q): True
       nu_ind of the ten types: [3, 3, 3, 3, 3, 3, 3, 3, 3, 3]
       nu_ind after deleting one group (5 deletions per type): [3]
       number of single-cell c-values per type: [2, 2, 2, 2, 2, 0, 2, 0, 2, 2] ; types with two: 8
       types whose three leg graphs are 2-regular on 5 + 5 vertices: [6, 8]
       isomorphic pairs among the ten types: []

    python3 audits/scripts/audit_routeB_r812_enum5.py        (6 s on 2 cores)
    T4 d = 5, target nu_ind = 3; partial matchings without a pair inside a group: 6345
       orbits of b-matchings: 16
       supports in the class (b-matching up to group symmetry): 367 ; isomorphism types: 10
       numbers of (b, c) values per type: 2 x (5, 5), 8 x (6, 5)
       bijection with the ten types of r807_types.txt: True
    python3 audits/scripts/audit_routeB_r812_enum5.py 4 2    : 513 matchings, 10 orbits, 10 supports, 2 types

Limits: everything here is over F_2 (R196 claims nothing else). The decoupling argument of the new program is written
in its header and was checked only by the agreement tests of T1 and the positive controls; both programs that decide
Q are auditor programs of the same model family.

### Verdict of this pass

second AI audit: no gap found (pass 2; R196 for all ten types and R197 reproduced by independent programs; data
sentences of rounds 807, 808 confirmed). No change to the proof file. Statuses unchanged (R196, R197 stay PENDING
AUDIT: the reproduction is by an AI session of the same family).

## Pass 2 of row 26c-5v, 2026-12-21 (run 346): rounds 816 to 855, different angle (exact F_2 tests of the open statements)

Audited text: blob e0782c1101 of proofs/STATUS_ROUTE_B_CLAUDE.md at HEAD d23877a (no research commit to the file since
pass 5 of 2026-12-12; only auditor commits). Scope actually read line by line this run: rounds 816 to 829 (lines
630 to 806) and rounds 850 to 855 (lines 1048 to 1117), with the entries 'W_k' and 'Mixed Lemma F' of
OPEN_PROBLEMS.md and F108 of FAILED_APPROACHES.md. Rounds 830 to 849 were NOT reread in this pass (reports of the
author's own Lemma F audit; proofs audited in AUDIT_LEMMA_F_COMPLETE_CLAUDE.md and the Appendix B rows).
Angle: pass 5 could not test W_1 or mixed Lemma F independently for lack of a subrank decision procedure. This pass
uses audits/scripts/audit_subrank_decide.c (run 342, from the definition, no SAT, no author code).

### Findings

- Mixed Lemma F (round 825, open conjecture; not claimed proved). OK as recorded, and the F_2 evidence is reproduced
  on a LARGER class than the author's: no tightness filter at all, only 'every value in at most two cells, no two
  cells agreeing in two coordinates'. 4119 distinct supports with at most 4 values per leg and s(Z) <= 3; Q_F2 = s in
  2580 (2359 with shared values in at least two legs); nu_ind = s in all 2580. Validation inside the same run:
  nu_ind >= s always gave decider answer 1 (the trivial direction), and 1539 supports got the answer 0.
  MINOR (wording, no change made): the entry writes '(tight)' after 'no two cells agreeing in two coordinates',
  while the update of round 826 uses the exact LP tightness of r666_lin.tight_lp. These are different conditions;
  the test above shows that at this size the weaker one is enough over F_2, so the ambiguity is harmless here.
  Limit: s <= 3 and at most 6 cells, so nothing is said about the regime of F107 / (H_F).
- W_1 (round 821, open conjecture). OK as recorded. Tested beyond the author's class (arbitrary F_2 parts inside q
  distinct slices, not only 0/1 supports with values in at most two cells; the parts may overlap in cells and
  cancel): 300 decompositions, 99 with Q = q - 1 exactly (8 with q = 2, 71 with q = 3, 20 with q = 4), a removable
  part exists in all 99 (1, 2, 3 removable parts in 17, 37, 45 cases). Small sample: q = 4 has only 20 cases.
  Note for readers: this does not contradict F106; F106 is the image version (parts of slice rank 1 summing to <2>,
  Q = 2 = q - 1, removal must keep the equivalence class), W_1 asks only for the subrank.
- Round 829 / F108, 'Q_F2(X) = 2, Q_F2(X') = 3'. OK, reproduced without SAT (T3): X has Q >= 2 and not Q >= 3,
  nu_ind 2; X' has Q >= 3, nu_ind 3. (Pass 5 had these only by hand argument.)
- Rounds 850 to 855 (K1, R207, R208, F111, F112, R209). Report text only; reread for consistency. OK: every 'proved'
  there points to LEMMA_K1_CLAUDE.md or the paper (own audit rows); F112 is stated for F_2 only, as the
  self-critique of round 854 says; R209 is conditional on Lemma K (open). The sentence of round 850 'with Lemma F
  proved' must still be read with the audit status of Lemma F (Appendix B of papers/subrank_complexity.tex is the
  audited proof; LEMMA_F_COMPLETE_CLAUDE.md alone is OPEN GAP, run 181). No new annotation inserted.
  Not checked: r851_supp.py (508 supports), r853_merged.py (6912 supports), F112 (9 of 1315).

### Tests

    gcc -O2 -o /tmp/dec audits/scripts/audit_subrank_decide.c
    python3 audits/scripts/audit_routeB_r816_855_pass2.py /tmp/dec 346 6000 0 1      (about 2 minutes)
    T1 mixed Lemma F over F_2 (no tightness filter): supports 4119 (distinct after compacting, s <= 3), Q = s in 2580 (2359 with shared values in at least two legs), of these nu_ind < s: 0
       (cells, s): [supports, Q = s, failures] [((3, 2), [178, 170, 0]), ((3, 3), [31, 31, 0]), ((4, 2), [611, 609, 0]), ((4, 3), [505, 339, 0]), ((5, 3), [1743, 738, 0]), ((6, 3), [1051, 693, 0])]
    python3 audits/scripts/audit_routeB_r816_855_pass2.py /tmp/dec 346 0 300 2       (about 2 minutes)
    T2 W_1 over F_2, arbitrary slice parts: decompositions 300, with Q = q - 1: 99, without a wasted part: 0
       q: [cases with Q = q - 1, failures] [(2, [8, 0]), (3, [71, 0]), (4, [20, 0])]  number of removable parts: count [(1, 17), (2, 37), (3, 45)]
    python3 audits/scripts/audit_routeB_r816_855_pass2.py /tmp/dec 346 0 0 3         (under 1 s)
    T3 X: dims (3, 3, 4), Q >= 2: 1, Q >= 3: 0, nu_ind 2  (expected (1, 0))
    T3 X': dims (3, 4, 4), Q >= 2: 1, Q >= 3: 1, nu_ind 3  (expected (1, 1))

A first attempt with supports of up to 5 values per leg and 2600 decompositions did not finish in 10 minutes and
was abandoned (negative answers of the decider at r = 3 are slow); the numbers above are from the reduced run.

### Verdict of this pass

second AI audit: no gap found (rounds 816 to 829 and 850 to 855 as reports; W_1 and mixed Lemma F remain open
conjectures, now with independent exact F_2 evidence at s, q - 1 <= 3). One MINOR wording remark, no file changed.

## Pass 2 of rounds 856 to 892 (run 347, 2026-12-21; row 26c-5w)

Audited file state: blob e0782c1101 of proofs/STATUS_ROUTE_B_CLAUDE.md before the auditor note of this run (last
research commit touching proofs/ or papers/: none since 2026-12-19; rule (a) empty). Scope: lines 1123 to 1403 (rounds
856 to 892) read completely, line by line. Angle of this pass: the items that pass 1 (run 188) left open or took
from the author: the upper bound of R213 at n = 5, the count of round 868, the numerical observations of rounds
872 (b) and 882, and a consistency test of the corollary of R215. Proofs that sit in files with their own audit rows
(R210 and F113 in SUBRANK_PARAMETERIZED_CLAUDE.md; R211, R212, R215 in the paper and MMN_N4_CLAUDE.md; Lemma B-cons,
B-killer, B-killsib in LEMMA_F_COMPLETE_CLAUDE.md and Appendix B of the paper) were NOT reread in this pass.

### Findings by round

- Rounds 856 to 867. Reports (R210, paper writing). Nothing new to test. OK. Literature statements (Yang, Chen-Ye,
  AVZ, Chlebik-Chlebikova, HSS, BILPS, Strassen) not verified by any auditor run.
- Round 868. MINOR. The sentence 'for each rank-3 B in F_2^{3x4} ... 38700 (B, u) pairs' does not match the field:
  the number of matrices of rank 3 over F_2 is 15 * 14 * 12 = 2520, giving 37800 pairs. The script
  (experiments/s22/r868_q222_f2.py) filters with numpy.linalg.matrix_rank, that is rank over Q: 2580 matrices,
  38700 pairs (recounted here with exact arithmetic). Rank 3 over F_2 implies rank 3 over Q (an odd 3 x 3 minor is
  nonzero), so the script covers a superset; the 60 extra matrices have rank 2 over F_2 and cannot give <3>. The
  conclusion Q_F2(<2,2,2>) = 2 is not affected (and pass 1 confirmed it without R186). Annotated in place.
- Round 869. Not retested in this pass (pass 1: exhaustive over F_3, F_5, orbit reduced over F_7).
- Round 872 (b). OK, and trivial: for singular Phi of size 3, diag(Phi, Phi, Phi) has rank at most 6, so all
  7 x 7 minors vanish; 3 * C(9,7)^2 = 3888 is the number of minors quoted. The check is therefore no evidence for the
  divisibility by det(Phi) beyond this rank statement (the divisibility itself follows from it, det being
  irreducible; the proof of R211 says this through 'every r x r minor contains a full block').
- Round 872, Step 3 dimension counts (kernel-kernel n^2 - 2n, kernel-cokernel n^2 - 2n + 1, all below n^2 - n - 1
  for n >= 3): rederived. OK.
- Round 873 (scheduled part), R213. OK, now complete. The upper bound at n = 5 was the item left by pass 1.
  New program audits/scripts/audit_r213_n5_upper_pass2.c: decide 'is there an induced matching of size exactly T'
  in a normal form. Let t be the largest number of cells of S at a vertex (a value of one of the three index
  sets I, J, K). After a cyclic shift and permutations, a = 0 carries t cells (0,j,j), j < t, the other values of
  a have degrees d_1 >= d_2 >= ... (all at most t), and all degrees in J and K are at most t. Then
  T <= t + sum d_a prunes the search strongly. Results (mode 0 = this normal form; mode 3 = only 'a = 0 has the
  largest degree among the values of a', which needs S_n^3 only):
    n = 2, 3, 4, 5: sizes 2, 6, 9, 12 exist, sizes 3, 7, 10, 13 do not, in both modes
    (n = 5, T = 13: 2742 nodes in mode 0, 143355 in mode 3, under 0.1 s).
  Every matching printed by the program is checked from the definition in Python (distinct values in each leg, no
  other support cell inside the product of the three projections); the author's 12 cells of r873_im_n5.txt pass the
  same check. Cross-check of the old program: audit_r213_im_nnn.c with 'fix' and target 10 at n = 4 gives max 9.
  The plain exhaustive program of pass 1 at n = 5 (target 13) was run again as a third check and finished this
  time: 793,700,749 nodes, no induced matching of size 13.
  The case t = n is immediate by hand: the cells (0,j,j), j < n, force the (b,c) edge set to be the diagonal, so
  |S| = n. The case t = n - 1: the (b,c) edges inside [t] x [t] are the diagonal only, so |S| <= t + 2n - 1 = 3n - 2,
  which is 13 at n = 5; so t = 4 is not excluded by counting alone, the program excludes it (22 nodes).
- New data (auditor computation, unreviewed, not a registered result): nu_ind(supp <6,6,6>) = 18 (size 18 exists,
  all degrees 3; size 19 does not; both modes, 8.2 million nodes in mode 3) and nu_ind(supp <7,7,7>) = 22 (size 22
  exists, 23 does not; mode 0 only, 328 million nodes, 40 s). So the sequence is 2, 6, 9, 12, 18, 22 and the support
  method gives Q(<6,6,6>) >= 18, Q(<7,7,7>) >= 22, against ceil(3 n^2 / 4) = 27, 37. An 18-cell induced matching for
  n = 6: (0,0,0) (0,1,1) (0,2,2) (1,0,3) (1,1,4) (1,3,2) (2,0,5) (2,2,4) (2,4,1) (3,1,5) (3,4,0) (3,5,2) (4,2,3)
  (4,3,0) (4,5,1) (5,3,5) (5,4,3) (5,5,4).
- Rounds 874 to 881 (G873 repair reports). Report text; the lemmas have their own audits (Appendix B of the paper;
  LEMMA_F_COMPLETE_CLAUDE.md is OPEN GAP since run 181). SAT pattern tests not reproduced (as in pass 1).
- Round 882. OK. r882_div.py rerun: det R nonzero at singular Phi in 20 of 20 trials for (n, r) = (4, 12), and
  controls 0 of 20 for (4, 13) and (3, 7), 20 of 20 for (3, 6). Explanation: rank R(Phi) <= n rank(Phi) <= n(n - 1),
  so det R vanishes on singular Phi exactly when forced by r > n(n - 1). The self-critique of the round is right
  that this shows failure of Step 1 only for generic X, Z.
- Round 883, R215 corollary Q(<n,n,n-1>) <= n(n - 1) - 1. Consistency test, new program
  audits/scripts/audit_r215_cor_im_rect_pass2.c: nu_ind(supp <3,3,2>) = 4 <= 5 and nu_ind(supp <4,4,3>) = 7 <= 11
  (exact). No contradiction; the test is weak (the support bound is far below the corollary).
- Round 884, self-critique (3): dim of V cap {rank <= 2} >= 12 + 12 - 16 = 8 for n = 4: the rank <= 2 locus of 4 x 4
  matrices has dimension 12; correct over an algebraically closed field. OK.
- Rounds 885 to 892. Reports of failed searches (F114, F115) and of paper work; annealing and SAT runs not
  reproduced. OK as reports.

### Tests

    cd audits/scripts && python3 audit_routeB_r856_892_pass2.py n7      (45 s; 2 s without n7)
    1. nu_ind(supp <n,n,n>)
       n=5 mode=0: size 12 exists (checked from the definition), size 13 does not (nodes 2742)
       n=5 mode=3: size 12 exists (checked from the definition), size 13 does not (nodes 143355)
       n=6 mode=0: size 18 exists (checked from the definition), size 19 does not (nodes 92320)
       n=6 mode=3: size 18 exists (checked from the definition), size 19 does not (nodes 8240370)
       n=7 mode=0 only: size 22 exists, size 23 does not (nodes 328061342)
       author's 12 cells for n = 5: induced matching, checked from the definition
    2. rank 3 over Q: 2580 (x 15 = 38700); rank 3 over F_2: 2520 (x 15 = 37800)
    3. n=4 r=12: 20/20; n=4 r=13: 0/20; n=3 r=7: 0/20; n=3 r=6: 20/20
    4. nu_ind(supp <3,3,2>) = 4 <= 5; nu_ind(supp <4,4,3>) = 7 <= 11
    ALL CHECKS PASSED
    (n = 2, 3, 4 lines omitted here; the degree cap on J and K never binds at n = 5, T = 13, it does at n = 6.)
    gcc -O2 -o old audits/scripts/audit_r213_im_nnn.c && ./old 5 fix 13     (the plain exhaustive program of pass 1, a few minutes)
    n=5 mode=fix target=13 nodes=793700749 max=12
    So the upper bound at n = 5 has three exact confirmations without SAT (two normal forms and the plain search).

### Verdict of this pass

second AI audit: no gap found (rounds 856 to 892 as reports). One MINOR (count of round 868), annotated. R213 is now
reproduced completely without SAT, including the upper bound at n = 5. Not done: literature; SAT pattern tests of
rounds 876 to 881; searches of rounds 885 to 888; round 869 not retested.

## Pass 2 of rounds 893 to 956 (run 347, 2026-12-21; row 26c-5x)

Audited file state: blob e0782c1101 plus the auditor note of this run on rounds 868 and the end of the file (rounds
893 to 956 unchanged since pass 1 except for the bracketed note of run 189 in round 914). Scope: the log text of
rounds 893 to 956 (lines 1408 to 1666 of the current file) read completely, line by line, as reports. The proofs named
in the slice (R216, R217, G898 in Appendix B of papers/subrank_complexity.tex; R218; R220; R221, R222; R223; R224 to
R226; F116 to F128) sit in files with their own audit rows and were NOT reread in this pass. Angle of this pass: a
data sentence that no auditor run had reproduced in full, and cheap arithmetic checks.

### Findings by round

- Rounds 893 to 908 (Appendix B repairs). Reports. The log is honest about the three written gaps (G873, the
  toggling sentence, G898) and their repairs. The pattern counts 229 / 6200 (round 896) and 215 / 6200 (round 898)
  are still NOT reproduced by any auditor run (they need the pattern generator of experiments/s22; not attempted).
- Round 910. The MINOR of pass 1 stands (n^2 - n equals the border bound ceil(3 n^2 / 4) at n = 4; 'weaker for
  n >= 5' would be exact). Not changed (the paper's wording was audited in its own rows).
- Round 936, 'n = 4, q = 9 exact solution with norm sqrt(27)': consistent with a monomial restriction given by an
  induced matching of size 9 (three 0/1 maps with 9 ones each). OK.
- Round 949 / 950, 'g_F2(W) = 2 exceeds the asymptotic subrank 2^{h(1/3)} of W': 2^{h(1/3)} = 1.88988 < 2. OK
  (the value of the asymptotic subrank of W is a citation, not verified).
- Round 951, sr_F2 = 5 of the R138 tensor: audited in AUDIT_SUBRANK_GAIN_CLAUDE.md (confirmed exhaustively there).
- Round 952, 'the threshold-2 case holds on all 45866 non-slice intersecting supports in [m]^3, m <= 4'. OK,
  reproduced in full for the first time (pass 1 of TERM_RANK_F2 had the 5949 intersecting supports of [3]^3,
  slices included). New program audits/scripts/audit_routeB_r952_intersecting_pass2.c: clique search over the cells
  (no networkx), Q >= 2 over F_2 decided from the definition by trying all (a1, a2), (b1, b2) and solving for the
  third map (no SAT). Counts: m = 2: 18; m = 3: 1512; m = 4: 44336; total 45866, equal to the author's
  (r952_c598_m3.txt, r952_c598_m4.txt give 1512 and 44336; the 18 of m = 2 are 8 majority families, 8 triples of
  an even cube and the 2 even cubes). None has Q_F2 >= 2. Control: sets containing two cells that differ in all
  coordinates give Q_F2 >= 2 in 1868 of 1869 samples at m = 4. Since round 956 this case is a consequence of R226.
- Rounds 953 to 956 (R224, R225, R226): own audit file, two passes (run 300 the latest). Not reread.
- All other rounds: reports of searches, reviews by other sessions, paper edits, literature notes. Read for
  consistency with the registry statuses quoted in this checklist; no contradiction seen. Not reproduced: census
  counts of rounds 906, 907, 916, 917, 920 to 924, 928 to 930; numerical searches of rounds 935 to 938; SAT data;
  the reviews by other sessions; every citation.

### Tests

    gcc -O2 -o inter audits/scripts/audit_routeB_r952_intersecting_pass2.c && ./inter 2 && ./inter 3 && ./inter 4   (2 s)
    m=2: non-slice intersecting sets 18, with Q_F2 >= 2: 0; by size: 3:8 4:10
    m=3: non-slice intersecting sets 1512, with Q_F2 >= 2: 0; by size: 3:216 4:594 5:486 6:189 7:27
    m=4: non-slice intersecting sets 44336, with Q_F2 >= 2: 0; by size: 3:1728 4:7344 5:12096 6:12096 7:7488 8:2880 9:640 10:64
    control (sets with two disjoint cells, 2 to 5 cells): Q_F2 >= 2 in 1868 of 1869   (m = 4)

### Verdict of this pass

second AI audit: no gap found (rounds 893 to 956 as reports; no new finding). The proof file was not changed for this
slice. This pass is shallow by design: the mathematics of the slice lives in other files.


## Pass 2 of rounds 957 to 1073 (run 348, 2026-12-21; row 26c-5z)

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md blob 3a572a106d, section '## Round 957' to the line before '## Round 1074'
(now lines 1667 to 2139). Rounds 957 to 997 read completely, line by line (topic lines and self-critiques). Rounds
998 to 1073 (minimal mode) were NOT read line by line in this pass: the first 14 rounds and every line naming a
result, a failed approach or an audit were read; they contain no mathematical statement (confirms pass 1).

Angle of this pass: statements that live only in the log (or in a manuscript sentence) and were not tested in pass 1.
Every named result (R227 to R235, F129 to F131, C991) has two passes of its own (rows 26c-15a to 26c-16c and the
manuscript rows); they were not redone.

Findings.
- Round 991, 'subrank of the bipartite encoding equals the biadjacency rank' (item R8 of the fourth referee pass,
  one sentence of papers/subrank_complexity.tex): rederived. T = sum_u e_u (x) M_u (x) e_u with M_u the row of u.
  The flattening of the second factor against the other two has rank rk(M), so Q <= rk(M); with M[R, C]
  nonsingular, restricting factors 1, 3 to R and applying to factor 2 a map that sends M[u, .] to e_u for u in R
  gives <rk(M)>. OK, over every field and with arbitrary nonzero coefficients. Tested with the exact decider: 320
  matrices over F_2, F_3, 960 decisions, 0 mismatches.
- Round 958, even-cube criterion (Q = 2 iff char != 2 and the coefficient product is a nonzero square): consistent
  with the hyperdeterminant criterion (Cayley's Delta of the even cube is 4 times the product); all 17 coefficient
  patterns over F_2, F_3 agree with the exact decider. OK.
- Round 991, C991 example: the multiplication tensor of Q(sqrt 2) has Delta = 8 > 0, not a rational square, so
  Q_Q = 1 < Q_R = Q_C = 2 given the criterion (confirmed in pass 1 over F_3, F_5); its reduction mod 3 has Q = 1 by
  the decider (2 is not a square mod 3). OK.
- Round 994, 'R229 gives 2 > 1 on the triangle': the triangle graph tensor is W (cells 001, 100, 010); nu = 1,
  nu^(3)_f = 2 for every f, Q = 1 over F_3 (decider). OK.
- Round 979, three-factor projection form (coordinate subtensors of format k^2 x k^2 x k^2 suffice): rederived by
  hand (choose a coordinate set on which the span of the at most k^2 vectors T(a_i, b_j, .) projects injectively,
  move C onto it, repeat for the other two factors with the new C fixed). OK; exhaustive test exists (row 26c-15a).
- Rounds 986, 987, 'thresholds must grow at least like (log n)^(1/3) at order 3': follows from the q^(O(k^3))
  poly(n) bound of R234 as a statement about where a reduction can be hard unless P = NP; reasoning only. OK.
- MINOR (wording, not annotated; a log sentence): round 972 says the DFT maps the structure tensor of F_p[Z/m]
  'to m<m>'; with a DFT in each of the three factors the image is m^2 <m>, with a normalised inverse transform in
  the third factor it is <m>; in every reading it is a nonzero multiple of <m> because m is invertible mod p, so
  Q = m is unaffected.

NOT reproduced: SAT and numerical data of rounds 963 to 966, 973, 977, 979, 981, 985; referee reports; citations
(Glynn 1998, Chen-Ye, Hall-Paige, Maillet, Paige, de Silva-Lim); the 26-cell gadget statements of rounds 958, 973
(audited in AUDIT_PARITY_BOUND_CLAUDE.md, not rerun here).

Tests:
    gcc -O2 -o /tmp/dec audits/scripts/audit_subrank_decide.c
    python3 -u audits/scripts/audit_routeB_r957_1073_pass2.py /tmp/dec        (about 3 minutes)
    (a) F_2, 3 x 3 biadjacency matrices (entries in (0, 1)): 200 matrices, rank histogram {0: 9, 1: 53, 2: 116, 3: 22}, decisions 600, mismatches of [Q >= r] against [rank >= r]: 0
    (a) F_2, 4 x 4 biadjacency matrices (entries in (0, 1)): 40 matrices, rank histogram {1: 5, 2: 13, 3: 20, 4: 2}, decisions 120, mismatches of [Q >= r] against [rank >= r]: 0
    (a) F_2, 3 x 5 biadjacency matrices (entries in (0, 1)): 40 matrices, rank histogram {1: 1, 2: 18, 3: 21}, decisions 120, mismatches of [Q >= r] against [rank >= r]: 0
    (a) F_3, 3 x 3 biadjacency matrices (entries in (0, 1, 2)): 40 matrices, rank histogram {1: 14, 2: 17, 3: 9}, decisions 120, mismatches of [Q >= r] against [rank >= r]: 0
    (b) even cube: 17 coefficient patterns over F_2, F_3; Q >= 2 exactly when char != 2 and the product is a nonzero square: mismatches 0; pattern (1,1,1,2) over F_3 (the tensor of Q(sqrt 2) mod 3): Q >= 2 is 0
    (c) triangle graph tensor: nu = 1 | nu^(3)_f for f = 1, 2, 3: [2, 2, 2] | nu^(2)_f: [1, 1, 1] | over F_3: Q >= 1: 1 Q >= 2: 0
    (d) hyperdeterminant of the multiplication tensor of Q(sqrt 2): 8
The decider has r <= 3, so at 4 x 4 the test does not separate rank 3 from rank 4.

Verdict of this pass: second AI audit: no gap found. No text of the proof file changed; no entry in the shared
files.

## Pass 2 of rounds 1074 to 1122 (run 349, 2026-12-21; row 26c-5za)

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md, blob 3a572a106d (HEAD 0256e8e), lines 2140 to 2338 (rounds 1074 to
1122 and the user note before round 1122), read completely, line by line. The slice is a log of reports; every
named result has its own proof file and audit file (list in pass 9 above). Angle of this pass, different from pass 9
(which rederived R239 over F_2): (1) the result of the slice with the strongest consequence, the halving reduction
behind R255 (round 1117), executed on explicit circuits with real NOT gates, the test that the audit of
CLIQUE_NEGATION_LIMITED_CLAUDE.md (run 61) asked a later pass to make; (2) the one datum of the slice that was still
undecided (round 1112: minimum circuit size of SAT_10; run 60 left '10 or 11'); (3) arithmetic consistency of the
figures quoted in the topic lines.

### Findings

- Round 1117 / R255, halving reduction (Section 1 of CLIQUE_NEGATION_LIMITED_CLAUDE.md): OK. Rederived before
  reading the proof. The auditor's first attempts at a dichotomy failed (after replacing the first NOT gate by a
  constant, the new circuit is correct only where B has the matching value, and combining f_0 and f_1 doubles the
  remaining NOT gates); the step that makes it work is that B itself is a monotone wire already present in the
  circuit, so 'f_1 AND B' and 'f_0 OR B' cost one gate and no NOT gate: in case B, B = 0 on every k-clique-free
  graph inside S, so f_0 OR B = f_0 = C = 0 there, and on graphs with a k-clique f_0 OR B >= C = 1 or B = 1; in
  case A, every remaining input is >= h, so B = 1 and f_1 AND B = C. No use of fan-out or of the position of later
  NOT gates: after the substitution the next NOT gate in topological order again reads a NOT-free wire (constants are
  monotone).
  Circuit-level test (new): 1200 circuits over {AND2, OR2, NOT} for CLIQUE(v, k), v = 4 to 7, built from a random
  monotone DNF by function-preserving rewrites that create NOT gates with fan-out, NOT gates reading NOT gates and
  NOT gates reading non-monotone wires (1 to 5 NOT gates, up to 112 gates). The step is executed on the circuit, with
  a random S of floor(|U|/2) vertices and a random witness h in case A; after each of the 3000 steps the truth table
  on all 2^C(v,2) inputs equals CLIQUE_k on the surviving vertices, the NOT count has dropped by one, the size is at
  most s + (number of steps), and at least floor(v/2^t) vertices survive: 0 failures (514 case A, 2486 case B). The
  first NOT gate always read a NOT-free wire. Three negative controls fail as they must: case B applied although a
  witness h exists (32 of 32 wrong); case A with an h that contains a k-clique (65 of 65 wrong); the step applied to
  a NOT gate whose input is not monotone (61 of 264 wrong). So the hypotheses 'first NOT gate' and 'h k-clique-free'
  are both used, and the test is able to fail.
  Limits of this test: v <= 7 only, so every surviving instance after two steps is trivial (fewer than k vertices);
  the test checks the reduction, not the combination with Alon-Boppana, which is quoted and has never been opened by
  an auditor.
- Rounds 1118, 1121, 1122, exponent bookkeeping in terms of n = C(m, 2): (1/2) log2 n (vertex halving), (3/4) log2 n
  (N ~ m^(3/2)/R^3 blocks), log2 n - 18 log2 log2 m (N = m^2/(4 R^4), R about (log m)^(4.5)): OK, they agree with
  log2 N for the three block counts.
- Round 1112, SAT_10 (new, closes the item left open by run 60): the minimum circuit size is exactly 11. Proof. Run
  60: 9 essential bits (>= 8 binary gates), Markov decrease 2 (>= 2 NOT gates), and a circuit with 9 binary gates and
  2 NOT gates. Suppose a circuit of size 10: exactly 8 binary gates and 2 NOT gates, no constants (a binary gate with
  a constant input can be removed, leaving 7). The 8 binary gates have 16 input slots; following NOT gates backwards,
  every slot has a source that is a variable or a binary gate. Each of the 9 essential variables is the source of at
  least one slot (the output is a binary gate or a NOT chain over one), and each of the 7 binary gates other than the
  output gate is the source of at least one slot (otherwise it is useless and 7 binary gates would do). 9 + 7 = 16, so
  every source feeds exactly one slot: the circuit is a read-once formula over AND, OR with negations, and such a
  formula is unate in every variable (induction: AND and OR of unate functions on disjoint variables; NOT reverses
  all directions). But SAT_10 restricted to x0 = x4 = x7 = 1, x6 = x8 = x9 = 0 is (x2 and x5) or (not x2 and x3),
  increasing in x2 at (x5, x3) = (1, 0) and decreasing at (0, 1). Contradiction. Hence 11, which equals the quoted
  value 5k + 1 of L041 at k = 2 (the ERROR of run 60 about k = 1 stands). Unreviewed; recorded in an 'Auditor
  revision (run 349)' at the end of proofs/SAT_CIRCUIT_LINEAR_CLAUDE.md.
- Arithmetic of the topic lines, checked by hand: round 1075, g_2 = 4.4035 is 1/delta with delta + H(delta) = 1
  (delta = 0.2271): OK. Round 1076, generic rank ceil(n^3/(3n - 2)) is 24 = 3n at n = 8 and 30 > 27 at n = 9: OK.
  Round 1084, 3423/256 = 13.37, so r >= 14: OK. Rounds 1089 to 1093: 2 < 3 for cubic fields agrees with
  ceil(3/2) = 2 of R239; F_8 x F_8 = 4, F_4 x F_16 = 3, F_4^3 = 3 agree with sum ceil(n_i/2). Rounds 1098 to 1106:
  N^(5/2) = M^(5/4), N^3 = M^(3/2), N^4 = M^2 with M = N^2; s t^3 >= N^(5/2) gives total size N^(5/8) and
  s t >= N^(5/2) gives N^(5/4): OK.
- Code lengths of rounds 1076, 1079 (N_2(n, n), N_2(5, 6), N_2(6, 7)): listed as NOT reproduced in pass 9, but they
  were reproduced by audit run 55 (AUDIT_TENSOR_RANK_LOWER_BOUNDS_CLAUDE.md). Threshold degrees of round 1109: by run
  60. So the list of pass 9 shrinks to: parity-decision-tree depths (round 1082), Monte Carlo runs (rounds 1099,
  1106, 1107), the integer programs behind F135, and all literature statements.

No GAP, no ERROR. No MINOR in the slice itself.

### NOT done in this pass

The proof files behind R236 to R254 were not reopened (their audits were trusted for everything except the points
above). Parity-decision-tree depths of round 1082 and the Monte Carlo runs: not reproduced. Sections 6 to 11 of
CLIQUE_NEGATION_LIMITED_CLAUDE.md (R256, R257): not retested here (run 62 has a circuit-level test of Lemma D0).
Literature: nothing opened; in particular the status of R255 to R257 against the literature (Jukna's note, arXiv
2612.00464) is still unknown to every auditor run.

### Tests

    python3 audits/scripts/audit_routeB_r1117_halving_circuit_pass2.py 150      (5 s)
    v=4 k=2 NOT=2 runs=150: steps 300 (case A 45, case B 255), failures 0, first NOT wire non-monotone 0, max size 13
    v=5 k=2 NOT=3 runs=150: steps 450 (case A 79, case B 371), failures 0, first NOT wire non-monotone 0, max size 21
    v=5 k=3 NOT=2 runs=150: steps 300 (case A 48, case B 252), failures 0, first NOT wire non-monotone 0, max size 37
    v=6 k=3 NOT=1 runs=150: steps 150 (case A 19, case B 131), failures 0, first NOT wire non-monotone 0, max size 63
    v=6 k=3 NOT=3 runs=150: steps 450 (case A 90, case B 360), failures 0, first NOT wire non-monotone 0, max size 71
    v=6 k=3 NOT=5 runs=150: steps 750 (case A 134, case B 616), failures 0, first NOT wire non-monotone 0, max size 79
    v=6 k=4 NOT=2 runs=150: steps 300 (case A 52, case B 248), failures 0, first NOT wire non-monotone 0, max size 97
    v=7 k=3 NOT=2 runs=150: steps 300 (case A 47, case B 253), failures 0, first NOT wire non-monotone 0, max size 112
    NEGATIVE CONTROL v=5 k=2 NOT=3, case B applied although a case A witness h exists: 0 of 0 wrong
    NEGATIVE CONTROL v=6 k=3 NOT=4, case B applied although a case A witness h exists: 18 of 18 wrong
    NEGATIVE CONTROL v=7 k=3 NOT=3, case B applied although a case A witness h exists: 14 of 14 wrong
    NEGATIVE CONTROL v=5 k=2 NOT=3, case A with an h that is not k-clique-free: 31 of 31 wrong
    NEGATIVE CONTROL v=6 k=3 NOT=4, case A with an h that is not k-clique-free: 24 of 24 wrong
    NEGATIVE CONTROL v=7 k=3 NOT=3, case A with an h that is not k-clique-free: 10 of 10 wrong
    NEGATIVE CONTROL v=5 k=2 NOT=3, step applied to a NOT gate whose input wire is not monotone: 39 of 93 wrong
    NEGATIVE CONTROL v=6 k=3 NOT=4, step applied to a NOT gate whose input wire is not monotone: 8 of 101 wrong
    NEGATIVE CONTROL v=7 k=3 NOT=3, step applied to a NOT gate whose input wire is not monotone: 14 of 70 wrong
    (the control '0 of 0' at k = 2 is empty by nature: the only 2-clique-free graph inside S is the empty one)

    cd audits/scripts && python3 audit_routeB_r1112_sat10_min_pass2.py           (1 s)
    SAT_10: 8 strings; essential bits [0, 2, 3, 4, 5, 6, 7, 8, 9] (9); Markov decrease 2, so >= 2 NOT gates; 11-gate formula verified
    SAT_10 is not unate in the variables [2]
    read-once formulas on 3 variables: 64 functions, all unate: True; multiplexer unate: False; multiplexer among them: False
    conclusion: no circuit of size 10 (8 binary + 2 NOT would be read-once); minimum circuit size of SAT_10 = 11

### Verdict of this pass

second AI audit: no gap found (rounds 1074 to 1122). No text of the log changed. One auditor datum added to
proofs/SAT_CIRCUIT_LINEAR_CLAUDE.md (minimum of SAT_10 = 11). No entry in the shared files.

## Pass 2 of rounds 1123 to 1150 (run 349, 2026-12-21; row 26c-5zb)

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md, blob 3a572a106d, lines 2339 to 2450 (rounds 1123 to 1150), read
completely. Log of reports; named results have their own audit files (list in pass 10 above). Angle of this pass:
the data of rounds 1147 and 1148 that no audit pass had recomputed (pass 10 rebuilt the count table of round 1147
but not the WL columns; run 66 checked Lemmas TW, DEL, HYB by reasoning only and did not re-run the census), from
proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 6 and 7, which were reread completely for this purpose.

### Findings

- Round 1147, WL columns of the table of Section 6: reproduced. For the bases K4, K3,3, Petersen (m = 16, 24, 40)
  K(B, even) and K(B, odd) are 1-WL equivalent and equivalent under the folklore two-dimensional WL on ordered pairs
  (the strongest convention called 2-WL, so the statement holds under every convention). Controls: the same code
  separates C6 from two triangles at dimension 2 and not at dimension 1, and three-dimensional WL separates the pair
  on the K4 base, as it must (K4 counts 8 / 0). 'Isomorphic: no' follows from the clique numbers (pass 10).
- Round 1148, Lemma TW and Lemma DEL as explicit maps: OK. The flip of x_uv is a bijection of the vertex labels and
  an isomorphism K(B, c) -> K(B, c + e_u + e_v) for every edge of the three bases and both parities (60 maps); and
  K(B, 0) - class(v) and K(B, e_v) - class(v) are EQUAL as labelled graphs for every v (20 cases), which is the
  remark of run 66. Together with TW (move the charge from vertex 0 to v along a path) this is the deletion
  isomorphism 'for all 6 constraints (K3,3) and all 10 constraints (Petersen)' of the note.
- Round 1148, census on the K3,3 base: reproduced exactly. Induced 5-vertex subgraphs: 29 isomorphism classes,
  identical counts for even and odd. Induced 6-vertex subgraphs: 26 classes with different counts (96 classes occur
  in the even graph, 95 in the odd one, 98 in the union; K6: 16 / 0). Also K3 416 / 416, K4 336 / 336 (the table of
  round 1147), K5 96 / 96.
- MINOR (wording of the topic line of round 1147, not annotated): 'agree exactly on ... K4 counts ... (computation
  on K4, K3,3, Petersen)' is true for K3,3 and Petersen only; on the K4 base the K4 counts are 8 / 0, as the table
  and the parenthesis under it in the proof file say.
- Rounds 1123 to 1146, 1149, 1150: reread; nothing to add to pass 10. The status of round 1147 ('first candidate
  pair that survives every filter') was withdrawn by round 1149 after audit run 65 (F152); the data above are
  correct as data and do not revive the candidate.

No GAP, no ERROR.

### NOT done in this pass

Round 1140 at n = 5 (negation savings; the n = 4 case was done by run 64; no SAT solver here and no substitute was
written). Tribes and Monte Carlo computations of rounds 1137, 1138, simulations of rounds 1143, 1146, 1150. The
proof files of items 50 to 57 were not reopened except MILESTONE_B_FILTERS_CLAUDE.md Sections 6, 7. No literature.
The CFI argument of Lemma TS (k-WL equivalence for k up to a constant times the treewidth of B) is still unwritten
in the repository; only dimensions 1 and 2 on three bases are computed.

### Tests

    cd audits/scripts && python3 audit_routeB_r1147_r1148_wl_census_pass2.py
    controls: C6 vs 2 K3: 1-WL equal True (must be True), 2-WL equal False (must be False)
    K4       m = 16: 1-WL equal: True; 2-WL (folklore, pairs) equal: True; 3-WL equal: False (must be False: K4 counts 8 / 0)
    K4       Lemma TW: flip of every edge variable is an isomorphism K(B,c) -> K(B,c+e_u+e_v) (12 maps): True; Lemma DEL: K(B,0) - class(v) = K(B,e_v) - class(v) for all 4 v: True
    K3,3     m = 24: 1-WL equal: True; 2-WL (folklore, pairs) equal: True
    K3,3     Lemma TW: ... (18 maps): True; Lemma DEL: ... for all 6 v: True
    Petersen m = 40: 1-WL equal: True; 2-WL (folklore, pairs) equal: True
    Petersen Lemma TW: ... (30 maps): True; Lemma DEL: ... for all 10 v: True
    K3,3 base, induced 3-vertex census: classes occurring 4 (even) / 4 (odd), union 4; classes with different counts: 0; K3 count 416 / 416
    K3,3 base, induced 4-vertex census: classes occurring 11 (even) / 11 (odd), union 11; classes with different counts: 0; K4 count 336 / 336
    K3,3 base, induced 5-vertex census: classes occurring 29 (even) / 29 (odd), union 29; classes with different counts: 0; K5 count 96 / 96
    K3,3 base, induced 6-vertex census: classes occurring 96 (even) / 95 (odd), union 98; classes with different counts: 26; K6 count 16 / 0

### Verdict of this pass

second AI audit: no gap found (rounds 1123 to 1150). No text changed; no entry in the shared files.

## Pass 2 of rounds 1151 to 1164 (run 350, 2026-12-21; row 26c-5zc)

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md, blob 3a572a106d, lines 2451 to 2506 (rounds 1151 to 1164: end of
queue item 57, item 58), read completely. Log of reports; the proofs are in proofs/MILESTONE_B_FILTERS_CLAUDE.md
(blob 1aaad5fd4f): Sections 10, 13 to 16, 19 to 23 and 'Auditor revision (run 67)' were reread line by line for
this pass (pass 11 of run 190 had reread Sections 11, 12, 17, 18 and tested SAND, BAND, SNC). Angle: the lemmas that
pass 11 did not rederive, including the auditor's own repairs of run 67, and the two data sets of this slice that no
pass had recomputed (small cases of Lemma CNT, table of Lemma WB).

### Findings (all OK; no GAP, no ERROR, no MINOR)

- Round 1151. Lemma PN (coefficient of x_aw x_bw in the triangle count is [ab in H]): OK. Lemma SLS and Corollary
  F154 (test T_(w+1) OR (T_w AND C_w); with equal edge-count laws and f = 1 / f = 0 the bracket is the slice mass):
  OK. 'Equal degree vectors and triangle counts fix the induced 3-census' rederived (paths = sum C(d_v, 2) - 3 T).
- Round 1154. Lemma RL as repaired in run 67 (f = [x contains u] OR [x strictly contains v], v = u - i + k + l;
  G = 0 on slices <= w, f on the band, 1 above; D_w = f on slice w, 1 above, 0 below) rederived for every generator
  type, including j = i in J (v + e_i is a proper superset of v): every generator is at least as large at v as at
  u. OK.
- Rounds 1155 to 1157. Lemma SLB: b (2^t - 1) >= n gives ceil((n + 1)/b) <= 2^t aligned strips, so ASM uses at most
  t NOT gates; OK (R258 used as stated; it belongs to row 26c-5za). Lemma PAD: OK. Lemma CNT in the form of the run
  67 repair (f_1 = up(u), f_2 = [x strictly contains v], theta and F fixed before f): c(u) < c(v) for all u, v;
  Delta_s = [(w+1)_s - (w)_s]/(n)_s = s (w)_(s-1)/(n)_s rederived; integrality gives the gap >= 1. OK.
  Lemma DEG for sandwich simulators and the run 67 counterexample for merely monotone simulators (for f = Th_k the
  extreme extension of a constant slice is constant): OK.
- Round 1160. Theorem MSC in the corrected form (order generated by comparable representatives): the run 67 proof
  was reread as a hostile referee (induction on i over a chain of generating steps; the generated relation is
  antisymmetric because sigma is monotone into a poset); the example 'star K_(1,3) versus the edge 23' was checked
  by enumerating the chain (from (0,1,1,0) the only generating steps lead to (1,1,1,1) and stop). OK. Lemma DSL,
  SL-DEG: OK (the MINOR of run 67 on the size O(m^3 log m) stands: a prefix / suffix count scheme also gives m^3).
- Round 1161. Lemma BR and R266, Consequences (a) to (c): OK (a k-clique of G1 + F lies in one of the two vertex
  classes; with 2^t bands some band contains b + 1 consecutive weights starting below the Turan number as soon as
  2^t <= (T + b)/(b + 1)).
- Round 1162. Lemma WB: OK and now exact (see the test). Lemma IMP (i) to (iii): OK.
- Rounds 1163, 1164. Lemma CW1 exponent C(k-2, 2) + 2 (k - 2) = C(k, 2) - 1; Lemma FI; Lemma UNB (outside density
  alpha^2 + (1 - alpha)^2/(k - 2)); Lemma TR with the run 68 counterexample C5 join K_(k-3) (edge-maximal K_k-free,
  not complete multipartite): OK.

### Tests (new)

    gcc -O2 -o cnt audits/scripts/audit_routeB_r1156_cnt_minfam_pass2.c
    ./cnt n w smax K      exhaustive count of the families F of at most K distinct raise sets (sizes <= smax) with
                          min over (w+1)-sets of c > max over w-sets of c
      ./cnt 5 2 5 5   sizes 1..4: 0;  size 5: 1 family (the five singletons)            note: 5 (bound 5.00)
      ./cnt 6 3 6 6   sizes 1..5: 0;  size 6: 1 family (the six singletons)             note: 6 (bound 5.00)
      ./cnt 6 4 6 4   sizes 1..3: 0;  size 4: 30 families (four 3-sets, e.g. 123, 145, 246, 356)   note: 4 (3.33)
      ./cnt 7 5 2 7   sizes 1..6: 0;  size 7: 956 families (sets of size <= 2)          note: 7 (3.50)
      ./cnt 7 5 7 5   sizes 1..4: 0;  size 5: 13230 families (all set sizes; about 60 s)
    All four 'exhaustive minimal |F|' values of Section 15 are reproduced (first time; run 67 did n = 4 only).
    Hand proof for n = 6, w = 3: the averaging bound gives 5 with equality only for five 2-sets and c(v) - c(u)
    identically 1, hence c constant on 3-sets, impossible for 5 edges on 6 vertices (the pair-triple inclusion matrix
    is injective). New auditor datum: for n = 7, w = 5 with all set sizes the minimum is 5 (bound 3.5, not attained
    at 4).

    python3 audits/scripts/audit_routeB_r1162_wb_exact_pass2.py big     (about 20 s)
      Closed form: Pr[|X| = j] = (Pr[Bin(M+1, p1) >= j+1] - Pr[Bin(M+1, p0) >= j+1]) / ((p1 - p0)(M + 1)), so the
      band test of Lemma WB has discrepancy at most (b + 2)/((p1 - p0)(M + 1)) for EVERY w, with near equality in
      the middle. Exact rationals, M = (r - 1)/2:
      r = 1023: 15.98, 23.98, 39.96, 71.93, 135.87      (the note: the same five values)
      r = 4095: 16.00, 23.99, 39.99, 71.98, 135.97      (the note: the same five values)
      (M = 512 would give 15.95, ..., 135.60, so the host of the author's computation has 511 elements at r = 1023.)

NOT done in this pass: the switch search of round 1151, BB2, the adversarial computation of Lemma RL (run 67 has
its own test), the convexity triples of Theorem MSC, the simulations of rounds 1163, 1164; R258; all literature
(Tardos, de Rezende-Vinyals, Cavalar-Kumar-Rossman, Kardes); the ChatGPT notes (taken as stated).

### Verdict of this pass

second AI audit: no gap found (rounds 1151 to 1164). No text changed; no entry in the shared files.

## Pass 2 of rounds 1165 to 1174 (run 350, 2026-12-21; row 26c-5zd)

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md, blob 3a572a106d, lines 2507 to 2546 (rounds 1165 to 1174: queue
item 59), read completely. The proofs are in proofs/MILESTONE_B_FILTERS_CLAUDE.md (blob 1aaad5fd4f): Sections 24 to
33 and the two revisions 'Auditor revision (run 68)' and 'Auditor revision (run 69)' were reread line by line.
Angle: R267 and R268 are now carried by AUDITOR lemmas (EXT, GR-ind, UE, Theorem CC', the closed form of Lemma KC)
that no later pass had reread; they were treated here as the text under audit and rederived step by step.

### Findings

- Lemma SP, the Beta identity, Lemma GR-dense, Theorem SPR-CW steps (i) to (iii), Lemma ID, Lemma NP (limits 0.5
  and 0.42), Lemma MED, Lemma CD (codegree levels of both witnesses; window p/(2 (k - 1) Delta)), Lemma ALPHA
  (small-small : e >= (alpha/(1 - alpha)) r (q - r)/(q - 1) >= 1 for alpha >= 1/2): rederived. OK.
- Auditor Lemma EXT (run 68): the exposure order is legitimate (the pairs between x_i and V_j, j > i, are not
  among the pairs at u, v, x_1, ..., x_(i-1)); fewer than k^2 binomial events; (1 - 1/k)^(k-1) >= 1/4;
  N_min p / (2 k^2) = s p^k / (8 k^2). OK.
- Auditor Lemma GR-ind (run 68): Step 1 (shift S = S' + v, cut(S' + v) = T - c_v + o_v), Step 2 (at most one v
  with c_v > T/2; its term <= c_v/(1 + o_v)), Step 3 (D_v implies T < 4 d; a graph with N non-isolated vertices
  has a star forest with >= N/2 edges whose leaf edges are cut independently given the centres; three regimes of
  N_i). OK. Tested exhaustively (below).
- Lemma KC, closed form of run 69: C_(q-1) = ((1 + alpha) q - (1 - alpha))/(alpha (q + 1)) rederived by hand; the
  twelve table values follow from it (2.20, 2.00, 1.75, 1.63; 2.64, 2.36, 2.02, 1.86; 2.87, 2.56, 2.17, 1.98). OK.
- Auditor Lemma UE and Theorem CC' (run 69): every constant rederived: (c) w_gs/|H| >= 2 alpha/(1 + alpha) >= alpha
  and w_ss/|H| >= (1 - alpha)/4 for q >= 2; M/(8b) >= K (1 - alpha)(C* + ln 2R)/(256 e) with 700/(256 e) = 1.006;
  K/16 >= e; the union bound runs over the R sizes; the density-shift integral
  int [F(p + (1 - p) theta) - F(p)] dp <= theta (1 - p0)/(1 - theta) (substitution u = p + (1 - p) theta; uses
  0 <= F <= 1 nondecreasing); the hidden hypothesis theta <= p0 holds for large n. OK.
- MINOR (in the auditor's own Remark (1) after Theorem CC'): the remark extends the theorem to every alpha in
  (0, 1) but keeps the typicality term 2 exp(-(1 - p1) w_ss / 8), which uses w_ss <= w_gs; this holds iff
  alpha >= (1 - 1/q)/(3 - 1/q), in particular for alpha >= 1/3, and fails for smaller alpha (alpha = 0.2, q = 10:
  w_ss/w_gs = 1.8). The term must then be exp(-(1 - p1) w_gs/8) + exp(-(1 - p1) w_ss/8). Immaterial (both are
  exp(-Omega(m^2/k))) and outside the range of the theorem as stated. One bracketed annotation written into the
  remark; no statement changed.
- The carry-over point of pass 12 stands: the status lines of rounds 1173, 1174 state R268 and the pattern
  corollary in their original form (O(log L / n), 'only K_k-involving tests'); the corrected forms are Theorem CC'
  and 'not (k-1)-colourable'. Not a new finding.
- No GAP, no ERROR.

### Tests (new)

    python3 audits/scripts/audit_routeB_r1165_r1174_auditor_lemmas_pass2.py gr6     (about 4 minutes; 'gr': n <= 5, 1 s)
      Lemma GR-ind, ALL graphs on n vertices, ALL subsets S', alpha = 3/10, 1/2, 4/5, exact rationals:
      n = 2..6 (2, 8, 64, 1024, 32768 graphs): Step 1 identity violations 0, Step 2 violations 0;
      max E[e/(1 + cut)] at alpha = 1/2: 0.2500, 0.5000, 0.6375, 0.6786, 0.6786 (the run 68 values; run 68 had
      tested Step 2 on 300 random graphs only).
    python3 audits/scripts/audit_routeB_r1165_r1174_auditor_lemmas_pass2.py kc
      table of Lemma KC reproduced (12 values); 1464 cells (q <= 150, alpha from 0.05 to 0.99): closed form, 'maximum
      at r = q - 1' and '< (1 + alpha)/alpha' fail in 0; sup over alpha >= 1/2: 2.9735 (q = 150, alpha = 1/2).
    python3 audits/scripts/audit_routeB_r1165_r1174_auditor_lemmas_pass2.py cc     (7 s)
      step (i) N(Z) - N(X) >= sum over sprinkled j of Delta_j(X): 4500 tests (9 vertices, K3, K4, K5), 0 failures
      (strict in 2513); weights of (c): 19602 cells (q < 200, alpha = 0.01..0.99), 0 failures;
      density-shift inequality: 4000 random monotone F, 0 violations, max ratio 0.922.

NOT done in this pass: Lemma EXT and Lemma UE have no numerical test here (their bounds are void at computable
sizes; reasoning only); the author's Monte Carlo data of rounds 1165 to 1173 (r1165 to r1173 scripts) were not
re-run; the ChatGPT round 24 theorem and the table of Section 27 (taken as stated); Claim GR with exact part sizes
is still unproved (run 68); R267 for medium probes at scale 1/n is still unproved (run 69).

### Verdict of this pass

second AI audit: no gap found (rounds 1165 to 1174); one MINOR in an auditor remark, annotated in
proofs/MILESTONE_B_FILTERS_CLAUDE.md ('Auditor revision (run 350)' at the end of that file). No entry in the shared
files.

## Pass 2 of rounds 1175 to 1194 (run 351, 2026-12-21; row 26c-5ze)

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md lines 2547 to 2626 (rounds 1175 to 1194) and the run 191 revision of
these rounds, at HEAD 0cf7efc (last research commit touching proofs/ or papers/: 10e0184 of 2026-12-10). Proof text
behind the status lines: proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 46 to 49 and 53 and the run 191 revision.
Angle of this pass (different from pass 1 of run 191, which reproduced the computations of rounds 1193, 1194): attack
the one statement that pass 1 left 'supported by data, not proved', the auditor variant DC', and rederive the local
layer on SPW (Lemmas DOM, HD) without the restriction on d_u.

Scope actually read line by line: the 20 status rounds; Sections 46 (Lemma GRAM statement and the SPW paragraph), 47
(Lemma DOM, complete), 48 (Lemma UNI, complete), 49 (Lemma HD, complete), 53 (complete), and the run 191 revision.
NOT reread in this pass: Sections 35 to 45 (rounds 1175 to 1186: R269 to R275, F160 to F165, CT60), 50 to 52 (R280,
R281, round 1193); their passes are those of runs 69 to 72 and 191. No Monte Carlo of the slice was re-run.

Findings.
- Rounds 1175 to 1192, status lines: OK as corrected by runs 69 to 72 and 191 (not rederived here except below).
- Section 47, Lemma DOM (R277): OK. Rederived from the statement. The proof uses only #unused >= q - d_u, so the
  displayed inequality holds for every d_u < q; d_u <= q/2 is needed only for the constant 2 eps/p. The five maxima
  quoted in the computation paragraph equal (eps/p)^(d_u) q/(q - d_u) at the stated parameters (0.5556, 0.5143, 0.5556,
  0.9259 with d_u = 1; 2.3148 with d_u = 3, q = 4): checked by hand.
- Section 49, Lemma HD (R279): OK (reread; not retested beyond the random patterns of part B below).
- Section 53 and round 1194, auditor variant DC' (run 191): ERROR (E351). DC' is false. Smallest counterexample:
  q = 3, 5 extras c, x, y, z, s; edges cx, cy, cz, yz, zs, xs, uc, ux, uy, and v adjacent to all extras; ratio
  t_R(planted)/t_R(host) = 9/8 at eps = p/2 for every w_a; R - v is 3-colourable. Family S_(q,t) with ratio
  q (eps/p)^q (1 + ((q - 1)/(q - 2))^t). Derivation by hand and statement of what is proved instead (Auditor Lemma
  DOM+: t_host >= (p/eps)^(d_u) (E_mu[U]/q) t_planted; violators have d_u >= q and planted measure of rainbow N(u)
  above 1 - q (eps/p)^(d_u)): 'Auditor revision (run 351)' at the end of proofs/MILESTONE_B_FILTERS_CLAUDE.md.
- Consequence for the reading of round 1194 (not an error of a registered statement): 'violating patterns cost
  p^(-Omega(q^2))' is now a conjecture supported by data (DC-E: e(R) >= C(q + 1, 2)); proved is only d_u >= q.
  Conjecture DC of the author was already false (run 191); nothing registered depends on DC or DC'.

Tests (commands from audits/scripts; gcc -O2; Python 3 standard library).
  gcc -O2 -o dcp audit_routeB_r1194_dcprime_pass2.c; ./dcp Q X KAPPA WN WD   (eps/p = 1/KAPPA, w_a/w = WN/WD)
  all labelled rooted patterns, exact 64-bit integers; 'col' = violators with R - v Q-colourable (counterexamples to DC')
    Q X eps/p w_a   violators (connected)   col    min e(R)  C(Q+1,2)  min d_u
    2 4 1/2  0.3      3018 (2468)             0       3         3        2
    3 4 1/2  0.3       570 (540)              0       7         6        3
    4 4 1/2  0.3        10 (10)               0      12        10        4      (run 191: 10 patterns, same)
    2 5 1/2  0.3    173495 (150960)           0       3         3        2
    3 5 1/2  0.3     68980 (65100)          360       7         6        3      best ratio 9/8
    3 5 1/2  0.2     84660 (78660)          480       6         6        3      best ratio 9/8
    3 5 1/3  0.3     61360 (57510)            0       7         6        3
    3 5 1/4  0.3     58150 (54180)            0       7         6        3
    4 5 1/2  0.3      2580 (2530)             0      12        10        4
    5 5 1/2  0.3        15 (15)               0      18        15        5
  (2 s per line with 5 extras.) Counterexample printed: edges 0-2 0-3 0-4 0-5 0-6 1-3 1-4 1-6 2-3 2-5 2-6 3-4 3-6 4-5
  (0 = v, 1 = u), ratio 1239146496/1101463552 = 9/8; it is S_(3,1) with c = 3, x = 4, y = 6, z = 2, s = 5.
  python3 audit_routeB_r1194_dcprime_pass2.py
    (A) S_(q,t), exact rationals, brute force over all labellings: (q, t, eps/p) = (3,1,1/2): 9/8; (3,1,1/2), w_a = 0.2:
        9/8; (3,2,5/12): 625/576; (3,3,1/3): 1; (3,5,1/4): 99/64; (4,1,1/2): 5/8; (4,3,1/2): 35/32; (5,1,1/2): 35/96;
        formula exact in all eight, R - v q-colourable in all eight.
    (B) DOM+ and 'violator implies d_u >= q' on 1126 random rooted patterns (q = 2, 3, 4; up to 5 extras; eps/p in
        {1/2, 1/3, 2/5}): 0 violations, equality in 400 cases, 106 domination violators among them.
Not done: 6 extras (2^27 patterns times 4^6 labellings, about an hour in C; would test DC-E further at q = 3, 4); no
attempt at a proof of DC-E beyond the remark that DOM+ does not give it.

Verdict: second AI audit: no gap found in the author's proved statements of the slice that were reread (Lemmas DOM,
UNI, HD); ERROR in the auditor variant DC' of run 191 (E351), corrected by annotation and replaced by the proved Lemma
DOM+ and the open question DC-E. No status changed.


## Pass 2 of rounds 1195 to 1204 (run 352, 2026-12-21; row 26c-5zf)

Audited: proofs/STATUS_ROUTE_B_CLAUDE.md, rounds 1195 to 1204 (lines 2627 to 2666 at blob 4b848b5b32, HEAD 84f59d7), and
the proofs they summarise: proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 54 to 63 (blob ce440a829c before this run's
notes), with Sections 30 (definition of Inf), 44 (Lemma JH), 47, 48 (Lemmas DOM, UNI) as far as Section 54 uses them.
Angle of this pass: Theorem DNF-SPW (R282), which run 72 only read and run 191 did not rederive, was rederived from
the statements of JH and UNI and tested exactly end to end; the six quoted VTW hosts were recomputed by a third
implementation. NOT done: the Monte Carlo runs r1195, r1197, r1199, r1203; the random search r1204 (only its three
quoted hosts); the exhaustive census of r1202 (already reproduced in run 191); examples E1, E2 of run 73; literature.

Findings.
- Round 1195 / Section 54, Theorem DNF-SPW (R282): OK. Chain rederived: (i) JH (a) for a pair i inside the sparse part
  (p_i = 0): Harris between the increasing events A_t^i and the decreasing event {D = 0}, union bound; (ii) JH (b) for a
  host pair j in the pivotal reading, with kappa_j of run 71: Bonferroni over the creating terms, then Harris on the
  measure conditioned on A_t^j between {no far term not containing j} (independent of A_t^j, probability >= w(L)) and
  the complements of the near terms; (iii) division, w(L) between its inf and sup, giving omega/(kappa - pi) times
  the creation ratio; (iv) the creation ratio is a ratio of sums over (term t, edge ab of T_t), and the injection of
  Lemma UNI (relabel b, or a, to a dense part unused on its neighbours) is edge by edge and exact for iid labels on
  fixed vertices, so the ratio is at most the largest per-edge constant <= C_UNI (rho <= 1).
  MINOR (annotated in Section 44; literal reading false): JH (b) writes the host quantity as
  'Pr[D(X) = 0, D(X + j) = 1 | L]'. With X ~ mu_L including X_j this is (1 - p_j) times the pivotal probability and (b)
  fails: D = x_1 AND x_j gives p (1 - p) < (1 - p^2) p. The term s = t itself contributes Pr[not B_t | A_t^j] = 1 - p_j
  and is neither near nor far in the proof. Under the convention of Section 30 (Inf_j at X_j = 0, pivotal) the
  statement and the run 71 repair are correct; the run 71 script tested the pivotal reading (it conditions on
  x_j = 0), so its '0 violations' is consistent with this. R282 is a statement about pivotal host influences; for
  creation probabilities it needs an extra factor 1/(1 - p1). No registered statement changes (the registry rows of
  R274, R282 say 'influence').
- Round 1196 / Section 55, Lemma LAM (R283): OK. Rederived; the pointwise form (before the integration over p) was
  tested exactly. The run 72 MINOR (1 + o(1), rho <= 1) stands.
- Round 1197 / Section 56, Lemma GRP (R284): OK as annotated in run 72 (reread; not retested).
- Rounds 1198, 1199 / Sections 57, 58, Lemmas REC (R285) and ADD (R286): the run 73 findings (OPEN GAP, ERROR) were
  reread and stand; the Russo counterexample (two sibling pairs: sum of pivotal rates 2(1 - p), derivative of the
  pivotal count 2 - 4p) was rechecked by hand. The status text of rounds 1198, 1199 still states both in the
  original form; the withdrawal is in round 1207, the registry note of run 73 and the run 191 revision.
- Rounds 1200, 1201 / Sections 59, 60 (F166, F167, C1201): negative results and a reformulation; reread, OK (the
  posterior-odds identities are the definitions of disc and of the host creation rate, with the run 73 MINOR).
- Round 1202 / Section 61: twin lemma OK (for h' adjacent to h, N(h) cap N(h') does not contain h', so its size is at
  most deg - 1 < deg = |N(h) cap N(h)|; no Cauchy-Schwarz needed). Quoted hosts recomputed: as quoted.
- Round 1203 / Section 62: computation; the run 191 and run 192 notes stand (not re-simulated).
- Round 1204 / Section 63: the three quoted hosts (n = 31, 33, 35) recomputed: clique numbers 5, 6, 7, saturated,
  margins (1, 0), (1, 3), (3, 12), as quoted.

Tests (Python 3 standard library).
  python3 audits/scripts/audit_routeB_r1195_r282_exact_pass2.py 60      (about 2 minutes)
    JH (b), D = x_1 AND x_j, p = 1/2: PIV = 0.5000, LIT = 0.2500, w kappa cr - Pi = 0.3750
    DNFs: 60 (NV = 5, q = 4, all 3125 labellings, exact)
    JH (a) violations: 0
    JH (b) with kappa_j: host cases 433780; violations PIV reading 0; violations LIT reading 361904
    UNI first inequality <= C_UNI violated: 0
    LAM pointwise (planted creation rate <= C_first * host Russo-weighted creation rate): violations 0, max ratio/bound 0.2313
    R282 with kappa > pi: 44 DNFs; violations PIV 0 (max ratio/bound 0.1050); violations LIT 0 (max 0.3183); LIT with extra 1/(1-p): 0
  (terms: edge, P3, triangle, P4, C4, 2 K_2 on 5 labelled vertices, 1 to 3 terms; w_a in {0.1, 0.2, 0.3, 0.5}, rho in
  {0.1, 0.3, 0.5, 0.75, 1}, p in {0.2, 0.4, 0.6, 0.8}. The bound is far from tight in every case, so this test would
  not see a wrong constant below a factor 3 to 10; it does see the reading of the host quantity in JH (b).)
  python3 audits/scripts/audit_routeB_r1202_r1204_hosts_pass2.py         (1 s)
    C_17({1,2,3,4,5,8}): w = 6, k = 7, saturated, margins 0, 0; C_18({1,2,4,5,6,7,9}): 6, 7, saturated, 0, 1;
    C_13({1,2,3,5}): 4, 5, saturated, 0, -2; C_31({1,2,3,4,6,8,12,14,15}): 5, 6, saturated, 1, 0;
    C_33({2,3,4,6,7,10,11,12,14,16}): 6, 7, saturated, 1, 3; C_35({2,5,6,7,8,9,11,13,15,16,17}): 7, 8, saturated, 3, 12;
    twin lemma true on all six; all six hosts as quoted: True

Verdict: second AI audit: no gap found. One MINOR (wording of the host quantity in Lemma JH (b); annotated, with the
corrected literal form). No status changed; no entry in AUDIT.md, CHANGELOG.md or the registry.

## Pass 2 of rounds 1205 to 1214 (run 352, 2026-12-21; row 26c-5zg)

Audited: proofs/STATUS_ROUTE_B_CLAUDE.md, rounds 1205 to 1214 (lines 2667 to 2706, same blob as the section above), and
proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 64 to 66, 70, 72 (Sections 67 to 69, 71, 73 NOT reread in this pass).
Angle: the CS6 host data were recomputed from the definitions by a new program that uses a maximum-independent-set
search on GP(p, 6) (the passes of runs 74, 191, 192 used a clique search on H_p), and Lemma VLAM (R287) was rederived
from its statement.

Findings.
- Round 1205 / Section 64: OK. p = 61: w = 14, k = 15, saturated, margins 1 and 30; p = 97: w = 19, k = 20, saturated,
  margins 2 and 106: as quoted. The reduction of saturation to ONE non-edge is valid: x -> a x + b with a in C_0 is an
  automorphism group of H_p transitive on ordered non-edges. The run 192 MINOR on the totals 224 / 64 stands (census not
  rerun here).
- Round 1206 / Section 65: the margins of the columns r = 1, 2 at p = 61, 97 reproduced (1, 30; 2, 106; the script
  prints margins, not the individual counts); r = 3, 4 and p = 109, 157 not recomputed.
- Round 1207 / Section 66: p = 73: w = 16, NOT saturated: reproduced (codegree margin -1, rooted-edge margin -45).
- Auditor Lemma CM of run 74 (codeg(0, x) = q - 2 - 2f + 2[e = 0] + (e, e)): proof reread, OK; formula exact for all
  six classes at p = 61, 73, 97.
- Round 1211 / Section 70, Lemma VLAM (R287): OK, rederived. For a term T with pattern P and an edge ab of T, the
  planted creation rate is E_L[1{l(a), l(b) distinct and non-adjacent} 1{T - ab maps to edges}] p^(|T|-1) divided by
  the number of planted-type pairs, i.e. p^(|T|-1) |H|^(-(v-2)) avg over non-neighbours x of hom(P - ab; 0, x) / C(m, 2);
  the host side from Russo is the same with the average over ALL neighbours; the bound is the mediant over (term, edge).
  The three MINOR points of run 74 stand (1 + O(v^2 |H|/m); homomorphisms not injective; denominator over all
  neighbours). C_K3, C_K4 recomputed: 1.0049, 1.0124 (p = 61, the quoted maximum 1.0124 at K_4); 0.9848, 0.9725
  (p = 97, consistent with the quoted maximum 1.0000); at the unselected prime 73: 1.0451, 1.0949.
- Round 1213 / Section 72, Theorem CT63: reread only. The standing verdict of run 75 is unchanged (conditional
  sketch; its conclusion is false for blobs larger than polyloglog by auditor Proposition TT; registry note of run 75).
- Rounds 1208 to 1210, 1212, 1214: not reread in this pass (earlier passes: runs 74, 75, 192).

Tests.
  python3 audits/scripts/audit_routeB_r1205_r1214_cs6_pass2.py 61 73 97      (under a minute)
    p = 61 (g = 2): w = 14, k = 15, w/sqrt(p) = 1.79, saturated True; codegree margin 1 (Lemma CM: 1, formula for all classes True); rooted-edge margin 30; C_K3 = 1.0049, C_K4 = 1.0124
    p = 73 (g = 5): w = 16, k = 17, w/sqrt(p) = 1.87, saturated False; codegree margin -1 (Lemma CM: -1, formula for all classes True); rooted-edge margin -45; C_K3 = 1.0451, C_K4 = 1.0949
    p = 97 (g = 5): w = 19, k = 20, w/sqrt(p) = 1.93, saturated True; codegree margin 2 (Lemma CM: 2, formula for all classes True); rooted-edge margin 106; C_K3 = 0.9848, C_K4 = 0.9725

Verdict: second AI audit: no gap found (pass 2, partial scope as stated). No change to any proof file for this row.

## Pass 2 of rounds 1215 to 1224 (run 353, 2026-12-21): row 26c-5zh

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md lines 2707 to 2747 (rounds 1215 to 1224) at HEAD 9e9fc07, read
completely; of the sections of proofs/MILESTONE_B_FILTERS_CLAUDE.md they summarise, Section 79 (Lemma DEC, R292) with
the run 75 revision that follows it, and Section 83 (Lemma BT, R294), read line by line. Sections 74 to 78, 80 to 82
were NOT reread in this pass (earlier passes: runs 75, 76, 192). Angle: Lemma DEC (a) tested for the first time as
an inequality on arbitrary up-sets, written from the statement; BT rederived by hand.

Findings.
- Round 1220 / Section 79, Lemma DEC (a): OK, conditional on the cited Riordan, Warnke inequality in the form quoted.
  The algebra Lambda^2 <= 2 ell (Lambda + Delta) => Lambda <= ell + sqrt(ell^2 + 2 ell Delta) <= 2 ell + sqrt(2 ell Delta)
  is correct; the dependency relation (common pair) is a valid dependency graph for a product measure given (L, p).
  The paper itself was NOT read (arXiv fetch refused in this run), so the exact constants and the pair convention
  (ordered or unordered) of the published theorem remain unverified by any auditor run. Evidence in place of the
  citation: 0 violations of the quoted form and of (a) on 8560 exact instances; 0 violations also of the classical
  constant exp(-Lambda^2/(Lambda + Delta_ord)); the margins reach -1.3e-5, so the test is not vacuous.
- Lemma DEC (b): OK (creation of D needs D(X) = 0 and creates some group). (c): unchanged, recorded as an open gap.
- Round 1224 / Section 83, Lemma BT: OK, rederived. Blow-up of a K_k-free host is K_k-free (a clique is transversal
  and projects to a clique); each K_k of X + e contains e, its other k - 2 vertices lie in the k - 2 other blobs of a
  k-clique of H + hh' through hh', and all C(k,2) - 1 pairs other than e are host-adjacent pairs, each present with
  probability p. Corollary exponent: (C(k,2) - 1)/(k - 2) = (k + 1)/2. The run 76 note (overstatement) stands.
- Rounds 1215 to 1219, 1221 to 1223: status lines agree with the section headings and with the corrections of runs
  75, 76 quoted in round 1221 (3) and in the closing summary; not rederived in this pass. Simulations not re-run.

Tests.
  python3 audits/scripts/audit_routeB_r1220_dec_upsets_pass2.py 1 4000   (about 40 s)
    instances with delta > 0: 4280
    violations of (RW) form quoted in the note: 0  max of log delta + Lambda^2/(2(Lambda+Delta)) = -0.000050
    violations of Lemma DEC (a): 0  max of Lambda - (2 ell + sqrt(2 ell Delta)) = -0.000100
    violations of the classical-constant form exp(-Lambda^2/(Lambda+Delta)): 0  max = -0.000000
  same with seed 7: 4280 instances, 0 / 0 / 0 violations (max -0.000013, -0.000025, -0.000000).

Verdict: second AI audit: no gap found (pass 2, partial scope as stated). No change to any proof file for this row.

## Pass 2 of rounds 1225 to 1234 (run 353, 2026-12-21): row 26c-5zi

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md lines 2749 to 2790 (rounds 1225 to 1234), read completely; Sections 84
(Lemma SLC, Proposition EC), 89 (Lemma MM, Proposition DM with the run 192 note), 90 (Lemma NOC), 93 (Lemma RDOM) of
proofs/MILESTONE_B_FILTERS_CLAUDE.md read line by line. Sections 85 to 88, 91, 92, 94 NOT reread. Angle: NOC and
RDOM tested exactly from their statements for the first time (run 77 had tested R_3 and the edge-threshold defect).

Findings.
- Section 84, Lemma SLC (R295): OK. Proposition EC: orders of magnitude only, not retested. Run 76 ERROR of scale stands.
- Section 89, Lemma MM (R298): OK ((a) is sum_theta 1[S >= theta] = S; (b) loses eps R per law). Proposition DM: the
  run 192 formula was reread, not recomputed; the open items of run 192 (proof of c_F by expansion, uniformity in
  v(F)) are still open.
- Section 90, Lemma NOC (R299): OK. (a): d/dt = (1 - p) sum_{E(K)} I_e - delta' sum_{off} I_e and (1 - p) a =
  delta' (N - a). (b): uses only the uniform marginals q_2. (c): exact weights
  E_K[c_e c_e'] = (1 - p)^2 q_j - 2 (1 - p) delta' (q_2 - q_j) + delta'^2 (1 - 2 q_2 + q_j), j = 3 or 4; with
  delta' = (1 - p) q_2 (1 + O(q_2)) the disjoint weight is (1 - p)^2 (q_4 - q_2^2)(1 + o(1)) and
  q_4/q_2^2 = 1 - 4/k + O(1/k^2 + 1/n). MINOR (no change to the file beyond the revision note): relative error of
  the cherry weight is O(k/n), not only O(k^2/n).
- Section 93, Lemma RDOM (R300): OK (holds for every delta >= 0, also delta > Delta). MINOR: 'Z adds about r N =
  C(k,2)(1 - p) + delta N pairs': r N is E|Z| = (p + delta - p') N/(1 - p'), about C(k,2) + delta N/(1 - p); the
  quoted number is E|Z - W|. Annotated in Section 93. The run 77 note (joint form of (SPR) false) stands.
- Rounds 1226 to 1228, 1231, 1232, 1234: status lines compared with the section headings only.

Tests.
  python3 audits/scripts/audit_routeB_r1230_noc_exact_pass2.py 1   (2.5 minutes)
    Part 1: instances: 25  with |E m(Y) - E m(X)| > 1e-6: 25
      max |(a) lhs - rhs| = 5.00e-16, max |Gap(0)| = 1.67e-17, max |E_K f'(0)| = 8.33e-17
      max |finite-difference f''(0) - c^T J c| = 3.11e-08 (h = 1e-4)
      max |E_K c^T J c - (A_ch S_ch + A_dj S_dj)| = 2.22e-16
      control (0.8 delta'): E_K f'(0) nonzero in 20 of 20 instances with n = 5
    Part 2 (p = 11/20): n = 10^6, k = 40: A_ch/((1-p)^2 q3) = 0.999959, A_dj/(-(4/k)(1-p)^2 q2^2) = 0.987143;
      n = 1000, k = 20: 0.979655, 0.958251; n = 10^8, k = 53: 0.999999, 0.990384
    Part 3: tests: 240 (with positive advantage: 72); max of lhs - (delta/Delta + defect) = -4.996e-16

Verdict: second AI audit: no gap found (pass 2, partial scope as stated). One MINOR annotation (Section 93) and an
'Auditor revision (run 353)' at the end of proofs/MILESTONE_B_FILTERS_CLAUDE.md.


## Pass 2 of rounds 1235 to 1244 (run 354, 2026-12-21): row 26c-5zj

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md lines 2792 to 2830 (rounds 1235 to 1244) at HEAD 45dc8a8, read
completely; Sections 95 to 104 of proofs/MILESTONE_B_FILTERS_CLAUDE.md with the run 77, 78 and 192 notes read line by
line. Angle: Lemma STAR (R306) tested from the graph model and its part (b) on all monotone functions for the first
time (run 78 had tested the bound on one family through the mixture formula); Section 103 (a), flagged by row 26c-42m
as 'orders by computation', computed exactly for a codegree threshold. Computations r1236, r1238, r1241, r1243 of the
author were NOT re-run (numpy); the max-degree orders of F174 were again not computed.

Findings.
- Round 1235 / Section 95, Lemma SDNF (R301): OK (reread; case split, Harris, union bound; Corollary 1 arithmetic
  tau n^3/(2^w kappa^3 N) = 2 tau n/(2^w kappa^3) (1 + O(1/n))). Run 77 MINOR stands.
- Rounds 1236, 1237, 1239 / Sections 96, 97, 99 (SMON, VB, SXC): OK, reread; scale check
  int_0^a n C(s n, 2) J ds = kappa^3 J / 6 confirmed. Not retested (exhaustive tests of run 78 on 5 vertices stand).
- Round 1240 / Section 100 (F174, RCH): OK by reading; orders of the max-degree example still by hand only.
- Round 1242 / Section 102, Lemma STAR (R306): (a), (b), first clause of (c): OK.
  (a) from the model: law of the star of v in W + E(K) equals (1 - a) mu_p' + a mu_q1 exactly (Part 1, rationals).
  (b) rederived: h = D_i g is a 0/1 function of the other M - 1 bits, |D_j h| <= h(x^(j=1)) + h(x^(j=0)),
  E[h(x^(j=1))] = E[h ; x_j = 1]/q <= E h / q and likewise with 1 - q; sum over the M - 1 indices j != i. So the
  proof gives the constant M - 1 (the statement has M); M - 1 is sharp (AND of all bits: ratio 1 - q). Part 2
  confirms it on all monotone functions with M <= 5. Arithmetic of (c): (1/2) N a^3 M = kappa^3 / 4 (1 + O(1/n)).
  The run 78 ERROR on the 'i.e.' clause of (c) stands and is correctly carried into Section 103 by the author.
- Round 1243 / Section 103 (a): OK as a heuristic, now with one exact data point. The function
  g = [codeg(1,2) >= th] depends on two stars; under binomial planting the n - 2 summands are independent given the
  status of the two vertices, and the planted law of the codegree is the exact mixture
  (1-a)^2 Bin(r0) + 2a(1-a) Bin(r1) + a^2 Bin(r2), r0 = p'^2, r1 = (1-a) p'^2 + a p', r2 = (1-a) p'^2 + a, against
  Bin(n - 2, p^2). The mean is NOT matched at first order: mean(r) - p^2 = a^3 (1 - p')^2 (1 - a) (the cherry excess
  of Proposition DM), which contributes N * defect / (Delta I) = kappa^3 (1-p)^2 / (4 p n Delta), negligible; the
  second-order (variance) term gives ratio about kappa^3 (1-p)^2 z / (4 Delta sqrt(n (1 - p^2))) (1 - 1/allowance),
  the single-vertex rate of Section 101 times sqrt(p/(1+p)) = 0.596. Part 3: exact worst ratios 199.5, 449.5, 465.9,
  359.0, 232.2 at n = 10^2 to 10^6 (single vertex: 266.9, 674.8, 760.4, 592.2, 382.9), prediction 190.9 to 227.4.
  So the sentence 'thresholds of max codegree fall under the same second-order rate' is confirmed for one pair's
  codegree; this is also a first exact two-star case of the question in self-critique (2) of round 1244. The max
  over pairs and T_v were not computed.
- Round 1243 / Proposition D2S (R307): OK, conditional (arithmetic (1/2) N a^3 sqrt(M) = kappa^3 / (4 sqrt n)). Remark
  (answers the open note of row 26c-42m for the form C1243'): with L = 1 + log^+(1/phi'), x sqrt(L(x)) <= max(1, x)
  for all x > 0, so under C1243' the RCH condition N * defect <= tau (1 + Delta phi') would follow already from
  sqrt(n) >= C kappa^3 / (4 q (1-q) tau Delta), without the factor sqrt(log n) (still subject to the sup-versus-point
  restriction of run 78). This is moot for the record, since C1243' is refuted in Section 105 (F176); with C1243''
  (log(M / phi'^2)) the factor sqrt(log n) is genuinely there.
- Round 1244 / Section 104: OK; control: maxima 0.4088, 0.5319, 0.5866, 0.6142 of the corrected ratio reproduced for
  M = 2 to 5 by a third independent enumeration (Part 2). M = 6 not redone (run 192 stands).

Tests.
  python3 audits/scripts/audit_routeB_r1242_star_codeg_pass2.py      (5 s)
    Part 1: 504 (function, parameter) cases; max |planted - mixture| = 0; max of |defect| - Jensen bound (grid sup) = 0.000e+00
    Part 2: M = 2: 6 monotone functions, 5 level vectors; violations of (b) with M - 1: 0; max ratio 0.9950 (AND, q = 1/200); C1243' ratio max 0.4088
    Part 2: M = 3: 20, 10; violations 0; 0.9950; 0.5319      M = 4: 168, 26; violations 0; 0.9950; 0.5866
    Part 2: M = 5: 7581 monotone functions, 96 level vectors; violations 0; max ratio 0.9950 (AND); 0.6142 at q = 0.38
    Part 3: n=100 kappa=21: worst th=38 (z=1.837) N*defect=244.8 allowance=1.227 ratio=199.5; prediction 190.9
    Part 3: n=1000 kappa=30: th=326 (z=1.661) 817.7, 1.819, ratio 449.5; prediction 387.1
    Part 3: n=10000 kappa=39: th=3109 (z=1.842) 1305, 2.802, ratio 465.9; prediction 426
    Part 3: n=100000 kappa=48: th=30558 (z=2.125) 1507, 4.199, ratio 359; prediction 343.1
    Part 3: n=1000000 kappa=57: th=303623 (z=2.446) 1351, 5.819, ratio 232.2; prediction 227.4
  (Part 1: the Jensen bound is attained with equality by functions with quadratic phi.)

Verdict: second AI audit: no gap found (pass 2, partial scope as stated). No change to any proof file for this row.

## Pass 2 of rounds 1245 to 1254 (run 354, 2026-12-21): row 26c-5zk

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md lines 2832 to 2871 (rounds 1245 to 1254) at HEAD 45dc8a8, read
completely; Sections 105 to 108 of proofs/MILESTONE_B_FILTERS_CLAUDE.md with the run 79 and 193 notes read line by
line; Sections 109 to 111 and the run 80 revision read once (statements, proofs of MV3 and RV followed, moments
rechecked by hand); Sections 112 to 114 NOT reread. Angle: the open dependency named by every earlier pass (rows
26c-42m, 26c-42n, 26c-42o, 26c-5zk: 'LV1 against the literature') attacked directly: instead of looking for the
citation (fetches are refused), the auditor proves LV1.

Findings.
- Round 1247 / Section 107, hypothesis LV1: COMPLETED. Auditor Lemma LV1*: for Boolean h with mean mu in (0,1) under
  mu_q, W_1(h) <= mu^2 log(1/mu) / (2 q (1-q)). Proof (entropy inequality E[f Y] <= log E e^Y + E[f log f] with
  f = h/mu, Y = t * (level-1 part of h); Hoeffding's lemma for the two-valued characters; optimise t) is written in
  full in the 'Auditor revision (run 354)' at the end of the proof file. So LV1(q) holds with K_q = 1/(2q(1-q)),
  C_0 = 1, which is the least possible C_0 (run 79: slices at q = 1/2 tend to 1). Checked against the dictator lower
  bound quoted in Section 107 ((1-q)/(q log(e/q)) <= 1/(2q(1-q)) for all q) and exhaustively (Part 1).
- Theorem PL1 (R309): OK, steps (i) to (v) rederived with the explicit constant: |sum_(j != i) hhat_i(j)| <=
  sqrt((M-1) W_1(h_i)) <= sqrt(M/(2 sigma^2)) F(Inf_i), F(x) = x sqrt(1 - log x) concave on (0,1], sum_i F(Inf_i) <=
  M F(phi'/M); result |phi''| q(1-q) <= sqrt(M/2) phi' sqrt(log(eM/phi')), now without hypothesis. The constant
  1/sqrt(2) is optimal for this form (thresholds in the large-deviation range: |x - q|/sqrt(KL(x||q)) -> 1/sqrt(2)
  as x -> q = 1/2; computed 0.6989).
- Round 1248 / Section 108, Lemma WR and Theorem SST (R310): OK (reread; d sqrt(u)/dq bound, 2 eta sqrt(u) <= u/2 +
  2 eta^2); now without hypothesis, C = 1/sqrt(2). Run 79 MINOR on SST (ii) stands.
- Round 1245 / Section 105, round 1246 / Section 106 (F176, C1243'', FD2 (R308), F177): OK by reading; FD2 rederived
  (d/dq mu_q(h) = sum_j E[h (x_j - q)]/(q(1-q)) = (1/sigma) sum_j hhat(j)). Run 79 and 193 notes stand. Remark: with
  PL1 unconditional, C1243'' is proved for phi' <= 1 with C = 1/sqrt(2) and is open only in the window phi' > 1,
  where it is not needed (Section 108).
- Rounds 1249, 1250 / Sections 109, 110 (EXP, MV3 (R311), RV (R312)): OK by reading. Moments rechecked by hand:
  E(x1x2 - a^2)(x1x3 - a^2) = a^3 - a^4; triangle a^3 - 3a^5 + 2a^6; |m(S)| <= (2(1-p'))^|S| a^v. MV3 (a) uses only
  PL1, hence is now unconditional; MV3 (b) needs LV2 and RV needs LVk: still conditional, NOT proved here (the
  entropy argument does not extend verbatim: the level-2 part is not a sum of independent variables).
- Rounds 1251 to 1254 / Sections 111 to 114 (F178, MONL, F179, C1252, CID, PLK, F180): status lines compared with
  the section headings and the run 80 verdicts only. Not rederived in this pass.

Tests.
  python3 -u audits/scripts/audit_routeB_r1247_lv1_proof_pass2.py     (a few minutes)
    Part 1: m = 2: 266 (function, density) cases; max W_1 / (mu^2 log(1/mu) / (2 q (1-q))) = 0.813972 (AND of 2 bits, q = 0.30)
    Part 1: m = 3: 4826 cases; max 0.813972      Part 1: m = 4: 1245146 cases; max 0.813972 (same function)
    Part 2: threshold  max ratio 0.965713 at (m, q, th) = (3000, 0.5, 1952)
    Part 2: slice      max ratio 0.957720 at (3000, 0.5, 973)
    Part 2: subcube    max ratio 0.813972 at (5, 0.3, 2); co-subcube 0.813972 at (5, 0.7, 1)
    Part 2: Gibbs step: max of lhs - rhs = 0.000e+00 (<= 0); Hoeffding step: max of log mgf - s^2/(8 q (1-q)) = -5.559e-10 (<= 0)
    Part 3: M = 2..5: max |phi''| q(1-q) / (sqrt(M) phi' sqrt(log(eM/phi'))) = 0.3531, 0.4499, 0.4971, 0.5253 (bound 0.7071;
            the run 193 values); step (iii) per pivot, M <= 4: max ratio 0.9022
    Part 3: thresholds up to M = 10^5: max ratio 0.6989 at (10000, 0.54, 4200); AND of M bits: 0.6381 (bound 0.7071)
  An assertion failure during development (ratio 0.98 at the constant function 1) was a rounding artefact
  (phi' = 0 up to 1e-17); constants are excluded by the cut phi' > 1e-9.

Changes to proof files: one bracketed annotation in Section 107 and an 'Auditor revision (run 354)' section at the end
of proofs/MILESTONE_B_FILTERS_CLAUDE.md (Lemma LV1* with proof, consequences, tests); one bracketed note in round 1247
of proofs/STATUS_ROUTE_B_CLAUDE.md. No original text deleted. Entries appended to AUDIT.md, CHANGELOG.md and a note to
THEOREM_REGISTRY.md (rows R309, R310 not edited).

Verdict: second AI audit: no gap found (pass 2, partial scope as stated); cited hypothesis LV1 replaced by an auditor
proof, so R309 and R310 no longer rest on an unread citation; R311 (b), R312 remain conditional on LV2, LVk. Not
PROVEN. The proof of Lemma LV1* (ten lines) should be read by a human.

## Pass 2 of rounds 1255 to 1264 (run 355, 2026-12-22): row 26c-5zl

Audited text: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1255 to 1264 at HEAD 1014ad2, read completely; Sections 115 to
124 of proofs/MILESTONE_B_FILTERS_CLAUDE.md with the notes of runs 81, 82, 193, read line by line. Angle: every lemma
rederived by hand without the earlier audit text, then an end-to-end exact test in which repairs are computed from the
definition f_W(U) = g(W + E(U)) (earlier passes tested the lemmas inside their own structural descriptions).

Findings.
- DNFH (R316): OK. Missing set spanning exactly V' forces T - E(V') into W; >= (m - v)/2 such pairs; Stirling bound
  rederived; B'_v <= C_p^v needs C_p >= 1, true (C_p >= e). End to end: Pr[H_v] <= missing-set sum <= binomial bound.
- CNFH (R317): OK. (a) holds with w^v (leaves of depth <= v of a tree with branching <= w; the factor 2 is not
  needed: MINOR, harmless). (b), (c) OK; tested at every width cut.
- ADH (R318), F181, ANC (R319), SQR (R320), ANCs (R322): OK (rederived; x(1-y)^x <= 1/(e y); E 4^|K| = (1+3a)^n).
- ULR (R321) as repaired by Lemma ULR' (run 81): pointwise bound rederived by a third route: truncated sum
  = sum_(|T| < v) f(T) (-1)^(v-1-|T|) C(k-|T|-1, v-1-|T|), and C(k,j) C(k-j-1, v-1-j) <= C(k,v) C(v,j), so
  |tail| <= 1 + (2^v - 1) C(k,v) <= 2^v C(k,v) for k >= v (tail empty for k < v); E C(|K|,v)^2 <= max(1,kappa)^(2v) 2^v / v!.
- KFD (R323), LOC (R324) with the run 82 notes (event of Section 123 versus 121; threshold n^(-4 - o(1))): OK.
- CT68 (R325): assembly only (depends on R311, R312 under (H1), not re-audited here).
- Status rounds: round 1262 said anchored growth 'meets the C1261 rate'; true for s <= 2 only (run 81, Section 122).
  MINOR: bracketed carry-over note added in round 1262. Rounds 1261, 1264 already carry (*').

Tests. python3 -u audits/scripts/audit_routeB_r1255_1264_pass2.py   (about 1 minute)
```
A. structural repairs (Sections 116, 117) = definition g(W + E(U)): 54084 failing W, 0 mismatches
B. SQR chain H_v <= B_v <= S_v <= (1+3a)^(n/2) Pr[B_v]^(1/2): 600 cases, 0 violations, max S_v / rhs = 0.0773
C. DNFH end to end: 200 cases, 0 violations; max Pr[H_v] / missing-set sum = 1.0000, max missing-set sum / binomial bound = 0.7009
   per-set form on 300 random terms: 0 violations
D. CNFH (b) with every width cut 1..7 (no factor 2): 1400 cases, 0 violations, max ratio 0.3101
E. LOC: 200 cases, 0 violations, max Pr[B'_v] / Pr[Bin >= v] = 0.7500; minimal repairs always inside V_g
```
Not done: r1255, r1256, r1258 not rerun (reproduced in runs 81, 193); conjectures C1257 to C1263 are not statements
to audit; R311, R312 (inputs of CT68) belong to row 26c-5zk.

Verdict: second AI audit: no gap found (pass 2). Not PROVEN.

## Pass 2 of rounds 1265 to 1274 (run 355, 2026-12-22): row 26c-5zm

Audited text: rounds 1265 to 1274 at HEAD 1014ad2, read completely; Sections 125 to 130 and 134 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md with the run 82 notes, read line by line. Sections 131 to 133 (HVY, MH, CLU)
and the run 83 revision (Lemma ENC) NOT reread in this pass.

Findings.
- KFD' (R326): OK (identity Pr[S_T in W', D_omega = 0] = p'^|S_T| Pr[D_omega^(S_T) = 0]; union bound over minimal
  families). C1265 false as stated (run 82) is carried in round 1265.
- LIN (R327): OK (edge-disjoint terms: D_omega's terms and the active candidates are disjoint sets of terms, exact
  product; non-touching terms belong to D_omega for every omega; e_r <= m^r / r!).
- LINB (R328), PDB (R329): (ii) of LINB and steps (1), (2) of PDB rederived (private vertices, greedy extraction
  >= |T| / (1 + C_s d), far terms avoid E(K) and S_T', ordered Delta <= C_s d mu_far, mu_far >= mu - d C(|Z|,2)): OK.
  The first bounds (component counting) were not rederived independently of run 82. The deductions of (H2) are the
  repaired ones (split at n^(1/8)).
- KER1 (R330): OK, rederived (on {e absent}: a minimal repair avoiding an endpoint of e is a minimal repair of D_L;
  one containing both is ends(e) + a minimal repair of D^e, or ends(e) alone if D^e(W) = 1). First numerical test
  of this lemma; the threshold floor(v_0/2) - 2 can be ceil((v_0 - 2)/2) (remark of run 82 confirmed).
- F183, C1269, C1270 (Sections 129, 130): plans; arithmetic read, nothing to verify.
- TRUNC (R334): OK, rederived. Off LONG, D and D_short agree on W + E(U) for every U inside K. The three-way split
  covers all (|U|, m); the exponent is in fact C ln(1/p') / 2 - 2c - o(1) (the note states / 4: weaker, true).
- Status rounds 1265 to 1274: consistent with the sections; rounds 1265 and 1274 carry the run 82, 83 notes.

Tests. python3 -u audits/scripts/audit_routeB_r1265_1274_pass2.py   (about 2 minutes)
```
A. KER1: structure checked on 143232 (W, K) with e absent, 0 violations; event inclusion on 1941 cases with B'_v(D) (v = 6: 1666, v = 7: 275), 0 violations; sharper threshold ceil((v-2)/2): 0 violations
B. TRUNC: minimal repairs inside K coincide off LONG on 103702 (W, K) (LONG on 10858); containment on 93835 (W, K, v), 0 violations
C. KFD' event form: 10138 (D, W, K, v) cases, a minimal family with at most v members exists, S_T inside W', D_omega(W') = 0; largest family 3
```
Verdict: second AI audit: no gap found beyond the findings of runs 82, 83 (pass 2, partial scope as stated). Not PROVEN.

## Pass 2 of rounds 1275 to 1284 (run 356, 2026-12-22): row 26c-5zn

Audited text: rounds 1275 to 1284 of proofs/STATUS_ROUTE_B_CLAUDE.md at HEAD 3f5fb6f, read completely; Sections 135 to
140 of proofs/MILESTONE_B_FILTERS_CLAUDE.md with the run 83, 84 notes, read line by line (Sections 137, 138 for the
first time since run 83). Sections 141 to 144 (F187, FM, CT68', RMI, F188, the Section 144 computation) NOT reread in
this pass. Angle: the two sections skipped by run 194, hostile recount of every exponent.

Findings.
- Section 135 (PDB', R335), 136 (PDB'', R336): statements and the run 83 notes reread; nothing new. Step (2) of 135
  remains a sketch (consistency only), as recorded; for support n^(o(1)) both follow from auditor Corollary ENC'.
- Sections 136, 137, 138, 140, round 1280: ERROR E356 (unregistered remarks). 'Heavy pairs number at most
  L q / d = N^c n^(-1/2 + eps + o(1))' is used as an attainable count, but M <= N = C(n,2). For c > 5/4 - eps/2:
  (a) F185's orders (M^2 a^4 = n^(4c - 5 + 2 eps) kappa^4, M Delta_H a^3) overstate; exact maxima with all pairs heavy
  are 3 C(n,4) a^4 < kappa^4 / 8 and 3 C(n,3) a^3 < kappa^3 / 2 (still >= 1 for kappa >= 2: F185's conclusion stands,
  and Pr[configuration inside K] >= Pr[|K| >= 3] -> 1, which closes the MINOR of run 83);
  (b) 'prefactor M a^2 = n^(2c - 5/2 + o(1))' (138) and 'one level closes only for c < 5/4 - eps/2, the union bound
  over h is the loss' (140, round 1280) are false: N a^2 < kappa^2 / 2 for every c. Whether C1278 closes is open and
  not decided by c; superseded by ENC' for DNFs. Run 83 ('arithmetic rederived') missed this.
- Section 137 calibration: OK. C1277: false, as the author says.
- Section 138, F186: OK. Rederived (every repair on {h absent} contains ends(h); a minimal repair is ends(h) + U' with
  U' a minimal repair of D'_h) and confirmed exactly.
- Section 139 (SLS, R337): Step 1 (three cases), Step 2, monotonicity remark rederived by hand: OK. No new test
  (tested in runs 84, 194).
- Section 140 (ENC-m, R338): statement and proof reread against the run 84 note: OK apart from E356 in the first
  paragraph.

Test: python3 audits/scripts/audit_routeB_r1277_1278_pass2.py
  A. brute force n = 8, a = 1/2: 3 C(n,4) a^4, 3 C(n,3) a^3, N a^2 confirmed exactly
     n = 1000, kappa = 6.91: true maxima 23.83, 282.91, 164.31; the note's M a^2 = 7.51e+05, M^2 a^4 = 5.64e+11
     (c = 2, eps = 0.1; M/N = 3.15e+04); similar at n = 1e2, 1e4, 1e6
  B. n = 7, p' = 1/2, a = 1/3, v = 4: Pr[B'_v(D)] = 71/34992; Pr[active terms through h, union >= v] = 131/4374;
     ratio 14.8 (v = 5: 7/11664, 17/1458, ratio 19.4); structure (i), (ii) on every W; closed forms equal
  ALL OK

Verdict: second AI audit: no gap found in R335 to R338 beyond the findings of runs 83, 84 (pass 2, partial scope as
stated); ERROR E356 in unregistered heuristic remarks, annotated. Not PROVEN.

## Pass 2 of rounds 1285 to 1294 (run 356, 2026-12-22): row 26c-5zo

Audited text: rounds 1285 to 1294 of proofs/STATUS_ROUTE_B_CLAUDE.md at HEAD b7b7cd3 (headers and topic checks);
Sections 145 to 154 of proofs/MILESTONE_B_FILTERS_CLAUDE.md with the run 85, 86 bracketed notes, read line by line
(Sections 147 to 151 for the first time since run 85). NOT reread: the 'Auditor revision' sections of runs 85, 86
(including auditor Lemma ACT'); the author's Monte Carlo scripts were NOT rerun. Angle asked by the checklist: R344,
R345, R346, R348 by a method other than exact polynomials in eps.

Method. For an integer lambda = 1 + P all weighted sums of Moebius transforms are integers, and 'the coefficient on S
is O(|lambda - 1|^e)' becomes, through the proofs (products of factors lambda^(c) - 1 = P (1 + ... + lambda^(c-1))),
'the coefficient on S is divisible by P^e'. The coefficients are computed from the definitions f_r(U) = [Phi(U) >= r]
by brute-force Moebius inversion on the 128 subsets of a 7-set, with no use of the generating function.

Findings by lemma.
- CSV (R342): (a) rederived (product of Moebius transforms on disjoint coordinates), (b), (c): OK; (a) by brute force.
- GEO (R343): (a) OK; (b) rederived (inclusion-exclusion over S, |T| <= |S| + sum |V_x|): OK, divisibility by
  P^(|T| - 2k) confirmed with overlapping Abar_x and critical vertices inside other Abar_y; (c) confirmed.
- GEO-Phi (R344): proof rederived (lambda^Phi = prod (1 + (lambda^(c_T) - 1)[T in U]); a family with union S has at
  least ceil(|S|/t) members): OK; identity and divisibility confirmed, exponent attained. Triangle paragraph: the
  description of Phi is correct (monomial V(M), size <= 3); the smoothness claim is as annotated in run 85.
- COMP (R345): OK for arbitrary h; R_i >= max Phi_i already suffices (MINOR, harmless). Divisibility by
  P^(ceil(|S|/t) - k) confirmed, exact vanishing at lambda = 1 for |S| > k t, exponent attained.
- Section 149: reading of the candidates OK; the last-crossing description on {Z(W) = s - 1} is exact
  (f(U) = OR over x in U with deg x < d of [deg x + c_x(U) >= d]). Monte Carlo not rerun.
- LAT (R346): (a) is the roots-of-unity filter of GEO (a) (a polynomial identity, valid at complex lambda): OK,
  confirmed exactly for q = 2 and q = 4; (b) OK. The run 85 MINOR (a coset sum can vanish) confirmed.
- Section 151: the identity [2(E + e) + X >= 2t + 1] = [E + e >= t + 1] OR ([E + e >= t] AND X) is correct; R345 is
  not applicable as stated (run 85 note stands).
- ACT (R347): (a), (b) OK; (c) last display: OPEN GAP for general vertex-local gates, as recorded in run 86.
- ONE (R348): with the corrected generating function of run 86: OK; divisibility by P^(ceil(|S|/t) - 1) independent
  of k confirmed for k <= 6 and arbitrary h; when the window cuts the levels the divisibility fails (control), which
  is the window artifact discussed in Section 154.
- DIFF (R349): Newton forward formula plus derivatives of GEO (a): OK; confirmed from brute-force tails.

Test: python3 audits/scripts/audit_routeB_r1287_1290_padic_pass2.py   (seed 356, 0.5 s)
  1. GEO-Phi: 60 random Phi (t <= 3, c_T <= 3) x 7 integer lambda: identity exact, 45720 divisibility checks, 0 failures; valuation exactly e (e >= 1) in 3642 cases
  2. COMP: 40 instances (k = 2, 3 thresholds, arbitrary h, full ranges [1, max Phi + 1]) x 4 lambda: 15240 divisibility checks, 0 failures; exactly 0 at lambda = 1 for |S| > k t; valuation exactly e (e >= 1) in 762 cases
  3. GEO (b): 60 instances (k <= 3 critical vertices, overlapping Abar_x, critical vertices allowed in Abar_y) x 4 lambda: 22860 divisibility checks, 0 failures; exactly 0 at lambda = 1 for |T| > 2k; valuation exactly e (e >= 1) in 395 cases
  4. LAT (a): CSV (a) by brute force on 7 vertices; filter formula exact for q = 2 (182 cosets) and q = 4 (364 cosets, Gaussian integers), float for q = 3, 5 (728 cosets), m <= 14;
     largest coset sum / max|A| for q = 3, 5: min 0.425 max 1.091; run 85 example (m = 6, s = 6, q = 3, r_0 = 2) coset sum 0 confirmed
  5. ONE: 60 instances (k <= 6 gates on one statistic, arbitrary h, window with margin) x 3 lambda: 22860 divisibility checks, 0 failures, no loss in k; valuation exactly e (e >= 1) in 1092 cases; control (window cutting the levels): divisibility broken in 132 of 180 runs
  6. DIFF: 996 cases (arbitrary integer weights, tails by brute-force Moebius inversion on 7 vertices): exact
  ALL OK

Verdict: second AI audit: no gap found beyond the findings of runs 85, 86 (pass 2, scope as stated); R347 (c) for
general vertex-local gates remains second AI audit: OPEN GAP. Not PROVEN. What these lemmas do NOT give is the
smoothness of real threshold laws (C1287, C1290): that part is conjecture and needs a human expert in local limit theorems.


## Audit pass (run 357, 2026-12-22): rounds 1295 to 1304, pass 2 (row 26c-5zp)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md f2f59d87d2, proofs/MILESTONE_B_FILTERS_CLAUDE.md 7768858e7b (HEAD b1578a4).
Scope: rounds 1295 to 1304 of the status file and Sections 155 to 164 of MILESTONE_B_FILTERS_CLAUDE.md reread line by
line, with the run 86 revision (items 2 to 4) and the run 87 revision. Angle of this pass: the two items the row left
open (BIN-DIFF at M >= 40000; EDGE end to end) and a test of EDGE from the definition of the tail instead of from the
formula. NOT done: author Monte Carlo scripts (r1295 to r1299) not rerun; RMI (R340), used by REM, belongs to another
row and was not reread; DEG-EDGE (b), (c) not retested (run 87, run 195 tests stand); (c) at kappa = log n not done;
no literature opened.

Findings by lemma.
- Section 155 (definition, C1291): nothing to prove; run 86 MINOR stands. OK.
- SPLIT (R350), LOCPAT (R351): the three cases rederived (F_loc(empty) = 1, F_loc identically 0, non-constant); the
  bound on R uses only the truncated Moebius bound. OK.
- REM (R352): reduction to RMI correct (K independent of W; a non-constant monotone L_i has a minimal repair inside K
  of fewer than j_0 vertices); constant depends on j_0 as noted in run 86. OK, conditional on RMI (R340).
- DISJ (R353): a pair of supp L_i is pivotal for the OR iff it is pivotal for L_i and all other L_j vanish; the two
  events are independent by disjointness. OK. F190: correct.
- DIFF-Phi (R354): Newton's formula on r = 1..R, sum_{r <= Phi} C(r - 1, j) = C(Phi, j + 1) needs Phi <= R (hypothesis
  R > max Phi); a product of j + 1 monomials of size <= t is a monomial of size <= t (j + 1). OK.
- EDGE (R355) and DEG-EDGE (R357) (a): OK. For |z| between polylog and sigma / 4 the factor (1 + |z|)^(C v_0) is not
  polylog, but there the trivial bound (Pr[f non-constant] <= exp(-c z^2)) against the allowance tau / (2N) suffices,
  as run 87 item 4 (c) says; for theta far below the mean f is constant 1 and the tail is 0. No gap.
- DEG-EDGE (b): C(Phi, j + 1) for the star statistic is the number of (j + 1)-sets of absent K-neighbours with x in
  U, monomials on j + 2 vertices, hence the range j >= v_0 - 2 and the factor C(m, j + 1). OK.
- BIN-DIFF (R356), with the four corrections of run 87: reread (window inside (0, M): y + 1, M - y + 1 >= c sigma^2
  for |z| <= sigma / 4, j <= sigma^2 / 4; Cauchy bound by majorants). OK. MINOR (refines the run 195 note): at j = 1
  the effective constant is exactly sigma / (2 + sigma / 4) times 1 / (4 + q') for z = sigma / 4 and 1 / (4 + p') for
  z = -sigma / 4 (ratio of consecutive binomial probabilities), so its supremum over M is 4 / (4 + min(p', 1 - p'))
  (8/9 at p' = 1/2, 12/13 at p' = 1/3), always below 1.

Tests: audits/scripts/audit_routeB_r1295_1304_pass2.py
  python3 audit_routeB_r1295_1304_pass2.py bindiff 40000 1 2 0 100 300 1000 2500 -2500 -1000   (about 40 s)
    exact integers, EVERY j <= sigma^2 / 4 = 2500: max effective constant 0.5811 (z = 0, j = 1151), 0.5655 (z = 1),
    0.5921 (z = 3, j = 1), 0.7940 (z = 10, j = 1), 0.8232 (z = 25 = sigma / 4, j = 1), 0.8229 (z = -25), 0.7933 (z = -10).
  python3 audit_routeB_r1295_1304_pass2.py bindiff 45000 1 3 0 300 2500 -2500   (p' = 1/3, sigma = 100)
    0.5786 (z = 0, j = 960), 0.5895 (z = 3), 0.7938 (z = 25), 0.8545 (z = -25, j = 1; formula 100/27 x 3/13 = 0.8547).
    Only these offsets were run, not all z. For large |z| the maximum is at j = 1; no growth with M (0.64 at M = 1600,
    0.82 at M = 40000, limit 8/9).
  python3 audit_routeB_r1295_1304_pass2.py edge   (about 60 s)
    For K of size 4, 5 (all graphs on K) and 6 (886 of 32768 graphs), M = 200, 800, 3200, z = 0, 1, 3, v_0 = 3 to 6:
    E_B[Tail_{v_0}(f)] computed from the definition (Moebius inversion of f(U) = [B + c + absent(U) >= theta] over
    subsets of K, exact integers over 2^M) equals the formula of R354 for every graph: 0 mismatches in 63 parameter
    rows. The average over H ~ G(k, 1/2) divided by Pr[B = theta] sigma^-(ceil(v_0/2) - 1) is bounded and decreasing
    in M (k = 5, v_0 = 5: -3.73, -3.75 at z = 0, M = 200, 800; z = 3, v_0 = 3: 778, 147, 70 at M = 200, 800, 3200: the
    polynomial factor in z of the statement, not a growth in sigma).

Verdict: second AI audit: no gap found (pass 2, scope as stated). R356 as repaired in run 87. Not PROVEN.

## Audit pass (run 357, 2026-12-22): rounds 1305 to 1309, pass 2 (row 26c-5zq)

Audited blobs: as above. Scope: rounds 1305 to 1309 of the status file, Sections 165 to 169 of
MILESTONE_B_FILTERS_CLAUDE.md and the run 88 revision (corrected window form, Lemmas DEC1', DEC1'', remarks) reread
line by line. Angle of this pass: the two items the row left open (DEC1' / DEC1'' by an independent route; PAR with a
perturbation L). NOT done: r1306, r1308 Monte Carlo not rerun; the corrected Fourier window form not retested (run 88
test stands); MacWilliams' count not rechecked (run 88: all alternating matrices for m <= 6); literature (Gilmer and
Kopparty, Sah and Sawhney, Berkowitz) not opened; C1295, C1296, C1297 (a) are conjectures.

Findings by lemma.
- F191: reasoning correct (conditional law is T_0 plus subset sums of the Y_e). OK.
- CHF (R358): inversion formula on [-pi, pi], |e^(-i theta) - 1| <= min(|theta|, 2); constant Gamma((j + 1)/2) /
  (2 pi (c sigma^2)^((j+1)/2)) is the Gaussian moment integral over the whole line. OK.
- MESO (R359), two displayed bounds: OK (run 88 remark 3 stands). Fourier form: false as displayed, corrected in run
  88; the correction was reread (kernel bounds |D| <= min(l, pi / |theta|), |C| <= min(l, 2 / |theta|),
  |D - C| <= l |theta| / 2): OK.
- DEC1 (R360): ERROR of run 88 (factor 2 theta) confirmed again by an independent implementation (n = 3: the original
  display is violated at 105 of 288 grid points over three densities). Auditor Lemma DEC1': proof reread (the pair
  {u, w}, u in B, w in A occurs once in Q; the factor depending on y_2 only has modulus 1; lambda_u, M may depend on
  everything except y). OK. DEC1'': every inequality rederived (s ~ Bin(m, 2 p' q'); |q' + p' e^(i theta)|^2 =
  1 - 2 p' q' (1 - cos theta); Cauchy-Schwarz for E|q' + p' e^(i theta a_u)|; Chernoff at half the mean). OK.
- PAR (R361): the polar form of Q + l is A(X') whatever the linear part and whatever L (L is constant once the pairs
  off the free star are fixed). OK.

Tests: audits/scripts/audit_routeB_r1305_1309_pass2.py (computed in the application: full triangle count on n
vertices, all pairs touching K fixed at a random realization, other pairs i.i.d.; not on the abstract form S)
  python3 audit_routeB_r1305_1309_pass2.py dec   (about 40 s)
    dec n=3 |K|=0: 288 tests; violations of DEC1' or DEC1'': 0; max |phi|^2/D' = 1.0000; max D'/bound = 0.5156;
      violations of the ORIGINAL display D(theta) = D'(2 theta): 105
    dec n=8 |K|=2: 1152 tests (p' = 1/2, 1/3, 2/3; |A| = 2, 3; with and without an integer linear perturbation on the
      pairs off v; 96 values of theta in (0, pi]); violations of DEC1' or DEC1'': 0; max |phi|^2/D' = 0.9979;
      max D'/bound = 0.5466; violations of the original display: 0 (at n = 8 the test does not separate theta from
      2 theta; the n = 3 control does).
  python3 audit_routeB_r1305_1309_pass2.py par   (about 30 s)
    n = 6 (K empty), 7 (|K| = 1), 8 (|K| = 2), m = 5, three seeds each, L an arbitrary random function of the pairs
    not touching v: |E(-1)^(T + L)| between 0.0015 and 0.0166, bound E 2^(-rank/2) = 0.288574 (1.6324 x 2^(-5/2)):
    9 of 9 OK; control L = T (depends on the star of v, not allowed): bias 1.

Verdict: second AI audit: no gap found beyond the findings of run 88 (R359 Fourier form: gap repaired in run 88;
R360: ERROR repaired in run 88 by DEC1', DEC1''). Not PROVEN. The statement that matters next, C1297 (a) (the range
theta_1 <= |theta| <= n^(-1 + delta)), is open and is a question for an expert in local limit theorems.

## Audit pass (run 358, 2026-12-22): rounds 1310 to 1319, pass 2 (row 26c-5zr)

Audited blobs: proofs/STATUS_ROUTE_B_CLAUDE.md f2f59d87d2, proofs/MILESTONE_B_FILTERS_CLAUDE.md 7768858e7b (before the run 358
revision), HEAD 3a0b4b2. Scope: rounds 1310 to 1319 of the status file; Sections 170 to 179 of
MILESTONE_B_FILTERS_CLAUDE.md and the bracketed run 89 / run 196 annotations inside them reread line by line. Angle of
this pass: every lemma rederived from its statement, then tested by a route run 89 did not use (binomial laws and the
order in sigma for BAL; three correlated statistics for MDIFF; m = 7, 8 and p' != 1/2 for CUM). NOT done: Monte Carlo
of Sections 170 to 172 not rerun (run 196 numbers taken as they stand); the body of the run 89 and run 196 revision
sections (after Section 179 and at the end of the file) not reread beyond their first paragraphs; auditor Corollary
ENC' (run 83), on which QENC rests, not reread; the vertex-based count N_V of Section 179 is a sketch and was not
audited as a proof; literature not opened (Feray, Meliot, Nikeghbali Theorem 9.8; Rossman; Cavalar, Kumar, Rossman;
Alweiss et al.): the cumulant bound and the term count (C w log(1/eps))^w are used as quoted.

Findings by lemma.
- BAL (R362). Moebius transform of [abs(U cap A) >= r] at a set of size s >= 1 is sum_(j >= r) (-1)^(s-j) C(s, j) =
  (-1)^(s-r) C(s-1, r-1); product over disjoint classes; averaging gives (Delta^(s-1) w)_1. Total power of 1 / sigma is
  sum abs(V_i), at least max(k, v_0 - 1). OK (the three MINOR of run 89 stand). New: the order claim itself, tested with
  true binomial laws (below).
- CUM (R363). Repair of run 89 rechecked: sum over triples of Y_tau = T + sum_e a_e X_e because every pair lies in m - 2
  triples; abs(Y_tau) <= 2 when max abs(a_e) <= (m - 2) / 3; variance: the first-order (Hoeffding) projection of T + L has
  coefficient (m - 2) p'^2 + a_e on X_e - p' and is orthogonal to the rest, so Var >= C(m, 2) p' q' ((m - 2) p'^2 / 2)^2
  under the stated condition on a_e. Series: N D^(r-1) <= (m^4 / 2)(3 m)^(r-2), r^(r-2) / r! <= e^r / r^2, so the terms
  r >= 3 sum to at most sigma^2 theta^2 / 4 for m abs(theta) <= c; the series then defines log phi on the whole disc
  (identity theorem). OK. D is read as (maximal degree) + 1 = 3 (m - 3) + 1.
- TAU (R364): bookkeeping, t <= log2 N - log2 tau - O(1). OK.
- MDIFF (R365): Newton forward formula at 1 in each coordinate, hockey-stick sum, degree count. OK. The hypothesis
  R_i > max Phi_i is what makes every needed difference lie inside the box.
- CTC (R366): a sketch; consistency only, as in run 89 (its three points of statement stand).
- QENC (R367): arithmetic rederived (L (e s a)^(j_0) <= n^(-4 (1 - o(1))); log of the count = O(k^2 log q) =
  O(v_0^2 j_0^4 log s); threshold on log L; w <= (log n)^(5/4 - eps) gives log L = w log(C w log n) inside the range). OK
  given ENC'. Asymptotic only (run 89).
- Section 179 (F192): the comparison of the two ranges is arithmetic and is correct given the sketched count; run 89
  note stands (j_0 >= 5, so the vertex-based count gives nothing at s = Theta(log n)).
- Sections 170 to 172 (data): run 196 annotations present. MINOR (carry-over, fixed by annotation): the synthesis of
  Section 173, the closing summary of Section 174 and the 'Reading' of Section 175 still said 'G2, G4 cancel at
  v_0 = 7' / 'G2 needed v_0 = 7', the reading run 196 did not reproduce. Three bracketed notes and an 'Auditor
  revision' section (run 358) added to proofs/MILESTONE_B_FILTERS_CLAUDE.md. No lemma depends on these sentences.

Tests: audits/scripts/audit_routeB_r1310_1319_trihist.c (exact histogram of (edges, triangles) over all graphs on m
vertices by a Gray code; m = 8 is 2^28 graphs, about 2 s) and audits/scripts/audit_routeB_r1310_1319_pass2.py.
  gcc -O2 -o trihist audit_routeB_r1310_1319_trihist.c; for m in 5 6 7 8; do ./trihist $m > DIR/h$m.txt; done
  python3 audit_routeB_r1310_1319_pass2.py bal     (about 55 s)
    bal (1): identity with r_i = d + 1 - Bin(M, 1/2), class sizes (3,3), (2,4), (2,2,2), (1,2,3), brute-force Moebius
      transform against the closed form: cases 10, mismatches 0.
    bal (2): sigma^e abs(tail), e = max(k, v_0 - 1), classes of size 6, M = 400, 1600, 6400, 25600 (sigma = 10 to 80),
      threshold at the mean + z sigma, z = 0, 1/4, 1: bounded in all 24 rows (largest value 78.3 at k = 5; e.g.
      k = 2, v_0 = 5, z = 0: 34.75, 37.3, 37.97, 38.14; k = 5, v_0 = 3, z = 1: 18.65, 11.54, 8.727, 7.522). At z = 0 in
      the rows k = 1 and (k = 3, v_0 = 5) the leading term vanishes by symmetry (values halve with each doubling of sigma). So the order
      sigma^(-(v_0 - 1)), and sigma^(-k) for k > v_0 - 1 (run 89 MINOR (ii)), is attained and not exceeded.
      (A first version of this test fitted an exponent from two sizes; that was misleading at z = 1/4, where the first-
      and second-order terms nearly cancel at sigma = 10; the normalised table replaces it.)
  python3 audit_routeB_r1310_1319_pass2.py mdiff   (not timed separately; mdiff and cum together under 2 min)
    k = 3 statistics with a shared monomial, monomials of size <= 3, abs(K) = 6, signed integer weights, v_0 = 3, 5, 7:
    cases 30, mismatches 0, nonzero low-order tails 0; control (C(Phi_1, j_1) in place of C(Phi_1, j_1 + 1)) differs
    in 19 of 30.
  python3 audit_routeB_r1310_1319_pass2.py cum DIR
    36 rows: m = 5, 6, 7, 8; p' = 1/2, 1/3, 7/10; a = 0, 1, -(m - 2) p'^2 / 2 (statistic T + a * edges), exact
    rational cumulants up to r = 8: max over r of abs(kappa_r) / (2^(r-1) r^(r-2) N D^(r-1) A^r) is at most 0.0377 (m = 5,
    p' = 7/10, a = 0), decreasing in m; Var / m^4 > 0 in every row, including the boundary a = -(m - 2) p'^2 / 2;
    abs(phi) <= exp(-sigma^2 theta^2 / 4) for all m abs(theta) <= 3.2 in every row; the displayed inequality for
    log phi (continuous branch) holds up to m abs(theta) = 3.008 at least (first failure, m = 8, p' = 7/10, a = 1).
    Rows for m = 8:
    m=8 p'=1/2   a=0        Var/m^4=0.0047  max_r<=8 |kappa_r|/bound=0.0107  m*theta*: modulus >3.2, log form 3.184
    m=8 p'=1/2   a=1        Var/m^4=0.0115  max_r<=8 |kappa_r|/bound=0.0117  m*theta*: modulus >3.2, log form 3.060
    m=8 p'=1/2   a=-3/4     Var/m^4=0.0018  max_r<=8 |kappa_r|/bound=0.0022  m*theta*: modulus >3.2, log form >3.2
    m=8 p'=1/3   a=0        Var/m^4=0.0011  max_r<=8 |kappa_r|/bound=0.0024  m*theta*: modulus >3.2, log form >3.2
    m=8 p'=1/3   a=1        Var/m^4=0.0046  max_r<=8 |kappa_r|/bound=0.00467  m*theta*: modulus >3.2, log form >3.2
    m=8 p'=1/3   a=-1/3     Var/m^4=0.0005  max_r<=8 |kappa_r|/bound=0.000913  m*theta*: modulus >3.2, log form >3.2
    m=8 p'=7/10  a=0        Var/m^4=0.0134  max_r<=8 |kappa_r|/bound=0.0307  m*theta*: modulus >3.2, log form 3.106
    m=8 p'=7/10  a=1        Var/m^4=0.0233  max_r<=8 |kappa_r|/bound=0.0237  m*theta*: modulus >3.2, log form 3.008
    m=8 p'=7/10  a=-147/100 Var/m^4=0.0041  max_r<=8 |kappa_r|/bound=0.00312  m*theta*: modulus >3.2, log form >3.2

Verdict: second AI audit: no gap found beyond the findings of runs 89 and 196 (CUM: gap repaired in run 89; data
readings of Sections 170, 171: ERROR recorded in run 196, three stale quotations of it annotated now). Not PROVEN.
C1300 (the window c / n <= abs(theta) <= C sqrt(log n) / n), C1302 and C1304 are open statements, not audit items;
C1304 needs a reader who knows the robust-sunflower approximation method.

## Audit pass (run 359, 2026-12-22): rounds 1320 to 1324, pass 2 (row 26c-5zs)

Audited state: HEAD 628a7d5; blobs f2f59d87d2 (status), dfd5c384c2 (milestone B). Scope: rounds 1320 to 1324 of proofs/STATUS_ROUTE_B_CLAUDE.md (lines 3143 to
3166) and Sections 180 to 184 of proofs/MILESTONE_B_FILTERS_CLAUDE.md, including the bracketed run 90 annotations, reread
line by line (Sections 180, 181, 183, 184 for the first time since run 90). The slice contains no R-numbered result
(F193, F194, C1305, C1306, three computations, a synthesis). Angle of this pass: derive every displayed arithmetic
claim independently instead of rerunning the Monte Carlo. NOT done: r1321, r1322, r1324 were not rerun (no scipy
here; run 90 numbers taken as they stand); the independent-degree approximation of Section 184 (iii) is still not
justified by anyone; Rossman (2014) and Blasiok, Meierhofer (CCC 2025) not opened; Lemma EW (Section 84) not reread.

Findings.
- Section 180 (F193, C1305). OK with the run 90 reading ('the classical error analysis gives nothing below a constant',
  not a lower bound on the error). Term count: l + 1 >= 2c + O(1) from (k / n)^(l+1) <= N^(-c-1) with k polylog, and
  l! s^l = (log n)^(O(c)) for s = c log n / log log n: OK (test TERM: exponent 3.4, 5.7, 10.8 times log log n for
  c = 1, 2, 4 at n = 2^10000, decreasing in n). Literature: the robust-sunflower bound l! (2 log(1 / eps) / p)^l agrees
  with Theorem 1.2 of Cavalar, Kumar, Rossman (first check against a source; the base of the logarithm is not stated
  there); Razborov n^(Omega(k)), k <= log n, and Alon, Boppana n^(Omega(sqrt k)) as in its introduction.
- Section 181 (F194, C1306). OK. The heuristic 'active with probability about reach / sigma' was made explicit:
  reach = E C(B, 2) / 2 with B ~ Bin(kappa, 1/2), i.e. kappa (kappa - 1) / 16, sigma^2 = C(n/2, 2) / 4, probability
  reach / (sqrt(2 pi) sigma); for m = n this predicts means 1.82, 2.58, 3.48 at n = 60, 120, 240 against the author's
  2.017, 3.293, 4.193 (ratios 1.1 to 1.3; run 90 measured 1.99, 2.99) (test ACT). So the mean is Theta((ln n)^2) at
  m = n, as run 90 said. C1306 is a conjecture; nothing to verify.
- Section 182. No new finding; the run 90 ERROR (reading of a single-run fluctuation) stands and is annotated in place
  and in round 1322. The 'Consequence for C1306' paragraph and the Bearing are theoretical expectations only.
- Section 183. The conditional chain is a list of implications between named statements; each named result has its own
  row. The synthesis line 'm = 10 n cancels, m = n does not' is covered by the run 90 note at the end of the section.
- Section 184. (i) not rederived (Lemma EW, own row). (ii) MINOR (new): the residual is C(k, 3)(1 - p)^2 (1 + 2 p)
  + O(k^4 / n), not C(k, 3)(1 - p^3): the text drops -3 p^2 (1 - p) C(k, 3), which comes from n - k against n - 2 in the
  two first-order terms. Derivation in the Auditor revision (run 359) of the proof file. Test TRI (a): exact rationals,
  p = 1/2, 1/3, 7/10, k = 5, 12, 25, n = 10^3, 10^5, 10^7: residual / C(k, 3) tends to 0.5, 0.740741, 0.216 (text: 0.875,
  0.963, 0.657). Test TRI (b): the formula for the planted mean equals the enumeration over all graphs for n = 6,
  k = 3, p' = 1/3 (64/27) and n = 6, k = 4, p' = 2/5 (772/125). Order O(log^3 n) and the conclusion unchanged. (iii) run 90
  notes stand. (iv) and the Conclusion are heuristic ('by the same mechanism'); no monotone test with a larger
  advantage was found by thinking about thresholds of (E, T): an OR of ANDs of thresholds of E and T collapses to a
  threshold of T alone or to [T >= tau(E)] with tau decreasing, never to the signed triangle statistic, whose spread
  n^(3/2) would otherwise give advantage polylog / n^(3/2). This is an argument for two statistics only, not a proof of
  the Conclusion.

Tests. `python3 audits/scripts/audit_routeB_r1320_1324_pass2.py` (2 s), last line `failures: 0`.

Verdict: second AI audit: no gap found beyond run 90 (the slice has no lemma; ERROR of run 90 in the reading of Section
182 stands). One new MINOR (constant in Section 184 (ii)), fixed by annotation. Not PROVEN.

## Audit pass (run 360, 2026-12-22): rounds 1335 to 1343, pass 2 (row 26c-5zt, second half; model tables recomputed)

Audited state: HEAD aafc6b5; blobs f2f59d87d2 (status), bf93a932d8 (milestone B). Scope: Sections 195 to 203 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md reread line by line, with the annotations of runs 92, 93, 197 (Sections 197 to 199
and 203 for the first time since run 93); Section 204 read; status lines of rounds 1335 to 1344 read against them.
NOT done in this pass: Sections 185 to 194 (item 75, rounds 1325 to 1334) and Section 205 were not reread; auditor
Lemmas VJUNTA' and LAYERS' were not rederived again (run 197 did LAYERS'); r1335, r1336, r1340, r1341_highspan,
r1342 not rerun; no literature opened; the Poisson / Gaussian models themselves (independence across j, Gaussian local
law in the tails) remain unvalidated, as the author's self-critiques say.
Angle of this pass: the item queued since run 93, namely to recompute the model tables that no auditor had recomputed,
by programs written from the formulas in the text (decimal arithmetic, standard library; mpmath is absent).

Findings.
- Section 195 (STAR, R378, F197): OK with the run 92 notes. Nothing new.
- Section 196 (VJUNTA, R379, F198): OK with the run 92 repair (VJUNTA'). Nothing new.
- Section 197 (R380): formula for Lambda(i) rederived (a planted vertex of S_j has degree r - 1 + Bin(t - r, p) inside
  S_j; other vertices are unchanged; f(r) = (t - r) q_(t-1)(d) + r q_(t-r)(d - r + 1) is nondecreasing in r, f(0) = f(1)).
  Table: all 24 parameter sets recomputed; every entry of the nine printed rows agrees (for example n = 1000, t = 500,
  M = n^2: 5.22 / 0.0711, I = 94.2; n = 200, t = 100: 1.74 / 0.353 and 2.91 / 1.31, I = 33.0). The omitted cases have
  a(0) = 1 to 30 digits, as stated. 'At most 5.2 at v_0 = 5' is right on this grid. OK (observation, model values).
- Section 198 (R381): Lambda(i) is the expected number of K_r in S_j with j planted vertices: OK. Table: all seven rows
  agree to the digits shown (plus seven parameter sets not printed in the file). MINOR, annotated: 'falls by about
  n^(-1) per factor of 5 in n' at fixed r; the recomputed factor is 30 to 50 (r = 8: 4.01, 0.0934, 0.00204), about
  n^(-2.3), consistent with R381. Remark: the degree v_0 term dominates the tail only when (rk/n) 2^r < 1 (not at
  n = 200, r = 8); measured |err| / ((rk/n)^(v_0) 2^(C(v_0,2))) is 1.3e-5 to 4.5e-4 at v_0 = 5 and at most 2e-6 at
  v_0 = 7 on the whole grid, so the O() of R381 holds there with a small constant.
- Section 199 (PROJ, R382): variance bound rederived (level-one Fourier weight, Russo, Cauchy-Schwarz): OK, as run 93.
  MINOR, annotated: the Consequence needs |rho_mu| and mu' != 0 for non-monotone C, and 'a-bar(i) = G(shift / sigma)'
  assumes translation of the law under planting and concentration of the shift over V_i, not only a local limit law.
  Table: all 24 lines recomputed (IND and PROJ); the six printed rows and the summary row 'M = n: <= 0.81 / 0.03 and
  <= 0.40 / 7e-3' agree (0.812 / 0.0324; 0.400 / 0.00688).
- Section 200 (VSPEC, CS, R383): OK with the run 93 notes. Table of T_v: all seven rows agree (k = int(c log_(1/p) n)).
- Section 201 (R384): part B table: all six rows agree (K_3, K_4 at v_0 = 5, 7; CLIQUE_s with s = 16, 22, 28). Note:
  in these rows a(k) of the count thresholds is 0.50 to 0.67, so the counts do not detect at constant advantage for
  n >= 1e4, which is what the observation says. Part A (Monte Carlo, n <= 16) not rerun.
- Section 202 (LAYERS, R385): nothing beyond runs 93, 197 (not rederived in this pass).
- Section 203 (R386): table: all 18 entries agree (450 digits; for example 2.8e-62, 1.04e-158, 0.652, 0.633, 8.27e-6,
  1.29e-57). The run 93 MINOR on 0.652 / 0.633 stands.

Tests.
- `python3 audits/scripts/audit_routeB_r1337_1339_tables_pass2.py` (about 20 s): Sections 198, 199, 197; all model
  profiles of Section 197 monotone.
- `python3 audits/scripts/audit_routeB_r1340_1343_tables_pass2.py` (about 1 minute): Sections 200, 203, 201 B.
Method differences from the author's code: decimal instead of mpmath; complete binomial tails; Newton error by forward
differences where the author uses Lagrange weights and conversely; erf by its Taylor series with adaptive precision.

Verdict: second AI audit: no gap found beyond runs 92, 93, 197 in Sections 195 to 203; two new MINOR, fixed by
annotation (Sections 198, 199), one carry-over note in round 1339 of the status file. No statement changed. Not PROVEN.
The first half of the row (Sections 185 to 194) still has no pass 2.

## Audit pass (run 361, 2026-12-22): rounds 1325 to 1334, pass 2 (row 26c-5zt, first half; auditor Lemma CC)

Audited: proofs/STATUS_ROUTE_B_CLAUDE.md rounds 1325 to 1334 and proofs/MILESTONE_B_FILTERS_CLAUDE.md Sections 185 to
194 (lines 7426 to 7865 at HEAD 355197b, with the annotations of runs 90, 91, 92, 197), read completely.
Angle (different from runs 90 to 92): every lemma rederived by hand before reading its proof; the computations that
no audit had redone (full traces, v_0 = 7 column, row n = 1e6, the two Monte Carlo scripts); a proof search for the
one ingredient the text calls 'assumed' (constant-clique bound).

Findings by section.
- Section 185 (R368): the ERROR of run 90 stands. New: the full traces tr(A^L), L = 3 to 6, computed from the
  definition (patterns of closed walks, exact rationals): the printed table is reproduced (69.35, 55.09; 26.67, 20.36;
  10.40, 7.842; 4.060, 3.050), and proxy / (k^3 / (Delta n)) is 0.220 to 0.226 for L = 4, 5, 6 alike. So the
  corrected statement of run 90 holds for the traces themselves, not only for the cycle part. OK.
- Section 186 (AND2, R369): convolution formula for w, the two bounds, the exponent bookkeeping (J = j_1 + j_2 + 2,
  Moebius degree at most 2J) rederived: OK with the run 90 notes. Table not rerun (run 90 reproduced it).
- Section 187 (Newton identity, TAILF, R370): identity rederived from W(psi) = sum_(r <= psi) w(r), Delta^(j+1) W(0) =
  (Delta^j w)(1): OK. TAILF rederived (partial alternating sum): OK. Corollary: psi(V) <= C(v_0 - 1, 2) for |V| < v_0
  and weight sum <= C(k, v_0) 2^(v_0): OK with the run 91 notes.
- Section 188 (FLIP, R371): OK. B(k, v_0) recomputed from the definition for k = 8, 16, 32, 64 and v_0 = 3, 5, 7: all
  twelve printed values agree (B(32, 7) = 52089858, B(64, 7) = 4564215810).
- Section 189 (FLIP vs SPR, F195): sketch, nothing beyond run 91. Monte Carlo not rerun in this pass.
- Section 190 (NEWTON, R373, C1309): OK (Moebius coefficient of a symmetric function is the forward difference; first
  bullet of the corollary holds even with B in place of 1 + B). MINOR, annotated: '16 of 20' against a table of 15
  entries (13 of 15 within 1.2 standard errors; the parenthesis is the deviation in standard errors). The script
  r1330_clique_profile.py was rerun for the first time (seeds 361, 362; n = 100, 200; 3000 samples): all ten signed
  tails within 2.0 standard errors of 0; statistic (a) at n = 100 is -2.9 (2.0 se) against the printed +3.4 (2.1 se).
- Section 191 (R374): orders of magnitude rederived (sigma_s of order n^(s-1), j-th term k^j n^(1-j), I = 0.798
  sqrt(N)): OK with the run 92 exponent correction. Table: all 7 printed rows and both v_0 columns reproduced at 120
  digits. MINOR, annotated: 'the s = 5 and 6 rows at n = 1e4 match s = 4 to three digits' is false for v_0 = 7
  (4.09e-5 and 5.53e-5 against 2.68e-5). Detection form: exp(-Theta(n^2)) has both sides (Janson above; an
  (s-1)-partite graph below): OK. The Gaussian local law is a model (author's self-critique 1), not audited.
- Section 192 (INC, R375, F196, C1310): OK. gamma values, maxima at k = 12, 24, 32 and three examples recomputed:
  agree. Addition: ingredient (i) ('assumed (H1)-type', self-critique 3) is proved: auditor Lemma CC in the proof
  file. Also noted: C1310 implies C1309 without ingredient (i).
- Section 193 (R376): Part A: all four rows reproduced, n = 1e6 for the first time (d = 502414, I = 3474, 12.3,
  0.0122, 3.22e-6). The run 92 MINOR stands (sqrt(n / ln n) / (k N^(1/5)) = 0.044 at n = 1e6). Part B: rerun for the
  first time on new seeds for (n, m) = (40, 40), (40, 400), (80, 80): curvatures 1.29e-2, 1.36e-2, 7.13e-3, higher
  differences within 2.1 standard errors of 0; consistent with the printed table. (80, 800) not rerun.
- Section 194 (NEWTON', R377): OK. The proof needs only: K independent of W, and K uniform given its size;
  exchangeability of W is not used (the author's last sentence says so). The run 92 note on density matching stands.

Lemma CC (statement and proof in proofs/MILESTONE_B_FILTERS_CLAUDE.md, 'Auditor revision, run 361'): for every Boolean
m, Pr[m(W + E(V)) != m(W)] <= (1 + p^-1 + ... + p^-(r-1)) I(m) / N, V a uniform i-set, r = C(i, 2). This is an
auditor's addition, checked only by the auditor (exhaustively on 5 vertices): it needs a second reading.

Tests.
- `python3 audits/scripts/audit_routeB_r1325_1334_pass2.py` (parts A, B, C, D; about 5 minutes, almost all in the row
  n = 1e6 of part C): SUMMARY all True.
- `python3 audits/scripts/audit_routeB_r1332_constant_clique.py` (20 s): tests 1248, violations 0, violations of step
  S1 0; control (bound without the factors p^-j) fails on 181 instances.
- `python3 experiments/s41/r1330_clique_profile.py 100 3000 361 12 5` (30 s), `... 200 3000 362 12 5` (143 s);
  `python3 experiments/s41/r1333_profile_scale.py B 40 40 20000 10 361`, `... B 80 80 20000 10 362`,
  `... B 40 400 20000 10 363` (author's scripts, new seeds).

NOT done: r1326, r1327, r1328, r1329 scripts (reproduced in runs 90, 91, not again); n = 80, m = 800 of Section 193 B;
the Gaussian and Poisson models of Sections 191, 193 against true subgraph-count or max-degree laws; all literature
(Rossman 2014, Friedgut, Kalai; Janson, Luczak, Rucinski); Section 205.

Verdict: second AI audit: no gap found beyond runs 90, 91, 92 in Sections 185 to 194; two new MINOR, fixed by
annotation (Sections 190, 191); one addition (Lemma CC: the constant-clique bound is a theorem). No statement of the
author changed. Not PROVEN.
