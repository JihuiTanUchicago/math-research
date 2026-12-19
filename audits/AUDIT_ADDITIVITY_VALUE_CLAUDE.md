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

## Pass 2, 2026-12-19 (audit run 300)

Audited file: blob de31d0ece6 (the file with the auditor revision of run 39; no research change since pass 1).
27 lines of the note re-read; angle of this pass: the parameters and citations the note relies on, read against
the registry and FAILED_APPROACHES.md.

- "t = Theta(m)" for the instances of R007 and R082. For R007 this is the registry statement t <= 86 m. For R082
  the size of t depends on the anchor (R080); the audit of LOWER_BOUND_PROGRAM_CLAUDE_01.md (slice 26c-18c) notes
  that with the disjoint-block anchor of R086 / R087 the budget is quadratic in m. Whether t is linear for R082
  itself was NOT checked in this pass. MINOR: the conclusion of G2 does not depend on it (under additivity the
  ratio (t + 1) / t is unchanged by direct sums whatever the size of t).
- F028 (FAILED_APPROACHES.md, round 476) says what the note quotes (a linear form can touch all s blocks; passing
  to per-block subspaces costs codimension up to s). It also names "additivity of S_{2,2} on disjoint sums" as one
  of two possible ways out, while the note argues that additivity does not enter because R007 / R082 are not
  direct sums. The two texts are consistent: F028 concerns a hypothetical block-free or blockwise reformulation,
  the note the instances as they are. OK.
- R084, R085: registry rows agree with the quotation; both were audited in slice 26c-18c (no gap found, R085 is a
  reduction to an open statement).
- No test (nothing to test). Opinions and probabilities are not auditable.

Verdict: second AI audit, pass 2: no gap found (strategy note without lemmas). One MINOR remark, recorded here
only; the proof file was not changed.
