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

## Pass 2: 2026-12-20, run 307

- Audited blob: f9ad77c80a (the pass 1 text plus the auditor revision of run 49; the history of this clone starts at
  506e718, so the comparison with blob 07d9063778 is by line count only: 89 lines + 6 lines of auditor revision).
- Angle: remove the dependence of the deterministic part on cited small-bias constructions; interface with
  Proposition prop:fpt of papers/subrank_complexity.tex (blob 5aa5dd0c88, lines 59 to 64); R234 rederived without
  reading the proof first.
- Scope: whole file reread (95 lines). Checked as proofs: Theorem R234, the five corrections of the review paragraph,
  prop:fpt of the manuscript. Not checked: Chen-Ye (arXiv:2506.16132; the dichotomy of the plan of round 983, declared
  unchecked by the author and not used by any theorem here) and Yang (arXiv:2405.11699): both fetches failed in this
  run (no approval available in an unattended session). AGHP and AMN not read (no longer needed, see below).
  experiments/s26 and REVIEW_R234_AGENT.md not read.
- Script: audits/scripts/audit_r234_pass2.py.

### Findings

R234 rederived: for A_2*, ..., A_d* fixed, A_1 -> (A_1 x A_2* x ...)T is linear in A_1, the fibre over <k> is an
affine subspace containing A_1*, row by row a_i M_1 = (row i of the flattening of <k>), codimension k rank M_1 <= k^d.
Any A_1 in it gives a witness (A_1, A_2*, ..., A_d*), so the next fibre is nonempty. After d - 1 steps the last factor
is a linear system (diagonal vectors independent modulo the off-diagonal span). OK, as in pass 1.

Derandomisation: OK. MINOR (dependence on citations, now removed). The file and the manuscript rely on explicit
eps-biased sets over F_p from AGHP (p = 2) and AMN (general p), with a remark that the bias notion of AMN differs by a
factor at most q. Neither statement was checked in pass 1 or by the internal review. A self-contained family is now
recorded in the proof file (auditor revision of run 307): D = {(Tr(y x^i))_{i < m} : x, y in F_{q^l}} has bias at most
(m - 1)/q^l, by counting roots of P_a = sum a_i X^i and using that y -> Tr(y c) is onto F_q for c != 0. It works
directly over F_q (no identification of F_q^m with F_p^{sm} is needed) and gives |D| < q^2 m^2/eps^2, hence the stated
running time q^{O(d k^d)} (kn)^{O(d)} with explicit exponent 2(d - 1) of kn in the number of candidates.

prop:fpt of the manuscript against this file: same statement (time q^{O(d r^d)} (rn)^{O(d)}), same proof. The
manuscript writes the deviation bound as eps (weaker than (1 - q^{-c}) eps, correct), and takes eps = q^{-r^d}/2, for
which q^{-c} - eps > 0 for every c <= r^d. OK. The manuscript still cites AGHP and AMN for the family; with the lemma
above the citation is a pointer, not a dependency. No change made to the manuscript (a one-line proof of the family
could be added by the author; suggestion only).

Plan of round 983 (not a theorem): the implication "Q(T) < k implies slice rank <= f(k)" is attributed to Chen-Ye and
remains unverified. Nothing in R234 or R235 uses it.

### Tests

```
$ python3 audits/scripts/audit_r234_pass2.py bias
F_2, l = 4, m = 5: |D| = 256, exact maximal bias = 0.250000, bound (m - 1)/p^l = 0.250000, ok: True
F_2, l = 5, m = 6: |D| = 1024, exact maximal bias = 0.156250, bound (m - 1)/p^l = 0.156250, ok: True
F_2, l = 6, m = 6: |D| = 4096, exact maximal bias = 0.078125, bound (m - 1)/p^l = 0.078125, ok: True
F_3, l = 2, m = 4: |D| = 81, exact maximal bias = 0.333333, bound (m - 1)/p^l = 0.333333, ok: True
F_3, l = 3, m = 4: |D| = 729, exact maximal bias = 0.111111, bound (m - 1)/p^l = 0.111111, ok: True
F_3, l = 4, m = 5: |D| = 6561, exact maximal bias = 0.049383, bound (m - 1)/p^l = 0.049383, ok: True
F_5, l = 2, m = 4: |D| = 625, exact maximal bias = 0.120000, bound (m - 1)/p^l = 0.120000, ok: True
$ python3 audits/scripts/audit_r234_pass2.py hit
F_2, m = 6, |D| = 4096, bias 0.07812, codimension 3: 1500 systems x all right-hand sides; least Pr = 0.10547 (> 0: True), max |Pr - p^-c| / ((1 - p^-c) eps) = 0.829
F_2, m = 6, |D| = 16384, bias 0.01562, codimension 4: 800 systems x all right-hand sides; least Pr = 0.06152 (> 0: True), max |Pr - p^-c| / ((1 - p^-c) eps) = 1.000
F_3, m = 5, |D| = 6561, bias 0.04938, codimension 2: 600 systems x all right-hand sides; least Pr = 0.09602 (> 0: True), max |Pr - p^-c| / ((1 - p^-c) eps) = 0.938
```
The bias is computed exactly over all nonzero a. In the second line of mode hit (l = 7, m = 6) the exact bias 2/128 is
below the bound 5/128. Limits: prime q only (the lemma for q = p^s is proved, not tested); no end-to-end run of the
deterministic algorithm (at k = 2, d = 3, n = 3 the fibres can be single points, so the family would have to be the
whole space; a meaningful run needs a support of about 2^24 points per factor).

### Verdict

Second AI audit: no gap found. One MINOR closed (dependence of the deterministic bound on unread citations replaced by
a proved lemma, appended to the proof file; no statement changed).

A later pass should: read Chen-Ye and Yang when a fetch is possible; test the family over F_4 or F_9.
