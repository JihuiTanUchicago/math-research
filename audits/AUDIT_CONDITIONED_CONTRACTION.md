# Audit of proofs/CONDITIONED_CONTRACTION.md

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: git blob c3c3582fee; repository HEAD 6ce667d. Proof file not modified.
- Scope: whole file (73 lines) read line by line. No registry row. Not checked: the exponents quoted
  from the two ETH preprints (they are only compared, not used).
- Auditor: a Claude session of the same model family as the author.

### Findings

| Step | Check | Finding |
|---|---|---|
| Conditioning bound (n+m)^O(1) 2^(s+b) | 2^s branches; in each, at most n components, each enumerated in 2^b; components share no clause so counts multiply; free variables are singleton components with count 2; branches are disjoint. "Fixed clause width" is not needed. Implemented and compared with brute force on 300 random formulas, including empty S, S = all variables, free variables and branches with an empty clause (19a). | OK |
| Grid family, count | with z fixed, the clauses guarded by the satisfied literal disappear; the others are the R_i (or the C_j), on disjoint variable sets covering the grid; hence prod #R_i + prod #C_j. Which polarity "guarded by z" means does not matter. Tested q = 2, 3 against brute force (19b). | OK |
| Time 2^O(sqrt n) | s = 1, b = q (tested: residual components have exactly q variables). Finding z: n candidates, two residual formulas each. | OK |
| Treewidth >= q - 1 | grid edges are present because each neighbouring pair shares a clause; crosses are connected, pairwise intersecting, and a hitting set needs q cells (a smaller set misses a row and a column). Bramble order q gives treewidth >= q - 1. Tested q = 2, 3, 4 (19c). | OK |
| m = Theta(n) | at least q - 1 and at most O(q) clauses per row and per column. | OK |
| Comparison paragraph | compares upper bounds only and says so. | OK |

### Tests

`python3 audits/scripts/audit_counting_notes.py`:

    19a conditioning + component product = brute force count: 300 random formulas OK
    19b grid family q=2, q=3: count = prod #R_i + prod #C_j = brute force; residual components have exactly q variables
    19c crosses of the 2x2, 3x3, 4x4 grid: pairwise intersecting, least hitting set = q

### Verdict

second AI audit: no gap found.
