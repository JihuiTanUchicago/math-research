# Audit of proofs/HARDNESS_MAGNIFICATION_OBDD_STREAMING_JET_SKETCH_CHATGPT.md

## Pass 1 (2026-12-15, run 254, second AI audit)

Audited file: blob 259df79c63, repository HEAD ee38b44 (last commit of the file: bab1344). Scope: the whole
file (121 lines, ChatGPT round 52), read line by line. Audited step by step: Section 2 (Theorem A, the
affine control), Section 3 (Theorem B: Step 1 in full; Steps 2 and 3 as a reduction to the imported
theorems), Section 4 (Lemma C, Theorem D, the nonuniform point), Section 5 (Theorem E), Section 6
(Algorithms 1 and 2 and their bounds).
NOT audited: Section 1 (literature); the application of Theorem A to the occurrence-copy family (round 51
was not read; only "3-CNF and 2-CNF tables" is used); Section 7 (the author's checks were replaced by
independent ones, exact over Q); Section 8. Imported and not read: Shpilka-Volkovich Theorem 5.9 and
Proposition 2.4, Minahan-Volkovich Theorems 1 and 2. Theorem B is conditional on them in the form quoted in
Section 1; in particular on (i) every query of the Theorem 5.9 reconstruction being a point that differs
from the justifying point in at most 3 coordinates with values in a fixed set, and (ii) the hitting sets
existing over an extension of F_2 of polynomial size.

Verdict: second AI audit: no gap found. Theorems A, D, E, Lemma C and Section 6 are self-contained;
Theorem B conditional on the three imported statements. No GAP, no ERROR, six MINOR.

Findings.

- Theorem A: OK. A flag is cleared iff the clause is false at some positive address; survivors are the
  entailed clauses; f implies g and the promised clauses survive. Test T1 (120 random k-CNFs, f = 0,
  control: on parity every clause is cleared and g = 1).
- Affine control: OK (test T2).
- Theorem B, Step 1: OK. g(s, a) = c0 + c1 s + c2 a + c3 s a; if c3 = 1 it is (s + c2)(a + c1) + c0 +
  c1 c2, else it is affine: read-once in both cases, including the 6 degenerate gates. The polynomial of
  the formula is multilinear and agrees with the table on the cube, hence it is the multilinear extension
  used in Step 3. Test T3 (all 16 gates; 60 random width-2 OBDDs, cube and 240 points of GF(2^8)).
- Theorem B, Step 2: OK given the hitting set. partial_i f of a read-once formula is a product of
  variable-disjoint read-once formulas times a scalar, so it is a ROF/PROP in the sense needed, with
  coefficients in F_2 (MINOR 1: this is where the class of the hitting set matters; the note says it).
  deg (partial_i f)(gamma(t)) <= (n-1)(h-1), product over at most n variables has degree
  <= D = n(n-1)(h-1) < n^2 h, so D + 1 parameters suffice and |K| > n^2 h is enough.
- Theorem B, Step 3: OK conditionally. MINOR 2: "points a + u" should read "points equal to a outside a
  set of at most 3 coordinates, with values of the interpolation set on that set"; all such points are
  precomputed, so adaptivity of the imported algorithm inside this family is harmless. Verification on H2
  is sound: f and a syntactically checked candidate are PROPs, the difference is a sum of two PROPs.
- Lemma C: OK. Closure under coordinate derivations when V_j = V_(j+1) (product rule; partial_i D_I is
  D_(I + i) or 0), and the matrix [partial_I g_l(z)] over all I is the coefficient matrix times a
  unitriangular matrix (entry z^(J minus I) for I inside J). MINOR 3: characteristic zero is not used; the
  lemma holds over every field (test T4 includes GF(2^8) points for F_2 coefficients). Characteristic zero
  is only a convenience for the integer sampling in Theorem D. Sharp for r = 2 (g = (1, x_1)).
