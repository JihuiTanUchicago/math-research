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

## Pass 2, 2026-12-18 (second AI audit, run 270; new angle: tightness and rank against the number of terms)

- Audited file revision: git blob 3890874f46 (unchanged since pass 1); repository HEAD f2c4c32. Proof file
  not modified.
- Scope: whole file, 67 lines, reread line by line; new program with no code from pass 1.
- Auditor: a Claude session of the same model family as the author; not the independent human review.

### Findings

| Step | Check in this pass | Finding |
|---|---|---|
| Expansion over compatible sets, compatible = independent | independent sets enumerated by the branching described in the note (increasing order, pruning on conflict); the signed sum reproduces M entry by entry on 250 random cuts; the largest independent set equals the largest number of simultaneously false clauses (18d). | OK |
| w >= ceil(m / 2^k) | tight: the 2^k clauses with all sign patterns on k variables have w = 1 (18c). The first-moment step needs no distinctness of clauses. | OK |
| \|I\| >= 2^w, "exponentially many indexed terms" | OK as a statement about the indexed expansion. Control: in the example of 18c the matrix M is 0 while \|I\| = m + 1, and on random cuts the rational rank is strictly below \|I\| in 198 of 250 cases, which is what the note's sentence "combining equal terms or choosing different factors can change the cost" allows. | OK |
| Example x_i or y_i | rank 2^m = \|I\| for m <= 4 (18e): here the indexed expansion is optimal. | OK |
| Interface with COUNTING_CUT_LIFT.md | the two notes use different expansions (parity lift with coefficients (-2)^(\|S\|-1) there; product of 1 - a_i b_i with coefficients (-1)^\|S\| here). "Overlap" here is the number of simultaneously false crossing clauses; the overlap truncation of the other note applies to its own factorization and is not what is refuted. The Research consequence is worded for raw falsification terms only. | OK |

No GAP, no ERROR, no MINOR.

### Tests

`python3 audits/scripts/audit_counting_notes_pass2.py`:

    18c all 2^k sign patterns on k variables (k = 2, 3, 4): m = 2^k, w = 1 = m / 2^k, |I| = m + 1, M = 0: the first-moment bound is tight and |I| can exceed the rank by m + 1
    18d 250 random cuts (width <= 4, m <= 7): expansion over independent sets = M, max independent set = w >= ceil(m/2^k), |I| >= 2^w, rational rank <= |I| (strict in 198)
    18e clauses x_i or y_i, m = 1..4: rank 2^m = |I| (no conflicts)

### Verdict

second AI audit: no gap found (pass 2).

### For a later pass

Nothing specific; no registry row depends on this note.
