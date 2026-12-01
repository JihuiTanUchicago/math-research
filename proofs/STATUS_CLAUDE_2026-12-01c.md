# Status of the Claude session's work, 2026-12-01 (rounds 500-526)

Continues proofs/STATUS_CLAUDE_2026-12-01b.md. All statuses PENDING AUDIT.

## 1. New results

| id | statement | evidence | solver use |
|---|---|---|---|
| R091 | \(s(T_1\oplus T_2)=4\) for the two strength-2 orbits A, B of \(\Lambda^3\mathbb F_2^6\) (a-strength, additivity 2+2) | rounds 492-512; ranks 4, 5, 6 all excluded | SAT for rank-6 split killers (~2e4 calls); ranks 4, 5 linear tests only |
| R092 | slice strength \(S_{d-1,1}\) (\(d\ge3\)) and two-slice strength \(S_{d-2,1,1}\) (\(d\ge4\)) NP-hard over every field, NP-complete over finite fields | characteristic-free substitution lemma replacing the polarization step of Brand-Kaski-Wang (arXiv:2607.02241) | checks only |
| R093 | \(k\)-slice strength \(S_{d-k,1^k}\) NP-hard over every field for \(k=1,d\ge3\) and \(k\ge2,d\ge2k\) | copy and mirror constructions, antichain proofs | checks only |

Write-ups: papers/additivity_small_cases.tex (R088-R091), papers/slice_strength_all_fields.tex (R092-R093).

## 2. Errors and closed routes
- F031: integer sum instead of XOR in several helpers (rounds 488-509); fixed, all affected results re-run, no conclusion changed.
- F032: forced-quadric independence cannot hold on killers of dimension \(2s\) when \(\binom{n-2s}2<2s\); a general FO-based additivity lemma is not viable.
- F033: exact SAT for exterior strengths is limited to about 8 variables; robustness of actual hardness instances cannot be tested directly.

## 3. Direction decisions
- Round 517: additivity on direct sums does not amplify the \(t\) vs \(t+1\) gap and is not what full-strength hardness needs (proofs/ADDITIVITY_VALUE_CLAUDE.md).
- Round 519: full-strength hardness (G1) paused: the obstacle is global (a restricting form touches all blocks), per-block lemmas cannot suffice.
- Round 519-525: slice-type strengths over finite fields: R092, R093; Chow rank open.

## 4. Impact on P vs NP (honest)
None directly. The project now has NP-hardness over all fields for \(S_{2,2}\)-type (R082-R087) and slice-type (R092-R093) strengths. The
quantities that matter for circuit lower bounds (explicit polynomials of high strength or Chow rank) are untouched.

## 5. Next directions, ranked
1. Commutative Chow rank hardness for \(d=3\) (sum of products of three linear forms) over finite fields: natural open question adjacent to R093;
   P ~ 10 percent; no construction yet (shared factors break antichains).
2. Full strength (G1) with a block-free forcing layer: P ~ 5 percent.
3. Audit-oriented consolidation (one combined manuscript of R082-R087 and R092-R093): high certainty of usefulness, low novelty.
4. Gap amplification for strength: no candidate, P < 3 percent.
Decision: spend 2-3 rounds on (1); if no construction appears, switch to (3).
