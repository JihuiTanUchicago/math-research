# Audit of proofs/CLIQUE_NEGATION_LIMITED_CLAUDE.md

## Pass 1: 2026-12-06 (run 61)

Audited: blob 83a5c2e764 (commit 4ff087a = HEAD), before the auditor revision. Scope: whole file (Sections 1 to 5,
rounds 1117 to 1120: halving reduction, R255, literature paragraph, dichotomy lemma, Lemma S, Lemma T, F143, F144), read
line by line. Not audited: the Lean formalisation in pequalnp; the cited papers (Alon-Boppana, Fischer, Amano-Maruoka,
Jukna, arXiv 2612.00464), which the auditor could not read; hence nothing is said here about novelty.

### Findings

- Section 1 (halving reduction): OK. Rederived without the text: B monotone (first NOT gate); C = f_1 on {B = 1},
  C = f_0 on {B = 0}; Case A: x >= h gives B(x) = 1, no cross pairs and h k-free give CLIQUE(x) = clique inside V \ S
  (needs k >= 2); Case B: the two sub-cases of a non-k-free graph. The dichotomy is exhaustive. Iteration: one extra
  gate per step, ceil(v/2) cut to floor(v/2), iterated floors = floor(m/2^T). Because the claim is far stronger than
  the bounds the file quotes from the literature, the auditor looked specifically for a hidden use of the circuit
  structure (fan-out of NOT gates, later NOT gates after restriction, the size of f_1 AND B): none found.
- Section 2 (R255): OK given Alon-Boppana in the quoted range. MINOR: with k = (log m)^3 the condition
  k <= (m'/log m')^(2/3)/4 gives log2 m' = 4.5 log2 log2 m + log2 log2 log2 m + O(1) (numerically the excess over
  4.5 log2 log2 m grows from 7.7 to 9.0 for log2 m from 16 to 4096), so "- O(1)" is "- log2 log2 log2 m - O(1)".
  The second statement (k = m^(2 eps/3)) is OK.
- Section 3: the re-derivation is OK; the factor computation min((m-s)^2, s^2)/2 is OK. Literature: not audited.
- Section 4 (general dichotomy lemma): OK (B(h, y) >= B(h, 0) by monotonicity; both parts of D checked). The 'Edge
  splits' paragraph is a heuristic and is corrected by the last paragraph of Section 5; no theorem depends on it.
- Section 5, Lemma S: OK (both directions; uses edge-disjointness to get (h u y) n G1 = h). Lemma T (a), (b): OK
  (k >= 2 in (b)). Consequence (u_{j+1} <= (u_j + 1)/2, so u_t <= m/2^t + 1): OK under its hypothesis. The sentence on
  graded families is unproved (noted in the proof file).

### Tests

    python3 audits/scripts/audit_r1114_r1120_formula_negation.py halve
      (v,k,|S|) = (5,3,2): caseA 20, caseB 180, failures 0; (6,3,3): 51 / 149 / 0; (6,4,3): 51 / 149 / 0; (5,2,2): 0 / 200 / 0
      (random monotone B, f_0 and f_1 arbitrary off their forced regions, random choice of h; independent of
      experiments/s33/r1117_halving.py, which was read but not reused)
    python3 audits/scripts/audit_r1114_r1120_formula_negation.py lemS     # 238 random edge-disjoint pairs, agreement 238, separated 94
    python3 audits/scripts/audit_r1114_r1120_formula_negation.py params   # the log log log term

### Verdict

Second AI audit: no gap found (R255 conditional on the cited Alon-Boppana theorem); one MINOR (lower-order term).

### For a later pass

R255 is short and its consequence is strong ((1/2) log2 n - O(log log n) NOT gates for Clique, against (1/6) log log m
quoted from the literature). Two AI passes of the same family agree on the argument. [Run 61, after the owner's reply: the owner does not want
referrals to a human expert; gaps are to be repaired directly by the auditor. What remains unverified is the literature
status only: the cited papers could not be read.] A circuit-level test (actual small circuits with NOT gates,
not only the function-level case analysis) would be a different angle.
