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
