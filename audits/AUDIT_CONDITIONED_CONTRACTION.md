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

## Pass 2, 2026-12-18 (second AI audit, run 270; new angle: exact treewidth, selector search, internal consistency of the quoted exponents)

- Audited file revision: git blob c3c3582fee (unchanged since pass 1); repository HEAD f2c4c32.
- Scope: whole file, 73 lines, reread line by line; new program with no code from pass 1. The quoted
  exponents were compared with ETH_CONTRACTION_NOTE.md (inside the repository). The two preprints were NOT
  opened.
- Auditor: a Claude session of the same model family as the author; not the independent human review.

### Findings

| Step | Check in this pass | Finding |
|---|---|---|
| Conditioning bound | algorithm reimplemented (residual formula, union-find components, free variables as singletons, skipped branches) and compared with brute force on 200 random formulas with random S (19g). | OK |
| Grid family, count and b = q | both polarities of the guard, 0 to 2 extra nonneighbour clauses per line, q = 1, 2, 3 (q = 1 has no neighbouring pair; the formula still holds with local counts over the q declared variables): 96 formulas (19d). | OK |
| Finding the selector | for q = 2, 3 the test described in the note (every variable, both residual formulas) returns exactly z (19e). | OK |
| Treewidth >= q - 1 | bramble argument reread: correct. Exact values by subset dynamic programming: grid q, primal graph with selector q + 1, for q = 2, 3, 4 (19f). The bound of the note is true and not sharp. | MINOR (clarified in the proof file) |
| "fixed-density bounds quoted in the two ETH preprints have exponent O(n / sqrt(log n))" | ETH_CONTRACTION_NOTE.md supports this for the first preprint (O(s / sqrt(log s)), s = O(n) when m = O(n)); for the second it records only O_k(n log log n / sqrt(log n)) and no separate fixed-density statement. The comparison with O(sqrt n) is unaffected. | MINOR (annotated in the proof file; preprints not opened) |

No GAP, no ERROR.

### Repair made

proofs/CONDITIONED_CONTRACTION.md: section "Auditor revision (2026-12-18)" appended with the two
clarifications. No original text changed.

### Tests

`python3 audits/scripts/audit_counting_notes_pass2.py`:

    19d grid family, q = 1, 2, 3, both guard polarities, 0 to 2 extra clauses per line: count = prod #R_i + prod #C_j = brute force = conditioning on z with b = q: 96 formulas OK
    19e q = 2: single variables whose two residual formulas have components <= q: [4] (z = 4)
    19e q = 3: single variables whose two residual formulas have components <= q: [9] (z = 9)
    19f q = 2: exact treewidth of the primal graph = 3, of the grid alone = 2 (note claims >= 1)
    19f q = 3: exact treewidth of the primal graph = 4, of the grid alone = 3 (note claims >= 2)
    19f q = 4: exact treewidth of the primal graph = 5, of the grid alone = 4 (note claims >= 3)
    19g conditioning algorithm = brute force on 200 random formulas (width <= 3, random S, empty clauses and free variables included)

19f uses path-only row and column formulas (no extra clauses); extra clauses can only raise the treewidth.

### Verdict

second AI audit: no gap found (pass 2). Two clarifications appended to the proof file.

### For a later pass

The exponents of the two ETH preprints against the preprints themselves (never opened by the auditor).
