# Audit of proofs/AVG_NEGATION_CLAUDE.md

## Pass 1: 2026-12-06 (run 63)

Audited: blob 05f20e47f3 (commit b61a7a1), whole file (23 lines; round 1134: Lemma AV, obstacle paragraph).
Not audited: O'Donnell-Wimmer (FOCS 2009) and Rossman's transfer theorem, both quoted; no numerical test (the lemma is
a two-line consequence of the quoted theorem).

### Findings

- Lemma AV: OK given the quoted theorem. MINOR: the class must contain constants and monotone majorities (true for
  polynomial size and logarithmic depth); stated only in the proof. For smaller classes the limit moves (to about
  log2 n / log2 c with constants and dictators only, by KKL).
- Arithmetic of the threshold for t: OK.
- Section 2: no claim; consistent with Lemma D0 as audited in run 62.

### Verdict

Second AI audit: no gap found (conditional on the cited theorem); one MINOR written into the proof file.

### For a later pass

Later rounds of item 54 will extend this file; the exact statement of O'Donnell-Wimmer (which net functions, agreement
or correlation) should be read by someone with access.

## Pass 2: 2026-12-06 (run 64)

Audited: blob ac477968b3 (commit 70d35d3), Sections 3 to 7 (rounds 1135 to 1139: Lemmas AV2, AV3, AV4, C1135, expected
bias computations, closing note), read completely. Not audited: Rossman's transfer lemma, p-biased KKL/Talagrand,
O'Donnell's amplification and its 1/k barrier, Healy-Vadhan-Viola (all quoted); Monte Carlo entries other than the two
below; Tribes(32,5).

### Findings

- Lemma AV2: OK given Rossman's lemma; arithmetic of the threshold checked.
- Lemma AV3: OK. MINOR: first sentence of the statement breaks off; the proved statement is sum_i Cov(f, x_i) >= Var(f).
- Lemma AV4: OK. The exact cap is t < log2(n + 1) - 1 (slightly better than the stated t <= log2 n).
- Refinement (p-biased): derivation from the quoted inequality OK; the inequality itself not checked.
- Open problem C1135, Sections 5 to 7: no proof claims. Numbers: three exact values reproduced to five digits, two
  Monte Carlo values agree with exact values within the stated error.

### Tests

    python3 audits/scripts/audit_r1135_r1141_avg_regions.py av
    av: 3000 random (f, mu): Cov = p(1-p)Inf, sum Cov >= Var, agreement identity, influence bound: all hold; min (sum Cov)/Var = 1
    python3 audits/scripts/audit_r1135_r1141_avg_regions.py eb        (5 s)
    eb: Tribes(4,2) gamma=0.10: p=0.3989 eta=0.43037 (file: 0.43037)
    eb: Tribes(8,3) gamma=0.10: p=0.4362 eta=0.40803 (file: 0.40803)
    eb: Tribes(16,4) gamma=0.10: p=0.4538 eta=0.38856 (file: 0.38856)
    eb: Tribes(8,10) gamma=0.05: p=0.7797 eta=0.44863 (file: 0.44750)
    eb: Tribes(16,8) gamma=0.60: p=0.6736 eta=0.12933 (file: 0.12950)

### Verdict

Second AI audit: no gap found (AV2 conditional on the cited lemma); notes written into the proof file
('Auditor revision (run 64)').

### For a later pass

Read Rossman's lemma (is it stated for every product distribution, same size and depth, loss exactly 2^(t+1) - 1, and
for agreement with unbalanced monotone circuits, as AV4 uses it?). Item 54 is closed, so the file should not grow.

