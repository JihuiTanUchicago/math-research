# Audit of proofs/HARDNESS_MAGNIFICATION_THREE_QUOTIENT_GENERIC_LIFT_RECONSTRUCTION_CHATGPT.md

## Pass 1 (2026-12-14, run 232, second AI audit)
Audited file: blob ab857211d4, repository HEAD c702530 (last commit of the file: b90872f). Scope: the whole file (140 lines, ChatGPT round 66), read line by line. Audited as proofs and rederived by hand: Section 2 (Lemmas A, B), Section 3 (Lemma C and the two-space remark), Section 4 (reference point), Section 5 (Theorem D, all four steps, size and degree paragraph, geometric paragraph), Section 6 (Corollaries E, F). NOT audited: Section 1 (literature; no paper opened), Section 7 (conditional on round 65 Theorem F; round 65 has no audit file), Section 8 as a record of runs (no code in the repository). Sections 9 (table, decision) checked for consistency with the text only.

Findings by statement:
- Lemma A: OK. The (3,1) part of sum over pairs A_(2i-1) A_(2i) is sum_i a_(pi(i)) b_i = sum_(i,j) (a_(pi(i)) x_j) (x) y_(i,j); the flattening has image in W; rank rp under the two independence conditions. The consequence drawn after the lemma (observed rank rp forces rank r and W = image) is correct for every lift, see MINOR 1; W depends only on U.
- Lemma B: OK. (2,2) part = sum_i a_i c_(pi(i)) + sum over pairs b_(2i-1) b_(2i); the Y-parts of the second sum lie in W ^ W and die in Lambda^2(V/Z); pi_2(A_i) = pi_2(c_i) because pi_Z kills X. S_Z = U + Z ^ V: OK (ker Lambda^2 pi_Z = Z ^ V).
- Lemma C: OK. u_1 = u_2 = u_3 by injectivity on U; the three kernels are coordinate subspaces in a basis adapted to the direct sum, and no pair meets three disjoint blocks. Two-space remark: OK (Z_1 ^ Z_2 survives; confirmed, T2).
- Section 4: OK. n = 3p + 3rp + 2r = 12r^2 + 14r. For the split X_l the mixed support is W_l (dimension rp); Phi injective (multidegrees over the r blocks are distinct: (3 in block i) and (2 in block i, 1 in block k)); projected A_i independent (other splits and H pairs survive); Z_l in direct sum; quotient by the total sum injective on U (H pairs); mu injective on Lambda^2 U (products of two distinct H pairs are distinct monomials after setting the other variables to zero, which is an algebra map).
- Theorem D, step 1: OK. Columns of the flattening are linear in Q; the projection along W_l(Q) onto the coordinates outside X_l and outside the pivot rows needs the inverse of the pivot minor.
- Theorem D, step 2: OK. Kernel of B_l(Q) on images is U + Z_l ^ V.
- Theorem D, step 3: OK. Rank e - r at Q0 by Lemma C; elsewhere rank >= e - r by the fixed minor and the kernel contains U of dimension r. MINOR 2.
- Theorem D, step 4: OK. Uniqueness: MINOR 1 (complete chain written in the auditor revision).
- Size, degrees: OK. Constant number of stages, each an inverse of a matrix of polynomial size with entries of polynomial degree. MINOR 3 (division-free determinant instead of fixed-pivot elimination).
- Geometric paragraph: OK. X_t irreducible (image of the paired-product parametrization, which is onto X_t by the alternating normal form), Y_t irreducible, O nonempty open hence dense; identity mu(T(Q)) = Q extends from the dense set of images in O to O. MINOR 4.
- Corollary E: OK. The formula is defined on the ambient chart (MINOR 2); its output has rank <= r; YES is certified by mu(T) = Q; if a lift of rank <= r exists on the chart, MINOR 1 shows the formula returns it. Over a finite field the output is defined over the field itself.
- Corollary F: OK (Schwartz-Zippel for the product of the fixed minors composed with the degree-two parametrization; nonzero at the factors of Q0). The degree D is polynomial; no explicit value is claimed.
- Section 7: conditional on round 65 (not audited). The dimension sequence n(t) = 48t^2 + 28t satisfies the hypothesis n(t) >= 12t of round 65 Theorem F as stated there.
- Section 9 table: consistent with the text. 'VNP-hard coefficient vs easy generic inverse' is conditional on round 65 AND on VP != VNP over F2.

