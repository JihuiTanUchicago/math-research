# Audit of proofs/CLIQUE_SLICE_KW_CLAUDE.md

## Pass 1: 2026-12-06 (run 63)

Audited: blob f50b921c29 (commit b94dd7d), whole file (74 lines; rounds 1131 to 1133: fooling-set computation, Lemma SK
and its cap, Lemma EMB / R261, range, consequences), read completely; both scripts of experiments/s35 read and rerun.
Not audited: the literature paragraph of Section 3 (KRW via lifting, Hastad, Tal, Chukhin-Kulikov-Mihajlin), Skyum-
Valiant; Lemma LW1 and Lemma CS are audited in AUDIT_SLICE_FUNCTIONS_CLAUDE.md, Pass 2.

### Findings

- Section 1: OK (interface with LW1: KWS is the monotone form of the equal-weight game; LW1 (ii) converts).
- Section 2 (fooling sets): data reproduced. The acceptance test of the script (no common answer for the two crossed
  pairs) is sufficient for the fooling property. MINOR: a fooling set of a KW game has at most one pair per answer
  (if g answers (x, y) and (a, b) then g answers (x, b) and (a, y)), so its size is <= n whatever m; "answers squared"
  is not sharp and the experiment could not have shown more than log2 n. Confirmed on m = 5 (answer sets x \ y of
  the pairs of every greedy fooling set are pairwise disjoint).
- Lemma SK: OK. Subadditivity is Cauchy-Schwarz (sum of a_i^2/b_i >= (sum a_i)^2 / sum b_i). MINOR (missing case):
  the leaf bound is written for a positive literal only; for a negated literal the two counts w and n - w are
  exchanged and the product is the same. Written into the proof file.
- Cap: OK (|S| <= |A| w(n-w)).
- Computation of Section 3: reproduced, identical output; the numbers in the text agree with the output.
- Lemma EMB: ERROR in the balancing step. Copies of (z_i OR NOT z_i) do not change occ(z_i) - occ(NOT z_i); with the
  recipe of the text |G(z)| takes the values 15 and 17 on Psi = (z_0)(z_0 OR w_0). The count "s' = s + N" and the
  bound m <= 1 + 3s + 4N are not justified by any reading of the balancing (repeated-literal clauses need
  sum_i |occ difference| extra occurrences, up to about 3s). Repaired by copy variables: c_i with clauses
  (NOT z_i OR c_i), (z_i OR NOT c_i) and all original occurrences rewritten in c_i; then o_i = 1,
  k = s + 2N + 1, m <= 1 + 3s + 4N. The rest of the proof (partite structure, clique = u plus one true literal per
  clause, pairwise non-complementary) was checked step by step and is correct; it does not use the clause width.
- Projection consequences (depth, L, C, KW sub-game): OK. An answer edge of (G(z), G(z')) is a variable edge whose
  literal is true at z and false at z', hence a coordinate where z and z' differ.
- "Range": GAP. Degree Omega(m) is false in general; e >= C(k,2) + omega(k) is not proved; e <= t is not strict.
  Repaired for the copy-variable construction: C(k,2) + N(k-4) <= e < t(m, k-1) when F is not constant (proof in the
  proof file: Turan uniqueness and a non-transitive triple in the copy gadget; N vertices of degree >= m - 4 outside
  any k-clique).
- Consequences (i) to (iii): OK after the repair (non-uniform, infinitely often).

### Tests

    python3 audits/scripts/audit_r1128_r1134_slices_emb.py emb     (0.2 s)
      text recipe, Psi = (z0)(z0 or w0) + 2 copies of (z0 or not z0): |G(z)| for z0 = 0, 1: [15, 17]
      repaired construction: 400 random instances (N <= 3, s <= 3, m <= 22), weight constant and CLIQUE_k(G(z)) = F(z)
      for every z: OK; 237 with F non-constant
        min of e - C(k,2): 3  min of t(m,k-1) - e: 3  instances with e - C(k,2) <= k: 13
      (the script asserts k = s + 2N + 1, m <= 1 + 3s + 4N, no (k+1)-clique, and
       C(k,2) + N(k-4) <= e < t(m, k-1) for non-constant F; clique search is generic, not the clause structure)
    python3 audits/scripts/audit_r1128_r1134_slices_emb.py sk      (0.9 s)
      n=4: functions with L < 4: 314 (tested 312); violations of L >= bound: 0; max bound/L = 1.000; max bound over
      3000 random functions = 2.000 <= cap 4
      n=5: functions with L < 6: 29696 (tested 29694); violations of L >= bound: 0; max bound/L = 1.000; max bound over
      3000 random functions = 2.667 <= cap 6
    python3 audits/scripts/audit_r1128_r1134_slices_emb.py fool    (0.7 s)
      m=5 k=3 e=4: best greedy fooling set 8 <= n = 10; answer sets x\y of the pairs pairwise disjoint: OK
      m=5 k=3 e=5: best greedy fooling set 7 <= n = 10; answer sets x\y of the pairs pairwise disjoint: OK
    python3 experiments/s35/r1132_khrap.py | diff - experiments/s35/r1132_out.txt     identical (0.3 s)
    python3 experiments/s35/r1131_kwfool.py | diff - experiments/s35/r1131_out.txt    identical (2.7 s)

Limits of the tests: the SK test uses full A, B only and functions with few leaves (the bound never exceeds the cap, so
larger functions satisfy it trivially); the EMB test covers N <= 3, s <= 3.

### Verdict

Second AI audit: gap repaired (Lemma EMB / R261: balancing step false, repaired with k = s + 2N + 1; range paragraph
repaired to C(k,2) + N(k-4) <= e < t). Lemma SK and the cap: second AI audit: no gap found. Two MINOR.

### For a later pass

Whether later rounds quote R261 with "k = s' + 1, s' <= s + N" (registry row and FAILED_APPROACHES use that wording);
an EMB test with larger s; the literature paragraph.
