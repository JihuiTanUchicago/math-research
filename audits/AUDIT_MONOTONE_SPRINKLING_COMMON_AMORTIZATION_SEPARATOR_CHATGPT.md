# Audit of proofs/MONOTONE_SPRINKLING_COMMON_AMORTIZATION_SEPARATOR_CHATGPT.md

## Pass 1 (2026-12-15, run 253, second AI audit)

Audited file: blob aba0f43fac, repository HEAD 61997e0 (last commit of the file: 151380e). Scope: the whole
file (126 lines, ChatGPT round 26), read line by line. Audited step by step: Section 1, Section 2 (2a
packing, 2b boundary truth tables and reconstruction, 2c), Section 3 (centroid bag, recursion, bound on b),
Section 4 (negative control), Section 5 (telescoping criterion, Lemma (a), (b), the constant 13/16),
Section 6 (hybrid schedule, the values 1/r, 3/(8r), 5/(8r), the switching terms). Interface: bound (1) is
theorem (2) of round 23, audited earlier in this run (row 31ax): same statement (any monotone h, blocks of
size <= t, K_j = number of cofactors).
NOT audited: the paragraph "A scalar approximant for this subclass is immediate" of Section 3 against the
exact statement of the requested lemma in round 25 (read only); round-25 Eq. (5), which Section 6 cites
(the numbers of Section 6 were recomputed directly instead); the density integral of round 24 used in the
first paragraph of Section 5 (audited in run 252 through round 29 (1)); Section 7 and the literature.

Verdict: second AI audit: no gap found. Conditional only on the matrix hypotheses (supplied by round 23,
Section 4) and on round 23, theorem (2). No GAP, no ERROR, five MINOR.

Findings.

- Section 2a: OK. Next-fit: two consecutive closed bins weigh more than t together, so at most 2r/t + 1
  bins (test T2). Separator inputs are singleton blocks; the blocks partition the inputs.
- Section 2b: OK. With the outputs of S cut, a gate outside V and S has all its predecessors in its own
  component or in S, so it is a function of z once x_out is fixed; a gate of V is a function of (x_B, z).
  Reconstruction: the cut-circuit value of a predecessor of a separator gate v depends only on boundary
  bits of ancestors of v, all earlier in the topological order, so it can be read from the table with any
  completion of the later bits (MINOR 1: the completion is not mentioned). At most two tables per separator
  gate, one constant per separator input, one for the output: (2b+1) tables of 2^b bits. Test T1 implements
  the reconstruction literally on 400 random (DAG, S, V) and compares with the circuit for every outside
  assignment and local input; equal tables give equal cofactors; without the predecessor tables the cofactor
  is not determined (829 failures of the control).
- Section 2c: OK. sum_j log_2(K_j + 1) <= (2r/t + 1)((2b+1) 2^b + 1) + 2b (MINOR 2: explicit form).
- Section 3: OK. Centroid bag: a remaining component lies in the bags of one side, its weight is at most the
  weight assigned to that side (test T3, 300 partial 2-trees). Recursion: fewer than r/t components exceed
  t at each level, ceil(log_2(r/t)) + 1 levels; components of G minus the union of the bags are contained in
  the components produced by the recursion (MINOR 3). b <= (kappa+1) ceil(r/t)(ceil(log_2(r/t)) + 1).
- Section 4: OK. At x = 0 all encoders vanish; after flipping x_A the encoder vector is the indicator of A
  and the only middle set inside A is A. Test T4 (b = 2, 3, 4, all y).
- Section 5, criterion: OK. Positive part of (h_j(X) - h_(j-1)(X)) - (h_j(Y) - h_(j-1)(Y)) is at most
  h_j(X) - h_(j-1)(X); telescoping (test T5).
- Section 5, Lemma: OK. L_j >= min(beta, rho) r up to rounding; means L_j p/2 >= L_j/8 selected and
  >= 3 L_j/4 absent; gamma = min(beta, rho)/256 gives 2 gamma r = L_j/128 at most. (a): a_j <= gamma r,
  b_j <= gamma r + w - 1 <= 2 gamma r. (b): b_j <= a_j + w - 1 < |B_j| - gamma r <= |v cap B_j|; the
  argument is direct, the word "contradiction" is not needed (MINOR 4). The lemma needs w <= gamma r and
  strips in the sense of round 24. Test T5 checks the deterministic core on 300 strip compositions.
  E[x_i(X)] = (1 - 1/r) 3/16 exactly (test T6); needs t >= 2.
- Section 6: OK. Outputs alternate (test T6, L = 2, 3, 4; L >= 2 is needed for the context Q).
  d0(x_i) = 1/r, d0(x_i AND x_j) = 3/(8r), switching probabilities 13/(16r) and 3/(16r), expected loss
  -5/(8r): all exact on the toy matrix (test T6), computed without round 25 (MINOR 5: needs t >= 2 only).

Tests. Command: python3 audits/scripts/audit_common_amortization_separator_pass1.py (3 s). Output:

    T1 ok: boundary tables determine the cofactor on 400 random (DAG, S, V); control without predecessor tables fails 829 times
    T2 ok: next-fit packing uses at most 2 r / t + 1 bins (20000 random instances)
    T3 ok: centroid bag leaves components of at most half the input weight (300 partial 2-trees)
    T4 ok: Section 4 example, all 2^m pivotal sets at x = 0 for b = 2, 3, 4
    T5 ok: positive-part telescoping; deterministic core of Lemma (a), (b) on 300 strip compositions (9330 and 396631 typical points checked)
    T6 ok: E x_i(X), d0(x_i) = 1/r, d0(x_i x_j) = 3/(8r), switching probabilities, loss -5/(8r), hybrid outputs
    ALL TESTS PASSED

A later pass should look at: the scalar-approximant paragraph of Section 3 against round 25, Section 1;
an end-to-end numerical instance of (2) (a circuit with a small separator on a matrix with t >= 3, exact
d0 against the bound with explicit constants).