- Theorem D: OK. H_S = P C_S Q^T with P[I, A] = z^(A minus I) for I inside A inside S, so
  rank H_S(z) <= rank C_S at every z; the two applications of Lemma C (first over Q(z_S), then over
  Q(z_S)(z_(complement))) give rank >= q at the formal point. Minor of degree <= q n <= (w+1) n;
  Schwartz-Zippel and the union bound over 2^n cuts give 1/12 with R >= 12 2^n (w+1) n. MINOR 4: the
  quantity read from the sketch is min(rank H_S(z), w+1). Test T6: 2688 (table, cut) pairs, exact over Q,
  1140 of them with rank C_S > w+1; control z = 0.
- Jets as linear functions of T: OK (test T5). Bit length O(n log R) + n = O(n^2) for the uniform R.
- Nonuniform point: OK (count n! (w^(2w))^n 2^w, union over functions and cuts).
- Theorem E: OK. The G_(i,l) are in the row space (linear combinations of coefficient rows) and
  independent (the minor), hence a basis because r_i = rank C_(S_i) = rank H_(S_i)(z) on the good event
  (r_i <= w). Restriction of G_(i-1,l) to x_j = b lies in the row space at S_i; the right-hand side
  J_(I + J) + (b - z_j) J_(I + J + j) is exact because j is in neither I_(i-1,l) nor J_(i,h); orders
  <= 2w + 1. MINOR 5: A_i^b is an r_(i-1) x r_i matrix; at i = 0 the row is the empty set and a column J
  with J_J != 0 exists on the good event; the variable added at step i is pi(i). Test T7: 8704 Boolean
  evaluations exact, also in a second good order found by Algorithm 1; without the term (b - z_j) the
  reconstruction fails; no jet of order > 2w + 1 is read.
- Section 6: OK. Algorithm 2: T(k) <= 2 binom(k, floor(k/2)) T(ceil(k/2)) + poly, so T(n) <= 4^n poly(n)
  (MINOR 6: this recurrence is the precise form of the sentence about level factors). Test T8: 600 subset
  families, agreement with Algorithm 1, at most 0.273 * 4^n vertex tests.

Tests. Command: python3 audits/scripts/audit_obdd_streaming_jet_sketch_pass1.py (6 s). Output:

    T1 ok: Theorem A recovers 120 random k-CNFs (n = 6, k = 2, 3) and f = 0; control: on parity no clause survives
    T2 ok: affine hull from one positive address and an echelon basis of differences (200 random affine supports)
    T3 ok: 16 gates as affine images of a sum or product; 60 random width-2 OBDDs (n = 8) equal their read-once formula on the cube and at 240 points of GF(2^8) through the streaming formula
    T4 ok: Lemma C, rank r from derivatives of order <= r - 1 on 150 random families over Q; sharp for r = 2; characteristic 2 with a point in GF(2^8): 60 of 60
    T5 ok: streaming sign rule gives the jets J_I (20 tables, n = 6, 400 pairs (table, I))
    T6 ok: truncated ranks from the jet sketch equal min(rank C_S, w+1) on 2688 (table, cut) pairs, exact over Q (1140 of them with rank C_S > w+1); control z = 0 fails on all 64 cuts of x_1...x_6
    T7 ok: Theorem E reconstructs width-2 and width-3 OBDD tables (n = 7) exactly: 8704 Boolean evaluations, 34 reconstructions in a second good order, 14 zero tables detected; control without the (b - z_j) term fails 24 times; no jet of order > 2w+1 read
    T8 ok: Algorithm 2 agrees with Algorithm 1 on 600 subset families (n = 4..8) and returns valid orders; vertex tests at most 0.273 * 4^n
    ALL TESTS PASSED

A later pass should look at: the three imported statements (Shpilka-Volkovich 5.9 with its query set,
Minahan-Volkovich 1 and 2 over small fields); an implementation of Step 2 with a real hitting set; the
occurrence-copy family of round 51; Theorem D at n >= 10 with w = 3 where both sides are truncated.
