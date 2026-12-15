# Audit of proofs/HARDNESS_MAGNIFICATION_CORE_AUDIT_EXACT_BOOLEAN_SYNTHESIS_CHATGPT.md

## Pass 1 (2026-12-15, run 256, second AI audit)

Audited file: blob 46a4231fe0, repository HEAD 08d4c85 (last commit of the file: c702530). Scope: the whole
file (136 lines, ChatGPT round 61), read line by line. Audited step by step with tests: Section 4 (Theorem B,
exact two-layer synthesis formula (1)), Section 5 (Theorem C: the family F_d, identities (2), (3), (4), the
bound ceil(n/2), the d = 4 remarks and the "reproducible small check"), and the new observation of Section 3
(nonadaptive three-query verifier).
Audited by reasoning only, no test: Lemma A of Section 2 (Boolean-grid whitebox identity test).
NOT audited: Section 1 (literature; nothing opened); the six-point assessment of round 53 in Section 2 (it
judges proofs/HARDNESS_MAGNIFICATION_OBDD_DETERMINISTIC_BALANCED_MERGE_CHATGPT.md, which has no audit yet and
is the next file of row 31); the assessment of round 58 in Section 3 and of round 60 in the first paragraphs
of Section 4 (both rounds have their own audit files; this note's verdicts on them were not rechecked);
Section 6. The S4 searches mentioned at the end of Section 5 were not reproduced. The value "top-only cost
exactly 3" for d = 4 is quoted from round 60.

Verdict: second AI audit: no gap found. No GAP, no ERROR, six MINOR. The note's own "audit passed" verdicts on
rounds 53, 58, 60 are NOT confirmed by this pass (not in scope).

Findings.

- Section 2, Lemma A: OK by reasoning. One program: the span of reachable prefix rows is propagated exactly.
  c > 1: for an arbitrary prefix p of length i, both A_p and B_p equal the same combination of the residuals
  at the chosen basis prefixes (induction on i: restrict the expansion at p to x_(i+1) = b and substitute the
  recorded relations, which hold for A by construction and for B by the recursive tests); at full length the
  basis residuals are scalars compared directly. Each recursive test is a sum of c - 1 programs of width
  <= w(w+1) in their own orders. Recurrence T(c, w) <= O(n w) T(c-1, w(w+1)) + poly: polynomial for fixed
  c, w. Not implemented.
- Section 3, new observation: OK. The relation f(0,0) = A, f(1,A) = B, f(2,B) = C is total with a unique
  witness, the three addresses depend on the witness only, and the third component is the pointer value
  (V4). That the lower bound of round 58 then applies is a reduction to that round (not rechecked).
- Theorem B: OK. For u, v in H_W the class of uv modulo H_W is bilinear and vanishes for u = v (u^2 = u is in
  H_W), so m_W is defined on Lambda^2 H_W. Lower bound: the span of A and the first-layer outputs is A + W
  with W the span of their quadratic parts (each the wedge of the linear parts of the two inputs), dim W <=
  number of first-layer gates; the output is in H_W plus a sum of r products of pairs in H_W, a bivector of
  rank <= 2r. Upper bound: a basis of W from decomposables, one AND each; an alternating bivector of rank 2r
  is a sum of r simple wedges. Test V3 (n = 3): formula (1), computed by enumerating all 2,333,760 bivectors
  on the 16 spaces H_W with their ranks, equals a direct search over circuits of AND-depth <= 2 for all 256
  functions (16 of cost 0, 112 of cost 1, 128 of cost 2). MINOR 1, 2.
- Theorem C, construction: OK. A diag(x) A^T has diagonal y_i and off-diagonal z_ij. Cauchy-Binet holds in
  F_2[x]; the result is multilinear with coefficients det(A_S); the coefficient of a squarefree monomial of
  degree d in prod y_i is perm(A_S) = det(A_S). Test V1 (d = 2, 3, 4, 5; n = 3, 6, 10, 15): coefficients
  against determinants for every S, identity (2) at every Boolean point, ANF in (y,z) equal to the matching
  sum (3) (2, 4, 10, 26 monomials). MINOR 3.
- Theorem C, no constant Boolean difference: OK. a != 0: the part of degree d - 1 of D_v F is
  sum a_i prod_(k != i) y_k (the term top_(d-1) contributes degree <= d - 2), nonzero, and d - 1 >= 1.
  a = 0, b != 0: top_d is unchanged, top_(d-1) is linear in z, the part of degree d - 2 is
  sum b_ij prod_(k != i,j) y_k, nonzero, and d - 2 >= 1 exactly when d >= 3. Test V1: exhaustive over all
  nonzero directions for d = 3, 4, 5 (63, 1023, 32767 directions): none has a constant difference; controls:
  d = 2 has one (the direction z_12), and the product P has 2^(n-d) - 1.
- Theorem C, bound: OK. By induction on the gates, every AND output is a function of the linear parts (in
  the original inputs) of the 2M AND inputs; the output is affine plus such a function; if 2M < n a nonzero
  direction is killed by all of them. Test V2 (3000 random circuits, n = 7, M = 3).
- d = 4 remarks: OK. 125 quartic monomials; the only quartic monomial in (y,z) is y_1 y_2 y_3 y_4; mixed
  cubic rows [32, 16, 8, 4, 2, 1] with the first pair as lowest bit, rank 6 (V1). The side argument
  excluding two first-layer gates is correct with the details of MINOR 4.
- Limits stated in the text (F_d and P are different functions; bound n/2 only; nothing for d = 2): correct.

MINOR.

1. Theorem B: only "alternating" is used; the first-layer inputs may be affine (the quadratic part of a
   product is the wedge of the linear parts); a first-layer gate that is not used later still counts in
   dim W, which only raises the cost of that circuit.
2. Theorem B, test coverage: for n = 3 every quadratic is decomposable, so the restriction "W generated by
   decomposable quadratics" is not exercised by V3 (it first matters for n = 4, W = span(x1x2 + x3x4)).
3. Theorem C: the Cauchy-Binet step is an identity in the polynomial ring F_2[x] (no reduction is used: the
   squares det(A_S)^2 are scalars); the reduction z_ij^2 = z_ij is used only when the determinant is read as
   a Boolean function of (y,z). Both readings agree with the tables (V1).
4. Section 5, side argument for d = 4: it uses that both first-layer quadratic parts are decomposable (a
   wedge of two linear forms each, so the four forms span the y-space when the quartic part is
   y_1 y_2 y_3 y_4; for non-decomposable quadratics the support claim would be false: q_1 = y_1 y_2,
   q_2 = y_3 y_4 + y_1 z), and that a Boolean product of forms in the y_i contains no z, so the part of a
   second-layer product that is linear in z and quadratic in y lies in (z-space) tensor span(q_1, q_2).
5. Section 5, bitmask convention of the small check: the first pair (12) is the lowest bit; with it the rows
   are [32, 16, 8, 4, 2, 1] as stated.
6. Scope of the title: the "audit passed" statements for rounds 53, 58 and 60 are assessments by the same
   author of other files; the round-53 file is still unaudited in audits/.

Tests. Command: python3 audits/scripts/audit_core_audit_exact_boolean_synthesis_pass1.py (17 s). Output:

    V1 d = 2, n = 3: 3 monomials of degree d in F_d (all 3 coefficients = det(A_S)); F_d = det(A diag(x) A^T) on all 8 points; ANF in (y,z) = 2 matching monomials: True; nonzero directions with constant difference: 1 (control, the product P: 1); bound ceil(n/2) = 2 against d - 1 = 1
    V1 d = 3, n = 6: 16 monomials of degree d in F_d (all 20 coefficients = det(A_S)); F_d = det(A diag(x) A^T) on all 64 points; ANF in (y,z) = 4 matching monomials: True; nonzero directions with constant difference: 0 (control, the product P: 7); bound ceil(n/2) = 3 against d - 1 = 2
    V1 d = 4, n = 10: 125 monomials of degree d in F_d (all 210 coefficients = det(A_S)); F_d = det(A diag(x) A^T) on all 1024 points; ANF in (y,z) = 10 matching monomials: True; nonzero directions with constant difference: 0 (control, the product P: 63); bound ceil(n/2) = 5 against d - 1 = 3
       d = 4 data: 125 quartic monomials in x: True; only quartic monomial in (y,z): True; mixed cubic rows (y-pairs 12,13,14,23,24,34 against z-pairs 12,...,34, first pair = lowest bit): [32, 16, 8, 4, 2, 1], rank 6
    V1 d = 5, n = 15: 1296 monomials of degree d in F_d (all 3003 coefficients = det(A_S)); F_d = det(A diag(x) A^T) on all 32768 points; ANF in (y,z) = 26 matching monomials: True; nonzero directions with constant difference: 0 (control, the product P: None); bound ceil(n/2) = 8 against d - 1 = 4
    V2 normal form: 3000 random XOR-AND circuits with n = 7, M = 3 (2M < n): the direction killed by the 2M input linear forms always has a constant Boolean difference
    V3 Theorem B, n = 3: 16 subspaces W generated by decomposable quadratics, 2333760 bivectors T enumerated (all ranks even); formula (1) = direct search over circuits of AND-depth <= 2 for all 256 functions: True; cost histogram {0: 16, 1: 112, 2: 128}
    V4 Section 3: 20000 random oracles: the relation f(0,0) = A, f(1,A) = B, f(2,B) = C has exactly one witness, its queries depend on the witness only, and its third component is the pointer value
    ALL TESTS PASSED

What a later pass should look at: Theorem B for n = 4 (non-decomposable W, a quartic target; needs a smarter
enumeration than V3); an implementation of Lemma A (sum of two or three small ROABPs in different orders)
together with the audit of round 53; the exact AND count of F_3 (bound 3, n = 6) by search.
