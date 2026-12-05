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
