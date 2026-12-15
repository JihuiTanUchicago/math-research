# Audit of proofs/HARDNESS_MAGNIFICATION_SPARSE_CRITICAL_PATH_ERROR_TRADEOFF_CHATGPT.md

## Pass 1 (2026-12-15, run 237, second AI audit)

Audited file: blob 63bad27d48, repository HEAD 64bf00d (last commit of the file: f6a522a). Scope: the whole file
(83 lines, ChatGPT round 38), read line by line. Audited as proofs and rederived by hand: Section 2 (completion of
size 2n + O(1), radius R version, sparsity count), Section 3 (Proposition (1), including the normalisation, the
count B <= g - n + 1, the critical-path partition, the charging step, the averaging), Section 4 (matching
circuit, both probability formulas, bound (3), gate count), Section 5 (parity variant, bound (4), odd n). Not
audited: Section 1 (statements quoted from Chen, Jin, Williams and Chen, Li, Yang; papers not opened; the two
remarks on diagonalisation and padding are informal and were only read), Section 6 (direction). The critical-path
lemma (CLY Lemma 4.8) is not taken from the source: the note gives its own argument, which was checked and tested.

Verdict: second AI audit: no gap found. No GAP, no ERROR, five MINOR (remarks; no statement changed). Sections 2
to 5 are elementary and self-contained.

Findings by statement:

- Section 2: OK. Weight <= 2 gives at most two ones among the five coordinates, H = 0, parity gives 0, 1, 0;
  weight >= n - 2 gives H = 1, AND gives 0, 0, 1. Radius R: majority of 2R + 1 coordinates is 0 on weight <= R and
  1 on weight >= n - R; the two balls are disjoint because 2R + 1 <= n; the recurrence costs 2 (2R + 1)(R + 1)
  gates. Count of positive labels <= (R + 1) n^R + 1. Test S2 (whole cube, n <= 13, R <= 6, recurrence at gate
  level).
- Section 3, normalisation: OK with one sentence added. MINOR 1: 'absorbing unary functions' cannot remove a
  negation placed at the output when its predecessor branches; one allows a free negation of the output instead.
  Every later step is invariant under complementing the output (essential inputs, XOR / XNOR are affine, AND /
  NAND are not), so nothing changes. After normalisation every gate has two different in-wires, E = 2g, the
  output has out-degree 0 and every other vertex out-degree >= 1, hence B <= E - (n + g - 1) = g - n + 1.
- Critical paths: OK. Two paths that share a vertex share all later vertices and stop at the same first branching
  vertex. c <= B + 1 <= g - n + 2 and p = sum C(l, 2) >= k - c give (2).
- Charging step: OK. For good i, j the restriction with the others 0 is XOR and with the others 1 is AND when
  both pair tests are rejected. Before the first common vertex v no vertex of either path branches, so every gate
  of path i before v has its second input independent of x_i and of x_j (a dependence on x_j would put that gate
  on path j, before v); the two predecessors of v are different, so v is a gate G fed by the two paths; after v
  the influence of both variables passes through the value of v. Hence the restriction is h(G(u(x_i), w(x_j)))
  with unary u, w, h depending on the restriction; they are bijections when the restriction depends on both
  variables, and bijections preserve the affine type of G. Tests S3a (16 gates), S3c (13407 pairs of inputs with
  meeting paths in 8500 random circuits: never both types; 353 pairs with disjoint paths show both types, so the
  test is not vacuous).
- Averaging: OK. With Z the event 'rejects zero and accepts all positives' (probability >= 1 - delta), pointwise
  G >= (2n - 2) 1_Z - u - v, because G >= g on Z and the right side is <= 0 off Z; E u <= n delta, E v <=
  n (n - 1) delta. Sum: (1). Layers 2 and n - 2 are disjoint for n >= 5. G >= n - 1 from E = 2g >= n + g - 1.
  Test S3b (619 sampled circuits on 5 and 6 inputs satisfying Z: inequality (2) always; the samples are far from
  tight, minimum slack 6, so this test is weak; the proof was checked by hand).
- Section 4: OK. Pr[|y| = 0] = (a - 1)!! (n - a - 1)!! / (n - 1)!! for even a, ratio (a + 1) / (n - a - 1), first
  decreasing then increasing, maximum 1 / (n - 1) at a = 2, n - 2. Pr[|y| = 1] = a (n - a)(a - 2)!! (n - a - 2)!! /
  (n - 1)!! for odd a, ratio (a + 2) / (n - a), maximum 3 / (n - 1) at a = 3, n - 3. For q >= 2 tokens the
  low branch needs one bucket: b^{1 - q}. Gates: k XOR, at most k OR, 3 per further bucket for 'some' and 'two',
  O(1) for H and the selection. MINOR 2 (remark): for even weight the event |y| = 1 is impossible and for odd
  weight |y| = 0 is impossible, so the two bounds are never added. MINOR 3 (remark): (3) is far from the exact
  value for small n (n = 10, b = 5: exact worst case 9/25, bound 8/15), because the terms with q >= 2 are bounded
  as if they had probability 1. Tests S4 (all perfect matchings, n = 6, 8, 10, exact), S5 (gate level: n + 3b + 3
  gates at most, 1.5 n + 3b + 3 with parity).
- Section 5: OK. Even q >= 2 is rejected by the parity bit; odd q >= 3 gives b^{-2}; b = ceil(sqrt n) gives
  3 / (n - 1) + 1 / n <= 4 / (n - 1). Odd n: every case of the list (w' = 0, 1, n - 2, n - 1, other) checked,
  including the case q = 0, a = 1, H = 0 (accepted, and inside the event 'at most one paired token'). MINOR 4
  (remark): for odd n the three coordinates of H must be matched coordinates, as the note says; n - 1 >= 6 is
  needed for the even estimates, that is n >= 7. Test S4 (n = 7, 9 exact).
- Summary table of Section 5 and Section 6: consistent with (1), (3), (4). MINOR 5 (wording): 'the exact
  completion theorem' of Section 6 is the completion of Section 2.

Tests: python3 audits/scripts/audit_sparse_critical_path_error_tradeoff_pass1.py (10 s), output (abridged):

    S2 completion correct on both balls for n = 6..13 and (n, R) = (7,3), (9,2), (10,4), (12,3), (13,6)
    S3a no binary gate yields both XOR (or XNOR) and AND (or NAND) after unary pre/post-processing: 16 gates checked
    S3b n=5: 548 sampled circuits; n=6: 71 sampled circuits; g >= 2n-2-u-v always; min slack 6
    S3c n=5: 8809 meeting pairs, never of both affine types (250 disjoint pairs show both); n=6: 4598 (103)
    S4 n=10 (945 matchings): b=2 1/2 <= 5/6; b=3 11/27 <= 2/3; b=5 9/25 <= 8/15; parity: b=2 1/2 <= 7/12; b=3 11/27 <= 4/9; b=4 3/8 <= 19/48
    S4 odd n=9: worst / bound: b=2 4/7 <= 13/14; b=3 31/63 <= 16/21; parity: b=2 4/7 <= 19/28; b=3 31/63 <= 34/63
    S5 n=10 b=3: 21 gates = n + 11; n=12 b=3 parity: 29 gates = 1.5n-1 + 12
    ALL TESTS PASSED

A later pass should: open CLY Section 4.3 and compare Corollary 4.11 with (1) at delta < 1 / (2 n^2); find a
tight family for (2) (a search over circuits of size 2n - 2 - u - v), since S3b does not come close.
