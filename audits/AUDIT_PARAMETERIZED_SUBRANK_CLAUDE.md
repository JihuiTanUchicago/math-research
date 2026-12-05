# Audit of proofs/PARAMETERIZED_SUBRANK_CLAUDE.md (R234)

Auditor: second AI session (same model family as the author; not an independent human review).

## Pass 1: 2026-12-05, run 49

- Audited blob: 07d9063778 before the auditor revision (last commit touching the file: 8088373; HEAD 02910f7).
- Scope: the whole file (89 lines) read line by line. Checked as proofs: the normal form and the reduction to KMW of
  round 984, Theorem R234 with its derandomisation and the five corrections of the review paragraph. Read as records:
  the question, the plan of round 983 (the dichotomy from Chen-Ye is declared unchecked by the author and is not used
  by R234), the remarks, the description of the experiment. Not read: experiments/s26, proofs/REVIEW_R234_AGENT.md.
  Not verified: the cited constructions of eps-biased sets (Alon-Goldreich-Hastad-Peralta; Azar-Motwani-Naor) and the
  arXiv numbers.
- Script: audits/scripts/audit_r231_r233_r234.py, mode r234 (also mode char for the witness characterisation).

### Findings

Round 984, normal form: OK (supp T inside the union of three coordinate slabs; Q <= slice rank <= s_1 + s_2 + s_3).
Case s_2 = s_3 = 0: OK; only the first s coordinates of the rows x_i matter, so q^{ks} choices of A. MINOR: with M_a of
size n_2 x n_3 the vectors are v_ij = N_i^T y_j, not N_i y_j (transposition; nothing depends on it).

R234, random completion: OK. For fixed A_2*, ..., A_d* the set S_1 is a nonempty affine subspace; row i of A_1 must
satisfy a_i M_1 = (target row), M_1 the n_1 x k^{d-1} flattening of (A_2* x ... x A_d*)T, so codim S_1 =
k rank M_1 <= k^d. The chain is valid because the next set is defined with the A_1 just drawn and contains A_2*; the
draws are independent, so the product bound q^{-(d-1)k^d} holds. Last factor by linear algebra: OK (witness
characterisation for d factors, same proof as for d = 3).

R234, derandomisation: OK. For M of full row rank c, 1[Mx = b] = q^{-c} sum_u chi(u (Mx - b)), and u M != 0 for
u != 0, which gives |Pr_D[Mx = b] - q^{-c}| <= (1 - q^{-c}) eps. For the deterministic algorithm only positivity is
needed, step by step: some support point A_1 lies in S_1; for that A_1 some support point lies in S_2(A_1); and so on.
The product of the d - 1 supports has size (k n q^{k^d})^{O(d)} = q^{O(d k^d)} (kn)^{O(d)}. The existence of
eps-biased sets of size poly(m, 1/eps) over F_q is taken from the literature (not checked); a weaker but
self-contained substitute is not needed for the FPT statement as long as that citation holds.

Remarks (1) to (4): OK as statements about the theorem (the comparison with R141 and with the paper's proposition was
not rechecked).

### Tests (python3 audits/scripts/audit_r231_r233_r234.py r234; under a second)

```
r234 bias bound over F_2: 600 systems, max ratio |Pr - q^-c| / ((1 - q^-c) eps) = 1.000 (<= 1)
r234 bias bound over F_3: 600 systems, max ratio |Pr - q^-c| / ((1 - q^-c) eps) = 0.990 (<= 1)
r234 step count F_2 n = 3: 40 planted witnesses, #A1 = 2^(2n - 2 rank M1) on all; least probability 0.015625 (bound 2^-8 = 0.00390625)
r234 step count F_2 n = 4: 12 planted witnesses, #A1 = 2^(2n - 2 rank M1) on all; least probability 0.00390625 (bound 2^-8 = 0.00390625)
r234 chain: 15 instances, second step nonempty affine (power of 2, density >= 2^-8), last factor by linear algebra agrees with search
```
The bias bound is tested for arbitrary distributions (random multisets with their exact maximal bias), over F_2 and
F_3 with complex characters; it is attained over F_2. The per-step bound q^{-k^d} is attained at n = 4, k = 2.
Not tested: an end-to-end run of the deterministic algorithm with an explicit eps-biased family.

### Verdict

Second AI audit: no gap found. One MINOR (transposition in the KMW paragraph), recorded as an auditor note in the proof
file; no statement changed. The deterministic bound depends on cited constructions of small-bias sets over F_q.

A later pass should: audit Proposition prop:fpt of papers/subrank_complexity.tex against this file; R235
(proofs/FPT_INFINITE_FIELDS_CLAUDE.md) is the companion over R and C.
