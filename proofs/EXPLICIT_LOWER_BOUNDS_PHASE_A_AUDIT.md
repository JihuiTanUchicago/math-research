# Cross-check of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_A.md by the Claude research session

Date: 2026-11-30 (round 329). File audited as of commit c094b01. AI
cross-check, not a human review. The literature section A was not checked
against the cited papers.

## Verdict

LB01 to LB04 and the two divided-power height computations: no gap found;
one MINOR omission in LB01. New computation: the two open n = 8 cases are
decided, sigma = 2 in both (see "New result").

## Findings

| Item | Finding |
|---|---|
| LB01 (sigma of the exterior image is at most the multiplicative complexity) | OK. MINOR: in the product step the case of a constant term of one operand (a = 0 or b = 0) is not mentioned; it is covered by the induction hypothesis, since then the other factor has degree d >= 2. |
| LB02 counting bound | OK. Subspace count, bivector count, monotonicity in j for 2t <= M, and the threshold c < (1 - sqrt(2/3))/4 (root of 2c^2 - c + 1/24) all check. |
| LB02 upper bound n^2/6 + O(n) | OK (pigeonhole on three blocks). |
| LB03, sigma <= R_{2,2} <= 6 sigma | OK. |
| LB03 flattening limits | OK: the contraction flattening of a product of two nondegenerate bivectors on disjoint blocks contains the isomorphism X* (x) Y* -> X (x) Y; binomial ratio at most 16 when 2k <= n - 4. |
| S4 | OK by R011. |
| LB04 identity and bound | OK: gamma_2 of a sum adds the pairwise products of the diagonal classes, which gives C_ij = h_ij + h_ii h_jj; rank C <= c and even. |
| XOR family, sigma = O(n) | OK: a 4-set with XOR zero has all three pairings monochromatic, otherwise none. |
| h_gamma(Q_xor) = n/4 for n = 2^h | OK: fixed points of the translation group; invariant partitions are coset partitions of 2-dimensional subspaces; their number (2^h - 1)(2^(h-1) - 1)/3 is odd. |
| h_gamma(Q_ap) = n/4 for n = 2^h | OK: the block through 0 of an invariant partition is the unique subgroup of order four, an arithmetic progression. |
| Table of section B | Not rerun, except: controls at n = 7 reproduced by an independent method (below). |

## New result (R032): sigma(Q_xor, 8) = sigma(Q_ap, 8) = 2

The table left both n = 8 cases at [2, 3]. A CNF encoding of
"sigma(Q) <= 2" (`experiments/a-strength/r329.py`; unknowns the 4 x 28
coefficients; one symmetry-breaking condition, valid because Sp(4, F_2) is
transitive on nonzero functionals) is satisfiable in both cases. The
models were verified by exterior multiplication
(`experiments/a-strength/r329b.py`). Witnesses in the file's convention
(bit i = i-th pair in lexicographic order):

- XOR, n = 8: (116690602, 102509886), (234830812, 200632710).
- cyclic AP, n = 8: (128498873, 159809254), (109395950, 94764980).

With h_gamma = 2 this gives sigma = 2 exactly; also sigma(Q_xor, 9) = 2
(same form). Controls: t = 1 at n = 7 is UNSAT for both families, in
agreement with the file's exhaustive enumeration; t = 2 at n = 7 and t = 3
at n = 8 are SAT.

Not decided within 120 s: t = 2 for AP n = 9 and XOR n = 10.

## Remark for the program

In every case decided so far (S4 all n; XOR and AP at n = 7 excepted)
sigma equals the divided-power height wherever that is at least 2; the
n = 7 gap (height 1, sigma 2) is the only separation seen. A candidate
family for superlinear strength must in particular separate from
h_gamma <= n/4, so small cases with sigma = h_gamma carry no evidence
either way.
