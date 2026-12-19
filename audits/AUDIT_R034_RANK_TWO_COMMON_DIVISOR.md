# Audit of proofs/R034_RANK_TWO_COMMON_DIVISOR.md (LB46)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 47

- Audited blob: d5ce489335 (last commit touching the file: 447149e; HEAD 5f00bf5). No change to the proof file.
- Scope: the whole file (27 lines). Uses: two-row isotropy of the kernel (LB40 with the auditor note of run 46),
  the linear-cover equality lemma of LB40 (audited in run 46), Theorem M (sigma(x T_r) = p; item 24b), the
  translate argument of LB45 (this run).
- Script: audits/scripts/audit_lb45_lb46_lb47.py (modes pairs, system).

### Findings

1. Adapted factors. OK. K = kernel of deletion of x0, x1 on the support S is isotropic of dimension
   2p - (p+1) = p - 1; a basis k_i of K extends to a symplectic basis (k_i, f_i), (e, f). The projected lift is
   beta(e) wedge beta(f) = C wedge D, because beta(k_i) = 0; so <C, D> is the plane of the hypothesis and
   F_1, ..., F_{p-1}, C, D are independent. With k_i = x0 l_0i + x1 l_1i + (x0 x1 term), e = C + x0 alpha_0 +
   x1 alpha_1 + ..., f = D + x0 beta_0 + x1 beta_1 + ..., the coefficient of x_r alone in sum k_i f_i + e f is
   sum_i l_ri F_i + alpha_r D + beta_r C = sum_i l_ri F_i + u (alpha_r d + beta_r c). This is the displayed
   equation with G_r = alpha_r d + beta_r c.
2. dim A_r = p. OK. T_r lies in A_r Lambda^2 W; a cover of dimension k gives k products for x_r T_r; Theorem M.
   So (l_ri, u) is a basis and the equality lemma gives one line per r-block.
3. sum_i m_ji H_i = d_j mod A_r. OK (component of A_r-degree one, as in LB45), so F_i and G_r mod A_r lie in the
   span of the d_j.
4. Both covers are coordinate common transversals. OK. Modulo A_r the term u G_r' of the other row disappears, the
   rest has multidegree (2,1) only, the code expression (1,1,1) only; the block supports are pairwise distinct for
   p >= 5 (translate argument, symmetric in the rows), so every triple of the other row has a coordinate in A_r,
   all block lines of A_r are coordinate, and A_r contains exactly one coordinate of every triple of both rows.
5. Exact intersection. OK. Modulo A_0 + A_1 every F_i lies in the span of the surviving complementary pairs of
   row 0 and in that of row 1; these are disjoint sets of monomials of Lambda^2(W/(A_0 + A_1)), so F_i = 0 there.
   Then d_j = m_{j,last} G_r modulo A_0 + A_1 for every j, the surviving d_j are distinct nonzero monomials, so at
   most one survives. The pair of row-0 triple j survives iff the coordinate chosen by A_1 in that triple is the
   one chosen by A_0, so the number of survivors is |A_0 cap A_1| = t (count of coordinates). With t >= 1: t = 1,
   and u, a nonzero vector of a coordinate line, is that coordinate.
6. Reading remark (not a defect). The proof uses only the two equations T_r = sum l_ri F_i + u G_r and Theorem M;
   the x0 x1 coefficient and the pure equation C D = 0 are not used. This is what the test below exploits.
7. Section "Computation and limits": the script counts 168 ordered pairs at p = 7, lambda = 3. Reproduced
   independently (also 50 at p = 5 and 182 at p = 7, lambda = 2); node common_divisor_covers.js gives the archived
   output.

