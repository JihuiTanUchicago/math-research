# Audit of proofs/R034_GENERALIZATION_02.md (fixed-pure-seed obstruction)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 45

- Audited blob: 10a224f51e (last commit touching the file: ce349e2; HEAD f14e734).
- Scope: the whole file, read line by line. Conventions used for the tests: T_a = sum_b y_b z_{a+b} w_{a+lambda b},
  Q_p^(lambda) = sum_a x_a T_a, tau_b shifts the labels of y, z, w by (b, b, lambda b) and fixes x; the criterion of R035
  (row a is available iff T_a lies in Tr(W F + W G), W the 3p-dimensional space of y, z, w variables) is taken from
  R034_GENERALIZATION_CLAUDE_01.md sections 1 to 4 (item 25b-1), not re-audited here.
- Script: audits/scripts/audit_r034_gen_02_03_04.py (standard library; 22 s). Output is quoted in
  audits/AUDIT_R034_GENERALIZATION_03.md.

### Findings

1. Fixed seed F = y_0 z_1, G = y_0 z_2 + z_1 w_2, p = 11, 13 (lines 3 to 10). OK. Reproduced with an independent
   elimination: image dimension 62 and 74, admissible rows [0, 1, 2] for both primes. Cross-check with file 03: the shift
   z -> z - 1, w -> w - 1 turns the seed into the normalized template with t = 1, lambda = 2, whose rows are {-1, 0, 1}
   (shifted by one: {0, 1, 2}) and whose rank is 6p - 4 = 62, 74. The conclusion "k = 4, 5, 6 impossible for this seed
   and this correction class" follows, with exactly the stated restrictions (one orbit seed, corrections of x-degree at
   least two).
2. Support condition (line 12). OK. The monomial y_b z_{a+b} w_{a+2b} has pair labels z - y = a, w - 2y = a, w - 2z = -a;
   a cubic monomial of Tr(uG + vF) is a variable times a translate of a pure monomial, and translation preserves the
   pair label, so a cross monomial serves exactly one row. Same-group pure monomials give no y z w monomial. The word
   "four-partite coefficient" means the x-degree-one part x_a T_a.
3. Block bound sigma(Q_p) <= floor(p/k)(p + f_p(k)) + (p mod k) p (line 14). OK as a conditional statement; it uses that
   the k-row construction is available for every block of consecutive rows (true for translation-covariant
   constructions, which is what "uniform" must mean). Arithmetic of the two examples checked: k ~ sqrt(p) gives
   O(p^2/k) + k p = O(p^1.5); k = p gives O(p).
4. Not checked: experiments/exterior-lb/r034_generalization/fixed_pure_seed.py was not run (the file exists); the
   JavaScript run cannot be reproduced. Both are superseded by the independent computation of finding 1.

### Verdict

Second AI audit: no gap found. No change to the proof file.

## Pass 2: 2026-12-19, run 301

- Audited blob: 10a224f51e (unchanged since pass 1; HEAD a19c31e). The proof file was not changed.
- Scope: the whole file (16 lines) re-read. Angle: the derivation of the row condition and the general support
  condition, which pass 1 only read, rederived and tested on arbitrary pure seeds.
- Script: audits/scripts/audit_r034_gen_02_03_pass2.py, mode support.

### Findings

1. Row condition (line 3). OK, rederived: with seed factors A = F + sum_a x_a alpha_a + (pure x), B = G + sum_a
   x_a beta_a + (pure x), tau fixing x, the x-degree-one part of Tr(AB) is sum_a x_a Tr(G alpha_a + F beta_a); pure x
   quadrics and corrections of x-degree >= 2 do not reach it; each row has its own pair (alpha_a, beta_a). The
   x-degree-zero part Tr(FG) must vanish: here FG = 0 (y_0 and z_1 repeat). OK.
2. Support condition (line 12). OK. Labels recomputed for general lambda: y_i z_j serves row j - i, y_i w_j row
   j - lambda i, z_i w_j row (j - lambda i)/(1 - lambda) (for lambda = 2: 2i - j, the file's "w - 2z = -a"); all are
   invariant under tau_b. For the seed of the file the labels are 1 (y_0 z_1), 2 (y_0 z_2), 0 (z_1 w_2): exactly
   the admissible rows [0, 1, 2], so here the necessary condition is also sufficient.
   Test: 2000 random pure seeds (p = 5, 7; lambda = 2, 3, 5; a quarter planted from the template of file 03 with
   noise): 1024 seeds have an admissible row (1228 rows in all); no admissible row lacks its label.
3. Block bound (line 14): as in pass 1, no new finding.
4. Still not run: experiments/exterior-lb/r034_generalization/fixed_pure_seed.py.

### Verdict

Second AI audit: no gap found.
