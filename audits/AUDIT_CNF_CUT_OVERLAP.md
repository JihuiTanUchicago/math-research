# Audit of proofs/CNF_CUT_OVERLAP.md

## Pass 1, 2026-11-30 (second AI audit)

- Audited file revision: git blob 3890874f46; repository HEAD 6ce667d. Proof file not modified.
- Scope: whole file (67 lines) read line by line. No registry row. Interface checked: the overlap
  truncation of COUNTING_CUT_LIFT.md (item 17), which this note shows cannot have bounded w.
- Auditor: a Claude session of the same model family as the author.

### Findings

| Step | Check | Finding |
|---|---|---|
| M = prod(1 - a_i b_i) | a_i b_i is the indicator that clause i is false; needs only that no clause is a tautology (the hypothesis "no repeated literals" is not needed). | OK |
| Expansion over compatible S | full expansion over all S; an incompatible S has identically zero product; the empty set is compatible and gives the term 1. Tested (18a). | OK |
| compatible = independent in the conflict graph | a false clause prescribes one value per variable; a family of prescriptions is consistent iff it is pairwise consistent. Tested exhaustively on 400 random cuts (18a). | OK |
| Contraction as a signed sum over I | sum_{x,y} f M g = sum_S (-1)^\|S\| (sum_x f prod a)(sum_y g prod b). Tested with random integer weights (18a). | OK |
| Enumeration of independent sets | standard polynomial delay. | OK |
| w >= ceil(m / 2^k) | first moment: a clause of width <= k without tautology is false with probability 2^(-width) >= 2^(-k). Tested (18a). | OK |
| \|I\| >= 2^w | all subsets of a compatible set are compatible. Tested (18a). | OK |
| Example x_i or y_i | A = [[0,1],[1,1]], det -1; M is the m-th Kronecker power, rank 2^m. Tested m = 1..4 (18b). The matrix is 2^m by 2^m, so here the lower bound equals the trivial upper bound, as the note intends. | OK |
| "Research consequence" | follows: the overlap w of the raw terms is at least m / 2^k, and the indexed expansion has at least 2^(m/2^k) nonzero terms. The note itself says that merging equal terms or other factors may change the cost; nothing stronger is claimed. | OK |

### Tests

`python3 audits/scripts/audit_counting_notes.py`:

    18a compatible = independent; expansion; contraction; w >= ceil(m/2^k); |I| >= 2^w: 400 random cuts OK
    18b clauses x_i or y_i, m=1..4: rational rank 2^m

### Verdict

second AI audit: no gap found.