### Tests

    $ python3 audits/scripts/audit_lb45_lb46_lb47.py pairs
    pairs p=5 lam=3: common coordinate transversals 13; ordered pairs by size of the intersection {0: 36, 1: 50, 2: 40, 3: 30, 5: 13}
    pairs p=7 lam=2: common coordinate transversals 31; ordered pairs by size of the intersection {0: 132, 1: 182, 2: 224, 3: 210, 4: 70, 5: 112, 7: 31}
    pairs p=7 lam=3: common coordinate transversals 24; ordered pairs by size of the intersection {0: 48, 1: 168, 2: 168, 4: 168, 7: 24}
    (also p = 5 lam = 2, p = 7 lam = 5, p = 11 lam = 2, 3)

Linear system of finding 6 (unknowns F_1..F_4, G_0, G_1 in Lambda^2 F2^15; p = 5): by LB46 and LB47 together it
has no solution for any linear data.

    $ python3 audits/scripts/audit_lb45_lb46_lb47.py system
    system p=5 lam=2: controls pass (one row twice solvable; planted solvable; perturbed not)
    system p=5 lam=2: LB46 configurations 50 (ordered pairs), all 24 matchings + 6 random bases each: systems 1500, solvable 0
    system p=5 lam=2: random block-line covers through a common u (u a coordinate, a sum of 2 or of 3 coordinates of one row-0 triple): systems 150, solvable 0
    (same three lines for lam = 3)

Scope of this evidence: the 1500 systems per parameter cover every configuration that LB46 leaves, with every
permutation matching of the two bases (the only matchings the proof of LB47 allows) and a few other bases; the 150
random covers are weak evidence for the part of LB46 that forces coordinate covers. Not exhaustive over all bases
(20160 per configuration) and nothing at p = 7.

### Verdict

Second AI audit: no gap found. A later pass could run all 20160 bases for the 50 configurations at p = 5 (C or a
factored elimination), and non-coordinate covers systematically.

## Pass 2: 2026-12-19, run 304

- Audited blob: d5ce489335 (unchanged since pass 1; last commit touching the file: 447149e). No change to the
  proof file.
- Angle of this pass: (1) the proof rederived step by step; (2) the section "Exact intersection" tested where
  pass 1 did not look: pairs of common coordinate transversals meeting in t >= 2 coordinates, every nonzero u of
  the intersection (coordinate or not), and ALL 20160 matchings of the two bases (item left by pass 1).
- Script: audits/scripts/audit_lb45_lb46_pass2.c (new, mode B).

### Rederivation (all OK)

1. dim K = 2p - (p + 1) = p - 1, K isotropic; symplectic basis (k_i, f_i), (e, f); projected lift
   beta(e) beta(f) = C D, so <C, D> is the plane of the hypothesis and F_1, ..., F_{p-1}, C, D is a basis of the
   pure projection. Coefficient of x_r alone: sum_i l_ri F_i + alpha_r D + beta_r C = sum_i l_ri F_i + u G_r.
   The pure equation is C D = u c u d = 0, automatically.
2. A_r = span(l_ri, u) covers T_r, so dim A_r >= p by Theorem M; p generators, so they are a basis (in
   particular u is not in span(l_ri)), and the equality lemma gives one line per r-block.
3. T_r = sum_i z_i H_i = sum_j v_j (sum_i m_ji H_i) = sum_j v_j d_j, and the degree-one component in A_r gives
   sum_i m_ji H_i = d_j mod A_r; m invertible, so every F_i and G_r is in span(d_j) mod A_r.
