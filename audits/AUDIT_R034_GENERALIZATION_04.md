# Audit of proofs/R034_GENERALIZATION_04.md (LB38, LB39)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 45

- Audited blob: 7e915fb20f (last commit touching the file: ce349e2; HEAD f14e734).
- Scope: the whole file, read line by line. Conventions used for the tests: T_a = sum_b y_b z_{a+b} w_{a+lambda b},
  Q_p^(lambda) = sum_a x_a T_a, tau_b shifts the labels of y, z, w by (b, b, lambda b) and fixes x; the criterion of R035
  (row a is available iff T_a lies in Tr(W F + W G), W the 3p-dimensional space of y, z, w variables) is taken from
  R034_GENERALIZATION_CLAUDE_01.md sections 1 to 4 (item 25b-1), not re-audited here.
- Script: audits/scripts/audit_r034_gen_02_03_04.py (standard library; 22 s). Output is quoted in
  audits/AUDIT_R034_GENERALIZATION_03.md.

### Findings

1. LB39 (exact strength p of any two rows of the harmonic code). OK. Expansion redone by hand: of the nine products
   of A_b B_b five vanish by a shared variable, the others are x_0 y_b z_b w_{2b}, x_1 y_{b-h} z_{b+h} w_{2b} (row 1 with
   b' = b - h, using 1 - h = h), x_0 x_1 y_b z_{b+h} and x_0 x_1 y_{b-h} z_b; the last two sums cancel after b -> b + h.
   Verified by multiplication for p = 3, 5, 7, 11, 13, 17 and, through the affine change of labels of the file, for
   every ordered pair of distinct rows (r, r + s). Lower bound p: Theorem M on one row (item 24b). The extension to the
   other harmonic parameters rests on the equivalence of codes confirmed by brute force in the audit of file 03.
2. LB38, classification of trace-zero G. OK. A cross monomial meeting F kills F; for the others, G_i F and G_j F lie
   in one orbit iff G_j F contains a second translate g^s F, s != 0, which is disjoint from F, so G_j = g^s F and
   G_i = g^{-s} F; over F2 the trace vanishes iff orbit vectors pair up. Number of incident monomials 4p - 2, number of
   pairs (p-1)/2. Counts recomputed from these two numbers: sizes 1 to 4 give 42, 866, 11690, 116245 (p = 11) and
   50, 1231, 19900, 237665 (p = 13); totals 128843, 258846; three orientations: 1163067. All as in the file.
   Normalized slopes lambda, 1/lambda, 1 - 1/lambda: 3, 4, 8 at p = 11 and 3, 9, 5 at p = 13. OK.
3. LB38, the exhaustive result itself ("none of the 1163067 records covers three rows"). NOT reproduced in this run
   (trace_exhaust.py was not executed; no independent enumeration written). It is a statement about a restricted model
   and the file says so. A later pass can do it with the Elim class of the audit script, using the label pruning.
4. Not checked: the 120000 randomized trials, the p = 5 discovery data (4392 seeds, 136, 200, 5120), the 32 three-row
   seed records, the solver UNKNOWN (not used in any proof).
5. Consequences (last paragraphs). OK: k = 4 gives 2p by two disjoint pairs; floor(k/2) p + (k mod 2) p in general;
   "no uniformly positive increment per row from k = 1" follows from sigma = p at k = 1 and k = 2; the caveat about
   c k p with c <= 1/2 is right.
6. Note, no change made: files 02, 03, 04 all carry "step 3" in the title.

### Verdict

Second AI audit: no gap found (LB39 fully verified; LB38: derivation and counts verified, the enumeration not
reproduced). No change to the proof file.

## Pass 2: 2026-12-19, run 302

- Audited blob: 7e915fb20f (file unchanged since pass 1; HEAD 0940aae).
- Scope: the whole file re-read line by line. New angle: the item left open by pass 1, an independent enumeration
  of the 1163067 records of LB38, written from the statement (the criterion of R035 as quoted in the registry:
  row a is covered iff T_a lies in Tr(W F) + Tr(W G)), without reading experiments/.../trace_exhaust.py.
  The criterion of R035 itself is taken from its own file and is not re-audited here.
- Script: audits/scripts/audit_lb38_pass2_enum.c (gcc -O2; all runs below together 3 s).

### Findings

1. LB38, classification of the trace-zero G. OK, now also by brute force: over ALL sets of at most 3 cross
   monomials (F excluded) the sets with Tr(FG) = 0 are exactly those of the class "incident monomials plus opposite
   pairs g^s F, g^-s F" (p = 5, lambda = 2, 3; p = 7, lambda = 3; no trace-zero set outside the class).
2. LB38, the exhaustive statement. REPRODUCED. For F = y0 z0 and lambda = 3, 4, 8 (p = 11), lambda = 3, 5, 9
   (p = 13): 128843 and 258846 records per parameter with the size counts of the file, 1163067 in total; number of
   covered rows is 1 for 128123 (resp. 257862) records and 2 for 720 (resp. 984) records; no record covers 3 rows.
3. LB38, the orientation sentence (three orientations of F correspond to the parameters lambda, 1/lambda,
   1 - 1/lambda with F = y0 z0). Not rederived by hand; instead tested directly: in the lambda = 3 code itself,
   F = y0 w0 and F = z0 w0 with their own incident monomials and opposite pairs give the same histograms
   (maximum 2). So the conclusion of LB38 does not depend on that normalization.
4. Controls. (i) Harmonic lambda = 2, p = 11, F = y0 z0: 140 records cover 3 rows, so the test does detect
   three-row seeds. (ii) p = 5: lambda = 2 gives 4392 seeds, 136 covering at least two rows, 32 covering three;
   lambda = 3 gives 4392 seeds, none covering three. These are the numbers of the "Discovery" and "p5 three-row"
   paragraphs and of results.txt, obtained here with independent code.
5. "Subset FG = 0 counts 124313 and 251175": OK (42 + 861 + 11480 + 111930 and 50 + 1225 + 19600 + 230300).
6. LB39 and the consequences: re-read, nothing new (pass 1 findings 1 and 5 stand). The relabelings to the other
   harmonic parameters are now verified by multiplication in audits/scripts/audit_two_row_compat_pass2.py (part C).
7. Still not checked: the 120000 randomized trials per prime, the 200 row pairs / 5120 linear systems, the residual
   statements of the p = 5 three-row paragraph ("none has a zero residual"), the solver UNKNOWN (not used).

### Tests

    $ gcc -O2 -o lb38 audits/scripts/audit_lb38_pass2_enum.c
    $ ./lb38 5 2 0 1 1 ; ./lb38 5 3 0 1 1 ; ./lb38 7 3 0 1 1
    brute force trace-zero sets of size 1,2,3: 18 155 852; class formula: 18 155 852; trace-zero sets outside the class: 0   (both p = 5 runs)
    brute force trace-zero sets of size 1,2,3: 26 328 2678; class formula: 26 328 2678; trace-zero sets outside the class: 0
    $ ./lb38 11 L 0 1 0   (L = 3, 4, 8: identical output)
    counts by size 1..4: 42 866 11690 116245 (total 128843)
    records by number of covered rows 0..6: 0 128123 720 0 0 0 0
    $ ./lb38 13 L 0 1 0   (L = 3, 5, 9: identical output)
    counts by size 1..4: 50 1231 19900 237665 (total 258846)
    records by number of covered rows 0..6: 0 257862 984 0 0 0 0
    $ ./lb38 11 3 0 2 0 ; ./lb38 11 3 1 2 0 ; ./lb38 13 3 0 2 0 ; ./lb38 13 3 1 2 0   (same histograms as above)
    $ ./lb38 11 2 0 1 0
    records by number of covered rows 0..6: 0 128263 440 140 0 0 0
    $ ./lb38 5 2 0 1 0
    counts by size 1..4: 18 155 852 3367 (total 4392)
    records by number of covered rows 0..6: 0 4256 104 32 0 0 0
    $ ./lb38 5 3 0 1 0
    records by number of covered rows 0..6: 0 4224 168 0 0 0 0

### Verdict

Second AI audit: no gap found (pass 2). The enumeration of LB38 is now reproduced independently; the statement
remains a statement about the restricted model (one monomial factor, at most four monomials in the other) and
rests on the criterion of R035. No change to the proof file.
