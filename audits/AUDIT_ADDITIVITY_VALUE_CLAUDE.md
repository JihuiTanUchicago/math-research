# Audit of proofs/ADDITIVITY_VALUE_CLAUDE.md

## Pass 1, 2026-12-05 (audit run 39)

Audited file: blob 31cc420bc8 (last modified by commit 8418793; repository HEAD 3781883). 27 lines, read completely.

### Scope

The file is a strategy note (round 517), not a proof file: it contains no lemma or theorem and no registry row
of its own. It makes three checkable statements.

### Findings

- G2 ("direct sums do not amplify the gap"). If strength were additive on direct sums, k disjoint copies of a YES
  instance (value t) have value kt and k copies of a NO instance (value >= t + 1) have value >= k(t + 1); the ratio
  is unchanged. OK. The sentence is conditional on additivity, which is not proved in general (R088 to R091 are small
  cases); without additivity only "<= kt" on the YES side is available, which does not change the conclusion.
- G1 (quotation of R084). The formula str_full(f) = min_a (a + min over codimension-a restrictions of S_{2,2})
  agrees with the registry row R084 and with proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md, round 474. R084 and R085
  themselves are not audited here (they belong to LOWER_BOUND_PROGRAM_CLAUDE_01.md, still in the queue). OK as a
  quotation.
- "R007/R082 are not direct sums": a description of the instances, consistent with the audited R007 file (shared
  variables). OK.
- The probabilities ("P(success) ~ 10 percent") are opinions of the author, not auditable.

### Tests

None (nothing to test).

### Verdict

Second AI audit: no gap found (the file contains no proof; its three factual statements are correct as quoted).
Nothing was changed in the file.