4. Modulo A_r the other row is sum_i (l_r'i mod A_r)(F_i mod A_r): multidegree (2, 1) only, against (1, 1, 1);
   distinct supports for p >= 5 (translate argument, which is symmetric in the rows: the supports of row-0
   triples in row-1 blocks are the translates of {0, -delta, -delta / lambda}). So A_r is coordinate and contains
   exactly one coordinate of every triple of both rows.
5. Exact intersection. F_i mod A_0 is a combination of the row-0 pairs d_j^0 (canonical: the generator of
   Lambda^2(W_j / line), here the product of the two coordinates of triple j outside A_0). Modulo A_0 + A_1 these
   become monomials or zero; the same from row 1; a monomial cannot come from both rows, so F_i = 0. Then
   d_j^r = m_{j,last} G_r mod A_0 + A_1 for all j: at most one pair of each row survives. The pair of row-0
   triple j survives iff A_1 contains none of its two coordinates, that is (A_1 contains exactly one coordinate of
   the triple) iff A_1 and A_0 choose the same coordinate. Survivors = |A_0 cap A_1| = t, so t <= 1; u is in the
   intersection, so t = 1 and u is that coordinate.

Remark (not a defect): the argument never uses that the matching between (l_0i) and (l_1i) is special; it holds
for every pair of bases. The test below therefore runs over all of GL4.

### Test (new): the system T_r = sum_i l_ri F_i + u G_r on all configurations with t >= 1, p = 5

For every ordered pair (A_0, A_1) of common coordinate transversals with t = |A_0 cap A_1| >= 1, every nonzero
vector u of the intersection (2^t - 1 of them), l_0i = the coordinates of A_0 outside one coordinate of u, and
(l_1i) = every basis of the corresponding complement in A_1 (all of GL4): unknowns F_1..F_4, G_0, G_1 in
Lambda^2 F2^15 (630 unknowns), 910 equations. LB46 predicts "not solvable" for t >= 2; LB47 predicts "not
solvable" for t = 1 as well.

    $ gcc -O2 -DN=15 -o lb46_int audits/scripts/audit_lb45_lb46_pass2.c
    $ ./lb46_int 2 -1
    control: one row twice (y cover, u = y_4): solvable (expected)
    mode B p=5 lam=2: common coordinate transversals 13; per (pair, u): ALL 20160 elements of GL4
      t=1: ordered pairs 50, systems 1008000, solvable 0 (of which u not a coordinate: systems 0, solvable 0)
      t=2: ordered pairs 40, systems 2419200, solvable 0 (of which u not a coordinate: systems 806400, solvable 0)
      t=3: ordered pairs 30, systems 4233600, solvable 0 (of which u not a coordinate: systems 2419200, solvable 0)
      t=5: ordered pairs 13, systems 8124480, solvable 0 (of which u not a coordinate: systems 6814080, solvable 0)
    $ ./lb46_int 3 -1
    control: one row twice (y cover, u = y_4): solvable (expected)
    mode B p=5 lam=3: common coordinate transversals 13; per (pair, u): ALL 20160 elements of GL4
      t=1: ordered pairs 50, systems 1008000, solvable 0 (of which u not a coordinate: systems 0, solvable 0)
      t=2: ordered pairs 40, systems 2419200, solvable 0 (of which u not a coordinate: systems 806400, solvable 0)
      t=3: ordered pairs 30, systems 4233600, solvable 0 (of which u not a coordinate: systems 2419200, solvable 0)
      t=5: ordered pairs 13, systems 8124480, solvable 0 (of which u not a coordinate: systems 6814080, solvable 0)
    (about 10 minutes each on one core; 15 785 280 systems per parameter)

Scope: exhaustive over the configurations that the section "Both covers are common coordinate transversals"
leaves (coordinate covers), for lambda = 2 and 3 at p = 5 (both harmonic, see the note). Non-coordinate covers are excluded by step 4,
whose key fact (T_r' = 0 mod A_r only for coordinate common transversals) was enumerated over all 7^p covers in
pass 1 (p = 5, 7). Nothing at p = 7 for the full system (24^2 pairs x |GL6| is out of reach).

Note on parameters: at p = 5 every lambda in {2, 3, 4} is harmonic ({2, -1, 1/2} = {2, 4, 3}); LB46 does not use
nonharmonicity, so this is a legitimate test of the lemma, but it says nothing specific about the nonharmonic
target p = 7, lambda = 3.

### Verdict

Second AI audit: no gap found (pass 2). No new finding.
For a later pass: nothing specific at p = 5; at p = 7 a sample of the same system (N = 21, GL6 sampled) is
possible with the same program after generalizing mode B to N = 21.
