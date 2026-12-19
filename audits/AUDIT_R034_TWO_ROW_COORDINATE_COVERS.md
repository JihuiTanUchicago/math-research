# Audit of proofs/R034_TWO_ROW_COORDINATE_COVERS.md (LB43)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 46

- Audited blob: 9d65684b6c (last commit touching the file: 52273a3; HEAD 7e18db8). No change to the proof file.
- Scope: the whole file. Interface with LB40: T0 = sum a_i C_i, T1 = sum b'_i C_i with common C_i, (a_i) and (b'_i)
  bases of covers that are sums of one line per triple (finding 7 of audits/AUDIT_R034_TWO_ROW_COMPATIBILITY_02.md).
  The proof uses nothing else, in particular not the vanishing of the x0 x1 coefficient.
- Script: audits/scripts/audit_lb40_lb43_lb44.py (modes grid, sample).

### Findings

1. C_i = complementary pair mod L0; sum_i M_ji C_i = complementary pair of row-1 triple j mod L1. OK.
2. Modulo L0 + L1 no pair survives. OK: both families of surviving pairs are sets of distinct monomials, disjoint
   from each other (two triples of different rows share no pair), and they span the same space.
3. Counting: one coordinate of L1 in each of the p disjoint row-0 pairs, hence the covers are disjoint and each
   meets every triple of both rows once. OK (the second half by the symmetric argument).
4. Colours A, B, D; (C_i)_BD = h_i d_i (and the BB, DD parts vanish), (C_i)_AD = sum_j N_ij g_j e_j. OK.
5. AAD part of T0 at e_j: (sum_i N_ij a_i) g_j = 0, so N is the permutation matrix of a_i = g_j. OK (the e_j are p
   distinct coordinates; a nonzero vector annihilated by the coordinate g_j equals g_j over F2).
6. BBD part of T1 at d_i: (sum_j M_ji b_j) h_i = 0 with M = N^{-1} = N^T, so the matched j has b_j = h_i; the triples
   a_i h_i d_i and g_j b_j e_j share two variables. OK.
7. Archived script coordinate_covers.js re-run with node: output identical to coordinate_covers_results.json
   (p = 5: 59049 pairs, 36 after the quotient, 0 compatible; p = 7: 4782969, 48, 0). It tests the two necessary
   conditions of the proof, not the statement.

### Independent test of the statement

The linear system "T0 = sum a_i C_i, T1 = sum b_i C_i, C_i arbitrary quadrics" was solved directly.
On the 3 x 3 grid (p = 3: row 0 = rows of the grid, row 1 = columns; cross intersections exactly one) the test of
LB44 below covers LB43 completely (every coordinate second cover is among the 343 line covers). Random samples on
code rows: p = 5, lambda = 2 and 3: 150 pairs of coordinate covers with random basis change each, none solvable;
p = 7, lambda = 3: 30, none solvable. Positive controls (T1 := T0 with b := a; a planted solution) are solvable.
The samples are weak evidence (a random overdetermined system is unsolvable anyway); the grid test is exhaustive.

### Verdict

Second AI audit: no gap found.

## Pass 2: 2026-12-19, run 303

- Audited blob: 9d65684b6c (unchanged since pass 1; last commit touching the file in this shallow clone: f2c4c32;
  HEAD 021f835). No change to the proof file.
- Angle: proof rederived without consulting pass 1; statement tested exhaustively for p = 4 with a new C solver
  (audits/scripts/audit_lb43_lb44_pass2.c, described in audits/AUDIT_R034_ONE_COORDINATE_COVER.md, pass 2).

### Rederivation (all steps OK)

1. Mod L0: C_i = pair_i. Mod L1: sum_i M_ji C_i = pair'_j (from T1 = sum_j b_j sum_i M_ji C_i). OK.
2. Mod L0 + L1 the spaces span(pair_i) and span(pair'_j) coincide (M invertible); each is spanned by a set of
   distinct monomials and the two sets are disjoint (a common monomial would be two triples sharing a pair), so
   both are empty. A pair_i contains no coordinate of L0, hence it contains one of L1; p disjoint pairs and p
   coordinates give exactly one each and L0 cap L1 = 0; symmetrically for row 1. OK.
3. (C_i)_BD = h_i d_i, (C_i)_AD = sum_j N_ij g_j e_j. AAD part of T0 (which is of type ABD only) at the distinct
   coordinates e_j: (sum_i N_ij a_i) g_j = 0, the first factor is nonzero (column of an invertible matrix), so it
   equals the coordinate g_j: N is the permutation matrix of a_i = g_j, and M = N^{-1} = N^T. OK.
4. BBD part of T1 at d_i: (sum_j M_ji b_j) h_i = 0, so b_j = h_i for the matched j; the triples a_i h_i d_i and
   g_j b_j e_j share two variables. Contradiction. OK.

LB43 is the special case of LB44 in which the second cover is also coordinate; LB44 does not use LB43, so the two
proofs are independent and LB43 has two proofs.

### Tests (same program)

- Configuration B at p = 4 (row 1 = {3,6,10},{0,7,11},{2,4,9},{1,5,8}), coordinate second covers only, ALL 81
  first covers, all 81 second covers, all 20160 bases:

      $ ./lb44 4 3 6 10 0 7 11 2 4 9 1 5 8 all 0 1 500 1
      covers 81 systems 132269760 solvable 0 naive checks 264393

  so LB43 is confirmed exhaustively on this configuration. Configuration A (cyclic): 14 of 81 first covers done
  (22 861 440 systems, solvable 0), run stopped for time.
- 3 x 3 grid: all 27 x 27 pairs of coordinate covers and all 168 bases, solvable 0.
- Sharpness: with one shared pair and both covers coordinate the system is solvable (p = 2: 1 to 9 of 54 systems
  per first cover; p = 3: up to 12 of 4536), so the hypothesis is used and the solver has teeth.

### Verdict

Second AI audit: no gap found (pass 2). No new finding.