MINOR list (all recorded in the auditor revision of the file; no statement changed):
1. Uniqueness chain to be read for an arbitrary lift T' (the note says 'the true lift' before uniqueness is established).
2. N_i defined on the whole ambient chart as kernel of the selected rows.
3. Division-free determinant and adjugate (Samuelson-Berkowitz) rather than fixed-pivot elimination.
4. Density of images in O and closedness of mu(T(Q)) = Q spelled out.
5. Section 4 arithmetic and claims confirmed (no change).
6. Section 7 conditional on round 65, unaudited.
7. Section 8: 913 reproduced; perturbed runs not reproducible; fixed chart and the full r = 4 reconstruction, both untested in the note, now tested.

Tests: python3 audits/scripts/audit_three_quotient_lift_pass1.py (default seed 66; 7 s; also run with seed 7; ALL PASS). Output summary (seed 66):
- T1 Lemma A and Lemma B containments on 300 random inputs of rank <= r (n = 11..14, p = 3, 4, r = 2, 4, lower rank with zero padding included; W computed from the planted factors): 0 failures.
- T2 Lemma C on 200 random configurations (random basis of F2^n, n = 7..9, dim Z_i in {1, 2}, dim U = 2, 3, U = lifts of independent elements of the quotient plus random kernel parts): triple intersection equals U in all; with two spaces the intersection has dimension dim U + dim Z_1 dim Z_2 in all.
- T3 Phi has rank rp at the reference a_i for r = 2, 4, 6. Reference point: r = 2, n = 76: 31 monomials per factor, 913 quartic monomials (the note's figure), local ranks (16, 2) in the three splits, mu injective on Lambda^2 U; r = 4, n = 248: 55 monomials per factor, 5906 quartic monomials, local ranks (64, 4), six products independent.
- T4 Theorem D with ONE FIXED CHART: all pivot columns and rows of stages 1 to 4 chosen once at Q0 (stage 3: a minor of size e - r = 2848 for r = 2, 30624 for r = 4), then the same selections used on perturbed inputs (k random pair toggles per factor); failure of a fixed minor is reported, never repaired by another pivot. r = 2: k = 1, 2, 4, 7: 6, 6, 6, 4 of 6 in the fixed chart; k = 20: 2 of 3; planted lift recovered (as an element of Lambda^2 E, compared with the planted T) in all 24; the three instances outside the chart have mixed rank 15 or 14 < 16 in one split (so they are outside every chart, also with adaptive pivots). r = 4 (full intersection and lift solve, binom(4,2) = 6 unknown coefficients): k = 1, 3, 6, 15: 12 of 12 in the fixed chart, planted lift recovered in all. Seed 7: r = 2: 26 of 27 in the chart.
- T5 Corollary E on Q0 + one random quartic monomial (12 inputs, r = 2): all 12 on the fixed chart, formula output fails mu(T) = Q in all 12 (answer NO). The correctness of NO is not checked independently (it rests on MINOR 1).
Caveats: F2 only; r <= 4; perturbations are small and start from the reference point, so the test says nothing about how large the chart is (the note does not claim anything there); the size and degree statements and Corollary F are hand checks only; no circuit was built.

Verdict: second AI audit: no gap found. Theorem D and Corollaries E, F: unconditional (elementary linear algebra and one explicit witness). Section 7: conditional on round 65, not audited. Seven MINOR. Not PROVEN: AI audit only. What a human expert should look at: nothing delicate was found in this note; the points worth five minutes are the uniqueness chain (MINOR 1) and the density step (MINOR 4). The paragraph of round 68 Section 3 that quotes this chart (row 31j) now rests on an AI-audited statement.
A later pass should look at: round 65 (source of Section 7); a NO instance on the chart verified by an independent method; the circuit actually written out for r = 2 with a division-free determinant.
